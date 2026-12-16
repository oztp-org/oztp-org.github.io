from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import threading
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Protocol, runtime_checkable


def canonical_json(payload: dict[str, Any]) -> str:
    """Serialize a dictionary deterministically for hashing and WORM storage."""
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def compute_record_hash(canonical_payload: str, prev_hash: str | None) -> str:
    """Compute a deterministic SHA-256 chain link from canonical JSON and previous hash."""
    seed = f"{prev_hash or 'GENESIS'}|{canonical_payload}"
    return hashlib.sha256(seed.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class AuditRecord:
    record_id: str
    host_id: str
    seq: int
    event_type: str
    actor: str | None
    binary_path: str | None
    jit_ticket: str | None
    outcome: str | None
    occurred_at: str
    ingested_at: str
    canonical_payload: str
    prev_hash: str | None
    record_hash: str
    chain_status: str
    worm_uri: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "record_id": self.record_id,
            "host_id": self.host_id,
            "seq": self.seq,
            "event_type": self.event_type,
            "actor": self.actor,
            "binary_path": self.binary_path,
            "jit_ticket": self.jit_ticket,
            "outcome": self.outcome,
            "occurred_at": self.occurred_at,
            "ingested_at": self.ingested_at,
            "canonical_payload": self.canonical_payload,
            "prev_hash": self.prev_hash,
            "record_hash": self.record_hash,
            "chain_status": self.chain_status,
            "worm_uri": self.worm_uri,
        }


@runtime_checkable
class WormObjectWriter(Protocol):
    """Minimal write-once object interface (e.g., GCS objectCreator)."""

    def put_immutable_object(
        self,
        *,
        object_name: str,
        body: bytes,
        content_type: str = "application/json",
        metadata: dict[str, str] | None = None,
    ) -> str:
        """Store an immutable object and return its URI (e.g., gs://bucket/path#gen)."""
        ...


@runtime_checkable
class RelationalLedgerStore(Protocol):
    """Append-only indexed ledger interface (e.g., Supabase Postgres)."""

    def get_latest_for_host(self, host_id: str) -> AuditRecord | None: ...

    def get_record_by_id(self, record_id: str) -> AuditRecord | None: ...

    def insert_record(self, record: AuditRecord) -> AuditRecord: ...

    def query_records(
        self,
        *,
        host_id: str | None = None,
        event_type: str | None = None,
        outcome: str | None = None,
        limit: int = 100,
    ) -> list[AuditRecord]: ...

    def get_host_chain(self, host_id: str) -> list[AuditRecord]: ...

    def count_recent_denied(self, host_id: str, since_iso: str) -> int: ...


class StorageBackend(ABC):
    """Abstract storage interface for WORM audit records and hash-chain verification."""

    @abstractmethod
    def append_record(self, event: dict[str, Any]) -> AuditRecord:
        """Verify/link hash chain, persist WORM object, and append ledger record."""

    @abstractmethod
    def get_record(self, record_id: str) -> AuditRecord | None:
        """Retrieve a single audit record by ID."""

    @abstractmethod
    def query_records(
        self,
        *,
        host_id: str | None = None,
        event_type: str | None = None,
        outcome: str | None = None,
        limit: int = 100,
    ) -> list[AuditRecord]:
        """Query audit records using simple filters."""

    @abstractmethod
    def verify_chain(self, host_id: str) -> dict[str, Any]:
        """Verify sequence continuity and SHA-256 hash links for a host."""

    @abstractmethod
    def count_recent_denied(self, host_id: str, since_iso: str) -> int:
        """Count denied privilege escalation attempts for a host since an ISO timestamp."""


def _build_record_from_event(
    event: dict[str, Any],
    latest: AuditRecord | None,
    worm_uri: str | None = None,
) -> AuditRecord:
    host_id = str(event["host_id"])
    seq = int(event["seq"])
    record_id = str(
        event.get("record_id")
        or event.get("event_id")
        or hashlib.sha256(f"{host_id}:{seq}:{canonical_json(event)}".encode("utf-8")).hexdigest()[:24]
    )

    # Exclude mutable/server-assigned fields when computing canonical payload
    mutable_keys = {"record_id", "ingested_at", "chain_status", "worm_uri", "record_hash", "prev_hash"}
    clean_event = {k: v for k, v in event.items() if k not in mutable_keys}
    payload_str = canonical_json(clean_event)

    ingested_at = datetime.now(timezone.utc).isoformat()
    occurred_at = str(event.get("occurred_at") or event.get("timestamp") or ingested_at)

    supplied_prev_hash = event.get("prev_hash")
    expected_prev_hash = latest.record_hash if latest else None

    if latest is None:
        prev_hash = str(supplied_prev_hash) if supplied_prev_hash else None
        chain_status = "initial_seed"
    elif seq != latest.seq + 1:
        prev_hash = str(supplied_prev_hash) if supplied_prev_hash else latest.record_hash
        chain_status = "chain_gap_detected"
    elif supplied_prev_hash and str(supplied_prev_hash) != latest.record_hash:
        prev_hash = str(supplied_prev_hash)
        chain_status = "tampered_history"
    else:
        prev_hash = latest.record_hash
        chain_status = "verified"

    computed_hash = compute_record_hash(payload_str, prev_hash)
    supplied_hash = event.get("record_hash")
    if supplied_hash and str(supplied_hash) != computed_hash:
        chain_status = "hash_mismatch"

    # Keep expected_prev_hash referenced for clarity in strict chain audits
    _ = expected_prev_hash

    return AuditRecord(
        record_id=record_id,
        host_id=host_id,
        seq=seq,
        event_type=str(event.get("event_type", "privilege_event")),
        actor=event.get("actor"),
        binary_path=event.get("binary_path"),
        jit_ticket=event.get("jit_ticket"),
        outcome=event.get("outcome"),
        occurred_at=occurred_at,
        ingested_at=ingested_at,
        canonical_payload=payload_str,
        prev_hash=prev_hash,
        record_hash=computed_hash,
        chain_status=chain_status,
        worm_uri=worm_uri,
    )


def _evaluate_chain(records: list[AuditRecord], host_id: str) -> dict[str, Any]:
    if not records:
        return {"host_id": host_id, "valid": True, "record_count": 0, "issues": []}

    issues: list[dict[str, Any]] = []
    ordered = sorted(records, key=lambda r: r.seq)

    for idx, rec in enumerate(ordered):
        recomputed = compute_record_hash(rec.canonical_payload, rec.prev_hash)
        if recomputed != rec.record_hash:
            issues.append(
                {
                    "seq": rec.seq,
                    "record_id": rec.record_id,
                    "code": "hash_mismatch",
                    "detail": "Stored record_hash does not match recomputed SHA-256 chain hash.",
                }
            )
        if rec.chain_status in {"chain_gap_detected", "tampered_history", "hash_mismatch"}:
            issues.append(
                {
                    "seq": rec.seq,
                    "record_id": rec.record_id,
                    "code": rec.chain_status,
                    "detail": f"Record recorded with chain_status={rec.chain_status}.",
                }
            )
        if idx > 0:
            prev_rec = ordered[idx - 1]
            if rec.seq != prev_rec.seq + 1:
                issues.append(
                    {
                        "seq": rec.seq,
                        "record_id": rec.record_id,
                        "code": "sequence_gap",
                        "detail": f"Expected seq {prev_rec.seq + 1}, got {rec.seq}.",
                    }
                )
            if rec.prev_hash != prev_rec.record_hash:
                issues.append(
                    {
                        "seq": rec.seq,
                        "record_id": rec.record_id,
                        "code": "broken_link",
                        "detail": "prev_hash does not match preceding record_hash.",
                    }
                )

    return {
        "host_id": host_id,
        "valid": len(issues) == 0,
        "record_count": len(ordered),
        "head_seq": ordered[-1].seq,
        "head_hash": ordered[-1].record_hash,
        "issues": issues,
    }


class SQLiteWormStorage(StorageBackend):
    """Append-only SQLite backend intended for unit/integration tests and local development."""

    SCHEMA_SQL = """
    CREATE TABLE IF NOT EXISTS audit_events (
        record_id TEXT PRIMARY KEY,
        host_id TEXT NOT NULL,
        seq INTEGER NOT NULL,
        event_type TEXT NOT NULL,
        actor TEXT,
        binary_path TEXT,
        jit_ticket TEXT,
        outcome TEXT,
        occurred_at TEXT NOT NULL,
        ingested_at TEXT NOT NULL,
        canonical_payload TEXT NOT NULL,
        prev_hash TEXT,
        record_hash TEXT NOT NULL,
        chain_status TEXT NOT NULL,
        worm_uri TEXT
    );
    CREATE INDEX IF NOT EXISTS idx_audit_host_seq ON audit_events (host_id, seq);
    CREATE INDEX IF NOT EXISTS idx_audit_event_type ON audit_events (event_type);

    -- Enforce append-only semantics at the SQLite trigger layer
    CREATE TRIGGER IF NOT EXISTS trg_audit_events_no_update
    BEFORE UPDATE ON audit_events
    BEGIN
        SELECT RAISE(ABORT, 'audit_events is append-only (WORM): UPDATE is forbidden');
    END;

    CREATE TRIGGER IF NOT EXISTS trg_audit_events_no_delete
    BEFORE DELETE ON audit_events
    BEGIN
        SELECT RAISE(ABORT, 'audit_events is append-only (WORM): DELETE is forbidden');
    END;
    """

    def __init__(self, db_path: str | Path = ":memory:") -> None:
        self._lock = threading.Lock()
        self._is_memory = str(db_path) == ":memory:"
        self._db_path = ":memory:" if self._is_memory else str(Path(db_path))
        self._conn = sqlite3.connect(self._db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        with self._conn:
            self._conn.executescript(self.SCHEMA_SQL)

    @staticmethod
    def _row_to_record(row: sqlite3.Row) -> AuditRecord:
        return AuditRecord(
            record_id=row["record_id"],
            host_id=row["host_id"],
            seq=row["seq"],
            event_type=row["event_type"],
            actor=row["actor"],
            binary_path=row["binary_path"],
            jit_ticket=row["jit_ticket"],
            outcome=row["outcome"],
            occurred_at=row["occurred_at"],
            ingested_at=row["ingested_at"],
            canonical_payload=row["canonical_payload"],
            prev_hash=row["prev_hash"],
            record_hash=row["record_hash"],
            chain_status=row["chain_status"],
            worm_uri=row["worm_uri"],
        )

    def _latest_for_host_unlocked(self, host_id: str) -> AuditRecord | None:
        row = self._conn.execute(
            "SELECT * FROM audit_events WHERE host_id = ? ORDER BY seq DESC, ingested_at DESC LIMIT 1",
            (host_id,),
        ).fetchone()
        return self._row_to_record(row) if row else None

    def append_record(self, event: dict[str, Any]) -> AuditRecord:
        with self._lock:
            host_id = str(event["host_id"])
            latest = self._latest_for_host_unlocked(host_id)
            record = _build_record_from_event(event, latest, worm_uri=f"sqlite://{self._db_path}#{event.get('seq')}")
            with self._conn:
                self._conn.execute(
                    """
                    INSERT INTO audit_events (
                        record_id, host_id, seq, event_type, actor, binary_path,
                        jit_ticket, outcome, occurred_at, ingested_at,
                        canonical_payload, prev_hash, record_hash, chain_status, worm_uri
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        record.record_id,
                        record.host_id,
                        record.seq,
                        record.event_type,
                        record.actor,
                        record.binary_path,
                        record.jit_ticket,
                        record.outcome,
                        record.occurred_at,
                        record.ingested_at,
                        record.canonical_payload,
                        record.prev_hash,
                        record.record_hash,
                        record.chain_status,
                        record.worm_uri,
                    ),
                )
            return record

    def get_record(self, record_id: str) -> AuditRecord | None:
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM audit_events WHERE record_id = ?",
                (record_id,),
            ).fetchone()
            return self._row_to_record(row) if row else None

    def query_records(
        self,
        *,
        host_id: str | None = None,
        event_type: str | None = None,
        outcome: str | None = None,
        limit: int = 100,
    ) -> list[AuditRecord]:
        clauses: list[str] = []
        params: list[Any] = []
        if host_id:
            clauses.append("host_id = ?")
            params.append(host_id)
        if event_type:
            clauses.append("event_type = ?")
            params.append(event_type)
        if outcome:
            clauses.append("outcome = ?")
            params.append(outcome)

        sql = "SELECT * FROM audit_events"
        if clauses:
            sql += " WHERE " + " AND ".join(clauses)
        sql += " ORDER BY seq DESC LIMIT ?"
        params.append(max(1, min(limit, 1000)))

        with self._lock:
            rows = self._conn.execute(sql, params).fetchall()
            return [self._row_to_record(r) for r in rows]

    def verify_chain(self, host_id: str) -> dict[str, Any]:
        with self._lock:
            rows = self._conn.execute(
                "SELECT * FROM audit_events WHERE host_id = ? ORDER BY seq ASC",
                (host_id,),
            ).fetchall()
            records = [self._row_to_record(r) for r in rows]
            return _evaluate_chain(records, host_id)

    def count_recent_denied(self, host_id: str, since_iso: str) -> int:
        with self._lock:
            row = self._conn.execute(
                """
                SELECT COUNT(*) AS cnt FROM audit_events
                WHERE host_id = ?
                  AND lower(coalesce(outcome, '')) IN ('denied', 'deny', 'rejected', 'blocked')
                  AND occurred_at >= ?
                """,
                (host_id, since_iso),
            ).fetchone()
            return int(row["cnt"]) if row else 0

    def close(self) -> None:
        with self._lock:
            self._conn.close()


class GCSWormObjectWriter:
    """Writes immutable audit event objects to a GCS bucket (least privilege: objectCreator)."""

    def __init__(self, bucket_name: str, prefix: str = "oztp/worm/v1", client: Any | None = None) -> None:
        if client is None:
            from google.cloud import storage as gcs_storage  # type: ignore[import-not-found]

            client = gcs_storage.Client()
        self._bucket = client.bucket(bucket_name)
        self._bucket_name = bucket_name
        self._prefix = prefix.strip("/")

    def put_immutable_object(
        self,
        *,
        object_name: str,
        body: bytes,
        content_type: str = "application/json",
        metadata: dict[str, str] | None = None,
    ) -> str:
        blob_path = f"{self._prefix}/{object_name.lstrip('/')}" if self._prefix else object_name.lstrip("/")
        blob = self._bucket.blob(blob_path)
        if metadata:
            blob.metadata = metadata
        # if_generation_match=0 guarantees we never overwrite an existing object
        blob.upload_from_string(body, content_type=content_type, if_generation_match=0)
        generation = getattr(blob, "generation", None)
        if generation:
            return f"gs://{self._bucket_name}/{blob_path}#{generation}"
        return f"gs://{self._bucket_name}/{blob_path}"


class SupabasePostgresLedgerStore:
    """
    Append-only Postgres/Supabase ledger adapter using a restricted role (SELECT + INSERT only;
    no UPDATE or DELETE permissions on audit_events) over TLS/SSL.
    """

    def __init__(self, dsn: str, table_name: str = "audit_events", connect_fn: Any | None = None) -> None:
        self._dsn = dsn
        self._table = table_name
        if connect_fn is None:
            import psycopg  # type: ignore[import-not-found]

            connect_fn = psycopg.connect
        self._connect = connect_fn

    @staticmethod
    def _tuple_to_record(row: tuple[Any, ...]) -> AuditRecord:
        return AuditRecord(
            record_id=row[0],
            host_id=row[1],
            seq=row[2],
            event_type=row[3],
            actor=row[4],
            binary_path=row[5],
            jit_ticket=row[6],
            outcome=row[7],
            occurred_at=row[8],
            ingested_at=row[9],
            canonical_payload=row[10],
            prev_hash=row[11],
            record_hash=row[12],
            chain_status=row[13],
            worm_uri=row[14],
        )

    def get_latest_for_host(self, host_id: str) -> AuditRecord | None:
        sql = f"""
            SELECT record_id, host_id, seq, event_type, actor, binary_path,
                   jit_ticket, outcome, occurred_at, ingested_at,
                   canonical_payload, prev_hash, record_hash, chain_status, worm_uri
            FROM {self._table}
            WHERE host_id = %s
            ORDER BY seq DESC, ingested_at DESC
            LIMIT 1
        """
        with self._connect(self._dsn) as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (host_id,))
                row = cur.fetchone()
                return self._tuple_to_record(row) if row else None

    def get_record_by_id(self, record_id: str) -> AuditRecord | None:
        sql = f"""
            SELECT record_id, host_id, seq, event_type, actor, binary_path,
                   jit_ticket, outcome, occurred_at, ingested_at,
                   canonical_payload, prev_hash, record_hash, chain_status, worm_uri
            FROM {self._table}
            WHERE record_id = %s
        """
        with self._connect(self._dsn) as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (record_id,))
                row = cur.fetchone()
                return self._tuple_to_record(row) if row else None

    def insert_record(self, record: AuditRecord) -> AuditRecord:
        sql = f"""
            INSERT INTO {self._table} (
                record_id, host_id, seq, event_type, actor, binary_path,
                jit_ticket, outcome, occurred_at, ingested_at,
                canonical_payload, prev_hash, record_hash, chain_status, worm_uri
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            record.record_id,
            record.host_id,
            record.seq,
            record.event_type,
            record.actor,
            record.binary_path,
            record.jit_ticket,
            record.outcome,
            record.occurred_at,
            record.ingested_at,
            record.canonical_payload,
            record.prev_hash,
            record.record_hash,
            record.chain_status,
            record.worm_uri,
        )
        with self._connect(self._dsn) as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
            conn.commit()
        return record

    def query_records(
        self,
        *,
        host_id: str | None = None,
        event_type: str | None = None,
        outcome: str | None = None,
        limit: int = 100,
    ) -> list[AuditRecord]:
        clauses: list[str] = []
        params: list[Any] = []
        if host_id:
            clauses.append("host_id = %s")
            params.append(host_id)
        if event_type:
            clauses.append("event_type = %s")
            params.append(event_type)
        if outcome:
            clauses.append("outcome = %s")
            params.append(outcome)

        sql = f"""
            SELECT record_id, host_id, seq, event_type, actor, binary_path,
                   jit_ticket, outcome, occurred_at, ingested_at,
                   canonical_payload, prev_hash, record_hash, chain_status, worm_uri
            FROM {self._table}
        """
        if clauses:
            sql += " WHERE " + " AND ".join(clauses)
        sql += " ORDER BY seq DESC LIMIT %s"
        params.append(max(1, min(limit, 1000)))

        with self._connect(self._dsn) as conn:
            with conn.cursor() as cur:
                cur.execute(sql, tuple(params))
                return [self._tuple_to_record(r) for r in cur.fetchall()]

    def get_host_chain(self, host_id: str) -> list[AuditRecord]:
        sql = f"""
            SELECT record_id, host_id, seq, event_type, actor, binary_path,
                   jit_ticket, outcome, occurred_at, ingested_at,
                   canonical_payload, prev_hash, record_hash, chain_status, worm_uri
            FROM {self._table}
            WHERE host_id = %s
            ORDER BY seq ASC
        """
        with self._connect(self._dsn) as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (host_id,))
                return [self._tuple_to_record(r) for r in cur.fetchall()]

    def count_recent_denied(self, host_id: str, since_iso: str) -> int:
        sql = f"""
            SELECT COUNT(*) FROM {self._table}
            WHERE host_id = %s
              AND lower(coalesce(outcome, '')) IN ('denied', 'deny', 'rejected', 'blocked')
              AND occurred_at >= %s
        """
        with self._connect(self._dsn) as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (host_id, since_iso))
                row = cur.fetchone()
                return int(row[0]) if row else 0


class SupabaseGCSWormStorage(StorageBackend):
    """
    Cloud Run backend combining:
      1. GCS WORM object persistence (immutable evidence artifact), and
      2. Supabase PostgreSQL append-only ledger (fast indexing, querying, and chain state).
    """

    def __init__(self, ledger: RelationalLedgerStore, worm_writer: WormObjectWriter) -> None:
        self._ledger = ledger
        self._worm = worm_writer

    def append_record(self, event: dict[str, Any]) -> AuditRecord:
        latest = self._ledger.get_latest_for_host(str(event["host_id"]))
        draft = _build_record_from_event(event, latest, worm_uri=None)

        worm_envelope = json.dumps(
            {
                "record_id": draft.record_id,
                "host_id": draft.host_id,
                "seq": draft.seq,
                "occurred_at": draft.occurred_at,
                "ingested_at": draft.ingested_at,
                "prev_hash": draft.prev_hash,
                "record_hash": draft.record_hash,
                "chain_status": draft.chain_status,
                "canonical_payload": json.loads(draft.canonical_payload),
            },
            indent=2,
            sort_keys=True,
        ).encode("utf-8")

        object_name = f"hosts/{draft.host_id}/seq-{draft.seq:012d}-{draft.record_id}.json"
        worm_uri = self._worm.put_immutable_object(
            object_name=object_name,
            body=worm_envelope,
            content_type="application/json",
            metadata={
                "host_id": draft.host_id,
                "seq": str(draft.seq),
                "record_hash": draft.record_hash,
                "chain_status": draft.chain_status,
            },
        )

        final_record = AuditRecord(
            record_id=draft.record_id,
            host_id=draft.host_id,
            seq=draft.seq,
            event_type=draft.event_type,
            actor=draft.actor,
            binary_path=draft.binary_path,
            jit_ticket=draft.jit_ticket,
            outcome=draft.outcome,
            occurred_at=draft.occurred_at,
            ingested_at=draft.ingested_at,
            canonical_payload=draft.canonical_payload,
            prev_hash=draft.prev_hash,
            record_hash=draft.record_hash,
            chain_status=draft.chain_status,
            worm_uri=worm_uri,
        )
        return self._ledger.insert_record(final_record)

    def get_record(self, record_id: str) -> AuditRecord | None:
        return self._ledger.get_record_by_id(record_id)

    def query_records(
        self,
        *,
        host_id: str | None = None,
        event_type: str | None = None,
        outcome: str | None = None,
        limit: int = 100,
    ) -> list[AuditRecord]:
        return self._ledger.query_records(
            host_id=host_id,
            event_type=event_type,
            outcome=outcome,
            limit=limit,
        )

    def verify_chain(self, host_id: str) -> dict[str, Any]:
        records = self._ledger.get_host_chain(host_id)
        return _evaluate_chain(records, host_id)

    def count_recent_denied(self, host_id: str, since_iso: str) -> int:
        return self._ledger.count_recent_denied(host_id, since_iso)


def get_storage_backend() -> StorageBackend:
    """
    Factory selected via OZTP_STORAGE_BACKEND:
      - 'sqlite' (default): local SQLite ledger for tests/local dev
      - 'supabase_gcs': Supabase PostgreSQL + GCS WORM storage for Cloud Run
    """
    mode = os.getenv("OZTP_STORAGE_BACKEND", "sqlite").strip().lower()
    if mode in {"sqlite", "local", "test"}:
        db_path = os.getenv("OZTP_SQLITE_PATH", ":memory:")
        return SQLiteWormStorage(db_path=db_path)

    if mode in {"supabase_gcs", "worm_hybrid", "cloud_run"}:
        dsn = os.environ["OZTP_SUPABASE_DSN"]
        bucket = os.environ["OZTP_WORM_GCS_BUCKET"]
        prefix = os.getenv("OZTP_WORM_GCS_PREFIX", "oztp/worm/v1")
        ledger = SupabasePostgresLedgerStore(dsn=dsn)
        worm = GCSWormObjectWriter(bucket_name=bucket, prefix=prefix)
        return SupabaseGCSWormStorage(ledger=ledger, worm_writer=worm)

    raise ValueError(f"Unsupported OZTP_STORAGE_BACKEND: {mode!r}")

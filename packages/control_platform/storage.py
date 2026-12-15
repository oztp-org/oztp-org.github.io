"""
Append-Only WORM (Write Once Read Many) Ledger Datastore for Control Platform.

Grounded in:
- "NRZT Privilege Audit Monitor (Immutable Root/Admin Log)"
- True WORM immutability comes from centralized, write-only ingestion and strict append-only constraints outside the host.
"""

import json
import sqlite3
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional, List, Dict, Any

from packages.privilege_monitor.schema import PrivilegeAuditEvent, IntegrityStatus


class WormAuditLedger:
    """
    Append-only tamper-resistant ledger storing privilege audit records.
    Backed by SQLite with strict append-only constraints (no UPDATE or DELETE queries).
    """

    def __init__(self, db_path: str = "oztp_worm_audit.db"):
        self.db_path = db_path
        self._lock = threading.Lock()
        self._memory_conn = None
        if self.db_path == ":memory:":
            self._memory_conn = sqlite3.connect(":memory:", check_same_thread=False)
            self._memory_conn.row_factory = sqlite3.Row
        self._init_db()

    def _get_connection(self) -> sqlite3.Connection:
        if self._memory_conn is not None:
            return self._memory_conn
        conn = sqlite3.connect(self.db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        if self.db_path != ":memory:":
            Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

        with self._lock:
            with self._get_connection() as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS worm_audit_events (
                        worm_record_id TEXT PRIMARY KEY,
                        event_id TEXT UNIQUE NOT NULL,
                        stream_id TEXT NOT NULL,
                        seq INTEGER NOT NULL,
                        prev_hash TEXT NOT NULL,
                        event_hash TEXT NOT NULL,
                        actor_kind TEXT NOT NULL,
                        actor_id TEXT NOT NULL,
                        host_id TEXT NOT NULL,
                        hostname TEXT NOT NULL,
                        mechanism TEXT NOT NULL,
                        outcome TEXT NOT NULL,
                        integrity_status TEXT NOT NULL,
                        jit_grant_id TEXT,
                        collected_at TEXT NOT NULL,
                        server_ingested_at TEXT NOT NULL,
                        raw_payload TEXT NOT NULL
                    )
                """)
                conn.execute("CREATE INDEX IF NOT EXISTS idx_stream_seq ON worm_audit_events(stream_id, seq)")
                conn.execute("CREATE INDEX IF NOT EXISTS idx_actor ON worm_audit_events(actor_kind, actor_id)")
                conn.execute("CREATE INDEX IF NOT EXISTS idx_host ON worm_audit_events(host_id)")
                conn.execute("CREATE INDEX IF NOT EXISTS idx_integrity ON worm_audit_events(integrity_status)")
                conn.execute("CREATE INDEX IF NOT EXISTS idx_ingested_at ON worm_audit_events(server_ingested_at)")
                conn.commit()

    def append_event(self, event: PrivilegeAuditEvent) -> PrivilegeAuditEvent:
        """
        Append-only insert into WORM ledger.
        Assigns server_ingested_at timestamp and unique worm_record_id if not present.
        """
        now_iso = datetime.now(timezone.utc).isoformat()
        if not event.server_ingested_at:
            event.server_ingested_at = now_iso
        if not event.worm_record_id:
            event.worm_record_id = f"worm-{uuid.uuid4().hex[:12]}"

        raw_payload = event.model_dump_json()

        with self._lock:
            with self._get_connection() as conn:
                conn.execute("""
                    INSERT INTO worm_audit_events (
                        worm_record_id,
                        event_id,
                        stream_id,
                        seq,
                        prev_hash,
                        event_hash,
                        actor_kind,
                        actor_id,
                        host_id,
                        hostname,
                        mechanism,
                        outcome,
                        integrity_status,
                        jit_grant_id,
                        collected_at,
                        server_ingested_at,
                        raw_payload
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    event.worm_record_id,
                    event.event_id,
                    event.chain.stream_id,
                    event.chain.seq,
                    event.chain.prev_hash,
                    event.chain.event_hash or "",
                    event.actor.kind.value,
                    event.actor.id,
                    event.host.host_id,
                    event.host.hostname,
                    event.elevation.mechanism,
                    event.elevation.outcome.value,
                    event.integrity_status.value if event.integrity_status else IntegrityStatus.UNVERIFIED.value,
                    event.elevation.jit_grant_id,
                    event.collector.collected_at,
                    event.server_ingested_at,
                    raw_payload,
                ))
                conn.commit()

        return event

    def get_last_event_for_stream(self, stream_id: str) -> Optional[PrivilegeAuditEvent]:
        """Fetch the most recent event for a given stream to verify hash continuity."""
        with self._lock:
            with self._get_connection() as conn:
                cursor = conn.execute(
                    "SELECT raw_payload FROM worm_audit_events WHERE stream_id = ? ORDER BY seq DESC LIMIT 1",
                    (stream_id,)
                )
                row = cursor.fetchone()
                if row:
                    return PrivilegeAuditEvent.model_validate_json(row["raw_payload"])
        return None

    def get_event_by_id(self, event_id: str) -> Optional[PrivilegeAuditEvent]:
        """Fetch a specific event by its event_id."""
        with self._lock:
            with self._get_connection() as conn:
                cursor = conn.execute(
                    "SELECT raw_payload FROM worm_audit_events WHERE event_id = ?",
                    (event_id,)
                )
                row = cursor.fetchone()
                if row:
                    return PrivilegeAuditEvent.model_validate_json(row["raw_payload"])
        return None

    def get_records(
        self,
        stream_id: Optional[str] = None,
        actor_kind: Optional[str] = None,
        outcome: Optional[str] = None,
        host_id: Optional[str] = None,
        integrity_status: Optional[str] = None,
        limit: int = 100,
        offset: int = 0,
    ) -> List[PrivilegeAuditEvent]:
        """Query audit records with filtering for the Audit UI and API."""
        clauses = []
        params = []

        if stream_id:
            clauses.append("stream_id = ?")
            params.append(stream_id)
        if actor_kind:
            clauses.append("actor_kind = ?")
            params.append(actor_kind)
        if outcome:
            clauses.append("outcome = ?")
            params.append(outcome)
        if host_id:
            clauses.append("host_id = ?")
            params.append(host_id)
        if integrity_status:
            clauses.append("integrity_status = ?")
            params.append(integrity_status)

        where_stmt = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        query = f"SELECT raw_payload FROM worm_audit_events {where_stmt} ORDER BY seq DESC LIMIT ? OFFSET ?"
        params.extend([limit, offset])

        results = []
        with self._lock:
            with self._get_connection() as conn:
                cursor = conn.execute(query, params)
                for row in cursor.fetchall():
                    results.append(PrivilegeAuditEvent.model_validate_json(row["raw_payload"]))
        return results

    def count_records(
        self,
        stream_id: Optional[str] = None,
        actor_kind: Optional[str] = None,
        outcome: Optional[str] = None,
        host_id: Optional[str] = None,
        integrity_status: Optional[str] = None,
    ) -> int:
        """Count total matching records for pagination."""
        clauses = []
        params = []

        if stream_id:
            clauses.append("stream_id = ?")
            params.append(stream_id)
        if actor_kind:
            clauses.append("actor_kind = ?")
            params.append(actor_kind)
        if outcome:
            clauses.append("outcome = ?")
            params.append(outcome)
        if host_id:
            clauses.append("host_id = ?")
            params.append(host_id)
        if integrity_status:
            clauses.append("integrity_status = ?")
            params.append(integrity_status)

        where_stmt = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        query = f"SELECT COUNT(*) AS total FROM worm_audit_events {where_stmt}"

        with self._lock:
            with self._get_connection() as conn:
                cursor = conn.execute(query, params)
                row = cursor.fetchone()
                return row["total"] if row else 0

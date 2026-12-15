"""
Unit and integration tests for OZTP Control Platform:
- WORM append-only ledger
- Cryptographic hash-chain ingest verification
- SIEM alerting rules engine and dispatch
- Audit query & verification proof APIs
- Agent Zeta Zero Trust triage hook
"""

import pytest
from fastapi.testclient import TestClient

from packages.privilege_monitor.schema import (
    PrivilegeAuditEvent,
    Actor,
    ActorKind,
    HostMetadata,
    ElevationDetails,
    ElevationOutcome,
    CollectorMetadata,
    ChainMetadata,
    IntegrityStatus,
    GENESIS_HASH,
)
from packages.privilege_monitor.hasher import sign_event
from packages.control_platform.storage import WormAuditLedger
from packages.control_platform.siem import SiemAlertEngine, AlertSeverity
from packages.control_platform.main import app, set_ledger, SCOPED_WRITE_TOKEN


@pytest.fixture(autouse=True)
def isolated_ledger():
    test_db = WormAuditLedger(db_path=":memory:")
    set_ledger(test_db)
    yield test_db


@pytest.fixture
def memory_ledger():
    return WormAuditLedger(db_path=":memory:")


def make_test_event(
    seq: int = 0,
    prev_hash: str = GENESIS_HASH,
    command: str = "apt update",
    jit_grant_id: str = None,
    outcome: ElevationOutcome = ElevationOutcome.SUCCESS,
    actor_id: str = "alice",
    actor_kind: ActorKind = ActorKind.PERSON,
    target_user: str = "root",
    granted_privs: list = None,
    binary_path: str = "/usr/bin/apt",
    stream_id: str = "test-stream-01",
) -> PrivilegeAuditEvent:
    ev = PrivilegeAuditEvent(
        event_id=f"evt-{stream_id}-{seq}",
        actor=Actor(kind=actor_kind, id=actor_id, session_id="pts/1"),
        host=HostMetadata(hostname="host-01", host_id="hid-01", os_family="linux"),
        elevation=ElevationDetails(
            mechanism="sudo",
            outcome=outcome,
            from_privileges=[f"user:{actor_id}"],
            granted_privileges=granted_privs or ["uid:0"],
            target_user=target_user,
            command=command,
            binary_path=binary_path,
            jit_grant_id=jit_grant_id,
        ),
        collector=CollectorMetadata(
            collector_id="col-01",
            collector_type="linux_sudo",
            collected_at="2026-06-01T12:00:00Z",
        ),
        chain=ChainMetadata(
            stream_id=stream_id,
            seq=seq,
            hash_alg="sha256",
            prev_hash=prev_hash,
        ),
    )
    return sign_event(ev)


def test_worm_storage_append_and_query(memory_ledger):
    """Verify that ledger appends records with server metadata and queries correctly."""
    ev1 = make_test_event(seq=0, stream_id="str1")
    memory_ledger.append_event(ev1)

    assert ev1.worm_record_id is not None
    assert ev1.server_ingested_at is not None

    last = memory_ledger.get_last_event_for_stream("str1")
    assert last is not None
    assert last.chain.seq == 0

    records = memory_ledger.get_records(stream_id="str1")
    assert len(records) == 1
    assert records[0].event_id == ev1.event_id


def test_siem_rules_no_jit_grant():
    """Verify SIEM alert triggered when elevation succeeds without a JIT grant."""
    engine = SiemAlertEngine()
    ev = make_test_event(seq=0, jit_grant_id=None, outcome=ElevationOutcome.SUCCESS, target_user="root")
    alerts = engine.evaluate_event(ev)

    assert len(alerts) >= 1
    rule_ids = [a.rule_id for a in alerts]
    assert "RULE-NRZT-002-NO-JIT-GRANT" in rule_ids
    assert alerts[0].severity in (AlertSeverity.HIGH, AlertSeverity.CRITICAL)


def test_siem_rules_suspicious_binary_path():
    """Verify SIEM alert triggered on execution from /tmp or suspicious capabilities."""
    engine = SiemAlertEngine()
    ev = make_test_event(seq=0, command="/tmp/payload.sh", binary_path="/tmp/payload.sh")
    alerts = engine.evaluate_event(ev)

    rule_ids = [a.rule_id for a in alerts]
    assert "RULE-NRZT-003-SUSPICIOUS-EXECUTION" in rule_ids


def test_siem_rules_integrity_anomaly():
    """Verify SIEM alert triggered on cryptographic chain anomaly."""
    engine = SiemAlertEngine()
    ev = make_test_event(seq=2)
    ev.integrity_status = IntegrityStatus.HASH_MISMATCH
    alerts = engine.evaluate_event(ev)

    rule_ids = [a.rule_id for a in alerts]
    assert "RULE-NRZT-001-INTEGRITY-ANOMALY" in rule_ids


def test_siem_rules_repeated_denied_escalations():
    """Verify SIEM alert triggered when denied attempts exceed threshold."""
    engine = SiemAlertEngine(repeated_failure_threshold=3, failure_window_seconds=60)
    for i in range(2):
        ev = make_test_event(seq=i, outcome=ElevationOutcome.DENIED, actor_id="attacker")
        alerts = engine.evaluate_event(ev)
        assert len(alerts) == 0

    # 3rd failure within window triggers alert
    ev3 = make_test_event(seq=2, outcome=ElevationOutcome.DENIED, actor_id="attacker")
    alerts3 = engine.evaluate_event(ev3)
    rule_ids = [a.rule_id for a in alerts3]
    assert "RULE-NRZT-004-REPEATED-DENIED-ESCALATIONS" in rule_ids


def test_fastapi_ingest_and_hash_chain_verification():
    """Test full FastAPI ingestion flow with sequence gap and hash mismatch detection."""
    client = TestClient(app)
    headers = {"Authorization": f"Bearer {SCOPED_WRITE_TOKEN}"}

    # 1. Unauthenticated attempt -> 401
    ev_seed = make_test_event(seq=0, stream_id="api-stream-100")
    res_unauth = client.post("/api/v1/audit/ingest", json=ev_seed.model_dump())
    assert res_unauth.status_code == 401

    # 2. Ingest seed event (seq 0) -> initial_seed
    res1 = client.post("/api/v1/audit/ingest", json=ev_seed.model_dump(), headers=headers)
    assert res1.status_code == 201
    data1 = res1.json()
    assert data1["integrity_status"] == "initial_seed"

    # 3. Ingest next valid event (seq 1) -> verified
    ev_next = make_test_event(seq=1, prev_hash=ev_seed.chain.event_hash, stream_id="api-stream-100")
    res2 = client.post("/api/v1/audit/ingest", json=ev_next.model_dump(), headers=headers)
    assert res2.status_code == 201
    data2 = res2.json()
    assert data2["integrity_status"] == "verified"

    # 4. Ingest out-of-order event (seq 5 instead of 2) -> chain_gap_detected (NEVER silently dropped!)
    ev_gap = make_test_event(seq=5, prev_hash=ev_next.chain.event_hash, stream_id="api-stream-100")
    res_gap = client.post("/api/v1/audit/ingest", json=ev_gap.model_dump(), headers=headers)
    assert res_gap.status_code == 201
    assert res_gap.json()["integrity_status"] == "chain_gap_detected"

    # 5. Ingest tampered event -> hash_mismatch
    ev_tampered = make_test_event(seq=6, prev_hash=ev_gap.chain.event_hash, stream_id="api-stream-100")
    tampered_dict = ev_tampered.model_dump()
    tampered_dict["elevation"]["command"] = "/bin/malicious"  # altered after hash calculated
    res_tampered = client.post("/api/v1/audit/ingest", json=tampered_dict, headers=headers)
    assert res_tampered.status_code == 201
    assert res_tampered.json()["integrity_status"] == "hash_mismatch"


def test_fastapi_audit_records_query_and_chain_proof():
    """Verify record retrieval with filtering and chain verification proof endpoint."""
    client = TestClient(app)
    headers = {"Authorization": f"Bearer {SCOPED_WRITE_TOKEN}"}

    stream = "proof-stream-200"
    ev0 = make_test_event(seq=0, stream_id=stream, actor_kind=ActorKind.PERSON)
    client.post("/api/v1/audit/ingest", json=ev0.model_dump(), headers=headers)

    ev1 = make_test_event(seq=1, prev_hash=ev0.chain.event_hash, stream_id=stream, actor_kind=ActorKind.PROCESS)
    client.post("/api/v1/audit/ingest", json=ev1.model_dump(), headers=headers)

    # Filter query
    res_query = client.get(f"/api/v1/audit/records?stream_id={stream}&actor_kind=process")
    assert res_query.status_code == 200
    assert res_query.json()["total"] >= 1

    # Chain proof endpoint
    res_proof = client.get(f"/api/v1/audit/records/{ev1.event_id}/chain-verify")
    assert res_proof.status_code == 200
    proof = res_proof.json()
    assert proof["hash_valid"] is True
    assert proof["prev_hash_claimed"] == ev0.chain.event_hash


def test_agent_zeta_security_analysis_hook():
    """Verify sanitized event context and Agent Zeta response format."""
    client = TestClient(app)
    headers = {"Authorization": f"Bearer {SCOPED_WRITE_TOKEN}"}

    stream = "zeta-stream-300"
    ev = make_test_event(
        seq=0,
        stream_id=stream,
        command="/bin/cat /etc/shadow password=supersecret123",
        jit_grant_id=None,
    )
    client.post("/api/v1/audit/ingest", json=ev.model_dump(), headers=headers)

    res_zeta = client.post(f"/api/v1/audit/records/{ev.event_id}/analyze-zeta")
    assert res_zeta.status_code == 200
    analysis = res_zeta.json()
    assert analysis["status"] == "analyzed"
    assert "summary" in analysis
    assert "benign_vs_suspicious" in analysis
    assert "recommended_defensive_steps" in analysis
def test_audit_ui_endpoint():
    """Verify that /audit serves the Control Platform Web UI."""
    client = TestClient(app)
    res = client.get("/audit")
    assert res.status_code == 200
    assert "OZTP Control Platform" in res.text
    assert "Cryptographic Hash Chain Proof" in res.text
    assert "Agent Zeta" in res.text

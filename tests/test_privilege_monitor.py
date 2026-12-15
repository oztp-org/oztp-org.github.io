"""
Unit tests for NRZT Privilege Monitor (schema, canonical JSON hasher, adapters, and forwarder).
"""

import os
import pytest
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
from packages.privilege_monitor.hasher import (
    canonical_json_dumps,
    calculate_event_hash,
    sign_event,
    verify_event_hash,
    verify_chain_link,
)
from packages.privilege_monitor.adapters.linux import LinuxAuditAdapter
from packages.privilege_monitor.adapters.windows import WindowsAuditAdapter
from packages.privilege_monitor.forwarder import TelemetryForwarder


def create_sample_event(seq: int = 0, prev_hash: str = GENESIS_HASH, command: str = "/usr/bin/cat /etc/shadow") -> PrivilegeAuditEvent:
    return PrivilegeAuditEvent(
        event_id="test-event-001",
        actor=Actor(
            kind=ActorKind.PERSON,
            id="alice",
            name="Alice Walker",
            session_id="pts/0",
        ),
        host=HostMetadata(
            hostname="prod-srv-01",
            host_id="host-uuid-1234",
            os_family="linux",
            ip_address="10.0.1.15",
        ),
        elevation=ElevationDetails(
            mechanism="sudo",
            outcome=ElevationOutcome.SUCCESS,
            from_privileges=["uid:1000"],
            granted_privileges=["uid:0"],
            target_user="root",
            command=command,
            binary_path="/usr/bin/cat",
        ),
        collector=CollectorMetadata(
            collector_id="collector-01",
            collector_version="1.0.0",
            collector_type="linux_sudo",
            collected_at="2026-06-01T12:00:00Z",
        ),
        chain=ChainMetadata(
            stream_id="stream-prod-srv-01",
            seq=seq,
            hash_alg="sha256",
            prev_hash=prev_hash,
        ),
    )


def test_canonical_json_determinism_and_field_exclusion():
    """Verify that canonical JSON dumps are strictly deterministic and exclude mutable server fields."""
    event = create_sample_event()
    c1 = canonical_json_dumps(event)

    # Re-order dictionaries or alter non-hash server fields
    event.server_ingested_at = "2026-06-01T12:00:05Z"
    event.integrity_status = IntegrityStatus.VERIFIED
    event.worm_record_id = "worm-001"
    c2 = canonical_json_dumps(event)

    assert c1 == c2, "Canonical JSON must not change when server-side metadata fields are stamped"
    assert "server_ingested_at" not in c1
    assert "integrity_status" not in c1
    assert "worm_record_id" not in c1
    assert ": " not in c1
    assert ", " not in c1


def test_hash_calculation_and_verification():
    """Verify calculating hash and signing event."""
    event = create_sample_event()
    signed = sign_event(event)

    assert signed.chain.event_hash is not None
    assert len(signed.chain.event_hash) == 64
    assert verify_event_hash(signed) is True

    # Tampering check: modifying any payload field should fail verification
    signed.elevation.command = "/bin/bash"
    assert verify_event_hash(signed) is False


def test_chain_link_verification_lifecycle():
    """Test the complete verification states: initial_seed, verified, gap, mismatch, tampered history."""
    # 1. Seed event (seq 0)
    seed_event = create_sample_event(seq=0, prev_hash=GENESIS_HASH)
    sign_event(seed_event)
    assert verify_chain_link(seed_event, None) == IntegrityStatus.INITIAL_SEED

    # 2. Sequential valid event (seq 1)
    event1 = create_sample_event(seq=1, prev_hash=seed_event.chain.event_hash)
    sign_event(event1)
    assert verify_chain_link(event1, seed_event) == IntegrityStatus.VERIFIED

    # 3. Chain gap detected (seq 3 instead of seq 2)
    event3 = create_sample_event(seq=3, prev_hash=event1.chain.event_hash)
    sign_event(event3)
    assert verify_chain_link(event3, event1) == IntegrityStatus.CHAIN_GAP_DETECTED

    # 4. Tampered history (valid seq 2, but prev_hash doesn't match event1 hash)
    event2_tampered = create_sample_event(seq=2, prev_hash="a" * 64)
    sign_event(event2_tampered)
    assert verify_chain_link(event2_tampered, event1) == IntegrityStatus.TAMPERED_HISTORY

    # 5. Internal hash mismatch (event_hash corrupted)
    event1_corrupted = create_sample_event(seq=1, prev_hash=seed_event.chain.event_hash)
    sign_event(event1_corrupted)
    event1_corrupted.chain.event_hash = "deadbeef" * 8
    assert verify_chain_link(event1_corrupted, seed_event) == IntegrityStatus.HASH_MISMATCH


def test_linux_adapter_sudo_log_parsing():
    """Test Linux sudo log parser with successful, denied, and JIT events."""
    adapter = LinuxAuditAdapter(hostname="host1", host_id="hid1", stream_id="s1")

    # Success case
    line_ok = "Jul 14 10:15:32 host1 sudo:   alice : TTY=pts/1 ; PWD=/home/alice ; USER=root ; COMMAND=/usr/bin/cat /etc/shadow"
    ev_ok = adapter.parse_sudo_log(line_ok, seq=0, prev_hash=GENESIS_HASH)
    assert ev_ok is not None
    assert ev_ok.actor.id == "alice"
    assert ev_ok.actor.kind == ActorKind.PERSON
    assert ev_ok.elevation.outcome == ElevationOutcome.SUCCESS
    assert ev_ok.elevation.command == "/usr/bin/cat /etc/shadow"
    assert ev_ok.elevation.jit_grant_id is None

    # Denied / authentication failure
    line_denied = "Jul 14 10:16:05 host1 sudo:     bob : 1 incorrect password attempt ; TTY=pts/2 ; PWD=/home/bob ; USER=root ; COMMAND=/bin/bash"
    ev_denied = adapter.parse_sudo_log(line_denied, seq=1, prev_hash="abc")
    assert ev_denied is not None
    assert ev_denied.actor.id == "bob"
    assert ev_denied.elevation.outcome == ElevationOutcome.DENIED

    # JIT grant detection
    line_jit = "Jul 14 10:18:00 host1 sudo:   carol : TTY=pts/0 ; PWD=/home/carol ; USER=root ; COMMAND=/usr/bin/apt update JIT_ID=JIT-2026-4412"
    ev_jit = adapter.parse_sudo_log(line_jit, seq=2, prev_hash="def")
    assert ev_jit is not None
    assert ev_jit.elevation.jit_grant_id == "JIT-2026-4412"


def test_linux_adapter_auditd_record_parsing():
    """Test auditd USER_CMD parsing."""
    adapter = LinuxAuditAdapter(hostname="host1", host_id="hid1", stream_id="s1")
    record = 'type=USER_CMD msg=audit(1700000000.123:456): pid=1234 uid=1000 auid=1000 ses=2 msg=\'cwd="/home/alice" cmd="apt update" terminal=pts/0 res=success\''
    ev = adapter.parse_auditd_record(record, seq=0, prev_hash=GENESIS_HASH)
    assert ev is not None
    assert ev.actor.id == "uid:1000"
    assert ev.actor.kind == ActorKind.PERSON
    assert ev.elevation.command == "apt update"
    assert ev.elevation.outcome == ElevationOutcome.SUCCESS


def test_windows_adapter_parsing():
    """Test Windows 4672, 4688, and PowerShell 4104 parsers."""
    adapter = WindowsAuditAdapter(hostname="win-core-01", host_id="win-hid", stream_id="win-stream")

    # 4672 Special Privileges
    ev_4672 = adapter.parse_event_4672({
        "EventID": 4672,
        "EventData": {
            "SubjectUserName": "admin_jdoe",
            "SubjectDomainName": "CONTOSO",
            "SubjectLogonId": "0x3e7",
            "PrivilegeList": "SeDebugPrivilege\nSeImpersonatePrivilege\nSeSecurityPrivilege",
        }
    }, seq=0, prev_hash=GENESIS_HASH)
    assert ev_4672 is not None
    assert ev_4672.actor.name == "admin_jdoe"
    assert ev_4672.actor.kind == ActorKind.PERSON
    assert "SeDebugPrivilege" in ev_4672.elevation.granted_privileges
    assert ev_4672.elevation.outcome == ElevationOutcome.SUCCESS

    # 4688 Process Create Elevated
    ev_4688 = adapter.parse_event_4688({
        "EventID": 4688,
        "EventData": {
            "SubjectUserName": "admin_jdoe",
            "SubjectDomainName": "CONTOSO",
            "NewProcessName": "C:\\Windows\\System32\\cmd.exe",
            "CommandLine": "cmd.exe /c whoami /priv",
            "TokenElevationType": "%%1937",
            "MandatoryLabel": "MandatoryLabel\\High Mandatory Level",
        }
    }, seq=1, prev_hash="hash0")
    assert ev_4688 is not None
    assert ev_4688.elevation.outcome == ElevationOutcome.SUCCESS
    assert "TokenElevationTypeFull" in ev_4688.elevation.granted_privileges

    # PowerShell 4104 ScriptBlock with RunAs
    ev_ps = adapter.parse_powershell_4104({
        "EventID": 4104,
        "EventData": {
            "UserId": "CONTOSO\\analyst",
            "ScriptBlockText": "Start-Process powershell.exe -Verb RunAs",
        }
    }, seq=2, prev_hash="hash1")
    assert ev_ps is not None
    assert ev_ps.elevation.outcome == ElevationOutcome.SUCCESS
    assert "PowerShell:RunAsAdmin" in ev_ps.elevation.granted_privileges


def test_telemetry_forwarder_chaining_and_spool(tmp_path):
    """Test that TelemetryForwarder correctly assigns sequence numbers, chains hashes, and buffers locally."""
    state_file = tmp_path / "state.json"
    forwarder = TelemetryForwarder(
        endpoint_url="http://localhost:9999/test",
        stream_id="test-spool-stream",
        state_file_path=str(state_file),
    )

    ev1 = create_sample_event(command="cmd1")
    forwarder.enqueue(ev1)

    assert forwarder.current_seq == 0
    assert len(forwarder.spool) == 1
    queued1 = forwarder.spool[0]
    assert queued1.chain.seq == 0
    assert queued1.chain.prev_hash == GENESIS_HASH
    assert queued1.chain.event_hash is not None

    ev2 = create_sample_event(command="cmd2")
    forwarder.enqueue(ev2)
    assert forwarder.current_seq == 1
    assert len(forwarder.spool) == 2
    queued2 = forwarder.spool[1]
    assert queued2.chain.seq == 1
    assert queued2.chain.prev_hash == queued1.chain.event_hash

    # Verify state persistence on disk
    assert state_file.exists()
    restored_forwarder = TelemetryForwarder(
        endpoint_url="http://localhost:9999/test",
        stream_id="test-spool-stream",
        state_file_path=str(state_file),
    )
    assert restored_forwarder.current_seq == 1
    assert restored_forwarder.last_event_hash == queued2.chain.event_hash

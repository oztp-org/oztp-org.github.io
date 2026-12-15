"""
Audit Event Schema for NRZT Privilege Monitor.

Grounded in:
- OZTP No Root Zero Trust (NRZT) Principle: Never trust standing root; verify every elevation.
- Deterministic canonical JSON serialization and SHA-256 hash chaining.
- Multi-dimensional actor attribution: "person", "process", and "entity".
"""

from datetime import datetime, timezone
from enum import Enum
from typing import List, Optional, Dict, Any, Literal
from pydantic import BaseModel, Field


class ActorKind(str, Enum):
    PERSON = "person"
    PROCESS = "process"
    ENTITY = "entity"


GENESIS_HASH = "0" * 64


class Actor(BaseModel):
    kind: ActorKind = Field(
        ...,
        description="Actor classification: person (human operator), process (service daemon/script), entity (workload identity/cloud service principal)."
    )
    id: str = Field(..., description="Unique identifier of actor (e.g., username, uid, service account name, or client ID).")
    name: Optional[str] = Field(None, description="Human-readable name or label.")
    domain_or_org: Optional[str] = Field(None, description="Domain, directory, or tenant.")
    session_id: Optional[str] = Field(None, description="TTY, SSH session ID, or Windows Logon GUID.")


class HostMetadata(BaseModel):
    hostname: str = Field(..., description="Fully-qualified or local hostname.")
    host_id: str = Field(..., description="Unique machine ID (e.g., /etc/machine-id, BIOS UUID, Azure VM ID).")
    os_family: Literal["linux", "windows"] = Field(..., description="Operating system family.")
    os_version: Optional[str] = Field(None, description="Detailed OS distribution or build.")
    ip_address: Optional[str] = Field(None, description="Primary network IP address.")


class ElevationOutcome(str, Enum):
    SUCCESS = "success"
    DENIED = "denied"
    FAILED = "failed"


class ElevationDetails(BaseModel):
    mechanism: str = Field(
        ...,
        description="Privilege transition mechanism: sudo, su, setuid, polkit, runas, se_privilege, uac, scheduled_task, etc."
    )
    outcome: ElevationOutcome = Field(..., description="Outcome of elevation attempt: success, denied, failed.")
    from_privileges: List[str] = Field(
        default_factory=list,
        description="Privilege context prior to elevation (e.g. ['uid:1000', 'gid:1000', 'integrity:medium'])."
    )
    granted_privileges: List[str] = Field(
        default_factory=list,
        description="Privileges requested or granted (e.g. ['uid:0', 'cap_sys_admin', 'SeDebugPrivilege', 'BUILTIN\\Administrators'])."
    )
    target_user: Optional[str] = Field("root", description="Target identity (e.g., root, NT AUTHORITY\\SYSTEM, admin).")
    command: Optional[str] = Field(None, description="Target command, executable path, or script executed.")
    command_args: Optional[List[str]] = Field(default_factory=list, description="Command arguments passed.")
    binary_path: Optional[str] = Field(None, description="Absolute binary path of executable.")
    binary_hash: Optional[str] = Field(None, description="SHA-256 digest of executed binary if captured.")
    working_directory: Optional[str] = Field(None, description="Working directory of process.")
    jit_grant_id: Optional[str] = Field(None, description="Optional JIT (Just-In-Time) access ticket ID if authorized via ZSP.")
    ttl_seconds: Optional[int] = Field(None, description="Time-to-live in seconds for ephemeral privilege window.")


class CollectorMetadata(BaseModel):
    collector_id: str = Field(..., description="Unique ID of collector instance on host.")
    collector_version: str = Field("1.0.0", description="Privilege Monitor collector version.")
    collector_type: str = Field(
        ...,
        description="OS telemetry source: linux_auditd, linux_sudo, linux_ebpf, windows_security_event, windows_powershell, windows_etw."
    )
    collected_at: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(),
        description="ISO 8601 UTC timestamp when telemetry was captured by collector."
    )


class ChainMetadata(BaseModel):
    stream_id: str = Field(..., description="Unique stream identifier for this host/collector sequence.")
    seq: int = Field(..., ge=0, description="Strict monotonically increasing sequence number (0, 1, 2...).")
    hash_alg: Literal["sha256"] = Field("sha256", description="Cryptographic hash algorithm.")
    prev_hash: str = Field(
        ...,
        description="SHA-256 hex digest of previous event in stream (or 64 zeros for seq=0 seed)."
    )
    event_hash: Optional[str] = Field(
        None,
        description="SHA-256 digest over canonical JSON of this record (computed by hasher)."
    )


class IntegrityStatus(str, Enum):
    VERIFIED = "verified"
    INITIAL_SEED = "initial_seed"
    CHAIN_GAP_DETECTED = "chain_gap_detected"
    HASH_MISMATCH = "hash_mismatch"
    TAMPERED_HISTORY = "tampered_history"
    UNVERIFIED = "unverified"


class PrivilegeAuditEvent(BaseModel):
    """
    Immutable Privilege Audit Event record.
    Transmitted from Privilege Monitor to Control Platform WORM ingest endpoint.
    """
    event_id: str = Field(..., description="Globally unique UUIDv4 for this event.")
    actor: Actor
    host: HostMetadata
    elevation: ElevationDetails
    collector: CollectorMetadata
    chain: ChainMetadata
    raw_telemetry: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Raw OS log snippet/context for forensic auditing.")

    # Server-stamped fields (populated upon ingest by Control Platform, excluded from hash computation)
    integrity_status: Optional[IntegrityStatus] = Field(
        None,
        description="Integrity status assigned by Control Platform on ingest."
    )
    server_ingested_at: Optional[str] = Field(
        None,
        description="ISO 8601 UTC timestamp when record was locked into WORM storage."
    )
    worm_record_id: Optional[str] = Field(
        None,
        description="Append-only WORM datastore sequence/storage key."
    )

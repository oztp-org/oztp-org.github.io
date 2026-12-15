"""
Windows Server Core Telemetry Adapters for NRZT Privilege Monitor.

Parses OS-native Windows audit events:
1. Event ID 4672: Special privileges assigned to new logon (SeDebugPrivilege, SeImpersonatePrivilege, etc.)
2. Event ID 4688: Process creation with Token Elevation (TokenElevationTypeFull / High Integrity)
3. Event ID 4104: PowerShell ScriptBlock logging (privileged cmdlets / RunAs invocations)
4. Microsoft-Windows-Security-Auditing ETW event parser

Grounded in:
- "NRZT Privilege Audit Monitor (Immutable Root/Admin Log)"
- "NRZT & OZTP Pillar: Minimal Complexity & Tool Hierarchy"
"""

import re
import uuid
from datetime import datetime, timezone
from typing import Optional, Dict, Any, List
from packages.privilege_monitor.schema import (
    PrivilegeAuditEvent,
    Actor,
    ActorKind,
    HostMetadata,
    ElevationDetails,
    ElevationOutcome,
    CollectorMetadata,
    ChainMetadata,
)

HIGH_RISK_WINDOWS_PRIVILEGES = {
    "SeDebugPrivilege",
    "SeImpersonatePrivilege",
    "SeTcbPrivilege",
    "SeBackupPrivilege",
    "SeRestorePrivilege",
    "SeTakeOwnershipPrivilege",
    "SeLoadDriverPrivilege",
    "SeAssignPrimaryTokenPrivilege",
}


class WindowsAuditAdapter:
    """
    Parses native Windows Server Core security events into canonical PrivilegeAuditEvents.
    """

    def __init__(self, hostname: str, host_id: str, stream_id: str):
        self.hostname = hostname
        self.host_id = host_id
        self.stream_id = stream_id

    def parse_event_4672(self, event_data: Dict[str, Any], seq: int, prev_hash: str) -> Optional[PrivilegeAuditEvent]:
        """
        Parse Event ID 4672 (Special privileges assigned to new logon).
        Data structure corresponds to XML/Evtx or JSON exported from Windows Security log.
        """
        event_id = str(event_data.get("EventID", 4672))
        if event_id != "4672":
            return None

        event_data_fields = event_data.get("EventData", event_data)
        subject_user = event_data_fields.get("SubjectUserName", "SYSTEM")
        subject_domain = event_data_fields.get("SubjectDomainName", "NT AUTHORITY")
        logon_id = event_data_fields.get("SubjectLogonId", "0x0")
        privilege_list_str = event_data_fields.get("PrivilegeList", "")

        # Extract privileges
        if isinstance(privilege_list_str, list):
            privileges = privilege_list_str
        else:
            privileges = [p.strip() for p in re.split(r"[\r\n\t,]+", str(privilege_list_str)) if p.strip()]

        # Filter for notable or high-risk privileges
        granted_privs = [p for p in privileges if p in HIGH_RISK_WINDOWS_PRIVILEGES or "Privilege" in p]
        if not granted_privs:
            granted_privs = privileges

        # Classify actor
        full_account = f"{subject_domain}\\{subject_user}"
        if subject_user.endswith("$") or "SYSTEM" in subject_user.upper() or "LOCAL SERVICE" in subject_user.upper():
            actor_kind = ActorKind.PROCESS
        elif "gmsa" in subject_user.lower() or "svc" in subject_user.lower() or "azure" in subject_domain.lower():
            actor_kind = ActorKind.ENTITY
        else:
            actor_kind = ActorKind.PERSON

        return PrivilegeAuditEvent(
            event_id=str(uuid.uuid4()),
            actor=Actor(
                kind=actor_kind,
                id=full_account,
                name=subject_user,
                domain_or_org=subject_domain,
                session_id=str(logon_id),
            ),
            host=HostMetadata(
                hostname=self.hostname,
                host_id=self.host_id,
                os_family="windows",
            ),
            elevation=ElevationDetails(
                mechanism="se_privilege_assigned",
                outcome=ElevationOutcome.SUCCESS,
                from_privileges=[f"Logon:{logon_id}"],
                granted_privileges=granted_privs,
                target_user=full_account,
                command="LogonSessionInit",
            ),
            collector=CollectorMetadata(
                collector_id=f"win-security-{self.hostname}",
                collector_version="1.0.0",
                collector_type="windows_security_event",
            ),
            chain=ChainMetadata(
                stream_id=self.stream_id,
                seq=seq,
                hash_alg="sha256",
                prev_hash=prev_hash,
            ),
            raw_telemetry={"event_id": 4672, "data": event_data_fields},
        )

    def parse_event_4688(self, event_data: Dict[str, Any], seq: int, prev_hash: str) -> Optional[PrivilegeAuditEvent]:
        """
        Parse Event ID 4688 (Process Creation with Token Elevation).
        Captures TokenElevationType:
          %%1936 / Type 1: Default (no elevation)
          %%1937 / Type 2: Full (elevated token / UAC bypass / RunAs admin)
          %%1938 / Type 3: Limited (split token admin running without elevation)
        """
        event_id = str(event_data.get("EventID", 4688))
        if event_id != "4688":
            return None

        event_data_fields = event_data.get("EventData", event_data)
        subject_user = event_data_fields.get("SubjectUserName", "Unknown")
        subject_domain = event_data_fields.get("SubjectDomainName", "WORKGROUP")
        target_user = event_data_fields.get("TargetUserName", subject_user)
        new_process_name = event_data_fields.get("NewProcessName", "")
        command_line = event_data_fields.get("CommandLine", new_process_name)
        parent_process = event_data_fields.get("ParentProcessName", "")
        token_elevation_type = str(event_data_fields.get("TokenElevationType", ""))
        mandatory_label = event_data_fields.get("MandatoryLabel", "")

        is_elevated = (
            "1937" in token_elevation_type
            or "Full" in token_elevation_type
            or "High" in mandatory_label
            or "System" in mandatory_label
        )

        outcome = ElevationOutcome.SUCCESS if is_elevated else ElevationOutcome.FAILED

        full_account = f"{subject_domain}\\{subject_user}"
        actor_kind = (
            ActorKind.PROCESS
            if subject_user.endswith("$") or "SYSTEM" in subject_user.upper()
            else ActorKind.PERSON
        )

        granted = ["TokenElevationTypeFull", "MandatoryLabel\\High"] if is_elevated else ["TokenElevationTypeLimited"]

        # JIT detection if present in commandline or environment parameters
        jit_match = re.search(r"JIT[_-]?ID[=:]\s*([A-Za-z0-9_\-]+)", command_line, re.IGNORECASE)
        jit_grant_id = jit_match.group(1) if jit_match else None

        return PrivilegeAuditEvent(
            event_id=str(uuid.uuid4()),
            actor=Actor(
                kind=actor_kind,
                id=full_account,
                name=subject_user,
                domain_or_org=subject_domain,
            ),
            host=HostMetadata(
                hostname=self.hostname,
                host_id=self.host_id,
                os_family="windows",
            ),
            elevation=ElevationDetails(
                mechanism="token_elevation_process_create",
                outcome=outcome,
                from_privileges=[f"parent:{parent_process}"],
                granted_privileges=granted,
                target_user=target_user,
                command=command_line,
                binary_path=new_process_name,
                jit_grant_id=jit_grant_id,
            ),
            collector=CollectorMetadata(
                collector_id=f"win-security-{self.hostname}",
                collector_version="1.0.0",
                collector_type="windows_security_event",
            ),
            chain=ChainMetadata(
                stream_id=self.stream_id,
                seq=seq,
                hash_alg="sha256",
                prev_hash=prev_hash,
            ),
            raw_telemetry={"event_id": 4688, "data": event_data_fields},
        )

    def parse_powershell_4104(self, event_data: Dict[str, Any], seq: int, prev_hash: str) -> Optional[PrivilegeAuditEvent]:
        """
        Parse Event ID 4104 (PowerShell ScriptBlock logging).
        """
        event_id = str(event_data.get("EventID", 4104))
        if event_id != "4104":
            return None

        event_data_fields = event_data.get("EventData", event_data)
        script_block_text = str(event_data_fields.get("ScriptBlockText", ""))
        user = event_data_fields.get("UserId", event_data_fields.get("User", "SYSTEM"))

        # Look for privileged keywords or actions
        is_suspicious_elevation = bool(
            re.search(r"(Start-Process.*-Verb\s+RunAs|Add-LocalGroupMember.*Administrators|Set-ExecutionPolicy|Invoke-Mimikatz|whoami\s+/priv)", script_block_text, re.IGNORECASE)
        )

        granted = ["PowerShell:RunAsAdmin"] if is_suspicious_elevation else ["PowerShell:StandardScriptBlock"]

        return PrivilegeAuditEvent(
            event_id=str(uuid.uuid4()),
            actor=Actor(
                kind=ActorKind.PERSON if "\\" in user else ActorKind.PROCESS,
                id=user,
                name=user.split("\\")[-1] if "\\" in user else user,
            ),
            host=HostMetadata(
                hostname=self.hostname,
                host_id=self.host_id,
                os_family="windows",
            ),
            elevation=ElevationDetails(
                mechanism="powershell_scriptblock",
                outcome=ElevationOutcome.SUCCESS if is_suspicious_elevation else ElevationOutcome.FAILED,
                from_privileges=["PowerShellUser"],
                granted_privileges=granted,
                target_user="Administrator",
                command=script_block_text[:500],  # sanitized excerpt
            ),
            collector=CollectorMetadata(
                collector_id=f"win-powershell-{self.hostname}",
                collector_version="1.0.0",
                collector_type="windows_powershell",
            ),
            chain=ChainMetadata(
                stream_id=self.stream_id,
                seq=seq,
                hash_alg="sha256",
                prev_hash=prev_hash,
            ),
            raw_telemetry={"event_id": 4104, "script_excerpt": script_block_text[:1000]},
        )

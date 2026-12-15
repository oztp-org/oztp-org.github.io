"""
Linux Telemetry Adapters for NRZT Privilege Monitor.

Parses OS-native audit sources:
1. Linux auditd (USER_CMD, EXECVE, CRED_ACQ, SYSCALL)
2. sudo / PAM (/var/log/auth.log or journald)
3. eBPF tracepoints (commit_creds, capset) user-space ringbuffer adapter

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
    GENESIS_HASH,
)


class LinuxAuditAdapter:
    """
    Parses native Linux audit log streams into canonical PrivilegeAuditEvents.
    """

    def __init__(self, hostname: str, host_id: str, stream_id: str):
        self.hostname = hostname
        self.host_id = host_id
        self.stream_id = stream_id

    def parse_sudo_log(self, line: str, seq: int, prev_hash: str) -> Optional[PrivilegeAuditEvent]:
        """
        Parse standard sudo log line from auth.log / journalctl.
        Example:
        'Jul 14 10:15:32 web-01 sudo:   alice : TTY=pts/1 ; PWD=/home/alice ; USER=root ; COMMAND=/usr/bin/cat /etc/shadow'
        'Jul 14 10:16:05 web-01 sudo:     bob : 1 incorrect password attempt ; TTY=pts/2 ; PWD=/home/bob ; USER=root ; COMMAND=/bin/bash'
        """
        line = line.strip()
        if "sudo:" not in line:
            return None

        # Determine outcome
        outcome = ElevationOutcome.SUCCESS
        if "incorrect password" in line or "authentication failure" in line or "NOT in sudoers" in line:
            outcome = ElevationOutcome.DENIED
        elif "command not allowed" in line:
            outcome = ElevationOutcome.DENIED

        # Extract actor name (preceding the colon before TTY or error)
        match_actor = re.search(r"sudo:\s+([a-zA-Z0-9_\-\.]+)\s*:", line)
        actor_id = match_actor.group(1).strip() if match_actor else "unknown"

        # Extract fields like TTY, PWD, USER, COMMAND
        tty_match = re.search(r"TTY=([^\s;]+)", line)
        pwd_match = re.search(r"PWD=([^\s;]+)", line)
        user_match = re.search(r"USER=([^\s;]+)", line)
        cmd_match = re.search(r"COMMAND=(.*)$", line)

        tty = tty_match.group(1) if tty_match else None
        pwd = pwd_match.group(1) if pwd_match else None
        target_user = user_match.group(1) if user_match else "root"
        cmd = cmd_match.group(1).strip() if cmd_match else None

        # Check for JIT ticket in command or environment comments (e.g. JIT=JIT-2026-9812)
        jit_match = re.search(r"JIT[_-]?ID[=:]\s*([A-Za-z0-9_\-]+)", line, re.IGNORECASE)
        jit_grant_id = jit_match.group(1) if jit_match else None

        # Classify actor: TTY present -> person; otherwise process or entity
        actor_kind = ActorKind.PERSON if (tty and tty != "unknown" and "?" not in tty) else ActorKind.PROCESS

        binary_path = cmd.split()[0] if cmd else None

        return PrivilegeAuditEvent(
            event_id=str(uuid.uuid4()),
            actor=Actor(
                kind=actor_kind,
                id=actor_id,
                name=actor_id,
                session_id=tty,
            ),
            host=HostMetadata(
                hostname=self.hostname,
                host_id=self.host_id,
                os_family="linux",
            ),
            elevation=ElevationDetails(
                mechanism="sudo",
                outcome=outcome,
                from_privileges=[f"user:{actor_id}"],
                granted_privileges=[f"user:{target_user}"],
                target_user=target_user,
                command=cmd,
                command_args=cmd.split()[1:] if cmd else [],
                binary_path=binary_path,
                working_directory=pwd,
                jit_grant_id=jit_grant_id,
            ),
            collector=CollectorMetadata(
                collector_id=f"auditd-{self.hostname}",
                collector_version="1.0.0",
                collector_type="linux_sudo",
            ),
            chain=ChainMetadata(
                stream_id=self.stream_id,
                seq=seq,
                hash_alg="sha256",
                prev_hash=prev_hash,
            ),
            raw_telemetry={"line": line},
        )

    def parse_auditd_record(self, raw_record: str, seq: int, prev_hash: str) -> Optional[PrivilegeAuditEvent]:
        """
        Parse auditd record block (e.g. USER_CMD, EXECVE, or SYSCALL).
        Example USER_CMD:
        'type=USER_CMD msg=audit(1700000000.123:456): pid=1234 uid=1000 auid=1000 ses=2 msg=\'cwd="/home/alice" cmd="apt update" terminal=pts/0 res=success\''
        """
        if "type=USER_CMD" not in raw_record and "type=EXECVE" not in raw_record and "type=SYSCALL" not in raw_record:
            return None

        # Extract auid (audit user ID) and uid
        auid_match = re.search(r"\bauid=(\d+)", raw_record)
        uid_match = re.search(r"\buid=(\d+)", raw_record)
        pid_match = re.search(r"\bpid=(\d+)", raw_record)
        ses_match = re.search(r"\bses=(\d+)", raw_record)
        res_match = re.search(r"\bres=(\w+)", raw_record)

        auid = auid_match.group(1) if auid_match else "1000"
        uid = uid_match.group(1) if uid_match else "1000"
        pid = pid_match.group(1) if pid_match else "0"
        session_id = ses_match.group(1) if ses_match else None
        res_str = res_match.group(1) if res_match else "success"

        outcome = ElevationOutcome.SUCCESS if res_str.lower() in ("success", "1") else ElevationOutcome.DENIED

        # Extract cmd
        cmd_match = re.search(r'cmd=(?:"([^"]+)"|\'([^\']+)\'|([^\s\']+))', raw_record)
        cmd = None
        if cmd_match:
            cmd = cmd_match.group(1) or cmd_match.group(2) or cmd_match.group(3)

        cwd_match = re.search(r'cwd=(?:"([^"]+)"|([^\s\']+))', raw_record)
        cwd = cwd_match.group(1) or cwd_match.group(2) if cwd_match else None

        actor_kind = ActorKind.PERSON if auid not in ("0", "4294967295") else ActorKind.PROCESS

        binary_path = cmd.split()[0] if cmd else None

        return PrivilegeAuditEvent(
            event_id=str(uuid.uuid4()),
            actor=Actor(
                kind=actor_kind,
                id=f"uid:{auid}",
                session_id=session_id,
            ),
            host=HostMetadata(
                hostname=self.hostname,
                host_id=self.host_id,
                os_family="linux",
            ),
            elevation=ElevationDetails(
                mechanism="auditd_user_cmd",
                outcome=outcome,
                from_privileges=[f"uid:{auid}"],
                granted_privileges=["uid:0", "cap_sys_admin"],
                target_user="root",
                command=cmd,
                command_args=cmd.split()[1:] if cmd else [],
                binary_path=binary_path,
                working_directory=cwd,
            ),
            collector=CollectorMetadata(
                collector_id=f"auditd-{self.hostname}",
                collector_version="1.0.0",
                collector_type="linux_auditd",
            ),
            chain=ChainMetadata(
                stream_id=self.stream_id,
                seq=seq,
                hash_alg="sha256",
                prev_hash=prev_hash,
            ),
            raw_telemetry={"record": raw_record, "pid": pid},
        )

    def parse_ebpf_ringbuffer_event(self, event_dict: Dict[str, Any], seq: int, prev_hash: str) -> PrivilegeAuditEvent:
        """
        Parse structured user-space telemetry from unprivileged eBPF ringbuffer probe
        tracking kernel privilege transition syscalls (e.g., capset, setuid, commit_creds).
        """
        actor_kind_val = event_dict.get("actor_kind", "process")
        actor_kind = ActorKind(actor_kind_val) if actor_kind_val in ("person", "process", "entity") else ActorKind.PROCESS

        outcome_val = event_dict.get("outcome", "success")
        outcome = ElevationOutcome(outcome_val) if outcome_val in ("success", "denied", "failed") else ElevationOutcome.SUCCESS

        return PrivilegeAuditEvent(
            event_id=str(uuid.uuid4()),
            actor=Actor(
                kind=actor_kind,
                id=str(event_dict.get("actor_id", "service-daemon")),
                name=event_dict.get("actor_name"),
                session_id=event_dict.get("session_id"),
            ),
            host=HostMetadata(
                hostname=self.hostname,
                host_id=self.host_id,
                os_family="linux",
            ),
            elevation=ElevationDetails(
                mechanism=event_dict.get("mechanism", "ebpf_probe_capset"),
                outcome=outcome,
                from_privileges=event_dict.get("from_privileges", ["uid:1000"]),
                granted_privileges=event_dict.get("granted_privileges", ["cap_sys_admin"]),
                target_user=event_dict.get("target_user", "root"),
                command=event_dict.get("command"),
                binary_path=event_dict.get("binary_path"),
                jit_grant_id=event_dict.get("jit_grant_id"),
                ttl_seconds=event_dict.get("ttl_seconds"),
            ),
            collector=CollectorMetadata(
                collector_id=f"ebpf-{self.hostname}",
                collector_version="1.0.0",
                collector_type="linux_ebpf",
            ),
            chain=ChainMetadata(
                stream_id=self.stream_id,
                seq=seq,
                hash_alg="sha256",
                prev_hash=prev_hash,
            ),
            raw_telemetry=event_dict.get("raw_telemetry", {}),
        )

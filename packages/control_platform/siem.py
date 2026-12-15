"""
SIEM Alerting Engine and JSON Webhook Forwarder for Control Platform.

Grounded in:
- "OZTP Top 10 Controls: Ransomware Kill Chain Defense"
- "NRZT Privilege Audit Monitor (Immutable Root/Admin Log)"
- Configurable rule evaluation and immediate structured JSON alerting for suspicious privilege transitions.
"""

import logging
import os
import time
import uuid
from collections import defaultdict, deque
from datetime import datetime, timezone
from enum import Enum
from typing import List, Optional, Dict, Any, Callable
import httpx
from pydantic import BaseModel, Field

from packages.privilege_monitor.schema import (
    PrivilegeAuditEvent,
    IntegrityStatus,
    ElevationOutcome,
    ActorKind,
)

logger = logging.getLogger("control_platform.siem")


class AlertSeverity(str, Enum):
    INFO = "INFO"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class SiemAlert(BaseModel):
    alert_id: str = Field(default_factory=lambda: f"alert-{uuid.uuid4().hex[:10]}")
    rule_id: str
    title: str
    severity: AlertSeverity
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    event_id: str
    stream_id: str
    integrity_status: IntegrityStatus
    actor: Dict[str, Any]
    host: Dict[str, Any]
    elevation_summary: Dict[str, Any]
    indicators: List[str]
    raw_event: Optional[Dict[str, Any]] = None


class SiemAlertEngine:
    """
    Evaluates privilege events against NRZT detection rules and dispatches alerts to SIEM.
    """

    def __init__(
        self,
        siem_endpoint_url: Optional[str] = None,
        siem_api_key: Optional[str] = None,
        repeated_failure_threshold: int = 3,
        failure_window_seconds: int = 300,
    ):
        self.siem_endpoint_url = siem_endpoint_url
        self.siem_api_key = siem_api_key
        self.repeated_failure_threshold = repeated_failure_threshold
        self.failure_window_seconds = failure_window_seconds

        # Sliding window tracker for repeated denied attempts: (host_id, actor_id) -> deque of timestamps
        self._denied_attempts: Dict[tuple[str, str], deque[float]] = defaultdict(deque)

        # In-memory alert sink (useful for testing or local dashboard feeds)
        self.generated_alerts: List[SiemAlert] = []

    def evaluate_event(self, event: PrivilegeAuditEvent) -> List[SiemAlert]:
        """
        Evaluate a single audit event against all NRZT security rules.
        Returns a list of triggered SiemAlert instances.
        """
        alerts: List[SiemAlert] = []

        # Rule 1: Chain Integrity Anomaly (Tamper / Gap / Hash mismatch)
        if event.integrity_status in (
            IntegrityStatus.HASH_MISMATCH,
            IntegrityStatus.TAMPERED_HISTORY,
            IntegrityStatus.CHAIN_GAP_DETECTED,
        ):
            severity = (
                AlertSeverity.CRITICAL
                if event.integrity_status in (IntegrityStatus.HASH_MISMATCH, IntegrityStatus.TAMPERED_HISTORY)
                else AlertSeverity.HIGH
            )
            alerts.append(
                SiemAlert(
                    rule_id="RULE-NRZT-001-INTEGRITY-ANOMALY",
                    title=f"Cryptographic Chain Anomaly Detected: {event.integrity_status.value}",
                    severity=severity,
                    event_id=event.event_id,
                    stream_id=event.chain.stream_id,
                    integrity_status=event.integrity_status,
                    actor=event.actor.model_dump(),
                    host=event.host.model_dump(),
                    elevation_summary={
                        "mechanism": event.elevation.mechanism,
                        "command": event.elevation.command,
                    },
                    indicators=[
                        f"Integrity status tagged as {event.integrity_status.value}",
                        f"Sequence: {event.chain.seq}",
                        f"Previous hash: {event.chain.prev_hash[:16]}...",
                    ],
                    raw_event=event.model_dump(),
                )
            )

        # Rule 2: Elevation Without JIT Grant (Standing Root / Unregistered elevation)
        if (
            event.elevation.outcome == ElevationOutcome.SUCCESS
            and not event.elevation.jit_grant_id
            and (
                "root" in str(event.elevation.target_user).lower()
                or "uid:0" in event.elevation.granted_privileges
                or any("admin" in str(p).lower() for p in event.elevation.granted_privileges)
                or any("TokenElevationTypeFull" in str(p) for p in event.elevation.granted_privileges)
            )
        ):
            alerts.append(
                SiemAlert(
                    rule_id="RULE-NRZT-002-NO-JIT-GRANT",
                    title="Privilege Elevation Without Valid JIT Grant (Standing Privilege)",
                    severity=AlertSeverity.HIGH,
                    event_id=event.event_id,
                    stream_id=event.chain.stream_id,
                    integrity_status=event.integrity_status or IntegrityStatus.UNVERIFIED,
                    actor=event.actor.model_dump(),
                    host=event.host.model_dump(),
                    elevation_summary={
                        "mechanism": event.elevation.mechanism,
                        "command": event.elevation.command,
                        "granted_privileges": event.elevation.granted_privileges,
                    },
                    indicators=[
                        "Elevation succeeded without associated jit_grant_id",
                        f"Target user: {event.elevation.target_user}",
                        f"Command: {event.elevation.command}",
                    ],
                    raw_event=event.model_dump(),
                )
            )

        # Rule 3: Unexpected Binary Path or Suspicious Capability
        suspicious_paths = ["/tmp/", "/dev/shm/", "/var/tmp/", "\\Temp\\", "\\AppData\\Local\\Temp"]
        suspicious_caps = ["cap_sys_admin", "cap_sys_ptrace", "SeDebugPrivilege", "SeImpersonatePrivilege", "PowerShell:RunAsAdmin"]

        binary_or_cmd = (event.elevation.binary_path or event.elevation.command or "").lower()
        matched_paths = [p for p in suspicious_paths if p.lower() in binary_or_cmd]
        matched_caps = [c for c in suspicious_caps if c in event.elevation.granted_privileges]

        if matched_paths or matched_caps:
            indicators = []
            if matched_paths:
                indicators.append(f"Execution from high-risk temporary path: {matched_paths}")
            if matched_caps:
                indicators.append(f"Excessive capability or privilege requested: {matched_caps}")

            alerts.append(
                SiemAlert(
                    rule_id="RULE-NRZT-003-SUSPICIOUS-EXECUTION",
                    title="Suspicious Binary Path or High-Risk Privilege Transition",
                    severity=AlertSeverity.CRITICAL if matched_paths else AlertSeverity.HIGH,
                    event_id=event.event_id,
                    stream_id=event.chain.stream_id,
                    integrity_status=event.integrity_status or IntegrityStatus.UNVERIFIED,
                    actor=event.actor.model_dump(),
                    host=event.host.model_dump(),
                    elevation_summary={
                        "command": event.elevation.command,
                        "binary_path": event.elevation.binary_path,
                        "granted_privileges": event.elevation.granted_privileges,
                    },
                    indicators=indicators,
                    raw_event=event.model_dump(),
                )
            )

        # Rule 4: Denied or Repeated Escalation Attempts
        if event.elevation.outcome in (ElevationOutcome.DENIED, ElevationOutcome.FAILED):
            tracker_key = (event.host.host_id, event.actor.id)
            now = time.time()
            queue = self._denied_attempts[tracker_key]

            # Prune old attempts
            while queue and queue[0] < now - self.failure_window_seconds:
                queue.popleft()

            queue.append(now)

            if len(queue) >= self.repeated_failure_threshold:
                alerts.append(
                    SiemAlert(
                        rule_id="RULE-NRZT-004-REPEATED-DENIED-ESCALATIONS",
                        title=f"Repeated Denied Privilege Escalation Attempts ({len(queue)} in {self.failure_window_seconds}s)",
                        severity=AlertSeverity.HIGH,
                        event_id=event.event_id,
                        stream_id=event.chain.stream_id,
                        integrity_status=event.integrity_status or IntegrityStatus.UNVERIFIED,
                        actor=event.actor.model_dump(),
                        host=event.host.model_dump(),
                        elevation_summary={
                            "mechanism": event.elevation.mechanism,
                            "command": event.elevation.command,
                            "outcome": event.elevation.outcome.value,
                        },
                        indicators=[
                            f"{len(queue)} failed/denied privilege escalations recorded within window",
                            f"Most recent command: {event.elevation.command}",
                        ],
                        raw_event=event.model_dump(),
                    )
                )

        # Record generated alerts locally
        for a in alerts:
            self.generated_alerts.append(a)
            self._dispatch_to_siem(a)

        return alerts

    def _dispatch_to_siem(self, alert: SiemAlert) -> None:
        """
        Deliver structured JSON alert over HTTP POST to the external SIEM endpoint.
        """
        if not self.siem_endpoint_url:
            logger.debug(f"SIEM endpoint not configured. Stored alert {alert.alert_id} locally.")
            return

        headers = {"Content-Type": "application/json"}
        if self.siem_api_key:
            headers["Authorization"] = f"Bearer {self.siem_api_key}"

        try:
            with httpx.Client(timeout=5.0) as client:
                res = client.post(self.siem_endpoint_url, json=alert.model_dump(), headers=headers)
                if res.status_code >= 400:
                    logger.warning(f"SIEM endpoint responded with error: {res.status_code} - {res.text}")
                else:
                    logger.info(f"Dispatched alert {alert.alert_id} ({alert.rule_id}) to SIEM.")
        except Exception as e:
            logger.error(f"Failed to transmit alert {alert.alert_id} to SIEM ({self.siem_endpoint_url}): {e}")

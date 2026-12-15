"""
Privilege Monitor Telemetry Forwarder.

Grounded in:
- "NRZT Privilege Audit Monitor (Immutable Root/Admin Log)"
- "NRZT & OZTP Pillar: Minimal Complexity & Tool Hierarchy"
- Ship JSON over HTTPS with mutual TLS (mTLS) and scoped write-only credentials.
- Resilient offline spooling buffer for disconnected or degraded network scenarios.
"""

import json
import logging
import os
from collections import deque
from pathlib import Path
from typing import Optional, Dict, Any, List
import httpx

from packages.privilege_monitor.schema import PrivilegeAuditEvent
from packages.privilege_monitor.hasher import sign_event, GENESIS_HASH

logger = logging.getLogger("privilege_monitor.forwarder")


class TelemetryForwarder:
    """
    Cryptographically signs, locally buffers, and forwards audit events to the
    Control Platform WORM ingest endpoint over HTTPS with optional mTLS and write-only tokens.
    """

    def __init__(
        self,
        endpoint_url: str,
        stream_id: str,
        auth_token: Optional[str] = None,
        client_cert_path: Optional[str] = None,
        client_key_path: Optional[str] = None,
        ca_cert_path: Optional[str] = None,
        state_file_path: Optional[str] = None,
        max_spool_size: int = 10000,
        verify_ssl: bool = True,
    ):
        self.endpoint_url = endpoint_url
        self.stream_id = stream_id
        self.auth_token = auth_token
        self.client_cert_path = client_cert_path
        self.client_key_path = client_key_path
        self.ca_cert_path = ca_cert_path
        self.state_file_path = state_file_path or f".stream_state_{stream_id}.json"
        self.max_spool_size = max_spool_size
        self.verify_ssl = verify_ssl

        # In-memory buffer for offline resilience
        self.spool: deque[PrivilegeAuditEvent] = deque(maxlen=max_spool_size)

        # Initialize sequence and prev_hash from local state file
        self.current_seq, self.last_event_hash = self._load_stream_state()

    def _load_stream_state(self) -> tuple[int, str]:
        """Load the last sequence number and hash for continuity across restarts."""
        state_path = Path(self.state_file_path)
        if state_path.exists():
            try:
                data = json.loads(state_path.read_text(encoding="utf-8"))
                return int(data.get("seq", -1)), str(data.get("event_hash", GENESIS_HASH))
            except Exception as e:
                logger.warning(f"Failed to read stream state file: {e}. Starting fresh seed.")
        return -1, GENESIS_HASH

    def _save_stream_state(self, seq: int, event_hash: str) -> None:
        """Persist current stream state to disk."""
        state_path = Path(self.state_file_path)
        try:
            state_path.parent.mkdir(parents=True, exist_ok=True)
            state_path.write_text(
                json.dumps({"stream_id": self.stream_id, "seq": seq, "event_hash": event_hash}, indent=2),
                encoding="utf-8"
            )
        except Exception as e:
            logger.error(f"Failed to persist stream state: {e}")

    def prepare_and_chain_event(self, event: PrivilegeAuditEvent) -> PrivilegeAuditEvent:
        """
        Assign next sequence number, link previous hash, compute canonical SHA-256 event hash,
        and update local chain state.
        """
        next_seq = self.current_seq + 1
        event.chain.seq = next_seq
        event.chain.stream_id = self.stream_id
        event.chain.prev_hash = self.last_event_hash

        # Cryptographically sign (calculate canonical hash)
        signed_event = sign_event(event)

        # Update local stream state
        self.current_seq = next_seq
        self.last_event_hash = signed_event.chain.event_hash
        self._save_stream_state(self.current_seq, self.last_event_hash)

        return signed_event

    def enqueue(self, event: PrivilegeAuditEvent) -> None:
        """Add an event to the outbound spool."""
        signed = self.prepare_and_chain_event(event)
        self.spool.append(signed)

    def _build_client(self) -> httpx.Client:
        """Construct httpx client with optional mTLS and custom CA configuration."""
        cert = None
        if self.client_cert_path and self.client_key_path:
            cert = (self.client_cert_path, self.client_key_path)
        elif self.client_cert_path:
            cert = self.client_cert_path

        verify = self.ca_cert_path if self.ca_cert_path else self.verify_ssl
        return httpx.Client(cert=cert, verify=verify, timeout=10.0)

    def flush_spool(self) -> int:
        """
        Attempt to deliver all buffered events to the Control Platform in chronological order.
        Returns number of events successfully transmitted.
        """
        if not self.spool:
            return 0

        headers = {"Content-Type": "application/json"}
        if self.auth_token:
            # Scoped write-only authorization header
            headers["Authorization"] = f"Bearer {self.auth_token}"
            headers["X-Audit-Token"] = self.auth_token

        sent_count = 0
        try:
            with self._build_client() as client:
                while self.spool:
                    candidate = self.spool[0]
                    payload = candidate.model_dump()

                    response = client.post(
                        self.endpoint_url,
                        json=payload,
                        headers=headers,
                    )

                    if response.status_code in (200, 201, 202):
                        self.spool.popleft()
                        sent_count += 1
                    else:
                        logger.warning(
                            f"Control Platform rejected event {candidate.event_id}: "
                            f"HTTP {response.status_code} - {response.text}"
                        )
                        break
        except Exception as e:
            logger.warning(f"Connection failure while flushing spool to {self.endpoint_url}: {e}")

        return sent_count

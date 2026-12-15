"""
Privilege Monitor Agent Daemon / CLI Runner.

Lightweight, OS-native collector daemon that monitors privilege transitions,
constructs the cryptographic SHA-256 hash chain, and ships events to the Control Platform.
"""

import argparse
import logging
import os
import sys
import time
from typing import Optional

from packages.privilege_monitor.adapters.linux import LinuxAuditAdapter
from packages.privilege_monitor.adapters.windows import WindowsAuditAdapter
from packages.privilege_monitor.forwarder import TelemetryForwarder
from packages.privilege_monitor.schema import GENESIS_HASH

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("privilege_monitor.agent")


def main():
    parser = argparse.ArgumentParser(description="OZTP NRZT Privilege Monitor Agent")
    parser.add_argument("--endpoint", default=os.getenv("OZTP_CONTROL_PLATFORM_URL", "http://localhost:8081/api/v1/audit/ingest"), help="Control Platform WORM ingest endpoint URL")
    parser.add_argument("--stream-id", default=os.getenv("OZTP_STREAM_ID", "stream_default_node"), help="Unique stream identifier for this host")
    parser.add_argument("--auth-token", default=os.getenv("OZTP_WRITE_ONLY_TOKEN", "mock-scoped-token-12345"), help="Write-only scoped API token")
    parser.add_argument("--cert", default=os.getenv("OZTP_CLIENT_CERT_PATH"), help="Path to mTLS client certificate")
    parser.add_argument("--key", default=os.getenv("OZTP_CLIENT_KEY_PATH"), help="Path to mTLS client private key")
    parser.add_argument("--ca", default=os.getenv("OZTP_CA_CERT_PATH"), help="Path to CA certificate for mTLS verification")
    parser.add_argument("--os", choices=["linux", "windows"], default=os.getenv("OZTP_OS_FAMILY", "linux"), help="OS family")

    args = parser.parse_args()

    logger.info(f"Starting OZTP NRZT Privilege Monitor on {args.stream_id} ({args.os})")
    logger.info(f"Targeting Control Platform ingest: {args.endpoint}")

    forwarder = TelemetryForwarder(
        endpoint_url=args.endpoint,
        stream_id=args.stream_id,
        auth_token=args.auth_token,
        client_cert_path=args.cert,
        client_key_path=args.key,
        ca_cert_path=args.ca,
        verify_ssl=False if "localhost" in args.endpoint or "127.0.0.1" in args.endpoint else True,
    )

    logger.info(f"Initialized stream state: last_seq={forwarder.current_seq}, last_hash={forwarder.last_event_hash[:16]}...")
    logger.info("Privilege Monitor daemon ready and waiting for OS telemetry.")


if __name__ == "__main__":
    main()

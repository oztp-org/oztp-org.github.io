# OZTP NRZT Privilege Monitor & Control Platform

This directory contains the implementations for the **No Root Zero Trust (NRZT) Privilege Monitor** and the **Control Platform WORM Audit Ingestion Engine**.

---

## Directory Structure

```
packages/
├── privilege_monitor/          # Lightweight Endpoint Daemon (Collector / Forwarder)
│   ├── schema.py               # Canonical PrivilegeAuditEvent Pydantic models
│   ├── hasher.py               # Deterministic canonical JSON & SHA-256 hash chaining
│   ├── forwarder.py            # Resilient spooling forwarder with HTTPS/mTLS
│   ├── agent.py                # Privilege Monitor CLI / Daemon runner
│   └── adapters/
│       ├── linux.py            # Linux auditd (USER_CMD/EXECVE), sudo, and eBPF parsers
│       └── windows.py          # Windows Events 4672, 4688, PowerShell 4104 parsers
│
└── control_platform/           # Central Control Plane API & Audit View
    ├── storage.py              # Append-only WORM SQLite ledger datastore
    ├── siem.py                 # NRZT detection rules & structured JSON SIEM forwarder
    ├── main.py                 # FastAPI application (WORM ingest, verify, Zeta hook)
    └── static/
        └── index.html          # Interactive Audit Dashboard UI with Zeta Analysis
```

---

## Quickstart & Local Testing

### 1. Run All Tests
```bash
python3 -m pytest tests/
```
Output verifies:
- Deterministic canonical JSON serialization excluding server-side stamps
- SHA-256 chain continuity and tamper detection (gaps, mismatch, tampered history)
- Linux (`sudo`, `auditd`, `eBPF`) and Windows (`4672`, `4688`, `4104`) log parsing
- SIEM alerting rules (missing JIT, execution from `/tmp`, repeated denied escalations)
- Control Platform WORM ingestion and Agent Zeta triage hook

### 2. Start the Control Platform
```bash
export OZTP_WRITE_TOKEN="mock-scoped-token-12345"
export OZTP_WORM_DB_PATH="oztp_worm_audit.db"
uvicorn packages.control_platform.main:app --host 0.0.0.0 --port 8081
```
Open your browser to:
- **Audit Web UI:** [http://localhost:8081/audit](http://localhost:8081/audit)
- **Health Check:** [http://localhost:8081/healthz](http://localhost:8081/healthz)

### 3. Start the Privilege Monitor (Endpoint Collector)
```bash
export OZTP_CONTROL_PLATFORM_URL="http://localhost:8081/api/v1/audit/ingest"
export OZTP_STREAM_ID="stream_dev_node_01"
export OZTP_WRITE_ONLY_TOKEN="mock-scoped-token-12345"
python3 -m packages.privilege_monitor.agent
```

### 4. Interactive Simulation & Verification
From the Web UI at `http://localhost:8081/audit`:
1. Click **+ Simulate JIT Elevation** to witness a normal authorized elevation with `verified` integrity.
2. Click **+ Simulate Standing Root** to trigger `RULE-NRZT-002-NO-JIT-GRANT` and see immediate SIEM alert generation.
3. Click **+ Simulate Chain Gap** to test out-of-order sequence detection (`chain_gap_detected`).
4. Click **Proof** on any event to inspect the deterministic canonical JSON excerpt and cryptographic hash derivation.
5. Click **Analyze with Zeta** to view contextual Zero Trust AI triage (summary, benign vs. suspicious indicators, recommended defensive steps).

---

## Transport & True WORM Enforcement

- **Transport Security:** In production, ship telemetry over HTTPS with mutual TLS (mTLS) client certificates. The Control Platform enforces write-only scoped credentials for ingest (`POST /api/v1/audit/ingest`).
- **WORM Guarantees:** True WORM immutability comes from centralized, write-only ingestion and retention policies outside the endpoint host—local superusers hold zero deletion or modification rights over the remote sink.

---
title: NRZT Privilege Monitor — Immutable Root/Admin Log & WORM Audit
description: Lightweight, OS-native privilege elevation monitor utilizing SHA-256 hash chaining, mTLS forwarder to WORM storage, SIEM alerting, and Agent Zeta security analysis.
---

# No Root Zero Trust (NRZT) Privilege Monitor

*Part of the Open Zero Trust Project (OZTP) — Control #3 & Control #9 Architecture.*

---

## Executive Summary & Core Philosophy

In traditional enterprise environments, administrative privilege remains the single greatest Single Point of Failure (SPOF). When an adversary acquires root (`uid 0`) or `NT AUTHORITY\SYSTEM`, their first action is log suppression: terminating endpoint logging daemons, modifying audit rules, or wiping log directories (`> /var/log/syslog`).

The **NRZT Privilege Monitor** operationalizes the core doctrine of **No Root Zero Trust**:
1. **No Standing Administrative Privilege:** Every administrative action must be explicit, ephemeral, and attributable to a person, process, or entity with an optional Just-In-Time (JIT) ticket.
2. **Minimal Complexity & Tool Hierarchy:** Rely strictly on OS-native auditing subsystems (Linux `auditd`, `sudo`, eBPF; Windows Server Core Security Events `4672`/`4688`, PowerShell ScriptBlock `4104`) rather than proprietary, privileged, third-party user-space agents that inflate the kernel attack surface.
3. **External Tamper-Resistant Immutability:** Privilege elevation events are cryptographically sealed via deterministic canonical JSON SHA-256 hash chaining (`seq` + `prev_hash` &rarr; `event_hash`) and transmitted asynchronously over mTLS with write-only credentials to an external append-only Write-Once-Read-Many (WORM) ledger outside the reach of local superusers.

```
+----------------------------------------------------------------------------------------------------+
|                               NRZT PRIVILEGE AUDIT ARCHITECTURE                                    |
+----------------------------------------------------------------------------------------------------+
|  OS-Native Telemetry Sources                 Cryptographic Hash Chaining        External Sink      |
|  - Linux: auditd, sudo, eBPF                 - Deterministic Canonical JSON      - Append-Only     |
|  - Windows: 4672, 4688, PowerShell           - SHA-256 (seq + prev_hash)           WORM Ledger     |
|                                                                                                    |
|    [ OS Kernel / Subsystem ]                      [ Privilege Monitor ]       [ Control Platform ] |
|               |                                             |                          |           |
|        Privilege Event  ─────────────────────────────► Ingest & Seal                   |           |
|                                                       seq: N                           |           |
|                                                       prev_hash: H(N-1)                |           |
|                                                       event_hash: H(N)                 |           |
|                                                             │                          |           |
|                                                             └─── HTTPS / mTLS ────────►│ Verify    |
|                                                                  (Write-Only Token)    │ Hash Link |
|                                                                                        ├──────────► SIEM Webhook
|                                                                                        │ (Alert on Gap / Mismatch)
|                                                                                        └──────────► Agent Zeta
|                                                                                          (Ad-Hoc Zero Trust Triage)
+----------------------------------------------------------------------------------------------------+
```

---

## Goals & Non-Goals

### Goals
- **Detect Privilege Transitions:** Instantly detect when a person, process, or entity gains or attempts to gain elevated/root/admin privileges.
- **Tamper-Evident Hash Chaining:** Generate a continuous SHA-256 cryptographic hash chain on the endpoint that exposes any deleted, modified, or reordered records upon ingestion.
- **WORM Ledger Ingestion:** Receive and persist records to an append-only store with immutable integrity tagging (`verified`, `initial_seed`, `chain_gap_detected`, `hash_mismatch`, `tampered_history`).
- **SIEM Anomaly Alerting:** Emit immediate structured JSON webhook alerts to enterprise SIEMs for standing privilege violations, chain gaps, or execution from suspicious paths.
- **Agent Zeta AI Triage:** Provide an on-demand, non-destructive Zero Trust analysis hook providing defenders with contextual explanations, benign vs. suspicious indicators, and containment guidance.

### Non-Goals
- **Not an Endpoint Detection & Response (EDR):** No heavy kernel filter drivers, no in-line process blocking or quarantine logic that introduces host instability.
- **No Blockchain Overhead:** No distributed consensus algorithms, proof-of-work/stake, or peer-to-peer token gossip. Integrity is achieved with deterministic linear SHA-256 chaining and centralized append-only WORM storage outside the host.
- **No Destructive Autonomous AI:** Agent Zeta acts strictly as an advisory analyst. It never executes autonomous remediation or destructive commands.

---

## Canonical Event Schema

Every event is modeled with multi-dimensional actor attribution, host metadata, elevation specifics, collector tracking, and chain metadata.

```json
{
  "event_id": "c1f721eb-324e-4b40-9a3b-285628172901",
  "actor": {
    "kind": "person",
    "id": "alice_admin",
    "name": "Alice Admin",
    "domain_or_org": "CONTOSO",
    "session_id": "pts/0"
  },
  "host": {
    "hostname": "prod-app-01",
    "host_id": "9a12e847-b829-4d66-a361-9c873f1d8204",
    "os_family": "linux",
    "os_version": "Ubuntu 24.04 LTS",
    "ip_address": "10.0.4.12"
  },
  "elevation": {
    "mechanism": "sudo",
    "outcome": "success",
    "from_privileges": ["uid:1001", "gid:1001"],
    "granted_privileges": ["uid:0", "cap_sys_admin"],
    "target_user": "root",
    "command": "systemctl restart nginx",
    "binary_path": "/usr/bin/systemctl",
    "jit_grant_id": "JIT-2026-9812",
    "ttl_seconds": 1800
  },
  "collector": {
    "collector_id": "pm-prod-app-01",
    "collector_version": "1.0.0",
    "collector_type": "linux_sudo",
    "collected_at": "2026-12-15T18:30:00Z"
  },
  "chain": {
    "stream_id": "stream_prod_app_01",
    "seq": 142,
    "hash_alg": "sha256",
    "prev_hash": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "event_hash": "7f83b1657ff1fc53b92dc18148a1d65dfc2d4b1fa3d677284addd200126d9069"
  }
}
```

### Actor Kind Attribution
- `person`: Human operator executing commands via interactive TTY, SSH, or desktop logon.
- `process`: Local service, cron job, or automation daemon running under system credentials.
- `entity`: Cloud workload identity, Managed Identity, or API service principal.

---

## Cryptographic Hash Chaining & Integrity Tagging

### Deterministic Canonical Serialization (RFC 8785)
To ensure identical hash outputs regardless of JSON key ordering or whitespace:
1. All dictionary keys are sorted recursively (`sort_keys=True`).
2. Minimal compact separators are enforced (`separators=(',', ':')`).
3. UTF-8 byte encoding is enforced.
4. Server-mutable fields are strictly excluded from the canonical digest: `event_hash`, `server_ingested_at`, `integrity_status`, and `worm_record_id`.

### Hash Calculation
$$ \text{Event Hash}_N = \text{SHA-256}(\text{CanonicalJSON}(\text{Event}_N \setminus \{\text{event\_hash}\})) $$
Where $\text{Event}_N$ includes `seq: N` and `prev_hash: Event Hash}_{N-1}$. For the genesis event ($N=0$), `prev_hash` is initialized to $64$ zeros (`0000...0000`).

### Ingestion Integrity Statuses
The Control Platform assigns an explicit integrity tag upon ingest:
- `verified`: Hash recalculation succeeds, $seq = last\_seq + 1$, and $prev\_hash = last\_hash$.
- `initial_seed`: Valid genesis record ($seq = 0$) initializing a new host stream.
- `chain_gap_detected`: Sequence anomaly ($seq > last\_seq + 1$). Indicates dropped packets or local log truncation.
- `hash_mismatch`: Canonical recalculation differs from claimed `event_hash`. Indicates in-flight or post-creation payload tampering.
- `tampered_history`: Sequence is sequential, but `prev_hash` fails to match the prior recorded hash. Indicates unauthorized database edits or branch divergence.

---

## SIEM Alerting Rules

Incoming events are evaluated against automated rules and immediately forwarded to the configured SIEM webhook:

| Rule ID | Name | Severity | Condition |
| :--- | :--- | :--- | :--- |
| `RULE-NRZT-001` | **Integrity Anomaly** | `CRITICAL` | `integrity_status` is `hash_mismatch`, `tampered_history`, or `chain_gap_detected`. |
| `RULE-NRZT-002` | **Missing JIT Grant** | `HIGH` | Successful elevation to root/admin without an associated `jit_grant_id` (Standing Root). |
| `RULE-NRZT-003` | **Suspicious Binary Path** | `CRITICAL` | Execution from `/tmp/`, `/dev/shm/`, or requested privileges include `cap_sys_ptrace` or `SeDebugPrivilege`. |
| `RULE-NRZT-004` | **Repeated Denied Attempts** | `HIGH` | Exceeding 3 failed/denied privilege elevation attempts within 5 minutes. |

---

## Agent Zeta Zero Trust Security Triage

The Control Platform embeds an on-demand hook to **Agent Zeta** (`POST /api/v1/audit/records/{id}/analyze-zeta`). 

When an analyst clicks **"Analyze with Zeta"** in the Audit UI:
1. **Context Sanitization:** Raw credentials, tokens, and authorization headers are scrubbed from telemetry context.
2. **Advisory Prompting:** The sanitized context is dispatched to the Agent Zeta LLM service.
3. **Structured Defensive Output:**
   - **Summary of Occurrence:** Clear human-readable synopsis.
   - **Benign vs. Suspicious Indicators:** Objective side-by-side risk factors.
   - **Recommended Defensive Steps:** Actionable incident response guidance (e.g., revoking session tokens, locking accounts, auditing `-e 2` audit rules) with strict guardrails prohibiting destructive automated execution.

---

## Reference Credits & Doctrine

Grounded in OZTP foundational doctrines:
- **"NRZT Privilege Audit Monitor (Immutable Root/Admin Log)"**: OS-native Linux auditd/eBPF/sudo and Windows Server Core Security/PowerShell/ETW audit sources, SHA-256 hash chaining, and mTLS shipping to an append-only/WORM sink.
- **"NRZT & OZTP Pillar: Minimal Complexity & Tool Hierarchy"**: Prefer OS-native controls first, unprivileged user-space tools second, and avoid privileged/kernel agents unless explicitly justified.
- **"OZTP Top 10 Controls: Ransomware Kill Chain Defense"**: Privilege containment, anti-tamper telemetry, and rapid forensic visibility.

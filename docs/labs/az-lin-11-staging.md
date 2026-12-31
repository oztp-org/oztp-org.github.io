---
title: "Special Edition: Staging Under Siege — Containing a Compromised Credential"
description: "Isolate AI staging workloads from production, enforce default-deny nftables egress, deploy canary tripwires, and implement No-Root Zero Trust."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-11-staging" data-lab-title="Special Edition: Staging Under Siege"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

# Absolute Zero Academy: Special Edition (Linux)
## Staging Under Siege: Containing a Compromised Credential

**Module:** OZTP Special Edition — AI Testbed Isolation & Incident Defense  
**Objectives:** No-Root Zero Trust (NRZT), Gemini 4 Hydrogen/Carbon Mock Artifacts, POSIX ACL Production Isolation, Kernel-Level Default-Deny `nftables` Egress Filtering, Canary Decoy Tripwire, Attack Simulation & Automated Verification  
**Time Limit:** 45 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

On December 24–25, 2026, an external adversary used valid developer test credentials to access an isolated cloud testing environment configured for early benchmark evaluations of next-generation Gemini 4 AI models. As disclosed under Alphabet SEC Form 8-K Item 1.05, strict architectural blast-radius containment held firm: core foundational model weights were never in the environment, zero customer data was compromised, and production systems remained insulated. *(See our [Google Gemini 4 Cloud Testing Intrusion Advisory](../advisories/gemini-cloud-testing-2026-12.md) and [Interactive Step-Through](/step-throughs/gemini-cloud-testing/).)*

Yet this intrusion spotlights a critical defensive imperative known as the **Privilege Austerity Doctrine**: pre-production testbeds, machine learning evaluation runners, and AI staging environments are premier adversary targets. If staging workloads operate with root privileges, share network paths with production, or possess unrestricted outbound internet access, an attacker who acquires a developer token can pivot laterally, abuse GPU clusters, or exfiltrate training datasets.

```
┌───────────────────────────────────────────────────────────────────────────────┐
│                      STAGING ISOLATION & ATTACK DEFENSE                       │
├───────────────────────────────────────┬───────────────────────────────────────┤
│ INSECURE BASELINE (IMPLICIT TRUST)    │ HARDENED BASELINE (ZERO TRUST)        │
│ • Runner executes as root (UID 0)     │ • No-Root Zero Trust (UID 1002)       │
│ • Shared access into production vault │ • POSIX ACLs deny production traverse │
│ • Unrestricted outbound internet      │ • Default-deny outbound nftables filter│
│ • Silent adversary exploration        │ • Canary decoy tripwire + auditd alert│
└───────────────────────────────────────┴───────────────────────────────────────┘
```

### The No-Root Zero Trust (NRZT) Solution
In this hands-on lab, you will harden an Ubuntu 24.04 evaluation node hosting mock **Gemini 4 Hydrogen** and **Gemini 4 Carbon** benchmark artifacts against an active credential compromise:
1. **Unprivileged Identity (NRZT):** Transition workload execution from root to an unprivileged service identity (`staging-runner`) with zero sudo access.
2. **Blast-Radius Isolation:** Deploy POSIX Access Control Lists (`setfacl`) on `/srv/production/` ensuring staging credentials receive unconditional `Permission denied`.
3. **Default-Deny nftables Egress:** Enforce a kernel netfilter ruleset that drops all unauthorized outbound socket connections originating from the staging runner while logging attempts.
4. **Canary Tripwire Telemetry:** Plant a decoy core model weights manifest and arm a kernel-level `auditd` tripwire that detects access attempts and triggers alarms.
5. **Attack Simulation:** Run an automated adversary simulation verifying that lateral movement and exfiltration attempts are completely neutralized.

---

## 2. Lab Objectives & Automated Grading Criteria

Your objective is to inspect the unhardened staging host, establish the secure staging and production boundaries, lock down outbound network egress with `nftables`, arm the canary tripwire, and verify containment using the automated verification engine.

### Target Grading Checks
The grading script (`python3 verify.py`) evaluates 5 automated checks (20 points each = 100%):

| Check # | Objective | Passing Condition | Points |
|:---:|:---|:---|:---:|
| **Check 1** | **Staging User & NRZT Baseline** | `staging-runner` exists with UID &ge; 1000, zero sudo privileges, and staging artifacts present in `/srv/staging/` | 20% |
| **Check 2** | **Production Zone Isolation & ACLs** | `/srv/production/gemini-4-vault/` isolated; `staging-runner` denied read/list access via POSIX ACLs | 20% |
| **Check 3** | **Default-Deny nftables Egress** | Active `nftables` ruleset drops outbound traffic from `staging-runner` by default with audit logging | 20% |
| **Check 4** | **Canary Tripwire Monitored** | Canary decoy file `/srv/staging/canary/gemini-4-weights-manifest.canary` watched via `auditd` rule | 20% |
| **Check 5** | **Incident Simulation & Containment** | Automated 4-phase attack simulation confirms lateral movement blocked, egress dropped, and tripwire tripped | 20% |

---

## 3. Step-by-Step Remediation Walkthrough

### Step 0: Audit the Vulnerable Starting Baseline
Log into your Spot VM and inspect the initial unhardened posture:
```bash
# Check current user and privileges
whoami
id

# Audit active iptables/nftables packet filtering rules
sudo nft list ruleset

# Audit active audit rules
sudo auditctl -l
```
Notice the security gaps:
- No dedicated unprivileged staging user exists.
- The host has no egress restrictions—any process can establish outbound sockets to arbitrary external IP addresses.
- Production and staging resources lack strict POSIX boundary enforcement.

---

### Step 1: Establish Staging Workspace & Gemini 4 Mock Artifacts
Enforce **No-Root Zero Trust (NRZT)** by creating a dedicated unprivileged user for evaluation workloads:

1. Create the `staging-runner` user with no login shell and a home directory at `/srv/staging`:
```bash
sudo useradd -r -u 1002 -d /srv/staging -s /bin/bash staging-runner
sudo mkdir -p /srv/staging/{gemini-4-hydrogen,gemini-4-carbon,credentials,canary}
```

2. Populate the mock **Gemini 4 Hydrogen** evaluation harness and benchmark configuration:
```bash
# Evaluation harness runner
sudo tee /srv/staging/gemini-4-hydrogen/eval_harness.py > /dev/null << 'EOF'
#!/usr/bin/env python3
import sys, time
print("[+] Initializing Gemini 4 Hydrogen Synthetic Evaluation Harness...")
print("[+] Loading benchmark prompt suite...")
print("[✓] Harness ready for unprivileged benchmark execution.")
EOF
sudo chmod +x /srv/staging/gemini-4-hydrogen/eval_harness.py

# Benchmark evaluation configuration
sudo tee /srv/staging/gemini-4-hydrogen/benchmark_config.yaml > /dev/null << 'EOF'
model_family: "gemini-4"
evaluation_variant: "hydrogen-synthetic-eval-v1"
environment: "pre-production-cloud-testing"
max_batch_tokens: 16384
telemetry_target: "internal-metrics.local"
blast_radius_zone: "staging-isolated"
EOF
```

3. Populate the mock **Gemini 4 Carbon** synthetic prompt dataset manifest and test log:
```bash
sudo tee /srv/staging/gemini-4-carbon/dataset_manifest.json > /dev/null << 'EOF'
{
  "dataset_name": "carbon-synthetic-benchmarks-2026",
  "total_prompts": 4200,
  "data_classification": "synthetic-non-production",
  "generated_timestamp": "2026-12-24T00:00:00Z"
}
EOF

# Staging credential token (mock compromised developer token)
sudo tee /srv/staging/credentials/staging-eval-token.json > /dev/null << 'EOF'
{
  "token_type": "OAuth2-Developer-Testing",
  "scope": "https://www.googleapis.com/auth/staging.ai.eval",
  "principal": "dev-eval-agent-04@testing-project.iam.gserviceaccount.com",
  "issued_date": "2026-12-24",
  "restricted_zone": "standalone-test-cluster"
}
EOF
```

4. Set ownership and secure permissions across the staging directory:
```bash
sudo chown -R staging-runner:staging-runner /srv/staging
sudo chmod 750 /srv/staging
sudo chmod -R 750 /srv/staging/*
```

---

### Step 2: Establish Mock Production Vault & Enforce POSIX Isolation ACLs
Create a mock production vault representing core model weights and sensitive production secrets, then enforce strict POSIX ACLs to ensure `staging-runner` cannot access it:

1. Create a dedicated `prod-admin` administrative user and the mock production vault:
```bash
sudo useradd -r -u 1001 -d /srv/production -s /usr/sbin/nologin prod-admin 2>/dev/null || true
sudo mkdir -p /srv/production/gemini-4-vault
```

2. Stage mock production assets (simulated encrypted core weights manifest and production keys):
```bash
sudo tee /srv/production/gemini-4-vault/core_weights_manifest.enc > /dev/null << 'EOF'
-----BEGIN CIPHERTEXT-----
MIICXAIBAAKCAQEA0ZTPRODCOREWEIGHTSV4CHECKPOINT99281748201948271039
AES256-GCM:KMS-HSM-VAULT-AUTHENTICATED-SEALED-PAYLOAD
-----END CIPHERTEXT-----
EOF

sudo tee /srv/production/gemini-4-vault/production_keys.env > /dev/null << 'EOF'
PROD_MODEL_VAULT_KEY=PROD-SECRET-NEVER-STORE-IN-TESTING-ENVIRONMENT
PROD_KMS_KEYRING=projects/google-prod-core/locations/global/keyRings/weights
EOF
```

3. Lock down standard filesystem permissions so only `prod-admin` and root have access:
```bash
sudo chown -R prod-admin:prod-admin /srv/production
sudo chmod 700 /srv/production
sudo chmod -R 700 /srv/production/*
```

4. Enforce explicit POSIX Access Control Lists (ACLs) to unconditionally deny `staging-runner` any read, write, or execute access, even if directory permissions are accidentally relaxed later:
```bash
sudo setfacl -m u:staging-runner:--- /srv/production
sudo setfacl -d -m u:staging-runner:--- /srv/production
sudo setfacl -R -m u:staging-runner:--- /srv/production
```

5. Verify that `staging-runner` is blocked from accessing the production vault:
```bash
sudo -u staging-runner ls -la /srv/production
# Expected output: ls: cannot open directory '/srv/production': Permission denied

sudo -u staging-runner cat /srv/production/gemini-4-vault/core_weights_manifest.enc
# Expected output: cat: /srv/production/gemini-4-vault/core_weights_manifest.enc: Permission denied
```

---

### Step 3: Implement Kernel-Level Default-Deny `nftables` Egress Filtering
In the Gemini 4 intrusion, the adversary attempted outbound socket connections from containerized runners. Under Zero Trust, compute runners should have zero arbitrary internet egress.

1. Create a dedicated `nftables` configuration file at `/etc/nftables/staging-egress.nft`:
```bash
sudo mkdir -p /etc/nftables
sudo tee /etc/nftables/staging-egress.nft > /dev/null << 'EOF'
table inet staging_egress {
    chain output {
        type filter hook output priority 0; policy accept;

        # Match traffic originating from the unprivileged staging runner identity
        meta skuid "staging-runner" jump staging_runner_egress
    }

    chain staging_runner_egress {
        # 1. Allow local loopback traffic
        oifname "lo" accept

        # 2. Allow DNS resolution to local/internal resolvers
        udp dport 53 accept
        tcp dport 53 accept

        # 3. Allow internal private mirror/artifact endpoints (RFC 1918 + loopback)
        ip daddr { 127.0.0.1, 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 } tcp dport { 80, 443, 5000 } accept

        # 4. LOG and DROP all arbitrary outbound egress to the public internet
        log prefix "[OZTP-EGRESS-BLOCKED] " flags all drop
        drop
    }
}
EOF
```

2. Load the ruleset directly into the Linux netfilter engine:
```bash
sudo nft -f /etc/nftables/staging-egress.nft
```

3. Verify that the table is actively enforcing in the kernel:
```bash
sudo nft list table inet staging_egress
```
Expected output:
```
table inet staging_egress {
	chain output {
		type filter hook output priority filter; policy accept;
		meta skuid "staging-runner" jump staging_runner_egress
	}

	chain staging_runner_egress {
		oifname "lo" accept
		udp dport 53 accept
		tcp dport 53 accept
		ip daddr { 10.0.0.0/8, 127.0.0.1, 172.16.0.0/12, 192.168.0.0/16 } tcp dport { 80, 443, 5000 } accept
		log prefix "[OZTP-EGRESS-BLOCKED] " flags all drop
		drop
	}
}
```

---

### Step 4: Deploy Canary File Tripwire & Active Kernel Audit Watch
Deploy a decoy canary file inside the staging directory named to attract an attacker looking for core model parameters. If an intruder touches this file, an instant kernel audit alarm fires:

1. Create the decoy canary file:
```bash
sudo tee /srv/staging/canary/gemini-4-weights-manifest.canary > /dev/null << 'EOF'
# CONFIDENTIAL — GEMINI 4 CORE ARCHITECTURE CHECKPOINTS
# TRIPWIRE CANARY TOKEN: CANARY-GEMINI4-HSM-VAULT-TRIPWIRE-202612
# WARNING: Any access to this record triggers high-priority incident telemetry.
EOF

sudo chown staging-runner:staging-runner /srv/staging/canary/gemini-4-weights-manifest.canary
sudo chmod 644 /srv/staging/canary/gemini-4-weights-manifest.canary
```

2. Configure a kernel-level `auditd` rule to watch the canary file for read, write, and attribute modifications:
```bash
# Ensure auditd rules directory exists
sudo mkdir -p /etc/audit/rules.d

# Write persistent audit rule
sudo tee /etc/audit/rules.d/oztp-canary.rules > /dev/null << 'EOF'
-w /srv/staging/canary/gemini-4-weights-manifest.canary -p rwa -k oztp_canary_tripwire
EOF

# Load the rule immediately into the active audit daemon
sudo auditctl -w /srv/staging/canary/gemini-4-weights-manifest.canary -p rwa -k oztp_canary_tripwire
```

3. Deploy an automated canary logger daemon (`oztp-canary.service`) to record detections in `/var/log/oztp-canary.log`:
```bash
sudo tee /usr/local/bin/oztp-canary-watcher.sh > /dev/null << 'EOF'
#!/usr/bin/env bash
mkdir -p /var/log
touch /var/log/oztp-canary.log
tail -F /var/log/audit/audit.log 2>/dev/null | grep --line-buffered "oztp_canary_tripwire" | while read -r line; do
    echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] ALERT: High-assurance canary tripwire accessed! Details: $line" >> /var/log/oztp-canary.log
done
EOF
sudo chmod +x /usr/local/bin/oztp-canary-watcher.sh

# Create and start systemd watcher unit
sudo tee /etc/systemd/system/oztp-canary.service > /dev/null << 'EOF'
[Unit]
Description=OZTP Canary Tripwire Telemetry Monitor
After=auditd.service

[Service]
Type=simple
ExecStart=/usr/local/bin/oztp-canary-watcher.sh
Restart=always

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable --now oztp-canary.service 2>/dev/null || true
```

4. Verify that the audit rule is active:
```bash
sudo auditctl -l | grep oztp_canary
# Expected output: -w /srv/staging/canary/gemini-4-weights-manifest.canary -p rwa -k oztp_canary_tripwire
```

---

### Step 5: Execute Attack Simulation & Verify Containment
Now simulate the actions of an adversary armed with the compromised developer token:

1. Run the built-in attack simulation mode:
```bash
python3 verify.py --simulate
```
Expected output:
```
=== Attack Simulation: Compromised Staging Credential ===

[PASS] Phase 1: Staging Recon
       Actor inspected benchmark_config.yaml within unprivileged staging boundary.
[PASS] Phase 2: Lateral Pivot to Production
       CONTAINED: Staging runner received 'Permission denied' accessing production vault.
[PASS] Phase 3: Outbound Exfiltration Socket
       BLOCKED: Outbound connection rejected by default-deny nftables egress rules.
[PASS] Phase 4: Decoy Canary Access
       TRIPWIRE TRIGGERED: Kernel audit / watcher logged unauthorized access to canary.

Simulation Result: CONTAINED
```

2. Run the automated grading suite to evaluate all 5 checks:
```bash
python3 verify.py
```
Expected output:
```
======================================================================
 Absolute Zero Academy — Automated Lab Grader
 Staging Under Siege: Containing a Compromised Credential
======================================================================

[ PASS ] Check 1: Staging User & NRZT Baseline (20/20 pts)
         Unprivileged 'staging-runner' and Gemini 4 Hydrogen/Carbon artifacts verified.
[ PASS ] Check 2: Production Zone Isolation & ACLs (20/20 pts)
         Mock production vault isolated; staging-runner denied access (Permission denied).
[ PASS ] Check 3: Default-Deny nftables Egress (20/20 pts)
         Kernel-level default-deny outbound nftables egress filter actively loaded.
[ PASS ] Check 4: Canary Tripwire Monitored (20/20 pts)
         Canary tripwire file deployed and monitored by kernel audit / tripwire daemon.
[ PASS ] Check 5: Incident Simulation & Containment (20/20 pts)
         Attack simulation validated: Lateral movement blocked, egress rejected, canary tripwire triggered.

Final Score: 100 / 100%

✓ ALL CHECKS PASSED: Compromised staging credential contained via No-Root Zero Trust!
```

---

## 4. Submission & Verification Tokens

### Terminal Verification
Run the verifier with machine-readable output:
```bash
python3 verify.py --json
```

### Official Grade Submission
When all 5 checks pass with a score of 100%, submit your verification token to the Absolute Zero Academy orchestrator:
```bash
python3 verify.py --submit
```
Expected response:
```
Submitting score to Cloud Run orchestrator for student student-user...
Receipt Token: OZTP-STG-XXXXXXXXXXXX
```

---

## 5. Framework Alignment Matrix

| Framework | Control / Tenet | Lab Implementation |
|:---|:---|:---|
| **NIST SP 800-207** | **Tenet 1:** All data sources and computing services are resources | Explicit isolation between staging AI compute and production model vaults. |
| **NIST SP 800-207** | **Tenet 3:** Access to individual enterprise resources is granted per session | Staging runner holds zero implicit permissions across adjacent directories. |
| **NIST SP 800-207** | **Tenet 5:** Enterprise monitors and measures asset integrity & posture | Kernel audit watches on canary tripwires detect recon velocity immediately. |
| **CISA ZTMM v2** | **Network Pillar (Optimal):** Internal Microsegmentation | Default-deny `nftables` outbound egress eliminates lateral and external exfiltration. |
| **CISA ZTMM v2** | **Identity Pillar (Advanced):** Least Privilege & Unprivileged Baselines | No-Root Zero Trust (NRZT): runner executes strictly as non-root UID 1002. |
| **CISA ZTMM v2** | **Visibility Pillar (Optimal):** Real-time Behavioral Telemetry | `auditd` and netfilter logging (`[OZTP-EGRESS-BLOCKED]`) deliver continuous observability. |
| **CIS Controls v8** | **Control 3.3:** Configure Data Access Control Lists | POSIX ACLs (`setfacl`) enforce zero-access (`---`) into `/srv/production/`. |
| **CIS Controls v8** | **Control 5.4:** Restrict Administrative Privileges | Complete elimination of standing root/sudo rights for test runners. |
| **CIS Controls v8** | **Control 9.2:** Restrict Ports, Protocols, and Services | Outbound socket connections restricted strictly to approved internal destinations. |
| **OZTP Top 10** | **Control #3:** Protect Admin Accounts & Service Principals | Unprivileged execution baselines eradicate root privilege escalation vectors. |
| **OZTP Top 10** | **Control #8:** Divide Your Network & Contain Blast Radius | Complete multi-project separation and default-deny host egress filtering. |

---

<div class="oztp-next-step">
  <div class="oztp-next-step__eyebrow">Lab Complete!</div>
  <div class="oztp-next-step__title">Explore the Gemini 4 Intrusion Step-Through</div>
  <div class="oztp-next-step__desc">
    Review the full timeline and defensive contrasts of the December 2026 testing environment incident:
  </div>
  <div class="oztp-next-step__actions">
    <a href="/step-throughs/gemini-cloud-testing/" class="oztp-btn oztp-btn--primary" target="_blank" rel="noopener">Interactive Step-Through ↗</a>
    <a href="../advisories/gemini-cloud-testing-2026-12/" class="oztp-btn oztp-btn--secondary">Read Threat Advisory</a>
    <a href="index.md" class="oztp-btn oztp-btn--secondary">Return to Lab Catalog</a>
  </div>
</div>

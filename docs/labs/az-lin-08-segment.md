---
title: "Control #8: Segment Networks & Restrict Lateral Movement (OS-Native UFW) — Hands-On Linux Lab"
description: "Build host microsegmentation using UFW and nftables with a Default-Deny ingress posture, isolating sensitive internal services."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-08-segment" data-lab-title="Control #8: Network Microsegmentation"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

# Absolute Zero Academy: Control #8 (Linux)
## Segment Networks & Restrict Lateral Movement (OS-Native UFW & Host Microsegmentation)

**Module:** OZTP Top 10 — Control #8  
**Objectives:** OS-Native Host Microsegmentation, Default-Deny Ingress Architecture, Unrestricted Lateral Movement Mitigation, UFW / nftables Policy Enforcement, Sensitive Internal Service Isolation, Security Event Logging, No-Root Zero Trust Architecture  
**Time Limit:** 45 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

In traditional perimeter-focused architectures, once an attacker compromises an edge node or gains internal network presence, internal networks remain flat and unrestricted. An adversary can pivot across internal workloads, scan private subnets, probe unauthenticated microservice endpoints, and compromise critical databases with zero friction.

### The Third-Party Firewall Agent Trap
Enterprises frequently attempt to solve internal segmentation by deploying proprietary host firewall and EDR agents. This introduces critical Zero Trust liabilities:
1. **Unrestricted Kernel Space Execution:** Proprietary packet filtering drivers and kernel modules operate with unconstrained privileges, frequently inducing kernel panics and systemic cluster downtime.
2. **Monolithic Attack Surface:** Proprietary agent management planes communicate over continuous control channels, creating centralized command-and-control pivot points for supply-chain adversaries.
3. **Complex Policy Drift:** Proprietary agents override native OS networking pipelines, obscuring netfilter rules and creating invisible policy gaps.

### The No-Root Zero Trust Solution
The Open Zero Trust Project enforces **OS-Native Host Microsegmentation**:
- Rely exclusively on upstream Linux kernel packet filtering engines (`nftables` and `ufw`).
- Enforce strict **Default-Deny Ingress** on every single workload regardless of network placement.
- Restrict sensitive internal service ports (e.g., metrics, management interfaces, administrative debuggers) strictly to loopback (`127.0.0.1`) or explicitly verified subnets.
- Activate native kernel firewall logging (`LOGLEVEL=medium` / `low`) to feed centralized SIEM pipelines without external privileged daemons.

---

## 2. Lab Objectives & Automated Grading Criteria

Your objective is to inspect an unsegmented, overly permissive host and enforce microsegmentation rules.

### Target Grading Checks
The grading script (`python3 verify.py`) evaluates 5 automated checks:
1. **UFW Firewall Service Active:** Confirms the UFW firewall is active and enforcing rules.
2. **Default Incoming Policy Deny:** Confirms default incoming policy is hardened to `deny` or `reject` (`Default: deny (incoming)`).
3. **SSH Access Preserved:** Confirms port `22/tcp` or OpenSSH is explicitly allowed to maintain remote management access.
4. **Sensitive Ports Restricted:** Confirms high-risk ports (`9090` and `8080`) are **NOT** open to `Anywhere` (`0.0.0.0/0`). Internal telemetry on port 9090 must either be blocked or scoped strictly to localhost (`127.0.0.1`).
5. **Firewall Logging Enabled:** Confirms firewall audit logging is active (`on`, `low`, `medium`, or `high`).

---

## 3. Step-by-Step Remediation Walkthrough

### Step 1: Audit Active Network Sockets & Attack Surface
Inspect active listening ports and identify unsegmented background services:
```bash
sudo ss -tulnp
```
Observe that an unauthenticated internal telemetry daemon (`oztp-internal-metrics`) is listening across all network interfaces on `0.0.0.0:9090`.

Next, audit the current host firewall posture:
```bash
sudo ufw status verbose
```
Notice the critical security gaps:
- `Default: allow (incoming)` — The host operates as a flat network open to lateral movement.
- `Logging: off` — Dropped and allowed packets generate zero audit telemetry.
- Ports `8080/tcp` and `9090/tcp` have unrestricted `ALLOW IN Anywhere` rules.

---

### Step 2: Preserve Administrative SSH Access First
Before switching the default policy to deny, ensure port `22/tcp` is explicitly permitted to prevent locking out management sessions:
```bash
sudo ufw allow 22/tcp comment "OZTP Management SSH"
```

---

### Step 3: Enforce Default-Deny Ingress Microsegmentation
Flip the default ingress policy to reject all inbound network connections unless explicitly whitelisted:
```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
```

---

### Step 4: Remove Unrestricted High-Risk Ingress Rules
Eliminate wide-open ingress rules for ports `8080/tcp` and `9090/tcp`:
```bash
sudo ufw delete allow 8080/tcp
sudo ufw delete allow 9090/tcp
```
Verify the rules are removed by checking numbered status:
```bash
sudo ufw status numbered
```

---

### Step 5: Microsegment Internal Service to Localhost (Loopback)
If the internal metrics collector on port 9090 must be scraped locally, explicitly restrict ingress to the loopback interface or `127.0.0.1`:
```bash
sudo ufw allow from 127.0.0.1 to any port 9090 proto tcp comment "Internal Metrics Scraper Only"
```
*Note: Any external source attempting to reach port 9090 or 8080 will now be dropped by default.*

---

### Step 6: Enable Security Event Logging
Enable UFW audit logging so dropped connections and connection attempts are recorded in `/var/log/ufw.log` and systemd journal:
```bash
sudo ufw logging medium
```

---

### Step 7: Enforce Ruleset & Run Verification
Re-enable UFW to apply the hardened ruleset:
```bash
sudo ufw --force enable
```

Review the final active configuration:
```bash
sudo ufw status verbose
```
Expected output:
```
Status: active
Logging: on (medium)
Default: deny (incoming), allow (outgoing), disabled (routed)
New profiles: skip

To                         Action      From
--                         ------      ----
22/tcp                     ALLOW IN    Anywhere
9090/tcp                   ALLOW IN    127.0.0.1
```

Run the automated verification script:
```bash
python3 verify.py
```
Or for clean JSON output:
```bash
python3 verify.py --json
```

All 5 checks must display `[ PASS ]` with an overall score of `100%`.

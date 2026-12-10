---
title: "Control #9: Collect & Protect Tamper-Resistant Audit Logs (auditd & journald) — Hands-On Linux Lab"
description: "Configure kernel-level auditing with auditd to track sensitive file watches, privileged executions, and enforce audit rule immutability (-e 2)."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-09-audit" data-lab-title="Control #9: Auditd & Tamper-Resistant Logging"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

# Absolute Zero Academy: Control #9 (Linux)
## Collect & Protect Tamper-Resistant Audit Logs (OS-Native auditd & Persistent journald)

**Module:** OZTP Top 10 — Control #9  
**Objectives:** OS-Native Linux Kernel Auditing (`auditd`), Persistent Sealed System Logging (`systemd-journald`), Kernel File Watches (`/etc/passwd`, `/etc/shadow`, `/etc/sudoers`, `/etc/sudoers.d`), Privileged Execution Tracking (`execve`), Kernel Audit Immutability (`-e 2`), Forensic Querying (`ausearch`, `auditctl`, `journalctl`), No-Root Zero Trust Architecture  
**Time Limit:** 45 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

In conventional enterprise infrastructure, security telemetry depends heavily on proprietary user-space agents (EDR, SIEM forwarders, and host logging daemons). When an adversary achieves initial root access or compromises administrative credentials, their immediate priority is log tampering: killing logging daemons, zeroing log files (`> /var/log/syslog`), or unloading security agents.

### The Third-Party Agent Fallacy
Relying on proprietary monitoring agents introduces acute vulnerabilities:
1. **User-Space Fragility:** Any process running in user space—regardless of privileges—can be terminated (`kill -9`), uninstalled, or starved of CPU by an attacker with root access.
2. **Volatile In-Memory Logging:** Systems configured with volatile or unsealed journal storage lose critical forensic traces across reboots or ungraceful power cuts.
3. **Privileged Tampering of Rules:** Without cryptographic or kernel-enforced immutability, even active audit frameworks allow attackers to run `auditctl -D` to wipe all rules before conducting lateral movement.

### The No-Root Zero Trust Solution
The Open Zero Trust Project enforces **OS-Native Kernel Audit Immutability**:
- **Kernel-Level Event Interception (`auditd`):** Linux kernel audit hooks intercept system calls directly in kernel space before user-space processes can manipulate records.
- **Persistent Sealed Journal (`systemd-journald`):** Ensure journald stores audit records on disk in `/var/log/journal` (`Storage=persistent`) rather than volatile RAM (`Storage=volatile`).
- **Kernel Audit Immutability (`-e 2`):** Once locked with the `-e 2` flag, the Linux kernel rejects any and all requests to modify, disable, or delete audit rules. **No user—not even UID 0 (`root`)—can alter the ruleset without rebooting the physical/virtual machine.**

---

## 2. Lab Objectives & Automated Grading Criteria

Your objective is to inspect an unmonitored host with volatile logging, restore persistent system logging, configure kernel audit watches on identity and privilege paths, and lock the audit configuration into immutable mode.

### Target Grading Checks
The grading script (`python3 verify.py`) evaluates 5 automated checks:
1. **Journald Persistent Storage Active:** Confirms `/var/log/journal` exists and `systemd-journald` is configured for `Storage=persistent` (with `Storage=volatile` completely removed).
2. **Auditd Daemon Active & Enabled:** Confirms the `auditd` service is enabled across reboots and actively running.
3. **Audit Rules - Identity Watches:** Confirms `/etc/audit/rules.d/` contains active file watches on critical identity files (`/etc/passwd` and `/etc/shadow`) with write/attribute change permissions (`-p wa`).
4. **Audit Rules - Privilege & Sudoers Watches:** Confirms `/etc/audit/rules.d/` contains watches on `/etc/sudoers`, `/etc/sudoers.d`, and privileged execution tracking (such as `execve` syscalls or privileged command binaries).
5. **Kernel Audit Immutability Enforced:** Confirms the kernel immutability flag `-e 2` is configured in `/etc/audit/rules.d/` and loaded into the audit subsystem.

---

## 3. Step-by-Step Remediation Walkthrough

### Step 1: Discover the Audit Blind Spot
Begin by auditing the current state of system logging and kernel telemetry:
```bash
# Check systemd-journald storage configuration
cat /etc/systemd/journald.conf.d/99-lab.conf

# Check if persistent journal directory exists
ls -ld /var/log/journal 2>/dev/null || echo "Directory /var/log/journal does NOT exist"

# Check auditd status and loaded kernel rules
sudo systemctl status auditd
sudo auditctl -s
```

Notice the critical security posture failures:
- `/etc/systemd/journald.conf.d/99-lab.conf` sets `Storage=volatile`, discarding logs on system reboot or unexpected termination.
- `/var/log/journal` is missing.
- `auditd` is stopped and disabled.
- `auditctl -s` reports `enabled 0` with 0 loaded rules, leaving identity files and privilege escalation completely unmonitored.

---

### Step 2: Configure Persistent systemd-journald Storage
Ensure all operating system events are written to persistent, structured, tamper-evident disk storage.

1. Update or create the journald configuration override to enforce `Storage=persistent`:
```bash
sudo tee /etc/systemd/journald.conf.d/99-oztp-audit.conf > /dev/null << 'EOF'
[Journal]
Storage=persistent
Compress=yes
Seal=yes
EOF
```

2. Remove the insecure volatile configuration file:
```bash
sudo rm -f /etc/systemd/journald.conf.d/99-lab.conf
```

3. Create the persistent journal directory and apply proper systemd permissions:
```bash
sudo mkdir -p /var/log/journal
sudo systemd-tmpfiles --create --prefix /var/log/journal
```

4. Restart `systemd-journald` to activate persistent logging:
```bash
sudo systemctl restart systemd-journald
```

Verify that journald is now logging to persistent storage:
```bash
ls -ld /var/log/journal/*
journalctl --disk-usage
```

---

### Step 3: Enable and Start the auditd Daemon
Ensure the Linux kernel audit daemon starts automatically on boot and is running right now:
```bash
sudo systemctl enable --now auditd
sudo systemctl status auditd --no-pager
```

---

### Step 4: Author Kernel Audit Rules in `/etc/audit/rules.d/99-oztp-hardening.rules`
Modern Linux distributions use `augenrules` to compile modular rule files from `/etc/audit/rules.d/*.rules` into `/etc/audit/audit.rules`.

Create a dedicated hardening rule file `/etc/audit/rules.d/99-oztp-hardening.rules`:
```bash
sudo tee /etc/audit/rules.d/99-oztp-hardening.rules > /dev/null << 'EOF'
# ==============================================================================
# Open Zero Trust Project (OZTP) - Kernel Audit Hardening Rules
# Control #9: Collect & Protect Tamper-Resistant Audit Logs
# ==============================================================================

# Delete all existing rules prior to load
-D

# Increase audit buffer size to handle high-frequency events
-b 8192

# Failure mode: 1 = printk notice, 2 = panic
-f 1

# ------------------------------------------------------------------------------
# 1. Identity & Credential Store File Watches
# ------------------------------------------------------------------------------
-w /etc/passwd -p wa -k identity
-w /etc/shadow -p wa -k identity
-w /etc/group -p wa -k identity
-w /etc/gshadow -p wa -k identity
-w /etc/security/opasswd -p wa -k identity

# ------------------------------------------------------------------------------
# 2. Administrative Privilege & Sudoers File Watches
# ------------------------------------------------------------------------------
-w /etc/sudoers -p wa -k sudoers
-w /etc/sudoers.d/ -p wa -k sudoers

# ------------------------------------------------------------------------------
# 3. Privileged Execution Monitoring (execve System Calls)
# ------------------------------------------------------------------------------
-a always,exit -F arch=b64 -S execve -C uid!=euid -F euid=0 -k priv_exec
-a always,exit -F arch=b32 -S execve -C uid!=euid -F euid=0 -k priv_exec
-w /usr/bin/sudo -p x -k priv_exec
-w /bin/su -p x -k priv_exec

# ------------------------------------------------------------------------------
# 4. Kernel Subsystem Immutability Lock (-e 2)
# ------------------------------------------------------------------------------
# NOTE: Once -e 2 is loaded, no further changes can be made to audit rules
# without rebooting the system. This must always be the final line.
-e 2
EOF
```

---

### Step 5: Enforce Kernel Immutability & Compile Rules
Load the new rules into the active kernel using `augenrules`:
```bash
sudo augenrules --load
```

> **CRITICAL ZERO TRUST LESSON: The -e 2 Immutable Lock**  
> The `-e 2` directive is the cornerstone of No-Root Zero Trust auditing. Once the kernel processes `-e 2`, the audit subsystem is locked into kernel memory. Even if an attacker gains full root access, commands like `auditctl -D` or attempts to remove watches will fail with `Operation not permitted`. The only way to alter audit rules is through a complete system reboot.

Verify that the rules are active:
```bash
sudo auditctl -l
sudo auditctl -s
```

Look for:
```
enabled 2
flag 1
pid <AUDITD_PID>
...
```

---

### Step 6: Verify Telemetry and Audit Records
Test that unauthorized or sensitive actions generate immutable kernel telemetry:

1. Test an identity modification attempt:
```bash
# Touch /etc/passwd to simulate an attribute/modification attempt
sudo touch /etc/passwd
```

2. Query the audit log for the `identity` key:
```bash
sudo ausearch -k identity --recent
```
You should see an audit record showing `syscall=257` (openat) or `type=PATH` recording `name="/etc/passwd"`, along with the UID, AUID (audit user ID), and process name.

3. Verify sudoers watch telemetry:
```bash
sudo ausearch -k sudoers
```

---

### Step 7: Run Automated Verification

Execute the automated grading script:
```bash
python3 verify.py
```

For programmatic JSON output:
```bash
python3 verify.py --json
```

All 5 checks must display `[ PASS ]` with an evaluation score of `100%`:
```
================================================================================
  OPEN ZERO TRUST PROJECT (OZTP) - LAB VERIFICATION: az-lin-09-audit
  Control #9: Collect & Protect Tamper-Resistant Audit Logs (OS-Native auditd & Persistent journald)
================================================================================
  Student ID       : student
  Instance Name    : ...
  Timestamp        : ...
  Evaluation Score : 100% (5/5 checks passed)
  Final Status     : PASSED
--------------------------------------------------------------------------------
  DETAILED CONTROLS EVALUATION:
  1. [ PASS ] Journald Persistent Storage Active
     Details: systemd-journald persistent sealed storage is active ('/var/log/journal' verified, Storage=persistent in ...).
  2. [ PASS ] Auditd Daemon Active & Enabled
     Details: auditd service is enabled and actively running, recording OS security telemetry.
  3. [ PASS ] Audit Rules - Identity Watches
     Details: Identity audit watches verified: /etc/passwd and /etc/shadow monitored for modification (-p wa).
  4. [ PASS ] Audit Rules - Privilege & Sudoers Watches
     Details: Privilege escalation rules verified: /etc/sudoers, /etc/sudoers.d, and privileged execution tracked.
  5. [ PASS ] Kernel Audit Immutability Enforced
     Details: Kernel audit immutability configuration verified: '-e 2' rule is present in /etc/audit/rules.d/.
================================================================================
```

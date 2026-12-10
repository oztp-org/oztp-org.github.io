---
title: "Control #3: Enforce Least Privilege & Administrative Hygiene — Hands-On Linux Lab"
description: "Eradicate dangerous SUID binaries, audit sudoers drop-in files, enforce PTY isolation, and eliminate standing root privileges."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-03-leastpriv" data-lab-title="Control #3: Least Privilege & Admin Hygiene"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

# Absolute Zero Academy: Control #3 (Linux)
## Enforce Least Privilege & Administrative Hygiene

**Module:** OZTP Top 10 — Control #3  
**Objectives:** OS-Native Least Privilege, Sudoers Audit, PTY Isolation, Audit Logging, SUID/SGID Eradication, No-Root Zero Trust Architecture  
**Time Limit:** 45 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

Unrestricted administrative privileges (e.g., `sudo ALL=(ALL) NOPASSWD: ALL`) and poorly configured SUID binaries act as direct escalation paths for attackers. Zero Trust dictates that permissions must be explicitly scoped, tightly controlled, isolated, and audited—without relying on external PAM agents that themselves run as root.

### The Problem
- **Overly Broad Sudoers:** Wildcard access allows any compromised standard account to take full control of the system.
- **Missing Isolation & Logging:** Without PTY isolation (`use_pty`), malware can hijack sudo sessions. Without logging (`logfile`), escalation goes unnoticed.
- **Unauthorized SUID Binaries:** Files with the Set-User-ID bit (like `4755`) run with the owner's privileges (often root), offering trivial escalation vectors if the binary contains flaws.

### The No-Root Zero Trust Solution
- Audit `/etc/sudoers` and drop-ins (e.g., `/etc/sudoers.d/`).
- Scope permissions to specific binaries.
- Enforce `Defaults use_pty` and `Defaults logfile="/var/log/sudo.log"`.
- Hunt and strip unauthorized SUID/SGID bits natively.

---

## 2. Lab Objectives & Validation

Your goal is to harden this system by addressing the insecure baseline configuration.
You must:
1. Ensure the `sudoers` syntax is strictly valid.
2. Remove the wildcard `NOPASSWD: ALL` from `/etc/sudoers.d/ops-user`.
3. Enable Sudo PTY isolation.
4. Enable Sudo audit logging.
5. Identify and strip the unauthorized SUID root binary.

### Verification
Run the automated grading script at any time:
```bash
python3 verify.py
```

---

## 3. Remediation Walkthrough

### Step 1: Audit Sudoers Privileges
Check what privileges the current users have and audit the configuration files.
```bash
sudo ls -l /etc/sudoers.d/
```
You will notice the `ops-user` file.

### Step 2: Scope Sudo Privileges & Enforce Isolation and Logging
Use `visudo` to safely edit the sudoers drop-in and global config. **Never edit `/etc/sudoers` directly with nano/vim without `visudo`!**

First, edit the `ops-user` drop-in:
```bash
sudo visudo -f /etc/sudoers.d/ops-user
```
**Change:**
```
ops-user ALL=(ALL) NOPASSWD: ALL
Defaults !use_pty
```
**To:**
```
ops-user ALL=(ALL) /bin/systemctl restart nginx
# Removed Defaults !use_pty
```
*(Or simply delete the file if `ops-user` shouldn't have access).*

Next, edit the main `/etc/sudoers` file to enforce PTY isolation and logging globally:
```bash
sudo visudo
```
Add the following lines under the `Defaults` section:
```
Defaults use_pty
Defaults logfile="/var/log/sudo.log"
```
Ensure you remove or comment out any conflicting `Defaults !use_pty` lines.

### Step 3: Hunt & Neutralize SUID Binaries
Find unauthorized SUID/SGID binaries in `/usr/local/bin`:
```bash
find /usr/local -perm /6000 -type f
```
You should find `/usr/local/bin/oztp-maint-helper`.

Strip the SUID/SGID bits from the binary:
```bash
sudo chmod u-s,g-s /usr/local/bin/oztp-maint-helper
```
*(Alternatively, `sudo chmod 0755 /usr/local/bin/oztp-maint-helper`)*

### Step 4: Validate Posture
Check that the syntax is valid:
```bash
sudo visudo -cf /etc/sudoers
```
Run the verification script:
```bash
python3 verify.py
```
If you see **Score: 100%**, you have successfully enforced least privilege natively!

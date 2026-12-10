---
title: "Control #7: Revoke Access Immediately & Enforce Ephemeral Sessions — Hands-On Linux Lab"
description: "Execute rapid offboarding by locking accounts, revoking SSH keys, removing sudoers privileges, and enforcing shell/SSH session timeouts."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-07-access" data-lab-title="Control #7: Immediate Access Revocation"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

# Absolute Zero Academy: Control #7 (Linux)
## Revoke Access Immediately & Enforce Ephemeral Sessions (Linux Ephemeral Access & Session Lockdown)

**Module:** OZTP Top 10 — Control #7  
**Objectives:** OS-Native Immediate Access Revocation, Account Locking (`usermod -L`), Account Expiration (`usermod -e 1`), SSH `authorized_keys` Deprovisioning, Sudoers Drop-In Revocation (`/etc/sudoers.d/`), Ephemeral SSH Session Timeouts (`ClientAliveInterval`), Global Shell Idle Expiry (`TMOUT`), No-Root Zero Trust Architecture  
**Time Limit:** 45 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

Lingering credentials and persistent, unmonitored sessions represent one of the most common vectors for initial lateral movement and privilege escalation. When an employee departs, a contractor contract concludes, or an administrative task terminates, access rights often remain active in local system files:
1. **Dormant Local Accounts:** Accounts remain active in `/etc/passwd` and `/etc/shadow`, susceptible to credential stuffing or brute forcing.
2. **Orphaned SSH Authorized Keys:** Public keys in `~/.ssh/authorized_keys` allow passwordless authentication even if passwords are reset.
3. **Forgotten Sudoers Drop-Ins:** Escalation rules in `/etc/sudoers.d/` grant root execution rights to deprovisioned identities.
4. **Indefinite Zombie Sessions:** Interactive SSH and shell sessions persist indefinitely without idle timeouts, leaving unattended terminals vulnerable to session hijacking.

### The Third-Party IAM Agent Trap
Traditional enterprise approaches deploy third-party privilege access management (PAM) and identity agents. However, these introduce critical architectural liabilities:
- **Unrestricted Root Daemons:** Agents run as full `root`, creating single-point-of-failure compromise targets.
- **Kernel Instability & Out-of-Tree Modules:** Proprietary session interception modules have caused catastrophic kernel panics and production outages.
- **Agent Dependency & Blind Spots:** Agent outages leave local systems unmanaged or permanently locked out, while failing to control native console, serial, or local terminal sessions.

### The No-Root Zero Trust Architecture
The Open Zero Trust Project enforces **OS-Native Ephemeral Access Controls**:
- **Immediate Account Revocation:** Leverage native Linux PAM and shadow controls (`usermod -L` to lock the password hash and `usermod -e 1` to expire the account epoch) to immediately deny authentication while preserving identity records for compliance audits.
- **Credential & Privilege Stripping:** Eliminate stale SSH keys (`authorized_keys`) and purge sudoers drop-ins (`/etc/sudoers.d/contractor-temp`).
- **Ephemeral SSH Sessions:** Configure OpenSSH daemon drop-ins (`ClientAliveInterval 300` and `ClientAliveCountMax 0`) to terminate dead or idle network sessions after 5 minutes of inactivity.
- **Immutable Shell Expiry:** Enforce immutable shell idle timeouts (`TMOUT=300; readonly TMOUT; export TMOUT`) in `/etc/profile.d/` so interactive shells automatically terminate upon inactivity.

---

## 2. Lab Scenario Architecture & State Transition

```
+-----------------------------------------------------------------------------+
| INSECURE BASELINE (Current State)                                           |
|                                                                             |
|  [contractor-temp] -> Password unlocked in /etc/shadow; account unexpired   |
|  [SSH Credentials] -> Active public key in ~/.ssh/authorized_keys          |
|  [Sudoers Drop-In] -> /etc/sudoers.d/contractor-temp (NOPASSWD: ALL)        |
|  [SSH Timeouts]    -> ClientAliveInterval = 0 (idle sessions linger forever)|
|  [Shell Timeouts]  -> TMOUT unconfigured (interactive shells never expire)  |
|                                                                             |
|  Result: Stale contractor account retains unrestricted root access.         |
+-----------------------------------------------------------------------------+
                                       │
                                       ▼ Remediation (STUDENT_GUIDE)
+-----------------------------------------------------------------------------+
| HARDENED ZERO TRUST POSTURE (Target State)                                  |
|                                                                             |
|  [contractor-temp] -> Password locked ('!'), account expired (epoch: 1)     |
|  [SSH Credentials] -> authorized_keys removed or 0 active keys             |
|  [Sudoers Drop-In] -> /etc/sudoers.d/contractor-temp deleted; 0 privileges  |
|  [SSH Timeouts]    -> ClientAliveInterval 300 & ClientAliveCountMax 0       |
|  [Shell Timeouts]  -> /etc/profile.d/timeout.sh: TMOUT=300 (readonly)       |
|                                                                             |
|  Result: Stale access revoked; all active sessions strictly ephemeral.     |
+-----------------------------------------------------------------------------+
```

---

## 3. Step-by-Step Lab Instructions

### Step 1: Audit Active and Dormant User Accounts (5 mins)

1. Connect to your Spot VM terminal as user `student`.
2. Inspect the login history of system users using `lastlog` and review `/etc/passwd`:
   ```bash
   lastlog
   cat /etc/passwd | grep contractor
   ```
   *Notice the user `contractor-temp` configured with an active bash shell.*

3. Inspect the account status in `/etc/shadow` and password status using `passwd -S`:
   ```bash
   sudo passwd -S contractor-temp
   sudo chage -l contractor-temp
   ```
   *Notice the account password is usable (`P`) and `Account expires` is set to `never`. The account remains fully capable of authenticating.*

---

### Step 2: Audit Stale Sudo Privileges and SSH Keys (5 mins)

1. Inspect the sudoers drop-in directory `/etc/sudoers.d/`:
   ```bash
   ls -la /etc/sudoers.d/
   cat /etc/sudoers.d/contractor-temp
   ```
   *Notice that `contractor-temp` has blanket passwordless sudo privileges (`ALL=(ALL) NOPASSWD: ALL`).*

2. Inspect the contractor's SSH authorized keys:
   ```bash
   sudo ls -la /home/contractor-temp/.ssh/
   sudo cat /home/contractor-temp/.ssh/authorized_keys
   ```
   *Notice an active Ed25519 public key allowing unauthenticated SSH ingress.*

---

### Step 3: Immediately Revoke Contractor Account Access (10 mins)

In Zero Trust compliance, rather than merely deleting an account (which destroys audit attribution in system logs), the account must be **immediately locked, expired, and assigned a non-login shell**.

1. Lock the account password and expire the account using `usermod`:
   ```bash
   sudo usermod -L -e 1 contractor-temp
   ```
   - `-L`: Locks the password hash in `/etc/shadow` by prefixing it with `!`, disabling password-based authentication.
   - `-e 1`: Sets the account expiration date to epoch day 1 (January 2, 1970), causing PAM to reject any login attempt regardless of authentication method.

2. Restrict the default login shell to `/usr/sbin/nologin`:
   ```bash
   sudo usermod -s /usr/sbin/nologin contractor-temp
   ```

3. Verify the updated account status:
   ```bash
   sudo passwd -S contractor-temp
   sudo chage -l contractor-temp
   ```
   *Notice that `passwd -S` now reports `L` (locked) and `Account expires` displays a date in January 1970.*

---

### Step 4: Revoke Stale SSH Public Keys and Sudo Privileges (10 mins)

1. Remove the contractor's SSH public keys:
   ```bash
   sudo rm -f /home/contractor-temp/.ssh/authorized_keys
   ```
   *Alternatively, delete the entire `.ssh` directory: `sudo rm -rf /home/contractor-temp/.ssh`.*

2. Revoke the lingering sudoers drop-in file:
   ```bash
   sudo rm -f /etc/sudoers.d/contractor-temp
   ```

3. If the contractor was added to the `sudo` group, ensure membership is revoked:
   ```bash
   sudo deluser contractor-temp sudo 2>/dev/null || true
   ```

4. Terminate any active or orphan processes owned by `contractor-temp`:
   ```bash
   sudo pkill -u contractor-temp || true
   ```

5. Confirm the sudoers syntax remains intact with `visudo -c`:
   ```bash
   sudo visudo -c
   ```

---

### Step 5: Enforce Ephemeral SSH Idle Session Timeouts (10 mins)

To satisfy OZTP Control #7, SSH connections must not linger indefinitely when inactive. We configure OpenSSH daemon drop-in parameters:
- `ClientAliveInterval 300`: The SSH server sends a keepalive probe every 300 seconds (5 minutes) of network inactivity.
- `ClientAliveCountMax 0`: If no response is received, the SSH daemon terminates the session immediately without waiting for additional retries.

1. Create a drop-in configuration in `/etc/ssh/sshd_config.d/99-session-timeout.conf`:
   ```bash
   sudo tee /etc/ssh/sshd_config.d/99-session-timeout.conf << 'EOF'
   # OZTP Control #7 - Ephemeral SSH Session Timeouts
   ClientAliveInterval 300
   ClientAliveCountMax 0
   EOF
   ```

2. Validate SSH daemon configuration syntax:
   ```bash
   sudo sshd -t
   ```

3. Restart the SSH daemon to apply the ephemeral timeout:
   ```bash
   sudo systemctl restart ssh || sudo systemctl restart sshd
   ```

4. Verify the active runtime configuration:
   ```bash
   sudo sshd -T | grep -i clientalive
   ```
   *Expected output:*
   ```text
   clientaliveinterval 300
   clientalivecountmax 0
   ```

---

### Step 6: Enforce Global Interactive Shell Idle Expiry (5 mins)

Network-level timeouts handle SSH connections, but local shells or shells opened via multiplexers/terminals require OS-native environment variable enforcement:
- `TMOUT=300`: Automatically exits the interactive shell after 300 seconds (5 minutes) of inactivity.
- `readonly TMOUT`: Prevents users, child processes, or subshells from unsetting or overriding the timeout variable.
- `export TMOUT`: Exports the variable to all child interactive shells.

1. Create `/etc/profile.d/timeout.sh`:
   ```bash
   sudo tee /etc/profile.d/timeout.sh << 'EOF'
   # OZTP Control #7 - OS-Native Interactive Shell Idle Timeout
   TMOUT=300
   readonly TMOUT
   export TMOUT
   EOF
   ```

2. Set proper read permissions:
   ```bash
   sudo chmod 0644 /etc/profile.d/timeout.sh
   ```

3. Test the script execution:
   ```bash
   source /etc/profile.d/timeout.sh
   echo "Current TMOUT: $TMOUT"
   ```

---

### Step 7: Automated Verification & Certification

Run the automated verification script:
```bash
python3 verify.py
```

To submit your grade to the orchestrator:
```bash
python3 verify.py --submit
```

```text
======================================================================
  OPEN ZERO TRUST PROJECT (OZTP) - ABSOLUTE ZERO ACADEMY
  VERIFICATION: Control #7: Revoke Access Immediately & Enforce Ephemeral Sessions (az-lin-07-access)
======================================================================
  Student ID   : student-user
  Instance     : oztp-acc-student-user-a1b2c3
  Timestamp    : 2026-12-10T14:30:00Z
----------------------------------------------------------------------
  [ PASS ] Stale Contractor Account Locked & Expired
           Stale account 'contractor-temp' is successfully locked ('usermod -L') and expired ('usermod -e 1', expire epoch: '1').
  [ PASS ] Contractor SSH Authorized Keys Revoked
           SSH public key credentials for 'contractor-temp' are completely revoked (zero active keys).
  [ PASS ] Contractor Sudoers Privileges Revoked
           All sudo privilege drop-ins and administrative rights for 'contractor-temp' are successfully revoked.
  [ PASS ] Ephemeral SSH Idle Session Timeout Enforced
           SSH ephemeral session timeouts enforced: ClientAliveInterval=300s (<= 300s), ClientAliveCountMax=0 (<= 3).
  [ PASS ] Interactive Shell Idle Timeout (TMOUT) Enforced
           Shell idle timeout enforced in 'timeout.sh': TMOUT=300s (<= 300s), immutable (readonly TMOUT enforced).
----------------------------------------------------------------------
  RESULT: PASSED (Score: 100%)
  All Zero Trust access revocation and ephemeral session controls verified.
  Verification Token: OZTP-ACC-A1B2C3D4E5F6
======================================================================
```

---

## 4. Deep Dive & Technical Reference

| Mechanism | Configuration Location | Zero Trust Rationale |
|:---|:---|:---|
| **Account Locking** | `usermod -L <user>` (`/etc/shadow`) | Disables password authentication by prepending `!` to the hash while preserving user ID and audit trails. |
| **Account Expiration** | `usermod -e 1 <user>` (`/etc/shadow`) | Sets the account expiration epoch to Jan 2, 1970; PAM rejects all login attempts including SSH key auth. |
| **SSH Key Purging** | `~/.ssh/authorized_keys` | Removes public keys to prevent asynchronous or automated key-based ingress. |
| **Sudoers Drop-In Revocation** | `/etc/sudoers.d/<user>` | Eliminates privilege escalation drop-ins that allow non-interactive command execution as root. |
| **SSH Ephemeral Sessions** | `/etc/ssh/sshd_config.d/*.conf` | `ClientAliveInterval 300` & `ClientAliveCountMax 0` automatically drops orphaned or unattended SSH sessions. |
| **Shell Idle Timeout** | `/etc/profile.d/timeout.sh` | Enforces `TMOUT=300` and `readonly TMOUT` across all interactive login shells. |

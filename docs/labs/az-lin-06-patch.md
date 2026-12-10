---
title: "Control #6: Keep Software & Firmware Patched (Unattended Upgrades & Kernel Auditing) — Hands-On Linux Lab"
description: "Enforce automated security patching with unattended-upgrades, unlock held vulnerable packages, and audit pending kernel restarts with needrestart."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-06-patch" data-lab-title="Control #6: Automated Patching & Kernel Auditing"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

# Absolute Zero Academy: Control #6 (Linux)
## Keep Software & Firmware Patched (OS-Native Unattended Upgrades & Kernel Security Auditing)

**Module:** OZTP Top 10 — Control #6  
**Objectives:** OS-Native Automated Patching, Debian/Ubuntu `unattended-upgrades`, APT Security Origin Enforcement, Release Pinned/Held Vulnerabilities (`apt-mark`), Kernel Reboot-Required & Service Restart Auditing (`needrestart`), No-Root Zero Trust Patch Architecture  
**Time Limit:** 45 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

Software vulnerabilities in operating systems, runtimes, and system libraries are among the most exploited entry vectors in modern infrastructure. Traditional enterprise patch management relies on **third-party endpoint agents and vulnerability scanners**.

### The Third-Party Agent Trap
Installing third-party patching or asset management daemons introduces severe Zero Trust contradictions:
1. **Unrestricted Root Privilege Creep:** Agent daemons run as unrestricted `root`, creating single-point-of-failure compromise targets.
2. **Kernel Instability & Supply Chain Exposure:** Out-of-tree kernel modules and proprietary update hooks have caused catastrophic fleetwide kernel panics and global outages.
3. **Agent Blind Spots & Delays:** Third-party agents rely on vendor-curated feeds with 24–72 hour delays after upstream security fixes are published.

### The No-Root Zero Trust Architecture
The Open Zero Trust Project enforces **OS-Native Patch Automation**:
- Leverage **cryptographically signed distributions repositories** (`-security` origin) directly from the OS vendor.
- Enforce automated daily application of security updates via native `unattended-upgrades` and `systemd` timers.
- Prevent stealthy vulnerability pinning by auditing package holds (`apt-mark showhold`).
- Audit kernel and library restart requirements natively using `/var/run/reboot-required` and `needrestart` without introducing untrusted external agents.

---

## 2. Lab Scenario Architecture & State Transition

```
+-----------------------------------------------------------------------------+
| INSECURE BASELINE (Current State)                                           |
|                                                                             |
|  [20auto-upgrades]  -> Update-Package-Lists "0"; Unattended-Upgrade "0";    |
|  [50unattended]     -> "${distro_id}:${distro_codename}-security" COMMENTED |
|  [apt-mark holds]   -> oztp-legacy-service pinned (CVE-SIM-2026-0042)       |
|  [Reboot State]     -> Kernel / glibc updates pending reboot (unaudited)    |
|                                                                             |
|  Result: System remains completely vulnerable to critical published CVEs.   |
+-----------------------------------------------------------------------------+
                                       │
                                       ▼ Remediation (STUDENT_GUIDE)
+-----------------------------------------------------------------------------+
| HARDENED ZERO TRUST POSTURE (Target State)                                  |
|                                                                             |
|  [20auto-upgrades]  -> Update-Package-Lists "1"; Unattended-Upgrade "1";    |
|  [50unattended]     -> Allowed-Origins includes active "-security" suite   |
|  [apt-mark holds]   -> 0 packages held (all packages subject to patching)   |
|  [Systemd Service]  -> unattended-upgrades.service active & enabled        |
|  [Audit Telemetry]  -> needrestart & /var/run/reboot-required inspected     |
|                                                                             |
|  Result: Cryptographic upstream security patches applied automatically.     |
+-----------------------------------------------------------------------------+
```

---

## 3. Step-by-Step Lab Instructions

### Step 1: Audit System Patching Posture & Pending Updates (5 mins)

1. Connect to your Spot VM terminal as user `student`.
2. Inspect pending upgrades using APT's simulated upgrade flag (`-s`):
   ```bash
   apt-get -s upgrade
   ```
3. Run a simulated dry-run of the `unattended-upgrade` engine in debug mode:
   ```bash
   sudo unattended-upgrade --dry-run --debug
   ```
   *Notice that the engine exits or evaluates 0 allowed security origins because automated patching is disabled in the configuration.*

---

### Step 2: Inspect and Enable APT Periodic Timers (10 mins)

APT uses configuration files in `/etc/apt/apt.conf.d/` to control daily background maintenance intervals.

1. Inspect `/etc/apt/apt.conf.d/20auto-upgrades`:
   ```bash
   cat /etc/apt/apt.conf.d/20auto-upgrades
   ```
   *Notice that both `Update-Package-Lists` and `Unattended-Upgrade` are set to `"0"` (disabled).*

2. Update `/etc/apt/apt.conf.d/20auto-upgrades` to enable daily automatic package list updates and unattended upgrades:
   ```bash
   sudo tee /etc/apt/apt.conf.d/20auto-upgrades << 'EOF'
   APT::Periodic::Update-Package-Lists "1";
   APT::Periodic::Unattended-Upgrade "1";
   EOF
   ```

3. Confirm the configuration file reflects the active periodic state:
   ```bash
   cat /etc/apt/apt.conf.d/20auto-upgrades
   ```

---

### Step 3: Configure Unattended-Upgrades Security Origins (10 mins)

The primary policy configuration file for unattended upgrades is `/etc/apt/apt.conf.d/50unattended-upgrades`.

1. Inspect `/etc/apt/apt.conf.d/50unattended-upgrades`:
   ```bash
   cat /etc/apt/apt.conf.d/50unattended-upgrades
   ```
   *Notice that within `Unattended-Upgrade::Allowed-Origins`, the security repository line is commented out with `//`.*

2. Update `/etc/apt/apt.conf.d/50unattended-upgrades` to ensure the `-security` origin is active and automatic cleanup options are enforced:
   ```bash
   sudo tee /etc/apt/apt.conf.d/50unattended-upgrades << 'EOF'
   Unattended-Upgrade::Allowed-Origins {
       "${distro_id}:${distro_codename}-security";
   };

   Unattended-Upgrade::Package-Blacklist {
   };

   Unattended-Upgrade::AutoFixInterruptedDpkg "true";
   Unattended-Upgrade::MinimalSteps "true";
   Unattended-Upgrade::InstallOnShutdown "false";
   Unattended-Upgrade::Remove-Unused-Kernel-Packages "true";
   Unattended-Upgrade::Remove-Unused-Dependencies "true";
   Unattended-Upgrade::Automatic-Reboot "false";
   EOF
   ```

3. Verify that the `-security` suite is enabled without comment markers:
   ```bash
   grep -E "security" /etc/apt/apt.conf.d/50unattended-upgrades
   ```

---

### Step 4: Audit & Release Held Packages (`apt-mark`) (5 mins)

When developers or legacy administrators hold a package with `apt-mark hold`, APT is instructed never to upgrade that package, permanently preventing security patches from applying.

1. Query all currently held packages on the system:
   ```bash
   apt-mark showhold
   ```
   *Notice that `oztp-legacy-service` is held, pinning an unpatched vulnerable component.*

2. Release the package hold so automated security upgrades can maintain the software:
   ```bash
   sudo apt-mark unhold oztp-legacy-service
   ```

3. Verify that zero packages remain on hold:
   ```bash
   apt-mark showhold
   ```
   *The command should now return empty output.*

---

### Step 5: Audit Kernel Reboot-Required & Service Restart State (5 mins)

Zero Trust requires verifying that applied kernel and library updates are actually active in memory.

1. Check if an OS-native reboot is required due to updated kernel or shared libraries:
   ```bash
   if [ -f /var/run/reboot-required ]; then
       echo "[!] SYSTEM REBOOT REQUIRED"
       cat /var/run/reboot-required.pkgs
   else
       echo "[+] No reboot required."
   fi
   ```

2. Run `needrestart` to identify running daemons that are still using outdated in-memory shared libraries:
   ```bash
   sudo needrestart -b || true
   ```

---

### Step 6: Enable Service and Execute Dry-Run Simulation (5 mins)

1. Ensure the `unattended-upgrades` systemd service is enabled and running:
   ```bash
   sudo systemctl enable --now unattended-upgrades
   sudo systemctl status unattended-upgrades --no-pager
   ```

2. Execute a simulated dry-run upgrade pass to verify syntax and origin matching:
   ```bash
   sudo unattended-upgrade --dry-run --debug
   ```

3. Inspect the unattended-upgrades log file:
   ```bash
   sudo tail -n 25 /var/log/unattended-upgrades/unattended-upgrade.log 2>/dev/null || true
   ```

---

### Step 7: Automated Lab Verification (5 mins)

Execute the automated grading script to evaluate your remediation against all 5 criteria:

```bash
python3 verify.py
```

To output raw JSON for pipeline or LMS integration:
```bash
python3 verify.py --json
```

When all 5 checks pass with a score of 100%, submit your verification token to the orchestrator:
```bash
python3 verify.py --submit
```

---

## 4. Verification Checklist & Objectives Alignment

| # | Check Name | Target Posture | Validation Command |
|---|------------|----------------|--------------------|
| 1 | **APT Security Repository Active** | Official `-security` suite active in APT sources | `grep -rn "security" /etc/apt/sources.list*` |
| 2 | **Periodic Auto-Upgrades Enabled** | `20auto-upgrades` has `Update-Package-Lists "1"` & `Unattended-Upgrade "1"` | `cat /etc/apt/apt.conf.d/20auto-upgrades` |
| 3 | **Unattended Security Origins Configured** | `50unattended-upgrades` allows `${distro_id}:${distro_codename}-security` | `grep "security" /etc/apt/apt.conf.d/50unattended-upgrades` |
| 4 | **No Pinned or Held Vulnerable Packages** | `apt-mark showhold` returns zero held packages | `apt-mark showhold` |
| 5 | **Unattended-Upgrades Service & Dry-Run** | `unattended-upgrades.service` active and `--dry-run` exits 0 | `sudo unattended-upgrade --dry-run` |

---

## 5. Troubleshooting & Clean State Reset

- **APT Lock Conflicts:** If `apt-get` or `unattended-upgrade` reports a lock held by another process:
  ```bash
  sudo fuser -v /var/lib/dpkg/lock-frontend
  ```
  Wait for background APT daily tasks to complete, or restart the service:
  ```bash
  sudo systemctl restart unattended-upgrades
  ```
- **Syntax Verification:** Verify that all APT configuration directives end with a semicolon `;` and are properly enclosed in quotes.

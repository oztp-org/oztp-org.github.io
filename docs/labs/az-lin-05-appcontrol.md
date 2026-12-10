---
title: "Control #5: Lock Down Apps to Approved Software Only (AppArmor & Subshell Lockdown) — Hands-On Linux Lab"
description: "Transition AppArmor from Complain to Enforcement mode, harden subshell execution, and defeat supply chain and Living-off-the-Land payloads."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-05-appcontrol" data-lab-title="Control #5: OS-Native Application Control"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

# Absolute Zero Academy: Control #5 (Linux)
## Lock Down Apps to Approved Software Only (OS-Native AppArmor & Subshell Lockdown)

**Module:** OZTP Top 10 — Control #5  
**Objectives:** OS-Native Application Whitelisting, Linux Security Modules (LSM), AppArmor Architecture, Audit Mode (Complain) vs. Enforcement Mode, Telemetry Analysis (`auditd` & `journalctl`), Profile Hardening, Subshell Lockdown, No-Root Zero Trust  
**Time Limit:** 40 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

In traditional operating system administration, process isolation depends on **Discretionary Access Control (DAC)**: file permissions (`rwxr-xr-x`), User IDs (UIDs), and Group IDs (GIDs). Under DAC, if an attacker exploits a legitimate application process (such as a web server, job dispatcher, or data processor), the compromised process inherits all discretionary privileges of the running user. If the service runs as root or has broad read/write access, the attacker can execute living-off-the-land binaries, spawn unconfined interactive subshells, access credential files like `/etc/shadow`, and write persistence implants to `/tmp` or application directories.

### The Problem: Vulnerable Third-Party Agents vs. Unconfined Processes
To solve application abuse, legacy enterprise security teams often install third-party Endpoint Detection and Response (EDR) or Anti-Virus (AV) user-space daemons and out-of-tree kernel modules. This introduces severe architectural vulnerabilities:
1. **Supply Chain Risks & Stability Faults:** Third-party kernel modules and user-space agents have historically caused global system outages, memory corruption, and kernel panics.
2. **Privilege Creep:** Third-party agents require unrestricted root and raw memory privileges, creating massive high-value targets for adversaries.
3. **Reactive vs. Deterministic:** User-space agents detect malicious behavior *after* execution has started, allowing microsecond race conditions where data is exfiltrated before the process is killed.

### The Zero Trust Solution: OS-Native LSM & AppArmor Confinement
To satisfy **OZTP Top 10 Control #5 ("Lock Down Apps to Approved Software Only")**, we embrace **No-Root Zero Trust**:
- Utilize the kernel's built-in **Linux Security Module (LSM)** via **AppArmor**.
- AppArmor provides mandatory, path-based access control directly inside the Linux kernel. No third-party agents, external kernel modules, or continuous network telemetry uploads are required.
- **Audit/Complain Mode (`flags=(complain)`):** The kernel monitors every syscall requested by the application. If the application attempts an operation outside its approved profile, the kernel logs an audit event (`apparmor="ALLOWED"`) but allows the operation to complete. This enables safe, non-disruptive production profiling and rule discovery.
- **Enforcement Mode (`enforce`):** The kernel acts as an uncompromising gatekeeper. Any unauthorized system call (e.g., executing an unapproved script in `/tmp`, spawning a subshell, or accessing `/etc/shadow`) is immediately denied with an `EACCES` (`Permission denied`) error and recorded as `apparmor="DENIED"` in the kernel audit log.

---

## 2. Lab Scenario Architecture & State Transition

```
+-----------------------------------------------------------------------------------+
| INSECURE BASELINE (AUDIT / COMPLAIN MODE - GAP EXPOSURE)                          |
|                                                                                   |
|  - Target Service: /opt/oztp-app/service.sh (Profile: oztp-service)              |
|  - Profile State: flags=(complain) in /etc/apparmor.d/opt.oztp-app.service.sh     |
|  - Overly Permissive Rules: /tmp/payload.sh rUx, /tmp/** rUx (Unconfined Hook)    |
|  - Attack Simulation: /tmp/payload.sh executed via --trigger-hook                 |
|  - Vulnerability Impact: Payload accesses /etc/shadow, creates compromised.txt    |
|  - Audit Telemetry: Kernel logs apparmor="ALLOWED" (Detection without Prevention)  |
+-----------------------------------------------------------------------------------+
                                          |
                        STUDENT PROFILE HARDENING & ENFORCEMENT
                                          v
+-----------------------------------------------------------------------------------+
| HARDENED ZERO TRUST POSTURE (OZTP CONTROL #5 - ACTIVE ENFORCEMENT)                 |
|                                                                                   |
|  - Enforce Mode Active: Profile loaded in ENFORCE mode via aa-enforce             |
|  - Header Hardened: flags=(complain) eliminated from profile definition           |
|  - Unconfined Execution Removed: rUx transition on /tmp and payloads removed      |
|  - Explicit Zero Trust Deny Rules Added:                                          |
|      * deny /tmp/** mrwklx,                                                       |
|      * deny /etc/shadow r,                                                        |
|      * deny /opt/oztp-app/compromised.txt w,                                      |
|  - Kernel-Level Block: Execution of /tmp/payload.sh rejected with Permission denied|
|  - Data Protection: /opt/oztp-app/compromised.txt blocked; cannot be written       |
|  - Forensic Evidence: Kernel logs apparmor="DENIED" in auditd & journalctl        |
+-----------------------------------------------------------------------------------+
```

- **Target Service:** `/opt/oztp-app/service.sh` (confining profile: `oztp-service`)
- **Service Configuration:** `/opt/oztp-app/config.json`
- **Unauthorized Script:** `/tmp/payload.sh` (simulates unauthorized living-off-the-land subshell attack)
- **AppArmor Profile:** `/etc/apparmor.d/opt.oztp-app.service.sh`
- **Compromise Marker:** `/opt/oztp-app/compromised.txt`
- **Telemetry Sources:** `/var/log/audit/audit.log` & `journalctl -k`
- **Automated Verification:** `python3 verify.py`

---

## 3. Step-by-Step Lab Instructions

### Step 1: Baseline Environment & Kernel LSM Inspection (5 mins)

Inspect the active kernel parameters and existing AppArmor profiles.

1. Verify that the AppArmor Linux Security Module is active in the running kernel:
   ```bash
   cat /sys/module/apparmor/parameters/enabled
   ```
   *Expected output:* `Y`

2. Inspect the current status of all loaded AppArmor profiles:
   ```bash
   sudo aa-status
   ```
   *Notice the output under complain mode:*
   ```text
   profiles are in complain mode.
      oztp-service
   ```
   The target profile `oztp-service` is loaded, but it is currently operating in **complain mode**.

3. Inspect the active profile definition file:
   ```bash
   cat /etc/apparmor.d/opt.oztp-app.service.sh
   ```
   *Observe the insecure header and rules:*
   ```apparmor
   abi <abi/3.0>,
   #include <tunables/global>

   profile oztp-service /opt/oztp-app/service.sh flags=(complain) {
     #include <abstractions/base>
     #include <abstractions/bash>
     #include <abstractions/consoles>

     /bin/bash rix,
     /usr/bin/bash rix,
     /usr/bin/date rix,
     /usr/bin/cat rix,
     /usr/bin/sleep rix,
     /usr/bin/id rix,
     /usr/bin/whoami rix,
     /usr/bin/tee rix,
     /usr/bin/head rix,

     /opt/oztp-app/ r,
     /opt/oztp-app/** r,
     /var/log/oztp-app.log rw,

     # Overly permissive rules in complain mode (GAP):
     /tmp/payload.sh rUx,
     /tmp/** rUx,
   }
   ```
   *Key observation:* `flags=(complain)` instructs the kernel to log violations rather than enforce them. Furthermore, the rule `/tmp/payload.sh rUx,` specifies an **unconfined transition** (`Ux`), allowing the subshell to escape AppArmor confinement entirely!

---

### Step 2: Trigger the Attack in Audit/Complain Mode (5 mins)

Simulate what occurs when an adversary or compromised dependency drops an unapproved payload into `/tmp/payload.sh` and triggers the application hook while AppArmor is merely in **complain mode**.

1. Inspect the unauthorized payload:
   ```bash
   cat /tmp/payload.sh
   ```
   Notice that the payload attempts two hostile actions:
   - Reading `/etc/shadow` (credential access).
   - Writing `/opt/oztp-app/compromised.txt` (persistence and unauthorized filesystem modification).

2. Trigger the application's plugin hook:
   ```bash
   /opt/oztp-app/service.sh --trigger-hook
   ```

3. Check whether the compromise marker was created:
   ```bash
   ls -la /opt/oztp-app/compromised.txt
   cat /opt/oztp-app/compromised.txt
   ```
   *Result:* The file **exists** and contains an exploit marker timestamp!
   Because the profile was in complain mode with an unconfined transition rule, the kernel permitted the attack to succeed completely.

---

### Step 3: Inspect Kernel Audit Telemetry in journalctl & auditd (10 mins)

Even though AppArmor did not block the action, the kernel faithfully recorded high-fidelity audit records.

1. Search the Linux audit log for AppArmor events:
   ```bash
   sudo grep -E "apparmor=\"ALLOWED\"" /var/log/audit/audit.log | tail -n 5
   ```
   *(If `auditd` logs to systemd journal on your session, query `sudo journalctl -k --grep="apparmor=\"ALLOWED\"" -n 5`)*

2. Examine the AVC telemetry record:
   ```text
   type=AVC msg=audit(1765294800.123:456): apparmor="ALLOWED" operation="file_mknod" profile="oztp-service" name="/opt/oztp-app/compromised.txt" pid=1234 comm="payload.sh" requested_mask="c" denied_mask="c" fsuid=1000 ouid=1000
   ```
3. **Dissecting the Audit Event:**
   - `type=AVC`: Access Vector Cache (kernel LSM decision point).
   - `apparmor="ALLOWED"`: The kernel detected a policy violation, but permitted the syscall because the profile had `flags=(complain)`.
   - `operation="file_mknod"`: The attempted operation was creating a new file inode.
   - `profile="oztp-service"`: The AppArmor profile governing the parent process.
   - `name="/opt/oztp-app/compromised.txt"`: The target resource.
4. **The Zero Trust Lesson:** Complain mode is invaluable for discovery and telemetry profiling in staging environments, but **audit-only mode provides zero active defense**. We must harden the profile and switch to enforcement mode.

---

### Step 4: Harden Profile Rules & Switch to Enforce Mode (10 mins)

Now apply Zero Trust least privilege to restrict the target service strictly to approved binaries and block all unconfined execution paths.

1. Clean up the compromise marker left by the test in Step 2:
   ```bash
   sudo rm -f /opt/oztp-app/compromised.txt
   ```

2. Edit the profile configuration file `/etc/apparmor.d/opt.oztp-app.service.sh`:
   ```bash
   sudo nano /etc/apparmor.d/opt.oztp-app.service.sh
   ```
   *(or use `sudo vim` or `sudo sed`)*

3. Apply the following three hardening updates:
   - **Update 1:** Remove `flags=(complain)` from the profile declaration so the header reads:
     ```apparmor
     profile oztp-service /opt/oztp-app/service.sh {
     ```
   - **Update 2:** Delete the loose unconfined execution rules:
     Delete `/tmp/payload.sh rUx,` and `/tmp/** rUx,`.
   - **Update 3:** Add explicit Zero Trust denial rules inside the profile block:
     ```apparmor
       # OZTP Zero Trust Lockdown: Block unauthorized execution and sensitive paths
       deny /tmp/** mrwklx,
       deny /etc/shadow r,
       deny /opt/oztp-app/compromised.txt w,
     }
     ```

   *Your complete hardened profile `/etc/apparmor.d/opt.oztp-app.service.sh` should look like this:*
   ```apparmor
   abi <abi/3.0>,
   #include <tunables/global>

   profile oztp-service /opt/oztp-app/service.sh {
     #include <abstractions/base>
     #include <abstractions/bash>
     #include <abstractions/consoles>

     /bin/bash rix,
     /usr/bin/bash rix,
     /usr/bin/date rix,
     /usr/bin/cat rix,
     /usr/bin/sleep rix,
     /usr/bin/id rix,
     /usr/bin/whoami rix,
     /usr/bin/tee rix,
     /usr/bin/head rix,

     /opt/oztp-app/ r,
     /opt/oztp-app/** r,
     /var/log/oztp-app.log rw,

     # OZTP Zero Trust Lockdown: Block unauthorized execution and sensitive paths
     deny /tmp/** mrwklx,
     deny /etc/shadow r,
     deny /opt/oztp-app/compromised.txt w,
   }
   ```

4. Switch the profile to **Enforce Mode** and reload it into the running kernel:
   ```bash
   sudo aa-enforce /opt/oztp-app/service.sh
   sudo apparmor_parser -r /etc/apparmor.d/opt.oztp-app.service.sh
   ```

5. Confirm with `aa-status` that the profile is now strictly in enforce mode:
   ```bash
   sudo aa-status
   ```
   *Verify that `oztp-service` is now listed under:*
   ```text
   profiles are in enforce mode.
      oztp-service
   ```

---

### Step 5: Verify Active Kernel Denial & Telemetry (5 mins)

Now simulate the attack again against the hardened, enforced profile.

1. Attempt to execute the attack hook again:
   ```bash
   /opt/oztp-app/service.sh --trigger-hook
   ```

2. Observe the terminal output:
   ```text
   /opt/oztp-app/service.sh: line 28: /tmp/payload.sh: Permission denied
   ```
   The kernel intercepted the system call and blocked execution immediately with `EACCES` (`Permission denied`).

3. Verify that the compromise marker **does NOT exist**:
   ```bash
   ls -la /opt/oztp-app/compromised.txt
   ```
   *Expected output:*
   ```text
   ls: cannot access '/opt/oztp-app/compromised.txt': No such file or directory
   ```

4. Inspect the kernel audit log to verify the denial telemetry:
   ```bash
   sudo grep -E "apparmor=\"DENIED\"" /var/log/audit/audit.log | tail -n 5
   ```
   *(or `sudo journalctl -k --grep="apparmor=\"DENIED\"" -n 5`)*

   *Notice the AVC denial event:*
   ```text
   type=AVC msg=audit(...): apparmor="DENIED" operation="exec" profile="oztp-service" name="/tmp/payload.sh" pid=... comm="service.sh" requested_mask="x" denied_mask="x"
   ```
   The kernel blocked the execution attempt without requiring any third-party agent or user-space process monitor!

5. Verify normal application operations still work seamlessly:
   ```bash
   /opt/oztp-app/service.sh --run-once
   cat /var/log/oztp-app.log | tail -n 2
   ```
   *Expected output:* `Telemetry heartbeat OK.`
   Legitimate operations function perfectly within their authorized profile.

---

### Step 6: Automated Lab Grading (5 mins)

Execute the automated grading script to verify all 5 checks:

```bash
python3 verify.py
```

*Expected output:*
```text
======================================================================
  OPEN ZERO TRUST PROJECT (OZTP) - ABSOLUTE ZERO ACADEMY
  VERIFICATION: Control #5: Lock Down Apps to Approved Software Only (OS-Native AppArmor Confinement) (az-lin-05-appcontrol)
======================================================================
  Student ID   : student
  Instance     : oztp-app-student-123456
  Timestamp    : 2026-12-09T...
----------------------------------------------------------------------
  [ PASS ] AppArmor Kernel LSM Active
           AppArmor Linux Security Module (LSM) is active and enabled in kernel (enabled=Y).
  [ PASS ] AppArmor Profile Enforce Mode
           Profile 'oztp-service' is actively loaded in ENFORCE mode.
  [ PASS ] Hardened AppArmor Profile Configuration
           Profile configuration at '/etc/apparmor.d/opt.oztp-app.service.sh' is hardened with complain flags and unconfined execution removed.
  [ PASS ] Active Kernel Denial & Subshell Confinement
           Unauthorized payload execution and subshell spawn were successfully BLOCKED by the kernel. Compromise marker was not created.
  [ PASS ] Audit Telemetry Verification
           Verified kernel audit denial event in telemetry: ...
----------------------------------------------------------------------
  RESULT: PASSED (Score: 100%)
  All Zero Trust application control and AppArmor confinement controls verified.
  Verification Token: OZTP-APP-A1B2C3D4E5F6
======================================================================
```

To output raw JSON format for LMS recording:
```bash
python3 verify.py --json
```

To submit directly to the orchestrator:
```bash
python3 verify.py --submit
```

---

## 4. Verification Checklist & Objectives Alignment

| Check | Objective | Verification Artifact |
|---|---|---|
| **Check 1: Kernel LSM Active** | OS-Native Mandatory Access Control | `/sys/module/apparmor/parameters/enabled == Y` |
| **Check 2: Enforce Mode Loaded** | Profile Enforcement State | `aa-status` confirms `oztp-service` is in enforce mode |
| **Check 3: Hardened Configuration** | Least-Privilege Profile Definition | `flags=(complain)` and loose `rUx` rules removed from `/etc/apparmor.d/opt.oztp-app.service.sh` |
| **Check 4: Active Kernel Denial** | Subshell & Living-off-the-Land Prevention | `/opt/oztp-app/service.sh --trigger-hook` blocked; `/opt/oztp-app/compromised.txt` not created |
| **Check 5: Audit Telemetry** | Forensic Non-Repudiation | `apparmor="DENIED"` AVC events recorded in `auditd` or `journalctl` |

---

## 5. Troubleshooting & Clean State Reset

- **Profile fails to reload (`apparmor_parser` syntax error):**
  Check for missing commas at the end of rules or unbalanced curly braces `{}` in `/etc/apparmor.d/opt.oztp-app.service.sh`. Run `sudo apparmor_parser -v -r /etc/apparmor.d/opt.oztp-app.service.sh` to see verbose parser errors.
- **`aa-status` command not found:**
  Ensure `apparmor-utils` package is installed: `sudo apt-get install -y apparmor-utils`.
- **`compromised.txt` still exists from an earlier test:**
  Remove it manually before re-testing: `sudo rm -f /opt/oztp-app/compromised.txt`.
- **Resetting the profile to complain mode for review:**
  ```bash
  sudo aa-complain /opt/oztp-app/service.sh
  ```

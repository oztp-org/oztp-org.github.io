---
title: "Control #10: Maintain Immutable, Tested Backups & Recovery (OS-Native Immutability) — Hands-On Linux Lab"
description: "Protect backups against ransomware using filesystem immutability (chattr +i), generate SHA-256 manifests, and verify automated restore drills."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-10-backup" data-lab-title="Control #10: Immutable Backups & Recovery Verification"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

# Absolute Zero Academy: Control #10 (Linux)
## Maintain Immutable, Tested Backups & Recovery (OS-Native Immutability & Restore Verification)

**Module:** OZTP Top 10 — Control #10  
**Objectives:** OS-Native Filesystem Immutability (`chattr +i` / `lsattr`), Cryptographic Manifest Generation & Verification (`sha256sum -c`), Isolated Disaster Recovery Testing (`/var/restore-test/`), Production State Preservation (`/srv/oztp-prod/`), OS-Native Scheduled Backup Automation (`systemd.timer` / `systemd.service`), Ransomware Attack Simulation, No-Root Zero Trust Architecture  
**Time Limit:** 45 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

In modern ransomware campaigns and supply-chain compromises, adversaries no longer merely encrypt or exfiltrate production data—they deliberately target and neutralize backup repositories first. If backup systems are writeable, an attacker who obtains administrative credentials will execute wiper scripts, delete snapshot catalogs, or replace legitimate archives with corrupted or encrypted payloads before detonating encryption on production workloads.

### The Third-Party Agent Fallacy
Traditional enterprise backup architectures rely heavily on third-party user-space backup agents running with root privileges:
1. **User-Space Fragility:** Privileged attackers or root-level malware can kill backup processes (`kill -9`), disable backup network services, or alter configuration files storing repository locations.
2. **Untested Restores (Schrödinger's Backup):** The condition of any backup remains unknown until that backup is restored. Backups taken without automated cryptographic verification and periodic restore drills frequently fail during actual catastrophic recovery operations due to silent bit rot, truncated files, or altered database locks.
3. **Writable Repositories:** When backup directories are mounted with standard read-write permissions, any local process executing as UID 0 (`root`) can erase the entire recovery archive (`rm -rf /var/backups/*`).

### The No-Root Zero Trust Solution
The Open Zero Trust Project enforces **OS-Native Filesystem Immutability and Cryptographically Verified Recovery Drills**:
- **OS-Native Inode Immutability (`chattr +i`):** Ext4 and XFS filesystems provide kernel-enforced inode attribute flags. When a file is marked immutable with `chattr +i`, the Linux kernel unconditionally forbids modification, deletion, overwriting, truncation, link creation, or renaming. **Even UID 0 (`root`) cannot modify or delete an immutable file without explicitly clearing the immutable flag via `chattr -i`.**
- **Cryptographic Manifest Verification (`sha256sum -c`):** Every backup archive is cryptographically sealed with a SHA-256 hash manifest. The manifest itself is locked with `chattr +i` alongside the archive, ensuring that any tampering or silent bit corruption is mathematically detected prior to restore.
- **Isolated Restore Drills (`/var/restore-test/`):** Validating the recovery process in an isolated sandbox ensures that data-at-rest archives can be decompressed and extracted, and that restored configuration files and databases match production source hashes byte-for-byte.
- **Native systemd Timers (`systemd.timer`):** Replaces legacy, unmonitored cron jobs with structured systemd timers that provide integrated logging to `journald`, execution isolation, and predictable failure telemetry without third-party agent bloat.

---

## 2. Lab Objectives & Automated Grading Criteria

Your objective is to inspect a fragile and unverified backup baseline on an Ubuntu 24.04 server hosting simulated production ledger data, generate a fresh verified production archive, seal it with a cryptographic SHA-256 manifest, lock both files with kernel-enforced immutability (`chattr +i`), validate recovery through an isolated restore drill into `/var/restore-test/`, and enable an automated systemd backup timer.

### Target Grading Checks
The grading script (`python3 verify.py`) evaluates 5 automated checks:
1. **Backup Archive & Manifest Existence:** Confirms `/var/backups/oztp/oztp-prod-latest.tar.gz` and `/var/backups/oztp/SHA256SUMS` exist, are regular files, and are non-empty.
2. **Cryptographic Manifest Verification:** Confirms `sha256sum -c SHA256SUMS` passes cleanly with zero checksum mismatches or corruption.
3. **OS-Native Immutability Enforced:** Confirms `lsattr` verifies the immutable attribute (`i`) is actively set on both `/var/backups/oztp/oztp-prod-latest.tar.gz` and `/var/backups/oztp/SHA256SUMS`.
4. **Isolated Restore Drill Verified:** Confirms `/var/restore-test/` contains restored production files (`app-config.yaml` and `ledger.db`) matching production source hashes in `/srv/oztp-prod/`.
5. **Scheduled Backup Timer Active:** Confirms the systemd timer `oztp-backup.timer` is enabled across reboots and actively scheduled.

---

## 3. Step-by-Step Remediation Walkthrough

### Step 1: Discover the Fragile Backup Posture
Begin by inspecting the production directory and the existing backup repository:
```bash
# Inspect production configuration and database files
ls -la /srv/oztp-prod/
cat /srv/oztp-prod/app-config.yaml

# Inspect existing backup directory
ls -la /var/backups/oztp/

# Check filesystem attributes on existing backup archive and manifest
lsattr /var/backups/oztp/*

# Test cryptographic verification of the current manifest
cd /var/backups/oztp
sha256sum -c SHA256SUMS

# Check the restore drill sandbox and systemd timer status
ls -la /var/restore-test/
systemctl status oztp-backup.timer --no-pager
```

Notice the critical security posture failures:
- `/var/backups/oztp/oztp-prod-latest.tar.gz` and `SHA256SUMS` lack the immutable flag (`i`). Any process with root access can delete or overwrite them.
- `sha256sum -c SHA256SUMS` fails with `FAILED: checksum did not match`. The manifest is corrupted, planted, or outdated.
- `/var/restore-test/` is empty; no disaster recovery restore drill has been executed.
- `oztp-backup.timer` is disabled and inactive, leaving backups dependent on manual intervention.

---

### Step 2: Create a Fresh Production Backup Archive
Generate a fresh archive of the simulated production directory `/srv/oztp-prod/`:

1. Ensure the backup directory exists and unlock any existing files:
```bash
sudo mkdir -p /var/backups/oztp
sudo chattr -i /var/backups/oztp/* 2>/dev/null || true
```

2. Package all files from `/srv/oztp-prod/` into `/var/backups/oztp/oztp-prod-latest.tar.gz`:
```bash
sudo tar -czf /var/backups/oztp/oztp-prod-latest.tar.gz -C /srv/oztp-prod .
```

3. Confirm archive creation:
```bash
ls -lh /var/backups/oztp/oztp-prod-latest.tar.gz
tar -tzf /var/backups/oztp/oztp-prod-latest.tar.gz
```

---

### Step 3: Generate and Cryptographically Verify the SHA-256 Manifest
Generate a cryptographically sound SHA-256 manifest to protect against tampering and data corruption:

1. Navigate to `/var/backups/oztp/` and compute the hash:
```bash
cd /var/backups/oztp
sha256sum oztp-prod-latest.tar.gz | sudo tee SHA256SUMS > /dev/null
```

2. Verify that the manifest validates cleanly:
```bash
sha256sum -c SHA256SUMS
```
Expected output:
```
oztp-prod-latest.tar.gz: OK
```

---

### Step 4: Lock Backup Archive & Manifest with OS-Native Immutability (`chattr +i`)
Apply kernel-level immutable attributes to prevent any user or process—including UID 0 (`root`)—from altering or deleting the backup files:

1. Set the immutable attribute on the archive and its cryptographic manifest:
```bash
sudo chattr +i /var/backups/oztp/oztp-prod-latest.tar.gz /var/backups/oztp/SHA256SUMS
```

2. Inspect the filesystem attributes with `lsattr`:
```bash
lsattr /var/backups/oztp/
```
Expected output:
```
----i---------e------- /var/backups/oztp/oztp-prod-latest.tar.gz
----i---------e------- /var/backups/oztp/SHA256SUMS
```
The letter `i` indicates that the Linux kernel is enforcing write, truncate, and deletion protection directly at the filesystem inode layer.

---

### Step 5: Perform an Isolated Restore Drill in `/var/restore-test/`
Validate disaster recovery readiness by performing a complete restore drill into `/var/restore-test/`:

1. Extract the verified backup archive into the isolated directory:
```bash
sudo mkdir -p /var/restore-test
sudo tar -xzf /var/backups/oztp/oztp-prod-latest.tar.gz -C /var/restore-test/
```

2. Verify that all production files were successfully extracted:
```bash
ls -la /var/restore-test/
```

3. Compare the cryptographic hashes of restored files against the production source files:
```bash
sha256sum /srv/oztp-prod/app-config.yaml /var/restore-test/app-config.yaml
sha256sum /srv/oztp-prod/ledger.db /var/restore-test/ledger.db
```
Both pairs of files must yield identical SHA-256 digests.

---

### Step 6: Deploy and Enable Scheduled systemd Backup Automation
Ensure automated daily backups are executed reliably using OS-native systemd timers:

1. Review the automated backup script `/usr/local/bin/oztp-backup.sh`:
```bash
cat /usr/local/bin/oztp-backup.sh
```

2. Review the systemd service `/etc/systemd/system/oztp-backup.service` and timer `/etc/systemd/system/oztp-backup.timer`:
```bash
cat /etc/systemd/system/oztp-backup.service
cat /etc/systemd/system/oztp-backup.timer
```

3. Reload systemd configuration, enable, and start the backup timer:
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now oztp-backup.timer
```

4. Confirm the timer is active and scheduled:
```bash
systemctl is-active oztp-backup.timer
systemctl is-enabled oztp-backup.timer
systemctl list-timers --all | grep oztp
```

---

### Step 7: Run Automated Verification
Execute the grading script to verify that all 5 checks pass:
```bash
python3 verify.py
```

To submit the official grade to the Absolute Zero Academy orchestrator:
```bash
python3 verify.py --submit
```

---

## 4. Security Verification & Ransomware Attack Simulation

To experience why OS-native immutability is essential for Zero Trust resilience, simulate a privileged ransomware wiping attempt against the backup files.

### Simulation A: Attempt to Delete or Truncate Immutable Backup
Even with full `sudo` root privileges, attempt to delete or overwrite the backup archive:
```bash
# Attempt to delete the immutable archive
sudo rm -f /var/backups/oztp/oztp-prod-latest.tar.gz

# Attempt to truncate or overwrite the manifest
sudo truncate -s 0 /var/backups/oztp/SHA256SUMS
sudo echo "tampered" > /var/backups/oztp/SHA256SUMS
```
In both cases, the Linux kernel blocks the operation immediately:
```
rm: cannot remove '/var/backups/oztp/oztp-prod-latest.tar.gz': Operation not permitted
truncate: cannot truncate '/var/backups/oztp/SHA256SUMS': Operation not permitted
bash: /var/backups/oztp/SHA256SUMS: Operation not permitted
```

### Simulation B: Silent Corruption Detection
If an adversary somehow modifies bytes in an archive during transit, `sha256sum -c` immediately detects the mismatch and aborts restoration before corrupted data can contaminate production systems.

---

## 5. Official Verification Receipt

Upon passing all 5 checks with `python3 verify.py --submit`, you will receive an official verification token:
```
================================================================================
  OPEN ZERO TRUST PROJECT (OZTP) - LAB VERIFICATION: az-lin-10-backup
  Control #10: Maintain Immutable, Tested Backups & Recovery (OS-Native Immutability & Restore Verification)
================================================================================
  Student ID       : student-user
  Instance Name    : oztp-bak-student-user-a1b2c3
  Timestamp        : 2026-12-10T08:30:00.000000+00:00
  Evaluation Score : 100% (5/5 checks passed)
  Final Status     : PASSED
--------------------------------------------------------------------------------
  DETAILED CONTROLS EVALUATION:
  1. [ PASS ] Backup Archive & Manifest Existence
     Details: Backup archive 'oztp-prod-latest.tar.gz' and manifest 'SHA256SUMS' verified.
  2. [ PASS ] Cryptographic Manifest Verification
     Details: Cryptographic manifest verified cleanly: SHA-256 matches 'oztp-prod-latest.tar.gz'.
  3. [ PASS ] OS-Native Immutability Enforced
     Details: OS-native immutability attributes (+i) confirmed on 'oztp-prod-latest.tar.gz' and 'SHA256SUMS' via lsattr.
  4. [ PASS ] Isolated Restore Drill Verified
     Details: Isolated restore drill verified: production files ('app-config.yaml', 'ledger.db') successfully extracted into '/var/restore-test' with matching SHA-256 cryptographic hashes.
  5. [ PASS ] Scheduled Backup Timer Active
     Details: Systemd backup timer 'oztp-backup.timer' is enabled and actively scheduled.
================================================================================
  Official OZTP Verification Receipt: OZTP-BAK-7A8B9C0D1E2F
================================================================================
```

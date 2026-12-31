---
title: Hands-On Zero Trust Lab Catalog — Absolute Zero Academy
description: Practice, enforce, and verify the OZTP Top 10 Zero Trust Controls on ephemeral Linux (Ubuntu 24.04 LTS) and Windows Server Core Spot VMs with automated pass/fail grading and cryptographic completion tokens.
---

# Absolute Zero Academy: Hands-On Lab Catalog

*Open, browser-launched Linux and Windows security engineering labs powered by ephemeral cloud infrastructure.*

<div class="oztp-orchestrator-status"></div>

The **Absolute Zero Academy** hands-on labs provide isolated, disposable sandboxes to configure, test, break, and verify core Zero Trust controls in live enterprise environments. Each lab spins up an on-demand **Ubuntu 24.04 LTS** or **Windows Server Core 2022** Spot VM running on Google Cloud Platform, pre-configured with real-world misconfigurations, vulnerable baselines, or attack simulations.

Students interact with the instance over standard SSH (with IAP tunneling for Windows), follow step-by-step hardened implementation guides, and execute automated grading scripts (`python3 /home/student/verify.py --submit` on Linux or `powershell.exe -File C:\oztp\verify.ps1 -Submit` on Windows) that validate each check and award cryptographic completion tokens.

---

## Dual-Track Curriculum: Linux vs. Windows Server Core

Enterprise environments are heterogeneous. Absolute Zero Academy offers two specialized implementation tracks:

- **🐧 Linux Track (Ubuntu 24.04 LTS):** OS-native hardening with OpenSSH (`sshd`), PAM, AppArmor, nftables/UFW, LUKS2 disk encryption, and kernel-level `auditd`.
- **🪟 Windows Server Core Track (Windows Server Core 2022/2025):** Headless Windows administration via PowerShell, Windows OpenSSH Server (`administrators_authorized_keys`), strict `icacls` security descriptors, Remote Desktop (RDP / NLA) lockdown, BitLocker, and Windows Defender Application Control (WDAC).

### OS Track Availability &amp; Roadmap

Starting with **Control #1 ("Enforce Phishing-Resistant MFA &amp; Harden Remote Access")**, students can choose right from the start between the Linux Track and the Windows Server Core Track. Additional Windows Server Core tracks are rolling out across all 10 controls.

| Control # | Control Title | CISA Pillar | Linux Track (Ubuntu) | Windows Server Core Track |
| :---: | :--- | :--- | :---: | :---: |
| **#1** | Enforce Phishing-Resistant MFA &amp; Harden Remote Access | Identity | <span class="oztp-badge--pass">LIVE</span> [az-lin-01-mfa](az-lin-01-mfa.md) | <span class="oztp-badge--pass">LIVE</span> [az-win-01-mfa](az-win-01-mfa.md) |
| **#2** | Asset &amp; Cryptographic Inventory | Devices | <span class="oztp-badge--pass">LIVE</span> [az-lin-02-inventory](az-lin-02-inventory.md) | <span class="oztp-badge--pending">COMING SOON (WinRM &amp; Certs)</span> |
| **#3** | Least Privilege &amp; Admin Hygiene | Identity | <span class="oztp-badge--pass">LIVE</span> [az-lin-03-leastpriv](az-lin-03-leastpriv.md) | <span class="oztp-badge--pending">COMING SOON (JEA / LAPS / gMSA)</span> |
| **#4** | Data Encryption &amp; Hybrid PQ-TLS | Data | <span class="oztp-badge--pass">LIVE</span> [az-lin-04-encrypt](az-lin-04-encrypt.md) | <span class="oztp-badge--pending">COMING SOON (BitLocker &amp; Post-Quantum TLS)</span> |
| **#5** | OS-Native Application Control | Devices + Apps | <span class="oztp-badge--pass">LIVE</span> [az-lin-05-appcontrol](az-lin-05-appcontrol.md) | <span class="oztp-badge--pending">COMING SOON (WDAC &amp; AppLocker)</span> |
| **#6** | Automated Patch Management | Devices | <span class="oztp-badge--pass">LIVE</span> [az-lin-06-patch](az-lin-06-patch.md) | <span class="oztp-badge--pending">COMING SOON (PSWindowsUpdate)</span> |
| **#7** | Immediate Access Revocation | Identity | <span class="oztp-badge--pass">LIVE</span> [az-lin-07-access](az-lin-07-access.md) | <span class="oztp-badge--pending">COMING SOON (AD / Entra / Kerberos)</span> |
| **#8** | Host Network Microsegmentation | Networks | <span class="oztp-badge--pass">LIVE</span> [az-lin-08-segment](az-lin-08-segment.md) | <span class="oztp-badge--pass">LIVE</span> [az-win-02-firewall](az-win-02-firewall.md) |
| **#9** | Tamper-Resistant Logging | Visibility | <span class="oztp-badge--pass">LIVE</span> [az-lin-09-audit](az-lin-09-audit.md) | <span class="oztp-badge--pending">COMING SOON (Sysmon &amp; Event Forwarding)</span> |
| **#10** | Immutable Backups &amp; Recovery | Data | <span class="oztp-badge--pass">LIVE</span> [az-lin-10-backup](az-lin-10-backup.md) | <span class="oztp-badge--pending">COMING SOON (VSS Immutability)</span> |
| **SE** | Staging Under Siege: AI Testbed Isolation | Cloud / Staging | <span class="oztp-badge--pass">LIVE</span> [az-lin-11-staging](az-lin-11-staging.md) | <span class="oztp-badge--pending">ROADMAP</span> |

---

## Student Progress &amp; Certification Transcript

Query your live verification tokens and scores directly from our Cloud Run Orchestrator. Enter your Student ID below to review completed labs across both Linux and Windows tracks or resume in-progress sessions.

<div class="oztp-student-dashboard"></div>

---

## Zero Trust Hands-On Lab Catalog

All labs map directly to the [OZTP Top 10 Controls](../top10.md) and the [AZ Foundations Certification Blueprint](../objectives.md).

<div class="oztp-lab-grid">

  <!-- Lab 01 - Linux Track -->
  <a href="az-lin-01-mfa/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 01 &bull; Control #1 (Linux)</span>
      <span class="oztp-badge--pillar">Identity</span>
    </div>
    <h3 class="oztp-lab-card__title">Phishing-Resistant MFA &amp; FIDO2</h3>
    <p class="oztp-lab-card__desc">
      Harden OpenSSH on Ubuntu 24.04 to enforce hardware-backed FIDO2/WebAuthn keys (<code>sk-*</code>), disable legacy password and keyboard-interactive authentication, and defeat Adversary-in-the-Middle (AiTM) reverse proxies.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LIVE TRACK</span>
      <span class="oztp-badge--zone">40 Mins</span>
      <span class="oztp-badge--zone">az-lin-01-mfa</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 01 - Windows Server Core Track -->
  <a href="az-win-01-mfa/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 01 &bull; Control #1 (Windows Core)</span>
      <span class="oztp-badge--pillar">Identity</span>
    </div>
    <h3 class="oztp-lab-card__title">Phishing-Resistant MFA &amp; Remote Access</h3>
    <p class="oztp-lab-card__desc">
      Harden Windows OpenSSH Server for hardware FIDO2 keys (<code>sk-*</code>), lock down <code>administrators_authorized_keys</code> with strict <code>icacls</code>, and enforce NLA and TLS on Remote Desktop (RDP).
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🪟 Windows Core 2022</span>
      <span class="oztp-badge--pass">LIVE TRACK</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-win-01-mfa</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Windows Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 02 -->
  <a href="az-lin-02-inventory/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 02 &bull; Control #2</span>
      <span class="oztp-badge--pillar">Devices</span>
    </div>
    <h3 class="oztp-lab-card__title">Asset &amp; Cryptographic Inventory</h3>
    <p class="oztp-lab-card__desc">
      Scan and discover Shadow IT listeners bound to 0.0.0.0, remediate obsolete 1024-bit RSA private keys, and enforce modern TLS 1.3 with high-assurance ECDSA certificates.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LINUX LIVE</span>
      <span class="oztp-badge--pending">WINDOWS ROADMAP</span>
      <span class="oztp-badge--zone">40 Mins</span>
      <span class="oztp-badge--zone">az-lin-02-inventory</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 03 -->
  <a href="az-lin-03-leastpriv/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 03 &bull; Control #3</span>
      <span class="oztp-badge--pillar">Identity</span>
    </div>
    <h3 class="oztp-lab-card__title">Least Privilege &amp; Admin Hygiene</h3>
    <p class="oztp-lab-card__desc">
      Eradicate dangerous SUID/SGID binaries, audit sudoers drop-in directories (<code>/etc/sudoers.d/</code>), enforce PTY allocation isolation, and transition from standing superuser rights to No-Root Zero Trust.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LINUX LIVE</span>
      <span class="oztp-badge--pending">WINDOWS ROADMAP</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-03-leastpriv</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 04 -->
  <a href="az-lin-04-encrypt/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 04 &bull; Control #4</span>
      <span class="oztp-badge--pillar">Data</span>
    </div>
    <h3 class="oztp-lab-card__title">LUKS2 Encryption &amp; Hybrid PQ-TLS</h3>
    <p class="oztp-lab-card__desc">
      Format and mount LUKS2 dm-crypt block storage volumes for data-at-rest protection, and configure hybrid post-quantum TLS 1.3 key exchange (<code>X25519MLKEM768</code>) against Harvest-Now-Decrypt-Later adversaries.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LINUX LIVE</span>
      <span class="oztp-badge--pending">WINDOWS ROADMAP</span>
      <span class="oztp-badge--zone">40 Mins</span>
      <span class="oztp-badge--zone">az-lin-04-encrypt</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 05 -->
  <a href="az-lin-05-appcontrol/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 05 &bull; Control #5</span>
      <span class="oztp-badge--pillar">Devices + Apps</span>
    </div>
    <h3 class="oztp-lab-card__title">OS-Native Application Control</h3>
    <p class="oztp-lab-card__desc">
      Transition Linux AppArmor profiles from Complain to Enforcement mode, harden subshell and interpreter execution, and defeat supply chain and Living-off-the-Land (LOtL) payloads without signatures.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LINUX LIVE</span>
      <span class="oztp-badge--pending">WINDOWS ROADMAP</span>
      <span class="oztp-badge--zone">40 Mins</span>
      <span class="oztp-badge--zone">az-lin-05-appcontrol</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 06 -->
  <a href="az-lin-06-patch/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 06 &bull; Control #6</span>
      <span class="oztp-badge--pillar">Devices</span>
    </div>
    <h3 class="oztp-lab-card__title">Automated Patching &amp; Kernel Auditing</h3>
    <p class="oztp-lab-card__desc">
      Configure <code>unattended-upgrades</code> to enforce automated APT security origin patching, unlock held vulnerable packages, and audit pending kernel and daemon restarts with <code>needrestart</code>.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LINUX LIVE</span>
      <span class="oztp-badge--pending">WINDOWS ROADMAP</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-06-patch</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 07 -->
  <a href="az-lin-07-access/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 07 &bull; Control #7</span>
      <span class="oztp-badge--pillar">Identity</span>
    </div>
    <h3 class="oztp-lab-card__title">Immediate Access Revocation &amp; Ephemeral Sessions</h3>
    <p class="oztp-lab-card__desc">
      Execute rapid offboarding: lock compromised accounts with <code>usermod -L</code>, wipe authorized SSH keys, purge sudo privileges, and enforce shell idle timeouts (<code>TMOUT</code>) and SSH alive intervals.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LINUX LIVE</span>
      <span class="oztp-badge--pending">WINDOWS ROADMAP</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-07-access</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 08 - Linux Track -->
  <a href="az-lin-08-segment/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 08 &bull; Control #8 (Linux)</span>
      <span class="oztp-badge--pillar">Networks</span>
    </div>
    <h3 class="oztp-lab-card__title">Host Microsegmentation &amp; Lateral Movement</h3>
    <p class="oztp-lab-card__desc">
      Build host-level microsegmentation using UFW and nftables. Enforce a Default-Deny ingress posture, isolate sensitive production services, and eliminate lateral movement risk across flat networks.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LIVE TRACK</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-08-segment</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 08 - Windows Server Core Track -->
  <a href="az-win-02-firewall/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 08 &bull; Control #8 (Windows Core)</span>
      <span class="oztp-badge--pillar">Networks</span>
    </div>
    <h3 class="oztp-lab-card__title">Host Firewall &amp; Microsegmentation</h3>
    <p class="oztp-lab-card__desc">
      Enforce host-based microsegmentation via Windows Defender Firewall with Advanced Security (<code>NetSecurity</code>). Lock down Default-Block Inbound across profiles, decommission shadow listeners, isolate sensitive services to localhost, and verify via <code>verify.ps1</code> on a 45-minute Spot VM.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🪟 Windows Core 2022</span>
      <span class="oztp-badge--pass">LIVE TRACK</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-win-02-firewall</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Windows Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 09 -->
  <a href="az-lin-09-audit/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 09 &bull; Control #9</span>
      <span class="oztp-badge--pillar">Visibility</span>
    </div>
    <h3 class="oztp-lab-card__title">Tamper-Resistant Audit Logs (auditd)</h3>
    <p class="oztp-lab-card__desc">
      Configure kernel-level auditing with <code>auditd</code> and <code>systemd-journald</code>. Establish file watches on identity configs, track privileged <code>execve</code> system calls, and lock rules with <code>-e 2</code> immutability.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LINUX LIVE</span>
      <span class="oztp-badge--pending">WINDOWS ROADMAP</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-09-audit</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 10 -->
  <a href="az-lin-10-backup/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 10 &bull; Control #10</span>
      <span class="oztp-badge--pillar">Data</span>
    </div>
    <h3 class="oztp-lab-card__title">Immutable Backups &amp; Disaster Recovery</h3>
    <p class="oztp-lab-card__desc">
      Shield backup archives against ransomware using ext4 filesystem immutability (<code>chattr +i</code>), calculate cryptographic SHA-256 manifests, and automate periodic restore verification drills.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LINUX LIVE</span>
      <span class="oztp-badge--pending">WINDOWS ROADMAP</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-10-backup</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 11 - Special Edition: Staging Under Siege -->
  <a href="az-lin-11-staging/" id="upcoming-labs" class="oztp-lab-card" style="border: 2px solid var(--accent-indigo, #4051b5);">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Special Edition &bull; AI Testbed Defense</span>
      <span class="oztp-badge--pillar">Cloud / Staging</span>
    </div>
    <h3 class="oztp-lab-card__title">Staging Under Siege: Containing a Compromised Credential</h3>
    <p class="oztp-lab-card__desc">
      Harden AI evaluation testbeds against credential compromise. Enforce No-Root Zero Trust (NRZT), isolate mock Gemini 4 Hydrogen/Carbon artifacts from production using POSIX ACLs, block outbound data exfiltration with kernel default-deny <code>nftables</code> egress, and deploy canary tripwires.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">🐧 Ubuntu 24.04</span>
      <span class="oztp-badge--pass">LINUX LIVE</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-11-staging</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Linux Lab &amp; Guide &rarr;</span>
    </div>
  </a>

</div>

---

## Lab Architecture &amp; Execution Lifecycle

```
+-----------------------------------------------------------------------------------+
| 1. Student Portal (oztp.org/labs/)                                                |
|    - Clicks "Launch Lab VM" on Linux or Windows track                             |
|    - Browser issues POST https://oztp-lab-orchestrator-hctvfawurq-uc.a.run.app    |
+-----------------------------------------------------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
| 2. Cloud Run Orchestrator Service                                                 |
|    - Inserts preemptible Spot VM (e2-small, Ubuntu 24.04 or Windows Core 2022)    |
|    - Injects custom startup-script (stages broken baseline + verify grader)       |
|    - Schedules Cloud Tasks HTTP callback for 45-minute auto-termination           |
|    - Returns instance name and SSH connect instructions                           |
+-----------------------------------------------------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
| 3. Ephemeral Spot VM (Student SSH / IAP Session)                                  |
|    - Student executes implementation tasks per the Student Guide                  |
|    - Redundant local watchdog: shutdown -h +45 (Linux) or shutdown.exe /s (Win)   |
|    - Student executes automated verification grader:                              |
|        Linux:   python3 /home/student/verify.py --submit                          |
|        Windows: powershell.exe -File C:\oztp\verify.ps1 -Submit                   |
|    - Verifier checks system state, posts score to Cloud Run, issues token         |
+-----------------------------------------------------------------------------------+
```

### Self-Destruct Safety Guarantees
All labs run on isolated, disposable infrastructure. To prevent runaway compute charges and ensure student privacy:
1. **Cloud Tasks Queue Callback:** Orchestrator schedules a deletion webhook at `T+45m`.
2. **In-VM Watchdog:** Startup scripts execute `shutdown -h +45` (Linux) or `& shutdown.exe /s /t 2700` (Windows) upon boot.
3. **Manual Destruction:** Students can tear down their active instance at any time via the *Destroy Lab Early* button.

---

## Framework Alignment Matrix

| Lab ID | OS Platform | OZTP Control | CISA ZTMM Pillar | CIS Controls v8 | NIST SP 800-207 |
|:---|:---|:---|:---|:---|:---|
| **az-lin-01-mfa** | Ubuntu 24.04 | #1 — MFA on Everything | Identity | 6.3, 6.4 | Tenet 1, 6 |
| **az-win-01-mfa** | Windows Core 2022 | #1 — MFA &amp; Remote Access | Identity | 6.3, 6.4, 5.4 | Tenet 1, 6 |
| **az-lin-02-inventory** | Ubuntu 24.04 | #2 — Device &amp; Crypto Inventory | Devices | 1.1, 1.2 | Tenet 2 |
| **az-lin-03-leastpriv** | Ubuntu 24.04 | #3 — Least Privilege &amp; Admin | Identity | 5.4, 6.8 | Tenet 3 |
| **az-lin-04-encrypt** | Ubuntu 24.04 | #4 — Data Encryption &amp; TLS | Data | 3.10, 3.11 | Tenet 4, 7 |
| **az-lin-05-appcontrol** | Ubuntu 24.04 | #5 — Application Control | Devices + Applications | 2.5, 2.6 | Tenet 1, 5 |
| **az-lin-06-patch** | Ubuntu 24.04 | #6 — Automated Patching | Devices | 7.1, 7.2 | Tenet 2 |
| **az-lin-07-access** | Ubuntu 24.04 | #7 — Ephemeral Access | Identity | 5.3, 6.2 | Tenet 3, 6 |
| **az-lin-08-segment** | Ubuntu 24.04 | #8 — Network Microsegmentation | Networks | 12.1, 12.2 | Tenet 5 |
| **az-win-02-firewall** | Windows Core 2022 | #8 — Network Microsegmentation | Networks | 12.1, 12.2 | Tenet 5 |
| **az-lin-09-audit** | Ubuntu 24.04 | #9 — Tamper-Resistant Logging | Visibility &amp; Analytics | 8.2, 8.5 | Tenet 7 |
| **az-lin-10-backup** | Ubuntu 24.04 | #10 — Immutable Backups | Data | 11.1, 11.2 | Tenet 4 |
| **az-lin-11-staging** | Ubuntu 24.04 | Special Edition — Staging Under Siege | Cloud / Networks / Identity | 3.3, 5.4, 9.2, 12.1 | Tenet 1, 3, 5 |

---

<div class="oztp-next-step">
  <div class="oztp-next-step__eyebrow">Ready to start?</div>
  <div class="oztp-next-step__title">Begin with Control #1: Phishing-Resistant MFA</div>
  <div class="oztp-next-step__desc">
    Choose your platform track to eradicate password spray and AiTM reverse proxy attacks with hardware-backed FIDO2 security keys:
  </div>
  <div class="oztp-next-step__actions">
    <a href="az-lin-01-mfa/" class="oztp-btn oztp-btn--primary">Start Linux Lab (az-lin-01-mfa) &rarr;</a>
    <a href="az-win-01-mfa/" class="oztp-btn oztp-btn--primary">Start Windows Lab (az-win-01-mfa) &rarr;</a>
    <a href="../absolute-zero-academy/" class="oztp-btn oztp-btn--secondary">Academy Overview</a>
  </div>
</div>

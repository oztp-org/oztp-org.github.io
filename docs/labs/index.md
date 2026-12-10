---
title: Hands-On Zero Trust Lab Catalog — Absolute Zero Academy
description: Practice, enforce, and verify the OZTP Top 10 Zero Trust Controls on ephemeral Ubuntu 24.04 LTS Spot VMs with automated pass/fail grading and cryptographic completion tokens.
---

# Absolute Zero Academy: Hands-On Lab Catalog

*Open, browser-launched Linux security engineering labs powered by ephemeral cloud infrastructure.*

<div class="oztp-orchestrator-status"></div>

The **Absolute Zero Academy** hands-on labs provide isolated, disposable sandboxes to configure, test, break, and verify core Zero Trust controls in live Linux environments. Each lab spins up an on-demand **Ubuntu 24.04 LTS Spot VM** running on Google Cloud Platform, pre-configured with real-world misconfigurations, vulnerable baselines, or attack simulations.

Students interact with the instance over standard SSH, follow step-by-step hardened implementation guides, and execute automated grading scripts (`python3 /home/student/verify.py --submit`) that validate each check and award cryptographic completion tokens.

---

## Student Progress &amp; Certification Transcript

Query your live verification tokens and scores directly from our Cloud Run Orchestrator. Enter your Student ID below to review completed labs or resume in-progress sessions.

<div class="oztp-student-dashboard"></div>

---

## The 10 Linux Zero Trust Labs

All 10 labs map directly to the [OZTP Top 10 Controls](../top10.md) and the [AZ Foundations Certification Blueprint](../objectives.md).

<div class="oztp-lab-grid">

  <!-- Lab 01 -->
  <a href="az-lin-01-mfa/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 01 &bull; Control #1</span>
      <span class="oztp-badge--pillar">Identity</span>
    </div>
    <h3 class="oztp-lab-card__title">Phishing-Resistant MFA &amp; FIDO2</h3>
    <p class="oztp-lab-card__desc">
      Harden OpenSSH to enforce hardware-backed FIDO2/WebAuthn keys (<code>sk-*</code>), disable legacy password and keyboard-interactive authentication, and defeat Adversary-in-the-Middle (AiTM) reverse proxies.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">Ubuntu 24.04</span>
      <span class="oztp-badge--zone">40 Mins</span>
      <span class="oztp-badge--zone">az-lin-01-mfa</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Lab &amp; Guide &rarr;</span>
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
      <span class="oztp-badge--zone">Ubuntu 24.04</span>
      <span class="oztp-badge--zone">40 Mins</span>
      <span class="oztp-badge--zone">az-lin-02-inventory</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Lab &amp; Guide &rarr;</span>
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
      <span class="oztp-badge--zone">Ubuntu 24.04</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-03-leastpriv</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Lab &amp; Guide &rarr;</span>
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
      <span class="oztp-badge--zone">Ubuntu 24.04</span>
      <span class="oztp-badge--zone">40 Mins</span>
      <span class="oztp-badge--zone">az-lin-04-encrypt</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Lab &amp; Guide &rarr;</span>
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
      <span class="oztp-badge--zone">Ubuntu 24.04</span>
      <span class="oztp-badge--zone">40 Mins</span>
      <span class="oztp-badge--zone">az-lin-05-appcontrol</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Lab &amp; Guide &rarr;</span>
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
      <span class="oztp-badge--zone">Ubuntu 24.04</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-06-patch</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Lab &amp; Guide &rarr;</span>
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
      <span class="oztp-badge--zone">Ubuntu 24.04</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-07-access</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Lab &amp; Guide &rarr;</span>
    </div>
  </a>

  <!-- Lab 08 -->
  <a href="az-lin-08-segment/" class="oztp-lab-card">
    <div class="oztp-lab-card__eyebrow">
      <span class="oztp-lab-card__num">Lab 08 &bull; Control #8</span>
      <span class="oztp-badge--pillar">Networks</span>
    </div>
    <h3 class="oztp-lab-card__title">Host Microsegmentation &amp; Lateral Movement</h3>
    <p class="oztp-lab-card__desc">
      Build host-level microsegmentation using UFW and nftables. Enforce a Default-Deny ingress posture, isolate sensitive production services, and eliminate lateral movement risk across flat networks.
    </p>
    <div class="oztp-lab-card__meta">
      <span class="oztp-badge--zone">Ubuntu 24.04</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-08-segment</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Lab &amp; Guide &rarr;</span>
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
      <span class="oztp-badge--zone">Ubuntu 24.04</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-09-audit</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Lab &amp; Guide &rarr;</span>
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
      <span class="oztp-badge--zone">Ubuntu 24.04</span>
      <span class="oztp-badge--zone">45 Mins</span>
      <span class="oztp-badge--zone">az-lin-10-backup</span>
    </div>
    <div class="oztp-lab-card__footer">
      <span class="oztp-lab-card__action">Launch Lab &amp; Guide &rarr;</span>
    </div>
  </a>

</div>

---

## Lab Architecture &amp; Execution Lifecycle

```
+-----------------------------------------------------------------------------------+
| 1. Student Portal (oztp.org/labs/)                                                |
|    - Clicks "Launch Lab VM"                                                       |
|    - Browser issues POST https://oztp-lab-orchestrator-hctvfawurq-uc.a.run.app    |
+-----------------------------------------------------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
| 2. Cloud Run Orchestrator Service                                                 |
|    - Inserts preemptible Spot VM (e2-small, Ubuntu 24.04 LTS) in us-central1-a    |
|    - Injects custom startup-script (stages broken baseline + verify.py)           |
|    - Schedules Cloud Tasks HTTP callback for 45-minute auto-termination           |
|    - Returns instance name and SSH connect instructions                           |
+-----------------------------------------------------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
| 3. Ephemeral Spot VM (Student SSH Session)                                        |
|    - Student executes implementation tasks per the Student Guide                  |
|    - Redundant local watchdog: shutdown -h +45                                    |
|    - Student executes: python3 /home/student/verify.py --submit                   |
|    - verify.py checks system state, posts score to Cloud Run, issues token        |
+-----------------------------------------------------------------------------------+
```

### Self-Destruct Safety Guarantees
All labs run on isolated, disposable infrastructure. To prevent runaway compute charges and ensure student privacy:
1. **Cloud Tasks Queue Callback:** Orchestrator schedules a deletion webhook at `T+45m`.
2. **In-VM Linux Watchdog:** Startup scripts execute `shutdown -h +45 "OZTP lab expired"` upon boot.
3. **Manual Destruction:** Students can tear down their active instance at any time via the *Destroy Lab Early* button.

---

## Framework Alignment Matrix

| Lab ID | OZTP Control | CISA ZTMM Pillar | CIS Controls v8 | NIST SP 800-207 |
|:---|:---|:---|:---|:---|
| **az-lin-01-mfa** | #1 — MFA on Everything | Identity | 6.3, 6.4 | Tenet 1, 6 |
| **az-lin-02-inventory** | #2 — Device & Crypto Inventory | Devices | 1.1, 1.2 | Tenet 2 |
| **az-lin-03-leastpriv** | #3 — Least Privilege & Admin | Identity | 5.4, 6.8 | Tenet 3 |
| **az-lin-04-encrypt** | #4 — Data Encryption & TLS | Data | 3.10, 3.11 | Tenet 4, 7 |
| **az-lin-05-appcontrol** | #5 — Application Control | Devices + Applications | 2.5, 2.6 | Tenet 1, 5 |
| **az-lin-06-patch** | #6 — Automated Patching | Devices | 7.1, 7.2 | Tenet 2 |
| **az-lin-07-access** | #7 — Ephemeral Access | Identity | 5.3, 6.2 | Tenet 3, 6 |
| **az-lin-08-segment** | #8 — Network Microsegmentation | Networks | 12.1, 12.2 | Tenet 5 |
| **az-lin-09-audit** | #9 — Tamper-Resistant Logging | Visibility & Analytics | 8.2, 8.5 | Tenet 7 |
| **az-lin-10-backup** | #10 — Immutable Backups | Data | 11.1, 11.2 | Tenet 4 |

---

<div class="oztp-next-step">
  <div class="oztp-next-step__eyebrow">Ready to start?</div>
  <div class="oztp-next-step__title">Begin with Lab 01: Phishing-Resistant MFA</div>
  <div class="oztp-next-step__desc">
    Learn how to eradicate password spray and AiTM reverse proxy attacks by locking down Linux SSH to hardware-backed FIDO2 security keys.
  </div>
  <div class="oztp-next-step__actions">
    <a href="az-lin-01-mfa/" class="oztp-btn oztp-btn--primary">Start Lab 01 &rarr;</a>
    <a href="../absolute-zero-academy/" class="oztp-btn oztp-btn--secondary">Academy Overview</a>
  </div>
</div>

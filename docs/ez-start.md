---
title: EZ Start Zero Trust Framework
description: A practical, low-friction rollout guide, baseline assessment, native tooling catalog, and SOC 2 bridge built on the OZTP Top 10.
---

<style>
  .ez-btn { font-size: 16px; cursor: pointer; padding: 2px 6px; border: 1px solid #ccc; border-radius: 4px; background: #fff; margin: 0 2px; }
  .assessment-container { font-size: 14px; line-height: 1.6; margin-top: 1rem; }
  .question-row { margin: 6px 0 14px; }
</style>

# EZ Start Zero Trust Framework

*A practical on-ramp to Zero Trust: low-friction rollout, baseline temperature check, native No Root tooling, and a direct bridge to SOC 2 compliance.*

Zero Trust fails when it feels unreachable or demands heavy enterprise bloat. Most organizations stall when confronted with hundreds of abstract requirements from massive federal frameworks. 

The **EZ Start Framework** provides an accessible, high-impact path grounded in **No Root Zero Trust (NRZT)**. It focuses on dismantling single points of failure, eliminating standing superuser privileges, and establishing continuous verification using tools you already own. Historically distilled from the [OZTP Top 10 Zero Trust Controls](top10.md) (and evolving toward the comprehensive **Top 12 Controls / SOC 2 On-Ramp**), EZ Start structures foundational implementation into **3 manageable phases with 4 concrete steps each (12 core controls total)**. Tier 1 (Foundations) serves as the primary entry gate before optional, non-blocking progression to Tier 2 (Enforced) and Tier 3 (Continuous).

<div class="c2a-tier-legend">
  <span class="c2a-tier-legend__title">Posture Tiers:</span>
  <a href="#traditional-perimeter-security-implicit-trust-standing-privileges" class="c2a-tag c2a-tag--tier0" title="Tier 0: Legacy (Baseline) — Perimeter trust, default credentials, standing admin/root, implicit lateral access">Tier 0: Legacy</a>
  <a href="#phase-1-identity-device-gate" class="c2a-tag c2a-tag--tier1" title="Tier 1: Foundations — Phishing-resistant MFA, asset inventory, session hygiene, hardware encryption">Tier 1: Foundations</a>
  <a href="#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — Least privilege, zero standing admin, ZTNA management isolation, microsegmentation">Tier 2: Enforced</a>
  <a href="#phase-3-visibility-recovery" class="c2a-tag c2a-tag--tier3" title="Tier 3: Continuous — Continuous audit logging, machine identity posture, real-time alerting, immutable backups">Tier 3: Continuous</a>
</div>

---

## 1. Quick Implementation Guide

This low-friction sequence operationalizes foundational Zero Trust hygiene into three distinct phases: **Tier 1 (Foundations: Identity &amp; Device Gate)**, **Tier 2 (Enforced: Access &amp; Blast Radius)**, and **Tier 3 (Continuous: Visibility &amp; Recovery)**. Each phase contains **4 core steps per phase (12 core controls total)**. From day one, the invariant is simple: **prevent standing root/admin privileges, eliminate shared credentials, and enforce non-root operations.**

```
+------------------------------------------------------------------------+
|                   EZ START IMPLEMENTATION PROGRESSION                  |
|            (3 Phases × 4 Core Steps · 12 Core Controls Total)          |
+------------------------------------------------------------------------+
| Phase 1: Identity & Device Gate (Tier 1: Foundations)                  |
|   * Step 1.1 [Core]: Phishing-resistant MFA across IdP & consoles      |
|   * Step 1.2 [Core]: Device inventory & basic posture health check     |
|   * Step 1.3 [Core]: Session hygiene & dynamic re-authentication       |
|   * Step 1.4 [Core]: Hardware-bound full-disk encryption (TPM)         |
+------------------------------------------------------------------------+
| Phase 2: Access & Blast Radius (Tier 2: Enforced)                      |
|   * Step 2.1 [Core]: Least privilege & unprivileged user baseline      |
|   * Step 2.2 [Core]: App-level access vs. network access (ZTNA proxy)  |
|   * Step 2.3 [Core]: Admin account separation & zero standing root     |
|   * Step 2.4 [Core]: Host firewall & baseline micro-perimeter          |
+------------------------------------------------------------------------+
| Phase 3: Visibility & Recovery (Tier 3: Continuous)                    |
|   * Step 3.1 [Core]: Centralized tamper-resistant audit logging        |
|   * Step 3.2 [Core]: Actionable security alerting & anomaly detection  |
|   * Step 3.3 [Core]: Immutable, isolated backups (WORM / Bucket Lock)  |
|   * Step 3.4 [Core]: Scheduled disaster recovery & restore drill       |
+------------------------------------------------------------------------+
```

### Phase 1: Identity & Device Gate (Tier 1: Foundations) {: #phase-1-identity-device-gate }
Establish an uncompromised entry barrier on accounts and physical endpoints before evaluating access requests:

* **Step 1.1 — Phishing-Resistant MFA & Strong Authentication [Core Step]:** Enforce phishing-resistant multi-factor authentication (FIDO2 passkeys, WebAuthn, or hardware tokens) across primary identity providers (Google Workspace, Microsoft Entra, Okta) and cloud infrastructure consoles. Eliminate vulnerable legacy methods (SMS/voice OTP, push notifications without number matching) and mandate MFA re-authentication for all sensitive administrative actions.
  * *Hands-On Labs:* [Lab 01 (Linux): Phishing-Resistant MFA](labs/az-lin-01-mfa.md) &middot; [Lab 01 (Windows Core): MFA & Remote Access](labs/az-win-01-mfa.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #1](top10.md#1-require-multi-factor-authentication-on-everything) (evolving toward the Top 12 Controls / SOC 2 On-Ramp).
* **Step 1.2 — Basic Device Health & Posture Verification [Core Step]:** Maintain a verifiable hardware inventory of all enterprise laptops, workstations, and servers. Enforce baseline posture validation (TPM 2.0 active, Secure Boot enabled, minimum OS patch level) and configure your identity provider to deny access to unmanaged or rogue devices by default.
  * *Hands-On Labs:* [Lab 02 (Linux): Asset & Cryptographic Inventory](labs/az-lin-02-inventory.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #2](top10.md#2-know-every-device-on-your-network).
* **Step 1.3 — Session Hygiene & Dynamic Re-authentication [Core Step]:** Eliminate indefinite, persistent access sessions. Enforce sane maximum session lifetimes (e.g., 8–12 hours), automatic desktop and SSH idle timeouts, and trigger dynamic re-authentication whenever users perform high-risk actions (such as modifying IAM roles or executing administrative commands).
  * *Hands-On Labs:* [Lab 07 (Linux): Immediate Access Revocation & Session Timeouts](labs/az-lin-07-access.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #7](top10.md#7-log-everything-you-will-need-it-later).
* **Step 1.4 — Hardware-Backed Endpoint Disk Encryption [Core Step]:** Protect data at rest against physical loss or endpoint theft by enforcing OS-native full-disk encryption anchored to a hardware TPM (BitLocker with TPM PIN on Windows, LUKS2 with `systemd-cryptenroll` on Linux, FileVault on macOS). Mandate modern TLS 1.3 with hybrid post-quantum key exchange (`X25519MLKEM768`) across all services to defend against Harvest-Now-Decrypt-Later threats.
  * *Hands-On Labs:* [Lab 04 (Linux): LUKS2 Encryption & Hybrid PQ-TLS](labs/az-lin-04-encrypt.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #4](top10.md#4-encrypt-what-matters-everywhere-it-lives).

### Phase 2: Access & Blast Radius (Tier 2: Enforced) {: #phase-2-access-blast-radius }
Constrain execution environments and boundaries so that a compromised account or endpoint cannot pivot into an enterprise-wide breach:

* **Step 2.1 — Principle of Least Privilege & Standard User Baseline [Core Step]:** Remove local administrative and root rights from day-to-day workstations. Standard users execute without elevated privileges; containers and background system daemons run as unprivileged service accounts (`USER nonroot`, unprivileged systemd dynamic users) so compromised workloads cannot escalate to system takeover.
  * *Hands-On Labs:* [Lab 03 (Linux): Least Privilege & Admin Hygiene](labs/az-lin-03-leastpriv.md) &middot; [Lab 06 (Linux): Automated Patching & Least Privilege](labs/az-lin-06-patch.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #6](top10.md#6-give-everyone-the-minimum-access-they-need).
* **Step 2.2 — Application-Level Access vs. Network Access [Core Step]:** Stop exposing broad internal subnets through legacy full-tunnel VPNs. Transition to identity-aware application proxies (ZTNA) where access decisions evaluate user identity, device posture, and application sensitivity on a per-session basis.
  * *Tactical Scoping Tip:* Use iterative protect-surface mapping (the 5-step Kipling Method formalized in **ETSI TS 104 102** — Who, What, When, Where, Why, How) to define the boundaries of your critical Data, Applications, Assets, and Services (DAAS) before writing proxy rules.
  * *Hands-On Labs:* [Lab 08 (Linux): Network Microsegmentation](labs/az-lin-08-segment.md) &middot; [Lab 05 (Linux): OS-Native Application Control](labs/az-lin-05-appcontrol.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #9](top10.md#9-replace-connected-trusted-with-identity-based-access).
* **Step 2.3 — Administrative Account Separation & Zero Standing Root [Core Step]:** Disallow direct root or Domain Admin logins for routine engineering tasks. Mandate dedicated, distinct `admin-*` accounts strictly for infrastructure maintenance; completely ban email, web browsing, and routine chat tools on privileged accounts. Eliminate shared administrator passwords across engineering teams.
  * *Hands-On Labs:* [Lab 03 (Linux): Least Privilege & Admin Hygiene](labs/az-lin-03-leastpriv.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #3](top10.md#3-protect-admin-accounts-like-the-crown-jewels).
* **Step 2.4 — Host Firewall & Baseline Boundary [Core Step]:** Deploy default-deny inbound firewall policies on all hosts (`nftables`/UFW on Linux, Windows Defender Firewall on Windows). Isolate critical infrastructure components (such as backend database listeners and internal API endpoints) so that adjacent compromised nodes cannot laterally move over the local network.
  * *Hands-On Labs:* [Lab 08 (Linux): Network Microsegmentation](labs/az-lin-08-segment.md) &middot; [Lab 08 (Windows Core): Host Network Microsegmentation](labs/az-win-02-firewall.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #8](top10.md#8-divide-your-network).

### Phase 3: Visibility & Recovery (Tier 3: Continuous) {: #phase-3-visibility-recovery }
Maintain real-time situational awareness and guarantee rapid, uncompromised recovery under assume-breach conditions:

* **Step 3.1 — Centralized Tamper-Resistant Audit Logging [Core Step]:** Ship operating system, authentication, and cloud audit trails (`auditd`, Windows Event Forwarding, cloud audit logs) asynchronously over TLS to an immutable, append-only centralized log destination or SIEM. Ensure local administrators and root users possess zero permissions to alter, prune, or delete remote logs.
  * *Hands-On Labs:* [Lab 09 (Linux): Tamper-Resistant Audit Logs & auditd](labs/az-lin-09-audit.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #7](top10.md#7-log-everything-you-will-need-it-later) and [#9](top10.md#9-replace-connected-trusted-with-identity-based-access).
* **Step 3.2 — Actionable Security Alerting & Anomaly Detection [Core Step]:** Configure high-fidelity automated alerts for priority security events: sudden spikes in failed MFA attempts, unexpected administrative role assignments, root/superuser logins, and application control enforcement violations.
  * *Hands-On Labs:* [Lab 09 (Linux): Tamper-Resistant Audit Logs & auditd](labs/az-lin-09-audit.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #7](top10.md#7-log-everything-you-will-need-it-later).
* **Step 3.3 — Immutable Backups [Core Step]:** Implement tamper-proof, write-once-read-many (WORM) backups (e.g., AWS S3 Object Lock in Compliance Mode, GCP Bucket Lock, or filesystem-level immutability). Protect backup repositories with dedicated, out-of-band credentials that cannot be accessed or wiped using compromised production credentials.
  * *Hands-On Labs:* [Lab 10 (Linux): Immutable Backups & Disaster Recovery](labs/az-lin-10-backup.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #10](top10.md#10-machines-have-identities-too-secure-them).
* **Step 3.4 — Practical Recovery & Restore Drill [Core Step]:** A backup policy is only as good as its tested recovery. Execute scheduled, documented restore drills from immutable backup images to an isolated test environment. Verify SHA-256 cryptographic image manifests and measure your Recovery Time Objective (RTO) and Recovery Point Objective (RPO) under simulated disaster conditions.
  * *Hands-On Labs:* [Lab 10 (Linux): Immutable Backups & Disaster Recovery](labs/az-lin-10-backup.md)
  * *Historical Context:* Aligns with [OZTP Top 10 Control #10](top10.md#10-machines-have-identities-too-secure-them).

!!! info "Graduation Callout: What We Intentionally Exclude from EZ Start"
    The EZ Start Framework is engineered for immediate, high-leverage deployment without enterprise paralysis. To keep the on-ramp lightweight and accessible, advanced Zero Trust capabilities are deliberately excluded from EZ Start (Tier 1: Foundations) and graduate into Tier 2: Enforced and Tier 3: Continuous:
    
    * **Full ABAC Data Policy Engines:** Attribute-Based Access Control dynamic engines evaluating environmental context, risk telemetry, and complex real-time data classifications are graduate capabilities covered in **Tier 2: Enforced (Practitioner)** under CISA Data and Applications pillars.
    * **SDP & Encrypted Overlay Mesh Networks:** Scaled enterprise Software-Defined Perimeters and global BGP/WireGuard mesh overlays graduate to **Tier 2: Enforced (Practitioner)** under CISA Networks.
    * **IoT & Hardware Supply-Chain Attestation:** Cryptographic hardware supply-chain attestation (firmware TPM measurements, DICE/DAA, and embedded operational technology trust) is addressed in **Tier 3: Continuous (Architect)**.
    * **CI/CD Pipeline Hardening & Workload Identity Federation:** Eliminating static secrets in deployment pipelines via OpenID Connect (OIDC) federation, SLSA Level 3+ build provenance, and container signing (Sigstore/Cosign) is specialized in **Tier 3: Continuous (Architect: Pipeline Track)**.
    * **Automated Zero Standing Privilege (ZSP) & Daemon Containment:** Multi-party JIT elevation approval engines and real-time kernel privilege monitoring with the OZTP Privilege Monitor are specialized in **Tier 3: Continuous (Architect: NRZT Track)**.

---

<section id="choose-your-zero-trust-path" class="oztp-path-section">
  <div class="oztp-path-header">
    <h2>Choose Your Zero Trust Path</h2>
    <p>
      OZTP decouples its learning and engineering spine from compliance overlays and specialization tracks. Start with foundational endpoint hygiene in EZ Start (Tier 1: Foundations). Once organizations hit <strong>Cooling Down (24+)</strong> or <strong>Cool Blue (33+)</strong> and align with Tier 2: Enforced (Practitioner), they can optionally branch into the parallel <strong>SOC 2 Compliance Bridge</strong> overlay without blocking technical progression directly to Tier 3: Continuous (Architect) on the path toward Absolute Zero.
    </p>
  </div>

  <div class="oztp-progression" role="list" aria-label="Zero Trust phase progression advancing down the page toward Absolute Zero">

    <!-- Baseline Stage -->
    <article class="oztp-phase oztp-phase--beginning" role="listitem" id="traditional-perimeter-security-implicit-trust-standing-privileges">
      <div class="oztp-phase-top">
        <span class="oztp-phase-label">Tier 0 &middot; Legacy</span>
        <span class="oztp-phase-meta">Baseline perimeter architecture moving away from</span>
      </div>
      <h3>Traditional — Perimeter Security, Implicit Trust, Standing Privileges</h3>
      <p>
        Castle-and-moat perimeter trust, standing admin and root privileges, implicit VPN access, and unverified lateral movement. This is the legacy starting point to transition away from.
      </p>
      <div class="oztp-links">
        <a href="#oztp-phase-ez-start">Advance to Tier 1: Foundations (EZ Start) &darr;</a>
      </div>
    </article>

    <div class="oztp-connector" aria-hidden="true">
      <span class="oztp-connector-arrow">&darr;</span>
      <span>advance to foundational hygiene spine (Tier 1: Foundations)</span>
    </div>

    <!-- Academy Spine: Tier 1 -->
    <article id="oztp-phase-ez-start" class="oztp-phase oztp-phase--ez" role="listitem">
      <div class="oztp-phase-top">
        <span class="oztp-phase-label">Tier 1 &middot; Foundations</span>
        <span class="oztp-phase-meta">Identity &amp; Device Gate &middot; Universal on-ramp</span>
      </div>
      <h3>EZ Start Framework (Foundations Spine)</h3>
      <p>
        Fast, low-friction wins on real endpoints and accounts: 3 phases × 4 core steps (12 controls total) covering phishing-resistant MFA, verified device health, session timeouts, unprivileged standard accounts, ZTNA proxies, and tamper-resistant logging and backups. Serves as the primary entry gate before optional progression to Tier 2 (Enforced) and Tier 3 (Continuous).
      </p>
      <div class="oztp-links">
        <a href="#1-quick-implementation-guide">Quick Implementation Guide &darr;</a>
        <a href="#2-interactive-baseline-assessment">Interactive 12-Step Assessment &darr;</a>
        <a href="labs/index.md">Hands-On Labs &rarr;</a>
      </div>
    </article>

    <div class="oztp-connector" aria-hidden="true">
      <span class="oztp-connector-arrow">&darr;</span>
      <span>advance to operational frameworks (Tier 2: Enforced)</span>
    </div>

    <!-- Academy Spine: Tier 2 -->
    <article class="oztp-phase oztp-phase--mature" role="listitem">
      <div class="oztp-phase-top">
        <span class="oztp-phase-label">Tier 2 &middot; Enforced</span>
        <span class="oztp-phase-meta">Access &amp; Blast Radius &middot; Enterprise frameworks &amp; standards</span>
      </div>
      <h3>Frameworks &amp; Operational Bridges (Practitioner Spine)</h3>
      <p>
        Operationalizes Zero Trust across all five pillars against NIST SP 800-207, CISA ZTMM v2 (Initial to Advanced stages), and CIS Controls v8. Incorporates tactical protect-surface and flow mapping (ETSI TS 104 102 / Kipling Method) to scope critical data and services.
      </p>
      <div class="oztp-links">
        <a href="frameworks.md">Frameworks Alignment &rarr;</a>
        <a href="products/zt-assessment.md">Take ZT Maturity Assessment &rarr;</a>
      </div>
    </article>

    <!-- Sidecar Module: SOC 2 Bridge -->
    <div class="oztp-connector oztp-connector--optional" aria-hidden="true">
      <span class="oztp-connector-arrow">&#8627;</span>
      <span>parallel, optional sidecar branch off Tier 2: Enforced (Practitioner)</span>
    </div>

    <article class="oztp-phase oztp-phase--soc2" role="listitem">
      <div class="oztp-phase-top">
        <span class="oztp-phase-label">Sidecar Bridge</span>
        <span class="oztp-phase-meta">Parallel audit overlay &middot; optional &amp; non-blocking</span>
      </div>
      <h3>SOC 2 Compliance Bridge</h3>
      <p>
        Translates technical EZ Start and framework controls into AICPA Trust Services Criteria (CC6/CC7/CC8) for audit readiness. Operates as a parallel, non-blocking sidecar branch off Tier 2: Enforced (Practitioner)—organizations can adopt it as needed without delaying progression along the core technical spine.
      </p>
      <div class="oztp-links">
        <a href="#4-quick-bridge-guide-to-soc-2">Explore SOC 2 Bridge Guide &darr;</a>
      </div>
    </article>

    <div class="oztp-connector" aria-hidden="true">
      <span class="oztp-connector-arrow">&darr;</span>
      <span>main spine continues from Tier 2 &rarr; advance to containment &amp; delivery tracks (Tier 3: Continuous)</span>
    </div>

    <!-- Academy Spine: Tier 3 -->
    <article class="oztp-phase oztp-phase--advanced" role="listitem">
      <div class="oztp-phase-top">
        <span class="oztp-phase-label">Tier 3 &middot; Continuous</span>
        <span class="oztp-phase-meta">Visibility &amp; Recovery &middot; Deep containment &amp; delivery security</span>
      </div>
      <h3>Architect: NRZT &amp; CI/CD Pipelines (Sibling Specializations)</h3>
      <p>
        Senior engineering specializations spanning two peer tracks: (1) <strong>No Root Zero Trust (NRZT)</strong> for Zero Standing Privilege (ZSP), ephemeral JIT elevation, and kernel code integrity via WDAC/AppArmor; and (2) <strong>CI/CD Pipeline Security</strong> for OIDC workload federation, SLSA build provenance, and container signing.
      </p>
      <div class="oztp-links">
        <a href="no-root-zero-trust.md">Read NRZT Doctrine &rarr;</a>
        <a href="products/privilege-monitor.md">OZTP Privilege Monitor &rarr;</a>
        <a href="absolute-zero-academy.md">Academy Specializations &rarr;</a>
      </div>
    </article>

    <div class="oztp-connector" aria-hidden="true">
      <span class="oztp-connector-arrow">&darr;</span>
      <span>advance to continuous verification ideal (Absolute Zero)</span>
    </div>

    <!-- Destination -->
    <article class="oztp-phase oztp-phase--final" role="listitem">
      <div class="oztp-phase-top">
        <span class="oztp-phase-label">Destination</span>
        <span class="oztp-phase-meta">Theoretical maturity ideal</span>
      </div>
      <h3>Absolute Zero (AZ) — Verifiable, Continuous Zero Trust</h3>
      <p>
        The theoretical limit of full Zero Trust maturity: access decisions continuously evaluated via hardware-bound cryptographic identities, real-time telemetry, automated orchestration, and an immutable, append-only WORM audit ledger.
      </p>
      <div class="oztp-links">
        <a href="absolute-zero.md">Absolute Zero Maturity Model &rarr;</a>
        <a href="absolute-zero-academy.md">Absolute Zero Academy &rarr;</a>
      </div>
    </article>

  </div>
</section>

---

## 2. Interactive Baseline Assessment

Rate your current posture across the 3 phases and 12 steps using the 4-tier temperature scale below to identify immediate gaps and track your progress toward **Cool Blue** (36 points total):

* **🔴 Not Cool (0 pts):** Tier 0: Legacy — No control in place; implicit trust or standing superuser access.
* **🟠 Started Cooling (1 pt):** Transitional — Partial implementation or planning in progress.
* **🟡 Cooling Down (2 pts):** Tier 1/2: Enforced — Core control enforced across the majority of the environment.
* **🔵 Cool Blue (3 pts):** Tier 3: Continuous — Fully implemented, hardware-attested, automated, and continuously monitored.

<div class="assessment-container">

<h4 style="margin: 1.2rem 0 0.6rem; color: var(--md-primary-fg-color, #3f51b5);">Phase 1: Identity &amp; Device Gate (Tier 1: Foundations)</h4>

<p>1. <strong>Step 1.1 — Multi-Factor Authentication [Core]:</strong> How is phishing-resistant MFA enforced across IdP, cloud consoles, and elevation gates?</p>
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q1')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q1')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q1')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q1')">🔵</button>
   </div>

<p>2. <strong>Step 1.2 — Device Inventory &amp; Health [Core]:</strong> Do you maintain a verified hardware inventory and block unmanaged endpoints by default?</p>
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q2')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q2')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q2')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q2')">🔵</button>
   </div>

<p>3. <strong>Step 1.3 — Session Hygiene &amp; Re-auth [Core]:</strong> Are session lifetimes constrained, with automatic idle lockouts and re-authentication on sensitive elevation?</p>
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q3')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q3')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q3')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q3')">🔵</button>
   </div>

<p>4. <strong>Step 1.4 — Endpoint Disk Encryption [Core]:</strong> Is data at rest protected by TPM-backed full-disk encryption (BitLocker/LUKS2) and in-transit with modern TLS 1.3?</p>
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q4')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q4')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q4')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q4')">🔵</button>
   </div>

<h4 style="margin: 1.4rem 0 0.6rem; color: var(--md-primary-fg-color, #3f51b5);">Phase 2: Access &amp; Blast Radius (Tier 2: Enforced)</h4>

<p>5. <strong>Step 2.1 — Least Privilege Baseline [Core]:</strong> Are standard users stripped of local administrative rights, and do background daemons run non-root?</p>
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q5')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q5')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q5')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q5')">🔵</button>
   </div>

<p>6. <strong>Step 2.2 — App-Level Access vs. Network (ZTNA) [Core]:</strong> Have you replaced broad, full-tunnel VPNs with identity-aware application proxies evaluating context per session?</p>
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q6')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q6')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q6')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q6')">🔵</button>
   </div>

<p>7. <strong>Step 2.3 — Admin Account Separation [Core]:</strong> Are admin accounts segregated into dedicated `admin-*` identities with zero standing root and no shared passwords?</p>
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q7')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q7')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q7')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q7')">🔵</button>
   </div>

<p>8. <strong>Step 2.4 — Host Firewall &amp; Boundary [Core]:</strong> Are host firewalls enforcing default-deny inbound rules and isolating sensitive backend database/management ports?</p>
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q8')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q8')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q8')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q8')">🔵</button>
   </div>

<h4 style="margin: 1.4rem 0 0.6rem; color: var(--md-primary-fg-color, #3f51b5);">Phase 3: Visibility &amp; Recovery (Tier 3: Continuous)</h4>

<p>9. <strong>Step 3.1 — Tamper-Resistant Logging [Core]:</strong> Are system and auth logs shipped asynchronously to a remote, write-only SIEM that local superusers cannot alter or wipe?</p>
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q9')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q9')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q9')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q9')">🔵</button>
   </div>

<p>10. <strong>Step 3.2 — Actionable Security Alerting [Core]:</strong> Are automated alerts triggered for high-risk anomalies such as failed MFA spikes, new admin creation, and root logins?</p>
    <div class="question-row">
      <button class="ez-btn" onclick="updateScore(this, 0, 'q10')">🔴</button>
      <button class="ez-btn" onclick="updateScore(this, 1, 'q10')">🟠</button>
      <button class="ez-btn" onclick="updateScore(this, 2, 'q10')">🟡</button>
      <button class="ez-btn" onclick="updateScore(this, 3, 'q10')">🔵</button>
    </div>

<p>11. <strong>Step 3.3 — Immutable Backups [Core]:</strong> Are backups stored on tamper-proof WORM/Object Lock storage isolated with dedicated, out-of-band credentials?</p>
    <div class="question-row">
      <button class="ez-btn" onclick="updateScore(this, 0, 'q11')">🔴</button>
      <button class="ez-btn" onclick="updateScore(this, 1, 'q11')">🟠</button>
      <button class="ez-btn" onclick="updateScore(this, 2, 'q11')">🟡</button>
      <button class="ez-btn" onclick="updateScore(this, 3, 'q11')">🔵</button>
    </div>

<p>12. <strong>Step 3.4 — Recovery &amp; Restore Drill [Core]:</strong> Do you regularly execute documented recovery drills from backup images to an isolated sandbox to test RTO/RPO and data integrity?</p>
    <div class="question-row">
      <button class="ez-btn" onclick="updateScore(this, 0, 'q12')">🔴</button>
      <button class="ez-btn" onclick="updateScore(this, 1, 'q12')">🟠</button>
      <button class="ez-btn" onclick="updateScore(this, 2, 'q12')">🟡</button>
      <button class="ez-btn" onclick="updateScore(this, 3, 'q12')">🔵</button>
    </div>

---

### Your Progress: <span id="combined-score">0</span> / 36
<div style="height: 20px; background: #ddd; border-radius: 10px; overflow: hidden; margin-bottom: 20px;">
  <div id="progress-bar" style="width: 0%; height: 100%; background: #3366ff; transition: width 0.3s;"></div>
</div>

<div style="display: flex; justify-content: space-between; font-size: 0.85rem; color: #666; margin-bottom: 1.5rem;">
  <span>🔴 Not Cool (0–11) &middot; Tier 0: Legacy</span>
  <span>🟠 Started Cooling (12–23) &middot; Transitional</span>
  <span>🟡 Cooling Down (24–32) &middot; Tier 1/2: Enforced</span>
  <span>🔵 Cool Blue (33–36) &middot; Tier 3: Continuous</span>
</div>

  <div style="text-align: center; margin-bottom: 1rem;">
    <a href="https://oztp-control-platform-651946913194.us-east1.run.app/assessments" 
       style="padding: 10px 20px; background: #3366ff; color: white; text-decoration: none; border-radius: 5px; font-weight: 600;">
       Save to Control Platform Dashboard
    </a>
  </div>
</div>

<script>
  let scores = {};
  function updateScore(btn, value, id) {
    scores[id] = value;
    let total = Object.values(scores).reduce((a, b) => a + b, 0);
    document.getElementById('combined-score').innerText = total;
    document.getElementById('progress-bar').style.width = (total / 36) * 100 + "%";
    
    // Find the closest row container and only clear buttons within it
    const row = btn.closest('.question-row');
    row.querySelectorAll('button').forEach(b => {
      b.style.backgroundColor = "#fff";
      b.style.borderColor = "#ccc";
    });
    
    // Set clicked button to green
    btn.style.backgroundColor = "#c8e6c9"; 
    btn.style.borderColor = "#2e7d32";
  }
</script>

---

## 3. Recommended OS & 3rd-Party Apps (No Root ZT)

The No Root Zero Trust (NRZT) philosophy prioritizes built-in OS security controls and lightweight, non-invasive open-source utilities over bloated third-party kernel agents. Invasive third-party agents often run with unconstrained superuser rights, introduce kernel stability hazards, and create single points of failure.

The table below outlines recommended native capabilities, vetted open-source/lightweight options, and anti-patterns to eliminate across the EZ Start phases and steps:

| Step & Control Focus | Built-in OS Controls | Lightweight / Open-Source Tools | Avoid |
| :--- | :--- | :--- | :--- |
| **Phase 1: MFA & Auth (Step 1.1 · Tier 1: Foundations)** | Windows Hello for Business (TPM/FIDO2), macOS Touch ID / Secure Enclave, Linux PAM (`pam_u2f`). | FIDO2 / WebAuthn hardware passkeys (YubiKey), Aegis Authenticator, Bitwarden, Step-CA (SSH/mTLS). | SMS/voice OTP, push notifications without number matching, exempting admins from MFA. |
| **Phase 1: Device Health (Step 1.2 · Tier 1: Foundations)** | TPM 2.0 attestation, Secure Boot / Measured Boot, Windows Health Attestation, Linux `dm-verity`. | `osquery`, Fleet (read-only SQL queries of OS posture), smallstep `step-agent`. | Unmanaged BYOD without cryptographic posture checks, running custom root posture daemon scripts. |
| **Phase 1: Session Hygiene (Step 1.3 · Tier 1: Foundations)** | PAM `pam_tally2` / `pam_faillock`, Linux TMOUT environment locks, Windows Group Policy screen saver timeout. | IdP Conditional Access session lifetime policies, Boundary session proxies. | Permanent indefinite web cookies, unconstrained SSH keep-alive without re-auth. |
| **Phase 1: Disk Encryption (Step 1.4 · Tier 1: Foundations)** | BitLocker with TPM PIN (Windows), LUKS2 with `systemd-cryptenroll` (Linux), FileVault (macOS). | Cryptsetup / LUKS, TPM2-TSS tools, hybrid post-quantum TLS 1.3 (`X25519MLKEM768`). | Unencrypted endpoints, software-only disk passwords stored in cleartext scripts. |
| **Phase 2: Least Privilege (Step 2.1 · Tier 2: Enforced)** | Standard user accounts, UAC set to Always Notify, Linux `sudo` with restricted command allowlists. | Linux user namespaces, rootless Podman/Docker (`USER nonroot`), Step-CA short-lived tokens. | Daily operation under root or local admin, `ALL=(ALL) NOPASSWD: ALL` in `/etc/sudoers`. |
| **Phase 2: App-Level Access / ZTNA (Step 2.2 · Tier 2: Enforced)** | Windows Defender Application Control (WDAC), Linux AppArmor profiles, macOS Gatekeeper / SIP. | Tailscale ACLs / Headscale (identity-based L3–L7 micro-proxies), Cloudflare Tunnel, Caddy / Traefik mTLS reverse proxies. | Flat corporate VPNs granting whole-subnet access upon single password entry. |
| **Phase 2: Admin Separation (Step 2.3 · Tier 2: Enforced)** | Dedicated non-overlapping administrator accounts (`admin-*`), Local Administrator Password Solution (LAPS). | Tailscale SSH with identity checks, Teleport (ephemeral SSH certificates without static keys). | Single shared root password across multiple engineers, browsing web or email using root. |
| **Phase 2: Host Firewall (Step 2.4 · Tier 2: Enforced)** | Windows Defender Firewall with Advanced Security, Linux `nftables` / UFW, macOS `pf`. | Cilium (kernel-verified eBPF host/pod network policy, no third-party kernel module). | Disabling host firewall because "the perimeter router handles it", opening 0.0.0.0/0. |
| **Phase 3: Audit Logging (Step 3.1 · Tier 3: Continuous)** | Windows Event Forwarding (WEF) over TLS, Linux `auditd` / `journald`, macOS Unified Logging. | Vector or Fluent Bit (unprivileged shippers) &rarr; OpenSearch / Grafana Loki, remote syslog over TLS. | Storing logs locally on `/var/log` where a local root exploit can erase or overwrite them. |
| **Phase 3: Security Alerting (Step 3.2 · Tier 3: Continuous)** | Windows Event Viewer automated task triggers, Linux auditd rule watches with webhook dispatch. | Wazuh (user-space HIDS log analysis), CrowdSec, Sigma rules mapped to SIEM. | Ignored alert inboxes, signature-only AV that fails against living-off-the-land attacks. |
| **Phase 3: Immutable Backups (Step 3.3 · Tier 3: Continuous)** | AWS S3 Object Lock (Compliance Mode), GCP Cloud Storage Bucket Lock, Linux `chattr +i` immutability. | Restic / BorgBackup with append-only repository mode, isolated WORM storage buckets. | Backups stored on the same Active Directory or cloud account where ransomware can purge snapshots. |
| **Phase 3: Restore Drills (Step 3.4 · Tier 3: Continuous)** | Scheduled automated restore verification scripts, ephemeral VM rebuild pipelines. | Automated restore test sandbox with SHA-256 manifest verification. | Assuming backups work without ever performing a recovery drill from bare images. |

---

### The Standard Security Stack — No Root Equivalents

For organizations designing a standard security stack, the table below maps common functional requirements to OS-native, open-source, and commercial options that follow No Root / least-privilege principles:

| Security Category | Tier 1: OS-Native Tools (Foundations) | Tier 2: Open-Source (Enforced / Least-Privilege) | Tier 3: Commercial "No Root" Options (Continuous) |
| :--- | :--- | :--- | :--- |
| **Network Firewall** | Cloud VPC / Security Groups (GCP Firewall, AWS Security Groups/NACLs) | **OPNsense** / **pfSense** (dedicated appliance/VM, no standing root SSH), **Tailscale ACLs** / **Headscale**, **Slack Nebula**, **Cilium** (kernel-verified eBPF, no third-party kernel module) | **Cloudflare Zero Trust / Gateway**, **Tailscale Enterprise** (identity-aware L3–L7 filtering) |
| **Host-Based Firewall** | Windows Defender Firewall with Advanced Security (IPsec), Linux `nftables` / `ufw`, macOS `pf` | **Cilium** (kernel-verified eBPF container/host policies, no third-party kernel module) | Identity-aware mesh policies via **Tailscale** or **Cloudflare** |
| **Network IDS / IPS** | Cloud VPC Flow Logs / Packet Mirroring | **Suricata** or **Snort 3** (passive SPAN/tap using `CAP_NET_RAW`, dropping to non-root user), **Zeek**, **Security Onion** (sensor + syslog mode) | **Corelight** (commercial Zeek/Suricata sensor), **ExtraHop** (agentless NDR) |
| **Host IDS / IPS** | Windows Event Logging + **WDAC / App Control**, Linux `auditd` + **SELinux / AppArmor**, macOS Unified Logging | **Wazuh** (user-space FIM / log-based HIDS), **CrowdSec** (user-space collaborative IPS) | Log-driven / API-ingested detection platforms (no kernel hooks) |
| **SIEM (Log Aggregation & Alerting)** | **WEF** (Windows Event Forwarding over TLS), Linux `rsyslog` / `journald`, macOS `log stream`; immutable storage via **GCP Bucket Lock** / **AWS S3 Object Lock** | **Vector** or **Fluent Bit** (unprivileged log shippers) &rarr; **OpenSearch** or **Grafana Loki** | **Google SecOps (Chronicle)**, **Grafana Cloud (Loki)**, **Elastic Cloud**, **Splunk Cloud** (ingest via syslog/TLS or HTTPS webhooks) |
| **EDR / XDR / MDR** | **Prevention:** WDAC + built-in **Windows Defender AV**; Linux **SELinux / AppArmor** + `dm-verity` / `systemd-creds`; macOS **Gatekeeper / XProtect / SIP** | **osquery** + **Fleet** (read-only SQL state telemetry, zero kernel hooks), **Wazuh** (user-space agent), **Velociraptor** (targeted DFIR) | **Fleet Premium**, **Microsoft Defender for Endpoint** (Windows OS-native), or **Syslog/API-based MDR** ingesting OS/IdP/cloud/osquery logs |

!!! note "Why Split EDR into Prevention + Telemetry?"
    NRZT avoids monolithic third-party kernel-hook agents by pairing **native OS execution controls** (prevention) with **read-only user-space telemetry and immutable cloud/syslog SIEM ingestion** (detection & response). When using comprehensive platforms like **Security Onion** or **Splunk**, teams should avoid default `root`/kernel-mode endpoint agents (such as Elastic Defend or root Universal Forwarders) and rely on passive sensors, syslog over TLS, or least-privileged shippers instead.

---

## 4. Quick Bridge Guide to SOC 2

When your EZ Start posture reaches **"Cooling Down" (24+ points)** or **"Cool Blue" (33+ points)**, you have already implemented the hardest technical safeguards required for SOC 2 compliance.

Attached as a parallel, non-blocking sidecar branch off **Tier 2: Enforced (Practitioner)**, the SOC 2 Compliance Bridge translates technical Zero Trust controls into the American Institute of Certified Public Accountants (AICPA) **Trust Services Criteria (TSC)**—chiefly the Security (Common Criteria / CC series), Availability, and Confidentiality categories. Organizations can branch into this compliance overlay once they reach **Cooling Down (24+)** or **Cool Blue (33+)** and align with Tier 2: Enforced, without blocking or delaying progression along the core technical spine toward **Tier 3: Continuous (Architect)**. Auditors do not require expensive compliance platforms; they look for defined policies, enforced operational controls, and immutable evidence trails.

```
+------------------------------------------------------------------------+
|                     EZ START TO SOC 2 BRIDGE MATRIX                    |
+------------------------------------------------------------------------+
| EZ Start Controls (Tiers 1–3)        | SOC 2 Trust Services Criteria   |
+--------------------------------------+---------------------------------+
| Tier 1: MFA + Device + Sessions      | CC6.1, CC6.2, CC6.6 (Access)    |
| Tier 1: Disk Encryption              | CC6.6, CC6.7 (Boundary & Data)  |
| Tier 2: Least Privilege & Admin Sep  | CC6.1, CC6.3, CC6.8 (Privilege) |
| Tier 2: ZTNA Proxy & Host Firewall   | CC6.6, CC6.8 (Boundary Control) |
| Tier 3: Centralized Audit Logging    | CC7.1, CC7.2, CC7.3 (Monitoring)|
| Tier 3: Actionable Alerting          | CC7.3, CC7.4 (Incident Response)|
| Tier 3: Immutable Backups & Drills   | A1.2, CC7.4 (Availability/DR)   |
+------------------------------------------------------------------------+
```

Here is the 4-step transition to translate your EZ Start controls into audit-ready SOC 2 compliance:

### Step 1: Formalize Written Policies & Living Runbooks
*SOC 2 Criteria: CC1.2, CC2.1, CC5.1–CC5.3*

Auditors require written proof of organizational intent before evaluating technical controls. Transform your existing EZ Start practices into four core documents:
1. **Access Control & Least Privilege Policy:** Formalize that all users operate as standard users, standing admin access is barred, and administrative tasks require dedicated `admin-*` accounts with phishing-resistant MFA.
2. **Information Security & Encryption Policy:** Mandate hardware-enforced full-disk encryption (BitLocker/LUKS) on all corporate hardware and TLS 1.3 with hybrid post-quantum key exchange (`X25519MLKEM768`) across external and internal services to defend against long-term cryptographic capture.
3. **Change Management Policy:** Require that all production infrastructure and software changes occur via Git pull requests with required peer review and automated CI checks.
4. **Incident Response & Logging Runbook:** Document the centralized log retention process, alert thresholds, and the response procedure for compromised credentials or unmanaged device alerts.

Store these policies as Markdown files in your corporate Git repository, review them annually, and track acknowledgment from every employee.

### Step 2: Establish No Root Access & Change Records
*SOC 2 Criteria: CC6.1–CC6.3, CC6.8, CC8.1*

SOC 2 auditors test whether access is granted solely on business need and whether changes are authorized:
* **Zero Standing Privilege (ZSP):** Eliminate persistent cloud admin roles. Maintain ephemeral JIT elevation logs (e.g., ticket requests, peer approvals, and timestamped expiration) to prove that production access is exceptional and time-limited.
* **Audit-Proof Change Trails:** Disallow manual changes in production consoles. All configuration modifications must pass through Infrastructure-as-Code (Terraform, OpenTofu, Kubernetes) with branch protection preventing direct commits. Pull request approval timestamps serve as primary auditor evidence.
* **Quarterly Access Reviews:** Conduct and document quarterly audits reviewing active accounts, Git permissions, and cloud IAM roles. Any orphaned accounts must be flagged and deprovisioned immediately.

### Step 3: Centralize Log Retention & Alert Verification
*SOC 2 Criteria: CC7.1–CC7.4*

A core requirement for SOC 2 Type 2 is proving continuous monitoring and incident detection over a 3- to 12-month audit window:
* **365-Day Immutable Retention:** Forward system and audit logs (Phase 3, Step 3.1) to an immutable, append-only destination (e.g., AWS S3 with Object Lock in Compliance Mode, GCP Cloud Storage Bucket Lock, or an append-only SIEM). Prove to auditors that root users cannot delete audit trails.
* **Risk-Based Vulnerability Management (CC7.1 / CC7.2):** Running scheduled Greenbone Community Edition (OpenVAS) scans alongside periodic Nmap exposure checks satisfies risk-based vulnerability management requirements under CC7.1 and CC7.2. An expensive third-party penetration test is not required for SOC 2 readiness unless specifically mandated by organizational risk or customer requirements.
* **Actionable Alerting:** Configure automated alerts for critical events: failed MFA attempts, new admin account creation, root login attempts, and application control bypass violations.
* **Periodic Review Logs:** Document a monthly review of security telemetry and incident alerts signed off by your engineering lead.

### Step 4: Automate Audit Evidence Collection
*SOC 2 Criteria: CC4.1–CC4.2, CC7.5*

Save weeks of manual auditor screenshots by pulling automated evidence directly from your native OS configurations and developer platforms:
* **Device Compliance Evidence:** Use `osquery` or the [OZTP Device Agent](products/device-agent.md) to generate a timestamped JSON/CSV report proving 100% of fleet devices have active disk encryption, secure boot, and healthy OS patching.
* **Vulnerability & Exposure Evidence:** Export timestamped Greenbone vulnerability scan summaries and Nmap perimeter audit logs to prove routine assessment and remediation tracking (CC7.1).
* **MFA & Access Reports:** Export the IdP user roster demonstrating that 100% of active accounts have enforced MFA and no accounts hold unmanaged administrative rights.
* **Code Integrity Evidence:** Export Git branch protection settings, pull request peer approvals, and container signing logs (Sigstore/Cosign) demonstrating that unvetted code cannot reach production.

---

## Collaborative Note (HI + AI)

<div class="hai-attribution">
  <span class="hai-badge" title="This content is created through collaboration between human expertise and AI research tools."><img src="/assets/badges/hi-plus-ai.svg" alt="Made with Human + AI" class="hai-icon"> Made with Human + AI</span>
</div>

The **EZ Start Framework** was authored through active collaboration between veteran cybersecurity practitioners and defensive AI research systems (**HI + AI**). Human intelligence directs the threat modeling, architectural doctrine, and pragmatic prioritization; AI models assist by synthesizing compliance cross-walks across NIST SP 800-207, CISA ZTMM v2, CIS Controls v8, and SOC 2 Trust Services Criteria.

Pragmatic Zero Trust rejects vendor theater and invasive agent bloat in favor of verifiable, low-friction engineering controls.

---

<div class="oztp-next-step">
  <div class="oztp-next-step__eyebrow">GO DEEPER &bull; DEEP TECHNICAL STUDY</div>
  <h3 class="oztp-next-step__title">Scale Your EZ Start Baseline to Full Absolute Zero Maturity</h3>
  <p class="oztp-next-step__desc">
    Once you achieve Cool Blue on foundational hygiene, explore the comprehensive Absolute Zero framework. Review the technical mapping across NIST SP 800-207, CISA ZTMM v2, and CIS Controls v8, or prepare your engineering team through the Absolute Zero Academy.
  </p>
  <div class="oztp-next-step__actions">
    <a href="absolute-zero.md" class="oztp-btn oztp-btn--primary">
      Absolute Zero Architecture Framework &rarr;
    </a>
    <a href="absolute-zero-academy.md" class="oztp-btn oztp-btn--secondary">
      View Academy Objectives &rarr;
    </a>
  </div>
</div>

---

*Explore related tooling and references:*

- [OZTP Top 10 Zero Trust Controls Reference (Top 12 Evolution) →](top10.md){ .md-button }
- [No Root Zero Trust (NRZT) Architecture →](no-root-zero-trust.md){ .md-button }
- [Understanding No Root Zero Trust (NRZT) →](/blog/2026/05/20/no-root-zero-trust/){ .md-button }
- [OZTP Control Platform →](products/control-platform.md){ .md-button }
- [Agent Zeta Advisory Assistant →](products/agent-zeta.md){ .md-button }

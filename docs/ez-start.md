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

The **EZ Start Framework** provides an accessible, high-impact path grounded in **No Root Zero Trust (NRZT)**. It focuses on dismantling single points of failure, eliminating standing superuser privileges, and establishing continuous verification using tools you already own.

---

## 1. Quick Implementation Guide

This low-friction sequence operationalizes the [OZTP Top 10 Zero Trust Controls](/top10/) in three manageable phases. From day one, the invariant is simple: **prevent standing root/admin privileges, eliminate shared credentials, and enforce non-root operations.**

```
+------------------------------------------------------------------------+
|                   EZ START IMPLEMENTATION PROGRESSION                  |
+------------------------------------------------------------------------+
| Phase 1: Foundational Hygiene (Day 1 – Week 2)                         |
|   * #1: MFA on IdP, cloud consoles, and privilege elevation gates      |
|   * #2: Cryptographically verifiable device inventory & blocking unmanaged|
|   * #3: Admin separation (no standing root, zero shared accounts)      |
|   * #4: Hardware-backed full disk encryption (TPM) & enforced TLS 1.3  |
+------------------------------------------------------------------------+
| Phase 2: System Hardening (Week 3 – Month 2)                           |
|   * #5: Application control & code integrity (WDAC / AppArmor)         |
|   * #6: Zero Standing Privilege (ZSP) & rootless container execution   |
|   * #7: Centralized, append-only, tamper-resistant log forwarding       |
+------------------------------------------------------------------------+
| Phase 3: Zero Trust Architecture (Month 3 – Month 6)                   |
|   * #8: Workload micro-segmentation & host firewall isolation          |
|   * #9: Identity-aware, per-session reverse proxies (ZTNA)             |
|   * #10: Workload identity federation (OIDC) & automated secret audit  |
+------------------------------------------------------------------------+
```

### Phase 1: Foundational Hygiene (Day 1 – Week 2)
Focus on low-effort, high-leverage controls that eliminate 90% of opportunistic attacks immediately:

* **Control #1 — Multi-Factor Authentication on Everything:** Enforce phishing-resistant MFA (FIDO2 passkeys, WebAuthn, or authenticator apps) across primary identity providers (Google Workspace, Microsoft Entra, Okta) and cloud infrastructure consoles. Mandate MFA re-authentication for all sensitive administrative actions.
* **Control #2 — Know Every Device on Your Network:** Inventory all workstations and servers. Bind access to verified corporate assets and configure your identity provider to deny access to unmanaged personal devices by default.
* **Control #3 — Protect Admin Accounts Like the Crown Jewels:** Revoke standing Domain Admin, cloud Global Admin, and direct root SSH logins. Provision separate `admin-*` accounts strictly for maintenance tasks; never permit daily web browsing or email on privileged accounts. Eradicate shared admin passwords across teams.
* **Control #4 — Encrypt What Matters, Everywhere It Lives:** Enforce hardware-bound full-disk encryption (BitLocker with TPM, LUKS2 with TPM, FileVault) across all endpoints. Ensure all web and internal APIs require TLS 1.3.

### Phase 2: System Hardening (Week 3 – Month 2)
Constrain execution environments so that even elevated processes cannot compromise the entire domain:

* **Control #5 — Control What Software Can Run:** Deploy OS-native application control (Windows Defender Application Control / App Control for Business on Windows; AppArmor/SELinux on Linux) starting in audit mode. Transition to enforcing signed binaries so attackers cannot execute unsigned tools or malicious scripts.
* **Control #6 — Give Everyone the Minimum Access They Need:** Remove local administrative rights from all standard workstations. Adopt Just-In-Time (JIT) elevation with peer approval for production infrastructure. Require containers and background daemons to execute as unprivileged users (`USER nonroot`).
* **Control #7 — Log Everything (Tamper-Resistant):** Ship system logs (`auditd`, Windows Event Forwarding, cloud audit logs) asynchronously to a remote, write-only logging target or SIEM. Local superusers must have zero ability to modify, alter, or purge centralized logs.

### Phase 3: Zero Trust Architecture (Month 3 – Month 6)
Decouple trust from the physical network and eliminate static machine secrets:

* **Control #8 — Divide Your Network:** Isolate production databases, development environments, and user tiers into separate VLANs and host firewall policies (`nftables`, Windows Defender Firewall). Enforce default-deny inbound and outbound rules between workloads.
* **Control #9 — Replace "Connected = Trusted" with Identity-Based Access:** Phase out legacy full-tunnel VPNs. Route application traffic through identity-aware reverse proxies (ZTNA) where access decisions evaluate user identity, device health, and context per session.
* **Control #10 — Machines Have Identities Too. Secure Them:** Replace long-lived API tokens, static service account keys, and hardcoded secrets with short-lived OpenID Connect (OIDC) workload federation (e.g., GitHub Actions OIDC to AWS/GCP). Implement automated secret scanning across all repositories.

---

## Choose Your Zero Trust Path {: #choose-your-zero-trust-path }

Zero Trust isn't one-size-fits-all: **EZ Start** is the universal technical on-ramp, ascending step-by-step toward the **Cool Blue Summit of Absolute Zero (AZ)**. Progressing through Zero Trust requires verified engineering gates rather than checkbox assumptions: each higher milestone inherits and continuously proves the controls beneath it.

<div class="zt-mountain-container" id="zt-mountain-ladder" role="region" aria-label="Zero Trust Mountain Path Ladder">
  <!-- Interactive Controller / Filter Bar -->
  <div class="zt-ladder-header">
    <div class="zt-ladder-header__meta">
      <span class="zt-ladder-eyebrow">Interactive Milestone Ladder · Temperature Scale</span>
      <h3 class="zt-ladder-heading">The Ascent to Absolute Zero (AZ)</h3>
      <p class="zt-ladder-subheading">
        Modeled on CompTIA's cascading renewal hierarchy and calibrated to OZTP's temperature scale (from warm legacy perimeter trust at the base up to <strong>Cool Blue</strong> at the summit). Select any milestone to preview how higher maturity tiers encompass and satisfy underlying prerequisite controls.
      </p>
    </div>
    <div class="zt-ladder-controls" role="toolbar" aria-label="Select Target Milestone">
      <span class="zt-controls-label">Select Target:</span>
      <button type="button" class="zt-control-btn" data-target-step="1">Step 1 (Base Camp)</button>
      <button type="button" class="zt-control-btn" data-target-step="1A">Step 1A (Spur)</button>
      <button type="button" class="zt-control-btn" data-target-step="2">Step 2 (Mid-Mountain)</button>
      <button type="button" class="zt-control-btn" data-target-step="3">Step 3 (High Altitude)</button>
      <button type="button" class="zt-control-btn is-active" data-target-step="4">Step 4 (Summit)</button>
      <button type="button" class="zt-control-btn zt-control-btn--reset" data-target-step="reset" title="Show all milestones">Reset Overview</button>
    </div>
  </div>

  <!-- Dynamic Status Readout -->
  <div class="zt-ladder-status" id="zt-ladder-status" aria-live="polite">
    <div class="zt-status-badge" id="zt-status-badge">Target: Step 4: Absolute Zero (AZ Summit — Cool Blue)</div>
    <div class="zt-status-text" id="zt-status-text">
      <strong>Cool Blue Summit Achieved:</strong> Verifiable, continuous Zero Trust with cryptographic attestation, immutable WORM logging, and cross-pillar policy validation. Cascades down to comprehensively satisfy and verify <strong>Step 3 (NRZT)</strong>, <strong>Step 2 (CISA & NIST)</strong>, and <strong>Step 1 (EZ Start)</strong>. Step 0 legacy perimeter trust is permanently discarded.
    </div>
  </div>

  <!-- Mountain Ladder Visual (Descending Summit to Base) -->
  <div class="zt-ladder-mountain">
    <!-- STEP 4: SUMMIT -->
    <div class="zt-tier-card zt-tier-step4" data-step="4" tabindex="0" role="button" aria-pressed="false" aria-label="Step 4: Absolute Zero (AZ) Summit">
      <div class="zt-tier-header">
        <div class="zt-tier-ident">
          <span class="zt-tier-number">Step 4</span>
          <span class="zt-tier-elevation">Summit · 0 Kelvin</span>
          <span class="zt-temp-pill">❄️ Cool Blue</span>
        </div>
        <span class="zt-tier-badge">Summit Milestone · 0 K</span>
      </div>
      <h4 class="zt-tier-title">Absolute Zero (AZ) — Verifiable, Continuous Zero Trust</h4>
      <p class="zt-tier-desc">
        The pinnacle of Zero Trust maturity. All access decisions are continuously evaluated using hardware-bound cryptographic identities, real-time threat telemetry, and an immutable, append-only WORM audit ledger.
      </p>
      <div class="zt-tier-tags">
        <span class="zt-tag">Hardware Attestation</span>
        <span class="zt-tag">Immutable WORM Audit Ledger</span>
        <span class="zt-tag">Continuous Policy Engine (PDP)</span>
        <span class="zt-tag">Cross-Pillar Automation</span>
      </div>
      <div class="zt-tier-actions">
        <a href="/absolute-zero/" class="zt-tier-link">Absolute Zero Architecture Framework &rarr;</a>
        <a href="/absolute-zero-academy/" class="zt-tier-link">Absolute Zero Academy &rarr;</a>
      </div>
    </div>

    <!-- STEP 3: HIGH ALTITUDE -->
    <div class="zt-tier-card zt-tier-step3" data-step="3" tabindex="0" role="button" aria-pressed="false" aria-label="Step 3: NRZT and Privilege Austerity">
      <div class="zt-tier-header">
        <div class="zt-tier-ident">
          <span class="zt-tier-number">Step 3</span>
          <span class="zt-tier-elevation">High Altitude · Engineering Core</span>
          <span class="zt-temp-pill">🔵 Sub-Zero Cobalt</span>
        </div>
        <span class="zt-tier-badge">Engineering Core · ZSP</span>
      </div>
      <h4 class="zt-tier-title">NRZT — Full Maturity / Privilege Austerity + PrivMon</h4>
      <p class="zt-tier-desc">
        Elimination of standing root/administrator execution across production hosts, CI/CD runners, and containers. Ephemeral Just-In-Time (JIT) access pairing with real-time privilege elevation drift monitoring.
      </p>
      <div class="zt-tier-tags">
        <span class="zt-tag">Zero Standing Privilege (ZSP)</span>
        <span class="zt-tag">Privilege Monitor Daemon</span>
        <span class="zt-tag">Rootless Containers (USER nonroot)</span>
        <span class="zt-tag">Real-Time Drift Detection</span>
      </div>
      <div class="zt-tier-actions">
        <a href="/no-root-zero-trust/" class="zt-tier-link">Read NRZT Doctrine &rarr;</a>
        <a href="/products/privilege-monitor/" class="zt-tier-link">OZTP Privilege Monitor &rarr;</a>
      </div>
    </div>

    <!-- STEP 2: MID-MOUNTAIN -->
    <div class="zt-tier-card zt-tier-step2" data-step="2" tabindex="0" role="button" aria-pressed="false" aria-label="Step 2: CISA ZTMM and NIST 800-207">
      <div class="zt-tier-header">
        <div class="zt-tier-ident">
          <span class="zt-tier-number">Step 2</span>
          <span class="zt-tier-elevation">Mid-Mountain · Compliance & Architecture</span>
          <span class="zt-temp-pill">🟡 Cooling Down (Teal)</span>
        </div>
        <span class="zt-tier-badge">Federal Maturity · Five Pillars</span>
      </div>
      <h4 class="zt-tier-title">CISA ZTMM & NIST 800-207 — Formal Maturity & Compliance</h4>
      <p class="zt-tier-desc">
        Comprehensive multi-pillar maturation across Identity, Devices, Networks, Applications & Workloads, and Data. Architecturally anchored to NIST SP 800-207 with formal gap assessments and automated policy enforcement.
      </p>
      <div class="zt-tier-tags">
        <span class="zt-tag">CISA Five Pillars</span>
        <span class="zt-tag">NIST SP 800-207 PDP / PEP</span>
        <span class="zt-tag">Scored Posture Assessments</span>
        <span class="zt-tag">Micro-Segmentation & ZTNA</span>
      </div>
      <div class="zt-tier-actions">
        <a href="/frameworks/" class="zt-tier-link">Explore Frameworks Cross-Walk &rarr;</a>
        <a href="/products/zt-assessment/" class="zt-tier-link">Take ZT Maturity Assessment &rarr;</a>
      </div>
    </div>

    <!-- SPLIT ROW: STEP 1 (BASE CAMP) + STEP 1A (OPTIONAL SPUR) -->
    <div class="zt-tier-row-split">
      <!-- STEP 1: BASE CAMP (Main Technical Ascent) -->
      <div class="zt-tier-card zt-tier-step1" data-step="1" tabindex="0" role="button" aria-pressed="false" aria-label="Step 1: EZ Start Base Camp">
        <div class="zt-tier-header">
          <div class="zt-tier-ident">
            <span class="zt-tier-number">Step 1</span>
            <span class="zt-tier-elevation">Base Camp · Universal On-Ramp</span>
            <span class="zt-temp-pill">🟠 Started Cooling</span>
          </div>
          <span class="zt-tier-badge">Base Camp · Top 10 Hygiene</span>
        </div>
        <h4 class="zt-tier-title">EZ Start — Top 10 Controls + No Root Stack</h4>
        <p class="zt-tier-desc">
          Universal engineering foundation. Eliminates 90% of opportunistic breaches via phishing-resistant MFA, cryptographic device inventory, admin account separation, and hardware-enforced full-disk encryption (TPM).
        </p>
        <div class="zt-tier-tags">
          <span class="zt-tag">Phishing-Resistant MFA</span>
          <span class="zt-tag">Device Inventory</span>
          <span class="zt-tag">No Standing Admin</span>
          <span class="zt-tag">TPM Disk Encryption</span>
          <span class="zt-tag">TLS 1.3</span>
        </div>
        <div class="zt-tier-actions">
          <a href="/top10/" class="zt-tier-link">Top 10 Controls Reference &rarr;</a>
          <a href="#1-quick-implementation-guide" class="zt-tier-link">Quick Implementation Guide &uarr;</a>
        </div>
      </div>

      <!-- STEP 1A: OPTIONAL SPUR (Off Step 1) -->
      <div class="zt-tier-card zt-tier-step1a" data-step="1A" tabindex="0" role="button" aria-pressed="false" aria-label="Step 1A: SOC 2 Bridge Optional Spur">
        <div class="zt-tier-header">
          <div class="zt-tier-ident">
            <span class="zt-tier-number">Step 1A</span>
            <span class="zt-tier-elevation">Optional Spur · Business Trust</span>
            <span class="zt-temp-pill">🔀 Commercial Side-Step</span>
          </div>
          <span class="zt-tier-badge">Optional Spur · Business Trust</span>
        </div>
        <h4 class="zt-tier-title">SOC 2 Bridge — Commercial Audit Readiness</h4>
        <p class="zt-tier-desc">
          <strong>Commercial audit readiness side-step (NOT a shortcut to AZ).</strong> Translates Step 1 technical controls into Trust Services Criteria (CC6/CC7/CC8) for enterprise customer assurance and auditor evidence.
        </p>
        <div class="zt-tier-tags">
          <span class="zt-tag">AICPA Trust Criteria</span>
          <span class="zt-tag">Git-Tracked Policies</span>
          <span class="zt-tag">365-Day WORM Logs</span>
          <span class="zt-tag">Evidence Automation</span>
        </div>
        <div class="zt-tier-actions">
          <a href="#4-quick-bridge-guide-to-soc-2" class="zt-tier-link">Jump to SOC 2 Bridge Guide &darr;</a>
        </div>
      </div>
    </div>

    <!-- STEP 0: LEGACY BASELINE (Non-clickable, Out of Cascade) -->
    <div class="zt-tier-card zt-tier-step0" data-step="0" aria-disabled="true" aria-label="Step 0: Traditional Security (Legacy Baseline)">
      <div class="zt-tier-header">
        <div class="zt-tier-ident">
          <span class="zt-tier-number">Step 0</span>
          <span class="zt-tier-elevation">Ground Zero · Starting Line</span>
          <span class="zt-temp-pill">🔴 Warm / Legacy</span>
        </div>
        <span class="zt-tier-badge">Legacy Baseline · Abandoned</span>
      </div>
      <h4 class="zt-tier-title">Traditional Security — Perimeter-Based Legacy Baseline</h4>
      <p class="zt-tier-desc">
        Perimeter-based castle-and-moat trust, standing admin/root privileges, implicit VPN subnet access, and unverified lateral movement. <em>This is the starting line being left behind—never an earned tier in the Zero Trust cascade.</em>
      </p>
      <div class="zt-step0-cta">
        <span class="zt-step0-cta-badge">⚠️ Escape the Perimeter</span>
        <a href="#step-1-base-camp" class="zt-step0-cta-btn">Ascend to Step 1 Base Camp &uarr;</a>
      </div>
    </div>
  </div>

  <!-- Legend -->
  <div class="zt-ladder-legend">
    <div class="zt-legend-item">
      <span class="zt-legend-dot zt-dot-summit"></span>
      <span><strong>Step 4 (Cool Blue Summit):</strong> Continuous, verifiable Zero Trust at theoretical 0 Kelvin.</span>
    </div>
    <div class="zt-legend-item">
      <span class="zt-legend-dot zt-dot-high"></span>
      <span><strong>Step 3 (Sub-Zero Cobalt):</strong> No Root Zero Trust & real-time privilege drift monitoring.</span>
    </div>
    <div class="zt-legend-item">
      <span class="zt-legend-dot zt-dot-mid"></span>
      <span><strong>Step 2 (Teal / Cooling Down):</strong> Formal federal maturity (CISA ZTMM & NIST 800-207).</span>
    </div>
    <div class="zt-legend-item">
      <span class="zt-legend-dot zt-dot-base"></span>
      <span><strong>Step 1 (Amber Gold):</strong> Base Camp hygiene (Top 10 controls & non-root baseline).</span>
    </div>
    <div class="zt-legend-item">
      <span class="zt-legend-dot zt-dot-spur"></span>
      <span><strong>Step 1A (Optional Spur):</strong> Commercial audit bridge off Step 1 (not an AZ shortcut).</span>
    </div>
    <div class="zt-legend-item">
      <span class="zt-legend-dot zt-dot-legacy"></span>
      <span><strong>Step 0 (Legacy Line):</strong> Perimeter-based castle-and-moat trust being abandoned.</span>
    </div>
  </div>

  <!-- Lateral Flexibility & SOC 2 Demarcation Note -->
  <div class="zt-lateral-note">
    <div class="zt-lateral-note__title">
      <span>ℹ️</span> <strong>Lateral Flexibility & Framework Demarcation:</strong>
    </div>
    <p>
      <strong>Step 2 Lateral Flexibility:</strong> Organizations navigating federal directives (OMB M-22-09, FedRAMP, DoD ZT Strategy) can satisfy Step 2 through <em>CISA ZTMM v2</em> (staged pillar maturity from Initial to Optimal), <em>NIST SP 800-207</em> (PDP/PEP architecture), or both in concert. They represent equivalent mid-mountain paths before scaling to Step 3.
    </p>
    <p>
      <strong>Step 1A SOC 2 Separation:</strong> The SOC 2 Bridge operationalizes technical hygiene into Trust Services Criteria for customer assurance. While indispensable for B2B enterprise sales, obtaining a SOC 2 report is an <em>optional business side-step</em> that does not grant technical Zero Trust maturity or bypass the engineering rigor of Steps 2, 3, and 4.
    </p>
  </div>
</div>

### Path Overview & Direct References

* **Step 0: Traditional Security (Legacy Starting Line)** — Perimeter-based trust, standing admin/root privileges, implicit VPN access, and unverified lateral movement. The legacy posture being left behind.
* **Step 1: EZ Start (Base Camp)** — The universal on-ramp operationalizing foundational hygiene across the [OZTP Top 10 Controls](/top10/) and non-root system operations ([Quick Implementation Guide &uarr;](#1-quick-implementation-guide)).
* **Step 1A: SOC 2 Bridge (Optional Spur off Step 1)** — Align your technical controls to AICPA Trust Services Criteria for commercial audit readiness ([Jump to SOC 2 Bridge Guide &darr;](#4-quick-bridge-guide-to-soc-2)). *Clearly an optional side-step, NOT a shortcut to Absolute Zero.*
* **Step 2: CISA ZTMM & NIST 800-207 (Mid-Mountain Maturity)** — Advance across the five federal Zero Trust pillars with formal gap analysis and scored assessments ([Explore Frameworks](/frameworks/) &bull; [Take ZT Maturity Assessment](/products/zt-assessment/)).
* **Step 3: NRZT & Privilege Austerity (High Altitude Core)** — Enforce Zero Standing Privilege (ZSP) and detect privilege elevation drift in real time ([Read NRZT Doctrine](/no-root-zero-trust/) &bull; [Privilege Monitor](/products/privilege-monitor/)).
* **Step 4: Absolute Zero (Cool Blue Summit)** — Achieve verifiable, continuous Zero Trust security with hardware-attested cryptographic verification and immutable logging ([Absolute Zero Framework](/absolute-zero/) &bull; [Absolute Zero Academy](/absolute-zero-academy/)).

---

## 2. Interactive Baseline Assessment

Rate your current posture across the 10 controls using the 4-tier temperature scale below to identify immediate gaps and track your progress toward **Cool Blue**:

* **🔴 Not Cool (0 pts):** No control in place; implicit trust or standing superuser access.
* **🟠 Started Cooling (1 pt):** Partial implementation or planning in progress.
* **🟡 Cooling Down (2 pts):** Implemented and enforced across the majority of the environment.
* **🔵 Cool Blue (3 pts):** Fully implemented, hardware-attested, automated, and continuously monitored.

<div class="assessment-container">

<b>### Phase 1: Foundational Hygiene</b><br>

1. **#1 — Multi-Factor Authentication:** How is MFA enforced across systems and privilege elevation?
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q1')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q1')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q1')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q1')">🔵</button>
   </div>

2. **#2 — Device Inventory:** Do you know every device on your network and block unmanaged endpoints?
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q2')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q2')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q2')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q2')">🔵</button>
   </div>

3. **#3 — Admin Separation:** Are admin accounts segregated with zero standing root and no shared credentials?
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q3')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q3')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q3')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q3')">🔵</button>
   </div>

4. **#4 — Encryption Everywhere:** Is data encrypted with hardware-bound keys at rest and enforced in transit?
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q4')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q4')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q4')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q4')">🔵</button>
   </div>

<b>### Phase 2: System Hardening</b><br>

5. **#5 — Application Control:** Are policies enforcing signed binaries and restricting arbitrary execution?
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q5')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q5')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q5')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q5')">🔵</button>
   </div>

6. **#6 — Least Privilege:** Is access limited to JIT needs, and do workloads run non-root by default?
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q6')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q6')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q6')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q6')">🔵</button>
   </div>

7. **#7 — Logging & Monitoring:** Are logs shipped to a centralized, tamper-resistant location root cannot wipe?
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q7')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q7')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q7')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q7')">🔵</button>
   </div>

<b>### Phase 3: Zero Trust Architecture</b><br>

8. **#8 — Network Segmentation:** Are internal workloads isolated by default-deny micro-segmentation?
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q8')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q8')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q8')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q8')">🔵</button>
   </div>

9. **#9 — Identity-Based Access:** Have you replaced broad, full-tunnel VPNs with per-session ZTNA?
   <div class="question-row">
     <button class="ez-btn" onclick="updateScore(this, 0, 'q9')">🔴</button>
     <button class="ez-btn" onclick="updateScore(this, 1, 'q9')">🟠</button>
     <button class="ez-btn" onclick="updateScore(this, 2, 'q9')">🟡</button>
     <button class="ez-btn" onclick="updateScore(this, 3, 'q9')">🔵</button>
   </div>

10. **#10 — Machine Identities:** Are API tokens, service accounts, and CI/CD pipelines secured with OIDC?
    <div class="question-row">
      <button class="ez-btn" onclick="updateScore(this, 0, 'q10')">🔴</button>
      <button class="ez-btn" onclick="updateScore(this, 1, 'q10')">🟠</button>
      <button class="ez-btn" onclick="updateScore(this, 2, 'q10')">🟡</button>
      <button class="ez-btn" onclick="updateScore(this, 3, 'q10')">🔵</button>
    </div>

---

### Your Progress: <span id="combined-score">0</span> / 30
<div style="height: 20px; background: #ddd; border-radius: 10px; overflow: hidden; margin-bottom: 20px;">
  <div id="progress-bar" style="width: 0%; height: 100%; background: #3366ff; transition: width 0.3s;"></div>
</div>

<div style="display: flex; justify-content: space-between; font-size: 0.85rem; color: #666; margin-bottom: 1.5rem;">
  <span>🔴 Not Cool (0–9)</span>
  <span>🟠 Started Cooling (10–19)</span>
  <span>🟡 Cooling Down (20–27)</span>
  <span>🔵 Cool Blue (28–30)</span>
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
    document.getElementById('progress-bar').style.width = (total / 30) * 100 + "%";
    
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

The table below outlines recommended native capabilities, vetted open-source/lightweight options, and anti-patterns to eliminate across all 10 controls:

| Control | Built-in OS Controls | Lightweight / Open-Source Tools | Avoid |
| :--- | :--- | :--- | :--- |
| **#1 — Multi-Factor Authentication** | Windows Hello for Business (TPM/FIDO2), macOS Touch ID / Secure Enclave, Linux PAM (`pam_u2f`). | FIDO2 / WebAuthn hardware passkeys (YubiKey), Aegis Authenticator, Bitwarden, Step-CA (SSH/mTLS). | SMS/voice OTP, push notifications without number matching, exempting admins from MFA. |
| **#2 — Device Inventory & Health** | TPM 2.0 attestation, Secure Boot / Measured Boot, Windows Health Attestation, Linux `systemd-creds` / dm-verity. | `osquery` (read-only SQL queries of OS state), OZTP Device Agent, Fleet, Greenbone Community Edition (OpenVAS) for scheduled non-agent vulnerability scanning, Git-tracked asset inventory. | Monolithic third-party endpoint agents requiring broad kernel hooks; unmanaged rogue devices on corporate Wi-Fi. |
| **#3 — Admin Separation** | Secondary unprivileged administrative accounts, Windows UAC (max setting), Linux `sudo` with strict `sudoers.d` restrictions. | Ephemeral JIT elevation tooling, Teleport Community Edition, Smallstep SSH certificates, Git PR approvals for infra. | Daily web browsing/email using Domain Admin or root accounts; standing superuser rights; shared credentials. |
| **#4 — Encryption Everywhere** | BitLocker with TPM PIN (Windows), LUKS2 with TPM2 via `systemd-cryptenroll` (Linux), FileVault (macOS), OS TLS 1.3. | Let's Encrypt / Certbot, Caddy (automatic TLS reverse proxy), WireGuard, Mozilla SOPS + age for repo secrets. | Software disk encryption without hardware TPM; plaintext internal HTTP traffic; unencrypted database backups. |
| **#5 — Application Control** | App Control for Business / WDAC (Windows), AppLocker, Linux AppArmor / SELinux (enforcing mode), macOS Gatekeeper. | Sigstore / Cosign (cryptographic container/binary signing), SLSA provenance checks, Open Policy Agent (OPA). | Invasive antivirus hooking into every user-space process; allowlisting entire directories (e.g. `C:\Temp\*`); unsigned scripts as root. |
| **#6 — Least Privilege Access** | Standard (non-admin) OS user accounts by default, POSIX ACLs, Linux unprivileged user namespaces, Windows Restricted Groups. | Rootless containers (Podman, Docker Rootless, `USER nonroot`), Kubernetes Pod Security (Restricted), ephemeral cloud IAM roles. | Running daemon services as `root`/`SYSTEM`; static permanent cloud `Owner`/`Editor` roles; bypassing PR controls with personal tokens. |
| **#7 — Logging & Monitoring** | Windows Event Forwarding (WEF) over TLS, Linux `auditd` / `journald`, macOS Unified Logging (`log stream`). | Wazuh agent (lightweight user-space), Vector / Fluent Bit for append-only log shipping, OpenSearch / Grafana Loki. | Storing audit logs only on local endpoints where superusers can erase `/var/log`; unmonitored log tampering; unindexed log dumps. |
| **#8 — Network Segmentation** | Windows Defender Firewall with Advanced Security (IPsec rules), Linux `nftables` / `ufw`, macOS `pf`, 802.1Q switch VLANs. | Tailscale ACLs, Slack Nebula (peer-to-peer encrypted mesh), Cilium (eBPF network policies without kernel patching), Nmap / Zenmap (periodic port-exposure verification). | Flat internal networks where any machine can communicate with any other; trusting all traffic behind the perimeter firewall. |
| **#9 — Identity-Based Access (ZTNA)** | OS-native WireGuard tunnels, PKI client certificate authentication (mTLS) in standard web browsers. | Cloudflare Zero Trust (free tier), Tailscale ZTNA, Pomerium (identity-aware open-source reverse proxy), oauth2-proxy. | Full-tunnel legacy VPNs exposing entire subnets to remote endpoints; static pre-shared keys (PSK); persistent network tunnels. |
| **#10 — Machine & Workload Identities** | Windows Group Managed Service Accounts (gMSA), Linux `systemd` dynamic users (`DynamicUser=yes`), Cloud IMDSv2. | SPIFFE/SPIRE for cryptographic workload identity, GitHub Actions OIDC federation, HashiCorp Vault, TruffleHog / GitGuardian. | Long-lived static API keys and secrets stored in Git or `.env` files; shared database passwords; running CI/CD runners as root. |

### Standard Security Stack (No Root Equivalents)

Organizations evaluating Zero Trust often seek familiar, standard enterprise security categories—such as Firewalls, IDS/IPS, SIEM, and EDR/XDR/MDR—to map to their compliance mandates and defense-in-depth strategies. Under the **No Root Zero Trust (NRZT)** hierarchy, these capabilities can be fulfilled without deploying high-risk kernel hooks by progressing through three tiers:

1. **OS-Native Built-In Tools** (first choice)
2. **Open-Source, Non-Root / Least-Privilege Tools** (second choice)
3. **Commercial "No Root" Options** (cloud-ingested, agentless, or user-space third-party tools when needed)

| Security Category | Tier 1: OS-Native Tools | Tier 2: Open-Source (No Root / Least-Privilege) | Tier 3: Commercial "No Root" Options |
| :--- | :--- | :--- | :--- |
| **Network Firewall** | Cloud VPC / Security Groups (GCP Firewall, AWS Security Groups/NACLs) | **OPNsense** / **pfSense** (dedicated appliance/VM, no standing root SSH), **Tailscale ACLs** / **Headscale**, **Slack Nebula**, **Cilium** (kernel-verified eBPF, no third-party kernel module) | **Cloudflare Zero Trust / Gateway**, **Tailscale Enterprise** (identity-aware L3–L7 filtering) |
| **Host-Based Firewall** | Windows Defender Firewall with Advanced Security (IPsec), Linux `nftables` / `ufw`, macOS `pf` | **Cilium** (kernel-verified eBPF container/host policies, no third-party kernel module) | Identity-aware mesh policies via **Tailscale** or **Cloudflare** |
| **Network IDS / IPS** | Cloud VPC Flow Logs / Packet Mirroring | **Suricata** or **Snort 3** (passive SPAN/tap using `CAP_NET_RAW`, dropping to non-root user), **Zeek**, **Security Onion** (sensor + syslog mode) | **Corelight** (commercial Zeek/Suricata sensor), **ExtraHop** (agentless NDR) |
| **Host IDS / IPS** | Windows Event Logging + **WDAC / App Control**, Linux `auditd` + **SELinux / AppArmor**, macOS Unified Logging | **Wazuh** (user-space FIM / log-based HIDS), **CrowdSec** (user-space collaborative IPS) | Log-driven / API-ingested detection platforms (no kernel hooks) |
| **SIEM (Log Aggregation & Alerting)** | **WEF** (Windows Event Forwarding over TLS), Linux `rsyslog` / `journald`, macOS `log stream`; immutable storage via **GCP Bucket Lock** / **AWS S3 Object Lock** | **Vector** or **Fluent Bit** (unprivileged log shippers) → **OpenSearch** or **Grafana Loki** | **Google SecOps (Chronicle)**, **Grafana Cloud (Loki)**, **Elastic Cloud**, **Splunk Cloud** (ingest via syslog/TLS or HTTPS webhooks) |
| **EDR / XDR / MDR** | **Prevention:** WDAC + built-in **Windows Defender AV**; Linux **SELinux / AppArmor** + `dm-verity` / `systemd-creds`; macOS **Gatekeeper / XProtect / SIP** | **osquery** + **Fleet** (read-only SQL state telemetry, zero kernel hooks), **Wazuh** (user-space agent), **Velociraptor** (targeted DFIR) | **Fleet Premium**, **Microsoft Defender for Endpoint** (Windows OS-native), or **Syslog/API-based MDR** ingesting OS/IdP/cloud/osquery logs |

!!! note "Why Split EDR into Prevention + Telemetry?"
    NRZT avoids monolithic third-party kernel-hook agents by pairing **native OS execution controls** (prevention) with **read-only user-space telemetry and immutable cloud/syslog SIEM ingestion** (detection & response). When using comprehensive platforms like **Security Onion** or **Splunk**, teams should avoid default `root`/kernel-mode endpoint agents (such as Elastic Defend or root Universal Forwarders) and rely on passive sensors, syslog over TLS, or least-privileged shippers instead.

---

## 4. Quick Bridge Guide to SOC 2

When your EZ Start posture reaches **"Cooling Down" (20+ points)** or **"Cool Blue" (28+ points)**, you have already implemented the hardest technical safeguards required for SOC 2 compliance.

SOC 2 audits evaluate the American Institute of Certified Public Accountants (AICPA) **Trust Services Criteria (TSC)**—chiefly the Security (Common Criteria / CC series), Availability, and Confidentiality categories. Auditors do not require expensive compliance platforms; they look for defined policies, enforced operational controls, and immutable evidence trails.

Here is the 4-step transition to translate your EZ Start controls into audit-ready SOC 2 compliance:

```
+------------------------------------------------------------------------+
|                     EZ START TO SOC 2 BRIDGE MATRIX                    |
+------------------------------------------------------------------------+
| EZ Start Controls                    | SOC 2 Trust Services Criteria   |
+--------------------------------------+---------------------------------+
| #1 MFA + #3 Admin Separation         | CC6.1, CC6.2, CC6.3 (Access)    |
| #2 Device Inventory + #4 Encryption  | CC6.6, CC6.7 (Boundary & Data)  |
| #5 App Control + #6 Least Privilege  | CC6.8, CC8.1 (Change & Malcode) |
| #7 Centralized Append-Only Logging   | CC7.1, CC7.2, CC7.3 (Monitoring)|
| #8 Segmentation + #9 ZTNA            | CC6.6 (Logical Perimeter)       |
| #10 Machine / Workload Identity      | CC6.1, CC6.3 (Credentials)      |
+------------------------------------------------------------------------+
```

### Step 1: Formalize Written Policies & Living Runbooks
*SOC 2 Criteria: CC1.2, CC2.1, CC5.1–CC5.3*

Auditors require written proof of organizational intent before evaluating technical controls. Transform your existing EZ Start practices into four core documents:
1. **Access Control & Least Privilege Policy:** Formalize that all users operate as standard users, standing admin access is barred, and administrative tasks require dedicated `admin-*` accounts with phishing-resistant MFA.
2. **Information Security & Encryption Policy:** Mandate hardware-enforced full-disk encryption (BitLocker/LUKS) on all corporate hardware and TLS 1.3 across external and internal services.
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
* **365-Day Immutable Retention:** Forward system and audit logs (Control #7) to an immutable, append-only destination (e.g., AWS S3 with Object Lock in Compliance Mode, GCP Cloud Storage Bucket Lock, or an append-only SIEM). Prove to auditors that root users cannot delete audit trails.
* **Risk-Based Vulnerability Management (CC7.1 / CC7.2):** Running scheduled Greenbone Community Edition (OpenVAS) scans alongside periodic Nmap exposure checks satisfies risk-based vulnerability management requirements under CC7.1 and CC7.2. An expensive third-party penetration test is not required for SOC 2 readiness unless specifically mandated by organizational risk or customer requirements.
* **Actionable Alerting:** Configure automated alerts for critical events: failed MFA attempts, new admin account creation, root login attempts, and application control bypass violations.
* **Periodic Review Logs:** Document a monthly review of security telemetry and incident alerts signed off by your engineering lead.

### Step 4: Automate Audit Evidence Collection
*SOC 2 Criteria: CC4.1–CC4.2, CC7.5*

Save weeks of manual auditor screenshots by pulling automated evidence directly from your native OS configurations and developer platforms:
* **Device Compliance Evidence:** Use `osquery` or the [OZTP Device Agent](/products/device-agent/) to generate a timestamped JSON/CSV report proving 100% of fleet devices have active disk encryption, secure boot, and healthy OS patching.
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
    <a href="/absolute-zero/" class="oztp-btn oztp-btn--primary">
      Absolute Zero Architecture Framework &rarr;
    </a>
    <a href="/absolute-zero-academy/" class="oztp-btn oztp-btn--secondary">
      View Academy Objectives &rarr;
    </a>
  </div>
</div>

---

*Explore related tooling and references:*

- [OZTP Top 10 Zero Trust Controls Reference →](/top10/){ .md-button }
- [No Root Zero Trust (NRZT) Architecture →](/no-root-zero-trust/){ .md-button }
- [Understanding No Root Zero Trust (NRZT) →](/blog/2026/05/20/no-root-zero-trust/){ .md-button }
- [OZTP Control Platform →](/products/control-platform/){ .md-button }
- [Agent Zeta Advisory Assistant →](/products/agent-zeta/){ .md-button }

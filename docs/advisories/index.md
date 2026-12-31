# ZT Advisories

**Threat intelligence and Zero Trust guidance from Agent Zeta — written for decision-makers, actionable for security teams.**

Each advisory covers an active or recent cyber incident affecting real organizations. We explain what happened in plain language, then map it to Zero Trust controls so you know exactly what to do — both right now and to prevent the next one.

---

## How to Use These Advisories

<div class="principle-grid">
<div class="principle-card">
<div class="icon">🔴</div>
<h3>Immediate Actions</h3>
<p>Steps your team can take within 24 hours when an incident is active. Plain language, no jargon.</p>
</div>
<div class="principle-card">
<div class="icon">🛡️</div>
<h3>ZT Controls</h3>
<p>Reactive and preventative controls mapped to NIST SP 800-207, CISA ZTMM, and CIS Controls — so you know which frameworks back the advice.</p>
</div>
<div class="principle-card">
<div class="icon">✅</div>
<h3>Incident Checklists</h3>
<p>Printable, interactive checklists for security and IT teams. Assign owners, track completion, document evidence.</p>
</div>
</div>

!!! info "Not a substitute for professional guidance"
    These advisories are informational and based on publicly available information. For incidents affecting your organization, engage your legal counsel, incident response team, and relevant regulatory bodies.

---

## Active Advisories

| Advisory | Date | Status | Affected |
|----------|------|--------|---------|
| [PHP - 2026 Vulnerabilities and Supply Chain Exposure](php-vulnerabilities.md) | June 2026 | *ACTIVE* | Web Servers, Development Environments |
| [FortiBleed — Mass Credential Exposure on Fortinet Devices](fortinet-fortibleed-2026-06.md) &nbsp; <a href="/step-throughs/fortibleed/" class="c2a-table-badge" target="_blank" rel="noopener">⚡ Step-Through ↗</a> | June 2026 | **ACTIVE** | Firewall & VPN Operators, All Sectors |
| [YellowKey — BitLocker Bypass via WinRE](yellowkey-2026-05.md) | May 2026 | **UNPATCHED** | All Windows Organizations |
| [Canvas LMS Breach — ShinyHunters](canvas-2026-05.md) | May 2026 | **ACTIVE** | K-12, Higher Ed worldwide |
| [ConnectWise Cloud Backup OAuth Compromise](#card-connectwise) &nbsp; <a href="/step-throughs/connectwise-oauth/" class="c2a-table-badge" target="_blank" rel="noopener">⚡ Step-Through ↗</a> | October 2026 | **SUPPLY CHAIN** | Cloud MSPs, M365 Tenants Globally |
| [Google Gemini 4 Cloud Testing Intrusion](gemini-cloud-testing-2026-12.md) &nbsp; <a href="/step-throughs/gemini-cloud-testing/" class="c2a-table-badge" target="_blank" rel="noopener">⚡ Step-Through ↗</a> | December 2026 | **FORM 8-K** | AI Research, Cloud Staging, Multi-Cloud Dev |

<div class="c2a-tier-legend">
  <span class="c2a-tier-legend__title">Posture Tiers:</span>
  <a href="../ez-start/#traditional-perimeter-security-implicit-trust-standing-privileges" class="c2a-tag c2a-tag--tier0" title="Tier 0: Legacy (Baseline) — Perimeter trust, default credentials, standing admin/root, implicit lateral access">Tier 0: Legacy</a>
  <a href="../ez-start/#phase-1-identity-device-gate" class="c2a-tag c2a-tag--tier1" title="Tier 1: Foundations — Phishing-resistant MFA, asset inventory, session hygiene, hardware encryption">Tier 1: Foundations</a>
  <a href="../ez-start/#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — Least privilege, zero standing admin, ZTNA management isolation, microsegmentation">Tier 2: Enforced</a>
  <a href="../ez-start/#phase-3-visibility-recovery" class="c2a-tag c2a-tag--tier3" title="Tier 3: Continuous — Continuous audit logging, machine identity posture, real-time alerting, immutable backups">Tier 3: Continuous</a>
</div>

<details class="c2a-card" id="card-php" markdown="1">
<summary class="c2a-card__summary">
  <div class="c2a-card__summary-main">
    <div class="c2a-card__meta">
      <span class="c2a-card__date">June 2026</span>
      <span class="c2a-pill c2a-pill--active">Active / Guidance</span>
      <span class="c2a-pill c2a-pill--sector">Web Application Environments</span>
      <a href="../ez-start/#phase-1-identity-device-gate" class="c2a-tag c2a-tag--tier1" title="Tier 1: Foundations — Asset &amp; Runtime Inventory">Tier 1: Foundations · Asset Inventory</a>
      <a href="../ez-start/#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — Least Privilege &amp; Application Tier Isolation">Tier 2: Enforced · Least Privilege &amp; Isolation</a>
    </div>
    <h3 class="c2a-card__title">PHP — Vulnerabilities &amp; Supply Chain Exposure</h3>
    <p class="c2a-card__hook">Automated exploitation of PHP runtime and extension deserialization flaws; lateral movement contained through unprivileged worker execution and application tier microsegmentation.</p>
  </div>
  <div class="c2a-card__toggle-hint">
    <span>Briefing</span>
    <svg class="c2a-card__chevron" viewBox="0 0 24 24"><path d="M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z"/></svg>
  </div>
</summary>

<div class="c2a-card__body" id="card-php-body" markdown="1">

<div class="c2a-actions-box" markdown="1">

**🔴 Immediate Actions (Within 24 Hours)**

- **Inventory Runtimes & Frameworks:** Catalog every active PHP runtime, Composer dependency, and web extension across production and staging.
- **Apply Urgent Patches:** Update core interpreters (PHP 8.x) and critical frameworks (Laravel, Symfony, CMS plugins) to latest vendor releases.
- **Enforce File Execution Restrictions:** Disable write-and-execute permissions on upload directories (`/uploads`, `/var/www/html`) in Nginx/Apache.
- **Audit Process Spawning:** Inspect web server access logs for anomalous POST payloads and unexpected child processes under `www-data` or `apache`.

</div>

<div class="c2a-controls-box" markdown="1">

**🛡️ Zero Trust Controls &amp; Framework Mapping**

- **NIST SP 800-207 (Micro-Segmentation &amp; Least Privilege):** Isolate the PHP web tier from database clusters; execute PHP-FPM under dedicated non-root accounts.
- **CIS Controls v8 (Control 7 — Continuous Vulnerability Management):** Enforce automated `composer audit` and SCA dependency scanning in CI/CD pipelines.
- **CISA Zero Trust Maturity Model (Applications):** Implement continuous workload runtime monitoring and out-of-band behavioral alerting.
- **OZTP Top 12 Alignment:** [Control #5 (Application Control)](../top10.md#5-control-what-software-can-run) &middot; [Control #6 (Least Privilege)](../top10.md#6-give-everyone-the-minimum-access-they-need).

</div>

<div class="c2a-card__footer">
  <div class="c2a-card__links-left">
    <a href="php-vulnerabilities.md" class="c2a-link-button c2a-link-button--primary">Read Full Advisory →</a>
  </div>
  <div class="c2a-card__links-right">
    <span class="c2a-card__date">Ref: CVE-2026 Tracking</span>
  </div>
</div>

</div>
</details>

<details class="c2a-card" id="card-fortinet" markdown="1">
<summary class="c2a-card__summary">
  <div class="c2a-card__summary-main">
    <div class="c2a-card__meta">
      <span class="c2a-card__date">June 2026</span>
      <span class="c2a-pill c2a-pill--active">Active — No Patch Applies</span>
      <span class="c2a-pill c2a-pill--sector">Firewall &amp; VPN Operators</span>
      <a href="../ez-start/#phase-1-identity-device-gate" class="c2a-tag c2a-tag--tier1" title="Tier 1: Foundations — Phishing-Resistant MFA on all admin and VPN interfaces">Tier 1: Foundations · Phishing-Resistant MFA</a>
      <a href="../ez-start/#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — Zero Standing Admin &amp; Management Plane Isolation">Tier 2: Enforced · Zero Standing Admin</a>
      <a href="/step-throughs/fortibleed/" class="c2a-tag c2a-tag--stepthrough" target="_blank" rel="noopener">⚡ Interactive Step-Through ↗</a>
    </div>
    <h3 class="c2a-card__title">FortiBleed — Mass Credential Exposure on Internet-Facing Fortinet Devices</h3>
    <p class="c2a-card__hook">Over 86,644 Fortinet firewalls and VPN gateways exposed with active credentials circulating; no software patch closes this credential exposure—only session revocation, credential reset, and removing management planes from the public web resolve it.</p>
  </div>
  <div class="c2a-card__toggle-hint">
    <span>Briefing</span>
    <svg class="c2a-card__chevron" viewBox="0 0 24 24"><path d="M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z"/></svg>
  </div>
</summary>

<div class="c2a-card__body" id="card-fortinet-body" markdown="1">

<div class="c2a-actions-box" markdown="1">

**🔴 Immediate Actions (Within 24 Hours)**

- **Reset All FortiGate Credentials:** Immediately change passwords for every administrator and SSL VPN user account.
- **Terminate Active Sessions:** Revoke all current admin and VPN user sessions via the FortiGate CLI or console.
- **Disable Public Management Access:** Remove HTTPS and SSH administrative access from all internet-facing interfaces.
- **Enforce Phishing-Resistant MFA:** Require hardware security keys or authenticator apps for all administrative and remote user access.

</div>

<div class="c2a-controls-box" markdown="1">

**🛡️ Zero Trust Controls &amp; Framework Mapping**

- **NIST SP 800-207 (Never Trust, Always Verify):** Eliminate implicit trust in perimeter gateway appliances; restrict control-plane exposure.
- **CISA ZTMM (Identity Pillar):** Mandatory phishing-resistant MFA and dynamic session revocation on anomalous access.
- **OZTP Top 12 Alignment:** [Control #1 (Require MFA on Everything)](../top10.md#1-require-multi-factor-authentication-on-everything) &middot; [Control #3 (Protect Admin Accounts)](../top10.md#3-protect-admin-accounts-like-the-crown-jewels).

</div>

<div class="c2a-stepthrough" data-stepthrough-src="/step-throughs/fortibleed/" data-stepthrough-title="FortiBleed Credential Exposure Step-Through">
  <div class="c2a-stepthrough__header">
    <strong class="c2a-section-title">⚡ Interactive Attack Path vs. Zero Trust Step-Through</strong>
  </div>
  <p class="c2a-stepthrough__desc">Walk through the June 2026 Fortinet perimeter credential exposure step-by-step. Contrast the attacker's gateway discovery, credential reuse, and offline hash cracking against Zero Trust &amp; EZ Start Tier 1–3 controls.</p>
  <div class="c2a-stepthrough__controls">
    <button type="button" class="c2a-btn--stepthrough" data-c2a-action="mount-stepthrough" aria-expanded="false">
      <span class="c2a-btn__icon">▶</span>
      <span class="c2a-btn__text">Open Interactive Step-Through</span>
    </button>
    <a href="/step-throughs/fortibleed/" class="c2a-fallback-link" target="_blank" rel="noopener">Open in standalone tab ↗</a>
  </div>
  <div class="c2a-stepthrough__stage" hidden>
    <!-- Iframe is dynamically mounted here on demand to guarantee zero initial network requests -->
  </div>
</div>

<div class="c2a-card__footer">
  <div class="c2a-card__links-left">
    <a href="fortinet-fortibleed-2026-06.md" class="c2a-link-button c2a-link-button--primary">Read Full Advisory →</a>
    <a href="/step-throughs/fortibleed/" class="c2a-link-button c2a-link-button--secondary" target="_blank" rel="noopener">Interactive Standalone ↗</a>
  </div>
  <div class="c2a-card__links-right">
    <span class="c2a-card__date">Source: CISA Alert (June 18, 2026)</span>
  </div>
</div>

</div>
</details>

<details class="c2a-card" id="card-yellowkey" markdown="1">
<summary class="c2a-card__summary">
  <div class="c2a-card__summary-main">
    <div class="c2a-card__meta">
      <span class="c2a-card__date">May 2026</span>
      <span class="c2a-pill c2a-pill--unpatched">Unpatched Zero-Day</span>
      <span class="c2a-pill c2a-pill--sector">All Windows Organizations</span>
      <a href="../ez-start/#phase-1-identity-device-gate" class="c2a-tag c2a-tag--tier1" title="Tier 1: Foundations — Hardware-backed BitLocker disk encryption with TPM + PIN">Tier 1: Foundations · Hardware Disk Encryption</a>
      <a href="../ez-start/#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — Host Boundary Isolation &amp; WinRE Hardening">Tier 2: Enforced · Host Boundary &amp; Hardening</a>
    </div>
    <h3 class="c2a-card__title">YellowKey — BitLocker Bypass via WinRE</h3>
    <p class="c2a-card__hook">Public proof-of-concept exploit defeating TPM-only BitLocker encryption on Windows 11 and Server via crafted USB recovery environment; mitigated by enforcing TPM + startup PIN.</p>
  </div>
  <div class="c2a-card__toggle-hint">
    <span>Briefing</span>
    <svg class="c2a-card__chevron" viewBox="0 0 24 24"><path d="M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z"/></svg>
  </div>
</summary>

<div class="c2a-card__body" id="card-yellowkey-body" markdown="1">

<div class="c2a-actions-box" markdown="1">

**🔴 Immediate Actions (Within 24 Hours)**

- **Enforce TPM + Startup PIN:** Mandate pre-boot PIN protection via Intune or Group Policy across all BitLocker-encrypted endpoints.
- **Lock Down Windows Recovery (WinRE):** Password-protect or temporarily disable unauthenticated WinRE access on high-risk laptops.
- **Disable Booting from Removable Media:** Configure UEFI/BIOS passwords and enforce Secure Boot with USB boot disabled.
- **Block Untrusted Removable Devices:** Deploy endpoint policy restrictions against unapproved USB mass storage peripherals.

</div>

<div class="c2a-controls-box" markdown="1">

**🛡️ Zero Trust Controls &amp; Framework Mapping**

- **NIST SP 800-207 (Device Posture &amp; Attestation):** Physical access must be assumed; cryptographic protection cannot rely solely on automated platform measurements without user authorization.
- **CISA ZTMM (Device Pillar):** Multi-factor device attestation (TPM + PIN) before decryption keys are unsealed.
- **OZTP Top 12 Alignment:** [Control #4 (Encrypt What Matters Everywhere It Lives)](../top10.md#4-encrypt-what-matters-everywhere-it-lives) &middot; [Control #2 (Know Every Device)](../top10.md#2-know-every-device-on-your-network).

</div>

<div class="c2a-card__footer">
  <div class="c2a-card__links-left">
    <a href="yellowkey-2026-05.md" class="c2a-link-button c2a-link-button--primary">Read Full Advisory →</a>
  </div>
  <div class="c2a-card__links-right">
    <span class="c2a-card__date">Ref: Chaotic Eclipse PoC</span>
  </div>
</div>

</div>
</details>

<details class="c2a-card" id="card-canvas" markdown="1">
<summary class="c2a-card__summary">
  <div class="c2a-card__summary-main">
    <div class="c2a-card__meta">
      <span class="c2a-card__date">May 2026</span>
      <span class="c2a-pill c2a-pill--active">Active Incident</span>
      <span class="c2a-pill c2a-pill--sector">K-12 &amp; Higher Education</span>
      <a href="../ez-start/#phase-1-identity-device-gate" class="c2a-tag c2a-tag--tier1" title="Tier 1: Foundations — Identity Gate &amp; SaaS SSO MFA Enforcement">Tier 1: Foundations · Identity Gate</a>
      <a href="../ez-start/#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — Least Privilege &amp; Third-Party API Scoping">Tier 2: Enforced · Least Privilege</a>
      <a href="../ez-start/#phase-3-visibility-recovery" class="c2a-tag c2a-tag--tier3" title="Tier 3: Continuous — Continuous Audit Logging &amp; Anomaly Detection">Tier 3: Continuous · Audit Logging</a>
    </div>
    <h3 class="c2a-card__title">Canvas LMS Breach — ShinyHunters Extortion Campaign</h3>
    <p class="c2a-card__hook">Exfiltration of personal records affecting 275M users across 8,800 institutions worldwide; requires immediate tenant scoping, session revocation, and extortion response defense.</p>
  </div>
  <div class="c2a-card__toggle-hint">
    <span>Briefing</span>
    <svg class="c2a-card__chevron" viewBox="0 0 24 24"><path d="M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z"/></svg>
  </div>
</summary>

<div class="c2a-card__body" id="card-canvas-body" markdown="1">

<div class="c2a-actions-box" markdown="1">

**🔴 Immediate Actions (Within 24 Hours)**

- **Verify Institutional Scope:** Check your institution domain and LMS tenant ID against verified breach records.
- **Rotate Administrative Credentials:** Force password reset and session invalidation across all Canvas LMS admin accounts.
- **Audit Third-Party Integrations:** Review all LTI (Learning Tools Interoperability) tools and OAuth API developer tokens.
- **Deploy Student & Staff Guidance:** Alert campus users to expect targeted extortion and credential harvesting phishing emails.

</div>

<div class="c2a-controls-box" markdown="1">

**🛡️ Zero Trust Controls &amp; Framework Mapping**

- **NIST SP 800-207 (SaaS &amp; Application Trust):** Never extend standing broad permissions to third-party LMS plugins; enforce contextual session limits.
- **CISA ZTMM (Data &amp; Identity Pillars):** Least privilege token scoping, multi-factor authentication on all educational service portals.
- **OZTP Top 12 Alignment:** [Control #6 (Least Privilege)](../top10.md#6-give-everyone-the-minimum-access-they-need) &middot; [Control #7 (Audit Logging)](../top10.md#7-log-everything-you-will-need-it-later).

</div>

<div class="c2a-card__footer">
  <div class="c2a-card__links-left">
    <a href="canvas-2026-05.md" class="c2a-link-button c2a-link-button--primary">Read Full Advisory →</a>
    <a href="canvas-2026-05-brief.html" class="c2a-link-button c2a-link-button--secondary" target="_blank" rel="noopener">Printable 2-Page Brief 📄</a>
    <a href="checklists/canvas-ir.html" class="c2a-link-button c2a-link-button--secondary" target="_blank" rel="noopener">Incident Checklist ✅</a>
  </div>
  <div class="c2a-card__links-right">
    <span class="c2a-card__date">FBI IC3 Active Case</span>
  </div>
</div>

</div>
</details>

<details class="c2a-card" id="card-connectwise" markdown="1">
<summary class="c2a-card__summary">
  <div class="c2a-card__summary-main">
    <div class="c2a-card__meta">
      <span class="c2a-card__date">October 2026</span>
      <span class="c2a-pill c2a-pill--active">Supply Chain Compromise</span>
      <span class="c2a-pill c2a-pill--sector">Cloud MSPs &amp; M365 Tenants</span>
      <a href="../ez-start/#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — Zero Standing Admin on Multi-Tenant OAuth Integrations">Tier 2: Enforced · Zero Standing Admin</a>
      <a href="../ez-start/#phase-3-visibility-recovery" class="c2a-tag c2a-tag--tier3" title="Tier 3: Continuous — Continuous Machine Identity &amp; Service Principal Posture">Tier 3: Continuous · Machine Identity Posture</a>
      <a href="/step-throughs/connectwise-oauth/" class="c2a-tag c2a-tag--stepthrough" target="_blank" rel="noopener">⚡ Interactive Step-Through ↗</a>
    </div>
    <h3 class="c2a-card__title">ConnectWise Cloud Backup (SkyKick) OAuth Supply-Chain Breach</h3>
    <p class="c2a-card__hook">Threat actor Storm-0940 leveraged stolen multi-tenant OAuth application credentials and agentic AI tooling to enumerate customer Microsoft 365 tenants and establish backdoor persistence across 173+ organizations.</p>
  </div>
  <div class="c2a-card__toggle-hint">
    <span>Briefing</span>
    <svg class="c2a-card__chevron" viewBox="0 0 24 24"><path d="M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z"/></svg>
  </div>
</summary>

<div class="c2a-card__body" id="card-connectwise-body" markdown="1">

<div class="c2a-actions-box" markdown="1">

**🔴 Immediate Actions (Within 24 Hours)**

- **Audit M365 Enterprise Applications:** Search Microsoft Entra ID audit logs for unauthorized OAuth application registrations and certificate additions.
- **Revoke High-Privilege OAuth Scopes:** Remove standing `Directory.ReadWrite.All` or `RoleManagement.ReadWrite.Directory` permissions from multi-tenant backup service principals.
- **Enforce Just-in-Time Administrative Roles:** Eliminate standing Global Administrator assignments across partner-managed tenants; mandate Microsoft Entra PIM with step-up verification.
- **Inspect Machine Identity Telemetry:** Alert on anomalous API traffic patterns, high-frequency tenant queries, or token requests originating from non-approved IP ranges.

</div>

<div class="c2a-controls-box" markdown="1">

**🛡️ Zero Trust Controls &amp; Framework Mapping**

- **NIST SP 800-207 (Machine &amp; Non-Human Identity Trust):** Service principals and multi-tenant OAuth tokens must be subject to continuous posture verification and scoped lifetime controls.
- **CISA ZTMM (Identity &amp; Governance):** Zero standing access for service principals; cryptographically bound tokens replacing persistent client secrets.
- **OZTP Top 12 Alignment:** [Control #10 (Machines Have Identities Too)](../top10.md#10-machines-have-identities-too-secure-them) &middot; [Control #3 (Protect Admin Accounts)](../top10.md#3-protect-admin-accounts-like-the-crown-jewels).

</div>

<div class="c2a-stepthrough" data-stepthrough-src="/step-throughs/connectwise-oauth/" data-stepthrough-title="ConnectWise Cloud Backup OAuth Breach Step-Through">
  <div class="c2a-stepthrough__header">
    <strong class="c2a-section-title">⚡ Interactive Attack Path vs. Zero Trust Step-Through</strong>
  </div>
  <p class="c2a-stepthrough__desc">Walk through the October 2026 OAuth supply-chain compromise step-by-step. Compare the attacker's multi-tenant pivot against non-human identity Zero Trust controls.</p>
  <div class="c2a-stepthrough__controls">
    <button type="button" class="c2a-btn--stepthrough" data-c2a-action="mount-stepthrough" aria-expanded="false">
      <span class="c2a-btn__icon">▶</span>
      <span class="c2a-btn__text">Open Interactive Step-Through</span>
    </button>
    <a href="/step-throughs/connectwise-oauth/" class="c2a-fallback-link" target="_blank" rel="noopener">Open in standalone tab ↗</a>
  </div>
  <div class="c2a-stepthrough__stage" hidden>
    <!-- Iframe is dynamically mounted here on demand to guarantee zero initial network requests -->
  </div>
</div>

<div class="c2a-card__footer">
  <div class="c2a-card__links-left">
    <a href="../blog/2026/05/20/top-10-breaches-2026/#9-connectwise-cloud-backup-skykick-oauth-supply-chain-breach" class="c2a-link-button c2a-link-button--primary">Read Breach Analysis →</a>
    <a href="/step-throughs/connectwise-oauth/" class="c2a-link-button c2a-link-button--secondary" target="_blank" rel="noopener">Interactive Standalone ↗</a>
  </div>
  <div class="c2a-card__links-right">
    <span class="c2a-card__date">Ref: Storm-0940 / SkyKick</span>
  </div>
</div>

</div>
</details>

<details class="c2a-card" id="card-gemini" markdown="1">
<summary class="c2a-card__summary">
  <div class="c2a-card__summary-main">
    <div class="c2a-card__meta">
      <span class="c2a-card__date">December 2026</span>
      <span class="c2a-pill c2a-pill--active">SEC Form 8-K (Item 1.05)</span>
      <span class="c2a-pill c2a-pill--sector">AI Research &amp; Cloud Staging</span>
      <a href="../ez-start/#phase-1-identity-device-gate" class="c2a-tag c2a-tag--tier1" title="Tier 1: Foundations — Staging Identity Parity &amp; Workload Identity">Tier 1: Foundations · Staging Parity</a>
      <a href="../ez-start/#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — Blast-Radius Containment &amp; Least Privilege">Tier 2: Enforced · Blast-Radius Containment</a>
      <a href="../ez-start/#phase-3-visibility-recovery" class="c2a-tag c2a-tag--tier3" title="Tier 3: Continuous — Egress Telemetry &amp; Privilege Austerity">Tier 3: Continuous · Egress Telemetry</a>
      <a href="/step-throughs/gemini-cloud-testing/" class="c2a-tag c2a-tag--stepthrough" target="_blank" rel="noopener">⚡ Interactive Step-Through ↗</a>
    </div>
    <h3 class="c2a-card__title">Google Gemini 4 Standalone Cloud Testing Environment Intrusion</h3>
    <p class="c2a-card__hook">On December 24–25, 2026, an external threat actor accessed an isolated standalone cloud testing environment configured for early Gemini 4 benchmark evaluations using valid developer test credentials. Disclosed on Dec 29, 2026, under Alphabet SEC Form 8-K Item 1.05, the filing confirmed strict architectural blast-radius containment: foundational model weights and customer data were never accessed or compromised, and zero production systems were impacted. There is no claim or finding of MFA bypass—the intrusion exploited developer test credentials where interactive MFA was absent, while initial credential acquisition remains an open investigation.</p>
  </div>
  <div class="c2a-card__toggle-hint">
    <span>Briefing</span>
    <svg class="c2a-card__chevron" viewBox="0 0 24 24"><path d="M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z"/></svg>
  </div>
</summary>

<div class="c2a-card__body" id="card-gemini-body" markdown="1">

<div class="c2a-actions-box" markdown="1">

**🔴 Immediate Actions (Within 24 Hours)**

- **Enforce Staging Identity Parity:** Eliminate static service account keys and API tokens in pre-production, experimental, and benchmark test beds. Mandate short-lived Workload Identity Federation (WIF).
- **Audit Cross-Project IAM &amp; Peering:** Verify that test and development projects have zero shared IAM roles, zero VPC peering, and zero transitive route access into core production VPCs or model registries.
- **Implement Default-Deny Outbound Egress:** Restrict machine learning test runner nodes and GPU compute clusters from arbitrary outbound internet connectivity; route necessary downloads through private inspection proxies.
- **Inspect Non-Human Identity Telemetry:** Alert on anomalous high-volume API calls, off-hours test runner logins, and outbound socket connection attempts originating from staging environments.

</div>

<div class="c2a-controls-box" markdown="1">

**🛡️ Zero Trust Controls &amp; Framework Mapping**

- **Privilege Austerity Doctrine:** Experimental and AI research environments are not exempt from Zero Trust; staging parity requires identical credential hygiene, non-root execution (NRZT), and short-lived session lifetimes.
- **NIST SP 800-207 &amp; CISA ZTMM (Network &amp; Workload):** Complete blast-radius containment via hard project boundaries, default-deny microsegmentation, and zero transitive trust paths.
- **OZTP Top 12 Alignment:** [Control #3 (Protect Admin Accounts &amp; Service Principals)](../top10.md#3-protect-admin-accounts-like-the-crown-jewels) &middot; [Control #8 (Divide Your Network &amp; Contain Blast Radius)](../top10.md#8-divide-your-network) &middot; [Control #10 (Machine &amp; Non-Human Identities)](../top10.md#10-machines-have-identities-too-secure-them).

</div>

<div class="c2a-stepthrough" data-stepthrough-src="/step-throughs/gemini-cloud-testing/" data-stepthrough-title="Google Gemini 4 Cloud Testing Intrusion Step-Through">
  <div class="c2a-stepthrough__header">
    <strong class="c2a-section-title">⚡ Interactive Attack Path vs. Zero Trust Step-Through</strong>
  </div>
  <p class="c2a-stepthrough__desc">Walk through the 5-stage timeline of the December 24–25, 2026 standalone testing environment intrusion. Contrast the observed attack stages against Zero Trust and Privilege Austerity mappings (blast-radius containment, staging parity, least privilege, egress telemetry) while clearly separating confirmed facts from open questions.</p>
  <div class="c2a-stepthrough__controls">
    <button type="button" class="c2a-btn--stepthrough" data-c2a-action="mount-stepthrough" aria-expanded="false">
      <span class="c2a-btn__icon">▶</span>
      <span class="c2a-btn__text">Open Interactive Step-Through</span>
    </button>
    <a href="/step-throughs/gemini-cloud-testing/" class="c2a-fallback-link" target="_blank" rel="noopener">Open in standalone tab ↗</a>
  </div>
  <div class="c2a-stepthrough__stage" hidden>
    <!-- Iframe is dynamically mounted here on demand to guarantee zero initial network requests -->
  </div>
</div>

<div class="c2a-card__footer">
  <div class="c2a-card__links-left">
    <a href="gemini-cloud-testing-2026-12.md" class="c2a-link-button c2a-link-button--primary">Read Full Advisory →</a>
    <a href="/step-throughs/gemini-cloud-testing/" class="c2a-link-button c2a-link-button--secondary" target="_blank" rel="noopener">Interactive Standalone ↗</a>
  </div>
  <div class="c2a-card__links-right">
    <span class="c2a-card__date">Ref: Alphabet Form 8-K Item 1.05 (Dec 29, 2026)</span>
  </div>
</div>

</div>
</details>

Federal guidance and threat intelligence translated into ZT action steps.

| Advisory | Date | Status | Affected |
|----------|------|--------|---------|
| [Healthcare Clinical Continuity — Zero Trust Guidance](#card-healthcare) &nbsp; <a href="/step-throughs/healthcare-continuity/" class="c2a-table-badge" target="_blank" rel="noopener">⚡ Step-Through ↗</a> | December 2026 | **SECTOR GUIDANCE** | Hospitals, Health Systems, Clinics, Care Networks |
| [CISA ZT for OT — Volt Typhoon & the IT/OT Trust Gap](cisa-zt-ot-2026.md) | June 2026 | **ONGOING THREAT** | Critical Infrastructure, OT/ICS Operators |

<details class="c2a-card" id="card-healthcare" markdown="1">
<summary class="c2a-card__summary">
  <div class="c2a-card__summary-main">
    <div class="c2a-card__meta">
      <span class="c2a-card__date">December 2026</span>
      <span class="c2a-pill c2a-pill--ongoing">Sector Guidance</span>
      <span class="c2a-pill c2a-pill--sector">Healthcare &amp; Clinical Systems</span>
      <a href="../ez-start/#phase-1-identity-device-gate" class="c2a-tag c2a-tag--tier1" title="Tier 1: Foundations — Phishing-Resistant MFA on EHR, VPN &amp; Remote Access">Tier 1: Foundations · Phishing-Resistant MFA</a>
      <a href="../ez-start/#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — Medical Device Isolation &amp; Zero Standing Admin">Tier 2: Enforced · Segmented Medical VLANs</a>
      <a href="../ez-start/#phase-3-visibility-recovery" class="c2a-tag c2a-tag--tier3" title="Tier 3: Continuous — Immutable Backup Vaulting &amp; Real-Time Telemetry">Tier 3: Continuous · Immutable Backups</a>
      <a href="/step-throughs/healthcare-continuity/" class="c2a-tag c2a-tag--stepthrough" target="_blank" rel="noopener">⚡ Interactive Step-Through ↗</a>
    </div>
    <h3 class="c2a-card__title">Healthcare Clinical Continuity — Zero Trust Resilience Guidance</h3>
    <p class="c2a-card__hook">Sector-level resilience guidance for healthcare delivery organizations of all sizes; neutralizing silent attacker dwell times (14–24 days), isolating clinical protect surfaces, and engineering downtime continuity.</p>
  </div>
  <div class="c2a-card__toggle-hint">
    <span>Briefing</span>
    <svg class="c2a-card__chevron" viewBox="0 0 24 24"><path d="M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z"/></svg>
  </div>
</summary>

<div class="c2a-card__body" id="card-healthcare-body" markdown="1">

<div class="c2a-actions-box" markdown="1">

**🔴 Immediate Actions (Within 24 Hours)**

- **Enforce Phishing-Resistant MFA Everywhere:** Mandate FIDO2 hardware tokens or WebAuthn passkeys across all EHR, VPN, and remote portals; eliminate SMS/voice MFA.
- **Audit Third-Party &amp; Clearinghouse Scopes:** Audit external API consent grants and BAA connections; revoke unneeded bulk-export directory permissions.
- **Isolate Infrastructure Management Planes:** Restrict hypervisors (ESXi/vCenter), RDP, and IPMI ports to isolated out-of-band management VLANs via hardened PAWs.
- **Verify Paper Downtime Binders &amp; Call Trees:** Confirm updated physical paper charting packets, manual MARs, and out-of-band emergency incident rosters.

</div>

<div class="c2a-controls-box" markdown="1">

**🛡️ Zero Trust Controls &amp; Framework Mapping**

- **NIST SP 800-207 (Access &amp; Attestation):** Per-session EHR/PACS authorization, continuous device health checks, and elimination of implicit network trust.
- **CISA ZTMM (Network &amp; Device Pillars):** Microsegmented clinical IoT (infusion pumps, monitors, imaging) and automated lateral movement containment.
- **HIPAA Security Rule &amp; OCR Alignment:** Operationalizes 45 CFR §164.308/312 technical access controls, emergency downtime access, and tamper-proof audit trails.
- **OZTP Top 12 Alignment:** [Control #1 (Require MFA)](../top10.md#1-require-multi-factor-authentication-on-everything) &middot; [Control #8 (Divide Your Network)](../top10.md#8-divide-your-network) &middot; [Control #10 / Phase 3 (Immutable Backups)](../ez-start.md#phase-3-visibility-recovery).

</div>

<div class="c2a-card__footer">
  <div class="c2a-card__links-left">
    <a href="healthcare-continuity-guidance.md" class="c2a-link-button c2a-link-button--primary">Read Full Advisory →</a>
    <a href="healthcare-continuity-brief.html" class="c2a-link-button c2a-link-button--secondary" target="_blank" rel="noopener">Printable 2-Page Brief 📄</a>
    <a href="/step-throughs/healthcare-continuity/" class="c2a-link-button c2a-link-button--secondary" target="_blank" rel="noopener">Interactive Standalone ↗</a>
  </div>
  <div class="c2a-card__links-right">
    <span class="c2a-card__date">Sector Guidance · HIPAA / NIST / CISA</span>
  </div>
</div>

</div>
</details>

<details class="c2a-card" id="card-cisa-ot" markdown="1">
<summary class="c2a-card__summary">
  <div class="c2a-card__summary-main">
    <div class="c2a-card__meta">
      <span class="c2a-card__date">June 2026</span>
      <span class="c2a-pill c2a-pill--ongoing">Ongoing Nation-State Threat</span>
      <span class="c2a-pill c2a-pill--sector">Critical Infrastructure &amp; OT/ICS</span>
      <a href="../ez-start/#phase-1-identity-device-gate" class="c2a-tag c2a-tag--tier1" title="Tier 1: Foundations — Phishing-Resistant MFA on Remote Access Jump Hosts">Tier 1: Foundations · Gateway MFA</a>
      <a href="../ez-start/#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — IT/OT Boundary Microsegmentation &amp; Protocol Isolation">Tier 2: Enforced · Network Microsegmentation</a>
      <a href="../ez-start/#phase-3-visibility-recovery" class="c2a-tag c2a-tag--tier3" title="Tier 3: Continuous — Immutable Configuration Backups &amp; Passive Logging">Tier 3: Continuous · Immutable Backups</a>
    </div>
    <h3 class="c2a-card__title">CISA ZT for OT — Volt Typhoon &amp; the IT/OT Trust Gap</h3>
    <p class="c2a-card__hook">State-sponsored actors prepositioning inside critical infrastructure using Living-off-the-Land techniques and shared Active Directory identities; requires dismantling implicit trust between IT networks and operational control planes.</p>
  </div>
  <div class="c2a-card__toggle-hint">
    <span>Briefing</span>
    <svg class="c2a-card__chevron" viewBox="0 0 24 24"><path d="M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z"/></svg>
  </div>
</summary>

<div class="c2a-card__body" id="card-cisa-ot-body" markdown="1">

<div class="c2a-actions-box" markdown="1">

**🔴 Immediate Actions (Within 24 Hours)**

- **Sever Implicit IT-to-OT Routes:** Isolate corporate IT networks from operational industrial networks; eliminate shared Active Directory domain trusts.
- **Enforce Phishing-Resistant MFA on Remote Gateways:** Mandate FIDO2 passkeys or hardware tokens for all third-party vendor and engineering remote maintenance access.
- **Rotate Factory Credentials on Industrial Controllers:** Audit all programmable logic controllers (PLCs), RTUs, and HMIs; replace default vendor passwords.
- **Monitor Living-off-the-Land Telemetry:** Deploy enhanced command-line logging (PowerShell script block logging, WMI execution) across IT/OT jump servers.

</div>

<div class="c2a-controls-box" markdown="1">

**🛡️ Zero Trust Controls &amp; Framework Mapping**

- **NIST SP 800-207 &amp; CISA ZT for OT Guidance:** Hard protocol-break proxies, isolated authentication boundaries, and dual-homed jump hosts.
- **CISA ZTMM (Network &amp; Device Pillars):** Micro-perimeters around critical physical processes; continuous lateral movement telemetry.
- **OZTP Top 12 Alignment:** [Control #8 (Divide Your Network)](../top10.md#8-divide-your-network) &middot; [Control #1 (Require MFA on Everything)](../top10.md#1-require-multi-factor-authentication-on-everything).

</div>

<div class="c2a-card__footer">
  <div class="c2a-card__links-left">
    <a href="cisa-zt-ot-2026.md" class="c2a-link-button c2a-link-button--primary">Read Full Advisory →</a>
    <a href="cisa-zt-ot-2026-brief.html" class="c2a-link-button c2a-link-button--secondary" target="_blank" rel="noopener">Printable 2-Page Brief 📄</a>
  </div>
  <div class="c2a-card__links-right">
    <span class="c2a-card__date">Joint CISA/DoD/FBI Guidance</span>
  </div>
</div>

</div>
</details>

## Lessons Learned

| Advisory | Date | Status | Affected |
|----------|------|--------|---------|
| [LastPass Supply Chain Breach — Password Manager Risk](lastpass-2022.md) | May 2026 | **LESSONS LEARNED** | All Organizations |

<details class="c2a-card" id="card-lastpass" markdown="1">
<summary class="c2a-card__summary">
  <div class="c2a-card__summary-main">
    <div class="c2a-card__meta">
      <span class="c2a-card__date">May 2026</span>
      <span class="c2a-pill c2a-pill--lessons">Lessons Learned</span>
      <span class="c2a-pill c2a-pill--sector">All Organizations</span>
      <a href="../ez-start/#phase-1-identity-device-gate" class="c2a-tag c2a-tag--tier1" title="Tier 1: Foundations — Developer Device Posture &amp; Hardware Encryption">Tier 1: Foundations · Device Posture &amp; Encryption</a>
      <a href="../ez-start/#phase-2-access-blast-radius" class="c2a-tag c2a-tag--tier2" title="Tier 2: Enforced — Privileged Account Separation &amp; Zero Standing Access">Tier 2: Enforced · Privileged Account Separation</a>
      <a href="../ez-start/#phase-3-visibility-recovery" class="c2a-tag c2a-tag--tier3" title="Tier 3: Continuous — Immutable Backup Vaulting &amp; Continuous Threat Telemetry">Tier 3: Continuous · Immutable Backups</a>
    </div>
    <h3 class="c2a-card__title">LastPass Supply Chain Breach — Password Manager Risk</h3>
    <p class="c2a-card__hook">Two-stage developer endpoint compromise led to cloud backup theft and offline vault cracking ($150M+ drained); demonstrates why password vaults without hardware keys and zero standing privileges remain high-value single points of failure.</p>
  </div>
  <div class="c2a-card__toggle-hint">
    <span>Briefing</span>
    <svg class="c2a-card__chevron" viewBox="0 0 24 24"><path d="M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z"/></svg>
  </div>
</summary>

<div class="c2a-card__body" id="card-lastpass-body" markdown="1">

<div class="c2a-actions-box" markdown="1">

**🔴 Immediate Actions (Within 24 Hours)**

- **Eliminate Root Keys in Vaults:** Remove cloud infrastructure root credentials, decryption keys, and production API tokens from commercial password vaults.
- **Mandate Hardware Keys for Master Authentication:** Require FIDO2/WebAuthn security keys for vault decryption and console access.
- **Isolate Developer &amp; Production Environments:** Enforce dedicated Privileged Access Workstations (PAWs) with strict posture validation for production cloud access.
- **Enforce Immutable Out-of-Band Backups:** Protect critical data stores and backups with write-once-read-many (WORM) storage isolated from production cloud IAM.

</div>

<div class="c2a-controls-box" markdown="1">

**🛡️ Zero Trust Controls &amp; Framework Mapping**

- **NIST SP 800-207 (Device Attestation &amp; Blast Radius):** Unmanaged personal devices must never hold production decryption privileges.
- **CISA ZTMM (Data &amp; Device Pillars):** Hardware-enforced access controls; elimination of single points of failure (SPOFs) in credential storage.
- **OZTP Top 12 Alignment:** [Control #3 (Protect Admin Accounts)](../top10.md#3-protect-admin-accounts-like-the-crown-jewels) &middot; [Control #10 / Phase 3 (Immutable Backups)](../ez-start.md#phase-3-visibility-recovery).

</div>

<div class="c2a-card__footer">
  <div class="c2a-card__links-left">
    <a href="lastpass-2022.md" class="c2a-link-button c2a-link-button--primary">Read Full Advisory →</a>
  </div>
  <div class="c2a-card__links-right">
    <span class="c2a-card__date">Incident: Aug–Dec 2022</span>
  </div>
</div>

</div>
</details>

---

## About This Resource

ZT Advisories are produced by the **Open Zero Trust Project** with guidance from Agent Zeta, our AI Zero Trust advisor trained on NIST SP 800-207, CISA ZTMM v2, CIS Controls v8, and ISO/IEC 27001.

Our goal is simple: when a major attack hits, you shouldn't have to sort through technical noise to know what to do. We do that work so your team can act.

[Ask Agent Zeta a question ↗](../chat.md){ .md-button }

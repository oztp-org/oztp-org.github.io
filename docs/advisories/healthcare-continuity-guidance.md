# Advisory: Zero Trust Guidance for Healthcare Organizations — Clinical Continuity, Clearinghouse Risk, and Ransomware Resilience

<div class="advisory-meta">
  <span class="advisory-badge badge-active">SECTOR GUIDANCE</span>
  <span class="advisory-badge badge-sector">Healthcare &amp; Clinical Systems</span>
  <span class="advisory-meta-text">Published December 30, 2026 &nbsp;·&nbsp; Guidance for Hospitals, Clinics, Dental Offices &amp; Care Networks</span>
</div>

[📄 Advisory Brief & Handout (2-page printable)](healthcare-continuity-brief.html){ .md-button target=_blank } [⚡ Interactive Step-Through Prototype](/step-throughs/healthcare-continuity/){ .md-button target=_blank } [📖 Analytical Article](../blog/posts/healthcare-continuity-zero-trust.md){ .md-button } [✉ Email to a Colleague](mailto:?subject=Zero%20Trust%20Guidance%20for%20Healthcare%20Organizations&body=Sharing%20the%20Open%20Zero%20Trust%20Project's%20healthcare%20guidance%20advisory%20on%20clinical%20continuity%2C%20clearinghouse%20risk%2C%20and%20ransomware%20resilience.%0A%0AIncludes%20immediate%2024-hour%20actions%2C%20NIST%2FCISA%2FHIPAA%20mappings%2C%20and%20practitioner%20checklists%20for%20both%20small%20clinics%20and%20large%20health%20systems%3A%0Ahttps%3A%2F%2Foztp.org%2Fadvisories%2Fhealthcare-continuity-guidance%2F){ .md-button }

---

!!! info "Sector-Level Resilience Guidance — Patient Safety in the Crosshairs"
    In enterprise IT, a network intrusion disrupts communications and delays transactions. In healthcare, a network intrusion diverts ambulances, delays chemotherapy and dialysis, forces clinicians onto manual paper charts, and severs digital vital-sign feeds. Cybersecurity in healthcare is not an administrative overhead—it is a **core patient safety discipline**.

    This advisory translates Zero Trust principles into actionable resilience guidance for healthcare delivery organizations (HDOs) of all sizes: large hospital networks, regional academic medical centers, independent community clinics, ambulatory surgery centers, physician practices, and dental offices. It addresses the systemic conditions exploited across healthcare intrusions: **extended attacker dwell time (14–24 days)**, **upstream clearinghouse concentration risk**, and **unsegmented clinical networks**.

---

## Executive Brief

For decades, healthcare cybersecurity relied on traditional perimeter defenses: firewalls guarding hospital campus borders, trusted internal networks, and implicit access for clinical workstations. As hospitals integrated electronic health records (EHR), automated telemetry, infusion pumps, cloud billing APIs, and third-party clearinghouses, that trusted perimeter dissolved.

Today, attackers rarely break through perimeter firewalls with dramatic zero-day exploits. Instead, intrusions follow a consistent, insidious multi-week progression:

1. **Quiet Entry & Silent Dwell Time:** Attackers gain entry through commodity phishing, stolen credentials on unhardened VPNs, or compromised third-party vendor portals. Rather than immediately detonating ransomware, threat actors quietly establish persistence for **14 to 24 days**, harvesting memory artifacts (`lsass.exe`), mapping Active Directory relationships, and locating online backup repositories.
2. **Upstream Clearinghouse & Supply Chain Leverage:** Modern healthcare relies on consolidated intermediaries for electronic data interchange (EDI), insurance eligibility verification, claims processing, and digital prescription routing. A disruption at an upstream clearinghouse or vendor API creates cascading billing and operational stoppages across thousands of unaffiliated practices.
3. **Clinical Operational Interruption:** When encryption binaries deploy or network containment isolation is triggered, electronic medical records (EMR/EHR), picture archiving systems (PACS), and lab information systems (LIS) go offline. Care teams are forced into manual downtime workflows, manual medication verification, and emergency paper tracking.

Zero Trust Architecture dismantles this attack path. By removing implicit perimeter trust, enforcing phishing-resistant authentication, isolating clinical protect surfaces via microsegmentation, and vaulting immutable backups, healthcare organizations prevent single points of failure from threatening clinical operations.

---

## At a Glance

| Dimension | Sector Guidance Specification |
|---|---|
| **Target Sector** | Hospitals, Health Systems, Community Clinics, Dental Offices, Physician Practices, Care Networks |
| **Published Date** | December 30, 2026 |
| **Primary Threat Vector** | Credential theft → extended silent dwell time (14–24 days) → lateral pivot to EHR & backups |
| **Sector Failure Mode** | Flat internal networks, shared domain administration, unsegmented medical IoT, single clearinghouse SPOFs |
| **Patient Safety Impact** | Ambulance diversion, postponed surgical procedures, downtime paper charting, lost telemetry |
| **Core ZT Intervention** | Phishing-resistant MFA on all portals + microsegmentation + immutable WORM backups + PAWs |
| **Interactive Prototype** | [Standalone Example Healthcare Ransomware Step-Through](/step-throughs/healthcare-continuity/) |
| **Analytical Companion** | [Clinical Continuity in the Crosshairs (Blog Analysis)](../blog/posts/healthcare-continuity-zero-trust.md) |

---

## 🔴 Immediate Actions (Within 24 Hours)

Every healthcare organization—regardless of size or budget—must verify these four immediate containment safeguards today:

```
┌───────────────────────────────────────────────────────────────────────────┐
│                    24-HOUR EMERGENCY HEALTHCARE ACTIONS                   │
├───────────────────────────────────┬───────────────────────────────────────┤
│ 1. Phishing-Resistant MFA Gate    │ 2. Audit Third-Party & OAuth Scopes   │
│    Mandate FIDO2/WebAuthn tokens  │    Revoke unneeded clearinghouse EDI  │
│    or managed push MFA across all │    delegations, vendor remote tunnels,│
│    EHR, VPN, and remote portals.  │    and high-privilege app consents.   │
├───────────────────────────────────┼───────────────────────────────────────┤
│ 3. Isolate Management Planes      │ 4. Verify Physical Downtime Binders   │
│    Sever public web access to     │    Confirm printed paper forms, offline│
│    ESXi, vCenter, RDP, and IPMI   │    eMAR read caches, and secondary    │
│    consoles; require jump hosts.  │    out-of-band phone/radio rosters.   │
└───────────────────────────────────┴───────────────────────────────────────┘
```

1. **Enforce Phishing-Resistant MFA on All Remote & Clinical Portals:**
   - Immediately mandate hardware security keys (FIDO2/WebAuthn) or managed app-based MFA with number matching on all VPN gateways, remote desktop services, webmail, and remote EHR access points (Epic Rover/Haiku, Cerner, AthenaHealth, Dentrix Ascend).
   - Disable SMS, voice calls, and basic unvalidated push notifications as MFA factors for any administrative or clinical remote login.

2. **Audit Third-Party Clearinghouse & OAuth Application Consents:**
   - Audit all external identity federation links, business associate (BA) connections, and OAuth application grants in Microsoft Entra ID / Google Workspace / Okta.
   - Revoke unapproved third-party integrations with `Directory.ReadWrite.All`, `Mail.ReadWrite`, or bulk record access scopes. Require explicit, documented clinical or financial justification for every integrated clearinghouse connector.

3. **Isolate Hypervisor & Infrastructure Management Planes:**
   - Verify that hypervisor consoles (VMware ESXi, vCenter, Hyper-V, Proxmox), server lights-out cards (iLO, iDRAC, IPMI), and core network switches are **completely inaccessible from the public internet and separated from clinical workstation subnets**.
   - Restrict management interfaces to a dedicated out-of-band management VLAN reachable exclusively via hardened jump boxes or privileged access workstations (PAWs).

4. **Verify Paper Downtime Binders & Out-of-Band Incident Rosters:**
   - Ensure every nursing unit, pharmacy depot, and clinic front desk has updated physical paper charting packets, manual medication administration records (MAR), and emergency lab requisition slips.
   - Verify out-of-band communication trees (satellite phones, cellular messaging, external call trees) that do not depend on the hospital’s primary email domain or VoIP infrastructure.

---

## Standardized Posture Tier Mapping (Tiers 0–3)

The Open Zero Trust Project categorizes healthcare cybersecurity posture across four standardized tiers, showing the evolution from vulnerable legacy baselines to resilient continuous defense:

```
  ┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
  │ Tier 0: Legacy  │ ────> │Tier 1: Foundation│ ────> │Tier 2: Enforced │ ────> │Tier 3:Continuous│
  │ Implicit Trust  │       │ Identity Gated  │       │ Microsegmented  │       │ Resilient Auto  │
  └─────────────────┘       └─────────────────┘       └─────────────────┘       └─────────────────┘
```

### Tier 0: Legacy (Implicit Trust & Perimeter Defense)
- **Architecture:** Flat network where nursing workstations, diagnostic workstations, infusion pumps, and lab servers sit on shared subnets.
- **Identity & Access:** Single Active Directory domain shared between corporate email and clinical machinery; passwords with SMS MFA; standing Domain Admin privileges for IT generalists and vendor accounts.
- **Recovery & Data:** Online network share backups (NAS/SAN) domain-joined to Active Directory; untested manual recovery processes.
- **Attack Trajectory:** Attacker compromises single workstation, dumps `lsass.exe` credentials, moves laterally across shared subnets within hours, encrypts EHR servers and hypervisors, and wipes online backups.

### Tier 1: Foundations (Identity & Device Gated)
- **Architecture:** Network segmentation between guest Wi-Fi, general office IT, and clinical server networks.
- **Identity & Access:** Phishing-resistant MFA (FIDO2 passkeys) on all external access, EHR systems, and email; strict session timeout policies on clinical floor workstations.
- **Device Posture:** Complete asset inventory cataloging all clinical workstations, servers, and connected medical devices; full-disk hardware encryption (BitLocker/FileVault) enforced on all laptops and endpoints.
- **Reference:** Aligns with [EZ Start Phase 1](../ez-start.md#phase-1-identity-device-gate).

### Tier 2: Enforced (Least Privilege & Clinical Microsegmentation)
- **Architecture:** Hard microsegmentation isolating Internet of Medical Things (IoMT), Picture Archiving (PACS), and EHR databases into dedicated micro-perimeters; zero direct workstation-to-workstation communication.
- **Identity & Access:** Zero standing administrative privileges; Just-In-Time (JIT) role elevation with approval workflows; dedicated Privileged Access Workstations (PAWs) for directory and database management.
- **Workload Protection:** Application allowlisting (WDAC/AppLocker) on fixed-function clinical endpoints (nursing carts, lab analyzers, reception kiosks); read-only downtime workstations caching 15-minute emergency patient MAR snapshots.
- **Reference:** Aligns with [EZ Start Phase 2](../ez-start.md#phase-2-access-blast-radius).

### Tier 3: Continuous (Automated Resilience & Continuous Telemetry)
- **Architecture:** Zero implicit network trust; continuous software-defined boundary enforcement and dynamic trust scoring based on device health, identity context, and behavioral metrics.
- **Recovery & Data:** Physically isolated, air-gapped, or cloud Write-Once-Read-Many (WORM) immutable backups with automated daily cryptographic integrity validation and quarterly live restore drills.
- **Telemetry & Response:** Centralized SIEM/EDR ingesting command-line telemetry and Kerberos ticket activity; automated containment playbooks isolating anomalous endpoints within seconds of credential scraping detection.
- **Reference:** Aligns with [EZ Start Phase 3](../ez-start.md#phase-3-visibility-recovery).

---

## 🛡️ Zero Trust Controls & Framework Mapping

Zero Trust is the architectural implementation of defense-in-depth recommended by federal agencies and international standards bodies.

```
┌────────────────────────┬──────────────────────────────────────────────────────────────────┐
│ Framework Authority    │ Healthcare Zero Trust Alignment                                  │
├────────────────────────┼──────────────────────────────────────────────────────────────────┤
│ NIST SP 800-207        │ Tenets 1, 2, 3 & 6: Identity-based per-session authorization;     │
│ Zero Trust Architecture│ elimination of network location trust; continuous attestation.   │
├────────────────────────┼──────────────────────────────────────────────────────────────────┤
│ CISA ZTMM v2           │ Identity, Devices, Networks, Applications/Workloads, and Data:   │
│ Maturity Model         │ Transitioning clinical infrastructure from Traditional to        │
│                        │ Advanced/Optimal stages.                                         │
├────────────────────────┼──────────────────────────────────────────────────────────────────┤
│ CIS Controls v8        │ Controls 1, 3, 5, 6, 10, 11: Enterprise asset management, data   │
│ Critical Security      │ protection, account management, access control, and recovery.    │
├────────────────────────┼──────────────────────────────────────────────────────────────────┤
│ HIPAA Security Rule    │ 45 CFR §164.308 (Administrative), §164.312 (Technical):          │
│ & HHS OCR Alignment    │ Unique user ID, emergency access, automatic logoff, audit        │
│                        │ controls, data integrity, and end-to-end transmission security.   │
└────────────────────────┴──────────────────────────────────────────────────────────────────┘
```

!!! note "HIPAA Security Rule & OCR Readiness Notice"
    **Zero Trust architectural principles directly operationalize the technical and administrative safeguards mandated by the HIPAA Security Rule (45 CFR Part 164, Subpart C).** Implementing phishing-resistant MFA, role-based least privilege, immutable audit logs, and microsegmentation provides robust technical evidence during HHS Office for Civil Rights (OCR) breach inquiries and audits.

    *Regulatory Disclaimer:* Adopting Zero Trust controls significantly strengthens institutional cybersecurity defense-in-depth, but technical controls alone do not constitute legal compliance certification or guarantee exemption from regulatory penalties. Compliance requires comprehensive institutional risk assessments, business associate agreements (BAAs), workforce training, and documented policies.

---

## OZTP Top 10 — Healthcare Sector Mapping

| OZTP Control | Importance in Healthcare | Healthcare Implementation Context |
|---|---|---|
| **[#1 — MFA on Everything](../top10.md#1-require-multi-factor-authentication-on-everything)** | **Critical** | Phishing-resistant FIDO2 hardware tokens or biometric passkeys for all EHR, e-prescribing (EPCS), VPN, and email access. No phone/SMS fallback. |
| **[#2 — Know Every Device](../top10.md#2-know-every-device-on-your-network)** | **Critical** | Continuous passive discovery for medical devices (infusion pumps, vitals monitors, MRI/CT scanners). Never active-scan sensitive IoMT hardware. |
| **[#3 — Protect Admin Accounts](../top10.md#3-protect-admin-accounts-like-the-crown-jewels)** | **Critical** | Tiered administration: Domain Admins, EHR Admins, and Biomedical Admins must never use email or browse the internet from privileged accounts. |
| **[#4 — Encrypt What Matters](../top10.md#4-encrypt-what-matters-everywhere-it-lives)** | **Critical** | Full-disk encryption on all mobile devices and hospital laptops. TLS 1.3 enforced for internal DICOM imaging transfers and HL7/FHIR APIs. |
| **[#5 — Application Control](../top10.md#5-control-what-software-can-run)** | **High** | Allowlist-only execution on fixed-function clinical workstations, reception kiosks, and nursing terminals (WDAC/AppLocker/AppArmor). |
| **[#6 — Least Privilege](../top10.md#6-give-everyone-the-minimum-access-they-need)** | **Critical** | Role-based EHR charting permissions; time-bounded ephemeral access for external clearinghouse vendors and visiting physicians. |
| **[#7 — Log Everything](../top10.md#7-log-everything-you-will-need-it-later)** | **Critical** | Centralized, tamper-proof audit logging of all EHR record queries, medical record exports, Kerberos ticket requests, and administrative elevations. |
| **[#8 — Divide Your Network](../top10.md#8-divide-your-network)** | **Critical** | Strict network microsegmentation separating guest Wi-Fi, administrative IT, EHR application servers, PACS archives, and clinical IoMT VLANs. |
| **[#9 — Identity-Based Access](../top10.md#9-replace-connected-trusted-with-identity-based-access)** | **Critical** | Network location must never imply authorization; eliminate trusted intranet assumptions across clinical subnets. |
| **[#10 / Phase 3 — Immutable Backups](../ez-start.md#phase-3-visibility-recovery)** | **Critical** | Air-gapped or cloud WORM immutable backups of EHR database dumps and PACS archives; quarterly test-restore drills to verified bare-metal hardware. |

---

## 📋 Two-Track Practitioner Checklists

Healthcare facilities operate under widely different resource constraints. Use the checklist tailored to your organization:

### Track A: Small Clinics, Dental Offices, & Ambulatory Practices
*Designed for independent practices with lean IT staff or outsourced Managed Service Providers (MSPs).*

- [ ] **Enforce FIDO2 Security Keys:** Equip every physician, dentist, nurse, and office manager with a hardware security key (e.g., YubiKey) for cloud EHR (Dentrix, AthenaHealth, Kareo) and Microsoft 365 / Google Workspace.
- [ ] **Eliminate Shared Floor Passwords:** Replace shared generic kiosk logins (`nurse1`, `frontdesk`) with individual user accounts or badge-tap authentication.
- [ ] **Segment Guest Wi-Fi & Clinical Workstations:** Place patient guest Wi-Fi on a completely separate VLAN with client isolation enabled on the router/access point.
- [ ] **Verify Immutable Cloud Backup:** Ensure practice management database backups are stored in a cloud repository with Write-Once-Read-Many (WORM) object lock enabled (minimum 30 days retention).
- [ ] **Audit Practice Management MSP Access:** Require your outsourced IT/MSP to connect using individual named accounts with MFA; disable perpetual unattended remote desktop agents.
- [ ] **Maintain Printed Emergency Downtime Binders:** Keep printed intake sheets, paper medical history forms, paper appointment schedules, and phone rosters updated weekly in a locked clinical cabinet.
- [ ] **Verify Secondary Clearinghouse Plan:** Maintain contact information and emergency submission procedures for an alternate claims clearinghouse or paper billing submission workflow.

### Track B: Hospitals, Health Systems, & Regional Care Networks
*Designed for multi-site health systems, hospital datacenters, and enterprise security operations teams.*

- [ ] **Deploy Dedicated Privileged Access Workstations (PAWs):** Require all Domain Admins, Epic/Cerner system engineers, and database administrators to manage systems from hardened, non-internet-connected PAWs.
- [ ] **Microsegment Biomedical & IoMT Networks:** Implement private VLANs and stateful firewall policies isolating infusion pumps, patient monitors, and imaging modalities. Block all direct outbound internet access from medical device subnets.
- [ ] **Deploy Hardened Read-Only Downtime Workstations:** Position dedicated, unprivileged downtime terminals in every nursing unit with 15-minute cached local snapshots of active patient MARs and allergy charts. Terminals must be protected with WDAC application allowlisting.
- [ ] **Establish Out-of-Band Incident Response Infrastructure:** Configure satellite internet, cellular failover routers, and clean external identity tenancies (separate from on-prem AD) for executive and clinical leadership communications.
- [ ] **Enforce Air-Gapped / WORM Vaulting for Critical Repositories:** Store secondary EHR backups and PACS images in physically separated or cryptographically immutable repositories with multi-party authorization required for deletion.
- [ ] **Conduct Bi-Annual Clinical Downtime Rehearsals:** Stage live simulations where network cables are disconnected from a unit; practice manual order entry, paper medication verification, and emergency paper courier routing.
- [ ] **Establish Multi-Clearinghouse Redundancy:** Architect billing and EDI gateways with secondary failover routes to prevent enterprise cash flow starvation during upstream clearinghouse disruptions.

---

## Clinical Continuity: Engineering Downtime Survival

A resilient healthcare organization does not merely aim to prevent intrusions—it designs systems so that **patient care continues uninterrupted even when digital networks are completely severed**.

```
┌───────────────────────────────────────────────────────────────────────────┐
│                 CLINICAL DOWNTIME SURVIVAL ARCHITECTURE                   │
├───────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│   [ Enterprise IT Network ] ──( Anomaly Detected / Network Severed )──    │
│                                                                           │
│   ┌────────────────────────┐      ┌───────────────────────────────────┐  │
│   │ Hardened Downtime PC   │      │ Independent Life-Safety Bus       │  │
│   │ • Local Read-Only eMAR │      │ • Hardwired ICU telemetry alarms  │  │
│   │ • Cached allergy charts│      │ • Dedicated nurse call circuits   │  │
│   │ • WDAC allowlisted OS  │      │ • Analog telemetry (Zero IP dep)  │  │
│   └────────────────────────┘      └───────────────────────────────────┘  │
│                │                                   │                      │
│                ▼                                   ▼                      │
│   ┌────────────────────────┐      ┌───────────────────────────────────┐  │
│   │ Rehearsed Paper Drills │      │ Secondary Clearinghouse Path      │  │
│   │ • Standard paper MAR   │      │ • Alternate EDI routing           │  │
│   │ • Carbon lab slips     │      │ • Pre-authorized contingency forms│  │
│   │ • Floor courier runners│      │ • Out-of-band billing continuity  │  │
│   └────────────────────────┘      └───────────────────────────────────┘  │
│                                                                           │
└───────────────────────────────────────────────────────────────────────────┘
```

1. **Hardened Offline Downtime Workstations:**
   Deploy dedicated, read-only "downtime PCs" in every clinical area. These endpoints synchronize read-only medication administration records (eMAR) and active patient summaries every 15 minutes. In the event of network isolation, clinicians retain immediate local access to allergy profiles and current medications without needing an active datacenter link.
2. **Rehearsed Paper-Charting Drills:**
   Hospital staff who have never rehearsed paper charting experience severe anxiety and clinical delays during digital outages. Conduct twice-annual operational downtime drills where nursing, pharmacy, and laboratory teams transition to physical forms for four hours.
3. **Decoupled Life-Safety Monitoring:**
   ICU monitors, pulse oximetry alarms, nurse call buttons, and infant protection systems must never depend on the enterprise corporate routing fabric. They must run on dedicated, hardwired, or air-gapped circuits that continue to function if the hospital’s virtual server infrastructure is shut down.
4. **Upstream Clearinghouse Redundancy:**
   Financial liquidity is essential to operational continuity. Maintain active secondary relationships with alternate claims clearinghouses and pre-configure paper CMS-1500 / UB-04 contingency workflows to prevent revenue starvation during upstream disruptions.

---

## 📦 Leave-Behind Summary for Clinical & IT Leadership

Keep these three non-negotiable principles posted in every healthcare IT operations center:

!!! success "Three Pillars of Healthcare Cyber Resilience"
    1. **Immutable & Offline Backups + Tested Restore Drills:** Backups that share Active Directory credentials are not backups—they are collateral damage. Maintain isolated, WORM-locked backups and prove recovery capability with quarterly bare-metal restore drills.
    2. **Hardened Downtime Binders & Out-of-Band Call Trees:** When digital systems go dark, paper is your life-support system. Maintain printed downtime order sets, physical MARs, and out-of-band communication paths completely decoupled from corporate email.
    3. **Vendor & Clearinghouse Fallback Pathways:** Never allow an upstream vendor to represent a fatal single point of failure. Enforce least-privilege scoping on all external APIs and maintain documented failover paths for critical clearinghouse data flows.

---

## Public References & Sector Resources

- **U.S. Department of Health and Human Services (HHS) Office for Civil Rights:** [HHS OCR Breach Portal](https://ocrportal.hhs.gov/ocr/breach/breach_report.jsf)
- **CISA, FBI & HHS Joint Cybersecurity Advisory:** [#StopRansomware: Healthcare and Public Health Sector (AA23-353A)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-353a)
- **CISA Cross-Sector Cybersecurity Performance Goals (CPGs):** [Healthcare Sector Specific Goals](https://www.cisa.gov/cpg)
- **NIST Special Publication 800-207:** [Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)
- **HIPAA Journal Intelligence Reports:** [Healthcare Breach Statistics & Dwell Time Analysis (2025–2026)](https://www.hipaajournal.com/healthcare-data-breach-statistics/)
- **Open Zero Trust Project (OZTP):**
  - [EZ Start Implementation Guide](../ez-start.md)
  - [No Root Zero Trust Doctrine](../no-root-zero-trust.md)
  - [Top 10 Zero Trust Controls](../top10.md)
  - [Interactive Healthcare Continuity Step-Through Prototype](/step-throughs/healthcare-continuity/)
  - [Analytical Blog: Clinical Continuity in the Crosshairs](../blog/posts/healthcare-continuity-zero-trust.md)

---

*ZT Advisories are produced by the Open Zero Trust Project. All framework references are to publicly available standards. This advisory is for informational and defensive architecture purposes and does not constitute legal, regulatory compliance, or healthcare consulting advice.*

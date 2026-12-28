---
title: Absolute Zero Academy — Zero Trust Education and Certification
description: The Absolute Zero Academy is OZTP's open-source education and certification program for Zero Trust practitioners.
---

# Absolute Zero Academy

*A program of the Open Zero Trust Project.*

---

Zero Trust is not a product you install. It is a discipline you build — incrementally, continuously, across every layer of your organization. The Absolute Zero Academy exists to teach that discipline: the frameworks, the controls, the architecture decisions, and the judgment that comes from applying them in the real world.

The Academy is built around the same principle as [Absolute Zero](absolute-zero.md) itself. The goal is not to pass a test and stop. The goal is to develop the knowledge and instincts to keep pursuing the ideal — and to help the organizations you work with do the same.

## The 3-Tier Academy Spine &amp; Sidecar Tracks

The Academy establishes a clean, **3-tier engineering spine** decoupled from external compliance audits and linear maturity traps. Sidecar tracks and compliance bridges attach as practical modules rather than blocking prerequisites.

```
+------------------------------------------------------------------------+
|                      ABSOLUTE ZERO ACADEMY SPINE                       |
+------------------------------------------------------------------------+
|  Tier 1 — Foundations (EZ Start Spine)                                 |
|  * Fast, low-friction wins on real endpoints and accounts              |
|  * 3 phases × up to 4 steps (Identity/Device, Access, Visibility)      |
+------------------------------------------------------------------------+
                                   │
                                   ▼
+------------------------------------------------------------------------+
|  Tier 2 — Practitioner (Frameworks & Bridges Spine)                    |
|  * Operationalizing NIST SP 800-207, CISA ZTMM v2, CIS Controls v8    |
|  * Scoping via ETSI TS 104 102 (ZT-Kipling iterative flow mapping)     |
+------------------------------------------------------------------------+
        │                                             │
        ▼ (attached sidecar bridge)                   │
┌───────────────────────────────┐                     │
│ SOC 2 Compliance Bridge       │                     │
│ * AICPA Trust Services overlay│                     │
│ * Audit evidence automation   │                     │
└───────────────────────────────┘                     ▼
+------------------------------------------------------------------------+
|  Tier 3 — Architect (Deep Containment & Delivery Security)             |
|                                                                        |
|  ┌──────────────────────────────────┬────────────────────────────────┐ |
|  │ Sibling Track A:                 │ Sibling Track B:               │ |
|  │ No Root Zero Trust (NRZT)        │ CI/CD & Pipeline Security      │ |
|  │ * Zero Standing Privilege (ZSP)  │ * Workload identity (OIDC)     │ |
|  │ * Ephemeral JIT elevation        │ * Ephemeral build runners      │ |
|  │ * OS code integrity (WDAC/AppArm)│ * SLSA provenance & Cosign     │ |
|  └──────────────────────────────────┴────────────────────────────────┘ |
+------------------------------------------------------------------------+
```

---

### Tier 1 — Foundations (EZ Start)

**For:** Security practitioners, systems administrators, IT professionals, and developers beginning their Zero Trust journey.

**Focus:** Fast, low-friction wins on real endpoints and user accounts, grounded directly in the [EZ Start Framework](ez-start.md) (3 phases &times; up to 4 concrete steps, with a strict ceiling of 12 steps).

**Curriculum Covers:**

- What Zero Trust is — and why perimeter-based security failed
- The core tenets of Zero Trust (NIST SP 800-207) and CISA ZTMM v2 pillar fundamentals
- Phase 1: Identity & Device Gate (phishing-resistant MFA, verified hardware inventory, session hygiene, and TPM full-disk encryption)
- Phase 2: Access & Blast Radius (least privilege, standard user baselines, app-level access vs. network access, admin account separation, and host firewalls)
- Phase 3: Visibility & Recovery (centralized tamper-resistant audit logging, actionable alerting, immutable backups, and scheduled restore drills)
- Recognizing supply chain and living-off-the-land attacks, defeating them with OS-native application control (WDAC, AppArmor)
- How to read and act on a baseline posture assessment and build an actionable remediation roadmap

**Earns:** AZ Foundations Certificate

[View the AZ Foundations Learning Objectives →](objectives.md) — published as a draft; open for practitioner feedback.  
[Download the printable study guide →](az-foundations-study-guide.html){ target=_blank } — includes the exam blueprint (domain weighting) and prints/saves as a PDF.

---

### Tier 2 — Practitioner (Frameworks &amp; Bridges)

**For:** Security engineers, cloud architects, and blue team operators responsible for implementing, configuring, and assessing Zero Trust across multi-system environments.

**Focus:** Operationalizing Zero Trust across the enterprise against federal and international standards (NIST SP 800-207, CISA ZTMM v2, CIS Controls v8, and ISO/IEC 27001).

**Curriculum Covers:**

- Deep cross-pillar engineering across CISA ZTMM v2 (Identity, Devices, Networks, Applications & Workloads, Data)
- NIST SP 800-207 component deployment: Policy Engines (PE), Policy Administrators (PA), and Policy Enforcement Points (PEP)
- Iterative protect-surface and transaction-flow mapping (**ETSI TS 104 102 / Kipling Method**) as a tactical scoping technique to map Data, Assets, Applications, and Services (DAAS) without fragmenting framework alignment
- Micro-segmentation and Zero Trust Network Access (ZTNA) architectures replacing legacy network-level VPNs
- Automated posture verification, continuous device attestation, and data loss prevention (DLP)
- CIS Controls v8 (Implementation Groups 1 & 2) in live operational environments
- Conducting formal Zero Trust maturity evaluations using the OZTP Assessment engine

**Attached Sidecar Module: SOC 2 Compliance Bridge:**
Attached as an operational business overlay—*not* a sequential blocker in the technical spine. Translates technical EZ Start and framework controls into AICPA Trust Services Criteria (CC6/CC7/CC8) for audit readiness, automated evidence gathering, and stakeholder assurance.

**Earns:** AZ Practitioner Certificate

---

### Tier 3 — Architect (NRZT &amp; Pipelines)

**For:** Senior security engineers, enterprise architects, and technical leaders designing containment architectures and leading Zero Trust programs — including future Absolute Zero recognition assessors.

**Focus:** Deep containment, privilege austerity, and delivery security. Rather than a sequential ladder, Tier 3 is organized into **two peer sibling tracks / specializations**:

#### Sibling Track A: No Root Zero Trust (NRZT) &amp; Host Containment
- Eradication of standing root and superuser privileges across production infrastructure
- Zero Standing Privilege (ZSP) and ephemeral Just-In-Time (JIT) access broker architectures
- Hypervisor-Protected Code Integrity (HVCI) and Windows Defender Application Control (WDAC / App Control for Business)
- Linux kernel enforcement via strict AppArmor/SELinux profiles and unprivileged user namespaces
- Real-time kernel privilege drift detection and telemetry using the OZTP Privilege Monitor

#### Sibling Track B: CI/CD Pipeline &amp; Supply Chain Security
- Securing the software delivery pipeline from commit to deployment
- Workload identity federation using OpenID Connect (OIDC) with cloud IAM, eliminating static deployment tokens
- Ephemeral, isolated build runners with zero persistent credentials
- Software Supply Chain Assurance (SLSA Level 3+ provenance, hermetic builds)
- Cryptographic artifact signing and verification using Cosign/Sigstore
- Automated pre-commit and pipeline secret scanning with fail-closed gates

**Earns:** AZ Architect Certificate + eligibility to serve as an Absolute Zero recognition assessor

---

## Hands-On Security Engineering Labs

Theory alone does not build Zero Trust instincts. The Absolute Zero Academy features 10 disposable, browser-launched Linux engineering sandboxes running on Google Cloud Platform Spot VMs, plus Windows Server Core tracks. Each lab tests practical policy enforcement, attack disruption, and automated verification:

- **[Control #1 (Linux): Phishing-Resistant MFA & FIDO2](labs/az-lin-01-mfa.md)** &bull; **[Control #1 (Windows Core): MFA & Remote Access](labs/az-win-01-mfa.md)** — Lock down OpenSSH to hardware-backed `sk-*` keys, harden RDP/NLA, and defeat AiTM reverse proxies.
- **[Control #2: Asset & Cryptographic Inventory](labs/az-lin-02-inventory.md)** — Discover shadow listeners, deprecate 1024-bit RSA keys, and enforce TLS 1.3 with ECDSA.
- **[Control #3: Least Privilege & Admin Hygiene](labs/az-lin-03-leastpriv.md)** — Eradicate dangerous SUID binaries, audit sudoers drop-ins, and enforce No-Root Zero Trust.
- **[Control #4: Data Encryption & Hybrid PQ-TLS](labs/az-lin-04-encrypt.md)** — Format LUKS2 volumes and configure hybrid post-quantum TLS (`X25519MLKEM768`).
- **[Control #5: OS-Native Application Control](labs/az-lin-05-appcontrol.md)** — Enforce AppArmor profiles, lockdown subshells, and defeat supply chain execution.
- **[Control #6: Automated Patching & Kernel Auditing](labs/az-lin-06-patch.md)** — Configure `unattended-upgrades`, unlock held packages, and audit restarts with `needrestart`.
- **[Control #7: Immediate Access Revocation](labs/az-lin-07-access.md)** — Lock accounts with `usermod -L`, revoke keys and sudoers, and enforce shell idle timeouts.
- **[Control #8 (Linux): Network Microsegmentation](labs/az-lin-08-segment.md)** &bull; **[Control #8 (Windows Core): Host Network Microsegmentation](labs/az-win-02-firewall.md)** — Enforce Default-Deny ingress with UFW/nftables/Windows Firewall and isolate sensitive services.
- **[Control #9: Tamper-Resistant Audit Logs](labs/az-lin-09-audit.md)** — Configure `auditd` file watches and privileged `execve` tracking with `-e 2` immutability.
- **[Control #10: Immutable Backups & Recovery Drill](labs/az-lin-10-backup.md)** — Lock backups with `chattr +i`, verify SHA-256 manifests, and execute restore drills.

[Explore the Hands-On Lab Catalog →](labs/index.md){ .md-button .md-button--primary }

---

## How It Connects

The Academy certifies **individuals**, while the [Absolute Zero recognition program](absolute-zero.md#the-absolute-zero-recognition-program) evaluates **organizations**. Decoupling training levels from organizational maturity ensures practitioners can master technical controls without getting trapped in organizational compliance cycles.

| Academy Individual Spine | Attached Sidecars &amp; Sibling Tracks | Aligns with Org Recognition |
|---|---|---|
| **Tier 1 — Foundations (EZ Start)** | Low-friction 3-phase &times; 4-step endpoint hygiene | Absolute Zero Foundations (CIS IG1 / Baseline) |
| **Tier 2 — Practitioner** | **SOC 2 Compliance Bridge** (Sidecar Module)<br>Iterative Protect-Surface Scoping (ETSI TS 104 102) | Absolute Zero Advanced (CISA ZTMM Initial/Advanced, CIS IG2) |
| **Tier 3 — Architect** | **Sibling Track A:** No Root Zero Trust (NRZT)<br>**Sibling Track B:** CI/CD & Pipeline Security | Absolute Zero Designation (CISA Optimal, CIS IG3, Assessor Eligibility) |

---

## Open Access and Sustainability 

The Absolute Zero Academy is built on the principle that essential cybersecurity knowledge should be accessible. To ensure the long-term sustainability, continuous updates, and validation integrity of the Academy, we distinguish between open-access learning and formal credentials:

* **Open Curriculum:** Educational frameworks, study documentation, and foundational objectives are openly licensed and accessible to individuals and organizations for self-study. See the [AZ Foundations Learning Objectives](objectives.md) — published as a draft, open for feedback — or [download the printable study guide](az-foundations-study-guide.html){ target=_blank }.
* **Services & Validation:** Official certification exam proctoring, formal credential issuance, and future instructor-led academy classes may include fees to cover platform scaling, administrative overhead, and rigorous identity verification.

---

## Coming Soon

The Absolute Zero Academy curriculum is currently in development. The Foundations tier launches first.

If you want to be notified when the Academy opens, or if you want to contribute to curriculum development, we want to hear from you.

[Contact OZTP →](community.md){ .md-button .md-button--primary }
[Explore Absolute Zero →](absolute-zero.md){ .md-button }
[Take the ZT Maturity Assessment →](products/zt-assessment.md){ .md-button }

---

*The Absolute Zero Academy is a program of the Open Zero Trust Project. "Absolute Zero" as applied to Zero Trust security maturity was introduced by OZTP in 2026.*

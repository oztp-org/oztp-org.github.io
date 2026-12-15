---
title: Absolute Zero Academy — Zero Trust Education and Certification
description: The Absolute Zero Academy is OZTP's open-source education and certification program for Zero Trust practitioners.
---

# Absolute Zero Academy

*A program of the Open Zero Trust Project.*

---

Zero Trust is not a product you install. It is a discipline you build — incrementally, continuously, across every layer of your organization. The Absolute Zero Academy exists to teach that discipline: the frameworks, the controls, the architecture decisions, and the judgment that comes from applying them in the real world.

The Academy is built around the same principle as [Absolute Zero](absolute-zero.md) itself. The goal is not to pass a test and stop. The goal is to develop the knowledge and instincts to keep pursuing the ideal — and to help the organizations you work with do the same.

## Three Tiers

The Academy offers three individual certification tiers, each building on the last.

### AZ Foundations

**For:** Security practitioners, IT professionals, and anyone beginning their Zero Trust journey.

**Covers:**

- What Zero Trust is — and why perimeter-based security failed
- The three core tenets of Zero Trust (NIST SP 800-207)
- The five pillars of the CISA Zero Trust Maturity Model
- Introduction to all four major ZT frameworks: NIST, CISA ZTMM, CIS Controls, and ISO 27001
- The OZTP Top 10 Zero Trust Controls
- Recognizing supply chain attacks and defeating them with Default Deny / application control
- OS-native application control — WDAC, AppArmor/SELinux, Gatekeeper — as free, underused Devices pillar controls
- How to read and act on a ZT maturity assessment
- Building a practical remediation roadmap

**Earns:** AZ Foundations Certificate

[View the AZ Foundations Learning Objectives →](objectives.md) — published as a draft; we're actively looking for practitioner feedback before finalizing.
[Download the printable study guide →](az-foundations-study-guide.html){ target=_blank } — includes the exam blueprint (domain weighting) and prints or saves as a PDF.

---

### AZ Practitioner

**For:** Security engineers, architects, and blue team practitioners implementing Zero Trust controls.

**Covers:**

- Deep operational knowledge across all five CISA pillars
- Identity: MFA, privileged access management, just-in-time access, identity lifecycle automation
- Devices: MDM, endpoint detection and response, hardware attestation, device posture enforcement
- Networks: micro-segmentation, Zero Trust Network Access (ZTNA), encrypted traffic inspection
- Applications: least-privilege access, continuous authorization, CI/CD security integration
- Data: classification frameworks, DLP, encryption at rest, in transit, and in use
- CIS Controls IG1 and IG2 in practice
- Running a Zero Trust maturity assessment for an organization
- Incident response within a Zero Trust architecture

**Earns:** AZ Practitioner Certificate

---

### AZ Architect
**For:** Senior security practitioners, security architects, and those building or leading ZT programs — including future Absolute Zero recognition assessors.

**Covers:**
- CISA ZTMM Optimal across all five pillars in practice
- CIS Controls IG3 implementation
- ISO 27001 ISMS design and continuous operation
- Cross-framework gap analysis and multi-year roadmap design
- **Threat Intelligence Integration & Automated Guardrails**
- **Governance, Risk, and Compliance (GRC) Alignment**
- Zero Trust architecture for complex, multi-environment organizations
- Third-party risk and supply chain Zero Trust

**Earns:** AZ Architect Certificate + eligibility to serve as an Absolute Zero recognition assessor

---

## Hands-On Security Engineering Labs

Theory alone does not build Zero Trust instincts. The Absolute Zero Academy features 10 disposable, browser-launched Linux engineering sandboxes running on Google Cloud Platform Spot VMs. Each lab aligns with the [OZTP Top 10 Zero Trust Controls](top10.md) and tests practical policy enforcement, attack disruption, and automated verification:

- **[Control #1 (Linux): Phishing-Resistant MFA & FIDO2](labs/az-lin-01-mfa.md)** &bull; **[Control #1 (Windows Core): MFA & Remote Access](labs/az-win-01-mfa.md)** — Lock down OpenSSH to hardware-backed `sk-*` keys, harden RDP/NLA, and defeat AiTM reverse proxies.
- **[Control #2: Asset & Cryptographic Inventory](labs/az-lin-02-inventory.md)** — Discover shadow listeners, deprecate 1024-bit RSA keys, and enforce TLS 1.3 with ECDSA.
- **[Control #3: Least Privilege & Admin Hygiene](labs/az-lin-03-leastpriv.md)** — Eradicate dangerous SUID binaries, audit sudoers drop-ins, and enforce No-Root Zero Trust.
- **[Control #4: Data Encryption & Hybrid PQ-TLS](labs/az-lin-04-encrypt.md)** — Format LUKS2 volumes and configure hybrid post-quantum TLS (`X25519MLKEM768`).
- **[Control #5: OS-Native Application Control](labs/az-lin-05-appcontrol.md)** — Enforce AppArmor profiles, lockdown subshells, and defeat supply chain execution.
- **[Control #6: Automated Patching & Kernel Auditing](labs/az-lin-06-patch.md)** — Configure `unattended-upgrades`, unlock held packages, and audit restarts with `needrestart`.
- **[Control #7: Immediate Access Revocation](labs/az-lin-07-access.md)** — Lock accounts with `usermod -L`, revoke keys and sudoers, and enforce shell idle timeouts.
- **[Control #8: Network Microsegmentation](labs/az-lin-08-segment.md)** — Enforce Default-Deny ingress with UFW/nftables and isolate sensitive services.
- **[Control #9: Tamper-Resistant Audit Logs](labs/az-lin-09-audit.md)** — Configure `auditd` file watches and privileged `execve` tracking with `-e 2` immutability.
- **[Control #10: Immutable Backups & Recovery Drill](labs/az-lin-10-backup.md)** — Lock backups with `chattr +i`, verify SHA-256 manifests, and execute restore drills.

[Explore the Hands-On Lab Catalog →](labs/index.md){ .md-button .md-button--primary }

---

## How It Connects

The Academy and the [Absolute Zero recognition program](absolute-zero.md#the-absolute-zero-recognition-program) are two sides of the same ecosystem. The Academy certifies the individuals; the recognition program certifies the organizations. Architect-level graduates are trained to conduct the evidence reviews that org recognition requires.

| Academy Tier | Supports Org Recognition Tier |
|---|---|
| AZ Foundations | Absolute Zero Foundations |
| AZ Practitioner | Absolute Zero Advanced |
| AZ Architect | Absolute Zero Designation + assessor eligibility |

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

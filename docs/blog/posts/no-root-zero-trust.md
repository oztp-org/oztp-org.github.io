---
date: 2026-05-20
slug: no-root-zero-trust
authors:
  - oztp
categories:
  - Zero Trust Concepts
  - Architecture
---

# No Root Zero Trust (NRZT): Redefining Maturity Alongside Absolute Zero

For fifty years, computer security was built on a single, dangerous premise: someone has to be in charge, and that someone is **root**.

Whether it is `uid 0` on Unix, `NT AUTHORITY\SYSTEM` and Domain Admins in Windows Active Directory, or Global Administrators in cloud identity providers, traditional architecture always reserves an omnipotent superuser. At the perimeter, we audit every packet. At the login screen, we demand multi-factor authentication. But once inside the operating system or directory partition, root reigns supreme — an unchecked sovereign capable of disabling telemetry, reconfiguring access rules, and dumping keys in memory.

If Zero Trust means *"never trust, always verify,"* standing root access is the ultimate contradiction. It is the greatest Single Point of Failure (SPOF) remaining in modern computing.

To close this gap, the Open Zero Trust Project is introducing **No Root Zero Trust (NRZT)** — an architectural doctrine designed to operate alongside **Absolute Zero**.

<!-- more -->

---

## Absolute Zero and NRZT: The Ideal and the Invariant

Earlier this year, OZTP defined [Absolute Zero](/absolute-zero/) as the theoretical ideal of full Zero Trust maturity — the state where an organization operates at the highest defined maturity level across recognized standards (NIST SP 800-207, CISA ZTMM v2, CIS Controls v8, ISO/IEC 27001) with continuous validation. Like absolute zero in thermodynamics (0 Kelvin), it represents an asymptote: an ideal you actively pursue, knowing that the disciplined pursuit itself is what protects you.

```
+-------------------------------------------------------------------------+
|                              ABSOLUTE ZERO                              |
|           The Continuous Asymptote of Zero Trust Maturity               |
|   (NIST SP 800-207 Optimal | CISA ZTMM v2 Optimal Across All 5 Pillars) |
+------------------------------------+------------------------------------+
                                     ^
                                     |
+------------------------------------+------------------------------------+
|                      NO ROOT ZERO TRUST (NRZT)                          |
|                     The Architectural Invariant                         |
|   "No Standing Root. No Unverified Superuser. No Policy Bypass."        |
+------------------------------------+------------------------------------+
                                     ^
                                     |
+------------------------------------+------------------------------------+
|                     OZTP TOP 10 ZERO TRUST CONTROLS                     |
|                   The Practical, Achievable On-Ramp                     |
|       Phase 1: Hygiene  |  Phase 2: Hardening  |  Phase 3: ZTA          |
+-------------------------------------------------------------------------+
```

Yet many teams encounter a frustrating paradox when pursuing Absolute Zero. They segment networks, mandate passkeys, and deploy advanced analytics, only to watch an adversary escalate privileges on a single endpoint, obtain local `SYSTEM` or Domain Admin credentials, and silently blind all downstream controls.

**Absolute Zero is the destination; No Root Zero Trust (NRZT) is the invariant.**

NRZT asserts that an architecture cannot credibly pursue Zero Trust if it tolerates implicit trust in root. The doctrine rests on three core tenets:

1. **No Standing Administrative Privilege:** Administrative powers must be ephemeral, scoped, and granted Just-In-Time (JIT) based on dynamic context. Nobody operates as root on a standing basis.
2. **No Unconstrained Execution:** Even processes running with elevated system rights are strictly bound by mandatory code integrity, immutable sandboxes, and unprivileged namespaces.
3. **No Root Bypass of Enforcement Gates:** Policy Enforcement Points (PEPs) must sit outside the reach of local root execution. A compromised superuser on a node cannot unilaterally forge identity claims or grant itself network egress.

---

## The On-Ramp: Grounding NRZT in the OZTP Top 10

Zero Trust fails when it feels unreachable. Large government frameworks can overwhelm resource-constrained engineering and IT teams. That is why NRZT does not demand a greenfield rebuild; it begins directly on the foundation of the [EZ Start Zero Trust Framework](/ez-start/) and the [OZTP Top 10 Zero Trust Controls](/top10/).

Here is how NRZT is operationalized through the three practical phases:

```
+------------------------------------------------------------------------+
|                      NRZT MATURITY ON-RAMP                             |
+------------------------------------------------------------------------+
| Phase 1: Foundational Hygiene                                          |
|   * Control #1: Phishing-resistant MFA on all privilege transitions    |
|   * Control #2: Continuous device inventory and cryptographic health   |
|   * Control #3: Strict admin account separation & tiering              |
|   * Control #4: Hardware-backed disk encryption & hybrid PQ-TLS 1.3    |
+------------------------------------------------------------------------+
| Phase 2: System Hardening                                              |
|   * Control #5: App Control for Business / WDAC (root cannot run unsigned)|
|   * Control #6: Least Privilege & Zero Standing Privilege (ZSP)        |
|   * Control #7: Centralized, tamper-resistant append-only logging      |
+------------------------------------------------------------------------+
| Phase 3: Zero Trust Architecture                                       |
|   * Control #8: Workload micro-segmentation (contain host compromise)  |
|   * Control #9: Identity-based per-session micro-perimeters (ZTNA)     |
|   * Control #10: Non-human identity security & rootless automation     |
+------------------------------------------------------------------------+
```

### Phase 1: Foundational Hygiene

- **Control #1 — Multi-Factor Authentication on Everything:** In NRZT, MFA is not merely a front-door control for email or VPN access. Any elevation of privilege — whether requesting a temporary administrative ticket or accessing a production cluster — requires cryptographic, phishing-resistant re-authentication (FIDO2/passkeys).
- **Control #2 — Know Every Device on Your Network:** An unmanaged or unverified device cannot request administrative roles under any circumstances. Access is bound to verified, enrolled endpoints.
- **Control #3 — Protect Admin Accounts Like the Crown Jewels:** This is the ground floor of NRZT. Daily work (browsing, email, document editing) is separated completely from administrative tasks. Standing Domain Admin, root SSH keys, and cloud Global Admin roles are eliminated in favor of break-glass emergency procedures and time-bound authorization.
- **Control #4 — Encrypt What Matters, Everywhere It Lives:** Data encryption keys must be managed outside the host operating system using hardware-backed modules (TPM, KMS, enclave sealing). For network endpoints, enforce hybrid post-quantum TLS 1.3 (`X25519MLKEM768`) across internal and external APIs to neutralize Harvest-Now-Decrypt-Later (HNDL) quantum attacks.

### Phase 2: System Hardening

- **Control #5 — Control What Software Can Run:** Application control — such as [Windows Defender Application Control (WDAC) / App Control for Business](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/) — enforces code integrity at the kernel and hypervisor levels. Even if an attacker executes code inside an administrative context, they cannot load unauthorized kernel drivers or run unsigned attack tooling.
- **Control #6 — Give Everyone the Minimum Access They Need:** NRZT transitions operations from Role-Based Access Control (RBAC) with persistent permissions to Attribute-Based Access Control (ABAC) with **Zero Standing Privilege (ZSP)**. Permissions expire automatically after maintenance tasks conclude.
- **Control #7 — Log Everything (Tamper-Resistant):** Traditional root accounts can delete `/var/log` or wipe Windows event logs to erase evidence of lateral movement. NRZT mandates asynchronous, append-only forwarding to centralized SIEM/data lakes where local superusers have no deletion or modification rights.

### Phase 3: Zero Trust Architecture

- **Control #8 — Divide Your Network:** Host compromise must never mean subnet compromise. Micro-segmentation ensures that a workload compromised at the root level remains trapped in an isolated isolation segment without lateral paths.
- **Control #9 — Replace "Connected = Trusted" with Identity-Based Access:** By replacing legacy network VPNs with identity-aware per-session reverse proxies (ZTNA), internal network reachability is decoupled from physical or IP-level connection.
- **Control #10 — Machines Have Identities Too. Secure Them:** Service accounts, CI/CD runners, and background daemons account for the majority of standing root privileges in modern clouds. NRZT eliminates static API tokens and long-lived private keys in favor of short-lived OpenID Connect (OIDC) federation, workload identity pools, and rootless runners.

---

## Scaling to NIST SP 800-207: Root Cannot Bypass the PEP

When scaling from tactical controls to formal federal architecture, [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final){ target=_blank } provides the logical blueprint:

```
             +-----------------------------------------+
             |              CONTROL PLANE              |
             |                                         |
             |   +---------------------------------+   |
             |   |      Policy Engine (PE)         |   |
             |   +----------------+----------------+   |
             |                    |                    |
             |   +----------------+----------------+   |
             |   |   Policy Administrator (PA)     |   |
             |   +----------------+----------------+   |
             +--------------------|--------------------+
                                  | Dynamic Session Grant
                                  v
+------------------------+        +--------------------+        +---------------------+
|      SUBJECT / USER    | =====> | POLICY ENFORCEMENT | =====> |  ENTERPRISE RESOURCE|
|  (No Standing Root)    |        |    POINT (PEP)     |        |   (Target System)   |
+------------------------+        +--------------------+        +---------------------+
                                       DATA PLANE
```

In standard implementations of NIST 800-207, the Policy Engine evaluates trust algorithms to instruct the Policy Enforcement Point (PEP) whether to connect a subject to a resource. However, traditional deployments frequently assume that administrators manage resources directly through "out-of-band" backdoors or standing root credentials that bypass the PEP entirely.

**No Root Zero Trust eliminates out-of-band administrative trust:**

1. **Root is Subject to the Policy Decision Point (Tenet 6):** An administrative request to alter a production configuration or view sensitive telemetry must pass through the exact same Policy Decision Point (PDP) as an unprivileged user request.
2. **Per-Session Dynamic Authorization (Tenets 3 & 4):** Access is never granted indefinitely. Administrative sessions are negotiated per-task, with dynamic risk scoring evaluating device telemetry, geolocation, behavioral anomalies, and peer review requirements.
3. **Hardware Root of Trust Replaces Administrative Root (Tenet 5):** Trust is anchored in cryptographically verifiable hardware artifacts (TPM 2.0 attestation, secure enclave measurements, FIDO2 tokens) rather than administrative claims.

---

## Reaching for Optimal: CISA ZTMM v2 Across the Five Pillars

The Cybersecurity and Infrastructure Security Agency's [Zero Trust Maturity Model (ZTMM) v2](https://www.cisa.gov/zero-trust-maturity-model){ target=_blank } categorizes maturity across four stages: *Traditional*, *Initial*, *Advanced*, and *Optimal*.

No Root Zero Trust provides the explicit technical requirements to push an enterprise from *Advanced* to *Optimal* across all five CISA pillars:

| CISA ZTMM v2 Pillar | Traditional / Advanced Trap | The NRZT "Optimal" Benchmark |
| :--- | :--- | :--- |
| **1. Identity** | Standing Domain/Global Admin accounts protected by static MFA. | **Zero Standing Privilege (ZSP)**. Ephemeral JIT authorization; continuous session risk evaluation; phishing-resistant FIDO2 passkeys for all administrative actions. |
| **2. Devices** | MDM enrolled; antivirus installed, but local administrators can disable security agents. | **Hardware-Attested Posture**. Kernel-level tamper protection and hypervisor-enforced code integrity; local superusers cannot disable endpoint sensors or forge health reports. |
| **3. Networks** | VPN replaced with basic ZTNA, but flat lateral connectivity remains between internal microservices. | **Workload Micro-segmentation**. Explicit default-deny mTLS communication policies; node root compromise cannot sniff or traverse east-west traffic. |
| **4. Applications & Workloads** | Containers deployed, but run as root with standing cloud IAM instance profiles. | **Rootless & Immutable Workloads**. Containers execute as non-root (`USER nonroot`); unprivileged namespaces; read-only root filesystems; cryptographic build signing (SLSA/cosign). |
| **5. Data** | Data encrypted at rest using platform-managed keys; database admins have plaintext access. | **Cryptographic Data Isolation**. Client-side/envelope encryption; column-level access controls; database administrators and infrastructure superusers cannot read unmasked payloads without dedicated cryptographic key release; transport protected with hybrid post-quantum TLS (`X25519MLKEM768`). |

---

## Practical Implementation: Where to Begin Today

Dismantling standing root privileges across an entire enterprise sounds daunting, but it does not happen overnight. Teams should implement NRZT using an incremental, high-impact progression:

1. **Audit and Eliminate Standing Superusers:**
   Take an uncompromising inventory of your environment. How many people hold active Domain Admin or Global Admin rights? Introduce break-glass procedures with multi-party approval and convert day-to-day administrative tasks into scoped, temporary elevations.

2. **Transition Container and Cloud Workloads to Non-Root:**
   Audit your container manifests and Kubernetes deployments. Enforce `runAsNonRoot: true` in your pod security standards. In CI/CD pipelines, eliminate root runners and replace long-lived cloud keys with workload identity federation (OIDC).

3. **Deploy Kernel-Level Code Integrity:**
   Implement App Control for Business (WDAC) on Windows or SELinux/AppArmor enforcement on Linux servers. Set policies so that unauthorized scripts and binaries cannot execute, even if invoked by a compromised administrative process.

4. **Verify Posture with Open Tooling:**
   Use the [OZTP Control Platform](/products/control-platform/) and [Device Agent](/products/device-agent/) to continuously monitor endpoint health, policy enforcement status, and code integrity configurations across your fleet.

---

## Conclusion: The Asymptote Requires a Strong Foundation

Absolute Zero reminds us that cybersecurity is never "finished." Threat actors will adapt, new vulnerability classes like [DNR](/blog/2026/05/17/dnr-deprecated-never-removed/) will emerge, and complex systems will inevitably experience unexpected faults.

We cannot eliminate every vulnerability in human code. But we can eliminate the structural flaw that makes a single compromised account an extinction-level event for an organization's network.

By refusing to exempt root from the discipline of Zero Trust, **No Root Zero Trust (NRZT)** provides the durable foundation needed to keep progressing toward Absolute Zero — step by step, control by control.

---

*Explore our open source tooling and community resources:*

- [Get Started: EZ Start Zero Trust Framework →](/ez-start/){ .md-button .md-button--primary }
- [Architectural Doctrine: No Root Zero Trust (NRZT) →](/no-root-zero-trust/){ .md-button }
- [OZTP Top 10 Zero Trust Controls →](/top10/){ .md-button }
- [Understanding Absolute Zero →](/absolute-zero/){ .md-button }
- [Zero Trust Frameworks Alignment →](/frameworks/){ .md-button }
- [Evaluate Your Posture: ZT Maturity Assessment →](/products/zt-assessment/){ .md-button }

---

## Collaborative Note (HI + AI)

<div class="hai-attribution">
  <span class="hai-badge" title="This content is created through collaboration between human expertise and AI research tools."><img src="/assets/badges/hi-plus-ai.svg" alt="Made with Human + AI" class="hai-icon"> Made with Human + AI</span>
</div>

This article was developed through a deliberate collaboration between human cybersecurity practitioners and defensive AI research systems (**HI + AI**). Human intelligence drives the threat modeling, architectural doctrine, and editorial judgment; AI systems assist in synthesizing standards across NIST SP 800-207 and CISA ZTMM v2 and cross-referencing control catalogs.

In an era where automated adversaries exploit architectural single points of failure at machine speed, defensive transparency and disciplined human-in-the-loop engineering remain central to building resilient systems.

---

### Sources & Primary References

- [NIST SP 800-207 — Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final){ target=_blank }
- [CISA Zero Trust Maturity Model Version 2.0](https://www.cisa.gov/zero-trust-maturity-model){ target=_blank }
- [CIS Controls v8 — Center for Internet Security](https://www.cisecurity.org/controls/v8){ target=_blank }
- [NSA Guidance: Embracing a Zero Trust Security Model](https://media.defense.gov/2021/Feb/25/2002588479/-1/-1/0/CSI_EMBRACING_ZTA.PDF){ target=_blank }
- [Microsoft Learn: App Control for Business / WDAC](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/){ target=_blank }

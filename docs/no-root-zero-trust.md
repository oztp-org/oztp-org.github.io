---
title: No Root Zero Trust (NRZT) — Architectural Doctrine
description: No Root Zero Trust asserts that an enterprise architecture cannot credibly claim Zero Trust while tolerating standing root, unchecked superuser rights, or single points of administrative failure.
---

# No Root Zero Trust (NRZT)

*Coined by the Open Zero Trust Project, 2026.*

---

For fifty years, computer security was engineered around an implicit concession: someone has to be in charge, and that someone is **root**.

Whether it is `uid 0` on Linux, `NT AUTHORITY\SYSTEM` and Domain Admins in Active Directory, or Global Administrators in cloud identity providers, traditional infrastructure reserves an omnipotent superuser. At the perimeter, firewalls inspect every packet. At the login portal, identity providers demand multi-factor authentication. But once inside the operating system or directory boundary, root reigns unchecked — an omnipotent entity capable of disabling audit sensors, modifying firewall rules, and extracting cryptographic keys directly from memory.

If Zero Trust means *"never trust, always verify,"* standing root access is the ultimate contradiction. It remains the single greatest Single Point of Failure (SPOF) in modern enterprise computing.

**Absolute Zero is the destination; No Root Zero Trust (NRZT) is the invariant.**

---

## The Three Core Tenets of NRZT

No Root Zero Trust does not mean eliminating administrative capabilities; it means eliminating **standing administrative privilege** and ensuring execution boundaries cannot be bypassed by local superusers.

```
+-------------------------------------------------------------------------+
|                    NO ROOT ZERO TRUST (NRZT) TENETS                     |
+-------------------------------------------------------------------------+
| 1. No Standing Administrative Privilege                                 |
|    Zero Standing Privilege (ZSP); ephemeral, Just-In-Time (JIT) scoped |
|    credentials; multi-party authorization gates.                        |
+-------------------------------------------------------------------------+
| 2. No Unconstrained Execution                                           |
|    Kernel-enforced code integrity (WDAC/AppArmor); rootless containers; |
|    immutable filesystems; unprivileged namespaces.                      |
+-------------------------------------------------------------------------+
| 3. No Root Bypass of Policy Enforcement Gates                           |
|    Hardware roots of trust (TPM 2.0 attestation, FIDO2 passkeys);       |
|    remote append-only telemetry; Policy Enforcement Points (PEPs) sit   |
|    outside host OS boundaries.                                          |
+-------------------------------------------------------------------------+
```

### 1. No Standing Administrative Privilege
Nobody operates as root on a continuous or permanent basis. Administrative tasks require explicit, time-bounded Just-In-Time (JIT) access requests tied to a change ticket and approved via peer review. When the task concludes, elevated credentials expire automatically.

### 2. No Unconstrained Execution
Even processes operating within elevated contexts are constrained by mandatory code integrity and sandboxing. Hypervisor-protected code integrity (HVCI) and Windows Defender Application Control (WDAC / App Control for Business) on Windows, or strict AppArmor/SELinux profiles on Linux, guarantee that unauthorized binaries and unsigned attack tooling cannot execute—even if invoked by an administrative account. Workloads and containers run strictly rootless (`USER nonroot`).

### 3. No Root Bypass of Policy Enforcement Gates
In traditional networks, a local root exploit allows adversaries to bypass downstream enforcement by deleting `/var/log` or turning off endpoint firewalls. NRZT mandates that Policy Enforcement Points (PEPs) sit outside the reach of the local host:
* Hardware-backed security keys (FIDO2) and TPM 2.0 attestation anchor identity.
* Audit logs forward asynchronously over TLS to an immutable, append-only centralized destination where local superusers hold zero deletion or modification rights.
* Network traffic is filtered at external micro-segmentation gates and identity-aware proxies (ZTNA) rather than relying solely on local agent goodwill.

---

## The Operational On-Ramp: Grounded in EZ Start & Top 10

Zero Trust fails when it feels like an all-or-nothing academic exercise. NRZT does not require replacing existing infrastructure on day one; it is operationalized through the **[EZ Start Framework](/ez-start/)** across the **[OZTP Top 10 Zero Trust Controls](/top10/)**:

```
+------------------------------------------------------------------------+
|                      NRZT MATURITY ON-RAMP                             |
+------------------------------------------------------------------------+
| Phase 1: Foundational Hygiene                                          |
|   * Control #1: Phishing-resistant MFA on all privilege transitions    |
|   * Control #2: Continuous device inventory and cryptographic health   |
|   * Control #3: Strict admin account separation & tiering              |
|   * Control #4: Hardware-backed encryption at rest & in transit        |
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

1. **Foundational Hygiene (Days 1–14):** Strip day-to-day accounts of admin privileges. Eliminate shared root credentials. Mandate hardware passkeys (FIDO2) for all elevation requests and enforce TPM-bound full-disk encryption (BitLocker / LUKS).
2. **System Hardening (Weeks 3–8):** Deploy WDAC / AppArmor in audit mode, then enforce code signing. Convert container workloads to rootless runners (`runAsNonRoot: true`). Stream audit logs to a remote, write-only SIEM.
3. **Zero Trust Architecture (Months 3–6):** Decouple access from flat subnets using identity-aware proxies (ZTNA). Replace long-lived API keys with OpenID Connect (OIDC) workload identity federation.

---

## Alignment with Federal Frameworks

No Root Zero Trust provides the explicit technical criteria to advance an organization from *Advanced* to *Optimal* across the [CISA Zero Trust Maturity Model (ZTMM) v2](https://www.cisa.gov/zero-trust-maturity-model){ target=_blank } pillars:

| CISA ZTMM v2 Pillar | Traditional / Advanced Trap | The NRZT Optimal Benchmark |
| :--- | :--- | :--- |
| **1. Identity** | Standing Domain/Global Admin accounts protected by static MFA. | **Zero Standing Privilege (ZSP):** Ephemeral JIT authorization; continuous session risk evaluation; phishing-resistant FIDO2 passkeys for all administrative actions. |
| **2. Devices** | MDM enrolled; antivirus installed, but local administrators can disable security agents. | **Hardware-Attested Posture:** Kernel-level tamper protection and hypervisor-enforced code integrity; local superusers cannot disable endpoint sensors or forge health reports. |
| **3. Networks** | VPN replaced with basic ZTNA, but flat lateral connectivity remains between internal microservices. | **Workload Micro-segmentation:** Explicit default-deny mTLS communication policies; node root compromise cannot sniff or traverse east-west traffic. |
| **4. Applications & Workloads** | Containers deployed, but run as root with standing cloud IAM instance profiles. | **Rootless & Immutable Workloads:** Containers execute as non-root (`USER nonroot`); unprivileged namespaces; read-only root filesystems; cryptographic build signing (SLSA/cosign). |
| **5. Data** | Data encrypted at rest using platform-managed keys; database admins have plaintext access. | **Cryptographic Data Isolation:** Client-side/envelope encryption; column-level access controls; database administrators and infrastructure superusers cannot read unmasked payloads without dedicated cryptographic key release. |

---

## Scaling to NIST SP 800-207

Under [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final){ target=_blank }, Policy Decision Points (PDP) make access grants enforced by Policy Enforcement Points (PEP). Traditional deployments frequently assume that administrators manage resources directly through "out-of-band" backdoors or standing root credentials that bypass the PEP entirely.

NRZT eliminates out-of-band administrative trust:
* **Root is Subject to the Policy Decision Point:** Administrative requests must pass through the exact same PDP evaluation as unprivileged requests.
* **Per-Session Dynamic Authorization:** Access is never permanent; every administrative session requires dynamic re-validation.
* **Hardware Root of Trust Replaces Administrative Root:** Cryptographic artifacts (TPM 2.0 measurements, secure enclaves, FIDO2 tokens) establish trust rather than static administrative roles.

---

## Collaborative Note (HI + AI)

<div class="hai-attribution">
  <span class="hai-badge" title="This content is created through collaboration between human expertise and AI research tools."><img src="/assets/badges/hi-plus-ai.svg" alt="Made with Human + AI" class="hai-icon"> Made with Human + AI</span>
</div>

**No Root Zero Trust (NRZT)** was formulated through active collaboration between defensive cybersecurity practitioners and defensive AI research systems (**HI + AI**). Human practitioners provide the real-world operational context, architectural doctrine, and incident threat modeling; AI systems assist in synthesizing standards across NIST SP 800-207, CISA ZTMM v2, and CIS Controls v8.

---

<div class="oztp-next-step">
  <div class="oztp-next-step__eyebrow">GO DEEPER &bull; DEEP TECHNICAL STUDY</div>
  <h3 class="oztp-next-step__title">Enforce No Root with OS-Native Application Control</h3>
  <p class="oztp-next-step__desc">
    Moving beyond doctrine requires kernel-level enforcement. Learn how the OZTP Device Agent leverages Windows Defender Application Control (WDAC / App Control for Business) and Linux AppArmor to ensure unvetted or unsigned binaries cannot execute—even when invoked by an administrative account.
  </p>
  <div class="oztp-next-step__actions">
    <a href="/products/device-agent/" class="oztp-btn oztp-btn--primary">
      Explore Device Agent &amp; OS Controls &rarr;
    </a>
    <a href="/products/control-platform/" class="oztp-btn oztp-btn--secondary">
      Control Platform Architecture &rarr;
    </a>
  </div>
</div>

---

*Explore practical implementation tools and reference frameworks:*

- [EZ Start Zero Trust Framework →](/ez-start/){ .md-button .md-button--primary }
- [OZTP Top 10 Zero Trust Controls →](/top10/){ .md-button }
- [Read the Foundation Blog Post →](/blog/2026/05/20/no-root-zero-trust/){ .md-button }
- [Understanding Absolute Zero →](/absolute-zero/){ .md-button }
- [OZTP Control Platform →](/products/control-platform/){ .md-button }

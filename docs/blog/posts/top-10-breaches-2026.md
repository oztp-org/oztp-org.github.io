---
date: 2026-12-29
slug: top-10-breaches-2026
authors:
  - oztp
categories:
  - Incidents
  - Zero Trust Concepts
---

# Top 10 Major U.S. Cyber Breaches of 2026: An EZ Start Breakdown

The major U.S. cybersecurity incidents of 2026—ranked by scale of exposed records, national security impact, and downstream supply-chain reach—highlight a stark operational reality: traditional perimeter defense has collapsed. Attackers are abusing trusted machine identities, leveraging AI-accelerated tooling, and moving laterally through flat networks once a single foothold is achieved.

Yet across the board, the controls that disrupt these attack vectors are neither obscure nor out of reach. Grounded in the **[EZ Start Framework](../../ez-start.md)** (the universal 3-phase, 12-control engineering on-ramp underpinning the Open Zero Trust Project), this post breaks down the Top 10 breaches of 2026, what happened in each case, and how foundational Zero Trust controls could have prevented or stopped the attack.

<!-- more -->

---

## 1. Social Security Administration (SSA) Data Exposure

* **Sector & Scale:** Federal Government · ~330M–500M NUMIDENT identity records
* **What Happened:** Disclosed through federal court filings and subsequent reports, personnel extracted live copies of the master NUMIDENT database and uploaded them to an unauthorized third-party Cloudflare server outside standard agency network and boundary protections.
* **Disruptive EZ Start Controls:**
  * **[Step 2.1 — Least Privilege & Unprivileged Baselines](../../ez-start.md#phase-2-access-blast-radius):** Enforces strict rate limits and unprivileged data access controls on database query accounts, preventing bulk exports of master PII tables.
  * **[Step 2.3 — Zero Standing Root & Administrative Separation](../../ez-start.md#phase-2-access-blast-radius):** Mandates dual-custody approval (multi-party authorization) and just-in-time (JIT) access for any full-volume data staging or cross-boundary export operations.
  * **[Step 3.2 — Actionable Security Alerting & Anomaly Detection](../../ez-start.md#phase-3-visibility-recovery):** Triggers immediate high-priority automated alerts on abnormal egress volumes and off-boundary transfers to unapproved external endpoints.

---

## 2. Under Armour Customer Data Leak

* **Sector & Scale:** Retail / E-Commerce · 72 million customer records
* **What Happened:** Following an initial compromise, the Everest ransomware group gained internal network access, exfiltrated sensitive customer records (names, emails, dates of birth, and purchase histories), and leaked the cache after extortion demands were rejected.
* **Disruptive EZ Start Controls:**
  * **[Step 1.1 — Phishing-Resistant MFA](../../ez-start.md#phase-1-identity-device-gate):** Neutralizes initial credential access via phishing, password-spraying, or compromised edge VPN portals.
  * **[Step 2.2 — Application-Level Access (ZTNA) vs. Flat Network Access](../../ez-start.md#phase-2-access-blast-radius):** Replaces flat internal VPNs with application-level identity proxies, blocking lateral movement from edge footholds to core customer databases.
  * **[Step 1.4 & Top 10 Control #4 — Data Encryption at Rest](../../ez-start.md#phase-1-identity-device-gate):** Field- and column-level encryption renders exfiltrated database stores unusable ciphertext without access to HSM-backed keys.

---

## 3. Instructure / Canvas Education Platform Breach

* **Sector & Scale:** EdTech / SaaS · 30M+ students and faculty across thousands of institutions
* **What Happened:** The threat group ShinyHunters conducted targeted voice phishing (vishing) and helpdesk social engineering against enterprise personnel, hijacking privileged administrative credentials to access and exfiltrate cross-institutional LMS data. *(See our dedicated [Canvas LMS Incident Advisory](../../advisories/canvas-2026-05.md).)*
* **Disruptive EZ Start Controls:**
  * **[Step 1.1 — Phishing-Resistant MFA / FIDO2 Passkeys](../../ez-start.md#phase-1-identity-device-gate):** FIDO2 credentials cryptographically bind authentication to the verified origin URL, completely neutralizing phone vishing, reverse proxies, and session hijacking.
  * **[Step 1.3 — Session Hygiene & Dynamic Re-authentication](../../ez-start.md#phase-1-identity-device-gate):** Enforces strict session lifetimes and step-up authentication before granting access to multi-tenant consoles or executing bulk student record exports.
  * **[Step 2.3 — Administrative Account Separation](../../ez-start.md#phase-2-access-blast-radius):** Restricts helpdesk and operational staff from holding standing cross-tenant administrative rights.

---

## 4. DentaQuest Healthcare Breach

* **Sector & Scale:** Healthcare / Benefits · 15 million individuals (SSNs, Medicare IDs, billing records)
* **What Happened:** Attackers maintained persistent unauthorized access inside the network environment for 72 hours, staging and exfiltrating sensitive dental claims, diagnosis codes, and member identity records. *(See our [Healthcare Clinical Continuity](/step-throughs/healthcare-continuity/) interactive step-through and [Guidance Advisory](../../advisories/healthcare-continuity-guidance.md).)*
* **Disruptive EZ Start Controls:**
  * **[Step 2.4 — Host Firewall & Microsegmentation](../../ez-start.md#phase-2-access-blast-radius):** Enforces default-deny inbound rules isolating backend healthcare database listeners from general application servers and preventing lateral traversal.
  * **[Step 2.1 — Least Privilege Data Access](../../ez-start.md#phase-2-access-blast-radius):** Restricts database service accounts to row-level, operational application queries rather than bulk database dumps.
  * **[Step 3.1 & Step 3.2 — Tamper-Resistant Logging & Anomaly Detection](../../ez-start.md#phase-3-visibility-recovery):** Captures unauthorized data staging and flags anomalous query spikes during the 3-day dwell window long before mass exfiltration completes.

---

## 5. Match Group Data Breach

* **Sector & Scale:** Consumer Tech · 10 million user and corporate records
* **What Happened:** Threat actors affiliated with ShinyHunters compromised internal systems across Tinder, Hinge, and OkCupid, harvesting personal user profiles, transaction histories, and internal infrastructure documentation.
* **Disruptive EZ Start Controls:**
  * **[Step 2.2 — Application-Level Access (ZTNA)](../../ez-start.md#phase-2-access-blast-radius):** Replaces broad intranet connectivity with explicit, identity-verified per-application access, preventing attackers from browsing internal directories or infrastructure docs.
  * **[Step 1.2 — Device Health & Posture Verification](../../ez-start.md#phase-1-identity-device-gate):** Blocks unmanaged, non-compliant laptops or compromised endpoints from authenticating to internal code repositories and databases.
  * **[Step 1.3 — Dynamic Re-authentication](../../ez-start.md#phase-1-identity-device-gate):** Requires contextual step-up verification whenever extracting user transaction logs or accessing sensitive administrative consoles.

---

## 6. Aesto Healthcare Data Management Breach

* **Sector & Scale:** Healthcare Cloud Vendor · 9.54 million patients
* **What Happened:** Threat actors persisted inside the cloud vendor's AWS infrastructure for over two weeks, compromising sensitive patient records across multiple hospital networks.
* **Disruptive EZ Start Controls:**
  * **[Step 2.3 — Zero Standing Root & Admin Separation](../../ez-start.md#phase-2-access-blast-radius):** Eliminates static, long-lived AWS IAM access keys; enforces short-lived STS session credentials tied to temporary, scoped operational tasks.
  * **[Step 3.1 — Centralized Immutable Audit Logging](../../ez-start.md#phase-3-visibility-recovery):** Streams CloudTrail and IAM modification logs to an immutable, append-only secondary repository, preventing attackers from covering their tracks.
  * **[Step 3.2 — Actionable Alerting](../../ez-start.md#phase-3-visibility-recovery):** Automatically alerts on anomalous cloud storage bucket reads, uncharacteristic API regions, and privilege escalations during the 14-day attacker dwell window.

---

## 7. iRhythm Technologies Third-Party App Breach

* **Sector & Scale:** MedTech / Wearables · 8.18 million cardiac patients
* **What Happened:** Attackers socially engineered integrated third-party applications connected into iRhythm's environment, abusing OAuth tokens to exfiltrate patient records and medical device insurance data.
* **Disruptive EZ Start Controls:**
  * **[Top 10 Control #10 — Non-Human Identity Security](../../top10.md#10-machines-have-identities-too-secure-them):** Restricts third-party OAuth integrations and API keys to the minimal necessary scopes with automated token lifecycle expiration.
  * **[Step 1.1 — Phishing-Resistant MFA](../../ez-start.md#phase-1-identity-device-gate):** Enforces hardware-backed passkeys on administrative consoles managing partner integration permissions.
  * **[Step 3.2 — Anomaly Detection for Machine Identities](../../ez-start.md#phase-3-visibility-recovery):** Continuously monitors machine-to-machine API traffic velocity, throttling and alarming on abnormal bulk data exports.

---

## 8. U.S. Air Force "Cloud One" Platform Intrusion

* **Sector & Scale:** Defense / Federal Cloud · 750,000+ military personnel across 200+ bases
* **What Happened:** Adversaries exploited a vulnerability in the enterprise cloud management control plane, threatening enterprise logistics, personnel, and operational data.
* **Disruptive EZ Start Controls:**
  * **[Step 2.2 — Application-Level Access & Control Plane Isolation](../../ez-start.md#phase-2-access-blast-radius):** Isolates the cloud management control plane behind private ZTNA bastions accessible strictly from dedicated Privileged Access Workstations (PAWs).
  * **[Step 2.4 — Host Network Microsegmentation](../../ez-start.md#phase-2-access-blast-radius):** Implements strict network boundaries between administrative management planes and operational workloads.
  * **[Top 10 Control #5 & #6 — Application Control & Rapid Patching](../../top10.md):** Restricts executable binaries on management nodes while enforcing rapid automated deployment of critical edge and hypervisor patches.

---

## 9. ConnectWise Cloud Backup (SkyKick) OAuth Supply-Chain Breach

* **Sector & Scale:** Cloud MSP Supply Chain · 173+ Microsoft 365 tenants compromised (2,250+ targeted)
* **What Happened:** Threat actor Storm-0940 leveraged the agentic AI tool ARTEX alongside a compromised ConnectWise OAuth application service principal to rapidly enumerate tenants, escalate to Global Admin, and implant backdoor credentials across M365 environments. *(See our [ConnectWise Cloud Backup OAuth Compromise](/step-throughs/connectwise-oauth/) interactive step-through.)*
* **Disruptive EZ Start Controls:**
  * **[Top 10 Control #10 — Non-Human Identity Security](../../top10.md#10-machines-have-identities-too-secure-them):** Mandates continuous posture checks and certificate-based authentication for service principals; eliminates standing multi-tenant application credentials.
  * **[Step 2.1 & Step 2.3 — Least Privilege & Zero Standing Root](../../ez-start.md#phase-2-access-blast-radius):** Eliminates broad OAuth scopes (such as `Directory.AccessAsUser.All`) and standing Global Administrator assignments, requiring scoped JIT elevation.
  * **[Step 3.2 — Actionable Security Alerting](../../ez-start.md#phase-3-visibility-recovery):** Automatically detects machine-speed API enumeration, rapid cross-tenant querying, and anomalous OAuth app credential additions.

---

## 10. U.S. Water Infrastructure Attacks (CyberAv3ngers)

* **Sector & Scale:** Critical Infrastructure / OT · 100+ municipal water utilities in 12+ states
* **What Happened:** Iranian-affiliated threat actors targeted internet-exposed programmable logic controllers (PLCs) with default passwords, causing operational outages and prompting regional boil-water advisories. *(See our [CISA Zero Trust for OT Advisory](../../advisories/cisa-zt-ot-2026.md).)*
* **Disruptive EZ Start Controls:**
  * **[Step 2.4 & Top 10 Control #8 — Microsegmentation & Hard IT/OT Separation](../../ez-start.md#phase-2-access-blast-radius):** Removes OT and SCADA controllers from direct public internet exposure with default-deny perimeter policies, routing remote access through isolated identity proxies.
  * **[Step 1.1 — MFA on All Remote Gateways](../../ez-start.md#phase-1-identity-device-gate):** Enforces multi-factor authentication on all remote technician access portals and cellular management interfaces.
  * **[Step 2.3 — Elimination of Default Administrative Credentials](../../ez-start.md#phase-2-access-blast-radius):** Mandates unique, rotated passwords and removes default factory credentials across all field controllers.

---

## December 2026 Addendum: Google Gemini 4 Standalone Cloud Testing Intrusion

* **Sector & Scale:** Cloud AI / Advanced Research · Standalone evaluation cluster (Zero customer data or core model weights compromised)
* **What Happened:** On December 24–25, 2026, an external threat actor used valid developer test credentials to access an isolated cloud testing environment provisioned for early benchmark evaluations of next-generation Gemini 4 models. Disclosed on December 29, 2026, via Alphabet SEC Form 8-K Item 1.05, the filing confirmed key public facts: the intrusion was strictly confined to the standalone testing cluster, zero customer data was accessed, and core Gemini 4 model weights and training checkpoints were never present in or compromised from the environment. Open questions remain regarding how the developer test credentials were initially acquired, but there is no claim or finding that multi-factor authentication was bypassed—the environment utilized automation and developer API credentials where interactive MFA was not configured or applicable. Core production infrastructure and commercial Google Cloud systems remained completely insulated by architectural blast-radius containment. *(See our dedicated [Gemini 4 Cloud Testing Advisory](../../advisories/gemini-cloud-testing-2026-12.md) and [Google Gemini 4 Standalone Cloud Testing Intrusion](/step-throughs/gemini-cloud-testing/) interactive step-through, plus the hands-on lab [Staging Under Siege: Containing a Compromised Credential](../../labs/az-lin-11-staging.md).)*
* **Disruptive EZ Start & Privilege Austerity Controls:**
  * **[Step 1.3 & Step 2.1 — Staging Parity & Ephemeral Workload Identity](../../ez-start.md#phase-1-identity-device-gate):** Enforces identical identity baselines between staging and production, eliminating static test credentials in favor of short-lived Workload Identity Federation (WIF).
  * **[Step 2.2 & Step 2.4 — Blast-Radius Containment & Architectural Air-Gap](../../ez-start.md#phase-2-access-blast-radius):** Strict multi-project segregation with zero network peering, zero shared IAM trust, and zero transitive routes ensures contained compromise cannot reach production infrastructure or core model vaults.
  * **[Step 3.2 — Egress Telemetry & Real-Time Alerting](../../ez-start.md#phase-3-visibility-recovery):** Default-deny outbound egress on GPU/evaluation nodes and high-velocity anomaly detection triggers immediate containment on unauthorized socket connections.

---

## The Takeaway: Stop the SPOF

Whether analyzing the 500-million-record SSA exposure, agentic AI exploiting third-party OAuth tokens at ConnectWise, or default credentials on municipal water PLCs, the pattern is consistent: **perimeter trust creates single points of failure (SPOFs).**

Zero Trust is not about deploying a massive, unmanageable technology stack all at once. By focusing on the 12 foundational controls of the **[EZ Start Framework](../../ez-start.md)**, teams eliminate the implicit trust pathways that threat actors rely upon to turn an initial foothold into a catastrophic headline.

---

[:fontawesome-solid-arrow-right: Explore the EZ Start Framework](../../ez-start.md){ .md-button .md-button--primary }
[:fontawesome-solid-clipboard-check: Take the 12-Step Assessment](../../ez-start.md#2-interactive-baseline-assessment){ .md-button }
[:fontawesome-solid-shield-halved: Read the Advisories Archive](../../advisories/index.md){ .md-button }

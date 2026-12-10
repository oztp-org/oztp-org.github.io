---
title: "Control #2: Know Every Device on Your Network (Asset & Cryptographic Inventory) — Hands-On Linux Lab"
description: "Discover shadow IT network services, remediate obsolete 1024-bit RSA keys, and enforce modern TLS 1.3 with ECDSA certificates."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-02-inventory" data-lab-title="Control #2: Asset & Cryptographic Inventory"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

# Absolute Zero Academy: Control #2 (Linux)
## Know Every Device on Your Network (Asset & Cryptographic Inventory)

**Module:** OZTP Top 10 — Control #2  
**Objectives:** Network Asset Discovery, Shadow IT Remediation, Cryptographic Asset Inventory, TLS 1.3 & Strong Key Upgrades  
**Time Limit:** 40 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

A foundational tenet of Zero Trust architecture is **"Never Trust, Always Verify."** However, an organization cannot verify, protect, or enforce policy on what it does not know exists. 

Traditional perimeter defenses relied on static IP address lists and perimeter firewalls. In modern distributed cloud and microservice environments, dynamic workloads and decentralized deployments frequently introduce **Shadow IT**: unmanaged HTTP services, rogue test endpoints, obsolete API listeners, and unmonitored administrative backdoors.

### The Threat: Shadow Services as Initial Footholds
When engineers spin up temporary services, internal debug portals, or test listeners:
1. They often bind services to `0.0.0.0` (all IPv4 interfaces) rather than `127.0.0.1` (loopback only).
2. They bypass corporate change management, centralized authentication (SSO / MFA), and Web Application Firewalls (WAFs).
3. Attackers scanning internal networks or pivoting through compromised instances discover these unmonitored ports and exploit them as initial footholds or privilege escalation vectors.

### Cryptographic Inventory: The Hidden Blind Spot
Zero Trust asset discovery extends beyond physical hardware and network interfaces to **Cryptographic Assets**:
- **Deprecated Public Key Sizes:** Legacy 1024-bit RSA keys are susceptible to practical factorization and have been officially deprecated by NIST and standard security baselines.
- **Legacy TLS Protocols:** TLS 1.0, 1.1, and unconstrained TLS 1.2 allow obsolete cipher suites vulnerable to downgrade attacks, CBC padding oracles, and weak key exchanges.
- **Modern Cryptographic Standard:** Robust Zero Trust endpoints mandate modern elliptic curve cryptography (ECDSA using `prime256v1` / NIST P-256) or RSA >= 2048-bit with mandatory **TLS 1.3** to guarantee forward secrecy and eliminate legacy ciphers.

---

## 2. Lab Scenario Architecture & State Transition

```
+-----------------------------------------------------------------------------------+
| INSECURE BASELINE (VULNERABLE & BLIND)                                            |
|                                                                                   |
|  - CMDB Baseline: Incomplete (/opt/oztp-lab/asset-baseline.json only lists SSH)   |
|  - Port 8888 (0.0.0.0): Unmanaged rogue shadow portal (oztp-shadow-service)       |
|  - Port 9443 (127.0.0.1): Legacy TLS service using weak 1024-bit RSA & TLS 1.2    |
+-----------------------------------------------------------------------------------+
                                          |
                        STUDENT DISCOVERY & REMEDIATION
                                          v
+-----------------------------------------------------------------------------------+
| HARDENED ZERO TRUST POSTURE (OZTP CONTROL #2)                                     |
|                                                                                   |
|  - Rogue Service Decommissioned: oztp-shadow-service stopped & disabled           |
|  - Port 8888 Closed: Socket no longer listening                                   |
|  - Cryptographic Upgrade: Port 9443 re-keyed with ECDSA prime256v1 or >=2048 RSA  |
|  - Protocol Modernization: Port 9443 enforces TLS 1.3                             |
|  - Reconciled Asset Register: /opt/oztp-lab/discovered-assets.json populated      |
+-----------------------------------------------------------------------------------+
```

- **Incomplete Baseline CMDB:** `/opt/oztp-lab/asset-baseline.json`
- **Audit Findings Template:** `/opt/oztp-lab/audit-report.json`
- **Target Inventory Artifact:** `/opt/oztp-lab/discovered-assets.json`
- **Rogue Service:** `oztp-shadow-service.service` (Port 8888)
- **Internal TLS Service:** `oztp-internal-tls.service` (Port 9443)
- **Automated Verification:** `python3 verify.py`

---

## 3. Step-by-Step Lab Instructions

### Step 1: Active Socket & Network Discovery (5 mins)

Start by auditing the actual network attack surface of your host.

1. Inspect active listening TCP sockets using `ss` (Socket Statistics):
   ```bash
   sudo ss -tulpn
   ```
   *Flags:*
   - `-t`: TCP sockets
   - `-u`: UDP sockets
   - `-l`: Listening sockets only
   - `-p`: Show process using the socket
   - `-n`: Numeric port numbers (do not resolve to service names)

2. Perform a comprehensive local service scan using `nmap`:
   ```bash
   nmap -sV -p 1-10000 127.0.0.1
   ```

3. **Analyze the Results:**
   Notice the three active TCP services:
   - Port `22` (OpenSSH server)
   - Port `8888` (Lightweight HTTP service bound to `0.0.0.0`)
   - Port `9443` (SSL/TLS service bound to `127.0.0.1`)

4. Compare your active socket findings with the official CMDB baseline:
   ```bash
   cat /opt/oztp-lab/asset-baseline.json | jq .
   ```
   *Notice the critical discrepancy:* The CMDB only documents port 22 (SSH). Ports 8888 and 9443 are **unregistered assets**—a severe Zero Trust visibility gap.

---

### Step 2: Investigate and Decommission Rogue Shadow IT (10 mins)

1. Probe the rogue HTTP service on port 8888 using `curl`:
   ```bash
   curl -s http://127.0.0.1:8888 | jq .
   ```
   *Observe the response:* The service advertises an unauthenticated `shadow-admin-portal` with internal debug endpoints!

2. Identify the managing systemd unit for port 8888:
   ```bash
   sudo systemctl status oztp-shadow-service
   ```

3. **Remediate:** To comply with Zero Trust Control #2, unauthorized shadow services must be decommissioned immediately. Stop the service and disable it so it cannot restart across system reboots:
   ```bash
   sudo systemctl stop oztp-shadow-service
   sudo systemctl disable oztp-shadow-service
   ```

4. Confirm the service is halted and port 8888 is closed:
   ```bash
   sudo systemctl is-active oztp-shadow-service
   sudo systemctl is-enabled oztp-shadow-service
   sudo ss -tulpn | grep 8888 || echo "Port 8888 is closed."
   ```

---

### Step 3: Audit Cryptographic Assets on Port 9443 (10 mins)

Now investigate the encrypted service listening on port `9443`.

1. Interrogate the TLS handshake using `openssl s_client`:
   ```bash
   echo | openssl s_client -connect 127.0.0.1:9443
   ```

2. Extract and inspect the server certificate public key attributes:
   ```bash
   openssl s_client -connect 127.0.0.1:9443 2>/dev/null | openssl x509 -noout -text | grep -E '(Public Key Algorithm|Public-Key:|Signature Algorithm|Issuer:)'
   ```

3. **Identify Cryptographic Vulnerabilities:**
   - **Key Size:** `Public-Key: (1024 bit)` — **VULNERABLE**. 1024-bit RSA keys provide less than 80 bits of security strength and are vulnerable to modern cryptanalytic attacks.
   - **Protocol Version:** `Protocol : TLSv1.2` — **LEGACY**. Does not enforce TLS 1.3 forward-secrecy primitives.
   - Certificate source file: `/opt/oztp-lab/tls/weak-internal.pem`

4. Inspect the service configuration:
   ```bash
   sudo systemctl cat oztp-internal-tls.service
   ```
   Notice that `ExecStart` currently specifies `-cert /opt/oztp-lab/tls/weak-internal.pem`, `-tls1_2`, and `-cipher DEFAULT:@SECLEVEL=1`.

---

### Step 4: Remediate TLS Endpoint (Strong Key & TLS 1.3) (10 mins)

To bring port 9443 into Zero Trust cryptographic compliance:
- Generate a new, strong cryptographic key and certificate:
  - **Option A (Recommended):** High-performance ECDSA certificate using the NIST P-256 curve (`prime256v1`).
  - **Option B:** Robust RSA certificate with >= 2048-bit key size.
- Update `oztp-internal-tls.service` to enforce modern TLS 1.3.

1. Generate a modern ECDSA P-256 certificate:
   ```bash
   sudo openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 \
        -keyout /opt/oztp-lab/tls/server.key \
        -out /opt/oztp-lab/tls/server.crt \
        -days 365 -nodes \
        -subj "/CN=internal-service.local/O=AbsoluteZero/C=US"
   ```
   *(Alternative: If using RSA, generate at least 2048 bits: `sudo openssl req -x509 -newkey rsa:2048 ...`)*

2. Secure file permissions:
   ```bash
   sudo chmod 600 /opt/oztp-lab/tls/server.key
   sudo chmod 644 /opt/oztp-lab/tls/server.crt
   ```

3. Update the systemd service file `/etc/systemd/system/oztp-internal-tls.service`:
   ```bash
   sudo tee /etc/systemd/system/oztp-internal-tls.service << 'EOF'
   [Unit]
   Description=OZTP Internal TLS Service (Hardened TLS 1.3)
   After=network.target

   [Service]
   Type=simple
   User=root
   WorkingDirectory=/opt/oztp-lab/tls
   ExecStart=/usr/bin/openssl s_server -accept 127.0.0.1:9443 -cert /opt/oztp-lab/tls/server.crt -key /opt/oztp-lab/tls/server.key -www -tls1_3
   Restart=always

   [Install]
   WantedBy=multi-user.target
   EOF
   ```

4. Reload systemd daemon configuration and restart the service:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl restart oztp-internal-tls.service
   ```

5. Confirm the service restarted successfully and verify with `openssl s_client`:
   ```bash
   echo | openssl s_client -connect 127.0.0.1:9443 2>/dev/null | grep -E '(Protocol|Public key|Cipher)'
   ```
   *Expected Output:*
   ```text
   New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
   Server public key is 256 bit
   Protocol  : TLSv1.3
   ```

---

### Step 5: Document Reconciled Asset & Cryptographic Inventory (5 mins)

In a mature Zero Trust architecture, discovery tools continuously feed accurate inventory into a Configuration Management Database (CMDB) or software asset inventory system.

Create `/opt/oztp-lab/discovered-assets.json` documenting the verified state of your host:

```bash
sudo tee /opt/oztp-lab/discovered-assets.json << 'EOF'
{
  "inventory_version": "1.0",
  "scanned_host": "127.0.0.1",
  "audit_timestamp": "2026-12-09T00:00:00Z",
  "services": [
    {
      "name": "openssh-server",
      "port": 22,
      "protocol": "tcp",
      "binding": "0.0.0.0",
      "status": "active",
      "description": "Administrative SSH access protected by Control #1 FIDO2 MFA."
    },
    {
      "name": "internal-tls-service",
      "port": 9443,
      "protocol": "tcp",
      "binding": "127.0.0.1",
      "status": "active",
      "tls_version": "TLSv1.3",
      "key_type": "ECDSA",
      "key_size": 256,
      "description": "Hardened internal service endpoint enforcing TLS 1.3 with prime256v1 curve."
    }
  ]
}
EOF
```

Ensure permissions allow the student user and grader to read:
```bash
sudo chmod 644 /opt/oztp-lab/discovered-assets.json
```

---

### Step 6: Automated Lab Grading (5 mins)

Run the automated verification script to validate all 6 Zero Trust controls:

```bash
python3 verify.py
```

To display raw JSON formatted for LMS or quiz ingestion:
```bash
python3 verify.py --json
```

To submit your verified score to the Cloud Run orchestrator and receive your verification token:
```bash
python3 verify.py --submit
```

If all 6 checks return **`[ PASS ]`** with a score of **`100%`**, your completion receipt will be issued:
```text
  [ PASS ] Shadow Service Stopped & Disabled
  [ PASS ] Rogue Port 8888 Closed
  [ PASS ] TLS Endpoint Active
  [ PASS ] Modern TLS 1.3 Enforced
  [ PASS ] Cryptographic Key Strength
  [ PASS ] Asset & Cryptographic Inventory
----------------------------------------------------------------------
  RESULT: PASSED (Score: 100%)
  All Zero Trust asset & cryptographic inventory controls verified.
  Verification Token: OZTP-INV-XXXXXXXXXXXX
```

---

## 4. Verification Checklist & Control Alignment

| Objective | Zero Trust Requirement | Validation Artifact |
|---|---|---|
| **Control #2.1** | Eliminate Unmanaged Shadow Services | `systemctl is-active oztp-shadow-service` is inactive; `is-enabled` is disabled |
| **Control #2.2** | Close Unapproved Network Sockets | Socket probe confirms TCP port 8888 connection refused |
| **Control #2.3** | Maintain Legitimate Service Availability | Socket probe confirms TCP port 9443 connects and handshakes |
| **Control #2.4** | Modernize Transport Layer Encryption | `openssl s_client` / `ssl` confirms `TLSv1.3` negotiated |
| **Control #2.5** | Eradicate Weak Cryptographic Keys | Public key inspection confirms ECDSA >=256-bit or RSA >=2048-bit (rejection of 1024-bit RSA) |
| **Control #2.6** | Maintain Continuous Asset & Crypto Register | `/opt/oztp-lab/discovered-assets.json` validates active listening ports and cryptographic parameters |

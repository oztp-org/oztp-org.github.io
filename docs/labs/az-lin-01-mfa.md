---
title: "Control #1: Require Multi-Factor Authentication on Everything (Linux SSH) — Hands-On Linux Lab"
description: "Harden OpenSSH to enforce hardware-bound FIDO2/WebAuthn keys (sk-*), disable passwords and keyboard-interactive auth, and defeat AiTM reverse proxies."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-01-mfa" data-lab-title="Control #1: Phishing-Resistant MFA & FIDO2"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

!!! info "Dual-Track Curriculum: Linux Track"
    This lab is part of the **Linux Track**. If you are looking for the Windows Server Core (OpenSSH & RDP Hardening) implementation of Control #1, see [Control #1: Phishing-Resistant MFA & Remote Access (Windows Server Core Track)](az-win-01-mfa.md).

# Absolute Zero Academy: Control #1 (Linux)
## Require Multi-Factor Authentication on Everything (Phishing-Resistant SSH & FIDO2)

**Module:** OZTP Top 10 — Control #1  
**Objectives:** Phishing-Resistant MFA, FIDO2 / WebAuthn, Cryptographic SSH Hardening  
**Time Limit:** 40 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

In traditional access architectures, authentication relies on shared secrets: passwords, API tokens, and even Time-Based One-Time Passwords (TOTP / RFC 6238 via SMS or authenticator apps). 

### The Fatal Flaw: Adversary-in-the-Middle (AiTM) Phishing
When an attacker deploys an AiTM reverse-proxy (such as Evilginx, Modlishka, or Muraena), they position themselves transparently between the user and the real service:
1. The user visits a cloned phishing domain.
2. The proxy relays credentials and prompts the user for their 6-digit TOTP code.
3. The user enters their TOTP code; the proxy forwards it immediately to the legitimate service and captures the authenticated session token or cookie.
4. **Result:** Passwords and standard TOTP offer **zero resistance** against real-time AiTM proxy attacks.

### The Zero Trust Solution: Hardware-Bound FIDO2 / WebAuthn
**Zero Trust Principle:** *Never trust human-entered secrets or non-bound out-of-band codes; require hardware-backed cryptographic proof of origin and presence on every transaction.*

Under **FIDO2 / WebAuthn (CTAP2)** and OpenSSH 8.2+ Security Keys (`sk-*`):
- **Private Key Isolation:** The private key is generated and stored inside a dedicated cryptographic hardware security module (e.g. YubiKey, Google Titan). The key cannot be extracted or copied by malware.
- **Cryptographic Challenge-Response:** Instead of sending a secret over the wire, the server issues a random challenge. The hardware token signs this challenge using its internal private key.
- **User Presence & Verification:** The physical token requires physical touch (User Presence, `UP`) or PIN/biometric authentication (User Verification, `UV`) before signing.
- **Cryptographic Origin Binding:** The signature is cryptographically bound to the connection origin. Even if an adversary proxies the connection, the hardware key signs for the proxy domain, which the legitimate authentication server immediately rejects.

### Preserving Cloud Management Access
In enterprise Google Cloud environments, automated provisioning, bastion proxies, and Google Cloud Identity-Aware Proxy (IAP) / OS Login utilize Ed25519 key pairs (`ssh-ed25519`) to securely authenticate service accounts and administrative pipelines. In this lab, we configure OpenSSH to strictly require phishing-resistant FIDO2 keys (`sk-ssh-ed25519@openssh.com`, `sk-ecdsa-sha2-nistp256@openssh.com`) while preserving `ssh-ed25519` for GCP IAP and OS Login tunneling.

---

## 2. Lab Scenario Architecture & State Transition

```
+-----------------------------------------------------------------------------------+
| INSECURE BASELINE (VULNERABLE)                                                    |
|                                                                                   |
|  - PasswordAuthentication: yes      ==> Brute-force & AiTM phishing attack path  |
|  - KbdInteractiveAuthentication: yes ==> PAM bypasses key-only restrictions       |
|  - PermitRootLogin: yes             ==> Direct privilege compromise target        |
|  - PubkeyAcceptedAlgorithms: (all)  ==> Legacy weak keys (RSA, DSA) permitted     |
+-----------------------------------------------------------------------------------+
                                          |
                        STUDENT HARDENING INTERVENTION
                                          v
+-----------------------------------------------------------------------------------+
| HARDENED ZERO TRUST POSTURE (OZTP CONTROL #1)                                     |
|                                                                                   |
|  - PasswordAuthentication: no       ==> Zero passwords permitted over SSH         |
|  - KbdInteractiveAuthentication: no ==> Disables interactive password prompts    |
|  - PermitRootLogin: no              ==> Mandatory unprivileged user login         |
|  - PubkeyAuthentication: yes        ==> Cryptographic verification only           |
|  - PubkeyAcceptedAlgorithms:        ==> Strictly restricted to FIDO2 hardware     |
|      * sk-ssh-ed25519@openssh.com       tokens & Ed25519 (for GCP IAP / OS Login) |
|      * sk-ecdsa-sha2-nistp256@openssh.com                                         |
|      * ssh-ed25519                                                                |
+-----------------------------------------------------------------------------------+
```

- **Target Drop-In Config:** `/etc/ssh/sshd_config.d/99-oztp-mfa.conf`
- **Student Authorized Keys:** `/home/student/.ssh/authorized_keys`
- **Active Inspection Tool:** `sudo sshd -T`
- **Automated Verification:** `python3 verify.py`

---

## 3. Step-by-Step Lab Instructions

### Step 1: Baseline Environment Inspection (5 mins)

1. Query the live SSH server runtime configuration using `sshd -T`:
   ```bash
   sudo sshd -T | grep -E '^(passwordauthentication|kbdinteractiveauthentication|permitrootlogin|pubkeyauthentication|pubkeyacceptedalgorithms)'
   ```

   *Observe the insecure baseline:*
   ```text
   passwordauthentication yes
   kbdinteractiveauthentication yes
   permitrootlogin yes
   pubkeyauthentication yes
   pubkeyacceptedalgorithms ... (includes weak/legacy rsa, ecdsa, etc.)
   ```

2. Inspect the current drop-in configuration file prepared for you:
   ```bash
   cat /etc/ssh/sshd_config.d/99-oztp-mfa.conf
   ```
   Notice that password authentication and interactive logins are currently explicitly turned **on**, representing an unhardened legacy server.

---

### Step 2: Inspect Enrolled FIDO2 Hardware Token (5 mins)

1. Examine the student user's `authorized_keys` file:
   ```bash
   cat /home/student/.ssh/authorized_keys
   ```

2. Notice the presence of the enrolled FIDO2 hardware credential:
   ```text
   sk-ssh-ed25519@openssh.com AAAAGnNrLXNzaC1lZDI1NTE5QG9wZW5zc2guY29t... student@oztp-yubikey-fido2
   ```

3. **Key Concept:** Notice the key format prefix `sk-ssh-ed25519@openssh.com`. In OpenSSH, the `sk-` prefix indicates a **Security Key** backed by a physical FIDO2/U2F authenticator. The public key entry contains an application string (`ssh:`) and a key handle that instructs the physical hardware device to assert user presence before completing cryptographic handshakes.

---

### Step 3: Harden OpenSSH Configuration (15 mins)

To achieve compliance with OZTP Control #1, we must lock down `/etc/ssh/sshd_config.d/99-oztp-mfa.conf`.

1. Open `/etc/ssh/sshd_config.d/99-oztp-mfa.conf` in your editor of choice:
   ```bash
   sudo nano /etc/ssh/sshd_config.d/99-oztp-mfa.conf
   ```

2. Replace the file's contents with the following hardened configuration:
   ```sshd_config
   # ==============================================================================
   # OZTP Control #1: Phishing-Resistant MFA & OpenSSH Hardening
   # ==============================================================================

   # 1. Disable all password-based and interactive authentications
   PasswordAuthentication no
   KbdInteractiveAuthentication no

   # 2. Block direct root login (force unprivileged login + sudo)
   PermitRootLogin no

   # 3. Require cryptographic public key authentication
   PubkeyAuthentication yes

   # 4. Restrict allowed public key algorithms strictly to FIDO2 hardware tokens
   #    and Ed25519 (required for GCP OS Login / IAP tunneling)
   PubkeyAcceptedAlgorithms sk-ssh-ed25519@openssh.com,sk-ecdsa-sha2-nistp256@openssh.com,ssh-ed25519
   ```

3. Save and exit the editor (`Ctrl+O`, `Enter`, `Ctrl+X` in nano).

*(Tip: Alternatively, you can apply this directly with `sudo tee`:)*
```bash
sudo tee /etc/ssh/sshd_config.d/99-oztp-mfa.conf << 'EOF'
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin no
PubkeyAuthentication yes
PubkeyAcceptedAlgorithms sk-ssh-ed25519@openssh.com,sk-ecdsa-sha2-nistp256@openssh.com,ssh-ed25519
EOF
```

---

### Step 4: Validate Syntax & Reload OpenSSH Daemon (5 mins)

Never restart an SSH daemon without validating configuration syntax first! In production, a syntax error will kill remote access permanently.

1. Test the configuration syntax:
   ```bash
   sudo sshd -t
   ```
   *If this command returns zero output and exit code 0, your syntax is valid.*

2. Reload the SSH service to activate the new configuration:
   ```bash
   sudo systemctl restart ssh
   ```

---

### Step 5: Verify Active Runtime Posture (5 mins)

1. Verify with `sshd -T` that the kernel/daemon has adopted all hardened settings:
   ```bash
   sudo sshd -T | grep -E '^(passwordauthentication|kbdinteractiveauthentication|permitrootlogin|pubkeyauthentication|pubkeyacceptedalgorithms)'
   ```

2. Confirm the exact output matches:
   ```text
   passwordauthentication no
   kbdinteractiveauthentication no
   permitrootlogin no
   pubkeyauthentication yes
   pubkeyacceptedalgorithms sk-ssh-ed25519@openssh.com,sk-ecdsa-sha2-nistp256@openssh.com,ssh-ed25519
   ```

---

### Step 6: Automated Lab Grading (5 mins)

Run the automated verification script:

```bash
python3 verify.py
```

To display raw JSON for LMS or quiz submission:
```bash
python3 verify.py --json
```

To automatically submit your grade to the Cloud Run orchestrator:
```bash
python3 verify.py --submit
```

If all 6 checks return **`[ PASS ]`** with a score of **`100%`**, your completion verification token will be issued.

---

## 4. Verification Checklist & Control Alignment

| Objective | Description | Validation Artifact |
|---|---|---|
| **Control #1.1** | Disable Phishable Passwords | `sshd -T` confirms `passwordauthentication no` |
| **Control #1.2** | Eliminate Interactive Prompts | `sshd -T` confirms `kbdinteractiveauthentication no` |
| **Control #1.3** | Enforce Least Privilege Access | `sshd -T` confirms `permitrootlogin no` |
| **Control #1.4** | Require Cryptographic Authentication | `sshd -T` confirms `pubkeyauthentication yes` |
| **Control #1.5** | Enforce FIDO2 Hardware-Bound Keys | `pubkeyacceptedalgorithms` restricted to `sk-*` + `ssh-ed25519` |
| **Control #1.6** | FIDO2 Hardware Credential Enrolled | `/home/student/.ssh/authorized_keys` contains active `sk-*` key |

---
title: "Control #1: Enforce Phishing-Resistant MFA & Harden Remote Access (Windows Server Core) — Hands-On Windows Lab"
description: "Harden OpenSSH on Windows Server Core to enforce hardware-bound FIDO2 keys, lock down administrators_authorized_keys with strict icacls, and enforce NLA and TLS on RDP."
---

<div class="oztp-lab-launcher" data-lab-id="az-win-01-mfa" data-lab-title="Control #1: Phishing-Resistant MFA &amp; Remote Access (Windows Server Core)"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

!!! info "Dual-Track Curriculum: Windows Server Core Track"
    This lab is part of the **Windows Server Core Track**. If you are looking for the Linux (Ubuntu OpenSSH) implementation of Control #1, see [Control #1: Phishing-Resistant MFA & FIDO2 (Linux Track)](az-lin-01-mfa.md).

# Absolute Zero Academy: Control #1 (Windows Server Core)
## Enforce Phishing-Resistant MFA & Harden Remote Access (OpenSSH FIDO2 & RDP Hardening)

**Module:** OZTP Top 10 — Control #1  
**Objectives:** Phishing-Resistant Authentication, FIDO2 Security Keys, Windows OpenSSH Hardening, Remote Desktop (RDP) Lockdown, OS-Native Least Privilege  
**Time Limit:** 45 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Windows Server Core 2022 / 2025 (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

In enterprise Windows infrastructure, remote management protocols—specifically OpenSSH and Remote Desktop Protocol (RDP)—represent the primary attack surfaces for initial breach, lateral movement, and privilege escalation.

### The Attack Surface: Shared Secrets & Adversary-in-the-Middle (AiTM)
Historically, Windows administrative access has relied on static passwords, NTLM/Kerberos tickets, or legacy MFA (SMS, push notifications, and TOTP apps). These mechanisms are inherently vulnerable:
1. **AiTM Phishing Proxies:** Reverse-proxy toolkits (Evilginx, Modlishka) intercept shared secrets, session cookies, and TOTP codes in real time.
2. **Credential Stuffing & Brute Force:** Standard password authentication exposed over SSH (TCP 22) or RDP (TCP 3389) invites relentless automated attacks.
3. **Pre-Authentication Exploits on RDP:** When RDP is deployed without Network Level Authentication (NLA) or strong encryption, unauthenticated attackers can interact directly with the Windows graphics subsystem before credentials are submitted (e.g., BlueKeep CVE-2019-0708).

### The Zero Trust Solution: Hardware-Bound FIDO2 & Cryptographic Remote Access
**Zero Trust Principle:** *Never trust human-entered secrets, push notifications, or unauthenticated transport layers; require hardware-backed cryptographic proof of identity and presence for every administrative channel.*

Under this architecture:
- **Windows OpenSSH Server (`sshd`):** Configured to strictly disallow password authentication (`PasswordAuthentication no`), require public keys (`AuthenticationMethods publickey`), and enforce FIDO2 security keys (`sk-ssh-ed25519@openssh.com` and `sk-ecdsa-sha2-nistp256@openssh.com`). FIDO2 keys are physically bound to cryptographic hardware (e.g., YubiKey, Google Titan) and require user physical touch (User Presence).
- **Centralized Administrators Key Store & ACLs:** Windows OpenSSH uses `$env:ProgramData\ssh\administrators_authorized_keys` for members of the local Administrators group. The OpenSSH service rigorously enforces filesystem permissions: if any non-administrator or standard user has read or write access, the daemon refuses to authenticate.
- **RDP Lockdown (NLA & TLS or Total Decommission):** Enforce Network Level Authentication (`UserAuthentication=1`), TLS SecurityLayer (`SecurityLayer=2`), and High 128-bit encryption (`MinEncryptionLevel=3`), or disable RDP completely (`fDenyTSConnections=1`) if headless OpenSSH CLI management is adopted.

---

## 2. Lab Scenario Architecture & State Transition

```
PRE-HARDENING VULNERABLE POSTURE (Windows Server Core)
======================================================
[ Remote Attacker / AiTM Proxy ]
        |
        +---> TCP 22 (sshd)  : PasswordAuthentication YES, No FIDO2 restriction
        |                      (Exposed to brute-force and phishing interception)
        |
        +---> TCP 3389 (RDP) : fDenyTSConnections=0, UserAuthentication=0 (NLA DISABLED),
                               SecurityLayer=0 (Legacy RDP encryption, pre-auth exposure)

POST-HARDENING ZERO TRUST POSTURE (Windows Server Core)
=======================================================
[ Administrator with FIDO2 Hardware Key ]
        |
        +---> TCP 22 (sshd)  : PasswordAuthentication NO
        |                      AuthenticationMethods publickey
        |                      PubkeyAcceptedAlgorithms sk-ssh-ed25519*, sk-ecdsa*
        |                      administrators_authorized_keys locked to SYSTEM + Admins only
        |
        +---> TCP 3389 (RDP) : UserAuthentication=1 (NLA Required), SecurityLayer=2 (TLS),
                               MinEncryptionLevel=3 (High) -- OR fDenyTSConnections=1 (Disabled)
```

| Security Dimension | Pre-Hardening Baseline | Hardened Zero Trust Posture |
| :--- | :--- | :--- |
| **SSH Password Auth** | Enabled (`PasswordAuthentication yes`) | **Disabled (`PasswordAuthentication no`)** |
| **SSH Auth Methods** | Default (Allows passwords) | **Enforced (`AuthenticationMethods publickey`)** |
| **Pubkey Algorithms** | Unrestricted / Legacy RSA & ECDSA | **Strictly Hardware FIDO2 (`sk-ssh-ed25519@openssh.com`, `sk-ecdsa-sha2-nistp256@openssh.com`)** |
| **Admin Key Store** | Empty or non-existent | **Populated with FIDO2 key & locked with strict `icacls` (SYSTEM & Admins only)** |
| **RDP NLA** | Disabled (`UserAuthentication=0`) | **Enforced (`UserAuthentication=1`) or RDP Disabled** |
| **RDP Security Layer** | Legacy / Weak (`SecurityLayer=0`) | **TLS Required (`SecurityLayer=2`)** |
| **RDP Encryption** | Low (`MinEncryptionLevel=1`) | **High / 128-bit (`MinEncryptionLevel=3`)** |

---

## 3. Step-by-Step Lab Instructions

All commands in this guide are executed directly in **PowerShell** on Windows Server Core. Because Server Core has no GUI desktop, all administration is performed natively via the CLI.

```powershell
# Open an elevated PowerShell session if not already in one
```

---

### Step 1: Baseline Environment & Vulnerability Audit (7 mins)

Inspect the current OpenSSH Server and Remote Desktop configuration to identify the pre-hardening vulnerabilities.

#### 1. Audit OpenSSH Service and Configuration
```powershell
# Verify OpenSSH Server service status
Get-Service -Name sshd, "ssh-agent"

# Inspect active OpenSSH configuration
Get-Content -Path "$env:ProgramData\ssh\sshd_config" | Select-String -Pattern "PasswordAuthentication|Pubkey|AuthenticationMethods|Match Group" -Context 0,2
```
*Vulnerability Note:* `PasswordAuthentication` is set to `yes`, leaving the server vulnerable to password spray and AiTM credential phishing attacks.

#### 2. Audit Remote Desktop (RDP) Registry Settings
```powershell
# Inspect Terminal Server and RDP-Tcp registry values
$rdpTcp = "HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp"
$ts = "HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server"

Get-ItemProperty -Path $ts -Name "fDenyTSConnections"
Get-ItemProperty -Path $rdpTcp -Name "UserAuthentication", "SecurityLayer", "MinEncryptionLevel"
```
*Vulnerability Note:* Notice `UserAuthentication = 0` (NLA is disabled) and `SecurityLayer = 0` (native RDP encryption without TLS). An attacker can initiate an unauthenticated RDP handshake before any credentials are submitted.

---

### Step 2: Enforce Phishing-Resistant FIDO2 on Windows OpenSSH (15 mins)

Now, reconfigure OpenSSH Server to completely eliminate password authentication and mandate hardware-backed FIDO2 security keys.

#### 1. Update `sshd_config`
We must configure four critical security directives in `$env:ProgramData\ssh\sshd_config`:
- `PasswordAuthentication no`
- `PubkeyAuthentication yes`
- `AuthenticationMethods publickey`
- `PubkeyAcceptedAlgorithms sk-ssh-ed25519@openssh.com,sk-ecdsa-sha2-nistp256@openssh.com`

Execute the following PowerShell script to write the hardened configuration:

```powershell
$hardenedConfig = @"
# Open Zero Trust Project (OZTP) - Windows Server Core sshd_config
# Control #1: Phishing-Resistant MFA & Cryptographic SSH Hardening

Port 22
ListenAddress 0.0.0.0

# Disable all password authentication
PasswordAuthentication no

# Enforce public key authentication only
PubkeyAuthentication yes
AuthenticationMethods publickey

# Restrict public key algorithms strictly to hardware-bound FIDO2 tokens
PubkeyAcceptedAlgorithms sk-ssh-ed25519@openssh.com,sk-ecdsa-sha2-nistp256@openssh.com

# Administrative accounts use centralized administrators_authorized_keys
Match Group administrators
       AuthorizedKeysFile __PROGRAMDATA__/ssh/administrators_authorized_keys
"@

Set-Content -Path "$env:ProgramData\ssh\sshd_config" -Value $hardenedConfig -Encoding UTF8 -Force
Write-Host "[+] sshd_config hardened with FIDO2 algorithms and password authentication disabled." -ForegroundColor Green
```

#### 2. Deploy FIDO2 Key to `administrators_authorized_keys`
Windows OpenSSH handles administrative accounts differently than Linux: any account belonging to the local `Administrators` group has its authorized keys checked at `$env:ProgramData\ssh\administrators_authorized_keys`.

Deploy the staged FIDO2 hardware token public key:

```powershell
$adminKeysPath = "$env:ProgramData\ssh\administrators_authorized_keys"

# Copy staged FIDO2 sample public key
Copy-Item -Path "C:\oztp\fido2_sample.pub" -Destination $adminKeysPath -Force

# Confirm the key is deployed
Get-Content -Path $adminKeysPath
```

#### 3. Apply Strict Windows ACLs using `icacls.exe`
Windows OpenSSH has a strict security requirement: if standard users or inherited permissions exist on `administrators_authorized_keys`, the daemon will log `Authentication refused: bad ownership or modes` and deny login.

Lock down the file permissions using `icacls`:

```powershell
# 1. Break permission inheritance and remove all inherited access rules
icacls.exe "$adminKeysPath" /inheritance:r

# 2. Grant Full Control strictly to SYSTEM and BUILTIN\Administrators
icacls.exe "$adminKeysPath" /grant "NT AUTHORITY\SYSTEM:(F)" /grant "BUILTIN\Administrators:(F)"

# 3. Verify effective access control list
icacls.exe "$adminKeysPath"
```
*Expected Output:* The only principals listed should be `NT AUTHORITY\SYSTEM:(F)` and `BUILTIN\Administrators:(F)`. No other users or groups should have access.

---

### Step 3: Harden or Disable Remote Desktop (RDP) via PowerShell (10 mins)

In a Zero Trust architecture, every remote protocol must either be hardened with mutual authentication and TLS, or removed completely to shrink the attack surface.

Choose **Option A** (Hardened RDP with NLA & TLS) or **Option B** (Disable RDP Completely for SSH-Only Headless Management). Both options are fully accepted by the automated verifier.

#### Option A: Enforce NLA & High TLS Encryption on RDP
```powershell
$tsPath = "HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server"
$rdpTcpPath = "HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp"

# 1. Ensure RDP is enabled
Set-ItemProperty -Path $tsPath -Name "fDenyTSConnections" -Value 0 -Force

# 2. Enforce Network Level Authentication (NLA)
# UserAuthentication = 1 prevents unauthenticated connections from displaying the logon UI
Set-ItemProperty -Path $rdpTcpPath -Name "UserAuthentication" -Value 1 -Force

# 3. Require TLS / SSL for RDP transport
# SecurityLayer = 2 mandates SSL/TLS instead of legacy RDP encryption
Set-ItemProperty -Path $rdpTcpPath -Name "SecurityLayer" -Value 2 -Force

# 4. Enforce High (128-bit) Encryption
Set-ItemProperty -Path $rdpTcpPath -Name "MinEncryptionLevel" -Value 3 -Force

Write-Host "[+] RDP hardened: NLA=1, SecurityLayer=2 (TLS), MinEncryptionLevel=3." -ForegroundColor Green
```

#### Option B (Alternative): Disable RDP Completely (Zero Attack Surface)
If your organization standardizes on headless PowerShell remoting over OpenSSH, RDP can be disabled entirely:
```powershell
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server" -Name "fDenyTSConnections" -Value 1 -Force
Write-Host "[+] RDP completely disabled (fDenyTSConnections=1). SSH-only management enforced." -ForegroundColor Green
```

---

### Step 4: Validate Syntax & Restart Daemons (5 mins)

Restart the Windows services so the new cryptographic configurations take effect.

```powershell
# Restart OpenSSH Server service
Restart-Service -Name sshd -Force

# Restart Remote Desktop Service (TermService)
Restart-Service -Name TermService -Force

# Verify both services are in Running state
Get-Service -Name sshd, TermService
```

Verify active listening TCP ports:
```powershell
Get-NetTCPConnection -State Listen | Where-Object { $_.LocalPort -in 22, 3389 } | Select-Object LocalAddress, LocalPort, State, OwningProcess
```

---

### Step 5: Test & Verify Remote Access Posture (3 mins)

Verify the configured settings using native PowerShell commands:

```powershell
# 1. Verify sshd_config values
Select-String -Path "$env:ProgramData\ssh\sshd_config" -Pattern "PasswordAuthentication", "AuthenticationMethods", "PubkeyAcceptedAlgorithms"

# 2. Verify administrators_authorized_keys ACLs
(Get-Acl -Path "$env:ProgramData\ssh\administrators_authorized_keys").Access | Format-Table IdentityReference, FileSystemRights, AccessControlType

# 3. Verify RDP registry values
Get-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" -Name "UserAuthentication", "SecurityLayer", "MinEncryptionLevel"
```

---

### Step 6: Automated Lab Grading (5 mins)

Run the automated verification script to grade your implementation against the official Zero Trust checks:

```powershell
# Run the local grader
powershell.exe -File C:\oztp\verify.ps1
```

Once all checks report `[ PASS ]` with a score of 100%, submit your completion receipt to the Absolute Zero Academy orchestrator:

```powershell
# Submit grade for official completion token
powershell.exe -File C:\oztp\verify.ps1 -Submit
```

The orchestrator will record your completion and generate an official verification token (e.g., `OZTP-WMFA-XXXXXXXXXXXX`).

---

## 4. Verification Checklist & Control Alignment

| Check # | Verification Check | Expected Posture | Standards Alignment |
| :---: | :--- | :--- | :--- |
| **1** | OpenSSH Server Service State | Service is `Running` and configured for `Automatic` startup | NIST SP 800-207 §3.1, CIS Benchmark |
| **2** | Password Authentication Disabled | `PasswordAuthentication no` in `sshd_config` | CISA ZTMM v2 (Identity), OZTP Control #1 |
| **3** | Public Key Authentication Enforced | `PubkeyAuthentication yes` & `AuthenticationMethods publickey` | NIST SP 800-63B §5.1 (AAL3) |
| **4** | Phishing-Resistant Pubkey Algorithms | `PubkeyAcceptedAlgorithms` restricted to `sk-ssh-ed25519*` and `sk-ecdsa*` | FIDO2 / CTAP2, CISA Hardware MFA Mandate |
| **5** | Admin FIDO2 Key & ACLs | `administrators_authorized_keys` contains `sk-*` key with ACL restricted to SYSTEM & Admins | DISA Windows Server STIG, Microsoft Security Baseline |
| **6** | Remote Desktop (RDP) Hardened/Disabled | Either `fDenyTSConnections=1` OR (`UserAuthentication=1`, `SecurityLayer=2`, `MinEncryptionLevel=3`) | NIST SP 800-53 AC-17, MS Security Guidance |

---
title: "Control #8: Host-Based Firewall & Microsegmentation (Windows Server Core) — Hands-On Windows Lab"
description: "Enforce host-based microsegmentation on Windows Server Core with Windows Defender Firewall (NetSecurity), lock down Default-Block Inbound, isolate internal services, and log dropped packets."
---

<div class="oztp-lab-launcher" data-lab-id="az-win-02-firewall" data-lab-title="Control #8: Host Network Microsegmentation (Windows Server Core)"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

!!! info "Dual-Track Curriculum: Windows Server Core Track"
    This lab is part of the **Windows Server Core Track**. If you are looking for the Linux (Ubuntu UFW/nftables) implementation of Control #8, see [Control #8: Host Microsegmentation & Lateral Movement (Linux Track)](az-lin-08-segment.md).

# Absolute Zero Academy: Control #8 (Windows Server Core)
## Host-Based Firewall & Microsegmentation — Windows Defender Firewall with Advanced Security

**Module:** OZTP Top 10 — Control #8 (Host Network Microsegmentation)  
**Objectives:** OS-Native Host Microsegmentation, Windows Defender Firewall (`NetSecurity`), Default-Block Ingress Architecture, Shadow IT Socket Discovery, Sensitive Service Loopback Isolation, Dropped Packet Audit Telemetry, No Root Zero Trust (NRZT) / Privilege Austerity  
**Time Limit:** 45 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Windows Server Core 2022 / 2025 (Spot VM)  

---

## 1. Objective & NRZT / EZ Start Tie-In

In enterprise Windows infrastructure, internal network perimeters are often treated as trusted domains. Once an attacker compromises an edge node or gains internal network presence via credential abuse, flat internal networks allow unimpeded lateral movement. Attackers can scan private subnets, probe unauthenticated microservice endpoints, locate unmanaged shadow listeners, and compromise critical services with zero resistance.

### The Threat: Flat Internal Networks & Rogue Shadow Listeners
On Windows Server Core hosts, dynamic deployments, legacy testing tools, and decentralized services frequently introduce severe visibility blind spots:
1. **Unregistered Shadow Sockets:** Development teams and third-party installers often spin up internal web listeners or debug utilities bound to all IPv4 interfaces (`0.0.0.0`). These bypass change management, corporate proxies, and centralized authentication.
2. **Unsegmented Internal Services:** Sensitive microservices (such as internal APIs, telemetry exporters, and admin endpoints) are frequently exposed across the entire local subnet rather than restricted to localhost or explicit callers.
3. **Overly Permissive Inbound Rules:** Default firewall policies that permit inbound connections or allow traffic to high-risk ports turn Windows hosts into open transit hubs for adversary lateral movement.

### The Third-Party Firewall / EDR Agent Trap
Enterprises frequently attempt to solve internal microsegmentation by deploying proprietary host firewall or endpoint detection agents. Under the **No Root Zero Trust (NRZT)** philosophy, this introduces major systemic risks:
- **Unrestricted Kernel Space Execution:** Proprietary network filter drivers (`NDIS` / `WFP` filter drivers) execute in kernel space (`Ring 0`) with unconstrained privileges. Driver bugs routinely trigger fatal Blue Screen of Death (BSOD) system crashes, kernel memory leaks, and widespread infrastructure outages.
- **Monolithic Attack Surface & Centralized Control:** Proprietary agents maintain persistent outbound control channels and agent listening ports, creating high-value supply-chain targets.
- **Standing SYSTEM Privileges:** Third-party agents operate continuously as `NT AUTHORITY\SYSTEM`, violating privilege austerity and creating lucrative privilege-escalation vectors.

### The OS-Native Solution: Windows Defender Firewall with Advanced Security
The Open Zero Trust Project enforces **Privilege Austerity and OS-Native Host Microsegmentation**:
- **Native Kernel Filtering:** Rely exclusively on Windows Defender Firewall with Advanced Security and the native Windows Filtering Platform (WFP) built directly into the Windows NT kernel.
- **Strict Default-Block Ingress:** Configure the host firewall to drop all unsolicited inbound traffic across all three network profiles (**Domain**, **Private**, and **Public**), creating an airtight host-level security perimeter.
- **Granular Microsegmentation:** Restrict sensitive internal service ports (e.g., port 9443) strictly to loopback (`127.0.0.1`) or explicitly authorized IP scopes, eliminating lateral exposure without installing external agents.
- **Kernel-Level Audit Telemetry:** Enable native dropped packet logging to `%systemroot%\system32\LogFiles\Firewall\pfirewall.log` to feed SIEM platforms without standing agent daemons.
- **Headless CLI Administration (EZ Start Tie-In):** Manage all network security policies reproducibly and instantaneously via native PowerShell cmdlets (`NetSecurity` module), achieving rapid Zero Trust baseline deployment on headless Server Core without requiring GUI Server Manager or third-party orchestration tools.

---

## 2. Prerequisites & Golden Image Contract

To ensure predictable evaluation, cryptographic security, and privilege austerity, this lab operates against a pre-hardened Windows Server Core golden image.

### Golden Image Specifications
- **Operating System:** Microsoft Windows Server Core 2022 or 2025 Standard (Build 20348 or higher).
- **Interface Model:** Pure Headless CLI (Server Core — no Desktop Experience, no GUI Server Manager, no MMC snap-ins).
- **PowerShell Environment:** Windows PowerShell 5.1 and PowerShell Core 7.x with the Microsoft `NetSecurity` module preloaded.
- **Remote Access Readiness:** Native Windows OpenSSH Server (`sshd`) running on TCP port 22 and pre-configured for public key authentication; Windows Remote Management (WinRM) available on TCP port 5985/5986.
- **Firewall Base Engine:** Windows Defender Firewall service (`mpssvc`) set to Automatic startup and active.
- **Self-Destruct Failsafe:** Autonomous 45-minute countdown (`shutdown.exe /s /t 2700`) initiated on boot to eliminate cloud compute waste and idle cost.

### Operator Privilege Contract
- **Operator Context:** Standard tasks and audits should be initiated from a non-privileged operator shell (`student-user` / `oztp-student`).
- **Privilege Austerity:** Elevated configuration tasks utilize Just-In-Time (JIT) execution via the local administrator account (`lab-admin`). No domain admin privileges or standing root/SYSTEM rights are required or permitted.
- **Deterministic Golden Snapshot:** The instance is anchored to base snapshot `golden-core-baseline-v1`. If an inadvertent firewall rule locks the operator out of OpenSSH/WinRM management, the host can be rolled back to this golden state instantly using `C:\oztp\rollback.ps1` or a clean VM reset.

---

## 3. Lab Scenario Architecture & State Transition

```
PRE-HARDENING VULNERABLE POSTURE (Windows Server Core)
======================================================
[ External Attacker / Lateral Pivot ]
        |
        +---> TCP 22 (sshd)   : Open (Administrative Management)
        |
        +---> TCP 8888 (HTTP) : 0.0.0.0 (Rogue Shadow Admin Portal, Unauthenticated)
        |                       Firewall Rule: 'Shadow-Service-Wide-Open' (ALLOW ANY)
        |
        +---> TCP 9443 (API)  : 0.0.0.0 (Unsegmented Internal Service, Exposed to VPC)
        |                       Firewall Rule: 'Internal-Service-Unsegmented' (ALLOW ANY)
        |
        +---> Firewall State  : DefaultInboundAction = Allow (or Unconstrained Ingress)
                                LogBlocked = False (Zero drop telemetry recorded)

POST-HARDENING ZERO TRUST POSTURE (Windows Server Core)
=======================================================
[ Administrator / Authorized Management ]
        |
        +---> TCP 22 (sshd)   : Explicitly Permitted (OZTP-OpenSSH-In-TCP)
        |
[ External Attacker / Lateral Pivot ]
        |
        +---> TCP 8888        : DROPPED & CLOSED (Process stopped, Block rule enforced)
        |
        +---> TCP 9443        : DROPPED (External traffic dropped by Default-Block)
        |
[ Localhost Loopback Only (127.0.0.1) ]
        |
        +---> TCP 9443 (API)  : ALLOWED strictly from 127.0.0.1 (OZTP-Internal-Service-Loopback)
        |
[ Windows Defender Firewall Kernel ]
        |
        +---> Profiles        : Domain, Private, Public -> DefaultInboundAction = Block
        |                       DefaultOutboundAction = Allow
        +---> Telemetry       : LogBlocked = True (pfirewall.log active)
        +---> CMDB Inventory  : C:\oztp\discovered-assets.json reconciled
```

| Security Dimension | Pre-Hardening Baseline | Hardened Zero Trust Posture |
| :--- | :--- | :--- |
| **Firewall Profile State** | Inbound Allowed or Permissive | **Enforced across Domain, Private, and Public profiles** |
| **Default Inbound Policy** | `Allow` or Unconstrained | **`Block` (Default-Deny Ingress on all profiles)** |
| **Management Continuity** | Unprotected / Implicit rule | **Explicitly preserved (TCP 22 OpenSSH / TCP 5985 WinRM)** |
| **Rogue Port 8888** | Active on `0.0.0.0:8888` (Shadow Portal) | **Decommissioned, stopped, and explicitly blocked** |
| **Internal Port 9443** | Exposed to all subnets (`0.0.0.0`) | **Microsegmented strictly to `127.0.0.1` (Loopback only)** |
| **Firewall Audit Logging** | Disabled (`LogBlocked = False`) | **Enabled (`LogBlocked = True` to `pfirewall.log`)** |
| **Asset & Firewall Register**| CMDB blind spot (Port 22 only) | **Reconciled (`C:\oztp\discovered-assets.json`)** |

---

## 4. Step-by-Step PowerShell Lab Tasks

All commands in this guide are executed directly in **PowerShell** on Windows Server Core. Because Server Core is headless, all management is performed natively via the CLI.

```powershell
# Open an elevated PowerShell session if not already in one
```

---

### Task 1: Active Socket & Attack Surface Discovery (5 mins)

Audit the active network attack surface of your Windows Server Core instance using native PowerShell networking cmdlets.

#### 1. Inspect Active Listening TCP Connections
```powershell
# Query all TCP sockets currently in LISTEN state
Get-NetTCPConnection -State Listen | Select-Object LocalAddress, LocalPort, State, OwningProcess | Sort-Object LocalPort
```
*Why note (Least Privilege):* Querying socket states using `Get-NetTCPConnection` is a native user-mode operation that inspects the OS network table without running third-party port scanner binaries or requiring raw socket driver injection.

#### 2. Correlate Owning Processes
Identify what applications are listening on the discovered ports:
```powershell
Get-NetTCPConnection -State Listen | Where-Object { $_.LocalPort -in 22, 8888, 9443 } | ForEach-Object {
    $proc = Get-Process -Id $_.OwningProcess -ErrorAction SilentlyContinue
    [PSCustomObject]@{
        LocalAddress = $_.LocalAddress
        LocalPort    = $_.LocalPort
        ProcessId    = $_.OwningProcess
        ProcessName  = if ($proc) { $proc.ProcessName } else { "Unknown" }
        Path         = if ($proc) { $proc.Path } else { "N/A" }
    }
} | Format-Table -AutoSize
```
*Observe the findings:*
- Port `22`: Windows OpenSSH Server daemon (`sshd`).
- Port `8888`: A rogue shadow web server listening on `0.0.0.0` (all interfaces).
- Port `9443`: An internal service endpoint listening on `0.0.0.0` with no interface restriction.

#### 3. Compare with CMDB Baseline
Inspect the documented asset baseline registered in the organization's CMDB:
```powershell
Get-Content -Path "C:\oztp\asset-baseline.json" | ConvertFrom-Json | Format-List
```
*Zero Trust Visibility Gap:* Notice that `asset-baseline.json` only documents port 22 (`sshd`). Ports 8888 and 9443 are **unregistered shadow assets**—posing severe operational and compliance risks.

---

### Task 2: Preserve Administrative Management Access (5 mins)

Before enforcing a default-block ingress policy on the host firewall, you must ensure that your administrative channel is explicitly permitted. Failing to do so could result in immediate loss of remote connectivity.

#### 1. Audit Existing OpenSSH Firewall Rules
```powershell
Get-NetFirewallRule -Name "*OpenSSH*", "*SSH*" -ErrorAction SilentlyContinue | Select-Object Name, DisplayName, Enabled, Direction, Action
```

#### 2. Create Explicit OZTP Inbound Rule for OpenSSH
To guarantee administrative access across all profiles:
```powershell
$sshRuleName = "OZTP-OpenSSH-In-TCP"

if (-not (Get-NetFirewallRule -Name $sshRuleName -ErrorAction SilentlyContinue)) {
    New-NetFirewallRule `
        -Name $sshRuleName `
        -DisplayName "OZTP Management OpenSSH (TCP 22)" `
        -Description "Permit inbound OpenSSH administrative traffic under NRZT default-block posture" `
        -Direction Inbound `
        -Protocol TCP `
        -LocalPort 22 `
        -Action Allow `
        -Profile Any `
        -Enabled True
    Write-Host "[+] Created explicit inbound firewall rule for OpenSSH (Port 22)." -ForegroundColor Green
} else {
    Enable-NetFirewallRule -Name $sshRuleName
    Write-Host "[=] OpenSSH inbound firewall rule is already present and enabled." -ForegroundColor Yellow
}
```
*Why note (Least Privilege):* Explicitly defining an administrative allow rule before altering global default policies enforces operational safety and prevents accidental lockout without creating unmonitored backdoors.

---

### Task 3: Enforce Default-Block Inbound Microsegmentation (7 mins)

By default, an unhardened host firewall may allow unsolicited incoming traffic or leave network interfaces unsegmented. In a Zero Trust architecture, every host is treated as if it were directly connected to an untrusted public network.

#### 1. Audit Current Firewall Profiles
```powershell
Get-NetFirewallProfile | Select-Object Name, Enabled, DefaultInboundAction, DefaultOutboundAction, LogBlocked
```
*Vulnerability Note:* Observe that `DefaultInboundAction` is set to `Allow` or is not strictly enforced across all profiles, and `LogBlocked` is `False`.

#### 2. Lock Down Inbound Policies Across Domain, Private, and Public Profiles
Enforce strict default-block inbound and default-allow outbound across all three network profiles:
```powershell
Set-NetFirewallProfile -Profile Domain, Private, Public `
    -Enabled True `
    -DefaultInboundAction Block `
    -DefaultOutboundAction Allow `
    -NotifyOnListen False

Write-Host "[+] Windows Defender Firewall configured: DefaultInboundAction=Block on Domain, Private, and Public profiles." -ForegroundColor Green
```

#### 3. Confirm Hardened Profile Status
```powershell
Get-NetFirewallProfile | Select-Object Name, Enabled, DefaultInboundAction, DefaultOutboundAction
```
*Expected Output:*
```text
Name    Enabled DefaultInboundAction DefaultOutboundAction
----    ------- -------------------- ---------------------
Domain     True                Block                 Allow
Private    True                Block                 Allow
Public     True                Block                 Allow
```
*Why note (Least Privilege):* Flipping the default inbound policy to `Block` at the kernel level halts unauthorized lateral traversal across the local subnet. Any connection attempt not matched by an explicit allow rule is dropped immediately.

---

### Task 4: Decommission & Block Rogue Shadow IT (Port 8888) (8 mins)

The rogue service on port 8888 represents an unauthorized shadow portal. Zero Trust Control #2 requires that unapproved services be eradicated from the host.

#### 1. Probe the Rogue Listener
Probe the HTTP response on port 8888 using native PowerShell:
```powershell
try {
    $response = Invoke-RestMethod -Uri "http://127.0.0.1:8888" -TimeoutSec 3
    $response | Format-List
} catch {
    Write-Host "[-] Service unreachable: $_"
}
```
*Observe the output:* The service advertises an unauthenticated debug interface (`shadow-admin-portal`).

#### 2. Terminate the Rogue Process
Identify and stop the rogue listener process:
```powershell
# Identify the process listening on port 8888
$rogueConn = Get-NetTCPConnection -LocalPort 8888 -State Listen -ErrorAction SilentlyContinue

if ($rogueConn) {
    $procId = $rogueConn.OwningProcess
    $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
    Write-Host "[*] Terminating rogue process: $($proc.ProcessName) (PID: $procId)..." -ForegroundColor Yellow
    Stop-Process -Id $procId -Force
    Start-Sleep -Seconds 1
}

# Stop background listener job if running
Get-Job -Name "OZTP-Shadow-Listener" -ErrorAction SilentlyContinue | Stop-Job -PassThru | Remove-Job -Force
```

#### 3. Remove Permissive Rules & Enforce Defense-in-Depth Block Rule
Remove any pre-existing permissive firewall rule and create an explicit block rule for port 8888:
```powershell
# Remove overly permissive staging rule
Remove-NetFirewallRule -DisplayName "Shadow-Service-Wide-Open" -ErrorAction SilentlyContinue

# Create explicit inbound block rule
$blockRuleName = "OZTP-Block-Rogue-8888"
if (-not (Get-NetFirewallRule -Name $blockRuleName -ErrorAction SilentlyContinue)) {
    New-NetFirewallRule `
        -Name $blockRuleName `
        -DisplayName "OZTP Block Rogue Port 8888" `
        -Description "Explicitly block unauthorized rogue shadow service on TCP 8888" `
        -Direction Inbound `
        -Protocol TCP `
        -LocalPort 8888 `
        -Action Block `
        -Profile Any `
        -Enabled True
    Write-Host "[+] Created explicit block rule for port 8888." -ForegroundColor Green
}
```

#### 4. Confirm Port 8888 is Closed
```powershell
$closedCheck = Get-NetTCPConnection -LocalPort 8888 -ErrorAction SilentlyContinue
if (-not $closedCheck) {
    Write-Host "[+] Confirmed: TCP port 8888 is closed and no longer listening." -ForegroundColor Green
} else {
    Write-Warning "Port 8888 is still active! Please terminate the process."
}
```
*Why note (Least Privilege):* Eliminating unauthorized services at both the process layer and packet-filtering layer implements defense-in-depth, preventing dormant scripts or scheduled tasks from exposing ports.

---

### Task 5: Microsegment Internal Service to Localhost (10 mins)

Port 9443 hosts an internal service that was previously exposed to all network interfaces (`0.0.0.0:9443`). To implement host-based microsegmentation, this service must only accept traffic from the local machine (`127.0.0.1`), blocking any access from external hosts on the subnet.

#### 1. Remove Any Unsegmented Staging Rules
```powershell
Remove-NetFirewallRule -DisplayName "Internal-Service-Unsegmented" -ErrorAction SilentlyContinue
```

#### 2. Create Scoped Loopback-Only Inbound Rule
Using the `NetSecurity` module, create an inbound firewall rule that restricts traffic for port 9443 strictly to `127.0.0.1`:
```powershell
$microRuleName = "OZTP-Internal-Service-Loopback"

if (-not (Get-NetFirewallRule -Name $microRuleName -ErrorAction SilentlyContinue)) {
    New-NetFirewallRule `
        -Name $microRuleName `
        -DisplayName "OZTP Internal Service (Loopback Only)" `
        -Description "Microsegment internal service on TCP 9443 strictly to loopback (127.0.0.1)" `
        -Direction Inbound `
        -Protocol TCP `
        -LocalPort 9443 `
        -RemoteAddress "127.0.0.1" `
        -Action Allow `
        -Profile Any `
        -Enabled True
    Write-Host "[+] Microsegmentation rule created: Port 9443 restricted to 127.0.0.1." -ForegroundColor Green
} else {
    Set-NetFirewallRule -Name $microRuleName -RemoteAddress "127.0.0.1" -Action Allow -Enabled True
    Write-Host "[=] Microsegmentation rule updated." -ForegroundColor Green
}
```

#### 3. Verify Address Filter Scoping
Verify that the firewall rule correctly scopes the remote address to `127.0.0.1`:
```powershell
Get-NetFirewallRule -Name $microRuleName | Get-NetFirewallAddressFilter | Select-Object LocalAddress, RemoteAddress
```
*Expected Output:*
```text
LocalAddress RemoteAddress
------------ -------------
Any          127.0.0.1
```
*Why note (Least Privilege):* Microsegmentation restricts inter-process communication strictly to authorized local callers (`127.0.0.1`), enforcing Zero Trust even when an adversary controls an adjacent VM on the same VPC subnet.

---

### Task 6: Enable Host Firewall Security Event Logging (5 mins)

Zero Trust requires continuous auditability. Without drop logging, security operations teams cannot detect port scanning, reconnaissance probes, or policy violations.

#### 1. Enable Drop Logging Across All Profiles
Configure Windows Defender Firewall to log all dropped (blocked) packets to the standard security log path:
```powershell
$logPath = "%systemroot%\system32\LogFiles\Firewall\pfirewall.log"

Set-NetFirewallProfile -Profile Domain, Private, Public `
    -LogFileName $logPath `
    -LogMaxSizeKilobytes 16384 `
    -LogBlocked True `
    -LogAllowed False

Write-Host "[+] Firewall logging enabled: Blocked packets will be logged to $logPath." -ForegroundColor Green
```

#### 2. Verify Logging Configuration
```powershell
Get-NetFirewallProfile | Select-Object Name, LogFileName, LogBlocked, LogMaxSizeKilobytes
```
*Expected Output:*
```text
Name    LogFileName                                         LogBlocked LogMaxSizeKilobytes
----    -----------                                         ---------- -------------------
Domain  %systemroot%\system32\LogFiles\Firewall\pfirewall.log       True               16384
Private %systemroot%\system32\LogFiles\Firewall\pfirewall.log       True               16384
Public  %systemroot%\system32\LogFiles\Firewall\pfirewall.log       True               16384
```
*Why note (Least Privilege):* Native kernel-level packet drop logging provides SIEM-ready audit telemetry without relying on heavy third-party telemetry agents running with standing `NT AUTHORITY\SYSTEM` privileges.

---

### Task 7: Document Reconciled Asset & Firewall Inventory (5 mins)

In a mature Zero Trust architecture, socket discovery and firewall state continuously reconcile into a standardized machine-readable inventory artifact.

#### 1. Generate Reconciled Inventory Artifact
Create `C:\oztp\discovered-assets.json` documenting the verified posture of your host:
```powershell
$inventory = [ordered]@{
    inventory_version        = "1.0"
    scanned_host             = "127.0.0.1"
    audit_timestamp          = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
    firewall_default_inbound = "Block"
    firewall_logging_enabled = $true
    services                 = @(
        [ordered]@{
            name            = "sshd"
            port            = 22
            protocol        = "tcp"
            binding         = "0.0.0.0"
            status          = "active"
            firewall_policy = "allowed_inbound"
            description     = "Administrative OpenSSH access explicitly permitted under default-block posture."
        },
        [ordered]@{
            name            = "internal-service"
            port            = 9443
            protocol        = "tcp"
            binding         = "127.0.0.1"
            status          = "active"
            firewall_policy = "microsegmented_loopback"
            description     = "Internal service endpoint microsegmented strictly to loopback (127.0.0.1)."
        }
    )
}

$inventoryPath = "C:\oztp\discovered-assets.json"
$inventory | ConvertTo-Json -Depth 5 | Set-Content -Path $inventoryPath -Encoding UTF8 -Force
Write-Host "[+] Reconciled inventory successfully written to $inventoryPath." -ForegroundColor Green
```

#### 2. Set Read Permissions
Ensure the file has clean permissions readable by the grader:
```powershell
& icacls.exe $inventoryPath /grant "BUILTIN\Users:(R)" | Out-Null
```
*Why note (Least Privilege):* Cryptographically valid, continuously updated asset registries eliminate visibility blind spots, enabling security baselines to detect rogue services automatically.

---

## 5. Verification / Proof of Work

### Manual Verification Checks
Run the following PowerShell commands to verify your configuration before running the automated grader:

```powershell
# 1. Verify firewall default-inbound action is Block across all profiles
(Get-NetFirewallProfile).DefaultInboundAction

# 2. Verify OpenSSH management rule is active
Get-NetFirewallRule -Name "OZTP-OpenSSH-In-TCP" | Select-Object Name, Enabled, Action, Direction

# 3. Verify rogue port 8888 is not listening
Get-NetTCPConnection -LocalPort 8888 -ErrorAction SilentlyContinue

# 4. Verify internal service loopback microsegmentation rule
Get-NetFirewallRule -Name "OZTP-Internal-Service-Loopback" | Get-NetFirewallAddressFilter | Select-Object RemoteAddress

# 5. Verify firewall drop logging is enabled
(Get-NetFirewallProfile).LogBlocked

# 6. Verify inventory artifact content
Get-Content -Path "C:\oztp\discovered-assets.json" | ConvertFrom-Json | Select-Object -ExpandProperty services
```

*Expected Terminal Output:*
```text
Block
Block
Block

Name                 Enabled Action Direction
----                 ------- ------ ---------
OZTP-OpenSSH-In-TCP     True  Allow   Inbound

RemoteAddress
-------------
127.0.0.1

True
True
True

name             port protocol binding   status firewall_policy
----             ---- -------- -------   ------ ---------------
sshd               22 tcp      0.0.0.0   active allowed_inbound
internal-service 9443 tcp      127.0.0.1 active microsegmented_loopback
```

---

### Automated Lab Grading

Run the automated verification script to grade your implementation against the official Zero Trust checks:

```powershell
# Run the local grader
powershell.exe -File C:\oztp\verify.ps1
```

To display raw JSON formatted for LMS or orchestrator ingestion:
```powershell
powershell.exe -File C:\oztp\verify.ps1 -Json
```

Once all checks report `[ PASS ]` with a score of 100%, submit your completion receipt to the Absolute Zero Academy orchestrator:

```powershell
# Submit grade for official completion token
powershell.exe -File C:\oztp\verify.ps1 -Submit
```

*Expected Verification Output:*
```text
======================================================================
  OPEN ZERO TRUST PROJECT (OZTP) - ABSOLUTE ZERO ACADEMY
  VERIFICATION: Host-Based Firewall & Microsegmentation (az-win-02-firewall)
======================================================================
  Student ID   : student-user
  Instance     : oztp-win-vm
  Timestamp    : 2026-12-21T18:00:00Z
----------------------------------------------------------------------
  [ PASS ] Default-Block Inbound Enforced across Profiles
           Domain, Private, and Public profiles enforce DefaultInboundAction = Block.
  [ PASS ] Administrative Remote Access Preserved
           Inbound rule permits OpenSSH (TCP 22) or WinRM under default-block posture.
  [ PASS ] Rogue Shadow IT Decommissioned & Port 8888 Closed
           TCP port 8888 is closed and blocked; rogue process terminated.
  [ PASS ] Internal Sensitive Service Microsegmented
           Inbound rule restricts TCP port 9443 strictly to 127.0.0.1.
  [ PASS ] Firewall Drop Logging Enabled
           Windows Defender Firewall logs blocked connections to pfirewall.log.
  [ PASS ] Asset & Firewall Inventory Reconciled
           C:\oztp\discovered-assets.json documents verified services and firewall policies.
----------------------------------------------------------------------
  RESULT: PASSED (Score: 100%)
  All Zero Trust host-based firewall and microsegmentation controls verified.
  Verification Token: OZTP-WFW-XXXXXXXXXXXX
======================================================================
```

---

## 6. Verification Checklist & Control Alignment

| Check # | Verification Check | Expected Posture | Standards Alignment |
| :---: | :--- | :--- | :--- |
| **1** | Default-Block Inbound Policy | `DefaultInboundAction = Block` across `Domain`, `Private`, `Public` profiles | NIST SP 800-207 §3.1, CIS Windows Server Benchmark §9.1 |
| **2** | Admin Remote Access Preserved | Explicit allow rule for OpenSSH (TCP 22) or WinRM (TCP 5985/5986) | CISA ZTMM v2 (Network), NIST SP 800-53 AC-17 |
| **3** | Rogue Shadow IT Decommissioned | Port 8888 closed (not listening) and blocked in firewall | OZTP Control #2, CIS Benchmark §2.2 |
| **4** | Internal Service Microsegmented | TCP 9443 rule scoped strictly to `127.0.0.1` (`RemoteAddress = 127.0.0.1`) | CISA ZTMM v2 (Microsegmentation), DISA Windows STIG |
| **5** | Firewall Drop Logging Enabled | `LogBlocked = True` across profiles writing to `pfirewall.log` | NIST SP 800-53 AU-2/AU-12, PCI DSS v4 §1.4 |
| **6** | Reconciled Inventory Artifact | `C:\oztp\discovered-assets.json` populated with active services and firewall policies | NIST SP 800-207 §2.1 (Continuous Diagnostics & Mitigation) |

---

## 7. Cleanup / Rollback

In production and lab environments alike, operational safety mandates the ability to cleanly roll back network security configurations to a known-good baseline.

### Automated Rollback Script
A pre-staged rollback script is available at `C:\oztp\rollback.ps1`. Running this script resets firewall rules to the golden image baseline:
```powershell
powershell.exe -File C:\oztp\rollback.ps1
```

### Manual PowerShell Rollback Steps
If performing a manual teardown:

1. **Remove Custom Firewall Rules:**
   ```powershell
   Remove-NetFirewallRule -Name "OZTP-OpenSSH-In-TCP" -ErrorAction SilentlyContinue
   Remove-NetFirewallRule -Name "OZTP-Block-Rogue-8888" -ErrorAction SilentlyContinue
   Remove-NetFirewallRule -Name "OZTP-Internal-Service-Loopback" -ErrorAction SilentlyContinue
   ```

2. **Restore Default Inbound Policy:**
   ```powershell
   Set-NetFirewallProfile -Profile Domain, Private, Public `
       -DefaultInboundAction Allow `
       -LogBlocked False
   ```

3. **Re-activate Staging Services (Optional):**
   ```powershell
   # Restart the baseline staging listeners if repeating the lab
   powershell.exe -File C:\oztp\setup.ps1
   ```

4. **Revert to Golden Image Snapshot:**
   In cloud environments, you can discard all host-level changes by reverting the VM disk to snapshot `golden-core-baseline-v1` via the GCP Console or CLI:
   ```bash
   # Example cloud rollback command (run from administrative workstation)
   gcloud compute instances restore-from-snapshot oztp-win-vm --snapshot=golden-core-baseline-v1 --zone=us-central1-a
   ```

*Why note (Privilege Austerity & Safety):* The ability to deterministically revert firewall changes without external support guarantees operational resilience and prevents configuration drift across enterprise server fleets.

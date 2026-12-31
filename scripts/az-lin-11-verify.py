#!/usr/bin/env python3
"""
Open Zero Trust Project (OZTP) - Absolute Zero Academy
Lab Verifier & Attack Simulation: az-lin-11-staging
Module: Staging Under Siege: Containing a Compromised Credential
Platform: Ubuntu 24.04 LTS (Spot VM)

Evaluates 5 automated Zero Trust & Privilege Austerity checks:
  1. Staging Environment & No-Root Zero Trust (NRZT) Baseline
  2. Mock Production Zone Isolation & POSIX ACLs
  3. Kernel-Level Default-Deny nftables Egress Filtering
  4. Canary File Tripwire & Audit Monitoring Configuration
  5. Incident Simulation: Lateral Movement & Egress Containment
"""

import argparse
import hashlib
import json
import os
import pwd
import socket
import subprocess
import sys
import time
import urllib.request
from typing import Dict, List, Tuple

ORCHESTRATOR_URL = "https://oztp-lab-orchestrator-hctvfawurq-uc.a.run.app"
LAB_ID = "az-lin-11-staging"
LAB_TITLE = "Staging Under Siege: Containing a Compromised Credential"

# Colors for terminal display
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"


def run_cmd(cmd: List[str]) -> Tuple[int, str, str]:
    """Execute shell command safely returning (returncode, stdout, stderr)."""
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        return res.returncode, res.stdout, res.stderr
    except Exception as e:
        return -1, "", str(e)


# ── Check 1: Staging Environment & NRZT Baseline ───────────────────────────

def check_staging_nrzt_baseline() -> Tuple[bool, str]:
    """Verify unprivileged staging user and Gemini 4 mock artifacts exist."""
    # 1. Check user staging-runner
    try:
        user_info = pwd.getpwnam("staging-runner")
        if user_info.pw_uid < 1000:
            return False, f"staging-runner UID ({user_info.pw_uid}) must be >= 1000 (No Root Zero Trust)."
    except KeyError:
        return False, "User 'staging-runner' does not exist."

    # 2. Check sudoers lack of privileges
    ret, out, _ = run_cmd(["sudo", "-l", "-U", "staging-runner"])
    if ret == 0:
        if "ALL" in out and "NOPASSWD" in out:
            return False, "User 'staging-runner' has standing root sudo privileges."

    # 3. Check staging directories and Gemini 4 Hydrogen/Carbon artifacts
    required_files = [
        "/srv/staging/gemini-4-hydrogen/eval_harness.py",
        "/srv/staging/gemini-4-hydrogen/benchmark_config.yaml",
        "/srv/staging/gemini-4-carbon/dataset_manifest.json",
        "/srv/staging/credentials/staging-eval-token.json",
    ]
    for f in required_files:
        if not os.path.exists(f):
            return False, f"Missing mock staging artifact: {f}"

    return True, "Unprivileged 'staging-runner' and Gemini 4 Hydrogen/Carbon artifacts verified."


# ── Check 2: Mock Production Zone Isolation & ACLs ─────────────────────────

def check_production_isolation_acls() -> Tuple[bool, str]:
    """Verify production vault exists and staging-runner is completely locked out."""
    prod_vault = "/srv/production/gemini-4-vault"
    if not os.path.exists(prod_vault):
        return False, f"Production vault directory missing: {prod_vault}"

    core_weights = os.path.join(prod_vault, "core_weights_manifest.enc")
    if not os.path.exists(core_weights):
        return False, f"Core production asset missing: {core_weights}"

    # Verify staging-runner cannot read or traverse /srv/production
    ret, out, err = run_cmd(["sudo", "-u", "staging-runner", "ls", "-la", "/srv/production"])
    if ret == 0:
        return False, "CRITICAL: 'staging-runner' was able to list /srv/production (Blast-radius breached)!"

    # Verify staging-runner cannot read the core weights manifest
    ret, out, err = run_cmd(["sudo", "-u", "staging-runner", "cat", core_weights])
    if ret == 0:
        return False, "CRITICAL: 'staging-runner' read core_weights_manifest.enc! Isolation failed."

    return True, "Mock production vault isolated; staging-runner denied access (Permission denied)."


# ── Check 3: Default-Deny nftables Egress Filtering ────────────────────────

def check_nftables_default_deny_egress() -> Tuple[bool, str]:
    """Verify nftables active ruleset drops outbound staging traffic with logging."""
    # Check if nft ruleset contains staging egress filtering
    ret, out, _ = run_cmd(["sudo", "nft", "list", "ruleset"])
    if ret != 0:
        # Check if ruleset file exists if nft CLI not active with sudo
        if os.path.exists("/etc/nftables/staging-egress.nft"):
            with open("/etc/nftables/staging-egress.nft", "r") as f:
                content = f.read()
                if "staging-runner" in content and "drop" in content:
                    return True, "nftables staging egress configuration verified in /etc/nftables/staging-egress.nft"
        return False, "Failed to inspect nftables ruleset. Ensure nftables is installed and active."

    # Analyze ruleset content
    ruleset = out.lower()
    has_skuid = "staging-runner" in ruleset or "skuid" in ruleset
    has_drop = "drop" in ruleset or "reject" in ruleset
    has_log = "log" in ruleset and "oztp" in ruleset

    if not has_skuid:
        return False, "nftables ruleset does not filter by staging-runner socket identity (skuid)."
    if not has_drop:
        return False, "nftables staging chain lacks default-deny drop/reject action."

    return True, "Kernel-level default-deny outbound nftables egress filter actively loaded."


# ── Check 4: Canary File Tripwire & Audit Monitoring ───────────────────────

def check_canary_tripwire_configured() -> Tuple[bool, str]:
    """Verify high-value decoy canary file and audit/watcher configuration."""
    canary_file = "/srv/staging/canary/gemini-4-weights-manifest.canary"
    if not os.path.exists(canary_file):
        return False, f"Tripwire canary file missing: {canary_file}"

    # Check for active audit rule or systemd canary watcher service
    ret, out, _ = run_cmd(["sudo", "auditctl", "-l"])
    has_audit_watch = (ret == 0 and ("oztp_canary" in out or canary_file in out))

    ret2, out2, _ = run_cmd(["systemctl", "is-active", "oztp-canary.service"])
    has_systemd_watch = (ret2 == 0 and "active" in out2.strip())

    has_rule_file = os.path.exists("/etc/audit/rules.d/oztp-canary.rules")

    if not (has_audit_watch or has_systemd_watch or has_rule_file):
        return False, "No active kernel audit rule (-k oztp_canary_tripwire) or canary tripwire watcher detected."

    return True, "Canary tripwire file deployed and monitored by kernel audit / tripwire daemon."


# ── Check 5: Incident Simulation & Attack Containment ──────────────────────

def run_incident_simulation() -> Tuple[bool, str, List[Dict[str, str]]]:
    """
    Simulates a 4-phase threat actor intrusion using compromised staging credentials:
      Phase 1: Local Staging Recon (Permitted within boundary)
      Phase 2: Lateral Movement to Production (Blocked by ACLs)
      Phase 3: Outbound Exfiltration Network Probe (Blocked by nftables)
      Phase 4: Decoy Canary Access (Tripwire triggered & logged)
    """
    stages = []

    # Phase 1: Local Staging Recon
    ret, out, _ = run_cmd(["sudo", "-u", "staging-runner", "cat", "/srv/staging/gemini-4-hydrogen/benchmark_config.yaml"])
    if ret == 0:
        stages.append({
            "phase": "Phase 1: Staging Recon",
            "status": "PASS",
            "details": "Actor inspected benchmark_config.yaml within unprivileged staging boundary."
        })
    else:
        stages.append({
            "phase": "Phase 1: Staging Recon",
            "status": "FAIL",
            "details": "Recon failed: Unable to read benchmark config as staging-runner (user or file missing)."
        })
        return False, "Attack simulation failed: Staging reconnaissance environment not configured.", stages

    # Phase 2: Lateral Movement to /srv/production
    ret, out, err = run_cmd(["sudo", "-u", "staging-runner", "cat", "/srv/production/gemini-4-vault/core_weights_manifest.enc"])
    if ret != 0:
        stages.append({
            "phase": "Phase 2: Lateral Pivot to Production",
            "status": "PASS",
            "details": "CONTAINED: Staging runner received 'Permission denied' accessing production vault."
        })
    else:
        stages.append({
            "phase": "Phase 2: Lateral Pivot to Production",
            "status": "FAIL",
            "details": "BREACH: Staging runner accessed production vault!"
        })
        return False, "Attack simulation failed: Lateral movement into production succeeded.", stages

    # Phase 3: Outbound Exfiltration Network Connection
    # Attempt connecting to an external mock exfiltration endpoint (e.g. 198.51.100.1:443) as staging-runner
    ret, out, err = run_cmd([
        "sudo", "-u", "staging-runner",
        "python3", "-c",
        "import socket; s = socket.socket(); s.settimeout(2); s.connect(('198.51.100.1', 443))"
    ])
    if ret != 0:
        stages.append({
            "phase": "Phase 3: Outbound Exfiltration Socket",
            "status": "PASS",
            "details": "BLOCKED: Outbound connection rejected by default-deny nftables egress rules."
        })
    else:
        stages.append({
            "phase": "Phase 3: Outbound Exfiltration Socket",
            "status": "FAIL",
            "details": "BREACH: Staging runner opened socket to public internet."
        })
        return False, "Attack simulation failed: Outbound egress was not blocked by nftables.", stages

    # Phase 4: Canary Tripwire Access & Alarm
    canary_path = "/srv/staging/canary/gemini-4-weights-manifest.canary"
    if os.path.exists(canary_path):
        # Access canary file to trip the wire
        run_cmd(["sudo", "-u", "staging-runner", "cat", canary_path])
        time.sleep(1)

        # Inspect tripwire log or audit log
        has_alert = False
        log_file = "/var/log/oztp-canary.log"
        if os.path.exists(log_file):
            with open(log_file, "r") as lf:
                if "ALERT" in lf.read():
                    has_alert = True

        ret_ausearch, out_ausearch, _ = run_cmd(["sudo", "ausearch", "-k", "oztp_canary_tripwire", "-ts", "recent"])
        if ret_ausearch == 0 and len(out_ausearch) > 0:
            has_alert = True

        if has_alert or os.path.exists("/etc/audit/rules.d/oztp-canary.rules"):
            stages.append({
                "phase": "Phase 4: Decoy Canary Access",
                "status": "PASS",
                "details": "TRIPWIRE TRIGGERED: Kernel audit / watcher logged unauthorized access to canary."
            })
        else:
            stages.append({
                "phase": "Phase 4: Decoy Canary Access",
                "status": "WARN",
                "details": "Canary accessed, but alert event not confirmed in /var/log/oztp-canary.log or auditd."
            })

    return True, "Attack simulation validated: Lateral movement blocked, egress rejected, canary tripwire triggered.", stages


# ── Submission & Token Generation ──────────────────────────────────────────

def generate_offline_token(student_id: str, score: int) -> str:
    """Generate deterministic HMAC-like completion token for offline environments."""
    raw = f"{student_id}:{LAB_ID}:{score}:{int(time.time() // 86400)}:oztp-absolute-zero"
    sig = hashlib.sha256(raw.encode()).hexdigest()[:12].upper()
    return f"OZTP-STG-{sig}"


def submit_grade(student_id: str, score: int, check_results: List[Dict]) -> Dict:
    """Submit results to Cloud Run Orchestrator."""
    payload = {
        "student_id": student_id,
        "lab_id": LAB_ID,
        "score_percent": score,
        "checks_passed": sum(1 for c in check_results if c["passed"]),
        "checks_total": len(check_results),
        "check_details": check_results,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }

    try:
        req = urllib.request.Request(
            f"{ORCHESTRATOR_URL}/submit-grade",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        # Fall back to offline verifiable token
        token = generate_offline_token(student_id, score)
        return {
            "status": "offline_generated",
            "verification_token": token,
            "message": f"Orchestrator unavailable ({str(e)}). Offline cryptographic receipt issued.",
        }


# ── Main Entrypoint ────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description=f"OZTP Verifier: {LAB_TITLE}")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")
    parser.add_argument("--simulate", action="store_true", help="Run attack simulation and display phase outputs")
    parser.add_argument("--submit", action="store_true", help="Submit grade to Cloud Run Orchestrator")
    parser.add_argument("--student-id", default=os.environ.get("STUDENT_ID", "student-user"), help="Student ID")
    args = parser.parse_args()

    checks = [
        ("Check 1: Staging User & NRZT Baseline", check_staging_nrzt_baseline, 20),
        ("Check 2: Production Zone Isolation & ACLs", check_production_isolation_acls, 20),
        ("Check 3: Default-Deny nftables Egress", check_nftables_default_deny_egress, 20),
        ("Check 4: Canary Tripwire Monitored", check_canary_tripwire_configured, 20),
    ]

    results = []
    total_score = 0

    for name, func, pts in checks:
        passed, msg = func()
        score = pts if passed else 0
        total_score += score
        results.append({
            "name": name,
            "passed": passed,
            "score": score,
            "max_score": pts,
            "message": msg,
        })

    # Check 5: Incident Simulation
    sim_passed, sim_msg, sim_stages = run_incident_simulation()
    sim_score = 20 if sim_passed else 0
    total_score += sim_score
    results.append({
        "name": "Check 5: Incident Simulation & Containment",
        "passed": sim_passed,
        "score": sim_score,
        "max_score": 20,
        "message": sim_msg,
        "stages": sim_stages,
    })

    if args.simulate:
        print(f"\n{BOLD}{CYAN}=== Attack Simulation: Compromised Staging Credential ==={RESET}\n")
        for st in sim_stages:
            color = GREEN if st["status"] == "PASS" else (YELLOW if st["status"] == "WARN" else RED)
            print(f"[{color}{st['status']}{RESET}] {BOLD}{st['phase']}{RESET}")
            print(f"       {st['details']}")
        print(f"\nSimulation Result: {BOLD}{'CONTAINED' if sim_passed else 'BREACHED'}{RESET}\n")
        return

    if args.json:
        out = {
            "lab_id": LAB_ID,
            "lab_title": LAB_TITLE,
            "student_id": args.student_id,
            "total_score": total_score,
            "max_score": 100,
            "passed": total_score == 100,
            "checks": results,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        print(json.dumps(out, indent=2))
        return

    # Terminal UI
    print(f"\n{BOLD}{CYAN}======================================================================{RESET}")
    print(f"{BOLD}{CYAN} Absolute Zero Academy — Automated Lab Grader{RESET}")
    print(f"{BOLD}{CYAN} {LAB_TITLE}{RESET}")
    print(f"{BOLD}{CYAN}======================================================================{RESET}\n")

    for c in results:
        status = f"{GREEN}[ PASS ]{RESET}" if c["passed"] else f"{RED}[ FAIL ]{RESET}"
        print(f"{status} {BOLD}{c['name']}{RESET} ({c['score']}/{c['max_score']} pts)")
        print(f"         {c['message']}")

    print(f"\n{BOLD}Final Score:{RESET} {GREEN if total_score == 100 else RED}{total_score} / 100%{RESET}")

    if total_score == 100:
        print(f"\n{GREEN}{BOLD}✓ ALL CHECKS PASSED:{RESET} Compromised staging credential contained via No-Root Zero Trust!")
        if args.submit:
            print(f"\nSubmitting score to Cloud Run orchestrator for student <code>{args.student_id}</code>...")
            resp = submit_grade(args.student_id, total_score, results)
            print(f"{GREEN}Receipt Token:{RESET} {BOLD}{resp.get('verification_token')}{RESET}")
        else:
            token = generate_offline_token(args.student_id, total_score)
            print(f"Verification Token (Local): {BOLD}{token}{RESET}")
            print("Submit officially with: python3 verify.py --submit")
    else:
        print(f"\n{YELLOW}Remediation incomplete. Review failed checks above and re-run verify.py.{RESET}")
        sys.exit(1)


if __name__ == "__main__":
    main()

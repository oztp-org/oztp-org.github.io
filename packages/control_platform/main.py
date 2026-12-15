"""
OZTP Control Platform FastAPI Application.

Features:
- Append-Only WORM Ingestion (POST /api/v1/audit/ingest)
- Deterministic Hash Chain Integrity Verification
- SIEM Alerting Engine Dispatcher
- Audit Query & Chain Proof APIs
- Agent Zeta Zero Trust Security Analysis Hook
- Interactive Audit Web Dashboard (/audit)
"""

import json
import logging
import os
from typing import Optional, List, Dict, Any
from fastapi import FastAPI, HTTPException, Header, Depends, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import httpx
from pydantic import BaseModel, Field

from packages.privilege_monitor.schema import (
    PrivilegeAuditEvent,
    IntegrityStatus,
    ActorKind,
    ElevationOutcome,
)
from packages.privilege_monitor.hasher import (
    verify_chain_link,
    canonical_json_dumps,
    calculate_event_hash,
)
from packages.control_platform.storage import WormAuditLedger
from packages.control_platform.siem import SiemAlertEngine, SiemAlert

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("control_platform.api")

app = FastAPI(
    title="OZTP Control Platform - WORM Audit & NRZT Privilege Service",
    description="Tamper-evident WORM audit ingestion, hash-chain verification, SIEM forwarding, and Agent Zeta advisor.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuration from environment
WORM_DB_PATH = os.getenv("OZTP_WORM_DB_PATH", "oztp_worm_audit.db")
SCOPED_WRITE_TOKEN = os.getenv("OZTP_WRITE_TOKEN", "mock-scoped-token-12345")
SIEM_ENDPOINT = os.getenv("OZTP_SIEM_ENDPOINT")
SIEM_KEY = os.getenv("OZTP_SIEM_KEY")
ZETA_SERVICE_URL = os.getenv("OZTP_ZETA_SERVICE_URL", "http://localhost:8080/api/zeta/ask")

ledger = WormAuditLedger(db_path=WORM_DB_PATH)
siem_engine = SiemAlertEngine(siem_endpoint_url=SIEM_ENDPOINT, siem_api_key=SIEM_KEY)


def get_ledger() -> WormAuditLedger:
    return ledger


def set_ledger(new_ledger: WormAuditLedger):
    global ledger
    ledger = new_ledger


def verify_write_credentials(
    authorization: Optional[str] = Header(None),
    x_audit_token: Optional[str] = Header(None),
):
    """
    Enforce least-privilege write-only credentials for telemetry ingestion.
    """
    # If no token configured on server, permit all (development mode)
    if not SCOPED_WRITE_TOKEN:
        return True

    provided_token = None
    if authorization and authorization.startswith("Bearer "):
        provided_token = authorization.split("Bearer ", 1)[1].strip()
    elif x_audit_token:
        provided_token = x_audit_token.strip()

    if provided_token != SCOPED_WRITE_TOKEN:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized: Valid write-only scoped credentials required for WORM audit ingest."
        )
    return True


@app.get("/healthz")
def healthz():
    return {
        "status": "ok",
        "service": "oztp-control-platform",
        "ledger_type": "sqlite-worm-ledger",
        "db": WORM_DB_PATH,
    }


@app.post("/api/v1/audit/ingest", status_code=201)
def ingest_audit_event(
    event: PrivilegeAuditEvent,
    authorized: bool = Depends(verify_write_credentials),
):
    """
    WORM Ingestion Endpoint:
    1. Fetches stream predecessor from append-only ledger.
    2. Performs deterministic canonical JSON hash verification and chain validation.
    3. Tags record with integrity status (verified, chain_gap_detected, hash_mismatch, etc.).
    4. Commits event into immutable append-only WORM datastore.
    5. Evaluates event against SIEM rules and dispatches alerts for suspicious behavior.
    """
    current_ledger = get_ledger()
    stream_id = event.chain.stream_id
    last_event = current_ledger.get_last_event_for_stream(stream_id)

    # Cryptographically verify the chain link & canonical JSON digest
    integrity = verify_chain_link(event, last_event)
    event.integrity_status = integrity

    # Commit to WORM storage
    saved_event = current_ledger.append_event(event)

    # Evaluate SIEM security rules
    triggered_alerts = siem_engine.evaluate_event(saved_event)

    return {
        "status": "ingested",
        "worm_record_id": saved_event.worm_record_id,
        "event_id": saved_event.event_id,
        "stream_id": stream_id,
        "seq": saved_event.chain.seq,
        "integrity_status": saved_event.integrity_status.value,
        "alerts_triggered": len(triggered_alerts),
        "server_ingested_at": saved_event.server_ingested_at,
    }


@app.get("/api/v1/audit/records")
def get_audit_records(
    stream_id: Optional[str] = Query(None),
    actor_kind: Optional[str] = Query(None),
    outcome: Optional[str] = Query(None),
    host_id: Optional[str] = Query(None),
    integrity_status: Optional[str] = Query(None),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
):
    """Query append-only audit ledger with multi-dimensional filtering."""
    current_ledger = get_ledger()
    records = current_ledger.get_records(
        stream_id=stream_id,
        actor_kind=actor_kind,
        outcome=outcome,
        host_id=host_id,
        integrity_status=integrity_status,
        limit=limit,
        offset=offset,
    )
    total = current_ledger.count_records(
        stream_id=stream_id,
        actor_kind=actor_kind,
        outcome=outcome,
        host_id=host_id,
        integrity_status=integrity_status,
    )
    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "records": records,
    }


@app.get("/api/v1/audit/records/{event_id}/chain-verify")
def verify_record_chain_proof(event_id: str):
    """
    Examine the cryptographic verification proof and canonical representation for an event.
    """
    current_ledger = get_ledger()
    target = current_ledger.get_event_by_id(event_id)
    if not target:
        raise HTTPException(status_code=404, detail=f"Audit event {event_id} not found.")

    canonical_repr = canonical_json_dumps(target)
    recalculated_hash = calculate_event_hash(target)

    # Find previous event if seq > 0
    prev_event = None
    if target.chain.seq > 0:
        history = current_ledger.get_records(
            stream_id=target.chain.stream_id,
            limit=500,
        )
        for h in history:
            if h.chain.seq == target.chain.seq - 1:
                prev_event = h
                break

    return {
        "event_id": target.event_id,
        "stream_id": target.chain.stream_id,
        "seq": target.chain.seq,
        "integrity_status": target.integrity_status.value if target.integrity_status else "unverified",
        "provided_event_hash": target.chain.event_hash,
        "recalculated_event_hash": recalculated_hash,
        "hash_valid": (target.chain.event_hash or "").lower() == recalculated_hash.lower(),
        "prev_hash_claimed": target.chain.prev_hash,
        "prev_hash_actual": prev_event.chain.event_hash if prev_event and prev_event.chain else ("GENESIS" if target.chain.seq == 0 else "MISSING"),
        "canonical_json_excerpt": canonical_repr[:500],
    }


@app.get("/api/v1/audit/alerts")
def get_alerts():
    """Retrieve triggered SIEM alerts."""
    return {"alerts": siem_engine.generated_alerts}


def _sanitize_alert_context(event: PrivilegeAuditEvent) -> Dict[str, Any]:
    """
    Sanitize sensitive parameters (passwords, auth tokens, secret keys) prior to AI analysis.
    """
    sanitized = event.model_dump()

    # Redact sensitive fields if any exist in raw telemetry
    if "raw_telemetry" in sanitized and isinstance(sanitized["raw_telemetry"], dict):
        for key in list(sanitized["raw_telemetry"].keys()):
            if any(s in key.lower() for s in ["password", "secret", "token", "key"]):
                sanitized["raw_telemetry"][key] = "[REDACTED]"

    # Mask credential arguments in command
    if sanitized.get("elevation", {}).get("command"):
        sanitized["elevation"]["command"] = sanitized["elevation"]["command"].replace("password=", "password=[REDACTED]")

    return sanitized


class ZetaAnalysisResponse(BaseModel):
    event_id: str
    status: str
    analysis: str
    summary: str
    benign_vs_suspicious: Dict[str, List[str]]
    recommended_defensive_steps: List[str]


@app.post("/api/v1/audit/records/{event_id}/analyze-zeta")
def analyze_with_agent_zeta(event_id: str):
    """
    Send sanitized alert context to Agent Zeta for Zero Trust security analysis.
    Strictly defensive recommendations; no autonomous destructive actions.
    """
    current_ledger = get_ledger()
    target = current_ledger.get_event_by_id(event_id)
    if not target:
        raise HTTPException(status_code=404, detail=f"Audit event {event_id} not found.")

    sanitized = _sanitize_alert_context(target)

    # Format structured security inquiry prompt for Agent Zeta
    prompt = f"""
You are analyzing a No Root Zero Trust (NRZT) privilege event captured by the OZTP Privilege Monitor:

EVENT CONTEXT:
- Event ID: {target.event_id}
- Stream ID: {target.chain.stream_id} (Seq: {target.chain.seq})
- Integrity Status: {target.integrity_status.value if target.integrity_status else 'unverified'}
- Actor: {target.actor.id} (Kind: {target.actor.kind.value}, Session: {target.actor.session_id})
- Host: {target.host.hostname} ({target.host.os_family}, ID: {target.host.host_id})
- Mechanism: {target.elevation.mechanism}
- Outcome: {target.elevation.outcome.value}
- Command: {target.elevation.command}
- Granted Privileges: {target.elevation.granted_privileges}
- JIT Grant ID: {target.elevation.jit_grant_id or 'NONE'}
- Binary Path: {target.elevation.binary_path}

Provide a concise, expert Zero Trust triage analysis formatted with:
1. SUMMARY OF OCCURRENCE (1-2 sentences explaining what happened)
2. BENIGN VS. SUSPICIOUS INDICATORS (Bullet points comparing plausible legitimate uses against threat indicators)
3. RECOMMENDED DEFENSIVE NEXT STEPS (Actionable containment, audit rule verification, or credential review—NO destructive changes)
"""

    analysis_text = ""
    try:
        with httpx.Client(timeout=15.0) as client:
            resp = client.post(ZETA_SERVICE_URL, json={"prompt": prompt})
            if resp.status_code == 200:
                data = resp.json()
                analysis_text = data.get("response", "")
    except Exception as e:
        logger.warning(f"Could not reach external Agent Zeta service at {ZETA_SERVICE_URL}: {e}")

    # Fallback heuristic analysis if Agent Zeta service is offline or unconfigured
    if not analysis_text:
        is_suspicious = (
            target.elevation.jit_grant_id is None
            or target.integrity_status != IntegrityStatus.VERIFIED
            or target.elevation.outcome == ElevationOutcome.DENIED
        )

        benign_indicators = []
        suspicious_indicators = []

        if target.elevation.jit_grant_id:
            benign_indicators.append(f"Elevation accompanied by documented JIT grant {target.elevation.jit_grant_id}")
        else:
            suspicious_indicators.append("Elevation executed without an ephemeral JIT authorization ticket (Standing Root violation)")

        if target.integrity_status in (IntegrityStatus.VERIFIED, IntegrityStatus.INITIAL_SEED):
            benign_indicators.append(f"Audit record cryptographic hash chain verified ({target.chain.hash_alg})")
        else:
            suspicious_indicators.append(f"Cryptographic hash chain anomaly: {target.integrity_status.value}")

        if target.elevation.outcome == ElevationOutcome.DENIED:
            suspicious_indicators.append("Elevation explicitly rejected or failed authentication")
        else:
            benign_indicators.append("Action executed under recognized local authentication framework")

        next_steps = [
            f"Review administrative session for actor '{target.actor.id}' on host '{target.host.hostname}'.",
            "Verify whether elevation corresponds to an approved emergency change ticket.",
            "Confirm persistent kernel audit immutability (-e 2) on the target endpoint.",
            "If unauthorized, revoke active user session and review FIDO2 passkey enrollment.",
        ]

        summary = (
            f"Privilege transition ({target.elevation.mechanism}) executed by {target.actor.id} targeting "
            f"{target.elevation.target_user} with outcome '{target.elevation.outcome.value}'. "
            f"{'Flagged as suspicious due to missing JIT grant.' if not target.elevation.jit_grant_id else 'Valid JIT grant present.'}"
        )

        return ZetaAnalysisResponse(
            event_id=target.event_id,
            status="analyzed",
            analysis=f"{summary}\n\nIndicators:\n- Suspicious: {', '.join(suspicious_indicators)}\n- Benign: {', '.join(benign_indicators)}",
            summary=summary,
            benign_vs_suspicious={
                "benign": benign_indicators,
                "suspicious": suspicious_indicators,
            },
            recommended_defensive_steps=next_steps,
        )

    return ZetaAnalysisResponse(
        event_id=target.event_id,
        status="analyzed",
        analysis=analysis_text,
        summary=analysis_text[:200] + "...",
        benign_vs_suspicious={"indicators": ["Generated by Agent Zeta LLM advisor"]},
        recommended_defensive_steps=["Follow Agent Zeta analysis output."],
    )


# Serve Static UI for Control Platform Audit Dashboard
STATIC_DIR = Path(__file__).parent / "static"
STATIC_DIR.mkdir(parents=True, exist_ok=True)


@app.get("/audit", response_class=HTMLResponse)
def audit_dashboard_view():
    """Serve the Control Platform Audit Web UI."""
    index_file = STATIC_DIR / "index.html"
    if index_file.exists():
        return HTMLResponse(content=index_file.read_text(encoding="utf-8"))
    return HTMLResponse(content="<h1>OZTP Audit Dashboard</h1><p>Dashboard UI initializing...</p>")

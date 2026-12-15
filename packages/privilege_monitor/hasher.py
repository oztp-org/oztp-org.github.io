"""
Deterministic Canonical JSON Serializer and SHA-256 Hash Chain Engine.

Grounded in:
- "NRZT Privilege Audit Monitor (Immutable Root/Admin Log)"
- RFC 8785 JSON Canonicalization principles:
  * Strict recursive key sorting.
  * No extraneous whitespace (',' and ':').
  * Strict UTF-8 normalization.
  * Consistent exclusion of mutable server-side and target hash fields.
"""

import hashlib
import json
from typing import Any, Dict, Union
from packages.privilege_monitor.schema import PrivilegeAuditEvent, IntegrityStatus

GENESIS_HASH = "0" * 64

# Server-side stamped and mutable fields excluded from deterministic canonical hash calculation
EXCLUDED_HASH_FIELDS = {
    "event_hash",
    "integrity_status",
    "server_ingested_at",
    "worm_record_id",
}


def _canonicalize_dict(obj: Any) -> Any:
    """
    Recursively normalize dictionaries and collections for canonical serialization.
    Strips excluded mutable fields at any level.
    """
    if isinstance(obj, dict):
        normalized = {}
        for k in sorted(obj.keys()):
            if k in EXCLUDED_HASH_FIELDS:
                continue
            normalized[str(k)] = _canonicalize_dict(obj[k])
        return normalized
    elif isinstance(obj, (list, tuple)):
        return [_canonicalize_dict(item) for item in obj]
    elif hasattr(obj, "value"):  # Handles Enums
        return obj.value
    elif obj is None or isinstance(obj, (str, int, float, bool)):
        return obj
    else:
        return str(obj)


def canonical_json_dumps(event_data: Union[PrivilegeAuditEvent, Dict[str, Any]]) -> str:
    """
    Produce a deterministic, compact canonical JSON string.
    Keys are strictly sorted, separators are minimal (',', ':'), no whitespace.
    """
    if isinstance(event_data, PrivilegeAuditEvent):
        raw_dict = event_data.model_dump()
    else:
        raw_dict = dict(event_data)

    normalized = _canonicalize_dict(raw_dict)
    # separators=(',', ':') eliminates trailing and intra-key whitespace
    return json.dumps(normalized, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def calculate_event_hash(event_data: Union[PrivilegeAuditEvent, Dict[str, Any]]) -> str:
    """
    Calculate the SHA-256 hash over the canonical JSON representation of the event.
    """
    canonical_repr = canonical_json_dumps(event_data)
    return hashlib.sha256(canonical_repr.encode("utf-8")).hexdigest()


def sign_event(event: PrivilegeAuditEvent) -> PrivilegeAuditEvent:
    """
    Compute and assign event_hash onto the event's chain metadata.
    """
    computed_hash = calculate_event_hash(event)
    event.chain.event_hash = computed_hash
    return event


def verify_event_hash(event: Union[PrivilegeAuditEvent, Dict[str, Any]]) -> bool:
    """
    Verify that the event's event_hash matches the recalculated SHA-256 canonical digest.
    """
    if isinstance(event, PrivilegeAuditEvent):
        provided_hash = event.chain.event_hash
    else:
        provided_hash = event.get("chain", {}).get("event_hash")

    if not provided_hash:
        return False

    expected_hash = calculate_event_hash(event)
    return provided_hash.lower() == expected_hash.lower()


def verify_chain_link(
    current_event: Union[PrivilegeAuditEvent, Dict[str, Any]],
    previous_event: Union[PrivilegeAuditEvent, Dict[str, Any], None],
) -> IntegrityStatus:
    """
    Verify both the internal event hash integrity and the cryptographic link to previous event.
    Returns the appropriate IntegrityStatus enum.
    """
    # 1. First, check internal hash integrity
    if not verify_event_hash(current_event):
        return IntegrityStatus.HASH_MISMATCH

    curr_dict = current_event.model_dump() if isinstance(current_event, PrivilegeAuditEvent) else current_event
    chain = curr_dict.get("chain", {})
    seq = chain.get("seq", 0)
    prev_hash = chain.get("prev_hash", "")

    # 2. Check genesis seed event
    if seq == 0:
        if prev_hash == GENESIS_HASH:
            return IntegrityStatus.INITIAL_SEED
        else:
            return IntegrityStatus.TAMPERED_HISTORY

    # 3. If seq > 0, we must have a previous event to compare against
    if previous_event is None:
        # A sequence > 0 arrived with no recorded predecessor in this stream
        return IntegrityStatus.CHAIN_GAP_DETECTED

    prev_dict = previous_event.model_dump() if isinstance(previous_event, PrivilegeAuditEvent) else previous_event
    prev_chain = prev_dict.get("chain", {})
    last_seq = prev_chain.get("seq", -1)
    last_event_hash = prev_chain.get("event_hash", "")

    # Check for sequence gap
    if seq != last_seq + 1:
        return IntegrityStatus.CHAIN_GAP_DETECTED

    # Check for hash chain continuity
    if prev_hash.lower() != last_event_hash.lower():
        return IntegrityStatus.TAMPERED_HISTORY

    return IntegrityStatus.VERIFIED

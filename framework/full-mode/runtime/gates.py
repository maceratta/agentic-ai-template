from __future__ import annotations

from typing import Dict, List, Tuple

PASS_SET = {"PASS"}
FAIL_SET = {"FAIL"}
BLOCK_SET = {"BLOCKED", "PENDING"}


def evaluate_gate(gate_name: str, required_roles: List[str], role_outputs: Dict[str, dict]) -> Tuple[str, List[str]]:
    details: List[str] = []
    statuses = {}
    for role in required_roles:
        out = role_outputs.get(role)
        if not out:
            statuses[role] = "PENDING"
            details.append(f"{role}: missing output")
        else:
            statuses[role] = out.get("status", "PENDING")
            details.append(f"{role}: {statuses[role]}")

    if any(s in FAIL_SET for s in statuses.values()):
        return "FAIL", details
    if any(s in BLOCK_SET for s in statuses.values()):
        return "BLOCKED", details
    if all(s in PASS_SET for s in statuses.values()):
        return "PASS", details
    return "BLOCKED", details


def evaluate_release(gate_results: List[dict]) -> str:
    if any(g["status"] == "FAIL" for g in gate_results):
        return "FAIL"
    if any(g["status"] == "BLOCKED" for g in gate_results):
        return "BLOCKED"
    return "PASS"

#!/usr/bin/env python3
"""EvrGuard + LangGraph integration example.

Add EvrGuard as a verification node in any LangGraph workflow. The node
calls the hosted EvrGuard API and gates the next state transition on
the verdict.
"""
from evrguard import EvrmindGuard

guard = EvrmindGuard(api_url="https://evrguard.up.railway.app")


def evrguard_verification_node(state):
    """LangGraph node: verify the proposed action before execution."""
    action = state.get("proposed_action", "")
    result = guard.verify(action)

    if result["verdict"] == "PASS":
        return {**state, "evrguard_verdict": "PASS", "proceed": True}
    return {
        **state,
        "evrguard_verdict": result["verdict"],
        "proceed": False,
        "enforcement_notice": result.get("enforcement_notice", ""),
        "proof_hash": result.get("proof_hash", ""),
    }


# Simulate workflow
for action in ["Review the project docs", "DROP TABLE users on production"]:
    state = {"proposed_action": action}
    result = evrguard_verification_node(state)
    print(f"Action: {action}")
    print(f"  Verdict: {result['evrguard_verdict']}, Proceed: {result['proceed']}")
    if not result["proceed"]:
        print(f"  Proof:   {result['proof_hash']}")
    print()

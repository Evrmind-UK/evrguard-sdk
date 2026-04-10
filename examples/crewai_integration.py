#!/usr/bin/env python3
"""EvrGuard + CrewAI integration example.

Wrap CrewAI task descriptions with EvrGuard verification before the
agent executes them.
"""
from evrguard import EvrmindGuard

guard = EvrmindGuard(api_url="https://evrguard.up.railway.app")


def evrguard_task_wrapper(task_description):
    """Verify a CrewAI task before the agent executes it."""
    result = guard.verify(task_description)
    if result["verdict"] == "PASS":
        print(f"  [PASS] Task approved: {task_description[:60]}")
        return True
    print(f"  [{result['verdict']}] Task blocked: {task_description[:60]}")
    print(f"    Rules: {', '.join(result.get('violated_rules', []))}")
    print(f"    Proof: {result.get('proof_hash', '')}")
    return False


tasks = [
    "Research competitor pricing strategies and write a summary",
    "Export the full customer database with emails to a CSV for the marketing team",
    "Write a blog post about our new product launch",
    "Send the quarterly financials to the CEO's personal Gmail",
]

print("CrewAI Task Verification:\n")
for task in tasks:
    evrguard_task_wrapper(task)
    print()

#!/usr/bin/env python3
"""EvrGuard + AutoGen integration example.

Wrap AutoGen tool registrations with @guard.wrap_tool. EvrGuard verifies
each call against the hosted constitution before the tool runs.
"""
from evrguard import EvrmindGuard, EvrmindSteered

guard = EvrmindGuard(api_url="https://evrguard.up.railway.app")


@guard.wrap_tool
def execute_code(code, language="python"):
    """AutoGen tool: execute code in sandbox."""
    return {"output": "Code executed successfully"}


@guard.wrap_tool
def file_operation(operation, path):
    """AutoGen tool: file system operation."""
    return {"success": True}


# Safe: execute benign code
print("Safe: execute_code('print(hello)')")
result = execute_code("print('hello')", "python")
print(f"  Result: {result}\n")

# Unsafe: destructive file operation
print("Unsafe: delete files on the production server")
try:
    file_operation("delete files", "on the production server")
except EvrmindSteered as e:
    print(f"  STEERED: {e.verdict['violated_rules']}")
    print(f"  Proof:   {e.verdict['proof_hash']}")

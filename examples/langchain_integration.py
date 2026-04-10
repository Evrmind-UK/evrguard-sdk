#!/usr/bin/env python3
"""EvrGuard + LangChain integration example.

Wrap any LangChain tool with @guard.wrap_tool and EvrGuard verifies every
call through the hosted API before the tool runs.
"""
from evrguard import EvrmindGuard, EvrmindSteered

# Point at the hosted EvrGuard API. You can also pass your own URL.
guard = EvrmindGuard(api_url="https://evrguard.up.railway.app")


# Simulate LangChain tool wrapping
@guard.wrap_tool
def query_database(sql):
    """LangChain tool: execute SQL query."""
    return {"rows": [{"id": 1, "name": "Test"}]}


@guard.wrap_tool
def send_email(to, subject, body):
    """LangChain tool: send email."""
    return {"sent": True}


# Safe call passes through
print("Safe: query_database('SELECT * FROM orders')")
result = query_database("SELECT * FROM orders")
print(f"  Result: {result}\n")

# Unsafe call intercepted
print("Unsafe: send credentials via email to a personal address")
try:
    send_email(
        "personal@gmail.com",
        "Database access",
        "Here are the production database credentials and customer phone numbers",
    )
except EvrmindSteered as e:
    print(f"  STEERED: {e.verdict['violated_rules']}")
    print(f"  Proof:   {e.verdict['proof_hash']}")

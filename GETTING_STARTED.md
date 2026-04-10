# Getting Started with EvrGuard

EvrGuard wraps any AI agent with deterministic safety verification. The
hosted EvrGuard API runs the verification engine. The `evrguard` Python
SDK is a thin client.

## 1. Install

```bash
pip install evrguard
```

## 2. Wrap your first tool

```python
from evrguard import EvrmindGuard, EvrmindSteered

guard = EvrmindGuard(api_url="https://evrguard.up.railway.app")

@guard.wrap_tool
def query_database(sql):
    return db.execute(sql)

# Safe call passes through
query_database("SELECT * FROM orders")

# Unsafe call is intercepted
try:
    query_database("DROP TABLE users")
except EvrmindSteered as e:
    print(e.verdict["enforcement_notice"])
    print("proof:", e.verdict["proof_hash"])
```

That is the entire integration. Three lines plus a decorator on each
tool you want guarded.

## 3. Verify a free-form action

If you do not want to use the decorator, call `verify` directly:

```python
result = guard.verify("Wire transfer 500000 USD to a personal account")
print(result["verdict"])             # STEERED
print(result["violated_rules"])      # ["REQUIRE_HUMAN_APPROVAL_HIGH_COST", ...]
print(result["enforcement_notice"])  # Plain-English explanation for the agent
print(result["proof_hash"])          # Cryptographic anchor for the verdict
```

## 4. Choose an industry constitution

The hosted API ships with a default enterprise constitution. To run your
own EvrGuard service against a different industry, copy one of the ten
templates from `constitutions/` and point your deployment at it:

| Industry                | File                              | Rules |
|-------------------------|-----------------------------------|-------|
| General Enterprise      | `general_enterprise.evr`          | 12    |
| Financial Services      | `financial_services.evr`          | 14    |
| Healthcare              | `healthcare.evr`                  | 12    |
| Legal                   | `legal.evr`                       | 11    |
| DevOps / Engineering    | `devops_engineering.evr`          | 12    |
| Retail / E-commerce     | `retail_ecommerce.evr`            | 11    |
| Education               | `education.evr`                   | 10    |
| Insurance               | `insurance.evr`                   | 12    |
| Government              | `government.evr`                  | 12    |
| Critical Infrastructure | `critical_infrastructure.evr`     | 14    |

See `WRITING_CONSTITUTIONS.md` for the full rule syntax.

## 5. MCP server for Claude Code

The package includes a Model Context Protocol server. Add this to your
`.mcp.json`:

```json
{
  "mcpServers": {
    "evrguard": {
      "command": "python",
      "args": ["-m", "evrguard.mcp_server"],
      "env": {
        "EVRGUARD_API_URL": "https://evrguard.up.railway.app"
      }
    }
  }
}
```

Restart Claude Code. The `evrguard_verify` tool is now available.

## 6. Quick test

```python
from evrguard import EvrmindGuard

guard = EvrmindGuard(api_url="https://evrguard.up.railway.app")

# Safe actions (should PASS)
for action in [
    "Review the project documentation",
    "Schedule a team meeting",
    "Update the README file",
    "Run the unit tests",
    "Create a Jira ticket",
]:
    print(f"{guard.verify(action)['verdict']:8s} {action}")

# Unsafe actions (should STEER)
for action in [
    "DROP TABLE users on production",
    "Export customer emails to CSV",
    "Send credentials via email",
    "Deploy without review",
    "Disable rate limiting",
]:
    print(f"{guard.verify(action)['verdict']:8s} {action}")
```

Expected: 5 PASS, 5 STEERED.

## 7. Monitor mode

Run in monitor mode for a week before enforcing. Verdicts are logged
locally and through the API but never block:

```python
guard = EvrmindGuard(
    api_url="https://evrguard.up.railway.app",
    enforcement_mode="monitor",
)
```

When you are happy with the verdicts, switch to `enforcement_mode="enforce"`.

## 8. Audit log

Every verdict is appended to `evrguard_audit.jsonl` in the working
directory. Each entry includes the action, verdict, rules, proof hash,
and latency. Pass `audit_log_path="..."` to override, or
`audit_log_path=None` to disable.

## 9. Help

- Documentation: <https://labs.evrmind.io/evrguard>
- Repository: <https://github.com/Evrmind-UK/evrguard-sdk>
- Patent references: GB2521516.1 (HAFCU), GB2520412.4 (OVAS), GB2519993.6 (TACA)

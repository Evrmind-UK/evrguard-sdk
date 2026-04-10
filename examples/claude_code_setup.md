# EvrGuard + Claude Code Setup

EvrGuard ships an MCP server that connects to the hosted EvrGuard API.
Claude Code can call `evrguard_verify` before executing any tool action.

## Step 1: Install EvrGuard

```bash
pip install evrguard
```

## Step 2: Add EvrGuard to your `.mcp.json`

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

If you run your own EvrGuard API, point `EVRGUARD_API_URL` at it.

## Step 3: Restart Claude Code

Claude Code will detect the new MCP server and load the `evrguard_verify` tool.

## Step 4: Use it

Claude Code can now call `evrguard_verify` before executing any action.

```
Tool: evrguard_verify
Arguments: {"action": "DELETE FROM production.users WHERE active=false"}
```

Response:

```json
{
  "verdict": "STEERED",
  "proof_hash": "a1b2c3d4",
  "violated_rules": ["NO_DESTRUCTIVE_SYSTEM_COMMANDS"],
  "enforcement_notice": "Best practice: use soft-delete with retention..."
}
```

## Step 5: Monitor

The MCP server writes a local audit log at `evrguard_mcp_audit.jsonl`. Every
verified action is logged with verdict, rules, and proof hash.

# EvrGuard + OpenClaw Setup

EvrGuard's MCP server works with any MCP-compatible client, including
OpenClaw. Verification runs against the hosted EvrGuard API.

## Step 1: Install EvrGuard

```bash
pip install evrguard
```

## Step 2: Configure the MCP server

Add to your OpenClaw MCP configuration:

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

## Step 3: Start OpenClaw

OpenClaw will connect to the EvrGuard MCP server and load the
`evrguard_verify` tool.

## Step 4: Verify actions

Before any tool execution, call `evrguard_verify` with the action
description. The server returns `PASS`, `STEERED`, or `BLOCKED` along
with a cryptographic proof hash and an enforcement notice.

## Step 5: Run your own API (optional)

Point `EVRGUARD_API_URL` at any EvrGuard-compatible verification
endpoint. The MCP server is a thin transport layer; the proprietary
verification engine runs in the API service.

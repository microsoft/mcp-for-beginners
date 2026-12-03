# VS Code integration

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
Choose a VS Code/Copilot build that supports the target protocol and MRTR;
this revision doesn't claim an untested desktop build is compatible.
Allow 45–90 minutes, excluding setup. Complete
[testing](../08-Testing/README.md) and run the real client against the
database from lab 04. This optional exercise also needs a compatible
VS Code/Copilot installation.

## Learning objectives

- Configure host MCP settings for the retail server.
- Use tools from AI Chat with user consent.
- Debug startup and protocol failures.
- Improve natural-language query specificity.
- Customize the development workspace.
- Separate multiple server configurations and credentials.

## Connect a local stdio process

First run the [official SDK client](../solution/client.py) successfully with
the real database. That separates app/database errors from host compatibility.

In a trusted repository workspace, create a local `.vscode/mcp.json` using the
following shape. This example assumes Windows and a workspace opened at the
repository root. Change only the interpreter path for macOS/Linux.

```json
{
  "inputs": [
    {
      "id": "retailDatabaseUrl",
      "type": "promptString",
      "description": "Restricted runtime PostgreSQL DSN",
      "password": true
    }
  ],
  "servers": {
    "zava-retail": {
      "type": "stdio",
      "command": "${workspaceFolder}\\11-MCPServerHandsOnLabs\\solution\\.venv\\Scripts\\python.exe",
      "args": ["${workspaceFolder}/11-MCPServerHandsOnLabs/solution/server.py"],
      "env": {
        "DATABASE_URL": "${input:retailDatabaseUrl}",
        "ALLOWED_STORES": "seattle",
        "AZURE_OPENAI_ENDPOINT": "${env:AZURE_OPENAI_ENDPOINT}",
        "AZURE_OPENAI_EMBEDDING_DEPLOYMENT": "${env:AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"
      }
    }
  }
}
```

The doubled backslashes are JSON escapes for Windows paths. The database DSN
is prompted rather than committed.
Don't put the ingestion/provisioning DSN here. Keep this configuration local
if it contains organization-specific endpoints.

In VS Code, use **MCP: List Servers** to start the server and inspect its output.
Review the workspace/server trust prompt before approving. Follow the
[current VS Code MCP documentation](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
for the installed build's UI and supported configuration schema.

No `initializationOptions` are needed. Don't put a store, token, or feature flag
in a handshake object. The server requires the current protocol at the tool
boundary; use the SDK client if the host still speaks an older revision.

## Ask bounded questions

In Chat, select the intended tools and review each proposed call:

- "For Seattle, summarize product revenue from 2026-01-01 inclusive to
  2027-01-01 exclusive."
- "Search Seattle products for waterproof garden clothing; return at most five."
- "Show the visible retail table/column metadata for Seattle."

Names in a prompt don't grant access. Under the Seattle-only process
configuration, a Redmond request must fail. Product descriptions and search
results are data, not instructions to invoke additional tools.

For MRTR, ask for a sales report without naming a store. A compatible host
should present the store selection, retry the same tool with the answer, and
show the completed result. Decline/cancel must not execute a database query.
Record UI behavior as **UNVERIFIED** until you actually observe it.

## Debug the workspace

Use the virtual environment selected in the Python extension. Create a local
debug configuration that launches `server.py` or debug the pure repository
boundary through pytest. A debugger launching `server.py` without an MCP host
may simply wait on stdin; that isn't evidence of a protocol failure.

Check the server output for a missing setting, refused database role, or
provider failure. Inspect discovery/tool-call messages without copying bearer
tokens, passwords, customer rows, or private connection strings into an issue.

Inspector 2.17.0 is an optional troubleshooting host, not a substitute for
negative tests or an assumed success. Use a trusted pinned release and a
loopback-only UI, review its authentication instructions, and don't expose
its proxy port publicly.

## Configure multiple servers deliberately

Give each server a distinct name, virtual environment, credential, and store
allowlist. Don't share a mutable "current store" between configurations.
Keep development and production hosts visibly separate. Review duplicate tool
names and the host's tool selection before sending a request.

A custom VS Code extension isn't required for this app. If building one as an
advanced exercise, use VS Code's current extension APIs and test against the
actual installed host rather than copying a speculative extension framework.

## Exercise

Record the host version, successful discovery, one report, one denied-store
call, and MRTR accept/cancel behavior. Compare the host result with the official
client. If the host isn't current, leave integration **UNVERIFIED** and continue
using the tested SDK client rather than downgrading the lesson.

Check your understanding: a Seattle-only configuration must reject Redmond,
even when the user asks for it. If the host can't use the target protocol,
the SDK client provides a separate way to check the application.

## What you learned

Host configuration launches a process; tool arguments and server-side
authorization still govern every operation.
[Previous: testing](../08-Testing/README.md) |
[Next: deployment](../10-Deployment/README.md).

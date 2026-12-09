# VS Code integration

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
Choose a VS Code/Copilot build that supports the target protocol and MRTR.
Check the installed build's compatibility before relying on host integration.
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

## Configure a Copilot stdio server

First run the [official SDK client](../../../../11-MCPServerHandsOnLabs/solution/client.py) successfully with
the real database. That separates app/database errors from host compatibility.

For a new Copilot configuration, use the native portable format in a
workspace-root `.mcp.json` or `$COPILOT_HOME/mcp-config.json` (or
`~/.copilot/mcp-config.json` when `COPILOT_HOME` isn't set). The native format
uses `mcpServers`, not `servers`, and doesn't support editor input
prompts such as `${input:...}`. See the [current VS Code MCP configuration
reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for configuration locations, setup UI, and current compatibility details.

Set `MCP_BEG_PYTHON` and `MCP_BEG_SERVER` to the absolute paths of the
environment's Python executable and `solution/server.py`. Set
`RETAIL_DATABASE_URL` through a trusted local secret mechanism; don't put its
value in this file. The Copilot process must inherit these variables. From
PowerShell at the repository root, for example:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Use the equivalent absolute paths and environment setup on macOS or Linux.
Restart VS Code if it was already running so the server process inherits the
variables. The database-only report needs no Azure settings. To use search,
add `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` to the
`env` object as `"${AZURE_OPENAI_ENDPOINT}"` and
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, then supply those variables in the
environment that starts VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

The `${NAME}` references use variables from the environment that starts the
Copilot server process.
Never provide the ingestion/provisioning DSN. A workspace `.mcp.json` can be
shared, so keep credentials out of it.

In the intended Copilot chat, use **Chat: Open Customizations** and select
**MCP Servers** to manage or verify the server. Review any server trust and
tool approval prompts before proceeding. Workspace-root `.mcp.json` may be
offered in **MCP: Add Server** only when the corresponding experimental
workspace setting is enabled; an existing file can still be read. Follow the
current reference for the installed build's UI.

`.vscode/mcp.json` with top-level `servers` and `inputs` is an
editor-managed configuration for Local harness compatibility, not the native
Copilot format. The Local harness is deprecated and scheduled for removal in
February 2027; use that format only to maintain an existing Local setup, not
to configure a new Copilot server.
Editor input prompts aren't supported in native Copilot configuration.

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
Observe the UI behavior in your installed build.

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
client. If the host isn't current, use the SDK client rather than downgrading
the lesson.

Check your understanding: a Seattle-only configuration must reject Redmond,
even when the user asks for it. If the host can't use the target protocol,
the SDK client provides a separate way to check the application.

## What you learned

Host configuration launches a process; tool arguments and server-side
authorization still govern every operation.
[Previous: testing](../08-Testing/README.md) |
[Next: deployment](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
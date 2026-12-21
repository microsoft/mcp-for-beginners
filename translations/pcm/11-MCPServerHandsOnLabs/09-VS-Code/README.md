# VS Code integration

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.18.0**.
Choose VS Code/Copilot build wey dey support di target protocol and MRTR.
Check whether di installed build dey compatible before you depend on host integration.
Give am 45–90 minutes, no include setup. Complete
[testing](../08-Testing/README.md) and run di real client against
di database from lab 04. Dis optional exercise also need compatible
VS Code/Copilot installation.

## Wetín you go learn

- Set host MCP settings for di retail server.
- Use tools from AI Chat with user consent.
- Debug startup and protocol wahala.
- Make natural-language queries more specific.
- Customize di development workspace.
- Keep multiple server configurations and credentials separate.

## Set up Copilot stdio server

First run di [official SDK client](../../../../11-MCPServerHandsOnLabs/solution/client.py) well with
di real database. Dis one go separate app/database errors from host compatibility.

For new Copilot configuration, use di native portable format inside
workspace-root `.mcp.json` or `$COPILOT_HOME/mcp-config.json` (or
`~/.copilot/mcp-config.json` when `COPILOT_HOME` no dey set). Di native format
dey use `mcpServers`, no be `servers`, and e no support editor input
prompts like `${input:...}`. See di [current VS Code MCP configuration
reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for configuration locations, setup UI, and current compatibility details.

Set `MCP_BEG_PYTHON` and `MCP_BEG_SERVER` to di absolute paths for di
environment Python executable and `solution/server.py`. Set
`RETAIL_DATABASE_URL` through trusted local secret method; no put its
value inside dis file. Di Copilot process must inherit dese variables. From
PowerShell for di repository root, for example:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Use di equivalent absolute paths and environment setup for macOS or Linux.
Restart VS Code if e don dey run, so di server process go inherit di
variables. Di report wey only use database no need Azure settings. To use search,
add `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` to di
`env` object as `"${AZURE_OPENAI_ENDPOINT}"` and
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, then provide dese variables inside di
environment wey dey start VS Code.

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

Di `${NAME}` references dey use variables from di environment wey dey start di
Copilot server process.
No ever provide di ingestion/provisioning DSN. Dem fit `.mcp.json` share am,
so no put credentials inside am.

For di Copilot chat wey you intend use, choose **Chat: Open Customizations** and select
**MCP Servers** to manage or check di server. Review any server trust and
tool approval prompts before you continue. workspace-root `.mcp.json` fit dey
available inside **MCP: Add Server** only if di matching experimental
workspace setting don enable; existing file fit still dey read. Follow di
current reference for di UI of di installed build.

`.vscode/mcp.json` with top-level `servers` and `inputs` na
editor-managed configuration for Local harness compatibility, no be di native
Copilot format. Dem don deprecate Local harness and dem plan to remove am for
February 2027; use dat format only to maintain existing Local setup, no be
to configure new Copilot server.
Native Copilot configuration no support editor input prompts.

No `initializationOptions` need. No put store, token, or feature flag
inside handshake object. Di server need di current protocol for di tool
boundary; use SDK client if di host still dey use older revision.

## Ask questions wey get clear limits

For Chat, select di tools wey you intend use and review each suggested call:

- "For Seattle, summarize product revenue from 2026-01-01 inclusive to
  2027-01-01 exclusive."
- "Search Seattle products for waterproof garden clothing; return at most five."
- "Show di visible retail table/column metadata for Seattle."

Names inside prompt no dey give access. Under di Seattle-only process
configuration, Redmond request must fail. Product descriptions and search
results na data, dem no be instructions to call more tools.

For MRTR, ask for sales report without mentioning store. Compatible host
suppose to show store selection, retry di same tool with di answer, and
show di completed result. Decline/cancel no suppose run database query.
Observe how di UI dey behave for your installed build.

## Debug di workspace

Use di virtual environment wey di Python extension select. Create local
debug configuration wey dey launch `server.py` or debug di repository
boundary through pytest. Debugger wey dey launch `server.py` without MCP host
fit just wait for stdin; dat no mean say protocol don fail.

Check di server output for missing setting, database role wey dem refuse, or
provider failure. Check discovery/tool-call messages without copying bearer
tokens, passwords, customer rows, or private connection strings inside issue.

Inspector 2.18.0 na optional troubleshooting host, e no replace
negative tests or guarantee say e go work. Use trusted pinned release and
loopback-only UI, read di authentication instructions, and no expose
its proxy port publicly.

## Configure multiple servers carefully

Give each server different name, virtual environment, credential, and store
allowlist. No share mutable "current store" between configurations.
Make development and production hosts easy to tell apart. Check duplicate tool
names and di host tool selection before you send request.

Dis app no need custom VS Code extension. If you dey build one as
advanced exercise, use VS Code current extension APIs and test am against di
host wey dem really install, no copy extension framework wey na guesswork.

## Exercise

Record di host version, successful discovery, one report, one denied-store
call, and MRTR accept/cancel behavior. Compare di host result with di official
client. If di host no dey current, use SDK client instead of downgrading
di lesson.

Check wetin you don understand: Seattle-only configuration must reject Redmond,
even if user ask for am. If di host no fit use di target protocol,
SDK client give another way to check di application.

## Wetin you don learn

Host configuration dey launch process; tool arguments and server-side
authorization still dey control every operation.
[Previous: testing](../08-Testing/README.md) |
[Next: deployment](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
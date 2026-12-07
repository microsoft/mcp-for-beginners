# Documentation search and study plans with MCP

Use the official MCP Python SDK to search documentation and build a
week-by-week study plan. Both command-line scenarios run against a real local
MCP server by default, without credentials or network access after installation.
The same clients support remote Streamable HTTP endpoints.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This solution supports the [documentation case](../../README.md), an
intermediate exercise estimated at 45–90 minutes excluding setup. Complete
the [client introduction](../../../../03-GettingStarted/02-client/README.md)
first. The client requests a search; the local server supplies a small,
curated set of references. The walkthrough below connects to the local server
over Streamable HTTP using `--server`. Without `--server` (or with
`--server demo`), the client starts the local server and communicates over
standard input and output (stdio) instead.

## Prerequisites and installation

Use Python 3.10 or later. This sample was exercised with Python 3.13.17 and
`mcp==2.3.0`. From this directory:

```shell
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

No Azure OpenAI model, Azure credentials, or paid deployment is required.

## Start the offline server

From this directory, start the demo on loopback in an activated terminal:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Leave it running for the exercises, and run the client commands below in a
second activated terminal in the same directory. Stop the server with Ctrl+C
when finished. Loopback accepts connections only from your machine; this demo
has no authentication and isn't a production deployment.

## Scenario 1: Search documentation

Run an interactive search:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Enter `Azure Functions`, `Key Vault`, or `MCP`; enter `exit` or `quit` to stop.
For a reproducible single query:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

The `demo_server.py` server exposes the `microsoft_docs_search` tool using
`MCPServer`. It searches a small curated reference set and labels
every response `OFFLINE DEMO`; it does not pretend to retrieve live Learn content.
An unmatched topic produces an explicit "No local references match" message.
For the single-query command, expect `MCP 2026-07-28: server discovery verified.`
and an `OFFLINE DEMO` result containing the Azure Functions overview URL.

## Scenario 2: Generate a study plan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Omit the arguments to enter a topic and duration interactively. The duration is
limited to 1-12 weeks to bound remote requests. The client searches for
fundamentals in week 1, tutorials in intermediate weeks, and a project/review in
the final week. A one-week plan starts with fundamentals.

The output includes one section per week and the tool's documentation content,
including any source URLs. This is a deterministic search-based plan, **not**
an LLM-generated answer or a verified certification syllabus. Results can overlap
between weeks; the offline demo deliberately has only a few references. Review
sources and adapt the exercises to your learning goals.
For the command above, check for `# Study plan: Azure Functions` and sections
`## Week 1` through `## Week 4`. A zero-week value is rejected before connecting.

## Troubleshooting

- **`No module named mcp`:** Activate the virtual environment and rerun the
  installation commands above using the same `python` executable.
- **Activation is blocked in PowerShell:** Run the virtual environment's
  interpreter directly with `-m pip` for installation and for both the server
  and client commands above, replacing `python` with `.\.venv\Scripts\python.exe`.
- **No local references match:** Try `Azure Functions`, `Key Vault`, or `MCP`.
  The offline demo doesn't search arbitrary topics.
- **Remote discovery fails:** Check the URL and provider's supported revision.
  Only use `--legacy-server` deliberately for an older endpoint; it does not
  prove current-protocol support.
- **The search tool is missing:** Confirm that the selected server exposes
  `microsoft_docs_search`; not every MCP server provides that tool.
- **Local stdio discovery times out:** On Windows with Python 3.13.14 and
  `mcp==2.3.0`, the default demo timed out during `server/discover` in one
  environment. Setting `$env:PYTHONUNBUFFERED = "1"` in PowerShell allowed
  some stdio calls to succeed in that environment, but didn't eliminate every
  timeout. Use the [loopback HTTP server](#start-the-offline-server) instead
  if a call still fails. Results can differ with other configurations.

## Modern remote servers

Select your own modern endpoint with `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

The [offline server](#start-the-offline-server) above is one example. Keep it
bound to loopback; it has no authentication.

The client uses **MCP 2026-07-28** explicitly. It transmits `server/discover`,
validates the server's `supportedVersions`, adopts that result, lists tools, and
then calls `microsoft_docs_search`. SDK date mode alone can seed discovery
locally, so the explicit `send_discover` is important when checking a server.
There is no modern `initialize` handshake. The SDK supplies per-request metadata
and HTTP routing headers, including `Mcp-Method` and `Mcp-Name` for tool calls.

A rejected discovery fails with a non-zero process exit. The client never
automatically downgrades. Text content is not assumed to be JSON; structured-only
results are serialized, and tool errors, empty results, and unsupported non-text
content fail explicitly rather than becoming a successful study plan.

## Microsoft Learn: Explicit legacy interoperability

On **December 3, 2026**, a real SDK request to
`https://learn.microsoft.com/api/mcp` returned
`Method 'server/discover' is not available.` Live search and a two-week plan
succeeded only with explicit legacy interoperability, negotiating **2025-06-18**.
That is not evidence that the external service supports MCP 2026-07-28.

The [December 5 wire observations](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
retain the modern discovery error and a separate legacy handshake/catalog
listing. They again observed 2025-06-18, without calling any tool. These dated
captures supplement, rather than replace, the December 3 observation.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

These are read-only network calls. `--legacy-server` prints the actual negotiated
revision to stderr and requires an explicitly selected endpoint. Use it only when
you intend to exercise an older external server, not to certify modern support.
When the provider upgrades, remove the flag and rerun the strict discovery check.
No API key or Azure account is needed for these Learn queries.

## Reproducible offline validation

From the repository root, after installing this sample's requirements:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

The tests start actual `MCPServer` instances, use the installed `Client`, and
inject only documentation-provider output. HTTP tests inspect requests actually
sent through loopback: discovery, tool listing/calling, version metadata,
`Mcp-Method`, `Mcp-Name`, and absence of an initialization handshake or session
header. They also exercise the CLI subprocesses, the stdio default, weekly
content, input limits, and error propagation. They do not contact cloud services.

The offline tests do not establish that VS Code, authenticated providers, or
third-party cloud deployments support the target revision.

## Scenario 3: In-editor documentation

For native Copilot setup, see the `mcpServers` example in the
[in-editor walkthrough](../scenario3/README.md). The accompanying
[configuration file](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) uses the editor-managed `servers`
format for existing Local harness compatibility only; don't use it as a native
workspace-root `.mcp.json`. VS Code handles its own protocol compatibility, so
the configuration alone doesn't confirm support for the target revision.

## Sources

- [Official Python SDK at v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Client implementation](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Session discovery implementation](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP server](https://github.com/MicrosoftDocs/mcp)

## What’s next

Return to the [case study](../../README.md#check-your-understanding) to compare
local and remote searches, or try the optional [VS Code branch](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
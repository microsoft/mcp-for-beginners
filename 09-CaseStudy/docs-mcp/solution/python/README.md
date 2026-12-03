# Documentation search and study plans with MCP

Use the official MCP Python SDK to search documentation and build a
week-by-week study plan. Both command-line scenarios run against a real local
MCP server by default, without credentials or network access after installation.
The same clients support remote Streamable HTTP endpoints.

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

The former Chainlit and Semantic Kernel adapters required `mcp<2`. These
scenarios instead use `mcp.Client` directly, so an adapter cannot hold back the
protocol version. Scenario 2 is now a CLI rather than a web chat: topic, duration,
weekly retrieval, and source material remain, but no Azure OpenAI model, Azure
credentials, or paid deployment is required.

## Scenario 1: Search documentation

Run an interactive search:

```shell
python scenario1.py
```

Enter `Azure Functions`, `Key Vault`, or `MCP`; enter `exit` or `quit` to stop.
For a reproducible single query:

```shell
python scenario1.py --query "Azure Functions"
```

The default `demo_server.py` exposes the `microsoft_docs_search` tool over
**stdio** using `MCPServer`. It searches a small curated reference set and labels
every response `OFFLINE DEMO`; it does not pretend to retrieve live Learn content.
An unmatched topic produces an explicit "No local references match" message.

## Scenario 2: Generate a study plan

```shell
python scenario2.py --topic "Azure Functions" --weeks 4
```

Omit the arguments to enter topic and duration interactively. The duration is
limited to 1-12 weeks to bound remote requests. The client searches for
fundamentals in week 1, tutorials in intermediate weeks, and a project/review in
the final week. A one-week plan starts with fundamentals.

The output includes one section per week and the tool's documentation content,
including any source URLs. This is a deterministic search-based plan, **not**
an LLM-generated answer or a verified certification syllabus. Results can overlap
between weeks; the offline demo deliberately has only a few references. Review
sources and adapt the exercises to your learning goals.

## Modern remote servers

Select your own modern endpoint with `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

For example, start the included server over HTTP in another activated terminal:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Keep the demo bound to loopback; it has no authentication and is not a production
deployment. Stop it with Ctrl+C.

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

**UNVERIFIED:** VS Code UI interactions, production deployment, authenticated
providers, and third-party cloud workflows were not executed by these tests.
The public Learn checks above are separate, time-specific integration evidence,
not part of the offline test contract.

## Scenario 3: In-editor documentation

For VS Code and Copilot setup, see the
[in-editor walkthrough](../scenario3/README.md) and
[configuration](../scenario3/mcp.json). VS Code chooses its own compatible
protocol revision; the configuration alone is not proof of modern support.

## Sources

- [Official Python SDK at v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Client implementation](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Session discovery implementation](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP server](https://github.com/MicrosoftDocs/mcp)

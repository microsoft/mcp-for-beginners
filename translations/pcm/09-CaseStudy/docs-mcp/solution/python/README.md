# Search documentation and make study plans wit MCP

Use di official MCP Python SDK to search documentation and build one
study plan wey go week by week. Both command-line scenarios dey run against one real local
MCP server by default, without credentials or network access after installation.
Di same clients fit support remote Streamable HTTP endpoints too.

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis solution dey support di [documentation case](../../README.md), wey be one
intermediate exercise wey dem estimate say e go take 45–90 minutes, no include setup. Complete
di [client introduction](../../../../03-GettingStarted/02-client/README.md)
first. Di client go request search; di local server go provide small
set of references wey dem don carefully select. Di walkthrough wey dey below connect to di local server
through Streamable HTTP wit `--server`. If you no get `--server` (or if you get
`--server demo`), di client go start di local server and communicate through
standard input and output (stdio) instead.

## Wetin you need and how to install am

Use Python 3.10 or later. Dem test dis sample wit Python 3.13.17 and
`mcp==2.3.0`. From dis directory:

```shell
python -m venv .venv
```

Activate di environment:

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

You no need Azure OpenAI model, Azure credentials, or paid deployment.

## Start di offline server

From dis directory, start di demo on loopback inside one activated terminal:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Leave am make e dey run for di exercises, and run di client commands wey dey below inside one
second activated terminal for di same directory. Press Ctrl+C to stop di server
when you don finish. Loopback dey accept connections only from your machine; dis demo
no get authentication and e no be production deployment.

## Scenario 1: Search documentation

Run one interactive search:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Enter `Azure Functions`, `Key Vault`, or `MCP`; enter `exit` or `quit` to stop am.
To run one query wey you fit repeat:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Di `demo_server.py` server dey provide di `microsoft_docs_search` tool wit
`MCPServer`. E dey search one small set of references wey dem don select and label
every response `OFFLINE DEMO`; e no dey pretend say e dey retrieve live Learn content.
If e no match any topic, e go show clear message say "No local references match".
For di single-query command, expect `MCP 2026-07-28: server discovery verified.`
and one `OFFLINE DEMO` result wey get di Azure Functions overview URL.

## Scenario 2: Generate one study plan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

No put arguments if you wan enter topic and duration interactively. Duration dey
limited to 1-12 weeks to control remote requests. Di client dey search for
fundamentals for week 1, tutorials for intermediate weeks, and project/review for
di final week. One-week plan dey start wit fundamentals.

Di output get one section for every week and di tool documentation content,
including any source URLs. Na deterministic plan wey dey based on search, **e no be**
answer wey LLM generate or syllabus wey dem verify for certification. Results fit overlap
between weeks; di offline demo get only few references on purpose. Review di
sources and adjust di exercises to match wetin you wan learn.
For di command wey dey above, check for `# Study plan: Azure Functions` and sections
`## Week 1` up to `## Week 4`. E go reject zero-week value before e connect.

## How to fix wahala

- **`No module named mcp`:** Activate di virtual environment and run di
  installation commands wey dey above again, using di same `python` executable.
- **PowerShell no gree make you activate am:** Run di virtual environment
  interpreter directly wit `-m pip` for installation and for both di server
  and client commands wey dey above, replace `python` wit `.\.venv\Scripts\python.exe`.
- **No local references match:** Try `Azure Functions`, `Key Vault`, or `MCP`.
  Di offline demo no dey search any topic wey you choose.
- **Remote discovery no work:** Check di URL and di revision wey di provider support.
  Use `--legacy-server` only when you deliberately dey use older endpoint; e no
  prove say e support di current protocol.
- **Search tool no dey there:** Confirm say di server wey you select dey provide
  `microsoft_docs_search`; no be every MCP server dey provide dat tool.
- **Local stdio discovery don time out:** For Windows wit Python 3.13.14 and
  `mcp==2.3.0`, di default demo time out while e dey run `server/discover` inside one
  environment. Setting `$env:PYTHONUNBUFFERED = "1"` for PowerShell make
  some stdio calls work for dat environment, but e no stop every
  timeout. Use di [loopback HTTP server](#start-the-offline-server) instead
  if call still no work. Results fit differ wit other configurations.

## Modern remote servers

Select your own modern endpoint wit `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Di [offline server](#start-the-offline-server) wey dey above na one example. Keep am
bound to loopback; e no get authentication.

Di client dey use **MCP 2026-07-28** explicitly. E dey send `server/discover`,
check di server `supportedVersions`, use dat result, list tools, and
then call `microsoft_docs_search`. SDK date mode fit set discovery locally by itself, so di explicit
one `send_discover` important when you dey check server.
No modern `initialize` handshake dey. Di SDK dey provide metadata for every request
and HTTP routing headers, including `Mcp-Method` and `Mcp-Name` for tool calls.

If discovery no pass, di process go exit wit non-zero status. Di client no go
automatically downgrade. E no assume say text content na JSON; e go serialize structured-only
results, and e go clearly report tool errors, empty results, and unsupported content wey no be text
instead of turning dem into successful study plan.

## Microsoft Learn: Clear legacy interoperability

On **December 3, 2026**, one real SDK request to
`https://learn.microsoft.com/api/mcp` return
`Method 'server/discover' is not available.` Live search and two-week plan
work only wit explicit legacy interoperability, and e negotiate **2025-06-18**.
Dat no be evidence say di external service support MCP 2026-07-28.

Di [December 5 wire observations](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
keep di modern discovery error and one separate legacy handshake/catalogue
listing. Dem again see 2025-06-18, without calling any tool. Dis dated
captures add to, but no replace, di December 3 observation.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Dis na read-only network calls. `--legacy-server` dey print di actual negotiated
revision to stderr and require endpoint wey dem select explicitly. Use am only when
you wan test older external server, no be to certify modern support.
When di provider upgrade, remove di flag and run di strict discovery check again.
You no need API key or Azure account for dis Learn queries.

## Offline validation wey you fit repeat

From di repository root, after you don install di requirements for dis sample:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Di tests dey start real `MCPServer` instances, use di installed `Client`, and
only put documentation-provider output. HTTP tests check requests wey dem really
send through loopback: discovery, tool listing/calls, version metadata,
`Mcp-Method`, `Mcp-Name`, and say no initialization handshake or session
header dey. Dem also test CLI subprocesses, di stdio default, weekly
content, input limits, and how errors dey pass through. Dem no connect to cloud services.

Di offline tests no prove say VS Code, authenticated providers, or
third-party cloud deployments support di target revision.

## Scenario 3: Documentation inside editor

For native Copilot setup, see di `mcpServers` example inside di
[in-editor walkthrough](../scenario3/README.md). Di
[configuration file](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) dey use di editor-managed `servers`
format only for compatibility wit existing Local harness; no use am as native
workspace-root `.mcp.json`. VS Code dey handle its own protocol compatibility, so
di configuration by itself no confirm support for di target revision.

## Sources

- [Official Python SDK for v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Client implementation](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Session discovery implementation](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP server](https://github.com/MicrosoftDocs/mcp)

## Wetin to do next

Go back to di [case study](../../README.md#check-your-understanding) to compare
local and remote searches, or try di optional [VS Code branch](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
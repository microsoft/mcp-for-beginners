# Build MCP workflows wit Microsoft Foundry Toolkit

Previous lesson for this journey: [Module 07: Wetin early adopters learn](../07-LessonsfromEarlyAdoption/README.md).
Use im MCP ideas for browser agent, weather server, and
authorized Git/editor workflow.
Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis na **intermediate** extension of di beginner path. First complete di
earlier lessons about MCP clients, servers, and tools. Each lab dey take
**45–90 minutes**, no include software setup, downloads, and any cloud
provisioning. Di labs dey build on top each oda; di Inspector page na
optional reference wey Labs 2–4 dey use.

An **agent** na application wey dey use model and tools to carry out
task. Di **host** dey run di agent, MCP **client** dey connect am to
**server**, and di server dey provide capabilities like tools. Tool dey do
operation; resource dey provide data; prompt dey provide message template wey person fit reuse.
A **deployment** na instance wey your provider name for model.
For example, Python agent for browser lab na di host, `mcp.Client` na di
client, and browser adapter na di server.
**stdio** dey connect local client and server through standard input and output.
Streamable HTTP dey use HTTP requests instead; `127.0.0.1` na di current
loopback address for dis computer, no be public network address.

## Learning path

| Lab | Wetin you go learn | Sample wey fit run |
| --- | --- | --- |
| [1: Explore models and agents](lab1/README.md) | Compare deployments, design prompts, and identify di host/client/server boundary | No MCP server dey for dis UI-only exercise |
| [2: Connect browser agent](lab2/README.md) | Find tools, automate Chromium, and translate tool calls to model provider | [Browser adapter and agent](lab2/code/README.md) |
| [3: Build weather server](lab3/README.md) | Publish typed tools, resources, and prompts; debug stdio and HTTP | [Weather sample](lab3/code/weather_mcp/README.md) |
| [4: Automate development workflow](lab4/README.md) | Authorize GitHub cloning and editor launches; test am without external writes | [Git/editor sample](lab4/code/github_mcp_server/README.md) |

Di original [workshop video](https://youtu.be/r34Csn3rkeQ) and screenshots
come before dis migration. Use di code and commands wey dey checked in, no be
to try recreate old Toolkit template files.

## Versions and wetin you need first

Di baseline wey fit reproduce na CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, and optional Inspector **2.18.0** wey get Node.js **26.14.0 LTS**.
Di model-provider and browser-library versions wey dey pinned na versions wey get tested availability,
dem no mean say na di newest packages wey dem don publish.

Install Python and Git first. For visual exercises, install VS Code,
di Python and Python Debugger extensions, and
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot na optional. You no need Azure resource or credential for di
default browser/weather flows or automated tests.

**Microsoft Foundry** na di product name wey dey current. Toolkit UI labels and
provider availability dey depend on extension version and account. Model
deployment name belong to your resource; no replace am wit model name from
old screenshot. Di optional agent dey use
[Azure OpenAI in Microsoft Foundry Models' v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
for `/openai/v1/`, no be di retired GitHub Models endpoint or old preview API.

## Install and test di complete module

Run dis PowerShell commands from dis directory. Short virtual-environment
path dey avoid Windows old maximum-path limit for di `pywin32` dependency.
Use new environment instead of reusing another project interpreter.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Expect test count wey no be zero and no failures. Di agent default run dey launch
Chromium, go to bundled page, and print `resultType: "complete"` wit
`structuredContent.title` wey equal to `MCP browser lesson`. E no dey call model.
For macOS/Linux, use `python3`, short path like `/tmp/mcp10-env`, and dat
environment `bin/python`; Playwright Linux system prerequisites fit need
`python -m playwright install --with-deps chromium`.

Di lock files wey dem don commit record exact dependency versions and hashes. As
another option to pip, install uv **0.13.10** and run:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Dis na lessons wey run from source, no be installed Python distributions. If
package host no dey available, use approved mirror or fix TLS
problem; no disable certificate verification. See
[Inspector setup](inspector/README.md) for di optional source-build path.

### Change dependencies

Keep `pyproject.toml`, `uv.lock`, and `requirements.lock` in sync. After one
intentional dependency change, use documented uv version to generate
both lock files again from dis directory:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Update di version baseline above when e need am. Di Sample validation workflow
dey check say manifest agree wit `uv.lock` and say di hash-checked
requirements dey match frozen export. E den test both documented installation
paths inside separate clean environments, including local HTTP client/server
tests and browser agent default local-page flow. Dis checks no dey
verify optional live-model access, Azure sign-in, or external GitHub writes.

## Understand how di connection work

For dis examples, discovery dey allow client learn server identity,
versions and capabilities wey e support. Di client dey use
`Client(..., mode="2026-07-28")` followed by
`client.session.send_discover("2026-07-28")`, e check say typed response correct,
and adopt am. Dis dey bypass synthetic discovery cache wey explicit-version mode don fill.
E dey check di version wey dem announce and e no go ever fall
back to `initialize`. SDK 2.3.0 dey handle version for each request, client capability,
and identity metadata, HTTP `Mcp-Method`/`Mcp-Name` headers, server identity,
cache hints, and `resultType`. Each HTTP request dey stand by itself; di
examples no dey use `Mcp-Session-Id`, resumable SSE, or connection state wey dey happen by itself.

Di tests dey exercise SDK routes for tools, resources, and prompts. Dem dey use
synthetic weather, temporary local Git repository, captured editor
invocation, and simulated provider responses. Dem no dey create GitHub
repositories, open editor, deploy to Azure, or cost money for models.

## Connect and deploy safely

Prefer stdio for desktop tools. HTTP dey bind only to `127.0.0.1`; im Host/Origin
allowlist dey enabled. Agent wey dey hosted for cloud no fit reach your local loopback
address. Di HTTP servers for lab no get authentication and dem no be production
services. No expose dem through public tunnels or change di bind address
to `0.0.0.0` as shortcut.

For production, implement TLS, MCP authorization wit audience-bound tokens,
tool permissions for each user, explicit origin allowlist, quotas, timeouts,
and isolated workers. No forward provider credentials to MCP servers or
accept server/page text as authority to do changes. Review di
[MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
before deployment.

## Troubleshooting

- If `python --version` no be 3.13.17, install dat version and create di
  environment again before you install di lock file.
- If Chromium no dey installed, run di `playwright install chromium` command
  wit di same `$python` interpreter wey you use to run di agent.
- If port 3001 dey use already, stop di other server before you start di
  next one, or set `PORT` and update di client URL.
- If `server/discover` time out, check Python version, environment, and
  server errors. Di run no don succeed until discovery don complete.
- Test wey use fixture no prove say live provider, GitHub clone,
  or desktop host dey work. Follow each lab optional live steps separately.

## Next steps

Start wit [Lab 1](lab1/README.md). After Lab 4, continue to
[Module 11: MCP server hands-on labs](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
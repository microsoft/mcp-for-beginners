# Build MCP workflows with Microsoft Foundry Toolkit

Previous journey lesson: [Module 07: Lessons from early adoption](../07-LessonsfromEarlyAdoption/README.md).
Apply its MCP concepts to a browser agent, a weather server, and an
authorized Git/editor workflow.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This is an **intermediate** extension of the beginner path. Complete the
earlier lessons on MCP clients, servers, and tools first. Each lab takes
**45–90 minutes**, excluding software setup, downloads, and any cloud
provisioning. The labs build on one another; the Inspector page is an
optional reference used by Labs 2–4.

An **agent** is an application that uses a model and tools to carry out a
task. The **host** runs the agent, an MCP **client** connects it to a
**server**, and the server exposes capabilities such as tools. A tool performs
an operation; a resource provides data; a prompt supplies a reusable message
template. A **deployment** is your provider's named instance of a model.
For example, the browser lab's Python agent is the host, `mcp.Client` is the
client, and the browser adapter is the server.
**stdio** connects a local client and server through standard input and output.
Streamable HTTP uses HTTP requests instead; `127.0.0.1` is the current
computer's loopback address, not a public network address.

## Learning path

| Lab | What you'll learn | Runnable sample |
| --- | --- | --- |
| [1: Explore models and agents](lab1/README.md) | Compare deployments, design prompts, and identify the host/client/server boundary | No MCP server in this UI-only exercise |
| [2: Connect a browser agent](lab2/README.md) | Discover tools, automate Chromium, and translate tool calls to a model provider | [Browser adapter and agent](lab2/code/README.md) |
| [3: Build a weather server](lab3/README.md) | Publish typed tools, resources, and prompts; debug stdio and HTTP | [Weather sample](lab3/code/weather_mcp/README.md) |
| [4: Automate a development workflow](lab4/README.md) | Authorize GitHub cloning and editor launches; test without external writes | [Git/editor sample](lab4/code/github_mcp_server/README.md) |

The original [workshop video](https://youtu.be/r34Csn3rkeQ) and screenshots
predate this migration. Use the checked-in code and commands rather than
reconstructing old Toolkit template files.

## Versions and prerequisites

The reproducible baseline is CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, and optional Inspector **2.18.0** with Node.js **26.14.0 LTS**.
The model-provider and browser-library pins are tested available versions,
not claims that they are the newest published packages.

Install Python and Git first. For the visual exercises, install VS Code,
the Python and Python Debugger extensions, and
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot is optional. No Azure resource or credential is needed for the
default browser/weather flows or automated tests.

**Microsoft Foundry** is the current product name. Toolkit UI labels and
provider availability depend on the extension version and account. A model
deployment name belongs to your resource; don't substitute a model name from
an old screenshot. The optional agent uses
[Azure OpenAI in Microsoft Foundry Models' v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
at `/openai/v1/`, not the retired GitHub Models endpoint or a dated preview API.

## Install and test the complete module

Run these PowerShell commands from this directory. A short virtual-environment
path avoids Windows' legacy maximum-path limit in the `pywin32` dependency.
Use a new environment rather than reusing another project's interpreter.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Expect a nonzero test count and no failures. The agent's default run launches
Chromium, navigates a bundled page, and prints `resultType: "complete"` with
`structuredContent.title` equal to `MCP browser lesson`. It doesn't call a model.
On macOS/Linux, use `python3`, a short path such as `/tmp/mcp10-env`, and that
environment's `bin/python`; Playwright's Linux system prerequisites may require
`python -m playwright install --with-deps chromium`.

The committed lock files record exact dependency versions and hashes. As an
alternative to pip, install uv **0.13.10** and run:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

These are source-run lessons, not installed Python distributions. If a
package host is unavailable, use an approved mirror or resolve the TLS
problem; don't disable certificate verification. See
[Inspector setup](inspector/README.md) for its optional source-build path.

### Changing dependencies

Keep `pyproject.toml`, `uv.lock`, and `requirements.lock` in sync. After an
intentional dependency change, use the documented uv version to regenerate
both locks from this directory:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Update the version baseline above when needed. The Sample validation workflow
checks that the manifest agrees with `uv.lock` and that the hash-checked
requirements match a frozen export. It then tests both documented installation
paths in separate clean environments, including the local HTTP client/server
tests and the browser agent's default local-page flow. These checks do not
verify optional live-model access, Azure sign-in, or external GitHub writes.

## Understand the connection

In these examples, discovery lets a client learn the server's identity,
supported versions, and capabilities. The client uses
`Client(..., mode="2026-07-28")` followed by
`client.session.send_discover("2026-07-28")`, validates the typed response,
and adopts it. This bypasses the synthetic discovery cache populated by
explicit-version mode. It checks the advertised version and never falls
back to `initialize`. SDK 2.3.0 handles per-request version, client capability,
and identity metadata, HTTP `Mcp-Method`/`Mcp-Name` headers, server identity,
cache hints, and `resultType`. Each HTTP request is self-contained; the
examples don't use `Mcp-Session-Id`, resumable SSE, or implicit connection state.

The tests exercise SDK routes for tools, resources, and prompts. They use
synthetic weather, a temporary local Git repository, a captured editor
invocation, and simulated provider responses. They don't create GitHub
repositories, open an editor, deploy to Azure, or incur model costs.

## Connect and deploy safely

Prefer stdio for desktop tools. HTTP binds only to `127.0.0.1`; its Host/Origin
allowlist is enabled. A cloud-hosted agent cannot reach your local loopback
address. The lab HTTP servers have no authentication and aren't production
services. Don't expose them through public tunnels or change the bind address
to `0.0.0.0` as a shortcut.

For production, implement TLS, MCP authorization with audience-bound tokens,
per-user tool permissions, an explicit origin allowlist, quotas, timeouts,
and isolated workers. Don't forward provider credentials to MCP servers or
accept server/page text as authority to perform mutations. Review the
[MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
before deployment.

## Troubleshooting

- If `python --version` isn't 3.13.17, install that version and recreate the
  environment before installing the lock file.
- If Chromium isn't installed, rerun the `playwright install chromium` command
  with the same `$python` interpreter used to run the agent.
- If port 3001 is already in use, stop the other server before starting the
  next one, or set `PORT` and update the client URL.
- If `server/discover` times out, check the Python version, environment, and
  server errors. The run hasn't succeeded until discovery completes.
- A test using a fixture doesn't establish that a live provider, GitHub clone,
  or desktop host works. Follow each lab's optional live steps separately.

## Next steps

Start with [Lab 1](lab1/README.md). After Lab 4, continue to
[Module 11: MCP server hands-on labs](../11-MCPServerHandsOnLabs/README.md).

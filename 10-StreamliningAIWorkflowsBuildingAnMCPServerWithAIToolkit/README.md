# Build MCP workflows with Microsoft Foundry Toolkit

Build a browser agent, a weather server, and an authorized Git/editor workflow.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
It's the latest stable specification checked on December 3, 2026.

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
OpenAI Python SDK **3.59.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, and optional Inspector **2.17.0** with Node.js **26.14.0 LTS**.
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

The committed `uv.lock` files and exported `requirements.lock` files contain
exact transitive resolutions and package hashes. They were resolved through
Microsoft's public
`https://packagefeedproxy.microsoft.io/pypi/simple/` mirror because the validation
host couldn't negotiate TLS with the upstream artifact host. For the same
resolution, use uv **0.13.10**:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

These are source-run lessons, not installed Python distributions. uv installs
the locked dependencies without building the local project.

The pip path checks the exported artifact hashes as well as exact versions.
To regenerate an export after a deliberate dependency change, run
`uv export --frozen --extra dev --no-emit-project -o requirements.lock`
in the corresponding project directory. Don't disable certificate verification
if a package host is unavailable. Use an approved mirror or resolve the TLS
problem. See [Inspector setup](inspector/README.md) for its separate,
optional source-build path.

## Understand the protocol migration

The client uses `Client(..., mode="2026-07-28")` followed by
`client.session.send_discover("2026-07-28")`, validates the typed response,
and adopts it. This bypasses the synthetic discovery cache populated by
explicit-version mode. It checks the advertised version and never falls
back to `initialize`. SDK 2.3.0 handles per-request version, client capability,
and identity metadata, HTTP `Mcp-Method`/`Mcp-Name` headers, server identity,
cache hints, and `resultType`. Each HTTP request is self-contained; the
examples don't use `Mcp-Session-Id`, resumable SSE, or implicit connection state.

The tests exercise the real SDK's memory, stdio, and HTTP routing, including
tools, resources, prompts, missing-resource `-32602`, header-mismatch `-32020`,
and unsupported-version `-32022` errors. Weather is an explicit deterministic
fixture. Git uses a temporary local repository in tests, editor launch uses
a captured process invocation, and Foundry uses typed provider HTTP fixtures.
No tests create GitHub repositories, open a real editor, deploy to Azure,
or incur model costs.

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

## Validation boundaries and translations

The command-line and isolated integration checks are the reproducible path.
Inspector 2.17.0's web UI also completed modern discovery and a weather tool
call with visible structured output. **UNVERIFIED:** Toolkit Agent Builder
and Copilot's UI weren't exercised in an authenticated editor session.
Live Foundry inference wasn't run because no deployment credentials were
supplied and the default lesson must not incur charges. External GitHub clones
and real desktop launches weren't run; the tests deliberately isolate these
side effects. Their fixture passes don't establish external service or GUI
behavior.

After English changes merge, regenerate translations for this README,
`lab1/README.md`, `lab2/README.md`, `lab2/code/README.md`, `lab3/README.md`,
`lab3/code/weather_mcp/README.md`, `lab4/README.md`,
`lab4/code/github_mcp_server/README.md`, and `inspector/README.md`.
Don't edit generated translations manually.

## Next steps

Start with [Lab 1](lab1/README.md), or continue after the workshop to
[Module 11: MCP server hands-on labs](../11-MCPServerHandsOnLabs/README.md).

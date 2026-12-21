# Sample agent wey dey use browser

Use CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, and debugpy wey optional **1.8.22**.
Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Server dey wrap Playwright direct, instead of starting external
MCP server wey version no pin.

Dis na di runnable companion to [Lab 2](../README.md). E dey start MCP
server for one bundled page and client wey dey call im one read-only tool.
Install Python 3.13.17 before you run di commands wey dey below.

## Install and run

From dis directory for PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Di default wey no need credential dey use stdio. E dey find di server by itself,
e dey print protocol `2026-07-28`, and return page summary wey get title
`MCP browser lesson` and three headings. Chromium dey navigate
`https://lesson.invalid/`, but Playwright dey fulfill dat request from
`lesson.html`; e dey abort every oda network request.

For uv, set `UV_PROJECT_ENVIRONMENT` go di short path wey dem dedicate for am
`$env:TEMP\mcp10-browser-uv` before you sync. Run dese commands:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

See di
[setup and platform notes for di module](../../README.md#install-and-test-the-complete-module).

## Use Streamable HTTP

For one terminal, go back to dis sample directory and set `$python` go di
interpreter for di environment wey you create. For pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

For uv, set di project environment make e use di same path wey you use for `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Start di server:

```powershell
& $python .\browser_server.py http
```

For second terminal, go back to dis sample directory and set `$python` go
di interpreter for di environment wey you create. For pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

For uv, set di project environment make e use di same path wey you use for `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Den start di client with any of di two environments:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` dey change di listener and Host/Origin allowlist together. Update di
client URL too. Server dey bind to loopback only; no expose dis
teaching server wey no get authentication to public. Stop am with Ctrl+C when you don finish.

## Optional inference with Microsoft Foundry

Use deployment wey fit use tools. Di endpoint gats be di HTTPS
base URL for di resource, no be project URL or URL wey don already end with `/openai/v1/`.
Set credentials for your terminal or approved secret manager, no put dem inside source
control. For example:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Dis one opt you into inference wey you go pay for. Di client dey call di
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
with your deployment name, asynchronous calls, no automatic inference retries,
and tool loop wey get limit. E no dey use MCP Sampling or old GitHub Models
endpoint. Report provider errors instead of replacing missing credentials
or deployments wey no dey available with hardcoded model.

## Inspect, debug, and test

Use di [shared Inspector instructions](../../inspector/README.md) with
`browser_server.py stdio` or di HTTP endpoint. Call `inspect_lesson_page`
with `{}`. If Chromium no dey, e go produce tool error: run di browser-install
command instead of assuming say system browser go work wit am.

For Python breakpoints, select dis virtual environment for VS Code and
launch di script through Python Debugger, or run:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Attach di debugger to port 5678 and connect di client separately.
No preconfigured Toolkit debug profile dey inside.

For all tests, create di [validation environment for di module root](../../README.md#install-and-test-the-complete-module),
then run am from di module directory:

```powershell
& $python -m pytest -q tests
```

Dis one cover real browser execution, modern stdio/HTTP discovery and wire
metadata, typed provider tool messages, and invalid provider calls. Live
Foundry inference and visual hosts need separate interactive validation.

## How to fix wahala

- If di browser tool talk say Chromium no dey, run
  `& $python -m playwright install chromium` for di same environment.
- If HTTP no fit connect, start di server first, check di URL and port,
  and stop any oda server wey dey use dat port.
- If `server/discover` take too long, check di Python version wey you select and di
  environment, and check if server get errors. If e time out, discovery never
  finish; no count am as successful run or quietly use older
  protocol. If stdio still no dey work, try di local
  [Streamable HTTP steps](#use-streamable-http) instead.
- If `--model` report say e no find environment variables, set di three
  `AZURE_OPENAI_...` values wey dem describe above. Check deployment access and
  provider error details instead of putting credentials inside source files.

Go back to [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
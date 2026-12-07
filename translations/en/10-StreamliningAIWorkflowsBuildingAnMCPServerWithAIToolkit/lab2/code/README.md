# Browser agent sample

Use CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, and optional debugpy **1.8.22**.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
The server wraps Playwright directly instead of starting an unpinned external
MCP server.

This is the runnable companion to [Lab 2](../README.md). It starts an MCP
server for a bundled page and a client that calls its single read-only tool.
Install Python 3.13.17 before running the commands below.

## Install and run

From this directory in PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

The credential-free default uses stdio. It explicitly discovers the server,
prints protocol `2026-07-28`, and returns a page summary with title
`MCP browser lesson` and three headings. Chromium navigates
`https://lesson.invalid/`, but Playwright fulfills that request from
`lesson.html`; every other network request is aborted.

For uv, set `UV_PROJECT_ENVIRONMENT` to the short dedicated path
`$env:TEMP\mcp10-browser-uv` before syncing. Run these commands:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

See the
[module's setup and platform notes](../../README.md#install-and-test-the-complete-module).

## Use Streamable HTTP

In one terminal, return to this sample directory and set `$python` to the
interpreter for the environment you created. For pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

For uv, set the project environment to the same path you used for `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Start the server:

```powershell
& $python .\browser_server.py http
```

In a second terminal, return to this sample directory and set `$python` to
the interpreter for the environment you created. For pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

For uv, set the project environment to the same path you used for `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Then start the client with either environment:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` changes the listener and Host/Origin allowlist together. Update the
client URL as well. The server binds to loopback only; don't expose this
unauthenticated teaching server publicly. Stop it with Ctrl+C when finished.

## Optional Microsoft Foundry inference

Use an existing tool-capable deployment. The endpoint must be the HTTPS
resource base URL, not a project URL or a URL already ending in `/openai/v1/`.
Set credentials in your terminal or approved secret manager, never in source
control. For example:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

This opts in to paid inference. The client calls the
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
with your deployment name, asynchronous calls, no automatic inference retries,
and a bounded tool loop. It doesn't use MCP Sampling or a retired GitHub Models
endpoint. Report provider errors rather than replacing missing credentials
or unavailable deployments with a hardcoded model.

## Inspect, debug, and test

Use the [shared Inspector instructions](../../inspector/README.md) with
`browser_server.py stdio` or the HTTP endpoint. Call `inspect_lesson_page`
with `{}`. Missing Chromium produces a tool error: run the browser-install
command rather than assuming a system browser is compatible.

For Python breakpoints, select this virtual environment in VS Code and
launch the script through Python Debugger, or run:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Attach the debugger to port 5678 and connect the client separately.
No preconfigured Toolkit debug profile is included.

For all tests, create the [module-root validation environment](../../README.md#install-and-test-the-complete-module),
then run from the module directory:

```powershell
& $python -m pytest -q tests
```

This covers real browser execution, modern stdio/HTTP discovery and wire
metadata, typed provider tool messages, and invalid provider calls. Live
Foundry inference and visual hosts require separate interactive validation.

## Troubleshooting

- If the browser tool reports that Chromium is missing, run
  `& $python -m playwright install chromium` in the same environment.
- If HTTP fails to connect, start the server first, check the URL and port,
  and stop any other server using that port.
- If `server/discover` times out, check the selected Python version and
  environment and look for server errors. A timeout means discovery didn't
  complete; don't treat it as a successful run or silently use an older
  protocol. If stdio remains unavailable, try the local
  [Streamable HTTP steps](#use-streamable-http) instead.
- If `--model` reports missing environment variables, set the three
  `AZURE_OPENAI_...` values described above. Check deployment access and
  provider error details rather than putting credentials in source files.

Return to [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
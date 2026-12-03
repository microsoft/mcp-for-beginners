# Browser agent sample

Use CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, and optional debugpy **1.8.22**.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
The server wraps Playwright directly instead of starting an unpinned external
MCP server.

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

For uv, first set `UV_PROJECT_ENVIRONMENT` to a short dedicated path such as
`$env:TEMP\mcp10-browser-uv`. For the committed transitive resolution, use
`uv sync --frozen --extra dev
--python 3.13.17`, then `uv run --frozen python -m playwright install chromium`
and `uv run --frozen python agent.py`. See the
[module's mirror and platform notes](../../README.md#install-and-test-the-complete-module).

## Use Streamable HTTP

Start the server in one terminal:

```powershell
& $python .\browser_server.py http
```

In a second terminal, set `$python` to the same environment's interpreter:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` changes the listener and Host/Origin allowlist together. Update the
client URL as well. The server binds to loopback only; don't expose this
unauthenticated teaching server publicly.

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

Source patterns: `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/client.py`
and `src/mcp/client/session.py`; the browser wrapper is workshop code using
[Playwright's documented browser API](https://playwright.dev/python/docs/api/class-browser).
No inline runnable SDK snippets need to move to another samples repository.

Return to [Lab 2](../README.md).

# Weather MCP server

Learn typed tools, resources, and prompts.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17**, MCP SDK **2.3.0**, optional debugpy **1.8.22**,
and optional Inspector **2.17.0**. Weather data is a deterministic fixture,
not a live forecast; no external weather account is needed.

This is the runnable companion to [Lab 3](../../README.md). A tool executes
the weather lookup, a resource explains the fixture, and a prompt supplies a
reusable request to a model.

## Install and run

From this directory in PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Keep the server running. Its endpoint is `http://127.0.0.1:3001/mcp`.
For stdio instead, run `& $python .\src\__init__.py stdio` through an MCP
client; stdout is reserved for protocol messages. Stop the HTTP server with
Ctrl+C when finished.

For uv, set `UV_PROJECT_ENVIRONMENT` to a short dedicated path such as
`$env:TEMP\mcp10-weather-uv`. To use the committed transitive resolution, run
`uv sync --frozen --extra dev
--python 3.13.17`, then `uv run --frozen python src/__init__.py http`.
See the [module's setup and platform notes](../../../README.md#install-and-test-the-complete-module).

## Exercise all capabilities

Follow [shared Inspector setup](../../../inspector/README.md) rather than
installing the old Inspector 2.0 dependency bundle. It is optional and isn't
part of the server's runtime dependencies.

| Operation | Input | Expected result |
| --- | --- | --- |
| `server/discover` | No arguments | Includes `2026-07-28` and server identity |
| `tools/list` | No arguments | `get_weather` with input and output schemas |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, and a synthetic-data source |
| `resources/read` | `weather://guide` | Explains fixture data |
| `prompts/get` | `weather_report`, Seattle | Synthetic-data caveat |

List resources and prompts before reading them. Empty locations produce a
tool result with `isError: true`; missing resources use JSON-RPC error
`-32602`. The SDK supplies required `resultType`, identity metadata, and
cache hints without custom protocol serialization.

For Agent Builder, manually add the local Streamable HTTP endpoint and
select your own available deployment. No `.aitk` configuration or automatic
connection is supplied. A cloud-hosted agent can't access your loopback server.

## Debug and test

Stop the existing listener, select this environment in VS Code, and start:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Attach Python Debugger to `127.0.0.1:5678`, set a breakpoint in `get_weather`,
and connect Inspector separately. There is no preconfigured compound launch
profile. For automated validation, install the
[module-root test environment](../../../README.md#install-and-test-the-complete-module),
then run from the module directory:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Tests cover the weather tool, resource, and prompt through the real SDK.
Visual debugging and Agent Builder connections require an interactive check.

## Configure HTTP safely

Set `PORT` before startup to select another port, and update the client URL.
The server accepts only the corresponding loopback Host/Origin. It has no
authentication: don't publish it through a tunnel or bind it publicly.
For production authorization, TLS, isolation, and per-user permissions, see
the [deployment boundary](../../../README.md#connect-and-deploy-safely).

## Troubleshooting

- If the listener can't start because port 3001 is occupied, stop the other
  server or set `PORT` and update your client URL.
- If Inspector can't connect, check that the server is running and that you
  selected HTTP for the loopback URL or stdio for the Python command.
- If a tool reports an invalid location, provide a nonblank string of at most
  120 characters. A missing resource is a protocol error, not weather data.

Return to [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
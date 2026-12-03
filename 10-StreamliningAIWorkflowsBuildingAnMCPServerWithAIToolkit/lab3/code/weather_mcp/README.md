# Weather MCP server

Learn typed tools, resources, and prompts.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17**, MCP SDK **2.3.0**, optional debugpy **1.8.22**,
and optional Inspector **2.17.0**. Weather data is a deterministic fixture,
not a live forecast; no external weather account is needed.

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
client; stdout is reserved for protocol messages.

For uv, set `UV_PROJECT_ENVIRONMENT` to a short dedicated path such as
`$env:TEMP\mcp10-weather-uv`. To use the committed transitive resolution, run
`uv sync --frozen --extra dev
--python 3.13.17`, then `uv run --frozen python src/__init__.py http`.
See the [module's platform and mirror notes](../../../README.md#install-and-test-the-complete-module).

## Exercise all capabilities

Follow [shared Inspector setup](../../../inspector/README.md) rather than
installing the old Inspector 2.0 dependency bundle. It is optional and isn't
part of the server's runtime dependencies.

| Operation | Input | Expected result |
| --- | --- | --- |
| `server/discover` | No arguments | Includes `2026-07-28` and server identity |
| `tools/list` | No arguments | `get_weather` with input and output schemas |
| `tools/call` | `get_weather`, Seattle | Structured synthetic weather |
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

Source patterns:
`modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/server.py`
and `src/mcp/client/session.py`. SDK references are
[listed here](https://modelcontextprotocol.io/docs/2026-07-28/sdk).

Return to [Lab 3](../../README.md).

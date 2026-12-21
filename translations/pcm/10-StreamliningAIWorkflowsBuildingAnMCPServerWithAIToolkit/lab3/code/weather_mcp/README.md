# Weather MCP server

Learn how typed tools, resources, and prompts dey work.
Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17**, MCP SDK **2.3.0**, optional debugpy **1.8.22**,
and optional Inspector **2.18.0**. Weather data na deterministic fixture,
e no be live forecast; you no need any external weather account.

Dis na runnable companion for [Lab 3](../../README.md). Tool dey run
the weather lookup, resource dey explain the fixture, and prompt dey give
one request wey you fit reuse for model.

## Install am and run am

From dis directory for PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Make the server continue to run. Na here you go find the endpoint `http://127.0.0.1:3001/mcp`.
If na stdio you wan use instead, run `& $python .\src\__init__.py stdio` through MCP
client; stdout dey reserved for protocol messages. Press
Ctrl+C wen you don finish to stop the HTTP server.

For uv, set `UV_PROJECT_ENVIRONMENT` to one short, separate path like
`$env:TEMP\mcp10-weather-uv`. To use the committed transitive resolution, run
`uv sync --frozen --extra dev
--python 3.13.17`, then `uv run --frozen python src/__init__.py http`.
See [module setup and platform notes](../../../README.md#install-and-test-the-complete-module).

## Try all the capabilities

Follow [shared Inspector setup](../../../inspector/README.md) instead of
installing the old Inspector 2.0 dependency bundle. E optional and e no be
part of the server runtime dependencies.

| Operation | Input | Expected result |
| --- | --- | --- |
| `server/discover` | No arguments | E include `2026-07-28` and server identity |
| `tools/list` | No arguments | `get_weather` with input and output schemas |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, and one source for synthetic data |
| `resources/read` | `weather://guide` | E explain fixture data |
| `prompts/get` | `weather_report`, Seattle | Synthetic-data caveat |

List resources and prompts before you read dem. Locations wey empty go give
tool result wey get `isError: true`; resources wey no dey go use JSON-RPC error
`-32602`. The SDK dey provide required `resultType`, identity metadata, and
cache hints without custom protocol serialization.

For Agent Builder, add the local Streamable HTTP endpoint yourself and
choose any deployment wey you fit use. No `.aitk` configuration or automatic
connection dey provided. Agent wey dey hosted for cloud no fit access your loopback server.

## Debug and test

Stop the listener wey dey run, choose dis environment for VS Code, then start am:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Attach Python Debugger to `127.0.0.1:5678`, set breakpoint for `get_weather`,
and connect Inspector separately. No compound launch profile dey preconfigured
. For automated validation, install the
[test environment for the module root](../../../README.md#install-and-test-the-complete-module),
then run am from the module directory:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Tests dey check the weather tool, resource, and prompt through the real SDK.
You need to check visual debugging and Agent Builder connections yourself.

## Set up HTTP safely

Set `PORT` before startup to choose another port, then update the client URL.
The server dey accept only the matching loopback Host/Origin. E no get
authentication: no publish am through tunnel or bind am publicly.
For production authorization, TLS, isolation, and permissions for each user, see
the [deployment boundary](../../../README.md#connect-and-deploy-safely).

## Troubleshooting

- If the listener no fit start because port 3001 don dey occupied, stop the other
  server or set `PORT` and update your client URL.
- If Inspector no fit connect, check say the server dey run and say you
  choose HTTP for the loopback URL or stdio for the Python command.
- If tool talk say location no valid, provide string wey no empty and no pass
  120 characters. Resource wey no dey na protocol error, e no be weather data.

Go back to [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
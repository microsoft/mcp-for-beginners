# Python calculator MCP sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** and **mcp==2.3.0**.

## Set up and run

From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

On macOS or Linux, activate with `source .venv/bin/activate`.
The server waits for JSON-RPC on stdin. Configure a modern MCP host with
this environment's Python executable and the absolute script path.

## What you learn and verify

The SDK generates schemas for `add`, `subtract`, `multiply`, and `divide`.
Division by zero produces `isError: true`; it isn't a success-shaped string.
The sample uses SDK-native discovery and metadata, not custom stream
wrappers that inject versions or rewrite error responses.

From the repository root:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

See the [shared test matrix](../../tests/python/README.md) for wire coverage
and limitations. `test_calculator.py` also runs independently with pytest.

Source pattern: [official SDK tools](https://py.sdk.modelcontextprotocol.io/servers/tools/).

# Python calculator MCP example

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** and **mcp==2.3.0**.

Dis optional example dey go wit [your first server](../../01-first-server/README.md).
E get four arithmetic tools wey dey work through local stdio connection; e no
need any AI service or API key.

## Wetin you go learn

Run local calculator and see how e dey report division wey no valid.

## Wetin you need before you start

Go through the first-server lesson wey dey above, and use CPython 3.13.17 wit MCP
Python SDK.

## Set am up and run am

From dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

For macOS or Linux, activate am wit `source .venv/bin/activate`.
The server dey wait for JSON-RPC for stdin. Set up modern MCP host wit
the Python executable for dis environment and the full script path.
E normal make the process wait for client instead of showing web page.
Press Ctrl+C to stop am.

## Wetin you go learn and confirm

The SDK dey generate schemas for `add`, `subtract`, `multiply`, and `divide`.
Each schema dey describe the inputs wey the tool expect. Stdio mean say client and
server dey communicate through standard input and output.
If dem divide by zero, e dey produce `isError: true`; e no be string wey look like success.
The example dey use SDK-native discovery and metadata, no be custom stream
wrappers wey dey add versions or change error responses.

From the repository root:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

See the [shared test matrix](../../tests/python/README.md) for wire coverage
and limitations. `test_calculator.py` e fit also run by itself wit pytest.

## How to fix wahala

If Python no fit import `mcp`, activate the virtual environment and install
`requirements.txt` from dis example directory. If `pytest` no dey, install
the test requirements wey dey above. A host suppose start the server as stdio
subprocess instead of connecting to HTTP port.

Source pattern: [official SDK tools](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Check wetin you understand

Wetin go happen if divisor na zero? The tool go return error result.

## Summary

The local server get four arithmetic tools and e no allow division by zero.

## Wetin to do next

Continue wit [your first client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
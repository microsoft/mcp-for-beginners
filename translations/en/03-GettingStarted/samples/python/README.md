# Python calculator MCP sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use CPython **3.13.17** and **mcp==2.3.0**.

This optional sample accompanies [your first server](../../01-first-server/README.md).
It exposes four arithmetic tools over a local stdio connection; it doesn't
require an AI service or an API key.

## What you'll learn

Run a local calculator and identify how it reports an invalid division.

## Prerequisites

Review the first-server lesson above and use CPython 3.13.17 with the MCP
Python SDK.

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
It's normal for the process to wait for a client rather than show a web page.
Press Ctrl+C to stop it.

## What you learn and verify

The SDK generates schemas for `add`, `subtract`, `multiply`, and `divide`.
Each schema describes the tool's expected inputs. Stdio means the client and
server communicate through standard input and output.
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

## Troubleshooting

If Python can't import `mcp`, activate the virtual environment and install
`requirements.txt` from this sample directory. If `pytest` is missing, install
the test requirements shown above. A host should start the server as a stdio
subprocess rather than connect to an HTTP port.

Source pattern: [official SDK tools](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Check your understanding

What happens when the divisor is zero? The tool returns an error result.

## Summary

The local server exposes four arithmetic tools and rejects division by zero.

## What's next

Continue with [your first client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
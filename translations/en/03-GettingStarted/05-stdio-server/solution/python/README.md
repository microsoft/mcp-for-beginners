# Low-level Python stdio server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Explore a server that handles MCP tool requests over standard input and output.
The host starts the server as a subprocess and exchanges JSON-RPC messages
(structured requests and responses) through those streams.

## What you'll learn

Use low-level handlers to list tools and validate calls.

## Prerequisites

Use CPython **3.13.17** and **mcp==2.3.0**.

## Set up and run

From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

On macOS or Linux, activate with `source .venv/bin/activate`.
The server waits on stdin. Connect a modern MCP host using this environment's
Python executable and the absolute path to `server.py`.
Keep diagnostic output on stderr: stdout carries only JSON-RPC.
The server logs supplied names and numbers to stderr. Use non-sensitive
example values and review logs before sharing them.

## What you learn

The low-level `Server` receives `on_list_tools` and `on_call_tool` handlers,
not legacy decorators. It exposes `add`, `multiply`, `get_greeting`, and
`get_server_info`. Unlike `MCPServer`, the low-level handler must validate
arguments; this example validates each call against its advertised JSON Schema.
The schema describes the expected argument names and types.
Invalid arguments and unknown tools produce explicit error results.
For example, calling `add` with `{"a": 5, "b": 3}` returns text `8`.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. They discover the real subprocess, call every tool, and
check modern result metadata and unsupported-version errors.

Source pattern: [official low-level server guide](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Try the server

After installing the shared test requirements, run this from the repository
root in the same Python environment:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

The selected tests should pass. They start their own server subprocess, so
stop the server in the first terminal when you're finished.

## Troubleshooting

If imports fail, activate the environment containing the sample and shared
test requirements. If discovery times out on Windows, try setting
`PYTHONUNBUFFERED=1` in the test terminal before rerunning the command.
In PowerShell, set it with `$env:PYTHONUNBUFFERED = "1"`.

## Check your understanding

What must this low-level handler do with tool arguments? Validate them against
the advertised schema before running the tool.

## Summary

The server validates tool inputs and exchanges MCP messages over stdio.

## What's next

Continue with [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
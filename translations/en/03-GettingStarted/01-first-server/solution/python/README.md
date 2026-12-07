# First MCP server in Python

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Build a local server that offers arithmetic tools and a greeting resource.
The server uses standard input and output (stdio) to exchange structured
JSON-RPC messages with a client.

## What you'll learn

Start a stdio server and connect a client to its tools and resource.

## Prerequisites

Use CPython **3.13.17** and the official Python SDK **mcp==2.3.0**.

## Set up and run

From this directory, create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

On macOS or Linux, activate with `source .venv/bin/activate` instead.
The server waits for JSON-RPC on stdin; an idle terminal is expected.
Press Ctrl+C to stop it. To try the example client, open a second terminal,
activate the same virtual environment, and run from this directory:

```sh
python ../../../02-client/client_example_python.py
```

The client starts its own server, discovers it, calls `add` and `subtract`,
and reads `greeting://World`. Its output includes results `8` and `6` and the
greeting `Hello, World!`. It resolves the server path independently of your
current directory. Stop the first server separately when you're done.

## What you learn

`MCPServer` derives tool schemas from type hints and registers a dynamic
resource template. A schema describes a tool's expected inputs; a resource
template includes a variable, such as `{name}` in `greeting://{name}`. A type
hint, such as `a: int`, declares the expected Python value type. The SDK handles
discovery, request metadata (information accompanying a request), and errors.
No custom protocol stream adapter or initialization handshake is needed.

From the repository root, follow the
[shared Python test instructions](../../../tests/python/README.md).
They exercise the actual stdio server, both tools, the resource template,
invalid arguments, deterministic lists, cache hints, and unsupported versions.

Source pattern: [official SDK first steps](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Troubleshooting

If the client can't import `mcp`, activate the environment where you installed
the requirements. If the server appears idle, that's expected until a client
sends a request over stdio.

## Check your understanding

Does the example client need the server you started in the first terminal?
No. It starts its own server process.

## Summary

The server provides arithmetic tools and a greeting resource over stdio.

## What's next

Continue with [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Register Python tools with schemas

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a low-level Python server that describes and validates a tool's arguments.
A schema describes the expected argument names and types.

## What you'll learn

Register a tool with a schema and call it from an MCP client.

## Prerequisites

Use CPython **3.13.17** and **mcp==2.3.0**.

## Set up and run

From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

On macOS or Linux, activate with `source .venv/bin/activate`.
The client launches the low-level stdio server and calls `add(5, 3)`.
The output lists the `add` tool and the result content contains `8.0`.

## What you learn

`tools/schema.py` defines the input model using Pydantic, a Python data
validation library;
`tools/add.py` pairs the schema with its handler. The server advertises the
complete `model_json_schema()` instead of rebuilding a lossy schema by hand.
It registers SDK `on_*` handlers and returns tool errors for invalid inputs.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. They verify discovery, correct and invalid calls, list
stability, and client execution outside this directory.

Source pattern: [official low-level server guide](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Troubleshooting

If Python can't import `mcp` or `pydantic`, activate the virtual environment and
rerun `python -m pip install -r requirements.txt` from this directory.

## Check your understanding

Why provide a complete input schema? It tells clients what arguments the tool
accepts and supports validation.

## Summary

The server validates tool arguments against a schema and handles each call.

## What's next

Return to the [advanced server lesson](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
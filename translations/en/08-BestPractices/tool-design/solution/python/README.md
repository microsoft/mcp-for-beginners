# Tool design in Python

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Build an order desk whose tools a model can choose between and a client can
check before it trusts them. Read the [lesson overview](../../README.md) first.

## Prerequisites and setup

Use Python 3.13.17. In this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead.
`requirements.txt` pins MCP SDK 2.3.0, plus the Pydantic and `jsonschema`
versions it resolves to, so generated schemas and the hashes in
`tool_pins.json` stay stable.

## Run

```powershell
python -W error demo.py
python pin_tools.py --check
```

The demo connects to `server.py` and `untrusted_server.py` in process and prints
a JSON report. Compare it with the [expected output](../../README.md#run-the-lab).
The pin check prints `All 4 tool definitions match their pins.` and exits with
code 0. It exits with code 1 if any tool definition or the tool order changed.

To run the order desk over stdio, for example with MCP Inspector, use:

```powershell
python server.py
```

If you change a tool's name, title, description, schemas, or annotations on
purpose, review the new definition, then run `python pin_tools.py` to rewrite
`tool_pins.json`.

## Verify

```powershell
python -W error -m unittest -v test_tool_design
```

Expect 37 passing tests. Most connect directly to an in-process server. One
starts `server.py` twice as a stdio subprocess to check that the tool list is
the same after a restart. The network test blocks DNS lookups, non-loopback
socket connections, and URL fetches while it checks remote `$ref` values.

If you have `pytest` installed, it runs the same suite:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
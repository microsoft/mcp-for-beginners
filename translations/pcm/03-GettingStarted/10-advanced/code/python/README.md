# Register Python tools wit schemas

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run one low-level Python server wey dey describe and validate arguments for one tool.
Schema dey describe the argument names and types wey dem expect.

## Wetin you go learn

Register one tool wit schema and call am from one MCP client.

## Wetin you need before you start

Use CPython **3.13.17** and **mcp==2.3.0**.

## Set up and run

From dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

For macOS or Linux, activate am wit `source .venv/bin/activate`.
The client go start the low-level stdio server and call `add(5, 3)`.
The output go list the `add` tool and the result content go contain `8.0`.

## Wetin you go learn

`tools/schema.py` dey define the input model wit Pydantic, one Python data
validation library;
`tools/add.py` dey pair the schema wit im handler. The server dey advertise the
complete `model_json_schema()` instead of rebuilding one schema wey lose information by hand.
E dey register SDK `on_*` handlers and dey return tool errors for invalid inputs.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. Dem dey verify discovery, correct and invalid calls, list
stability, and client execution outside dis directory.

Source pattern: [official low-level server guide](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## How to fix wahala

If Python no fit import `mcp` or `pydantic`, activate the virtual environment and
run am again `python -m pip install -r requirements.txt` from dis directory.

## Check wetin you don understand

Why provide one complete input schema? E dey tell clients which arguments the tool
dey accept and e support validation.

## Summary

The server dey validate tool arguments against one schema and handle each call.

## Wetin next

Go back to the [advanced server lesson](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
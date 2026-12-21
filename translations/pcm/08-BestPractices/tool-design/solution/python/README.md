# Design tools for Python

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Build order desk wey model fit choose tools from and wey client fit
check before e trust dem. Read di [lesson overview](../../README.md) first.

## Wetin you need and setup

Use Python 3.13.17. For dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS/Linux, activate am wit `source .venv/bin/activate` instead.
`requirements.txt` e pin MCP SDK 2.3.0, plus di Pydantic and `jsonschema`
versions wey e resolve to, so generated schemas and di hashes inside
`tool_pins.json` go remain stable.

## Run

```powershell
python -W error demo.py
python pin_tools.py --check
```

Di demo connect to `server.py` and `untrusted_server.py` inside di same process and print
one JSON report. Compare am wit di [expected output](../../README.md#run-the-lab).
Di pin check print `All 4 tool definitions match their pins.` and exit wit
code 0. E go exit wit code 1 if any tool definition or di tool order change.

To run order desk over stdio, for example wit MCP Inspector, use:

```powershell
python server.py
```

If you change one tool name, title, description, schemas, or annotations
on purpose, check di new definition, then run `python pin_tools.py` to rewrite
`tool_pins.json`.

## Check

```powershell
python -W error -m unittest -v test_tool_design
```

Expect 37 tests to pass. Most connect directly to one in-process server. One
start `server.py` twice as one stdio subprocess to check whether di tool list stay
di same after one restart. Di network test block DNS lookups, socket connections wey no be loopback,
and URL fetches while e check remote `$ref` values.

If you get `pytest` installed, e go run di same suite:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
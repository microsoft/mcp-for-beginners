# Python stdio server wey dey work low-level

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Explore server wey dey handle MCP tool requests through standard input and output.
Di host dey start di server as subprocess and exchange JSON-RPC messages
(structured requests and responses) through dose streams.

## Wetin you go learn

Use low-level handlers to list tools and check say calls dey valid.

## Wetin you need before you start

Use CPython **3.13.17** and **mcp==2.3.0**.

## Set am up and run am

From dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

For macOS or Linux, activate am with `source .venv/bin/activate`.
Di server dey wait for stdin. Connect modern MCP host using dis environment
Python executable and di absolute path to `server.py`.
Keep diagnostic output for stderr: na only JSON-RPC stdout dey carry.
Di server dey log di names and numbers wey dem provide to stderr. Use examples wey no sensitive
and check di logs before you share dem.

## Wetin you go learn

Di low-level `Server` dey receive `on_list_tools` and `on_call_tool` handlers,
no be legacy decorators. E dey expose `add`, `multiply`, `get_greeting`, plus
`get_server_info`. Unlike `MCPServer`, di low-level handler gatz validate
arguments; dis example dey check every call against di JSON Schema wey dem advertise.
Di schema dey describe di argument names and types wey dem expect.
Wrong arguments and tools wey no dey known dey produce clear error results.
For example, if you call `add` with `{"a": 5, "b": 3}` e dey return text `8`.

Run di [shared Python tests](../../../tests/python/README.md) from di
repository root. Dem go find di real subprocess, call every tool, and
check modern result metadata and errors for versions wey e no support.

Source pattern: [official low-level server guide](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Try di server

After you install di shared test requirements, run dis from di repository
root for di same Python environment:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Di tests wey you select suppose pass. Dem go start dia own server subprocess, so
stop di server for di first terminal when you don finish.

## How to fix problems

If imports fail, activate di environment wey get di sample and shared
test requirements. If discovery dey time out for Windows, try to set
`PYTHONUNBUFFERED=1` for di test terminal before you run di command again.
For PowerShell, set am with `$env:PYTHONUNBUFFERED = "1"`.

## Check wetin you don understand

Wetin dis low-level handler gatz do with tool arguments? E gatz validate dem against
di schema dem advertise before e run di tool.

## Summary

Di server dey check say tool inputs dey valid and exchange MCP messages through stdio.

## Wetin dey next

Continue with [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
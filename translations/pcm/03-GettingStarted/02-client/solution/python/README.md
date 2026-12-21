# Python MCP client

Dis lesson dey target [MCP spec 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run one client wey dey start and communicate wit one local MCP server.

## Wetin you go learn

Find out wetin di server fit do, read one resource, and call one tool.

## Wetin you need before you start

Use CPython **3.13.17** and **mcp==2.3.0**.

## Set up and run am

From dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

For macOS or Linux, activate am wit `source .venv/bin/activate`.
Di client dey launch `server.py` over stdio wit `sys.executable`, find out wetin e fit do
di server, list tools and resources, read `greeting://World`, and call
`add(1, 7)`. Di tool result na `{"result": 8}`.
Stdio mean say di processes dey exchange messages through standard input and output;
`sys.executable` e dey identify di Python interpreter wey dey run di client.

## Wetin you learn

`Client(..., mode="2026-07-28")` e dey stop automatic fallback go one old
handshake (one first protocol-negotiation exchange). Pinned mode dey cache one
synthetic discovery result: one value wey dem generate
for local side instead of receiving am from di server. So,
`session.discover()` fit return without contacting di server. Di client
dey use am explicitly `send_discover("2026-07-28")`, validate `DiscoverResult`, and
use di result wey e return for di requests wey come after.
Typed result objects dey show `.tools`, `.resources`, and `.resource_templates`;
dem no be bare lists.

From di repository root, run di
[shared Python tests](../../../tests/python/README.md).
Dem still dey run di client from another working directory.

For one optional local code-lookup exercise, see
[code lookup over stdio](./code-lookup/README.md). E dey explore di difference
between choosing one folder, process permissions, and how model data dey exposed.

Source pattern: [official SDK client transports](https://py.sdk.modelcontextprotocol.io/client/transports/).

## How to solve problems

If di client no fit import `mcp`, activate di environment wey you install
di requirements inside. If discovery no work, check di error output and make sure say di
client and server files dey inside dis solution directory.

## Check wetin you don understand

Why dis client dey send one explicit discovery request? Pinned mode by itself fit
return one cached synthetic result instead of contacting di server.

## Summary

Di client dey start one server, find out wetin e fit do, and call one tool.

## Wetin come next

Continue wit di [LLM client lesson](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
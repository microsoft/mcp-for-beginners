# First MCP server wey dem build with Python

Dis lesson target [MCP specification for 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Build one local server wey dey provide arithmetic tools and one greeting resource.
Di server dey use standard input and output (stdio) to exchange structured
JSON-RPC messages wit one client.

## Wetin you go learn

Start one stdio server and connect one client to im tools and resource.

## Wetin you need before you start

Use CPython **3.13.17** and di official Python SDK **mcp==2.3.0**.

## Set am up and run am

From dis directory, create and activate one virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

For macOS or Linux, activate am wit `source .venv/bin/activate` instead.
Di server dey wait for JSON-RPC for stdin; na normal make terminal dey idle.
Press Ctrl+C to stop am. To try di example client, open one second terminal,
activate di same virtual environment, and run am from dis directory:

```sh
python ../../../02-client/client_example_python.py
```

Di client go start im own server, discover am, call `add` and `subtract`,
and read `greeting://World`. Im output get results `8` and `6` and di
greeting `Hello, World!`. E go find di server path no matter wetin your
current directory be. Stop di first server separately wen you don finish.

## Wetin you go learn

`MCPServer` dey derive tool schemas from type hints and register one dynamic
resource template. Schema dey describe di inputs wey one tool dey expect; one resource
template get one variable, like `{name}` inside `greeting://{name}`. One type
hint, like `a: int`, dey declare di Python value type wey dem expect. Di SDK dey handle
discovery, request metadata (information wey dey come wit one request), and errors.
You no need custom protocol stream adapter or initialization handshake.

From di repository root, follow di
[shared Python test instructions](../../../tests/python/README.md).
Dem dey test di real stdio server, both tools, di resource template,
invalid arguments, deterministic lists, cache hints, and versions wey dem no support.

Source pattern: [official SDK first steps](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## How to troubleshoot

If di client no fit import `mcp`, activate di environment wey you install
di requirements inside. If di server look idle, na normal until one client
send one request over stdio.

## Check wetin you understand

Di example client need di server wey you start for di first terminal?
No. E dey start im own server process.

## Summary

Di server dey provide arithmetic tools and one greeting resource over stdio.

## Wetin to do next

Continue wit [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Stream MCP progress over HTTP

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run local HTTP server and client wey dey report progress during tool call.

## Wetin you go learn

Receive progress notifications wey dey tied to request through Streamable HTTP.
These notifications belong to the tool request wey trigger dem.

## Wetín you need before you start

Use CPython **3.13.17** and **mcp==2.3.0**.

## Set up and run

From dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

For macOS or Linux, activate am with `source .venv/bin/activate`.
For another terminal wey dey use the same environment, run `python client.py`.
The endpoint na `http://127.0.0.1:8000/mcp`.
Expect progress reports wey dey increase `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, then
and the processed file names and the message `hello`.

## Wetin you learn

`process_files` dey simulate work; e no dey read files from disk.
`ctx.report_progress` dey send notifications as Server-Sent Events (SSE) inside the
HTTP POST response. A regular FastAPI `/stream` route no be MCP
implementation and dem no dey use am here. The old `welcome.html` no dey serve through
dis sample.

The server no dey keep state: each request get im own protocol context. E
dey bind only to loopback (the local machine) and dey validate Host and Origin
headers to limit the addresses and browser origins wey e go accept.
The client dey use modern discovery and per-request metadata. E no dey send
`initialize`, use session header, or open standalone GET stream.
No enable `json_response=True` when you need progress wey dey stream.
Dis local lesson wey no get authentication no be for internet deployment; continue to
the authorization lesson before you expose an endpoint to other users.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. Dem dey verify real HTTP progress, routing headers, version
errors, and rejected Host/Origin values.

Source patterns: [SDK progress](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
and [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## How to solve problems

If the client no fit connect, check say the server still dey run for the
first terminal and say nobody else dey use port 8000. If imports fail,
activate the environment wey you install the requirements inside.

## Check wetin you understand

E dey `process_files` read files from disk? No. E dey simulate work and report
progress for the names wey you provide.

## Summary

The client dey receive request-scoped progress as the local HTTP server dey run.

## Wetin next

Continue with [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
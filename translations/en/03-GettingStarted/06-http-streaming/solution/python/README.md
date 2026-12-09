# Stream MCP progress over HTTP

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a local HTTP server and client that report progress during a tool call.

## What you'll learn

Receive request-scoped progress notifications over Streamable HTTP.
These notifications belong to the tool request that triggered them.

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
In a second terminal using the same environment, run `python client.py`.
The endpoint is `http://127.0.0.1:8000/mcp`.
Expect increasing progress reports `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, followed
by the processed file names and the message `hello`.

## What you learn

`process_files` simulates work; it doesn't read files from disk.
`ctx.report_progress` sends notifications as Server-Sent Events (SSE) in the
HTTP POST response. A regular FastAPI `/stream` route is not an MCP
implementation and isn't used here. The old `welcome.html` is not served by
this sample.

The server is stateless: each request carries its own protocol context. It
binds only to loopback (the local machine) and validates Host and Origin
headers to limit which addresses and browser origins it accepts.
The client uses modern discovery and per-request metadata. It doesn't send
`initialize`, use a session header, or open a standalone GET stream.
Don't enable `json_response=True` when you need streamed progress.
This unauthenticated local lesson isn't an internet deployment; continue to
the authorization lesson before exposing an endpoint to other users.

Run the [shared Python tests](../../../tests/python/README.md) from the
repository root. They verify real HTTP progress, routing headers, version
errors, and rejected Host/Origin values.

Source patterns: [SDK progress](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
and [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Troubleshooting

If the client can't connect, check that the server is still running in the
first terminal and that port 8000 isn't already in use. If imports fail,
activate the environment where you installed the requirements.

## Check your understanding

Does `process_files` read files from disk? No. It simulates work and reports
progress for the supplied names.

## Summary

The client receives request-scoped progress while the local HTTP server runs.

## What's next

Continue with [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
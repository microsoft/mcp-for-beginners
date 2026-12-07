# Python MCP client

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a client that starts and communicates with a local MCP server.

## What you'll learn

Discover server capabilities, read a resource, and call a tool.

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
The client launches `server.py` over stdio with `sys.executable`, discovers
the server, lists tools and resources, reads `greeting://World`, and calls
`add(1, 7)`. The tool result is `{"result": 8}`.
Stdio means the processes exchange messages through standard input and output;
`sys.executable` identifies the Python interpreter running the client.

## What you learn

`Client(..., mode="2026-07-28")` prevents automatic fallback to a legacy
handshake (an initial protocol-negotiation exchange). Pinned mode caches a
synthetic discovery result: a value generated
locally rather than received from the server. As a result,
`session.discover()` can return without contacting the server. The client
explicitly uses `send_discover("2026-07-28")`, validates `DiscoverResult`, and
adopts the returned result for subsequent requests.
Typed result objects expose `.tools`, `.resources`, and `.resource_templates`;
they aren't bare lists.

From the repository root, run the
[shared Python tests](../../../tests/python/README.md).
They also execute the client from a different working directory.

Source pattern: [official SDK client transports](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Troubleshooting

If the client can't import `mcp`, activate the environment where you installed
the requirements. If discovery fails, check the error output and verify the
client and server files are present in this solution directory.

## Check your understanding

Why does this client send an explicit discovery request? Pinned mode alone can
return a cached synthetic result instead of contacting the server.

## Summary

The client starts a server, discovers its capabilities, and calls a tool.

## What’s next

Continue with the [LLM client lesson](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Python MCP client

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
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

## What you learn

`Client(..., mode="2026-07-28")` prevents automatic fallback to a legacy
handshake. Pinned mode caches a synthetic discovery result, so even
`session.discover()` can return without a wire request. The client explicitly
uses `send_discover("2026-07-28")`, validates `DiscoverResult`, and adopts it
before accessing capabilities.
Typed result objects expose `.tools`, `.resources`, and `.resource_templates`;
they aren't bare lists.

From the repository root, run the
[shared Python tests](../../../tests/python/README.md).
They also execute the client from a different working directory.

Source pattern: [official SDK client transports](https://py.sdk.modelcontextprotocol.io/client/transports/).

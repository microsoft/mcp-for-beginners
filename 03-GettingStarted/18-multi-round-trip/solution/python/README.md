# Multi-round-trip input in Python

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn to return `input_required`, protect state, obtain a user decision, and
retry with an exact state echo. Read the
[lesson's identity and replay boundaries](../../README.md#protect-continuation-state).

## Prerequisites and setup

Use Python 3.13.17. In this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead.
Pins are MCP SDK 2.3.0, Uvicorn 0.54.0, and httpx2 2.17.0.
The SDK support floor is 2.0.0; this sample uses the newer repository target.

## Run

```powershell
python -W error client.py
```

Expect `input_required: original request has ended`. Type `brief` when
prompted, then expect `complete: brief note about MCP`. Repeat with `decline`
or `cancel`; expect no note. The client never automatically supplies consent.

For HTTP, keep this server running:

```powershell
python -W error server.py --http
```

In another terminal with the same environment:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

The interaction is the same. Stop the server with Ctrl+C.

## Verify

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Expect five passing tests and the `preview_note` tool. Tests launch and stop
their own servers. Inspector checks discovery; the SDK client tests exercise
the full round trip. See [API sources and evidence](../../README.md#source-provenance).

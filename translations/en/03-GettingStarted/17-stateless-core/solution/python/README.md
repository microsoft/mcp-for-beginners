# Stateless core in Python

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn discovery, per-call metadata, explicit handles, and cross-replica
authorization. Read the [lesson and local-only identity warning](../../README.md)
before running HTTP mode.

## Prerequisites and setup

Use Python 3.13.17. In this directory, create and activate a virtual environment,
then install the exact pins:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead.
Pins are MCP SDK 2.3.0, Uvicorn 0.54.0, and httpx2 2.17.0.
The SDK support floor is 2.0.0; 2.3.0 is the repository target.

## Run

```powershell
python -W error client.py
```

Expect discovery of `2026-07-28`, rejection of the deliberate unsupported
version (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, and
`Documents: guide`. Both STDIO calls report replica `stdio`.

For HTTP, keep this server running:

```powershell
python -W error server.py --http
```

In another terminal with the same environment:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Expect different replicas for creation and continuation, plus `Documents: guide`.
Stop the server with Ctrl+C.

The gateway forwards response chunks immediately, including subscription
acknowledgements. Only `subscriptions/listen` has no read timeout; ordinary
calls retain a five-second upstream timeout. It closes the upstream response
when the downstream stream ends. See [lesson 3.19](../../../19-subscriptions/README.md)
for change events and re-listening; this basket's catalog does not change.
The explicit server version supplies the recommended response identity
metadata. That identity never replaces the teaching credential.

## Verify

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Expect five passing tests and two listed tools. The tests launch and stop their
own servers. API provenance and evidence limits are in the [lesson](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Stateless core for Python

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn discovery, per-call metadata, explicit handles, and cross-replica
authorization. Read di [lesson and local-only identity warning](../../README.md)
before you run HTTP mode.

## Wetin you need and setup

Use Python 3.13.17. For dis directory, create and activate virtual environment,
den install di exact pins:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS/Linux, activate am wit `source .venv/bin/activate` instead.
Di pins na MCP SDK 2.3.0, Uvicorn 0.54.0, and httpx2 2.17.0.
Di SDK support floor na 2.0.0; 2.3.0 na di repository target.

## Run am

```powershell
python -W error client.py
```

Expect say e go discover `2026-07-28`, reject di deliberate unsupported
version (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, and
`Documents: guide`. Both STDIO calls report replica `stdio`.

For HTTP, make dis server continue to run:

```powershell
python -W error server.py --http
```

For another terminal wey get di same environment:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Expect different replicas for creation and continuation, plus `Documents: guide`.
Stop di server wit Ctrl+C.

Di gateway dey forward response chunks immediately, including subscription
acknowledgements. Na only `subscriptions/listen` no get read timeout; ordinary
calls still get five-second upstream timeout. E dey close di upstream response
when di downstream stream end. See [lesson 3.19](../../../19-subscriptions/README.md)
for change events and re-listening; dis basket catalog no dey change.
Di explicit server version dey provide di recommended response identity
metadata. Dat identity no ever replace di teaching credential.

## Verify am

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Expect five tests to pass and two tools to show. Di tests dey start and stop dia
own servers. API provenance and evidence limits dey inside di [lesson](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
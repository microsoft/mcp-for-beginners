# Python ਵਿੱਚ ਸਟੇਟਲੈੱਸ ਕੋਰ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਖੋਜ, ਹਰ ਕਾਲ ਲਈ ਮੈਟਾਡੇਟਾ, ਸਪਸ਼ਟ ਹੈਂਡਲ ਅਤੇ ਰੈਪਲਿਕਾਵਾਂ ਵਿਚਕਾਰ
ਅਧਿਕਾਰਕਰਨ। ਪੜ੍ਹੋ [ਪਾਠ ਅਤੇ ਸਿਰਫ਼-ਸਥਾਨਕ ਪਛਾਣ ਬਾਰੇ ਚੇਤਾਵਨੀ](../../README.md)
HTTP ਮੋਡ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ।

## ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

Python 3.13.17 ਵਰਤੋ। ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਇੱਕ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਬਣਾਓ ਅਤੇ ਇਸਨੂੰ ਸਰਗਰਮ ਕਰੋ,
ਫਿਰ ਨਿਰਧਾਰਤ ਪਿੰਨ ਕੀਤੇ ਵਰਜਨ ਇੰਸਟਾਲ ਕਰੋ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ਉੱਤੇ/Linux ਵਿੱਚ, ਇਸ ਨਾਲ ਸਰਗਰਮ ਕਰੋ `source .venv/bin/activate` ਦੀ ਬਜਾਏ।
ਪਿੰਨ ਕੀਤੇ ਵਰਜਨ MCP SDK 2.3.0, Uvicorn 0.54.0 ਅਤੇ httpx2 2.17.0 ਹਨ।
SDK ਲਈ ਘੱਟੋ-ਘੱਟ ਸਮਰਥਿਤ ਵਰਜਨ 2.0.0 ਹੈ; ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਨਿਸ਼ਾਨਾ 2.3.0 ਹੈ।

## ਚਲਾਓ

```powershell
python -W error client.py
```

ਖੋਜ ਹੋਣ ਦੀ ਉਮੀਦ ਕਰੋ `2026-07-28`, ਜਾਣ-ਬੁੱਝ ਕੇ ਅਸਮਰਥਿਤ
ਵਰਜਨ (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`ਅਤੇ
`Documents: guide`ਦੋਵੇਂ STDIO ਕਾਲਾਂ ਰਿਪਲਿਕਾ ਦੀ ਰਿਪੋਰਟ ਕਰਦੀਆਂ ਹਨ `stdio`.

HTTP ਲਈ, ਇਸ ਸਰਵਰ ਨੂੰ ਚੱਲਦਾ ਰਹਿਣ ਦਿਓ:

```powershell
python -W error server.py --http
```

ਉਸੇ ਵਾਤਾਵਰਣ ਵਾਲੇ ਇੱਕ ਹੋਰ ਟਰਮੀਨਲ ਵਿੱਚ:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

ਬਣਾਉਣ ਅਤੇ ਜਾਰੀ ਰੱਖਣ ਲਈ ਵੱਖ-ਵੱਖ ਰੈਪਲਿਕਾਵਾਂ ਦੀ ਉਮੀਦ ਕਰੋ, ਨਾਲ ਹੀ `Documents: guide`.
ਸਰਵਰ ਨੂੰ Ctrl+C ਨਾਲ ਰੋਕੋ।

ਗੇਟਵੇ ਜਵਾਬ ਦੇ ਹਿੱਸਿਆਂ ਨੂੰ ਤੁਰੰਤ ਅੱਗੇ ਭੇਜਦਾ ਹੈ, ਸਬਸਕ੍ਰਿਪਸ਼ਨ
ਸਵੀਕ੍ਰਿਤੀਆਂ ਸਮੇਤ। ਸਿਰਫ਼ `subscriptions/listen` ਵਿੱਚ ਪੜ੍ਹਨ ਦਾ ਸਮਾਂ-ਸੀਮਾ ਨਹੀਂ ਹੈ; ਆਮ
ਕਾਲਾਂ ਲਈ ਅੱਪਸਟ੍ਰੀਮ ਸਮਾਂ-ਸੀਮਾ ਪੰਜ ਸਕਿੰਟ ਰਹਿੰਦੀ ਹੈ। ਇਹ ਅੱਪਸਟ੍ਰੀਮ ਜਵਾਬ ਨੂੰ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ
ਜਦੋਂ ਡਾਊਨਸਟ੍ਰੀਮ ਸਟ੍ਰੀਮ ਖ਼ਤਮ ਹੁੰਦੀ ਹੈ। ਵੇਖੋ [ਪਾਠ 3.19](../../../19-subscriptions/README.md)
ਤਬਦੀਲੀ ਦੀਆਂ ਘਟਨਾਵਾਂ ਅਤੇ ਮੁੜ ਸੂਚੀਬੱਧ ਕਰਨ ਲਈ; ਇਸ ਬਾਸਕਟ ਦਾ ਕੈਟਾਲਾਗ ਨਹੀਂ ਬਦਲਦਾ।
ਸਪਸ਼ਟ ਸਰਵਰ ਵਰਜਨ ਸਿਫ਼ਾਰਸ਼ ਕੀਤਾ ਜਵਾਬ ਪਛਾਣ
ਮੈਟਾਡੇਟਾ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ। ਇਹ ਪਛਾਣ ਸਿਖਲਾਈ ਲਈ ਵਰਤੇ ਜਾਂਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੀ ਥਾਂ ਕਦੇ ਨਹੀਂ ਲੈਂਦੀ।

## ਜਾਂਚੋ

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

ਉਮੀਦ ਹੈ ਕਿ ਪੰਜ ਟੈਸਟ ਪਾਸ ਹੋਣਗੇ ਅਤੇ ਦੋ ਟੂਲ ਸੂਚੀਬੱਧ ਹੋਣਗੇ। ਟੈਸਟ ਆਪਣੇ
ਸਰਵਰ ਚਾਲੂ ਅਤੇ ਬੰਦ ਕਰਦੇ ਹਨ। API ਦੀ ਉਤਪੱਤੀ ਅਤੇ ਸਬੂਤਾਂ ਦੀਆਂ ਸੀਮਾਵਾਂ [ਪਾਠ ਵਿੱਚ ਹਨ](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
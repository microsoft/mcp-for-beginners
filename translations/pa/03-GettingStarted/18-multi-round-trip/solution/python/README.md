# Python ਵਿੱਚ ਬਹੁ-ਰਾਊਂਡ-ਟ੍ਰਿਪ ਇਨਪੁੱਟ

ਇਸ ਪਾਠ ਦਾ ਲਕਸ਼ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਵਾਪਸ ਕਰੋ `input_required`, ਸਥਿਤੀ ਦੀ ਰੱਖਿਆ ਕਰੋ, ਵਰਤੋਂਕਾਰ ਤੋਂ ਫੈਸਲਾ ਲਵੋ, ਅਤੇ
ਸਥਿਤੀ ਦੀ ਸਟੀਕ ਗੂੰਜ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ। ਪੜ੍ਹੋ
[ਪਾਠ ਦੀ ਪਛਾਣ ਅਤੇ ਰੀਪਲੇ ਦੀਆਂ ਹੱਦਾਂ](../../README.md#protect-continuation-state).

## ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

Python 3.13.17 ਵਰਤੋ। ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux ਉੱਤੇ, ਐਕਟੀਵੇਟ ਕਰੋ `source .venv/bin/activate` ਇਸ ਦੀ ਬਜਾਏ।
MCP SDK 2.3.0, Uvicorn 0.54.0, ਅਤੇ httpx2 2.17.0 ਦੇ ਨਿਸ਼ਚਿਤ ਸੰਸਕਰਣ ਵਰਤੇ ਗਏ ਹਨ।
SDK ਲਈ ਘੱਟੋ-ਘੱਟ ਸਮਰਥਿਤ ਸੰਸਕਰਣ 2.0.0 ਹੈ; ਇਹ ਨਮੂਨਾ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਨਵੇਂ ਟੀਚੇ ਵਾਲੇ ਸੰਸਕਰਣ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ।

## ਚਲਾਓ

```powershell
python -W error client.py
```

ਉਮੀਦ ਕਰੋ `input_required: original request has ended`। ਲਿਖੋ `brief` ਜਦੋਂ
ਪੁੱਛਿਆ ਜਾਵੇ, ਫਿਰ ਉਮੀਦ ਕਰੋ `complete: brief note about MCP`। ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ `decline`
ਜਾਂ `cancel`; ਕੋਈ ਨੋਟ ਆਉਣ ਦੀ ਉਮੀਦ ਨਾ ਕਰੋ। ਕਲਾਇੰਟ ਕਦੇ ਵੀ ਸਹਿਮਤੀ ਆਪਣੇ ਆਪ ਨਹੀਂ ਦਿੰਦਾ।

HTTP ਲਈ, ਇਸ ਸਰਵਰ ਨੂੰ ਚੱਲਦਾ ਰੱਖੋ:

```powershell
python -W error server.py --http
```

ਉਸੇ ਵਾਤਾਵਰਣ ਵਾਲੇ ਕਿਸੇ ਹੋਰ ਟਰਮੀਨਲ ਵਿੱਚ:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

ਇਹੀ ਕਾਰਵਾਈ ਹੁੰਦੀ ਹੈ। ਸਰਵਰ ਨੂੰ Ctrl+C ਨਾਲ ਰੋਕੋ।

## URL-ਮੋਡ ਲੈਬ ਚਲਾਓ

`url_server.py` ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ `demo_forecast`, ਜੋ ਇੱਕ ਮਨਘੜਤ API ਕੁੰਜੀ ਇਕੱਠੀ ਕਰਦਾ ਹੈ
ਇਸਦੇ ਆਪਣੇ ਲੂਪਬੈਕ ਪੰਨੇ ਉੱਤੇ। `url_client.py` ਸਟੀਕ URL ਦਿਖਾਉਂਦਾ ਹੈ, ਇਸਨੂੰ ਖੋਲ੍ਹਣ ਤੋਂ ਪਹਿਲਾਂ ਪੁੱਛਦਾ ਹੈ
ਇਹ ਬ੍ਰਾਊਜ਼ਰ ਖੋਲ੍ਹਦਾ ਹੈ, ਖੁਦ URL ਨੂੰ ਕਦੇ ਨਹੀਂ ਲਿਆਉਂਦਾ, ਅਤੇ ਨਤੀਜੇ ਲਈ ਮੂਲ ਕਾਲ ਨੂੰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ। ਪੜ੍ਹੋ
ਨਤੀਜੇ ਲਈ। ਪੜ੍ਹੋ
[ਪਾਠ ਦੀ ਵਿਆਖਿਆ](../../README.md#ask-in-the-browser-without-exposing-credentials)
ਪਹਿਲਾਂ।

```powershell
python -W error url_client.py
```

ਲਿਖੋ `open`, ਪੰਨੇ ਉੱਤੇ ਇਸ ਵਜੋਂ ਸਾਈਨ ਇਨ ਕਰੋ `local-process`, ਜਿਵੇਂ
`demo-key-12345`, ਫਿਰ ਟਰਮੀਨਲ ਵਿੱਚ Enter ਦਬਾਓ। ਉਮੀਦ ਕਰੋ
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
ਇਸ ਦੀ ਬਜਾਏ ਲਿਖੋ `decline` ਦੇਖਣ ਲਈ
`error: decline: the demo service isn't connected, so no forecast was fetched`.
URL ਛਾਪਣ ਲਈ ਸ਼ਾਮਲ ਕਰੋ `--no-browser` ਬ੍ਰਾਊਜ਼ਰ ਖੋਲ੍ਹਣ ਦੀ ਬਜਾਏ URL ਛਾਪਣ ਲਈ।

HTTP ਲਈ, `python -W error url_server.py --http` ਚੱਲਦਾ ਰੱਖੋ, ਫਿਰ ਚਲਾਓ:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

ਪੰਨੇ ਉੱਤੇ ਇਸ ਵਜੋਂ ਸਾਈਨ ਇਨ ਕਰੋ `local-alice`, ਇਹ ਉਹ ਪਛਾਣ ਹੈ ਜੋ ਇਹ ਕਲਾਇੰਟ ਭੇਜਦਾ ਹੈ।

ਦੋਵੇਂ ਕਲਾਇੰਟ ਅਸਵੀਕਾਰ ਕਰਦੇ ਹਨ `resultType` ਜਿਸਨੂੰ ਉਹ ਨਹੀਂ ਪਛਾਣਦੇ, ਇਸਨੂੰ
ਮੁਕੰਮਲ ਮੰਨਣ ਦੀ ਬਜਾਏ; ਵੇਖੋ
[ਕਾਰਵਾਈ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ resultType ਜਾਂਚੋ](../../README.md#check-resulttype-before-you-act).

## ਜਾਂਚੋ

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

ਉਮੀਦ ਕਰੋ ਕਿ ਪ੍ਰੋਟੋਕੋਲ ਦੇ ਪੰਜ ਟੈਸਟ ਪਾਸ ਹੋਣਗੇ, `Ran 27 tests` ਦੇ ਨਾਲ `OK` URL-ਮੋਡ ਲਈ
ਅਤੇ `resultType` ਟੈਸਟਾਂ ਲਈ, ਅਤੇ `preview_note` ਟੂਲ। ਟੈਸਟ ਆਪਣੇ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਦੇ ਅਤੇ ਰੋਕਦੇ ਹਨ
ਅਤੇ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਹਰ HTTP ਸਰਵਰ ਦੇ ਜਵਾਬ ਦੀ ਉਡੀਕ ਕਰਦੇ ਹਨ।
Inspector ਖੋਜ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ; SDK ਕਲਾਇੰਟ ਟੈਸਟ ਪੂਰੀ ਰਾਊਂਡ-ਟ੍ਰਿਪ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ।
ਵੇਖੋ [API ਸਰੋਤ ਅਤੇ ਸਬੂਤ](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
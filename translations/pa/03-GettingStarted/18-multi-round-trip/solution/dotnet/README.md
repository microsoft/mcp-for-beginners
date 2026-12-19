# .NET ਨਾਲ ਬਹੁ-ਦੌਰੀ ਇਨਪੁੱਟ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਸਿੱਖੋ `InputRequiredException`, ਸਮੇਂ-ਸੀਮਿਤ ਸੁਰੱਖਿਅਤ ਸਥਿਤੀ, ਅਤੇ ਇੱਕ SDK
ਐਲੀਸਿਟੇਸ਼ਨ ਹੈਂਡਲਰ ਜੋ ਵਰਤੋਂਕਾਰ ਤੋਂ ਅਸਲ ਫ਼ੈਸਲਾ ਪੁੱਛਦਾ ਹੈ। ਪੜ੍ਹੋ
[ਪਛਾਣ ਅਤੇ ਰੀਪਲੇ ਦੀਆਂ ਹੱਦਾਂ](../../README.md#protect-continuation-state).

## ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

ਸਟੈਂਡਰਡ-ਲਾਇਬ੍ਰੇਰੀ ਟੈਸਟ ਰਨਰ ਲਈ .NET SDK 10.0.404 ਅਤੇ Python 3.13.17 ਵਰਤੋ।
ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ਅਤੇ `ModelContextProtocol.AspNetCore` ਨੂੰ ਪਿੰਨ ਕੀਤਾ ਗਿਆ ਹੈ
2.4.1, ਜਿਸ ਦਾ ਨਿਸ਼ਾਨਾ ਹੈ `net10.0`. SDK ਲਈ ਸਮਰਥਨ ਦਾ ਘੱਟੋ-ਘੱਟ ਸੰਸਕਰਣ 2.0.0 ਹੈ; ਇਹ ਨਮੂਨਾ ਵਰਤਦਾ ਹੈ
ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਨਵਾਂ ਟਾਰਗੇਟ। ਕੰਪਾਈਲੇਸ਼ਨ ਦੌਰਾਨ ਚੇਤਾਵਨੀਆਂ ਨੂੰ ਤਰੁੱਟੀਆਂ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ।

## ਚਲਾਓ

```powershell
dotnet run --no-build -- --client
```

ਉਮੀਦ ਕਰੋ `input_required: original request has ended`. ਟਾਈਪ ਕਰੋ `brief` ਜਦੋਂ
ਪੁੱਛਿਆ ਜਾਵੇ, ਤਾਂ ਫਿਰ ਉਮੀਦ ਕਰੋ `complete: brief note about MCP`. ਇਸ ਨਾਲ ਦੁਹਰਾਓ `decline`
ਜਾਂ `cancel`; ਕਿਸੇ ਨੋਟ ਦੀ ਉਮੀਦ ਨਾ ਕਰੋ। SDK ਸਥਿਤੀ ਨੂੰ ਵਾਪਸ ਦਿੰਦਾ ਹੈ ਅਤੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਸਿਰਫ਼ ਉਦੋਂ ਕਰਦਾ ਹੈ ਜਦੋਂ
ਹੈਂਡਲਰ ਵਰਤੋਂਕਾਰ ਦਾ ਫ਼ੈਸਲਾ ਵਾਪਸ ਕਰਦਾ ਹੈ।

HTTP ਲਈ, ਇਸ ਸਰਵਰ ਨੂੰ ਚੱਲਦਾ ਰਹਿਣ ਦਿਓ:

```powershell
dotnet run --no-build -- --http
```

ਇੱਕ ਹੋਰ ਟਰਮੀਨਲ ਵਿੱਚ:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

ਇੰਟਰੈਕਸ਼ਨ ਉਹੀ ਹੈ। Ctrl+C ਨਾਲ ਸਰਵਰ ਬੰਦ ਕਰੋ।

## ਤਸਦੀਕ ਕਰੋ

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

ਉਮੀਦ ਕਰੋ ਕਿ ਪੰਜ ਟੈਸਟ ਪਾਸ ਹੋਣ ਅਤੇ `preview_note` ਟੂਲ। ਟੈਸਟ ਆਪਣੇ ਸਰਵਰਾਂ ਨੂੰ ਚਾਲੂ ਅਤੇ ਬੰਦ ਕਰਦੇ ਹਨ।
ਆਪਣੇ। Inspector ਖੋਜ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ; SDK ਕਲਾਇੰਟ ਟੈਸਟ ਪੂਰੇ ਦੌਰ ਦੇ ਲੈਣ-ਦੇਣ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ।
ਵੇਖੋ [API ਸਰੋਤ ਅਤੇ ਸਬੂਤ](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
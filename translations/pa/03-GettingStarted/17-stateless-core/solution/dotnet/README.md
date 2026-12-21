# .NET ਨਾਲ ਸਟੇਟਲੈੱਸ ਕੋਰ

ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਅਸਲ ਖੋਜ, ਹਰ ਬੇਨਤੀ ਲਈ ਮੈਟਾਡਾਟਾ, ਸਪਸ਼ਟ ਹੈਂਡਲ ਅਤੇ ਰੈਪਲਿਕਾਵਾਂ ਵਿਚਕਾਰ
ਅਧਿਕਾਰਕਰਨ। ਪੜ੍ਹੋ [ਪਾਠ ਅਤੇ ਸਿਰਫ਼ ਸਥਾਨਕ ਪਛਾਣ ਬਾਰੇ ਚੇਤਾਵਨੀ](../../README.md)
HTTP ਮੋਡ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ।

## ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

ਸਟੈਂਡਰਡ-ਲਾਇਬ੍ਰੇਰੀ ਟੈਸਟ ਰਨਰ ਲਈ .NET SDK 10.0.404 ਅਤੇ Python 3.13.17 ਵਰਤੋ।
ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ਅਤੇ `ModelContextProtocol.AspNetCore` ਨੂੰ ਪਿੰਨ ਕੀਤਾ ਗਿਆ ਹੈ
2.4.1, ਜੋ ਟਾਰਗੇਟ ਕਰਦਾ ਹੈ `net10.0`. SDK ਲਈ ਘੱਟੋ-ਘੱਟ ਸਮਰਥਿਤ ਵਰਜਨ 2.0.0 ਹੈ; ਇਹ ਨਮੂਨਾ ਵਰਤਦਾ ਹੈ
ਨਵਾਂ ਰਿਪੋਜ਼ਟਰੀ ਟਾਰਗੇਟ। ਕੰਪਾਇਲੇਸ਼ਨ ਦੌਰਾਨ ਚੇਤਾਵਨੀਆਂ ਨੂੰ ਗਲਤੀਆਂ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ।

## ਚਲਾਓ

```powershell
dotnet run --no-build -- --client
```

ਉਮੀਦ ਕਰੋ `Discovered 2026-07-28`, ਦੋਵੇਂ ਟੂਲਾਂ ਦੇ ਨਾਮ, ਅਤੇ ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਨਤੀਜਾ `guide`.
ਕਲਾਇੰਟ ਰੀਵਿਜ਼ਨ ਨੂੰ ਪਿੰਨ ਕਰਦਾ ਹੈ ਅਤੇ ਪੁਰਾਣੇ ਫਾਲਬੈਕ ਤੋਂ ਬਿਨਾਂ ਅਸਲ ਖੋਜ ਕਰਦਾ ਹੈ।

HTTP ਲਈ, ਇਸ ਸਰਵਰ ਨੂੰ ਚੱਲਦਾ ਰੱਖੋ:

```powershell
dotnet run --no-build -- --http
```

ਕਿਸੇ ਹੋਰ ਟਰਮੀਨਲ ਵਿੱਚ:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

ਇੱਕ JSON ਨਤੀਜੇ ਦੀ ਉਮੀਦ ਕਰੋ ਜਿਸ ਵਿੱਚ `guide`. ਟੈਸਟ ਜਾਂਚਦੇ ਹਨ ਕਿ ਬਣਾਉਣ ਅਤੇ
ਜਾਰੀ ਰੱਖਣ ਲਈ ਵੱਖ-ਵੱਖ ਰੈਪਲਿਕਾਵਾਂ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਸਰਵਰ ਨੂੰ Ctrl+C ਨਾਲ ਰੋਕੋ।

## ਜਾਂਚੋ

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

ਪੰਜ ਟੈਸਟਾਂ ਦੇ ਪਾਸ ਹੋਣ ਅਤੇ ਸੂਚੀਬੱਧ ਦੋ ਟੂਲਾਂ ਦੀ ਉਮੀਦ ਕਰੋ। ਟੈਸਟ ਆਪਣੇ
ਸਰਵਰ ਚਾਲੂ ਅਤੇ ਬੰਦ ਕਰਦੇ ਹਨ। API ਦਾ ਸਰੋਤ ਅਤੇ ਸਬੂਤਾਂ ਦੀਆਂ ਸੀਮਾਵਾਂ ਇਸ ਵਿੱਚ ਹਨ [ਪਾਠ](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
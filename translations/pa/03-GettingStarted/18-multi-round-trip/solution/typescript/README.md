# TypeScript ਵਿੱਚ ਬਹੁ-ਰਾਊਂਡ-ਟ੍ਰਿਪ ਇਨਪੁੱਟ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਵਿਸ਼ੇਸ਼ਤਾ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਟਾਈਪ ਕੀਤੇ elicitation ਸਹਾਇਕ, ਦਸਤਖ਼ਤ ਕੀਤੀ ਸਥਿਤੀ, ਸਪਸ਼ਟ ਯੂਜ਼ਰ ਇਨਪੁੱਟ ਅਤੇ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਬਾਰੇ ਸਿੱਖੋ
ਨਵੀਂ ID ਨਾਲ। ਪੜ੍ਹੋ [ਪਛਾਣ ਅਤੇ ਰੀਪਲੇ ਦੀਆਂ ਹੱਦਾਂ](../../README.md#protect-continuation-state).

## ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

ਸਟੈਂਡਰਡ-ਲਾਇਬ੍ਰੇਰੀ ਟੈਸਟ ਰਨਰ ਲਈ Node.js 26.14.0 ਅਤੇ Python 3.13.17 ਵਰਤੋ।
ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
npm ci
npm run build
```

ਮੋਡੀਊਲਰ ਕਲਾਇੰਟ/ਸਰਵਰ/ਕੋਰ ਪੈਕੇਜ 2.4.0 'ਤੇ ਪਿੰਨ ਕੀਤੇ ਗਏ ਹਨ, Node ਅਡੈਪਟਰ
2.1.2 'ਤੇ, Zod 4.6.7 'ਤੇ, ਅਤੇ TypeScript 6.0.3 'ਤੇ ਪਿੰਨ ਹਨ। ਮੋਡੀਊਲਰ SDK ਲਈ ਘੱਟੋ-ਘੱਟ ਸਮਰਥਿਤ ਵਰਜਨ
2.0.0 ਹੈ; ਇਹ ਨਮੂਨਾ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਨਵਾਂ ਟਾਰਗੇਟ ਵਰਤਦਾ ਹੈ।

ਇਹ `cross-spawn` ਓਵਰਰਾਈਡ upstream ਦੇ 7.1.1 ਰਿਲੀਜ਼ ਕਮਿਟ ਨੂੰ ਪਿੰਨ ਕਰਦਾ ਹੈ
`f408280b07671b1c24d22c7282259016da80403a`, ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਰਵਾਇਤ ਅਨੁਸਾਰ
ਪੈਚ ਕੀਤੀ Windows ਪ੍ਰੋਸੈਸ-ਸਪੌਨਿੰਗ ਡਿਪੈਂਡੈਂਸੀ ਲਈ। npm ਲੌਕਫ਼ਾਈਲ ਦੀ
ਆਰਕਾਈਵ ਇਕਸਾਰਤਾ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ; TLS ਬਾਈਪਾਸ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

## ਚਲਾਓ

```powershell
npm run client
```

ਉਮੀਦ ਕਰੋ `input_required: original request has ended`। ਟਾਈਪ ਕਰੋ `brief` ਜਦੋਂ
ਪ੍ਰੰਪਟ ਆਵੇ। `complete:` ਦੀ ਸਮੱਗਰੀ ਐਰੇ ਵਿੱਚ `brief note about MCP`.
ਦੁਹਰਾਓ `decline` ਜਾਂ `cancel`; ਬਿਨਾਂ ਨੋਟ ਦੇ ਤਰੁੱਟੀ ਨਤੀਜੇ ਦੀ ਉਮੀਦ ਕਰੋ।

HTTP ਲਈ, ਇਸ ਸਰਵਰ ਨੂੰ ਚੱਲਦਾ ਰੱਖੋ:

```powershell
npm start -- --http
```

ਕਿਸੇ ਹੋਰ ਟਰਮੀਨਲ ਵਿੱਚ:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

ਇੰਟਰੈਕਸ਼ਨ ਉਹੀ ਹੈ। Ctrl+C ਨਾਲ ਸਰਵਰ ਰੋਕੋ।

## ਜਾਂਚ ਕਰੋ

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

ਪੰਜ ਟੈਸਟ ਪਾਸ ਹੋਣ ਅਤੇ `preview_note` ਟੂਲ ਦੀ ਉਮੀਦ ਕਰੋ। ਟੈਸਟ ਆਪਣੇ ਸਰਵਰ ਚਾਲੂ ਅਤੇ ਬੰਦ ਕਰਦੇ ਹਨ।
ਉਨ੍ਹਾਂ ਦੇ ਆਪਣੇ ਸਰਵਰ। Inspector ਖੋਜ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ; SDK ਕਲਾਇੰਟ ਟੈਸਟ ਪੂਰੇ ਰਾਊਂਡ ਟ੍ਰਿਪ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ। ਵੇਖੋ
ਦੇਖੋ [API ਸਰੋਤ ਅਤੇ ਸਬੂਤ](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
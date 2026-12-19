# ਐਂਟਰਪ੍ਰਾਈਜ਼ ਪ੍ਰਮਾਣੀਕਰਨ ਲੈਬ: TypeScript ਹੱਲ

> ਇਹ ਪਾਠ ਇਸਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ ਪੋਰਟ ਲੈਬ ਦੇ ਮੁੱਖ ਕਰਾਰ ਨੂੰ ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰ ਚਲਾਉਂਦਾ ਹੈ, ਉਹੀ ਸਥਾਨਕ ਜਾਰੀਕਰਤਾਵਾਂ ਨਾਲ,
ਆਡੀਅੰਸਾਂ ਅਤੇ ਕਲਾਇੰਟ IDs ਨਾਲ, ਜਿਵੇਂ [Python ਹੱਲ](../python/README.md). ਇਸਨੂੰ
MCP ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਬਜਾਏ ਟੋਕਨ ਜਾਰੀ ਕਰਨ ਅਤੇ ਜਾਂਚਾਂ ਨੂੰ ਕਵਰ ਕਰਨ ਕਰਕੇ MCP SDK ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। ਹਰ ਵਾਰ ਚਲਾਉਣ 'ਤੇ ਇਸ ਦੀਆਂ ਦਸਤਖ਼ਤ ਕਰਨ ਵਾਲੀਆਂ ਕੁੰਜੀਆਂ ਬਣਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਕੋਈ
ਕੁੰਜੀਆਂ ਨਹੀਂ ਹੁੰਦੀਆਂ।
ਕੁੰਜੀਆਂ।

## ਪੂਰਵ-ਲੋੜਾਂ

- Node.js 26.14.0
- ਕੋਈ ਕਲਾਉਡ ਸਰੋਤ, ਖਾਤੇ ਜਾਂ ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਨਹੀਂ

## ਇਸਨੂੰ ਚਲਾਓ

ਇਸ ਫੋਲਡਰ ਤੋਂ ਇਹ ਚਲਾਓ:

```powershell
npm ci
npm run build
npm test
```

ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਨਤੀਜਾ ਵੇਖੋ `tests 13`, `pass 13`ਅਤੇ `fail 0`. ਹਰ ਦ੍ਰਿਸ਼ ਦਾ ਟੋਕਨ-ਰਹਿਤ ਸਾਰ ਪ੍ਰਿੰਟ ਕਰਨ ਲਈ, ਚਲਾਓ
ਟੋਕਨ-ਰਹਿਤ ਸਾਰ, ਚਲਾਓ `npm start`.

## ਟੈਸਟ ਕੀ ਸਾਬਤ ਕਰਦੇ ਹਨ

ਹਰ ਟੈਸਟ ਦੇ ਅੰਤ ਵਿੱਚ ਇੱਕ ਆਡਿਟ ਹੁੰਦਾ ਹੈ, ਜੋ `src/audit.ts`ਜਾਂਚਦਾ ਹੈ ਕਿ ਹਰ ਟੋਕਨ
ਜਾਰੀ ਕੀਤਾ ਗਿਆ ਜਾਂ ਸਵੀਕਾਰਿਆ ਗਿਆ ਸੀ, ਅਤੇ ਜੇ ਕੋਈ ਵੀ ਪ੍ਰਵਾਹ ਪਹੁੰਚ ਨੂੰ ਵਧਾਉਂਦਾ ਹੈ ਤਾਂ ਗਲਤੀ ਦਿੰਦਾ ਹੈ। ਜਿਸ ਪ੍ਰਵਾਹ ਨੂੰ ਰੁਕਣਾ ਚਾਹੀਦਾ ਹੈ, ਉਸ ਵਿੱਚ
ਟੋਕਨ ਜਵਾਬ ਅਤੇ ਟੂਲ ਨਤੀਜਾ ਵੀ ਨਹੀਂ ਹੁੰਦਾ।

| ਮਾਪਦੰਡ | ਟੈਸਟ |
| --- | --- |
| ID-JAG ਅਦਲਾ-ਬਦਲੀ ਵਿੱਚ ਤਿੰਨ ਵੱਖ-ਵੱਖ ਆਡੀਅੰਸ, ਅਤੇ MCP ਸਰਵਰ ਵੱਲੋਂ ID-JAG ਨੂੰ ਰੱਦ ਕਰਨਾ | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲ ਟੋਕਨ ਵਿੱਚ ਕੋਈ ਯੂਜ਼ਰ ਵਿਸ਼ਾ ਨਹੀਂ ਹੁੰਦਾ ਅਤੇ ਇਹ ਯੂਜ਼ਰ-ਸੌਂਪੇ ਟੂਲ ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰ ਸਕਦਾ | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| ਗਲਤ ਆਡੀਅੰਸ ਵਾਲਾ ਟੋਕਨ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਜਦਕਿ ਸਹੀ ਆਡੀਅੰਸ ਵਾਲਾ ਕੰਟਰੋਲ ਟੋਕਨ ਸਵੀਕਾਰ ਹੁੰਦਾ ਹੈ | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| ਜਦੋਂ EMA ਦਾ ਇਸ਼ਤਿਹਾਰ ਨਾ ਹੋਵੇ ਤਾਂ ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ ਵੱਲ ਮੁੜਨਾ | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| ਜਦੋਂ EMA ਲਾਜ਼ਮੀ ਹੋਵੇ ਜਾਂ ਕੋਈ ਫਾਲਬੈਕ ਨਾ ਹੋਵੇ, ਤਾਂ ਸਾਫ਼-ਸੁਥਰੀ ਅਸਫਲਤਾ | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| ਇੱਕ RFC 9207 `iss` ਮੇਲ ਨਾ ਖਾਣ 'ਤੇ ਕਿਸੇ ਵੀ ਟੋਕਨ ਬੇਨਤੀ ਤੋਂ ਪਹਿਲਾਂ ਕਲਾਇੰਟ ਰੁਕ ਜਾਂਦਾ ਹੈ | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| ਅਸਵੀਕਾਰ ਕੀਤਾ ਗਿਆ ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ ਉਹੀ ਸਕੋਪਾਂ ਨਾਲ ਮੁੜ ਅਧਿਕਾਰ ਪ੍ਰਾਪਤ ਕਰਨ ਵੱਲ ਲੈ ਜਾਂਦਾ ਹੈ | `handles a declined refresh token by re-authorizing with the same scopes` |
| ਕੋਈ `offline_access` ਬੇਨਤੀ ਨਹੀਂ ਹੁੰਦੀ ਜਦੋਂ AS ਇਸਨੂੰ ਸੂਚੀਬੱਧ ਨਹੀਂ ਕਰਦਾ | `doesn't ask for offline_access when the AS doesn't list it` |
| ਰਿਫ੍ਰੈਸ਼ ਕਦੇ ਵੀ ਸਕੋਪ ਨਹੀਂ ਜੋੜਦਾ | `never lets a refresh add scopes` |
| SEP-2351 ਕ੍ਰਮ ਵਿੱਚ ਪਾਥ ਵਾਲੇ ਮੈਟਾਡਾਟਾ URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| ਕ੍ਰੈਡੈਂਸ਼ਲ ਜਾਰੀਕਰਤਾ ਦੇ ਆਧਾਰ 'ਤੇ ਕੁੰਜੀਬੱਧ ਹੁੰਦੇ ਹਨ | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE ਨਾਲ ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ, `resource`ਅਤੇ ਸਟੈਪ-ਅੱਪ | `user delegation steps up to notes:write and acts for Alice` |

ਜੇ ਤੁਸੀਂ `iss` ਤੁਲਨਾ ਨੂੰ `checkAuthorizationResponse` ਵਿੱਚੋਂ
`src/client.ts`ਹਟਾ ਦਿਓ, ਤਾਂ RFC 9207 ਦੇ ਦੋਵੇਂ ਟੈਸਟ ਅਸਫਲ ਹੋ ਜਾਂਦੇ ਹਨ।

## ਇਹ ਪੋਰਟ ਕੀ ਦੁਹਰਾਉਂਦਾ ਨਹੀਂ

Python ਲੈਬ ਵਿੱਚ ਇਹ ਵੀ ਸ਼ਾਮਲ ਹਨ, ਪਰ ਇਸ ਪੋਰਟ ਵਿੱਚ ਨਹੀਂ:

- ਫਿਕਸਚਰਾਂ ਦੇ ਵਿਰੁੱਧ MCP Python SDK ਦੇ ਪ੍ਰਮਾਣੀਕਰਨ ਪ੍ਰਦਾਤਾ
- ਸਰਵਰ ਦੇ ਹਿਲਣ ਤੋਂ ਬਾਅਦ CIMD ਅਤੇ DCR ਰਜਿਸਟ੍ਰੇਸ਼ਨ, ਅਤੇ DCR `application_type`
- ID-JAG ਕਲੇਮ ਉਲੰਘਣਾਵਾਂ ਅਤੇ IdP ਗਰੁੱਪ ਨੀਤੀ ਦੀਆਂ ਸਾਰਣੀਆਂ
- ਇੱਕ ਟੈਸਟ ਜੋ ਅਣਮੇਲ `Mcp-Method` ਜਾਂ `Mcp-Name` ਹੈਡਰ ਭੇਜਦਾ ਹੈ।
  ਸਰੋਤ ਸਰਵਰ ਉਹਨਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਪਰ ਇਸ ਪੋਰਟ ਦਾ ਕੋਈ ਟੈਸਟ ਅਣਮੇਲ ਨਹੀਂ ਭੇਜਦਾ।
- ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਅਤੇ README ਦੀ ਇਕਸਾਰਤਾ ਜਾਂਚਾਂ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
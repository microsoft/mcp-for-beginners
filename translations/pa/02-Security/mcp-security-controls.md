# MCP ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**ਪੱਧਰ:** ਉੱਚ-ਪੱਧਰੀ ਸੰਦਰਭ। **ਅੰਦਾਜ਼ਨ ਸਮਾਂ:** ਸੈਟਅੱਪ ਤੋਂ ਬਿਨਾਂ 40 ਮਿੰਟ।

**ਪੂਰਵ-ਸ਼ਰਤਾਂ:** ਪਹਿਲਾਂ ਪੂਰਾ ਕਰੋ [ਸੁਰੱਖਿਆ ਪਾਠ](./README.md) ਅਤੇ
[ਸੁਰੱਖਿਆ ਦੇ ਸਰਵੋਤਮ ਅਭਿਆਸਾਂ ਬਾਰੇ ਸੰਦਰਭ](./mcp-security-best-practices.md) ।
ਟੋਕਨ ਦਾ **ਆਡੀਅੰਸ** ਉਸ ਸੇਵਾ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ ਜਿਸ ਲਈ ਇਹ ਹੈ; **ਸਕੋਪ** ਇਜਾਜ਼ਤਸ਼ੁਦਾ ਕਾਰਵਾਈ ਦਾ
ਨਾਮ ਦਿੰਦਾ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੇ [ਉੱਨਤ ਸ਼ਬਦ](./README.md#terms-for-the-advanced-references)
OAuth ਅਤੇ ਬੇਨਤੀ-ਮਾਡਲ ਦੇ ਉਹ ਸ਼ਬਦ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਹਨ ਜੋ ਹੇਠਾਂ ਵਰਤੇ ਗਏ ਹਨ। YAML ਬਲਾਕ
ਉਦਾਹਰਨ ਵਜੋਂ ਦਿੱਤੀਆਂ ਨੀਤੀਆਂ ਹਨ, ਚਲਾਉਣਯੋਗ ਸੰਰਚਨਾ ਨਹੀਂ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਸੰਦਰਭ ਨੂੰ ਪੜ੍ਹਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- ਮੰਗੀ ਗਈ ਕਾਰਵਾਈ ਨੂੰ ਅਧਿਕਾਰ-ਜਾਂਚ, ਸਥਿਤੀ ਅਤੇ ਸਮੱਗਰੀ-ਸੰਭਾਲ ਨਿਯੰਤਰਣਾਂ ਨਾਲ ਜੋੜਨਾ।
- ਪਛਾਣਨਾ ਕਿ ਕੋਈ ਨਿਯੰਤਰਣ ਕੀ ਕਰਦਾ ਹੈ ਅਤੇ ਕਿਸ ਚੀਜ਼ ਦੀ ਸੁਤੰਤਰ ਜਾਂਚ ਅਜੇ ਵੀ ਲੋੜੀਂਦੀ ਹੈ।

## ਨਿਯੰਤਰਣਾਂ ਦੀ ਵਰਤੋਂ

ਪਹਿਲੀ ਸਮੀਖਿਆ ਲਈ, ਭਾਗ 1–4 ਪੜ੍ਹੋ: ਬੇਨਤੀ ਅਧਿਕਾਰ-ਜਾਂਚ, ਟੋਕਨ, ਸਥਿਤੀ,
ਅਤੇ ਗੈਰ-ਭਰੋਸੇਯੋਗ ਸਮੱਗਰੀ। ਕੋਈ ਅਸਲ ਕਾਰਵਾਈ ਚੁਣੋ ਅਤੇ ਦਰਜ ਕਰੋ ਕਿ ਕਾਲਰ ਕੌਣ ਹੈ,
ਸਰੋਤ ਕੀ ਹੈ, ਲੋੜੀਂਦੀ ਇਜਾਜ਼ਤ ਕਿਹੜੀ ਹੈ ਅਤੇ ਤਸਦੀਕ ਅਸਫਲ ਹੋਣ 'ਤੇ ਕੀ ਹੁੰਦਾ ਹੈ।
ਭਾਗ 5–9 ਵਿੱਚ ਹੋਰ ਜਟਿਲ ਪ੍ਰਣਾਲੀਆਂ ਲਈ ਵਾਧੂ ਪ੍ਰੌਕਸੀ, ਅਲੱਗਾਵ, ਸਪਲਾਈ-ਚੇਨ ਅਤੇ ਸੰਚਾਲਨ
ਨਿਯੰਤਰਣ ਸ਼ਾਮਲ ਹਨ।

**ਜਾਂਚ:** ਇੱਕ ਕਾਲਰ ਕੋਲ ਵੈਧ ਟੋਕਨ ਹੈ ਅਤੇ ਇੱਕ ਹੋਰ ਵਰਤੋਂਕਾਰ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈਂਡਲ ਹੈ।
ਕੀ ਸਰਵਰ ਉਸ ਵਰਤੋਂਕਾਰ ਦਾ ਡਾਟਾ ਵਾਪਸ ਕਰ ਸਕਦਾ ਹੈ? ਨਹੀਂ। ਉਸਨੂੰ ਜਾਂਚਣਾ ਲਾਜ਼ਮੀ ਹੈ ਕਿ ਪ੍ਰਮਾਣਿਤ
ਕਾਲਰ ਨੂੰ ਉਹ ਹੈਂਡਲ ਵਰਤਣ ਦੀ ਇਜਾਜ਼ਤ ਹੈ; ਅੰਦਾਜ਼ਾ ਲਗਾਉਣ ਵਿੱਚ ਔਖਾ ਹੈਂਡਲ ਮਾਲਕੀ ਦਾ ਸਬੂਤ ਨਹੀਂ।
ਉਦਾਹਰਨ ਵਾਲੇ YAML ਨੂੰ ਉਤਪਾਦਨ ਸੰਰਚਨਾ ਵਿੱਚ ਨਕਲ ਨਾ ਕਰੋ।

> **ਮੌਜੂਦਾ ਮਿਆਰ:** ਇਹ ਦਸਤਾਵੇਜ਼ ਦਰਸਾਉਂਦਾ ਹੈ
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ਅਤੇ ਅਧਿਕਾਰਤ
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

ਇਨ੍ਹਾਂ ਨਿਯੰਤਰਣਾਂ ਦੇ ਨਾਲ [ਮੌਜੂਦਾ ਅਧਿਕਾਰ-ਜਾਂਚ ਲੋੜਾਂ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ਅਤੇ ਮੋਡੀਊਲ ਦੀ [ਬੇਨਤੀ-ਮਾਡਲ ਅਤੇ OAuth ਜਾਂਚ-ਸੂਚੀ](./README.md#secure-the-current-request-model)
ਦੀ ਵਰਤੋਂ ਕਰੋ। ਚਲਾਉਣਯੋਗ [ਅਧਿਕਾਰ-ਜਾਂਚ ਨਮੂਨਾ](./samples/cimd-dcr-auth/README.md)
ਆਧੁਨਿਕ-ਕੇਵਲ HTTP ਸਰਵਿੰਗ ਨਾਲ SDK 2.4.0 ਵਰਤਦਾ ਹੈ।

## ਬੇਨਤੀ ਦੀਆਂ ਹੱਦਾਂ

ਹਰੇਕ POST ਦੀ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਅਧਿਕਾਰ-ਜਾਂਚ ਕਰੋ। ਰਾਖਵੇਂ ਪ੍ਰਤੀ-ਬੇਨਤੀ `_meta`
ਖੇਤਰਾਂ ਅਤੇ ਮਿਲਦੇ-ਜੁਲਦੇ `MCP-Protocol-Version`, `Mcp-Method`ਨੂੰ, ਅਤੇ ਲਾਗੂ
`Mcp-Name` ਹੈਡਰਾਂ ਨੂੰ ਜਾਂਚੋ। ਤਸਦੀਕ ਕਰੋ `Host` ਅਤੇ ਮੌਜੂਦ `Origin`ਨੂੰ ਵੀ, ਭਾਵੇਂ ਪਿੱਛੇ
ਪ੍ਰੌਕਸੀ ਹੋਵੇ; ਅੱਗੇ ਭੇਜੇ ਗਏ ਹੈਡਰਾਂ 'ਤੇ ਸਿਰਫ਼ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਭਰੋਸੇਯੋਗ ਪ੍ਰੌਕਸੀ ਤੋਂ ਆਉਣ 'ਤੇ ਹੀ ਭਰੋਸਾ ਕਰੋ।
MCP ਵਿੱਚ ਕੋਈ ਸ਼ੁਰੂਆਤੀ ਹੈਂਡਸ਼ੇਕ, ਸੈਸ਼ਨ ID, GET ਇਵੈਂਟ ਐਂਡਪੋਇੰਟ ਜਾਂ
ਪੂਰੇ ਸੈਸ਼ਨ ਲਈ ਅਧਿਕਾਰ-ਇਜਾਜ਼ਤ ਨਹੀਂ ਹੁੰਦੀ `2026-07-28`.

ਸਮਰੱਥਾਵਾਂ ਲਈ `server/discover` ਦੀ ਵਰਤੋਂ ਕਰੋ। ਕਾਲਰ 'ਤੇ ਨਿਰਭਰ ਕੈਸ਼ ਕੀਤੇ ਨਤੀਜਿਆਂ ਨੂੰ
ਨਿੱਜੀ ਰੱਖੋ (`cacheScope: "private"`); `ttlMs` ਤਾਜ਼ਗੀ ਦਾ ਸੰਕੇਤ ਹੈ, ਇਜਾਜ਼ਤ
ਨੂੰ ਅਣਡਿੱਠਾ ਕਰਨ ਦਾ ਜਾਇਜ਼ਾ ਨਹੀਂ। ਨਤੀਜੇ `resultType`ਵਰਤਦੇ ਹਨ; MRTR ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ਾਂ ਨਾਲ
`inputResponses` ਅਤੇ ਅਪਾਰਦਰਸ਼ੀ `requestState` ਆਉਂਦੇ ਹਨ ਅਤੇ ਮੂਲ ਕਾਲ ਵਾਂਗ ਹੀ ਅਧਿਕਾਰ-ਜਾਂਚ
ਲਾਜ਼ਮੀ ਹੈ। ਸੰਵੇਦਨਸ਼ੀਲ ਸਥਿਤੀ ਨੂੰ ਛੇੜਛਾੜ,
ਵੱਖ-ਵੱਖ ਵਰਤੋਂਕਾਰਾਂ ਵੱਲੋਂ ਮੁੜ ਵਰਤੋਂ, ਮਿਆਦ ਖ਼ਤਮ ਹੋਣ ਅਤੇ ਰੀਪਲੇ ਤੋਂ ਬਚਾਓ।

ਮਾਡਲ ਕਾਂਟੈਕਸਟ ਪ੍ਰੋਟੋਕੋਲ (MCP) ਵਿੱਚ ਰਵਾਇਤੀ ਸਾਫਟਵੇਅਰ ਸੁਰੱਖਿਆ ਅਤੇ AI-ਵਿਸ਼ੇਸ਼ ਖ਼ਤਰਿਆਂ ਦੋਹਾਂ ਨੂੰ ਸੰਬੋਧਨ ਕਰਨ ਵਾਲੇ ਬਿਹਤਰ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣਾਂ ਨਾਲ ਕਾਫ਼ੀ ਵਿਕਾਸ ਹੋਇਆ ਹੈ। ਇਹ ਦਸਤਾਵੇਜ਼ OWASP MCP Top 10 ਫਰੇਮਵਰਕ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਸੁਰੱਖਿਅਤ MCP ਲਾਗੂਕਰਨਾਂ ਲਈ ਵਿਆਪਕ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ ਦਿੰਦਾ ਹੈ।

## 🏔️ ਅਮਲੀ ਸੁਰੱਖਿਆ ਸਿਖਲਾਈ

ਅਮਲੀ, ਕਰ ਕੇ ਸਿੱਖਣ ਵਾਲੇ ਸੁਰੱਖਿਆ ਲਾਗੂਕਰਨ ਦਾ ਤਜਰਬਾ ਲੈਣ ਲਈ, ਅਸੀਂ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ **[MCP Security Summit Workshop (ਸ਼ੇਰਪਾ)](https://azure-samples.github.io/sherpa/)** — ਇਹ "ਕਮਜ਼ੋਰ → ਸ਼ੋਸ਼ਣ → ਹੱਲ → ਤਸਦੀਕ" ਵਿਧੀ ਨਾਲ Azure ਵਿੱਚ MCP ਸਰਵਰਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਕਰਨ ਲਈ ਕਦਮ-ਦਰ-ਕਦਮ ਮੁਹਿੰਮ ਹੈ।

ਇਸ ਦਸਤਾਵੇਜ਼ ਦੇ ਸਾਰੇ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ ਮੇਲ ਖਾਂਦੇ ਹਨ **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, ਨਾਲ, ਜੋ OWASP MCP Top 10 ਖ਼ਤਰਿਆਂ ਲਈ ਸੰਦਰਭ ਆਰਕੀਟੈਕਚਰ ਅਤੇ Azure-ਵਿਸ਼ੇਸ਼ ਲਾਗੂਕਰਨ ਮਾਰਗਦਰਸ਼ਨ ਦਿੰਦੀ ਹੈ।

## **ਲਾਜ਼ਮੀ ਸੁਰੱਖਿਆ ਲੋੜਾਂ**

### **MCP Specification ਦੀਆਂ ਅਹਿਮ ਮਨਾਹੀਆਂ:**

> **ਮਨਾਹੀ**: MCP ਸਰਵਰਾਂ ਨੂੰ **ਬਿਲਕੁਲ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** ਉਹ ਟੋਕਨ ਸਵੀਕਾਰ ਜੋ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ MCP ਸਰਵਰ ਲਈ ਜਾਰੀ ਨਾ ਕੀਤੇ ਗਏ ਹੋਣ
>
> **ਮਨਾਹੀ**: MCP ਸਰਵਰਾਂ ਨੂੰ **ਬਿਲਕੁਲ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** ਸਥਿਤੀ ਹੈਂਡਲ ਦਾ ਕਬਜ਼ਾ ਹੋਣ ਨੂੰ ਪ੍ਰਮਾਣਿਕਤਾ ਮੰਨਣਾ
>
> **ਲਾਜ਼ਮੀ**: ਅਧਿਕਾਰ-ਜਾਂਚ ਲਾਗੂ ਕਰਨ ਵਾਲੇ MCP ਸਰਵਰਾਂ ਨੂੰ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਆਉਣ ਵਾਲੀਆਂ ਸਾਰੀਆਂ ਬੇਨਤੀਆਂ ਦੀ ਤਸਦੀਕ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ
>
> **ਲਾਜ਼ਮੀ**: ਸਥਿਰ ਤੀਜੀ-ਧਿਰ ਕਲਾਇੰਟ ID ਵਰਤਣ ਵਾਲੇ MCP ਪ੍ਰੌਕਸੀ ਸਰਵਰਾਂ ਨੂੰ
> **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਅਧਿਕਾਰ-ਜਾਣਕਾਰੀ ਅੱਗੇ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਹਰੇਕ MCP ਕਲਾਇੰਟ ਲਈ ਸਹਿਮਤੀ ਲੈਣੀ ਚਾਹੀਦੀ ਹੈ

---

## 1. **ਪ੍ਰਮਾਣਿਕਤਾ ਅਤੇ ਅਧਿਕਾਰ-ਜਾਂਚ ਨਿਯੰਤਰਣ**

### **ਬਾਹਰੀ ਪਛਾਣ ਪ੍ਰਦਾਤਾ ਏਕੀਕਰਨ**

**MCP Specification `2026-07-28`** MCP ਸਰਵਰਾਂ ਨੂੰ ਸੌਂਪਣ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ
ਬਾਹਰੀ ਪਛਾਣ ਪ੍ਰਦਾਤਾਵਾਂ ਨੂੰ ਪ੍ਰਮਾਣਿਕਤਾ। HTTP
ਟ੍ਰਾਂਸਪੋਰਟਾਂ ਲਈ ਅਧਿਕਾਰ-ਜਾਂਚ ਹਰੇਕ ਬੇਨਤੀ 'ਤੇ ਕੀਤੀ ਜਾਂਦੀ ਹੈ; ਸਥਾਨਕ stdio ਸਰਵਰ ਪ੍ਰਮਾਣ-ਪੱਤਰ
ਇਸ ਦੀ ਬਜਾਏ ਆਪਣੇ ਵਾਤਾਵਰਣ ਤੋਂ ਲੈਂਦੇ ਹਨ।

**ਸੰਬੋਧਿਤ OWASP MCP ਖ਼ਤਰਾ**: [MCP07 - ਨਾਕਾਫ਼ੀ ਪ੍ਰਮਾਣਿਕਤਾ ਅਤੇ ਅਧਿਕਾਰ-ਜਾਂਚ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**ਸੁਰੱਖਿਆ ਲਾਭ:**
1. **ਕਸਟਮ ਪ੍ਰਮਾਣਿਕਤਾ ਦੇ ਖ਼ਤਰੇ ਘਟਾਉਂਦਾ ਹੈ**: ਆਪਣਾ ਪਛਾਣ ਪ੍ਰਦਾਤਾ ਲਾਗੂ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ; ਫਿਰ ਵੀ ਤੁਹਾਡੇ ਸਰਵਰ ਨੂੰ ਟੋਕਨਾਂ ਦੀ ਤਸਦੀਕ ਅਤੇ ਇਜਾਜ਼ਤਾਂ ਲਾਗੂ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ
2. **ਉਦਯੋਗ-ਪੱਧਰੀ ਸੁਰੱਖਿਆ**: ਉੱਨਤ ਸੁਰੱਖਿਆ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਾਲੇ Microsoft Entra ID ਵਰਗੇ ਸਥਾਪਤ ਪਛਾਣ ਪ੍ਰਦਾਤਾਵਾਂ ਦਾ ਲਾਭ ਲੈਂਦਾ ਹੈ
3. **ਕੇਂਦਰੀਕ੍ਰਿਤ ਪਛਾਣ ਪ੍ਰਬੰਧਨ**: ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਪ੍ਰਬੰਧਨ, ਪਹੁੰਚ ਨਿਯੰਤਰਣ ਅਤੇ ਅਨੁਕੂਲਤਾ ਆਡਿਟ ਨੂੰ ਸਰਲ ਬਣਾਉਂਦਾ ਹੈ
4. **ਬਹੁ-ਕਾਰਕ ਪ੍ਰਮਾਣਿਕਤਾ**: ਉਦਯੋਗਿਕ ਪਛਾਣ ਪ੍ਰਦਾਤਾਵਾਂ ਦੀਆਂ MFA ਸਮਰੱਥਾਵਾਂ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ
5. **ਸ਼ਰਤੀ ਪਹੁੰਚ ਨੀਤੀਆਂ**: ਜੋਖਮ-ਅਧਾਰਿਤ ਪਹੁੰਚ ਨਿਯੰਤਰਣਾਂ ਅਤੇ ਅਨੁਕੂਲ ਪ੍ਰਮਾਣਿਕਤਾ ਦਾ ਲਾਭ ਲੈਂਦਾ ਹੈ

**ਲਾਗੂਕਰਨ ਦੀਆਂ ਲੋੜਾਂ:**
- **ਕਲਾਇੰਟ ਰਜਿਸਟ੍ਰੇਸ਼ਨ**: Client ID Metadata Documents ਜਾਂ
  ਪਹਿਲਾਂ ਤੋਂ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਨੂੰ ਤਰਜੀਹ ਦਿਓ; ਪੁਰਾਣੀ Dynamic Client Registration ਸਿਰਫ਼
  ਅਨੁਕੂਲਤਾ ਲਈ ਵਰਤੋ
- **ਟੋਕਨ ਆਡੀਅੰਸ ਤਸਦੀਕ**: ਜਾਂਚੋ ਕਿ ਸਾਰੇ ਟੋਕਨ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ MCP ਸਰਵਰ ਲਈ ਜਾਰੀ ਕੀਤੇ ਗਏ ਹਨ
- **ਜਾਰੀਕਰਤਾ ਦੀ ਤਸਦੀਕ**: ਤਸਦੀਕ ਕਰੋ ਕਿ ਟੋਕਨ ਜਾਰੀਕਰਤਾ ਉਮੀਦ ਕੀਤੇ ਪਛਾਣ ਪ੍ਰਦਾਤਾ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ
- **ਦਸਤਖ਼ਤ ਦੀ ਤਸਦੀਕ**: ਟੋਕਨ ਦੀ ਅਖੰਡਤਾ ਦੀ ਕ੍ਰਿਪਟੋਗ੍ਰਾਫ਼ਿਕ ਤਸਦੀਕ
- **ਮਿਆਦ ਲਾਗੂ ਕਰਨਾ**: ਟੋਕਨ ਦੀ ਮਿਆਦ ਦੀਆਂ ਹੱਦਾਂ ਨੂੰ ਸਖ਼ਤੀ ਨਾਲ ਲਾਗੂ ਕਰਨਾ
- **ਸਕੋਪ ਦੀ ਤਸਦੀਕ**: ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਟੋਕਨਾਂ ਵਿੱਚ ਮੰਗੀਆਂ ਕਾਰਵਾਈਆਂ ਲਈ ਢੁਕਵੀਆਂ ਇਜਾਜ਼ਤਾਂ ਹਨ
- **ਖੋਜ**: RFC 9728 Protected Resource Metadata ਪ੍ਰਕਾਸ਼ਿਤ ਕਰੋ ਅਤੇ ਇਸਦਾ
  URL `WWW-Authenticate`ਵਿੱਚ ਦਰਸਾਓ; ਅਧਿਕਾਰ ਸਰਵਰ ਦਾ ਮੈਟਾਡਾਟਾ
  ਸਰੋਤ ਤੋਂ ਖੋਜੋ, ਨਾ ਕਿ ਬਿਨਾਂ ਤਸਦੀਕ ਕੀਤੇ ਟੋਕਨ ਤੋਂ
- **ਅਧਿਕਾਰ ਕੋਡ ਪ੍ਰਵਾਹ**: PKCE ਲਾਜ਼ਮੀ ਕਰੋ **S256**, ਸਟੀਕ ਰੀਡਾਇਰੈਕਟ URI, ਅਤੇ
  RFC 8707 `resource` ਅਧਿਕਾਰ ਅਤੇ ਟੋਕਨ ਦੋਹਾਂ ਬੇਨਤੀਆਂ ਵਿੱਚ
- **ਜਵਾਬ ਦਾ ਜਾਰੀਕਰਤਾ**: ਮੌਜੂਦ RFC 9207 ਦੀ ਤੁਲਨਾ `iss` ਜਾਰੀਕਰਤਾ ਨਾਲ ਬਿਲਕੁਲ ਸਟੀਕ ਕਰੋ
  ਜੋ ਰੀਡਾਇਰੈਕਟ ਤੋਂ ਪਹਿਲਾਂ ਦਰਜ ਕੀਤਾ ਗਿਆ ਸੀ; ਭਾਵੇਂ ਇਸਦੀ ਘੋਸ਼ਣਾ ਨਾ ਹੋਈ ਹੋਵੇ। ਜੇ ਸਰਵਰ ਨੇ ਸਮਰਥਨ ਦੀ ਘੋਸ਼ਣਾ ਕੀਤੀ ਹੋਵੇ ਤਾਂ
  ਕੋਡ ਬਦਲਣ ਤੋਂ ਪਹਿਲਾਂ ਇਸਦੀ ਗੈਰਮੌਜੂਦਗੀ ਰੱਦ ਕਰੋ
- **ਪ੍ਰਮਾਣ-ਪੱਤਰ ਬਾਈਂਡਿੰਗ**: ਰਜਿਸਟ੍ਰੇਸ਼ਨਾਂ ਅਤੇ ਟੋਕਨਾਂ ਨੂੰ ਜਾਰੀਕਰਤਾ ਦੇ ਆਧਾਰ 'ਤੇ ਸਟੋਰ ਕਰੋ;
  ਅਧਿਕਾਰ ਸਰਵਰ ਬਦਲਣ ਵੇਲੇ ਨਵੀਂ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਲਵੋ
- **ਮੈਟਾਡਾਟਾ ਪ੍ਰਾਪਤੀਆਂ**: CIMD ਲਾਗੂ ਕਰੋ/OAuth ਨੈੱਟਵਰਕ-ਬਾਹਰਗਮਨ ਦੀਆਂ ਮਨਜ਼ੂਰ ਸੂਚੀਆਂ, ਹੱਲ ਕੀਤੇ ਪਤੇ ਦੀ
  ਤਸਦੀਕ, ਰੀਡਾਇਰੈਕਟ ਦੀ ਮੁੜ ਤਸਦੀਕ ਅਤੇ ਆਕਾਰ/ਅਤੇ ਸਮਾਂ-ਸੀਮਾਵਾਂ ਲਾਗੂ ਕਰੋ ਤਾਂ ਜੋ SSRF ਰੋਕਿਆ ਜਾ ਸਕੇ

### **ਅਧਿਕਾਰ-ਜਾਂਚ ਤਰਕ ਦੀ ਸੁਰੱਖਿਆ**

**ਅਹਿਮ ਨਿਯੰਤਰਣ:**
- **ਵਿਆਪਕ ਅਧਿਕਾਰ-ਜਾਂਚ ਆਡਿਟ**: ਅਧਿਕਾਰ-ਜਾਂਚ ਦੇ ਸਾਰੇ ਫ਼ੈਸਲਾ-ਬਿੰਦੂਆਂ ਦੀ ਨਿਯਮਤ ਸੁਰੱਖਿਆ ਸਮੀਖਿਆ
- **ਅਸਫਲਤਾ-ਸੁਰੱਖਿਅਤ ਡਿਫ਼ਾਲਟ**: ਜਦੋਂ ਅਧਿਕਾਰ-ਜਾਂਚ ਤਰਕ ਪੱਕਾ ਫ਼ੈਸਲਾ ਨਾ ਕਰ ਸਕੇ ਤਾਂ ਪਹੁੰਚ ਰੱਦ ਕਰੋ
- **ਇਜਾਜ਼ਤ ਦੀਆਂ ਹੱਦਾਂ**: ਵੱਖ-ਵੱਖ ਵਿਸ਼ੇਸ਼ ਅਧਿਕਾਰ ਪੱਧਰਾਂ ਅਤੇ ਸਰੋਤ ਪਹੁੰਚ ਵਿਚਕਾਰ ਸਪਸ਼ਟ ਵੰਡ
- **ਆਡਿਟ ਲੌਗਿੰਗ**: ਸੁਰੱਖਿਆ ਨਿਗਰਾਨੀ ਲਈ ਅਧਿਕਾਰ-ਜਾਂਚ ਦੇ ਸਾਰੇ ਫ਼ੈਸਲਿਆਂ ਦੀ ਪੂਰੀ ਲੌਗਿੰਗ
- **ਪਹੁੰਚ ਦੀ ਨਿਯਮਤ ਸਮੀਖਿਆ**: ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ ਅਤੇ ਵਿਸ਼ੇਸ਼ ਅਧਿਕਾਰਾਂ ਦੀ ਸਮੇਂ-ਸਮੇਂ 'ਤੇ ਤਸਦੀਕ

## 2. **ਟੋਕਨ ਸੁਰੱਖਿਆ ਅਤੇ ਪਾਸਥਰੂ-ਰੋਕ ਨਿਯੰਤਰਣ**

**ਸੰਬੋਧਿਤ OWASP MCP ਖ਼ਤਰਾ**: [MCP01 - ਟੋਕਨ ਦਾ ਗ਼ਲਤ ਪ੍ਰਬੰਧਨ ਅਤੇ ਗੁਪਤ ਜਾਣਕਾਰੀ ਦਾ ਖੁਲਾਸਾ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **ਟੋਕਨ ਪਾਸਥਰੂ ਰੋਕਥਾਮ**

**ਟੋਕਨ ਪਾਸਥਰੂ 'ਤੇ ਸਪਸ਼ਟ ਪਾਬੰਦੀ ਹੈ** MCP Authorization Specification ਵਿੱਚ, ਗੰਭੀਰ ਸੁਰੱਖਿਆ ਖ਼ਤਰਿਆਂ ਕਰਕੇ:

**ਸੰਬੋਧਿਤ ਸੁਰੱਖਿਆ ਖ਼ਤਰੇ:**
- **ਨਿਯੰਤਰਣਾਂ ਨੂੰ ਬਾਈਪਾਸ ਕਰਨਾ**: ਰੇਟ ਸੀਮਿਤ ਕਰਨ, ਬੇਨਤੀ ਤਸਦੀਕ ਅਤੇ ਟ੍ਰੈਫ਼ਿਕ ਨਿਗਰਾਨੀ ਵਰਗੇ ਲਾਜ਼ਮੀ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣਾਂ ਨੂੰ ਬਾਈਪਾਸ ਕਰਦਾ ਹੈ
- **ਜਵਾਬਦੇਹੀ ਦਾ ਖ਼ਤਰਾ**: ਇਹ ਅਸਪਸ਼ਟ ਕਰ ਸਕਦਾ ਹੈ ਕਿ ਕਿਹੜੇ ਕਲਾਇੰਟ ਅਤੇ ਵਿਚੋਲੇ ਨੇ ਕਾਰਵਾਈ ਕੀਤੀ, ਜਿਸ ਨਾਲ ਆਡਿਟ ਅਤੇ ਘਟਨਾ ਦੀ ਜਾਂਚ ਔਖੀ ਹੋ ਜਾਂਦੀ ਹੈ
- **ਪ੍ਰੌਕਸੀ ਰਾਹੀਂ ਡਾਟਾ ਕੱਢਣਾ**: ਖ਼ਰਾਬ ਅਦਾਕਾਰਾਂ ਨੂੰ ਸਰਵਰਾਂ ਨੂੰ ਗੈਰ-ਅਧਿਕਾਰਤ ਡਾਟਾ ਪਹੁੰਚ ਲਈ ਪ੍ਰੌਕਸੀ ਵਜੋਂ ਵਰਤਣ ਯੋਗ ਬਣਾਉਂਦਾ ਹੈ
- **ਭਰੋਸੇ ਦੀ ਹੱਦ ਦੀ ਉਲੰਘਣਾ**: ਟੋਕਨ ਦੇ ਸਰੋਤ ਬਾਰੇ ਹੇਠਲੀਆਂ ਸੇਵਾਵਾਂ ਦੀਆਂ ਭਰੋਸਾ-ਧਾਰਨਾਵਾਂ ਨੂੰ ਤੋੜਦਾ ਹੈ
- **ਪਾਸੇ ਵੱਲ ਫੈਲਾਅ**: ਕਈ ਸੇਵਾਵਾਂ ਵਿੱਚ ਸਮਝੌਤਾ ਕੀਤੇ ਟੋਕਨ ਹਮਲੇ ਨੂੰ ਹੋਰ ਵੱਡਾ ਕਰ ਸਕਦੇ ਹਨ

**ਲਾਗੂਕਰਨ ਨਿਯੰਤਰਣ:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **ਸੁਰੱਖਿਅਤ ਟੋਕਨ ਪ੍ਰਬੰਧਨ ਦੇ ਤਰੀਕੇ**

**ਸਰਵੋਤਮ ਅਭਿਆਸ:**
- **ਥੋੜ੍ਹੀ ਮਿਆਦ ਵਾਲੇ ਟੋਕਨ**: ਟੋਕਨਾਂ ਨੂੰ ਵਾਰ-ਵਾਰ ਬਦਲ ਕੇ ਖੁਲਾਸੇ ਦੀ ਮਿਆਦ ਘੱਟ ਕਰੋ
- **ਲੋੜ ਮੁਤਾਬਕ ਜਾਰੀ ਕਰਨਾ**: ਟੋਕਨ ਸਿਰਫ਼ ਖ਼ਾਸ ਕਾਰਵਾਈਆਂ ਲਈ ਲੋੜ ਪੈਣ 'ਤੇ ਜਾਰੀ ਕਰੋ
- **ਸੁਰੱਖਿਅਤ ਸਟੋਰੇਜ**: ਹਾਰਡਵੇਅਰ ਸੁਰੱਖਿਆ ਮੋਡੀਊਲ (HSMs) ਜਾਂ ਸੁਰੱਖਿਅਤ ਕੁੰਜੀ ਵਾਲਟ ਵਰਤੋ
- **ਟੋਕਨ ਬਾਈਂਡਿੰਗ**: ਨਿਸ਼ਚਿਤ MCP ਲਈ ਟੋਕਨ ਆਡੀਅੰਸ ਅਤੇ ਜਾਰੀਕਰਤਾ ਦੀ ਤਸਦੀਕ ਕਰੋ
  ਸਰੋਤ, ਕਲਾਇੰਟ ਅਤੇ ਕਾਰਵਾਈ
- **ਨਿਗਰਾਨੀ ਅਤੇ ਚੇਤਾਵਨੀ**: ਟੋਕਨ ਦੀ ਦੁਰਵਰਤੋਂ ਜਾਂ ਗੈਰ-ਅਧਿਕਾਰਤ ਪਹੁੰਚ ਦੇ ਰੁਝਾਨਾਂ ਦੀ ਅਸਲ-ਸਮੇਂ ਪਛਾਣ

## 3. **ਐਪਲੀਕੇਸ਼ਨ ਸਥਿਤੀ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ**

### **ਸਥਿਤੀ ਹੈਂਡਲ ਹਾਈਜੈਕਿੰਗ ਰੋਕਥਾਮ**

**ਸੰਬੋਧਿਤ ਹਮਲਾ-ਮਾਰਗ:**
- **ਹੈਂਡਲ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਣਾ**: ਅਨੁਮਾਨਯੋਗ ਪਛਾਣਕਰਤਾ ਕਿਸੇ ਹੋਰ ਕਾਲਰ ਦੀ ਸਥਿਤੀ ਖੋਲ੍ਹ ਦਿੰਦੇ ਹਨ
- **ਵੱਖਰੇ ਵਰਤੋਂਕਾਰਾਂ ਵੱਲੋਂ ਮੁੜ ਵਰਤੋਂ**: ਚੋਰੀ ਕੀਤਾ ਹੈਂਡਲ ਕਿਸੇ ਹੋਰ ਪਛਾਣ ਨਾਲ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ
- **ਅਪ੍ਰਤੱਖ ਅਧਿਕਾਰ-ਜਾਂਚ**: ਹੈਂਡਲ ਦਾ ਕਬਜ਼ਾ ਗ਼ਲਤੀ ਨਾਲ
  ਪਹੁੰਚ ਦਾ ਸਬੂਤ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ

**ਸਥਿਤੀ ਹੈਂਡਲ ਨਿਯੰਤਰਣ:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**ਟ੍ਰਾਂਸਪੋਰਟ ਸੁਰੱਖਿਆ:**
- **HTTPS ਲਾਜ਼ਮੀ ਕਰਨਾ**: ਦੂਰਲੇ HTTP ਟ੍ਰਾਂਸਪੋਰਟਾਂ ਲਈ HTTPS ਲਾਜ਼ਮੀ ਕਰੋ
- **ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸੰਭਾਲ**: ਹਰੇਕ HTTP ਬੇਨਤੀ 'ਤੇ ਅਧਿਕਾਰ-ਜਾਣਕਾਰੀ ਭੇਜੋ ਅਤੇ ਤਸਦੀਕ ਕਰੋ
- **stdio ਅਲੱਗਾਵ**: ਸਥਾਨਕ stdio ਸਰਵਰਾਂ ਨੂੰ ਪ੍ਰਕਿਰਿਆ ਅਲੱਗਾਵ ਅਤੇ
  ਵਾਤਾਵਰਣ ਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਿਯੰਤਰਣਾਂ ਰਾਹੀਂ ਸੁਰੱਖਿਅਤ ਕਰੋ

### **ਸਥਿਤੀ-ਯੁਕਤ ਬਨਾਮ ਸਥਿਤੀ-ਰਹਿਤ ਵਿਚਾਰ**

MCP `2026-07-28` ਪ੍ਰੋਟੋਕੋਲ ਪੱਧਰ 'ਤੇ ਸਥਿਤੀ-ਰਹਿਤ ਹੈ। ਐਪਲੀਕੇਸ਼ਨਾਂ ਫਿਰ ਵੀ
ਇੱਕ ਟੂਲ ਕਾਲ ਤੋਂ ਸਪਸ਼ਟ ਹੈਂਡਲ ਵਾਪਸ ਕਰਕੇ ਅਤੇ ਬਾਅਦ ਦੀਆਂ ਕਾਲਾਂ ਵਿੱਚ
ਇਸਨੂੰ ਆਮ ਆਰਗੂਮੈਂਟ ਵਜੋਂ ਸਵੀਕਾਰ ਕਰਕੇ ਸਥਿਤੀ ਕਾਇਮ ਰੱਖ ਸਕਦੀਆਂ ਹਨ।

- ਸਥਿਤੀ ਨੂੰ ਕਿਸੇ ਇੱਕ ਟ੍ਰਾਂਸਪੋਰਟ ਕਨੈਕਸ਼ਨ ਤੋਂ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਸਟੋਰ ਕਰੋ।
- ਸਰਵਰ ਪਾਸੇ ਸਥਿਤੀ ਹੈਂਡਲਾਂ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਪ੍ਰਿੰਸਿਪਲ ਨਾਲ ਬੰਨ੍ਹੋ।
- ਹੈਂਡਲ ਨੂੰ ਨਾਮ ਸਮਝੋ, ਬੇਅਰਰ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਹੀਂ।
- ਪੁਰਾਣੇ ਹੈਂਡਲਾਂ ਲਈ ਮਿਆਦ-ਪੂਰੀ ਅਤੇ ਮੁੜ-ਪ੍ਰਾਪਤੀ ਦਾ ਵਿਹਾਰ ਨਿਰਧਾਰਤ ਕਰੋ।

## 4. **AI-ਵਿਸ਼ੇਸ਼ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ**

**ਸੰਬੋਧਿਤ OWASP MCP ਖ਼ਤਰੇ**:
- [MCP06 - ਇਰਾਦੇ ਦੇ ਪ੍ਰਵਾਹ ਨੂੰ ਵਿਗਾੜਨਾ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - ਟੂਲ ਵਿੱਚ ਜ਼ਹਿਰ ਪਾਉਣਾ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - ਕਮਾਂਡ ਇੰਜੈਕਸ਼ਨ ਅਤੇ ਐਗਜ਼ਿਕਿਊਸ਼ਨ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **ਪ੍ਰੌਂਪਟ ਇੰਜੈਕਸ਼ਨ ਤੋਂ ਬਚਾਅ**

**Microsoft Prompt Shields ਏਕੀਕਰਨ:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**ਲਾਗੂਕਰਨ ਨਿਯੰਤਰਣ:**

- **ਇਨਪੁੱਟ ਤਸਦੀਕ**: ਆਰਗੂਮੈਂਟਾਂ 'ਤੇ ਸਕੀਮਾ ਅਤੇ ਕਾਰੋਬਾਰੀ ਪਾਬੰਦੀਆਂ ਲਾਗੂ ਕਰੋ;
  ਟੂਲ ਆਉਟਪੁੱਟ, ਪ੍ਰਾਪਤ ਕੀਤੀ ਸਮੱਗਰੀ ਅਤੇ ਮੈਟਾਡਾਟਾ ਨੂੰ ਗੈਰ-ਭਰੋਸੇਯੋਗ ਡਾਟਾ ਮੰਨੋ, ਕਦੇ ਵੀ
  ਹਦਾਇਤ ਜਾਂ ਅਧਿਕਾਰ ਨਹੀਂ
- **ਸਮੱਗਰੀ ਦੀਆਂ ਹੱਦਾਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨਾ**: ਸਿਸਟਮ ਹਦਾਇਤਾਂ ਅਤੇ ਵਰਤੋਂਕਾਰ ਸਮੱਗਰੀ ਵਿਚਕਾਰ ਸਪਸ਼ਟ ਵੰਡ
- **ਹਦਾਇਤਾਂ ਦੀ ਤਰਜੀਹ-ਲੜੀ**: ਟਕਰਾਉਂਦੀਆਂ ਹਦਾਇਤਾਂ ਲਈ ਢੁਕਵੇਂ ਤਰਜੀਹ ਨਿਯਮ
- **ਆਉਟਪੁੱਟ ਨਿਗਰਾਨੀ**: ਸੰਭਾਵੀ ਤੌਰ 'ਤੇ ਨੁਕਸਾਨਦੇਹ ਜਾਂ ਬਦਲੇ ਹੋਏ ਆਉਟਪੁੱਟਾਂ ਦੀ ਪਛਾਣ

### **ਟੂਲ ਵਿੱਚ ਜ਼ਹਿਰ ਪਾਉਣ ਦੀ ਰੋਕਥਾਮ**

**ਟੂਲ ਸੁਰੱਖਿਆ ਫਰੇਮਵਰਕ:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**ਗਤੀਸ਼ੀਲ ਟੂਲ ਪ੍ਰਬੰਧਨ:**
- **ਮਨਜ਼ੂਰੀ ਕਾਰਜ-ਪ੍ਰਵਾਹ**: ਟੂਲ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਲਈ ਵਰਤੋਂਕਾਰ ਦੀ ਸਪਸ਼ਟ ਸਹਿਮਤੀ
- **ਵਾਪਸ ਮੋੜਨ ਦੀ ਸਮਰੱਥਾ**: ਟੂਲ ਦੇ ਪਿਛਲੇ ਸੰਸਕਰਣਾਂ 'ਤੇ ਵਾਪਸ ਜਾਣ ਦੀ ਸਮਰੱਥਾ
- **ਤਬਦੀਲੀ ਆਡਿਟ**: ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਦਾ ਪੂਰਾ ਇਤਿਹਾਸ
- **ਜੋਖਮ ਮੁਲਾਂਕਣ**: ਟੂਲ ਦੀ ਸੁਰੱਖਿਆ ਸਥਿਤੀ ਦਾ ਸਵੈਚਾਲਿਤ ਮੁਲਾਂਕਣ

## 5. **ਉਲਝੇ ਹੋਏ ਨੁਮਾਇੰਦੇ ਦੇ ਹਮਲੇ ਦੀ ਰੋਕਥਾਮ**

### **OAuth ਪ੍ਰੌਕਸੀ ਸੁਰੱਖਿਆ**

**ਹਮਲਾ-ਰੋਕਥਾਮ ਨਿਯੰਤਰਣ:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**ਲਾਗੂਕਰਨ ਦੀਆਂ ਲੋੜਾਂ:**
- **ਕਲਾਇੰਟ ਰਜਿਸਟ੍ਰੇਸ਼ਨ**: ਪਹਿਲਾਂ ਤੋਂ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਜਾਂ Client ID Metadata
  Documents ਨੂੰ ਤਰਜੀਹ ਦਿਓ; Dynamic Client Registration ਨੂੰ ਅਨੁਕੂਲਤਾ ਲਈ ਵਿਕਲਪ ਵਜੋਂ ਲਵੋ
- **ਵਰਤੋਂਕਾਰ ਸਹਿਮਤੀ ਦੀ ਤਸਦੀਕ**: ਸਥਿਰ ਤੀਜੀ-ਧਿਰ ਕਲਾਇੰਟ ਵਰਤਣ ਵਾਲੀਆਂ MCP ਪ੍ਰੌਕਸੀਆਂ ਨੂੰ
  ਅਧਿਕਾਰ-ਜਾਣਕਾਰੀ ਅੱਗੇ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਹਰ ਕਲਾਇੰਟ ਦੀ ਸਹਿਮਤੀ ਲੈਣੀ ਲਾਜ਼ਮੀ ਹੈ
- **ਰੀਡਾਇਰੈਕਟ URI ਦੀ ਤਸਦੀਕ**: ਰੀਡਾਇਰੈਕਟ ਟਿਕਾਣਿਆਂ ਦੀ ਸਖ਼ਤ ਮਨਜ਼ੂਰ-ਸੂਚੀ ਅਧਾਰਿਤ ਤਸਦੀਕ
- **ਅਧਿਕਾਰ ਕੋਡ ਸੁਰੱਖਿਆ**: ਇੱਕ ਵਾਰ ਵਰਤੋਂ ਲਾਗੂ ਕਰਦੇ ਹੋਏ ਥੋੜ੍ਹੀ ਮਿਆਦ ਵਾਲੇ ਕੋਡ
- **ਕਲਾਇੰਟ ਪਛਾਣ ਦੀ ਤਸਦੀਕ**: ਕਲਾਇੰਟ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਅਤੇ ਮੈਟਾਡਾਟਾ ਦੀ ਮਜ਼ਬੂਤ ਤਸਦੀਕ

## 6. **ਟੂਲ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਸੁਰੱਖਿਆ**

### **ਸੈਂਡਬਾਕਸਿੰਗ ਅਤੇ ਅਲੱਗਾਵ**

**ਕੰਟੇਨਰ-ਅਧਾਰਿਤ ਅਲੱਗਾਵ:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**ਪ੍ਰਕਿਰਿਆ ਅਲੱਗਾਵ:**
- **ਵੱਖਰੇ ਪ੍ਰਕਿਰਿਆ ਸੰਦਰਭ**: ਹਰੇਕ ਟੂਲ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਅਲੱਗ ਪ੍ਰਕਿਰਿਆ ਖੇਤਰ ਵਿੱਚ
- **ਪ੍ਰਕਿਰਿਆਵਾਂ ਵਿਚਕਾਰ ਸੰਚਾਰ**: ਤਸਦੀਕ ਸਮੇਤ ਸੁਰੱਖਿਅਤ IPC ਤਰੀਕੇ
- **ਪ੍ਰਕਿਰਿਆ ਨਿਗਰਾਨੀ**: ਰਨਟਾਈਮ ਵਿਹਾਰ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਅਤੇ ਅਸਧਾਰਨਤਾਵਾਂ ਦੀ ਪਛਾਣ
- **ਸਰੋਤ ਲਾਗੂਕਰਨ**: CPU, ਮੈਮੋਰੀ ਅਤੇ I/O ਕਾਰਵਾਈਆਂ ਲਈ ਸਖ਼ਤ ਹੱਦਾਂ

### **ਘੱਟੋ-ਘੱਟ ਵਿਸ਼ੇਸ਼ ਅਧਿਕਾਰ ਲਾਗੂਕਰਨ**

**ਇਜਾਜ਼ਤ ਪ੍ਰਬੰਧਨ:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **ਸਪਲਾਈ-ਚੇਨ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ**

**ਸੰਬੋਧਿਤ OWASP MCP ਖ਼ਤਰਾ**: [MCP04 - ਸਾਫਟਵੇਅਰ ਸਪਲਾਈ-ਚੇਨ ਹਮਲੇ ਅਤੇ ਨਿਰਭਰਤਾਵਾਂ ਨਾਲ ਛੇੜਛਾੜ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **ਨਿਰਭਰਤਾ ਤਸਦੀਕ**

**ਭਾਗਾਂ ਦੀ ਵਿਆਪਕ ਸੁਰੱਖਿਆ:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **ਲਗਾਤਾਰ ਨਿਗਰਾਨੀ**

**ਸਪਲਾਈ-ਚੇਨ ਖ਼ਤਰੇ ਦੀ ਪਛਾਣ:**
- **ਨਿਰਭਰਤਾ ਦੀ ਸਿਹਤ ਨਿਗਰਾਨੀ**: ਸੁਰੱਖਿਆ ਸਮੱਸਿਆਵਾਂ ਲਈ ਸਾਰੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਦਾ ਲਗਾਤਾਰ ਮੁਲਾਂਕਣ
- **ਖ਼ਤਰਾ-ਸੂਚਨਾ ਏਕੀਕਰਨ**: ਉਭਰ ਰਹੇ ਸਪਲਾਈ-ਚੇਨ ਖ਼ਤਰਿਆਂ ਬਾਰੇ ਅਸਲ-ਸਮੇਂ ਅੱਪਡੇਟ
- **ਵਿਹਾਰਕ ਵਿਸ਼ਲੇਸ਼ਣ**: ਬਾਹਰੀ ਭਾਗਾਂ ਦੇ ਅਸਧਾਰਨ ਵਿਹਾਰ ਦੀ ਪਛਾਣ
- **ਸਵੈਚਾਲਿਤ ਜਵਾਬ**: ਸਮਝੌਤਾ ਕੀਤੇ ਭਾਗਾਂ ਨੂੰ ਤੁਰੰਤ ਅਲੱਗ ਕਰਨਾ

## 8. **ਨਿਗਰਾਨੀ ਅਤੇ ਪਛਾਣ ਨਿਯੰਤਰਣ**

**ਸੰਬੋਧਿਤ OWASP MCP ਖ਼ਤਰਾ**: [MCP08 - ਆਡਿਟ ਅਤੇ ਟੈਲੀਮੈਟਰੀ ਦੀ ਘਾਟ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **ਸੁਰੱਖਿਆ ਜਾਣਕਾਰੀ ਅਤੇ ਘਟਨਾ ਪ੍ਰਬੰਧਨ (SIEM)**

**ਵਿਆਪਕ ਲੌਗਿੰਗ ਰਣਨੀਤੀ:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **ਰੀਅਲ-ਟਾਈਮ ਖ਼ਤਰਾ ਪਛਾਣ**

**ਵਿਹਾਰਕ ਵਿਸ਼ਲੇਸ਼ਣ:**
- **ਉਪਭੋਗਤਾ ਵਿਹਾਰ ਵਿਸ਼ਲੇਸ਼ਣ (UBA)**: ਉਪਭੋਗਤਾ ਦੀ ਅਸਧਾਰਣ ਪਹੁੰਚ ਦੇ ਪੈਟਰਨਾਂ ਦੀ ਪਛਾਣ
- **ਇਕਾਈ ਵਿਹਾਰ ਵਿਸ਼ਲੇਸ਼ਣ (EBA)**: MCP ਸਰਵਰ ਅਤੇ ਟੂਲਾਂ ਦੇ ਵਿਹਾਰ ਦੀ ਨਿਗਰਾਨੀ
- **ਮਸ਼ੀਨ ਲਰਨਿੰਗ ਰਾਹੀਂ ਅਸਧਾਰਣਤਾਵਾਂ ਦੀ ਪਛਾਣ**: AI-ਸੰਚਾਲਿਤ ਸੁਰੱਖਿਆ ਖ਼ਤਰਿਆਂ ਦੀ ਪਛਾਣ
- **ਖ਼ਤਰਾ-ਸੂਚਨਾ ਦਾ ਸਬੰਧ ਜੋੜਨਾ**: ਦੇਖੀਆਂ ਗਈਆਂ ਸਰਗਰਮੀਆਂ ਦੀ ਜਾਣੇ-ਪਛਾਣੇ ਹਮਲਾ ਪੈਟਰਨਾਂ ਨਾਲ ਤੁਲਨਾ

## 9. **ਘਟਨਾ ਪ੍ਰਤੀਕਿਰਿਆ ਅਤੇ ਮੁੜ-ਬਹਾਲੀ**

### **ਸਵੈਚਾਲਿਤ ਪ੍ਰਤੀਕਿਰਿਆ ਸਮਰੱਥਾਵਾਂ**

**ਤੁਰੰਤ ਪ੍ਰਤੀਕਿਰਿਆ ਕਾਰਵਾਈਆਂ:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **ਫੋਰੈਂਸਿਕ ਸਮਰੱਥਾਵਾਂ**

**ਜਾਂਚ ਲਈ ਸਹਾਇਤਾ:**
- **ਆਡਿਟ ਟ੍ਰੇਲ ਦੀ ਸੰਭਾਲ**: ਕ੍ਰਿਪਟੋਗ੍ਰਾਫਿਕ ਅਖੰਡਤਾ ਵਾਲੀ ਅਪਰਿਵਰਤਨਸ਼ੀਲ ਲੌਗਿੰਗ
- **ਸਬੂਤ ਇਕੱਠੇ ਕਰਨਾ**: ਸੰਬੰਧਿਤ ਸੁਰੱਖਿਆ ਕਲਾਕ੍ਰਿਤੀਆਂ ਨੂੰ ਸਵੈਚਾਲਿਤ ਢੰਗ ਨਾਲ ਇਕੱਠਾ ਕਰਨਾ
- **ਘਟਨਾਵਾਂ ਦੀ ਸਮਾਂ-ਰੇਖਾ ਮੁੜ ਤਿਆਰ ਕਰਨਾ**: ਸੁਰੱਖਿਆ ਘਟਨਾਵਾਂ ਤੱਕ ਲੈ ਜਾਣ ਵਾਲੀਆਂ ਘਟਨਾਵਾਂ ਦਾ ਵਿਸਤ੍ਰਿਤ ਕ੍ਰਮ
- **ਪ੍ਰਭਾਵ ਦਾ ਮੁਲਾਂਕਣ**: ਸਮਝੌਤੇ ਦੇ ਦਾਇਰੇ ਅਤੇ ਡੇਟਾ ਦੇ ਖੁਲਾਸੇ ਦਾ ਮੁਲਾਂਕਣ

## **ਸੁਰੱਖਿਆ ਆਰਕੀਟੈਕਚਰ ਦੇ ਮੁੱਖ ਸਿਧਾਂਤ**

### **ਬਹੁ-ਪਰਤੀ ਰੱਖਿਆ**
- **ਕਈ ਸੁਰੱਖਿਆ ਪਰਤਾਂ**: ਸੁਰੱਖਿਆ ਆਰਕੀਟੈਕਚਰ ਵਿੱਚ ਨਾਕਾਮੀ ਦਾ ਕੋਈ ਇਕੱਲਾ ਬਿੰਦੂ ਨਹੀਂ
- **ਵਾਧੂ ਨਿਯੰਤਰਣ**: ਮਹੱਤਵਪੂਰਨ ਕਾਰਜਾਂ ਲਈ ਇੱਕ-ਦੂਜੇ ਨੂੰ ਢੱਕਣ ਵਾਲੇ ਸੁਰੱਖਿਆ ਉਪਾਅ
- **ਨਾਕਾਮੀ-ਸੁਰੱਖਿਅਤ ਵਿਧੀਆਂ**: ਸਿਸਟਮਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਹਮਲੇ ਹੋਣ 'ਤੇ ਸੁਰੱਖਿਅਤ ਡਿਫ਼ਾਲਟ

### **ਜ਼ੀਰੋ ਟਰੱਸਟ ਲਾਗੂ ਕਰਨਾ**
- **ਕਦੇ ਭਰੋਸਾ ਨਾ ਕਰੋ, ਹਮੇਸ਼ਾ ਜਾਂਚੋ**: ਸਾਰੀਆਂ ਇਕਾਈਆਂ ਅਤੇ ਬੇਨਤੀਆਂ ਦੀ ਲਗਾਤਾਰ ਪੁਸ਼ਟੀ
- **ਘੱਟੋ-ਘੱਟ ਵਿਸ਼ੇਸ਼ ਅਧਿਕਾਰ ਦਾ ਸਿਧਾਂਤ**: ਸਾਰੇ ਹਿੱਸਿਆਂ ਲਈ ਘੱਟੋ-ਘੱਟ ਪਹੁੰਚ ਅਧਿਕਾਰ
- **ਮਾਈਕ੍ਰੋ-ਸੈਗਮੈਂਟੇਸ਼ਨ**: ਸੂਖਮ ਨੈੱਟਵਰਕ ਅਤੇ ਪਹੁੰਚ ਨਿਯੰਤਰਣ

### **ਲਗਾਤਾਰ ਸੁਰੱਖਿਆ ਵਿਕਾਸ**
- **ਖ਼ਤਰਿਆਂ ਦੇ ਬਦਲਦੇ ਦ੍ਰਿਸ਼ ਅਨੁਸਾਰ ਢਲਣਾ**: ਉਭਰਦੇ ਖ਼ਤਰਿਆਂ ਨਾਲ ਨਜਿੱਠਣ ਲਈ ਨਿਯਮਿਤ ਅੱਪਡੇਟ
- **ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣਾਂ ਦੀ ਪ੍ਰਭਾਵਸ਼ੀਲਤਾ**: ਨਿਯੰਤਰਣਾਂ ਦਾ ਨਿਰੰਤਰ ਮੁਲਾਂਕਣ ਅਤੇ ਸੁਧਾਰ
- **ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਪਾਲਣਾ**: MCP ਸੁਰੱਖਿਆ ਮਿਆਰਾਂ ਦੇ ਵਿਕਾਸ ਨਾਲ ਤਾਲਮੇਲ

---

## **ਲਾਗੂਕਰਨ ਸਰੋਤ**

### **ਅਧਿਕਾਰਤ MCP ਦਸਤਾਵੇਜ਼**
- [MCP ਵਿਸ਼ੇਸ਼ਤਾ (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP ਸੁਰੱਖਿਆ ਦੇ ਸਰਵੋਤਮ ਅਭਿਆਸ](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP ਪ੍ਰਮਾਣੀਕਰਨ ਵਿਸ਼ੇਸ਼ਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP ਸੁਰੱਖਿਆ ਸਰੋਤ**
- [OWASP MCP Azure ਸੁਰੱਖਿਆ ਗਾਈਡ](https://microsoft.github.io/mcp-azure-security-guide/) - Azure ਲਾਗੂਕਰਨ ਸਮੇਤ ਵਿਸਤ੍ਰਿਤ OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP ਦੇ ਅਧਿਕਾਰਤ MCP ਸੁਰੱਖਿਆ ਜੋਖਮ
- [MCP Security Summit ਵਰਕਸ਼ਾਪ (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure 'ਤੇ MCP ਲਈ ਹੱਥੀਂ ਸੁਰੱਖਿਆ ਸਿਖਲਾਈ

### **Microsoft ਸੁਰੱਖਿਆ ਹੱਲ**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **ਸੁਰੱਖਿਆ ਮਿਆਰ**
- [OAuth 2.0 ਸੁਰੱਖਿਆ ਦੇ ਸਰਵੋਤਮ ਅਭਿਆਸ (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [ਵੱਡੇ ਭਾਸ਼ਾ ਮਾਡਲਾਂ ਲਈ OWASP Top 10](https://genai.owasp.org/)
- [NIST ਸਾਈਬਰ ਸੁਰੱਖਿਆ ਢਾਂਚਾ](https://www.nist.gov/cyberframework)

---

> **ਮਹੱਤਵਪੂਰਨ:** ਇਹ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ MCP ਵਿਸ਼ੇਸ਼ਤਾ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹਨ
> `2026-07-28`. ਹਮੇਸ਼ਾ ਇਸ ਨਾਲ ਜਾਂਚ ਕਰੋ ਕਿ ਜਾਣਕਾਰੀ ਅੱਪਡੇਟ ਹੈ
> [ਮੌਜੂਦਾ ਅਧਿਕਾਰਤ ਦਸਤਾਵੇਜ਼](https://modelcontextprotocol.io/specification/2026-07-28/)
> ਕਿਉਂਕਿ ਮਿਆਰ ਲਗਾਤਾਰ ਵਿਕਸਿਤ ਹੁੰਦੇ ਰਹਿੰਦੇ ਹਨ।

## ਮੁੱਖ ਗੱਲ

ਹਰ ਭਰੋਸਾ-ਸੀਮਾ ਲਈ ਨਿਯੰਤਰਣ ਚੁਣੋ, ਫਿਰ ਲਾਗੂਕਰਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ;
ਉਦਾਹਰਨ ਵਜੋਂ ਦਿੱਤੀਆਂ ਨੀਤੀਆਂ ਦੀਆਂ ਸੂਚੀਆਂ, ਲਾਗੂ ਕੀਤੇ ਨਿਯੰਤਰਣਾਂ ਦਾ ਬਦਲ ਨਹੀਂ ਹਨ।

## ਅੱਗੇ ਕੀ ਹੈ

- ਪਿਛਲਾ: [MCP ਸੁਰੱਖਿਆ ਦੇ ਸਰਵੋਤਮ ਅਭਿਆਸ](./mcp-security-best-practices.md)
- ਵਾਪਸ ਜਾਓ: [ਸੁਰੱਖਿਆ ਪਾਠ](./README.md)
- ਮੁੱਖ ਸਿੱਖਣ-ਯਾਤਰਾ ਜਾਰੀ ਰੱਖੋ: [ਸਧਾਰਨ ਪ੍ਰਮਾਣੀਕਰਨ](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
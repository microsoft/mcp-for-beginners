# ਗੇਟਵੇ ਨੀਤੀ: ਉਸ ਬੇਨਤੀ ਨੂੰ ਅਧਿਕਾਰ ਦਿਓ ਜਿਸਨੂੰ ਗੇਟਵੇ ਅਸਲ ਵਿੱਚ ਅੱਗੇ ਭੇਜਦਾ ਹੈ

> ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਕਈ MCP ਤੈਨਾਤੀਆਂ ਸਰਵਰ ਦੇ ਸਾਹਮਣੇ ਇੱਕ ਗੇਟਵੇ ਰੱਖਦੀਆਂ ਹਨ। ਗੇਟਵੇ ਟ੍ਰੈਫਿਕ ਨੂੰ ਰੂਟ ਕਰਦਾ ਹੈ,
ਦਰ-ਸੀਮਾ ਲਾਗੂ ਕਰਦਾ ਹੈ ਅਤੇ ਅਧਿਕਾਰ ਦਿੰਦਾ ਹੈ, ਅਕਸਰ JSON ਨੂੰ ਪਾਰਸ ਕੀਤੇ ਬਿਨਾਂ। ਕਿਉਂਕਿ
2026-07-28 ਤੋਂ, HTTP ਕਲਾਇੰਟ JSON-RPC ਵਿਧੀ, ਟੂਲ ਜਾਂ ਸਰੋਤ ਦਾ ਨਾਮ,
ਅਤੇ ਚੁਣੇ ਹੋਏ ਟੂਲ ਆਰਗੂਮੈਂਟਾਂ ਨੂੰ HTTP ਹੈਡਰਾਂ ਵਿੱਚ ਕਾਪੀ ਕਰਦੇ ਹਨ ਤਾਂ ਜੋ ਗੇਟਵੇ ਇਹ ਕੰਮ
ਘੱਟ ਖਰਚੇ ਨਾਲ ਕਰ ਸਕਣ। ਇਹ ਹੈਡਰ ਕਲਾਇੰਟ ਵੱਲੋਂ ਕੀਤੇ ਦਾਅਵੇ ਹਨ, ਤੱਥ ਨਹੀਂ। ਇਸ ਲੈਬ ਵਿੱਚ,
ਤੁਸੀਂ ਇੱਕ ਅਜਿਹਾ ਗੇਟਵੇ ਬਣਾਉਂਦੇ ਹੋ ਜੋ ਸਾਬਤ ਕਰਦਾ ਹੈ ਕਿ ਹੈਡਰ ਬਾਡੀ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ, ਟੋਕਨ ਦੀ
ਪ੍ਰਮਾਣਿਕਤਾ ਕਰਦਾ ਹੈ, ਅਤੇ ਫਿਰ ਟੋਕਨ ਤੇ ਉਸ ਬਾਡੀ ਦੇ ਆਧਾਰ 'ਤੇ ਅਧਿਕਾਰ ਦਿੰਦਾ ਹੈ ਜਿਸਨੂੰ ਉਹ ਅੱਗੇ ਭੇਜਦਾ ਹੈ—ਕਦੇ ਵੀ
ਸਿਰਫ਼ ਹੈਡਰ ਦੇ ਆਧਾਰ 'ਤੇ ਨਹੀਂ।

ਦਫ਼ਤਰੀ ਇਮਾਰਤ ਦੇ ਰਿਸੈਪਸ਼ਨ ਡੈਸਕ ਬਾਰੇ ਸੋਚੋ। ਤੁਹਾਡੇ ਵਿਜ਼ਟਰ ਸਟਿਕਰ 'ਤੇ ਲਿਖਿਆ ਹੈ "ਮੰਜ਼ਿਲ 3,
Sam ਨਾਲ ਮੀਟਿੰਗ।" ਸੁਰੱਖਿਆ ਕਰਮਚਾਰੀ ਜਾਂਚਦਾ ਹੈ ਕਿ ਸਟਿਕਰ ਵਿਜ਼ਟਰ ਲਾਗ ਵਿੱਚ ਦਰਜ ਬੁਕਿੰਗ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ,
ਤੁਹਾਡਾ ਪਛਾਣ-ਪੱਤਰ ਜਾਂਚਦਾ ਹੈ, ਅਤੇ ਬੁਕਿੰਗ ਤੇ ਪਛਾਣ-ਪੱਤਰ ਦੇ ਆਧਾਰ 'ਤੇ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ।
ਬੁਕਿੰਗ ਨਾਲ ਅਸਹਿਮਤ ਸਟਿਕਰ ਤੁਹਾਨੂੰ ਮੁੜ ਰਿਸੈਪਸ਼ਨ ਭੇਜਦਾ ਹੈ,
ਅਤੇ ਸਿਰਫ਼ ਸਟਿਕਰ ਨਾਲ ਕੋਈ ਦਰਵਾਜ਼ਾ ਨਹੀਂ ਖੁੱਲ੍ਹਦਾ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

- ਜਾਂਚੋ `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`ਅਤੇ `Mcp-Param-*`
  JSON-RPC ਬਾਡੀ ਨਾਲ ਮਿਲਾਓ, ਅਤੇ ਅਸੰਗਤਤਾ ਨੂੰ HTTP 400 ਨਾਲ ਰੱਦ ਕਰੋ ਅਤੇ `-32020`.
- ਗੈਰ-ਗੁਪਤ ਟੂਲ ਆਰਗੂਮੈਂਟ ਨੂੰ ਐਨੋਟੇਟ ਕਰੋ `x-mcp-header`ਅਤੇ ਪਛਾਣੋ ਕਿ
  ਕਿਹੜੀਆਂ ਐਨੋਟੇਸ਼ਨਾਂ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਮਨਾਹੀ ਕਰਦੀ ਹੈ।
- ਪ੍ਰਮਾਣਿਕਤਾ ਨੂੰ (ਦਸਤਖ਼ਤ, ਜਾਰੀਕਰਤਾ, ਦਰਸ਼ਕ, ਮਿਆਦ-ਸਮਾਪਤੀ) ਤੋਂ ਵੱਖ ਰੱਖੋ
  ਅਧਿਕਾਰ ਦੇਣ (ਸਕੋਪਾਂ)ਅਤੇ ਸਾਬਤ ਕਰੋ ਕਿ ਪ੍ਰੋਜੈਕਟ ਕੀਤੇ ਹੈਡਰ ਕਦੇ ਵੀ ਪਹੁੰਚ ਨਹੀਂ ਦਿੰਦੇ।
- ਇੱਕ `403 insufficient_scope` ਚੈਲੇਂਜ ਵਾਪਸ ਕਰੋ, ਫਿਰ ਸੀਮਿਤ ਸਟੈਪ-ਅੱਪ ਚਲਾਓ ਜੋ
  ਸਕੋਪਾਂ ਦਾ ਯੂਨੀਅਨ ਮੰਗਦਾ ਹੈ ਅਤੇ ਇਨਕਾਰ ਕਰਨ ਵਾਲੇ ਵਰਤੋਂਕਾਰ ਨੂੰ ਸੰਭਾਲਦਾ ਹੈ।
- W3C `traceparent`, `tracestate`ਅੱਗੇ ਲਿਜਾਓ, ਅਤੇ `baggage` MCP ਹੌਪ ਰਾਹੀਂ
  ਡਾਊਨਸਟ੍ਰੀਮ ਪ੍ਰਦਾਤਾ ਤੱਕ, ਅਤੇ ਰਾਹ ਵਿੱਚ ਸੰਵੇਦਨਸ਼ੀਲ ਸਮਾਨ ਹਟਾਓ।
- ਉਸ ਲਿਖਤ ਕਾਰਵਾਈ ਨੂੰ, ਜਿਸਦਾ ਜਵਾਬ ਗੁੰਮ ਹੋ ਗਿਆ ਹੋਵੇ, ਨਵੀਂ ਬੇਨਤੀ ID ਅਤੇ ਉਸੇ
  ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ, ਤਾਂ ਜੋ ਲਿਖਤ ਇੱਕ ਵਾਰ ਹੀ ਹੋਵੇ।

## ਪੂਰਵ-ਲੋੜਾਂ

ਪੂਰਾ ਕਰੋ [OAuth-ਸੁਰੱਖਿਅਤ MCP ਗ੍ਰੀਟਿੰਗ](../mcp-oauth2-demo/README.md),
[MCP ਟੂਲ ਬੇਨਤੀਆਂ ਨੂੰ ਰੂਟ ਕਰੋ](../mcp-routing/README.md)ਅਤੇ
[ਸਟੇਟਲੈੱਸ ਬੇਨਤੀਆਂ ਅਤੇ ਸਪਸ਼ਟ ਹੈਂਡਲ](../../03-GettingStarted/17-stateless-core/README.md).
ਇਹ [CIMD ਅਧਿਕਾਰਕਰਨ ਨਮੂਨਾ](../../02-Security/samples/cimd-dcr-auth/README.md)
ਹੈਡਰ ਅਤੇ RFC 9207 ਜਾਂਚਾਂ ਨਾਲ ਜਾਣ-ਪਛਾਣ ਕਰਾਉਂਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ 'ਤੇ ਇਹ ਲੈਬ ਆਧਾਰਿਤ ਹੈ।

| ਭਾਸ਼ਾ | ਰਨਟਾਈਮ | ਪਿੰਨ ਕੀਤਾ SDK | ਹਦਾਇਤਾਂ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ਹੱਲ](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` ਅਤੇ `@modelcontextprotocol/client` 2.4.0 | [TypeScript ਹੱਲ](solution/typescript/README.md) |

ਤੁਹਾਨੂੰ ਕਲਾਉਡ ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਅਸਲ ਪਛਾਣ ਪ੍ਰਦਾਤਾ ਜਾਂ ਪ੍ਰੋਡਕਸ਼ਨ
ਕ੍ਰੈਡੈਂਸ਼ਲਾਂ ਦੀ ਲੋੜ ਨਹੀਂ। ਸਭ ਕੁਝ `127.0.0.1` 'ਤੇ ਚੱਲਦਾ ਹੈ, ਜਿੱਥੇ ਸਥਾਨਕ ਜਾਰੀਕਰਤਾ ਦੀ ਸਾਈਨਿੰਗ
ਕੁੰਜੀ ਜਾਣ-ਬੁੱਝ ਕੇ ਸਰਵਜਨਕ ਹੈ, ਇਸ ਲਈ ਇਸਨੂੰ ਕਦੇ ਮੁੜ ਨਾ ਵਰਤੋ। ਇਸ ਪਾਠ ਦੇ ਅੰਤ 'ਤੇ ਦਿੱਤੀ Azure API Management ਨੀਤੀ
ਵਿਕਲਪਿਕ ਹੈ ਅਤੇ ਇਸ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ।

## ਬੇਨਤੀ ਦਾ ਪ੍ਰਵਾਹ

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

ਹਰ ਹੱਲ ਦੇ ਇਹੋ ਚਾਰ ਹਿੱਸੇ ਹਨ:

| ਹਿੱਸਾ | Python | TypeScript | ਇਹ ਕੀ ਕਰਦਾ ਹੈ |
| --- | --- | --- | --- |
| ਗੇਟਵੇ | `gateway.py` | `src/gateway.ts` | ਜਾਂਚ ਕਰਦਾ ਹੈ, ਪ੍ਰਮਾਣਿਕਤਾ ਕਰਦਾ ਹੈ, ਅਧਿਕਾਰ ਦਿੰਦਾ ਹੈ, ਇੱਕ ਸਪੈਨ ਰਿਕਾਰਡ ਕਰਦਾ ਹੈ ਅਤੇ ਜਾਂਚੇ ਗਏ ਬਿਲਕੁਲ ਉਹੀ ਬਾਈਟਾਂ ਅੱਗੇ ਭੇਜਦਾ ਹੈ। |
| MCP ਸਰਵਰ | `server.py` | `src/server.ts` | ਉਪਲਬਧ ਕਰਾਉਂਦਾ ਹੈ `get_forecast(region)` ਅਤੇ `book_slot(operation_key, region, slot)`, ਸਕੋਪਾਂ ਦੀ ਮੁੜ ਜਾਂਚ ਕਰਦਾ ਹੈ ਅਤੇ ਪ੍ਰਦਾਤਾ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ। |
| ਹੋਸਟ ਕਲਾਇੰਟ | `client.py` | `src/client.ts` | ਹੈਡਰਾਂ ਦੀ ਨਕਲ ਕਰਦਾ ਹੈ, ਸਕੋਪਾਂ ਦਾ ਸਟੈਪ-ਅੱਪ ਕਰਦਾ ਹੈ, ਟ੍ਰੇਸ ਸੰਦਰਭ ਅੱਗੇ ਪਹੁੰਚਾਉਂਦਾ ਹੈ ਅਤੇ ਗੁੰਮ ਜਵਾਬਾਂ ਦੀ ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ। |
| ਲੈਬ ਜਾਰੀਕਰਤਾ | `tokens.py` | `src/tokens.ts` | HS256 ਟੋਕਨ ਜਾਰੀ ਕਰਦਾ ਅਤੇ ਤਸਦੀਕ ਕਰਦਾ ਹੈ, ਅਤੇ ਨਕਲੀ ਸਹਿਮਤੀ ਤੇ ਕੋਡ ਅਦਲਾ-ਬਦਲੀ ਚਲਾਉਂਦਾ ਹੈ। |

## ਲੈਬ ਚਲਾਓ

ਤੋਂ [`solution/python`](solution/python/README.md), ਪਿੰਨ ਕੀਤਾ SDK ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ
ਹੋਸਟ ਕਲਾਇੰਟ ਚਲਾਓ। ਇਹ ਪ੍ਰਦਾਤਾ, MCP ਸਰਵਰ ਅਤੇ ਗੇਟਵੇ ਨੂੰ
ਮੁਫ਼ਤ ਲੂਪਬੈਕ ਪੋਰਟਾਂ 'ਤੇ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ।

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| ਆਉਟਪੁੱਟ | ਇਹ ਕੀ ਦਿਖਾਉਂਦਾ ਹੈ |
| --- | --- |
| `tools/list` | ਕੋਈ ਵੀ ਟੂਲ ਬਾਹਰ ਨਹੀਂ ਰੱਖਿਆ ਗਿਆ, ਇਸ ਲਈ ਦੋਵੇਂ `x-mcp-header` ਐਨੋਟੇਸ਼ਨਾਂ ਵੈਧ ਹਨ। |
| `same_trace` | ਸਰਵਰ ਦਾ ਸਪੈਨ ਹੋਸਟ ਦੀ ਟ੍ਰੇਸ ID ਸਾਂਝੀ ਕਰਦਾ ਹੈ। |
| `provider hop` | ਹੋਸਟ ਨੇ `tenant=contoso,user.email=alice@example.com`ਭੇਜਿਆ। ਸਿਰਫ਼ ਮਨਜ਼ੂਰ-ਸੂਚੀ ਵਾਲਾ `tenant` ਮੈਂਬਰ ਹੀ ਪ੍ਰਦਾਤਾ ਤੱਕ ਪਹੁੰਚਿਆ। |
| `step-up consent` | ਟੋਕਨ ਵਿੱਚ `forecast:read`ਸੀ। `book_slot` ਚੈਲੇਂਜ ਨੇ `slots:book`ਮੰਗਿਆ, ਅਤੇ ਕਲਾਇੰਟ ਨੇ ਦੋਵਾਂ ਦਾ ਯੂਨੀਅਨ ਮੰਗਿਆ। |
| `book_slot` | ਗੇਟਵੇ ਨੇ ਬੁਕਿੰਗ ਕਮਿਟ ਹੋਣ ਤੋਂ ਬਾਅਦ ਪਹਿਲਾ ਜਵਾਬ ਛੱਡ ਦਿੱਤਾ। ਮੁੜ ਕੋਸ਼ਿਸ਼ ਵਿੱਚ ਨਵੀਂ ਬੇਨਤੀ ID ਅਤੇ ਉਹੀ ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ ਵਰਤੀ ਗਈ, ਇਸ ਲਈ ਸਟੋਰ ਨੇ ਦੂਜੀ ਬੁਕਿੰਗ ਕਰਨ ਦੀ ਬਜਾਏ ਪਹਿਲੀ ਬੁਕਿੰਗ ਮੁੜ ਚਲਾਈ। |

TypeScript ਹੱਲ ਵਿੱਚ ਸਿਰਫ਼ ਟੈਸਟ ਹਨ। ਇੱਥੋਂ
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## ਰੂਟਿੰਗ ਹੈਡਰਾਂ ਨੂੰ ਬਾਡੀ ਨਾਲ ਮਿਲਾ ਕੇ ਜਾਂਚੋ

Streamable HTTP ਕਲਾਇੰਟ ਹਰ POST 'ਤੇ ਇਹ ਹੈਡਰ ਭੇਜਦਾ ਹੈ। ਗੇਟਵੇ ਇਹਨਾਂ ਨੂੰ
JSON ਪਾਰਸ ਕੀਤੇ ਬਿਨਾਂ ਪੜ੍ਹ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਪਹਿਲਾਂ ਇਸਨੂੰ ਸਾਬਤ ਕਰਨਾ ਪਵੇਗਾ ਕਿ ਇਹ ਸਹੀ ਹਨ।

| ਹੈਡਰ | ਬਾਡੀ ਦਾ ਸਰੋਤ | ਲਾਜ਼ਮੀ ਹੈ |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | ਹਰ ਬੇਨਤੀ |
| `Mcp-Method` | `method` | ਹਰ ਬੇਨਤੀ |
| `Mcp-Name` | `params.name` | `tools/call` ਅਤੇ `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

ਅਜਿਹੀ ਵਿਧੀ ਜੋ ਕਿਸੇ ਚੀਜ਼ ਦਾ ਨਾਮ ਨਹੀਂ ਦਿੰਦੀ, ਜਿਵੇਂ `tools/list` ਜਾਂ `server/discover`, ਉਸ ਵਿੱਚ
`Mcp-Name`ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਗੇਟਵੇ ਉਸਨੂੰ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

ਵੈਧ ਬੇਨਤੀ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਇੱਕ ਚੀਜ਼ ਬਦਲੋ, ਤਾਂ ਗੇਟਵੇ ਉਸਨੂੰ ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ
ਕੁਝ ਵੀ ਅੱਗੇ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ। ਇਹ ਉਹੀ ਨਕਾਰਾਤਮਕ ਮਾਮਲੇ ਹਨ ਜੋ
[2.x ਸੁਰੱਖਿਆ ਨਮੂਨਾ](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
ਆਪਣੇ ਸਰਵਰ ਨੂੰ ਭੇਜਦਾ ਹੈ:

| ਵੈਧ ਬੇਨਤੀ ਵਿੱਚ ਤਬਦੀਲੀ | ਨਤੀਜਾ | Python ਟੈਸਟ |
| --- | --- | --- |
| ਹਟਾਓ `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| ਭੇਜੋ `Mcp-Method: tools/list` ਨਾਲ `tools/call` ਬਾਡੀ | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| ਭੇਜੋ `tools/call` ਬਿਨਾਂ `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| ਭੇਜੋ `resources/read` ਨਾਲ `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| ਹਟਾਓ `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| ਭੇਜੋ `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` ਨਾਲ `data.supported` | `test_older_protocol_version_rejected_400_32022` |

ਉੱਪਰ ਦਿੱਤੀ ਵੈਧ `tools/list` ਬੇਨਤੀ, ਜਿਸ ਵਿੱਚ ਕੋਈ `Mcp-Name`ਨਹੀਂ ਹੈ,
`test_tools_list_without_mcp_name_passes`.

ਲਈ `resources/read`, `Mcp-Name` URI ਲੈ ਕੇ ਜਾਂਦਾ ਹੈ, ਉਦਾਹਰਨ ਲਈ
`Mcp-Name: forecast://regions`। ਸਾਦੇ ASCII ਵਜੋਂ ਨਾ ਭੇਜੀ ਜਾ ਸਕਣ ਵਾਲੀ ਕੀਮਤ
ਇਸ `=?base64?...?=` ਸੈਂਟੀਨਲ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ, ਅਤੇ ਗੇਟਵੇ ਤੁਲਨਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇਸਨੂੰ ਡੀਕੋਡ ਕਰਦਾ ਹੈ।

ਗੇਟਵੇ ਆਪਣੀਆਂ ਜਾਂਚਾਂ ਇੱਕ ਨਿਸ਼ਚਿਤ ਕ੍ਰਮ ਵਿੱਚ ਚਲਾਉਂਦਾ ਹੈ, ਅਤੇ ਹਰ ਅਸਫਲਤਾ
ਕਿਸੇ ਵੀ ਚੀਜ਼ ਨੂੰ ਅੱਗੇ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਬੇਨਤੀ ਰੋਕ ਦਿੰਦੀ ਹੈ:

1. ਬ੍ਰਾਊਜ਼ਰ `Origin` (403)ਨੂੰ, ਗੈਰ-JSON ਬਾਡੀ (415)ਨੂੰ, ਜਾਂ ਇਸ ਤੋਂ ਵੱਡੀ ਬਾਡੀ
   64 KB (413).
2. ਬੇਅਰਰ ਟੋਕਨ ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ ਕਰੋ (401).
3. ਇੱਕ JSON-RPC ਬੇਨਤੀ ਪਾਰਸ ਕਰੋ (`-32700` ਜਾਂ `-32600`).
4. ਦੁਹਰਾਇਆ ਰੂਟਿੰਗ ਹੈਡਰ, ਗੁੰਮ `MCP-Protocol-Version`
   (`-32020`)ਨੂੰ, ਜਾਂ ਗੇਟਵੇ ਵੱਲੋਂ ਸਮਰਥਿਤ ਨਾ ਹੋਣ ਵਾਲੇ ਵਰਜਨ ਨੂੰ ਰੱਦ ਕਰੋ (`-32022`).
5. ਜਾਂਚੋ `Mcp-Method` ਅਤੇ `Mcp-Name` ਨੂੰ ਬਾਡੀ ਨਾਲ ਮਿਲਾਓ (`-32020`).
6. ਗੇਟਵੇ ਨੀਤੀ ਵਿੱਚ ਟੂਲ ਜਾਂ ਵਿਧੀ ਲੱਭੋ। ਸੂਚੀ ਵਿੱਚ ਨਾ ਹੋਣ ਵਾਲੀ ਹਰ ਚੀਜ਼ ਰੱਦ ਹੋ ਜਾਂਦੀ ਹੈ
   403 `access_denied`.
7. ਹਰ `Mcp-Param-*` ਹੈਡਰ ਨੂੰ ਟੂਲ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਮਿਲਾ ਕੇ ਜਾਂਚੋ (`-32020`).
8. ਸਕੋਪਾਂ ਦੀ ਜਾਂਚ ਕਰੋ (403 `insufficient_scope`).
9. ਗੇਟਵੇ ਸਪੈਨ ਰਿਕਾਰਡ ਕਰੋ ਅਤੇ ਤਸਦੀਕ ਕੀਤੀਆਂ ਬਾਈਟਾਂ ਅੱਗੇ ਭੇਜੋ।

ਬਾਡੀ ਨਾਲ ਅਸਹਿਮਤ ਹੈਡਰ ਨੂੰ HTTP 400 ਅਤੇ JSON-RPC ਗਲਤੀ ਨਾਲ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ,
ਉਦਾਹਰਨ ਲਈ:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## ਗੈਰ-ਗੁਪਤ ਆਰਗੂਮੈਂਟ ਦੀ ਨਕਲ ਕਰੋ `Mcp-Param-Region`

ਇੱਕ ਸਰਵਰ ਕਲਾਇੰਟਾਂ ਨੂੰ ਟੂਲ ਆਰਗੂਮੈਂਟ ਦੀ ਨਕਲ ਇੱਕ `Mcp-Param-{Name}`
ਹੈਡਰ ਵਿੱਚ ਕਰਨ ਲਈ ਕਹਿ ਸਕਦਾ ਹੈ। ਮੌਸਮ ਦੀ ਭਵਿੱਖਬਾਣੀ ਵਾਲਾ ਖੇਤਰ ਗੁਪਤ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ Python ਸਰਵਰ ਇਸਨੂੰ ਐਨੋਟੇਟ ਕਰਦਾ ਹੈ:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` ਫਿਰ ਇਹ ਪ੍ਰਾਪਰਟੀ ਸਕੀਮਾ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਅਤੇ ਕਲਾਇੰਟ ਹਰ ਕਾਲ ਨਾਲ
`Mcp-Param-Region: north` ਭੇਜਦਾ ਹੈ:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

ਵਿਸ਼ੇਸ਼ਤਾ ਕਿਸੇ ਐਨੋਟੇਸ਼ਨ ਨੂੰ ਅਵੈਧ ਮੰਨਦੀ ਹੈ ਜੇ ਉਸਦੀ ਕੀਮਤ ਖਾਲੀ ਹੋਵੇ, RFC 9110 ਟੋਕਨ
ਨਾ ਹੋਵੇ, ਜਾਂ ਵੱਡੇ-ਛੋਟੇ ਅੱਖਰਾਂ ਦਾ ਫ਼ਰਕ ਕੀਤੇ ਬਿਨਾਂ ਕਿਸੇ ਹੋਰ ਐਨੋਟੇਸ਼ਨ ਨੂੰ ਦੁਹਰਾਉਂਦੀ ਹੋਵੇ। ਇਹ
'ਤੇ ਵੀ ਅਵੈਧ ਹੈ `number`, `object`ਜਾਂ `array` ਪੈਰਾਮੀਟਰ, ਜਾਂ ਕਿਸੇ ਪ੍ਰਾਪਰਟੀ 'ਤੇ
ਜੋ ਇਸ ਰਾਹੀਂ ਪਹੁੰਚੀ ਗਈ ਹੋਵੇ `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
ਜਾਂ `$ref`. ਕਲਾਇੰਟਾਂ ਨੂੰ ਅਵੈਧ ਐਨੋਟੇਸ਼ਨ ਵਾਲਾ ਟੂਲ ਆਪਣੀ
ਟੂਲ ਸੂਚੀ ਵਿੱਚੋਂ ਹਟਾਉਣਾ ਚਾਹੀਦਾ ਹੈ। Python SDK ਇਸ ਤੋਂ ਵੀ ਅੱਗੇ ਜਾਂਦਾ ਹੈ ਅਤੇ ਟੂਲ ਰਜਿਸਟਰ ਕਰਨ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ।

> [!IMPORTANT]
> ਪ੍ਰੌਕਸੀ, ਲੋਡ ਬੈਲੈਂਸਰ ਅਤੇ ਲਾਗ ਹੈਡਰ ਦੀਆਂ ਕੀਮਤਾਂ ਦੇਖ ਸਕਦੇ ਹਨ। ਕਦੇ ਵੀ
> ਪਾਸਵਰਡ, API ਕੁੰਜੀ, ਟੋਕਨ ਜਾਂ ਨਿੱਜੀ ਡਾਟਾ ਐਨੋਟੇਟ ਨਾ ਕਰੋ। ਵਿਸ਼ੇਸ਼ਤਾ ਕਹਿੰਦੀ ਹੈ ਕਿ ਸਰਵਰਾਂ ਨੂੰ
> **ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** ਇਹ।

ਗੇਟਵੇ ਇੱਕ `Mcp-Param-*` ਹੈਡਰ ਵੀ ਅੱਗੇ ਭੇਜਦਾ ਹੈ ਜਿਸਨੂੰ ਉਹ ਪਛਾਣਦਾ ਨਹੀਂ, ਜਿਵੇਂ
ਵਿਸ਼ੇਸ਼ਤਾ ਮੰਗਦੀ ਹੈ, ਪਰ ਉਹ ਹੈਡਰ ਕਦੇ ਵੀ ਨੀਤੀ ਸੰਬੰਧੀ ਫ਼ੈਸਲੇ ਨੂੰ ਨਹੀਂ ਬਦਲਦਾ।

## ਪ੍ਰਮਾਣਿਕਤਾ ਕਰੋ, ਫਿਰ ਬਾਡੀ ਦੇ ਆਧਾਰ 'ਤੇ ਅਧਿਕਾਰ ਦਿਓ

ਗੇਟਵੇ ਦੋ ਵੱਖਰੀਆਂ ਜਾਂਚਾਂ ਕਰਦਾ ਹੈ, ਅਤੇ ਹਰ ਜਾਂਚ ਲਈ ਟੈਸਟ ਵਿੱਚ ਵੱਖਰੇ ਤੌਰ 'ਤੇ
ਅਸਫਲਤਾ ਸ਼ਾਮਲ ਹੈ।

**ਪ੍ਰਮਾਣਿਕਤਾ** ਦਾ ਜਵਾਬ ਹੈ "ਕੌਣ ਕਾਲ ਕਰ ਰਿਹਾ ਹੈ?" ਗੇਟਵੇ ਤਸਦੀਕ ਕਰਦਾ ਹੈ
ਦਸਤਖ਼ਤ, `iss`, `aud`ਅਤੇ `exp`। ਕਿਸੇ ਹੋਰ ਜਾਰੀਕਰਤਾ ਦਾ ਟੋਕਨ ਅਸਫਲ ਹੋ ਜਾਂਦਾ ਹੈ, ਭਾਵੇਂ
ਉਸ ਵਿੱਚ ਹਰ ਸਕੋਪ ਹੋਵੇ; ਅਤੇ ਕਿਸੇ ਹੋਰ ਸਰੋਤ ਲਈ ਜਾਰੀ ਕੀਤਾ ਟੋਕਨ ਵੀ ਅਸਫਲ ਹੁੰਦਾ ਹੈ
ਕਿਉਂਕਿ ਦਰਸ਼ਕ ਇਸ ਗੇਟਵੇ ਦਾ URL ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਦੋਵਾਂ ਨੂੰ 401 ਮਿਲਦਾ ਹੈ `invalid_token`.
ਬਿਨਾਂ ਟੋਕਨ ਵਾਲੀ ਬੇਨਤੀ ਨੂੰ ਬਿਨਾਂ ਗਲਤੀ ਕੋਡ ਦੇ 401 ਮਿਲਦਾ ਹੈ, ਨਾਲ ਹੀ `scope` ਅਤੇ
`resource_metadata` ਤਾਂ ਜੋ ਕਲਾਇੰਟ ਨੂੰ ਪਤਾ ਲੱਗੇ ਕਿ ਕਿੱਥੋਂ ਸ਼ੁਰੂ ਕਰਨਾ ਹੈ:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**ਅਧਿਕਾਰਕਰਨ** ਦਾ ਜਵਾਬ ਹੈ "ਕੀ ਇਹ ਕਾਲਰ ਉਹ ਕਰ ਸਕਦਾ ਹੈ ਜੋ ਬਾਡੀ ਮੰਗਦੀ ਹੈ?" ਗੇਟਵੇ
ਬਾਡੀ ਵਿੱਚੋਂ ਟੂਲ ਦਾ ਨਾਮ ਪੜ੍ਹਦਾ ਹੈ (ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਤੋਂ ਬਾਅਦ ਕਿ ਹੈਡਰ ਇਸ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ) ਅਤੇ
ਲੋੜੀਂਦਾ ਸਕੋਪ ਲੱਭਦਾ ਹੈ। `slots:admin` ਦਾ ਅਰਥ ਹੈ `slots:book`, ਕਿਉਂਕਿ
ਸਰਵਰਾਂ ਨੂੰ ਸਕੋਪ ਦੀ ਲੜੀਵਾਰਤਾ ਦਾ ਧਿਆਨ ਰੱਖਣਾ ਪੈਂਦਾ ਹੈ। ਗੁੰਮ ਸਕੋਪ ਲਈ ਇੱਕੋ
ਚੈਲੇਂਜ ਮਿਲਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਓਪਰੇਸ਼ਨ ਲਈ ਲੋੜੀਂਦੇ ਸਾਰੇ ਸਕੋਪ ਦਰਜ ਹੁੰਦੇ ਹਨ:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

ਪ੍ਰੋਜੈਕਟ ਕੀਤੇ ਹੈਡਰ ਕਦੇ ਵੀ ਅਧਿਕਾਰ ਨਹੀਂ ਦਿੰਦੇ। ਅਜਿਹੀ ਬੇਨਤੀ ਜਿਸਦੇ ਹੈਡਰਾਂ ਵਿੱਚ
`get_forecast` ਨਾਮ ਹੋਵੇ, ਜਦਕਿ ਬਾਡੀ ਕਾਲ ਕਰਦੀ ਹੋਵੇ `book_slot` ਹੈਡਰ ਜਾਂਚ 'ਤੇ ਅਸਫਲ ਹੋ ਜਾਂਦੀ ਹੈ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ
ਕੋਈ ਸਕੋਪ ਤਰਕ ਚੱਲੇ। ਕਾਲਰ ਦੀ ਪਛਾਣ ਸਿਰਫ਼ ਟੋਕਨ ਦੇ `sub`
ਦਾਅਵੇ ਤੋਂ ਆਉਂਦੀ ਹੈ। ਗੇਟਵੇ `clientInfo` ਨੂੰ ਅਣਡਿੱਠਾ ਕਰਦਾ ਹੈ ਅਤੇ ਸਿਰਫ਼ ਮਨਜ਼ੂਰ-ਸੂਚੀ ਵਾਲੇ
ਹੈਡਰ ਅੱਗੇ ਭੇਜਦਾ ਹੈ, ਇਸ ਲਈ `X-User: admin` ਵਰਗਾ ਹੈਡਰ ਸਰਵਰ ਤੱਕ ਕਦੇ ਨਹੀਂ ਪਹੁੰਚਦਾ।

MCP ਸਰਵਰ ਉਸੇ ਟੋਕਨ ਦੀ ਮੁੜ ਤਸਦੀਕ ਕਰਦਾ ਹੈ ਅਤੇ ਸਕੋਪਾਂ ਦੀ ਮੁੜ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਗੇਟਵੇ ਨੂੰ ਬਾਈਪਾਸ ਕਰਨ ਵਾਲੀ ਬੇਨਤੀ ਵੀ
ਟੋਕਨ ਵੱਲੋਂ ਮਨਜ਼ੂਰ ਹੱਦ ਤੋਂ ਵੱਧ ਕੁਝ ਨਹੀਂ ਕਰ ਸਕਦੀ। ਜਦੋਂ
ਸਰਵਰ ਪ੍ਰਦਾਤਾ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ, ਤਾਂ ਉਹ ਆਪਣਾ ਕ੍ਰੈਡੈਂਸ਼ਲ ਵਰਤਦਾ ਹੈ, ਵਰਤੋਂਕਾਰ ਦਾ ਟੋਕਨ ਕਦੇ ਨਹੀਂ।

## ਸਕੋਪ ਗੁੰਮ ਹੋਵੇ ਤਾਂ ਸਟੈਪ-ਅੱਪ ਕਰੋ

ਜਦੋਂ ਹੋਸਟ ਨੂੰ `403 insufficient_scope`ਮਿਲਦਾ ਹੈ, ਤਾਂ ਇਹ:

1. ਪੜ੍ਹਦਾ ਹੈ `scope` ਚੈਲੇਂਜ ਵਿੱਚੋਂ।
2. ਪਹਿਲਾਂ ਮੰਗੇ ਸਕੋਪਾਂ ਅਤੇ ਚੈਲੇਂਜ ਵਿੱਚ ਮੰਗੇ ਗਏ
   ਸਕੋਪਾਂ ਦੇ ਯੂਨੀਅਨ ਦੀ ਬੇਨਤੀ ਕਰਦਾ ਹੈ। Python ਵਿੱਚ, `union_scopes()` ਤੋਂ `mcp.client.auth.utils` ਇਹ ਕੰਮ ਕਰਦਾ ਹੈ।
3. ਸਹਿਮਤੀ ਦੀ ਪ੍ਰਕਿਰਿਆ ਚਲਾਉਂਦਾ ਹੈ। ਲੈਬ ਜਾਰੀਕਰਤਾ ਇੱਕ ਸਹਿਮਤੀ ਕਾਲਬੈਕ ਚਲਾਉਂਦਾ ਹੈ ਜਿਸਨੂੰ ਟੈਸਟ ਸੈੱਟ ਕਰ ਸਕਦਾ ਹੈ
   ਤਾਂ ਜੋ ਮਨਜ਼ੂਰੀ ਦੇਵੇ, ਇਨਕਾਰ ਕਰੇ ਜਾਂ ਸਿਰਫ਼ ਕੁਝ ਸਕੋਪ ਦੇਵੇ।
4. ਪ੍ਰਮਾਣਿਤ ਕਰਦਾ ਹੈ `iss` authorization response ਵਿੱਚ ਦਰਜ issuer ਦੇ ਮੁਕਾਬਲੇ
   ਕੋਡ ਨੂੰ ਰੀਡੀਮ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ (RFC 9207).
5. ਨਵੇਂ token ਅਤੇ ਨਵੀਂ request ID ਨਾਲ ਮੂਲ ਬੇਨਤੀ ਨੂੰ ਇੱਕ ਵਾਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ।

ਕਲਾਇੰਟ ਹਰ ਸਰਵਰ ਅਤੇ ਕਾਰਵਾਈ ਲਈ ਇੱਕ ਵਾਰ step-up ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ। ਜੇ ਵਰਤੋਂਕਾਰ
ਇਨਕਾਰ ਕਰਦਾ ਹੈ, ਤਾਂ ਕਲਾਇੰਟ `StepUpDeclined`ਉਠਾਉਂਦਾ ਹੈ, ਆਪਣਾ ਮੌਜੂਦਾ token ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ, ਅਤੇ
ਉਸ ਕਾਰਵਾਈ ਲਈ ਮੁੜ ਪੁੱਛਦਾ ਨਹੀਂ। ਪੁਰਾਣੇ token ਵੱਲੋਂ ਪਹਿਲਾਂ ਹੀ ਮਨਜ਼ੂਰ ਕੀਤੀਆਂ ਕਾਲਾਂ
ਚੱਲਦੀਆਂ ਰਹਿੰਦੀਆਂ ਹਨ। ਜੇ issuer ਸਿਰਫ਼ ਕੁਝ scopes ਹੀ ਮਨਜ਼ੂਰ ਕਰਦਾ ਹੈ, ਤਾਂ ਮੁੜ ਕੋਸ਼ਿਸ਼
ਫਿਰ ਅਸਫਲ ਹੁੰਦੀ ਹੈ ਅਤੇ ਕਲਾਇੰਟ ਚੱਕਰ ਵਿੱਚ ਫਸਣ ਦੀ ਬਜਾਏ ਰੁਕ ਜਾਂਦਾ ਹੈ।

> [!NOTE]
> ਲੈਬ issuer ਵਿੱਚ browser redirect, PKCE, discovery ਜਾਂ client
> registration ਨਹੀਂ ਹੈ। ਇਹ ਸਿਰਫ਼ consent, union, `iss`ਅਤੇ retry ਤਰਕ ਦਿਖਾਉਂਦਾ ਹੈ। ਵਰਤੋ
> ਪੂਰੇ authorization code flow ਲਈ [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> ਜਾਂ ਕਿਸੇ ਅਸਲ identity provider ਦੀ।

## MCP hop ਰਾਹੀਂ trace ਨੂੰ ਅੱਗੇ ਲਿਜਾਓ

host ਬੇਨਤੀ ਦੇ `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

ਹਰ hop ਉਸੇ trace ID ਅਤੇ ਨਵੀਂ span ID ਨਾਲ ਇੱਕ child span ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway ਅਤੇ server spans sibling ਹਨ ਕਿਉਂਕਿ gateway ਬੇਨਤੀ ਦੀ
body ਨੂੰ ਬਿਨਾਂ ਬਦਲੇ ਅੱਗੇ ਭੇਜਦਾ ਹੈ, ਇਸ ਲਈ `_meta.traceparent` ਹਾਲੇ ਵੀ host span ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ।
gateway ਨੂੰ server ਦਾ parent ਬਣਾਉਣ ਲਈ, ਉਸਨੂੰ ਹੁਣੇ ਹੀ
ਪ੍ਰਮਾਣਿਤ ਕੀਤੀ body ਨੂੰ ਮੁੜ ਲਿਖਣਾ ਪਵੇਗਾ।

provider hop ਉੱਤੇ, server ਮਿਆਰੀ HTTP headers ਵਿੱਚ trace ਭੇਜਦਾ ਹੈ। ਇਹ
ਅੱਗੇ ਭੇਜਦਾ ਹੈ `tracestate` ਸਿਰਫ਼ ਉਦੋਂ ਜਦੋਂ `traceparent` parse ਕੀਤਾ ਗਿਆ ਹੋਵੇ, ਅਤੇ ਸਿਰਫ਼
allowlist ਕੀਤੀਆਂ baggage keys ਹੀ ਰੱਖਦਾ ਹੈ। ਇਹ semicolon ਨਾਲ ਵੱਖ ਕੀਤੀਆਂ member properties ਨੂੰ ਹਟਾ ਦਿੰਦਾ ਹੈ
ਕਿਉਂਕਿ key allowlist ਉਨ੍ਹਾਂ properties ਦੀ ਇਜਾਜ਼ਤ ਨਹੀਂ ਦਿੰਦੀ। ਇਸ ਨਾਲ ਹਟ ਜਾਂਦਾ ਹੈ
`user.email` ਵੱਖਰੇ member ਵਜੋਂ ਵੀ ਅਤੇ `tenant`ਉੱਤੇ property ਵਜੋਂ ਵੀ। ਗਲਤ-ਰੂਪ ਵਾਲਾ
`traceparent` ਕਾਲ ਨੂੰ ਅਸਫਲ ਨਹੀਂ ਕਰਦਾ। server ਨਵਾਂ trace ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ
`tracestate`ਨੂੰ ਹਟਾ ਦਿੰਦਾ ਹੈ, ਜਿਵੇਂ W3C Trace Context ਲਾਜ਼ਮੀ ਕਰਦਾ ਹੈ।

## ਗੁੰਮ ਹੋਏ ਜਵਾਬ ਦੀ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ, ਬਿਨਾਂ ਦੂਜੇ side effect ਦੇ

2026-07-28 ਨੂੰ, ਜਵਾਬ ਦੀ ਟੁੱਟੀ stream ਚੱਲ ਰਹੀ ਬੇਨਤੀ ਗੁਆ ਦਿੰਦੀ ਹੈ। ਇੱਥੇ
ਕੋਈ `Last-Event-ID` ਮੁੜ-ਚਲਾਉਣਾ ਨਹੀਂ ਹੈ। ਕਲਾਇੰਟ ਨੂੰ ਨਵੀਂ
request ID ਨਾਲ ਬੇਨਤੀ ਮੁੜ ਭੇਜਣੀ ਪਵੇਗੀ, ਇਸ ਲਈ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਸੁਰੱਖਿਅਤ ਬਣਾਉਣੀ ਚਾਹੀਦੀ ਹੈ।

ਟੈਸਟ gateway ਇੱਕ `book_slot` ਕਾਲ ਅੱਗੇ ਭੇਜਦਾ ਹੈ, booking ਨੂੰ commit ਹੋਣ ਦਿੰਦਾ ਹੈ, ਅਤੇ
ਫਿਰ ਖਾਲੀ event stream ਵਾਪਸ ਕਰਦਾ ਹੈ। ਕਲਾਇੰਟ ਨੂੰ ਕੋਈ ਜਵਾਬ ਨਹੀਂ ਮਿਲਦਾ ਅਤੇ
`ResponseLost`ਉਠਾਉਂਦਾ ਹੈ। ਫਿਰ ਇਹ ਉਹੀ arguments, ਜਿਸ ਵਿੱਚ ਉਹੀ
`operation_key`ਵੀ ਸ਼ਾਮਲ ਹੈ, ਨਵੀਂ JSON-RPC ID ਹੇਠ ਭੇਜਦਾ ਹੈ। booking store ਦੀ key caller
ਅਤੇ operation key ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਇਹ ਪਹਿਲੀ booking ਨੂੰ `replayed: true`
ਨਾਲ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਨਾ ਕਿ ਮੁੜ booking ਕਰਦਾ ਹੈ। ਮੇਲ ਖਾਂਦਾ ਟੈਸਟ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਨਵੀਂ key ਨਾਲ booking
ਦੋ ਵਾਰ ਹੋਵੇਗੀ, ਅਤੇ ਇੱਕ ਹੋਰ ਟੈਸਟ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਵੱਖਰੇ arguments ਨਾਲ ਉਹੀ key ਮੁੜ ਵਰਤਣ ਉੱਤੇ ਅਸਫਲਤਾ ਆਉਂਦੀ ਹੈ।

> [!TIP]
> ਹਰ ਵਰਤੋਂਕਾਰ ਦੇ ਇਰਾਦੇ ਲਈ, ਪਹਿਲੀ
> ਕੋਸ਼ਿਸ਼ ਤੋਂ ਪਹਿਲਾਂ operation key ਇੱਕ ਵਾਰ ਬਣਾਓ ਅਤੇ ਉਸ ਇਰਾਦੇ ਦੀ ਹਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਵਿੱਚ ਉਹੀ ਵਰਤੋ।

## ਲਾਜ਼ਮੀ ਲੋੜਾਂ ਅਤੇ ਲੈਬ ਅਭਿਆਸ

| ਨਿਯਮ | ਪੱਧਰ | ਸਰੋਤ | ਲੈਬ ਸਬੂਤ |
| --- | --- | --- | --- |
| ਹਰ ਬੇਨਤੀ ਉੱਤੇ `Mcp-Method` ਭੇਜੋ ਅਤੇ `Mcp-Name` ਉੱਤੇ `tools/call`, `resources/read`ਭੇਜੋ, ਅਤੇ `prompts/get` | ਲਾਜ਼ਮੀ | [ਮਿਆਰੀ ਬੇਨਤੀ headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | ਰੂਟਿੰਗ ਟੈਸਟ |
| ਗੁੰਮ ਜਾਂ ਮੇਲ ਨਾ ਖਾਂਦੇ ਰੂਟਿੰਗ header ਨੂੰ 400 ਅਤੇ `-32020` | ਲਾਜ਼ਮੀ | [ਸਰਵਰ ਪ੍ਰਮਾਣਿਕਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | ਰੂਟਿੰਗ ਟੈਸਟ |
| ਮਿਰਰ ਕੀਤੇ headers ਉੱਤੇ ਨਿਰਭਰ ਵਿਚੋਲਾ, ਗੈਰਮੌਜੂਦ ਜਾਂ ਪੁਰਾਣੇ version ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ | ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ | [ਸਰਵਰ ਪ੍ਰਮਾਣਿਕਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | version ਟੈਸਟ |
| ਸਰਵਰ parameters ਉੱਤੇ annotations ਜੋੜ ਸਕਦੇ ਹਨ; ਕਲਾਇੰਟ ਇਨ੍ਹਾਂ ਨੂੰ mirror ਕਰਦੇ ਹਨ ਅਤੇ ਗਲਤ annotations ਵਾਲੇ tools ਹਟਾ ਦਿੰਦੇ ਹਨ | ਕਰ ਸਕਦੇ ਹਨ / ਲਾਜ਼ਮੀ | [tool parameters ਤੋਂ custom headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` ਟੈਸਟ |
| ਸੰਵੇਦਨਸ਼ੀਲ parameters ਨੂੰ annotate ਨਾ ਕਰੋ | ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` ਇਕੱਲਾ annotated ਮੁੱਲ ਹੈ |
| header values ਨੂੰ body ਨਾਲ ਪ੍ਰਮਾਣਿਤ ਕਰੋ; ਅਣਪਛਾਤੇ `Mcp-Param-*` headers | ਲਾਜ਼ਮੀ | [custom headers ਲਈ ਸਰਵਰ ਦਾ ਵਿਹਾਰ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` ਟੈਸਟ |
| header ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਕਰੋ ਅਤੇ ਗਲਤ ਹੋਣ ਉੱਤੇ 403 ਨਾਲ ਰੱਦ ਕਰੋ `Origin` header | ਲਾਜ਼ਮੀ | [ਸੁਰੱਖਿਆ ਅਤੇ endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin ਟੈਸਟ |
| token audience ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਕਰੋ; ਗਲਤ ਜਾਂ ਮਿਆਦ ਪੁੱਗੇ token ਲਈ 401 ਵਾਪਸ ਕਰੋ | ਲਾਜ਼ਮੀ | [token ਸੰਭਾਲ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | ਪ੍ਰਮਾਣਿਕਤਾ ਟੈਸਟ |
| ਕਲਾਇੰਟ ਦਾ token upstream API ਨੂੰ ਅੱਗੇ ਨਾ ਭੇਜੋ | ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ | [ਸੁਰੱਖਿਆ ਬਾਰੇ ਵਿਚਾਰ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | provider credential ਟੈਸਟ |
| 403 ਨਾਲ `insufficient_scope`, `scope`ਅਤੇ `resource_metadata`ਵਾਪਸ ਕਰੋ, ਇੱਕ challenge ਵਿੱਚ ਲੋੜੀਂਦੇ ਸਾਰੇ scopes ਦੀ ਸੂਚੀ ਸਮੇਤ | ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ | [runtime ਦੀ insufficient scope ਗਲਤੀ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | scope ਟੈਸਟ |
| scope hierarchy ਦਾ ਧਿਆਨ ਰੱਖੋ | ਲਾਜ਼ਮੀ | [step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` ਟੈਸਟ |
| scopes ਦਾ union ਮੰਗੋ, ਵੱਧ ਤੋਂ ਵੱਧ ਕੁਝ ਵਾਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ, ਅਤੇ ਕੋਸ਼ਿਸ਼ਾਂ ਦਾ ਰਿਕਾਰਡ ਰੱਖੋ | ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ | [step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | step-up ਟੈਸਟ |
| ਮੌਜੂਦ ਹੋਣ ਉੱਤੇ `iss` ਕੋਡ ਰੀਡੀਮ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰਮਾਣਿਤ ਕਰੋ | ਲਾਜ਼ਮੀ | [authorization response ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 ਟੈਸਟ |
| ਮੌਜੂਦ ਹੋਣ ਉੱਤੇ, `traceparent`, `tracestate`ਅਤੇ `baggage` W3C ਫਾਰਮੈਟਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ | ਲਾਜ਼ਮੀ | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | trace ਟੈਸਟ |
| ਟੁੱਟੀ stream ਤੋਂ ਬੇਨਤੀ ਨੂੰ ਨਵੀਂ request ID ਨਾਲ ਮੁੜ ਜਾਰੀ ਕਰੋ | ਲਾਜ਼ਮੀ | [ਬਦਲਾਅ-ਸੂਚੀ ਆਈਟਮ 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | ਗੁੰਮ-ਜਵਾਬ ਟੈਸਟ |
| ਅਣਜਾਣ tools ਨੂੰ ਰੱਦ ਕਰੋ, ਅੱਗੇ ਭੇਜੇ ਜਾਣ ਵਾਲੇ headers ਦੀ allowlist ਬਣਾਓ, baggage ਫਿਲਟਰ ਕਰੋ, operation key ਵਰਤੋ | ਅਭਿਆਸ | ਇਹ ਲੈਬ | ਸਾਰੇ ਟੈਸਟ ਸਮੂਹ |

## ਜਾਂਚਾਂ ਨੂੰ Azure API Management ਨਾਲ ਨਕਸ਼ਾਬੱਧ ਕਰੋ (ਵਿਕਲਪਿਕ)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) ਉਹੀ ਜਾਂਚਾਂ ਨੂੰ Azure API
Management policy ਵਜੋਂ ਦਰਸਾਉਂਦਾ ਹੈ, ਇਸ ਅਨੁਸਾਰ
[APIM ਸੀਮਾ ਕੌਂਫਿਗਰ ਕਰੋ](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
ਇਹ ਵਰਤਦਾ ਹੈ `validate-jwt` ਪ੍ਰਮਾਣਿਕਤਾ ਲਈ, body ਨੂੰ ਇਸ ਨਾਲ parse ਕਰਦਾ ਹੈ
`preserveContent: true`ਦੀ ਤੁਲਨਾ ਕਰਦਾ ਹੈ `Mcp-Method`, `Mcp-Name`ਅਤੇ
`Mcp-Param-Region` body ਨਾਲ, ਪ੍ਰਮਾਣਿਤ token ਤੋਂ scopes ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਅਤੇ
ਬੇਨਤੀ ਨੂੰ ਇਸ ਨਾਲ ਅੱਗੇ ਭੇਜਦਾ ਹੈ `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` ਇੱਕ ਅਣਟੈਸਟ ਕੀਤਾ ਵਿਕਲਪਿਕ ਕੰਮ ਹੈ। ਇਸਨੂੰ deploy ਜਾਂ ਚਲਾਇਆ ਨਹੀਂ ਗਿਆ। ਇਸਨੂੰ
> ਉਸ ਉੱਤੇ ਭਰੋਸਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਗੈਰ-ਉਤਪਾਦਨ API Management instance ਵਿੱਚ ਟੈਸਟ ਕਰੋ।
> Python ਅਤੇ TypeScript ਟੈਸਟ ਹਵਾਲਾ ਵਿਹਾਰ ਹਨ।

## ਤੁਹਾਨੂੰ ਨਜ਼ਰ ਆਉਣ ਵਾਲੇ SDK ਅੰਤਰ

- **ਗਲਤ annotations:** Python `InvalidSignature` ਉਸ ਵੇਲੇ ਗਲਤੀ ਦਿੰਦਾ ਹੈ
  ਜਦੋਂ ਤੁਸੀਂ tool ਰਜਿਸਟਰ ਕਰਦੇ ਹੋ। TypeScript 2.4.0 ਚੇਤਾਵਨੀ ਦਰਜ ਕਰਦਾ ਹੈ ਅਤੇ ਫਿਰ ਵੀ ਇਸਨੂੰ ਰਜਿਸਟਰ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ
  TypeScript ਟੈਸਟ gateway ਦੇ ਆਪਣੇ annotation scanner ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।
- **ਰੂਟਿੰਗ ਜਾਂਚਾਂ:** Python ਦਾ `classify_inbound_request()` ਜਾਂਚਦਾ ਹੈ `Mcp-Name`.
  TypeScript SDK ਆਪਣੀਆਂ ਮੌਜੂਦਗੀ ਅਤੇ ਨਾਮ ਦੀਆਂ ਜਾਂਚਾਂ ਅੰਦਰੂਨੀ ਤੌਰ ਉੱਤੇ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ
  `src/gateway.ts` ਇਹ ਜਾਂਚਾਂ ਖੁਦ ਕਰਦਾ ਹੈ।
- **ਗੁੰਮ token challenge:** ਜਦੋਂ
  token ਗੁੰਮ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਦੋਵੇਂ ਲੈਬ gateway ਕੋਈ error code ਨਹੀਂ ਭੇਜਦੇ, ਜਿਵੇਂ RFC 6750 ਦੇ ਭਾਗ 3.1 ਵਿੱਚ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਗਈ ਹੈ। TypeScript SDK ਦਾ ਆਪਣਾ
  ਵੀ `requireBearerAuth` ਜੋੜਦਾ ਹੈ `invalid_token`.
- **ਟੋਪੋਲੋਜੀ:** Python gateway, server ਅਤੇ provider ਨੂੰ ਤਿੰਨ
  loopback listeners ਵਜੋਂ ਚਲਾਉਂਦਾ ਹੈ। TypeScript ਸਿਰਫ਼ gateway ਨੂੰ loopback ਉੱਤੇ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ
  server ਅਤੇ provider ਨੂੰ process ਦੇ ਅੰਦਰ ਕਾਲ ਕਰਦਾ ਹੈ।

## ਵਿਹਾਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

Python ਵਿੱਚ 44 ਟੈਸਟ ਹਨ, `test_gateway.py`ਅਤੇ TypeScript ਵਿੱਚ 27 ਟੈਸਟ ਹਨ
`test/gateway.test.ts`. ਇਹ offline ਹਨ ਅਤੇ ਅਸਥਾਈ loopback ports ਵਰਤਦੇ ਹਨ।

| ਮਾਪਦੰਡ | Python ਟੈਸਟ | TypeScript ਟੈਸਟ |
| --- | --- | --- |
| ਬਿਨਾਂ `Mcp-Name` ਇੱਕ ਵੈਧ ਬੇਨਤੀ | `test_tools_list_without_mcp_name_passes` | "tools/Mcp-Name ਤੋਂ ਬਿਨਾਂ list ਪਾਸ ਹੁੰਦੀ ਹੈ" |
| `Mcp-Name` ਇਹ URI ਹੈ `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | ਪੋਰਟ ਨਹੀਂ ਕੀਤਾ |
| ਗੁੰਮ ਜਾਂ ਮੇਲ ਨਾ ਖਾਂਦਾ `Mcp-Method` 400 ਦਿੰਦਾ ਹੈ ਅਤੇ `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "ਗੁੰਮ Mcp-Method ਨੂੰ 400 ਅਤੇ -32020 ਨਾਲ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ", "body ਨਾਲ ਅਸਹਿਮਤ Mcp-Method ਨੂੰ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ" |
| ਗੁੰਮ ਜਾਂ ਮੇਲ ਨਾ ਖਾਂਦਾ `Mcp-Name` ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਅੱਗੇ ਨਹੀਂ ਭੇਜਿਆ ਜਾਂਦਾ | `test_missing_mcp_name_on_tools_call_rejected` | "body ਨਾਲ ਅਸਹਿਮਤ Mcp-Name ਨੂੰ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਅੱਗੇ ਨਹੀਂ ਭੇਜਿਆ ਜਾਂਦਾ", "Mcp-Name ਤੋਂ ਬਿਨਾਂ tools/ਕਾਲ ਨੂੰ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਅੱਗੇ ਨਹੀਂ ਭੇਜਿਆ ਜਾਂਦਾ" |
| protocol version ਦੀ ਜਾਂਚ ਕੀਤੀ ਜਾਂਦੀ ਹੈ | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "ਗੁੰਮ protocol version ਲਈ -32020 ਅਤੇ ਪੁਰਾਣੇ version ਲਈ -32022 ਹੁੰਦਾ ਹੈ" |
| ਦੁਹਰਾਏ headers, `Origin`ਅਤੇ GET ਨੂੰ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "ਦੁਹਰਾਇਆ ਰੂਟਿੰਗ header ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ" |
| ਵੈਧ `Mcp-Param-Region` annotation ਨੂੰ mirror ਕਰਕੇ ਪ੍ਰਮਾਣਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "ਸੂਚੀਬੱਧ schema ਵਿੱਚ x-mcp-header ਹੁੰਦਾ ਹੈ ਅਤੇ SDK client ਇਸਨੂੰ mirror ਕਰਦਾ ਹੈ" |
| ਗਲਤ annotation ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "ਵੈਧ ਅਤੇ ਗਲਤ x-mcp-header annotations" |
| ਇੱਕ header/body ਨਾਲ ਮੇਲ ਨਾ ਖਾਣ ਜਾਂ ਗੁੰਮ `Mcp-Param` header ਨੂੰ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "body ਨਾਲ ਅਸਹਿਮਤ Region header ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਅੱਗੇ ਨਹੀਂ ਭੇਜਿਆ ਜਾਂਦਾ", "ਗੁੰਮ Region header ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ" |
| ਅਣਪਛਾਤਾ `Mcp-Param` header ਅੱਗੇ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਕੋਈ ਅਧਿਕਾਰ ਨਹੀਂ ਦਿੰਦਾ | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | ਪੋਰਟ ਨਹੀਂ ਕੀਤਾ |
| ਪ੍ਰਮਾਣਿਕਤਾ: ਗੁੰਮ token, issuer, audience, ਮਿਆਦ, signature | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "ਗੁੰਮ token ਲਈ resource metadata ਅਤੇ ਬਿਨਾਂ error code ਦੇ 401 ਮਿਲਦਾ ਹੈ", "ਗਲਤ issuer ਤੋਂ ਆਏ token ਲਈ ਹਰ scope ਹੋਣ ਦੇ ਬਾਵਜੂਦ 401 ਮਿਲਦਾ ਹੈ", "ਕਿਸੇ ਹੋਰ resource ਲਈ token ਹੋਣ ਉੱਤੇ 401 ਮਿਲਦਾ ਹੈ", "ਮਿਆਦ ਪੁੱਗੇ token ਲਈ 401 ਮਿਲਦਾ ਹੈ" |
| ਅਧਿਕਾਰ: scopes, issuer ਤੋਂ ਵੱਖ ਰੱਖੇ ਗਏ | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "ਗੁੰਮ scope ਲਈ 403 ਮਿਲਦਾ ਹੈ insufficient_scope ਅਤੇ ਮੰਗਣ ਲਈ scope ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ" |
| ਪ੍ਰੋਜੈਕਟ ਕੀਤੇ headers ਅਤੇ `clientInfo` ਅਧਿਕਾਰ ਨਹੀਂ ਦਿੰਦੇ | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "ਪ੍ਰੋਜੈਕਟ ਕੀਤੇ headers ਅਧਿਕਾਰ ਨਹੀਂ ਦਿੰਦੇ: headers ਇੱਕ ਮਨਜ਼ੂਰਸ਼ੁਦਾ tool ਦਾ ਨਾਮ ਦਿੰਦੇ ਹਨ, ਜਦਕਿ body ਕਿਸੇ ਹੋਰ ਦਾ", "ਪਛਾਣ token ਤੋਂ ਮਿਲਦੀ ਹੈ, clientInfo ਜਾਂ header ਤੋਂ ਨਹੀਂ" |
| server scopes ਦੀ ਮੁੜ ਜਾਂਚ ਕਰਦਾ ਹੈ | `test_server_rechecks_scope_when_gateway_bypassed` | "gateway ਨੂੰ ਬਾਈਪਾਸ ਕਰਨ ਉੱਤੇ server scopes ਦੀ ਮੁੜ ਜਾਂਚ ਕਰਦਾ ਹੈ" |
| step-up: challenge, consent, union, ਇੱਕ ਵਾਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, consent, scopes ਦਾ union ਅਤੇ ਇੱਕ ਵਾਰ ਮੁੜ ਕੋਸ਼ਿਸ਼" |
| step-up ਤੋਂ ਇਨਕਾਰ ਕਰਨ ਉੱਤੇ ਮੌਜੂਦਾ ਪਹੁੰਚ ਬਰਕਰਾਰ ਰਹਿੰਦੀ ਹੈ ਅਤੇ ਚੱਕਰ ਨਹੀਂ ਬਣਦਾ | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "ਇਨਕਾਰ ਕਰਨ ਉੱਤੇ ਮੌਜੂਦਾ ਪਹੁੰਚ ਬਰਕਰਾਰ ਰਹਿੰਦੀ ਹੈ ਅਤੇ ਚੱਕਰ ਨਹੀਂ ਬਣਦਾ" |
| step-up ਮੁੜ ਕੋਸ਼ਿਸ਼ਾਂ ਦੀ ਹੱਦ ਨਿਰਧਾਰਤ ਹੈ | `test_step_up_bounded_when_issuer_grants_subset` | "ਜਦੋਂ issuer ਸਿਰਫ਼ ਕੁਝ scopes ਮਨਜ਼ੂਰ ਕਰਦਾ ਹੈ ਤਾਂ ਮੁੜ ਕੋਸ਼ਿਸ਼ਾਂ ਦੀ ਹੱਦ ਨਿਰਧਾਰਤ ਹੁੰਦੀ ਹੈ" |
| RFC 9207 `iss` code exchange ਤੋਂ ਪਹਿਲਾਂ ਜਾਂਚਿਆ ਜਾਂਦਾ ਹੈ | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: ਗਲਤ ਜਾਂ ਗੁੰਮ iss, token exchange ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਰੋਕ ਦਿੰਦਾ ਹੈ" |
| provider ਤੱਕ ਇੱਕੋ trace ID ਅਤੇ ਸਹੀ parent links | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "ਇੱਕੋ trace ID, ਨਵੀਆਂ span IDs, tracestate ਬਰਕਰਾਰ, ਸੰਵੇਦਨਸ਼ੀਲ baggage ਹਟਾਈ ਜਾਂਦੀ ਹੈ" |
| `tracestate` ਬਰਕਰਾਰ, ਸੰਵੇਦਨਸ਼ੀਲ baggage ਹਟਾਈ ਜਾਂਦੀ ਹੈ, ਵਰਤੋਂਕਾਰ ਦਾ token ਅੱਗੇ ਨਹੀਂ ਭੇਜਿਆ ਜਾਂਦਾ | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "ਇੱਕੋ trace ID, ਨਵੀਆਂ span IDs, tracestate ਬਰਕਰਾਰ, ਸੰਵੇਦਨਸ਼ੀਲ baggage ਹਟਾਈ ਜਾਂਦੀ ਹੈ" |
| ਗਲਤ-ਰੂਪ ਵਾਲਾ `traceparent` ਨਵਾਂ trace ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ | `test_malformed_traceparent_starts_new_trace_not_rejected` | "ਗਲਤ-ਰੂਪ ਵਾਲਾ traceparent ਕਾਲ ਨੂੰ ਅਸਫਲ ਕਰਨ ਦੀ ਬਜਾਏ ਨਵਾਂ trace ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ" |
| ਗੁੰਮ ਜਵਾਬ: ਨਵੀਂ ID, ਉਹੀ key, ਇੱਕ side effect, ਕੋਈ `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "ਨਵੀਂ request ID, ਉਹੀ operation key, ਇੱਕ booking" |
| ਜਦੋਂ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਦਾ ਕੋਈ ਮੌਕਾ ਬਾਕੀ ਨਾ ਹੋਵੇ, ਤਾਂ ਗੁੰਮ ਹੋਇਆ ਜਵਾਬ ਪੈਦਾ ਕਰਦਾ ਹੈ `ResponseLost` | `test_fresh_key_retry_would_double_book` | "ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ਾਂ ਖ਼ਤਮ ਹੋਣ 'ਤੇ ਗੁੰਮ ਹੋਇਆ ਜਵਾਬ ResponseLost ਵਜੋਂ ਸਾਹਮਣੇ ਆਉਂਦਾ ਹੈ" |
| ਨਵੀਂ ਕੁੰਜੀ ਨਾਲ ਦੋ ਵਾਰ ਬੁਕਿੰਗ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਨਵੀਆਂ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਮੁੜ ਵਰਤੀ ਕੁੰਜੀ ਅਸਫਲ ਹੋ ਜਾਂਦੀ ਹੈ | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | ਪੋਰਟ ਨਹੀਂ ਕੀਤਾ ਗਿਆ |
| ਦਸਤਾਵੇਜ਼ੀਕ੍ਰਿਤ ਡੈਮੋ ਆਉਟਪੁੱਟ ਮੇਲ ਖਾਂਦਾ ਹੈ | `test_documented_demo_output` | ਲਾਗੂ ਨਹੀਂ |

## ਇਹ ਲੈਬ ਕੀ ਸ਼ਾਮਲ ਨਹੀਂ ਕਰਦੀ

- ਅਸਲ ਪਛਾਣ ਪ੍ਰਦਾਤਾ, ਬ੍ਰਾਊਜ਼ਰ ਰੀਡਾਇਰੈਕਟ, PKCE, ਅਧਿਕਾਰ ਸਰਵਰ
  ਖੋਜ, ਕਲਾਇੰਟ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ।
- OpenTelemetry SDK ਅਤੇ ਐਕਸਪੋਰਟਰ। ਲੈਬ ਸਪੈਨਾਂ ਨੂੰ ਮੈਮੋਰੀ ਵਿੱਚ ਰਿਕਾਰਡ ਕਰਦੀ ਹੈ ਤਾਂ ਜੋ ਟੈਸਟ
  ਉਹਨਾਂ ਦੀ ਜਾਂਚ ਕਰ ਸਕਣ।
- ਗੇਟਵੇ 'ਤੇ ਜਵਾਬਾਂ ਦੀ ਕੈਸ਼ਿੰਗ। ਹਰ ਨਤੀਜੇ ਦਾ `cacheScope` Cache-Control ਸਿਰਲੇਖ
  ਸਾਂਝਾ ਵਿਚੋਲਾ ਇਸਨੂੰ ਕੈਸ਼ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ।
- Tasks ਐਕਸਟੈਂਸ਼ਨ, ਦਰ-ਸੀਮਾ ਅਤੇ ਉਤਪਾਦਨ ਲਈ ਕੁੰਜੀ ਪ੍ਰਬੰਧਨ।

## ਸਰੋਤ-ਸਬੰਧੀ ਹਵਾਲੇ

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, ਅਤੇ
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (ਰੱਦ ਕਰਦਾ ਹੈ ਇੱਕ ਅਵੈਧ `x-mcp-header` ਨੂੰ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਵੇਲੇ) ਅਤੇ
  `src/mcp/client/auth/utils.py` (`union_scopes` ਅਤੇ
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) ਅਤੇ
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- ਲੈਬ ਦੇ ਨਮੂਨੇ ਪਾਲਣਾ ਕਰਦੇ ਹਨ `02-Security/samples/cimd-dcr-auth` ਇਸ
  ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ, ਇਸ ਨੂੰ ਬਦਲੇ ਬਿਨਾਂ।
- [Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [ਅਧਿਕਾਰਕਰਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  ਅਤੇ [2026-07-28 ਦਾ ਬਦਲਾਅ-ਚਿੱਠਾ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), ਅਤੇ
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

ਵਾਪਸ ਜਾਓ [ਉੱਨਤ ਵਿਸ਼ਿਆਂ ਵਾਲੇ ਪਾਠ](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
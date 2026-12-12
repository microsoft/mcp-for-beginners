# ಗೇಟ್‌ವೇ ನೀತಿ: ಗೇಟ್‌ವೇ ನಿಜವಾಗಿ ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ವಿನಂತಿಗೆ ಅನುಮತಿ ನೀಡಿ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಳ್ಳುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಅನೇಕ MCP ನಿಯೋಜನೆಗಳು ಸರ್ವರ್‌ನ ಮುಂದೆ ಗೇಟ್‌ವೇಯನ್ನು ಇರಿಸುತ್ತವೆ. ಗೇಟ್‌ವೇ ಟ್ರಾಫಿಕ್ ಅನ್ನು ರೂಟ್ ಮಾಡುತ್ತದೆ,
ದರ ಮಿತಿಗಳನ್ನು ವಿಧಿಸುತ್ತದೆ ಮತ್ತು ಅನುಮತಿಸುತ್ತದೆ; ಸಾಮಾನ್ಯವಾಗಿ JSON ಅನ್ನು ಪಾರ್ಸ್ ಮಾಡದೆಯೇ. ರಿಂದ
2026-07-28, HTTP ಕ್ಲೈಂಟ್‌ಗಳು JSON-RPC ವಿಧಾನ, ಟೂಲ್ ಅಥವಾ ರಿಸೋರ್ಸ್‌ನ ಹೆಸರು,
ಮತ್ತು ಆಯ್ದ ಟೂಲ್ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು HTTP ಹೆಡರ್‌ಗಳಿಗೆ ನಕಲಿಸುತ್ತವೆ, ಇದರಿಂದ ಗೇಟ್‌ವೇಗಳು ಇದನ್ನು
ಕಡಿಮೆ ವೆಚ್ಚದಲ್ಲಿ ಮಾಡಬಹುದು. ಆ ಹೆಡರ್‌ಗಳು ಕ್ಲೈಂಟ್ ಮಾಡುವ ಹೇಳಿಕೆಗಳು, ಸತ್ಯಗಳಲ್ಲ. ಈ ಲ್ಯಾಬ್‌ನಲ್ಲಿ,
ಹೆಡರ್‌ಗಳು ಬಾಡಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸುವ, ಟೋಕನ್ ಅನ್ನು ದೃಢೀಕರಿಸುವ
ಮತ್ತು ನಂತರ ಅದು ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಟೋಕನ್ ಹಾಗೂ ಬಾಡಿಯಿಂದ ಅನುಮತಿಸುವ ಗೇಟ್‌ವೇಯನ್ನು ನಿರ್ಮಿಸುತ್ತೀರಿ;
ಒಂದು ಹೆಡರ್‌ನ ಆಧಾರದ ಮೇಲೆ ಎಂದಿಗೂ ಅಲ್ಲ.

ಕಚೇರಿ ಕಟ್ಟಡದ ಮುಂಭಾಗದ ಸ್ವಾಗತ ಮೇಜನ್ನು ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ. ನಿಮ್ಮ ಸಂದರ್ಶಕ ಸ್ಟಿಕ್ಕರ್‌ನಲ್ಲಿ "ಮಹಡಿ 3,
ಸ್ಯಾಮ್ ಜೊತೆ ಸಭೆ" ಎಂದು ಬರೆಯಲಾಗಿದೆ. ಕಾವಲುಗಾರ ಸ್ಟಿಕ್ಕರ್‌ನಲ್ಲಿರುವುದು ಸಂದರ್ಶಕರ ದಾಖಲೆ ಪುಸ್ತಕದ
ಬುಕಿಂಗ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸುತ್ತಾನೆ, ನಿಮ್ಮ ಗುರುತಿನ ಚೀಟಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತಾನೆ ಮತ್ತು ಬುಕಿಂಗ್ ಹಾಗೂ ಗುರುತಿನ
ಚೀಟಿಯ ಆಧಾರದ ಮೇಲೆ ನಿರ್ಧರಿಸುತ್ತಾನೆ. ಬುಕಿಂಗ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗದ ಸ್ಟಿಕ್ಕರ್ ಇದ್ದರೆ ನಿಮ್ಮನ್ನು ಸ್ವಾಗತ ಮೇಜಿಗೆ ಹಿಂತಿರುಗಿಸಲಾಗುತ್ತದೆ,
ಮತ್ತು ಸ್ಟಿಕ್ಕರ್ ಒಂದರಿಂದಲೇ ಯಾವ ಬಾಗಿಲೂ ತೆರೆಯುವುದಿಲ್ಲ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

- ಪರಿಶೀಲಿಸಿ `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, ಮತ್ತು `Mcp-Param-*`
  JSON-RPC ಬಾಡಿಯೊಂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆಯೇ ಎಂದು; ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ HTTP 400 ಜೊತೆಗೆ ತಿರಸ್ಕರಿಸಿ ಮತ್ತು `-32020`.
- ರಹಸ್ಯವಲ್ಲದ ಟೂಲ್ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗೆ `x-mcp-header`ಟಿಪ್ಪಣಿ ಸೇರಿಸಿ, ಮತ್ತು
  ಸ್ಪೆಸಿಫಿಕೇಶನ್ ನಿಷೇಧಿಸುವ ಟಿಪ್ಪಣಿಗಳನ್ನು ಗುರುತಿಸಿ.
- ದೃಢೀಕರಣವನ್ನು (ಸಹಿ, issuer, audience, expiry) ನಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿಡಿ:
  ಅನುಮತೀಕರಣ (scopes)ಮತ್ತು ಪ್ರೊಜೆಕ್ಟ್ ಮಾಡಿದ ಹೆಡರ್‌ಗಳು ಎಂದಿಗೂ ಪ್ರವೇಶವನ್ನು ನೀಡುವುದಿಲ್ಲ ಎಂದು ಸಾಬೀತುಪಡಿಸಿ.
- ಒಂದು `403 insufficient_scope` ಚಾಲೆಂಜ್ ಹಿಂತಿರುಗಿಸಿ, ನಂತರ ಮಿತಿಗೊಳಿಸಿದ ಹಂತ-ಏರಿಕೆಯನ್ನು ನಡೆಸಿ; ಅದು ಸ್ಕೋಪ್‌ಗಳ ಒಕ್ಕೂಟವನ್ನು
  ಕೋರಬೇಕು ಮತ್ತು ಬಳಕೆದಾರರು ನಿರಾಕರಿಸಿದಾಗ ಅದನ್ನು ನಿಭಾಯಿಸಬೇಕು.
- W3C ಅನ್ನು ಸಾಗಿಸಿ `traceparent`, `tracestate`, ಮತ್ತು `baggage` MCP ಹಾಪ್ ದಾಟಿ
  ಡೌನ್‌ಸ್ಟ್ರೀಮ್ ಪ್ರೊವೈಡರ್‌ಗೆ; ಮಾರ್ಗಮಧ್ಯೆ ಸೂಕ್ಷ್ಮ ಮಾಹಿತಿಯ ಹೊರೆಗಳನ್ನು ತೆಗೆದುಹಾಕಿ.
- ಪ್ರತಿಕ್ರಿಯೆ ಕಳೆದುಹೋದ ಬರವಣಿಗೆ ಕಾರ್ಯವನ್ನು, ಹೊಸ ವಿನಂತಿ ID ಮತ್ತು ಅದೇ
  ಕಾರ್ಯಾಚರಣೆ ಕೀಲಿಯೊಂದಿಗೆ ಮರುಪ್ರಯತ್ನಿಸಿ; ಇದರಿಂದ ಬರವಣಿಗೆ ಕಾರ್ಯ ಒಂದೇ ಬಾರಿ ನಡೆಯುತ್ತದೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಪೂರ್ಣಗೊಳಿಸಿ [OAuth-ರಕ್ಷಿತ MCP ಶುಭಾಶಯ](../mcp-oauth2-demo/README.md),
[MCP ಟೂಲ್ ವಿನಂತಿಗಳನ್ನು ರೂಟ್ ಮಾಡಿ](../mcp-routing/README.md), ಮತ್ತು
[ಸ್ಟೇಟ್‌ಲೆಸ್ ವಿನಂತಿಗಳು ಹಾಗೂ ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು](../../03-GettingStarted/17-stateless-core/README.md).
ದಿ [CIMD ದೃಢೀಕರಣ ಮಾದರಿ](../../02-Security/samples/cimd-dcr-auth/README.md)
ಈ ಲ್ಯಾಬ್ ಆಧರಿಸಿರುವ ಹೆಡರ್ ಮತ್ತು RFC 9207 ಪರಿಶೀಲನೆಗಳನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ.

| ಭಾಷೆ | ರನ್‌ಟೈಮ್ | ನಿಗದಿಪಡಿಸಿದ SDK | ಸೂಚನೆಗಳು |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ಪರಿಹಾರ](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` ಮತ್ತು `@modelcontextprotocol/client` 2.4.0 | [TypeScript ಪರಿಹಾರ](solution/typescript/README.md) |

ನಿಮಗೆ ಕ್ಲೌಡ್ ಚಂದಾದಾರಿಕೆ, ನಿಜವಾದ ಗುರುತಿನ ಪೂರೈಕೆದಾರ ಅಥವಾ ಪ್ರೊಡಕ್ಷನ್
ಪ್ರಮಾಣಪತ್ರಗಳ ಅಗತ್ಯವಿಲ್ಲ. ಎಲ್ಲವೂ ಸ್ಥಳೀಯ `127.0.0.1` ನಲ್ಲಿ ನಡೆಯುತ್ತದೆ; ಅದರ ಸಹಿ
ಕೀ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಸಾರ್ವಜನಿಕವಾಗಿದೆ, ಆದ್ದರಿಂದ ಅದನ್ನು ಎಂದಿಗೂ ಮರುಬಳಸಬೇಡಿ. ಈ ಪಾಠದ ಕೊನೆಯಲ್ಲಿರುವ Azure API Management ನೀತಿ
ಐಚ್ಛಿಕ, ಪರೀಕ್ಷಿಸದ ಆಯ್ಕೆಯಾಗಿದೆ.

## ವಿನಂತಿಯ ಹರಿವು ಹೇಗಿದೆ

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

ಪ್ರತಿಯೊಂದು ಪರಿಹಾರದಲ್ಲೂ ಒಂದೇ ನಾಲ್ಕು ಭಾಗಗಳಿವೆ:

| ಭಾಗ | Python | TypeScript | ಅದು ಏನು ಮಾಡುತ್ತದೆ |
| --- | --- | --- | --- |
| ಗೇಟ್‌ವೇ | `gateway.py` | `src/gateway.ts` | ಪರಿಶೀಲಿಸುತ್ತದೆ, ದೃಢೀಕರಿಸುತ್ತದೆ, ಅನುಮತಿಸುತ್ತದೆ, ಸ್ಪ್ಯಾನ್ ದಾಖಲಿಸುತ್ತದೆ ಮತ್ತು ಪರಿಶೀಲಿಸಿದ ನಿಖರ ಬೈಟ್‌ಗಳನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುತ್ತದೆ. |
| MCP ಸರ್ವರ್ | `server.py` | `src/server.ts` | ಒದಗಿಸುತ್ತದೆ `get_forecast(region)` ಮತ್ತು `book_slot(operation_key, region, slot)`, ಸ್ಕೋಪ್‌ಗಳನ್ನು ಮರುಪರಿಶೀಲಿಸುತ್ತದೆ ಮತ್ತು ಪ್ರೊವೈಡರ್‌ಗೆ ಕರೆ ಮಾಡುತ್ತದೆ. |
| ಹೋಸ್ಟ್ ಕ್ಲೈಂಟ್ | `client.py` | `src/client.ts` | ಹೆಡರ್‌ಗಳನ್ನು ಹೊಂದಿಸುತ್ತದೆ, ಸ್ಕೋಪ್‌ಗಳನ್ನು ಹಂತ ಹಂತವಾಗಿ ಹೆಚ್ಚಿಸುತ್ತದೆ, ಟ್ರೇಸ್ ಸಂದರ್ಭವನ್ನು ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುತ್ತದೆ ಮತ್ತು ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ. |
| ಲ್ಯಾಬ್ ಇಷ್ಯೂರ್ | `tokens.py` | `src/tokens.ts` | HS256 ಟೋಕನ್‌ಗಳನ್ನು ತಯಾರಿಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ, ಹಾಗೆಯೇ ನಕಲಿ ಒಪ್ಪಿಗೆ ಮತ್ತು ಕೋಡ್ ವಿನಿಮಯವನ್ನು ನಡೆಸುತ್ತದೆ. |

## ಲ್ಯಾಬ್ ನಡೆಸಿ

ಇಂದ [`solution/python`](solution/python/README.md), ನಿಗದಿಪಡಿಸಿದ SDK ಅನ್ನು ಸ್ಥಾಪಿಸಿ ಮತ್ತು
ಹೋಸ್ಟ್ ಕ್ಲೈಂಟ್ ಅನ್ನು ಚಾಲನೆ ಮಾಡಿ. ಅದು ಪ್ರೊವೈಡರ್, MCP ಸರ್ವರ್ ಮತ್ತು ಗೇಟ್‌ವೇಯನ್ನು
ಉಚಿತ ಲೂಪ್‌ಬ್ಯಾಕ್ ಪೋರ್ಟ್‌ಗಳಲ್ಲಿ ಪ್ರಾರಂಭಿಸುತ್ತದೆ.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| ಔಟ್‌ಪುಟ್ | ಅದು ಏನನ್ನು ತೋರಿಸುತ್ತದೆ |
| --- | --- |
| `tools/list` | ಯಾವ ಟೂಲ್ ಕೂಡ ಹೊರಗಿಡಲ್ಪಟ್ಟಿಲ್ಲ, ಆದ್ದರಿಂದ ಎರಡೂ `x-mcp-header` ಟಿಪ್ಪಣಿಗಳು ಮಾನ್ಯವಾಗಿವೆ. |
| `same_trace` | ಸರ್ವರ್‌ನ ಸ್ಪ್ಯಾನ್ ಹೋಸ್ಟ್‌ನ ಟ್ರೇಸ್ IDಯನ್ನೇ ಹಂಚಿಕೊಳ್ಳುತ್ತದೆ. |
| `provider hop` | ಹೋಸ್ಟ್ ಕಳುಹಿಸಿದ್ದು `tenant=contoso,user.email=alice@example.com`. ಅನುಮತಿಸಲಾದ `tenant` ಸದಸ್ಯ ಮಾತ್ರ ಪ್ರೊವೈಡರ್ ತಲುಪಿತು. |
| `step-up consent` | ಟೋಕನ್‌ನಲ್ಲಿ `forecast:read`ಇತ್ತು. ಆ `book_slot` ಚಾಲೆಂಜ್ ಕೇಳಿದ್ದು `slots:book`, ಮತ್ತು ಕ್ಲೈಂಟ್ ಎರಡರ ಒಕ್ಕೂಟವನ್ನೂ ಕೋರಿತು. |
| `book_slot` | ಬುಕಿಂಗ್ ದೃಢಪಟ್ಟ ನಂತರ ಗೇಟ್‌ವೇ ಮೊದಲ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಕೈಬಿಟ್ಟಿತು. ಮರುಪ್ರಯತ್ನವು ಹೊಸ ವಿನಂತಿ ID ಮತ್ತು ಅದೇ ಕಾರ್ಯಾಚರಣೆ ಕೀಲಿಯನ್ನು ಬಳಸಿತು; ಆದ್ದರಿಂದ ಸ್ಟೋರ್ ಎರಡನೇ ಬುಕಿಂಗ್ ಮಾಡುವ ಬದಲು ಹಿಂದಿನ ಬುಕಿಂಗ್ ಅನ್ನು ಮರುಪ್ಲೇ ಮಾಡಿತು. |

TypeScript ಪರಿಹಾರದಲ್ಲಿ ಪರೀಕ್ಷೆಗಳು ಮಾತ್ರ ಇವೆ. ಇಲ್ಲಿಂದ
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## ರೂಟಿಂಗ್ ಹೆಡರ್‌ಗಳನ್ನು ಬಾಡಿಯೊಂದಿಗೆ ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸಿ

Streamable HTTP ಕ್ಲೈಂಟ್ ಪ್ರತಿ POST ವಿನಂತಿಯಲ್ಲೂ ಈ ಹೆಡರ್‌ಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ. ಗೇಟ್‌ವೇ
JSON ಪಾರ್ಸ್ ಮಾಡದೆಯೇ ಅವುಗಳನ್ನು ಓದಬಹುದು; ಆದ್ದರಿಂದ ಅವು ನಿಜವೆಂದು ಮೊದಲು ಸಾಬೀತುಪಡಿಸಬೇಕು.

| ಹೆಡರ್ | ಬಾಡಿಯ ಮೂಲ | ಇದಕ್ಕೆ ಅಗತ್ಯ |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | ಪ್ರತಿ ವಿನಂತಿ |
| `Mcp-Method` | `method` | ಪ್ರತಿ ವಿನಂತಿ |
| `Mcp-Name` | `params.name` | `tools/call` ಮತ್ತು `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

ಯಾವುದನ್ನೂ ಹೆಸರಿಸದ ವಿಧಾನ, ಉದಾಹರಣೆಗೆ `tools/list` ಅಥವಾ `server/discover`, ಇದರಲ್ಲಿ
`Mcp-Name`ಇರುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಗೇಟ್‌ವೇ ಅದನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

ಮಾನ್ಯ ವಿನಂತಿಯಿಂದ ಪ್ರಾರಂಭಿಸಿ, ಒಂದೇ ವಿಷಯವನ್ನು ಬದಲಾಯಿಸಿ; ಆಗ ಗೇಟ್‌ವೇ ಅದನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ
ಯಾವುದನ್ನೂ ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು. ಇವು ಅದೇ ನಕಾರಾತ್ಮಕ ಸಂದರ್ಭಗಳಾಗಿವೆ, ಅವುಗಳನ್ನು
[2.x ಭದ್ರತಾ ಮಾದರಿ](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
ತನ್ನ ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ:

| ಮಾನ್ಯ ವಿನಂತಿಗೆ ಮಾಡಿದ ಬದಲಾವಣೆ | ಫಲಿತಾಂಶ | Python ಪರೀಕ್ಷೆ |
| --- | --- | --- |
| ತೆಗೆದುಹಾಕಿ `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| ಕಳುಹಿಸಿ `Mcp-Method: tools/list` ಒಂದು `tools/call` ಬಾಡಿಯೊಂದಿಗೆ | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| ಕಳುಹಿಸಿ `tools/call` ಇಲ್ಲದೆ `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| ಕಳುಹಿಸಿ `resources/read` ಇದರೊಂದಿಗೆ `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| ತೆಗೆದುಹಾಕಿ `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| ಕಳುಹಿಸಿ `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` ಇದರೊಂದಿಗೆ `data.supported` | `test_older_protocol_version_rejected_400_32022` |

ಮೇಲಿನ ಮಾನ್ಯ `tools/list` ವಿನಂತಿ, ಯಾವುದೇ `Mcp-Name`ಇಲ್ಲದೆ, ಹೀಗಿದೆ
`test_tools_list_without_mcp_name_passes`.

ಇದಕ್ಕಾಗಿ `resources/read`, `Mcp-Name` URI ಅನ್ನು ಒಯ್ಯುತ್ತದೆ; ಉದಾಹರಣೆಗೆ
`Mcp-Name: forecast://regions`. ಸರಳ ASCII ಆಗಿ ಸಾಗಿಸಲಾಗದ ಮೌಲ್ಯವು
ಈ `=?base64?...?=` ಸೆಂಟಿನಲ್ ಅನ್ನು ಬಳಸುತ್ತದೆ; ಹೋಲಿಸುವ ಮೊದಲು ಗೇಟ್‌ವೇ ಅದನ್ನು ಡಿಕೋಡ್ ಮಾಡುತ್ತದೆ.

ಗೇಟ್‌ವೇ ತನ್ನ ಪರಿಶೀಲನೆಗಳನ್ನು ನಿಗದಿತ ಕ್ರಮದಲ್ಲಿ ನಡೆಸುತ್ತದೆ; ಪ್ರತಿ ವೈಫಲ್ಯವೂ
ಯಾವುದನ್ನೂ ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ವಿನಂತಿಯನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ:

1. ಬ್ರೌಸರ್ `Origin` (403)ವಿನಂತಿ, JSON ಅಲ್ಲದ ಬಾಡಿ (415)ಅಥವಾ ಇದಕ್ಕಿಂತ ದೊಡ್ಡ ಬಾಡಿಯನ್ನು ತಿರಸ್ಕರಿಸಿ:
   64 KB (413).
2. ಬೇರರ್ ಟೋಕನ್ ಅನ್ನು ದೃಢೀಕರಿಸಿ (401).
3. ಒಂದು JSON-RPC ವಿನಂತಿಯನ್ನು ಪಾರ್ಸ್ ಮಾಡಿ (`-32700` ಅಥವಾ `-32600`).
4. ಪುನರಾವರ್ತಿತ ರೂಟಿಂಗ್ ಹೆಡರ್, ಇಲ್ಲದಿರುವ `MCP-Protocol-Version`
   (`-32020`)ಅಥವಾ ಗೇಟ್‌ವೇ ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿಯನ್ನು ತಿರಸ್ಕರಿಸಿ (`-32022`).
5. ಪರಿಶೀಲಿಸಿ `Mcp-Method` ಮತ್ತು `Mcp-Name` ಬಾಡಿಯೊಂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆಯೇ ಎಂದು (`-32020`).
6. ಗೇಟ್‌ವೇ ನೀತಿಯಲ್ಲಿ ಟೂಲ್ ಅಥವಾ ವಿಧಾನವನ್ನು ಹುಡುಕಿ. ಪಟ್ಟಿಯಲ್ಲಿ ಇಲ್ಲದ ಯಾವುದನ್ನೂ
   403 `access_denied`.
7. ಪ್ರತಿ `Mcp-Param-*` ಹೆಡರ್ ಅನ್ನು ಟೂಲ್ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸಿ (`-32020`).
8. ಸ್ಕೋಪ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ (403 `insufficient_scope`).
9. ಗೇಟ್‌ವೇ ಸ್ಪ್ಯಾನ್ ದಾಖಲಿಸಿ, ಪರಿಶೀಲಿಸಿದ ಬೈಟ್‌ಗಳನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡಿ.

ಬಾಡಿಗೆ ಹೊಂದಿಕೆಯಾಗದ ಹೆಡರ್ ಇದ್ದರೆ HTTP 400 ಮತ್ತು JSON-RPC ದೋಷ ದೊರೆಯುತ್ತದೆ;
ಉದಾಹರಣೆಗೆ:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## ರಹಸ್ಯವಲ್ಲದ ಆರ್ಗ್ಯುಮೆಂಟ್ ಅನ್ನು ಇದರೊಂದಿಗೆ ಹೊಂದಿಸಿ `Mcp-Param-Region`

ಒಂದು ಸರ್ವರ್, ಟೂಲ್ ಆರ್ಗ್ಯುಮೆಂಟ್ ಅನ್ನು `Mcp-Param-{Name}`
ಹೆಡರ್‌ಗೆ ನಕಲಿಸುವಂತೆ ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಕೇಳಬಹುದು. ಹವಾಮಾನ ಮುನ್ಸೂಚನೆಯ ಪ್ರದೇಶ ರಹಸ್ಯವಲ್ಲ, ಆದ್ದರಿಂದ Python ಸರ್ವರ್ ಇದಕ್ಕೆ ಟಿಪ್ಪಣಿ ಸೇರಿಸುತ್ತದೆ:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` ನಂತರ ಈ ಪ್ರಾಪರ್ಟಿ ಸ್ಕೀಮಾವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಕ್ಲೈಂಟ್
`Mcp-Param-Region: north` ಅನ್ನು ಪ್ರತಿ ಕರೆಯೊಂದಿಗೂ ಕಳುಹಿಸುತ್ತದೆ:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

ಮೌಲ್ಯ ಖಾಲಿಯಾಗಿದ್ದರೆ, RFC 9110 ಟೋಕನ್ ಆಗಿರದಿದ್ದರೆ ಅಥವಾ ಕೇಸ್ ವ್ಯತ್ಯಾಸವಿಲ್ಲದೆ ಬೇರೆ ಟಿಪ್ಪಣಿಯನ್ನು ಪುನರಾವರ್ತಿಸಿದರೆ, ಸ್ಪೆಸಿಫಿಕೇಶನ್ ಆ ಟಿಪ್ಪಣಿಯನ್ನು ಅಮಾನ್ಯವೆಂದು ಪರಿಗಣಿಸುತ್ತದೆ. ಇದು
ಅಮಾನ್ಯವೂ ಆಗಿರುತ್ತದೆ. ಇದೂ ಕೂಡ ಅಮಾನ್ಯ:
ಒಂದು `number`, `object`ಅಥವಾ `array` ಪ್ಯಾರಾಮೀಟರ್‌ನಲ್ಲಿ, ಅಥವಾ ಪ್ರಾಪರ್ಟಿಯೊಂದರ ಮೇಲೆ
ಇದರ ಮೂಲಕ ತಲುಪಿದ `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
ಅಥವಾ `$ref`. ಕ್ಲೈಂಟ್‌ಗಳು ಅಮಾನ್ಯ ಟಿಪ್ಪಣಿಯಿರುವ ಟೂಲ್ ಅನ್ನು ತಮ್ಮ
ಟೂಲ್ ಪಟ್ಟಿಯಿಂದ ತೆಗೆದುಹಾಕಬೇಕು. Python SDK ಇನ್ನೂ ಮುಂದೆ ಹೋಗಿ ಆ ಟೂಲ್ ಅನ್ನು ನೋಂದಾಯಿಸಲು ನಿರಾಕರಿಸುತ್ತದೆ.

> [!IMPORTANT]
> ಪ್ರಾಕ್ಸಿಗಳು, ಲೋಡ್ ಬ್ಯಾಲೆನ್ಸರ್‌ಗಳು ಮತ್ತು ಲಾಗ್‌ಗಳು ಹೆಡರ್ ಮೌಲ್ಯಗಳನ್ನು ನೋಡಬಹುದು. ಎಂದಿಗೂ
> ಪಾಸ್‌ವರ್ಡ್, API ಕೀ, ಟೋಕನ್ ಅಥವಾ ವೈಯಕ್ತಿಕ ಮಾಹಿತಿಗೆ ಟಿಪ್ಪಣಿ ಸೇರಿಸಬೇಡಿ. ಸ್ಪೆಸಿಫಿಕೇಶನ್ ಪ್ರಕಾರ ಸರ್ವರ್‌ಗಳು
> **ಮಾಡಬಾರದು** ಎಂದು ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ.

ಗೇಟ್‌ವೇ ಗುರುತಿಸದ `Mcp-Param-*` ಹೆಡರ್ ಅನ್ನೂ ಫಾರ್ವರ್ಡ್ ಮಾಡುತ್ತದೆ;
ಸ್ಪೆಸಿಫಿಕೇಶನ್ ಇದನ್ನೇ ಅಗತ್ಯಪಡಿಸುತ್ತದೆ. ಆದರೆ ಆ ಹೆಡರ್ ನೀತಿ ನಿರ್ಧಾರವನ್ನು ಎಂದಿಗೂ ಬದಲಾಯಿಸುವುದಿಲ್ಲ.

## ಮೊದಲು ದೃಢೀಕರಿಸಿ, ನಂತರ ಬಾಡಿಯ ಆಧಾರದ ಮೇಲೆ ಅನುಮತಿಸಿ

ಗೇಟ್‌ವೇ ಎರಡು ಪ್ರತ್ಯೇಕ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸುತ್ತದೆ; ಪ್ರತಿಯೊಂದು ವೈಫಲ್ಯಕ್ಕೂ ಪ್ರತ್ಯೇಕ
ಪರೀಕ್ಷೆಯಿದೆ.

**ದೃಢೀಕರಣ** "ಯಾರು ಕರೆ ಮಾಡುತ್ತಿದ್ದಾರೆ?" ಎಂಬ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸುತ್ತದೆ. ಗೇಟ್‌ವೇ ಪರಿಶೀಲಿಸುವುದು
ಸಹಿ, `iss`, `aud`, ಮತ್ತು `exp`. ಬೇರೆ issuer‌ನ ಟೋಕನ್‌ನಲ್ಲಿ ಎಲ್ಲ ಸ್ಕೋಪ್‌ಗಳಿದ್ದರೂ ಅದು ವಿಫಲವಾಗುತ್ತದೆ;
ಹಾಗೆಯೇ ಬೇರೆ ರಿಸೋರ್ಸ್‌ಗಾಗಿ ಸೃಷ್ಟಿಸಿದ ಟೋಕನ್ ಕೂಡ ವಿಫಲವಾಗುತ್ತದೆ, ಏಕೆಂದರೆ audience ಈ ಗೇಟ್‌ವೇಯ URL ಆಗಿರಬೇಕು.
ಎರಡಕ್ಕೂ 401 ದೊರೆಯುತ್ತದೆ `invalid_token`.
ಟೋಕನ್ ಇಲ್ಲದ ವಿನಂತಿಗೆ ದೋಷ ಕೋಡ್ ಇಲ್ಲದ 401 ಸಿಗುತ್ತದೆ; ಜೊತೆಗೆ `scope` ಮತ್ತು
`resource_metadata` ಇರುತ್ತವೆ, ಇದರಿಂದ ಕ್ಲೈಂಟ್ ಎಲ್ಲಿಂದ ಪ್ರಾರಂಭಿಸಬೇಕು ಎಂದು ತಿಳಿಯುತ್ತದೆ:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**ಅನುಮತೀಕರಣ** "ಈ ಕರೆ ಮಾಡುವವರು ಬಾಡಿ ಕೇಳಿದ ಕಾರ್ಯವನ್ನು ಮಾಡಬಹುದೇ?" ಎಂಬ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸುತ್ತದೆ. ಗೇಟ್‌ವೇ
ಟೂಲ್ ಹೆಸರನ್ನು ಬಾಡಿಯಿಂದ ಓದುತ್ತದೆ (ಹೆಡರ್‌ಗಳು ಅದಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ ಎಂದು ದೃಢಪಡಿಸಿದ ನಂತರ) ಮತ್ತು
ಅಗತ್ಯವಿರುವ ಸ್ಕೋಪ್ ಅನ್ನು ಹುಡುಕುತ್ತದೆ. `slots:admin` ಇದನ್ನು ಸೂಚಿಸುತ್ತದೆ `slots:book`, ಏಕೆಂದರೆ
ಸರ್ವರ್‌ಗಳು ಸ್ಕೋಪ್ ಶ್ರೇಣಿಗಳನ್ನು ಪರಿಗಣಿಸಬೇಕು. ಅಗತ್ಯ ಸ್ಕೋಪ್ ಇಲ್ಲದಿದ್ದರೆ, ಅಗತ್ಯವಿರುವ ಎಲ್ಲ
ಸ್ಕೋಪ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವ ಒಂದೇ ಚಾಲೆಂಜ್ ದೊರೆಯುತ್ತದೆ:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

ಪ್ರೊಜೆಕ್ಟ್ ಮಾಡಿದ ಹೆಡರ್‌ಗಳು ಎಂದಿಗೂ ಅನುಮತಿಸುವುದಿಲ್ಲ. ಹೆಡರ್‌ಗಳಲ್ಲಿ
`get_forecast` ಎಂದು ಇದ್ದರೂ, ಬಾಡಿ ಕರೆ ಮಾಡುವುದು `book_slot` ಎಂದಾದರೆ, ಸ್ಕೋಪ್
ಯಾವುದೇ ತರ್ಕ ನಡೆಯುವ ಮೊದಲೇ ಹೆಡರ್ ಪರಿಶೀಲನೆ ವಿಫಲವಾಗುತ್ತದೆ. ಕರೆ ಮಾಡುವವರ ಗುರುತು ಟೋಕನ್‌ನ `sub`
ಕ್ಲೇಮ್‌ನಿಂದ ಮಾತ್ರ ಬರುತ್ತದೆ. ಗೇಟ್‌ವೇ `clientInfo` ಅನ್ನು ನಿರ್ಲಕ್ಷಿಸಿ, ಅನುಮತಿಸಲಾದ
ಹೆಡರ್‌ಗಳನ್ನು ಮಾತ್ರ ಫಾರ್ವರ್ಡ್ ಮಾಡುತ್ತದೆ; ಆದ್ದರಿಂದ `X-User: admin` ಹಾಗಿನ ಹೆಡರ್ ಸರ್ವರ್‌ಗೆ ಎಂದಿಗೂ ತಲುಪುವುದಿಲ್ಲ.

MCP ಸರ್ವರ್ ಅದೇ ಟೋಕನ್ ಅನ್ನು ಮರುಪರಿಶೀಲಿಸಿ ಸ್ಕೋಪ್‌ಗಳನ್ನು ಮತ್ತೆ ಪರಿಶೀಲಿಸುತ್ತದೆ; ಹೀಗಾಗಿ ಗೇಟ್‌ವೇಯನ್ನು ತಪ್ಪಿಸಿ ಬಂದ ವಿನಂತಿಯೂ
ತನ್ನ ಟೋಕನ್ ಅನುಮತಿಸುವುದಕ್ಕಿಂತ ಹೆಚ್ಚಿನದನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ. ಸರ್ವರ್ ಪ್ರೊವೈಡರ್‌ಗೆ ಕರೆ ಮಾಡಿದಾಗ, ಅದು
ಬಳಕೆದಾರರ ಟೋಕನ್ ಅನ್ನು ಎಂದಿಗೂ ಬಳಸದೆ, ತನ್ನದೇ ಪ್ರಮಾಣಪತ್ರವನ್ನು ಬಳಸುತ್ತದೆ.

## ಸ್ಕೋಪ್ ಇಲ್ಲದಿದ್ದಾಗ ಅನುಮತಿ ವ್ಯಾಪ್ತಿಯನ್ನು ಹೆಚ್ಚಿಸಿ

ಹೋಸ್ಟ್‌ಗೆ `403 insufficient_scope`ಸಿಕ್ಕಾಗ, ಅದು:

1. ಚಾಲೆಂಜ್‌ನಿಂದ `scope` ಅನ್ನು ಓದುತ್ತದೆ.
2. ಮೊದಲು ಕೇಳಿದ್ದ ಸ್ಕೋಪ್‌ಗಳು ಮತ್ತು ಚಾಲೆಂಜ್‌ನಲ್ಲಿ ಕೇಳಲಾದ
   ಸ್ಕೋಪ್‌ಗಳ ಒಕ್ಕೂಟವನ್ನು ಕೋರುತ್ತದೆ. Python‌ನಲ್ಲಿ, `union_scopes()` ಇಂದಿನ `mcp.client.auth.utils` ಇದನ್ನು ಮಾಡುತ್ತದೆ.
3. ಒಪ್ಪಿಗೆ ಪ್ರಕ್ರಿಯೆ ನಡೆಸುತ್ತದೆ. ಲ್ಯಾಬ್ ಇಷ್ಯೂರ್, ಪರೀಕ್ಷೆಯು ಅನುಮೋದಿಸಲು, ನಿರಾಕರಿಸಲು ಅಥವಾ ಕೆಲವು ಸ್ಕೋಪ್‌ಗಳನ್ನು ಮಾತ್ರ ನೀಡಲು ಹೊಂದಿಸಬಹುದಾದ ಒಪ್ಪಿಗೆ ಕಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ.
   ಮತ್ತು ಕೆಲವು ಸ್ಕೋಪ್‌ಗಳನ್ನು ಮಾತ್ರ ನೀಡಲು ಅನುಮತಿಸುತ್ತದೆ.
4. ಪರಿಶೀಲಿಸುತ್ತದೆ `iss` ಅಧಿಕಾರೀಕರಣ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿರುವುದನ್ನು ದಾಖಲಾದ issuer‌ಗೆ ಹೋಲಿಸಿ
   ಕೋಡ್ ಅನ್ನು ವಿನಿಮಯ ಮಾಡುವ ಮೊದಲು (RFC 9207).
5. ಹೊಸ ಟೋಕನ್ ಮತ್ತು ಹೊಸ ವಿನಂತಿ ID ಬಳಸಿ ಮೂಲ ವಿನಂತಿಯನ್ನು ಒಮ್ಮೆ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ.

ಕ್ಲೈಂಟ್ ಪ್ರತಿ ಸರ್ವರ್ ಮತ್ತು ಕಾರ್ಯಾಚರಣೆಗೆ ಒಂದು ಹಂತ-ಏರಿಕೆಗೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ. ಬಳಕೆದಾರರು
ನಿರಾಕರಿಸಿದರೆ, ಕ್ಲೈಂಟ್ `StepUpDeclined`ಎಂಬ ದೋಷವನ್ನು ಎತ್ತುತ್ತದೆ, ತನ್ನ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಟೋಕನ್ ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ ಮತ್ತು
ಆ ಕಾರ್ಯಾಚರಣೆಗೆ ಮತ್ತೆ ಕೇಳುವುದಿಲ್ಲ. ಹಳೆಯ ಟೋಕನ್ ಈಗಾಗಲೇ ಅನುಮತಿಸಿದ ಕರೆಗಳು
ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಲೇ ಇರುತ್ತವೆ. issuer ಕೆಲವು scope‌ಗಳಿಗೆ ಮಾತ್ರ ಅನುಮತಿ ನೀಡಿದರೆ, ಮರುಪ್ರಯತ್ನ
ಮತ್ತೆ ವಿಫಲವಾಗುತ್ತದೆ ಮತ್ತು ಲೂಪ್‌ಗೆ ಹೋಗದೆ ಕ್ಲೈಂಟ್ ನಿಲ್ಲುತ್ತದೆ.

> [!NOTE]
> ಲ್ಯಾಬ್ issuer‌ನಲ್ಲಿ ಬ್ರೌಸರ್ redirect, PKCE, discovery ಅಥವಾ ಕ್ಲೈಂಟ್
> ನೋಂದಣಿ ಇಲ್ಲ. ಇದು consent, union, `iss`ಮತ್ತು ಮರುಪ್ರಯತ್ನದ ತರ್ಕವನ್ನು ಮಾತ್ರ ತೋರಿಸುತ್ತದೆ. ಸಂಪೂರ್ಣ authorization code flow‌ಗಾಗಿ
> ಅಥವಾ [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> ಅಥವಾ ನಿಜವಾದ ಗುರುತು ಪೂರೈಕೆದಾರವನ್ನು ಬಳಸಿ.

## MCP ಹಾಪ್‌ನಾದ್ಯಂತ trace ಅನ್ನು ಸಾಗಿಸಿ

ಹೋಸ್ಟ್ ವಿನಂತಿಯ `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

ನಲ್ಲಿ W3C trace context ಅನ್ನು ಇಡುತ್ತದೆ. ಪ್ರತಿ ಹಾಪ್ ಅದೇ trace ID ಮತ್ತು ಹೊಸ span ID ಹೊಂದಿರುವ child span ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

ಗೇಟ್‌ವೇ ಮತ್ತು ಸರ್ವರ್ span‌ಗಳು ಸಹೋದರ span‌ಗಳಾಗಿವೆ; ಏಕೆಂದರೆ ಗೇಟ್‌ವೇ
body ಅನ್ನು ಬದಲಾಯಿಸದೆ ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುತ್ತದೆ. ಆದ್ದರಿಂದ `_meta.traceparent` ಇನ್ನೂ ಹೋಸ್ಟ್ span ಅನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಗೇಟ್‌ವೇ ಸರ್ವರ್‌ನ parent ಆಗಬೇಕಾದರೆ, ಅದು ತಾನೇ
ಪರಿಶೀಲಿಸಿದ body ಅನ್ನು ಮರುಬರೆಯಬೇಕಾಗುತ್ತದೆ.
ಇದಕ್ಕೆ

provider ಹಾಪ್‌ನಲ್ಲಿ, ಸರ್ವರ್ trace ಅನ್ನು ಪ್ರಮಾಣಿತ HTTP header‌ಗಳಲ್ಲಿ ಕಳುಹಿಸುತ್ತದೆ. ಅದು
ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುವುದು `tracestate` ಇವುಗಳನ್ನು ಮಾತ್ರ `traceparent` parse ಮಾಡಿದಾಗ; ಹಾಗೆಯೇ ಇದು
ಅನುಮತಿಸಲಾದ baggage ಕೀಗಳನ್ನು ಮಾತ್ರ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ. ಸೆಮಿಕೋಲನ್‌ನಿಂದ ಬೇರ್ಪಡಿಸಲಾದ member ಗುಣಲಕ್ಷಣಗಳನ್ನು
ತೆಗೆದುಹಾಕುತ್ತದೆ; ಏಕೆಂದರೆ ಕೀಗಳ allowlist ಆ ಗುಣಲಕ್ಷಣಗಳಿಗೆ ಅನುಮತಿ ನೀಡುವುದಿಲ್ಲ. ಇದರಿಂದ
`user.email` ಪ್ರತ್ಯೇಕ member ಆಗಿಯೂ ಮತ್ತು `tenant`ನಲ್ಲಿನ ಗುಣಲಕ್ಷಣವಾಗಿಯೂ ಇರುವ ಎರಡೂ ತೆಗೆದುಹಾಕಲ್ಪಡುತ್ತವೆ. ತಪ್ಪಾಗಿ ರೂಪುಗೊಂಡ
`traceparent` ಕರೆ ವಿಫಲವಾಗುವುದಿಲ್ಲ. ಸರ್ವರ್ ಹೊಸ trace ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ
`tracestate`ಅನ್ನು ಕೈಬಿಡುತ್ತದೆ; W3C Trace Context ಇದನ್ನೇ ಅಗತ್ಯಪಡಿಸುತ್ತದೆ.

## ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಎರಡನೇ side effect ಇಲ್ಲದೆ ಮರುಪ್ರಯತ್ನಿಸಿ

2026-07-28ರಂದು, ದೋಷಪೂರಿತ ಪ್ರತಿಕ್ರಿಯೆ stream‌ನಿಂದ ಪ್ರಗತಿಯಲ್ಲಿದ್ದ ವಿನಂತಿ ಕಳೆದುಹೋಗುತ್ತದೆ. ಇಲ್ಲಿ
ಯಾವುದೇ `Last-Event-ID` ಮರುಪ್ಲೇ ಇಲ್ಲ. ಕ್ಲೈಂಟ್ ಹೊಸ
ವಿನಂತಿ ID ಬಳಸಿ ವಿನಂತಿಯನ್ನು ಮತ್ತೆ ಕಳುಹಿಸಬೇಕು; ಆದ್ದರಿಂದ ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಮರುಪ್ರಯತ್ನವನ್ನು ಸುರಕ್ಷಿತಗೊಳಿಸಬೇಕು.

ಪರೀಕ್ಷಾ ಗೇಟ್‌ವೇ ಒಂದು `book_slot` ಕರೆಗೆ ಫಾರ್ವರ್ಡ್ ಮಾಡುತ್ತದೆ, booking ಪೂರ್ಣಗೊಳ್ಳಲು ಬಿಡುತ್ತದೆ,
ನಂತರ ಖಾಲಿ event stream ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್‌ಗೆ ಯಾವುದೇ ಪ್ರತಿಕ್ರಿಯೆ ಕಾಣಿಸದ ಕಾರಣ ಅದು
`ResponseLost`ಎಂಬ ದೋಷವನ್ನು ಎತ್ತುತ್ತದೆ. ನಂತರ ಅದೇ argument‌ಗಳನ್ನು, ಅದೇ
`operation_key`ಸೇರಿದಂತೆ, ಹೊಸ JSON-RPC ID ಅಡಿಯಲ್ಲಿ ಕಳುಹಿಸುತ್ತದೆ. booking store ಅನ್ನು ಕರೆ ಮಾಡುವವರು
ಮತ್ತು ಕಾರ್ಯಾಚರಣೆಯ ಕೀ ಆಧರಿಸಿ ಗುರುತಿಸಲಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಮತ್ತೆ booking ಮಾಡುವ ಬದಲು ಅದು ಮೊದಲ booking ಅನ್ನು `replayed: true`
ಜೊತೆಗೆ ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಹೊಸ ಕೀ ಬಳಿಸಿದರೆ ಎರಡು booking‌ಗಳು ಆಗುತ್ತವೆ ಎಂದು ಹೊಂದಾಣಿಕೆಯ ಪರೀಕ್ಷೆಯೊಂದು ತೋರಿಸುತ್ತದೆ, ಹಾಗೆಯೇ ಬೇರೆ argument‌ಗಳೊಂದಿಗೆ ಕೀ ಮರುಬಳಕೆ ಮಾಡಿದರೆ ವಿಫಲವಾಗುತ್ತದೆ ಎಂದು ಮತ್ತೊಂದು ತೋರಿಸುತ್ತದೆ.
ಪ್ರತಿ ಬಳಕೆದಾರರ ಉದ್ದೇಶಕ್ಕಾಗಿ, ಮೊದಲ

> [!TIP]
> ಪ್ರಯತ್ನಕ್ಕೂ ಮೊದಲು ಕಾರ್ಯಾಚರಣೆಯ ಕೀಲಿಯನ್ನು ಒಮ್ಮೆ ಸೃಷ್ಟಿಸಿ; ಆ ಉದ್ದೇಶದ ಪ್ರತಿ ಮರುಪ್ರಯತ್ನದಲ್ಲೂ ಅದನ್ನೇ ಮರುಬಳಸಿ.
> ಮತ್ತು

## ನಿಯಮಾನುಸಾರ ಅಗತ್ಯಗಳು ಮತ್ತು ಲ್ಯಾಬ್ ಅಭ್ಯಾಸ

| ನಿಯಮ | ಮಟ್ಟ | ಮೂಲ | ಲ್ಯಾಬ್‌ನ ಸಾಕ್ಷ್ಯ |
| --- | --- | --- | --- |
| ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ `Mcp-Method` ಕಳುಹಿಸಿ ಮತ್ತು `Mcp-Name` ನಲ್ಲಿ `tools/call`, `resources/read`ಕಳುಹಿಸಿ, ಹಾಗೆಯೇ `prompts/get` | ಕಡ್ಡಾಯ | [ಪ್ರಮಾಣಿತ ವಿನಂತಿ header‌ಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | routing ಪರೀಕ್ಷೆಗಳು |
| routing header ಇಲ್ಲದಿದ್ದರೆ ಅಥವಾ ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ 400 ಮತ್ತು `-32020` | ಕಡ್ಡಾಯ | [ಸರ್ವರ್ ಪರಿಶೀಲನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | routing ಪರೀಕ್ಷೆಗಳು |
| ಪ್ರತಿಬಿಂಬಿತ header‌ಗಳನ್ನು ಅವಲಂಬಿಸುವ ಮಧ್ಯವರ್ತಿಯು ಇಲ್ಲದ ಅಥವಾ ಹಳೆಯ ಆವೃತ್ತಿಯನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ | ಮಾಡಬೇಕು | [ಸರ್ವರ್ ಪರಿಶೀಲನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | ಆವೃತ್ತಿ ಪರೀಕ್ಷೆಗಳು |
| ಸರ್ವರ್‌ಗಳು parameter‌ಗಳಿಗೆ annotation ನೀಡಬಹುದು; ಕ್ಲೈಂಟ್‌ಗಳು ಅವನ್ನು ಪ್ರತಿಬಿಂಬಿಸಿ, ಅಮಾನ್ಯ annotation ಇರುವ tool‌ಗಳನ್ನು ಕೈಬಿಡುತ್ತವೆ | ಮಾಡಬಹುದು / ಕಡ್ಡಾಯ | [tool parameter‌ಗಳಿಂದ ಬಂದ custom header‌ಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` ಪರೀಕ್ಷೆಗಳು |
| ಸೂಕ್ಷ್ಮ parameter‌ಗಳಿಗೆ annotation ನೀಡಬೇಡಿ | ಮಾಡಬಾರದು | [Tool‌ಗಳು: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` annotation ಹೊಂದಿರುವ ಏಕೈಕ ಮೌಲ್ಯ |
| header ಮೌಲ್ಯಗಳನ್ನು body ಜೊತೆ ಪರಿಶೀಲಿಸಿ; ಗುರುತಿಸದ `Mcp-Param-*` header‌ಗಳನ್ನು | ಕಡ್ಡಾಯ | [custom header‌ಗಳಿಗಾಗಿ ಸರ್ವರ್‌ನ ವರ್ತನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` ಪರೀಕ್ಷೆಗಳು |
| header ಅನ್ನು ಪರಿಶೀಲಿಸಿ, ಅಮಾನ್ಯವಾಗಿದ್ದರೆ 403 ಮೂಲಕ ತಿರಸ್ಕರಿಸಿ `Origin` ಅನ್ನು | ಕಡ್ಡಾಯ | [ಭದ್ರತೆ ಮತ್ತು endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin ಪರೀಕ್ಷೆ |
| ಟೋಕನ್‌ನ audience ಅನ್ನು ಪರಿಶೀಲಿಸಿ; ಅಮಾನ್ಯ ಅಥವಾ ಅವಧಿ ಮೀರಿದ ಟೋಕನ್‌ಗೆ 401 ಹಿಂತಿರುಗಿಸಿ | ಕಡ್ಡಾಯ | [ಟೋಕನ್ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | ದೃಢೀಕರಣ ಪರೀಕ್ಷೆಗಳು |
| ಕ್ಲೈಂಟ್‌ನ ಟೋಕನ್ ಅನ್ನು upstream API‌ಗೆ ಕಳುಹಿಸಬೇಡಿ | ಮಾಡಬಾರದು | [ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | provider credential ಪರೀಕ್ಷೆ |
| 403 ಜೊತೆಗೆ `insufficient_scope`, `scope`ಮತ್ತು `resource_metadata`ಅಗತ್ಯವಿರುವ ಎಲ್ಲ scope‌ಗಳನ್ನು ಒಂದೇ challenge‌ನಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಿ ಹಿಂತಿರುಗಿಸಿ | ಮಾಡಬೇಕು | [ಚಾಲನೆಯಲ್ಲಿನ insufficient scope ದೋಷಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | scope ಪರೀಕ್ಷೆಗಳು |
| scope ಕ್ರಮಾನುಗತಿಗಳನ್ನು ಪರಿಗಣಿಸಿ | ಕಡ್ಡಾಯ | [ಹಂತ-ಏರಿಕೆ authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` ಪರೀಕ್ಷೆ |
| scope‌ಗಳ ಒಕ್ಕೂಟವನ್ನು ಕೇಳಿ, ಕೆಲವೇ ಬಾರಿ ಮರುಪ್ರಯತ್ನಿಸಿ, ಪ್ರಯತ್ನಗಳನ್ನು ದಾಖಲಿಸಿ | ಮಾಡಬೇಕು | [ಹಂತ-ಏರಿಕೆ authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | ಹಂತ-ಏರಿಕೆ ಪರೀಕ್ಷೆಗಳು |
| ಇದ್ದರೆ `iss` ಕೋಡ್ ವಿನಿಮಯಿಸುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ | ಕಡ್ಡಾಯ | [authorization ಪ್ರತಿಕ್ರಿಯೆ ಪರಿಶೀಲನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 ಪರೀಕ್ಷೆಗಳು |
| ಇದ್ದಾಗ, `traceparent`, `tracestate`ಮತ್ತು `baggage` W3C ಸ್ವರೂಪಗಳನ್ನು ಅನುಸರಿಸಿ | ಕಡ್ಡಾಯ | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | trace ಪರೀಕ್ಷೆಗಳು |
| ದೋಷಪೂರಿತ stream‌ನಿಂದ ವಿನಂತಿಯನ್ನು ಹೊಸ ವಿನಂತಿ ID ಬಳಸಿ ಮರುಕಳುಹಿಸಿ | ಕಡ್ಡಾಯ | [ಬದಲಾವಣೆ ದಾಖಲೆಯ ಅಂಶ 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆ ಪರೀಕ್ಷೆಗಳು |
| ಅಪರಿಚಿತ tool‌ಗಳನ್ನು ನಿರಾಕರಿಸಿ, ಫಾರ್ವರ್ಡ್ ಮಾಡುವ header‌ಗಳಿಗೆ allowlist ಬಳಸಿ, baggage ಅನ್ನು ಫಿಲ್ಟರ್ ಮಾಡಿ, ಕಾರ್ಯಾಚರಣೆಯ ಕೀ ಬಳಸಿ | ಅಭ್ಯಾಸ | ಈ ಲ್ಯಾಬ್ | ಎಲ್ಲಾ ಪರೀಕ್ಷಾ ಗುಂಪುಗಳು |

## ಪರಿಶೀಲನೆಗಳನ್ನು Azure API Management‌ಗೆ ಹೊಂದಿಸಿ (ಐಚ್ಛಿಕ)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) Azure API Management policy ಆಗಿ ಅದೇ ಪರಿಶೀಲನೆಗಳನ್ನು ರೂಪರೇಖೆಗೊಳಿಸುತ್ತದೆ; ಇದನ್ನು ಅನುಸರಿಸಿ
APIM ಗಡಿಯ ಸಂರಚನೆ
[ಇದು](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
ದೃಢೀಕರಣಕ್ಕಾಗಿ ಬಳಸುತ್ತದೆ, body ಅನ್ನು `validate-jwt` ಬಳಸಿ parse ಮಾಡುತ್ತದೆ,
`preserveContent: true`ಅನ್ನು ಹೋಲಿಸುತ್ತದೆ, ಮತ್ತು `Mcp-Method`, `Mcp-Name`ಅನ್ನು
`Mcp-Param-Region` body ಜೊತೆ ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ; ಪರಿಶೀಲಿತ token‌ನಿಂದ scope‌ಗಳನ್ನು ತಪಾಸಣೆ ಮಾಡುತ್ತದೆ ಮತ್ತು
ಬಳಸಿ ವಿನಂತಿಯನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುತ್ತದೆ. `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` ಪರೀಕ್ಷಿಸದ ಐಚ್ಛಿಕ ಅಂಶವಾಗಿದೆ. ಇದನ್ನು deploy ಮಾಡಿಲ್ಲ ಅಥವಾ ಚಲಾಯಿಸಿಲ್ಲ. ಅವಲಂಬಿಸುವ ಮೊದಲು
> ಇದನ್ನು ಉತ್ಪಾದನಾ-ರಹಿತ API Management instance‌ನಲ್ಲಿ ಪರೀಕ್ಷಿಸಿ. ಈ
> Python ಮತ್ತು TypeScript ಪರೀಕ್ಷೆಗಳೇ ಉಲ್ಲೇಖ ವರ್ತನೆ.

## ನೀವು ಗಮನಿಸುವ SDK ವ್ಯತ್ಯಾಸಗಳು

- **ಅಮಾನ್ಯ annotation‌ಗಳು:** Python ನೋಂದಾಯಿಸುವಾಗ `InvalidSignature` ಎಂಬ ದೋಷವನ್ನು ಎತ್ತುತ್ತದೆ
  tool ಅನ್ನು. TypeScript 2.4.0 ಎಚ್ಚರಿಕೆ ದಾಖಲಿಸಿ ಅದೇನೇ ಇದ್ದರೂ ನೋಂದಾಯಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ
  TypeScript ಪರೀಕ್ಷೆಯು ಗೇಟ್‌ವೇಯ ಸ್ವಂತ annotation scanner ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.
- **Routing ಪರಿಶೀಲನೆಗಳು:** Python‌ನ `classify_inbound_request()` ಪರಿಶೀಲಿಸುತ್ತದೆ `Mcp-Name`.
  TypeScript SDK ತನ್ನ ಇರುವಿಕೆ ಮತ್ತು ಹೆಸರಿನ ಪರಿಶೀಲನೆಗಳನ್ನು ಆಂತರಿಕವಾಗಿಯೇ ಇಡುತ್ತದೆ; ಆದ್ದರಿಂದ
  `src/gateway.ts` ಅವುಗಳನ್ನು ತಾನೇ ನಿರ್ವಹಿಸುತ್ತದೆ.
- **ಟೋಕನ್ ಇಲ್ಲದಿರುವಾಗಿನ challenge:** ಟೋಕನ್
  ಇಲ್ಲದಿದ್ದಾಗ, RFC 6750 ವಿಭಾಗ 3.1 ಶಿಫಾರಸು ಮಾಡುವಂತೆ, ಎರಡೂ ಲ್ಯಾಬ್ ಗೇಟ್‌ವೇಗಳು ಯಾವುದೇ ದೋಷ ಕೋಡ್ ಕಳುಹಿಸುವುದಿಲ್ಲ. TypeScript SDKಯದೇ
  ಸ್ವಂತ `requireBearerAuth` ಸೇರಿಸುತ್ತದೆ `invalid_token`.
- **ಟೋಪಾಲಜಿ:** Python ಗೇಟ್‌ವೇ, ಸರ್ವರ್ ಮತ್ತು provider ಅನ್ನು ಮೂರು
  loopback listener‌ಗಳಾಗಿ ಚಲಾಯಿಸುತ್ತದೆ. TypeScript loopback‌ನಲ್ಲಿ ಗೇಟ್‌ವೇಯನ್ನು ಮಾತ್ರ ಚಲಾಯಿಸಿ
  ಸರ್ವರ್ ಮತ್ತು provider‌ಗೆ process ಒಳಗಿನಿಂದ ಕರೆ ಮಾಡುತ್ತದೆ.

## ವರ್ತನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

Python‌ನಲ್ಲಿ 44 ಪರೀಕ್ಷೆಗಳು `test_gateway.py`ನಲ್ಲಿ ಇವೆ; TypeScript‌ನಲ್ಲಿ 27 ಪರೀಕ್ಷೆಗಳು
`test/gateway.test.ts`ನಲ್ಲಿ ಇವೆ. ಅವು offline ಆಗಿದ್ದು ತಾತ್ಕಾಲಿಕ loopback port‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ.

| ಮಾನದಂಡ | Python ಪರೀಕ್ಷೆ | TypeScript ಪರೀಕ್ಷೆ |
| --- | --- | --- |
| ಯಾವುದೇ `Mcp-Name` ಇಲ್ಲದ ಮಾನ್ಯ ವಿನಂತಿ ಯಶಸ್ವಿಯಾಗುತ್ತದೆ | `test_tools_list_without_mcp_name_passes` | "Mcp-Name ಇಲ್ಲದಿದ್ದರೂ tools/ಪಟ್ಟಿ ಯಶಸ್ವಿಯಾಗುತ್ತದೆ" |
| `Mcp-Name` ನಲ್ಲಿ URI ಆಗಿದೆ `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | ಪೋರ್ಟ್ ಮಾಡಿಲ್ಲ |
| ಇಲ್ಲದ ಅಥವಾ ಹೊಂದಿಕೆಯಾಗದ `Mcp-Method` ಗೆ 400 ಬರುತ್ತದೆ ಮತ್ತು `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method ಇಲ್ಲದಿದ್ದರೆ 400 ಮತ್ತು -32020 ಮೂಲಕ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ", "body ಜೊತೆ ಹೊಂದಿಕೆಯಾಗದ Mcp-Method ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ" |
| ಇಲ್ಲದ ಅಥವಾ ಹೊಂದಿಕೆಯಾಗದ `Mcp-Name` ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಫಾರ್ವರ್ಡ್ ಮಾಡುವುದಿಲ್ಲ | `test_missing_mcp_name_on_tools_call_rejected` | "body ಜೊತೆ ಹೊಂದಿಕೆಯಾಗದ Mcp-Name ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಫಾರ್ವರ್ಡ್ ಮಾಡುವುದಿಲ್ಲ", "Mcp-Name ಇಲ್ಲದ tools/ಕರೆ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಫಾರ್ವರ್ಡ್ ಮಾಡುವುದಿಲ್ಲ" |
| ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ ಇಲ್ಲದಿದ್ದರೆ -32020, ಹಳೆಯ ಆವೃತ್ತಿಯಾದರೆ -32022" |
| ಪುನರಾವರ್ತಿತ header‌ಗಳು, `Origin`ಮತ್ತು GET ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "ಪುನರಾವರ್ತಿತ routing header ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ" |
| ಮಾನ್ಯ `Mcp-Param-Region` annotation ಅನ್ನು ಪ್ರತಿಬಿಂಬಿಸಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "ಪಟ್ಟಿಯ schema x-mcp-header ಅನ್ನು ಹೊಂದಿರುತ್ತದೆ ಮತ್ತು SDK ಕ್ಲೈಂಟ್ ಅದನ್ನು ಪ್ರತಿಬಿಂಬಿಸುತ್ತದೆ" |
| ಅಮಾನ್ಯ annotation ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "ಮಾನ್ಯ ಮತ್ತು ಅಮಾನ್ಯ x-mcp-header annotation‌ಗಳು" |
| header/body ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ ಅಥವಾ `Mcp-Param` header ಇಲ್ಲದಿದ್ದರೆ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "body ಜೊತೆ ಹೊಂದಿಕೆಯಾಗದ Region header ಅನ್ನು ತಿರಸ್ಕರಿಸಿ ಫಾರ್ವರ್ಡ್ ಮಾಡುವುದಿಲ್ಲ", "Region header ಇಲ್ಲದಿದ್ದರೆ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ" |
| ಗುರುತಿಸದ `Mcp-Param` header ಫಾರ್ವರ್ಡ್ ಆಗುತ್ತದೆ ಮತ್ತು ಯಾವುದೇ ಅನುಮತಿ ನೀಡುವುದಿಲ್ಲ | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | ಪೋರ್ಟ್ ಮಾಡಿಲ್ಲ |
| ದೃಢೀಕರಣ: ಟೋಕನ್, issuer, audience, ಅವಧಿ ಮುಕ್ತಾಯ, signature ಇಲ್ಲದಿರುವುದು | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "ಟೋಕನ್ ಇಲ್ಲದಿದ್ದರೆ resource metadata ಮತ್ತು ದೋಷ ಕೋಡ್ ಇಲ್ಲದೆ 401 ಸಿಗುತ್ತದೆ", "ಎಲ್ಲಾ scope‌ಗಳಿದ್ದರೂ ತಪ್ಪು issuer‌ನ ಟೋಕನ್‌ಗೆ 401 ಸಿಗುತ್ತದೆ", "ಬೇರೆ resource‌ಗಾಗಿ ಇರುವ ಟೋಕನ್‌ಗೆ 401 ಸಿಗುತ್ತದೆ", "ಅವಧಿ ಮೀರಿದ ಟೋಕನ್‌ಗೆ 401 ಸಿಗುತ್ತದೆ" |
| ಅಧಿಕಾರೀಕರಣ: scope‌ಗಳು, issuer‌ನಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿ ಉಳಿಸಲಾಗಿದೆ | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "scope ಇಲ್ಲದಿದ್ದರೆ 403 ಸಿಗುತ್ತದೆ insufficient_scope ಕೋರಬೇಕಾದ scope ಜೊತೆಗೆ" |
| ಯೋಜಿತ header‌ಗಳು ಮತ್ತು `clientInfo` ಅಧಿಕಾರ ನೀಡುವುದಿಲ್ಲ | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "ಯೋಜಿತ header‌ಗಳು ಅಧಿಕಾರ ನೀಡುವುದಿಲ್ಲ: header‌ಗಳು ಅನುಮತಿತ tool ಅನ್ನು ಸೂಚಿಸುತ್ತವೆ, body ಮತ್ತೊಂದನ್ನು ಸೂಚಿಸುತ್ತದೆ", "ಗುರುತು token‌ನಿಂದ ಬರುತ್ತದೆ; clientInfo ಅಥವಾ header‌ನಿಂದಲ್ಲ" |
| ಸರ್ವರ್ scope‌ಗಳನ್ನು ಮರುಪರಿಶೀಲಿಸುತ್ತದೆ | `test_server_rechecks_scope_when_gateway_bypassed` | "ಗೇಟ್‌ವೇಯನ್ನು ಬದಿಗೊತ್ತಿದಾಗ ಸರ್ವರ್ scope‌ಗಳನ್ನು ಮರುಪರಿಶೀಲಿಸುತ್ತದೆ" |
| ಹಂತ-ಏರಿಕೆ: challenge, consent, ಒಕ್ಕೂಟ, ಒಂದು ಮರುಪ್ರಯತ್ನ | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, consent, scope‌ಗಳ ಒಕ್ಕೂಟ ಮತ್ತು ಒಂದು ಮರುಪ್ರಯತ್ನ" |
| ಹಂತ-ಏರಿಕೆಯನ್ನು ನಿರಾಕರಿಸಿದರೂ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರವೇಶ ಉಳಿಯುತ್ತದೆ ಮತ್ತು ಲೂಪ್ ಆಗುವುದಿಲ್ಲ | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "ನಿರಾಕರಣೆಯಾದರೂ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರವೇಶ ಉಳಿಯುತ್ತದೆ ಮತ್ತು ಲೂಪ್ ಆಗುವುದಿಲ್ಲ" |
| ಹಂತ-ಏರಿಕೆಯ ಮರುಪ್ರಯತ್ನಗಳಿಗೆ ಮಿತಿ ಇದೆ | `test_step_up_bounded_when_issuer_grants_subset` | "issuer ಉಪಸಮೂಹಕ್ಕೆ ಮಾತ್ರ ಅನುಮತಿ ನೀಡಿದಾಗ ಮರುಪ್ರಯತ್ನಗಳಿಗೆ ಮಿತಿ ಇರುತ್ತದೆ" |
| RFC 9207 `iss` ಕೋಡ್ ವಿನಿಮಯಕ್ಕೂ ಮೊದಲು ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: ತಪ್ಪಾದ ಅಥವಾ ಇಲ್ಲದ iss ಇದ್ದರೆ token ವಿನಿಮಯಕ್ಕೂ ಮೊದಲು ನಿಲ್ಲುತ್ತದೆ" |
| ಅದೇ trace ID ಮತ್ತು provider‌ಗೆ ಸರಿಯಾದ parent link‌ಗಳು | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "ಅದೇ trace ID, ಹೊಸ span ID‌ಗಳು, tracestate ಉಳಿಸಲಾಗಿದೆ, ಸೂಕ್ಷ್ಮ baggage ಕೈಬಿಡಲಾಗಿದೆ" |
| `tracestate` ಉಳಿಸಲಾಗಿದೆ, ಸೂಕ್ಷ್ಮ baggage ಕೈಬಿಡಲಾಗಿದೆ, ಬಳಕೆದಾರರ token ಫಾರ್ವರ್ಡ್ ಮಾಡಿಲ್ಲ | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "ಅದೇ trace ID, ಹೊಸ span ID‌ಗಳು, tracestate ಉಳಿಸಲಾಗಿದೆ, ಸೂಕ್ಷ್ಮ baggage ಕೈಬಿಡಲಾಗಿದೆ" |
| ತಪ್ಪಾಗಿ ರೂಪುಗೊಂಡ `traceparent` ಹೊಸ trace ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ | `test_malformed_traceparent_starts_new_trace_not_rejected` | "ತಪ್ಪಾಗಿ ರೂಪುಗೊಂಡ traceparent ಕರೆ ವಿಫಲಗೊಳಿಸುವ ಬದಲು ಹೊಸ trace ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ" |
| ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆ: ಹೊಸ ID, ಅದೇ ಕೀ, ಒಂದೇ side effect, `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "ಹೊಸ ವಿನಂತಿ ID, ಅದೇ ಕಾರ್ಯಾಚರಣೆಯ ಕೀ, ಒಂದೇ booking" |
| ಮರುಪ್ರಯತ್ನಗಳು ಉಳಿದಿಲ್ಲದಿದ್ದಾಗ ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆಯು ಎಸೆಯುತ್ತದೆ `ResponseLost` | `test_fresh_key_retry_would_double_book` | "ಮರುಪ್ರಯತ್ನಗಳು ಮುಗಿದಾಗ ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆಯು ResponseLost ಆಗಿ ಕಾಣಿಸಿಕೊಳ್ಳುತ್ತದೆ" |
| ಹೊಸ ಕೀ ಎರಡು ಬಾರಿ ಬುಕ್ ಮಾಡುತ್ತದೆ, ಮತ್ತು ಮರುಬಳಸಿದ ಕೀಯನ್ನು ಹೊಸ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಬಳಸಿದರೆ ವಿಫಲವಾಗುತ್ತದೆ | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | ಪೋರ್ಟ್ ಮಾಡಿಲ್ಲ |
| ದಾಖಲೆಯಲ್ಲಿರುವ ಡೆಮೊದ ಔಟ್‌ಪುಟ್ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ | `test_documented_demo_output` | ಅನ್ವಯಿಸುವುದಿಲ್ಲ |

## ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ ಒಳಗೊಂಡಿರದ ವಿಷಯಗಳು

- ನೈಜ ಗುರುತಿನ ಪೂರೈಕೆದಾರ, ಬ್ರೌಸರ್ ಮರುನಿರ್ದೇಶನಗಳು, PKCE, ಅಧಿಕೃತೀಕರಣ ಸರ್ವರ್
  ಡಿಸ್ಕವರಿ, ಕ್ಲೈಂಟ್ ನೋಂದಣಿ ಮತ್ತು ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು.
- OpenTelemetry SDK ಮತ್ತು ಎಕ್ಸ್‌ಪೋರ್ಟರ್. ಈ ಪ್ರಯೋಗಾಲಯವು ಸ್ಪ್ಯಾನ್‌ಗಳನ್ನು ಮೆಮೊರಿಯಲ್ಲಿ ದಾಖಲಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಪರೀಕ್ಷೆಗಳು
  ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸಬಹುದು.
- ಗೇಟ್‌ವೇಯಲ್ಲಿನ ಪ್ರತಿಕ್ರಿಯೆ ಕ್ಯಾಶಿಂಗ್. ಪ್ರತಿಯೊಂದು ಫಲಿತಾಂಶದ `cacheScope` ಮೊದಲು ಒಂದು
  ಹಂಚಿಕೊಂಡ ಮಧ್ಯವರ್ತಿಯು ಅದನ್ನು ಕ್ಯಾಶ್ ಮಾಡುತ್ತದೆ.
- Tasks ವಿಸ್ತರಣೆ, ದರ ಮಿತಿ ಮತ್ತು ಉತ್ಪಾದನಾ ಕೀ ನಿರ್ವಹಣೆ.

## ಮೂಲದ ಉಗಮ

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, ಮತ್ತು
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (ಅಮಾನ್ಯವಾದ `x-mcp-header` ನೋಂದಣಿಯ ಸಮಯದಲ್ಲಿ) ಮತ್ತು
  `src/mcp/client/auth/utils.py` (`union_scopes` ಮತ್ತು
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) ಮತ್ತು
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- ಈ ಪ್ರಯೋಗಾಲಯದ ಮಾದರಿಗಳು ಅನುಸರಿಸುವುದು `02-Security/samples/cimd-dcr-auth` ಈ
  ರೆಪೊಸಿಟರಿಯಲ್ಲಿನ ಮಾದರಿಗಳನ್ನು, ಅದರಲ್ಲಿ ಬದಲಾವಣೆ ಮಾಡದೆ.
- [ಸ್ಟ್ರೀಮಬಲ್ HTTP ಸಾರಿಗೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [ಅಧಿಕೃತೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  ಮತ್ತು [2026-07-28ರ ಚೇಂಜ್‌ಲಾಗ್](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), ಮತ್ತು
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

ಹಿಂತಿರುಗಿ [ಸುಧಾರಿತ ವಿಷಯಗಳ ಪಾಠಗಳಿಗೆ](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
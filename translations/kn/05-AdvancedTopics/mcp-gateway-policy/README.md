# ಗೇಟ್‌ವೇ ನೀತಿ: ಗೇಟ್‌ವೇ ನಿಜವಾಗಿ ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ವಿನಂತಿಗೆ ಅನುಮತಿ ನೀಡಿ

> ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಅನೇಕ MCP ನಿಯೋಜನೆಗಳಲ್ಲಿ ಸರ್ವರ್‌ನ ಮುಂದೆ ಗೇಟ್‌ವೇ ಇರುತ್ತದೆ. ಗೇಟ್‌ವೇ ಟ್ರಾಫಿಕ್ ಅನ್ನು ಮಾರ್ಗಗೊಳಿಸುತ್ತದೆ,
ದರ ಮಿತಿಗಳನ್ನು ವಿಧಿಸುತ್ತದೆ ಮತ್ತು ಅನುಮತಿ ನೀಡುತ್ತದೆ; ಅನೇಕವೇಳೆ JSON ಅನ್ನು ಪಾರ್ಸ್ ಮಾಡದೆಯೇ. ರಿಂದ
2026-07-28, HTTP ಕ್ಲೈಂಟ್‌ಗಳು JSON-RPC ವಿಧಾನ, ಟೂಲ್ ಅಥವಾ ಸಂಪನ್ಮೂಲದ ಹೆಸರು,
ಮತ್ತು ಆಯ್ದ ಟೂಲ್ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು HTTP ಹೆಡರ್‌ಗಳಿಗೆ ನಕಲಿಸುತ್ತವೆ; ಇದರಿಂದ ಗೇಟ್‌ವೇಗಳು ಇದನ್ನು
ಕಡಿಮೆ ವೆಚ್ಚದಲ್ಲಿ ಮಾಡಬಹುದು. ಆ ಹೆಡರ್‌ಗಳು ಕ್ಲೈಂಟ್ ಮಾಡುವ ಹೇಳಿಕೆಗಳು, ವಾಸ್ತವಾಂಶಗಳಲ್ಲ. ಈ ಲ್ಯಾಬ್‌ನಲ್ಲಿ,
ಹೆಡರ್‌ಗಳು ಬಾಡಿಗೆ ಹೊಂದಿಕೆಯಾಗುವುದನ್ನು ಸಾಬೀತುಪಡಿಸುವ, ಟೋಕನ್ ಅನ್ನು ದೃಢೀಕರಿಸುವ
ಮತ್ತು ನಂತರ ಅದು ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಟೋಕನ್ ಹಾಗೂ ಬಾಡಿಯಿಂದಲೇ ಅನುಮತಿ ನೀಡುವ ಗೇಟ್‌ವೇಯನ್ನು ನಿರ್ಮಿಸುತ್ತೀರಿ;
ಹೆಡರ್ ಒಂದನ್ನೇ ಆಧರಿಸಿ ಎಂದಿಗೂ ಅಲ್ಲ.

ಕಚೇರಿ ಕಟ್ಟಡದ ಮುಂಭಾಗದ ಸ್ವಾಗತ ಮೇಜನ್ನು ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ. ನಿಮ್ಮ ಸಂದರ್ಶಕರ ಸ್ಟಿಕ್ಕರ್‌ನಲ್ಲಿ "3ನೇ ಮಹಡಿ,
Sam ಜೊತೆ ಸಭೆ" ಎಂದು ಇದೆ. ಆ ಸ್ಟಿಕ್ಕರ್ ಸಂದರ್ಶಕರ ಲಾಗ್‌ನಲ್ಲಿನ ಬುಕಿಂಗ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆಯೇ ಎಂದು ಗಾರ್ಡ್ ಪರಿಶೀಲಿಸುತ್ತಾನೆ,
ನಿಮ್ಮ ಗುರುತಿನ ಚೀಟಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತಾನೆ ಮತ್ತು ಬುಕಿಂಗ್ ಹಾಗೂ ಗುರುತಿನ ಚೀಟಿಯ ಆಧಾರದಲ್ಲಿ
ನಿರ್ಧರಿಸುತ್ತಾನೆ. ಬುಕಿಂಗ್‌ಗೆ ಹೊಂದದ ಸ್ಟಿಕ್ಕರ್ ಇದ್ದರೆ ನಿಮ್ಮನ್ನು ಸ್ವಾಗತ ಮೇಜಿಗೆ ಮರಳಿ ಕಳುಹಿಸಲಾಗುತ್ತದೆ,
ಮತ್ತು ಸ್ಟಿಕ್ಕರ್ ಒಂದೇ ಇದ್ದರೆ ಅದು ಎಂದಿಗೂ ಬಾಗಿಲು ತೆರೆಯುವುದಿಲ್ಲ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

- ಪರಿಶೀಲಿಸಿ `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`ಮತ್ತು `Mcp-Param-*`
  JSON-RPC ಬಾಡಿಗೆ ಹೋಲಿಸಿ, ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ HTTP 400 ಜೊತೆಗೆ ತಿರಸ್ಕರಿಸಿ `-32020`.
- ರಹಸ್ಯವಲ್ಲದ ಟೂಲ್ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗೆ ಟಿಪ್ಪಣಿ ಸೇರಿಸಿ `x-mcp-header`ಮತ್ತು
  ವಿಶೇಷಣವು ನಿಷೇಧಿಸುವ ಟಿಪ್ಪಣಿಗಳನ್ನು ಗುರುತಿಸಿ.
- ದೃಢೀಕರಣವನ್ನು (ಸಹಿ, ಇಶ್ಯೂಯರ್, ಆಡಿಯನ್ಸ್, ಅವಧಿ ಮುಕ್ತಾಯ) ದಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಿ
  ಅನುಮತಿ ನೀಡುವಿಕೆಯನ್ನು (ಸ್ಕೋಪ್‌ಗಳು)ನಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಿ, ಮತ್ತು ಪ್ರೊಜೆಕ್ಟ್ ಮಾಡಿದ ಹೆಡರ್‌ಗಳು ಎಂದಿಗೂ ಪ್ರವೇಶ ನೀಡುವುದಿಲ್ಲ ಎಂದು ಸಾಬೀತುಪಡಿಸಿ.
- ಒಂದು `403 insufficient_scope` ಚಾಲೆಂಜ್ ಅನ್ನು ಹಿಂತಿರುಗಿಸಿ, ನಂತರ ಸೀಮಿತ ಸ್ಟೆಪ್-ಅಪ್ ನಡೆಸಿ; ಅದು ಸ್ಕೋಪ್‌ಗಳ ಒಕ್ಕೂಟವನ್ನು
  ಕೋರಬೇಕು ಮತ್ತು ನಿರಾಕರಿಸುವ ಬಳಕೆದಾರರನ್ನು ನಿರ್ವಹಿಸಬೇಕು.
- W3C `traceparent`, `tracestate`ಅನ್ನು `baggage` MCP ಹಾಪ್ ಮೂಲಕ
  ಡೌನ್‌ಸ್ಟ್ರೀಮ್ ಪ್ರೊವೈಡರ್‌ಗೆ ಸಾಗಿಸಿ, ಸಾಗುವಾಗ ಸೂಕ್ಷ್ಮ ಮಾಹಿತಿಯಿರುವ ಅನಗತ್ಯ ಭಾಗಗಳನ್ನು ತೆಗೆದುಹಾಕಿ.
- ಪ್ರತಿಕ್ರಿಯೆ ಕಳೆದುಹೋದ ಬರಹ ಕಾರ್ಯವನ್ನು ಹೊಸ ವಿನಂತಿ ID ಮತ್ತು ಅದೇ ಕಾರ್ಯಾಚರಣೆ ಕೀ ಬಳಸಿ ಮರುಪ್ರಯತ್ನಿಸಿ,
  ಹೀಗಾಗಿ ಬರಹವು ಒಮ್ಮೆ ಮಾತ್ರ ನಡೆಯುತ್ತದೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಪೂರ್ಣಗೊಳಿಸಿ [OAuth-ರಕ್ಷಿತ MCP ಶುಭಾಶಯ](../mcp-oauth2-demo/README.md),
[MCP ಟೂಲ್ ವಿನಂತಿಗಳನ್ನು ಮಾರ್ಗಗೊಳಿಸಿ](../mcp-routing/README.md)ಮತ್ತು
[ಸ್ಟೇಟ್‌ಲೆಸ್ ವಿನಂತಿಗಳು ಮತ್ತು ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು](../../03-GettingStarted/17-stateless-core/README.md).
ಈ [CIMD ದೃಢೀಕರಣ ಮಾದರಿ](../../02-Security/samples/cimd-dcr-auth/README.md)
ಈ ಲ್ಯಾಬ್ ಆಧರಿಸಿರುವ ಹೆಡರ್ ಮತ್ತು RFC 9207 ಪರಿಶೀಲನೆಗಳನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ.

| ಭಾಷೆ | ರನ್‌ಟೈಮ್ | ನಿರ್ದಿಷ್ಟಪಡಿಸಿದ SDK | ಸೂಚನೆಗಳು |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ಪರಿಹಾರ](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` ಮತ್ತು `@modelcontextprotocol/client` 2.4.0 | [TypeScript ಪರಿಹಾರ](solution/typescript/README.md) |

ನಿಮಗೆ ಕ್ಲೌಡ್ ಚಂದಾದಾರಿಕೆ, ನೈಜ ಗುರುತು ಒದಗಿಸುವವರು ಅಥವಾ ಉತ್ಪಾದನಾ
ರುಜುವಾತುಗಳ ಅಗತ್ಯವಿಲ್ಲ. ಎಲ್ಲವೂ ಸ್ಥಳೀಯ ಇಶ್ಯೂಯರ್‌ನೊಂದಿಗೆ `127.0.0.1` ನಲ್ಲಿ ನಡೆಯುತ್ತದೆ; ಅದರ ಸಹಿ ಕೀ ಸಾರ್ವಜನಿಕವಾಗಿರುವುದು ಉದ್ದೇಶಪೂರ್ವಕ, ಆದ್ದರಿಂದ ಅದನ್ನು ಎಂದಿಗೂ ಮರುಬಳಕೆ ಮಾಡಬೇಡಿ. ಈ ಪಾಠದ ಕೊನೆಯಲ್ಲಿರುವ Azure API Management ನೀತಿ
ಐಚ್ಛಿಕ, ಪರೀಕ್ಷಿಸದ ಆಯ್ಕೆಯಾಗಿದೆ.
ಈ ಪಾಠದ ಕೊನೆಯಲ್ಲಿರುವ Azure API Management ನೀತಿ ಐಚ್ಛಿಕ, ಪರೀಕ್ಷಿಸದ ಆಯ್ಕೆಯಾಗಿದೆ.

## ವಿನಂತಿ ಹೇಗೆ ಸಾಗುತ್ತದೆ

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
| ಗೇಟ್‌ವೇ | `gateway.py` | `src/gateway.ts` | ಪರಿಶೀಲಿಸುತ್ತದೆ, ದೃಢೀಕರಿಸುತ್ತದೆ, ಅನುಮತಿ ನೀಡುತ್ತದೆ, ಒಂದು ಸ್ಪ್ಯಾನ್ ದಾಖಲಿಸುತ್ತದೆ ಮತ್ತು ಪರಿಶೀಲಿಸಿದ ನಿಖರ ಬೈಟ್‌ಗಳನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುತ್ತದೆ. |
| MCP ಸರ್ವರ್ | `server.py` | `src/server.ts` | ಒದಗಿಸುತ್ತದೆ `get_forecast(region)` ಮತ್ತು `book_slot(operation_key, region, slot)`ಮರುಪರಿಶೀಲಿಸಿ, ಸ್ಕೋಪ್‌ಗಳನ್ನು ದೃಢೀಕರಿಸಿ, ಪ್ರೊವೈಡರ್‌ಗೆ ಕರೆ ಮಾಡುತ್ತದೆ. |
| ಹೋಸ್ಟ್ ಕ್ಲೈಂಟ್ | `client.py` | `src/client.ts` | ಹೆಡರ್‌ಗಳನ್ನು ಪ್ರತಿಬಿಂಬಿಸುತ್ತದೆ, ಸ್ಕೋಪ್‌ಗಳನ್ನು ಹೆಚ್ಚಿಸುತ್ತದೆ, ಟ್ರೇಸ್ ಸಂದರ್ಭವನ್ನು ಸಾಗಿಸುತ್ತದೆ ಮತ್ತು ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ. |
| ಲ್ಯಾಬ್ ಇಶ್ಯೂಯರ್ | `tokens.py` | `src/tokens.ts` | HS256 ಟೋಕನ್‌ಗಳನ್ನು ಮುದ್ರಿಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ ಮತ್ತು ನಕಲಿ ಸಮ್ಮತಿ ಹಾಗೂ ಕೋಡ್ ವಿನಿಮಯವನ್ನು ನಡೆಸುತ್ತದೆ. |

## ಲ್ಯಾಬ್ ಚಲಾಯಿಸಿ

ಇಂದ [`solution/python`](solution/python/README.md)ನಿರ್ದಿಷ್ಟಪಡಿಸಿದ SDK ಅನ್ನು ಸ್ಥಾಪಿಸಿ ಮತ್ತು
ಹೋಸ್ಟ್ ಕ್ಲೈಂಟ್ ಚಲಾಯಿಸಿ. ಅದು ಪ್ರೊವೈಡರ್, MCP ಸರ್ವರ್ ಮತ್ತು ಗೇಟ್‌ವೇಯನ್ನು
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
| `tools/list` | ಯಾವ ಟೂಲ್‌ನ್ನೂ ಹೊರಗಿಡಲಾಗಿಲ್ಲ, ಆದ್ದರಿಂದ ಎರಡೂ `x-mcp-header` ಟಿಪ್ಪಣಿಗಳು ಮಾನ್ಯವಾಗಿವೆ. |
| `same_trace` | ಸರ್ವರ್‌ನ ಸ್ಪ್ಯಾನ್ ಹೋಸ್ಟ್‌ನ ಟ್ರೇಸ್ IDಯನ್ನೇ ಹಂಚಿಕೊಳ್ಳುತ್ತದೆ. |
| `provider hop` | ಹೋಸ್ಟ್ ಕಳುಹಿಸಿದ್ದು `tenant=contoso,user.email=alice@example.com`. ಅನುಮತಿಪಟ್ಟಿಯಲ್ಲಿರುವ `tenant` ಸದಸ್ಯ ಮಾತ್ರ ಪ್ರೊವೈಡರ್ ತಲುಪಿದನು. |
| `step-up consent` | ಟೋಕನ್‌ನಲ್ಲಿ `forecast:read`ಇತ್ತು. ಆ `book_slot` ಚಾಲೆಂಜ್ ಕೇಳಿದ್ದು `slots:book`; ಕ್ಲೈಂಟ್ ಎರಡರ ಒಕ್ಕೂಟವನ್ನೂ ಕೋರಿತು. |
| `book_slot` | ಬುಕಿಂಗ್ ದೃಢೀಕರಿಸಿದ ನಂತರ ಗೇಟ್‌ವೇ ಮೊದಲ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಕೈಬಿಟ್ಟಿತು. ಮರುಪ್ರಯತ್ನವು ಹೊಸ ವಿನಂತಿ ID ಮತ್ತು ಅದೇ ಕಾರ್ಯಾಚರಣೆ ಕೀಯನ್ನು ಬಳಸಿತು; ಆದ್ದರಿಂದ ಸ್ಟೋರ್ ಎರಡನೇ ಬುಕಿಂಗ್ ಮಾಡುವ ಬದಲು ಮೊದಲ ಬುಕಿಂಗ್‌ನ ಫಲಿತಾಂಶವನ್ನು ಮರುಹೊಂದಿಸಿತು. |

TypeScript ಪರಿಹಾರದಲ್ಲಿ ಪರೀಕ್ಷೆಗಳು ಮಾತ್ರ ಇವೆ. ಇಂದ
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## ಮಾರ್ಗನಿರ್ದೇಶನ ಹೆಡರ್‌ಗಳನ್ನು ಬಾಡಿಗೆ ಹೋಲಿಸಿ

Streamable HTTP ಕ್ಲೈಂಟ್ ಪ್ರತಿಯೊಂದು POST ಜೊತೆಯೂ ಈ ಹೆಡರ್‌ಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ. ಗೇಟ್‌ವೇ ಅವುಗಳನ್ನು
JSON ಪಾರ್ಸ್ ಮಾಡದೆಯೇ ಓದಬಹುದು; ಆದ್ದರಿಂದ ಅವು ನಿಜವೆಂದು ಮೊದಲು ಸಾಬೀತುಪಡಿಸಬೇಕು.

| ಹೆಡರ್ | ಬಾಡಿ ಮೂಲ | ಇದಕ್ಕೆ ಅಗತ್ಯ |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | ಪ್ರತಿಯೊಂದು ವಿನಂತಿ |
| `Mcp-Method` | `method` | ಪ್ರತಿಯೊಂದು ವಿನಂತಿ |
| `Mcp-Name` | `params.name` | `tools/call` ಮತ್ತು `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

ಹೆಸರಿಸದ ವಿಧಾನ, ಉದಾಹರಣೆಗೆ `tools/list` ಅಥವಾ `server/discover`, ಇದರಲ್ಲಿ
`Mcp-Name`ಇರುವುದಿಲ್ಲ; ಗೇಟ್‌ವೇ ಅದನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

ಮಾನ್ಯ ವಿನಂತಿಯಿಂದ ಪ್ರಾರಂಭಿಸಿ ಒಂದು ವಿಷಯ ಬದಲಾಯಿಸಿದರೆ, ಗೇಟ್‌ವೇ ಏನನ್ನೂ ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು
ಅದನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ. ಇವು ಅದೇ ನಕಾರಾತ್ಮಕ ಪ್ರಕರಣಗಳಾಗಿದ್ದು,
[2.x ಭದ್ರತಾ ಮಾದರಿ](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
ತನ್ನ ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ:

| ಮಾನ್ಯ ವಿನಂತಿಗೆ ಮಾಡಿದ ಬದಲಾವಣೆ | ಫಲಿತಾಂಶ | Python ಪರೀಕ್ಷೆ |
| --- | --- | --- |
| ತೆಗೆದುಹಾಕಿ `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| ಕಳುಹಿಸಿ `Mcp-Method: tools/list` ಜೊತೆಗೆ `tools/call` ಬಾಡಿ | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| ಕಳುಹಿಸಿ `tools/call` ಇಲ್ಲದೆ `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| ಕಳುಹಿಸಿ `resources/read` ಜೊತೆಗೆ `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| ತೆಗೆದುಹಾಕಿ `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| ಕಳುಹಿಸಿ `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` ಜೊತೆಗೆ `data.supported` | `test_older_protocol_version_rejected_400_32022` |

ಮೇಲಿನ ಮಾನ್ಯ `tools/list` ವಿನಂತಿಯಲ್ಲಿ `Mcp-Name`ಇಲ್ಲ; ಅದು
`test_tools_list_without_mcp_name_passes`.

ಇದಕ್ಕಾಗಿ `resources/read`, `Mcp-Name` URI ಅನ್ನು ಹೊಂದಿರುತ್ತದೆ, ಉದಾಹರಣೆಗೆ
`Mcp-Name: forecast://regions`. ಸರಳ ASCII ಆಗಿ ಸಾಗಿಸಲಾಗದ ಮೌಲ್ಯಕ್ಕೆ
ಆ `=?base64?...?=` ಸೆಂಟಿನಲ್ ಅನ್ನು ಬಳಸಲಾಗುತ್ತದೆ; ಹೋಲಿಸುವ ಮೊದಲು ಗೇಟ್‌ವೇ ಅದನ್ನು ಡಿಕೋಡ್ ಮಾಡುತ್ತದೆ.

ಗೇಟ್‌ವೇ ತನ್ನ ಪರಿಶೀಲನೆಗಳನ್ನು ನಿಗದಿತ ಕ್ರಮದಲ್ಲಿ ನಡೆಸುತ್ತದೆ; ಪ್ರತಿಯೊಂದು ವೈಫಲ್ಯವೂ
ಏನನ್ನೂ ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ವಿನಂತಿಯನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ:

1. ಬ್ರೌಸರ್ `Origin` (403)ವಿನಂತಿ, JSON ಅಲ್ಲದ ಬಾಡಿ (415)ಅಥವಾ ಇದಕ್ಕಿಂತ ದೊಡ್ಡ ಬಾಡಿಯನ್ನು ತಿರಸ್ಕರಿಸಿ
   64 KB (413).
2. ಬೇರರ್ ಟೋಕನ್ ಅನ್ನು ದೃಢೀಕರಿಸಿ (401).
3. ಒಂದು JSON-RPC ವಿನಂತಿಯನ್ನು ಪಾರ್ಸ್ ಮಾಡಿ (`-32700` ಅಥವಾ `-32600`).
4. ಪುನರಾವರ್ತಿತ ಮಾರ್ಗನಿರ್ದೇಶನ ಹೆಡರ್, ಇಲ್ಲದಿರುವ `MCP-Protocol-Version`
   (`-32020`)ಅಥವಾ ಗೇಟ್‌ವೇ ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿಯನ್ನು ತಿರಸ್ಕರಿಸಿ (`-32022`).
5. ಪರಿಶೀಲಿಸಿ `Mcp-Method` ಮತ್ತು `Mcp-Name` ಬಾಡಿಗೆ ಹೋಲಿಸಿ (`-32020`).
6. ಗೇಟ್‌ವೇ ನೀತಿಯಲ್ಲಿ ಟೂಲ್ ಅಥವಾ ವಿಧಾನವನ್ನು ಹುಡುಕಿ. ಪಟ್ಟಿಯಲ್ಲಿಲ್ಲದ ಯಾವುದನ್ನಾದರೂ
   403 `access_denied`.
7. ಪ್ರತಿಯೊಂದು `Mcp-Param-*` ಹೆಡರ್ ಅನ್ನು ಟೂಲ್ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ (`-32020`).
8. ಸ್ಕೋಪ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ (403 `insufficient_scope`).
9. ಗೇಟ್‌ವೇ ಸ್ಪ್ಯಾನ್ ದಾಖಲಿಸಿ, ಪರಿಶೀಲಿಸಿದ ಬೈಟ್‌ಗಳನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡಿ.

ಬಾಡಿಗೆ ಹೊಂದಿಕೆಯಾಗದ ಹೆಡರ್ HTTP 400 ಮತ್ತು JSON-RPC ದೋಷವನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ,
ಉದಾಹರಣೆಗೆ:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## ರಹಸ್ಯವಲ್ಲದ ಆರ್ಗ್ಯುಮೆಂಟ್ ಅನ್ನು ಇದರೊಂದಿಗೆ ಪ್ರತಿಬಿಂಬಿಸಿ `Mcp-Param-Region`

ಸರ್ವರ್ ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ಟೂಲ್ ಆರ್ಗ್ಯುಮೆಂಟ್ ಅನ್ನು `Mcp-Param-{Name}`
ಹೆಡರ್‌ಗೆ ನಕಲಿಸುವಂತೆ ಕೇಳಬಹುದು. ಮುನ್ಸೂಚನೆಯ ಪ್ರದೇಶ ರಹಸ್ಯವಲ್ಲ, ಆದ್ದರಿಂದ Python ಸರ್ವರ್ ಇದಕ್ಕೆ ಟಿಪ್ಪಣಿ ಸೇರಿಸುತ್ತದೆ:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` ನಂತರ ಈ ಪ್ರಾಪರ್ಟಿ ಸ್ಕೀಮಾವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಕ್ಲೈಂಟ್
`Mcp-Param-Region: north` ಪ್ರತಿಯೊಂದು ಕರೆಯೊಂದಿಗೂ ಕಳುಹಿಸುತ್ತದೆ:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

ಮೌಲ್ಯ ಖಾಲಿಯಾಗಿದ್ದರೆ, RFC 9110 ಟೋಕನ್ ಆಗಿರದಿದ್ದರೆ ಅಥವಾ ಅಕ್ಷರದ ಕೇಸ್ ಪರಿಗಣಿಸದೆ ಬೇರೆ ಟಿಪ್ಪಣಿ ಪ್ರಕರಣವನ್ನು ಪುನರಾವರ್ತಿಸಿದರೆ, ವಿಶೇಷಣವು ಟಿಪ್ಪಣಿಯನ್ನು ಅಮಾನ್ಯವೆಂದು ಪರಿಗಣಿಸುತ್ತದೆ.
ಅದು
ನಲ್ಲಿಯೂ ಅಮಾನ್ಯವಾಗಿದೆ, `number`, `object`ಅಥವಾ `array` ಪ್ಯಾರಾಮೀಟರ್‌ನಲ್ಲಿಯೂ, ಅಥವಾ ಪ್ರಾಪರ್ಟಿಯಲ್ಲಿಯೂ
ಮೂಲಕ ತಲುಪಿದ `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
ಅಥವಾ `$ref`ನಲ್ಲಿ. ಅಮಾನ್ಯ ಟಿಪ್ಪಣಿಯಿರುವ ಟೂಲ್ ಅನ್ನು ಕ್ಲೈಂಟ್‌ಗಳು ತಮ್ಮ ಟೂಲ್ ಪಟ್ಟಿಯಿಂದ ತೆಗೆದುಹಾಕಬೇಕು.
Python SDK ಇನ್ನೂ ಮುಂದೆ ಹೋಗಿ, ಆ ಟೂಲ್ ಅನ್ನು ನೋಂದಾಯಿಸಲು ನಿರಾಕರಿಸುತ್ತದೆ.

> [!IMPORTANT]
> ಪ್ರಾಕ್ಸಿಗಳು, ಲೋಡ್ ಬ್ಯಾಲೆನ್ಸರ್‌ಗಳು ಮತ್ತು ಲಾಗ್‌ಗಳು ಹೆಡರ್ ಮೌಲ್ಯಗಳನ್ನು ನೋಡಬಹುದು. ಎಂದಿಗೂ
> ಪಾಸ್‌ವರ್ಡ್, API ಕೀ, ಟೋಕನ್ ಅಥವಾ ವೈಯಕ್ತಿಕ ಮಾಹಿತಿಗೆ ಟಿಪ್ಪಣಿ ಸೇರಿಸಬೇಡಿ. ಸರ್ವರ್‌ಗಳು ಹೀಗೆ
> **ಮಾಡಬಾರದು ಎಂದು** ವಿಶೇಷಣ ಹೇಳುತ್ತದೆ.

ಗೇಟ್‌ವೇ ತಾನು ಗುರುತಿಸದ `Mcp-Param-*` ಹೆಡರ್ ಅನ್ನೂ ಫಾರ್ವರ್ಡ್ ಮಾಡುತ್ತದೆ;
ವಿಶೇಷಣವು ಇದನ್ನೇ ಅಗತ್ಯಪಡಿಸುತ್ತದೆ. ಆದರೆ ಆ ಹೆಡರ್ ನೀತಿ ನಿರ್ಧಾರವನ್ನು ಎಂದಿಗೂ ಬದಲಾಯಿಸುವುದಿಲ್ಲ.

## ಮೊದಲು ದೃಢೀಕರಿಸಿ, ನಂತರ ಬಾಡಿಯ ಆಧಾರದಲ್ಲಿ ಅನುಮತಿ ನೀಡಿ

ಗೇಟ್‌ವೇ ಎರಡು ಪ್ರತ್ಯೇಕ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸುತ್ತದೆ; ಪ್ರತಿಯೊಂದು ವೈಫಲ್ಯಕ್ಕೂ
ಪ್ರತ್ಯೇಕ ಪರೀಕ್ಷೆ ಇದೆ.

**ದೃಢೀಕರಣವು** "ಯಾರು ಕರೆ ಮಾಡುತ್ತಿದ್ದಾರೆ?" ಎಂಬ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸುತ್ತದೆ. ಗೇಟ್‌ವೇ
ಸಹಿ, `iss`, `aud`ಮತ್ತು `exp`ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಬೇರೆ ಇಶ್ಯೂಯರ್‌ನ ಟೋಕನ್ ವಿಫಲವಾಗುತ್ತದೆ;
ಅದು ಪ್ರತಿಯೊಂದು ಸ್ಕೋಪ್ ಹೊಂದಿದ್ದರೂ ಸಹ. ಬೇರೆ ಸಂಪನ್ಮೂಲಕ್ಕಾಗಿ ಮುದ್ರಿಸಿದ ಟೋಕನ್ ಕೂಡ ವಿಫಲವಾಗುತ್ತದೆ,
ಏಕೆಂದರೆ ಆಡಿಯನ್ಸ್ ಈ ಗೇಟ್‌ವೇಯ URL ಆಗಿರಬೇಕು. ಎರಡೂ 401 ಪಡೆಯುತ್ತವೆ `invalid_token`.
ಟೋಕನ್ ಇಲ್ಲದ ವಿನಂತಿಗೆ ದೋಷ ಕೋಡ್ ಇಲ್ಲದ 401, ಜೊತೆಗೆ `scope` ಮತ್ತು
`resource_metadata` ಹಿಂತಿರುಗುತ್ತದೆ; ಇದರಿಂದ ಕ್ಲೈಂಟ್ ಎಲ್ಲಿ ಪ್ರಾರಂಭಿಸಬೇಕೆಂದು ತಿಳಿಯುತ್ತದೆ:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**ಅನುಮತಿ ನೀಡುವಿಕೆ** "ಈ ಕರೆ ಮಾಡುವವರು ಬಾಡಿ ಕೇಳುವುದನ್ನು ಮಾಡಬಹುದೇ?" ಎಂಬ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸುತ್ತದೆ. ಗೇಟ್‌ವೇ
ಟೂಲ್ ಹೆಸರನ್ನು ಬಾಡಿಯಿಂದ ಓದುತ್ತದೆ (ಹೆಡರ್‌ಗಳು ಅದಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ ಎಂದು ಖಚಿತಪಡಿಸಿದ ನಂತರ) ಮತ್ತು
ಅಗತ್ಯವಿರುವ ಸ್ಕೋಪ್ ಅನ್ನು ಹುಡುಕುತ್ತದೆ. `slots:admin` ಸೂಚಿಸುವುದು `slots:book`, ಏಕೆಂದರೆ
ಸರ್ವರ್‌ಗಳು ಸ್ಕೋಪ್ ಶ್ರೇಣಿಗಳನ್ನು ಪರಿಗಣಿಸಬೇಕು. ಅಗತ್ಯವಿರುವ ಸ್ಕೋಪ್ ಇಲ್ಲದಿದ್ದರೆ, ಕಾರ್ಯಾಚರಣೆಗೆ ಬೇಕಾದ
ಪ್ರತಿಯೊಂದು ಸ್ಕೋಪ್‌ನ್ನೂ ಪಟ್ಟಿ ಮಾಡುವ ಒಂದೇ ಚಾಲೆಂಜ್ ಬರುತ್ತದೆ:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

ಪ್ರೊಜೆಕ್ಟ್ ಮಾಡಿದ ಹೆಡರ್‌ಗಳು ಎಂದಿಗೂ ಅನುಮತಿ ನೀಡುವುದಿಲ್ಲ. ಹೆಡರ್‌ಗಳು
`get_forecast` ಎಂದು ಹೆಸರಿಸುವಾಗ ಬಾಡಿ `book_slot` ಎಂದು ಕರೆ ಮಾಡುವ ವಿನಂತಿಯು ಸ್ಕೋಪ್
ತರ್ಕ ನಡೆಯುವ ಮೊದಲೇ ಹೆಡರ್ ಪರಿಶೀಲನೆಯಲ್ಲಿ ವಿಫಲವಾಗುತ್ತದೆ. ಕರೆ ಮಾಡುವವರ ಗುರುತು ಟೋಕನ್‌ನ `sub`
ಕ್ಲೇಮ್‌ನಿಂದ ಮಾತ್ರ ಬರುತ್ತದೆ. ಗೇಟ್‌ವೇ `clientInfo` ಅನ್ನು ನಿರ್ಲಕ್ಷಿಸಿ, ಅನುಮತಿಪಟ್ಟಿಯಲ್ಲಿರುವ
ಹೆಡರ್‌ಗಳನ್ನು ಮಾತ್ರ ಫಾರ್ವರ್ಡ್ ಮಾಡುತ್ತದೆ; ಆದ್ದರಿಂದ `X-User: admin` ನಂತಹ ಹೆಡರ್ ಸರ್ವರ್‌ಗೆ ತಲುಪುವುದಿಲ್ಲ.

MCP ಸರ್ವರ್ ಅದೇ ಟೋಕನ್ ಅನ್ನು ಮರುದೃಢೀಕರಿಸಿ ಸ್ಕೋಪ್‌ಗಳನ್ನು ಮರುಪರಿಶೀಲಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ವಿನಂತಿ
ಗೇಟ್‌ವೇಯನ್ನು ತಪ್ಪಿಸಿದರೂ, ಟೋಕನ್ ಅನುಮತಿಸುವುದಕ್ಕಿಂತ ಹೆಚ್ಚಿನದನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ. ಸರ್ವರ್
ಪ್ರೊವೈಡರ್‌ಗೆ ಕರೆ ಮಾಡಿದಾಗ, ಅದು ಬಳಕೆದಾರರ ಟೋಕನ್ ಅನ್ನು ಎಂದಿಗೂ ಬಳಸದೆ ತನ್ನದೇ ರುಜುವಾತನ್ನು ಬಳಸುತ್ತದೆ.

## ಸ್ಕೋಪ್ ಇಲ್ಲದಿದ್ದಾಗ ಹೆಚ್ಚುವರಿ ಅನುಮತಿ ಪಡೆಯಿರಿ

ಹೋಸ್ಟ್‌ಗೆ `403 insufficient_scope`ಬಂದಾಗ, ಅದು:

1. ಇಂದ `scope` ಅನ್ನು ಚಾಲೆಂಜ್‌ನಿಂದ ಓದುತ್ತದೆ.
2. ಮೊದಲು ಕೇಳಿದ್ದ ಸ್ಕೋಪ್‌ಗಳು ಮತ್ತು ಚಾಲೆಂಜ್‌ನಲ್ಲಿರುವ ಸ್ಕೋಪ್‌ಗಳ ಒಕ್ಕೂಟವನ್ನು
   ಕೋರುತ್ತದೆ. Python ನಲ್ಲಿ, `union_scopes()` ಇಂದಿನ `mcp.client.auth.utils` ಇದನ್ನು ಮಾಡುತ್ತದೆ.
3. ಸಮ್ಮತಿ ಪ್ರಕ್ರಿಯೆ ನಡೆಸುತ್ತದೆ. ಲ್ಯಾಬ್ ಇಶ್ಯೂಯರ್ ಪರೀಕ್ಷೆಯು ಅನುಮೋದಿಸಲು, ನಿರಾಕರಿಸಲು ಅಥವಾ ಕೆಲವು ಸ್ಕೋಪ್‌ಗಳನ್ನು ಮಾತ್ರ ನೀಡಲು ಹೊಂದಿಸಬಹುದಾದ ಸಮ್ಮತಿ ಕಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಕರೆ ಮಾಡುತ್ತದೆ.
   ಸಮ್ಮತಿ ಪ್ರಕ್ರಿಯೆ ನಡೆಸುತ್ತದೆ. ಲ್ಯಾಬ್ ಇಶ್ಯೂಯರ್ ಪರೀಕ್ಷೆಯು ಅನುಮೋದಿಸಲು, ನಿರಾಕರಿಸಲು ಅಥವಾ ಕೆಲವು ಸ್ಕೋಪ್‌ಗಳನ್ನು ಮಾತ್ರ ನೀಡಲು ಹೊಂದಿಸಬಹುದಾದ ಸಮ್ಮತಿ ಕಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಕರೆ ಮಾಡುತ್ತದೆ.
4. ಪರಿಶೀಲಿಸುತ್ತದೆ `iss` ಅಧಿಕಾರೀಕರಣ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿರುವುದನ್ನು ದಾಖಲಾದ issuer ಜೊತೆ
   ಕೋಡ್ ಅನ್ನು ವಿನಿಮಯ ಮಾಡುವ ಮೊದಲು (RFC 9207).
5. ಹೊಸ token ಮತ್ತು ಹೊಸ request ID ಬಳಸಿ ಮೂಲ request ಅನ್ನು ಒಮ್ಮೆ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ.

ಕ್ಲೈಂಟ್ ಪ್ರತಿ server ಮತ್ತು operationಗೆ ಒಂದು step-upಗೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ. ಬಳಕೆದಾರರು
ನಿರಾಕರಿಸಿದರೆ, ಕ್ಲೈಂಟ್ `StepUpDeclined`ಎಂಬುದನ್ನು ಎತ್ತುತ್ತದೆ, ತನ್ನ ಈಗಿನ token ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ ಮತ್ತು
ಆ operationಗಾಗಿ ಮತ್ತೆ ಕೇಳುವುದಿಲ್ಲ. ಹಳೆಯ token ಈಗಾಗಲೇ ಅನುಮತಿಸಿದ್ದ ಕರೆಗಳು
ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಲೇ ಇರುತ್ತವೆ. issuer ಕೆಲವು scopes ಮಾತ್ರ ನೀಡಿದರೆ, ಮರುಪ್ರಯತ್ನವೂ
ಮತ್ತೆ ವಿಫಲವಾಗುತ್ತದೆ ಮತ್ತು ಕ್ಲೈಂಟ್ ಲೂಪ್ ಆಗುವುದನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ.

> [!NOTE]
> ಲ್ಯಾಬ್ issuerನಲ್ಲಿ browser redirect, PKCE, discovery ಅಥವಾ client
> ನೋಂದಣಿ ಇಲ್ಲ. ಇದು consent, scopes union, `iss`ಮತ್ತು retry ತರ್ಕವನ್ನು ಮಾತ್ರ ತೋರಿಸುತ್ತದೆ. ಬಳಸಿ
> ಪೂರ್ಣ [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> authorization code flowಗಾಗಿ ಅಥವಾ ನಿಜವಾದ identity provider ಬಳಸಿ.

## MCP hopಗಳಾದ್ಯಂತ trace ಅನ್ನು ಸಾಗಿಸಿ

host, requestನ `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

ಪ್ರತಿ hop ಒಂದೇ trace ID ಮತ್ತು ಹೊಸ span ID ಹೊಂದಿರುವ child span ಅನ್ನು ಆರಂಭಿಸುತ್ತದೆ:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway ಮತ್ತು server spans ಸಹೋದರ spans ಆಗಿವೆ, ಏಕೆಂದರೆ gateway
bodyಯನ್ನು ಬದಲಾಯಿಸದೆ ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ `_meta.traceparent` ಇನ್ನೂ host span ಅನ್ನು ಸೂಚಿಸುತ್ತದೆ. gateway ಅನ್ನು
serverನ parent ಆಗಿಸಲು, ಅದು ತಾನೇ
ಪರಿಶೀಲಿಸಿದ bodyಯನ್ನು ಮರುಬರೆಯಬೇಕಾಗುತ್ತದೆ.

provider hopನಲ್ಲಿ server, trace ಅನ್ನು ಪ್ರಮಾಣಿತ HTTP headersನಲ್ಲಿ ಕಳುಹಿಸುತ್ತದೆ. ಅದು
ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುವುದು `tracestate` ಅದನ್ನು `traceparent` ಪಾರ್ಸ್ ಮಾಡಿದಾಗ ಮಾತ್ರ; ಜೊತೆಗೆ ಅದು
ಅನುಮತಿಪಟ್ಟ baggage keysಗಳನ್ನು ಮಾತ್ರ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ. semicolonಗಳಿಂದ ಬೇರ್ಪಡಿಸಿದ member propertiesಗಳನ್ನು ಅದು ತೆಗೆದುಹಾಕುತ್ತದೆ,
ಏಕೆಂದರೆ key allowlist ಆ propertiesಗಳಿಗೆ ಅನುಮತಿ ನೀಡುವುದಿಲ್ಲ. ಇದರಿಂದ
`user.email` ಪ್ರತ್ಯೇಕ member ಆಗಿಯೂ, `tenant`ನಲ್ಲಿನ property ಆಗಿಯೂ ಇರುವುದನ್ನು ತೆಗೆದುಹಾಕಲಾಗುತ್ತದೆ. ತಪ್ಪಾಗಿ ರೂಪುಗೊಂಡ
`traceparent` ಕರೆ ವಿಫಲಗೊಳಿಸುವುದಿಲ್ಲ. server ಹೊಸ trace ಅನ್ನು ಆರಂಭಿಸಿ
`tracestate`ಅನ್ನು ಕೈಬಿಡುತ್ತದೆ; W3C Trace Context ಇದನ್ನೇ ಅಗತ್ಯಪಡಿಸುತ್ತದೆ.

## ಪ್ರತಿಕ್ರಿಯೆ ಕಳೆದುಹೋದಾಗ ಎರಡನೇ side effect ಇಲ್ಲದೆ ಮರುಪ್ರಯತ್ನಿಸಿ

2026-07-28ರಂದು, ಮುರಿದ response stream ಚಾಲ್ತಿಯಲ್ಲಿದ್ದ request ಅನ್ನು ಕಳೆದುಕೊಳ್ಳುತ್ತದೆ. ಅಲ್ಲಿ
ಮರು `Last-Event-ID` ಚಲಾವಣೆ ಇಲ್ಲ. ಕ್ಲೈಂಟ್ ಹೊಸ
request IDಯೊಂದಿಗೆ request ಅನ್ನು ಮತ್ತೆ ಕಳುಹಿಸಬೇಕು; ಆದ್ದರಿಂದ ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಮರುಪ್ರಯತ್ನವನ್ನು ಸುರಕ್ಷಿತಗೊಳಿಸಬೇಕು.

ಪರೀಕ್ಷಾ gateway ಒಂದು `book_slot` ಕರೆ ಅನ್ನು ಮುಂದಕ್ಕೆ ಕಳುಹಿಸಿ, booking ಅನ್ನು commit ಮಾಡಲು ಬಿಡುತ್ತದೆ;
ನಂತರ ಖಾಲಿ event stream ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್‌ಗೆ ಪ್ರತಿಕ್ರಿಯೆ ಕಾಣಿಸುವುದಿಲ್ಲ ಮತ್ತು ಅದು
`ResponseLost`ಎತ್ತುತ್ತದೆ. ಬಳಿಕ ಅದೇ arguments, ಅದೇ
`operation_key`ಸೇರಿದಂತೆ, ಹೊಸ JSON-RPC ID ಅಡಿಯಲ್ಲಿ ಕಳುಹಿಸುತ್ತದೆ. booking store ಅನ್ನು caller
ಮತ್ತು operation key ಆಧರಿಸಿ ಗುರುತಿಸಲಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಅದು ಮತ್ತೆ booking ಮಾಡುವ ಬದಲು `replayed: true`
ಮೊದಲ booking ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಹೊಸ key ಬಳಸಿದರೆ ಎರಡು ಬಾರಿ booking ಆಗುವುದನ್ನು ಹೊಂದಾಣಿಕೆಯ ಪರೀಕ್ಷೆ ತೋರಿಸುತ್ತದೆ; ಬೇರೆ arguments ಜೊತೆ ಅದೇ key ಬಳಸಿದರೆ ವಿಫಲವಾಗುವುದನ್ನು ಮತ್ತೊಂದು ಪರೀಕ್ಷೆ ತೋರಿಸುತ್ತದೆ.
ಅದನ್ನು ತೋರಿಸುತ್ತದೆ.

> [!TIP]
> ಪ್ರತಿ ಬಳಕೆದಾರ ಉದ್ದೇಶಕ್ಕಾಗಿ, ಮೊದಲ
> ಪ್ರಯತ್ನಕ್ಕೂ ಮುನ್ನ operation key ಅನ್ನು ಒಮ್ಮೆ ರಚಿಸಿ; ಆ ಉದ್ದೇಶದ ಪ್ರತಿಯೊಂದು ಮರುಪ್ರಯತ್ನದಲ್ಲೂ ಅದನ್ನೇ ಬಳಸಿ.

## ನಿಯಮಾತ್ಮಕ ಅವಶ್ಯಕತೆಗಳು ಮತ್ತು ಲ್ಯಾಬ್ ಅಭ್ಯಾಸ

| ನಿಯಮ | ಮಟ್ಟ | ಮೂಲ | ಲ್ಯಾಬ್ ಸಾಕ್ಷ್ಯ |
| --- | --- | --- | --- |
| ಪ್ರತಿ requestನಲ್ಲೂ `Mcp-Method` ಕಳುಹಿಸಿ; ಮತ್ತು `Mcp-Name` ನಲ್ಲಿ `tools/call`, `resources/read`ಕಳುಹಿಸಿ; ಹಾಗೆಯೇ `prompts/get` | ಕಡ್ಡಾಯ | [ಪ್ರಮಾಣಿತ request headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routing ಪರೀಕ್ಷೆಗಳು |
| ಕಾಣೆಯಾದ ಅಥವಾ ಹೊಂದಿಕೆಯಾಗದ routing header ಅನ್ನು 400 ಮತ್ತು `-32020` | ಕಡ್ಡಾಯ | [Server ಪರಿಶೀಲನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routing ಪರೀಕ್ಷೆಗಳು |
| ಪ್ರತಿಬಿಂಬಿತ headersಗಳನ್ನು ಅವಲಂಬಿಸುವ ಮಧ್ಯವರ್ತಿ, ಇಲ್ಲದಿರುವ ಅಥವಾ ಹಳೆಯ version ಅನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ | ಮಾಡಬೇಕು | [Server ಪರಿಶೀಲನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Version ಪರೀಕ್ಷೆಗಳು |
| Servers, parametersಗೆ annotations ಸೇರಿಸಬಹುದು; clients ಅವುಗಳನ್ನು ಪ್ರತಿಬಿಂಬಿಸಿ, ಅಮಾನ್ಯ annotations ಇರುವ toolsಗಳನ್ನು ಕೈಬಿಡುತ್ತವೆ | ಮಾಡಬಹುದು / ಕಡ್ಡಾಯ | [Tool parametersನಿಂದ ಬಂದ custom headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` ಪರೀಕ್ಷೆಗಳು |
| ಸೂಕ್ಷ್ಮ parametersಗೆ annotation ಸೇರಿಸಬೇಡಿ | ಮಾಡಬಾರದು | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` ಮಾತ್ರ annotation ಹೊಂದಿರುವ ಮೌಲ್ಯವಾಗಿದೆ |
| Header ಮೌಲ್ಯಗಳನ್ನು body ಜೊತೆ ಪರಿಶೀಲಿಸಿ; ಗುರುತಿಸಲಾಗದ `Mcp-Param-*` headersಗಳನ್ನು | ಕಡ್ಡಾಯ | [Custom headers ಕುರಿತ server ವರ್ತನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` ಪರೀಕ್ಷೆಗಳು |
| header ಅನ್ನು `Origin` ಪರಿಶೀಲಿಸಿ; ಅಮಾನ್ಯವಾಗಿದ್ದರೆ 403 ನೀಡಿ ತಿರಸ್ಕರಿಸಿ | ಕಡ್ಡಾಯ | [ಭದ್ರತೆ ಮತ್ತು endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin ಪರೀಕ್ಷೆ |
| Token audience ಅನ್ನು ಪರಿಶೀಲಿಸಿ; ಅಮಾನ್ಯ ಅಥವಾ ಅವಧಿ ಮೀರಿದ tokenಗೆ 401 ಹಿಂತಿರುಗಿಸಿ | ಕಡ್ಡಾಯ | [Token ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Authentication ಪರೀಕ್ಷೆಗಳು |
| ಕ್ಲೈಂಟ್‌ನ token ಅನ್ನು upstream APIಗೆ ರವಾನಿಸಬೇಡಿ | ಮಾಡಬಾರದು | [ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Provider credential ಪರೀಕ್ಷೆ |
| 403 ಜೊತೆಗೆ `insufficient_scope`, `scope`ಮತ್ತು `resource_metadata`ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ scopesಗಳನ್ನು ಒಂದೇ challengeನಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಿ ಹಿಂತಿರುಗಿಸಿ | ಮಾಡಬೇಕು | [ಚಾಲನೆಯಲ್ಲಿನ insufficient scope ದೋಷಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scope ಪರೀಕ್ಷೆಗಳು |
| Scope ಕ್ರಮಾನುಗತಗಳನ್ನು ಪರಿಗಣಿಸಿ | ಕಡ್ಡಾಯ | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` ಪರೀಕ್ಷೆ |
| Scopesಗಳ union ಅನ್ನು ಕೇಳಿ, ಗರಿಷ್ಠ ಕೆಲವು ಬಾರಿ ಮಾತ್ರ ಮರುಪ್ರಯತ್ನಿಸಿ ಮತ್ತು ಪ್ರಯತ್ನಗಳನ್ನು ದಾಖಲಿಸಿ | ಮಾಡಬೇಕು | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Step-up ಪರೀಕ್ಷೆಗಳು |
| ಇದ್ದರೆ `iss` ಕೋಡ್ ವಿನಿಮಯಿಸುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ | ಕಡ್ಡಾಯ | [Authorization ಪ್ರತಿಕ್ರಿಯೆ ಪರಿಶೀಲನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 ಪರೀಕ್ಷೆಗಳು |
| ಇದ್ದಾಗ, `traceparent`, `tracestate`ಮತ್ತು `baggage` W3C ಸ್ವರೂಪಗಳನ್ನು ಅನುಸರಿಸಿ | ಕಡ್ಡಾಯ | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Trace ಪರೀಕ್ಷೆಗಳು |
| ಮುರಿದ streamನಿಂದ request ಅನ್ನು ಹೊಸ request IDಯೊಂದಿಗೆ ಮರುಕಳುಹಿಸಿ | ಕಡ್ಡಾಯ | [ಬದಲಾವಣೆಗಳ ಪಟ್ಟಿ, ಅಂಶ 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆ ಪರೀಕ್ಷೆಗಳು |
| ಅಜ್ಞಾತ toolsಗಳನ್ನು ನಿರಾಕರಿಸಿ, ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುವ headersಗಳನ್ನು allowlist ಮಾಡಿ, baggage ಅನ್ನು ಫಿಲ್ಟರ್ ಮಾಡಿ, operation key ಬಳಸಿ | ಅಭ್ಯಾಸ | ಈ ಲ್ಯಾಬ್ | ಎಲ್ಲಾ ಪರೀಕ್ಷಾ ಗುಂಪುಗಳು |

## ಪರಿಶೀಲನೆಗಳನ್ನು Azure API Managementಗೆ ಹೊಂದಿಸಿ (ಐಚ್ಛಿಕ)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) ಅದೇ ಪರಿಶೀಲನೆಗಳನ್ನು Azure API
Management policy ಆಗಿ ರೂಪರೇಖೆ ನೀಡುತ್ತದೆ; ಇದನ್ನು ಅನುಸರಿಸಿ
[APIM ಗಡಿಯನ್ನು ಸಂರಚಿಸಿ](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
ಇದು ಬಳಸುತ್ತದೆ `validate-jwt` authenticationಗಾಗಿ, bodyಯನ್ನು ಪಾರ್ಸ್ ಮಾಡಲು
`preserveContent: true`ಬಳಸುತ್ತದೆ; ಹೋಲಿಸುತ್ತದೆ `Mcp-Method`, `Mcp-Name`ಮತ್ತು
`Mcp-Param-Region` body ಜೊತೆ, ಪರಿಶೀಲಿತ tokenನ scopesಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ ಮತ್ತು
ಬಳಸಿ request ಅನ್ನು ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುತ್ತದೆ. `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` ಪರೀಕ್ಷಿಸದ ಐಚ್ಛಿಕ ಆಯ್ಕೆಯಾಗಿದೆ. ಇದನ್ನು deploy ಮಾಡಿಲ್ಲ ಅಥವಾ ಚಲಾಯಿಸಿಲ್ಲ. ಅವಲಂಬಿಸುವ ಮೊದಲು
> ಇದನ್ನು production ಅಲ್ಲದ API Management instanceನಲ್ಲಿ ಪರೀಕ್ಷಿಸಿ. ಇಲ್ಲಿ Python ಮತ್ತು TypeScript ಪರೀಕ್ಷೆಗಳು
> ಉಲ್ಲೇಖಿತ ವರ್ತನೆಯನ್ನು ತೋರಿಸುತ್ತವೆ.

## ನೀವು ಗಮನಿಸುವ SDK ವ್ಯತ್ಯಾಸಗಳು

- **ಅಮಾನ್ಯ annotations:** Python, `InvalidSignature` ನೋಂದಾಯಿಸುವಾಗ ದೋಷ ಎತ್ತುತ್ತದೆ
  ಆ tool ಅನ್ನು. TypeScript 2.4.0 ಎಚ್ಚರಿಕೆ ದಾಖಲಿಸಿ, ಆದರೂ ಅದನ್ನು ನೋಂದಾಯಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ
  TypeScript ಪರೀಕ್ಷೆಯು gatewayನದೇ annotation scanner ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.
- **Routing ಪರಿಶೀಲನೆಗಳು:** Pythonನ `classify_inbound_request()` ಪರಿಶೀಲಿಸುತ್ತದೆ `Mcp-Name`.
  TypeScript SDK ತನ್ನ presence ಮತ್ತು name ಪರಿಶೀಲನೆಗಳನ್ನು ಆಂತರಿಕವಾಗಿಯೇ ಇಡುತ್ತದೆ; ಆದ್ದರಿಂದ
  `src/gateway.ts` ಅವುಗಳನ್ನು ತಾನೇ ನಿರ್ವಹಿಸುತ್ತದೆ.
- **Token ಇಲ್ಲದಿರುವಾಗಿನ challenge:** token ಇಲ್ಲದಿದ್ದಾಗ ಎರಡೂ ಲ್ಯಾಬ್ gateways ಯಾವುದೇ error code ಕಳುಹಿಸುವುದಿಲ್ಲ; RFC 6750 ವಿಭಾಗ 3.1 ಶಿಫಾರಸು ಮಾಡುವುದೂ ಇದೇ. TypeScript SDKನ
  ಸ್ವಂತ
  ಇದನ್ನು `requireBearerAuth` ಸೇರಿಸುತ್ತದೆ `invalid_token`.
- **ಟೊಪಾಲಜಿ:** Python, gateway, server ಮತ್ತು provider ಅನ್ನು ಮೂರು
  loopback listeners ಆಗಿ ಚಲಾಯಿಸುತ್ತದೆ. TypeScript, loopbackನಲ್ಲಿ gatewayಯನ್ನು ಮಾತ್ರ ಚಲಾಯಿಸಿ
  server ಮತ್ತು provider ಅನ್ನು process ಒಳಗೇ ಕರೆಮಾಡುತ್ತದೆ.

## ವರ್ತನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

Pythonನಲ್ಲಿ 44 ಪರೀಕ್ಷೆಗಳಿವೆ; ಅವು `test_gateway.py`ನಲ್ಲಿವೆ. TypeScriptನಲ್ಲಿ 27 ಪರೀಕ್ಷೆಗಳಿದ್ದು, ಅವು
`test/gateway.test.ts`ನಲ್ಲಿವೆ. ಅವು offline ಆಗಿದ್ದು, ತಾತ್ಕಾಲಿಕ loopback portsಗಳನ್ನು ಬಳಸುತ್ತವೆ.

| ಮಾನದಂಡ | Python ಪರೀಕ್ಷೆ | TypeScript ಪರೀಕ್ಷೆ |
| --- | --- | --- |
| ಮಾನ್ಯ requestನಲ್ಲಿ `Mcp-Name` ಇಲ್ಲದಿದ್ದರೂ ಯಶಸ್ವಿಯಾಗುತ್ತದೆ | `test_tools_list_without_mcp_name_passes` | "Mcp-Name ಇಲ್ಲದೆಯೂ tools/ಪಟ್ಟಿ ಯಶಸ್ವಿಯಾಗುತ್ತದೆ" |
| `Mcp-Name` ಇದು `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | ನಲ್ಲಿ URI ಆಗಿದೆ |
| ಇಲ್ಲದ ಅಥವಾ ಹೊಂದಿಕೆಯಾಗದ `Mcp-Method` ಗೆ 400 ಬರುತ್ತದೆ ಮತ್ತು `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method ಇಲ್ಲದಿದ್ದರೆ 400 ಮತ್ತು -32020 ನೀಡಿ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ", "bodyಗೆ ಹೊಂದಿಕೆಯಾಗದ Mcp-Method ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ" |
| ಇಲ್ಲದ ಅಥವಾ ಹೊಂದಿಕೆಯಾಗದ `Mcp-Name` ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುವುದಿಲ್ಲ | `test_missing_mcp_name_on_tools_call_rejected` | "bodyಗೆ ಹೊಂದಿಕೆಯಾಗದ Mcp-Name ಅನ್ನು ತಿರಸ್ಕರಿಸಿ ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುವುದಿಲ್ಲ", "Mcp-Name ಇಲ್ಲದ tools/ಕರೆ ಅನ್ನು ತಿರಸ್ಕರಿಸಿ ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುವುದಿಲ್ಲ" |
| Protocol version ಅನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "protocol version ಇಲ್ಲದಿದ್ದರೆ -32020; ಹಳೆಯದಾದರೆ -32022" |
| ಪುನರಾವರ್ತಿತ headers, `Origin`ಮತ್ತು GET ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "ಪುನರಾವರ್ತಿತ routing header ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ" |
| ಮಾನ್ಯ `Mcp-Param-Region` annotation ಅನ್ನು ಪ್ರತಿಬಿಂಬಿಸಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "ಪಟ್ಟಿಯಲ್ಲಿರುವ schemaಗೆ x-mcp-header ಇದೆ ಮತ್ತು SDK client ಅದನ್ನು ಪ್ರತಿಬಿಂಬಿಸುತ್ತದೆ" |
| ಅಮಾನ್ಯ annotation ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "ಮಾನ್ಯ ಮತ್ತು ಅಮಾನ್ಯ x-mcp-header annotations" |
| Header/body ಹೊಂದಿಕೆಯಾಗದಿರುವುದು ಅಥವಾ ಇಲ್ಲದಿರುವ `Mcp-Param` header ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "bodyಗೆ ಹೊಂದಿಕೆಯಾಗದ Region header ಅನ್ನು ತಿರಸ್ಕರಿಸಿ ಮುಂದಕ್ಕೆ ಕಳುಹಿಸುವುದಿಲ್ಲ", "Region header ಇಲ್ಲದಿದ್ದರೆ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ" |
| ಗುರುತಿಸಲಾಗದ `Mcp-Param` header ಅನ್ನು ಮುಂದಕ್ಕೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ; ಆದರೆ ಅದು ಯಾವುದೇ ಅನುಮತಿ ನೀಡುವುದಿಲ್ಲ | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | ಪೋರ್ಟ್ ಮಾಡಿಲ್ಲ |
| Authentication: token, issuer, audience, expiry ಅಥವಾ signature ಇಲ್ಲದಿರುವುದು | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "token ಇಲ್ಲದಿದ್ದರೆ resource metadata ಜೊತೆಗೆ 401 ಬರುತ್ತದೆ; error code ಇರುವುದಿಲ್ಲ", "ಎಲ್ಲಾ scopes ಇದ್ದರೂ ತಪ್ಪು issuerನ tokenಗೆ 401 ಬರುತ್ತದೆ", "ಬೇರೆ resourceಗಾಗಿ ಇರುವ tokenಗೆ 401 ಬರುತ್ತದೆ", "ಅವಧಿ ಮೀರಿದ tokenಗೆ 401 ಬರುತ್ತದೆ" |
| Authorization: scopes; issuerನಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿ ಇರಿಸಲಾಗುತ್ತದೆ | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "scope ಇಲ್ಲದಿದ್ದರೆ 403 ಬರುತ್ತದೆ insufficient_scope ಮತ್ತು ಕೇಳಬೇಕಾದ scope ಅನ್ನು ಸೂಚಿಸುತ್ತದೆ" |
| ಪ್ರಕ್ಷೇಪಿತ headers ಮತ್ತು `clientInfo` ಅನುಮತಿ ನೀಡುವುದಿಲ್ಲ | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "ಪ್ರಕ್ಷೇಪಿತ headers ಅನುಮತಿ ನೀಡುವುದಿಲ್ಲ: headers ಒಂದು ಅನುಮತಿಸಲಾದ tool ಅನ್ನು ಹೆಸರಿಸುತ್ತವೆ; body ಮತ್ತೊಂದನ್ನು ಹೆಸರಿಸುತ್ತದೆ", "ಗುರುತು tokenನಿಂದ ಬರುತ್ತದೆ; clientInfo ಅಥವಾ headerನಿಂದಲ್ಲ" |
| Server scopesಗಳನ್ನು ಮರುಪರಿಶೀಲಿಸುತ್ತದೆ | `test_server_rechecks_scope_when_gateway_bypassed` | "gateway ಅನ್ನು ಬದಿಗಿಟ್ಟುಹೋದಾಗ server scopesಗಳನ್ನು ಮರುಪರಿಶೀಲಿಸುತ್ತದೆ" |
| Step-up: challenge, consent, union, ಒಂದು retry | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, consent, scopesಗಳ union ಮತ್ತು ಒಂದು retry" |
| Step-up ನಿರಾಕರಣೆಯಾದರೂ ಈಗಿನ ಪ್ರವೇಶ ಉಳಿಯುತ್ತದೆ; ಲೂಪ್ ಆಗುವುದಿಲ್ಲ | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "ನಿರಾಕರಣೆಯಾದರೂ ಈಗಿನ ಪ್ರವೇಶ ಉಳಿಯುತ್ತದೆ; ಲೂಪ್ ಆಗುವುದಿಲ್ಲ" |
| Step-up ಮರುಪ್ರಯತ್ನಗಳಿಗೆ ಮಿತಿ ಇದೆ | `test_step_up_bounded_when_issuer_grants_subset` | "issuer subset ಮಾತ್ರ ನೀಡಿದಾಗ ಮರುಪ್ರಯತ್ನಗಳಿಗೆ ಮಿತಿ ಇರುತ್ತದೆ" |
| RFC 9207 `iss` code exchangeಗೂ ಮೊದಲು ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: ತಪ್ಪಾದ ಅಥವಾ ಇಲ್ಲದ iss ಇದ್ದರೆ token ವಿನಿಮಯಕ್ಕೂ ಮೊದಲು ನಿಲ್ಲಿಸಲಾಗುತ್ತದೆ" |
| ಒಂದೇ trace ID ಮತ್ತು providerಗೆ ಸರಿಯಾದ parent links | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "ಒಂದೇ trace ID, ಹೊಸ span IDs, tracestate ಉಳಿಸಲಾಗಿದೆ, ಸೂಕ್ಷ್ಮ baggage ಕೈಬಿಡಲಾಗಿದೆ" |
| `tracestate` ಉಳಿಸಲಾಗಿದೆ; ಸೂಕ್ಷ್ಮ baggage ಕೈಬಿಡಲಾಗಿದೆ; user token ಮುಂದಕ್ಕೆ ಕಳುಹಿಸಲಾಗಿಲ್ಲ | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "ಒಂದೇ trace ID, ಹೊಸ span IDs, tracestate ಉಳಿಸಲಾಗಿದೆ, ಸೂಕ್ಷ್ಮ baggage ಕೈಬಿಡಲಾಗಿದೆ" |
| ತಪ್ಪಾಗಿ ರೂಪುಗೊಂಡ `traceparent` ಹೊಸ trace ಅನ್ನು ಆರಂಭಿಸುತ್ತದೆ | `test_malformed_traceparent_starts_new_trace_not_rejected` | "ತಪ್ಪಾಗಿ ರೂಪುಗೊಂಡ traceparent ಕರೆ ವಿಫಲಗೊಳಿಸುವ ಬದಲು ಹೊಸ trace ಅನ್ನು ಆರಂಭಿಸುತ್ತದೆ" |
| ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆ: ಹೊಸ ID, ಅದೇ key, ಒಂದೇ side effect, ಯಾವುದೂ ಇಲ್ಲ `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "ಹೊಸ request ID, ಅದೇ operation key, ಒಂದೇ booking" |
| ಮರುಪ್ರಯತ್ನಗಳು ಉಳಿದಿಲ್ಲದಾಗ ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆಯು ಉಂಟುಮಾಡುತ್ತದೆ `ResponseLost` | `test_fresh_key_retry_would_double_book` | "ಮರುಪ್ರಯತ್ನಗಳು ಮುಗಿದಾಗ ಕಳೆದುಹೋದ ಪ್ರತಿಕ್ರಿಯೆಯು ResponseLost ಆಗಿ ಕಾಣಿಸಿಕೊಳ್ಳುತ್ತದೆ" |
| ಹೊಸ ಕೀ ಎರಡು ಬಾರಿ ಬುಕ್ ಮಾಡುತ್ತದೆ, ಮತ್ತು ಹೊಸ ವಾದಗಳೊಂದಿಗೆ ಮರುಬಳಸಿದ ಕೀ ವಿಫಲವಾಗುತ್ತದೆ | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | ಪೋರ್ಟ್ ಮಾಡಿಲ್ಲ |
| ದಾಖಲಿತ ಡೆಮೊ ಔಟ್‌ಪುಟ್ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ | `test_documented_demo_output` | ಅನ್ವಯಿಸುವುದಿಲ್ಲ |

## ಈ ಪ್ರಯೋಗಾಲಯವು ಒಳಗೊಳ್ಳದ ವಿಷಯಗಳು

- ನೈಜ ಗುರುತು ಪೂರೈಕೆದಾರ, ಬ್ರೌಸರ್ ಮರುನಿರ್ದೇಶನಗಳು, PKCE, ದೃಢೀಕರಣ ಸರ್ವರ್
  ಅನ್ವೇಷಣೆ, ಕ್ಲೈಂಟ್ ನೋಂದಣಿ ಮತ್ತು ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು.
- OpenTelemetry SDK ಮತ್ತು ಎಕ್ಸ್‌ಪೋರ್ಟರ್. ಪರೀಕ್ಷೆಗಳು ಸ್ಪ್ಯಾನ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಲು ಪ್ರಯೋಗಾಲಯವು ಅವುಗಳನ್ನು ಮೆಮೊರಿಯಲ್ಲಿ
  ದಾಖಲಿಸುತ್ತದೆ.
- ಗೇಟ್‌ವೇಯಲ್ಲಿ ಪ್ರತಿಕ್ರಿಯೆ ಕ್ಯಾಶಿಂಗ್. ಪ್ರತಿ ಫಲಿತಾಂಶದ `cacheScope` ಒಂದು
  ಹಂಚಿಕೆಯ ಮಧ್ಯವರ್ತಿಯು ಅದನ್ನು ಕ್ಯಾಶ್ ಮಾಡುವ ಮೊದಲು.
- Tasks ವಿಸ್ತರಣೆ, ದರ ಮಿತಿ ಮತ್ತು ಉತ್ಪಾದನಾ ಕೀ ನಿರ್ವಹಣೆ.

## ಮೂಲದ ಉಲ್ಲೇಖಗಳು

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
- ಈ ಪ್ರಯೋಗಾಲಯದ ಮಾದರಿಗಳು ಅನುಸರಿಸುತ್ತವೆ `02-Security/samples/cimd-dcr-auth` ಈ
  ರೆಪೊಸಿಟರಿಯಲ್ಲಿ, ಅದನ್ನು ಬದಲಾಯಿಸದೆ.
- [Streamable HTTP ಸಾರಿಗೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [ದೃಢೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  ಮತ್ತು [2026-07-28 ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), ಮತ್ತು
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

ಮರಳಿ ಹೋಗಿ [ಸುಧಾರಿತ ವಿಷಯಗಳ ಪಾಠಗಳು](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
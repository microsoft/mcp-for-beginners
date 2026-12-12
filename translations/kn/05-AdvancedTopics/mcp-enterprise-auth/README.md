# ಈ ಟೋಕನ್ ಅನ್ನು ಯಾರು ನೀಡಿದ್ದಾರೆ, ಮತ್ತು ಅದು ಯಾರಿಗಾಗಿ?

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿರುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಪ್ರತಿಯೊಂದು ಪ್ರವೇಶ ಟೋಕನ್ ಎರಡು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ: ಅದನ್ನು ಯಾರು ನೀಡಿದ್ದಾರೆ, ಮತ್ತು ಅದು ಯಾರಿಗಾಗಿ. ಇದರಲ್ಲಿ
ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ MCP ಸರ್ವರ್‌ಗಾಗಿ ಟೋಕನ್ ಪಡೆಯುವ ಮೂರು ವಿಧಾನಗಳನ್ನು ಸ್ಥಳೀಯ ಫಿಕ್ಚರ್‌ಗಳ ವಿರುದ್ಧ ಅಕ್ಕಪಕ್ಕದಲ್ಲೇ ನಡೆಸುತ್ತೀರಿ.
ನಂತರ ಪ್ರತಿ ಟೋಕನ್‌ನ ನೀಡಿದವರು (`iss`), ವಿಷಯ
(`sub`), ಮತ್ತು ಪ್ರೇಕ್ಷಕ (`aud`)ಏನೆಂಬುದನ್ನು ಓದುತ್ತೀರಿ; ಸರ್ವರ್‌ಗಳು ಟೋಕನ್‌ಗಳು ಆ ಪ್ರಶ್ನೆಗಳಲ್ಲಿ ಯಾವುದಕ್ಕೂ ತಪ್ಪಾಗಿ ಉತ್ತರಿಸಿದಾಗ ಅವನ್ನು ತಿರಸ್ಕರಿಸುವುದನ್ನು
ನೋಡುತ್ತೀರಿ.

ಕಚೇರಿ ಕಟ್ಟಡವನ್ನು ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ. ಒಂದು **ಸಂದರ್ಶಕರ ಗುರುತಿನ ಚೀಟಿ** ಬಳಕೆದಾರರ ನಿಯೋಜನೆ: ಸ್ವಾಗತ ಕಚೇರಿ
ಅತಿಥಿ ಸೈನ್ ಇನ್ ಮಾಡಿದ ನಂತರ, ಒಬ್ಬ ಅತಿಥಿಗೆ, ಒಂದು ಮಹಡಿಗೆ ಅದನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. ಒಂದು **ವಿತರಣಾ
ವಾಹನ ಪಾಸ್** ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳು: ಇದು ವಾಹನವನ್ನು ಒಳಗೆ ಬಿಡುತ್ತದೆ, ಆದರೆ ಅದರ ಹಿಂದೆ ಯಾರೂ ಇರುವುದಿಲ್ಲ
; ಆದ್ದರಿಂದ ಅದು ಯಾರ ಕಚೇರಿಯನ್ನೂ ತೆರೆಯಲಾರದು. ಒಂದು **ಉದ್ಯೋಗಿ ಗುರುತಿನ ಚೀಟಿ** ಮುಖ್ಯ
ಕಚೇರಿಯಿಂದ ನೀಡಲ್ಪಡುವುದು ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ದೃಢೀಕರಣ (EMA): ಮುಖ್ಯ ಕಚೇರಿ
ಉದ್ಯೋಗಿಯ ಪರವಾಗಿ ಭರವಸೆ ನೀಡುತ್ತದೆ, ಮತ್ತು ಸ್ಥಳೀಯ ಸ್ವಾಗತ ಕಚೇರಿ ಆ ಪತ್ರವನ್ನು ಮಹಡಿ ಪಾಸ್ ಆಗಿ ಬದಲಿಸುತ್ತದೆ. ಯಾರೂ
ಬಾಗಿಲನ್ನು ನೇರವಾಗಿ ತೆರೆಯಲು ಮುಖ್ಯ ಕಚೇರಿಯ ಪತ್ರವನ್ನು ಬಳಸುವುದಿಲ್ಲ.

ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ ಎರಡು ಸ್ಥಿರ ದೃಢೀಕರಣ ವಿಸ್ತರಣೆಗಳು, ಕ್ಲೈಂಟ್‌ಗಳು ಮೆಟಾಡೇಟಾವನ್ನು ಹೇಗೆ
ಹುಡುಕುತ್ತವೆ ಎಂಬುದರಲ್ಲಿನ ಒಂದು ಬದಲಾವಣೆ, ಮತ್ತು ಟೋಕನ್‌ಗಳ ದುರುಪಯೋಗ ತಡೆಯುವ ಪರಿಶೀಲನೆಗಳು ಸೇರಿವೆ:

- [ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ದೃಢೀಕರಣ](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, ಸ್ಥಿರ)
- [OAuth ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳು](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, ಸ್ಥಿರ)
- [ದೃಢೀಕರಣ ಸರ್ವರ್ ಪತ್ತೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  ಪಥ ಹೊಂದಿರುವ ನೀಡುವವರಿಗಾಗಿ (SEP-2351)
- [ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ದೃಢೀಕರಣ ಸರ್ವರ್ ನೀಡಲು ನಿರಾಕರಿಸಬಹುದಾದ (SEP-2207)
- ದೃಢೀಕರಣ ಪ್ರತಿಕ್ರಿಯೆಯ ನೀಡುವವರ ಪರಿಶೀಲನೆಗಳು
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), ಮತ್ತು ಕ್ಲೈಂಟ್
  ರುಜುವಾತುಗಳನ್ನು ಪ್ರತಿ ನೀಡುವವರಿಗಾಗಿ ಪ್ರತ್ಯೇಕವಾಗಿ ಇಡುವುದು

> [!IMPORTANT]
> ಇಲ್ಲಿರುವ ಎಲ್ಲವೂ ಬೋಧನಾ ಫಿಕ್ಚರ್‌ಗಳಾಗಿವೆ. ಗುರುತು ಒದಗಿಸುವವರು, ದೃಢೀಕರಣ
> ಸರ್ವರ್‌ಗಳು ಮತ್ತು MCP ಸರ್ವರ್‌ಗಳು ತಾತ್ಕಾಲಿಕ ES256 ಕೀಗಳು ಹಾಗೂ ನಿಗದಿತ ಗಡಿಯಾರದೊಂದಿಗೆ ಟೋಕನ್‌ಗಳಿಗೆ ಸಹಿ ಮಾಡುವ Python ಆಬ್ಜೆಕ್ಟ್‌ಗಳಾಗಿವೆ.
> ವಿನಂತಿಗಳು ಪ್ರಕ್ರಿಯೆಯಿಂದ ಹೊರಗೆ ಹೋಗುವುದಿಲ್ಲ. ಫಿಕ್ಚರ್‌ಗಳನ್ನು ಉತ್ಪಾದನಾ ಪರಿಸರಕ್ಕೆ ನಕಲಿಸಬೇಡಿ.
> ಬದಲಿಗೆ ನಿಮ್ಮ ಗುರುತು ಒದಗಿಸುವವರು ಮತ್ತು MCP SDK ಬಳಸಿ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

- ಮೂರು ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ಚಿತ್ರಿಸಿ: authorization code ಮತ್ತು PKCE ಬಳಸಿ ಬಳಕೆದಾರರ ನಿಯೋಜನೆ,
  ಯಂತ್ರದಿಂದ ಯಂತ್ರಕ್ಕೆ (M2M) ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳ ವಿಸ್ತರಣೆಯೊಂದಿಗೆ, ಮತ್ತು EMA ಮೂಲಕ
  ಗುರುತು ಪ್ರತಿಪಾದನೆಯನ್ನು ಪ್ರವೇಶ ಟೋಕನ್‌ಗೆ ವಿನಿಮಯಿಸುವುದು.
- ಪ್ರತಿ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಟೋಕನ್‌ನ ನೀಡುವವರು, ವಿಷಯ, ಮತ್ತು ಪ್ರೇಕ್ಷಕರನ್ನು ಹೆಸರಿಸಿ,
  ID ಟೋಕನ್, ID-JAG, ಮತ್ತು ಪ್ರವೇಶ ಟೋಕನ್‌ಗಳಿಗೆ ಮೂರು
  ವಿಭಿನ್ನ ಪ್ರೇಕ್ಷಕರು ಏಕೆ ಇವೆ ಎಂದು ವಿವರಿಸಿ.
- ಸೇವಾ ಗುರುತನ್ನು ಎಂಟರ್‌ಪ್ರೈಸ್
  ಗುರುತು ಒದಗಿಸುವವರ ಮೂಲಕ ನಿಯೋಜಿಸಲಾದ ಬಳಕೆದಾರರೊಂದಿಗೆ ಹೋಲಿಸಿ (IdP).
- ದೃಢೀಕರಣ ಸರ್ವರ್ ವಿಸ್ತರಣೆಯನ್ನು ಪ್ರಕಟಿಸಿಲ್ಲವೆಂದು ಪತ್ತೆಹಚ್ಚಿ,
  ಮೂಲ ಪ್ರಕ್ರಿಯೆಗೆ ಹಿಂತಿರುಗಿ ಅಥವಾ ಸ್ವಚ್ಛವಾಗಿ ವಿಫಲಗೊಳ್ಳಿ.
- MCP ಅಗತ್ಯಪಡಿಸುವ ಕ್ರಮದಲ್ಲಿ, ಪಥವಿರುವ ನೀಡುವವರಿಗಾಗಿ ಮೆಟಾಡೇಟಾ URLಗಳನ್ನು ನಿರ್ಮಿಸಿ.
- ರಿಫ್ರೆಶ್ ಟೋಕನ್ ನೀಡಲು ನಿರಾಕರಿಸುವ ದೃಢೀಕರಣ ಸರ್ವರ್ ಅನ್ನು ನಿರ್ವಹಿಸಿ,
  ಹೆಚ್ಚಿನ ಪ್ರವೇಶವನ್ನು ಕೇಳದೆ.
- ಮೂರು ನೀಡುವವರ ಪರಿಶೀಲನೆಗಳನ್ನು ಪ್ರತ್ಯೇಕಿಸಿ: ಮೆಟಾಡೇಟಾ ನೀಡುವವರು, ದೃಢೀಕರಣ ಪ್ರತಿಕ್ರಿಯೆಯ
  ನೀಡುವವರು, ಮತ್ತು ಪ್ರವೇಶ ಟೋಕನ್ ನೀಡುವವರು.
- ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳನ್ನು ದೃಢೀಕರಣ ಸರ್ವರ್ ನೀಡುವವರ ಕೀಲಿಯಡಿ ಇಟ್ಟು, ಶಿಫಾರಸಿತ
  ಕ್ರಮದಲ್ಲಿ ನೋಂದಾಯಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

OAuth ವಿಭಾಗಗಳನ್ನು ಓದಿ [MCP ಭದ್ರತೆ](../../02-Security/README.md).
[Entra ID ಪಾಠ](../mcp-security-entra/README.md) ಮತ್ತು
[OAuth 2.0 ಡೆಮೊ](../mcp-oauth2-demo/README.md) ನೈಜ ಟೆನಂಟ್ ಮತ್ತು Spring ದೃಢೀಕರಣ
ಸರ್ವರ್ ಅನ್ನು ತೋರಿಸುತ್ತವೆ. ಈ ಪ್ರಯೋಗಾಲಯಕ್ಕೆ ಅವೆರಡೂ ಅಗತ್ಯವಿಲ್ಲ.

| ಭಾಷೆ | ರನ್‌ಟೈಮ್ | ನಿರ್ದಿಷ್ಟ SDK | ಸೂಚನೆಗಳು |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ಪರಿಹಾರ](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | ಯಾವುದೂ ಇಲ್ಲ; TypeScript `6.0.3` ನಿರ್ಮಾಣಕ್ಕಾಗಿ | [TypeScript ಪರಿಹಾರ](solution/typescript/README.md) |
| HTTP | ಯಾವುದೇ Markdown ವೀಕ್ಷಕ | ಯಾವುದೂ ಇಲ್ಲ | [ಪ್ರತಿಲಿಪಿಗಳು](#run-the-lab) |

ಕ್ಲೌಡ್ ಸಂಪನ್ಮೂಲಗಳು, ಖಾತೆಗಳು ಅಥವಾ ನೆಟ್‌ವರ್ಕ್ ಪ್ರವೇಶ ಯಾವುದೂ ಅಗತ್ಯವಿಲ್ಲ. TypeScript
ಪೋರ್ಟ್ ಅದೇ ಸ್ಥಳೀಯ ನೀಡುವವರೊಂದಿಗೆ ಮೂಲ ಒಪ್ಪಂದವನ್ನು ನಡೆಸುತ್ತದೆ. ಇದು
ಪ್ರತಿಯೊಂದು Python ಪರೀಕ್ಷೆಯನ್ನು ಪುನರಾವರ್ತಿಸುವುದಿಲ್ಲ; ಅದರ README ನೋಡಿ.

60 ರಿಂದ 90 ನಿಮಿಷ ಮೀಸಲಿಡಿ.

## ಪಕ್ಷಗಳನ್ನು ಪರಿಚಯಿಸಿಕೊಳ್ಳಿ

| ಪಕ್ಷ | ಗುರುತಿಸುವಿಕೆ | ಪಾತ್ರ |
| --- | --- | --- |
| ಎಂಟರ್‌ಪ್ರೈಸ್ IdP | `https://idp.example.com` | ಬಳಕೆದಾರರನ್ನು ಸೈನ್ ಇನ್ ಮಾಡಿಸಿ, ID ಟೋಕನ್‌ಗಳು ಮತ್ತು ID-JAGಗಳನ್ನು ನೀಡುತ್ತದೆ |
| MCP ದೃಢೀಕರಣ ಸರ್ವರ್, ಟೆನಂಟ್ 1 | `https://auth.example.com/tenant1` | ಎರಡೂ MCP ಸರ್ವರ್‌ಗಳಿಗೆ ಪ್ರವೇಶ ಟೋಕನ್‌ಗಳನ್ನು ನೀಡುತ್ತದೆ. ಇದರ ನೀಡುವವರಲ್ಲಿ ಪಥವಿದೆ. |
| MCP ದೃಢೀಕರಣ ಸರ್ವರ್, ಟೆನಂಟ್ 2 | `https://auth.example.com/tenant2` | ನೋಟ್ಸ್ ಸರ್ವರ್ ಸ್ಥಳಾಂತರಗೊಂಡಾಗ ಮಾತ್ರ ಬಳಸಲಾಗುತ್ತದೆ |
| MCP ಸರ್ವರ್ A | `https://mcp.example.com/notes` | ನೋಟ್ಸ್ ಸಾಧನಗಳು: `list_my_notes`, `create_note`, `index_stats` |
| MCP ಸರ್ವರ್ B | `https://mcp.example.com/reports` | ವರದಿಗಳ ಸಾಧನ: `nightly_summary` |
| ಬಳಕೆದಾರರು | `00u-alice` (ಹಣಕಾಸು), `00u-bob` (ಮಾರಾಟ) | ಎಂಟರ್‌ಪ್ರೈಸ್ ನೀತಿಯು ಹಣಕಾಸು ಬಳಕೆದಾರರಿಗೆ ಓದುವ ಮತ್ತು ಬರೆಯುವ ಅನುಮತಿ, ಮಾರಾಟ ಬಳಕೆದಾರರಿಗೆ ಓದಲು ಮಾತ್ರದ ಅನುಮತಿ ನೀಡುತ್ತದೆ |

ಕ್ಲೈಂಟ್‌ಗಳು `notes-desktop` (ಬಳಕೆದಾರರು ಸೈನ್ ಇನ್ ಆಗುವ ಡೆಸ್ಕ್‌ಟಾಪ್ ಅಪ್ಲಿಕೇಶನ್),
`notes-agent` (ಎಂಟರ್‌ಪ್ರೈಸ್ IdP ಭರವಸೆ ನೀಡುವ AI ಏಜೆಂಟ್), ಮತ್ತು ಎರಡು ಸೇವೆಗಳು
ಯಾವುದೇ ಬಳಕೆದಾರರಿಲ್ಲದೆ: `notes-indexer` ಮತ್ತು `nightly-report-bot`.

## ಪ್ರವೇಶ ಟೋಕನ್ ಪಡೆಯುವ ಮೂರು ವಿಧಾನಗಳು

### authorization code ಮತ್ತು PKCE ಬಳಸಿ ಬಳಕೆದಾರರ ನಿಯೋಜನೆ

ಇದು ಮೂಲ MCP ಪ್ರಕ್ರಿಯೆ. ಆಲಿಸ್ ಡೆಸ್ಕ್‌ಟಾಪ್ ಅಪ್ಲಿಕೇಶನ್ ಬಳಸುತ್ತಾಳೆ. ಅಪ್ಲಿಕೇಶನ್ ಅವಳ ಬ್ರೌಸರ್ ಅನ್ನು
PKCE ಸವಾಲಿನೊಂದಿಗೆ MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) ಮತ್ತು ಒಂದು `resource`
ಪ್ಯಾರಾಮೀಟರ್ ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ಹೆಸರಿಸುವ
MCP ಸರ್ವರ್. ಮರಳಿ ಬರುವ ಪ್ರವೇಶ ಟೋಕನ್ ಆಲಿಸ್‌ಗೆ ಸಂಬಂಧಿಸಿದೆ ಮತ್ತು ಆ ಒಂದು
ಸರ್ವರ್‌ಗಾಗಿಯೇ ಇದೆ.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

ಯಾವಾಗ `create_note` ಮರಳುತ್ತದೆ `403 insufficient_scope`, ಅಪ್ಲಿಕೇಶನ್
[ಹೆಚ್ಚುವರಿ ಅನುಮತಿ ಪ್ರಕ್ರಿಯೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ನಡೆಸಿ, ಮೊದಲು ಕೇಳಿದ ಅನುಮತಿಗಳು ಮತ್ತು ಸವಾಲು
ಹೆಸರಿಸುವ ಅನುಮತಿಗಳ ಒಕ್ಕೂಟವನ್ನು ಕೇಳುತ್ತದೆ (SEP-2350). ನೋಡಿ [ಪ್ರತಿಲಿಪಿ 01](transcripts/01-user-delegation.md).

### ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳ ವಿಸ್ತರಣೆಯೊಂದಿಗೆ ಯಂತ್ರದಿಂದ ಯಂತ್ರಕ್ಕೆ

ರಾತ್ರಿ ನಡೆಯುವ ಕೆಲಸಕ್ಕೆ ಬಳಕೆದಾರರಿಲ್ಲ. ಅದು ಸಹಿ ಮಾಡಿದ ಕ್ಲೈಂಟ್
ಪ್ರತಿಪಾದನೆಯೊಂದಿಗೆ ತನ್ನ ಗುರುತನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ಮತ್ತು ಬಳಸುತ್ತದೆ
ಅನುಮತಿ `client_credentials` ನೀಡುವಿಕೆ. ಬ್ರೌಸರ್ ಅಥವಾ ಒಪ್ಪಿಗೆಯ ಪರದೆ ಇರುವುದಿಲ್ಲ.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

ನೋಡಿ [ಪ್ರತಿಲಿಪಿ 02](transcripts/02-client-credentials.md). ಇದು
`notes-indexer`ಕ್ಲೈಂಟ್ ರಹಸ್ಯದೊಂದಿಗೆ ದೃಢೀಕರಿಸುವ ಎರಡನೇ ಸೇವೆಯನ್ನೂ ತೋರಿಸುತ್ತದೆ.

### ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ದೃಢೀಕರಣ

ಆಲಿಸ್ ಈಗಾಗಲೇ ತನ್ನ ಕಂಪನಿಯ IdP ಮೂಲಕ AI ಏಜೆಂಟ್‌ಗೆ ಸೈನ್ ಇನ್ ಆಗಿದ್ದಾಳೆ; ಆದ್ದರಿಂದ ಏಜೆಂಟ್
ಅವಳ ID ಟೋಕನ್ ಹೊಂದಿದೆ. ಆ ID ಟೋಕನ್ ಅನ್ನು
ಗುರುತು ಪ್ರತಿಪಾದನೆ JWT ಅನುಮತಿ (ID-JAG) ಗೆ ವಿನಿಮಯಿಸಲು ಏಜೆಂಟ್ IdP ಅನ್ನು ಕೇಳುತ್ತದೆ; ಇದಕ್ಕಾಗಿ ಟೋಕನ್ ವಿನಿಮಯವನ್ನು ಬಳಸುತ್ತದೆ
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). ನಂತರ ಅದು
JWT ಬೇಯರರ್ ಅನುಮತಿ ನೀಡಿಕೆಯೊಂದಿಗೆ ID-JAG ಅನ್ನು MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ಗೆ ಒದಗಿಸುತ್ತದೆ. ಆಲಿಸ್‌ಗೆ
ಒಪ್ಪಿಗೆಯ ಪರದೆ ಕಾಣಿಸುವುದಿಲ್ಲ; ಏಜೆಂಟ್ ಏನು ಮಾಡಬಹುದು ಎಂಬುದನ್ನು IdPಯ ನೀತಿ ನಿರ್ಧರಿಸುತ್ತದೆ.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

ನೋಡಿ [ಪ್ರತಿಲಿಪಿ 03](transcripts/03-enterprise-managed-authorization.md). ಇದರ
ಕೊನೆಯ ವಿನಂತಿಯು ID-JAG ಅನ್ನು ನೇರವಾಗಿ MCP ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ; ಸರ್ವರ್ ಅದನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ.

## ಪ್ರತಿ ಟೋಕನ್‌ನ ನೀಡುವವರು ಮತ್ತು ಪ್ರೇಕ್ಷಕರನ್ನು ಓದಿ

### ID-JAG ವಿನಿಮಯದಲ್ಲಿನ ನೀಡುವವರು ಮತ್ತು ಪ್ರೇಕ್ಷಕರು

ಮೂರು ಟೋಕನ್‌ಗಳು, ಇಬ್ಬರು ನೀಡುವವರು, ಮೂರು ಪ್ರೇಕ್ಷಕರು. ಪ್ರತಿಯೊಂದು ಟೋಕನ್ ಮುಂದಿನ
ಹಂತದಲ್ಲಷ್ಟೇ ಮಾನ್ಯ. ಲೇಬಲ್‌ಗಳು ಫಿಕ್ಚರ್‌ನಲ್ಲಿರುವ ನೈಜ ಕ್ಲೇಮ್ ಮೌಲ್ಯಗಳು; ಒಂದು ಪರೀಕ್ಷೆಯು
ಅವುಗಳನ್ನು ಸಂಚಾರದಲ್ಲಿರುವ ಟೋಕನ್‌ಗಳೊಂದಿಗೆ ಹೋಲಿಸುತ್ತದೆ.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- ಆ **ID ಟೋಕನ್**'ನ ಪ್ರೇಕ್ಷಕ SSO ಕ್ಲೈಂಟ್ (`notes-agent-sso`)ಆಗಿದೆ. ಅದು
  ಆಲಿಸ್ ಏಜೆಂಟ್‌ಗೆ ಸೈನ್ ಇನ್ ಆಗಿದ್ದಾಳೆ ಎಂದು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ. ಬೇರೆಲ್ಲಿಯೂ ಅದು ಉಪಯುಕ್ತವಲ್ಲ.
- ಆ **ID-JAG**'ನ ಪ್ರೇಕ್ಷಕ MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ನ ನೀಡುವವರು. EMA
  ನಿರ್ದಿಷ್ಟೀಕರಣವು ಟೋಕನ್ ವಿನಿಮಯದ `audience` "**ಕಡ್ಡಾಯವಾಗಿ** Resource Authorization Server‌ನ ನೀಡುವವರ
  ಗುರುತಿಸುವಿಕೆಯಾಗಿರಬೇಕು ಎಂದು ಹೇಳುತ್ತದೆ; ಮತ್ತು `resource`ಹೊಂದಿಸಿದ್ದರೆ,
  "**ಕಡ್ಡಾಯವಾಗಿ** MCP Server‌ನ Resource Identifier ಆಗಿರಬೇಕು"
  ([EMA ವಿಭಾಗ 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- ಆ **ಪ್ರವೇಶ ಟೋಕನ್**'ನ ಪ್ರೇಕ್ಷಕ MCP ಸರ್ವರ್. ದೃಢೀಕರಣ ಸರ್ವರ್ ಅದನ್ನು
  "**ಕಡ್ಡಾಯವಾಗಿ**" "ಈ ಕೆಳಗಿನದರಿಂದ ಗುರುತಿಸಲಾದ MCP Server‌ಗೆ ಮಾತ್ರ ಸೀಮಿತಗೊಳಿಸಬೇಕು `resource` ಕ್ಲೇಮ್
  ID-JAGನಲ್ಲಿ" (EMA ವಿಭಾಗ 5.1).

MCP ಸರ್ವರ್ ಕೇವಲ `at+jwt` ಟೋಕನ್‌ಗಳನ್ನು
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) ತನ್ನದೇ
ದೃಢೀಕರಣ ಸರ್ವರ್‌ನಿಂದ ಮತ್ತು ತನ್ನನ್ನೇ ಪ್ರೇಕ್ಷಕವಾಗಿ ಹೊಂದಿರುವವುಗಳನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. ಅದಕ್ಕಾಗಿಯೇ ಆಲಿಸ್ ಎರಡರಲ್ಲೂ ವಿಷಯವಾಗಿದ್ದರೂ, ಅದು
ID-JAG ಅನ್ನು ಎಂದಿಗೂ ಸ್ವೀಕರಿಸುವುದಿಲ್ಲ.

### ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳ ಒಪ್ಪಂದದಲ್ಲಿನ ನೀಡುವವರು ಮತ್ತು ಪ್ರೇಕ್ಷಕರು

M2Mನಲ್ಲಿ ಕ್ಲೈಂಟ್ ತನ್ನದೇ ಪ್ರತಿಪಾದನೆಯನ್ನು ನೀಡುತ್ತದೆ; ಎಲ್ಲಿಯೂ ಬಳಕೆದಾರರಿರುವುದಿಲ್ಲ.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳ ವಿಸ್ತರಣೆಯು ಪ್ರತಿಪಾದನೆಯ `iss` ಮತ್ತು `sub` ಇವು
ಕ್ಲೈಂಟ್ ID ಆಗಿವೆ; ಅದರ `aud` ಅಧಿಕೃತ ಸರ್ವರ್‌ನ ನೀಡುವವರ ಗುರುತಿಸುವಿಕೆ "
ಏಕೈಕ ಮೌಲ್ಯವಾಗಿ", ಟೋಕನ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ URL ಆಗಿರಬಾರದು
([OAuth ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳು](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
ಫಿಕ್ಚರ್ ಟೋಕನ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಉದ್ದೇಶಿಸಿದ ಪ್ರತಿಪಾದನೆಯನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ; ಹಾಗೆಯೇ
ಮರುಬಳಕೆ ಮಾಡಿದ ಪ್ರತಿಪಾದನೆಯನ್ನೂ ತಿರಸ್ಕರಿಸುತ್ತದೆ.

### ಪ್ರಯೋಗಾಲಯದಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಟೋಕನ್

| ಟೋಕನ್ | ನೀಡಿದವರು (`iss`) | ವಿಷಯ (`sub`) | ಪ್ರೇಕ್ಷಕ (`aud`) | ಯಾರ ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ | ಯಾರು ಪರಿಶೀಲಿಸುತ್ತಾರೆ |
| --- | --- | --- | --- | --- | --- |
| ಬಳಕೆದಾರರ ನಿಯೋಜನೆಯ ಪ್ರವೇಶ ಟೋಕನ್ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ಆಲಿಸ್, ಇದರ ಮೂಲಕ `notes-desktop` | MCP ಸರ್ವರ್ A |
| ಕ್ಲೈಂಟ್ ಪ್ರತಿಪಾದನೆ | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | ಯಾರೂ ಇಲ್ಲ. ಇದು ಕ್ಲೈಂಟ್‌ನ ಗುರುತನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ. | MCP ದೃಢೀಕರಣ ಸರ್ವರ್ |
| ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳ ಪ್ರವೇಶ ಟೋಕನ್ | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | ಸೇವೆಯೇ | MCP ಸರ್ವರ್ B |
| ID ಟೋಕನ್ | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | ಆಲಿಸ್, ಏಜೆಂಟ್‌ಗೆ ಸೈನ್ ಇನ್ ಆಗುವಾಗ | ಏಜೆಂಟ್ |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | ಆಲಿಸ್, ಇದರ ಮೂಲಕ `notes-agent` | MCP ದೃಢೀಕರಣ ಸರ್ವರ್ |
| EMA ಪ್ರವೇಶ ಟೋಕನ್ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ಆಲಿಸ್, ಇದರ ಮೂಲಕ `notes-agent` | MCP ಸರ್ವರ್ A |

ಸರ್ವರ್ Bಗಾಗಿ ಇರುವ ಟೋಕನ್ ಅನ್ನು ಸರ್ವರ್ A ತಿರಸ್ಕರಿಸುತ್ತದೆ; ಹಾಗೆಯೇ ಎರಡೂ
ಸರ್ವರ್‌ಗಳನ್ನು ಪ್ರೇಕ್ಷಕರಾಗಿ ಹೊಂದಿರುವ ಟೋಕನ್, ಟೆನಂಟ್ 2ರಿಂದ ಬಂದ ಟೋಕನ್, ಮೂಲ ನೀಡುವವರನ್ನು ಹೆಸರಿಸುವ ಟೋಕನ್
`https://auth.example.com`ಮತ್ತು ಅವಧಿ ಮೀರಿದ ಟೋಕನ್ ಕೂಡ ತಿರಸ್ಕೃತವಾಗುತ್ತವೆ. ಪ್ರತಿಯೊಂದಕ್ಕೂ
`401 invalid_token`.

## ಸೇವಾ ಗುರುತು ಮತ್ತು ಬಳಕೆದಾರರ ನಿಯೋಜನೆ

ಎರಡೂ ವಿಸ್ತರಣೆಗಳು ಬ್ರೌಸರ್ ಅನ್ನು ಬಿಟ್ಟುಬಿಡುವುದರಿಂದ, ಅವುಗಳನ್ನು ಸುಲಭವಾಗಿ ಗೊಂದಲಗೊಳಿಸಬಹುದು. ವ್ಯತ್ಯಾಸವೆಂದರೆ
ಟೋಕನ್ ಯಾರ ಕುರಿತಾಗಿದೆ. ಇಲ್ಲಿ, `notes-indexer` ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು
`notes-agent` ಅದೇ ನೋಟ್ಸ್ ಸರ್ವರ್‌ಗೆ ವಿರುದ್ಧವಾಗಿ EMA ಬಳಸುತ್ತದೆ.

| ಪ್ರಶ್ನೆ | ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳು (ಸೇವಾ ಗುರುತು) | ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ದೃಢೀಕರಣ (ಬಳಕೆದಾರರ ನಿಯೋಜನೆ) |
| --- | --- | --- |
| ವಿಸ್ತರಣೆ | `io.modelcontextprotocol/oauth-client-credentials` (ಸ್ಥಿರ) | `io.modelcontextprotocol/enterprise-managed-authorization` (ಸ್ಥಿರ) |
| ಯಾರು ಪ್ರಾರಂಭಿಸುತ್ತಾರೆ | ಯಾವುದೇ ಬಳಕೆದಾರರಿಲ್ಲದ ನಿಗದಿತ ಕೆಲಸ | ತಾನು ಸೈನ್ ಇನ್ ಆಗಿರುವ AI ಏಜೆಂಟ್ ಮೂಲಕ ಆಲಿಸ್ |
| ಕರೆ ಮಾಡುವವರ ಪರವಾಗಿ ಯಾರು ಭರವಸೆ ನೀಡುತ್ತಾರೆ | ರಹಸ್ಯ ಅಥವಾ ಸಹಿ ಮಾಡಿದ ಪ್ರತಿಪಾದನೆಯೊಂದಿಗೆ ಕ್ಲೈಂಟ್ ತಾನೇ | ಆಲಿಸ್ ಕುರಿತ ID-JAG ಮೂಲಕ ಎಂಟರ್‌ಪ್ರೈಸ್ IdP |
| MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ನಲ್ಲಿನ ಅನುಮತಿ ನೀಡಿಕೆ | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ಬ್ರೌಸರ್ ಮರುನಿರ್ದೇಶನ | ಯಾವುದೂ ಇಲ್ಲ | ಯಾವುದೂ ಇಲ್ಲ. ಏಜೆಂಟ್ ಎಂದಿಗೂ MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ನ ದೃಢೀಕರಣ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಹೋಗುವುದಿಲ್ಲ. |
| ಪ್ರವೇಶ ಟೋಕನ್ `sub` | `notes-indexer`, ಕ್ಲೈಂಟ್ | `00u-alice`, ಬಳಕೆದಾರ |
| ಪ್ರವೇಶ ಟೋಕನ್ `client_id` | `notes-indexer` | `notes-agent` |
| ಪ್ರವೇಶ ಟೋಕನ್ `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| ಅನುಮತಿಗಳ ಮಿತಿಯನ್ನು ಯಾರು ನಿಗದಿಪಡಿಸುತ್ತಾರೆ | ಆ ಕ್ಲೈಂಟ್‌ಗೆ ದೃಢೀಕರಣ ಸರ್ವರ್ ನೀಡುವ ಅನುಮತಿ ಮಿತಿ (`notes:read`) | ಬಳಕೆದಾರರ ಗುಂಪಿನ IdP ನೀತಿ, ನಂತರ ದೃಢೀಕರಣ ಸರ್ವರ್ |
| `list_my_notes` (ಬಳಕೆದಾರರ ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ) | 403 `user_delegation_required` | 200, ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆ `00u-alice` |
| `index_stats` (ಸೇವಾ ಸಾಧನ) | 200, ಬಳಕೆದಾರರಿಲ್ಲ: ಸೇವೆಯು ತನ್ನದೇ ಆದ ಗುರುತಿನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ | 200, ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆ `00u-alice` |
| ರಿಫ್ರೆಶ್ ಟೋಕನ್ | ಯಾವುದೂ ಇಲ್ಲ. ಅದೇ ರುಜುವಾತುಗಳೊಂದಿಗೆ ಹೊಸ ಟೋಕನ್‌ಗೆ ವಿನಂತಿಸಿ. | ಯಾವುದೂ ಇಲ್ಲ. IdP ಯಿಂದ ಹೊಸ ID-JAG ಪಡೆಯಿರಿ. |

ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳ ಟೋಕನ್ ಹೊಂದಿರುವುದು `sub` ಇದಕ್ಕೆ ಸಮಾನ `client_id`. ಟಿಪ್ಪಣಿಗಳ ಸರ್ವರ್
ಅದನ್ನು "ಬಳಕೆದಾರರಿಲ್ಲ" ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ ಮತ್ತು ಬಳಕೆದಾರರ ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಸಾಧನಗಳನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ. ಅದು ಈ ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್‌ನ ಸರ್ವರ್
ನೀತಿ; ಎಕ್ಸ್ಟೆನ್ಶನ್‌ನ ನಿಯಮವಲ್ಲ. ಸೇವೆಯು ಯಾವ ಸಾಧನಗಳನ್ನು ಕರೆಯಬಹುದು ಎಂಬುದನ್ನು ನಿಮ್ಮ ಸರ್ವರ್ ನಿರ್ಧರಿಸುತ್ತದೆ. ಬಳಕೆದಾರರ
ವಿಷಯಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ ಎಂಬ ಕಾರಣಕ್ಕೆ ಮಾತ್ರ ಯಾವುದೇ ಕ್ಲೈಂಟ್ ID ಬಳಕೆದಾರನಂತೆ ಕಾರ್ಯನಿರ್ವಹಿಸಲು ಬಿಡಬೇಡಿ; ಈ ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್‌ನಲ್ಲಿನ ದೃಢೀಕರಣ ಸರ್ವರ್ ಅಂತಹ ಕ್ಲೈಂಟ್ ಅನ್ನು
ನೋಂದಾಯಿಸಲು ನಿರಾಕರಿಸುತ್ತದೆ.
ಅನುಮತಿಸುವುದಿಲ್ಲ.

EMA ಮೂಲಕವೂ ನೀತಿ ಇದೇ ರೀತಿಯಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. ಬಾಬ್ ಮಾರಾಟ ವಿಭಾಗದಲ್ಲಿರುವುದರಿಂದ, IdP ಅವನಿಗೆ ನೀಡುವುದು
`notes:read` ಮಾತ್ರ. ಯಾವಾಗ `create_note` ಕೇಳುತ್ತದೆ `notes:write`, ಏಜೆಂಟ್
ಮುಂದುವರಿಯುತ್ತದೆ; IdP ಇನ್ನೂ ಓದಲು ಮಾತ್ರ ಎಂದು ಹೇಳುತ್ತದೆ, ಮತ್ತು ಏಜೆಂಟ್ ಮರುಪ್ರಯತ್ನಿಸುವ ಬದಲು
`403 insufficient_scope` ಎಂಬ ದೋಷದೊಂದಿಗೆ ನಿಲ್ಲುತ್ತದೆ.

## ಎಕ್ಸ್ಟೆನ್ಶನ್ ಕುರಿತು ಮಾತುಕತೆ ನಡೆಸಿ; ಅದು ಇಲ್ಲದಿದ್ದರೆ ಪರ್ಯಾಯಕ್ಕೆ ಹೋಗಿ

ಎಕ್ಸ್ಟೆನ್ಶನ್‌ಗಳು ಐಚ್ಛಿಕ: "ಎಕ್ಸ್ಟೆನ್ಶನ್‌ಗಳು ಐಚ್ಛಿಕವಾಗಿದ್ದು, ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಎಂದಿಗೂ ಸಕ್ರಿಯವಾಗಿರುವುದಿಲ್ಲ"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
ಪ್ರತಿಯೊಂದು ಬದಿಯೂ ತಾನು ಬೆಂಬಲಿಸುವುದನ್ನು ತಿಳಿಸುತ್ತದೆ:

- ಕ್ಲೈಂಟ್ ಪ್ರತಿ ವಿನಂತಿಯ
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`ನಲ್ಲಿ ಎಕ್ಸ್ಟೆನ್ಶನ್ ಅನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. ಈ
  ಪ್ರತಿಲಿಪಿಗಳಲ್ಲಿ ಅದು ಪ್ರತಿ `tools/call`.
- EMA ಗಾಗಿ, ಕ್ಲೈಂಟ್ MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ನ ಮೆಟಾಡೇಟಾದಲ್ಲಿ
  `urn:ietf:params:oauth:grant-profile:id-jag` ನಲ್ಲಿ
  `authorization_grant_profiles_supported` (EMA ವಿಭಾಗ 6)ನ್ನು ಮತ್ತು IdP ಯ
  ಮೆಟಾಡೇಟಾದಲ್ಲಿ `urn:ietf:params:oauth:token-type:id-jag` ನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ
  `identity_chaining_requested_token_types_supported`.
- ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳಿಗಾಗಿ, ದೃಢೀಕರಣ ಸರ್ವರ್ ಪಟ್ಟಿ ಮಾಡುವುದು `client_credentials`
  ನಲ್ಲಿ `grant_types_supported`. MCP ಸರ್ವರ್ ಎಕ್ಸ್ಟೆನ್ಶನ್ ಅನ್ನು ತನ್ನ
  ಸಾಮರ್ಥ್ಯಗಳಲ್ಲಿಯೂ `server/discover` ಪ್ರಕಟಿಸಬಹುದು; ಎಕ್ಸ್ಟೆನ್ಶನ್ ಇದನ್ನು ಐಚ್ಛಿಕವಾದರೂ
  ಶಿಫಾರಸು ಮಾಡುತ್ತದೆ.

ಒಂದು ಬದಿಯು ಎಕ್ಸ್ಟೆನ್ಶನ್ ಅನ್ನು ಬೆಂಬಲಿಸದಿದ್ದಾಗ, "ಬೆಂಬಲಿಸುವ ಬದಿಯು
ಕೋರ್ ಪ್ರೋಟೋಕಾಲ್‌ನ ವರ್ತನೆಗೆ ಮರಳಬೇಕು ಅಥವಾ ಎಕ್ಸ್ಟೆನ್ಶನ್ ಕಡ್ಡಾಯವಾಗಿದ್ದರೆ ವಿನಂತಿಯನ್ನು
ಸೂಕ್ತ ದೋಷದೊಂದಿಗೆ ತಿರಸ್ಕರಿಸಬೇಕು"
([ಸೌಮ್ಯವಾದ ಕಾರ್ಯಕ್ಷಮತೆ ಕುಸಿತ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
ಈ ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್ ಎರಡೂ ಫಲಿತಾಂಶಗಳನ್ನು ಪರೀಕ್ಷಿಸುತ್ತದೆ:

| ಪರಿಸ್ಥಿತಿ | ಕ್ಲೈಂಟ್ ಮಾಡುವ ಕೆಲಸ | ಪ್ರವೇಶ ಮಂಜೂರು |
| --- | --- | --- |
| ದೃಢೀಕರಣ ಸರ್ವರ್ ID-JAG ಪ್ರೊಫೈಲ್ ಅನ್ನು ಪ್ರಕಟಿಸುವುದಿಲ್ಲ, ಮತ್ತು ಏಜೆಂಟ್‌ಗೆ ಪರ್ಯಾಯ ಕ್ರಮವಿದೆ | ಕೋರ್ ದೃಢೀಕರಣ ಕೋಡ್ ಹರಿವನ್ನು ಬಳಸುತ್ತದೆ. ಅದು IdP ಅನ್ನು ಎಂದಿಗೂ ಕರೆಯುವುದಿಲ್ಲ. | ಅದೇ `notes:read` ಅದು ಕೇಳಿರಬಹುದಾಗಿದ್ದ |
| ಅದೇ, ಆದರೆ ಏಜೆಂಟ್‌ಗೆ EMA ಅಗತ್ಯವಿದೆ | ಏರಿಸುತ್ತದೆ `ExtensionUnavailable` ಯಾವುದೇ ಟೋಕನ್ ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸುವ ಮೊದಲು | ಏನೂ ಇಲ್ಲ |
| ದೃಢೀಕರಣ ಸರ್ವರ್ ಬೆಂಬಲಿಸುವುದಿಲ್ಲ `client_credentials` | ಏರಿಸುತ್ತದೆ `ExtensionUnavailable`. ಯಾವುದೇ ರುಜುವಾತುಗಳನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ. | ಏನೂ ಇಲ್ಲ |
| MCP ಸರ್ವರ್ ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳ ಎಕ್ಸ್ಟೆನ್ಶನ್ ಅನ್ನು ಪ್ರಕಟಿಸುವುದಿಲ್ಲ | ಇನ್ನೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ: ದೃಢೀಕರಣ ಸರ್ವರ್‌ನ ಮೆಟಾಡೇಟಾ ನಿರ್ಧರಿಸುತ್ತದೆ | `reports:read` ಮಾತ್ರ |

ಪರ್ಯಾಯ ಕ್ರಮ ಎಂದರೆ ಎಂದಿಗೂ ಹೆಚ್ಚಿನದನ್ನು ಕೇಳುವುದಲ್ಲ. ಪರ್ಯಾಯ ಕ್ರಮ ಬಳಸುವ ಕ್ಲೈಂಟ್ ವಿನಂತಿಸುವುದು
MCP ಸರ್ವರ್ ಸೂಚಿಸಿದ ಸ್ಕೋಪ್‌ಗಳನ್ನು ಮಾತ್ರ; ಎಕ್ಸ್ಟೆನ್ಶನ್ ಅನುಮತಿಸಬಹುದಾದ ಬೇರೆ ಯಾವುದನ್ನೂ ಅಲ್ಲ. ನೋಡಿ
[ಪ್ರತಿಲಿಪಿ 04](transcripts/04-extension-not-advertised.md).

## ಪಥವಿರುವ ಇಶ್ಯೂಯರ್‌ನ ಮೆಟಾಡೇಟಾವನ್ನು ಕಂಡುಹಿಡಿಯಿರಿ

ಟೆನಂಟ್ 1 ರ ಇಶ್ಯೂಯರ್‌ಗೆ ಪಥವಿದೆ: `https://auth.example.com/tenant1`. ಇದನ್ನು ಬರೆಯಲು ಎರಡು
ವಿಧಾನಗಳಿವೆ: `/.well-known/` ಅಂತಹ URL ನಲ್ಲಿ ಹೆಸರನ್ನು

- **ಪಥದೊಳಗೆ ಸೇರಿಸುವುದು** ಹೋಸ್ಟ್ ಮತ್ತು ಪಥದ ನಡುವೆ well-known ಹೆಸರನ್ನು ಸೇರಿಸುತ್ತದೆ.
- **ಪಥದ ಕೊನೆಯಲ್ಲಿ ಸೇರಿಸುವುದು** ಪಥದ ನಂತರ well-known ಹೆಸರನ್ನು ಸೇರಿಸುತ್ತದೆ.

ಪಥದ ಘಟಕಗಳಿರುವ ಇಶ್ಯೂಯರ್ URL ಗಳಿಗಾಗಿ, "ಕ್ಲೈಂಟ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳನ್ನು ಈ
ಆದ್ಯತೆಯ ಕ್ರಮದಲ್ಲಿ ಪ್ರಯತ್ನಿಸಬೇಕು"
([ದೃಢೀಕರಣ ಸರ್ವರ್ ಅನ್ವೇಷಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. ಪಥದೊಳಗೆ ಸೇರಿಸುವ ವಿಧಾನದೊಂದಿಗೆ OAuth 2.0 ದೃಢೀಕರಣ ಸರ್ವರ್ ಮೆಟಾಡೇಟಾ:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. ಪಥದೊಳಗೆ ಸೇರಿಸುವ ವಿಧಾನದೊಂದಿಗೆ OpenID Connect ಅನ್ವೇಷಣೆ:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. ಪಥದ ಕೊನೆಯಲ್ಲಿ ಸೇರಿಸುವ ವಿಧಾನದೊಂದಿಗೆ OpenID Connect ಅನ್ವೇಷಣೆ:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP ಯಂತಹ ಪಥವಿಲ್ಲದ ಇಶ್ಯೂಯರ್‌ಗಾಗಿ, ಕ್ಲೈಂಟ್ ಮೊದಲು ಪ್ರಯತ್ನಿಸುವುದು
`/.well-known/oauth-authorization-server` ಮತ್ತು ನಂತರ
`/.well-known/openid-configuration` ಮೂಲದಲ್ಲಿರುವುದನ್ನು.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

ಫಿಕ್ಸ್ಚರ್ ಟೆನಂಟ್ 1 ರ ಮೆಟಾಡೇಟಾವನ್ನು ಈ ಮೂರು URL ಗಳಲ್ಲಿ ಯಾವುದರಲ್ಲಾದರೂ ಒದಗಿಸಬಹುದು. ಅದು
ಹೋಸ್ಟ್‌ನ ಮೂಲದಲ್ಲೂ ನಕಲಿ ಮೆಟಾಡೇಟಾವನ್ನು ಒದಗಿಸುತ್ತದೆ; ಅದರಲ್ಲಿ ಇಶ್ಯೂಯರ್ `https://auth.example.com`
ಎಂದು ಹೆಸರಿಸಿ, ಒಂದು `notes:admin` ಸ್ಕೋಪ್ ನೀಡುತ್ತದೆ. ಕ್ಲೈಂಟ್ ಮೊದಲನೆಯದನ್ನು ಕಂಡೊಡನೆ ನಿಲ್ಲಿಸುತ್ತದೆ `200`, ಎಂದಿಗೂ
ಮೂಲ URL ಗೆ ವಿನಂತಿಸುವುದಿಲ್ಲ, ಮತ್ತು `issuer` ನಿಖರವಾಗಿ
ತಾನು ಹುಡುಕಿದ ಇಶ್ಯೂಯರ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗದ ಯಾವುದೇ ಡಾಕ್ಯುಮೆಂಟ್ ಅನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ. ಇಶ್ಯೂಯರ್‌ಗಳು ಭಿನ್ನವಾಗಿದ್ದರೆ
"ಕ್ಲೈಂಟ್ **ಕಡ್ಡಾಯವಾಗಿ ಮಾಡಬಾರದು** ಮೆಟಾಡೇಟಾವನ್ನು ಬಳಸುವುದು" ಎಂದು ಸ್ಪೆಸಿಫಿಕೇಶನ್ ಹೇಳುತ್ತದೆ. MCP Python SDK ಕೂಡ ಇದೇ
ಪಟ್ಟಿಯನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ; ಪರೀಕ್ಷೆಯೊಂದು ಎರಡನ್ನೂ ಹೋಲಿಸುತ್ತದೆ. ನೋಡಿ
[ಪ್ರತಿಲಿಪಿ 05](transcripts/05-pathful-issuer-discovery.md), ಇಲ್ಲಿ ಮೊದಲ ಎರಡು
URL ಗಳು ಹಿಂದಿರುಗಿಸುವುದು `404`.

## ರಿಫ್ರೆಶ್ ಟೋಕನ್ ದೊರೆಯುತ್ತದೆಂದು ಭರವಸೆ ಇಡಬೇಡಿ

ನಿಯಮಗಳು [ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳ ಕುರಿತು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ಅನುಮತಿ ನೀಡುತ್ತವೆ, ಭರವಸೆಯನ್ನಲ್ಲ. ಕ್ಲೈಂಟ್ "**ಮಾಡಬಹುದು** ಸೇರಿಸಬಹುದು
`offline_access` ಅನ್ನು `scope` ಪ್ಯಾರಾಮೀಟರ್‌ಗೆ", ದೃಢೀಕರಣ ಸರ್ವರ್ ಪಟ್ಟಿ ಮಾಡಿದ್ದರೆ
ಅದನ್ನು `scopes_supported`ನಲ್ಲಿ; ಹಾಗೆಯೇ ಅದು "**ಮಾಡಬಾರದು** ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು ನೀಡಲ್ಪಡುತ್ತವೆಂದು
ಊಹಿಸಿಕೊಳ್ಳುವುದು; ವಿವೇಚನೆಯ ಹಕ್ಕು AS ಬಳಿಯೇ ಇರುತ್ತದೆ". MCP ಸರ್ವರ್‌ಗಳು "**ಮಾಡಬಾರದು**" ಪಟ್ಟಿ ಮಾಡುವುದು
`offline_access` ತಮ್ಮ ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲ ಮೆಟಾಡೇಟಾದಲ್ಲಿ.

ಟೆನಂಟ್ 1 ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ `offline_access` ಮತ್ತು `refresh_token` ಅನುದಾನವನ್ನು, ಆದರೆ ಈ
ಸನ್ನಿವೇಶದಲ್ಲಿ ಅದು ಒಂದನ್ನು ನೀಡುವುದಿಲ್ಲ. ಅದು ಮಂಜೂರು ಮಾಡುವುದು `notes:read` ಮತ್ತು ಕೈಬಿಡುವುದು
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

ಕ್ಲೈಂಟ್ ಹೆಚ್ಚುವರಿ ಸ್ಕೋಪ್‌ಗಳೊಂದಿಗೆ ಮರುಪ್ರಯತ್ನಿಸುವುದಿಲ್ಲ; ತನ್ನ ಬಳಿ ಇಲ್ಲದ ಟೋಕನ್‌ಗಾಗಿ ರಿಫ್ರೆಶ್
ವಿನಂತಿಯನ್ನೂ ಕಳುಹಿಸುವುದಿಲ್ಲ. ಪ್ರವೇಶ ಟೋಕನ್ ಅವಧಿ ಮುಗಿದಾಗ, ಅದು ಮತ್ತೆ ದೃಢೀಕರಿಸಿಕೊಳ್ಳುತ್ತದೆ
ಮೊದಲ ಬಾರಿ ಕೇಳಿದ ಅದೇ ಸ್ಕೋಪ್‌ಗಳೊಂದಿಗೆ. ನೋಡಿ
[ಪ್ರತಿಲಿಪಿ 06](transcripts/06-refresh-token-declined.md).

ಈ ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್‌ನ ಎಲ್ಲೆಡೆ ಎರಡು ಸಂಬಂಧಿತ ನಿಯಮಗಳು ಅನ್ವಯಿಸುತ್ತವೆ:

- ರಿಫ್ರೆಶ್ ಎಂದಿಗೂ ಸ್ಕೋಪ್ ಅನ್ನು ವಿಸ್ತರಿಸುವುದಿಲ್ಲ. ಮೂಲ
  ಅನುಮತಿಗಿಂತ ಹೆಚ್ಚಿನದನ್ನು ಕೇಳುವ ರಿಫ್ರೆಶ್ ವಿನಂತಿ ಪಡೆಯುವುದು `invalid_scope`
  ([RFC 6749 ವಿಭಾಗ 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಬೇರೆ ಸಂಪನ್ಮೂಲಕ್ಕೆ ವರ್ಗಾಯಿಸಲಾಗುವುದಿಲ್ಲ; ತಿರುಗಿಸಲಾದ ಪ್ರತಿ ರಿಫ್ರೆಶ್
  ಟೋಕನ್ ಅನ್ನು ಒಮ್ಮೆ ಮಾತ್ರ ಬಳಸಬಹುದು. ಹೆಚ್ಚಿನ ಸ್ಕೋಪ್ ಎಂದರೆ ಬಳಕೆದಾರರನ್ನು ಮತ್ತೆ ಕೇಳುವುದು.
- EMA ಪ್ರವೇಶ ಟೋಕನ್‌ಗಳೊಂದಿಗೆ ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಬರುವುದಿಲ್ಲ. ದೃಢೀಕರಣ ಸರ್ವರ್
  ID-JAG ಗಾಗಿ "ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಹಿಂತಿರುಗಿಸಬಾರದು"; ಪ್ರವೇಶ ಟೋಕನ್ ಅವಧಿ ಮುಗಿದಾಗ ಕ್ಲೈಂಟ್‌ಗೆ
  ಹೊಸ ID-JAG ದೊರೆಯುತ್ತದೆ
  ([ID-JAG ವಿಭಾಗ 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## ಮೂರು ವಿಭಿನ್ನ ಇಶ್ಯೂಯರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ

"ಇಶ್ಯೂಯರ್" ಎಂಬುದು ಮೂರು ಪ್ರತ್ಯೇಕ ಪರಿಶೀಲನೆಗಳಲ್ಲಿ ಬರುತ್ತದೆ; ಪ್ರತಿಯೊಂದೂ ವಿಭಿನ್ನ
ದಾಳಿಯನ್ನು ತಡೆಯುತ್ತದೆ:

| ಪರಿಶೀಲನೆ | ಹೋಲಿಸಿ | ಇದರೊಂದಿಗೆ | ನಿಯಮ | ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ |
| --- | --- | --- | --- | --- |
| ಮೆಟಾಡೇಟಾ ಇಶ್ಯೂಯರ್ | `issuer` ಮೆಟಾಡೇಟಾ ಡಾಕ್ಯುಮೆಂಟ್‌ನಲ್ಲಿರುವ | URL ನಿರ್ಮಿಸಲು ನೀವು ಬಳಸಿದ ಇಶ್ಯೂಯರ್ | [RFC 8414 ವಿಭಾಗ 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | ಮೆಟಾಡೇಟಾವನ್ನು ಬಳಸಬೇಡಿ |
| ದೃಢೀಕರಣ ಪ್ರತಿಕ್ರಿಯೆಯ ಇಶ್ಯೂಯರ್ | `iss` ನಿಮ್ಮ ಆ್ಯಪ್‌ಗೆ ಮರಳುವ ರಿಡೈರೆಕ್ಟ್‌ನಲ್ಲಿ | ನೀವು ಬಳಕೆದಾರರನ್ನು ಕಳುಹಿಸಿದ ಇಶ್ಯೂಯರ್ | [RFC 9207 ವಿಭಾಗ 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | ಕೋಡ್ ಅನ್ನು ವಿನಿಮಯಿಸಬೇಡಿ ಮತ್ತು ದೋಷವನ್ನು ತೋರಿಸಬೇಡಿ |
| ಪ್ರವೇಶ ಟೋಕನ್ ಇಶ್ಯೂಯರ್ | `iss` ಟೋಕನ್‌ನಲ್ಲಿರುವ ಕ್ಲೇಮ್ | MCP ಸರ್ವರ್‌ನ ಸ್ವಂತ ದೃಢೀಕರಣ ಸರ್ವರ್ | [RFC 9068 ವಿಭಾಗ 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

ಎರಡನೇ ಪರಿಶೀಲನೆಯು ಗೊಂದಲದ ದಾಳಿಯನ್ನು ತಡೆಯುತ್ತದೆ; ಇದರಲ್ಲಿ ದುರುದ್ದೇಶಪೂರಿತ ದೃಢೀಕರಣ ಸರ್ವರ್
ನಿಮ್ಮ ಆ್ಯಪ್‌ಗೆ ಮತ್ತೊಂದು ಸರ್ವರ್‌ನ ಕೋಡ್ ಅನ್ನು ಅದಕ್ಕೆ ಕಳುಹಿಸುವಂತೆ ಮೋಸಗೊಳಿಸುತ್ತದೆ. MCP ಕ್ಲೈಂಟ್‌ಗಳು "**ಕಡ್ಡಾಯವಾಗಿ**
ಯಾವುದೇ ಟೋಕನ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ದೃಢೀಕರಣ ಕೋಡ್ ಕಳುಹಿಸುವ ಮೊದಲು RFC9207 ವಿಭಾಗ 2.4 ರಲ್ಲಿನ ಮೌಲ್ಯೀಕರಣವನ್ನು
ಅನ್ವಯಿಸಬೇಕು"; ಜೊತೆಗೆ ಅವು ಸರಳ ಸ್ಟ್ರಿಂಗ್ ಹೋಲಿಕೆಯಿಂದ ಹೋಲಿಸುತ್ತವೆ, ಅಕ್ಷರಗಳ ಕೇಸ್ ಬದಲಾಯಿಸದೆ
ಅಥವಾ ಕೊನೆಯ ಸ್ಲ್ಯಾಶ್ ಅನ್ನು ಸಾಮಾನ್ಯೀಕರಿಸದೆ
([ದೃಢೀಕರಣ ಪ್ರತಿಕ್ರಿಯೆಯ ಮೌಲ್ಯೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ | ಕ್ಲೈಂಟ್‌ನ ಕ್ರಮ |
| --- | --- | --- |
| `true` | ಇದೆ | ದಾಖಲಿಸಿದ ಇಶ್ಯೂಯರ್‌ನೊಂದಿಗೆ ಹೋಲಿಸಿ |
| `true` | ಇಲ್ಲ | ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ನಿರಾಕರಿಸಿ |
| `false` ಅಥವಾ ಇಲ್ಲ | ಇದೆ | ದಾಖಲಿಸಿದ ಇಶ್ಯೂಯರ್‌ನೊಂದಿಗೆ ಹೋಲಿಸಿ |
| `false` ಅಥವಾ ಇಲ್ಲ | ಇಲ್ಲ | ಮುಂದುವರಿಯಿರಿ |

ಈ ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್‌ನ ಪರೀಕ್ಷೆಗಳು ಆ ಪಟ್ಟಿಯ ಪ್ರತಿಯೊಂದು ಸಾಲನ್ನೂ MCP Python SDK ವಿರುದ್ಧ ನಡೆಸುತ್ತವೆ
`validate_authorization_response_iss`; ಮತ್ತು ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ
ಯಾವುದೇ ಟೋಕನ್ ವಿನಂತಿಗೂ ಮೊದಲು ಕ್ಲೈಂಟ್ ನಿಲ್ಲುವುದನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ. ಇದರಲ್ಲಿನ TypeScript ಮಾದರಿ
[MCP ಭದ್ರತೆ](../../02-Security/samples/cimd-dcr-auth/README.md) ಅದೇ
ಪರಿಶೀಲನೆಗಳನ್ನು ಹೊಂದಿದೆ
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"ಇಶ್ಯೂಯರ್ ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ ಟೋಕನ್ ವಿನಿಮಯಕ್ಕೂ ಮೊದಲು ನಿಲ್ಲಿಸಬೇಕು".

> [!WARNING]
> ಟೋಕನ್‌ನ subject ಅದನ್ನು ಯಾರು ನೀಡಿದರು ಎಂಬುದನ್ನು ತಿಳಿಸುವುದಿಲ್ಲ. ID-JAG ಮತ್ತು ಪ್ರವೇಶ
> ಟೋಕನ್ ಎರಡೂ `00u-alice`ಬಗ್ಗೆ ಇರುತ್ತವೆ. ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಿ `iss`, `aud`ಅನ್ನು, ಮತ್ತು `typ`
> ಅನ್ನು ಒಟ್ಟಿಗೆ ಪರಿಶೀಲಿಸಿ; ನೀವು ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ ಇಶ್ಯೂಯರ್‌ಗಳನ್ನು ಮಾತ್ರ ನಂಬಿ.

## ಪ್ರತಿ ದೃಢೀಕರಣ ಸರ್ವರ್‌ಗೆ ಒಮ್ಮೆ ನೋಂದಾಯಿಸಿ

ಪ್ರತಿಯೊಂದು ಆಯ್ಕೆಯನ್ನೂ ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್‌ಗಳು "**ಮಾಡಬೇಕು**" ಈ ಕ್ರಮದಲ್ಲಿ ನೋಂದಾಯಿಸುವುದು
([ಕ್ಲೈಂಟ್ ನೋಂದಣಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. ಆ ದೃಢೀಕರಣ ಸರ್ವರ್‌ಗಾಗಿ ಪೂರ್ವನೋಂದಾಯಿತ ಕ್ಲೈಂಟ್ ಮಾಹಿತಿ.
2. ಕ್ಲೈಂಟ್ ID ಮೆಟಾಡೇಟಾ ಡಾಕ್ಯುಮೆಂಟ್ (CIMD), ದೃಢೀಕರಣ ಸರ್ವರ್ ಇದನ್ನು ಹೊಂದಿಸಿದಾಗ
   `client_id_metadata_document_supported`.
3. ಡೈನಾಮಿಕ್ ಕ್ಲೈಂಟ್ ನೋಂದಣಿ (DCR), ಇದನ್ನು ಈಗ ಹಳೆಯದು ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ; ಆದರೂ
   ಹಿಂದಿನ ಆವೃತ್ತಿಗಳೊಂದಿಗೆ ಹೊಂದಾಣಿಕೆಗಾಗಿ ಉಳಿಸಲಾಗಿದೆ.
4. ಬಳಕೆದಾರರನ್ನು ಕೇಳಿ.

ರುಜುವಾತುಗಳು ಅವನ್ನು ನೀಡಿದ ದೃಢೀಕರಣ ಸರ್ವರ್‌ಗೆ ಸೇರಿವೆ. ಕ್ಲೈಂಟ್‌ಗಳು
"**ಕಡ್ಡಾಯವಾಗಿ** ಆ ರುಜುವಾತುಗಳನ್ನು ನೀಡಿದ ನಿರ್ದಿಷ್ಟ ದೃಢೀಕರಣ ಸರ್ವರ್‌ಗೆ ಜೋಡಿಸಬೇಕು
ಆ ದೃಢೀಕರಣ ಸರ್ವರ್‌ನ `issuer` ಗುರುತಿಸುವಿಕೆಯ ಆಧಾರದ ಮೇಲೆ; ಮತ್ತು
"**ಮಾಡಬಾರದು** ಬೇರೆ ದೃಢೀಕರಣ ಸರ್ವರ್‌ನ ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳನ್ನು ಮರುಬಳಕೆ ಮಾಡುವುದು"
(ಅದೇ ಪುಟದಲ್ಲಿ, ದೃಢೀಕರಣ ಸರ್ವರ್ ಬಂಧನ).

ಇದರಲ್ಲಿ [ಪ್ರತಿಲಿಪಿ 07](transcripts/07-client-registration.md), ಟಿಪ್ಪಣಿಗಳ ಸರ್ವರ್
ಟೆನಂಟ್ 1 ರಿಂದ ಟೆನಂಟ್ 2 ಕ್ಕೆ ಬದಲಾಗುತ್ತದೆ. ಮೂರು ಡೆಸ್ಕ್‌ಟಾಪ್ ಕ್ಲೈಂಟ್‌ಗಳ ಬಳಿ ಟೆನಂಟ್ 1 ನೀಡಿದ `notes-desktop`,
ರುವುದರಿಂದ, ಯಾವುದೂ ಅದನ್ನು ಟೆನಂಟ್ 2 ಕ್ಕೆ ಕಳುಹಿಸುವುದಿಲ್ಲ:

- CIMD ಕ್ಲೈಂಟ್ ತನ್ನ HTTPS ಕ್ಲೈಂಟ್ ID ಅನ್ನು ಬಳಸುತ್ತದೆ; ಇದು CIMD ಬೆಂಬಲಿಸುವ ಯಾವುದೇ ದೃಢೀಕರಣ
  ಸರ್ವರ್‌ನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. ಅದು ನೋಂದಣಿ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಎಂದಿಗೂ ಕರೆಯುವುದಿಲ್ಲ.
- ಇದನ್ನು ಬಿಡುವ DCR ಕ್ಲೈಂಟ್ `application_type` ನಿರಾಕರಿಸಲ್ಪಡುತ್ತದೆ, ಏಕೆಂದರೆ OIDC
  ಅದನ್ನು `web` ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ; ಮತ್ತು `web` ಆ್ಯಪ್ ಲೂಪ್‌ಬ್ಯಾಕ್ ರಿಡೈರೆಕ್ಟ್ URI ಬಳಸಲು ಸಾಧ್ಯವಿಲ್ಲ. DCR
  ಕ್ಲೈಂಟ್‌ಗಳು "**ಕಡ್ಡಾಯವಾಗಿ** ಸೂಕ್ತವಾದುದನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸಬೇಕು `application_type`".
- ಇದನ್ನು ಕಳುಹಿಸುವ DCR ಕ್ಲೈಂಟ್ `application_type: "native"` ಯಶಸ್ವಿಯಾಗುತ್ತದೆ ಮತ್ತು
  ಹೊಸ ಕ್ಲೈಂಟ್ ID ಅನ್ನು ಟೆನಂಟ್ 2 ರ ಇಶ್ಯೂಯರ್ ಅಡಿಯಲ್ಲಿ ಸಂಗ್ರಹಿಸುತ್ತದೆ.

DCR ಮೂಲಕವೂ ಸೇವಾ ಗುರುತನ್ನು ಸೃಷ್ಟಿಸಲಾಗುವುದಿಲ್ಲ. ಈ ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್‌ನಲ್ಲಿನ ದೃಢೀಕರಣ ಸರ್ವರ್
ಇವುಗಳನ್ನು ಹೊಂದಿರುವ ಸಾರ್ವಜನಿಕ ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಮಾತ್ರ ನೋಂದಾಯಿಸುತ್ತದೆ `authorization_code` ಮತ್ತು
`refresh_token` ಅನುಮತಿಗಳನ್ನು; CIMD ಡಾಕ್ಯುಮೆಂಟ್ ತನ್ನಷ್ಟಕ್ಕೆ ತಾನೇ
`client_credentials`.

## ಸರ್ವರ್ ಪರಿಶೀಲಿಸಬಹುದಾದ ವಿನಂತಿ ಮೆಟಾಡೇಟಾವನ್ನು ಕಳುಹಿಸಿ

ಪ್ರತಿಲಿಪಿಗಳಲ್ಲಿನ ಪ್ರತಿಯೊಂದು MCP ವಿನಂತಿಯೂ ಹೊಂದಿರುತ್ತದೆ `Mcp-Method` ಮತ್ತು `Mcp-Name`
JSON-RPC ಬಾಡಿಯ ಜೊತೆಗೆ ಹೆಡರ್‌ಗಳನ್ನು
([ಸ್ಟ್ರೀಮಬಲ್ HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
ಫಿಕ್ಸ್ಚರ್ MCP ಸರ್ವರ್ ಟೋಕನ್ ಅನ್ನು ಪರಿಶೀಲಿಸಿ, ನಂತರ ಹೆಡರ್‌ಗಳು
ಬಾಡಿಗೆ ಹೊಂದಿಕೆಯಾಗದ ವಿನಂತಿಯನ್ನು HTTP `400` ಮತ್ತು JSON-RPC ದೋಷದೊಂದಿಗೆ ನಿರಾಕರಿಸುತ್ತದೆ `-32020`, ಯಾವುದನ್ನೂ
ಚಲಾಯಿಸುವ ಮೊದಲು. ಕಾರಣ
ಪ್ರತಿ `_meta` ವಿನಂತಿಯಲ್ಲೂ ಕ್ಲೈಂಟ್ ತನ್ನ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ ಮತ್ತು ಕ್ಲೈಂಟ್ ಮಾಹಿತಿಯನ್ನು
ಕಳುಹಿಸುತ್ತದೆ; ಯಾವುದೇ ಸೆಷನ್ ಅವುಗಳನ್ನು ನೆನಪಿಟ್ಟುಕೊಳ್ಳುವುದಿಲ್ಲ.

## ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್ ಅನ್ನು ಚಲಾಯಿಸಿ

ಅನುಸರಿಸಿ [Python ಪರಿಹಾರ](solution/python/README.md) ಸೆಟಪ್ ಮಾಡಲು, ನಂತರ
ಇಂದ ಡೆಮೊವನ್ನು ಚಲಾಯಿಸಿ `solution/python`:

```powershell
python -W error demo.py
```

ಡೆಮೊ ಎಂಟು ಸನ್ನಿವೇಶಗಳನ್ನು ಚಲಾಯಿಸಿ ಒಂದು JSON ವರದಿಯನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. ಕಮಿಟ್ ಮಾಡಿದ HTTP
ಪ್ರತಿಲಿಪಿಗಳು ಇದೇ ವಿನಂತಿಗಳನ್ನು ವೈರ್‌ನಲ್ಲಿ ತೋರಿಸುತ್ತವೆ:

| ಪ್ರತಿಲಿಪಿ | ಏನನ್ನು ಗಮನಿಸಬೇಕು |
| --- | --- |
| [01 ಬಳಕೆದಾರ ನಿಯೋಜನೆ](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` ರಿಡೈರೆಕ್ಟ್‌ನಲ್ಲಿ, ಇದಕ್ಕೆ ಹಂತ-ಹೆಚ್ಚಳ `notes:read notes:write` |
| [02 ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳು](transcripts/02-client-credentials.md) | ಕ್ಲೈಂಟ್ ಅಸರ್ಷನ್, `sub` ಇದಕ್ಕೆ ಸಮನಾಗಿರುತ್ತದೆ `client_id`, `403 user_delegation_required` |
| [03 ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ದೃಢೀಕರಣ](transcripts/03-enterprise-managed-authorization.md) | ಟೋಕನ್ ವಿನಿಮಯ `audience`, JWT bearer grant, MCP ಸರ್ವರ್ ID-JAG ಅನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ |
| [04 ಎಕ್ಸ್ಟೆನ್ಶನ್ ಪ್ರಕಟಿಸಿಲ್ಲ](transcripts/04-extension-not-advertised.md) | IdP ವಿನಂತಿ ಇಲ್ಲ, ದೃಢೀಕರಣ ಕೋಡ್ ಹರಿವಿಗೆ ಪರ್ಯಾಯ |
| [05 ಪಥವಿರುವ ಇಶ್ಯೂಯರ್ ಅನ್ವೇಷಣೆ](transcripts/05-pathful-issuer-discovery.md) | ಎರಡು `404` ಉತ್ತರಗಳು, ನಂತರ ಮೂರನೇ URL ನಲ್ಲಿನ ಮೆಟಾಡೇಟಾ |
| [06 ರಿಫ್ರೆಶ್ ಟೋಕನ್ ನಿರಾಕರಿಸಲಾಗಿದೆ](transcripts/06-refresh-token-declined.md) | `offline_access` ವಿನಂತಿಸಿದ, `notes:read` ಮಂಜೂರಾದ, ಮರು-ಅಧಿಕಾರೀಕರಣ |
| [07 ಕ್ಲೈಂಟ್ ನೋಂದಣಿ](transcripts/07-client-registration.md) | CIMD, ನಿರಾಕರಿಸಲಾದ DCR ವಿನಂತಿ, ನಂತರ `application_type` `native` |

### ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ

ವರದಿಯನ್ನು ಇಲ್ಲಿ ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸಲಾಗಿದೆ: ಕೆಲವು ಕೀಗಳನ್ನು ಬಿಟ್ಟಿದ್ದು, ತೋರಿಸಿರುವ ಪ್ರತಿಯೊಂದು ಮೌಲ್ಯವೂ
ಡೆಮೊಗೆ ನಿಖರವಾಗಿ ಹೊಂದುತ್ತದೆ. ಈ ಬ್ಲಾಕ್ ಅನ್ನು ಇದರೊಂದಿಗೆ ಹೋಲಿಸುವ ಪರೀಕ್ಷೆ `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## ವರ್ತನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಇಂದ `solution/python`, ಚಲಾಯಿಸಿ:

```powershell
python -W error -m pytest -q
```

33 ಪರೀಕ್ಷೆಗಳು ಯಶಸ್ವಿಯಾಗುತ್ತವೆ ಎಂದು ನಿರೀಕ್ಷಿಸಿ. ಪ್ರತಿಯೊಂದು ಪರೀಕ್ಷೆಯ ಅಂತ್ಯದಲ್ಲಿ ಆಡಿಟ್ ನಡೆಯುತ್ತದೆ; ಅದು ವಿನಂತಿ
ಲಾಗ್ ಅನ್ನು ಓದಿ, ನೀಡಲಾದ ಅಥವಾ ಸ್ವೀಕರಿಸಲಾದ ಪ್ರತಿಯೊಂದು ಟೋಕನ್ ಅನ್ನು ಪರಿಶೀಲಿಸಿ, ಅದನ್ನು
ಸಂರಚನೆಯಿಂದ ತೆಗೆದುಕೊಂಡ ಮಿತಿಗಳೊಂದಿಗೆ ಹೋಲಿಸುತ್ತದೆ: ಪ್ರತಿಯೊಂದು MCP ಸರ್ವರ್ ವ್ಯಾಖ್ಯಾನಿಸುವ ಸ್ಕೋಪ್‌ಗಳು, ಪ್ರತಿಯೊಂದು
ಸೇವೆಯ ಅನುಮತಿಗಳು ಮತ್ತು ಪ್ರತಿಯೊಂದು ಗುಂಪಿನ IdP ನೀತಿ. ರಿಫ್ರೆಶ್ ಅನ್ನು ಅದು ಬಂದಿರುವ
ಅನುಮತಿಯೊಂದಿಗೂ ಹೋಲಿಸಲಾಗುತ್ತದೆ. ಹೀಗಾಗಿ, ಯಾವುದೇ ಪ್ರವಾಹವು ಸದ್ದಿಲ್ಲದೆ ಪ್ರವೇಶವನ್ನು
ವಿಸ್ತರಿಸಿದರೂ ಯಾವ ಪರೀಕ್ಷೆಯೂ ಯಶಸ್ವಿಯಾಗುವುದಿಲ್ಲ; ಪ್ರತಿಯೊಂದು ರೀತಿಯ ವಿಸ್ತರಣೆಯನ್ನೂ ಆಡಿಟ್ ಪತ್ತೆಹಚ್ಚುತ್ತದೆ ಎಂಬುದನ್ನು ಮೆಟಾ-ಪರೀಕ್ಷೆ ಸಾಬೀತುಪಡಿಸುತ್ತದೆ.

| ಮಾನದಂಡ | ಪರೀಕ್ಷೆ |
| --- | --- |
| ID-JAG ವಿನಿಮಯ ಚಿತ್ರದಲ್ಲಿನ ಇಶ್ಯೂಯರ್‌ಗಳು ಮತ್ತು ಆಡಿಯನ್ಸ್‌ಗಳು ನೈಜ ಟೋಕನ್‌ಗಳಿಗೆ ಹೊಂದುತ್ತವೆ | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳ ಒಪ್ಪಂದದ ಚಿತ್ರದಲ್ಲಿನ ಇಶ್ಯೂಯರ್‌ಗಳು ಮತ್ತು ಆಡಿಯನ್ಸ್‌ಗಳು ನೈಜ ಟೋಕನ್‌ಗಳಿಗೆ ಹೊಂದುತ್ತವೆ | `test_c1_client_credentials_contract_issuers_and_audiences` |
| ಸೇವಾ ಗುರುತು ಮತ್ತು ಬಳಕೆದಾರ ಪ್ರತಿನಿಧೀಕರಣದ ಕೋಷ್ಟಕವು ಫಿಕ್ಚರ್‌ಗಳಿಗೆ ಹೊಂದುತ್ತದೆ | `test_c2_service_identity_versus_user_delegation_table` |
| ಸ್ಥಳೀಯ ಮೆಟಾಡೇಟಾ ಮಾತ್ರ; ಸಾಕೆಟ್‌ಗಳನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಲಾಗಿದೆ | `test_c3_all_metadata_comes_from_local_fixtures` |
| ಪಥವಿರುವ ಇಶ್ಯೂಯರ್: SEP-2351 ಕ್ರಮದಲ್ಲಿ ಮೊದಲು ಸೇರಿಸುವುದು, ನಂತರ ಸೇರಿಸಿ ಮುಂದುವರಿಸುವುದು | `test_c4_pathful_issuer_insertion_then_appending_order` |
| ಅಧಿಕಾರ ಸರ್ವರ್ ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಅನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ; ಕ್ಲೈಂಟ್ ಅದೇ ಸ್ಕೋಪ್‌ಗಳೊಂದಿಗೆ ಮರು-ಅಧಿಕಾರ ಪಡೆಯುತ್ತದೆ | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE ಬಳಸಿ ಬಳಕೆದಾರ ಪ್ರತಿನಿಧೀಕರಣ ಮತ್ತು `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| ಮೂರು ಪ್ರತ್ಯೇಕ ಆಡಿಯನ್ಸ್‌ಗಳು; MCP ಸರ್ವರ್ ಎಂದಿಗೂ ID-JAG ಅನ್ನು ಸ್ವೀಕರಿಸುವುದಿಲ್ಲ | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ತಪ್ಪಾದ ಆಡಿಯನ್ಸ್‌ನ ಟೋಕನ್ ಅನ್ನು ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ | `test_wrong_audience_token_rejected` |
| EMA ಘೋಷಿಸದಿದ್ದಾಗ ಪರ್ಯಾಯ ಕ್ರಮ | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು ಬೆಂಬಲಿತವಾಗಿಲ್ಲ | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ಟೋಕನ್ ವಿನಂತಿಗೂ ಮೊದಲು ಹೊಂದಿಕೆಯಾಗದಿರುವುದನ್ನು ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| ಮೂರು ಇಶ್ಯೂಯರ್ ಪರಿಶೀಲನೆಗಳು ಪ್ರತ್ಯೇಕವಾಗಿವೆ | `test_three_issuer_checks_are_distinct` |
| ರಿಫ್ರೆಶ್ ಎಂದಿಗೂ ಸ್ಕೋಪ್ ಅನ್ನು ವಿಸ್ತರಿಸುವುದಿಲ್ಲ | `test_refresh_never_broadens_scope` |
| EMA ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ನ ಬದಲಿಗೆ ಹೊಸ ID-JAG ಮೂಲಕ ನವೀಕರಿಸುತ್ತದೆ | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| ಅಧಿಕಾರ ಸರ್ವರ್ ಕೆಟ್ಟ ID-JAGಗಳನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ: ತಪ್ಪಾದ `aud`, `resource`, `client_id`, `typ`, ಅಥವಾ ಸಹಿ ಕೀ, ಅವಧಿ ಮೀರಿದ, ವಿಷಯವಿಲ್ಲದ, ಅಥವಾ ID-JAG ಮಿತಿಗಿಂತ ಮೀರಿದ ಸ್ಕೋಪ್ | `test_as_rejects_id_jag_claim_violations` |
| ಟೋಕನ್ ವಿನಿಮಯದ ವೇಳೆ IdP ಗುಂಪು ನೀತಿ ಮತ್ತು ಆಡಿಯನ್ಸ್ ನಿಯಮಗಳನ್ನು ಅನ್ವಯಿಸುತ್ತದೆ | `test_idp_enforces_policy_on_token_exchange` |
| ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು ಪ್ರತಿಯೊಂದು ಸೇವೆಯ ಅನುಮತಿಯೊಳಗೇ ಇರುತ್ತವೆ | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| ಎರಡೂ ಟೋಕನ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು ಅನೇಕ ಕ್ಲೈಂಟ್ ದೃಢೀಕರಣ ವಿಧಾನಗಳನ್ನು HTTP 400 ದೋಷದೊಂದಿಗೆ ನಿರಾಕರಿಸುತ್ತವೆ `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` ಮತ್ತು `Mcp-Name` ಬಾಡಿಗೆ ಹೊಂದಿಕೆಯಾಗಬೇಕು | `test_mcp_request_headers_must_match_body` |
| ಇಶ್ಯೂಯರ್‌ನ ಆಧಾರದಲ್ಲಿ ಕೀ ಮಾಡಿದ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು | `test_credentials_keyed_by_issuer_after_server_moves` |
| ನೋಂದಣಿ ಕ್ರಮ, CIMD ಮತ್ತು DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK ಪೂರೈಕೆದಾರರು ಫಿಕ್ಚರ್‌ಗಳೊಂದಿಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಾರೆ | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| ವಿಸ್ತರಣೆಯನ್ನು ಆಡಿಟ್ ಪತ್ತೆಹಚ್ಚುತ್ತದೆ | `test_audit_detects_each_kind_of_broadening` |
| ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ಗಳು ಮತ್ತು ಈ README ಫಿಕ್ಚರ್‌ಗಳಿಗೆ ಹೊಂದುತ್ತವೆ | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

ಈ [TypeScript ಪೋರ್ಟ್](solution/typescript/README.md) ಪರೀಕ್ಷೆಗಳನ್ನು ಇದರೊಂದಿಗೆ ಚಲಾಯಿಸುತ್ತದೆ
ಅದೇ ಆಡಿಟ್. ಇಂದ `solution/typescript`, ಚಲಾಯಿಸಿ `npm ci`, `npm run build`, ಮತ್ತು
`npm test`. ಇವು ಮೂರು ಆಡಿಯನ್ಸ್‌ಗಳು, ತಪ್ಪಾದ ಆಡಿಯನ್ಸ್‌ನ ನಿರಾಕರಣೆ,
ಪರ್ಯಾಯ ಕ್ರಮ ಮತ್ತು ಅದರ ಸರಿಯಾದ ವೈಫಲ್ಯ, RFC 9207 `iss` ಹೊಂದಿಕೆಯಾಗದಿರುವಿಕೆ, ನಿರಾಕರಿಸಲಾದ
ರಿಫ್ರೆಶ್ ಟೋಕನ್, ಪಥವಿರುವ ಡಿಸ್ಕವರಿ ಮತ್ತು ಇಶ್ಯೂಯರ್‌ನ ಆಧಾರದಲ್ಲಿ ಕೀ ಮಾಡಿದ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿವೆ.

## ನೈಜ ಟೆನೆಂಟ್‌ನಲ್ಲಿ ಪ್ರಯತ್ನಿಸಿ

ನೈಜ ಗುರುತು ಪೂರೈಕೆದಾರರ ವಿರುದ್ಧ ಈ ಪ್ರಯೋಗವನ್ನು ಪುನರಾವರ್ತಿಸಲು, ಮೊದಲು ಅದರ ಪ್ರಕಟಿತ
ಮೆಟಾಡೇಟಾವನ್ನು ಪರಿಶೀಲಿಸಿ. ಇವುಗಳನ್ನು ನೋಡಿ: `authorization_grant_profiles_supported` MCP ಯಲ್ಲಿನ
ಅಧಿಕಾರ ಸರ್ವರ್‌ನಲ್ಲಿ ಮತ್ತು `identity_chaining_requested_token_types_supported`
IdP ಯಲ್ಲಿ. ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಇಲ್ಲದಿದ್ದರೆ, ಆ ಪೂರೈಕೆದಾರ EMA ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ; ನಿಮ್ಮ
ಕ್ಲೈಂಟ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 04ರಲ್ಲಿರುವಂತೆ ಪರ್ಯಾಯ ಕ್ರಮಕ್ಕೆ ಹೋಗಬೇಕು. ನಂತರ ಡಿಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳನ್ನು
ಇದರಲ್ಲಿನ ಕೋಷ್ಟಕದೊಂದಿಗೆ ಹೋಲಿಸಿ: [ಪ್ರಯೋಗದಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಟೋಕನ್](#every-token-in-the-lab).

> [!NOTE]
> ಈ ಪ್ರಯೋಗವನ್ನು Microsoft Entra ID, Okta ಅಥವಾ ಬೇರೆ ಯಾವುದೇ
> ಹೋಸ್ಟ್ ಮಾಡಲಾದ IdP ವಿರುದ್ಧ ನಡೆಸಿಲ್ಲ. ನಿರ್ದಿಷ್ಟ ಪೂರೈಕೆದಾರ ID-JAGಗಳನ್ನು ನೀಡುತ್ತದೆಯೇ ಮತ್ತು ಯಾವ ಕ್ಲೇಮ್‌ಗಳೊಂದಿಗೆ ನೀಡುತ್ತದೆ ಎಂಬುದು
> **ಪರಿಶೀಲಿಸದಿರುವುದು** ಇಲ್ಲಿ. ನೈಜ ಟೆನೆಂಟ್‌ನೊಂದಿಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಬಳಕೆದಾರ ಪ್ರತಿನಿಧೀಕರಣದ ಸಂರಚನೆಯನ್ನು [Entra ID ಪಾಠ](../mcp-security-entra/README.md)
> ತೋರಿಸುತ್ತದೆ.

## ಈ ಪ್ರಯೋಗವು ಪರಿಶೀಲಿಸದಿರುವ ಸಂಗತಿಗಳು

ಇವು ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ನಡೆಸದ ವಿಷಯಗಳು; ಪ್ರತಿಯೊಂದನ್ನೂ **ಪರಿಶೀಲಿಸದಿರುವುದು**:

- ಎಂದು ಗುರುತಿಸಲಾಗಿದೆ. Microsoft Entra ID ಮತ್ತು Okta ಸೇರಿದಂತೆ ನೈಜ ಗುರುತು ಪೂರೈಕೆದಾರರ ವರ್ತನೆ.
- ನೈಜ ನೆಟ್‌ವರ್ಕಿಂಗ್ ಮತ್ತು TLS. ಎಲ್ಲ ವಿನಂತಿಗಳೂ ಪ್ರಕ್ರಿಯೆಯೊಳಗಿನ ಫಂಕ್ಷನ್ ಕರೆಗಳಾಗಿವೆ.
- TypeScript ಪೋರ್ಟ್‌ನಲ್ಲಿ ಪುನರಾವರ್ತಿಸದ Python ಪ್ರಯೋಗದ ಕೆಲವು ಭಾಗಗಳು; ಉದಾಹರಣೆಗೆ
  SDK ಪೂರೈಕೆದಾರ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು CIMD ಹಾಗೂ DCR ನೋಂದಣಿ. ಅವುಗಳ ಪಟ್ಟಿಯನ್ನು README ನೀಡುತ್ತದೆ.
- ಈ READMEಯ Markdown ಲಿಂಟ್ ಪರಿಶೀಲನೆ ಮತ್ತು Mermaid ರೆಂಡರಿಂಗ್.
- ಸಂಪೂರ್ಣ MCP ಸರ್ವರ್ ಅನುಸರಣೆ. ಫಿಕ್ಚರ್ ಸರ್ವರ್ `tools/call` ಮಾತ್ರಕ್ಕೆ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ.
  ಅದರ ಸಾಮರ್ಥ್ಯಗಳ ಆಬ್ಜೆಕ್ಟ್ ಎಂದರೆ ಒಂದು `server/discover` ಫಲಿತಾಂಶದಲ್ಲಿ ಇರಬಹುದಾದುದೇ,
  ಆದರೆ ಅದು `server/discover` ವಿಧಾನವನ್ನು ಸೇವೆಗೊಳಿಸುವುದಿಲ್ಲ.
- ಟೋಕನ್ ವಿನಿಮಯದ ವಿಷಯವಾಗಿ SAML ಅಸರ್ಷನ್‌ಗಳು ಅಥವಾ IdP ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು.
- ಉತ್ಪಾದನಾ ಕೀ ನಿರ್ವಹಣೆ. ಫಿಕ್ಚರ್‌ಗಳು ಪ್ರಾರಂಭದ ವೇಳೆ ತಾತ್ಕಾಲಿಕ ಕೀಗಳನ್ನು ರಚಿಸುತ್ತವೆ.

## ಇದು ಇತರ ಪಾಠಗಳಿಗೆ ಹೇಗೆ ಸಂಬಂಧಿಸಿದೆ

- [MCP ಭದ್ರತೆ](../../02-Security/README.md) MCPಗಾಗಿ OAuth ಅನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ ಮತ್ತು ಅದರಲ್ಲಿ
  TypeScript CIMD ಮತ್ತು DCR ಮಾದರಿ ಇದೆ.
- [Entra ID](../mcp-security-entra/README.md) ಬಳಕೆದಾರ ಪ್ರತಿನಿಧೀಕರಣಕ್ಕಾಗಿ ಸಾಮಾನ್ಯ Entra ಪ್ರವೇಶ
  ಟೋಕನ್‌ಗಳನ್ನು ನೀಡುತ್ತದೆ. ಅದು ID-JAG ವಿನಿಮಯವನ್ನು ತೋರಿಸುವುದಿಲ್ಲ.
- [OAuth 2.0 ಡೆಮೊ](../mcp-oauth2-demo/README.md) Spring ಅಧಿಕಾರ
  ಸರ್ವರ್ ಅನ್ನು `client_credentials`ಇದರೊಂದಿಗೆ ಚಲಾಯಿಸುತ್ತದೆ. ಇದು ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳ
  ವಿಸ್ತರಣೆಯ ಒಪ್ಪಂದಕ್ಕಿಂತ ಹಿಂದಿನದು; ಉದಾಹರಣೆಗೆ ಕ್ಲೈಂಟ್ ಅಸರ್ಷನ್ ಆಡಿಯನ್ಸ್.

## ಮೂಲಗಳ ಪರಿಶೀಲನೆ

ಕೆಳಗಿನ ಪ್ರಕಟಿತ ಪುಟಗಳೊಂದಿಗೆ 2026-12-03ರಂದು ಪರಿಶೀಲಿಸಲಾಗಿದೆ. ಎರಡೂ ಅಧಿಕಾರ
ವಿಸ್ತರಣೆಗಳನ್ನು **ಸ್ಥಿರ** ಎಂದು
[ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನದಲ್ಲಿ](https://modelcontextprotocol.io/extensions/overview).

### ಪ್ರಮಾಣಕ ಮೂಲಗಳು

| ವಿಷಯ | ಮೂಲ | ಸ್ಥಿತಿ |
| --- | --- | --- |
| EMA: ಟೋಕನ್ ವಿನಿಮಯ `audience` ಮತ್ತು `resource` (ಕಡ್ಡಾಯ), ಪ್ರವೇಶ ಟೋಕನ್ ಆಡಿಯನ್ಸ್ (ಕಡ್ಡಾಯ), ಇದರ ಮೂಲಕ ಡಿಸ್ಕವರಿ `authorization_grant_profiles_supported` | [EMA ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA ನಿರ್ದಿಷ್ಟೀಕರಣ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) ವಿಭಾಗಗಳು 4, 5.1, 6 | SEP-990, ಸ್ಥಿರ |
| ID-JAG ಸ್ವರೂಪ, `typ` `oauth-id-jag+jwt`, ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಇಲ್ಲ (ಮಾಡಬಾರದು), IdP ಮೆಟಾಡೇಟಾ | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) ವಿಭಾಗಗಳು 4.4.1, 4.4.3, 7 | IETF ಇಂಟರ್ನೆಟ್-ಡ್ರಾಫ್ಟ್ |
| ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು: ಅಸರ್ಷನ್ `iss`, `sub`, ಮತ್ತು `aud` (ಇಶ್ಯೂಯರ್ ಮಾತ್ರ), ಕ್ಲೈಂಟ್ ಸಾಮರ್ಥ್ಯವು `_meta`ಯಲ್ಲಿ, ಐಚ್ಛಿಕ ಸರ್ವರ್ ಪ್ರಕಟಣೆ | [OAuth ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [ನಿರ್ದಿಷ್ಟೀಕರಣ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, ಸ್ಥಿರ |
| ವಿಸ್ತರಣೆಗಳಿಗೆ ಆಯ್ಕೆಯಿಂದ ಸಮ್ಮತಿ ನೀಡಬಹುದು; ಬೆಂಬಲವಿಲ್ಲದಿದ್ದರೆ ಪರ್ಯಾಯ ಕ್ರಮಕ್ಕೆ ಹೋಗಿ ಅಥವಾ ನಿರಾಕರಿಸಿ | [ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | ಪ್ರಸ್ತುತ |
| ಪಥವಿರುವ ಇಶ್ಯೂಯರ್ ಡಿಸ್ಕವರಿ ಕ್ರಮ (ಕಡ್ಡಾಯ), ಮೆಟಾಡೇಟಾದಲ್ಲಿನ ನಿಖರ ಇಶ್ಯೂಯರ್ (ಕಡ್ಡಾಯ) | [ಅಧಿಕಾರ ಸರ್ವರ್ ಡಿಸ್ಕವರಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (ಅನುಮತಿಸಬಹುದು), ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಇದೆ ಎಂದು ಊಹಿಸಬಾರದು (ಮಾಡಬಾರದು), ಸಂಪನ್ಮೂಲ ಮೆಟಾಡೇಟಾದಲ್ಲಿ ಇರಬಾರದು (ಮಾಡಬಾರದು) | [ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| ಹೆಚ್ಚುವರಿ ಹಂತದ ವಿನಂತಿಯಲ್ಲಿ ಸ್ಕೋಪ್‌ಗಳ ಒಕ್ಕೂಟ ಇರಬೇಕು | [ಹೆಚ್ಚುವರಿ ಹಂತದ ಅಧಿಕಾರೀಕರಣ ಪ್ರವಾಹ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| ಅಧಿಕಾರ ಪ್ರತಿಕ್ರಿಯೆ `iss` ಮೌಲ್ಯೀಕರಣ (ಕಡ್ಡಾಯ), ಸಾಮಾನ್ಯೀಕರಣ ಬೇಡ (ಮಾಡಬಾರದು) | [ಅಧಿಕಾರ ಪ್ರತಿಕ್ರಿಯೆಯ ಮೌಲ್ಯೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| ನೋಂದಣಿ ಕ್ರಮ (ಮಾಡಬೇಕು), `application_type` (ಕಡ್ಡಾಯ), ಇಶ್ಯೂಯರ್‌ನ ಆಧಾರದಲ್ಲಿ ಕೀ ಮಾಡಿದ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು (ಕಡ್ಡಾಯ) | [ಕ್ಲೈಂಟ್ ನೋಂದಣಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR ಅಸಮ್ಮತಗೊಂಡಿದೆ |
| ರಿಫ್ರೆಶ್ ಸ್ಕೋಪ್ ಅನ್ನು ವಿಸ್ತರಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ | [RFC 6749 ವಿಭಾಗ 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| ಮೆಟಾಡೇಟಾ URLಗಳು ಮತ್ತು ಇಶ್ಯೂಯರ್ ಹೊಂದಿಕೆಯಾಗಬೇಕು | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) ವಿಭಾಗಗಳು 3.1 ಮತ್ತು 3.3 | RFC |
| ಪ್ರವೇಶ ಟೋಕನ್ `typ` `at+jwt` ಮತ್ತು `iss` ಮತ್ತು `aud` ಪರಿಶೀಲನೆಗಳು | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) ವಿಭಾಗ 4 | RFC |
| ಟೋಕನ್ ವಿನಿಮಯ, JWT bearer grant ಮತ್ತು ಕ್ಲೈಂಟ್ ಅಸರ್ಷನ್‌ಗಳು, PKCE, ಸಂಪನ್ಮೂಲ ಸೂಚಕಗಳು, ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲ ಮೆಟಾಡೇಟಾ | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### ಪ್ರಯೋಗಾಲಯದ ಅಭ್ಯಾಸ, ನಿರ್ದಿಷ್ಟೀಕರಣವಲ್ಲ

- ಈ `user_delegation_required` ದೋಷ ಮತ್ತು ಸೇವಾ ಟೋಕನ್‌ಗಳು ಬಳಕೆದಾರ ಪರಿಕರಗಳನ್ನು ಬಳಸಬಾರದು ಎಂಬ ನಿಯಮ
  ಈ ಪ್ರಯೋಗಾಲಯದ ಸರ್ವರ್ ನೀತಿಗಳಾಗಿವೆ.
- IdPಯ ಗುಂಪು ನೀತಿ, ಪ್ರತಿ ಸೇವೆಯ ಸ್ಕೋಪ್ ಅನುಮತಿಗಳು ಮತ್ತು
  ಬಿಡಲು ಅಧಿಕಾರ ಸರ್ವರ್ ಕೈಗೊಳ್ಳುವ ನಿರ್ಧಾರ `offline_access` ಫಿಕ್ಚರ್ ಸಂರಚನೆಗಳಾಗಿವೆ.
- ರಿಫ್ರೆಶ್ ಟೋಕನ್ ನಿರಾಕರಿಸಿದ ನಂತರ ಅದೇ ಸ್ಕೋಪ್‌ಗಳೊಂದಿಗೆ ಮರು-ಅಧಿಕಾರ ಪಡೆಯುವುದು ಸುರಕ್ಷಿತ
  ಅಭ್ಯಾಸವಾಗಿದ್ದು, ಮೇಲಿನ ಕಡ್ಡಾಯ ನಿಷೇಧದಿಂದ ಬಂದಿದೆ. ಕ್ಲೈಂಟ್ ಮುಂದೇನು ಮಾಡಬೇಕು ಎಂದು ನಿರ್ದಿಷ್ಟೀಕರಣ
  ಸೂಚಿಸುವುದಿಲ್ಲ.
- ಬಳಕೆದಾರ ವಿಷಯಕ್ಕೆ ಹೊಂದುವ ಕ್ಲೈಂಟ್ ID ಅನ್ನು ನಿರಾಕರಿಸುವುದು, ಮರುಬಳಸಿದ ಅಸರ್ಷನ್‌ಗಳನ್ನು ತಿರಸ್ಕರಿಸುವುದು
  ಮತ್ತು ಅಸರ್ಷನ್‌ನ ಅವಧಿಯನ್ನು 300 ಸೆಕೆಂಡುಗಳಿಗೆ ಮಿತಿಗೊಳಿಸುವುದು ಭದ್ರತಾ ಬಲವರ್ಧನೆಯ
  ಆಯ್ಕೆಗಳಾಗಿವೆ.
- `X-Fixture-User` ಬ್ರೌಸರ್ ಸೆಷನ್‌ಗೆ ಬದಲಿಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. ನೈಜ ಅಧಿಕಾರ ಸರ್ವರ್‌ಗಳು
  ಕುಕೀಗಳು ಮತ್ತು ಸೈನ್-ಇನ್ ಪುಟವನ್ನು ಬಳಸುತ್ತವೆ.

ಹಿಂದಿರುಗಿ [ಮುಂದುವರಿದ ವಿಷಯಗಳು](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# ಈ ಟೋಕನ್ ಅನ್ನು ಯಾರು ನೀಡಿದರು, ಮತ್ತು ಅದು ಯಾರಿಗಾಗಿ?

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಳ್ಳುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಪ್ರತಿಯೊಂದು ಪ್ರವೇಶ ಟೋಕನ್ ಎರಡು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ: ಅದನ್ನು ಯಾರು ನೀಡಿದರು, ಮತ್ತು ಅದು ಯಾರಿಗಾಗಿ?
ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ, MCP ಸರ್ವರ್‌ಗಾಗಿ ಟೋಕನ್ ಪಡೆಯುವ ಮೂರು ವಿಧಾನಗಳನ್ನು ನೀವು ಸ್ಥಳೀಯ ಫಿಕ್ಚರ್‌ಗಳ ವಿರುದ್ಧ
ಒಟ್ಟೊಟ್ಟಿಗೆ ಪ್ರಯತ್ನಿಸುತ್ತೀರಿ. ನಂತರ ಪ್ರತಿಯೊಂದು ಟೋಕನ್‌ನ ಇಶ್ಯೂಯರ್ (`iss`), ಸಬ್ಜೆಕ್ಟ್
(`sub`), ಮತ್ತು ಆಡಿಯನ್ಸ್ (`aud`)ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತೀರಿ; ಈ ಎರಡರಲ್ಲಿ ಯಾವುದಾದರೂ ಪ್ರಶ್ನೆಗೆ
ತಪ್ಪು ಉತ್ತರ ನೀಡುವ ಟೋಕನ್‌ಗಳನ್ನು ಸರ್ವರ್‌ಗಳು ತಿರಸ್ಕರಿಸುವುದನ್ನು ನೋಡುತ್ತೀರಿ.

ಕಚೇರಿ ಕಟ್ಟಡವನ್ನು ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ. ಒಂದು **ಸಂದರ್ಶಕರ ಬ್ಯಾಡ್ಜ್** ಬಳಕೆದಾರರ ನಿಯೋಜನೆ: ಸ್ವಾಗತ ಕಚೇರಿಯು
ಒಬ್ಬ ಅತಿಥಿ ಸೈನ್ ಇನ್ ಮಾಡಿದ ನಂತರ, ಒಬ್ಬ ಅತಿಥಿಗಾಗಿ, ಒಂದೇ ಮಹಡಿಗೆ ಅದನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. ಒಂದು **ವಿತರಣಾ
ವಾಹನ ಪಾಸ್** ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು: ಅದು ವಾಹನವನ್ನು ಒಳಗೆ ಬಿಡುತ್ತದೆ, ಆದರೆ ಅದರ ಹಿಂದೆ ಯಾರೂ ಇರುವುದಿಲ್ಲ,
ಆದ್ದರಿಂದ ಅದು ಯಾರ ಕಚೇರಿಯನ್ನೂ ತೆರೆಯಲಾರದು. ಒಂದು **ಉದ್ಯೋಗಿ ಬ್ಯಾಡ್ಜ್** ಮುಖ್ಯ ಕಚೇರಿಯಿಂದ ನೀಡಲ್ಪಟ್ಟದ್ದು
ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ದೃಢೀಕರಣ (EMA): ಮುಖ್ಯ ಕಚೇರಿಯು
ಉದ್ಯೋಗಿಗೆ ಭರವಸೆ ನೀಡುತ್ತದೆ, ಮತ್ತು ಸ್ಥಳೀಯ ಸ್ವಾಗತ ಕಚೇರಿಯು ಆ ಪತ್ರವನ್ನು ಮಹಡಿ ಬ್ಯಾಡ್ಜ್‌ಗೆ ಬದಲಿಸುತ್ತದೆ. ಯಾರೂ
ಮುಖ್ಯ ಕಚೇರಿಯ ಪತ್ರವನ್ನು ನೇರವಾಗಿ ಬಾಗಿಲು ತೆರೆಯಲು ಬಳಸುವುದಿಲ್ಲ.

ಈ ಪ್ರಯೋಗಾಲಯವು ಎರಡು Stable ದೃಢೀಕರಣ ವಿಸ್ತರಣೆಗಳು, ಕ್ಲೈಂಟ್‌ಗಳು ಮೆಟಾಡೇಟಾವನ್ನು
ಹುಡುಕುವ ವಿಧಾನದಲ್ಲಿನ ಒಂದು ಬದಲಾವಣೆ, ಮತ್ತು ಟೋಕನ್‌ಗಳ ದುರುಪಯೋಗವನ್ನು ತಡೆಯುವ ಪರಿಶೀಲನೆಗಳನ್ನು ಒಳಗೊಂಡಿದೆ:

- [ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ದೃಢೀಕರಣ](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [ದೃಢೀಕರಣ ಸರ್ವರ್ ಅನ್ವೇಷಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  ಪಾತ್ ಹೊಂದಿರುವ ಇಶ್ಯೂಯರ್‌ಗಳಿಗಾಗಿ (SEP-2351)
- [ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ಅವನ್ನು ನೀಡಲು ದೃಢೀಕರಣ ಸರ್ವರ್ ನಿರಾಕರಿಸಬಹುದು (SEP-2207)
- ದೃಢೀಕರಣ ಪ್ರತಿಕ್ರಿಯೆಯ ಇಶ್ಯೂಯರ್ ಪರಿಶೀಲನೆಗಳು
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), ಮತ್ತು ಕ್ಲೈಂಟ್
  ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳನ್ನು ಪ್ರತಿ ಇಶ್ಯೂಯರ್‌ಗೆ ಪ್ರತ್ಯೇಕವಾಗಿ ಸಂಗ್ರಹಿಸುವುದು

> [!IMPORTANT]
> ಇಲ್ಲಿರುವ ಎಲ್ಲವೂ ಬೋಧನಾ ಫಿಕ್ಚರ್‌ಗಳಾಗಿವೆ. ಐಡೆಂಟಿಟಿ ಪ್ರೊವೈಡರ್, ದೃಢೀಕರಣ
> ಸರ್ವರ್‌ಗಳು ಮತ್ತು MCP ಸರ್ವರ್‌ಗಳು, ತಾತ್ಕಾಲಿಕ ES256 ಕೀಗಳು ಮತ್ತು ಸ್ಥಿರ ಗಡಿಯಾರವನ್ನು ಬಳಸಿ ಟೋಕನ್‌ಗಳಿಗೆ ಸಹಿ ಮಾಡುವ Python ಆಬ್ಜೆಕ್ಟ್‌ಗಳಾಗಿವೆ.
> ವಿನಂತಿಗಳು ಪ್ರಕ್ರಿಯೆಯಿಂದ ಹೊರಹೋಗುವುದಿಲ್ಲ. ಈ ಫಿಕ್ಚರ್‌ಗಳನ್ನು ಉತ್ಪಾದನಾ ವ್ಯವಸ್ಥೆಯಲ್ಲಿ ಬಳಸಬೇಡಿ.
> ಬದಲಿಗೆ ನಿಮ್ಮ ಐಡೆಂಟಿಟಿ ಪ್ರೊವೈಡರ್ ಮತ್ತು MCP SDK ಬಳಸಿ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

- ಮೂರು ಫ್ಲೋಗಳನ್ನು ಚಿತ್ರಿಸಿ: authorization code ಮತ್ತು PKCE ಬಳಸಿ ಬಳಕೆದಾರರ ನಿಯೋಜನೆ,
  ಯಂತ್ರದಿಂದ ಯಂತ್ರಕ್ಕೆ (M2M) ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳ ವಿಸ್ತರಣೆಯೊಂದಿಗೆ, ಮತ್ತು EMA ಮೂಲಕ
  ಐಡೆಂಟಿಟಿ ಅಸರ್ಷನ್ ಅನ್ನು ಪ್ರವೇಶ ಟೋಕನ್‌ಗೆ ವಿನಿಮಯ ಮಾಡುವುದು.
- ಪ್ರತಿಯೊಂದು ಫ್ಲೋದಲ್ಲಿನ ಪ್ರತಿ ಟೋಕನ್‌ನ ಇಶ್ಯೂಯರ್, ಸಬ್ಜೆಕ್ಟ್ ಮತ್ತು ಆಡಿಯನ್ಸ್ ಅನ್ನು ಹೆಸರಿಸಿ, ಮತ್ತು
  ID ಟೋಕನ್, ID-JAG ಮತ್ತು ಪ್ರವೇಶ ಟೋಕನ್‌ಗಳಿಗೆ ಮೂರು
  ಬೇರೆ ಬೇರೆ ಆಡಿಯನ್ಸ್‌ಗಳು ಏಕೆ ಇವೆ ಎಂಬುದನ್ನು ವಿವರಿಸಿ.
- ಸೇವಾ ಐಡೆಂಟಿಟಿಯನ್ನು, ಎಂಟರ್‌ಪ್ರೈಸ್
  ಐಡೆಂಟಿಟಿ ಪ್ರೊವೈಡರ್ ಮೂಲಕ ನಿಯೋಜಿಸಲಾದ ಬಳಕೆದಾರರೊಂದಿಗೆ ಹೋಲಿಸಿ (IdP).
- ದೃಢೀಕರಣ ಸರ್ವರ್ ವಿಸ್ತರಣೆಯನ್ನು ಪ್ರಕಟಿಸದಿರುವುದನ್ನು ಪತ್ತೆಹಚ್ಚಿ, ಮತ್ತು
  ಮೂಲ ಫ್ಲೋಗೆ ಹಿಂತಿರುಗಿ ಅಥವಾ ದೋಷವನ್ನು ಸಮರ್ಪಕವಾಗಿ ನಿರ್ವಹಿಸಿ.
- MCP ಅಗತ್ಯಪಡಿಸುವ ಕ್ರಮದಲ್ಲಿ, ಪಾತ್ ಹೊಂದಿರುವ ಇಶ್ಯೂಯರ್‌ಗಾಗಿ ಮೆಟಾಡೇಟಾ URLಗಳನ್ನು ರಚಿಸಿ.
- ರಿಫ್ರೆಶ್ ಟೋಕನ್ ನೀಡಲು ನಿರಾಕರಿಸುವ ದೃಢೀಕರಣ ಸರ್ವರ್ ಅನ್ನು ನಿರ್ವಹಿಸಿ,
  ಹೆಚ್ಚಿನ ಪ್ರವೇಶವನ್ನು ಕೇಳದೆ.
- ಮೂರು ಇಶ್ಯೂಯರ್ ಪರಿಶೀಲನೆಗಳನ್ನು ಬೇರ್ಪಡಿಸಿ: ಮೆಟಾಡೇಟಾ ಇಶ್ಯೂಯರ್, ದೃಢೀಕರಣ ಪ್ರತಿಕ್ರಿಯೆಯ
  ಇಶ್ಯೂಯರ್, ಮತ್ತು ಪ್ರವೇಶ ಟೋಕನ್ ಇಶ್ಯೂಯರ್.
- ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳನ್ನು ದೃಢೀಕರಣ ಸರ್ವರ್ ಇಶ್ಯೂಯರ್‌ಗೆ ಕೀ ಮಾಡಿ, ಮತ್ತು
  ಶಿಫಾರಸು ಮಾಡಿದ ಕ್ರಮದಲ್ಲಿ ನೋಂದಾಯಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

OAuth ವಿಭಾಗಗಳನ್ನು ಓದಿ: [MCP ಭದ್ರತೆ](../../02-Security/README.md).
[Entra ID ಪಾಠ](../mcp-security-entra/README.md) ಮತ್ತು
[OAuth 2.0 ಡೆಮೊ](../mcp-oauth2-demo/README.md) ನಿಜವಾದ ಟೆನಂಟ್ ಮತ್ತು Spring
ದೃಢೀಕರಣ ಸರ್ವರ್ ಅನ್ನು ತೋರಿಸುತ್ತವೆ. ಈ ಪ್ರಯೋಗಾಲಯಕ್ಕೆ ಅವುಗಳ ಅಗತ್ಯವಿಲ್ಲ.

| ಭಾಷೆ | ರನ್‌ಟೈಮ್ | ಪಿನ್ ಮಾಡಿದ SDK | ಸೂಚನೆಗಳು |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ಪರಿಹಾರ](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | ಯಾವುದೂ ಇಲ್ಲ; TypeScript `6.0.3` ಬಿಲ್ಡ್‌ಗಾಗಿ | [TypeScript ಪರಿಹಾರ](solution/typescript/README.md) |
| HTTP | ಯಾವುದೇ Markdown ವೀಕ್ಷಕ | ಯಾವುದೂ ಇಲ್ಲ | [ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ಗಳು](#run-the-lab) |

ಕ್ಲೌಡ್ ಸಂಪನ್ಮೂಲಗಳು, ಖಾತೆಗಳು ಅಥವಾ ನೆಟ್‌ವರ್ಕ್ ಪ್ರವೇಶದ ಅಗತ್ಯವಿಲ್ಲ. TypeScript
ಪೋರ್ಟ್ ಅದೇ ಸ್ಥಳೀಯ ಇಶ್ಯೂಯರ್‌ಗಳೊಂದಿಗೆ ಮೂಲ ಕಾಂಟ್ರಾಕ್ಟ್ ಅನ್ನು ನಡೆಸುತ್ತದೆ. ಅದು
ಪ್ರತಿಯೊಂದು Python ಪರೀಕ್ಷೆಯನ್ನು ಪುನರಾವರ್ತಿಸುವುದಿಲ್ಲ; ಅದರ README ನೋಡಿ.

60ರಿಂದ 90 ನಿಮಿಷಗಳ ಕಾಲಾವಧಿ ಯೋಜಿಸಿ.

## ಪಕ್ಷಗಳನ್ನು ಪರಿಚಯಿಸಿಕೊಳ್ಳಿ

| ಪಕ್ಷ | ಗುರುತಿಸುವಿಕೆ | ಪಾತ್ರ |
| --- | --- | --- |
| ಎಂಟರ್‌ಪ್ರೈಸ್ IdP | `https://idp.example.com` | ಬಳಕೆದಾರರನ್ನು ಸೈನ್ ಇನ್ ಮಾಡಿಸಿ ID ಟೋಕನ್‌ಗಳು ಮತ್ತು ID-JAGಗಳನ್ನು ನೀಡುತ್ತದೆ |
| MCP ದೃಢೀಕರಣ ಸರ್ವರ್, ಟೆನಂಟ್ 1 | `https://auth.example.com/tenant1` | ಎರಡೂ MCP ಸರ್ವರ್‌ಗಳಿಗೆ ಪ್ರವೇಶ ಟೋಕನ್‌ಗಳನ್ನು ನೀಡುತ್ತದೆ. ಇದರ ಇಶ್ಯೂಯರ್‌ಗೆ ಪಾತ್ ಇದೆ. |
| MCP ದೃಢೀಕರಣ ಸರ್ವರ್, ಟೆನಂಟ್ 2 | `https://auth.example.com/tenant2` | ನೋಟ್ಸ್ ಸರ್ವರ್ ಅನ್ನು ಸ್ಥಳಾಂತರಿಸಿದಾಗ ಮಾತ್ರ ಬಳಸಲಾಗುತ್ತದೆ |
| MCP ಸರ್ವರ್ A | `https://mcp.example.com/notes` | ನೋಟ್ಸ್ ಟೂಲ್‌ಗಳು: `list_my_notes`, `create_note`, `index_stats` |
| MCP ಸರ್ವರ್ B | `https://mcp.example.com/reports` | ರಿಪೋರ್ಟ್ಸ್ ಟೂಲ್: `nightly_summary` |
| ಬಳಕೆದಾರರು | `00u-alice` (ಹಣಕಾಸು), `00u-bob` (ಮಾರಾಟ) | ಎಂಟರ್‌ಪ್ರೈಸ್ ನೀತಿಯಂತೆ ಹಣಕಾಸು ಬಳಕೆದಾರರಿಗೆ ಓದು ಮತ್ತು ಬರವಣಿಗೆ, ಮಾರಾಟ ಬಳಕೆದಾರರಿಗೆ ಓದಲು ಮಾತ್ರ ಅನುಮತಿ |

ಕ್ಲೈಂಟ್‌ಗಳು `notes-desktop` (ಬಳಕೆದಾರರು ಸೈನ್ ಇನ್ ಮಾಡುವ ಡೆಸ್ಕ್‌ಟಾಪ್ ಆಪ್),
`notes-agent` (ಎಂಟರ್‌ಪ್ರೈಸ್ IdP ಭರವಸೆ ನೀಡುವ AI ಏಜೆಂಟ್)ಮತ್ತು ಎರಡು ಸೇವೆಗಳು
ಬಳಕೆದಾರರಿಲ್ಲದೆ: `notes-indexer` ಮತ್ತು `nightly-report-bot`.

## ಪ್ರವೇಶ ಟೋಕನ್ ಪಡೆಯುವ ಮೂರು ವಿಧಾನಗಳು

### authorization code ಮತ್ತು PKCE ಮೂಲಕ ಬಳಕೆದಾರರ ನಿಯೋಜನೆ

ಇದು ಮೂಲ MCP ಫ್ಲೋ. ಆಲಿಸ್ ಡೆಸ್ಕ್‌ಟಾಪ್ ಆಪ್ ಬಳಸುತ್ತಾಳೆ. ಆಪ್ ಅವಳ ಬ್ರೌಸರ್ ಅನ್ನು
PKCE ಚಾಲೆಂಜ್‌ನೊಂದಿಗೆ MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) ಮತ್ತು ಒಂದು `resource`
ಪ್ಯಾರಾಮೀಟರ್ ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) MCP ಸರ್ವರ್ ಅನ್ನು ಹೆಸರಿಸುತ್ತದೆ.
ಹಿಂತಿರುಗಿ ಬರುವ ಪ್ರವೇಶ ಟೋಕನ್ ಆಲಿಸ್‌ಗೆ ಸಂಬಂಧಿಸಿದ್ದು ಮತ್ತು ಆ ನಿರ್ದಿಷ್ಟ ಸರ್ವರ್‌ಗಾಗಿ ಇರುತ್ತದೆ.
ಸರ್ವರ್.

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

ಯಾವಾಗ `create_note` ಹಿಂತಿರುಗುತ್ತದೆ `403 insufficient_scope`, ಆಪ್
[ಹೆಚ್ಚುವರಿ ದೃಢೀಕರಣ ಫ್ಲೋ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ಅನ್ನು ನಡೆಸಿ, ಹಿಂದೆ ಕೇಳಿದ್ದ ಮತ್ತು ಚಾಲೆಂಜ್‌ನಲ್ಲಿ
ಹೆಸರಿಸಿರುವ ಅನುಮತಿಗಳ ಒಕ್ಕೂಟವನ್ನು ಕೇಳುತ್ತದೆ (SEP-2350). ನೋಡಿ [ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 01](transcripts/01-user-delegation.md).

### ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳ ವಿಸ್ತರಣೆಯೊಂದಿಗೆ ಯಂತ್ರದಿಂದ ಯಂತ್ರಕ್ಕೆ

ರಾತ್ರಿ ನಡೆಯುವ ಕೆಲಸಕ್ಕೆ ಬಳಕೆದಾರರಿಲ್ಲ. ಅದು ಸಹಿ ಮಾಡಿದ ಕ್ಲೈಂಟ್
ಅಸರ್ಷನ್‌ನೊಂದಿಗೆ ತನ್ನದೇ ಐಡೆಂಟಿಟಿಯನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ಮತ್ತು ಬಳಸುತ್ತದೆ
ಆ `client_credentials` ಗ್ರಾಂಟ್. ಬ್ರೌಸರ್ ಇಲ್ಲ, ಸಮ್ಮತಿ ಪರದೆಯೂ ಇಲ್ಲ.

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

ನೋಡಿ [ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 02](transcripts/02-client-credentials.md). ಇದು
`notes-indexer`ಕ್ಲೈಂಟ್ ಸೀಕ್ರೆಟ್‌ನೊಂದಿಗೆ ದೃಢೀಕರಿಸುವ ಎರಡನೇ ಸೇವೆಯನ್ನೂ ತೋರಿಸುತ್ತದೆ.

### ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ದೃಢೀಕರಣ

ಆಲಿಸ್ ತನ್ನ ಕಂಪನಿಯ IdP ಮೂಲಕ AI ಏಜೆಂಟ್‌ಗೆ ಈಗಾಗಲೇ ಸೈನ್ ಇನ್ ಆಗಿದ್ದಾಳೆ, ಆದ್ದರಿಂದ ಏಜೆಂಟ್
ಅವಳ ID ಟೋಕನ್ ಹೊಂದಿದೆ. ಆ ID ಟೋಕನ್ ಅನ್ನು
Identity Assertion JWT Authorization Grant (ID-JAG) ಗೆ ವಿನಿಮಯ ಮಾಡಿಕೊಡುವಂತೆ ಏಜೆಂಟ್ IdPಯನ್ನು ಕೇಳುತ್ತದೆ; ಇದಕ್ಕಾಗಿ ಟೋಕನ್ ವಿನಿಮಯವನ್ನು ಬಳಸುತ್ತದೆ
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). ನಂತರ ಅದು
JWT bearer grant ಬಳಸಿ ID-JAG ಅನ್ನು MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ಗೆ ಒದಗಿಸುತ್ತದೆ. ಆಲಿಸ್‌ಗೆ
ಸಮ್ಮತಿ ಪರದೆ ಕಾಣಿಸುವುದಿಲ್ಲ; ಏಜೆಂಟ್ ಏನು ಮಾಡಬಹುದು ಎಂಬುದನ್ನು IdPಯ ನೀತಿ ನಿರ್ಧರಿಸುತ್ತದೆ.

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

ನೋಡಿ [ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 03](transcripts/03-enterprise-managed-authorization.md). ಅದರ
ಕೊನೆಯ ವಿನಂತಿಯು ID-JAG ಅನ್ನು ನೇರವಾಗಿ MCP ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ; ಸರ್ವರ್ ಅದನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ.

## ಪ್ರತಿ ಟೋಕನ್‌ನ ಇಶ್ಯೂಯರ್ ಮತ್ತು ಆಡಿಯನ್ಸ್ ಓದಿ

### ID-JAG ವಿನಿಮಯದಲ್ಲಿನ ಇಶ್ಯೂಯರ್‌ಗಳು ಮತ್ತು ಆಡಿಯನ್ಸ್‌ಗಳು

ಮೂರು ಟೋಕನ್‌ಗಳು, ಎರಡು ಇಶ್ಯೂಯರ್‌ಗಳು, ಮೂರು ಆಡಿಯನ್ಸ್‌ಗಳು. ಪ್ರತಿಯೊಂದು ಟೋಕನ್ ಮುಂದಿನ
ಹಂತದಲ್ಲಷ್ಟೇ ಮಾನ್ಯ. ಲೇಬಲ್‌ಗಳು ಫಿಕ್ಚರ್‌ನಲ್ಲಿನ ನೈಜ ಕ್ಲೇಮ್ ಮೌಲ್ಯಗಳಾಗಿವೆ; ಪರೀಕ್ಷೆಯು
ಅವುಗಳನ್ನು ವೈರ್‌ನಲ್ಲಿರುವ ಟೋಕನ್‌ಗಳೊಂದಿಗೆ ಹೋಲಿಸುತ್ತದೆ.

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

- ಆ **ID ಟೋಕನ್**'ನ ಆಡಿಯನ್ಸ್ SSO ಕ್ಲೈಂಟ್ (`notes-agent-sso`)ಆಗಿದೆ. ಅದು ಸಾಬೀತುಪಡಿಸುವುದೇನೆಂದರೆ
  ಆಲಿಸ್ ಏಜೆಂಟ್‌ಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿದ್ದಾಳೆ. ಬೇರೆ ಯಾವುದಕ್ಕೂ ಅದು ಮಾನ್ಯವಲ್ಲ.
- ಆ **ID-JAG**'ನ ಆಡಿಯನ್ಸ್ MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ನ ಇಶ್ಯೂಯರ್ ಆಗಿದೆ. EMA
  ವಿಶೇಷಣವು ಟೋಕನ್ ವಿನಿಮಯದ `audience` "**MUST** ಇಶ್ಯೂಯರ್ ಆಗಿರಬೇಕು ಎಂದು ಹೇಳುತ್ತದೆ
  Resource Authorization Server‌ನ ಗುರುತಿಸುವಿಕೆ", ಮತ್ತು `resource`ನಿಗದಿಪಡಿಸಿದ್ದರೆ,
  "**MUST** MCP Server‌ನ Resource Identifier ಆಗಿರಬೇಕು"
  ([EMA ವಿಭಾಗ 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- ಆ **ಪ್ರವೇಶ ಟೋಕನ್**'ನ ಆಡಿಯನ್ಸ್ MCP ಸರ್ವರ್ ಆಗಿದೆ. ದೃಢೀಕರಣ ಸರ್ವರ್
  "**MUST**" ಅದನ್ನು "ಇದರಿಂದ ಗುರುತಿಸಲಾದ MCP Server‌ಗೆ ಮಾತ್ರ ನಿರ್ಬಂಧಿಸಬೇಕು `resource` ಕ್ಲೇಮ್
  ID-JAGನಲ್ಲಿ" (EMA ವಿಭಾಗ 5.1).

MCP ಸರ್ವರ್ ಸ್ವೀಕರಿಸುವುದು ತನ್ನದೇ `at+jwt` ಟೋಕನ್‌ಗಳನ್ನು ಮಾತ್ರ
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) ದೃಢೀಕರಣ ಸರ್ವರ್‌ನಿಂದ
ಮತ್ತು ತನ್ನನ್ನೇ ಆಡಿಯನ್ಸ್ ಆಗಿ ಹೊಂದಿರುವ ಟೋಕನ್‌ಗಳನ್ನು. ಅದಕ್ಕಾಗಿಯೇ ಅದು ID-JAG ಅನ್ನು ಎಂದಿಗೂ ಸ್ವೀಕರಿಸುವುದಿಲ್ಲ,
ಆಲಿಸ್ ಎರಡೂ ಟೋಕನ್‌ಗಳ ಸಬ್ಜೆಕ್ಟ್ ಆಗಿದ್ದರೂ ಸಹ.

### ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್ ಕಾಂಟ್ರಾಕ್ಟ್‌ನಲ್ಲಿನ ಇಶ್ಯೂಯರ್‌ಗಳು ಮತ್ತು ಆಡಿಯನ್ಸ್‌ಗಳು

M2Mನಲ್ಲಿ, ಕ್ಲೈಂಟ್ ತನ್ನದೇ ಅಸರ್ಷನ್ ಅನ್ನು ನೀಡುತ್ತದೆ; ಎಲ್ಲಿಯೂ ಬಳಕೆದಾರರಿರುವುದಿಲ್ಲ.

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

ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳ ವಿಸ್ತರಣೆಯು ಅಸರ್ಷನ್‌ನ `iss` ಮತ್ತು `sub` ಇವು
ಕ್ಲೈಂಟ್ ID ಆಗಿರಬೇಕು, ಹಾಗೆಯೇ ಅದರ `aud` ದೃಢೀಕರಣ ಸರ್ವರ್‌ನ ಇಶ್ಯೂಯರ್ ಗುರುತಿಸುವಿಕೆ "
ಏಕೈಕ ಮೌಲ್ಯವಾಗಿ", ಟೋಕನ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ URL ಆಗಿರಬಾರದು ಎಂದು ಹೇಳುತ್ತದೆ
([OAuth ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
ಟೋಕನ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ವಿಳಾಸಿತವಾದ ಅಸರ್ಷನ್ ಅನ್ನು ಫಿಕ್ಚರ್ ತಿರಸ್ಕರಿಸುತ್ತದೆ; ಮತ್ತು
ಮರುಬಳಕೆ ಮಾಡಿದ ಅಸರ್ಷನ್ ಅನ್ನೂ ತಿರಸ್ಕರಿಸುತ್ತದೆ.

### ಪ್ರಯೋಗಾಲಯದಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಟೋಕನ್

| ಟೋಕನ್ | ಇಶ್ಯೂಯರ್ (`iss`) | ಸಬ್ಜೆಕ್ಟ್ (`sub`) | ಆಡಿಯನ್ಸ್ (`aud`) | ಯಾರ ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ | ಪರಿಶೀಲಿಸುವವರು |
| --- | --- | --- | --- | --- | --- |
| ಬಳಕೆದಾರರ ನಿಯೋಜನೆಯ ಪ್ರವೇಶ ಟೋಕನ್ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ಆಲಿಸ್, ಈ ಮೂಲಕ `notes-desktop` | MCP ಸರ್ವರ್ A |
| ಕ್ಲೈಂಟ್ ಅಸರ್ಷನ್ | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | ಯಾರೂ ಇಲ್ಲ. ಇದು ಕ್ಲೈಂಟ್‌ನ ಐಡೆಂಟಿಟಿಯನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ. | MCP ದೃಢೀಕರಣ ಸರ್ವರ್ |
| ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳ ಪ್ರವೇಶ ಟೋಕನ್ | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | ಸೇವೆಯೇ ಸ್ವತಃ | MCP ಸರ್ವರ್ B |
| ID ಟೋಕನ್ | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | ಆಲಿಸ್, ಏಜೆಂಟ್‌ಗೆ ಸೈನ್ ಇನ್ ಮಾಡುವಾಗ | ಏಜೆಂಟ್ |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | ಆಲಿಸ್, ಈ ಮೂಲಕ `notes-agent` | MCP ದೃಢೀಕರಣ ಸರ್ವರ್ |
| EMA ಪ್ರವೇಶ ಟೋಕನ್ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ಆಲಿಸ್, ಈ ಮೂಲಕ `notes-agent` | MCP ಸರ್ವರ್ A |

ಸರ್ವರ್ Bಗಾಗಿ ಇರುವ ಟೋಕನ್ ಅನ್ನು ಸರ್ವರ್ A ತಿರಸ್ಕರಿಸುತ್ತದೆ; ಎರಡೂ
ಸರ್ವರ್‌ಗಳನ್ನು ಆಡಿಯನ್ಸ್ ಆಗಿ ಹೊಂದಿರುವ ಟೋಕನ್, ಟೆನಂಟ್ 2ರಿಂದ ಬಂದ ಟೋಕನ್, ರೂಟ್ ಇಶ್ಯೂಯರ್ ಅನ್ನು ಹೆಸರಿಸುವ ಟೋಕನ್
`https://auth.example.com`ಮತ್ತು ಅವಧಿ ಮೀರಿದ ಟೋಕನ್ ಕೂಡ ತಿರಸ್ಕೃತವಾಗುತ್ತವೆ. ಪ್ರತಿಯೊಂದಕ್ಕೂ
`401 invalid_token`.

## ಸೇವಾ ಐಡೆಂಟಿಟಿ ಮತ್ತು ಬಳಕೆದಾರರ ನಿಯೋಜನೆ

ಎರಡೂ ವಿಸ್ತರಣೆಗಳು ಬ್ರೌಸರ್ ಹಂತವನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತವೆ, ಆದ್ದರಿಂದ ಅವುಗಳನ್ನು ಗೊಂದಲಗೊಳಿಸುವುದು ಸುಲಭ. ವ್ಯತ್ಯಾಸ ಇರುವುದು
ಟೋಕನ್ ಯಾರ ಬಗ್ಗೆ ಎಂಬುದರಲ್ಲಿ. ಇಲ್ಲಿ, `notes-indexer` ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು
`notes-agent` ಅದೇ ನೋಟ್ಸ್ ಸರ್ವರ್ ವಿರುದ್ಧ EMA ಬಳಸುತ್ತದೆ.

| ಪ್ರಶ್ನೆ | ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು (ಸೇವಾ ಐಡೆಂಟಿಟಿ) | ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ದೃಢೀಕರಣ (ಬಳಕೆದಾರರ ನಿಯೋಜನೆ) |
| --- | --- | --- |
| ವಿಸ್ತರಣೆ | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| ಯಾರು ಪ್ರಾರಂಭಿಸುತ್ತಾರೆ | ಬಳಕೆದಾರರಿಲ್ಲದ ನಿಗದಿತ ಕೆಲಸ | ತಾನು ಸೈನ್ ಇನ್ ಆಗಿರುವ AI ಏಜೆಂಟ್ ಮೂಲಕ ಆಲಿಸ್ |
| ಕರೆ ಮಾಡುವವರಿಗೆ ಯಾರು ಭರವಸೆ ನೀಡುತ್ತಾರೆ | ಕ್ಲೈಂಟ್ ಸ್ವತಃ, ಸೀಕ್ರೆಟ್ ಅಥವಾ ಸಹಿ ಮಾಡಿದ ಅಸರ್ಷನ್ ಮೂಲಕ | ಆಲಿಸ್ ಕುರಿತು ID-JAG ಹೊಂದಿರುವ ಎಂಟರ್‌ಪ್ರೈಸ್ IdP |
| MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ನಲ್ಲಿನ ಗ್ರಾಂಟ್ | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ಬ್ರೌಸರ್ ರೀಡೈರೆಕ್ಟ್ | ಯಾವುದೂ ಇಲ್ಲ | ಯಾವುದೂ ಇಲ್ಲ. ಏಜೆಂಟ್ ಎಂದಿಗೂ MCP ದೃಢೀಕರಣ ಸರ್ವರ್‌ನ authorization endpoint‌ಗೆ ಭೇಟಿ ನೀಡುವುದಿಲ್ಲ. |
| ಪ್ರವೇಶ ಟೋಕನ್ `sub` | `notes-indexer`, ಕ್ಲೈಂಟ್ | `00u-alice`, ಬಳಕೆದಾರ |
| ಪ್ರವೇಶ ಟೋಕನ್ `client_id` | `notes-indexer` | `notes-agent` |
| ಪ್ರವೇಶ ಟೋಕನ್ `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| ಸ್ಕೋಪ್‌ಗಳಿಗೆ ಮಿತಿ ಹಾಕುವವರು ಯಾರು | ಆ ಕ್ಲೈಂಟ್‌ಗೆ ದೃಢೀಕರಣ ಸರ್ವರ್ ಅನುಮತಿಸಿರುವುದು (`notes:read`) | ಬಳಕೆದಾರರ ಗುಂಪಿಗೆ IdP ನೀತಿ; ನಂತರ ದೃಢೀಕರಣ ಸರ್ವರ್ |
| `list_my_notes` (ಬಳಕೆದಾರರ ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ) | 403 `user_delegation_required` | 200, ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆ `00u-alice` |
| `index_stats` (ಸೇವಾ ಟೂಲ್) | 200, ಬಳಕೆದಾರರಿಲ್ಲ: ಸೇವೆಯು ತನ್ನದೇ ಆದಂತೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ | 200, ಇವರ ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ `00u-alice` |
| ರಿಫ್ರೆಶ್ ಟೋಕನ್ | ಯಾವುದೂ ಇಲ್ಲ. ಅದೇ ರುಜುವಾತುಗಳೊಂದಿಗೆ ಹೊಸ ಟೋಕನ್ ಕೇಳಿ. | ಯಾವುದೂ ಇಲ್ಲ. IdP ಯಿಂದ ಹೊಸ ID-JAG ಪಡೆಯಿರಿ. |

ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳ ಟೋಕನ್‌ಗೆ `sub` ಸಮಾನವಾದ `client_id`. notes server
ಅದನ್ನು “ಬಳಕೆದಾರರಿಲ್ಲ” ಎಂದು ಪರಿಗಣಿಸಿ, ಬಳಕೆದಾರರ ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಟೂಲ್‌ಗಳನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ. ಅದು ಈ ಸರ್ವರ್‌ನ
ನೀತಿಯಾಗಿದೆ; ವಿಸ್ತರಣೆಯ ನಿಯಮವಲ್ಲ. ಸೇವೆಯು ಯಾವ
ಟೂಲ್‌ಗಳನ್ನು ಕರೆಯಬಹುದು ಎಂಬುದನ್ನು ನಿಮ್ಮ ಸರ್ವರ್ ನಿರ್ಧರಿಸುತ್ತದೆ. ಬಳಕೆದಾರರ
subject ಗೆ ಹೊಂದಿಕೆಯಾಗುವ client ID ಅನ್ನು ಆ ಬಳಕೆದಾರರಂತೆಯೇ ಕಾರ್ಯನಿರ್ವಹಿಸಲು ಎಂದಿಗೂ ಬಿಡಬೇಡಿ; ಈ ಲ್ಯಾಬ್‌ನಲ್ಲಿರುವ authorization server ಅಂತಹ ಕ್ಲೈಂಟ್ ಅನ್ನು
ನೋಂದಾಯಿಸಲು ನಿರಾಕರಿಸುತ್ತದೆ.

EMA ಮೂಲಕವೂ ನೀತಿ ಅದೇ ರೀತಿಯಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. Bob ಮಾರಾಟ ವಿಭಾಗದಲ್ಲಿದ್ದಾರೆ, ಆದ್ದರಿಂದ IdP ಅವರಿಗೆ
`notes:read` ಮಾತ್ರ ನೀಡುತ್ತದೆ. ಯಾವಾಗ `create_note` ಕೇಳುತ್ತದೆ `notes:write`, ಏಜೆಂಟ್
ಮುಂದುವರಿಯುತ್ತದೆ, ಆದರೆ IdP ಇನ್ನೂ ಓದಲು ಮಾತ್ರ ಅನುಮತಿ ನೀಡುತ್ತದೆ; ಆದ್ದರಿಂದ ಏಜೆಂಟ್
`403 insufficient_scope` ಮತ್ತೆ ಪ್ರಯತ್ನಿಸುವ ಬದಲು ನಿಲ್ಲುತ್ತದೆ.

## ವಿಸ್ತರಣೆಯ ಕುರಿತು ಒಪ್ಪಂದ ಮಾಡಿಕೊಂಡು, ಅದು ಇಲ್ಲದಿದ್ದಾಗ ಪರ್ಯಾಯ ಕ್ರಮಕ್ಕೆ ಹೋಗಿ

ವಿಸ್ತರಣೆಗಳು ಐಚ್ಛಿಕ: “ವಿಸ್ತರಣೆಗಳು ಐಚ್ಛಿಕವಾಗಿದ್ದು, ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಎಂದಿಗೂ ಸಕ್ರಿಯವಾಗಿರುವುದಿಲ್ಲ”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
ಪ್ರತಿಯೊಂದು ಪಾರ್ಶ್ವವೂ ತಾನು ಬೆಂಬಲಿಸುವುದನ್ನು ತಿಳಿಸುತ್ತದೆ:

- ಕ್ಲೈಂಟ್ ಪ್ರತಿ ವಿನಂತಿಯ
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`ಯಲ್ಲಿ ವಿಸ್ತರಣೆಯನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ.
  ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ಗಳಲ್ಲಿ ಅದನ್ನು ಪ್ರತಿಯೊಂದು `tools/call`.
- EMA ಗಾಗಿ, ಕ್ಲೈಂಟ್ MCP authorization server ನ metadata ಯಲ್ಲಿ
  `urn:ietf:params:oauth:grant-profile:id-jag` ಗಾಗಿ
  `authorization_grant_profiles_supported` (EMA ವಿಭಾಗ 6)ಮತ್ತು IdP ಯ
  metadata ಯಲ್ಲಿ `urn:ietf:params:oauth:token-type:id-jag` ಗಾಗಿ
  `identity_chaining_requested_token_types_supported`.
- ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳಿಗಾಗಿ, authorization server `client_credentials`
  ಯಲ್ಲಿ `grant_types_supported`ಅನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. MCP server ವಿಸ್ತರಣೆಯನ್ನು ತನ್ನ
  ಸಾಮರ್ಥ್ಯಗಳಲ್ಲಿಯೂ `server/discover` ಪ್ರಕಟಿಸಬಹುದು; ವಿಸ್ತರಣೆಯು ಅದನ್ನು ಐಚ್ಛಿಕವಾದರೂ
  ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ ಎಂದು ಕರೆಯುತ್ತದೆ.

ಒಂದು ಪಾರ್ಶ್ವವು ವಿಸ್ತರಣೆಯನ್ನು ಬೆಂಬಲಿಸದಿದ್ದಾಗ, “ಬೆಂಬಲಿಸುವ ಪಾರ್ಶ್ವವು
ಮೂಲ ಪ್ರೋಟೋಕಾಲ್‌ನ ನಡವಳಿಕೆಗೆ ಮರಳಬೇಕು ಅಥವಾ ವಿಸ್ತರಣೆ ಕಡ್ಡಾಯವಾಗಿದ್ದರೆ ವಿನಂತಿಯನ್ನು
ಸೂಕ್ತ ದೋಷದೊಂದಿಗೆ ತಿರಸ್ಕರಿಸಬೇಕು”
([ಸುಗಮ ಪರ್ಯಾಯ ಕ್ರಮ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
ಲ್ಯಾಬ್ ಎರಡೂ ಫಲಿತಾಂಶಗಳನ್ನು ಪರೀಕ್ಷಿಸುತ್ತದೆ:

| ಪರಿಸ್ಥಿತಿ | ಕ್ಲೈಂಟ್ ಏನು ಮಾಡುತ್ತದೆ | ಪ್ರವೇಶ ಮಂಜೂರು |
| --- | --- | --- |
| authorization server ID-JAG ಪ್ರೊಫೈಲ್ ಅನ್ನು ಪ್ರಕಟಿಸುವುದಿಲ್ಲ, ಮತ್ತು ಏಜೆಂಟ್‌ಗೆ ಪರ್ಯಾಯ ಕ್ರಮವಿದೆ | ಮೂಲ authorization code flow ಬಳಸುತ್ತದೆ. ಅದು ಎಂದಿಗೂ IdP ಅನ್ನು ಕರೆಯುವುದಿಲ್ಲ. | ಅದೇ `notes:read` ಅದು ಕೇಳುತ್ತಿದ್ದ |
| ಅದೇ, ಆದರೆ ಏಜೆಂಟ್‌ಗೆ EMA ಅಗತ್ಯವಿದೆ | ಇದನ್ನು ಎಸೆಯುತ್ತದೆ `ExtensionUnavailable` ಯಾವುದೇ ಟೋಕನ್ ವಿನಂತಿ ಕಳುಹಿಸುವ ಮೊದಲು | ಏನೂ ಇಲ್ಲ |
| authorization server ಬೆಂಬಲಿಸುವುದಿಲ್ಲ `client_credentials` | ಇದನ್ನು ಎಸೆಯುತ್ತದೆ `ExtensionUnavailable`. ಯಾವುದೇ ರುಜುವಾತುಗಳನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ. | ಏನೂ ಇಲ್ಲ |
| MCP server client credentials extension ಅನ್ನು ಪ್ರಕಟಿಸುವುದಿಲ್ಲ | ಆದರೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ: authorization server ನ metadata ನಿರ್ಧರಿಸುತ್ತದೆ | `reports:read` ಮಾತ್ರ |

ಪರ್ಯಾಯ ಕ್ರಮಕ್ಕೆ ಹೋಗುವುದು ಎಂದಿಗೂ ಹೆಚ್ಚಿನದನ್ನು ಕೇಳುವುದು ಎಂದರ್ಥವಲ್ಲ. ಪರ್ಯಾಯ ಕ್ರಮ ಬಳಸುವ ಕ್ಲೈಂಟ್
MCP server ಹೆಸರಿಸಿದ scope ಗಳನ್ನೇ ಕೇಳುತ್ತದೆ; ವಿಸ್ತರಣೆಯು ಅನುಮತಿಸಬಹುದಾದ ಯಾವುದನ್ನೂ ಅಲ್ಲ. ನೋಡಿ
[ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 04](transcripts/04-extension-not-advertised.md).

## ಪಥವಿರುವ issuer ನ metadata ಹುಡುಕಿ

Tenant 1 ರ issuer ಗೆ ಪಥವಿದೆ: `https://auth.example.com/tenant1`. ಇದನ್ನು URL ನಲ್ಲಿ ಸೇರಿಸಲು ಎರಡು
ವಿಧಾನಗಳಿವೆ: `/.well-known/` ಹೀಗೆ URL ಗೆ ಸೇರಿಸಬಹುದು:

- **ಪಥದೊಳಗೆ ಸೇರಿಸುವುದು** well-known ಹೆಸರನ್ನು host ಮತ್ತು path ನಡುವೆ ಇಡುತ್ತದೆ.
- **ಪಥಕ್ಕೆ ಸೇರಿಸುವುದು** well-known ಹೆಸರನ್ನು path ನಂತರ ಸೇರಿಸುತ್ತದೆ.

ಪಥ ಘಟಕಗಳಿರುವ issuer URL ಗಳಿಗಾಗಿ, “ಕ್ಲೈಂಟ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಅಂತಿಮ ಬಿಂದುಗಳನ್ನು ಕೆಳಗಿನ
ಆದ್ಯತಾ ಕ್ರಮದಲ್ಲಿ ಪ್ರಯತ್ನಿಸಬೇಕು”
([Authorization server ಅನ್ವೇಷಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. ಪಥದೊಳಗೆ ಸೇರಿಸುವಿಕೆಯೊಂದಿಗೆ OAuth 2.0 authorization server metadata:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. ಪಥದೊಳಗೆ ಸೇರಿಸುವಿಕೆಯೊಂದಿಗೆ OpenID Connect ಅನ್ವೇಷಣೆ:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. ಪಥಕ್ಕೆ ಸೇರಿಸುವಿಕೆಯೊಂದಿಗೆ OpenID Connect ಅನ್ವೇಷಣೆ:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP ಯಂತಹ ಪಥವಿಲ್ಲದ issuer ಗಾಗಿ, ಕ್ಲೈಂಟ್ ಮೊದಲು
`/.well-known/oauth-authorization-server` ಮತ್ತು ನಂತರ
`/.well-known/openid-configuration` ಮೂಲದಲ್ಲಿರುವುದನ್ನು ಪ್ರಯತ್ನಿಸುತ್ತದೆ.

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

fixture ಮೂರು URL ಗಳಲ್ಲಿಯೂ tenant 1 ರ metadata ಒದಗಿಸಬಹುದು. ಅದು
issuer ಎಂದು ಹೆಸರಿಸುವ, host root ನಲ್ಲಿರುವ ನಕಲಿ metadata ಯನ್ನೂ ಒದಗಿಸುತ್ತದೆ `https://auth.example.com`
ಮತ್ತು ಒಂದು `notes:admin` scope ನೀಡುತ್ತದೆ. ಕ್ಲೈಂಟ್ ಮೊದಲ `200`ನಲ್ಲೇ ನಿಲ್ಲುತ್ತದೆ; ಎಂದಿಗೂ
root URL ಅನ್ನು ಕೇಳುವುದಿಲ್ಲ, ಮತ್ತು ಅದರ `issuer` ನಿಖರವಾಗಿ
ಅದು ಹುಡುಕಿದ issuer ಆಗಿಲ್ಲದ ಯಾವುದೇ ದಸ್ತಾವೇಜನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ. issuer ಗಳು ಭಿನ್ನವಾಗಿದ್ದರೆ, ವಿವರಣೆಯ ಪ್ರಕಾರ
“ಕ್ಲೈಂಟ್ **ಕಡ್ಡಾಯವಾಗಿ ಮಾಡಬಾರದು** metadata ಬಳಸುವುದನ್ನು”. MCP Python SDK ಅದೇ
ಪಟ್ಟಿಯನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ ಮತ್ತು ಒಂದು ಪರೀಕ್ಷೆ ಎರಡನ್ನೂ ಹೋಲಿಸುತ್ತದೆ. ನೋಡಿ
[ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 05](transcripts/05-pathful-issuer-discovery.md), ಇಲ್ಲಿ ಮೊದಲ ಎರಡು
URL ಗಳು ಹಿಂತಿರುಗಿಸುತ್ತವೆ `404`.

## ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಸಿಗುತ್ತದೆಂದು ಭಾವಿಸಬೇಡಿ

ಈ [ರಿಫ್ರೆಶ್ ಟೋಕನ್ ನಿಯಮಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ಅನುಮತಿ ನೀಡುತ್ತವೆ; ಭರವಸೆಯನ್ನಲ್ಲ. ಕ್ಲೈಂಟ್ "**ಮಾಡಬಹುದು** ಸೇರಿಸಬಹುದು
`offline_access` ಇದನ್ನು `scope` ಪ್ಯಾರಾಮೀಟರ್‌ಗೆ”, authorization server ಅದನ್ನು
ನಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಿದಾಗ `scopes_supported`; ಮತ್ತು ಅದು "**ಕಡ್ಡಾಯವಾಗಿ ಮಾಡಬಾರದು** ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳನ್ನು
ನೀಡಲಾಗುತ್ತದೆಂದು ಊಹಿಸಬೇಕು; AS ತನ್ನ ವಿವೇಚನಾಧಿಕಾರವನ್ನು ಉಳಿಸಿಕೊಂಡಿರುತ್ತದೆ”. MCP server ಗಳು "**ಮಾಡುವುದು ಸೂಕ್ತವಲ್ಲ**" ಪಟ್ಟಿ ಮಾಡಲು
`offline_access` ತಮ್ಮ protected resource metadata ಯಲ್ಲಿ.

Tenant 1 ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ `offline_access` ಮತ್ತು `refresh_token` grant ಅನ್ನು; ಆದರೆ ಈ
ಸನ್ನಿವೇಶದಲ್ಲಿ ಅದು ಒಂದನ್ನು ನೀಡಲು ನಿರಾಕರಿಸುತ್ತದೆ. ಅದು `notes:read` ಅನುಮತಿಸುತ್ತದೆ ಮತ್ತು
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

ಕ್ಲೈಂಟ್ ಹೆಚ್ಚುವರಿ scope ಗಳೊಂದಿಗೆ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸುವುದಿಲ್ಲ; ತನ್ನ ಬಳಿ ಇಲ್ಲದ ಟೋಕನ್‌ಗಾಗಿ ರಿಫ್ರೆಶ್
ವಿನಂತಿಯನ್ನೂ ಕಳುಹಿಸುವುದಿಲ್ಲ. ಪ್ರವೇಶ ಟೋಕನ್ ಅವಧಿ ಮುಗಿದಾಗ, ಮೊದಲ ಬಾರಿ ಕೇಳಿದ ನಿಖರವಾದ scope ಗಳೊಂದಿಗೆ ಮತ್ತೆ authorization ಪಡೆಯುತ್ತದೆ. ನೋಡಿ
ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 06
[ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 06](transcripts/06-refresh-token-declined.md).

ಲ್ಯಾಬ್‌ನಾದ್ಯಂತ ಎರಡು ಸಂಬಂಧಿತ ನಿಯಮಗಳು ಅನ್ವಯಿಸುತ್ತವೆ:

- ರಿಫ್ರೆಶ್ ಎಂದಿಗೂ scope ಅನ್ನು ವಿಸ್ತರಿಸುವುದಿಲ್ಲ. ಮೂಲ
  ಮಂಜೂರಿಗಿಂತ ಹೆಚ್ಚಿನದನ್ನು ಕೇಳುವ ರಿಫ್ರೆಶ್ ವಿನಂತಿಯನ್ನು `invalid_scope`
  ([RFC 6749 ವಿಭಾಗ 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಅನ್ನು ಬೇರೆ resource ಗೆ ವರ್ಗಾಯಿಸಲಾಗದು; ತಿರುಗಿಸಲಾದ ಪ್ರತಿಯೊಂದು ರಿಫ್ರೆಶ್
  ಟೋಕನ್ ಅನ್ನು ಒಮ್ಮೆ ಮಾತ್ರ ಬಳಸಬಹುದು. ಹೆಚ್ಚಿನ scope ಬೇಕಾದರೆ ಬಳಕೆದಾರರನ್ನು ಮತ್ತೆ ಕೇಳಬೇಕು.
- EMA ಪ್ರವೇಶ ಟೋಕನ್‌ಗಳೊಂದಿಗೆ ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಬರುವುದಿಲ್ಲ. authorization server
  ID-JAG ಗಾಗಿ “ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಹಿಂತಿರುಗಿಸಬಾರದು”, ಮತ್ತು ಪ್ರವೇಶ ಟೋಕನ್ ಅವಧಿ ಮುಗಿದಾಗ ಕ್ಲೈಂಟ್ ಹೊಸ
  ID-JAG ಪಡೆಯುತ್ತದೆ
  ([ID-JAG ವಿಭಾಗ 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## ಮೂರು ವಿಭಿನ್ನ issuer ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ

“Issuer” ಎಂಬುದು ಮೂರು ಪ್ರತ್ಯೇಕ ಪರಿಶೀಲನೆಗಳಲ್ಲಿ ಬರುತ್ತದೆ; ಪ್ರತಿಯೊಂದೂ ವಿಭಿನ್ನ
ದಾಳಿಯನ್ನು ತಡೆಯುತ್ತದೆ:

| ಪರಿಶೀಲನೆ | ಹೋಲಿಸುವುದು | ಇದರೊಂದಿಗೆ | ನಿಯಮ | ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ |
| --- | --- | --- | --- | --- |
| Metadata issuer | `issuer` metadata ದಸ್ತಾವೇಜಿನಲ್ಲಿರುವ | ನೀವು URL ನಿರ್ಮಿಸಿದ issuer | [RFC 8414 ವಿಭಾಗ 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | metadata ಬಳಸಬೇಡಿ |
| Authorization response issuer | `iss` ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಹಿಂದಿರುಗುವ redirect ನಲ್ಲಿರುವ | ನೀವು ಬಳಕೆದಾರರನ್ನು ಕಳುಹಿಸಿದ issuer | [RFC 9207 ವಿಭಾಗ 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | code ಅನ್ನು ವಿನಿಮಯಿಸಬೇಡಿ ಮತ್ತು ದೋಷವನ್ನು ತೋರಿಸಬೇಡಿ |
| ಪ್ರವೇಶ ಟೋಕನ್ issuer | `iss` ಟೋಕನ್‌ನಲ್ಲಿರುವ claim | MCP server ನ ಸ್ವಂತ authorization server | [RFC 9068 ವಿಭಾಗ 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

ಎರಡನೇ ಪರಿಶೀಲನೆಯು mix-up ದಾಳಿಯನ್ನು ತಡೆಯುತ್ತದೆ; ಇದರಲ್ಲಿ ದುರುದ್ದೇಶಪೂರಿತ authorization server
ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನಿಂದ ಮತ್ತೊಂದು server ನ code ಅನ್ನು ಅದಕ್ಕೆ ಕಳುಹಿಸುವಂತೆ ಮೋಸಗೊಳಿಸುತ್ತದೆ. MCP ಕ್ಲೈಂಟ್‌ಗಳು "**ಕಡ್ಡಾಯವಾಗಿ**
ಕಳುಹಿಸುವ ಮೊದಲು RFC9207 ವಿಭಾಗ 2.4 ರಲ್ಲಿನ ಪರಿಶೀಲನೆಯನ್ನು
ಯಾವುದೇ token endpoint ಗೆ authorization code ಅನ್ನು”, ಮತ್ತು ಸರಳ string
ಹೋಲಿಕೆಯಿಂದ ಹೋಲಿಸುತ್ತವೆ; ದೊಡ್ಡಕ್ಷರ-ಸಣ್ಣಕ್ಷರ ಪರಿವರ್ತನೆ ಅಥವಾ ಕೊನೆಯ slash ಸಾಮಾನ್ಯೀಕರಣವಿಲ್ಲದೆ
([Authorization response ಪರಿಶೀಲನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ | ಕ್ಲೈಂಟ್‌ನ ಕ್ರಮ |
| --- | --- | --- |
| `true` | ಇದೆ | ದಾಖಲಿಸಿದ issuer ನೊಂದಿಗೆ ಹೋಲಿಸಿ |
| `true` | ಇಲ್ಲ | ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ತಿರಸ್ಕರಿಸಿ |
| `false` ಅಥವಾ ಇಲ್ಲ | ಇದೆ | ದಾಖಲಿಸಿದ issuer ನೊಂದಿಗೆ ಹೋಲಿಸಿ |
| `false` ಅಥವಾ ಇಲ್ಲ | ಇಲ್ಲ | ಮುಂದುವರಿಯಿರಿ |

ಲ್ಯಾಬ್‌ನ ಪರೀಕ್ಷೆಗಳು ಆ ಪಟ್ಟಿಯ ಪ್ರತಿಯೊಂದು ಸಾಲನ್ನೂ MCP Python SDK ಯ
`validate_authorization_response_iss`ಮೇಲೆ ನಡೆಸುತ್ತವೆ; ಹೊಂದಿಕೆಯಾಗದಿರುವುದು
ಯಾವುದೇ token ವಿನಂತಿಗೂ ಮುನ್ನ ಕ್ಲೈಂಟ್ ನಿಲ್ಲಿಸುವುದನ್ನು ಖಚಿತಪಡಿಸುತ್ತವೆ. ಇಲ್ಲಿರುವ TypeScript ಉದಾಹರಣೆಯಲ್ಲಿ
[MCP security](../../02-Security/samples/cimd-dcr-auth/README.md) ಅದೇ
ಪರಿಶೀಲನೆಗಳಿವೆ
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“issuer ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ token ವಿನಿಮಯಕ್ಕೂ ಮುನ್ನ ನಿಲ್ಲಿಸಬೇಕು”.

> [!WARNING]
> ಟೋಕನ್‌ನ subject ಅದನ್ನು ಯಾರು ನೀಡಿದರು ಎಂಬುದನ್ನು ತಿಳಿಸುವುದಿಲ್ಲ. ID-JAG ಮತ್ತು ಪ್ರವೇಶ
> ಟೋಕನ್ ಎರಡೂ `00u-alice`ಬಗ್ಗೆ ತಿಳಿಸುತ್ತವೆ. ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಿ `iss`, `aud`, ಮತ್ತು `typ`
> ಎರಡನ್ನೂ; ನೀವು ಸಂರಚಿಸಿದ issuer ಗಳನ್ನಷ್ಟೇ ನಂಬಿ.

## ಪ್ರತಿ authorization server ಗೆ ಒಮ್ಮೆ ನೋಂದಾಯಿಸಿ

ಪ್ರತಿಯೊಂದು ಆಯ್ಕೆಯನ್ನೂ ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್‌ಗಳು "**ಮಾಡುವುದು ಸೂಕ್ತ**" ಈ ಕ್ರಮದಲ್ಲಿ ನೋಂದಾಯಿಸಬೇಕು
([ಕ್ಲೈಂಟ್ ನೋಂದಣಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. ಆ authorization server ಗಾಗಿ ಪೂರ್ವನೋಂದಾಯಿತ ಕ್ಲೈಂಟ್ ಮಾಹಿತಿ.
2. Client ID Metadata Document (CIMD)authorization server ಹೊಂದಿಸಿದಾಗ
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR), ಇದನ್ನು ಹಳೆಯದಾಗಿ ಘೋಷಿಸಲಾಗಿದೆ ಮತ್ತು
   ಹಿಂದಿನ ಆವೃತ್ತಿಗಳ ಹೊಂದಾಣಿಕೆಗಾಗಿ ಉಳಿಸಲಾಗಿದೆ.
4. ಬಳಕೆದಾರರನ್ನು ಕೇಳಿ.

ರುಜುವಾತುಗಳು ಅವನ್ನು ನೀಡಿದ authorization server ಗೆ ಸೇರಿರುತ್ತವೆ. ಕ್ಲೈಂಟ್‌ಗಳು
"**ಕಡ್ಡಾಯವಾಗಿ** ಆ ರುಜುವಾತುಗಳನ್ನು ಅವನ್ನು ನೀಡಿದ ನಿರ್ದಿಷ್ಟ authorization server ಗೆ
ಸಂಬಂಧಿಸಬೇಕು; authorization server ನ `issuer` ಗುರುತಿಸುವಿಕೆಯ ಆಧಾರದ ಮೇಲೆ”, ಮತ್ತು
"**ಕಡ್ಡಾಯವಾಗಿ ಮಾಡಬಾರದು** ಬೇರೆ authorization server ನ ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳನ್ನು ಮರುಬಳಕೆ ಮಾಡುವುದು”
(ಅದೇ ಪುಟದಲ್ಲಿ, Authorization Server Binding).

ಇಲ್ಲಿ [ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 07](transcripts/07-client-registration.md)ನಲ್ಲಿ, notes server
tenant 1 ನಿಂದ tenant 2 ಕ್ಕೆ ಬದಲಾಗುತ್ತದೆ. ಮೂರು desktop ಕ್ಲೈಂಟ್‌ಗಳ ಬಳಿ tenant 1 ನೀಡಿದ `notes-desktop`,
ರುಜುವಾತುಗಳಿವೆ; ಆದ್ದರಿಂದ ಯಾವುದೂ ಅವನ್ನು tenant 2 ಗೆ ಕಳುಹಿಸುವುದಿಲ್ಲ:

- CIMD ಕ್ಲೈಂಟ್ ತನ್ನ HTTPS client ID ಅನ್ನು ಬಳಸುತ್ತದೆ; ಇದು CIMD ಬೆಂಬಲಿಸುವ ಯಾವುದೇ authorization
  server ನಲ್ಲಿಯೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. ಅದು ನೋಂದಣಿ endpoint ಅನ್ನು ಎಂದಿಗೂ ಕರೆಯುವುದಿಲ್ಲ.
- ಇದನ್ನು ಬಿಟ್ಟುಬಿಡುವ DCR ಕ್ಲೈಂಟ್ `application_type` ತಿರಸ್ಕೃತವಾಗುತ್ತದೆ, ಏಕೆಂದರೆ OIDC
  ಅದನ್ನು `web` ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ ಮತ್ತು `web` ಅಪ್ಲಿಕೇಶನ್ loopback redirect URI ಬಳಸಲಾಗದು. DCR
  ಕ್ಲೈಂಟ್‌ಗಳು "**ಕಡ್ಡಾಯವಾಗಿ** ಸೂಕ್ತವಾದುದನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸಬೇಕು `application_type`".
- ಇದನ್ನು ಕಳುಹಿಸುವ DCR ಕ್ಲೈಂಟ್ `application_type: "native"` ಯಶಸ್ವಿಯಾಗುತ್ತದೆ ಮತ್ತು
  ಹೊಸ client ID ಯನ್ನು tenant 2 ರ issuer ಅಡಿಯಲ್ಲಿ ಉಳಿಸುತ್ತದೆ.

DCR ಮೂಲಕ service identity ಯನ್ನೂ ರಚಿಸಲಾಗದು. ಈ
ಲ್ಯಾಬ್‌ನಲ್ಲಿರುವ authorization server ಸಾರ್ವಜನಿಕ ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಮಾತ್ರ `authorization_code` ಮತ್ತು
`refresh_token` grants ಗಳೊಂದಿಗೆ ನೋಂದಾಯಿಸುತ್ತದೆ; CIMD ದಸ್ತಾವೇಜು ತನ್ನದೇ ಆದದನ್ನು ನೀಡಲಾರದು
`client_credentials`.

## ಸರ್ವರ್ ಪರಿಶೀಲಿಸಬಹುದಾದ ವಿನಂತಿ metadata ಕಳುಹಿಸಿ

ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ಗಳಲ್ಲಿನ ಪ್ರತಿಯೊಂದು MCP ವಿನಂತಿಯೂ ಇವುಗಳನ್ನು ಹೊಂದಿರುತ್ತದೆ `Mcp-Method` ಮತ್ತು `Mcp-Name`
JSON-RPC body ಜೊತೆಗೆ headers
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
fixture MCP server ಟೋಕನ್ ಪರಿಶೀಲಿಸುತ್ತದೆ; ನಂತರ ಅದರ headers
body ಗೆ ಹೊಂದಿಕೆಯಾಗದ ವಿನಂತಿಯನ್ನು HTTP `400` ಮತ್ತು JSON-RPC ದೋಷದೊಂದಿಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ `-32020`, ಅದನ್ನು
ಯಾವುದೇ ಟೂಲ್ ಚಲಾಯಿಸುವ ಮೊದಲು. ಇನ್ನು
ಕ್ಲೈಂಟ್ ತನ್ನ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ ಮತ್ತು ಕ್ಲೈಂಟ್ ಮಾಹಿತಿಯನ್ನೂ ಕಳುಹಿಸುತ್ತದೆ `_meta` ಪ್ರತಿ
ವಿನಂತಿಯಲ್ಲೂ, ಏಕೆಂದರೆ ಅವನ್ನು ನೆನಪಿಟ್ಟುಕೊಳ್ಳುವ session ಇಲ್ಲ.

## ಲ್ಯಾಬ್ ಚಲಾಯಿಸಿ

ಅನುಸರಿಸಿ [Python ಪರಿಹಾರ](solution/python/README.md) ಸೆಟಪ್ ಮಾಡಲು, ನಂತರ
ನಿಂದ demo ಚಲಾಯಿಸಿ `solution/python`:

```powershell
python -W error demo.py
```

demo ಎಂಟು ಸನ್ನಿವೇಶಗಳನ್ನು ಚಲಾಯಿಸಿ ಒಂದು JSON ವರದಿಯನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. commit ಮಾಡಲಾದ HTTP
ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ಗಳು ಅದೇ ವಿನಂತಿಗಳನ್ನು wire ನಲ್ಲಿ ತೋರಿಸುತ್ತವೆ:

| ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ | ಗಮನಿಸಬೇಕಾದದ್ದು |
| --- | --- |
| [01 ಬಳಕೆದಾರರ ಪರವಾಗಿ ನಿಯೋಜನೆ](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` redirect ನಲ್ಲಿರುವುದು, ಇದಕ್ಕೆ step-up `notes:read notes:write` |
| [02 ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳು](transcripts/02-client-credentials.md) | ಕ್ಲೈಂಟ್ assertion, `sub` ಸಮಾನವಾಗಿರುತ್ತದೆ `client_id`, `403 user_delegation_required` |
| [03 ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ authorization](transcripts/03-enterprise-managed-authorization.md) | ಟೋಕನ್ ವಿನಿಮಯ `audience`, JWT bearer grant, MCP server ID-JAG ಅನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ |
| [04 ವಿಸ್ತರಣೆ ಪ್ರಕಟಿಸಲಾಗಿಲ್ಲ](transcripts/04-extension-not-advertised.md) | IdP ವಿನಂತಿ ಇಲ್ಲ, authorization code flow ಗೆ ಪರ್ಯಾಯ ಕ್ರಮ |
| [05 ಪಥವಿರುವ issuer ಅನ್ವೇಷಣೆ](transcripts/05-pathful-issuer-discovery.md) | ಎರಡು `404` ಉತ್ತರಗಳು, ನಂತರ ಮೂರನೇ URL ನಲ್ಲಿನ metadata |
| [06 ರಿಫ್ರೆಶ್ ಟೋಕನ್ ನಿರಾಕರಿಸಲಾಗಿದೆ](transcripts/06-refresh-token-declined.md) | `offline_access` ಕೋರಲಾದ, `notes:read` ಮಂಜೂರಾದ, ಮರುಅಧಿಕಾರೀಕರಣ |
| [07 ಕ್ಲೈಂಟ್ ನೋಂದಣಿ](transcripts/07-client-registration.md) | CIMD, ತಿರಸ್ಕರಿಸಿದ DCR ವಿನಂತಿ, ನಂತರ `application_type` `native` |

### ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್

ವರದಿಯನ್ನು ಇಲ್ಲಿ ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸಲಾಗಿದೆ: ಕೆಲವು ಕೀಗಳನ್ನು ಬಿಟ್ಟಿದ್ದೇವೆ, ಮತ್ತು ತೋರಿಸಿರುವ ಪ್ರತಿಯೊಂದು ಮೌಲ್ಯವೂ
ಡೆಮೊಗೆ ನಿಖರವಾಗಿ ಹೊಂದುತ್ತದೆ. ಈ ಬ್ಲಾಕ್‌ನ್ನು ಇದಕ್ಕೆ ಹೋಲಿಸುವ ಪರೀಕ್ಷೆಯಿದೆ `demo.py`.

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

33 ಪರೀಕ್ಷೆಗಳು ಯಶಸ್ವಿಯಾಗುವ ನಿರೀಕ್ಷೆಯಿದೆ. ಪ್ರತಿಯೊಂದು ಪರೀಕ್ಷೆಯ ಕೊನೆಯಲ್ಲಿ ಆಡಿಟ್ ನಡೆಯುತ್ತದೆ; ಅದು ವಿನಂತಿಯ
ಲಾಗ್ ಅನ್ನು ಓದಿ, ನೀಡಲಾದ ಅಥವಾ ಸ್ವೀಕರಿಸಲಾದ ಪ್ರತಿಯೊಂದು ಟೋಕನ್ ಅನ್ನು ಪರಿಶೀಲಿಸಿ, ಅದನ್ನು
ಸಂರಚನೆಯಿಂದ ಪಡೆದ ಮಿತಿಗಳೊಂದಿಗೆ ಹೋಲಿಸುತ್ತದೆ: ಪ್ರತಿ MCP ಸರ್ವರ್ ನಿರ್ಧರಿಸಿದ ಸ್ಕೋಪ್‌ಗಳು, ಪ್ರತಿ
ಸೇವೆಯ ಅನುಮತಿಗಳು ಮತ್ತು ಪ್ರತಿ ಗುಂಪಿನ IdP ನೀತಿ. ರಿಫ್ರೆಶ್ ಅನ್ನು ಅದು ಬಂದ ಗ್ರಾಂಟ್‌ನೊಂದಿಗೆ
ಹೋಲಿಸಿಯೂ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ. ಆದ್ದರಿಂದ ಯಾವುದೇ ಫ್ಲೋ ಗುಟ್ಟಾಗಿ ಪ್ರವೇಶವನ್ನು
ವಿಸ್ತರಿಸಿದರೂ ಪರೀಕ್ಷೆ ಯಶಸ್ವಿಯಾಗುವುದಿಲ್ಲ; ಪ್ರತಿಯೊಂದು ರೀತಿಯ ವಿಸ್ತರಣೆಯನ್ನೂ ಆಡಿಟ್ ಪತ್ತೆಹಚ್ಚುತ್ತದೆ ಎಂಬುದನ್ನು ಮೆಟಾ-ಪರೀಕ್ಷೆ ಸಾಬೀತುಪಡಿಸುತ್ತದೆ.

| ಮಾನದಂಡ | ಪರೀಕ್ಷೆ |
| --- | --- |
| ID-JAG ವಿನಿಮಯ ರೇಖಾಚಿತ್ರದಲ್ಲಿನ ಇಶ್ಯೂಯರ್‌ಗಳು ಮತ್ತು ಆಡಿಯನ್ಸ್‌ಗಳು ನೈಜ ಟೋಕನ್‌ಗಳಿಗೆ ಹೊಂದುತ್ತವೆ | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್ಸ್ ಒಪ್ಪಂದದ ರೇಖಾಚಿತ್ರದಲ್ಲಿನ ಇಶ್ಯೂಯರ್‌ಗಳು ಮತ್ತು ಆಡಿಯನ್ಸ್‌ಗಳು ನೈಜ ಟೋಕನ್‌ಗಳಿಗೆ ಹೊಂದುತ್ತವೆ | `test_c1_client_credentials_contract_issuers_and_audiences` |
| ಸೇವೆಯ ಗುರುತು ಮತ್ತು ಬಳಕೆದಾರರ ನಿಯೋಜನೆಯ ನಡುವಿನ ಕೋಷ್ಟಕವು ಫಿಕ್ಚರ್‌ಗಳಿಗೆ ಹೊಂದುತ್ತದೆ | `test_c2_service_identity_versus_user_delegation_table` |
| ಸ್ಥಳೀಯ ಮೆಟಾಡೇಟಾ ಮಾತ್ರ; ಸಾಕೆಟ್‌ಗಳನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಲಾಗಿದೆ | `test_c3_all_metadata_comes_from_local_fixtures` |
| ಪಾಥ್‌ಫುಲ್ ಇಶ್ಯೂಯರ್: ಮೊದಲು ಸೇರಿಸುವುದು, ನಂತರ ಜೋಡಿಸುವುದು—SEP-2351 ಕ್ರಮದಲ್ಲಿ | `test_c4_pathful_issuer_insertion_then_appending_order` |
| ಅಧಿಕಾರ ಸರ್ವರ್ ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಅನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ; ಕ್ಲೈಂಟ್ ಅದೇ ಸ್ಕೋಪ್‌ಗಳೊಂದಿಗೆ ಮರುಅಧಿಕಾರ ಪಡೆಯುತ್ತದೆ | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE ಜೊತೆಗೆ ಬಳಕೆದಾರರ ನಿಯೋಜನೆ ಮತ್ತು `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| ಮೂರು ವಿಭಿನ್ನ ಆಡಿಯನ್ಸ್‌ಗಳು; MCP ಸರ್ವರ್ ಎಂದಿಗೂ ID-JAG ಅನ್ನು ಸ್ವೀಕರಿಸುವುದಿಲ್ಲ | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ತಪ್ಪಾದ ಆಡಿಯನ್ಸ್‌ನ ಟೋಕನ್ ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ | `test_wrong_audience_token_rejected` |
| EMA ಜಾಹೀರಾತು ಮಾಡದಿದ್ದಾಗ ಪರ್ಯಾಯ ವಿಧಾನ | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್ಸ್ ಬೆಂಬಲಿತವಲ್ಲ | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ಟೋಕನ್ ವಿನಂತಿಗೂ ಮುನ್ನ ಅಸಾಮ್ಯವನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| ಮೂರು ಇಶ್ಯೂಯರ್ ಪರಿಶೀಲನೆಗಳು ವಿಭಿನ್ನವಾಗಿವೆ | `test_three_issuer_checks_are_distinct` |
| ರಿಫ್ರೆಶ್ ಸ್ಕೋಪ್ ಅನ್ನು ಎಂದಿಗೂ ವಿಸ್ತರಿಸುವುದಿಲ್ಲ | `test_refresh_never_broadens_scope` |
| EMA ಹೊಸ ID-JAG ಮೂಲಕ ನವೀಕರಿಸುತ್ತದೆ; ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಮೂಲಕವಲ್ಲ | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| ಅಧಿಕಾರ ಸರ್ವರ್ ಅಮಾನ್ಯ ID-JAGಗಳನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ: ತಪ್ಪಾದ `aud`, `resource`, `client_id`, `typ`, ಅಥವಾ ಸಹಿ ಕೀ; ಅವಧಿ ಮೀರಿರುವುದು; ವಿಷಯ ಇಲ್ಲದಿರುವುದು; ಅಥವಾ ID-JAG ವ್ಯಾಪ್ತಿಯನ್ನು ಮೀರಿದ ಸ್ಕೋಪ್ | `test_as_rejects_id_jag_claim_violations` |
| ಟೋಕನ್ ವಿನಿಮಯದ ವೇಳೆ IdP ಗುಂಪಿನ ನೀತಿ ಮತ್ತು ಆಡಿಯನ್ಸ್ ನಿಯಮಗಳನ್ನು ಅನ್ವಯಿಸುತ್ತದೆ | `test_idp_enforces_policy_on_token_exchange` |
| ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್ಸ್ ಪ್ರತಿ ಸೇವೆಯ ಅನುಮತಿಗಳೊಳಗೆ ಇರುತ್ತವೆ | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| ಎರಡೂ ಟೋಕನ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು ಬಹು ಕ್ಲೈಂಟ್ ದೃಢೀಕರಣ ವಿಧಾನಗಳನ್ನು HTTP 400 ಮೂಲಕ ತಿರಸ್ಕರಿಸುತ್ತವೆ `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` ಮತ್ತು `Mcp-Name` ಬಾಡಿಗೆಗೆ ಹೊಂದಿಕೆಯಾಗಬೇಕು | `test_mcp_request_headers_must_match_body` |
| ಇಶ್ಯೂಯರ್ ಆಧಾರಿತ ಕ್ರೆಡೆನ್ಷಿಯಲ್ಸ್ | `test_credentials_keyed_by_issuer_after_server_moves` |
| ನೋಂದಣಿ ಕ್ರಮ, CIMD ಮತ್ತು DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK ಪ್ರೊವೈಡರ್‌ಗಳು ಫಿಕ್ಚರ್‌ಗಳೊಂದಿಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| ವಿಸ್ತರಣೆಯನ್ನು ಆಡಿಟ್ ಪತ್ತೆಹಚ್ಚುತ್ತದೆ | `test_audit_detects_each_kind_of_broadening` |
| ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ಗಳು ಮತ್ತು ಈ README ಫಿಕ್ಚರ್‌ಗಳಿಗೆ ಹೊಂದುತ್ತವೆ | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

ಈ [TypeScript ಪೋರ್ಟ್](solution/typescript/README.md) ಇದರೊಂದಿಗೆ ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸುತ್ತದೆ
ಅದೇ ಆಡಿಟ್. ಇಂದ `solution/typescript`, ಚಲಾಯಿಸಿ `npm ci`, `npm run build`, ಮತ್ತು
`npm test`. ಅವು ಮೂರು ಆಡಿಯನ್ಸ್‌ಗಳು, ತಪ್ಪಾದ ಆಡಿಯನ್ಸ್ ತಿರಸ್ಕಾರ,
ಪರ್ಯಾಯ ವಿಧಾನ ಮತ್ತು ಅದರ ಸ್ವಚ್ಛ ವಿಫಲತೆ, RFC 9207 `iss` ಅಸಾಮ್ಯ, ನಿರಾಕರಿಸಿದ
ರಿಫ್ರೆಶ್ ಟೋಕನ್, ಪಾಥ್‌ಫುಲ್ ಡಿಸ್ಕವರಿ ಮತ್ತು ಇಶ್ಯೂಯರ್ ಆಧಾರಿತ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿವೆ.

## ನೈಜ ಟೆನಂಟ್‌ನೊಂದಿಗೆ ಪ್ರಯತ್ನಿಸಿ

ನೈಜ ಗುರುತು ಪೂರೈಕೆದಾರರ ವಿರುದ್ಧ ಈ ಲ್ಯಾಬ್ ಅನ್ನು ಮರುಚಲಾಯಿಸಲು, ಮೊದಲು ಅದರ ಪ್ರಕಟಿತ
ಮೆಟಾಡೇಟಾವನ್ನು ಪರಿಶೀಲಿಸಿ. ಇದನ್ನು ಹುಡುಕಿ `authorization_grant_profiles_supported` MCPಯಲ್ಲಿ
ಅಧಿಕಾರ ಸರ್ವರ್‌ನಲ್ಲಿ ಮತ್ತು `identity_chaining_requested_token_types_supported`
IdPಯಲ್ಲಿ. ಇವೆರಡರಲ್ಲಿ ಯಾವುದಾದರೂ ಇಲ್ಲದಿದ್ದರೆ, ಆ ಪೂರೈಕೆದಾರ EMA ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ; ನಿಮ್ಮ
ಕ್ಲೈಂಟ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ 04ರಲ್ಲಿರುವಂತೆ ಪರ್ಯಾಯ ವಿಧಾನಕ್ಕೆ ಹೋಗಬೇಕು. ನಂತರ ಡಿಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳನ್ನು
ಇದರಲ್ಲಿರುವ ಕೋಷ್ಟಕದೊಂದಿಗೆ ಹೋಲಿಸಿ [ಲ್ಯಾಬ್‌ನ ಪ್ರತಿಯೊಂದು ಟೋಕನ್](#every-token-in-the-lab).

> [!NOTE]
> ಈ ಲ್ಯಾಬ್ ಅನ್ನು Microsoft Entra ID, Okta ಅಥವಾ ಬೇರೆ ಯಾವುದೇ
> ಹೋಸ್ಟ್ ಮಾಡಲಾದ IdP ವಿರುದ್ಧ ನಡೆಸಿಲ್ಲ. ನಿರ್ದಿಷ್ಟ ಪೂರೈಕೆದಾರ ID-JAGಗಳನ್ನು ನೀಡುತ್ತದೆಯೇ, ಮತ್ತು ಯಾವ ಕ್ಲೇಮ್‌ಗಳೊಂದಿಗೆ ನೀಡುತ್ತದೆ ಎಂಬುದು
> **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ** ಇಲ್ಲಿ. ಈ [Entra ID ಪಾಠವು](../mcp-security-entra/README.md)
> ನೈಜ ಟೆನಂಟ್‌ನೊಂದಿಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಬಳಕೆದಾರ ನಿಯೋಜನೆ ಸಂರಚನೆಯನ್ನು ತೋರಿಸುತ್ತದೆ.

## ಈ ಲ್ಯಾಬ್ ಪರಿಶೀಲಿಸದ ವಿಷಯಗಳು

ಇವು ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ನಡೆಸದ ವಿಷಯಗಳು; ಪ್ರತಿಯೊಂದಕ್ಕೂ **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ**:

- ಎಂದು ಗುರುತು ಹಾಕಲಾಗಿದೆ. Microsoft Entra ID ಮತ್ತು Okta ಸೇರಿದಂತೆ ನೈಜ ಗುರುತು ಪೂರೈಕೆದಾರರ ವರ್ತನೆ.
- ನೈಜ ನೆಟ್‌ವರ್ಕಿಂಗ್ ಮತ್ತು TLS. ಎಲ್ಲಾ ವಿನಂತಿಗಳೂ ಪ್ರಕ್ರಿಯೆಯೊಳಗಿನ ಫಂಕ್ಷನ್ ಕರೆಗಳಾಗಿವೆ.
- TypeScript ಪೋರ್ಟ್‌ನಲ್ಲಿ ಪುನರಾವರ್ತಿಸದ Python ಲ್ಯಾಬ್‌ನ ಭಾಗಗಳು, ಉದಾಹರಣೆಗೆ
  SDK ಪ್ರೊವೈಡರ್ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು CIMD ಹಾಗೂ DCR ನೋಂದಣಿ. ಅವುಗಳ ಪಟ್ಟಿಯನ್ನು README ನೀಡುತ್ತದೆ.
- ಈ READMEಯ Markdown ಲಿಂಟಿಂಗ್ ಮತ್ತು Mermaid ರೆಂಡರಿಂಗ್.
- ಸಂಪೂರ್ಣ MCP ಸರ್ವರ್ ಅನುಸರಣೆ. ಫಿಕ್ಚರ್ ಸರ್ವರ್ ಇದಕ್ಕೆ ಮಾತ್ರ ಉತ್ತರಿಸುತ್ತದೆ `tools/call` ಮಾತ್ರ.
  ಅದರ ಸಾಮರ್ಥ್ಯಗಳ ಆಬ್ಜೆಕ್ಟ್ ಒಂದು `server/discover` ಫಲಿತಾಂಶದಲ್ಲಿ ಇರುವಂತೆಯೇ ಇರುತ್ತದೆ,
  ಆದರೆ ಅದು `server/discover` ವಿಧಾನವನ್ನು ಒದಗಿಸುವುದಿಲ್ಲ.
- ಟೋಕನ್ ವಿನಿಮಯದ ವಿಷಯವಾಗಿ SAML ಅಸರ್ಷನ್‌ಗಳು ಅಥವಾ IdP ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು.
- ಉತ್ಪಾದನಾ ಕೀ ನಿರ್ವಹಣೆ. ಪ್ರಾರಂಭದ ವೇಳೆ ಫಿಕ್ಚರ್‌ಗಳು ತಾತ್ಕಾಲಿಕ ಕೀಗಳನ್ನು ಸೃಷ್ಟಿಸುತ್ತವೆ.

## ಇದು ಇತರ ಪಾಠಗಳೊಂದಿಗೆ ಹೇಗೆ ಸಂಬಂಧಿಸಿದೆ

- [MCP ಭದ್ರತೆ](../../02-Security/README.md) MCPಗಾಗಿ OAuth ಅನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ ಮತ್ತು ಇದರಲ್ಲಿ
  TypeScript CIMD ಮತ್ತು DCR ಮಾದರಿ ಇದೆ.
- [Entra ID](../mcp-security-entra/README.md) ಬಳಕೆದಾರರ ನಿಯೋಜನೆಗಾಗಿ ಸಾಮಾನ್ಯ Entra ಪ್ರವೇಶ
  ಟೋಕನ್‌ಗಳನ್ನು ನೀಡುತ್ತದೆ. ಇದು ID-JAG ವಿನಿಮಯವನ್ನು ತೋರಿಸುವುದಿಲ್ಲ.
- [OAuth 2.0 ಡೆಮೊ](../mcp-oauth2-demo/README.md) Spring ಅಧಿಕಾರ
  ಸರ್ವರ್ ಅನ್ನು ಚಲಾಯಿಸುತ್ತದೆ; ಇದರಲ್ಲಿ `client_credentials`ಇದೆ. ಇದು ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್ಸ್
  ವಿಸ್ತರಣೆಯ ಒಪ್ಪಂದಕ್ಕಿಂತ ಹಳೆಯದು; ಉದಾಹರಣೆಗೆ ಕ್ಲೈಂಟ್ ಅಸರ್ಷನ್ ಆಡಿಯನ್ಸ್.

## ಮೂಲದ ಪ್ರಾಮಾಣಿಕತೆ

ಕೆಳಗೆ ಪಟ್ಟಿ ಮಾಡಿರುವ ಪ್ರಕಟಿತ ಪುಟಗಳ ಆಧಾರದಲ್ಲಿ 2026-12-03ರಂದು ಪರಿಶೀಲಿಸಲಾಗಿದೆ. ಎರಡೂ ಅಧಿಕಾರ
ವಿಸ್ತರಣೆಗಳನ್ನು **ಸ್ಥಿರ** ಎಂದು
[ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನದಲ್ಲಿ](https://modelcontextprotocol.io/extensions/overview).

### ನಿಯಮಾತ್ಮಕ ಮೂಲಗಳು

| ವಿಷಯ | ಮೂಲ | ಸ್ಥಿತಿ |
| --- | --- | --- |
| EMA: ಟೋಕನ್ ವಿನಿಮಯ `audience` ಮತ್ತು `resource` (MUST), ಪ್ರವೇಶ ಟೋಕನ್ ಆಡಿಯನ್ಸ್ (MUST), ಇದರ ಮೂಲಕ ಡಿಸ್ಕವರಿ `authorization_grant_profiles_supported` | [EMA ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) ವಿಭಾಗಗಳು 4, 5.1, 6 | SEP-990, ಸ್ಥಿರ |
| ID-JAG ಸ್ವರೂಪ, `typ` `oauth-id-jag+jwt`, ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಇಲ್ಲ (SHOULD NOT), IdP ಮೆಟಾಡೇಟಾ | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) ವಿಭಾಗಗಳು 4.4.1, 4.4.3, 7 | IETF ಇಂಟರ್ನೆಟ್-ಕರಡು |
| ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್ಸ್: ಅಸರ್ಷನ್ `iss`, `sub`, ಮತ್ತು `aud` (ಇಶ್ಯೂಯರ್ ಮಾತ್ರ), ಕ್ಲೈಂಟ್ ಸಾಮರ್ಥ್ಯವು `_meta`ನಲ್ಲಿ, ಐಚ್ಛಿಕ ಸರ್ವರ್ ಪ್ರಕಟಣೆ | [OAuth ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಷಿಯಲ್ಸ್](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, ಸ್ಥಿರ |
| ವಿಸ್ತರಣೆಗಳು ಐಚ್ಛಿಕ; ಬೆಂಬಲವಿಲ್ಲದಿದ್ದರೆ ಪರ್ಯಾಯ ವಿಧಾನಕ್ಕೆ ಹೋಗಿ ಅಥವಾ ತಿರಸ್ಕರಿಸಿ | [ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | ಪ್ರಸ್ತುತ |
| ಪಾಥ್‌ಫುಲ್ ಇಶ್ಯೂಯರ್ ಡಿಸ್ಕವರಿ ಕ್ರಮ (MUST), ನಿಖರ ಮೆಟಾಡೇಟಾ ಇಶ್ಯೂಯರ್ (MUST) | [ಅಧಿಕಾರ ಸರ್ವರ್ ಡಿಸ್ಕವರಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), ರಿಫ್ರೆಶ್ ಟೋಕನ್ ಇದೆಂದು ಊಹಿಸಬಾರದು (MUST NOT), ರಿಸೋರ್ಸ್ ಮೆಟಾಡೇಟಾದಲ್ಲಿ ಇಲ್ಲ (SHOULD NOT) | [ರಿಫ್ರೆಶ್ ಟೋಕನ್‌ಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| ಸ್ಟೆಪ್-ಅಪ್ ಸ್ಕೋಪ್‌ಗಳ ಒಕ್ಕೂಟವನ್ನು ಕೇಳುತ್ತದೆ | [ಸ್ಟೆಪ್-ಅಪ್ ಅಧಿಕಾರ ಫ್ಲೋ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| ಅಧಿಕಾರ ಪ್ರತಿಕ್ರಿಯೆ `iss` ಮೌಲ್ಯೀಕರಣ (MUST), ಸಾಮಾನ್ಯೀಕರಣ ಇಲ್ಲ (MUST NOT) | [ಅಧಿಕಾರ ಪ್ರತಿಕ್ರಿಯೆ ಮೌಲ್ಯೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| ನೋಂದಣಿ ಕ್ರಮ (SHOULD), `application_type` (MUST), ಇಶ್ಯೂಯರ್ ಆಧಾರಿತ ಕ್ರೆಡೆನ್ಷಿಯಲ್‌ಗಳು (MUST) | [ಕ್ಲೈಂಟ್ ನೋಂದಣಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR ಅಪ್ರಚಲಿತ |
| ರಿಫ್ರೆಶ್ ಸ್ಕೋಪ್ ಅನ್ನು ವಿಸ್ತರಿಸಲಾರದು | [RFC 6749 ವಿಭಾಗ 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| ಮೆಟಾಡೇಟಾ URLಗಳು ಮತ್ತು ಇಶ್ಯೂಯರ್ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) ವಿಭಾಗಗಳು 3.1 ಮತ್ತು 3.3 | RFC |
| ಪ್ರವೇಶ ಟೋಕನ್ `typ` `at+jwt` ಮತ್ತು `iss` ಮತ್ತು `aud` ಪರಿಶೀಲನೆಗಳು | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) ವಿಭಾಗ 4 | RFC |
| ಟೋಕನ್ ವಿನಿಮಯ, JWT ಬೇರರ್ ಗ್ರಾಂಟ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಅಸರ್ಷನ್‌ಗಳು, PKCE, ರಿಸೋರ್ಸ್ ಸೂಚಕಗಳು, ಸಂರಕ್ಷಿತ ರಿಸೋರ್ಸ್ ಮೆಟಾಡೇಟಾ | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### ಲ್ಯಾಬ್‌ನ ಅಭ್ಯಾಸ; ನಿರ್ದಿಷ್ಟತೆಯಲ್ಲ

- ಈ `user_delegation_required` ದೋಷ ಮತ್ತು ಸೇವಾ ಟೋಕನ್‌ಗಳಿಂದ ಬಳಕೆದಾರರ ಸಾಧನಗಳನ್ನು ಕರೆ ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ ಎಂಬ ನಿಯಮ
  ಈ ಲ್ಯಾಬ್‌ನ ಸರ್ವರ್ ನೀತಿಗಳಾಗಿವೆ.
- IdPಯ ಗುಂಪಿನ ನೀತಿ, ಪ್ರತಿ ಸೇವೆಗೆ ಇರುವ ಸ್ಕೋಪ್ ಅನುಮತಿಗಳು ಮತ್ತು
  ಅಧಿಕಾರ ಸರ್ವರ್ ಕೈಬಿಡುವ ಆಯ್ಕೆ `offline_access` ಫಿಕ್ಚರ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳಾಗಿವೆ.
- ರಿಫ್ರೆಶ್ ಟೋಕನ್ ನಿರಾಕರಿಸಿದ ನಂತರ ಅದೇ ಸ್ಕೋಪ್‌ಗಳೊಂದಿಗೆ ಮರುಅಧಿಕಾರ ಪಡೆಯುವುದು, ಮೇಲಿನ MUST NOT ನಿಯಮದಿಂದ ಉಂಟಾಗುವ ಸುರಕ್ಷಿತ
  ಅಭ್ಯಾಸ. ಮುಂದೇನು ಮಾಡಬೇಕೆಂದು ನಿರ್ದಿಷ್ಟತೆ
  ಕ್ಲೈಂಟ್‌ಗೆ ಸೂಚಿಸುವುದಿಲ್ಲ.
- ಬಳಕೆದಾರ ವಿಷಯಕ್ಕೆ ಹೊಂದುವ ಕ್ಲೈಂಟ್ ID ಅನ್ನು ನಿರಾಕರಿಸುವುದು, ಮರುಬಳಕೆಯಾದ ಅಸರ್ಷನ್‌ಗಳನ್ನು ತಿರಸ್ಕರಿಸುವುದು ಮತ್ತು
  ಅಸರ್ಷನ್‌ನ ಅವಧಿಯನ್ನು 300 ಸೆಕೆಂಡುಗಳಿಗೆ ಸೀಮಿತಗೊಳಿಸುವುದು ಭದ್ರತಾ ಬಲವರ್ಧನೆಯ
  ಆಯ್ಕೆಗಳಾಗಿವೆ.
- `X-Fixture-User` ಬ್ರೌಸರ್ ಸೆಷನ್‌ಗೆ ಬದಲಿಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. ನೈಜ ಅಧಿಕಾರ ಸರ್ವರ್‌ಗಳು
  ಕುಕೀಗಳು ಮತ್ತು ಸೈನ್-ಇನ್ ಪುಟವನ್ನು ಬಳಸುತ್ತವೆ.

ಮರಳಿ [ಸುಧಾರಿತ ವಿಷಯಗಳು](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
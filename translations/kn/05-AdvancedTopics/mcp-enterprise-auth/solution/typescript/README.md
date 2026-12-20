# ಉದ್ಯಮ ದೃಢೀಕರಣ ಪ್ರಯೋಗಾಲಯ: TypeScript ಪರಿಹಾರ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿರುವುದು [MCP ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಪೋರ್ಟ್ ಪ್ರಯೋಗಾಲಯದ ಮುಖ್ಯ ಒಪ್ಪಂದವನ್ನು ಪ್ರಕ್ರಿಯೆಯೊಳಗೆ ನಡೆಸುತ್ತದೆ; ಅದೇ ಸ್ಥಳೀಯ ವಿತರಕರು,
ಆಡಿಯನ್ಸ್‌ಗಳು ಮತ್ತು ಕ್ಲೈಂಟ್ IDಗಳನ್ನು ಹೊಂದಿದೆ [Python ಪರಿಹಾರ](../python/README.md). ಇದಕ್ಕೆ
MCP ಸಾರಿಗೆ ಅಗತ್ಯವಿಲ್ಲ, ಏಕೆಂದರೆ ಇದು ಟೋಕನ್ ನೀಡಿಕೆ ಮತ್ತು ಪರಿಶೀಲನೆಗಳನ್ನು ಒಳಗೊಳ್ಳುತ್ತದೆ;
MCP ಸಾರಿಗೆಯನ್ನಲ್ಲ. ಪ್ರತಿ ರನ್ ತನ್ನ ಸಹಿ ಕೀಗಳನ್ನು ಸೃಷ್ಟಿಸುವುದರಿಂದ, ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಯಾವುದೇ
ಕೀಗಳಿಲ್ಲ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- Node.js 26.14.0
- ಕ್ಲೌಡ್ ಸಂಪನ್ಮೂಲಗಳು, ಖಾತೆಗಳು ಅಥವಾ ನೆಟ್‌ವರ್ಕ್ ಪ್ರವೇಶದ ಅಗತ್ಯವಿಲ್ಲ

## ಚಲಾಯಿಸುವುದು

ಈ ಫೋಲ್ಡರ್‌ನಿಂದ, ಹೀಗೆ ಚಲಾಯಿಸಿ:

```powershell
npm ci
npm run build
npm test
```

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶಗಳು `tests 13`, `pass 13`, ಮತ್ತು `fail 0`ಪ್ರತಿ ಸನ್ನಿವೇಶದ
ಟೋಕನ್ ಇಲ್ಲದ ಸಾರಾಂಶವನ್ನು ಮುದ್ರಿಸಲು, ಹೀಗೆ ಚಲಾಯಿಸಿ `npm start`.

## ಪರೀಕ್ಷೆಗಳು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ

ಪ್ರತಿ ಪರೀಕ್ಷೆಯು ಆಡಿಟ್‌ನೊಂದಿಗೆ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ; ಅದು `src/audit.ts`ನಲ್ಲಿ, ಪ್ರತಿ ಟೋಕನ್
ನೀಡಲಾಗಿದೆ ಅಥವಾ ಸ್ವೀಕರಿಸಲಾಗಿದೆ ಎಂಬುದನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ ಮತ್ತು ಯಾವುದೇ ಹರಿವು ಪ್ರವೇಶವನ್ನು ವಿಸ್ತರಿಸಿದರೆ ದೋಷವನ್ನು ಎಸೆಯುತ್ತದೆ. ನಿಲ್ಲಬೇಕಾದ ಹರಿವಿನಲ್ಲಿ
ಟೋಕನ್ ಪ್ರತಿಕ್ರಿಯೆಯೂ ಇರುವುದಿಲ್ಲ, ಟೂಲ್ ಫಲಿತಾಂಶವೂ ಇರುವುದಿಲ್ಲ.

| ಮಾನದಂಡ | ಪರೀಕ್ಷೆ |
| --- | --- |
| ID-JAG ವಿನಿಮಯದಲ್ಲಿ ಮೂರು ವಿಭಿನ್ನ ಆಡಿಯನ್ಸ್‌ಗಳು; MCP ಸರ್ವರ್ ID-JAG ಅನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳ ಟೋಕನ್‌ನಲ್ಲಿ ಬಳಕೆದಾರ ವಿಷಯ ಇರುವುದಿಲ್ಲ ಮತ್ತು ಅದು ಬಳಕೆದಾರ-ನಿಯೋಜಿತ ಟೂಲ್ ಅನ್ನು ಕರೆಯಲು ಸಾಧ್ಯವಿಲ್ಲ | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| ತಪ್ಪಾದ ಆಡಿಯನ್ಸ್‌ನ ಟೋಕನ್ ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ; ಸರಿಯಾದ ಆಡಿಯನ್ಸ್ ಹೊಂದಿರುವ ನಿಯಂತ್ರಣ ಟೋಕನ್ ಸ್ವೀಕರಿಸಲ್ಪಡುತ್ತದೆ | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA ಜಾಹೀರಾತು ಮಾಡದಿದ್ದಾಗ ಬಳಕೆದಾರ ನಿಯೋಜನೆಗೆ ಹಿಂತಿರುಗುವುದು | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA ಅಗತ್ಯವಿದ್ದಾಗ ಅಥವಾ ಪರ್ಯಾಯ ಮಾರ್ಗವಿಲ್ಲದಿದ್ದಾಗ ಸ್ವಚ್ಛ ವೈಫಲ್ಯ | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207ರ `iss` ಹೊಂದಾಣಿಕೆಯಾಗದಿರುವುದು ಯಾವುದೇ ಟೋಕನ್ ವಿನಂತಿಗೂ ಮುನ್ನ ಕ್ಲೈಂಟ್ ಅನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| ತಿರಸ್ಕರಿಸಲಾದ ರಿಫ್ರೆಶ್ ಟೋಕನ್, ಅದೇ ಸ್ಕೋಪ್‌ಗಳೊಂದಿಗೆ ಮರು-ಅಧಿಕಾರೀಕರಣಕ್ಕೆ ಕರೆದೊಯ್ಯುತ್ತದೆ | `handles a declined refresh token by re-authorizing with the same scopes` |
| ಆದರೆ `offline_access` AS ಅದನ್ನು ಪಟ್ಟಿ ಮಾಡದಿದ್ದಾಗ ವಿನಂತಿ ಇರುವುದಿಲ್ಲ | `doesn't ask for offline_access when the AS doesn't list it` |
| ರಿಫ್ರೆಶ್ ಎಂದಿಗೂ ಸ್ಕೋಪ್‌ಗಳನ್ನು ಸೇರಿಸುವುದಿಲ್ಲ | `never lets a refresh add scopes` |
| SEP-2351 ಕ್ರಮದಲ್ಲಿನ ಪಥ ಹೊಂದಿರುವ ಮೆಟಾಡೇಟಾ URLಗಳು | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| ರುಜುವಾತುಗಳನ್ನು issuer ಆಧಾರದಲ್ಲಿ ಕೀಬದ್ಧಗೊಳಿಸಲಾಗುತ್ತದೆ | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE ಮೂಲಕ ಬಳಕೆದಾರ ನಿಯೋಜನೆ, `resource`, ಮತ್ತು ಹೆಚ್ಚುವರಿ ದೃಢೀಕರಣ ಹಂತ | `user delegation steps up to notes:write and acts for Alice` |

ನೀವು `iss` ಹೋಲಿಕೆಯನ್ನು `checkAuthorizationResponse` ನಿಂದ
`src/client.ts`ತೆಗೆದುಹಾಕಿದರೆ, ಎರಡು RFC 9207 ಪರೀಕ್ಷೆಗಳು ವಿಫಲವಾಗುತ್ತವೆ.

## ಈ ಪೋರ್ಟ್‌ನಲ್ಲಿ ಮರುಕಳಿಸದವು

Python ಪ್ರಯೋಗಾಲಯವು ಇವುಗಳನ್ನೂ ಒಳಗೊಂಡಿದೆ; ಈ ಪೋರ್ಟ್‌ನಲ್ಲಿ ಇವುಗಳಿಲ್ಲ:

- ಫಿಕ್ಚರ್‌ಗಳ ವಿರುದ್ಧ MCP Python SDK ದೃಢೀಕರಣ ಪೂರೈಕೆದಾರರು
- ಸರ್ವರ್ ಸ್ಥಳಾಂತರಗೊಂಡ ನಂತರ CIMD ಮತ್ತು DCR ನೋಂದಣಿ, ಹಾಗೆಯೇ DCR `application_type`
- ID-JAG ಕ್ಲೇಮ್ ಉಲ್ಲಂಘನೆಗಳು ಮತ್ತು IdP ಗುಂಪು ನೀತಿಯ ಕೋಷ್ಟಕಗಳು
- ಹೊಂದಿಕೆಯಾಗದ `Mcp-Method` ಅಥವಾ `Mcp-Name` ಹೆಡರ್‌ಗಳನ್ನು ಕಳುಹಿಸುವ ಪರೀಕ್ಷೆ. ಅವುಗಳನ್ನು
  ಸಂಪನ್ಮೂಲ ಸರ್ವರ್ ಪರಿಶೀಲಿಸುತ್ತದೆ, ಆದರೆ ಈ ಪೋರ್ಟ್‌ನ ಯಾವುದೇ ಪರೀಕ್ಷೆಯು ಹೊಂದಿಕೆಯಾಗದ ಮೌಲ್ಯವನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ.
- ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಮತ್ತು README ಸ್ಥಿರತೆ ಪರಿಶೀಲನೆಗಳು

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
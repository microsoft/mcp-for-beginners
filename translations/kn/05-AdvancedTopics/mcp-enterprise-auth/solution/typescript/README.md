# ಎಂಟರ್‌ಪ್ರೈಸ್ ದೃಢೀಕರಣ ಲ್ಯಾಬ್: TypeScript ಪರಿಹಾರ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿರುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಪೋರ್ಟ್ ಲ್ಯಾಬ್‌ನ ಮೂಲ ಒಪ್ಪಂದವನ್ನು ಪ್ರಕ್ರಿಯೆಯೊಳಗೆ ನಡೆಸುತ್ತದೆ; ಇದರಲ್ಲಿ ಅದೇ ಸ್ಥಳೀಯ ಇಶ್ಯೂಯರ್‌ಗಳು,
ಆಡಿಯನ್ಸ್‌ಗಳು ಮತ್ತು ಕ್ಲೈಂಟ್ IDಗಳು ಇವೆ; ಅವು [Python ಪರಿಹಾರ](../python/README.md)ದಲ್ಲಿರುವಂತೆಯೇ ಇವೆ. ಇದಕ್ಕೆ
MCP ಸಾರಿಗೆಗಿಂತ ಟೋಕನ್‌ಗಳ ವಿತರಣೆ ಮತ್ತು ಪರಿಶೀಲನೆಗೆ ಸಂಬಂಧಿಸಿರುವುದರಿಂದ MCP SDK ಅಗತ್ಯವಿಲ್ಲ.
ಪ್ರತಿ ರನ್ ತನ್ನದೇ ಸಹಿ ಕೀಗಳನ್ನು ರಚಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಯಾವುದೇ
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

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ `tests 13`, `pass 13`ಮತ್ತು `fail 0`ನ್ನು. ಪ್ರತಿ ಸನ್ನಿವೇಶದ
ಟೋಕನ್‌ಗಳಿಲ್ಲದ ಸಾರಾಂಶವನ್ನು ಮುದ್ರಿಸಲು, ಹೀಗೆ ಚಲಾಯಿಸಿ `npm start`.

## ಪರೀಕ್ಷೆಗಳು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ

ಪ್ರತಿ ಪರೀಕ್ಷೆಯೂ ಆಡಿಟ್‌ನೊಂದಿಗೆ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ; ಅದು `src/audit.ts`ನಲ್ಲಿ ಪ್ರತಿ ಟೋಕನ್‌ ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ
ವಿತರಿಸಲಾದ ಅಥವಾ ಸ್ವೀಕರಿಸಲಾದ ಟೋಕನ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಯಾವುದೇ ಹರಿವು ಪ್ರವೇಶವನ್ನು ವಿಸ್ತರಿಸಿದ್ದರೆ ದೋಷ ಎಸೆಯುತ್ತದೆ. ನಿಲ್ಲಲೇಬೇಕಾದ ಹರಿವಿನಲ್ಲಿ
ಟೋಕನ್ ಪ್ರತಿಕ್ರಿಯೆಯೂ ಇರುವುದಿಲ್ಲ, ಉಪಕರಣದ ಫಲಿತಾಂಶವೂ ಇರುವುದಿಲ್ಲ.

| ಮಾನದಂಡ | ಪರೀಕ್ಷೆ |
| --- | --- |
| ID-JAG ವಿನಿಮಯದಲ್ಲಿ ಮೂರು ವಿಭಿನ್ನ ಆಡಿಯನ್ಸ್‌ಗಳು; MCP ಸರ್ವರ್ ID-JAG ಅನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಶಿಯಲ್ಸ್ ಟೋಕನ್‌ನಲ್ಲಿ ಬಳಕೆದಾರ ಸಬ್ಜೆಕ್ಟ್ ಇರುವುದಿಲ್ಲ ಮತ್ತು ಅದು ಬಳಕೆದಾರರ ಪರವಾಗಿ ನಿಯೋಜಿಸಲಾದ ಉಪಕರಣವನ್ನು ಕರೆಯಲು ಸಾಧ್ಯವಿಲ್ಲ | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| ತಪ್ಪಾದ ಆಡಿಯನ್ಸ್ ಹೊಂದಿರುವ ಟೋಕನ್ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ; ಸರಿಯಾದ ಆಡಿಯನ್ಸ್ ಹೊಂದಿರುವ ನಿಯಂತ್ರಣ ಟೋಕನ್ ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA ಅನ್ನು ಜಾಹೀರಾತು ಮಾಡದಿದ್ದಾಗ ಬಳಕೆದಾರರ ಪರವಾಗಿ ನಿಯೋಜನೆಗೆ ಹಿಂತಿರುಗುವುದು | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA ಕಡ್ಡಾಯವಾಗಿದ್ದಾಗ ಅಥವಾ ಹಿಂತಿರುಗಲು ಪರ್ಯಾಯವಿಲ್ಲದಾಗ ಸರಿಯಾಗಿ ವಿಫಲವಾಗುವುದು | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| ಒಂದು RFC 9207 `iss` ಹೊಂದಾಣಿಕೆಯಾಗದಿರುವುದು, ಯಾವುದೇ ಟೋಕನ್ ವಿನಂತಿಸುವ ಮೊದಲು ಕ್ಲೈಂಟ್ ಅನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| ನಿರಾಕರಿಸಲಾದ ರಿಫ್ರೆಶ್ ಟೋಕನ್, ಅದೇ ಸ್ಕೋಪ್‌ಗಳೊಂದಿಗೆ ಮರುಅಧಿಕಾರಕ್ಕೆ ಕೊಂಡೊಯ್ಯುತ್ತದೆ | `handles a declined refresh token by re-authorizing with the same scopes` |
| ಯಾವುದೇ `offline_access` AS ಅದನ್ನು ಪಟ್ಟಿ ಮಾಡದಿದ್ದಾಗಿನ ವಿನಂತಿ | `doesn't ask for offline_access when the AS doesn't list it` |
| ರಿಫ್ರೆಶ್ ಎಂದಿಗೂ ಸ್ಕೋಪ್‌ಗಳನ್ನು ಸೇರಿಸುವುದಿಲ್ಲ | `never lets a refresh add scopes` |
| SEP-2351 ಕ್ರಮದಲ್ಲಿನ ಪಾತ್ ಹೊಂದಿರುವ ಮೆಟಾಡೇಟಾ URLಗಳು | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| ಕ್ರೆಡೆನ್ಶಿಯಲ್‌ಗಳನ್ನು ಇಶ್ಯೂಯರ್ ಆಧರಿಸಿ ಕೀ ಮಾಡಲಾಗುತ್ತದೆ | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE ಜೊತೆಗೆ ಬಳಕೆದಾರರ ಪರವಾಗಿ ನಿಯೋಜನೆ, `resource`ಮತ್ತು ಹಂತ-ಹೆಚ್ಚಳ | `user delegation steps up to notes:write and acts for Alice` |

ನೀವು `iss` ಹೋಲಿಕೆಯನ್ನು `checkAuthorizationResponse` ನಿಂದ
`src/client.ts`ತೆಗೆದುಹಾಕಿದರೆ, ಎರಡು RFC 9207 ಪರೀಕ್ಷೆಗಳು ವಿಫಲವಾಗುತ್ತವೆ.

## ಈ ಪೋರ್ಟ್‌ನಲ್ಲಿ ಪುನರಾವರ್ತಿಸದಿರುವ ವಿಷಯಗಳು

Python ಲ್ಯಾಬ್‌ನಲ್ಲಿ ಇವುಗಳೂ ಇವೆ; ಆದರೆ ಈ ಪೋರ್ಟ್‌ನಲ್ಲಿ ಇಲ್ಲ:

- ಫಿಕ್ಚರ್‌ಗಳ ವಿರುದ್ಧ MCP Python SDK ದೃಢೀಕರಣ ಪೂರೈಕೆದಾರರು
- ಸರ್ವರ್ ಸ್ಥಳಾಂತರಗೊಂಡ ನಂತರದ CIMD ಮತ್ತು DCR ನೋಂದಣಿ, ಹಾಗೂ DCR `application_type`
- ID-JAG ಕ್ಲೇಮ್ ಉಲ್ಲಂಘನೆಗಳು ಮತ್ತು IdP ಗುಂಪು ನೀತಿಯ ಕೋಷ್ಟಕಗಳು
- ಹೊಂದಿಕೆಯಾಗದ `Mcp-Method` ಅಥವಾ `Mcp-Name` ಹೆಡರ್‌ಗಳನ್ನು ಕಳುಹಿಸುವ ಪರೀಕ್ಷೆ. ಆ
  ಸಂಪನ್ಮೂಲ ಸರ್ವರ್ ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ, ಆದರೆ ಈ ಪೋರ್ಟ್‌ನ ಯಾವುದೇ ಪರೀಕ್ಷೆಯು ಹೊಂದಿಕೆಯಾಗದ ಮೌಲ್ಯವನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ.
- ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಮತ್ತು README ಹೊಂದಾಣಿಕೆ ಪರಿಶೀಲನೆಗಳು

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
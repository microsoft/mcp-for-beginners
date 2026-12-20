# MCP ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು

ಈ ಪಾಠವು [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**ಮಟ್ಟ:** ಮುಂದುವರಿದ ಉಲ್ಲೇಖ. **ಅಂದಾಜು ಸಮಯ:** ಸಿದ್ಧತೆಯನ್ನು ಹೊರತುಪಡಿಸಿ 40 ನಿಮಿಷಗಳು.

**ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು:** ಮೊದಲು [ಭದ್ರತಾ ಪಾಠ](./README.md) ಮತ್ತು
[ಭದ್ರತೆಯ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳ ಉಲ್ಲೇಖ](./mcp-security-best-practices.md) ಪೂರ್ಣಗೊಳಿಸಿ.
ಟೋಕನ್‌ನ **ಆಡಿಯನ್ಸ್** ಅದು ಉದ್ದೇಶಿತ ಸೇವೆಯನ್ನು ಗುರುತಿಸುತ್ತದೆ; **ಸ್ಕೋಪ್** ಅನುಮತಿಸಲಾದ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ಹೆಸರಿಸುತ್ತದೆ. ಕೆಳಗಿನ
ಮುಂದುವರಿದ ಪದಗಳು [ಕೆಳಗೆ ಬಳಸಲಾದ OAuth ಮತ್ತು ವಿನಂತಿ-ಮಾದರಿಯ ಪದಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತವೆ. YAML ಬ್ಲಾಕ್‌ಗಳು](./README.md#terms-for-the-advanced-references)
ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಸಂರಚನೆಗಳಲ್ಲ, ಉದಾಹರಣಾರ್ಥ ನೀತಿಗಳು.
ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

## ಈ ಉಲ್ಲೇಖವನ್ನು ಓದಿದ ನಂತರ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

ವಿನಂತಿಸಲಾದ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ದೃಢೀಕರಣ, ಸ್ಥಿತಿ ಮತ್ತು ವಿಷಯ ನಿರ್ವಹಣಾ ನಿಯಂತ್ರಣಗಳಿಗೆ ಹೊಂದಿಸಿ.

- ನಿಯಂತ್ರಣವು ಏನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಇನ್ನೂ ಯಾವುದು ಸ್ವತಂತ್ರ ಪರಿಶೀಲನೆಗೆ ಒಳಪಡಬೇಕು ಎಂಬುದನ್ನು ಗುರುತಿಸಿ.
- ನಿಯಂತ್ರಣಗಳನ್ನು ಬಳಸಿ

## ಮೊದಲ ಪರಿಶೀಲನೆಗಾಗಿ, ವಿಭಾಗಗಳು 1–4 ಓದಿ: ವಿನಂತಿ ದೃಢೀಕರಣ, ಟೋಕನ್‌ಗಳು, ಸ್ಥಿತಿ,

ಮತ್ತು ವಿಶ್ವಾಸಾರ್ಹವಲ್ಲದ ವಿಷಯ. ನೈಜ ಕಾರ್ಯಾಚರಣೆಯೊಂದನ್ನು ಆಯ್ದು ಕರೆ ಮಾಡುವವರು,
ಸಂಪನ್ಮೂಲ, ಅಗತ್ಯವಿರುವ ಅನುಮತಿ ಮತ್ತು ಪರಿಶೀಲನೆ ವಿಫಲವಾದಾಗ ಏನಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ದಾಖಲಿಸಿ.
ವಿಭಾಗಗಳು 5–9 ಹೆಚ್ಚು ಸಂಕೀರ್ಣ ವ್ಯವಸ್ಥೆಗಳಿಗಾಗಿ ಹೆಚ್ಚುವರಿ ಪ್ರಾಕ್ಸಿ, ಪ್ರತ್ಯೇಕೀಕರಣ, ಪೂರೈಕೆ ಸರಣಿ ಮತ್ತು ಕಾರ್ಯಾಚರಣಾ
ನಿಯಂತ್ರಣಗಳನ್ನು ಒಳಗೊಂಡಿವೆ.
ಪರಿಶೀಲನೆ

**ಕರೆ ಮಾಡುವವರ ಬಳಿ ಮಾನ್ಯ ಟೋಕನ್ ಮತ್ತು ಇನ್ನೊಬ್ಬ ಬಳಕೆದಾರರಿಗೆ ಸೇರಿದ ಹ್ಯಾಂಡಲ್ ಇದೆ.:** ಸರ್ವರ್ ಆ ಬಳಕೆದಾರರ ಡೇಟಾವನ್ನು ಹಿಂತಿರುಗಿಸಬಹುದೇ? ಇಲ್ಲ. ದೃಢೀಕೃತ
ಕರೆ ಮಾಡುವವರಿಗೆ ಆ ಹ್ಯಾಂಡಲ್ ಬಳಸಲು ಅನುಮತಿ ಇದೆಯೇ ಎಂದು ಅದು ಪರಿಶೀಲಿಸಬೇಕು; ಊಹಿಸಲಾಗದ ಹ್ಯಾಂಡಲ್ ಹೊಂದಿರುವುದೇ
ಮಾಲೀಕತ್ವದ ಪುರಾವೆಯಲ್ಲ. ಉದಾಹರಣಾರ್ಥ YAML ಅನ್ನು ಉತ್ಪಾದನಾ ಸಂರಚನೆಗೆ ನಕಲಿಸಬೇಡಿ.
ಪ್ರಸ್ತುತ ಮಾನದಂಡ

> **ಈ ದಸ್ತಾವೇಜು:** ಮತ್ತು ಅಧಿಕೃತ
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ಅನ್ನು ಪ್ರತಿಬಿಂಬಿಸುತ್ತದೆ; ಜೊತೆಗೆ
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

ಇವುಗಳನ್ನೂ ಬಳಸಿ: [ಪ್ರಸ್ತುತ ದೃಢೀಕರಣದ ಅವಶ್ಯಕತೆಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ಮತ್ತು ಈ ಮಾಡ್ಯೂಲ್‌ನ [ವಿನಂತಿ-ಮಾದರಿ ಮತ್ತು OAuth ಪರಿಶೀಲನಾಪಟ್ಟಿ](./README.md#secure-the-current-request-model)
ಈ ನಿಯಂತ್ರಣಗಳ ಜೊತೆಗೆ. ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ [ದೃಢೀಕರಣದ ಮಾದರಿ](./samples/cimd-dcr-auth/README.md)
ಆಧುನಿಕ HTTP ಸರ್ವಿಂಗ್‌ನೊಂದಿಗೆ SDK 2.4.0 ಬಳಸುತ್ತದೆ.

## ವಿನಂತಿಯ ಗಡಿಗಳು

ಪ್ರತಿ POST ಅನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ದೃಢೀಕರಿಸಿ. ಕಾಯ್ದಿರಿಸಿದ ಪ್ರತಿ-ವಿನಂತಿಯ `_meta`
ಕ್ಷೇತ್ರಗಳು ಮತ್ತು ಹೊಂದಾಣಿಕೆಯಾಗುವ `MCP-Protocol-Version`, `Mcp-Method`ಅಗತ್ಯವಿರುವವುಗಳನ್ನೂ
`Mcp-Name` ಹೆಡರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಮಾನ್ಯಗೊಳಿಸಿ `Host` ಮತ್ತು ಇದ್ದರೆ `Origin`ಪ್ರಾಕ್ಸಿಯ ಹಿಂದೆಯೂ; ಫಾರ್ವರ್ಡ್ ಮಾಡಲಾದ ಹೆಡರ್‌ಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ವಿಶ್ವಾಸಾರ್ಹವೆಂದು ಗುರುತಿಸಿದ ಪ್ರಾಕ್ಸಿಯಿಂದ ಮಾತ್ರ ನಂಬಿ.
MCPಯಲ್ಲಿ ಆರಂಭಿಕ ಹ್ಯಾಂಡ್‌ಶೇಕ್, ಸೆಷನ್ ID, GET ಈವೆಂಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಥವಾ
ಸೆಷನ್‌ನಾದ್ಯಂತ ಅನ್ವಯವಾಗುವ ಅನುಮತಿ ಮಂಜೂರಾತಿ ಇರುವುದಿಲ್ಲ
ಸಾಮರ್ಥ್ಯಗಳಿಗಾಗಿ ಇದನ್ನು ಬಳಸಿ `2026-07-28`.

ಕರೆ ಮಾಡುವವರನ್ನು ಅವಲಂಬಿಸಿದ ಕ್ಯಾಶ್ ಮಾಡಿದ ಫಲಿತಾಂಶಗಳನ್ನು `server/discover` ಖಾಸಗಿಯಾಗಿಡಿ
ಇದು ಹೊಸತನದ ಸೂಚನೆ ಮಾತ್ರ, ಅನುಮತಿಯನ್ನು (`cacheScope: "private"`); `ttlMs` ಮೀರಿಸುವುದಕ್ಕೆ ಅಲ್ಲ. ಫಲಿತಾಂಶಗಳು
ಬಳಸುತ್ತವೆ; MRTR ಮರುಪ್ರಯತ್ನಗಳು `resultType`ಮತ್ತು ಅಪಾರದರ್ಶಕ
`inputResponses` ಮೌಲ್ಯಗಳನ್ನು ಹೊತ್ತುಕೊಂಡಿರುತ್ತವೆ; ಮೂಲ ಕರೆಯಂತೆಯೇ ಅವುಗಳಿಗೂ `requestState` ಅದೇ ದೃಢೀಕರಣ
ಪರಿಶೀಲನೆಗಳು ಬೇಕಾಗುತ್ತವೆ. ಸೂಕ್ಷ್ಮ ಸ್ಥಿತಿಯನ್ನು ತಿರುಚುವಿಕೆ,
ಬಳಕೆದಾರರ ನಡುವಿನ ಮರುಬಳಕೆ, ಅವಧಿ ಮುಗಿಯುವಿಕೆ ಮತ್ತು ಮರುಪ್ಲೇ ದಾಳಿಗಳಿಂದ ರಕ್ಷಿಸಿ.

ಮಾದರಿ ಸಂದರ್ಭ ಪ್ರೋಟೋಕಾಲ್ (MCP) ಸಾಂಪ್ರದಾಯಿಕ ಸಾಫ್ಟ್‌ವೇರ್ ಭದ್ರತೆ ಮತ್ತು AI-ನಿರ್ದಿಷ್ಟ ಬೆದರಿಕೆಗಳೆರಡನ್ನೂ ಎದುರಿಸುವ ವರ್ಧಿತ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳೊಂದಿಗೆ ಗಮನಾರ್ಹವಾಗಿ ಪ್ರಬುದ್ಧವಾಗಿದೆ. OWASP MCP Top 10 ಚೌಕಟ್ಟಿಗೆ ಹೊಂದುವಂತೆ ಸುರಕ್ಷಿತ MCP ಅನುಷ್ಠಾನಗಳಿಗಾಗಿ ಈ ದಸ್ತಾವೇಜು ಸಮಗ್ರ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

## 🏔️ ಪ್ರಾಯೋಗಿಕ ಭದ್ರತಾ ತರಬೇತಿ

ಪ್ರಾಯೋಗಿಕ, ಕೈಯಾರೆ ಮಾಡುವ ಭದ್ರತಾ ಅನುಷ್ಠಾನದ ಅನುಭವಕ್ಕಾಗಿ, ನಾವು ಇದನ್ನು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ: **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** — “ದುರ್ಬಲ → ದುರುಪಯೋಗ → ಸರಿಪಡಿಸುವಿಕೆ → ಮೌಲ್ಯೀಕರಣ” ವಿಧಾನವನ್ನು ಬಳಸಿಕೊಂಡು Azureನಲ್ಲಿ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಸುರಕ್ಷಿತಗೊಳಿಸುವ ಸಮಗ್ರ ಮಾರ್ಗದರ್ಶಿತ ಅಭಿಯಾನ.

ಈ ದಸ್ತಾವೇಜಿನಲ್ಲಿನ ಎಲ್ಲಾ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು ಇವುಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ: **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, ಇದು OWASP MCP Top 10 ಅಪಾಯಗಳಿಗಾಗಿ ಉಲ್ಲೇಖ ವಾಸ್ತುಶಿಲ್ಪಗಳು ಮತ್ತು Azure-ನಿರ್ದಿಷ್ಟ ಅನುಷ್ಠಾನ ಮಾರ್ಗದರ್ಶನವನ್ನು ಒದಗಿಸುತ್ತದೆ.

## **ಕಡ್ಡಾಯ ಭದ್ರತಾ ಅವಶ್ಯಕತೆಗಳು**

### **MCP Specificationನ ನಿರ್ಣಾಯಕ ನಿಷೇಧಗಳು:**

> **ನಿಷಿದ್ಧ**: MCP ಸರ್ವರ್‌ಗಳು **ಮಾಡಬಾರದು** MCP ಸರ್ವರ್‌ಗಾಗಿ ಸ್ಪಷ್ಟವಾಗಿ ನೀಡದ ಯಾವುದೇ ಟೋಕನ್‌ಗಳನ್ನು ಸ್ವೀಕರಿಸುವುದು
>
> **ನಿಷೇಧಿತ**: MCP ಸರ್ವರ್‌ಗಳು **ಮಾಡಬಾರದು** ಸ್ಥಿತಿ ಹ್ಯಾಂಡಲ್ ಹೊಂದಿರುವುದನ್ನೇ ದೃಢೀಕರಣವೆಂದು ಪರಿಗಣಿಸುವುದು
>
> **ಅಗತ್ಯ**: ದೃಢೀಕರಣವನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವ MCP ಸರ್ವರ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಒಳಬರುವ ಎಲ್ಲಾ ವಿನಂತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಬೇಕು
>
> **ಕಡ್ಡಾಯ**: ಸ್ಥಿರ ಮೂರನೇ-ಪಕ್ಷದ ಕ್ಲೈಂಟ್ ID ಬಳಸುವ MCP ಪ್ರಾಕ್ಸಿ ಸರ್ವರ್‌ಗಳು
> **ಕಡ್ಡಾಯವಾಗಿ** ದೃಢೀಕರಣವನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ಪ್ರತಿಯೊಂದು MCP ಕ್ಲೈಂಟ್‌ನಿಂದ ಒಪ್ಪಿಗೆ ಪಡೆಯಬೇಕು

---

## 1. **ದೃಢೀಕರಣ ಮತ್ತು ಅಧಿಕಾರೀಕರಣ ನಿಯಂತ್ರಣಗಳು**

### **ಬಾಹ್ಯ ಗುರುತು ಪೂರೈಕೆದಾರರ ಏಕೀಕರಣ**

**MCP Specification `2026-07-28`** MCP ಸರ್ವರ್‌ಗಳಿಗೆ ನಿಯೋಜಿಸಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ
ಬಾಹ್ಯ ಗುರುತು ಪೂರೈಕೆದಾರರಿಗೆ ದೃಢೀಕರಣವನ್ನು. HTTP
ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳಿಗೆ ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ ಅಧಿಕಾರೀಕರಣವನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಲಾಗುತ್ತದೆ; ಸ್ಥಳೀಯ stdio ಸರ್ವರ್‌ಗಳು ರುಜುವಾತುಗಳನ್ನು
ತಮ್ಮ ಪರಿಸರದಿಂದ ಪಡೆಯುತ್ತವೆ.

**ಪರಿಹರಿಸಲಾದ OWASP MCP ಅಪಾಯ**: [MCP07 - ಅಪರ್ಯಾಪ್ತ ದೃಢೀಕರಣ ಮತ್ತು ಅಧಿಕಾರೀಕರಣ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**ಭದ್ರತಾ ಪ್ರಯೋಜನಗಳು:**
1. **ಕಸ್ಟಮ್ ದೃಢೀಕರಣದ ಅಪಾಯಗಳನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ**: ಗುರುತು ಪೂರೈಕೆದಾರವನ್ನು ನೀವೇ ಅನುಷ್ಠಾನಗೊಳಿಸುವುದನ್ನು ತಪ್ಪಿಸುತ್ತದೆ; ಆದರೂ ನಿಮ್ಮ ಸರ್ವರ್ ಟೋಕನ್‌ಗಳನ್ನು ಮಾನ್ಯಗೊಳಿಸಿ ಅನುಮತಿಗಳನ್ನು ಜಾರಿಗೊಳಿಸಬೇಕು
2. **ಎಂಟರ್‌ಪ್ರೈಸ್-ಮಟ್ಟದ ಭದ್ರತೆ**: ಸುಧಾರಿತ ಭದ್ರತಾ ವೈಶಿಷ್ಟ್ಯಗಳಿರುವ Microsoft Entra IDಯಂತಹ ಸ್ಥಾಪಿತ ಗುರುತು ಪೂರೈಕೆದಾರರನ್ನು ಬಳಸುತ್ತದೆ
3. **ಕೇಂದ್ರೀಕೃತ ಗುರುತು ನಿರ್ವಹಣೆ**: ಬಳಕೆದಾರರ ಜೀವನಚಕ್ರ ನಿರ್ವಹಣೆ, ಪ್ರವೇಶ ನಿಯಂತ್ರಣ ಮತ್ತು ಅನುಸರಣೆ ಪರಿಶೋಧನೆಯನ್ನು ಸರಳಗೊಳಿಸುತ್ತದೆ
4. **ಬಹು-ಅಂಶ ದೃಢೀಕರಣ**: ಎಂಟರ್‌ಪ್ರೈಸ್ ಗುರುತು ಪೂರೈಕೆದಾರರಿಂದ MFA ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪಡೆಯುತ್ತದೆ
5. **ಷರತ್ತುಬದ್ಧ ಪ್ರವೇಶ ನೀತಿಗಳು**: ಅಪಾಯ-ಆಧಾರಿತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣಗಳು ಮತ್ತು ಹೊಂದಾಣಿಕೆಯ ದೃಢೀಕರಣದ ಪ್ರಯೋಜನ ಪಡೆಯುತ್ತದೆ

**ಅನುಷ್ಠಾನದ ಅವಶ್ಯಕತೆಗಳು:**
- **ಕ್ಲೈಂಟ್ ನೋಂದಣಿ**: Client ID Metadata Documents ಅಥವಾ
  ಮುಂಗಡ ನೋಂದಣಿಗೆ ಆದ್ಯತೆ ನೀಡಿ; ಹಿಂದುಳಿದ ಹೊಂದಾಣಿಕೆಗಾಗಿ ಮಾತ್ರ ಹಳೆಯ Dynamic Client Registration ಬಳಸಿ
  ಟೋಕನ್ ಆಡಿಯನ್ಸ್ ಮೌಲ್ಯೀಕರಣ
- **ಎಲ್ಲಾ ಟೋಕನ್‌ಗಳನ್ನು MCP ಸರ್ವರ್‌ಗಾಗಿ ಸ್ಪಷ್ಟವಾಗಿ ನೀಡಲಾಗಿದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ**: ಇಶ್ಯೂಯರ್ ಪರಿಶೀಲನೆ
- **ಟೋಕನ್ ಇಶ್ಯೂಯರ್ ನಿರೀಕ್ಷಿತ ಗುರುತು ಪೂರೈಕೆದಾರಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆಯೇ ಎಂದು ಮಾನ್ಯಗೊಳಿಸಿ**: ಸಹಿ ಪರಿಶೀಲನೆ
- **ಟೋಕನ್ ಸಮಗ್ರತೆಯ ಕ್ರಿಪ್ಟೋಗ್ರಾಫಿಕ್ ಮೌಲ್ಯೀಕರಣ**: ಅವಧಿ ಮುಗಿಯುವಿಕೆಯನ್ನು ಜಾರಿಗೊಳಿಸುವುದು
- **ಟೋಕನ್ ಜೀವಿತಾವಧಿ ಮಿತಿಗಳನ್ನು ಕಟ್ಟುನಿಟ್ಟಾಗಿ ಜಾರಿಗೊಳಿಸುವುದು**: ಸ್ಕೋಪ್ ಮೌಲ್ಯೀಕರಣ
- **ಟೋಕನ್‌ಗಳಲ್ಲಿ ವಿನಂತಿಸಿದ ಕಾರ್ಯಾಚರಣೆಗಳಿಗೆ ಸೂಕ್ತ ಅನುಮತಿಗಳಿವೆ ಎಂದು ಖಚಿತಪಡಿಸಿ**: ಡಿಸ್ಕವರಿ
- **RFC 9728 Protected Resource Metadata ಪ್ರಕಟಿಸಿ ಮತ್ತು ಅದರ**: URL ಅನ್ನು ಜಾಹೀರಾತು ಮಾಡಿ; ಅಧಿಕಾರೀಕರಣ ಸರ್ವರ್ ಮೆಟಾಡೇಟಾವನ್ನು
  ಸಂಪನ್ಮೂಲದಿಂದ ಕಂಡುಹಿಡಿಯಿರಿ, ಪರಿಶೀಲಿಸದ ಟೋಕನ್‌ನಿಂದಲ್ಲ `WWW-Authenticate`ಅಧಿಕಾರೀಕರಣ ಕೋಡ್ ಫ್ಲೋ
  PKCE ಕಡ್ಡಾಯಗೊಳಿಸಿ
- **S256**: ನಿಖರ ರೀಡೈರೆಕ್ಟ್ URIಗಳು, ಮತ್ತು **RFC 8707**, ಅನ್ನು ಅಧಿಕಾರೀಕರಣ ಮತ್ತು ಟೋಕನ್ ವಿನಂತಿಗಳೆರಡರಲ್ಲೂ ಬಳಸಿ
  ಪ್ರತಿಕ್ರಿಯೆ ಇಶ್ಯೂಯರ್ `resource` RFC 9207 ಇದ್ದರೆ ಅದನ್ನು
- **ಇಶ್ಯೂಯರ್‌ಗೆ ನಿಖರವಾಗಿ ಹೋಲಿಸಿ**: ರೀಡೈರೆಕ್ಟ್ ಮಾಡುವ ಮೊದಲು ದಾಖಲಿಸಿದ ಇಶ್ಯೂಯರ್‌ಗೆ; ಜಾಹೀರಾತು ಮಾಡದಿದ್ದರೂ ಹೋಲಿಸಿ; ಬೆಂಬಲವಿದೆ ಎಂದು ಸರ್ವರ್ ಜಾಹೀರಾತು ಮಾಡಿದಾಗ, ಕೋಡ್ ವಿನಿಮಯಿಸುವ ಮೊದಲು ಅದು ಇಲ್ಲದಿದ್ದರೆ ತಿರಸ್ಕರಿಸಿ `iss` ರುಜುವಾತುಗಳ ಬಂಧನ
  ನೋಂದಣಿಗಳು ಮತ್ತು ಟೋಕನ್‌ಗಳನ್ನು ಇಶ್ಯೂಯರ್ ಆಧಾರದಲ್ಲಿ ಸಂಗ್ರಹಿಸಿ;
  ಅಧಿಕಾರೀಕರಣ ಸರ್ವರ್ ಬದಲಾದಾಗ ಹೊಸ ನೋಂದಣಿ ಪಡೆಯಿರಿ
- **ಮೆಟಾಡೇಟಾ ಪಡೆಯುವಿಕೆಗಳು**: CIMD ಮತ್ತು OAuth ಹೊರಹೋಗುವ ಸಂಪರ್ಕಗಳ ಅನುಮತಿಪಟ್ಟಿಗಳನ್ನು ಜಾರಿಗೊಳಿಸಿ; ಪರಿಹರಿಸಲಾದ ವಿಳಾಸಗಳ
  ಮೌಲ್ಯೀಕರಣ, ರೀಡೈರೆಕ್ಟ್‌ಗಳ ಮರುಮೌಲ್ಯೀಕರಣ ಮತ್ತು ಗಾತ್ರ/
- **SSRF ತಡೆಯಲು ಸಮಯ ಮಿತಿಗಳನ್ನು ಅನ್ವಯಿಸಿ**: ಅಧಿಕಾರೀಕರಣ ತರ್ಕದ ಭದ್ರತೆ/ನಿರ್ಣಾಯಕ ನಿಯಂತ್ರಣಗಳು
  ಸಮಗ್ರ ಅಧಿಕಾರೀಕರಣ ಪರಿಶೋಧನೆಗಳು/ಎಲ್ಲಾ ಅಧಿಕಾರೀಕರಣ ನಿರ್ಧಾರ ಬಿಂದುಗಳ ನಿಯಮಿತ ಭದ್ರತಾ ಪರಿಶೀಲನೆಗಳು

### **ಸುರಕ್ಷಿತ-ವಿಫಲ ಪೂರ್ವನಿಯೋಜಿತಗಳು**

**ಅಧಿಕಾರೀಕರಣ ತರ್ಕವು ನಿರ್ಣಾಯಕ ನಿರ್ಧಾರಕ್ಕೆ ಬರಲಾಗದಾಗ ಪ್ರವೇಶ ನಿರಾಕರಿಸಿ:**
- **ಅನುಮತಿ ಗಡಿಗಳು**: ವಿಭಿನ್ನ ಸವಲತ್ತು ಮಟ್ಟಗಳು ಮತ್ತು ಸಂಪನ್ಮೂಲ ಪ್ರವೇಶದ ನಡುವಿನ ಸ್ಪಷ್ಟ ಪ್ರತ್ಯೇಕತೆ
- **ಪರಿಶೋಧನಾ ಲಾಗಿಂಗ್**: ಭದ್ರತಾ ಮೇಲ್ವಿಚಾರಣೆಗಾಗಿ ಎಲ್ಲಾ ಅಧಿಕಾರೀಕರಣ ನಿರ್ಧಾರಗಳ ಸಂಪೂರ್ಣ ಲಾಗಿಂಗ್
- **ನಿಯಮಿತ ಪ್ರವೇಶ ಪರಿಶೀಲನೆಗಳು**: ಬಳಕೆದಾರರ ಅನುಮತಿಗಳು ಮತ್ತು ಸವಲತ್ತು ಹಂಚಿಕೆಗಳ ಆವರ್ತಕ ಮೌಲ್ಯೀಕರಣ
- **ಟೋಕನ್ ಭದ್ರತೆ ಮತ್ತು ಪಾಸ್‌ಥ್ರೂ-ವಿರೋಧಿ ನಿಯಂತ್ರಣಗಳು**: ಪರಿಹರಿಸಲಾದ OWASP MCP ಅಪಾಯ
- **MCP01 - ಟೋಕನ್ ದುರುಪಯೋಗ ಮತ್ತು ರಹಸ್ಯ ಬಹಿರಂಗಪಡಿಸುವಿಕೆ**: ಟೋಕನ್ ಪಾಸ್‌ಥ್ರೂ ತಡೆಗಟ್ಟುವಿಕೆ

## 2. **MCP Authorization Specificationನಲ್ಲಿ ಟೋಕನ್ ಪಾಸ್‌ಥ್ರೂ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ನಿಷೇಧಿಸಲಾಗಿದೆ**

**ನಿರ್ಣಾಯಕ ಭದ್ರತಾ ಅಪಾಯಗಳ ಕಾರಣದಿಂದ:**: [ಪರಿಹರಿಸಲಾದ ಭದ್ರತಾ ಅಪಾಯಗಳು](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **ನಿಯಂತ್ರಣಗಳನ್ನು ತಪ್ಪಿಸುವುದು**

**ದರ ಮಿತಿ, ವಿನಂತಿ ಮೌಲ್ಯೀಕರಣ ಮತ್ತು ಟ್ರಾಫಿಕ್ ಮೇಲ್ವಿಚಾರಣೆಯಂತಹ ಅಗತ್ಯ ನಿಯಂತ್ರಣಗಳನ್ನು ಬೈಪಾಸ್ ಮಾಡುತ್ತದೆ** ಹೊಣೆಗಾರಿಕೆಯ ಅಪಾಯ

**ಯಾವ ಕ್ಲೈಂಟ್ ಮತ್ತು ಮಧ್ಯವರ್ತಿ ಕ್ರಮ ಕೈಗೊಂಡರು ಎಂಬುದನ್ನು ಮರೆಮಾಡಬಹುದು; ಇದರಿಂದ ಪರಿಶೋಧನೆ ಮತ್ತು ಘಟನೆಯ ತನಿಖೆ ಕಷ್ಟವಾಗುತ್ತದೆ:**
- **ಪ್ರಾಕ್ಸಿ ಆಧಾರಿತ ದತ್ತಾಂಶ ಕಳವು**: ಅನಧಿಕೃತ ಡೇಟಾ ಪ್ರವೇಶಕ್ಕಾಗಿ ಸರ್ವರ್‌ಗಳನ್ನು ಪ್ರಾಕ್ಸಿಗಳಾಗಿ ಬಳಸಲು ದುರುದ್ದೇಶಿತ ವ್ಯಕ್ತಿಗಳಿಗೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ
- **ವಿಶ್ವಾಸ ಗಡಿ ಉಲ್ಲಂಘನೆಗಳು**: ಟೋಕನ್‌ಗಳ ಮೂಲದ ಕುರಿತ ಡೌನ್‌ಸ್ಟ್ರೀಮ್ ಸೇವೆಗಳ ವಿಶ್ವಾಸದ ಊಹೆಗಳನ್ನು ಮುರಿಯುತ್ತದೆ
- **ಪಾರ್ಶ್ವ ಚಲನೆ**: ಬಹು ಸೇವೆಗಳಲ್ಲಿನ ಕಳವುಗೊಳಗಾದ ಟೋಕನ್‌ಗಳು ದಾಳಿಯನ್ನು ಮತ್ತಷ್ಟು ವಿಸ್ತರಿಸಲು ನೆರವಾಗುತ್ತವೆ
- **ಅನುಷ್ಠಾನ ನಿಯಂತ್ರಣಗಳು**: ಸುರಕ್ಷಿತ ಟೋಕನ್ ನಿರ್ವಹಣೆಯ ಮಾದರಿಗಳು
- **ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು**: ಅಲ್ಪಾವಧಿಯ ಟೋಕನ್‌ಗಳು

**ಟೋಕನ್‌ಗಳನ್ನು ಆಗಾಗ್ಗೆ ತಿರುಗಿಸುವ ಮೂಲಕ ಬಹಿರಂಗಗೊಳ್ಳುವ ಅವಧಿಯನ್ನು ಕಡಿಮೆ ಮಾಡಿ:**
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

### **ಅಗತ್ಯವಿದ್ದಾಗಲೇ ನೀಡುವುದು**

**ನಿರ್ದಿಷ್ಟ ಕಾರ್ಯಾಚರಣೆಗಳಿಗೆ ಅಗತ್ಯವಿರುವಾಗ ಮಾತ್ರ ಟೋಕನ್‌ಗಳನ್ನು ನೀಡಿ:**
- **ಸುರಕ್ಷಿತ ಸಂಗ್ರಹಣೆ**: ಹಾರ್ಡ್‌ವೇರ್ ಭದ್ರತಾ ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಬಳಸಿ
- **HSMs**: ಅಥವಾ ಸುರಕ್ಷಿತ ಕೀ ವಾಲ್ಟ್‌ಗಳನ್ನು
- **ಟೋಕನ್ ಬಂಧನ**: ಉದ್ದೇಶಿತ MCP (ಸಂಪನ್ಮೂಲ, ಕ್ಲೈಂಟ್ ಮತ್ತು ಕಾರ್ಯಾಚರಣೆಗಾಗಿ ಟೋಕನ್ ಆಡಿಯನ್ಸ್ ಹಾಗೂ ಇಶ್ಯೂಯರ್ ಅನ್ನು ಮಾನ್ಯಗೊಳಿಸಿ) ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ಎಚ್ಚರಿಕೆ
- **ಟೋಕನ್ ದುರುಪಯೋಗ ಅಥವಾ ಅನಧಿಕೃತ ಪ್ರವೇಶದ ಮಾದರಿಗಳನ್ನು ನೈಜ ಸಮಯದಲ್ಲಿ ಪತ್ತೆಹಚ್ಚಿ**: ಅಪ್ಲಿಕೇಶನ್ ಸ್ಥಿತಿ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು
  ಸ್ಥಿತಿ ಹ್ಯಾಂಡಲ್ ಕಬಳಿಕೆ ತಡೆಗಟ್ಟುವಿಕೆ
- **ಪರಿಹರಿಸಲಾದ ದಾಳಿ ಮಾರ್ಗಗಳು**: ಹ್ಯಾಂಡಲ್ ಊಹಿಸುವುದು

## 3. **ಊಹಿಸಬಹುದಾದ ಗುರುತಿಸುವಿಕೆಗಳು ಇನ್ನೊಬ್ಬ ಕರೆ ಮಾಡುವವರ ಸ್ಥಿತಿಯನ್ನು ಬಹಿರಂಗಪಡಿಸುತ್ತವೆ**

### **ಬಳಕೆದಾರರ ನಡುವಿನ ಮರುಬಳಕೆ**

**ಕದ್ದ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಬೇರೆ ಗುರುತಿನೊಂದಿಗೆ ಬಳಸಲಾಗುತ್ತದೆ:**
- **ಪರೋಕ್ಷ ಅಧಿಕಾರೀಕರಣ**: ಹ್ಯಾಂಡಲ್ ಹೊಂದಿರುವುದನ್ನು ತಪ್ಪಾಗಿ
- **ಪ್ರವೇಶದ ಪುರಾವೆಯೆಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ**: ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಭದ್ರತೆ
- **HTTPS ಜಾರಿಗೊಳಿಸುವಿಕೆ**: ದೂರಸ್ಥ HTTP ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳಿಗೆ HTTPS ಕಡ್ಡಾಯಗೊಳಿಸಿ
  ರುಜುವಾತು ನಿರ್ವಹಣೆ

**ಪ್ರತಿ HTTP ವಿನಂತಿಯಲ್ಲೂ ಅಧಿಕಾರೀಕರಣವನ್ನು ಕಳುಹಿಸಿ ಮಾನ್ಯಗೊಳಿಸಿ:**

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

**stdio ಪ್ರತ್ಯೇಕೀಕರಣ:**
- **ಪ್ರಕ್ರಿಯೆ ಪ್ರತ್ಯೇಕೀಕರಣ ಮತ್ತು**: ಪರಿಸರ ರುಜುವಾತು ನಿಯಂತ್ರಣಗಳ ಮೂಲಕ ಸ್ಥಳೀಯ stdio ಸರ್ವರ್‌ಗಳನ್ನು ರಕ್ಷಿಸಿ
- **ಸ್ಥಿತಿಯುಕ್ತ ಮತ್ತು ಸ್ಥಿತಿರಹಿತ ಪರಿಗಣನೆಗಳು**: MCP
- **ಪ್ರೋಟೋಕಾಲ್ ಪದರದಲ್ಲಿ ಸ್ಥಿತಿರಹಿತವಾಗಿದೆ. ಆದರೂ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು**: ಒಂದು ಟೂಲ್ ಕರೆಯಿಂದ ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್ ಹಿಂತಿರುಗಿಸಿ, ನಂತರದ ಕರೆಗಳಲ್ಲಿ
  ಅದನ್ನು ಸಾಮಾನ್ಯ ಆರ್ಗ್ಯುಮೆಂಟ್ ಆಗಿ ಸ್ವೀಕರಿಸುವ ಮೂಲಕ ಸ್ಥಿತಿಯನ್ನು ನಿರ್ವಹಿಸಬಹುದು.

### **ಸ್ಥಿತಿಯನ್ನು ಯಾವುದೇ ಒಂದು ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಸಂಪರ್ಕದಿಂದ ಸ್ವತಂತ್ರವಾಗಿ ಸಂಗ್ರಹಿಸಿ.**

ಸ್ಥಿತಿ ಹ್ಯಾಂಡಲ್‌ಗಳನ್ನು ಸರ್ವರ್ ಬದಿಯಲ್ಲಿ ದೃಢೀಕೃತ ಪ್ರಿನ್ಸಿಪಲ್‌ಗೆ ಬಂಧಿಸಿ. `2026-07-28` ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಹೆಸರಾಗಿ ಪರಿಗಣಿಸಿ, ಬೇರರ್ ರುಜುವಾತಾಗಿ ಅಲ್ಲ.
ಹಳೆಯ ಹ್ಯಾಂಡಲ್‌ಗಳ ಅವಧಿ ಮುಗಿಯುವಿಕೆ ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆಯ ನಡವಳಿಕೆಯನ್ನು ನಿರ್ಧರಿಸಿ.
AI-ನಿರ್ದಿಷ್ಟ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು

- ಪರಿಹರಿಸಲಾದ OWASP MCP ಅಪಾಯಗಳು
- MCP06 - ಉದ್ದೇಶ ಹರಿವಿನ ಉಪಟಳ
- MCP03 - ಟೂಲ್ ವಿಷಪ್ರಯೋಗ
- MCP05 - ಕಮಾಂಡ್ ಇಂಜೆಕ್ಷನ್ ಮತ್ತು ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ

## 4. **ಪ್ರಾಂಪ್ಟ್ ಇಂಜೆಕ್ಷನ್ ರಕ್ಷಣೆ**

**Microsoft Prompt Shields ಏಕೀಕರಣ**:
- [ಅನುಷ್ಠಾನ ನಿಯಂತ್ರಣಗಳು](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [ಇನ್‌ಪುಟ್ ಮೌಲ್ಯೀಕರಣ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿಗೆ ಸ್ಕೀಮಾಗಳು ಮತ್ತು ವ್ಯವಹಾರ ನಿರ್ಬಂಧಗಳನ್ನು ಜಾರಿಗೊಳಿಸಿ;](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **ಟೂಲ್ ಔಟ್‌ಪುಟ್, ಮರುಪಡೆಯಲಾದ ವಿಷಯ ಮತ್ತು ಮೆಟಾಡೇಟಾವನ್ನು ವಿಶ್ವಾಸಾರ್ಹವಲ್ಲದ ಡೇಟಾವೆಂದು ಪರಿಗಣಿಸಿ; ಅವುಗಳನ್ನು ಎಂದಿಗೂ**

**ಸೂಚನೆಗಳಾಗಿ ಅಥವಾ ಅಧಿಕಾರವಾಗಿ ಪರಿಗಣಿಸಬೇಡಿ:**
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

**ವಿಷಯ ಗಡಿಯ ವ್ಯಾಖ್ಯಾನ:**

- **ಸಿಸ್ಟಮ್ ಸೂಚನೆಗಳು ಮತ್ತು ಬಳಕೆದಾರರ ವಿಷಯದ ನಡುವಿನ ಸ್ಪಷ್ಟ ಪ್ರತ್ಯೇಕತೆ**: ಸೂಚನೆಗಳ ಕ್ರಮಾನುಗತ
  ವಿರೋಧಾಭಾಸದ ಸೂಚನೆಗಳಿಗೆ ಸರಿಯಾದ ಆದ್ಯತೆಯ ನಿಯಮಗಳು
  ಔಟ್‌ಪುಟ್ ಮೇಲ್ವಿಚಾರಣೆ
- **ಸಂಭಾವ್ಯ ಹಾನಿಕಾರಕ ಅಥವಾ ತಿರುಚಲಾದ ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಪತ್ತೆಹಚ್ಚುವುದು**: ಟೂಲ್ ವಿಷಪ್ರಯೋಗ ತಡೆಗಟ್ಟುವಿಕೆ
- **ಟೂಲ್ ಭದ್ರತಾ ಚೌಕಟ್ಟು**: ಡೈನಾಮಿಕ್ ಟೂಲ್ ನಿರ್ವಹಣೆ
- **ಅನುಮೋದನಾ ಕಾರ್ಯಪ್ರವಾಹಗಳು**: ಟೂಲ್ ಬದಲಾವಣೆಗಳಿಗೆ ಸ್ಪಷ್ಟ ಬಳಕೆದಾರರ ಒಪ್ಪಿಗೆ

### **ಹಿಂತಿರುಗಿಸುವ ಸಾಮರ್ಥ್ಯಗಳು**

**ಹಿಂದಿನ ಟೂಲ್ ಆವೃತ್ತಿಗಳಿಗೆ ಮರಳುವ ಸಾಮರ್ಥ್ಯ:**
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

**ಬದಲಾವಣೆಗಳ ಪರಿಶೋಧನೆ:**
- **ಟೂಲ್ ವ್ಯಾಖ್ಯಾನ ಬದಲಾವಣೆಗಳ ಸಂಪೂರ್ಣ ಇತಿಹಾಸ**: ಅಪಾಯ ಮೌಲ್ಯಮಾಪನ
- **ಟೂಲ್ ಭದ್ರತಾ ಸ್ಥಿತಿಯ ಸ್ವಯಂಚಾಲಿತ ಮೌಲ್ಯಮಾಪನ**: ಗೊಂದಲಕ್ಕೊಳಗಾದ ಡೆಪ್ಯೂಟಿ ದಾಳಿ ತಡೆಗಟ್ಟುವಿಕೆ
- **OAuth ಪ್ರಾಕ್ಸಿ ಭದ್ರತೆ**: ದಾಳಿ ತಡೆಗಟ್ಟುವ ನಿಯಂತ್ರಣಗಳು
- **ಅನುಷ್ಠಾನದ ಅವಶ್ಯಕತೆಗಳು**: ಕ್ಲೈಂಟ್ ನೋಂದಣಿ

## 5. **ಮುಂಗಡ ನೋಂದಣಿ ಅಥವಾ Client ID Metadata**

### **Documentsಗೆ ಆದ್ಯತೆ ನೀಡಿ; Dynamic Client Registration ಅನ್ನು ಹೊಂದಾಣಿಕೆಯ ಪರ್ಯಾಯವಾಗಿ ಪರಿಗಣಿಸಿ**

**ಬಳಕೆದಾರರ ಒಪ್ಪಿಗೆ ಪರಿಶೀಲನೆ:**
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

**ಸ್ಥಿರ ಮೂರನೇ-ಪಕ್ಷದ ಕ್ಲೈಂಟ್:**
- **ID ಬಳಸುವ MCP ಪ್ರಾಕ್ಸಿಗಳು ಅಧಿಕಾರೀಕರಣವನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ಪ್ರತಿ ಕ್ಲೈಂಟ್‌ನ ಒಪ್ಪಿಗೆ ಪಡೆಯಬೇಕು**: ರೀಡೈರೆಕ್ಟ್ URI ಮೌಲ್ಯೀಕರಣ
  ರೀಡೈರೆಕ್ಟ್ ಗಮ್ಯಸ್ಥಾನಗಳ ಕಟ್ಟುನಿಟ್ಟಾದ ಅನುಮತಿಪಟ್ಟಿ ಆಧಾರಿತ ಮೌಲ್ಯೀಕರಣ
- **ಅಧಿಕಾರೀಕರಣ ಕೋಡ್ ರಕ್ಷಣೆ**: ಒಮ್ಮೆ ಮಾತ್ರ ಬಳಕೆಯನ್ನು ಕಡ್ಡಾಯಗೊಳಿಸುವ ಅಲ್ಪಾವಧಿಯ ಕೋಡ್‌ಗಳು
  ಕ್ಲೈಂಟ್ ಗುರುತು ಪರಿಶೀಲನೆ
- **ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳು ಮತ್ತು ಮೆಟಾಡೇಟಾದ ದೃಢವಾದ ಮೌಲ್ಯೀಕರಣ**: ಟೂಲ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ಭದ್ರತೆ
- **ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸಿಂಗ್ ಮತ್ತು ಪ್ರತ್ಯೇಕೀಕರಣ**: ಕಂಟೇನರ್ ಆಧಾರಿತ ಪ್ರತ್ಯೇಕೀಕರಣ
- **ಪ್ರಕ್ರಿಯೆ ಪ್ರತ್ಯೇಕೀಕರಣ**: ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆ ಸಂದರ್ಭಗಳು

## 6. **ಪ್ರತಿಯೊಂದು ಟೂಲ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯೂ ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆ ಸ್ಥಳದಲ್ಲಿ ನಡೆಯಬೇಕು**

### **ಅಂತರ-ಪ್ರಕ್ರಿಯೆ ಸಂವಹನ**

**ಮೌಲ್ಯೀಕರಣವಿರುವ ಸುರಕ್ಷಿತ IPC ವಿಧಾನಗಳು:**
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

**ಪ್ರಕ್ರಿಯೆ ಮೇಲ್ವಿಚಾರಣೆ:**
- **ರನ್‌ಟೈಮ್ ನಡವಳಿಕೆ ವಿಶ್ಲೇಷಣೆ ಮತ್ತು ಅಸಂಗತತೆ ಪತ್ತೆ**: ಸಂಪನ್ಮೂಲ ಜಾರಿಗೊಳಿಸುವಿಕೆ
- **CPU, ಮೆಮೊರಿ ಮತ್ತು I**: O ಕಾರ್ಯಾಚರಣೆಗಳ ಮೇಲೆ ಕಟ್ಟುನಿಟ್ಟಿನ ಮಿತಿಗಳು
- **ಕನಿಷ್ಠ ಸವಲತ್ತಿನ ಅನುಷ್ಠಾನ**: ಅನುಮತಿ ನಿರ್ವಹಣೆ
- **ಪೂರೈಕೆ ಸರಣಿ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು**: ಪರಿಹರಿಸಲಾದ OWASP MCP ಅಪಾಯ/MCP04 - ಸಾಫ್ಟ್‌ವೇರ್ ಪೂರೈಕೆ ಸರಣಿ ದಾಳಿಗಳು ಮತ್ತು ಅವಲಂಬನೆ ತಿರುಚುವಿಕೆ

### **ಅವಲಂಬನೆ ಪರಿಶೀಲನೆ**

**ಸಮಗ್ರ ಘಟಕ ಭದ್ರತೆ:**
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

## 7. **ನಿರಂತರ ಮೇಲ್ವಿಚಾರಣೆ**

**ಪೂರೈಕೆ ಸರಣಿ ಬೆದರಿಕೆ ಪತ್ತೆ**: [ಅವಲಂಬನೆಗಳ ಆರೋಗ್ಯ ಮೇಲ್ವಿಚಾರಣೆ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **ಎಲ್ಲಾ ಅವಲಂಬನೆಗಳಲ್ಲಿ ಭದ್ರತಾ ಸಮಸ್ಯೆಗಳಿವೆಯೇ ಎಂದು ನಿರಂತರವಾಗಿ ಮೌಲ್ಯಮಾಪನ ಮಾಡಿ**

**ಬೆದರಿಕೆ ಬುದ್ಧಿಮತ್ತೆಯ ಏಕೀಕರಣ:**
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

### **ಹೊಸ ಪೂರೈಕೆ ಸರಣಿ ಬೆದರಿಕೆಗಳ ಕುರಿತು ನೈಜ-ಸಮಯದ ನವೀಕರಣಗಳು**

**ನಡವಳಿಕೆ ವಿಶ್ಲೇಷಣೆ:**
- **ಬಾಹ್ಯ ಘಟಕಗಳಲ್ಲಿನ ಅಸಾಮಾನ್ಯ ನಡವಳಿಕೆಯನ್ನು ಪತ್ತೆಹಚ್ಚುವುದು**: ಸ್ವಯಂಚಾಲಿತ ಪ್ರತಿಕ್ರಿಯೆ
- **ಸಮಾಧಾನಗೊಂಡ ಘಟಕಗಳನ್ನು ತಕ್ಷಣವೇ ಪ್ರತ್ಯೇಕಿಸುವುದು**: ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ಪತ್ತೆ ನಿಯಂತ್ರಣಗಳು
- **ಪರಿಹರಿಸಲಾದ OWASP MCP ಅಪಾಯ**: MCP08 - ಪರಿಶೋಧನೆ ಮತ್ತು ಟೆಲಿಮೆಟ್ರಿಯ ಕೊರತೆ
- **MCP ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು**: ಈ ಉಲ್ಲೇಖವು

## 8. **ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು**

**MCP ಅನುಷ್ಠಾನಗಳಿಗೆ**: [ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತದೆ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **ಭದ್ರತಾ ಮಾಹಿತಿ ಮತ್ತು ಘಟನೆ ನಿರ್ವಹಣೆ (SIEM)**

**ಸಮಗ್ರ ಲಾಗಿಂಗ್ ಕಾರ್ಯತಂತ್ರ:**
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

### **ನೈಜ-ಸಮಯದ ಬೆದರಿಕೆ ಪತ್ತೆ**

**ವರ್ತನಾ ವಿಶ್ಲೇಷಣೆ:**
- **ಬಳಕೆದಾರರ ವರ್ತನಾ ವಿಶ್ಲೇಷಣೆ (UBA)**: ಅಸಾಮಾನ್ಯ ಬಳಕೆದಾರ ಪ್ರವೇಶ ಮಾದರಿಗಳನ್ನು ಪತ್ತೆಹಚ್ಚುವುದು
- **ಎಂಟಿಟಿ ವರ್ತನಾ ವಿಶ್ಲೇಷಣೆ (EBA)**: MCP ಸರ್ವರ್ ಮತ್ತು ಪರಿಕರಗಳ ವರ್ತನೆಯನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡುವುದು
- **ಯಂತ್ರ ಕಲಿಕೆ ಆಧಾರಿತ ಅಸಂಗತತೆ ಪತ್ತೆ**: AI ಆಧಾರಿತ ಭದ್ರತಾ ಬೆದರಿಕೆಗಳ ಗುರುತಿಸುವಿಕೆ
- **ಬೆದರಿಕೆ ಗುಪ್ತಚರ ಸಂಬಂಧೀಕರಣ**: ಗಮನಿಸಿದ ಚಟುವಟಿಕೆಗಳನ್ನು ತಿಳಿದಿರುವ ದಾಳಿಯ ಮಾದರಿಗಳೊಂದಿಗೆ ಹೋಲಿಸುವುದು

## 9. **ಘಟನೆ ಪ್ರತಿಕ್ರಿಯೆ ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ**

### **ಸ್ವಯಂಚಾಲಿತ ಪ್ರತಿಕ್ರಿಯೆ ಸಾಮರ್ಥ್ಯಗಳು**

**ತಕ್ಷಣದ ಪ್ರತಿಕ್ರಿಯಾ ಕ್ರಮಗಳು:**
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

### **ಫೊರೆನ್ಸಿಕ್ ಸಾಮರ್ಥ್ಯಗಳು**

**ತನಿಖೆಗೆ ಬೆಂಬಲ:**
- **ಆಡಿಟ್ ದಾಖಲೆಯ ಸಂರಕ್ಷಣೆ**: ಕ್ರಿಪ್ಟೋಗ್ರಾಫಿಕ್ ಸಮಗ್ರತೆಯೊಂದಿಗೆ ಬದಲಾಯಿಸಲಾಗದ ಲಾಗಿಂಗ್
- **ಸಾಕ್ಷ್ಯ ಸಂಗ್ರಹಣೆ**: ಸಂಬಂಧಿತ ಭದ್ರತಾ ಕಲಾಕೃತಿಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸಂಗ್ರಹಿಸುವುದು
- **ಕಾಲರೇಖೆಯ ಪುನರ್ರಚನೆ**: ಭದ್ರತಾ ಘಟನೆಗಳಿಗೆ ಕಾರಣವಾದ ಘಟನೆಗಳ ವಿವರವಾದ ಅನುಕ್ರಮ
- **ಪರಿಣಾಮದ ಮೌಲ್ಯಮಾಪನ**: ಭದ್ರತಾ ಉಲ್ಲಂಘನೆಯ ವ್ಯಾಪ್ತಿ ಮತ್ತು ಡೇಟಾ ಬಹಿರಂಗಗೊಂಡಿರುವುದರ ಮೌಲ್ಯಮಾಪನ

## **ಪ್ರಮುಖ ಭದ್ರತಾ ವಾಸ್ತುಶಿಲ್ಪದ ತತ್ವಗಳು**

### **ಬಹುಸ್ತರದ ರಕ್ಷಣೆ**
- **ಬಹು ಭದ್ರತಾ ಪದರಗಳು**: ಭದ್ರತಾ ವಾಸ್ತುಶಿಲ್ಪದಲ್ಲಿ ವೈಫಲ್ಯದ ಏಕೈಕ ಬಿಂದು ಇಲ್ಲದಿರುವುದು
- **ಪುನರಾವರ್ತಿತ ನಿಯಂತ್ರಣಗಳು**: ನಿರ್ಣಾಯಕ ಕಾರ್ಯಗಳಿಗಾಗಿ ಒಂದರ ಮೇಲೊಂದು ಪೂರಕವಾಗಿರುವ ಭದ್ರತಾ ಕ್ರಮಗಳು
- **ವೈಫಲ್ಯದಲ್ಲೂ ಸುರಕ್ಷಿತವಾಗಿರುವ ಕಾರ್ಯವಿಧಾನಗಳು**: ವ್ಯವಸ್ಥೆಗಳು ದೋಷಗಳು ಅಥವಾ ದಾಳಿಗಳನ್ನು ಎದುರಿಸಿದಾಗ ಸುರಕ್ಷಿತ ಪೂರ್ವನಿಯೋಜಿತ ಆಯ್ಕೆಗಳು

### **ಝೀರೋ ಟ್ರಸ್ಟ್ ಅನುಷ್ಠಾನ**
- **ಎಂದಿಗೂ ನಂಬಬೇಡಿ, ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಿ**: ಎಲ್ಲಾ ಎಂಟಿಟಿಗಳು ಮತ್ತು ವಿನಂತಿಗಳನ್ನು ನಿರಂತರವಾಗಿ ದೃಢೀಕರಿಸುವುದು
- **ಕನಿಷ್ಠ ಸವಲತ್ತಿನ ತತ್ವ**: ಎಲ್ಲಾ ಘಟಕಗಳಿಗೆ ಕನಿಷ್ಠ ಪ್ರವೇಶ ಹಕ್ಕುಗಳು
- **ಮೈಕ್ರೋ-ವಿಭಜನೆ**: ಸೂಕ್ಷ್ಮ ಮಟ್ಟದ ನೆಟ್‌ವರ್ಕ್ ಮತ್ತು ಪ್ರವೇಶ ನಿಯಂತ್ರಣಗಳು

### **ನಿರಂತರ ಭದ್ರತಾ ವಿಕಸನ**
- **ಬೆದರಿಕೆಗಳ ಸ್ವರೂಪಕ್ಕೆ ಹೊಂದಿಕೊಳ್ಳುವುದು**: ಹೊಸ ಬೆದರಿಕೆಗಳನ್ನು ಎದುರಿಸಲು ನಿಯಮಿತ ನವೀಕರಣಗಳು
- **ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳ ಪರಿಣಾಮಕಾರಿತ್ವ**: ನಿಯಂತ್ರಣಗಳ ನಿರಂತರ ಮೌಲ್ಯಮಾಪನ ಮತ್ತು ಸುಧಾರಣೆ
- **ನಿರ್ದಿಷ್ಟತೆಗಳ ಅನುಸರಣೆ**: ವಿಕಸಿಸುತ್ತಿರುವ MCP ಭದ್ರತಾ ಮಾನದಂಡಗಳಿಗೆ ಹೊಂದಾಣಿಕೆ

---

## **ಅನುಷ್ಠಾನ ಸಂಪನ್ಮೂಲಗಳು**

### **ಅಧಿಕೃತ MCP ದಸ್ತಾವೇಜೀಕರಣ**
- [MCP ನಿರ್ದಿಷ್ಟತೆ (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP ಭದ್ರತೆಯ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP ದೃಢೀಕರಣ ನಿರ್ದಿಷ್ಟತೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP ಭದ್ರತಾ ಸಂಪನ್ಮೂಲಗಳು**
- [OWASP MCP Azure ಭದ್ರತಾ ಮಾರ್ಗದರ್ಶಿ](https://microsoft.github.io/mcp-azure-security-guide/) - Azure ಅನುಷ್ಠಾನದೊಂದಿಗೆ ಸಮಗ್ರ OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - ಅಧಿಕೃತ OWASP MCP ಭದ್ರತಾ ಅಪಾಯಗಳು
- [MCP ಭದ್ರತಾ ಶೃಂಗಸಭೆಯ ಕಾರ್ಯಾಗಾರ (ಶೆರ್ಪಾ)](https://azure-samples.github.io/sherpa/) - Azure ನಲ್ಲಿ MCP ಗಾಗಿ ಪ್ರಾಯೋಗಿಕ ಭದ್ರತಾ ತರಬೇತಿ

### **Microsoft ಭದ್ರತಾ ಪರಿಹಾರಗಳು**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **ಭದ್ರತಾ ಮಾನದಂಡಗಳು**
- [OAuth 2.0 ಭದ್ರತೆಯ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿಗಳಿಗಾಗಿ OWASP Top 10](https://genai.owasp.org/)
- [NIST ಸೈಬರ್ ಭದ್ರತಾ ಚೌಕಟ್ಟು](https://www.nist.gov/cyberframework)

---

> **ಪ್ರಮುಖ:** ಈ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು MCP ನಿರ್ದಿಷ್ಟತೆಯನ್ನು ಪ್ರತಿಬಿಂಬಿಸುತ್ತವೆ
> `2026-07-28`. ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಿ:
> [ಪ್ರಸ್ತುತ ಅಧಿಕೃತ ದಸ್ತಾವೇಜೀಕರಣವನ್ನು](https://modelcontextprotocol.io/specification/2026-07-28/)
> ಮಾನದಂಡಗಳು ನಿರಂತರವಾಗಿ ವಿಕಸಿಸುತ್ತಿರುವುದರಿಂದ.

## ಮುಖ್ಯಾಂಶ

ಪ್ರತಿ ವಿಶ್ವಾಸ ಗಡಿಗೆ ನಿಯಂತ್ರಣಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ, ನಂತರ ಅನುಷ್ಠಾನವನ್ನು ಪರಿಶೀಲಿಸಿ;
ಉದಾಹರಣೆಯ ನೀತಿ ಪಟ್ಟಿಗಳು ನಿಯಂತ್ರಣ ಜಾರಿಗೊಳಿಸುವಿಕೆಗೆ ಪರ್ಯಾಯವಲ್ಲ.

## ಮುಂದೇನು

- ಹಿಂದಿನದು: [MCP ಭದ್ರತೆಯ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು](./mcp-security-best-practices.md)
- ಹಿಂತಿರುಗಿ: [ಭದ್ರತಾ ಪಾಠ](./README.md)
- ಮುಖ್ಯ ಕಲಿಕಾ ಪಯಣವನ್ನು ಮುಂದುವರಿಸಿ: [ಸರಳ ದೃಢೀಕರಣ](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
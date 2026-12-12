# MCP ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು

ಈ ಪಾಠವು [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**ಮಟ್ಟ:** ಮುಂದುವರಿದ ಉಲ್ಲೇಖ. **ಅಂದಾಜು ಸಮಯ:** ಸೆಟಪ್ ಹೊರತುಪಡಿಸಿ 40 ನಿಮಿಷಗಳು.

**ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು:** ಪೂರ್ಣಗೊಳಿಸಿ [ಭದ್ರತಾ ಪಾಠ](./README.md) ಮತ್ತು
[ಭದ್ರತಾ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳ ಉಲ್ಲೇಖ](./mcp-security-best-practices.md) ಮೊದಲು.
ಟೋಕನ್‌ನ **ಪ್ರೇಕ್ಷಕ** ಅದರ ಉದ್ದೇಶಿತ ಸೇವೆಯನ್ನು ಗುರುತಿಸುತ್ತದೆ; **ವ್ಯಾಪ್ತಿ** ಅನುಮತಿಸಲಾದ ಕಾರ್ಯಾಚರಣೆಯನ್ನು
ಹೆಸರಿಸುತ್ತದೆ. ಕೆಳಗಿನ [ಮುಂದುವರಿದ ಪದಗಳು](./README.md#terms-for-the-advanced-references)
ಕೆಳಗೆ ಬಳಸಲಾದ OAuth ಮತ್ತು ವಿನಂತಿ-ಮಾದರಿಯ ಪದಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತವೆ. YAML ಬ್ಲಾಕ್‌ಗಳು
ಉದಾಹರಣಾತ್ಮಕ ನೀತಿಗಳಾಗಿವೆ; ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಸಂರಚನೆಗಳಲ್ಲ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಉಲ್ಲೇಖವನ್ನು ಓದಿದ ಬಳಿಕ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- ಕೋರಲಾದ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ದೃಢೀಕರಣ, ಸ್ಥಿತಿ ಮತ್ತು ವಿಷಯ-ನಿರ್ವಹಣೆಯ ನಿಯಂತ್ರಣಗಳಿಗೆ ಹೊಂದಿಸಿ.
- ನಿಯಂತ್ರಣವು ಏನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಸ್ವತಂತ್ರವಾಗಿ ಇನ್ನೇನು ಪರಿಶೀಲಿಸಬೇಕಿದೆ ಎಂಬುದನ್ನು ಗುರುತಿಸಿ.

## ನಿಯಂತ್ರಣಗಳನ್ನು ಬಳಸಿ

ಮೊದಲ ಪರಿಶೀಲನೆಗೆ, ವಿಭಾಗಗಳು 1–4 ಓದಿ: ವಿನಂತಿ ದೃಢೀಕರಣ, ಟೋಕನ್‌ಗಳು, ಸ್ಥಿತಿ,
ಮತ್ತು ನಂಬಲಾಗದ ವಿಷಯ. ನಿಜವಾದ ಕಾರ್ಯಾಚರಣೆಯೊಂದನ್ನು ಆಯ್ಕೆಮಾಡಿ, ಕರೆ ಮಾಡುವವರು,
ಸಂಪನ್ಮೂಲ, ಅಗತ್ಯ ಅನುಮತಿ ಮತ್ತು ಪರಿಶೀಲನೆ ವಿಫಲವಾದಾಗ ಏನಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ದಾಖಲಿಸಿ.
ವಿಭಾಗಗಳು 5–9 ಹೆಚ್ಚು ಸಂಕೀರ್ಣ ವ್ಯವಸ್ಥೆಗಳಿಗಾಗಿ ಹೆಚ್ಚುವರಿ ಪ್ರಾಕ್ಸಿ, ಪ್ರತ್ಯೇಕೀಕರಣ, ಪೂರೈಕೆ ಸರಪಳಿ ಮತ್ತು ಕಾರ್ಯಾಚರಣೆಯ
ನಿಯಂತ್ರಣಗಳನ್ನು ಒಳಗೊಂಡಿವೆ.

**ಪರಿಶೀಲಿಸಿ:** ಕರೆ ಮಾಡುವವರ ಬಳಿ ಮಾನ್ಯ ಟೋಕನ್ ಇದೆ ಮತ್ತು ಮತ್ತೊಬ್ಬ ಬಳಕೆದಾರರಿಗೆ ಸೇರಿದ ಹ್ಯಾಂಡಲ್ ಇದೆ.
ಸರ್ವರ್ ಆ ಬಳಕೆದಾರರ ಡೇಟಾವನ್ನು ಹಿಂತಿರುಗಿಸಬಹುದೇ? ಇಲ್ಲ. ದೃಢೀಕೃತ
ಕರೆ ಮಾಡುವವರಿಗೆ ಆ ಹ್ಯಾಂಡಲ್ ಬಳಸಲು ಅಧಿಕಾರವಿದೆಯೇ ಎಂದು ಅದು ಪರಿಶೀಲಿಸಬೇಕು; ಊಹಿಸಲಾಗದ ಹ್ಯಾಂಡಲ್ ಹೊಂದಿರುವುದೇ
ಮಾಲೀಕತ್ವದ ಪುರಾವೆಯಲ್ಲ. ಉದಾಹರಣಾತ್ಮಕ YAML ಅನ್ನು ಉತ್ಪಾದನಾ ಸಂರಚನೆಗೆ ನಕಲಿಸಬೇಡಿ.

> **ಪ್ರಸ್ತುತ ಮಾನದಂಡ:** ಈ ದಸ್ತಾವೇಜು ಆಧಾರಿತವಾಗಿದೆ
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ಮತ್ತು ಅಧಿಕೃತ
> [MCP ಭದ್ರತಾ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳ](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

ಬಳಸಿ [ಪ್ರಸ್ತುತ ದೃಢೀಕರಣದ ಅವಶ್ಯಕತೆಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ಮತ್ತು ಈ ಮಾಡ್ಯೂಲ್‌ನ [ವಿನಂತಿ-ಮಾದರಿ ಮತ್ತು OAuth ಪರಿಶೀಲನಾಪಟ್ಟಿ](./README.md#secure-the-current-request-model)
ಜೊತೆಗೆ ಈ ನಿಯಂತ್ರಣಗಳನ್ನು. ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ [ದೃಢೀಕರಣದ ಮಾದರಿ](./samples/cimd-dcr-auth/README.md)
ಆಧುನಿಕ HTTP ಸೇವೆಯನ್ನು ಬಳಸುವ SDK 2.4.0 ಅನ್ನು ಬಳಸುತ್ತದೆ.

## ವಿನಂತಿಯ ಗಡಿಗಳು

ಪ್ರತಿಯೊಂದು POST ಅನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ದೃಢೀಕರಿಸಿ. ಪ್ರತಿ ವಿನಂತಿಗೆ ಮೀಸಲಾದ `_meta`
ಕ್ಷೇತ್ರಗಳು ಮತ್ತು ಹೊಂದಾಣಿಕೆಯಾಗುವ `MCP-Protocol-Version`, `Mcp-Method`ಅನ್ನು ಹಾಗೂ ಅನ್ವಯಿಸುವ
`Mcp-Name` ಹೆಡರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ದೃಢೀಕರಿಸಿ `Host` ಮತ್ತು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ `Origin`ಅನ್ನು, ಇದರ ಹಿಂದೆ ಇದ್ದರೂ ಸಹ
ಪ್ರಾಕ್ಸಿ; ಸ್ಪಷ್ಟವಾಗಿ ವಿಶ್ವಾಸಾರ್ಹ ಪ್ರಾಕ್ಸಿಯಿಂದ ಬಂದಾಗ ಮಾತ್ರ ಫಾರ್ವರ್ಡ್ ಮಾಡಿದ ಹೆಡರ್‌ಗಳನ್ನು ನಂಬಿ.
MCPಯಲ್ಲಿ ಪ್ರಾರಂಭಿಕ ಹ್ಯಾಂಡ್‌ಶೇಕ್, ಸೆಷನ್ ID, GET ಈವೆಂಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಥವಾ
ಸೆಷನ್-ವ್ಯಾಪಿ ಅನುಮತಿ ನೀಡುವಿಕೆ ಇರುವುದಿಲ್ಲ `2026-07-28`.

ಬಳಸಿ `server/discover` ಸಾಮರ್ಥ್ಯಗಳಿಗಾಗಿ. ಕರೆ ಮಾಡುವವರನ್ನು ಅವಲಂಬಿಸುವ ಸಂಗ್ರಹಿತ ಫಲಿತಾಂಶಗಳನ್ನು
ಖಾಸಗಿಯಾಗಿ ಇರಿಸಿ (`cacheScope: "private"`); `ttlMs` ಇದು ಹೊಸತನದ ಸೂಚನೆ; ಅನುಮತಿಯನ್ನು
ತಪ್ಪಿಸಲು ಬಳಸುವ ವಿಧಾನವಲ್ಲ. ಫಲಿತಾಂಶಗಳು ಬಳಸುವುದು `resultType`; MRTR ಮರುಪ್ರಯತ್ನಗಳಲ್ಲಿ ಸಾಗುವುದು
`inputResponses` ಮತ್ತು ಅಪಾರದರ್ಶಕ `requestState` ಮತ್ತು ಮೂಲ ಕರೆಯಂತೆಯೇ ಅದೇ ದೃಢೀಕರಣ
ಪರಿಶೀಲನೆಗಳು ಅಗತ್ಯ. ಸೂಕ್ಷ್ಮ ಸ್ಥಿತಿಯನ್ನು ತಿರುಚುವಿಕೆ,
ಬೇರೆ ಬಳಕೆದಾರರಿಂದ ಮರುಬಳಕೆ, ಅವಧಿ ಮೀರಿಕೆ ಮತ್ತು ಮರುಪ್ರಯೋಗದಿಂದ ರಕ್ಷಿಸಿ.

ಮಾದರಿ ಸಂದರ್ಭ ಪ್ರೋಟೋಕಾಲ್ (MCP) ಸಾಂಪ್ರದಾಯಿಕ ಸಾಫ್ಟ್‌ವೇರ್ ಭದ್ರತೆ ಮತ್ತು AI-ನಿರ್ದಿಷ್ಟ ಬೆದರಿಕೆಗಳೆರಡನ್ನೂ ಪರಿಹರಿಸುವ ಸುಧಾರಿತ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳೊಂದಿಗೆ ಗಮನಾರ್ಹವಾಗಿ ಪ್ರಬುದ್ಧವಾಗಿದೆ. OWASP MCP Top 10 ಚೌಕಟ್ಟಿಗೆ ಹೊಂದುವ ಸುರಕ್ಷಿತ MCP ಅನುಷ್ಠಾನಗಳಿಗಾಗಿ ಈ ದಸ್ತಾವೇಜು ಸಮಗ್ರ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

## 🏔️ ಪ್ರಾಯೋಗಿಕ ಭದ್ರತಾ ತರಬೇತಿ

ಪ್ರಾಯೋಗಿಕವಾಗಿ ಭದ್ರತೆಯನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವ ಅನುಭವಕ್ಕಾಗಿ, ನಾವು ಇದನ್ನು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ **[MCP Security Summit ಕಾರ್ಯಾಗಾರ (ಶೆರ್ಪಾ)](https://azure-samples.github.io/sherpa/)** - “ದುರ್ಬಲ → ಶೋಷಣೆ → ಸರಿಪಡಿಸುವಿಕೆ → ಮೌಲ್ಯೀಕರಣ” ವಿಧಾನವನ್ನು ಬಳಸಿಕೊಂಡು Azureನಲ್ಲಿ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಸುರಕ್ಷಿತಗೊಳಿಸುವ ಸಮಗ್ರ ಮಾರ್ಗದರ್ಶಿತ ಸಾಹಸಯಾತ್ರೆ.

ಈ ದಸ್ತಾವೇಜಿನಲ್ಲಿನ ಎಲ್ಲಾ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು ಇದಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ **[OWASP MCP Azure ಭದ್ರತಾ ಮಾರ್ಗದರ್ಶಿ](https://microsoft.github.io/mcp-azure-security-guide/)**, ಇದು OWASP MCP Top 10 ಅಪಾಯಗಳಿಗೆ ಉಲ್ಲೇಖ ವಾಸ್ತುಶಿಲ್ಪಗಳು ಮತ್ತು Azure-ನಿರ್ದಿಷ್ಟ ಅನುಷ್ಠಾನ ಮಾರ್ಗದರ್ಶನವನ್ನು ಒದಗಿಸುತ್ತದೆ.

## **ಕಡ್ಡಾಯ ಭದ್ರತಾ ಅವಶ್ಯಕತೆಗಳು**

### **MCP ನಿರ್ದಿಷ್ಟತೆಯಲ್ಲಿನ ನಿರ್ಣಾಯಕ ನಿಷೇಧಗಳು:**

> **ನಿಷಿದ್ಧ**: MCP ಸರ್ವರ್‌ಗಳು **ಮಾಡಬಾರದು** MCP ಸರ್ವರ್‌ಗಾಗಿ ಸ್ಪಷ್ಟವಾಗಿ ನೀಡದ ಯಾವುದೇ ಟೋಕನ್‌ಗಳನ್ನು ಸ್ವೀಕರಿಸುವುದು
>
> **ನಿಷೇಧಿತ**: MCP ಸರ್ವರ್‌ಗಳು **ಮಾಡಬಾರದು** ಸ್ಥಿತಿ ಹ್ಯಾಂಡಲ್ ಹೊಂದಿರುವುದನ್ನೇ ದೃಢೀಕರಣವೆಂದು ಪರಿಗಣಿಸುವುದು
>
> **ಅಗತ್ಯ**: ದೃಢೀಕರಣವನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವ MCP ಸರ್ವರ್‌ಗಳು **ಮಾಡಲೇಬೇಕು** ಒಳಬರುವ ಎಲ್ಲಾ ವಿನಂತಿಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದು
>
> **ಕಡ್ಡಾಯ**: ಸ್ಥಿರ ಮೂರನೇ-ಪಕ್ಷದ ಕ್ಲೈಂಟ್ ID ಬಳಸುವ MCP ಪ್ರಾಕ್ಸಿ ಸರ್ವರ್‌ಗಳು
> **ಮಾಡಲೇಬೇಕು** ದೃಢೀಕರಣವನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ಪ್ರತಿಯೊಂದು MCP ಕ್ಲೈಂಟ್‌ನ ಒಪ್ಪಿಗೆ ಪಡೆಯುವುದು

---

## 1. **ದೃಢೀಕರಣ ಮತ್ತು ಅನುಮತಿ ನಿಯಂತ್ರಣಗಳು**

### **ಬಾಹ್ಯ ಗುರುತು ಪೂರೈಕೆದಾರರ ಸಂಯೋಜನೆ**

**MCP ನಿರ್ದಿಷ್ಟತೆ `2026-07-28`** MCP ಸರ್ವರ್‌ಗಳಿಗೆ ನಿಯೋಜಿಸಲು ಅನುಮತಿಸುತ್ತದೆ
ಬಾಹ್ಯ ಗುರುತು ಪೂರೈಕೆದಾರರಿಗೆ ದೃಢೀಕರಣವನ್ನು. HTTP
ಸಾರಿಗೆಗಳಿಗೆ ಪ್ರತಿ ವಿನಂತಿಯ ಆಧಾರದ ಮೇಲೆ ಅನುಮತಿಯನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಲಾಗುತ್ತದೆ; ಸ್ಥಳೀಯ stdio ಸರ್ವರ್‌ಗಳು ರುಜುವಾತುಗಳನ್ನು
ತಮ್ಮ ಪರಿಸರದಿಂದ ಪಡೆಯುತ್ತವೆ.

**ಪರಿಹರಿಸಲಾದ OWASP MCP ಅಪಾಯ**: [MCP07 - ಅಪರ್ಯಾಪ್ತ ದೃಢೀಕರಣ ಮತ್ತು ಅನುಮತಿ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**ಭದ್ರತಾ ಪ್ರಯೋಜನಗಳು:**
1. **ಕಸ್ಟಮ್ ದೃಢೀಕರಣದ ಅಪಾಯಗಳನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ**: ಗುರುತು ಪೂರೈಕೆದಾರವನ್ನು ನೀವೇ ಅನುಷ್ಠಾನಗೊಳಿಸುವ ಅಗತ್ಯ ತಪ್ಪಿಸುತ್ತದೆ; ಆದರೂ ನಿಮ್ಮ ಸರ್ವರ್ ಟೋಕನ್‌ಗಳನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ ಅನುಮತಿಗಳನ್ನು ಜಾರಿಗೊಳಿಸಬೇಕು
2. **ಉದ್ಯಮ-ಮಟ್ಟದ ಭದ್ರತೆ**: ಸುಧಾರಿತ ಭದ್ರತಾ ವೈಶಿಷ್ಟ್ಯಗಳಿರುವ Microsoft Entra ID ಯಂತಹ ಸ್ಥಾಪಿತ ಗುರುತು ಪೂರೈಕೆದಾರಗಳನ್ನು ಬಳಸುತ್ತದೆ
3. **ಕೇಂದ್ರೀಕೃತ ಗುರುತು ನಿರ್ವಹಣೆ**: ಬಳಕೆದಾರರ ಜೀವನಚಕ್ರ ನಿರ್ವಹಣೆ, ಪ್ರವೇಶ ನಿಯಂತ್ರಣ ಮತ್ತು ಅನುಸರಣೆ ಲೆಕ್ಕಪರಿಶೋಧನೆಯನ್ನು ಸರಳಗೊಳಿಸುತ್ತದೆ
4. **ಬಹು-ಅಂಶ ದೃಢೀಕರಣ**: ಉದ್ಯಮದ ಗುರುತು ಪೂರೈಕೆದಾರರಿಂದ MFA ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪಡೆಯುತ್ತದೆ
5. **ಷರತ್ತುಬದ್ಧ ಪ್ರವೇಶ ನೀತಿಗಳು**: ಅಪಾಯ-ಆಧಾರಿತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣಗಳು ಮತ್ತು ಹೊಂದಾಣಿಕೆಯ ದೃಢೀಕರಣದಿಂದ ಪ್ರಯೋಜನ ಪಡೆಯುತ್ತದೆ

**ಅನುಷ್ಠಾನದ ಅವಶ್ಯಕತೆಗಳು:**
- **ಕ್ಲೈಂಟ್ ನೋಂದಣಿ**: Client ID Metadata Documents ಅಥವಾ
  ಪೂರ್ವ-ನೋಂದಣಿಗೆ ಆದ್ಯತೆ ನೀಡಿ; ಹಿಂದುಳಿದ ಹೊಂದಾಣಿಕೆಗಾಗಿ ಮಾತ್ರ ಬಳಕೆಯಲ್ಲಿಲ್ಲದ Dynamic Client Registration ಬಳಸಿ
  ಹೊಂದಾಣಿಕೆ
- **ಟೋಕನ್ ಪ್ರೇಕ್ಷಕ ಮೌಲ್ಯೀಕರಣ**: ಎಲ್ಲಾ ಟೋಕನ್‌ಗಳನ್ನು MCP ಸರ್ವರ್‌ಗಾಗಿ ಸ್ಪಷ್ಟವಾಗಿ ನೀಡಲಾಗಿದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ
- **ನೀಡಿದವರ ಪರಿಶೀಲನೆ**: ಟೋಕನ್ ನೀಡಿದವರು ನಿರೀಕ್ಷಿತ ಗುರುತು ಪೂರೈಕೆದಾರರಿಗೆ ಹೊಂದುತ್ತಾರೆಯೇ ಎಂದು ಮೌಲ್ಯೀಕರಿಸಿ
- **ಸಹಿ ಪರಿಶೀಲನೆ**: ಟೋಕನ್‌ನ ಸಮಗ್ರತೆಯ ಕ್ರಿಪ್ಟೋಗ್ರಾಫಿಕ್ ಮೌಲ್ಯೀಕರಣ
- **ಅವಧಿ ಮುಕ್ತಾಯ ಜಾರಿ**: ಟೋಕನ್ ಜೀವಿತಾವಧಿಯ ಮಿತಿಗಳನ್ನು ಕಟ್ಟುನಿಟ್ಟಾಗಿ ಜಾರಿಗೊಳಿಸುವುದು
- **ವ್ಯಾಪ್ತಿ ಮೌಲ್ಯೀಕರಣ**: ಕೋರಲಾದ ಕಾರ್ಯಾಚರಣೆಗಳಿಗೆ ಟೋಕನ್‌ಗಳಲ್ಲಿ ಸೂಕ್ತ ಅನುಮತಿಗಳಿವೆ ಎಂದು ಖಚಿತಪಡಿಸಿ
- **ಅನ್ವೇಷಣೆ**: RFC 9728 Protected Resource Metadata ಪ್ರಕಟಿಸಿ ಮತ್ತು ಅದರ
  URL ಅನ್ನು `WWW-Authenticate`ಯಲ್ಲಿ ಪ್ರಕಟಿಸಿ; ದೃಢೀಕರಿಸದ ಟೋಕನ್‌ನಿಂದಲ್ಲ,
  ಸಂಪನ್ಮೂಲದಿಂದಲೇ ಅನುಮತಿ ಸರ್ವರ್ ಮೆಟಾಡೇಟಾವನ್ನು ಅನ್ವೇಷಿಸಿ
- **ಅನುಮತಿ ಕೋಡ್ ಫ್ಲೋ**: PKCE ಅಗತ್ಯವಿರಲಿ **S256**, ನಿಖರ ಮರುನಿರ್ದೇಶನ URIಗಳು, ಮತ್ತು
  RFC 8707 `resource` ಅನುಮತಿ ಮತ್ತು ಟೋಕನ್ ವಿನಂತಿಗಳೆರಡರಲ್ಲೂ
- **ಪ್ರತಿಕ್ರಿಯೆಯ ನೀಡಿದವರು**: RFC 9207 ಇದ್ದರೆ ಹೋಲಿಸಿ `iss` ನೀಡಿದವರೊಂದಿಗೆ ನಿಖರವಾಗಿ
  ಮರುನಿರ್ದೇಶಿಸುವ ಮೊದಲು ದಾಖಲಿಸಿದ ಮೌಲ್ಯಕ್ಕೆ; ಜಾಹೀರಾತು ಮಾಡದಿದ್ದರೂ ಸಹ. ಸರ್ವರ್ ಬೆಂಬಲವಿದೆ ಎಂದು ಜಾಹೀರಾತು ಮಾಡಿದ್ದರೆ, ಕೋಡ್ ವಿನಿಮಯಿಸುವ ಮೊದಲು
  ಅದು ಇಲ್ಲದಿರುವುದನ್ನು ತಿರಸ್ಕರಿಸಿ
- **ರುಜುವಾತು ಬಂಧನ**: ನೋಂದಣಿಗಳು ಮತ್ತು ಟೋಕನ್‌ಗಳನ್ನು ನೀಡಿದವರ ಆಧಾರದ ಮೇಲೆ ಸಂಗ್ರಹಿಸಿ;
  ಅನುಮತಿ ಸರ್ವರ್ ಬದಲಾದಾಗ ಹೊಸ ನೋಂದಣಿ ಪಡೆಯಿರಿ
- **ಮೆಟಾಡೇಟಾ ಪಡೆಯುವಿಕೆಗಳು**: CIMD ಅನ್ನು ಜಾರಿಗೊಳಿಸಿ/OAuth ಹೊರಹೋಗುವ ಸಂಪರ್ಕ ಅನುಮತಿಪಟ್ಟಿಗಳು, ಪರಿಹರಿಸಲಾದ ವಿಳಾಸ
  ಮೌಲ್ಯೀಕರಣ, ಮರುನಿರ್ದೇಶನದ ಮರುಮೌಲ್ಯೀಕರಣ ಮತ್ತು ಗಾತ್ರದ/ಮಿತಿಗಳನ್ನು ಜಾರಿಗೊಳಿಸಿ; ಇದರಿಂದ SSRF ತಡೆಯಬಹುದು

### **ಅನುಮತಿ ತರ್ಕದ ಭದ್ರತೆ**

**ನಿರ್ಣಾಯಕ ನಿಯಂತ್ರಣಗಳು:**
- **ಸಮಗ್ರ ಅನುಮತಿ ಲೆಕ್ಕಪರಿಶೋಧನೆಗಳು**: ಎಲ್ಲಾ ಅನುಮತಿ ನಿರ್ಧಾರ ಬಿಂದುಗಳ ನಿಯಮಿತ ಭದ್ರತಾ ಪರಿಶೀಲನೆಗಳು
- **ವಿಫಲ-ಸುರಕ್ಷಿತ ಡೀಫಾಲ್ಟ್‌ಗಳು**: ಅನುಮತಿ ತರ್ಕವು ಖಚಿತ ನಿರ್ಧಾರಕ್ಕೆ ಬರಲಾಗದಾಗ ಪ್ರವೇಶ ನಿರಾಕರಿಸಿ
- **ಅನುಮತಿ ಗಡಿಗಳು**: ವಿವಿಧ ಸವಲತ್ತು ಮಟ್ಟಗಳು ಮತ್ತು ಸಂಪನ್ಮೂಲ ಪ್ರವೇಶದ ನಡುವಿನ ಸ್ಪಷ್ಟ ಪ್ರತ್ಯೇಕತೆ
- **ಲೆಕ್ಕಪರಿಶೋಧನಾ ಲಾಗಿಂಗ್**: ಭದ್ರತಾ ಮೇಲ್ವಿಚಾರಣೆಗಾಗಿ ಎಲ್ಲಾ ಅನುಮತಿ ನಿರ್ಧಾರಗಳ ಸಂಪೂರ್ಣ ಲಾಗಿಂಗ್
- **ನಿಯಮಿತ ಪ್ರವೇಶ ಪರಿಶೀಲನೆಗಳು**: ಬಳಕೆದಾರರ ಅನುಮತಿಗಳು ಮತ್ತು ಸವಲತ್ತು ಹಂಚಿಕೆಗಳ ಆವರ್ತಕ ಮೌಲ್ಯೀಕರಣ

## 2. **ಟೋಕನ್ ಭದ್ರತೆ ಮತ್ತು ಪಾಸ್‌ಥ್ರೂ ತಡೆ ನಿಯಂತ್ರಣಗಳು**

**ಪರಿಹರಿಸಲಾದ OWASP MCP ಅಪಾಯ**: [MCP01 - ಟೋಕನ್ ದುರ್ಬಳಕೆ ಮತ್ತು ರಹಸ್ಯ ಬಹಿರಂಗಪಡಿಸುವಿಕೆ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **ಟೋಕನ್ ಪಾಸ್‌ಥ್ರೂ ತಡೆಗಟ್ಟುವಿಕೆ**

**ಟೋಕನ್ ಪಾಸ್‌ಥ್ರೂ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ನಿಷೇಧಿಸಲಾಗಿದೆ** MCP Authorization Specificationನಲ್ಲಿ ಗಂಭೀರ ಭದ್ರತಾ ಅಪಾಯಗಳ ಕಾರಣದಿಂದ:

**ಪರಿಹರಿಸಲಾದ ಭದ್ರತಾ ಅಪಾಯಗಳು:**
- **ನಿಯಂತ್ರಣಗಳನ್ನು ತಪ್ಪಿಸುವುದು**: ದರ ಮಿತಿ, ವಿನಂತಿ ಮೌಲ್ಯೀಕರಣ ಮತ್ತು ಟ್ರಾಫಿಕ್ ಮೇಲ್ವಿಚಾರಣೆಯಂತಹ ಅಗತ್ಯ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳನ್ನು ತಪ್ಪಿಸುತ್ತದೆ
- **ಹೊಣೆಗಾರಿಕೆಯ ಅಪಾಯ**: ಯಾವ ಕ್ಲೈಂಟ್ ಮತ್ತು ಮಧ್ಯವರ್ತಿ ಕಾರ್ಯಾಚರಣೆ ನಡೆಸಿದರು ಎಂಬುದನ್ನು ಅಸ್ಪಷ್ಟಗೊಳಿಸಿ, ಲೆಕ್ಕಪರಿಶೋಧನೆ ಮತ್ತು ಘಟನೆ ತನಿಖೆಯನ್ನು ಕಷ್ಟಗೊಳಿಸಬಹುದು
- **ಪ್ರಾಕ್ಸಿ ಆಧಾರಿತ ಡೇಟಾ ಹೊರತೆಗೆಯುವಿಕೆ**: ಅನಧಿಕೃತ ಡೇಟಾ ಪ್ರವೇಶಕ್ಕಾಗಿ ಸರ್ವರ್‌ಗಳನ್ನು ಪ್ರಾಕ್ಸಿಗಳಾಗಿ ಬಳಸಲು ದುರುದ್ದೇಶಪೂರಿತ ವ್ಯಕ್ತಿಗಳಿಗೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ
- **ವಿಶ್ವಾಸ ಗಡಿಯ ಉಲ್ಲಂಘನೆಗಳು**: ಟೋಕನ್ ಮೂಲಗಳ ಕುರಿತ ಕೆಳಹಂತದ ಸೇವೆಗಳ ವಿಶ್ವಾಸದ ಊಹೆಗಳನ್ನು ಮುರಿಯುತ್ತದೆ
- **ಪಾರ್ಶ್ವ ಚಲನೆ**: ಹಲವು ಸೇವೆಗಳಲ್ಲಿ ಕಳವುಗೊಂಡ ಟೋಕನ್‌ಗಳು ವ್ಯಾಪಕ ದಾಳಿ ವಿಸ್ತರಣೆಗೆ ಅವಕಾಶ ನೀಡುತ್ತವೆ

**ಅನುಷ್ಠಾನದ ನಿಯಂತ್ರಣಗಳು:**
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

### **ಸುರಕ್ಷಿತ ಟೋಕನ್ ನಿರ್ವಹಣೆಯ ಮಾದರಿಗಳು**

**ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು:**
- **ಅಲ್ಪಾವಧಿಯ ಟೋಕನ್‌ಗಳು**: ಆಗಾಗ್ಗೆ ಟೋಕನ್ ಪರಿವರ್ತನೆಯ ಮೂಲಕ ಬಹಿರಂಗಗೊಳ್ಳುವ ಅವಧಿಯನ್ನು ಕಡಿಮೆ ಮಾಡಿ
- **ಅಗತ್ಯದ ಕ್ಷಣದಲ್ಲೇ ನೀಡಿಕೆ**: ನಿರ್ದಿಷ್ಟ ಕಾರ್ಯಾಚರಣೆಗಳಿಗೆ ಅಗತ್ಯವಿದ್ದಾಗ ಮಾತ್ರ ಟೋಕನ್‌ಗಳನ್ನು ನೀಡಿ
- **ಸುರಕ್ಷಿತ ಸಂಗ್ರಹಣೆ**: ಹಾರ್ಡ್‌ವೇರ್ ಭದ್ರತಾ ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಬಳಸಿ (HSMಗಳು) ಅಥವಾ ಸುರಕ್ಷಿತ ಕೀ ವಾಲ್ಟ್‌ಗಳನ್ನು
- **ಟೋಕನ್ ಬಂಧನ**: ಉದ್ದೇಶಿತ MCP ಗಾಗಿ ಟೋಕನ್ ಪ್ರೇಕ್ಷಕ ಮತ್ತು ನೀಡಿದವರನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ
  ಸಂಪನ್ಮೂಲ, ಕ್ಲೈಂಟ್ ಮತ್ತು ಕಾರ್ಯಾಚರಣೆ
- **ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ಎಚ್ಚರಿಕೆಗಳು**: ಟೋಕನ್ ದುರ್ಬಳಕೆ ಅಥವಾ ಅನಧಿಕೃತ ಪ್ರವೇಶದ ಮಾದರಿಗಳನ್ನು ನೈಜ ಸಮಯದಲ್ಲಿ ಪತ್ತೆಹಚ್ಚುವುದು

## 3. **ಅಪ್ಲಿಕೇಶನ್ ಸ್ಥಿತಿ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು**

### **ಸ್ಥಿತಿ ಹ್ಯಾಂಡಲ್ ಅಪಹರಣ ತಡೆಗಟ್ಟುವಿಕೆ**

**ಪರಿಹರಿಸಲಾದ ದಾಳಿ ಮಾರ್ಗಗಳು:**
- **ಹ್ಯಾಂಡಲ್ ಊಹಿಸುವಿಕೆ**: ಊಹಿಸಬಹುದಾದ ಗುರುತಿಸುವಿಕೆಗಳು ಮತ್ತೊಬ್ಬ ಕರೆ ಮಾಡುವವರ ಸ್ಥಿತಿಯನ್ನು ಬಹಿರಂಗಪಡಿಸುತ್ತವೆ
- **ಬಳಕೆದಾರರ ನಡುವೆ ಮರುಬಳಕೆ**: ಕಳವುಗೊಂಡ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಬೇರೆ ಗುರುತಿನೊಂದಿಗೆ ಬಳಸಲಾಗುತ್ತದೆ
- **ಸೂಚಿತ ಅನುಮತಿ**: ಹ್ಯಾಂಡಲ್ ಹೊಂದಿರುವುದನ್ನೇ ತಪ್ಪಾಗಿ
  ಪ್ರವೇಶದ ಪುರಾವೆ ಎಂದು ಪರಿಗಣಿಸುವುದು

**ಸ್ಥಿತಿ ಹ್ಯಾಂಡಲ್ ನಿಯಂತ್ರಣಗಳು:**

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

**ಸಾರಿಗೆ ಭದ್ರತೆ:**
- **HTTPS ಜಾರಿ**: ದೂರಸ್ಥ HTTP ಸಾರಿಗೆಗಳಿಗೆ HTTPS ಕಡ್ಡಾಯಗೊಳಿಸಿ
- **ರುಜುವಾತು ನಿರ್ವಹಣೆ**: ಪ್ರತಿ HTTP ವಿನಂತಿಯಲ್ಲೂ ಅನುಮತಿಯನ್ನು ಕಳುಹಿಸಿ ಮೌಲ್ಯೀಕರಿಸಿ
- **stdio ಪ್ರತ್ಯೇಕೀಕರಣ**: ಪ್ರಕ್ರಿಯೆ ಪ್ರತ್ಯೇಕೀಕರಣ ಮತ್ತು
  ಪರಿಸರದ ರುಜುವಾತು ನಿಯಂತ್ರಣಗಳ ಮೂಲಕ ಸ್ಥಳೀಯ stdio ಸರ್ವರ್‌ಗಳನ್ನು ರಕ್ಷಿಸಿ

### **ಸ್ಥಿತಿಯುತ ಮತ್ತು ಸ್ಥಿತಿರಹಿತ ಪರಿಗಣನೆಗಳು**

MCP `2026-07-28` ಪ್ರೋಟೋಕಾಲ್ ಪದರದಲ್ಲಿ ಸ್ಥಿತಿರಹಿತವಾಗಿದೆ. ಆದರೂ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು
ಒಂದು ಟೂಲ್ ಕರೆಯಿಂದ ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್ ಹಿಂತಿರುಗಿಸಿ, ನಂತರದ ಕರೆಗಳಲ್ಲಿ ಅದನ್ನು
ಸಾಮಾನ್ಯ ಆರ್ಗ್ಯುಮೆಂಟ್ ಆಗಿ ಸ್ವೀಕರಿಸುವ ಮೂಲಕ ಸ್ಥಿತಿಯನ್ನು ನಿರ್ವಹಿಸಬಹುದು.

- ಯಾವುದೇ ಒಂದು ಸಾರಿಗೆ ಸಂಪರ್ಕದಿಂದ ಸ್ವತಂತ್ರವಾಗಿ ಸ್ಥಿತಿಯನ್ನು ಸಂಗ್ರಹಿಸಿ.
- ಸರ್ವರ್ ಬದಿಯಲ್ಲಿ ಸ್ಥಿತಿ ಹ್ಯಾಂಡಲ್‌ಗಳನ್ನು ದೃಢೀಕೃತ ಪ್ರಿನ್ಸಿಪಲ್‌ಗೆ ಬಂಧಿಸಿ.
- ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಹೆಸರಾಗಿ ಪರಿಗಣಿಸಿ; ಬೇರರ್ ರುಜುವಾತಾಗಿ ಅಲ್ಲ.
- ಅವಧಿ ಮೀರಿದ ಹ್ಯಾಂಡಲ್‌ಗಳ ಅವಧಿ ಮುಕ್ತಾಯ ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ ನಡವಳಿಕೆಯನ್ನು ನಿರ್ಧರಿಸಿ.

## 4. **AI-ನಿರ್ದಿಷ್ಟ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು**

**ಪರಿಹರಿಸಲಾದ OWASP MCP ಅಪಾಯಗಳು**:
- [MCP06 - ಉದ್ದೇಶದ ಹರಿವನ್ನು ತಿರುಚುವುದು](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - ಟೂಲ್ ವಿಷಪ್ರಯೋಗ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - ಕಮಾಂಡ್ ಇಂಜೆಕ್ಷನ್ ಮತ್ತು ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **ಪ್ರಾಂಪ್ಟ್ ಇಂಜೆಕ್ಷನ್ ರಕ್ಷಣೆ**

**Microsoft Prompt Shields ಸಂಯೋಜನೆ:**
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

**ಅನುಷ್ಠಾನದ ನಿಯಂತ್ರಣಗಳು:**

- **ಇನ್‌ಪುಟ್ ಮೌಲ್ಯೀಕರಣ**: ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳ ಸ್ಕೀಮಾಗಳು ಮತ್ತು ವ್ಯವಹಾರ ನಿರ್ಬಂಧಗಳನ್ನು ಜಾರಿಗೊಳಿಸಿ;
  ಟೂಲ್ ಔಟ್‌ಪುಟ್, ಮರುಪಡೆಯಲಾದ ವಿಷಯ ಮತ್ತು ಮೆಟಾಡೇಟಾವನ್ನು ನಂಬಲಾಗದ ಡೇಟಾ ಎಂದು ಪರಿಗಣಿಸಿ; ಎಂದಿಗೂ
  ಸೂಚನೆಗಳಾಗಿ ಅಥವಾ ಅಧಿಕಾರವಾಗಿ ಪರಿಗಣಿಸಬೇಡಿ
- **ವಿಷಯದ ಗಡಿ ನಿರೂಪಣೆ**: ಸಿಸ್ಟಮ್ ಸೂಚನೆಗಳು ಮತ್ತು ಬಳಕೆದಾರರ ವಿಷಯದ ನಡುವಿನ ಸ್ಪಷ್ಟ ಪ್ರತ್ಯೇಕತೆ
- **ಸೂಚನೆಗಳ ಶ್ರೇಣಿ**: ವಿರೋಧಾಭಾಸದ ಸೂಚನೆಗಳಿಗೆ ಸರಿಯಾದ ಆದ್ಯತೆಯ ನಿಯಮಗಳು
- **ಔಟ್‌ಪುಟ್ ಮೇಲ್ವಿಚಾರಣೆ**: ಸಂಭಾವ್ಯ ಹಾನಿಕಾರಕ ಅಥವಾ ತಿರುಚಲಾದ ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಪತ್ತೆಹಚ್ಚುವುದು

### **ಟೂಲ್ ವಿಷಪ್ರಯೋಗ ತಡೆಗಟ್ಟುವಿಕೆ**

**ಟೂಲ್ ಭದ್ರತಾ ಚೌಕಟ್ಟು:**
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

**ಚಲನೆಯಲ್ಲಿರುವ ಟೂಲ್ ನಿರ್ವಹಣೆ:**
- **ಅನುಮೋದನಾ ಕಾರ್ಯವಿಧಾನಗಳು**: ಟೂಲ್ ಬದಲಾವಣೆಗಳಿಗೆ ಬಳಕೆದಾರರ ಸ್ಪಷ್ಟ ಒಪ್ಪಿಗೆ
- **ಹಿಂದಕ್ಕೆ ಮರಳಿಸುವ ಸಾಮರ್ಥ್ಯಗಳು**: ಹಿಂದಿನ ಟೂಲ್ ಆವೃತ್ತಿಗಳಿಗೆ ಮರಳುವ ಸಾಮರ್ಥ್ಯ
- **ಬದಲಾವಣೆಗಳ ಲೆಕ್ಕಪರಿಶೋಧನೆ**: ಟೂಲ್ ವ್ಯಾಖ್ಯಾನಗಳ ಬದಲಾವಣೆಗಳ ಸಂಪೂರ್ಣ ಇತಿಹಾಸ
- **ಅಪಾಯ ಮೌಲ್ಯಮಾಪನ**: ಟೂಲ್‌ನ ಭದ್ರತಾ ಸ್ಥಿತಿಯ ಸ್ವಯಂಚಾಲಿತ ಮೌಲ್ಯಮಾಪನ

## 5. **ಗೊಂದಲಗೊಂಡ ಪ್ರತಿನಿಧಿ ದಾಳಿ ತಡೆಗಟ್ಟುವಿಕೆ**

### **OAuth ಪ್ರಾಕ್ಸಿ ಭದ್ರತೆ**

**ದಾಳಿ ತಡೆ ನಿಯಂತ್ರಣಗಳು:**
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

**ಅನುಷ್ಠಾನದ ಅವಶ್ಯಕತೆಗಳು:**
- **ಕ್ಲೈಂಟ್ ನೋಂದಣಿ**: ಪೂರ್ವ-ನೋಂದಣಿ ಅಥವಾ Client ID Metadata
  Documentsಗೆ ಆದ್ಯತೆ ನೀಡಿ; Dynamic Client Registration ಅನ್ನು ಹೊಂದಾಣಿಕೆಗಾಗಿ ಪರ್ಯಾಯವಾಗಿ ಪರಿಗಣಿಸಿ
- **ಬಳಕೆದಾರರ ಒಪ್ಪಿಗೆ ಪರಿಶೀಲನೆ**: ಸ್ಥಿರ ಮೂರನೇ-ಪಕ್ಷದ ಕ್ಲೈಂಟ್ ಬಳಸುವ MCP ಪ್ರಾಕ್ಸಿಗಳು
  ಅನುಮತಿಯನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ಪ್ರತಿ ಕ್ಲೈಂಟ್‌ನ ಒಪ್ಪಿಗೆ ಪಡೆಯಬೇಕು
- **ಮರುನಿರ್ದೇಶನ URI ಮೌಲ್ಯೀಕರಣ**: ಮರುನಿರ್ದೇಶನ ಗಮ್ಯಸ್ಥಾನಗಳ ಕಟ್ಟುನಿಟ್ಟಾದ ಅನುಮತಿಪಟ್ಟಿ-ಆಧಾರಿತ ಮೌಲ್ಯೀಕರಣ
- **ಅನುಮತಿ ಕೋಡ್ ರಕ್ಷಣೆ**: ಒಮ್ಮೆ ಮಾತ್ರ ಬಳಕೆಯನ್ನು ಜಾರಿಗೊಳಿಸುವ ಅಲ್ಪಾವಧಿಯ ಕೋಡ್‌ಗಳು
- **ಕ್ಲೈಂಟ್ ಗುರುತು ಪರಿಶೀಲನೆ**: ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳು ಮತ್ತು ಮೆಟಾಡೇಟಾದ ದೃಢವಾದ ಮೌಲ್ಯೀಕರಣ

## 6. **ಟೂಲ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಭದ್ರತೆ**

### **ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸಿಂಗ್ ಮತ್ತು ಪ್ರತ್ಯೇಕೀಕರಣ**

**ಕಂಟೇನರ್ ಆಧಾರಿತ ಪ್ರತ್ಯೇಕೀಕರಣ:**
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

**ಪ್ರಕ್ರಿಯೆ ಪ್ರತ್ಯೇಕೀಕರಣ:**
- **ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆ ಸಂದರ್ಭಗಳು**: ಪ್ರತಿಯೊಂದು ಟೂಲ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯೂ ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆ ಜಾಗದಲ್ಲಿ ನಡೆಯಬೇಕು
- **ಅಂತರ-ಪ್ರಕ್ರಿಯೆ ಸಂವಹನ**: ಮೌಲ್ಯೀಕರಣವಿರುವ ಸುರಕ್ಷಿತ IPC ಕಾರ್ಯವಿಧಾನಗಳು
- **ಪ್ರಕ್ರಿಯೆ ಮೇಲ್ವಿಚಾರಣೆ**: ರನ್‌ಟೈಮ್ ನಡವಳಿಕೆ ವಿಶ್ಲೇಷಣೆ ಮತ್ತು ಅಸಾಮಾನ್ಯತೆ ಪತ್ತೆ
- **ಸಂಪನ್ಮೂಲ ಜಾರಿ**: CPU, ಮೆಮೊರಿ ಮತ್ತು I/O ಕಾರ್ಯಾಚರಣೆಗಳ ಮೇಲೆ ಕಟ್ಟುನಿಟ್ಟಾದ ಮಿತಿಗಳು

### **ಕನಿಷ್ಠ ಸವಲತ್ತು ಅನುಷ್ಠಾನ**

**ಅನುಮತಿ ನಿರ್ವಹಣೆ:**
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

## 7. **ಪೂರೈಕೆ ಸರಪಳಿ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು**

**ಪರಿಹರಿಸಲಾದ OWASP MCP ಅಪಾಯ**: [MCP04 - ಸಾಫ್ಟ್‌ವೇರ್ ಪೂರೈಕೆ ಸರಪಳಿ ದಾಳಿಗಳು ಮತ್ತು ಅವಲಂಬನೆ ತಿರುಚುವಿಕೆ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **ಅವಲಂಬನೆ ಪರಿಶೀಲನೆ**

**ಸಮಗ್ರ ಘಟಕ ಭದ್ರತೆ:**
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

### **ನಿರಂತರ ಮೇಲ್ವಿಚಾರಣೆ**

**ಪೂರೈಕೆ ಸರಪಳಿ ಬೆದರಿಕೆ ಪತ್ತೆ:**
- **ಅವಲಂಬನೆಗಳ ಆರೋಗ್ಯ ಮೇಲ್ವಿಚಾರಣೆ**: ಭದ್ರತಾ ಸಮಸ್ಯೆಗಳಿಗಾಗಿ ಎಲ್ಲಾ ಅವಲಂಬನೆಗಳ ನಿರಂತರ ಮೌಲ್ಯಮಾಪನ
- **ಬೆದರಿಕೆ ಮಾಹಿತಿ ಸಂಯೋಜನೆ**: ಹೊಸ ಪೂರೈಕೆ ಸರಪಳಿ ಬೆದರಿಕೆಗಳ ಕುರಿತು ನೈಜ-ಸಮಯದ ನವೀಕರಣಗಳು
- **ನಡವಳಿಕೆ ವಿಶ್ಲೇಷಣೆ**: ಬಾಹ್ಯ ಘಟಕಗಳ ಅಸಾಮಾನ್ಯ ನಡವಳಿಕೆಯನ್ನು ಪತ್ತೆಹಚ್ಚುವುದು
- **ಸ್ವಯಂಚಾಲಿತ ಪ್ರತಿಕ್ರಿಯೆ**: ಭದ್ರತೆ ಹಾನಿಗೊಳಗಾದ ಘಟಕಗಳನ್ನು ತಕ್ಷಣ ಪ್ರತ್ಯೇಕಿಸುವುದು

## 8. **ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ಪತ್ತೆ ನಿಯಂತ್ರಣಗಳು**

**ಪರಿಹರಿಸಲಾದ OWASP MCP ಅಪಾಯ**: [MCP08 - ಲೆಕ್ಕಪರಿಶೋಧನೆ ಮತ್ತು ಟೆಲಿಮೆಟ್ರಿಯ ಕೊರತೆ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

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
- **ಬಳಕೆದಾರರ ವರ್ತನಾ ವಿಶ್ಲೇಷಣೆ (UBA)**: ಅಸಾಮಾನ್ಯ ಬಳಕೆದಾರ ಪ್ರವೇಶ ಮಾದರಿಗಳ ಪತ್ತೆ
- **ಎಂಟಿಟಿ ವರ್ತನಾ ವಿಶ್ಲೇಷಣೆ (EBA)**: MCP ಸರ್ವರ್ ಮತ್ತು ಉಪಕರಣಗಳ ವರ್ತನೆಯ ಮೇಲ್ವಿಚಾರಣೆ
- **ಯಂತ್ರ ಕಲಿಕೆ ಆಧಾರಿತ ಅಸಂಗತತೆ ಪತ್ತೆ**: AI ಆಧಾರಿತ ಭದ್ರತಾ ಬೆದರಿಕೆಗಳ ಗುರುತಿಸುವಿಕೆ
- **ಬೆದರಿಕೆ ಬುದ್ಧಿಮತ್ತೆಯ ಪರಸ್ಪರ ಸಂಬಂಧ**: ಗಮನಿಸಿದ ಚಟುವಟಿಕೆಗಳನ್ನು ತಿಳಿದಿರುವ ದಾಳಿಯ ಮಾದರಿಗಳೊಂದಿಗೆ ಹೋಲಿಸುವುದು

## 9. **ಘಟನೆ ಪ್ರತಿಕ್ರಿಯೆ ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ**

### **ಸ್ವಯಂಚಾಲಿತ ಪ್ರತಿಕ್ರಿಯೆ ಸಾಮರ್ಥ್ಯಗಳು**

**ತಕ್ಷಣದ ಪ್ರತಿಕ್ರಿಯೆ ಕ್ರಮಗಳು:**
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
- **ಆಡಿಟ್ ಟ್ರೇಲ್ ಸಂರಕ್ಷಣೆ**: ಕ್ರಿಪ್ಟೋಗ್ರಾಫಿಕ್ ಸಮಗ್ರತೆಯೊಂದಿಗೆ ಬದಲಾಯಿಸಲಾಗದ ಲಾಗಿಂಗ್
- **ಸಾಕ್ಷ್ಯ ಸಂಗ್ರಹಣೆ**: ಸಂಬಂಧಿತ ಭದ್ರತಾ ಕಲಾಕೃತಿಗಳ ಸ್ವಯಂಚಾಲಿತ ಸಂಗ್ರಹಣೆ
- **ಕಾಲರೇಖೆಯ ಪುನರ್‌ರಚನೆ**: ಭದ್ರತಾ ಘಟನೆಗಳಿಗೆ ಕಾರಣವಾದ ಘಟನೆಗಳ ವಿವರವಾದ ಅನುಕ್ರಮ
- **ಪರಿಣಾಮದ ಮೌಲ್ಯಮಾಪನ**: ರಾಜಿ ಸಂಭವಿಸಿದ ವ್ಯಾಪ್ತಿ ಮತ್ತು ಡೇಟಾ ಬಹಿರಂಗಪಡಿಸುವಿಕೆಯ ಮೌಲ್ಯಮಾಪನ

## **ಪ್ರಮುಖ ಭದ್ರತಾ ವಾಸ್ತುಶಿಲ್ಪ ತತ್ವಗಳು**

### **ಬಹುಪದರದ ರಕ್ಷಣೆ**
- **ಬಹು ಭದ್ರತಾ ಪದರಗಳು**: ಭದ್ರತಾ ವಾಸ್ತುಶಿಲ್ಪದಲ್ಲಿ ವೈಫಲ್ಯದ ಏಕೈಕ ಬಿಂದು ಇರದಂತೆ ಮಾಡುವುದು
- **ಪುನರಾವರ್ತಿತ ನಿಯಂತ್ರಣಗಳು**: ನಿರ್ಣಾಯಕ ಕಾರ್ಯಗಳಿಗಾಗಿ ಒಂದಕ್ಕೊಂದು ಪೂರಕವಾಗಿರುವ ಭದ್ರತಾ ಕ್ರಮಗಳು
- **ವೈಫಲ್ಯದಲ್ಲೂ ಸುರಕ್ಷಿತ ಕಾರ್ಯವಿಧಾನಗಳು**: ವ್ಯವಸ್ಥೆಗಳು ದೋಷಗಳು ಅಥವಾ ದಾಳಿಗಳನ್ನು ಎದುರಿಸಿದಾಗ ಸುರಕ್ಷಿತ ಡೀಫಾಲ್ಟ್‌ಗಳು

### **ಝೀರೋ ಟ್ರಸ್ಟ್ ಅನುಷ್ಠಾನ**
- **ಎಂದಿಗೂ ನಂಬಬೇಡಿ, ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಿ**: ಎಲ್ಲಾ ಎಂಟಿಟಿಗಳು ಮತ್ತು ವಿನಂತಿಗಳ ನಿರಂತರ ದೃಢೀಕರಣ
- **ಕನಿಷ್ಠ ಸವಲತ್ತಿನ ತತ್ವ**: ಎಲ್ಲಾ ಘಟಕಗಳಿಗೆ ಕನಿಷ್ಠ ಪ್ರವೇಶ ಹಕ್ಕುಗಳು
- **ಮೈಕ್ರೋ-ವಿಭಜನೆ**: ಸೂಕ್ಷ್ಮವಾದ ನೆಟ್‌ವರ್ಕ್ ಮತ್ತು ಪ್ರವೇಶ ನಿಯಂತ್ರಣಗಳು

### **ನಿರಂತರ ಭದ್ರತಾ ವಿಕಸನ**
- **ಬೆದರಿಕೆಗಳ ಬದಲಾಗುತ್ತಿರುವ ಸ್ವರೂಪಕ್ಕೆ ಹೊಂದಿಕೊಳ್ಳುವುದು**: ಹೊಸ ಬೆದರಿಕೆಗಳನ್ನು ಎದುರಿಸಲು ನಿಯಮಿತ ನವೀಕರಣಗಳು
- **ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳ ಪರಿಣಾಮಕಾರಿತ್ವ**: ನಿಯಂತ್ರಣಗಳ ನಿರಂತರ ಮೌಲ್ಯಮಾಪನ ಮತ್ತು ಸುಧಾರಣೆ
- **ನಿರ್ದಿಷ್ಟತೆ ಅನುಸರಣೆ**: ವಿಕಸಿಸುತ್ತಿರುವ MCP ಭದ್ರತಾ ಮಾನದಂಡಗಳಿಗೆ ಹೊಂದಾಣಿಕೆ

---

## **ಅನುಷ್ಠಾನ ಸಂಪನ್ಮೂಲಗಳು**

### **ಅಧಿಕೃತ MCP ದಸ್ತಾವೇಜೀಕರಣ**
- [MCP ನಿರ್ದಿಷ್ಟತೆ (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP ಭದ್ರತಾ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP ದೃಢೀಕರಣ ನಿರ್ದಿಷ್ಟತೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP ಭದ್ರತಾ ಸಂಪನ್ಮೂಲಗಳು**
- [OWASP MCP Azure ಭದ್ರತಾ ಮಾರ್ಗದರ್ಶಿ](https://microsoft.github.io/mcp-azure-security-guide/) - Azure ಅನುಷ್ಠಾನದೊಂದಿಗೆ ಸಮಗ್ರ OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - ಅಧಿಕೃತ OWASP MCP ಭದ್ರತಾ ಅಪಾಯಗಳು
- [MCP ಭದ್ರತಾ ಶೃಂಗಸಭೆ ಕಾರ್ಯಾಗಾರ (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure ನಲ್ಲಿ MCP ಗಾಗಿ ಪ್ರಾಯೋಗಿಕ ಭದ್ರತಾ ತರಬೇತಿ

### **Microsoft ಭದ್ರತಾ ಪರಿಹಾರಗಳು**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **ಭದ್ರತಾ ಮಾನದಂಡಗಳು**
- [OAuth 2.0 ಭದ್ರತಾ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿಗಳಿಗಾಗಿ OWASP Top 10](https://genai.owasp.org/)
- [NIST ಸೈಬರ್ ಭದ್ರತಾ ಚೌಕಟ್ಟು](https://www.nist.gov/cyberframework)

---

> **ಪ್ರಮುಖ:** ಈ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು MCP ನಿರ್ದಿಷ್ಟತೆಯನ್ನು ಪ್ರತಿಬಿಂಬಿಸುತ್ತವೆ
> `2026-07-28`. ಇವುಗಳನ್ನು ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಿ:
> [ಪ್ರಸ್ತುತ ಅಧಿಕೃತ ದಸ್ತಾವೇಜೀಕರಣವನ್ನು](https://modelcontextprotocol.io/specification/2026-07-28/)
> ಏಕೆಂದರೆ ಮಾನದಂಡಗಳು ನಿರಂತರವಾಗಿ ವಿಕಸಿಸುತ್ತಿವೆ.

## ಮುಖ್ಯಾಂಶ

ಪ್ರತಿ ನಂಬಿಕೆ ಗಡಿಗೆ ಸೂಕ್ತ ನಿಯಂತ್ರಣಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ, ನಂತರ ಅನುಷ್ಠಾನವನ್ನು ಪರಿಶೀಲಿಸಿ;
ಉದಾಹರಣೆಯಲ್ಲಿರುವ ನೀತಿ ಪಟ್ಟಿಗಳು ಜಾರಿಗೊಳಿಸುವಿಕೆಗೆ ಪರ್ಯಾಯವಲ್ಲ.

## ಮುಂದೇನು

- ಹಿಂದಿನದು: [MCP ಭದ್ರತಾ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು](./mcp-security-best-practices.md)
- ಹಿಂದಿರುಗಿ: [ಭದ್ರತಾ ಪಾಠ](./README.md)
- ಮುಖ್ಯ ಕಲಿಕಾ ಪಯಣವನ್ನು ಮುಂದುವರಿಸಿ: [ಸರಳ ದೃಢೀಕರಣ](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
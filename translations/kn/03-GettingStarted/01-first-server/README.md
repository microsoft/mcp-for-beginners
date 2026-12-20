# MCP ಪ್ರಾರಂಭಿಸುವುದು

ಈ ಪಾಠವು ಗುರಿಯಾಗಿಸಿಕೊಂಡಿರುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಆರಂಭಿಕ. **ಯೋಜಿತ ಸಮಯ:** ಸೆಟಪ್ ಹೊರತುಪಡಿಸಿ 45–90 ನಿಮಿಷಗಳು.
**ಪೂರ್ವಾಪೇಕ್ಷೆ:** [ಮೂಲ ಪರಿಕಲ್ಪನೆಗಳು](../../01-CoreConcepts/README.md) ಮತ್ತು ಮೂಲಭೂತ
ನಿಮ್ಮ ಆಯ್ಕೆಯ ಭಾಷೆಯಲ್ಲಿನ ಪ್ರೋಗ್ರಾಮಿಂಗ್.

**ಹಂತಗಳು:** [ಹಿಂದಿನದು: ಮೂಲ ಪರಿಕಲ್ಪನೆಗಳು](../../01-CoreConcepts/README.md) |
[ಮುಂದಿನದು: ಕ್ಲೈಂಟ್ ರಚಿಸಿ](../02-client/README.md).

Model Context Protocol ಜೊತೆಗಿನ ನಿಮ್ಮ ಮೊದಲ ಹೆಜ್ಜೆಗಳಿಗೆ ಸ್ವಾಗತ (MCP)! ನೀವು MCPಗೆ ಹೊಸಬರಾಗಿರಲಿ ಅಥವಾ ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಇನ್ನಷ್ಟು ಆಳಗೊಳಿಸಲು ಬಯಸುತ್ತಿರಲಿ, ಈ ಮಾರ್ಗದರ್ಶಿ ಅಗತ್ಯವಾದ ಸೆಟಪ್ ಮತ್ತು ಅಭಿವೃದ್ಧಿ ಪ್ರಕ್ರಿಯೆಯ ಮೂಲಕ ನಿಮ್ಮನ್ನು ಕರೆದೊಯ್ಯುತ್ತದೆ. MCP AI ಮಾದರಿಗಳು ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ನಡುವೆ ಸುಗಮ ಏಕೀಕರಣವನ್ನು ಹೇಗೆ ಸಾಧ್ಯವಾಗಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ನೀವು ತಿಳಿದುಕೊಳ್ಳುತ್ತೀರಿ, ಜೊತೆಗೆ MCP-ಚಾಲಿತ ಪರಿಹಾರಗಳನ್ನು ನಿರ್ಮಿಸಲು ಮತ್ತು ಪರೀಕ್ಷಿಸಲು ನಿಮ್ಮ ಪರಿಸರವನ್ನು ತ್ವರಿತವಾಗಿ ಹೇಗೆ ಸಿದ್ಧಗೊಳಿಸಬೇಕೆಂಬುದನ್ನೂ ಕಲಿಯುತ್ತೀರಿ.

> ಸಂಕ್ಷಿಪ್ತವಾಗಿ; ನೀವು AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುತ್ತಿದ್ದರೆ, ನಿಮ್ಮ LLMಗೆ ಉಪಕರಣಗಳು ಮತ್ತು ಇತರ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸೇರಿಸಬಹುದು ಎಂಬುದು ನಿಮಗೆ ತಿಳಿದಿರುತ್ತದೆ (ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿ)LLMಗೆ ಹೆಚ್ಚಿನ ಜ್ಞಾನ ನೀಡಲು. ಆದರೆ ಆ ಉಪಕರಣಗಳು ಮತ್ತು ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸರ್ವರ್‌ನಲ್ಲಿ ಇರಿಸಿದರೆ, ಆಪ್ ಮತ್ತು ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಹೊಂದಿರುವ ಯಾವುದೇ ಕ್ಲೈಂಟ್ ಬಳಸಬಹುದು/LLM ಇಲ್ಲದೆಯೂ.

## ಅವಲೋಕನ

ಈ ಪಾಠವು ಮೂಲಭೂತ MCP ಸರ್ವರ್ ಅನ್ನು ನಿರ್ಮಿಸುವ ಮತ್ತು ಪರೀಕ್ಷಿಸುವ ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತದೆ. ಮುಂದಿನ
ಪಾಠದಲ್ಲಿ ಇದಕ್ಕೆ ಸಂಪರ್ಕಿಸುವ ಕ್ಲೈಂಟ್ ಪರಿಚಯಿಸಲಾಗುತ್ತದೆ.

Model Context Protocol (MCP) ಇದು ಅಪ್ಲಿಕೇಶನ್‌ಗಳು LLMಗಳಿಗೆ ಸಂದರ್ಭವನ್ನು ಒದಗಿಸುವ ವಿಧಾನವನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವ ಮುಕ್ತ ಪ್ರೋಟೋಕಾಲ್ ಆಗಿದೆ. MCP ಅನ್ನು AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ USB-C ಪೋರ್ಟ್‌ನಂತೆ ಪರಿಗಣಿಸಿ — ಇದು AI ಮಾದರಿಗಳನ್ನು ವಿವಿಧ ಡೇಟಾ ಮೂಲಗಳು ಮತ್ತು ಉಪಕರಣಗಳಿಗೆ ಸಂಪರ್ಕಿಸಲು ಪ್ರಮಾಣೀಕೃತ ವಿಧಾನವನ್ನು ಒದಗಿಸುತ್ತದೆ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಪಾಠದ ಅಂತ್ಯದ ವೇಳೆಗೆ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- Cಯಲ್ಲಿ MCPಗಾಗಿ ಅಭಿವೃದ್ಧಿ ಪರಿಸರಗಳನ್ನು ಹೊಂದಿಸುವುದು#, Java, Python, TypeScript ಮತ್ತು Rust
- ಭಾಷೆ-ನಿರ್ದಿಷ್ಟ ಉಪಕರಣಗಳು ಮತ್ತು ಸಂಪನ್ಮೂಲಗಳೊಂದಿಗೆ ಸ್ಥಳೀಯ MCP ಸರ್ವರ್ ನಿರ್ಮಿಸುವುದು
- ಸರ್ವರ್ ಅನ್ನು ಪರೀಕ್ಷಿಸುವುದು ಮತ್ತು ಸಾಮಾನ್ಯ ಸೆಟಪ್ ಸಮಸ್ಯೆಗಳನ್ನು ನಿವಾರಿಸುವುದು

## ನಿಮ್ಮ MCP ಪರಿಸರವನ್ನು ಹೊಂದಿಸುವುದು

MCPಯೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಲು ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು, ನಿಮ್ಮ ಅಭಿವೃದ್ಧಿ ಪರಿಸರವನ್ನು ಸಿದ್ಧಪಡಿಸುವುದು ಮತ್ತು ಮೂಲಭೂತ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು ಮುಖ್ಯ. MCPಯೊಂದಿಗೆ ಸುಗಮವಾಗಿ ಪ್ರಾರಂಭಿಸಲು ಆರಂಭಿಕ ಸೆಟಪ್ ಹಂತಗಳ ಮೂಲಕ ಈ ವಿಭಾಗವು ನಿಮಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತದೆ.

### ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

MCP ಅಭಿವೃದ್ಧಿಗೆ ಧುಮುಕುವ ಮೊದಲು, ನಿಮ್ಮ ಬಳಿ ಇವುಗಳಿವೆಯೆಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ:

- **ಅಭಿವೃದ್ಧಿ ಪರಿಸರ**: ನಿಮ್ಮ ಆಯ್ಕೆಯ ಭಾಷೆಗಾಗಿ (C#, Java, Python, TypeScript ಅಥವಾ Rust)
- **IDE/ಎಡಿಟರ್**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ಅಥವಾ ಯಾವುದೇ ಆಧುನಿಕ ಕೋಡ್ ಎಡಿಟರ್
- **ಪ್ಯಾಕೇಜ್ ನಿರ್ವಾಹಕರು**: NuGet, Maven/Gradle, pip, npm/yarn ಅಥವಾ Cargo
- **API ಕೀಗಳು**: ಸ್ಥಳೀಯ ಸರ್ವರ್‌ಗೆ ಅಗತ್ಯವಿಲ್ಲ. AI ಸೇವೆಯನ್ನು ಕರೆಯುವ ಉದಾಹರಣೆಗಳಿಗೆ
  ಕೀ ಬೇಕಾಗಬಹುದು; ಅದನ್ನು ಎಂದಿಗೂ ಮೂಲ ಕೋಡ್ ನಿಯಂತ್ರಣಕ್ಕೆ ಸೇರಿಸಬೇಡಿ.

## ಮೂಲಭೂತ MCP ಸರ್ವರ್ ರಚನೆ

MCP ಸರ್ವರ್‌ನಲ್ಲಿ ಸಾಮಾನ್ಯವಾಗಿ ಇವು ಇರುತ್ತವೆ:

- **ಸರ್ವರ್ ಸಂರಚನೆ**: ಪೋರ್ಟ್, ದೃಢೀಕರಣ ಮತ್ತು ಇತರ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಹೊಂದಿಸುವುದು
- **ಸಂಪನ್ಮೂಲಗಳು**: LLMಗಳಿಗೆ ಲಭ್ಯವಾಗುವ ಡೇಟಾ ಮತ್ತು ಸಂದರ್ಭ
- **ಉಪಕರಣಗಳು**: ಮಾದರಿಗಳು ಕರೆಯಬಹುದಾದ ಕಾರ್ಯಸಾಮರ್ಥ್ಯ
- **ಪ್ರಾಂಪ್ಟ್‌ಗಳು**: ಪಠ್ಯವನ್ನು ರಚಿಸಲು ಅಥವಾ ವ್ಯವಸ್ಥಿತಗೊಳಿಸಲು ಟೆಂಪ್ಲೇಟ್‌ಗಳು

ಅಭ್ಯಾಸದಲ್ಲಿ, ನೀವು ಸರ್ವರ್ ರಚಿಸಿ, ಉಪಕರಣವನ್ನು ನೋಂದಾಯಿಸಿ, ವಿನಂತಿಗಳನ್ನು
ನಿಭಾಯಿಸಲು ಅದನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತೀರಿ. TypeScript ಉದಾಹರಣೆಯು ಸ್ವಾಗತ ಸಂಪನ್ಮೂಲವನ್ನೂ ನೋಂದಾಯಿಸುತ್ತದೆ
ಮತ್ತು ಕೋಡ್ ಪರಿಶೀಲನೆ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನೂ ನೋಂದಾಯಿಸುತ್ತದೆ.

### ಒಂದು ವಿನಂತಿ ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆ ಹೇಗಿರುತ್ತದೆ

SDK ನಿಮಗಾಗಿ JSON-RPC ಹೊದಿಕೆಯನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ; ಆದರೆ ಲಾಗ್‌ಗಳು ಅಥವಾ Inspector ಟ್ರೇಸ್‌ಗಳನ್ನು ಓದುವಾಗ ಅದನ್ನು ಗುರುತಿಸುವುದು ಸಹಾಯಕ. ಇಲ್ಲಿದೆ ನೀವು ನಿರ್ಮಿಸುವ ಉಪಕರಣಕ್ಕೆ
ವಿನಂತಿ, `tools/call` ಅದರ ಫಲಿತಾಂಶದೊಂದಿಗೆ. ಇದರ ಸ್ವರೂಪವು ಕೋರ್ಸ್‌ನ
`add` ಹಂಚಿಕೊಂಡ ವೈರ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ.
ಕೋರ್ಸ್‌ನ [ಹಂಚಿಕೊಂಡ ವೈರ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| ಕ್ಷೇತ್ರ | ಅದರ ಅರ್ಥ |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 ಫ್ರೇಮಿಂಗ್. ಪ್ರತಿಕ್ರಿಯೆಯು ವಿನಂತಿಯ `id` ಅನ್ನು ಮರುಕಳಿಸುತ್ತದೆ, ಇದರಿಂದ ಕ್ಲೈಂಟ್ ಅವುಗಳನ್ನು ಹೊಂದಿಸಬಹುದು. ಮರುಪ್ರಯತ್ನದಲ್ಲಿ ಹೊಸ `id`. |
| `method`, `params.name`, `params.arguments` | ಏನು ಮಾಡಬೇಕು: ಈ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ `add` ಉಪಕರಣವನ್ನು ಕರೆಮಾಡಿ. |
| `_meta` › `protocolVersion` | ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ ಅಗತ್ಯ. ಆವೃತ್ತಿಯನ್ನು ಬೆಂಬಲಿಸದಿದ್ದರೆ ಸರ್ವರ್ `-32022` ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ. |
| `_meta` › `clientCapabilities` | ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ ಅಗತ್ಯ, ಖಾಲಿಯಾಗಿದ್ದರೂ ಸಹ. ಹಿಂದಿನ ವಿನಂತಿಗಳಿಂದ ಸರ್ವರ್‌ಗಳು ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಊಹಿಸಬಾರದು. |
| `_meta` › `clientInfo` | ಐಚ್ಛಿಕ. ಕ್ಲೈಂಟ್‌ಗಳು ಇದನ್ನು ಕಳುಹಿಸಬೇಕು. ಇದನ್ನು ಸ್ವಯಂ ವರದಿ ಮಾಡಲಾಗುತ್ತದೆ ಮತ್ತು ಪರಿಶೀಲಿಸಲಾಗುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಭದ್ರತಾ ನಿರ್ಧಾರಗಳಿಗೆ ಸರ್ವರ್‌ಗಳು ಇದನ್ನು ಬಳಸಬಾರದು. ರುಜುವಾತುಗಳು HTTPಯಂತಹ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ನಲ್ಲಿ ಸಾಗಬೇಕು `Authorization` ಹೆಡರ್‌ನಲ್ಲಿ; ಇಲ್ಲಿ ಅಲ್ಲ. |
| `result.resultType` | 2026-07-28ರ ಫಲಿತಾಂಶಗಳಲ್ಲಿ ಅಗತ್ಯ. `complete` ಅಂದರೆ ಇದು ಅಂತಿಮ ಉತ್ತರವಾಗಿದೆ. |
| `result.content` | ಉಪಕರಣದ ಔಟ್‌ಪುಟ್. ವಿಫಲವಾದ ಉಪಕರಣ ಕರೆ ಕೂಡ ಫಲಿತಾಂಶವೇ; ಅದರಲ್ಲಿ `isError: true`. |
| `result._meta` › `serverInfo` | ಇರುತ್ತದೆ. ಐಚ್ಛಿಕ. ಸರ್ವರ್‌ಗಳು ಇದನ್ನು ಕಳುಹಿಸಬೇಕು; ಇದು `clientInfo`. |

ಯಂತೆಯೇ ಸ್ವಯಂ ವರದಿ ಮಾಡಲ್ಪಡುತ್ತದೆ. `initialize` ಈ ವಿನಂತಿಗೂ ಮೊದಲು ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಇಲ್ಲ ಮತ್ತು ಸೆಷನ್ ID ಇಲ್ಲ: ಪ್ರತಿಯೊಂದು
ವಿನಂತಿಯೂ ತನ್ನದೇ ಆವೃತ್ತಿ ಮತ್ತು ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಹೊಂದಿರುತ್ತದೆ. HTTP ಮೂಲಕ, ಅದೇ ಮೌಲ್ಯಗಳು
ಇದರಲ್ಲಿಯೂ ಪ್ರತಿಬಿಂಬಿತವಾಗುತ್ತವೆ `Mcp-Method`, `Mcp-Name`, ಮತ್ತು `MCP-Protocol-Version`
ಹೆಡರ್‌ಗಳಲ್ಲಿ; ಇವುಗಳನ್ನು ನೀವು [HTTP ಸ್ಟ್ರೀಮಿಂಗ್](../06-http-streaming/README.md).
ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲಿನ ಕ್ಷೇತ್ರಗಳ ಪೂರ್ಣ ಪಟ್ಟಿಗಾಗಿ, ನೋಡಿ
[ಸಾಮಾನ್ಯ ಕ್ಷೇತ್ರಗಳು: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## ಪರೀಕ್ಷೆ ಮತ್ತು ಡೀಬಗ್ ಮಾಡುವುದು

ನಿಮ್ಮ MCP ಸರ್ವರ್ ಅನ್ನು ಪರೀಕ್ಷಿಸಲು ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು, ಲಭ್ಯವಿರುವ ಉಪಕರಣಗಳು ಮತ್ತು ಡೀಬಗ್ ಮಾಡಲು ಇರುವ ಉತ್ತಮ ವಿಧಾನಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು ಮುಖ್ಯ. ಪರಿಣಾಮಕಾರಿ ಪರೀಕ್ಷೆಯು ನಿಮ್ಮ ಸರ್ವರ್ ನಿರೀಕ್ಷೆಯಂತೆ ವರ್ತಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸುತ್ತದೆ ಮತ್ತು ಸಮಸ್ಯೆಗಳನ್ನು ತ್ವರಿತವಾಗಿ ಗುರುತಿಸಿ ಪರಿಹರಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ. ನಿಮ್ಮ MCP ಅನುಷ್ಠಾನವನ್ನು ಪರಿಶೀಲಿಸಲು ಶಿಫಾರಸು ಮಾಡಲಾದ ವಿಧಾನಗಳನ್ನು ಮುಂದಿನ ವಿಭಾಗ ವಿವರಿಸುತ್ತದೆ.

ನಿಮ್ಮ ಸರ್ವರ್‌ಗಳನ್ನು ಪರೀಕ್ಷಿಸಲು ಮತ್ತು ಡೀಬಗ್ ಮಾಡಲು MCP ಉಪಕರಣಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ:

- **Inspector ಉಪಕರಣ**, ಈ ಚಿತ್ರಾತ್ಮಕ ಇಂಟರ್‌ಫೇಸ್ ನಿಮ್ಮ ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ ಅದರ ಉಪಕರಣಗಳು, ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಮತ್ತು ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪರೀಕ್ಷಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ.
- **curl**, curl ಅಥವಾ HTTP ಆಜ್ಞೆಗಳನ್ನು ರಚಿಸಿ ಚಲಾಯಿಸಬಲ್ಲ ಇತರ ಕ್ಲೈಂಟ್‌ಗಳಂತಹ ಕಮಾಂಡ್-ಲೈನ್ ಉಪಕರಣವನ್ನು ಬಳಸಿಕೊಂಡೂ ನಿಮ್ಮ ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಬಹುದು.

### MCP Inspector ಬಳಸುವುದು

ಈ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ಇದು ಈ ಕೆಲಸಗಳಿಗೆ ನೆರವಾಗುವ ದೃಶ್ಯ ಪರೀಕ್ಷಾ ಉಪಕರಣವಾಗಿದೆ:

1. **ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಿ**: ಲಭ್ಯವಿರುವ ಸಂಪನ್ಮೂಲಗಳು, ಉಪಕರಣಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಹಚ್ಚಿ
2. **ಉಪಕರಣದ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ**: ವಿಭಿನ್ನ ನಿಯತಾಂಕಗಳನ್ನು ಪ್ರಯತ್ನಿಸಿ, ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ನೈಜ ಸಮಯದಲ್ಲಿ ನೋಡಿ
3. **ಸರ್ವರ್ ಮೆಟಾಡೇಟಾವನ್ನು ವೀಕ್ಷಿಸಿ**: ಸರ್ವರ್ ಮಾಹಿತಿ, ಸ್ಕೀಮಾಗಳು ಮತ್ತು ಸಂರಚನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ನಿರ್ಮಿಸಿದ [TypeScript ಪರಿಹಾರದಿಂದ ಇದನ್ನು ಚಲಾಯಿಸಿ](./solution/typescript/README.md).
Inspectorನಲ್ಲಿ ಆಧುನಿಕ ಪ್ರೋಟೋಕಾಲ್ ಯುಗವನ್ನು ಆಯ್ಕೆಮಾಡಿ, ನಂತರ ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ ಅದರ
ಉಪಕರಣಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆಯಿರಿ. ನಿಮ್ಮ npm ರಿಜಿಸ್ಟ್ರಿಯಿಂದ ಆವೃತ್ತಿ 2.18.0 ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ನೋಡಿ
ಅಧಿಕೃತ ಬಿಡುಗಡೆಗೆ ಪರ್ಯಾಯ ವಿಧಾನಕ್ಕಾಗಿ [Inspector ಪಾಠ](../13-mcp-inspector/README.md#installation) ಅನ್ನು
ನೋಡಿ.

ಈ ಹಳೆಯ Inspector 0.8.0 ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ಸಂಪರ್ಕಿತ stdio ಸರ್ವರ್ ಅನ್ನು ತೋರಿಸುತ್ತದೆ:
ಹಸಿರು **ಸಂಪರ್ಕಗೊಂಡಿದೆ** ಸೂಚಕ ಗೋಚರಿಸುತ್ತದೆ. ಇದರ ವಿನ್ಯಾಸ ಮತ್ತು ಟ್ಯಾಬ್‌ಗಳು
Inspector 2.18.0ಗೆ ಉಲ್ಲೇಖವಲ್ಲ.

![ಸಂಪರ್ಕಿತ stdio ಸರ್ವರ್ ಮತ್ತು ಹಸಿರು ಸಂಪರ್ಕಗೊಂಡಿದೆ ಸೂಚಕವನ್ನು ತೋರಿಸುವ Inspector 0.8.0.](../../../../translated_images/kn/connected.73d1e042c24075d3.webp)

## ಸಾಮಾನ್ಯ ಸೆಟಪ್ ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಪರಿಹಾರಗಳು

| ಸಮಸ್ಯೆ | ಸಂಭವನೀಯ ಪರಿಹಾರ |
|-------|-------------------|
| ಸಂಪರ್ಕ ನಿರಾಕರಿಸಲಾಗಿದೆ | ಸರ್ವರ್ ಚಾಲನೆಯಲ್ಲಿದೆಯೇ ಮತ್ತು ಪೋರ್ಟ್ ಸರಿಯಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ |
| ಉಪಕರಣ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ದೋಷಗಳು | ನಿಯತಾಂಕ ಪರಿಶೀಲನೆ ಮತ್ತು ದೋಷ ನಿರ್ವಹಣೆಯನ್ನು ಪರಿಶೀಲಿಸಿ |
| ದೃಢೀಕರಣ ವಿಫಲತೆಗಳು | API ಕೀಗಳು ಮತ್ತು ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ |
| ಸ್ಕೀಮಾ ಪರಿಶೀಲನೆ ದೋಷಗಳು | ನಿಯತಾಂಕಗಳು ವ್ಯಾಖ್ಯಾನಿಸಿದ ಸ್ಕೀಮಾಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ |
| ಸರ್ವರ್ ಪ್ರಾರಂಭವಾಗುತ್ತಿಲ್ಲ | ಪೋರ್ಟ್ ಸಂಘರ್ಷಗಳು ಅಥವಾ ಕಾಣೆಯಾದ ಅವಲಂಬನೆಗಳಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ |
| CORS ದೋಷಗಳು | ಕ್ರಾಸ್-ಒರಿಜಿನ್ ವಿನಂತಿಗಳಿಗಾಗಿ ಸರಿಯಾದ CORS ಹೆಡರ್‌ಗಳನ್ನು ಸಂರಚಿಸಿ |
| ದೃಢೀಕರಣ ಸಮಸ್ಯೆಗಳು | ಟೋಕನ್‌ನ ಮಾನ್ಯತೆ ಮತ್ತು ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ |

## ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿ

ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿಗಾಗಿ, ಕ್ಲೈಂಟ್ ಸರ್ವರ್ ಅನ್ನು ಉಪಪ್ರಕ್ರಿಯೆಯಾಗಿ ಪ್ರಾರಂಭಿಸಿ
ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್ ಮತ್ತು ಔಟ್‌ಪುಟ್ ಮೂಲಕ ಸಂದೇಶಗಳನ್ನು ವಿನಿಮಯ ಮಾಡಿಕೊಳ್ಳಬಹುದು (stdio)ನಲ್ಲಿ. ಈ
[TypeScript ಪರಿಹಾರವು](./solution/typescript/README.md) ಅದನ್ನು ನಿರ್ಮಿಸುವ ವಿಧಾನವನ್ನು ವಿವರಿಸುತ್ತದೆ
ಮತ್ತು ಚಲಾಯಿಸುತ್ತದೆ. ಇದು stdinನಲ್ಲಿ MCP ಸಂದೇಶಗಳಿಗಾಗಿ ಕಾಯುತ್ತದೆ ಮತ್ತು HTTP ಪೋರ್ಟ್ ತೆರೆಯುವುದಿಲ್ಲ;
ಬ್ರೌಸರ್ URL ಬಳಸಿ ಇದಕ್ಕೆ ಸಂಪರ್ಕಿಸಲು ಪ್ರಯತ್ನಿಸಬೇಡಿ.

## ನಿಮ್ಮ ಮೊದಲ MCP ಸರ್ವರ್ ನಿರ್ಮಿಸುವುದು

ನಾವು ಹಿಂದಿನ ಪಾಠದಲ್ಲಿ [ಮೂಲ ಪರಿಕಲ್ಪನೆಗಳನ್ನು](../../01-CoreConcepts/README.md) ಕಲಿತಿದ್ದೇವೆ; ಈಗ ಆ ಜ್ಞಾನವನ್ನು ಕಾರ್ಯರೂಪಕ್ಕೆ ತರುವ ಸಮಯ.

### ಸರ್ವರ್ ಏನು ಮಾಡಬಲ್ಲದು

ಕೋಡ್ ಬರೆಯಲು ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು, ಸರ್ವರ್ ಏನು ಮಾಡಬಲ್ಲದು ಎಂಬುದನ್ನು ನೆನಪಿಸಿಕೊಳ್ಳೋಣ:

ಉದಾಹರಣೆಗೆ, MCP ಸರ್ವರ್ ಹೀಗೆ ಮಾಡಬಲ್ಲದು:

- ಸ್ಥಳೀಯ ಫೈಲ್‌ಗಳು ಮತ್ತು ಡೇಟಾಬೇಸ್‌ಗಳನ್ನು ಪ್ರವೇಶಿಸುವುದು
- ದೂರಸ್ಥ APIಗಳಿಗೆ ಸಂಪರ್ಕಿಸುವುದು
- ಲೆಕ್ಕಾಚಾರಗಳನ್ನು ಮಾಡುವುದು
- ಇತರ ಉಪಕರಣಗಳು ಮತ್ತು ಸೇವೆಗಳೊಂದಿಗೆ ಸಂಯೋಜಿಸುವುದು
- ಸಂವಹನಕ್ಕಾಗಿ ಬಳಕೆದಾರ ಇಂಟರ್‌ಫೇಸ್ ಒದಗಿಸುವುದು

ಸರಿ, ಈಗ ನಾವು ಅದರಿಂದ ಏನು ಮಾಡಿಸಬಹುದು ಎಂದು ತಿಳಿದಿರುವುದರಿಂದ, ಕೋಡಿಂಗ್ ಪ್ರಾರಂಭಿಸೋಣ.

## ಅಭ್ಯಾಸ: ಸರ್ವರ್ ರಚಿಸುವುದು

ಒಂದು ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ, ಪ್ರತಿಯೊಂದು ಹಂತದಲ್ಲೂ ಅದರ ವಿಭಾಗವನ್ನು ಅನುಸರಿಸಿ. ಸರ್ವರ್ ರಚಿಸಲು:

- MCP SDK ಸ್ಥಾಪಿಸಿ.
- ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಿ ಮತ್ತು ಅದರ ರಚನೆಯನ್ನು ಹೊಂದಿಸಿ.
- ಸರ್ವರ್ ಕೋಡ್ ಬರೆಯಿರಿ.
- ಸರ್ವರ್ ಅನ್ನು ಪರೀಕ್ಷಿಸಿ.

### -1- ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಿ

#### TypeScript

ರೆಪೊಸಿಟರಿಗೆ ಸೇರಿಸಿರುವ [TypeScript ಪರಿಹಾರವನ್ನು](solution/typescript/README.md)ಬಳಸಿ, ಅಥವಾ ಹೊಸ ES module ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಿ:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Javaಗಾಗಿ, Spring Boot ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಿ:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

zip ಫೈಲ್ ಅನ್ನು ಹೊರತೆಗೆಯಿರಿ:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

ಕೆಳಗಿನ ಸಂಪೂರ್ಣ ಸಂರಚನೆಯನ್ನು ನಿಮ್ಮ *pom.xml* ಫೈಲ್‌ಗೆ ಸೇರಿಸಿ:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>2.1.0</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

ರೆಪೊಸಿಟರಿಗೆ ಸೇರಿಸಿರುವ ಮಾದರಿಯು Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 ಮತ್ತು Java 25 ಅನ್ನು ಬಳಸುತ್ತದೆ. snapshot ಅಥವಾ milestone ರೆಪೊಸಿಟರಿಗಳ ಅಗತ್ಯವಿಲ್ಲ.

ಸ್ವಯಂ-ಒಳಗೊಂಡಿರುವ ಆಧುನಿಕ ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಆಯ್ಕೆಮಾಡಿ; ಇದು ಇಲ್ಲಿ ಸರ್ವ್ ಆಗುತ್ತದೆ `/mcp`; ಇದನ್ನು
*src/main/resources/application.properties*. ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ನ
ಡೀಫಾಲ್ಟ್ ಅನ್ನು ನಂಬಬೇಡಿ ಅಥವಾ ಹಳೆಯ ಸೆಷನ್-ಆಧಾರಿತ Streamable HTTP ಮೋಡ್ ಅನ್ನು ಪರ್ಯಾಯವಾಗಿ ಬಳಸಬೇಡಿ:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

ಸ್ಥಳೀಯ HTTP ಸರ್ವರ್‌ಗಾಗಿ, ರೆಪೊಸಿಟರಿಗೆ ಸೇರಿಸಿರುವ
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
ಅನ್ನು ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನ ಅದೇ ಪ್ಯಾಕೇಜ್ ಮಾರ್ಗಕ್ಕೆ ನಕಲಿಸಿ. ಇದು ಲೂಪ್‌ಬ್ಯಾಕ್ ಪ್ರವೇಶಕ್ಕಾಗಿ Host ಮತ್ತು Origin ಹೆಡರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಈ ಸರ್ವರ್ ಸ್ಥಳೀಯ ಉದಾಹರಣೆಯಾಗಿದೆ; ಸುರಕ್ಷಿತ ದೂರಸ್ಥ
ನಿಯೋಜನೆಗೆ ಇದು ಸೂಕ್ತವಲ್ಲ.
ನಿಯೋಜನೆ.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- ಅವಲಂಬನೆಗಳನ್ನು ಸೇರಿಸಿ

ಈಗ ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಿರುವುದರಿಂದ, ಮುಂದಿನದಾಗಿ ಅವಲಂಬನೆಗಳನ್ನು ಸೇರಿಸೋಣ:

#### TypeScript

Node.js 26.14.0 LTS ಬಳಸಿ. ವಿಭಜಿತ SDK ಅನ್ನು ಸ್ಥಾಪಿಸಿ; ಹಳೆಯ ಏಕಶಿಲಾ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಬೇಡ:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

macOS ಅಥವಾ Linuxನಲ್ಲಿ, ಪರಿಸರವನ್ನು ಇದರಿಂದ ಸಕ್ರಿಯಗೊಳಿಸಿ `source venv/bin/activate`
ಬದಲಿಗೆ.

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- ಪ್ರಾಜೆಕ್ಟ್ ಫೈಲ್‌ಗಳನ್ನು ರಚಿಸಿ

#### TypeScript

ಈ [ಪರಿಹಾರ ಪ್ಯಾಕೇಜ್](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) ಪುನರುತ್ಪಾದಿಸಬಹುದಾದ lockfile ಮತ್ತು build ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿದೆ. ಇದರ `tsconfig.json`ಅನ್ನು ಬಳಸಿ, `src/index.ts`ರಚಿಸಿ ಮತ್ತು ಇದರಿಂದ build ಮಾಡಿ `npm run build`.

#### Python

ನಿಮ್ಮ ಎಡಿಟರ್‌ನಲ್ಲಿ *server.py* ಎಂಬ ಹೆಸರಿನ ಫೈಲ್ ರಚಿಸಿ.

#### .NET

ಅಗತ್ಯವಿರುವ NuGet ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸಿ (ಈ ಪಾಠವು .NET 10 SDK ಅನ್ನು ಬಳಸುತ್ತದೆ):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot ಪ್ರಾಜೆಕ್ಟ್‌ಗಳಿಗಾಗಿ, ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರಚಿಸಲಾಗುತ್ತದೆ.

#### Rust

Rustಗಾಗಿ, *src/main.rs* ನೀವು ಚಲಾಯಿಸಿದಾಗ ಫೈಲ್ ಅನ್ನು ಡೀಫಾಲ್ಟ್ ಆಗಿ ರಚಿಸಲಾಗುತ್ತದೆ `cargo init`. ಫೈಲ್ ತೆರೆಯಿರಿ ಮತ್ತು ಡೀಫಾಲ್ಟ್ ಕೋಡ್ ಅಳಿಸಿ.

### -4- ಸರ್ವರ್ ಕೋಡ್ ರಚಿಸಿ

#### TypeScript

ಆಧುನಿಕ ಸರ್ವರ್ ಮತ್ತು ಸರ್ವಿಂಗ್ ಎಂಟ್ರಿಯನ್ನು ಆಮದುಮಾಡಿ. ನೋಂದಣಿಗಳನ್ನು ಫ್ಯಾಕ್ಟರಿಯಲ್ಲಿ ಇರಿಸಿ; ಸರ್ವಿಂಗ್ ಎಂಟ್ರಿಯು ಡಿಸ್ಕವರಿ, ಪ್ರತಿ ವಿನಂತಿಯ ಮೆಟಾಡೇಟಾ ಮತ್ತು ವೈರ್ ಫಲಿತಾಂಶ ಕ್ಷೇತ್ರಗಳನ್ನು ಸೇರಿಸುತ್ತದೆ.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Javaಗಾಗಿ, ಕೋರ್ ಸರ್ವರ್ ಘಟಕಗಳನ್ನು ರಚಿಸಿ. ಮೊದಲು, ಮುಖ್ಯ ಅಪ್ಲಿಕೇಶನ್ ಕ್ಲಾಸ್ ಅನ್ನು ಬದಲಾಯಿಸಿ:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸೇವೆಯನ್ನು ರಚಿಸಿ *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>ಐಚ್ಛಿಕ Java ಡಯಾಗ್ನೋಸ್ಟಿಕ್ ಘಟಕಗಳು</summary>

ಈ ಸೇರ್ಪಡೆಗಳು ಸರ್ವರ್ ಅನ್ನು ಉತ್ಪಾದನಾ ಬಳಕೆಗೆ
ಸುರಕ್ಷಿತಗೊಳಿಸುವುದಿಲ್ಲ; ದೂರಸ್ಥ ನಿಯೋಜನೆಗೆ ಹೆಚ್ಚುವರಿ ನಿಯಂತ್ರಣಗಳ ಅಗತ್ಯವಿದೆ.

ಆರಂಭಿಕ ಸಂರಚನೆಯನ್ನು ರಚಿಸಿ *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

ಹೆಲ್ತ್ ಕಂಟ್ರೋಲರ್ ರಚಿಸಿ *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

ಎಕ್ಸೆಪ್ಷನ್ ಹ್ಯಾಂಡ್ಲರ್ ರಚಿಸಿ *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

ಕಸ್ಟಮ್ ಬ್ಯಾನರ್ ರಚಿಸಿ *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

ಕೆಳಗಿನ ಕೋಡ್ ಅನ್ನು *src/main.rs* ಫೈಲ್‌ನ ಆರಂಭಕ್ಕೆ ಸೇರಿಸಿ. ಇದು ನಿಮ್ಮ MCP ಸರ್ವರ್‌ಗೆ ಅಗತ್ಯವಾದ ಲೈಬ್ರರಿಗಳು ಮತ್ತು ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಆಮದು ಮಾಡುತ್ತದೆ.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸರ್ವರ್ ಎರಡು ಸಂಖ್ಯೆಗಳನ್ನು ಸೇರಿಸಬಲ್ಲ ಸರಳ ಸರ್ವರ್ ಆಗಿರುತ್ತದೆ. ಕ್ಯಾಲ್ಕುಲೇಟರ್ ವಿನಂತಿಯನ್ನು ಪ್ರತಿನಿಧಿಸಲು ಒಂದು struct ರಚಿಸೋಣ.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

ಮುಂದೆ, ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸರ್ವರ್ ಅನ್ನು ಪ್ರತಿನಿಧಿಸಲು ಒಂದು struct ರಚಿಸಿ. ಈ struct ಉಪಕರಣಗಳನ್ನು ನೋಂದಾಯಿಸಲು ಬಳಸುವ tool router ಅನ್ನು ಹೊಂದಿರುತ್ತದೆ.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

ಈಗ ನಾವು `Calculator` struct ಅನ್ನು ಅಳವಡಿಸಿ ಸರ್ವರ್‌ನ ಹೊಸ ನಿದರ್ಶನವನ್ನು ರಚಿಸಬಹುದು ಮತ್ತು ಸರ್ವರ್‌ನ ಮಾಹಿತಿಯನ್ನು ಒದಗಿಸಲು server handler ಅನ್ನು ಅಳವಡಿಸಬಹುದು.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

ಅಂತಿಮವಾಗಿ, ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಲು main ಕಾರ್ಯವನ್ನು ಅಳವಡಿಸಬೇಕು. ಈ ಕಾರ್ಯವು `Calculator` struct ನ ಒಂದು ನಿದರ್ಶನವನ್ನು ರಚಿಸಿ ಅದನ್ನು ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್/ಔಟ್‌ಪುಟ್ ಮೂಲಕ ಒದಗಿಸುತ್ತದೆ.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

ಸರ್ವರ್ ಈಗ ತನ್ನ ಬಗ್ಗೆ ಮೂಲಭೂತ ಮಾಹಿತಿಯನ್ನು ಒದಗಿಸಲು ಸಿದ್ಧವಾಗಿದೆ. ಮುಂದೆ, ಸಂಕಲನ ಮಾಡಲು ಒಂದು ಉಪಕರಣವನ್ನು ಸೇರಿಸೋಣ.

### -5- ಉಪಕರಣ ಮತ್ತು ಸಂಪನ್ಮೂಲವನ್ನು ಸೇರಿಸುವುದು

ಕೆಳಗಿನ ಕೋಡ್ ಅನ್ನು ಸೇರಿಸುವ ಮೂಲಕ ಉಪಕರಣ ಮತ್ತು ಸಂಪನ್ಮೂಲವನ್ನು ಸೇರಿಸಿ:

#### TypeScript

ಫ್ಯಾಕ್ಟರಿಯ ಒಳಗೆ, ಸಂಪೂರ್ಣ ಸ್ಕೀಮಾ ಮತ್ತು ಸಂಪನ್ಮೂಲ ಟೆಂಪ್ಲೇಟ್ ಹೊಂದಿರುವ ಉಪಕರಣವನ್ನು ನೋಂದಾಯಿಸಿ:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

ಉಪಕರಣದ ಫಲಿತಾಂಶಗಳಲ್ಲಿ `content`; ಸಂಪನ್ಮೂಲದ ಫಲಿತಾಂಶಗಳಲ್ಲಿ `contents`ಇರುತ್ತವೆ. SDK `resultType: "complete"` ಅನ್ನು ವೈರ್ ಗಡಿಯಲ್ಲಿ ಸೇರಿಸುತ್ತದೆ.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

ಮೇಲಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- ಒಂದು ಉಪಕರಣವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿದ್ದೇವೆ `add` ಅದು ನಿಯತಾಂಕಗಳನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ `a` ಮತ್ತು `b`ಎರಡೂ ಪೂರ್ಣಾಂಕಗಳಾಗಿವೆ.
- ಎಂಬ ಹೆಸರಿನ ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿದ್ದೇವೆ `greeting` ಅದು ನಿಯತಾಂಕವನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ `name`.

#### .NET

ಇದನ್ನು ನಿಮ್ಮ Program.cs ಫೈಲ್‌ಗೆ ಸೇರಿಸಿ:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

ಹಿಂದಿನ ಹಂತದಲ್ಲೇ ಉಪಕರಣಗಳನ್ನು ರಚಿಸಲಾಗಿದೆ.

#### Rust

ಒಳಗೆ ಹೊಸ ಉಪಕರಣವನ್ನು ಸೇರಿಸಿ `impl Calculator` ಬ್ಲಾಕ್:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- ಅಂತಿಮ ಕೋಡ್

ಸರ್ವರ್ ಪ್ರಾರಂಭವಾಗಲು ಅಗತ್ಯವಿರುವ ಕೊನೆಯ ಕೋಡ್ ಅನ್ನು ಸೇರಿಸೋಣ:

#### TypeScript

ಹಳೆಯ ಸಂಪರ್ಕವನ್ನು ಕೈಯಾರೆ ಜೋಡಿಸುವ ಬದಲು ಫ್ಯಾಕ್ಟರಿಯನ್ನು ಸರ್ವ್ ಮಾಡಿ. ಪೂರ್ಣಗೊಳಿಸಿ `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

ಕೆಳಗಿನ ವಿಷಯದೊಂದಿಗೆ Program.cs ಫೈಲ್ ರಚಿಸಿ:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

ನಿಮ್ಮ ಸಂಪೂರ್ಣ ಮುಖ್ಯ ಅಪ್ಲಿಕೇಶನ್ ಕ್ಲಾಸ್ ಹೀಗಿರಬೇಕು:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Rust ಸರ್ವರ್‌ನ ಅಂತಿಮ ಕೋಡ್ ಹೀಗಿರಬೇಕು:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- ಸರ್ವರ್ ಅನ್ನು ಪರೀಕ್ಷಿಸಿ

ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಬಳಸಿ ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ:

#### TypeScript

ಕ್ಲೈಂಟ್‌ಗೆ ಸಂಪರ್ಕಿಸುವ ಮೊದಲು ಬಿಲ್ಡ್ ಮಾಡಿ:

```sh
npm run build
```

`npm start` stdin ನಲ್ಲಿ JSON-RPC ಗಾಗಿ ಕಾಯುತ್ತದೆ. ಕ್ಲೈಂಟ್ ಅಥವಾ Inspector ಸಾಮಾನ್ಯವಾಗಿ ಈ ಪ್ರಕ್ರಿಯೆಯನ್ನು ತಾನೇ ಪ್ರಾರಂಭಿಸುತ್ತದೆ.

#### Python

```sh
mcp run server.py
```

ಸರ್ವರ್ stdio ಮೂಲಕ ಕ್ಲೈಂಟ್‌ಗಾಗಿ ಕಾಯುತ್ತದೆ. ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು Ctrl+C ಒತ್ತಿ ಅದನ್ನು ನಿಲ್ಲಿಸಿ
Inspector, ಅದು ತನ್ನದೇ ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ.

#### .NET

ಪ್ರಾಜೆಕ್ಟ್ ಡೈರೆಕ್ಟರಿಯಿಂದ:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

ಸರ್ವರ್ ಅನ್ನು ಫಾರ್ಮ್ಯಾಟ್ ಮಾಡಲು ಮತ್ತು ಚಲಾಯಿಸಲು ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ಬಳಸಿ:

```sh
cargo fmt
cargo run
```

### -8- Inspector ಬಳಸಿ ರನ್ ಮಾಡಿ

Inspector ಒಂದು ಉತ್ತಮ ಸಾಧನವಾಗಿದ್ದು, ಅದು ನಿಮ್ಮ ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ ಅದರೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ; ಹೀಗೆ ಅದು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆಯೇ ಎಂದು ಪರೀಕ್ಷಿಸಬಹುದು. ಅದನ್ನು ಪ್ರಾರಂಭಿಸೋಣ:

> [!NOTE]
> ನಿಮ್ಮ ನಿರ್ದಿಷ್ಟ ರನ್‌ಟೈಮ್‌ನೊಂದಿಗೆ ಸರ್ವರ್ ಅನ್ನು ಚಲಾಯಿಸುವ ಆಜ್ಞೆ ಇರುವುದರಿಂದ, "command" ಕ್ಷೇತ್ರದಲ್ಲಿನ ಮೌಲ್ಯ ಬೇರೆ ರೀತಿಯಲ್ಲಿ ಕಾಣಿಸಬಹುದು/

#### TypeScript

ಆಧುನಿಕ ಡಿಸ್ಕವರಿ ಸಕ್ರಿಯವಾಗಿರುವ Inspector 2.18.0 ಅನ್ನು ರನ್ ಮಾಡಿ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

ಪ್ರೋಟೋಕಾಲ್ ಯುಗವನ್ನು ಆಯ್ಕೆಮಾಡಿ **ಆಧುನಿಕ** Inspector UI ನಲ್ಲಿಯೂ. ಕ್ಲೈಂಟ್ ಇದನ್ನು ನಿಗದಿಪಡಿಸಬೇಕು `2026-07-28`; SDK ಕ್ಲೈಂಟ್‌ನ ಡೀಫಾಲ್ಟ್ ಹಳೆಯದು.

#### Python

ಇರುವ ಡೈರೆಕ್ಟರಿಯಿಂದ `server.py`, ನಿಗದಿತ Inspector ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಚಲಾಯಿಸಲು ಆಜ್ಞೆಗಳು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಲು ಅವಕಾಶ ನೀಡುವ ಉಪಕರಣ ಅಥವಾ IDE ಬಳಸುತ್ತಿದ್ದರೆ, 
ಇದನ್ನು ಹೊಂದಿಸಿ `python` ಕ್ಷೇತ್ರದಲ್ಲಿ ಮತ್ತು `Command` ಇದನ್ನು ಹೊಂದಿಸಿ `server.py` ಹೀಗೆ `Arguments`. ಇದರಿಂದ ಸ್ಕ್ರಿಪ್ಟ್ ಸರಿಯಾಗಿ ರನ್ ಆಗುತ್ತದೆ.

#### .NET

ಪ್ರಾಜೆಕ್ಟ್ ಡೈರೆಕ್ಟರಿಯಿಂದ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

ನಿಮ್ಮ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸರ್ವರ್ ಚಾಲನೆಯಲ್ಲಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಂಡು, ನಂತರ Inspector ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector ವೆಬ್ ಇಂಟರ್‌ಫೇಸ್‌ನಲ್ಲಿ:

1. ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಪ್ರಕಾರವಾಗಿ "Streamable HTTP" ಆಯ್ಕೆಮಾಡಿ
2. URL ಅನ್ನು ಹೀಗೆ ಹೊಂದಿಸಿ: `http://127.0.0.1:8080/mcp`
3. "Connect" ಕ್ಲಿಕ್ ಮಾಡಿ

ಕೆಳಗಿನ ಹಳೆಯ Inspector 0.10.2 ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ಒಂದು ಉಪಕರಣದ ಫಲಿತಾಂಶವನ್ನು ತೋರಿಸುತ್ತದೆ. ಇದು
ಪ್ರಸ್ತುತ Java ಸೆಟಪ್‌ನದ್ದಲ್ಲ, ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಲಾದ HTTP+SSE ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ನದ್ದಾಗಿದೆ.

![ಹಳೆಯ HTTP+SSE ಮೂಲಕ ಭಾಗಾಕಾರದ ಫಲಿತಾಂಶವನ್ನು ತೋರಿಸುವ Inspector 0.10.2.](../../../../translated_images/kn/tool.163d33e3ee307e20.webp)

ಮುಂದೆ, ಸರ್ವರ್‌ನೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಿ.

ಮುಂದಿನ ಎರಡು ಸ್ಕ್ರೀನ್‌ಶಾಟ್‌ಗಳು ವಿಭಿನ್ನ stdio ಸರ್ವರ್‌ನೊಂದಿಗೆ Inspector 0.8.0 ಅನ್ನು ತೋರಿಸುತ್ತವೆ.
ಅವು ಸಂಪರ್ಕದ ಸ್ಥಿತಿಯನ್ನು ಮಾತ್ರ ತೋರಿಸುತ್ತವೆ; Java ಕಾನ್ಫಿಗರೇಶನ್ ಅಥವಾ
ಪ್ರಸ್ತುತ Inspector ವಿನ್ಯಾಸವನ್ನಲ್ಲ.

![ಸಂಪರ್ಕ ಕಡಿತಗೊಂಡ stdio ಸರ್ವರ್ ಮತ್ತು Connect ಬಟನ್ ತೋರಿಸುವ Inspector 0.8.0.](../../../../translated_images/kn/connect.141db0b2bd05f096.webp)

1. ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ. ಕೆಳಗಿನ ಹಳೆಯ ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ಹಸಿರು ಬಣ್ಣದ
   **ಸಂಪರ್ಕಗೊಂಡಿದೆ** ಸೂಚಕವನ್ನು ತೋರಿಸುತ್ತದೆ.

   ![ಸಂಪರ್ಕಗೊಂಡ stdio ಸರ್ವರ್ ಮತ್ತು ಹಸಿರು Connected ಸೂಚಕವನ್ನು ತೋರಿಸುವ Inspector 0.8.0.](../../../../translated_images/kn/connected.73d1e042c24075d3.webp)

1. ಆಯ್ಕೆಮಾಡಿ **ಉಪಕರಣಗಳು**, ಉಪಕರಣಗಳ ಪಟ್ಟಿಯನ್ನು ತೋರಿಸಲು, ಆಯ್ಕೆಮಾಡಿ `add`, ಮತ್ತು ನಿಯತಾಂಕಗಳ ಮೌಲ್ಯಗಳನ್ನು ನಮೂದಿಸಿ.

   ಕೆಳಗಿನ ಹಳೆಯ stdio ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ಒಂದು `add` ಫಲಿತಾಂಶವನ್ನು ತೋರಿಸುತ್ತದೆ:

   ![7 ಮತ್ತು 9 ಸೇರಿಸುವ ಇನ್‌ಪುಟ್‌ಗಳು ಹಾಗೂ 16 ಫಲಿತಾಂಶವನ್ನು ತೋರಿಸುವ Inspector 0.8.0.](../../../../translated_images/kn/ran-tool.a5a6ee878c1369ec.webp)

ಅಭಿನಂದನೆಗಳು, ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್ ಅನ್ನು ರಚಿಸಿ ಚಲಾಯಿಸಿದ್ದೀರಿ!

#### Rust

MCP Inspector CLI ಬಳಸಿ Rust ಸರ್ವರ್ ಅನ್ನು ಚಲಾಯಿಸಲು, ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಬಳಸಿ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### ಅಧಿಕೃತ SDKಗಳು

MCP ಹಲವು ಭಾಷೆಗಳಿಗಾಗಿ ಅಧಿಕೃತ SDKಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft ಜೊತೆಯ ಸಹಯೋಗದಲ್ಲಿ ನಿರ್ವಹಿಸಲಾಗುತ್ತದೆ
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI ಜೊತೆಯ ಸಹಯೋಗದಲ್ಲಿ ನಿರ್ವಹಿಸಲಾಗುತ್ತದೆ
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - ಅಧಿಕೃತ TypeScript ಅನುಷ್ಠಾನ
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - ಅಧಿಕೃತ Python ಅನುಷ್ಠಾನ
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - ಅಧಿಕೃತ Kotlin ಅನುಷ್ಠಾನ
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI ಜೊತೆಯ ಸಹಯೋಗದಲ್ಲಿ ನಿರ್ವಹಿಸಲಾಗುತ್ತದೆ
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - ಅಧಿಕೃತ Rust ಅನುಷ್ಠಾನ

## ಮುಖ್ಯಾಂಶಗಳು

- ಭಾಷೆಗೆ ಅನುಗುಣವಾದ SDKಗಳೊಂದಿಗೆ MCP ಅಭಿವೃದ್ಧಿ ಪರಿಸರವನ್ನು ಹೊಂದಿಸುವುದು ಸರಳವಾಗಿದೆ
- MCP ಸರ್ವರ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವಾಗ ಸ್ಪಷ್ಟ ಸ್ಕೀಮಾಗಳೊಂದಿಗೆ ಉಪಕರಣಗಳನ್ನು ರಚಿಸಿ ನೋಂದಾಯಿಸಬೇಕು
- ವಿಶ್ವಾಸಾರ್ಹ MCP ಅನುಷ್ಠಾನಗಳಿಗೆ ಪರೀಕ್ಷೆ ಮತ್ತು ಡೀಬಗ್ ಮಾಡುವುದು ಅತ್ಯಗತ್ಯ

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಕ್ಲೈಂಟ್ ಸರ್ವರ್‌ನ ಉಪಕರಣವನ್ನು ಕರೆ ಮಾಡಿದಾಗ ಏನಾಗುತ್ತದೆ? ಸರ್ವರ್ ಆ ಉಪಕರಣದ
ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಚಲಾಯಿಸಿ ಅದರ ಫಲಿತಾಂಶವನ್ನು ಕ್ಲೈಂಟ್‌ಗೆ ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಸುರಕ್ಷಿತ ಹ್ಯಾಂಡ್ಲರ್ ತನ್ನ
ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಮೌಲ್ಯೀಕರಿಸಬೇಕು.

## ಮಾದರಿಗಳು

- [Java ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/java/calculator/README.md)
- [.NET ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/javascript/README.md)
- [TypeScript ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/typescript/README.md)
- [Python ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/python)
- [Rust ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/rust)

## ಕಾರ್ಯಯೋಜನೆ

ನಿಮಗೆ ಇಷ್ಟವಾದ ಉಪಕರಣದೊಂದಿಗೆ ಸರಳ MCP ಸರ್ವರ್ ರಚಿಸಿ:

1. ನಿಮಗೆ ಇಷ್ಟವಾದ ಭಾಷೆಯಲ್ಲಿ ಉಪಕರಣವನ್ನು ಅಳವಡಿಸಿ (.NET, Java, Python, TypeScript, ಅಥವಾ Rust).
2. ಇನ್‌ಪುಟ್ ನಿಯತಾಂಕಗಳು ಮತ್ತು ಹಿಂತಿರುಗಿಸುವ ಮೌಲ್ಯಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ.
3. ಸರ್ವರ್ ನಿರೀಕ್ಷಿತ ರೀತಿಯಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಲು Inspector ಉಪಕರಣವನ್ನು ರನ್ ಮಾಡಿ.
4. ವಿವಿಧ ಇನ್‌ಪುಟ್‌ಗಳೊಂದಿಗೆ ಅನುಷ್ಠಾನವನ್ನು ಪರೀಕ್ಷಿಸಿ.

## ಪರಿಹಾರ

[ಪರಿಹಾರ](./solution/README.md)

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- [Azure ನಲ್ಲಿ Model Context Protocol ಬಳಸಿ ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಿ](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## ಮುಂದೇನು

ಮುಂದೆ: [MCP ಕ್ಲೈಂಟ್‌ಗಳೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸುವುದು](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# ಪರೀಕ್ಷೆ ಮತ್ತು ಡೀಬಗ್ಗಿಂಗ್

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಮಧ್ಯಂತರ. **ಯೋಜಿತ ಸಮಯ:** ಸೆಟಪ್ ಹೊರತುಪಡಿಸಿ 45–90 ನಿಮಿಷಗಳು.
**ಪೂರ್ವಾಪೇಕ್ಷೆ:** [Inspector](../13-mcp-inspector/README.md) ಮತ್ತು ಭದ್ರತಾ
ವಿವರಿಸಿರುವ ಹಂತ [ಕಲಿಕಾ ಹಾದಿಯಲ್ಲಿ](../README.md#your-learning-path).

**ಪ್ರಯಾಣ:**
[ಹಿಂದಿನದು: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[ಮುಂದಿನದು: ನಿಯೋಜನೆ](../09-deployment/README.md).

ನಿಮ್ಮ MCP ಸರ್ವರ್ ಅನ್ನು ಪರೀಕ್ಷಿಸುವ ಮೊದಲು, ಡೀಬಗ್ಗಿಂಗ್‌ಗಾಗಿ ಲಭ್ಯವಿರುವ ಸಾಧನಗಳು ಮತ್ತು ಉತ್ತಮ ಅಭ್ಯಾಸಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು ಮುಖ್ಯ. ಪರಿಣಾಮಕಾರಿ ಪರೀಕ್ಷೆಯು ನಿಮ್ಮ ಸರ್ವರ್ ನಿರೀಕ್ಷೆಯಂತೆ ವರ್ತಿಸುತ್ತಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸುತ್ತದೆ ಮತ್ತು ಸಮಸ್ಯೆಗಳನ್ನು ತ್ವರಿತವಾಗಿ ಗುರುತಿಸಿ ಪರಿಹರಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ. ನಿಮ್ಮ MCP ಅನುಷ್ಠಾನವನ್ನು ಮೌಲ್ಯೀಕರಿಸಲು ಶಿಫಾರಸು ಮಾಡಲಾದ ವಿಧಾನಗಳನ್ನು ಮುಂದಿನ ವಿಭಾಗವು ವಿವರಿಸುತ್ತದೆ.

## ಅವಲೋಕನ

ಸರಿಯಾದ ಪರೀಕ್ಷಾ ವಿಧಾನ ಮತ್ತು ಅತ್ಯಂತ ಪರಿಣಾಮಕಾರಿ ಪರೀಕ್ಷಾ ಸಾಧನವನ್ನು ಹೇಗೆ ಆಯ್ಕೆ ಮಾಡುವುದು ಎಂಬುದನ್ನು ಈ ಪಾಠ ಒಳಗೊಂಡಿದೆ.

ಪಿನ್ ಮಾಡಲಾದ ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಗೇಟ್ [ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಪಿನ್ ಮಾಡಿದ ಗೇಟ್](../../.github/conformance/README.md) ಈಗ ಪರೀಕ್ಷಿಸುತ್ತದೆ
ಎರಡೂ ಪಾತ್ರಗಳನ್ನು: ಸರ್ವರ್‌ಗಾಗಿ 37 ಅಗತ್ಯ ಸನ್ನಿವೇಶಗಳು ಮತ್ತು Python SDK ಕ್ಲೈಂಟ್‌ಗಾಗಿ 32 ಅಗತ್ಯ ಸನ್ನಿವೇಶಗಳು
ನಕಾರಾತ್ಮಕ ನಿಯಂತ್ರಣಗಳು ಮತ್ತು ಉಳಿಸಿಕೊಂಡಿರುವ ವೈರ್ ಸಾಕ್ಷ್ಯಗಳೊಂದಿಗೆ. ಬೇಸ್‌ಲೈನ್‌ಗೆ ಹೊಂದಿಕೊಂಡು ಯಶಸ್ವಿಯಾದ
ಸರ್ವರ್ ಜಾಬ್ ತನ್ನಲ್ಲಿ ತಿಳಿದಿರುವ ವೈಫಲ್ಯಗಳನ್ನು ಇನ್ನೂ ವರದಿ ಮಾಡುತ್ತದೆ; ಅದು ಸ್ವಚ್ಛವಾದ
ಅನುಸರಣೆ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಉತ್ತೀರ್ಣವಾದ ಫಲಿತಾಂಶವಲ್ಲ. ಕ್ಲೈಂಟ್ ಗೇಟ್‌ಗೆ ವೈಫಲ್ಯ ಬೇಸ್‌ಲೈನ್ ಇಲ್ಲ; ಮತ್ತು ಅದರ ದಾಖಲಿತ
ಪಾರಂಪರಿಕ-ಮಾಕ್ ವಿನಾಯಿತಿಯು ಜುಲೈ ತಿಂಗಳ ವೈರ್ ಸಾಕ್ಷ್ಯವಲ್ಲ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಪಾಠದ ಕೊನೆಯಲ್ಲಿ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- ಪರೀಕ್ಷೆಯ ವಿವಿಧ ವಿಧಾನಗಳನ್ನು ವಿವರಿಸಿ.
- ನಿಮ್ಮ ಕೋಡ್ ಅನ್ನು ಪರಿಣಾಮಕಾರಿಯಾಗಿ ಪರೀಕ್ಷಿಸಲು ವಿಭಿನ್ನ ಸಾಧನಗಳನ್ನು ಬಳಸಿ.


## MCP ಸರ್ವರ್‌ಗಳ ಪರೀಕ್ಷೆ

ನಿಮ್ಮ ಸರ್ವರ್‌ಗಳನ್ನು ಪರೀಕ್ಷಿಸಲು ಮತ್ತು ಡೀಬಗ್ ಮಾಡಲು MCP ಸಾಧನಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ:

- **MCP Inspector**: CLI ಸಾಧನವಾಗಿಯೂ ದೃಶ್ಯ ಸಾಧನವಾಗಿಯೂ ಚಲಾಯಿಸಬಹುದಾದ ಆಜ್ಞಾ ಸಾಲಿನ ಸಾಧನ.
- **ಕೈಯಾರೆ ಪರೀಕ್ಷೆ**: ವೆಬ್ ವಿನಂತಿಗಳನ್ನು ಮಾಡಲು curl‌ನಂತಹ ಸಾಧನವನ್ನು ಬಳಸಬಹುದು; ಆದರೆ HTTP ಚಲಾಯಿಸಬಲ್ಲ ಯಾವುದೇ ಸಾಧನ ಸಾಕು.
- **ಯುನಿಟ್ ಪರೀಕ್ಷೆ**: ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಎರಡರ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಪರೀಕ್ಷಿಸಲು ನಿಮ್ಮ ಆಯ್ಕೆಯ ಪರೀಕ್ಷಾ ಫ್ರೇಮ್‌ವರ್ಕ್ ಅನ್ನು ಬಳಸಬಹುದು.

### MCP Inspector ಬಳಸುವುದು

Inspector ಅನ್ನು Node.js ಬಳಸಿ ನಿರ್ಮಿಸಲಾಗಿದೆ. `npx` ಆಜ್ಞೆಯು ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಬಹುದು
ಅದು ಈಗಾಗಲೇ ಸ್ಥಳೀಯವಾಗಿ ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ; npm ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಕ್ಯಾಶ್ ಮಾಡಬಹುದು.

ಈ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ಇವುಗಳಿಗೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ:

- **ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಿ**: ಲಭ್ಯವಿರುವ ಸಂಪನ್ಮೂಲಗಳು, ಸಾಧನಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಹಚ್ಚಿ
- **ಸಾಧನದ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ**: ವಿಭಿನ್ನ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಪ್ರಯತ್ನಿಸಿ ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ನೈಜ ಸಮಯದಲ್ಲಿ ನೋಡಿ
- **ಸರ್ವರ್‌ನ ಮೆಟಾಡೇಟಾವನ್ನು ವೀಕ್ಷಿಸಿ**: ಸರ್ವರ್ ಮಾಹಿತಿ, ಸ್ಕೀಮಾಗಳು ಮತ್ತು ಸಂರಚನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ

ಇದನ್ನು ನಿರ್ಮಿಸಿ [TypeScript‌ನ ಮೊದಲ ಸರ್ವರ್](../01-first-server/solution/typescript/README.md)
ಮತ್ತು ಅದರ ಡೈರೆಕ್ಟರಿಯಿಂದ ಈ ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ಈ ಆಜ್ಞೆಯು Inspector ಮತ್ತು ಆಯ್ಕೆ ಮಾಡಿದ ಸ್ಥಳೀಯ ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ. ತೋರಿಸಲಾದ
ಲಿಂಕ್ ಮೂಲಕ ವೆಬ್ ಇಂಟರ್‌ಫೇಸ್‌ಗೆ ಹೋಗಿ, ಆಧುನಿಕ ಪ್ರೋಟೋಕಾಲ್ ಯುಗವನ್ನು ಆಯ್ಕೆ ಮಾಡಿ,
ಸರ್ವರ್‌ನ ಸಾಧನಗಳು, ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಲು ಸಂಪರ್ಕ ಸಾಧಿಸಿ.

ಕೆಳಗಿನ ಚಿತ್ರವು ಸ್ಥಳೀಯ ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸುವ ಮೊದಲು ಇರುವ Inspector 0.10.2 ಅನ್ನು ತೋರಿಸುತ್ತದೆ;
ಪ್ರಸ್ತುತ ಇಂಟರ್‌ಫೇಸ್ ಭಿನ್ನವಾಗಿರಬಹುದು.

![ಸಂಪರ್ಕ ಕಡಿತಗೊಂಡ Node stdio ಸರ್ವರ್ ತೋರಿಸುವ ಹಿಂದಿನ Inspector.](../../../../translated_images/kn/connect.141db0b2bd05f096.webp)

ಈ ಸಾಧನವನ್ನು CLI ಮೋಡ್‌ನಲ್ಲಿಯೂ ಚಲಾಯಿಸಬಹುದು; ಆ ಸಂದರ್ಭದಲ್ಲಿ ನೀವು `--cli` ಗುಣಲಕ್ಷಣವನ್ನು ಸೇರಿಸುತ್ತೀರಿ. ಸರ್ವರ್‌ನಲ್ಲಿರುವ ಎಲ್ಲಾ ಸಾಧನಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವ "CLI" ಮೋಡ್‌ನಲ್ಲಿ ಸಾಧನವನ್ನು ಚಲಾಯಿಸುವ ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

ನಿಮ್ಮ npm ರಿಜಿಸ್ಟ್ರಿಗೆ Inspector 2.18.0 ಸಿಗದಿದ್ದರೆ,
[ಮೂಲದಿಂದ ನಿರ್ಮಿಸುವ ಸೂಚನೆಗಳನ್ನು](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI-ಮಾತ್ರದ ಪರ್ಯಾಯವಾಗಿ ಬಳಸಿ.

### ಕೈಯಾರೆ ಪರೀಕ್ಷೆ

ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪರೀಕ್ಷಿಸಲು Inspector ಸಾಧನವನ್ನು ಚಲಾಯಿಸುವುದರ ಜೊತೆಗೆ, curl‌ನಂತಹ HTTP ಬಳಸಬಲ್ಲ ಕ್ಲೈಂಟ್ ಅನ್ನು ಚಲಾಯಿಸುವುದು ಮತ್ತೊಂದು ಸಮಾನ ವಿಧಾನವಾಗಿದೆ.

ಆಧುನಿಕ HTTP ವಿನಂತಿಗಳು ಸ್ವತಂತ್ರವಾಗಿರುತ್ತವೆ. ಯಾವುದೇ ಪ್ರಾರಂಭಿಕ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅಥವಾ
ಪ್ರೋಟೋಕಾಲ್ ಸೆಷನ್ ID ಇರುವುದಿಲ್ಲ. ಈ [ಮೂಲಭೂತ ದೃಢೀಕೃತ TypeScript ಸರ್ವರ್ ಅನ್ನು](../11-simple-auth/code/basic/typescript/README.md)
ಇಲ್ಲಿ `http://127.0.0.1:8000/mcp`ಚಲಾಯಿಸಿ; `MCP_TOKEN` ಸ್ಥಳೀಯವಾಗಿ ರಚಿಸಿದ
ರಹಸ್ಯವನ್ನು ಎರಡೂ ಶೆಲ್‌ಗಳಲ್ಲಿ ಹೊಂದಿಸಿ. ಕೆಳಗಿನ Bash ಉದಾಹರಣೆಯಲ್ಲಿ curl ಬಳಸಲಾಗಿದೆ; PowerShell‌ನಲ್ಲಿ,
ಬಳಸಿ `curl.exe` ಮತ್ತು ಅದಕ್ಕೆ ಹೊಂದುವ ಪರಿಸರ-ಚರ ಸಿಂಟ್ಯಾಕ್ಸ್ ಬಳಸಿ.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

ಯಶಸ್ವಿ ವೈರ್ ಫಲಿತಾಂಶಗಳಲ್ಲಿ `resultType: "complete"`ಇರುತ್ತದೆ. ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು ಪಟ್ಟಿಗಳಲ್ಲಿ
ಇಂತಹ ಕ್ಯಾಶ್ ಮೆಟಾಡೇಟಾವೂ ಇರುತ್ತದೆ `ttlMs` ಮತ್ತು `cacheScope`ಇರುತ್ತದೆ. Inspector ಮತ್ತು SDK
ಅನುಕೂಲಕರ ವಿಧಾನಗಳು ಈ ಫೀಲ್ಡ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕಬಹುದು: ವೈರ್ ಒಪ್ಪಂದವನ್ನು ಮೌಲ್ಯೀಕರಿಸುವಾಗ
ಕಚ್ಚಾ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಬೆಂಬಲಿಸದ ಪರಿಷ್ಕರಣೆಗಳು ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ
`-32022`. ರುಜುವಾತುಗಳು ಇಲ್ಲದಿದ್ದರೆ HTTP 401 ಹಿಂತಿರುಗುತ್ತದೆ; ತಿರಸ್ಕರಿಸಲಾದ Hosts ಮತ್ತು Origins
403 ಹಿಂತಿರುಗಿಸುತ್ತವೆ. ಈ ಮಾದರಿಯು ಸ್ವತಂತ್ರ GET ಸ್ಟ್ರೀಮ್ ಅನ್ನು ಒದಗಿಸುವುದಿಲ್ಲ.

ಇದನ್ನು ಬಳಸಿ [ಸ್ವಯಂಚಾಲಿತ JS/TS ಪ್ರೋಟೋಕಾಲ್ ಸೂಟ್](../tests/javascript/README.md) ಈ ಒಪ್ಪಂದಗಳನ್ನು
ಕ್ಲೌಡ್ ರುಜುವಾತುಗಳಿಲ್ಲದೆ ಪುನರುತ್ಪಾದನೀಯವಾಗಿ ಪರಿಶೀಲಿಸಲು.

### ಯುನಿಟ್ ಪರೀಕ್ಷೆ

ನಿಮ್ಮ ಸಾಧನಗಳು ಮತ್ತು ಸಂಪನ್ಮೂಲಗಳು ನಿರೀಕ್ಷೆಯಂತೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಲು ಅವುಗಳಿಗೆ ಯುನಿಟ್ ಪರೀಕ್ಷೆಗಳನ್ನು ರಚಿಸಿ. ಪರೀಕ್ಷಾ ಕೋಡ್‌ನ ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ.
ಇದನ್ನು ಸ್ಥಾಪಿಸಿ [ಹಂಚಿಕೊಂಡ Python ಪರೀಕ್ಷಾ ಅವಶ್ಯಕತೆಗಳು](../tests/python/README.md),
ಈ ಉದಾಹರಣೆಯನ್ನು ಹೀಗೆ ಉಳಿಸಿ `test_example.py`, ಮತ್ತು ಅದೇ ಪರಿಸರದಲ್ಲಿ ಚಲಾಯಿಸಿ:

```sh
python -m pytest -q test_example.py
```

ಯಶಸ್ವಿ ಚಲಾವಣೆಯು ಒಂದು ಪರೀಕ್ಷೆಯನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

ಮೇಲಿನ ಕೋಡ್ ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಮಾಡುತ್ತದೆ:

- pytest ಫ್ರೇಮ್‌ವರ್ಕ್ ಬಳಸುತ್ತದೆ; ಇದು ಕಾರ್ಯಗಳಂತೆ ಪರೀಕ್ಷೆಗಳನ್ನು ರಚಿಸಲು ಮತ್ತು assert ಹೇಳಿಕೆಗಳನ್ನು ಬಳಸಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ.
- ಒಂದು MCP ಸರ್ವರ್ ಅನ್ನು ರಚಿಸುತ್ತದೆ; ಅದರಲ್ಲಿ `add` ಸಾಧನವಿದೆ.
- ಇದನ್ನು ಬಳಸುತ್ತದೆ `assert` ಕೆಲವು ಷರತ್ತುಗಳು ಪೂರೈಸಲ್ಪಟ್ಟಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸುವ ಹೇಳಿಕೆ.

ಹೆಚ್ಚಿನ ಉದಾಹರಣೆಗಳಿಗಾಗಿ, ನೋಡಿ [Python SDK ಪಟ್ಟಿಮಾಡುವ-ವಿಧಾನಗಳ ಪರೀಕ್ಷೆಗಳು](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

ಮೇಲಿನ ಫೈಲ್ ಬಳಸಿ, ಸಾಮರ್ಥ್ಯಗಳು ನಿರೀಕ್ಷೆಯಂತೆ ರಚನೆಯಾಗುತ್ತಿವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಲು ನಿಮ್ಮದೇ ಸರ್ವರ್ ಅನ್ನು ಪರೀಕ್ಷಿಸಬಹುದು.

ಎಲ್ಲಾ ಪ್ರಮುಖ SDKಗಳಲ್ಲೂ ಇದೇ ರೀತಿಯ ಪರೀಕ್ಷಾ ವಿಭಾಗಗಳಿವೆ; ಆದ್ದರಿಂದ ನಿಮ್ಮ ಆಯ್ಕೆಯ ರನ್‌ಟೈಮ್‌ಗೆ ಅನುಗುಣವಾಗಿ ಅವನ್ನು ಹೊಂದಿಸಬಹುದು.

### ಮೂರು ಸಾಧನಗಳು, ಮೂರು ಪ್ರಶ್ನೆಗಳು

ಒಂದು ಸಾಧನದಲ್ಲಿ ಹಸಿರು ಫಲಿತಾಂಶ ಬಂದರೆ, ಅದು ಮತ್ತೊಂದು ಸಾಧನದ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸುವುದಿಲ್ಲ:

| ಸಾಕ್ಷ್ಯ | ಅದು ಉತ್ತರಿಸುವ ಪ್ರಶ್ನೆ | ಅದು ಸಾಬೀತುಪಡಿಸದ ಸಂಗತಿ |
| --- | --- | --- |
| Inspector 2.18.0 ನಲ್ಲಿನ ಯಶಸ್ವಿ ಕರೆ | ಈ ಕ್ಲೈಂಟ್ ಈ ಸರ್ವರ್ ಅನ್ನು ತಲುಪಿ ಒಮ್ಮೆ ಫಲಿತಾಂಶ ಪಡೆಯಬಹುದೇ? | ಯಾವ ಪ್ರೋಟೋಕಾಲ್ ಪರಿಷ್ಕರಣೆ ಚಲಿಸಿತು, ಅಥವಾ ಅಮಾನ್ಯ ಇನ್‌ಪುಟ್ ಅನ್ನು ಸರ್ವರ್ ಹೇಗೆ ನಿರ್ವಹಿಸುತ್ತದೆ |
| ಪ್ಯಾಕೇಜ್ ಮರುಸ್ಥಾಪನೆ | ಪಿನ್ ಮಾಡಿದ SDK ಆವೃತ್ತಿ ಸ್ಥಾಪನೆಯಾಯಿತೇ? | ಕೋಡ್ ಆಧುನಿಕ API ಅನ್ನು ಬಳಸುತ್ತದೆ ಅಥವಾ ಹೊಂದಾಣಿಕೆ ಸಾಧಿಸುತ್ತದೆ ಎಂಬುದನ್ನು `2026-07-28` |
| ಯಶಸ್ವಿ ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಅನುಸರಣೆ ಸನ್ನಿವೇಶ | ಸರ್ವರ್ ನಿರ್ದಿಷ್ಟಪಡಿಸಿದ ಒಂದು spec ಅವಶ್ಯಕತೆಯನ್ನು ಪೂರೈಸುತ್ತದೆಯೇ? | ನಿಮ್ಮ ಸಾಧನಗಳು ಸರಿಯಾಗಿವೆ ಅಥವಾ ನೀವು ಚಲಾಯಿಸದ ಸನ್ನಿವೇಶಗಳು ಉತ್ತೀರ್ಣವಾಗುತ್ತವೆ ಎಂಬುದನ್ನು |

ಈ ರೆಪೊಸಿಟರಿಯು CI ನಲ್ಲಿ ಪಿನ್ ಮಾಡಿದ ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಅನುಸರಣೆ ಗೇಟ್ ಅನ್ನು ಚಲಾಯಿಸುತ್ತದೆ. ಈ
[ಅನುಸರಣೆ ಗೇಟ್ ಮಾರ್ಗದರ್ಶಿ](../../.github/conformance/README.md) ನಿಖರವಾದ
ಪ್ಯಾಕೇಜ್ ಆವೃತ್ತಿ, ಕಮಿಟ್ ಮತ್ತು ಸನ್ನಿವೇಶಗಳನ್ನು ಹೆಸರಿಸುತ್ತದೆ; ಜೊತೆಗೆ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ದೋಷಪೂರಿತವಾದ
ಸರ್ವರ್ ಅನ್ನು ಒಳಗೊಂಡಿದೆ; ಅದರಿಂದ ಜಾಬ್ ವಿಫಲವಾಗಲೇಬೇಕು. ನಿಮ್ಮದೇ CI ಗಾಗಿ ಇದನ್ನು ಮಾದರಿಯಾಗಿ ಬಳಸಿ:
ಸೂಟ್ ಅನ್ನು ಪಿನ್ ಮಾಡಿ, ಯಾವ ಸನ್ನಿವೇಶಗಳು ಚಲಿಸಿದವು ಎಂಬುದನ್ನು ದಾಖಲಿಸಿ, ಒಂದು ನಕಾರಾತ್ಮಕ ಫಿಕ್ಚರ್ ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಅಮಾನ್ಯ ಸಾಧನ ವಾದವನ್ನು ಏಕೆ ಪರೀಕ್ಷಿಸಬೇಕು? ಅಮಾನ್ಯ ಇನ್‌ಪುಟ್ ಅನ್ನು ಯಶಸ್ವಿ ಫಲಿತಾಂಶವೆಂದು ತಪ್ಪಾಗಿ ಪರಿಗಣಿಸುವ ಬದಲು ಅದು
ದೋಷವನ್ನು ಉಂಟುಮಾಡುತ್ತದೆಯೇ ಎಂದು ಇದು ಪರಿಶೀಲಿಸುತ್ತದೆ.

## ಸಾರಾಂಶ

ಸಂವಾದಾತ್ಮಕವಾಗಿ ಅನ್ವೇಷಿಸಲು Inspector, ವೈರ್ ವಿವರಗಳಿಗಾಗಿ ಕಚ್ಚಾ HTTP ಮತ್ತು ಪುನರಾವರ್ತಿಸಬಹುದಾದ ಪರಿಶೀಲನೆಗಳಿಗಾಗಿ
ಸ್ವಯಂಚಾಲಿತ ಪರೀಕ್ಷೆಗಳನ್ನು ಬಳಸಿ.

## ಮಾದರಿಗಳು 

- [Java ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/java/calculator/README.md)
- [.NET ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/csharp/README.md)
- [JavaScript ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/javascript/README.md)
- [TypeScript ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/typescript/README.md)
- [Python ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/python/README.md)

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## ಮುಂದೇನು

- ಮುಂದಿನದು: [ನಿಯೋಜನೆ](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
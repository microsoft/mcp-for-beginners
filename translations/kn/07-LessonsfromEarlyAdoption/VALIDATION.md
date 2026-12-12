# ಮಾಡ್ಯೂಲ್ 07 ಪರಿಶೀಲನಾ ಸಾಕ್ಷ್ಯ

**ಪರಿಶೀಲಿಸಲಾಗಿದೆ:** 2026-12-03. **ವ್ಯಾಪ್ತಿ:** ಇಂಗ್ಲಿಷ್ ಮೂಲ ಮತ್ತು ಹೊಸ ಸ್ಥಳೀಯ Python
ಮಾದರಿಯನ್ನು `07-LessonsfromEarlyAdoption` ಮಾತ್ರ. ಈ ದಾಖಲೆ
ಇತರ ಮಾಡ್ಯೂಲ್‌ಗಳು, ಅನುವಾದಿತ ಪ್ರತಿಗಳು, ಬಾಹ್ಯ ಸರ್ವರ್‌ಗಳು ಅಥವಾ ಉತ್ಪಾದನಾ ನಿಯೋಜನೆಗಳನ್ನು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ.

## ಫಲಿತಾಂಶ

ಬದಲಿ Python ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಅಧಿಕೃತ
`mcp==2.3.0` ಪ್ಯಾಕೇಜ್ ವಿರುದ್ಧ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ. **ಒಂಬತ್ತು ಏಕೀಕರಣ ಪರೀಕ್ಷೆಗಳು ಯಶಸ್ವಿಯಾದವು** ಮರುಸ್ಥಾಪಿಸಿದ ನಂತರ
ಹೊಸ ಪರಿಸರಕ್ಕೆ ಪಿನ್ ಮಾಡಲಾದ ನೇರ ಅವಲಂಬನೆಗಳನ್ನು. ಅವು ನೈಜ
stdio ಉಪಪ್ರಕ್ರಿಯೆಗಳು ಮತ್ತು ಕಚ್ಚಾ ಆಧುನಿಕ ವಿನಂತಿಗಳನ್ನು ಪರೀಕ್ಷಿಸುತ್ತವೆ; ನಕಲಿ SDK ಅನ್ನು ಅಲ್ಲ.

ಮೂರು ವ್ಯವಹಾರ ಸನ್ನಿವೇಶಗಳು ಉದಾಹರಣಾರ್ಥವಾಗಿವೆ. ಹಿಂದೆ ಹೇಳಲಾದ ಗ್ರಾಹಕರ
ಫಲಿತಾಂಶಗಳು ಮತ್ತು ಅನುಸರಣೆ ಭರವಸೆಗಳಿಗೆ ಲೇಖನಗಳಲ್ಲಿ ಸಾಕ್ಷ್ಯ ಇರಲಿಲ್ಲ; ಅವುಗಳನ್ನು
ತೆಗೆದುಹಾಕಲಾಗಿದೆ. ನೈಜ ಗ್ರಾಹಕ ಫಲಿತಾಂಶಗಳು ಇನ್ನೂ **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ**.

## ಆವಿಷ್ಕಾರಗಳು ಮತ್ತು ಬದಲಾವಣೆಗಳಿಗೆ ಸಾಕ್ಷ್ಯ

ಕೆಳಗಿನ ಮೂಲ-ಲೇಖನದ ಲಿಂಕ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿದ ಮೂಲ ಆವೃತ್ತಿಗೆ ಪಿನ್ ಮಾಡಲಾಗಿದೆ,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`ಬದಲಾಗುತ್ತಲೇ ಇರುವ ಶಾಖೆಗೆ ಅಲ್ಲ.

| ಆವಿಷ್ಕಾರ | ಮೂಲ ಸಾಕ್ಷ್ಯ | ಪರಿಹಾರ ಮತ್ತು ಸಾಕ್ಷ್ಯ |
| --- | --- | --- |
| 07-01: ಮೂಲವಿಲ್ಲದ ಅಳವಡಿಕೆದಾರರು ಮತ್ತು ಸಂಖ್ಯಾತ್ಮಕ ಫಲಿತಾಂಶಗಳು | [ಬೆಂಬಲದ ಫಲಿತಾಂಶ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) ವೆಚ್ಚದಲ್ಲಿ 30% ಇಳಿಕೆ ಮತ್ತು ಸ್ಥಿರತೆಯಲ್ಲಿ 45% ಸುಧಾರಣೆ ಎಂದು ಹೇಳುತ್ತದೆ; [ಹಣಕಾಸಿನ ಫಲಿತಾಂಶ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) ನಿಯೋಜನೆಗಳು 40% ವೇಗವಾಗಿವೆ ಎಂದು ಹೇಳುತ್ತದೆ. ಈ ಅಂಕಿಗಳ ಜೊತೆಗೆ ಯಾವುದೇ ಅಧ್ಯಯನ, ಗ್ರಾಹಕರ ಉಲ್ಲೇಖ, ಡೇಟಾಸೆಟ್ ಅಥವಾ ಅಳತೆಯ ವಿಧಾನ ನೀಡಲಾಗಿಲ್ಲ. | **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ**, ಅಳತೆ ಮಾಡಿದ ಫಲಿತಾಂಶಗಳಲ್ಲ. [README.md](README.md) ಈಗ ಕಲ್ಪಿತ ಸನ್ನಿವೇಶಗಳನ್ನು ಗುರುತಿಸುತ್ತದೆ, ಅವುಗಳ ಕ್ಷೇತ್ರಸಂಬಂಧಿ ಪಾಠಗಳನ್ನು ಉಳಿಸುತ್ತದೆ ಮತ್ತು ಫಲಿತಾಂಶಗಳನ್ನು ಅಳೆಯಬಹುದಾದ ವಿಧಾನವನ್ನು ವಿವರಿಸುತ್ತದೆ. ಪರ್ಯಾಯ ಕಾರ್ಯಕ್ಷಮತಾ ಅಂಕಿಗಳನ್ನು ಹೇಳಲಾಗಿಲ್ಲ. |
| 07-02: Python ತುಣುಕು ಅಧಿಕೃತ SDK ಉದಾಹರಣೆಯಾಗಿ ಕಾರ್ಯಗತಗೊಳ್ಳುವುದಿಲ್ಲ | [ಮೂಲ ಆಮದುಗಳು ಮತ್ತು ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ಬಳಸುತ್ತವೆ `modelcontextprotocol.create_server`, `ServerConfig`ಮತ್ತು ವ್ಯಾಖ್ಯಾನಿಸದ ಅಪ್ಲಿಕೇಶನ್ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು. ಸ್ವಚ್ಛ ಅಧಿಕೃತ SDK ಪರಿಸರದಲ್ಲಿ, `find_spec("modelcontextprotocol")` ಆಮದು ಮಾಡಿಕೊಳ್ಳಲಾಯಿತು `None`; `mcp.server.mcpserver.MCPServer` ಯಶಸ್ವಿಯಾಗಿ. | ಇದನ್ನು ಬದಲಿಸಿ [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) ಮತ್ತು [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)ಗಳನ್ನು ಬಳಸಲಾಗಿದೆ; ಇವು ಆಧಾರಿತವಾಗಿವೆ [ಅಧಿಕೃತ ನೋಂದಣಿ ಉದಾಹರಣೆಯ ಮೇಲೆ](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)ಜೊತೆಗೆ ನೈಜ stdio ಪರೀಕ್ಷೆಗಳನ್ನೂ ಹೊಂದಿವೆ. |
| 07-03: ಆರೋಗ್ಯಸೇವೆ ತುಣುಕು ಮತ್ತು ಅನುಸರಣೆ ಭರವಸೆಗೆ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಆಧಾರವಿಲ್ಲ | [ಮೂಲ C# ತುಣುಕು](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ಬಳಸುತ್ತದೆ `MCPHostClient`, `EncryptionLevel.Medical`ಮತ್ತು `HIPAACompliantAuthProvider` ಪ್ಯಾಕೇಜ್ ಇಲ್ಲದೆ/ಯೋಜನೆಯ ಅನುಷ್ಠಾನವನ್ನು, ತದನಂತರ HIPAA ಅನುಸರಣೆಯ ಪೂರ್ಣತೆಯನ್ನು ಹೇಳುತ್ತದೆ. | ಅದರ ಬದಲಿಗೆ, ಕಾರ್ಯಗತಗೊಳಿಸಿದ ಕೃತಕ ಆರೋಗ್ಯ-ಉಲ್ಲೇಖ ಸಾಧನವನ್ನು ಬಳಸಲಾಗಿದೆ. ವೈದ್ಯಕೀಯ ಉಪಯುಕ್ತತೆ ಮತ್ತು ಅನುಸರಣೆ ಇನ್ನೂ **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ**; ಯಾವುದೇ ವೈದ್ಯಕೀಯ ಅಥವಾ ಕಾನೂನು ಮೌಲ್ಯಮಾಪನ ನಡೆಸಲಾಗಿಲ್ಲ. ತೆಗೆದುಹಾಕಲಾದ ತುಣುಕನ್ನು ಕಂಪೈಲ್ ಮಾಡಲಾಗಿದೆ ಎಂದು ಹೇಳಲಾಗುವುದಿಲ್ಲ. |
| 07-04: ಹಣಕಾಸು ತುಣುಕಿಗೆ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಅನುಷ್ಠಾನವಿಲ್ಲ | [ಮೂಲ Java ತುಣುಕು](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) ಉಲ್ಲೇಖಿಸುತ್ತದೆ `org.mcp`, `SOCCompliantAccessControl`ಮೂಲಸೋರ್ಸ್ ಅಥವಾ ಬಿಲ್ಡ್ ಮ್ಯಾನಿಫೆಸ್ಟ್ ಇಲ್ಲದ ಅಪ್ಲಿಕೇಶನ್-ನಿರ್ದಿಷ್ಟ ಪ್ರೊವೈಡರ್‌ಗಳನ್ನು. | MCP ಮೂಲಕ ಮಿತಿಗೊಳಿಸಿದ ದಶಮಾಂಶ ಅಂಕಗಣಿತದಿಂದ ಬದಲಿಸಲಾಗಿದೆ. ಪರೀಕ್ಷೆಗಳು ತಿಳಿದಿರುವ ಫಲಿತಾಂಶ, ಶೂನ್ಯ/ಪೂರ್ಣ ಸಂಭವನೀಯತೆಗಳು ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ, ಗರಿಷ್ಠ ಒಡ್ಡಿಕೊಳ್ಳುವಿಕೆ, ಅರ್ಧ-ಸೆಂಟ್ ರೌಂಡಿಂಗ್ ಮತ್ತು ಅಮಾನ್ಯ ಇನ್‌ಪುಟ್ ಅನ್ನು ಒಳಗೊಂಡಿವೆ. ಹಳೆಯ ತುಣುಕಿನ Java ಸಂಕಲನ **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ**; ಈ ಮಾಡ್ಯೂಲ್‌ನಲ್ಲಿ ಸಂಪೂರ್ಣ Java ಯೋಜನೆ ಇರಲಿಲ್ಲ. |
| 07-05: ಮರುರಚಿಸಿದ Playwright ಮತ್ತು Azure ಉದಾಹರಣೆಗಳು ಪ್ರಕಟಕರ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಅನುಷ್ಠಾನಗಳಲ್ಲ | [ಮೂಲ ಬ್ರೌಸರ್ ಕೋಡ್](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) ಬಳಸುತ್ತದೆ `createServer` ಇಂದ `modelcontextprotocol`; [Azure ವಿಭಾಗ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) ನಿರ್ವಹಿತ ಹೋಸ್ಟಿಂಗ್ ಮತ್ತು ಒಂದು `mcp.microsoft.com/v1` ಕಸ್ಟಮ್ ಸಂಪನ್ಮೂಲವನ್ನು ಅನುಷ್ಠಾನವಿಲ್ಲದೆ ಪ್ರಸ್ತುತಪಡಿಸುತ್ತದೆ. | ಅದರ ಬದಲಿಗೆ ಪ್ರಕಟಕರ ಮೂಲ ಲಿಂಕ್‌ಗಳು ಮತ್ತು ಸ್ಪಷ್ಟ ಪ್ರಯೋಗದ ಮಿತಿಗಳನ್ನು ನೀಡಲಾಗಿದೆ. ಈ [Playwright ಮೂಲ](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) ಅದರ ನಿಜವಾದ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಗುರುತಿಸುತ್ತದೆ. ಈ [Azure ಮೂಲ](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) ಸೇವಾ ಸಾಧನಗಳು ಮತ್ತು ದೂರಸ್ಥ ಹೋಸ್ಟಿಂಗ್ ನಡುವಿನ ವ್ಯತ್ಯಾಸವನ್ನು ತೋರಿಸುತ್ತದೆ. ಬಾಹ್ಯ ಅನುಷ್ಠಾನಗಳಲ್ಲಿ ಯಾವುದನ್ನೂ ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ. |
| 07-06: ಸೆಟಪ್ ಸೂಚನೆಗಳಲ್ಲಿ ಹೊಂದಿಕೆಯಾಗದ ಪ್ಯಾಕೇಜ್‌ಗಳು ಮತ್ತು ಹಳೆಯ ಹೋಸ್ಟ್ ಮಾರ್ಗದರ್ಶನವಿದೆ | [ಮೂಲ ಮಾರಾಟಗಾರರ ಮಾರ್ಗದರ್ಶಿ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code ಸಂರಚನೆಯನ್ನು `settings.json`ಗೆ ಕಳುಹಿಸುತ್ತದೆ; 278, 319 ಮತ್ತು 338ನೇ ಸಾಲುಗಳಲ್ಲಿ ಹಳೆಯ MarkItDown, Playwright ಮತ್ತು Dev Box ಪ್ಯಾಕೇಜ್ ಹೆಸರುಗಳಿವೆ. | [ಪರಿಷ್ಕೃತ ಮಾರ್ಗದರ್ಶಿ](microsoft-mcp-servers.md) ಪ್ರಸ್ತುತ ಹೋಸ್ಟ್ ಮಾರ್ಗದರ್ಶನ ಮತ್ತು ಪಿನ್ ಮಾಡಲಾದ ಪ್ರಕಟಕರ ಸಾಕ್ಷ್ಯಕ್ಕೆ ಲಿಂಕ್ ಮಾಡುತ್ತದೆ. ಸರಿಯಾಗಿ ದಾಖಲಿಸಲಾದ ಗುರುತುಗಳು Python `markitdown-mcp`, npm `@playwright/mcp`ಮತ್ತು ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾದ `@microsoft/devbox-mcp`ಆಗಿವೆ. ಸ್ಥಾಪನೆ ಇನ್ನೂ **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ**; ಪಿನ್ ಮಾಡದ ಒಂದೇ-ಕ್ಲಿಕ್ ಆಜ್ಞೆಗಳನ್ನು ಮೌನವಾಗಿ ಬದಲಿಸುವ ಬದಲು ತೆಗೆದುಹಾಕಲಾಗಿದೆ. |
| 07-07: ಹಳೆಯ Foundry ಆಜ್ಞೆಯು ಪ್ರಸ್ತುತ ಸೇವೆಯ ಮಾರ್ಗದರ್ಶನವಲ್ಲ | [ಮೂಲ Foundry ಸೆಟಪ್](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) ಪ್ರಾಯೋಗಿಕ Git-ಆಧಾರಿತ ಅನುಷ್ಠಾನವನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ. | ಆ [ಪ್ರಕಟಕರ ಸೂಚನೆ](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) ಆ ಮಾಹಿತಿಯನ್ನು ಹಳೆಯದು ಎಂದು ಸ್ಪಷ್ಟವಾಗಿ ಗುರುತಿಸಿ, ದೂರಸ್ಥ ಪೂರ್ವವೀಕ್ಷಣೆಗೆ ಓದುಗರನ್ನು ಕಳುಹಿಸುತ್ತದೆ. ಮಾರ್ಗದರ್ಶಿ ಈಗ ಆ ವ್ಯತ್ಯಾಸವನ್ನು ಉಳಿಸಿಕೊಂಡಿದೆ. ಪೂರ್ವವೀಕ್ಷಣೆಯ ಲಭ್ಯತೆ ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್ ಬೆಂಬಲ ಇನ್ನೂ **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ**. |
| 07-08: ಬಾಹ್ಯ ಸರ್ವರ್‌ಗಳ ವಿವರಣೆಗಳು ಹೊಂದಾಣಿಕೆ ಮತ್ತು ಫಲಿತಾಂಶಗಳನ್ನು ಅತಿಯಾಗಿ ಹೇಳುತ್ತವೆ | [ಮೂಲ ಅವಲೋಕನ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) ಅಳತೆಗಳಿಲ್ಲದೆ ನೈಜ-ಜಗತ್ತಿನ ಪರಿಣಾಮವನ್ನು ಹೇಳುತ್ತದೆ; [ಬ್ರೌಸರ್‌ನ ಅನುಭವಕಥೆ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಕಲಾಕೃತಿಯಿಲ್ಲದೆ, ರಚಿಸಲಾದ ಪರೀಕ್ಷೆಯು ಮೊದಲ ಪ್ರಯತ್ನದಲ್ಲೇ ಯಶಸ್ವಿಯಾಯಿತು ಎಂದು ಹೇಳುತ್ತದೆ. | ಪ್ರತಿಯೊಂದು ಬಾಹ್ಯ ಏಕೀಕರಣಕ್ಕೂ ಈಗ ಸ್ಪಷ್ಟವಾದ **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ** ಪ್ರೋಟೋಕಾಲ್/ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ಮಿತಿ ಇದೆ. ಮೂಲದ ವಿವರಣೆಗಳು ಪತ್ತೆಹಚ್ಚುವಿಕೆಯ ಫಲಿತಾಂಶಗಳು, ಭದ್ರತಾ ಪ್ರಮಾಣೀಕರಣಗಳು ಅಥವಾ ಅಳೆಯಲಾದ ಉತ್ಪಾದಕತಾ ಸಾಕ್ಷ್ಯಗಳಲ್ಲ. ಲಭ್ಯವಿಲ್ಲದ SQL ಬ್ಲಾಗ್ ಉಲ್ಲೇಖ ಮತ್ತು ಬೆಂಬಲವಿಲ್ಲದ ಅನುಭವಕಥೆಗಳನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿದೆ. |

ಇವು ದಸ್ತಾವೇಜೀಕರಣ ಮತ್ತು ಮಾದರಿ ಪುನರುತ್ಪಾದನೆಗೆ ಸಂಬಂಧಿಸಿದ ಆವಿಷ್ಕಾರಗಳು. ಈ ದಾಖಲೆ
ಖಾಸಗಿ ದುರ್ಬಲತೆ ಮಾಹಿತಿಯನ್ನು ಪ್ರಕಟಿಸುವುದಿಲ್ಲ ಅಥವಾ ಸಮಗ್ರ
ಭದ್ರತಾ ಮೌಲ್ಯಮಾಪನ ನಡೆಸಲಾಗಿದೆ ಎಂದು ಹೇಳುವುದಿಲ್ಲ.

## ಮೂಲಗಳು ಮತ್ತು ಆವೃತ್ತಿ ಪರಿಶೀಲನೆಗಳು

ಈ [ಇತ್ತೀಚಿನ ಸ್ಪೆಸಿಫಿಕೇಶನ್ URL](https://modelcontextprotocol.io/specification/latest)
ಈ ಪರಿಶೀಲನೆಯ ಸಮಯದಲ್ಲಿ ಮರುನಿರ್ದೇಶಿತವಾಯಿತು `2026-07-28.md` ಗೆ. ಈ
[ಆವೃತ್ತಿ-ನಿರ್ದಿಷ್ಟ ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ಬಳಸಿದ ಸ್ಥಿತಿರಹಿತ ವಿನಂತಿಗಳು, ಪತ್ತೆಹಚ್ಚುವಿಕೆ, ಫಲಿತಾಂಶದ ಮೆಟಾಡೇಟಾ, ಕ್ಯಾಶ್ ಕ್ಷೇತ್ರಗಳು ಮತ್ತು ದೋಷ-ಕೋಡ್ ಬದಲಾವಣೆಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ.
ಗಳನ್ನು.

ಅಧಿಕೃತ Python SDK ಟ್ಯಾಗ್ `v2.3.0` GitHub‌ನ Git reference API ಮೂಲಕ
ಕಮಿಟ್‌ಗೆ ಪರಿಹರಿಸಲಾಯಿತು `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
ಸ್ಥಾಪಿತ ಪ್ಯಾಕೇಜ್ ವರದಿ ಮಾಡಿದ ಆವೃತ್ತಿ `2.3.0`ಆಗಿತ್ತು. ನೋಂದಣಿ, ಪ್ರಾಂಪ್ಟ್,
ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು ಅಳವಡಿಕೆಯ ಮೂಲ ಲಿಂಕ್‌ಗಳು [ಮಾದರಿ READMEಯಲ್ಲಿವೆ](samples/python/README.md).
ಡೊಮೇನ್ ಫಿಕ್ಚರ್‌ಗಳು ಮತ್ತು ಸೂತ್ರವು ಮೂಲ ಬೋಧನಾ ಕೋಡ್ ಆಗಿವೆ.

ಬಾಹ್ಯ ಸಾಮರ್ಥ್ಯಗಳ ವಿವರಣೆಗಳನ್ನು ಈ ಪ್ರಕಟಕರ ಮೂಲಗಳೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಯಿತು:

| ಪ್ರಕಟಕರ ರೆಪೊಸಿಟರಿ | ಪರಿಶೀಲಿಸಿದ ಪರಿಷ್ಕರಣೆ | ಮೂಲ |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ಡೈರೆಕ್ಟರಿ](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) ಮತ್ತು [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕುವ ಸೂಚನೆ](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL ಮತ್ತು Microsoft 365 Agents Toolkit ವಿವರಣೆಗಳನ್ನು
ಅವುಗಳ ಅನುಷ್ಠಾನಗಳ ಪರಿಶೀಲನೆಯಿಂದಲ್ಲ, Microsoft ಡೈರೆಕ್ಟರಿಯಿಂದ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ.
ಹತ್ತು ಬಾಹ್ಯ ಏಕೀಕರಣಗಳಲ್ಲಿ ಯಾವುದನ್ನಾದರೂ ಚಾಲನೆ ಮಾಡಲಾಗಿದೆ ಎಂದು ಹೇಳಲಾಗುವುದಿಲ್ಲ.

## ಸ್ಥಳೀಯ ಪರಿಶೀಲನೆಗಳನ್ನು ಪುನರುತ್ಪಾದಿಸಿ

PowerShell‌ನಲ್ಲಿ ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಫೋಲ್ಡರ್‌ನಿಂದ:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

ದಾಖಲಿಸಿದ ಚಾಲನೆಯಲ್ಲಿ, ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರೆಪೊಸಿಟರಿಗೆ ಸೇರಿಸುವ ಬದಲು ಸೆಷನ್ ಕಲಾಕೃತಿ
ಸಂಗ್ರಹಣೆಯಲ್ಲಿ ಇರಿಸಲಾಗಿತ್ತು. ಆಜ್ಞೆಗಳು ಆ
ಪರಿಸರದ ಸಂಪೂರ್ಣ Python ಎಕ್ಸಿಕ್ಯೂಟಬಲ್ ಮಾರ್ಗವನ್ನು ಬಳಸಿದವು; ಮೇಲಿನ ಸಾಪೇಕ್ಷ ಮಾರ್ಗದ ಆವೃತ್ತಿಯು
ಕೊಡುಗೆದಾರರ ಸಮಾನ ಕಾರ್ಯವಿಧಾನವಾಗಿದೆ.

| ಪರಿಶೀಲನೆ | ಗಮನಿಸಿದ ಫಲಿತಾಂಶ |
| --- | --- |
| ರನ್‌ಟೈಮ್ | Windows x64, CPython `3.13.17` |
| ಅವಲಂಬನೆಗಳ ಹೊಸ ಮರುಸ್ಥಾಪನೆ | ನಿರ್ಗಮನ 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | ನಿರ್ಗಮನ 0; `No broken requirements found.` |
| Python ಸಂಕಲನ | ನಿರ್ಗಮನ 0 |
| Pytest | ನಿರ್ಗಮನ 0; `9 passed` |
| ದಾಖಲಿಸಲಾದ ಕ್ಲೈಂಟ್ | ನಿರ್ಗಮನ 0; ಗಮನಿಸಿದ ಕ್ಷೇತ್ರಗಳು ಕೆಳಗೆ |
| Markdown ಲಿಂಟ್ | ನಿರ್ಗಮನ 0; CLI `0.24.2`, ಎಂಜಿನ್ `0.42.2` |

ಗಮನಿಸಿದ ಕ್ಲೈಂಟ್ ಕ್ಷೇತ್ರಗಳು (ಉದ್ಧರಣ; ಸಂಪೂರ್ಣ ಔಟ್‌ಪುಟ್ ಅಲ್ಲ):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

ಆ [ಏಕೀಕರಣ ಪರೀಕ್ಷೆಗಳು](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) ಇವುಗಳನ್ನು ದೃಢಪಡಿಸುತ್ತವೆ:

- ಕ್ಯಾಶಿಂಗ್ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿದಾಗ ಸರ್ವರ್‌ನಿಂದ ನೈಜ ಪತ್ತೆಹಚ್ಚುವಿಕೆ, ನಂತರ ಪ್ರಕಾರ-ನಿರ್ದಿಷ್ಟ
  ಸಾಮರ್ಥ್ಯ ಪರಿಶೀಲನೆಗಳು, ಸಾಧನಗಳು, ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳು.
- ಎರಡೂ ಬೆಂಬಲ ವಿಷಯಗಳು ಮತ್ತು ಮಾನವ ಪರಿಶೀಲನಾ ಗುರುತುಗಳು, ಸ್ಥಿರ ಆರೋಗ್ಯಸೇವೆ ಫಿಕ್ಚರ್,
  ಮತ್ತು `"12.00"` ನಿರೀಕ್ಷಿತ ನಷ್ಟದ ಫಲಿತಾಂಶ.
- ಶೂನ್ಯ ಸೇರಿದಂತೆ ಐದು ಹಣಕಾಸು ಗಡಿ ಪ್ರಕರಣಗಳು/ಪೂರ್ಣ ನಷ್ಟದ ಮಿತಿಗಳು, ಗರಿಷ್ಠ
  ಒಡ್ಡಿಕೊಳ್ಳುವಿಕೆ ಮತ್ತು ಅರ್ಧ ಸೆಂಟ್‌ನಲ್ಲಿ ಅರ್ಧವನ್ನು ಮೇಲಕ್ಕೆ ಪೂರ್ಣಾಂಕಗೊಳಿಸುವ ವರ್ತನೆ.
- ಅಪರಿಚಿತವಾದವುಗಳಿಗೆ ಸ್ಪಷ್ಟ ದೋಷಗಳು/ಕಾಣೆಯಾದ ಫಿಕ್ಚರ್ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು ಮತ್ತು ಹದಿನಾಲ್ಕು ಅಮಾನ್ಯ
  ಹಣಕಾಸಿನ ಮೌಲ್ಯಗಳು: ಅವುಗಳಲ್ಲಿ ಅನಂತವಲ್ಲದ, ಋಣಾತ್ಮಕ, ವ್ಯಾಪ್ತಿಯ ಹೊರಗಿನ,
  ಅತಿಸೂಕ್ಷ್ಮ-ನಿಖರತೆ, ತಪ್ಪು ಪ್ರಕಾರ, ವೈಜ್ಞಾನಿಕ ಸಂಕೇತೀಕರಣ ಮತ್ತು ಕೊನೆಯ ಸಾಲುಬದಲಾವಣೆ ಇನ್‌ಪುಟ್‌ಗಳಿವೆ.
- ಕಾಣೆಯಾದ ಸಂಪನ್ಮೂಲದ JSON-RPC `-32602`.
- ಸಂಪೂರ್ಣವಾಗಿ ದಾಖಲಿಸಲಾದ ಕ್ಲೈಂಟ್ ಅನ್ನು ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆಯಾಗಿ.
- ಪ್ರಾರಂಭೀಕರಣವಿಲ್ಲದೆ ಕಚ್ಚಾ stdio ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು ಪಟ್ಟಿಗಳು **ಇಲ್ಲದೆ**, ಅಗತ್ಯವಿರುವ ಫಲಿತಾಂಶ
  ಮತ್ತು ಕ್ಯಾಶ್ ಕ್ಷೇತ್ರಗಳು, ಸರ್ವರ್ ಗುರುತು ಮೆಟಾಡೇಟಾ ಮತ್ತು ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿ ದೋಷ `-32022`.

ಕಚ್ಚಾ ವಿನಂತಿಗಳು ಉನ್ನತ-ಮಟ್ಟದ ಕ್ಲೈಂಟ್‌ನ ಸರಣೀಕರಣದಿಂದ ಸ್ವತಂತ್ರವಾಗಿವೆ.
ಇದು ಸಮಗ್ರ ಪ್ರೋಟೋಕಾಲ್ ಅನುಸರಣೆ ಪರೀಕ್ಷೆಯಲ್ಲ.

## ಸ್ವತಂತ್ರ Inspector CLI ಪರಿಶೀಲನೆ

2026-12-03ರಂದು, ಅಧಿಕೃತ Inspector CLI ಈ ಆವೃತ್ತಿಯನ್ನು ವರದಿ ಮಾಡಿತು `2.17.0` ಮತ್ತು
ಹೊಸ ಸರ್ವರ್‌ನ ಸಾಧನಗಳನ್ನು ಯಶಸ್ವಿಯಾಗಿ ಪಟ್ಟಿ ಮಾಡಿ ಕರೆ ಮಾಡಿತು **ಆಧುನಿಕ** ಮೋಡ್‌ನಲ್ಲಿ.
ಓದಲು-ಮಾತ್ರದ ಮೂಲ ಚೆಕ್‌ಔಟ್ ಅನ್ನು ಪರಿಶೀಲಿಸಲಾಯಿತು
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js ವರದಿ ಮಾಡಿತು `v26.14.0`. ಇದು ಆ **ಮೂಲದಿಂದ ನಿರ್ಮಿಸಿದ CLIಗೆ**,
ಸಾಕ್ಷ್ಯವಾಗಿದೆ; ಪ್ರಕಟಿತ npm ಪ್ಯಾಕೇಜ್, ಬ್ರೌಸರ್ UI ಅಥವಾ Inspector ಟ್ರೀಯ ಲೆಕ್ಕಪರಿಶೀಲನೆಗೆ ಅಲ್ಲ.

ಎರಡೂ ಚಾಲನೆಗಳು ಶೂನ್ಯ ನಿರ್ಗಮನ ಸ್ಥಿತಿಯೊಂದಿಗೆ ಮುಗಿದವು. `tools/list` ಮೂರು ಸಾಧನಗಳನ್ನು ಹಿಂತಿರುಗಿಸಿತು:
`lookup_support_article`, `get_training_case`, ಮತ್ತು `estimate_demo_expected_loss`.
ಕರೆ ಮಾಡಿದಾಗ `estimate_demo_expected_loss` ಹಿಂತಿರುಗಿಸಿತು `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, ಮತ್ತು `formula_version="demo-el-v1"`.

ಕೆಳಗಿನ ಆಜ್ಞೆಗಳು ಮೇಲಿನ ಅದೇ Python ಪರಿಸರವನ್ನು ಬಳಸುತ್ತವೆ. ಇದನ್ನು ಹೊಂದಿಸಿ `$node` ಗೆ
Node ಎಕ್ಸಿಕ್ಯೂಟಬಲ್ ಅನ್ನು, `$inspector` ಮೂಲ ಬಿಲ್ಡ್‌ನ
`clients\cli\build\index.js`ಗೆ, ಮತ್ತು `$artifacts` ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಖಾಸಗಿ ತಾತ್ಕಾಲಿಕ
ಫೋಲ್ಡರ್‌ಗೆ; ಅದರಲ್ಲಿ `inspector-client.json` ಜೊತೆಗೆ `{}`ಇದೆ. ಸಂರಚನೆ ಮತ್ತು ಸ್ಥಿತಿ ಆ
ತಾತ್ಕಾಲಿಕ ಫೋಲ್ಡರ್‌ನಲ್ಲೇ ಇರುತ್ತವೆ; ಬೇರೆ ಬಳಕೆದಾರರ Inspector ಸಂರಚನೆಯಲ್ಲಿ ಅಲ್ಲ.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` ದಶಮಾಂಶ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಸ್ಟ್ರಿಂಗ್‌ಗಳಾಗಿ ಉಳಿಸುತ್ತದೆ; ಅವುಗಳನ್ನು
ಕೀ/ಮೌಲ್ಯಕ್ಕೆ ಬಲವಂತವಾಗಿ ಪರಿವರ್ತಿಸುವುದನ್ನು ಅವಲಂಬಿಸುವುದಿಲ್ಲ. ಪ್ರತಿಯೊಂದು ಆಜ್ಞೆಯೂ ತನ್ನದೇ stdio ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ.
ದಾಖಲಿಸಿದ ಚಾಲನೆಯಲ್ಲಿ ಸಂಪೂರ್ಣ ಫಲಿತಾಂಶ JSON ಫೈಲ್‌ಗಳು ಮತ್ತು ಅವುಗಳಿಗೆ ಹೊಂದುವ
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, ಮತ್ತು
`module07-inspector-loss.stderr.log` ಗಳನ್ನು ಸೆಷನ್ ಕಲಾಕೃತಿ ಸಂಗ್ರಹಣೆಯಲ್ಲಿ ಉಳಿಸಲಾಯಿತು. ಪಾರ್ಸ್ ಮಾಡಿದ
ಫಲಿತಾಂಶಗಳಲ್ಲಿ ನಿಖರವಾಗಿ ಮೂರು ಸಾಧನಗಳಿವೆ ಮತ್ತು ಕೃತಕ
ನಿರೀಕ್ಷಿತ ನಷ್ಟದ ಫಲಿತಾಂಶವು `"12.00"`.

ಇದು ಸ್ಥಳೀಯ ಸರ್ವರ್‌ಗೆ ಮಾತ್ರ ವಿಭಿನ್ನ ಕ್ಲೈಂಟ್‌ಗಳ ಮೂಲಕದ ಸಾಕ್ಷ್ಯವನ್ನು ಸೇರಿಸುತ್ತದೆ. ಇದು
ಬಾಹ್ಯ ಏಕೀಕರಣಗಳು, HTTP, UI ಕಾರ್ಯಪ್ರವಾಹಗಳು ಅಥವಾ ಸಂಪೂರ್ಣ ಪ್ರೋಟೋಕಾಲ್ ಅನುಸರಣೆಯನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.

## ಮಿತಿಗಳು ಮತ್ತು ನಿರಂತರ ಮೌಲ್ಯಮಾಪನ

**ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ:** HTTP ಸಾರಿಗೆ ಮತ್ತು ಹೆಡರ್‌ಗಳು, ದೂರಸ್ಥ OAuth/ಅಧಿಕಾರೀಕರಣ, ಕ್ಲೌಡ್
ನಿಯೋಜನೆ, ಬ್ರೌಸರ್ ಕಾರ್ಯಪ್ರವಾಹಗಳು, EHR/ಡೇಟಾಬೇಸ್ ಏಕೀಕರಣಗಳು, ಪ್ರೊವೈಡರ್ ಕರೆಗಳು,
ವೈದ್ಯಕೀಯ ಪರಿಣಾಮಕಾರಿತ್ವ, ಅಪಾಯ ಮಾದರಿಯ ಮಾನ್ಯತೆ, ಅನುಸರಣೆ, ಬಾಹ್ಯ ಸರ್ವರ್‌ಗಳ
ಪರಿಷ್ಕರಣೆಗಳು, Windows ಅಲ್ಲದ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಮತ್ತು CPython ಹೊರತಾದ ರನ್‌ಟೈಮ್ ಆವೃತ್ತಿಗಳು
`3.13.17`. ಸ್ಥಳೀಯ ಫಿಕ್ಚರ್ ಪರೀಕ್ಷೆಗಳಿಗೆ ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಅಗತ್ಯವಿರಲಿಲ್ಲ ಅಥವಾ ಪರೀಕ್ಷಿಸಲ್ಪಡಲಿಲ್ಲ.

ಅವಲಂಬನೆಗಳು ನೇರ ಆವೃತ್ತಿ-ಪಿನ್‌ಗಳಾಗಿವೆ; ಸಂಪೂರ್ಣ ಟ್ರಾನ್ಸಿಟಿವ್ ಲಾಕ್‌ಫೈಲ್ ಅಲ್ಲ.
ಭವಿಷ್ಯದ ಪ್ಯಾಕೇಜ್ ಲಭ್ಯತೆ ಮತ್ತು ಭವಿಷ್ಯದ ಸ್ವಚ್ಛ ಮರುಸ್ಥಾಪನೆಗಳಿಗೆ ಹೊಸ ಸಾಕ್ಷ್ಯ ಬೇಕಾಗುತ್ತದೆ.
ಈ ಪರಿಶೀಲನೆಗಳಲ್ಲಿ ಉತ್ತೀರ್ಣರಾಗುವುದರಿಂದ ಭವಿಷ್ಯದ ನವೀನತೆ ಅಥವಾ ಸುರಕ್ಷತೆ ಸ್ಥಾಪಿತವಾಗುವುದಿಲ್ಲ.

ಮೌಲ್ಯಮಾಪನ ಒಪ್ಪಂದವು `requirements-test.txt`, ಮೇಲಿನ pytest
ಆಜ್ಞೆ ಮತ್ತು ದಾಖಲಿಸಲಾದ ಕ್ಲೈಂಟ್ ಆಜ್ಞೆಯನ್ನು ಒಳಗೊಂಡಿದೆ. ಇದನ್ನು
ಸಮನ್ವಯಗೊಳಿಸುವ ಮೂಲ-CI ಮಾಲೀಕರಿಗೆ ಒದಗಿಸಲಾಗಿದೆ; ಈ ಮಾಡ್ಯೂಲ್‌ಗೆ ಮಾತ್ರ ಸೀಮಿತವಾದ ಬದಲಾವಣೆಯು ಮೂಲ ಕಾರ್ಯಪ್ರವಾಹಗಳನ್ನು ಸಂಪಾದಿಸುವುದಿಲ್ಲ
ಅಥವಾ ಆ ಕಾರ್ಯಪ್ರವಾಹಗಳು ಚಾಲನೆಯಾಗಿವೆ ಎಂದು ಹೇಳುವುದಿಲ್ಲ.

ಸಾಮಾನ್ಯ ಸ್ವಯಂಚಾಲಿತ ಮರುಅನುವಾದ ಅಗತ್ಯವಿರುವ ಇಂಗ್ಲಿಷ್ ಬದಲಾವಣೆಗಳು:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, ಮತ್ತು
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
ಅಡಿಯಲ್ಲಿರುವ ಯಾವುದೇ ಫೈಲ್‌ಗಳನ್ನು `translations/` ಅಥವಾ `translated_images/` ಬದಲಾಯಿಸಲಾಗಿಲ್ಲ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
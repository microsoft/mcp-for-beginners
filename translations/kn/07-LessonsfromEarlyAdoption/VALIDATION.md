# ಮಾಡ್ಯೂಲ್ 07 ಪರಿಶೀಲನಾ ಸಾಕ್ಷ್ಯ

**ಪರಿಶೀಲಿಸಿದ ದಿನಾಂಕ:** 2026-12-03. **ವ್ಯಾಪ್ತಿ:** ಇಂಗ್ಲಿಷ್ ಮೂಲ ಮತ್ತು ಹೊಸ ಸ್ಥಳೀಯ Python
ಇದರ ಅಡಿಯಲ್ಲಿರುವ `07-LessonsfromEarlyAdoption` ಮಾದರಿಗೆ ಮಾತ್ರ. ಈ ದಾಖಲೆಯು ಪ್ರಮಾಣೀಕರಿಸುವುದಿಲ್ಲ
ಇತರ ಮಾಡ್ಯೂಲ್‌ಗಳು, ಅನುವಾದಿತ ಪ್ರತಿಗಳು, ಬಾಹ್ಯ ಸರ್ವರ್‌ಗಳು ಅಥವಾ ಉತ್ಪಾದನಾ ನಿಯೋಜನೆಗಳನ್ನು.

## ಫಲಿತಾಂಶ

ಬದಲಿಯಾಗಿ ಬಳಸಿದ Python ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಅಧಿಕೃತ
`mcp==2.3.0` ಪ್ಯಾಕೇಜ್ ವಿರುದ್ಧ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ. **ಒಂಬತ್ತು ಏಕೀಕರಣ ಪರೀಕ್ಷೆಗಳು ಯಶಸ್ವಿಯಾದವು** ಅನ್ನು ಮರುಸ್ಥಾಪಿಸಿದ ನಂತರ
ಹೊಸ ಪರಿಸರದಲ್ಲಿ ಪಿನ್ ಮಾಡಲಾದ ನೇರ ಅವಲಂಬನೆಗಳು. ಅವು ನೈಜ
stdio ಉಪಪ್ರಕ್ರಿಯೆಗಳು ಮತ್ತು ಕಚ್ಚಾ ಆಧುನಿಕ ವಿನಂತಿಗಳನ್ನು ಪರೀಕ್ಷಿಸುತ್ತವೆ; ನಕಲಿ SDK ಅನ್ನು ಅಲ್ಲ.

ಮೂರು ವ್ಯವಹಾರಿಕ ಸನ್ನಿವೇಶಗಳು ವಿವರಣಾತ್ಮಕವಾಗಿವೆ. ಹಿಂದೆ ಪ್ರತಿಪಾದಿಸಲಾದ ಗ್ರಾಹಕರ
ಫಲಿತಾಂಶಗಳು ಮತ್ತು ಅನುಸರಣೆ ಭರವಸೆಗಳಿಗೆ
ಲೇಖನಗಳಲ್ಲಿ ಸಾಕ್ಷ್ಯಾಧಾರವಿರಲಿಲ್ಲ; ಅವುಗಳನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿದೆ. ನೈಜ ಗ್ರಾಹಕ ಫಲಿತಾಂಶಗಳು ಇನ್ನೂ **ಪರಿಶೀಲಿಸದವು**.

## ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಬದಲಾವಣೆಗಳಿಗೆ ಸಾಕ್ಷ್ಯ

ಕೆಳಗಿನ ಮೂಲ ಮೂಲದ ಲಿಂಕ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿದ ಮೂಲ ಆವೃತ್ತಿಗೆ ಪಿನ್ ಮಾಡಲಾಗಿದೆ,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`ಬದಲಾವಣೆಯಾಗುತ್ತಲೇ ಇರುವ ಶಾಖೆಗೆ ಅಲ್ಲ.

| ಸಮಸ್ಯೆ | ಮೂಲ ಸಾಕ್ಷ್ಯ | ಪರಿಹಾರ ಮತ್ತು ಸಾಕ್ಷ್ಯ |
| --- | --- | --- |
| 07-01: ಆಧಾರವಿಲ್ಲದ ಬಳಕೆದಾರರು ಮತ್ತು ಸಂಖ್ಯಾತ್ಮಕ ಫಲಿತಾಂಶಗಳು | [ಬೆಂಬಲ ಫಲಿತಾಂಶ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) ವೆಚ್ಚದಲ್ಲಿ 30% ಇಳಿಕೆ ಮತ್ತು ಸ್ಥಿರತೆಯಲ್ಲಿ 45% ಸುಧಾರಣೆ ಎಂದು ಹೇಳುತ್ತದೆ; [ಹಣಕಾಸು ಫಲಿತಾಂಶ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) ನಿಯೋಜನೆಗಳು 40% ವೇಗವಾದವು ಎಂದು ಹೇಳುತ್ತದೆ. ಈ ಅಂಕಿಅಂಶಗಳ ಜೊತೆಗೆ ಯಾವುದೇ ಅಧ್ಯಯನ, ಗ್ರಾಹಕರ ಉಲ್ಲೇಖ, ಡೇಟಾಸೆಟ್ ಅಥವಾ ಮಾಪನ ವಿಧಾನವನ್ನು ನೀಡಿಲ್ಲ. | **ಪರಿಶೀಲಿಸದವು**, ಅಳತೆ ಮಾಡಿದ ಫಲಿತಾಂಶಗಳಲ್ಲ. [README.md](README.md) ಈಗ ಕಲ್ಪಿತ ಸನ್ನಿವೇಶಗಳನ್ನು ಗುರುತಿಸಿ, ಅವುಗಳ ಕ್ಷೇತ್ರ-ನಿರ್ದಿಷ್ಟ ಪಾಠಗಳನ್ನು ಉಳಿಸಿಕೊಂಡು, ಫಲಿತಾಂಶಗಳನ್ನು ಹೇಗೆ ಅಳೆಯಬಹುದೆಂದು ಸೂಚಿಸುತ್ತದೆ. ಬದಲಿಯಾಗಿ ಯಾವುದೇ ಕಾರ್ಯಕ್ಷಮತಾ ಅಂಕಿಅಂಶಗಳನ್ನು ಪ್ರತಿಪಾದಿಸಿಲ್ಲ. |
| 07-02: Python ತುಣುಕು ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಅಧಿಕೃತ SDK ಉದಾಹರಣೆಯಲ್ಲ | [ಮೂಲ ಆಮದುಗಳು ಮತ್ತು ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ಅನ್ನು ಬಳಸುತ್ತವೆ `modelcontextprotocol.create_server`, `ServerConfig`ಮತ್ತು ವ್ಯಾಖ್ಯಾನಿಸದ ಅಪ್ಲಿಕೇಶನ್ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ. ಅಧಿಕೃತ SDK ಇರುವ ಸ್ವಚ್ಛ ಪರಿಸರದಲ್ಲಿ, `find_spec("modelcontextprotocol")` ಆಮದುಗೊಂಡಿತು `None`; `mcp.server.mcpserver.MCPServer` ಯಶಸ್ವಿಯಾಗಿ ಆಮದುಗೊಂಡಿತು. | ಇದರಿಂದ ಬದಲಿಸಲಾಗಿದೆ [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) ಮತ್ತು [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)ಇವು [ಅಧಿಕೃತ ನೋಂದಣಿ ಉದಾಹರಣೆಯನ್ನು](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)ಆಧರಿಸಿವೆ; ಜೊತೆಗೆ ನೈಜ stdio ಪರೀಕ್ಷೆಗಳಿವೆ. |
| 07-03: ಆರೋಗ್ಯಸೇವೆಯ ತುಣುಕು ಮತ್ತು ಅನುಸರಣೆ ಭರವಸೆಗೆ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಆಧಾರವಿಲ್ಲ | [ಮೂಲ C# ತುಣುಕು](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ಬಳಸುತ್ತದೆ `MCPHostClient`, `EncryptionLevel.Medical`ಮತ್ತು `HIPAACompliantAuthProvider` ಪ್ಯಾಕೇಜ್ ಇಲ್ಲದೆ/ಪ್ರಾಜೆಕ್ಟ್ ಅನುಷ್ಠಾನವಿಲ್ಲದಿದ್ದರೂ ಪೂರ್ಣ HIPAA ಅನುಸರಣೆಯೆಂದು ಹೇಳುತ್ತದೆ. | ಕಾರ್ಯಗತಗೊಳಿಸಿದ ಕೃತಕ ಆರೋಗ್ಯಸೇವಾ-ಉಲ್ಲೇಖ ಸಾಧನದಿಂದ ಬದಲಿಸಲಾಗಿದೆ. ವೈದ್ಯಕೀಯ ಉಪಯುಕ್ತತೆ ಮತ್ತು ಅನುಸರಣೆ ಇನ್ನೂ **ಪರಿಶೀಲಿಸದವು**; ಯಾವುದೇ ವೈದ್ಯಕೀಯ ಅಥವಾ ಕಾನೂನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಲಾಗಿಲ್ಲ. ತೆಗೆದುಹಾಕಲಾದ ತುಣುಕನ್ನು ಕಂಪೈಲ್ ಮಾಡಲಾಗಿದೆ ಎಂದು ಹೇಳುವುದಿಲ್ಲ. |
| 07-04: ಹಣಕಾಸು ತುಣುಕಿಗೆ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಅನುಷ್ಠಾನವಿಲ್ಲ | [ಮೂಲ Java ತುಣುಕು](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) ಉಲ್ಲೇಖಿಸುತ್ತದೆ `org.mcp`, `SOCCompliantAccessControl`ಮೂಲ ಕೋಡ್ ಅಥವಾ ಬಿಲ್ಡ್ ಮ್ಯಾನಿಫೆಸ್ಟ್ ಇಲ್ಲದ ಅಪ್ಲಿಕೇಶನ್-ನಿರ್ದಿಷ್ಟ ಪ್ರೊವೈಡರ್‌ಗಳನ್ನು. | MCP ಮೂಲಕ ಮಿತಿಗೊಳಿಸಿದ ದಶಮಾಂಶ ಅಂಕಗಣಿತದಿಂದ ಬದಲಿಸಲಾಗಿದೆ. ಪರೀಕ್ಷೆಗಳು ತಿಳಿದಿರುವ ಫಲಿತಾಂಶ, ಶೂನ್ಯ/ಮತ್ತು ಪೂರ್ಣ ಸಂಭವನೀಯತೆಗಳು ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ, ಗರಿಷ್ಠ ಎಕ್ಸ್‌ಪೋಶರ್, ಅರ್ಧ-ಸೆಂಟ್ ರೌಂಡಿಂಗ್ ಹಾಗೂ ಅಮಾನ್ಯ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿವೆ. ಹಳೆಯ ತುಣುಕಿನ Java ಕಂಪೈಲೇಶನ್ **ಪರಿಶೀಲಿಸದದ್ದು**; ಈ ಮಾಡ್ಯೂಲ್‌ನಲ್ಲಿ ಸಂಪೂರ್ಣ Java ಪ್ರಾಜೆಕ್ಟ್ ಇರಲಿಲ್ಲ. |
| 07-05: ಪುನರ್‌ರಚಿಸಿದ Playwright ಮತ್ತು Azure ಉದಾಹರಣೆಗಳು ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಪ್ರಕಾಶಕರ ಅನುಷ್ಠಾನಗಳಲ್ಲ | [ಮೂಲ ಬ್ರೌಸರ್ ಕೋಡ್](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) ಬಳಸುತ್ತದೆ `createServer` ಇಂದ `modelcontextprotocol`; [Azure ವಿಭಾಗ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) ನಿರ್ವಹಿತ ಹೋಸ್ಟಿಂಗ್ ಮತ್ತು `mcp.microsoft.com/v1` ಕಸ್ಟಮ್ ಸಂಪನ್ಮೂಲವನ್ನು ಅನುಷ್ಠಾನವಿಲ್ಲದೆ ಪ್ರಸ್ತುತಪಡಿಸುತ್ತದೆ. | ಪ್ರಕಾಶಕರ ಮೂಲದ ಲಿಂಕ್‌ಗಳು ಮತ್ತು ಸ್ಪಷ್ಟ ಪ್ರಯೋಗದ ಗಡಿಗಳಿಂದ ಬದಲಿಸಲಾಗಿದೆ. [Playwright ಮೂಲ](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) ಅದರ ನಿಜವಾದ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಗುರುತಿಸುತ್ತದೆ. [Azure ಮೂಲ](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) ಸೇವಾ ಸಾಧನಗಳನ್ನು ದೂರಸ್ಥ ಹೋಸ್ಟಿಂಗ್‌ನಿಂದ ಪ್ರತ್ಯೇಕಿಸುತ್ತದೆ. ಯಾವುದೇ ಬಾಹ್ಯ ಅನುಷ್ಠಾನವನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ. |
| 07-06: ಸೆಟಪ್ ಸೂಚನೆಗಳಲ್ಲಿ ಹೊಂದಿಕೆಯಾಗದ ಪ್ಯಾಕೇಜ್‌ಗಳು ಮತ್ತು ಹಳೆಯ ಹೋಸ್ಟ್ ಮಾರ್ಗದರ್ಶನವಿದೆ | [ಮೂಲ ಮಾರಾಟಗಾರರ ಮಾರ್ಗದರ್ಶಿ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code ಸಂರಚನೆಯನ್ನು `settings.json`ಗೆ ಕಳುಹಿಸುತ್ತದೆ; 278, 319 ಮತ್ತು 338ನೇ ಸಾಲುಗಳಲ್ಲಿ ಹಳೆಯ MarkItDown, Playwright ಮತ್ತು Dev Box ಪ್ಯಾಕೇಜ್ ಹೆಸರುಗಳನ್ನು ಸೇರಿಸಲಾಗಿದೆ. | [ಪರಿಷ್ಕೃತ ಮಾರ್ಗದರ್ಶಿ](microsoft-mcp-servers.md) ಪ್ರಸ್ತುತ ಹೋಸ್ಟ್ ಮಾರ್ಗದರ್ಶನ ಮತ್ತು ಪಿನ್ ಮಾಡಲಾದ ಪ್ರಕಾಶಕರ ಸಾಕ್ಷ್ಯಕ್ಕೆ ಲಿಂಕ್ ಮಾಡುತ್ತದೆ. ಸರಿಯಾಗಿ ದಾಖಲಿಸಲಾದ ಗುರುತುಗಳು Python `markitdown-mcp`, npm `@playwright/mcp`ಮತ್ತು ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾದ `@microsoft/devbox-mcp`ಆಗಿವೆ. ಸ್ಥಾಪನೆ ಇನ್ನೂ **ಪರಿಶೀಲಿಸದದ್ದು**; ಪಿನ್ ಮಾಡದ ಏಕ-ಕ್ಲಿಕ್ ಆಜ್ಞೆಗಳನ್ನು ಮೌನವಾಗಿ ಬದಲಿಸುವ ಬದಲು ತೆಗೆದುಹಾಕಲಾಗಿದೆ. |
| 07-07: ಹಳೆಯ Foundry ಆಜ್ಞೆಯು ಪ್ರಸ್ತುತ ಸೇವೆಯ ಮಾರ್ಗದರ್ಶನವಲ್ಲ | [ಮೂಲ Foundry ಸೆಟಪ್](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) ಪ್ರಾಯೋಗಿಕ Git-ಆಧಾರಿತ ಅನುಷ್ಠಾನವನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ. | ಆ [ಪ್ರಕಾಶಕರ ಸೂಚನೆ](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) ಆ ಮಾಹಿತಿಯನ್ನು ಹಳೆಯದು ಎಂದು ಸ್ಪಷ್ಟವಾಗಿ ಗುರುತಿಸಿ, ದೂರಸ್ಥ ಪೂರ್ವವೀಕ್ಷಣೆಗೆ ಓದುಗರನ್ನು ಕಳುಹಿಸುತ್ತದೆ. ಮಾರ್ಗದರ್ಶಿ ಈಗ ಆ ವ್ಯತ್ಯಾಸವನ್ನು ಉಳಿಸಿಕೊಂಡಿದೆ. ಪೂರ್ವವೀಕ್ಷಣೆಯ ಲಭ್ಯತೆ ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್ ಬೆಂಬಲ ಇನ್ನೂ **ಪರಿಶೀಲಿಸದವು**. |
| 07-08: ಬಾಹ್ಯ ಸರ್ವರ್‌ಗಳ ವಿವರಣೆಗಳು ಹೊಂದಾಣಿಕೆ ಮತ್ತು ಫಲಿತಾಂಶಗಳನ್ನು ಅತಿಯಾಗಿ ಹೇಳುತ್ತವೆ | [ಮೂಲ ಅವಲೋಕನ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) ಅಳತೆಗಳಿಲ್ಲದೆ ನೈಜ-ಜಗತ್ತಿನ ಪರಿಣಾಮವಿದೆ ಎಂದು ಹೇಳುತ್ತದೆ; [ಬ್ರೌಸರ್‌ನ ವೈಯಕ್ತಿಕ ಉದಾಹರಣೆ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಕಲಾಕೃತಿಯಿಲ್ಲದೆ ರಚಿಸಲಾದ ಪರೀಕ್ಷೆ ಮೊದಲ ಪ್ರಯತ್ನದಲ್ಲೇ ಪಾಸಾಯಿತು ಎಂದು ಹೇಳುತ್ತದೆ. | ಪ್ರತಿ ಬಾಹ್ಯ ಏಕೀಕರಣಕ್ಕೂ ಈಗ ಸ್ಪಷ್ಟವಾದ **ಪರಿಶೀಲಿಸದ** ಪ್ರೋಟೋಕಾಲ್/ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ಗಡಿಯಿದೆ. ಮೂಲದ ವಿವರಣೆಗಳು ಸೇವೆ ಪತ್ತೆಹಚ್ಚಿದ ಫಲಿತಾಂಶಗಳು, ಭದ್ರತಾ ಪ್ರಮಾಣೀಕರಣಗಳು ಅಥವಾ ಅಳೆಯಲಾದ ಉತ್ಪಾದಕತಾ ಸಾಕ್ಷ್ಯವಲ್ಲ. ಲಭ್ಯವಿಲ್ಲದ SQL ಬ್ಲಾಗ್‌ನ ಉಲ್ಲೇಖ ಮತ್ತು ಆಧಾರವಿಲ್ಲದ ವೈಯಕ್ತಿಕ ಉದಾಹರಣೆಗಳನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿದೆ. |

ಇವು ದಸ್ತಾವೇಜೀಕರಣ ಮತ್ತು ಮಾದರಿಯ ಪುನರುತ್ಪಾದನೀಯತೆಗೆ ಸಂಬಂಧಿಸಿದ ಕಂಡುಬಂದ ಸಂಗತಿಗಳು. ಈ ದಾಖಲೆಯು
ಖಾಸಗಿ ದುರ್ಬಲತೆ ಮಾಹಿತಿಯನ್ನು ಪ್ರಕಟಿಸುವುದಿಲ್ಲ ಅಥವಾ ಸಮಗ್ರ
ಭದ್ರತಾ ಮೌಲ್ಯಮಾಪನ ಮಾಡಲಾಗಿದೆ ಎಂದು ಹೇಳುವುದಿಲ್ಲ.

## ಮೂಲಗಳು ಮತ್ತು ಆವೃತ್ತಿ ಪರಿಶೀಲನೆಗಳು

ಆ [ಇತ್ತೀಚಿನ ನಿರ್ದಿಷ್ಟೀಕರಣದ URL](https://modelcontextprotocol.io/specification/latest)
ಈ ಪರಿಶೀಲನೆಯ ಸಮಯದಲ್ಲಿ `2026-07-28.md` ಗೆ ಮರುನಿರ್ದೇಶಿತವಾಯಿತು. ಆ
[ಆವೃತ್ತಿ-ನಿರ್ದಿಷ್ಟ ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ಸ್ಥಿತಿರಹಿತ ವಿನಂತಿಗಳು, ಪತ್ತೆಹಚ್ಚುವಿಕೆ, ಫಲಿತಾಂಶದ ಮೆಟಾಡೇಟಾ, ಕ್ಯಾಶ್ ಕ್ಷೇತ್ರಗಳು ಮತ್ತು
ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ಬಳಸಿದ ದೋಷ-ಕೋಡ್ ಬದಲಾವಣೆಗಳನ್ನು ವಿವರಿಸುತ್ತದೆ.

ಅಧಿಕೃತ Python SDK ಟ್ಯಾಗ್ `v2.3.0` GitHub‌ನ Git reference API ಮೂಲಕ
ಈ ಕಮಿಟ್‌ಗೆ ಪರಿಹಾರಗೊಂಡಿತು `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
ಸ್ಥಾಪಿಸಲಾದ ಪ್ಯಾಕೇಜ್ ಈ ಆವೃತ್ತಿಯನ್ನು ವರದಿ ಮಾಡಿತು `2.3.0`. ನೋಂದಣಿ, ಪ್ರಾಂಪ್ಟ್,
ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು ಬಳಕೆಯ ಮೂಲ ಲಿಂಕ್‌ಗಳು [ಮಾದರಿ READMEಯಲ್ಲಿವೆ](samples/python/README.md).
ಕ್ಷೇತ್ರ-ನಿರ್ದಿಷ್ಟ ಫಿಕ್ಚರ್‌ಗಳು ಮತ್ತು ಸೂತ್ರವು ಮೂಲ ಬೋಧನಾ ಕೋಡ್ ಆಗಿವೆ.

ಬಾಹ್ಯ ಸಾಮರ್ಥ್ಯಗಳ ವಿವರಣೆಗಳನ್ನು ಈ ಪ್ರಕಾಶಕರ ಮೂಲಗಳೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ:

| ಪ್ರಕಾಶಕರ ರೆಪೊಸಿಟರಿ | ಪರಿಶೀಲಿಸಿದ ಪರಿಷ್ಕರಣೆ | ಮೂಲ |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ಡೈರೆಕ್ಟರಿ](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) ಮತ್ತು [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [ಹಿಂಪಡೆಯುವಿಕೆಯ ಸೂಚನೆ](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL ಮತ್ತು Microsoft 365 Agents Toolkit ಕುರಿತ ವಿವರಣೆಗಳನ್ನು
ಅವುಗಳ ಅನುಷ್ಠಾನಗಳನ್ನು ಪರಿಶೀಲಿಸಿದ ಆಧಾರದ ಮೇಲೆ ಅಲ್ಲ, Microsoft ಡೈರೆಕ್ಟರಿಯ ಆಧಾರದ ಮೇಲೆ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ.
ಹತ್ತು ಬಾಹ್ಯ ಏಕೀಕರಣಗಳಲ್ಲಿ ಯಾವುದನ್ನಾದರೂ ಚಲಾಯಿಸಲಾಗಿದೆ ಎಂದು ಹೇಳುವುದಿಲ್ಲ.

## ಸ್ಥಳೀಯ ಪರಿಶೀಲನೆಗಳನ್ನು ಮರುಉತ್ಪಾದಿಸಿ

PowerShell‌ನಲ್ಲಿ ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ:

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

ದಾಖಲಿಸಿದ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯಲ್ಲಿ, ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರೆಪೊಸಿಟರಿಗೆ ಕಮಿಟ್ ಮಾಡುವ ಬದಲು
ಸೆಷನ್‌ನ ಕಲಾಕೃತಿ ಸಂಗ್ರಹಣೆಯಲ್ಲಿ ಇರಿಸಲಾಗಿತ್ತು. ಆಜ್ಞೆಗಳು ಆ
ಪರಿಸರದ ಸಂಪೂರ್ಣ Python ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಫೈಲ್‌ನ ಮಾರ್ಗವನ್ನು ಬಳಸಿದವು; ಮೇಲಿನ ಸಂಬಂಧಿತ-ಮಾರ್ಗದ ಆವೃತ್ತಿಯು
ಕೊಡುಗೆದಾರರು ಬಳಸಬಹುದಾದ ಸಮಾನ ಕಾರ್ಯವಿಧಾನವಾಗಿದೆ.

| ಪರಿಶೀಲನೆ | ಗಮನಿಸಿದ ಫಲಿತಾಂಶ |
| --- | --- |
| ರನ್‌ಟೈಮ್ | Windows x64, CPython `3.13.17` |
| ಹೊಸ ಅವಲಂಬನೆ ಮರುಸ್ಥಾಪನೆ | ನಿರ್ಗಮನ 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | ನಿರ್ಗಮನ 0; `No broken requirements found.` |
| Python ಕಂಪೈಲೇಶನ್ | ನಿರ್ಗಮನ 0 |
| Pytest | ನಿರ್ಗಮನ 0; `9 passed` |
| ದಾಖಲಿತ ಕ್ಲೈಂಟ್ | ನಿರ್ಗಮನ 0; ಕೆಳಗೆ ಗಮನಿಸಿದ ಕ್ಷೇತ್ರಗಳು |
| Markdown ಲಿಂಟ್ | ನಿರ್ಗಮನ 0; CLI `0.24.2`, ಎಂಜಿನ್ `0.42.2` |

ಗಮನಿಸಿದ ಕ್ಲೈಂಟ್ ಕ್ಷೇತ್ರಗಳು (ಪೂರ್ಣ ಔಟ್‌ಪುಟ್ ಅಲ್ಲದ ಆಯ್ದ ಭಾಗ):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

ಆ [ಏಕೀಕರಣ ಪರೀಕ್ಷೆಗಳು](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) ಇವುಗಳನ್ನು ಸ್ಥಾಪಿಸುತ್ತವೆ:

- ಕ್ಯಾಶಿಂಗ್ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿ ಸರ್ವರ್‌ನಿಂದ ನೈಜ ಪತ್ತೆಹಚ್ಚುವಿಕೆ; ನಂತರ ಪ್ರಕಾರ-ನಿರ್ದಿಷ್ಟ
  ಸಾಮರ್ಥ್ಯ ಪರಿಶೀಲನೆಗಳು, ಸಾಧನಗಳು, ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳು.
- ಎರಡೂ ಬೆಂಬಲ ವಿಷಯಗಳು ಮತ್ತು ಮಾನವ ಪರಿಶೀಲನೆಯ ಗುರುತುಗಳು, ನಿಗದಿತ ಆರೋಗ್ಯಸೇವಾ ಫಿಕ್ಚರ್,
  ಮತ್ತು `"12.00"` ನಿರೀಕ್ಷಿತ ನಷ್ಟದ ಫಲಿತಾಂಶ.
- ಐದು ಹಣಕಾಸು ಗಡಿ ಪ್ರಕರಣಗಳು; ಅವುಗಳಲ್ಲಿ ಶೂನ್ಯ/ಮತ್ತು ಪೂರ್ಣ ನಷ್ಟದ ಮಿತಿಗಳು, ಗರಿಷ್ಠ
  ಎಕ್ಸ್‌ಪೋಶರ್ ಮತ್ತು ಅರ್ಧ ಸೆಂಟ್‌ನಲ್ಲಿ ಅರ್ಧ-ಮೇಲಕ್ಕೆ ರೌಂಡಿಂಗ್ ವರ್ತನೆ ಸೇರಿವೆ.
- ತಿಳಿಯದ/ಸಂಪನ್ಮೂಲಗಳು, ಕಾಣೆಯಾದ ಫಿಕ್ಚರ್ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು ಮತ್ತು ಹದಿನಾಲ್ಕು ಅಮಾನ್ಯ
  ಹಣಕಾಸು ಮೌಲ್ಯಗಳಿಗೆ ಸ್ಪಷ್ಟ ದೋಷಗಳು; ಅವುಗಳಲ್ಲಿ ಸೀಮಿತವಲ್ಲದ, ಋಣಾತ್ಮಕ, ವ್ಯಾಪ್ತಿಯ ಹೊರಗಿನ,
  ಅತಿನಿಖರತೆ, ತಪ್ಪು ಪ್ರಕಾರ, ವೈಜ್ಞಾನಿಕ ಸಂಕೇತ ಮತ್ತು ಕೊನೆಯ ಸಾಲು-ಬ್ರೇಕ್ ಇರುವ ಇನ್‌ಪುಟ್‌ಗಳು ಸೇರಿವೆ.
- ಕಾಣೆಯಾದ-ಸಂಪನ್ಮೂಲ JSON-RPC `-32602`.
- ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆಯಾಗಿ ಸಂಪೂರ್ಣ ದಾಖಲಿತ ಕ್ಲೈಂಟ್.
- ಆರಂಭೀಕರಣವಿಲ್ಲದೆ ಕಚ್ಚಾ stdio ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು ಪಟ್ಟಿ ಪ್ರದರ್ಶನಗಳು **ಆರಂಭೀಕರಣವಿಲ್ಲದೆ**, ಅಗತ್ಯವಿರುವ ಫಲಿತಾಂಶ
  ಮತ್ತು ಕ್ಯಾಶ್ ಕ್ಷೇತ್ರಗಳು, ಸರ್ವರ್ ಗುರುತಿನ ಮೆಟಾಡೇಟಾ ಹಾಗೂ ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿ `-32022`.

ಕಚ್ಚಾ ವಿನಂತಿಗಳು ಉನ್ನತ-ಮಟ್ಟದ ಕ್ಲೈಂಟ್‌ನ ಸೀರಿಯಲೈಸೇಶನ್‌ನಿಂದ ಸ್ವತಂತ್ರವಾಗಿವೆ.
ಇದು ಸಮಗ್ರ ಪ್ರೋಟೋಕಾಲ್ ಅನುಸರಣಾ ಪರೀಕ್ಷೆಯಲ್ಲ.

## ಸ್ವತಂತ್ರ Inspector CLI ಪರಿಶೀಲನೆ

2026-12-03ರಂದು ಅಧಿಕೃತ Inspector CLI ಈ ಆವೃತ್ತಿಯನ್ನು ವರದಿ ಮಾಡಿತು `2.17.0` ಮತ್ತು
ಹೊಸ ಸರ್ವರ್‌ನ ಸಾಧನಗಳನ್ನು ಯಶಸ್ವಿಯಾಗಿ ಪಟ್ಟಿ ಮಾಡಿ ಕರೆಮಾಡಿತು **ಆಧುನಿಕ** ಮೋಡ್‌ನಲ್ಲಿ.
ಓದಲು-ಮಾತ್ರದ ಮೂಲ ಚೆಕ್‌ಔಟ್ ಅನ್ನು ಈ ಆವೃತ್ತಿಯಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಯಿತು
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js ಈ ಆವೃತ್ತಿಯನ್ನು ವರದಿ ಮಾಡಿತು `v26.14.0`. ಇದು ಆ **ಮೂಲದಿಂದ ನಿರ್ಮಿಸಿದ CLIಗೆ**,
ಸಾಕ್ಷ್ಯವಾಗಿದೆ; ಪ್ರಕಟಿತ npm ಪ್ಯಾಕೇಜ್, ಬ್ರೌಸರ್ UI ಅಥವಾ Inspector ಟ್ರೀಯ ಪರಿಶೀಲನೆಗೆ ಅಲ್ಲ.

ಎರಡೂ ಆವಾಹನೆಗಳು ಶೂನ್ಯ ನಿರ್ಗಮನ ಸ್ಥಿತಿಯೊಂದಿಗೆ ಮುಗಿದವು. `tools/list` ಮೂರು ಸಾಧನಗಳನ್ನು ಹಿಂತಿರುಗಿಸಿತು:
`lookup_support_article`, `get_training_case`, ಮತ್ತು `estimate_demo_expected_loss`.
ಕರೆ ಮಾಡಿದಾಗ `estimate_demo_expected_loss` ಹಿಂತಿರುಗಿಸಿತು `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, ಮತ್ತು `formula_version="demo-el-v1"`.

ಕೆಳಗಿನ ಆಜ್ಞೆಗಳು ಮೇಲಿನ ಅದೇ Python ಪರಿಸರವನ್ನು ಬಳಸುತ್ತವೆ. ಹೊಂದಿಸಿ `$node` ಇದಕ್ಕೆ
Node ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಫೈಲ್, `$inspector` ಮೂಲ ಬಿಲ್ಡ್‌ನ
`clients\cli\build\index.js`ಗೆ, ಮತ್ತು `$artifacts` ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಖಾಸಗಿ ತಾತ್ಕಾಲಿಕ
ಡೈರೆಕ್ಟರಿಗೆ; ಅದರಲ್ಲಿ `inspector-client.json` ಇರಬೇಕು `{}`. ಸಂರಚನೆ ಮತ್ತು ಸ್ಥಿತಿ ಆ
ತಾತ್ಕಾಲಿಕ ಡೈರೆಕ್ಟರಿಯಲ್ಲೇ ಇರುತ್ತವೆ; ಬೇರೆ ಬಳಕೆದಾರರ Inspector ಸಂರಚನೆಯಲ್ಲಿ ಅಲ್ಲ.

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
ಕೀ/ಮೌಲ್ಯ ಪರಿವರ್ತನೆಗೆ ಅವಲಂಬಿಸುವುದಿಲ್ಲ. ಪ್ರತಿಯೊಂದು ಆಜ್ಞೆಯೂ ತನ್ನದೇ stdio ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ.
ದಾಖಲಿಸಿದ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯಲ್ಲಿ ಸಂಪೂರ್ಣ ಫಲಿತಾಂಶದ JSON ಫೈಲ್‌ಗಳು ಮತ್ತು ಅವುಗಳಿಗೆ ಹೊಂದುವ
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, ಮತ್ತು
`module07-inspector-loss.stderr.log` ಸೆಷನ್‌ನ ಕಲಾಕೃತಿ ಸಂಗ್ರಹಣೆಯಲ್ಲಿ ಉಳಿಸಲಾಯಿತು. ಪಾರ್ಸ್ ಮಾಡಿದ
ಫಲಿತಾಂಶಗಳಲ್ಲಿ ನಿಖರವಾಗಿ ಮೂರು ಸಾಧನಗಳಿವೆಯೇ ಮತ್ತು ಕೃತಕ
ನಿರೀಕ್ಷಿತ ನಷ್ಟದ ಫಲಿತಾಂಶ ಯಶಸ್ವಿಯಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಲಾಯಿತು; ಅದರ ಮೌಲ್ಯ `"12.00"`.

ಇದು ಸ್ಥಳೀಯ ಸರ್ವರ್‌ಗೆ ಮಾತ್ರ ಹೆಚ್ಚುವರಿ ಕ್ಲೈಂಟ್-ಅಡ್ಡ ಸಾಕ್ಷ್ಯವನ್ನು ಒದಗಿಸುತ್ತದೆ. ಇದು
ಬಾಹ್ಯ ಏಕೀಕರಣಗಳು, HTTP, UI ಕಾರ್ಯವಿಧಾನಗಳು ಅಥವಾ ಸಂಪೂರ್ಣ ಪ್ರೋಟೋಕಾಲ್ ಅನುಸರಣೆಯನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.

## ಮಿತಿಗಳು ಮತ್ತು ಮುಂದುವರಿಯುವ ಪರಿಶೀಲನೆ

**ಪರಿಶೀಲಿಸದವು:** HTTP ಸಾರಿಗೆ ಮತ್ತು ಹೆಡರ್‌ಗಳು, ದೂರಸ್ಥ OAuth/ಅಧಿಕಾರೀಕರಣ, ಕ್ಲೌಡ್
ನಿಯೋಜನೆ, ಬ್ರೌಸರ್ ಕಾರ್ಯವಿಧಾನಗಳು, EHR/ಡೇಟಾಬೇಸ್ ಏಕೀಕರಣಗಳು, ಪ್ರೊವೈಡರ್ ಕರೆಗಳು,
ವೈದ್ಯಕೀಯ ಪರಿಣಾಮಕಾರಿತ್ವ, ಅಪಾಯ-ಮಾದರಿಯ ಮಾನ್ಯತೆ, ಅನುಸರಣೆ, ಬಾಹ್ಯ ಸರ್ವರ್‌ಗಳ
ಪರಿಷ್ಕರಣೆಗಳು, Windows ಅಲ್ಲದ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಮತ್ತು CPython ಹೊರತುಪಡಿಸಿದ ಇತರ ರನ್‌ಟೈಮ್ ಆವೃತ್ತಿಗಳು
`3.13.17`. ಸ್ಥಳೀಯ ಫಿಕ್ಚರ್ ಪರೀಕ್ಷೆಗಳಿಗೆ ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಅಗತ್ಯವಿರಲಿಲ್ಲ ಅಥವಾ ಪರೀಕ್ಷಿಸಲ್ಪಡಲಿಲ್ಲ.

ಅವಲಂಬನೆಗಳಿಗೆ ನೇರ ಆವೃತ್ತಿಗಳನ್ನು ಪಿನ್ ಮಾಡಲಾಗಿದೆ; ಅವು ಸಂಪೂರ್ಣ ಟ್ರಾನ್ಸಿಟಿವ್ ಲಾಕ್‌ಫೈಲ್ ಅಲ್ಲ.
ಭವಿಷ್ಯದ ಪ್ಯಾಕೇಜ್ ಲಭ್ಯತೆ ಮತ್ತು ಹೊಸ ಪರಿಸರದಲ್ಲಿ ಮುಂದಿನ ಮರುಸ್ಥಾಪನೆಗಳಿಗೆ ಹೊಸ ಸಾಕ್ಷ್ಯ ಅಗತ್ಯ.
ಈ ಪರಿಶೀಲನೆಗಳಲ್ಲಿ ಉತ್ತೀರ್ಣರಾಗುವುದರಿಂದ ಭವಿಷ್ಯದ ನವೀನತೆ ಅಥವಾ ಸುರಕ್ಷತೆ ಸ್ಥಾಪಿತವಾಗುವುದಿಲ್ಲ.

ಪರಿಶೀಲನಾ ಒಪ್ಪಂದವು `requirements-test.txt`, ಮೇಲಿನ pytest
ಆಜ್ಞೆ ಮತ್ತು ದಾಖಲಿತ ಕ್ಲೈಂಟ್ ಆಜ್ಞೆಯನ್ನು ಒಳಗೊಂಡಿದೆ. ಇದನ್ನು
ಸಮನ್ವಯಗೊಳಿಸುವ ಮೂಲ-CI ಮಾಲೀಕರಿಗೆ ಒದಗಿಸಲಾಗಿದೆ; ಈ ಮಾಡ್ಯೂಲ್‌ಗೆ ಮಾತ್ರ ಸೀಮಿತವಾದ ಬದಲಾವಣೆಯು ಮೂಲ ವರ್ಕ್‌ಫ್ಲೋಗಳನ್ನು ಸಂಪಾದಿಸುವುದಿಲ್ಲ
ಅಥವಾ ಆ ವರ್ಕ್‌ಫ್ಲೋಗಳು ಕಾರ್ಯನಿರ್ವಹಿಸಿವೆ ಎಂದು ಹೇಳುವುದಿಲ್ಲ.

ಸಾಮಾನ್ಯ ಸ್ವಯಂಚಾಲಿತ ಮರುಅನುವಾದ ಅಗತ್ಯವಿರುವ ಇಂಗ್ಲಿಷ್ ಬದಲಾವಣೆಗಳು:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, ಮತ್ತು
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
ಇದರ ಅಡಿಯಲ್ಲಿ ಯಾವುದೇ ಫೈಲ್‌ಗಳನ್ನು `translations/` ಅಥವಾ `translated_images/` ಬದಲಾಯಿಸಲಾಗಿಲ್ಲ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
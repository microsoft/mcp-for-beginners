# ಕೌಶಲ್ಯಗಳು, ಸರ್ವರ್ ಕಾರ್ಡ್‌ಗಳು ಮತ್ತು ಈವೆಂಟ್‌ಗಳ ಹೋಲಿಕೆ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಕೌಶಲ್ಯಗಳು, ಸರ್ವರ್ ಕಾರ್ಡ್‌ಗಳು ಮತ್ತು ಈವೆಂಟ್‌ಗಳು ಅಧಿಕೃತ MCP ವಿಸ್ತರಣೆಗಳಾಗಿವೆ. ಈ ಮೂರೂ
ಇವೆ **ಬೀಟಾ**: "ನೈಜ ಬಳಕೆಯನ್ನು ಸ್ವಾಗತಿಸಲಾಗುತ್ತದೆ. ಹಿಂದುಳಿದ ಹೊಂದಾಣಿಕೆಯನ್ನು ಮುರಿಯುವ ಬದಲಾವಣೆಗಳನ್ನು ದಾಖಲಿಸಲಾಗುತ್ತದೆ.” ಪ್ರತಿಯೊಂದನ್ನೂ
ಅಲ್ಲದ ಯಾವುದೋ ಒಂದೆಂದು ತಪ್ಪಾಗಿ ಗ್ರಹಿಸುವುದು ಸುಲಭ, ಮತ್ತು ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಏನನ್ನಾದರೂ ಮಾಡಲು ಅನುಮತಿ ನೀಡುವುದಿಲ್ಲ.
ಈ ಪುಟವು ಪ್ರತಿಯೊಂದು ಯಾವುದನ್ನು ಪ್ರಮಾಣೀಕರಿಸುತ್ತದೆ, ಅದರ ಹರಿವು ಹೇಗೆ
ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಮತ್ತು ಅದು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ ಎಂಬುದನ್ನು ತಿಳಿಸುತ್ತದೆ.

ಒಂದು ಹೋಟೆಲ್ ಅನ್ನು ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ. ಮುಂಭಾಗದ ಮೇಜಿನ ಸಿಬ್ಬಂದಿ ನಿಮಗೆ ನೀಡುವ,
ಅದನ್ನು ನೀಡಿದ ಮೇಜಿನ ಮುದ್ರೆ ಹೊಂದಿರುವ ಮುದ್ರಿತ ಕಾರ್ಯವಿಧಾನವೇ ಕೌಶಲ್ಯ. ಸರ್ವರ್ ಕಾರ್ಡ್ ಎಂದರೆ
ಹೊರಭಾಗದಲ್ಲಿರುವ ಸೂಚನಾ ಫಲಕ. ಪಾರ್ಸೆಲ್ ಬಂದಾಗ ಮೇಜಿನಿಂದ ನಿಮ್ಮ ಕೊಠಡಿಗೆ ಮಾಡುವ ಫೋನ್ ಕರೆ ಒಂದು ಈವೆಂಟ್. ನೀವು
ಅದನ್ನು ಅನುಸರಿಸುವ ಮೊದಲು ಕಾರ್ಯವಿಧಾನವನ್ನು ಓದುತ್ತೀರಿ, ಫಲಕದಲ್ಲಿರುವುದನ್ನು ಮೇಜಿನಲ್ಲಿರುವ ವ್ಯಕ್ತಿಯೊಂದಿಗೆ
ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸುತ್ತೀರಿ, ಆದರೂ ಪಾರ್ಸೆಲ್‌ಗಾಗಿ ಕೆಳಗೆ ಹೋಗಬೇಕೇ ಎಂಬುದನ್ನು ನೀವೇ ನಿರ್ಧರಿಸುತ್ತೀರಿ.

ವಿಸ್ತರಣೆಗಳು ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ನಿಷ್ಕ್ರಿಯವಾಗಿರುತ್ತವೆ. ಸರ್ವರ್ ಒಂದು ವಿಸ್ತರಣೆಯನ್ನು ಹೀಗೆ ಜಾಹೀರಾತು ಮಾಡುತ್ತದೆ
`server/discover`ನಲ್ಲಿ, ಮತ್ತು ಕ್ಲೈಂಟ್ ಅದಕ್ಕೆ ಆಯ್ಕೆ ನೀಡಿ ಆ
ಜಾಹೀರಾತನ್ನು ನೋಡಿದ ನಂತರವೇ ಅದನ್ನು ಬಳಸುತ್ತದೆ. ಈ ಪ್ರಯೋಗಾಲಯವು ನಿಗದಿಪಡಿಸಿರುವ Python SDK `mcp==2.3.0`ನಲ್ಲಿ, ಈ ಮೂರರಲ್ಲಿ ಯಾವುದಕ್ಕೂ ಅಂತರ್ನಿರ್ಮಿತ
ಬೆಂಬಲವಿಲ್ಲ: ಇದರ ಮೂಲದಲ್ಲಿ ಹುಡುಕಿದಾಗ ಯಾವುದೇ `skills/list`,
`skills/get`, `events/list`, `events/poll`ಅಥವಾ `server-card`ಸಿಗುವುದಿಲ್ಲ. ಅದಕ್ಕಾಗಿಯೇ
ಈ ಪುಟದಲ್ಲಿರುವ ಏಕೈಕ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಭಾಗವೆಂದರೆ ಸರ್ವರ್ ಕಾರ್ಡ್ ಆಯ್ಕೆಯಾಗಿದೆ; ಪ್ರಯೋಗಾಲಯವು ಅದನ್ನು
ಕೈಯಾರೆ ಅಳವಡಿಸಿದೆ.

## ಒಂದು ನೋಟದಲ್ಲಿ

| | ಕೌಶಲ್ಯಗಳು | ಸರ್ವರ್ ಕಾರ್ಡ್‌ಗಳು | ಈವೆಂಟ್‌ಗಳು |
| --- | --- | --- | --- |
| **ವಿಸ್ತರಣೆ** | `io.modelcontextprotocol/skills` | MCP ಸರ್ವರ್ ಕಾರ್ಡ್, ಮಾಧ್ಯಮ ಪ್ರಕಾರ `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **ಹಂತ** | ಬೀಟಾ, ಗುರಿ ಇನ್ನೂ ತಿಳಿಸಿಲ್ಲ | ಬೀಟಾ, ಗುರಿ ಇನ್ನೂ ತಿಳಿಸಿಲ್ಲ | ಬೀಟಾ, ಗುರಿ ಇನ್ನೂ ತಿಳಿಸಿಲ್ಲ |
| **ರಿಂದ ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನದಲ್ಲಿ ಬೀಟಾ ಎಂದು ಗುರುತಿಸಲಾಗಿದೆ** | 2026-10-29 (ನಿರ್ದಿಷ್ಟ ವಿವರಣೆಯೂ ಆ ದಿನಕ್ಕೆ ಸ್ಥಳಾಂತರಗೊಂಡಿದ್ದರಿಂದ `specification/beta/` ಆ ದಿನ) | 2026-10-29 | 2026-11-20 (ನಿರ್ದಿಷ್ಟ ವಿವರಣೆಯನ್ನು 2026-11-19 ರಂದು ಬೀಟಾ ಹಂತದಲ್ಲಿ ಸೇರಿಸಲಾಯಿತು) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), ಅಂತಿಮ. 2026-04-23 ರಂದು ತೆರೆಯಲಾಯಿತು, 2026-09-13 ರಂದು ವಿಲೀನಗೊಳಿಸಲಾಯಿತು. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), ಅಂತಿಮ. 2026-01-21 ರಂದು ತೆರೆಯಲಾಯಿತು, 2026-10-06 ರಂದು ವಿಲೀನಗೊಳಿಸಲಾಯಿತು. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), ಅಂತಿಮ. 2026-10-05 ರಂದು ತೆರೆಯಲಾಯಿತು, 2026-11-19 ರಂದು ವಿಲೀನಗೊಳಿಸಲಾಯಿತು. |
| **ಇದು ಪ್ರಮಾಣೀಕರಿಸುವುದು** | MCP ಮೂಲಕ Agent Skills ಒದಗಿಸುವುದು: `skills/list`, `skills/get`, ಐಚ್ಛಿಕ `resources/directory/read`, ಮತ್ತು ಮುಂಭಾಗದ ಮಾಹಿತಿ ಜೊತೆಗೆ ಫೈಲ್ ಡೈಜೆಸ್ಟ್‌ಗಳ ಮ್ಯಾನಿಫೆಸ್ಟ್ ಹೊಂದಿರುವ ಕೌಶಲ್ಯದ ನಮೂದು. ಫೈಲ್‌ಗಳನ್ನು ಹೀಗೆ ಓದಲಾಗುತ್ತದೆ `resources/read`. | ನೀವು ಸಂಪರ್ಕಿಸುವ ಮೊದಲು ಒಂದು ಸರ್ವರ್‌ನ ಗುರುತು ಮತ್ತು ಸಂಪರ್ಕದ ವಿವರಗಳನ್ನು ವಿವರಿಸುವ JSON ಡಾಕ್ಯುಮೆಂಟ್; ಇದನ್ನು ಇಲ್ಲಿ AI Catalog ಮೂಲಕ ಹುಡುಕಬಹುದು `/.well-known/ai-catalog.json` | ವಾದಗಳೊಂದಿಗೆ ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಈವೆಂಟ್‌ಗಳಿಗೆ ಚಂದಾದಾರರಾಗುವುದು: `events/list`, ನಂತರ ಪೋಲ್ (`events/poll`), ಪುಶ್ (`events/stream`), ಅಥವಾ ವೆಬ್‌ಹುಕ್ (`events/subscribe`) ಮರುಪ್ರಾರಂಭಿಸಬಹುದಾದ ಕರ್ಸರ್‌ನೊಂದಿಗೆ ವಿತರಣೆ |
| **ಇದನ್ನು ಒದಗಿಸುವವರು** | ನಿಮ್ಮ MCP ಸಂಪರ್ಕದ ಮೂಲಕ ಸಂಪರ್ಕಿತ MCP ಸರ್ವರ್ | HTTP ಮೂಲದಲ್ಲಿರುವ ಸರ್ವರ್ ನಿರ್ವಾಹಕರು. ಕ್ಯಾಟಲಾಗ್ ಇತರ ಡೊಮೇನ್‌ಗಳ ಕಾರ್ಡ್‌ಗಳಿಗೆ ಸೂಚಿಸಬಹುದು. | ಮೇಲ್ ಅಥವಾ ಘಟನೆಗಳಂತಹ ಅಪ್‌ಸ್ಟ್ರೀಮ್ ವ್ಯವಸ್ಥೆಯನ್ನು ಸೇತುವೆಗೊಳಿಸುವ ಸಂಪರ್ಕಿತ MCP ಸರ್ವರ್ |
| **ನೀವು ಇದನ್ನು ಓದುವ ಸಂದರ್ಭ** | ಇದರ ನಂತರ `server/discover` ವಿಸ್ತರಣೆಯನ್ನು ಜಾಹೀರಾತು ಮಾಡುತ್ತದೆ; ಹೋಸ್ಟ್ ತನ್ನ ಕೌಶಲ್ಯಗಳ ಪಟ್ಟಿಯನ್ನು ರಚಿಸುವಾಗ ಅಥವಾ ಮಾದರಿ ಅಥವಾ ಬಳಕೆದಾರರು ಕೌಶಲ್ಯವನ್ನು ಆಯ್ಕೆಮಾಡುವಾಗ | ದೂರಸ್ಥ HTTP ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸುವ ಮೊದಲು, ಉದಾಹರಣೆಗೆ ಸಂಪರ್ಕವನ್ನು ಸಂರಚಿಸಲು | ಇದರ ನಂತರ `server/discover` ವಿಸ್ತರಣೆಯನ್ನು ಜಾಹೀರಾತು ಮಾಡುತ್ತದೆ; ನೀವು ಚಂದಾದಾರರಾದಾಗ ಮತ್ತು ಪ್ರತಿ ಬಾರಿ ಈವೆಂಟ್ ಬಂದಾಗ |
| **ಇದು ಸಾಬೀತುಪಡಿಸದಿರುವುದು** | ಕೌಶಲ್ಯ ಸುರಕ್ಷಿತವಾಗಿದೆ ಅಥವಾ ನೀವು ಭಾವಿಸುವವರೇ ಅದನ್ನು ಬರೆದಿದ್ದಾರೆ ಎಂಬುದನ್ನು ಇದು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ. ಡೈಜೆಸ್ಟ್‌ಗಳು ಫೈಲ್ ನಮೂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ ಎಂದು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ; ಆದರೆ ಇವೆರಡೂ ವಿಶ್ವಾಸಾರ್ಹವೆಂದು ಅಲ್ಲ. ಕೌಶಲ್ಯದ ಹೆಸರು ಕರ್ತೃತ್ವ ಅಥವಾ ಅನುಮೋದನೆಯನ್ನು ಸೂಚಿಸುವುದಿಲ್ಲ. | ಇದರಲ್ಲಿ ಯಾವುದೂ ಅಧಿಕೃತವಲ್ಲ. ಭದ್ರತೆ ಅಥವಾ ಪ್ರವೇಶ-ನಿಯಂತ್ರಣ ನಿರ್ಧಾರಗಳಿಗೆ ಕ್ಲೈಂಟ್‌ಗಳು ಕಾರ್ಡ್‌ನ ವಿಷಯವನ್ನು ಅಧಿಕೃತವೆಂದು ಪರಿಗಣಿಸಬಾರದು. ಪ್ರತಿ ಬಳಕೆದಾರನಿಗೆ ವಿಸ್ತರಣೆಯ ಬೆಂಬಲ ಬದಲಾಗಬಹುದು. ಕಾರ್ಡ್‌ನಲ್ಲಿ ಯಾವುದೇ ಟೂಲ್‌ಗಳ ಪಟ್ಟಿ ಇರುವುದಿಲ್ಲ. | ಪೇಲೋಡ್ ನಿಜ ಅಥವಾ ಸುರಕ್ಷಿತ ಎಂಬುದನ್ನು ಇದು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ. ಟೂಲ್ ಫಲಿತಾಂಶಗಳಂತೆ ಪೇಲೋಡ್‌ಗಳೂ ವಿಶ್ವಾಸಾರ್ಹವಲ್ಲ. ಈವೆಂಟ್ ಸ್ವೀಕರಿಸುವುದರಿಂದ ಏಜೆಂಟ್‌ಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸಲು ಎಂದಿಗೂ ಅಧಿಕಾರ ದೊರೆಯುವುದಿಲ್ಲ. |
| **ಇದಕ್ಕೆ ಸಮಾನವಲ್ಲ** | ಉದಾಹರಣೆಗೆ ಮಾರಾಟಗಾರರ ಕೌಶಲ್ಯಗಳು, [Microsoft Foundry ಏಜೆಂಟ್‌ಗಳಲ್ಲಿನ ಕೌಶಲ್ಯಗಳು (ಪೂರ್ವವೀಕ್ಷಣೆ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), ಇವುಗಳನ್ನು ನೀವು ಆ ಉತ್ಪನ್ನದೊಳಗೆ ರಚಿಸಿ ಆವೃತ್ತಿಗೊಳಿಸುತ್ತೀರಿ. ಹೋಸ್ಟ್‌ಗಳು MCP ಮೂಲಕ ಒದಗಿಸಲಾದ ಕೌಶಲ್ಯವನ್ನು ಅನುಕರಿಸಲು ಬಿಡಬಾರದ ಸ್ಥಳೀಯ ಫೈಲ್‌ಸಿಸ್ಟಮ್ ಕೌಶಲ್ಯಗಳು. ಮಾದರಿಗೆ ಸೂಚನೆ ನೀಡುವುದಕ್ಕೆ ಬದಲಾಗಿ ಸರ್ವರ್‌ನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಟೂಲ್. | ರೆಜಿಸ್ಟ್ರಿ `server.json`, ಅದರಲ್ಲಿ ಪ್ರಕಾಶಕರು ದೃಢೀಕೃತ ನೇಮ್‌ಸ್ಪೇಸ್ ಅಡಿಯಲ್ಲಿ MCP Registry ಗೆ ಸಲ್ಲಿಸುತ್ತಾರೆ. `server/discover`, ಇದು ಸಕ್ರಿಯವಾಗಿದ್ದು ಪ್ರತಿ ಸಂಪರ್ಕಕ್ಕೆ ಅನ್ವಯಿಸುತ್ತದೆ. ನಿಮಗೆ ಕರೆ ಮಾಡಲು ಅನುಮತಿಸಲಾದ ಟೂಲ್‌ಗಳ ಪ್ರತಿ-ಬಳಕೆದಾರ ಕ್ಯಾಟಲಾಗ್. | `notifications/tools/list_changed` ಮತ್ತು ಉಳಿದ `list_changed` ಕುಟುಂಬ; ಇವು ಪಟ್ಟಿಯೊಂದು ಬದಲಾಗಿದೆ ಎಂದಷ್ಟೇ ತಿಳಿಸುತ್ತವೆ, ಯಾವುದೇ ವಾದ, ಪೇಲೋಡ್ ಅಥವಾ ಕರ್ಸರ್ ಅನ್ನು ಹೊಂದಿರುವುದಿಲ್ಲ. `notifications/resources/updated`. ಕ್ಲೈಂಟ್ ಸ್ವತಃ ಪ್ರಾರಂಭಿಸಿದ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡುವ Tasks. |
| **ಇದರಲ್ಲಿನ ಬೆಂಬಲ `mcp==2.3.0`** | ಯಾವುದೂ ಇಲ್ಲ | ಯಾವುದೂ ಇಲ್ಲ. ಈ ಪ್ರಯೋಗಾಲಯವು ತನ್ನದೇ ಕೋಡ್ ಬಳಸಿ ಕಾರ್ಡ್‌ಗಳನ್ನು ತಂದು ಪರಿಶೀಲಿಸುತ್ತದೆ. | ಯಾವುದೂ ಇಲ್ಲ |
| **ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ** | ಇಲ್ಲಿ ಹೋಲಿಸಲಾಗಿದೆ, ಕಾರ್ಯಗತಗೊಳಿಸಿಲ್ಲ | ಇದು [ಬೀಟಾ ಆಯ್ಕೆ](README.md#elective-check-a-server-card-against-serverdiscover) | ಇಲ್ಲಿ ಹೋಲಿಸಲಾಗಿದೆ, ಕಾರ್ಯಗತಗೊಳಿಸಿಲ್ಲ |

ರೆಜಿಸ್ಟ್ರಿ ಪಟ್ಟಿ, ಸರ್ವರ್ ಕಾರ್ಡ್, `server/discover`, ಮತ್ತು `tools/list`
ಇವುಗಳನ್ನು ಅಕ್ಕಪಕ್ಕದಲ್ಲಿ ಹೋಲಿಸಲು ನೋಡಿ
[ಸರ್ವರ್ ಬಗ್ಗೆ ತಿಳಿದುಕೊಳ್ಳುವ ನಾಲ್ಕು ವಿಧಾನಗಳು](README.md#four-ways-to-learn-about-a-server).

## ಮೂಲಕ್ಕೆ ಬದ್ಧವಾದ ಕೌಶಲ್ಯಗಳ ಅನ್ವೇಷಣೆ

ಕೌಶಲ್ಯದ ಗುರುತು ಎಂದರೆ ಅದನ್ನು ಒದಗಿಸಿದ ಸರ್ವರ್‌ಗೆ ಹೋಸ್ಟ್ ನೀಡಿದ ಲೇಬಲ್ ಮತ್ತು ಅದರ URI
ಇವೆರಡರ ಜೋಡಿ. ಎರಡು ಸರ್ವರ್‌ಗಳು ಒಂದೇ
`skill://refunds/SKILL.md`ಅನ್ನು ಒದಗಿಸಬಹುದು; ಅವು ಪರಸ್ಪರ ಸಂಬಂಧವಿಲ್ಲದ ಎರಡು ಕೌಶಲ್ಯಗಳಾಗಿರುತ್ತವೆ.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. ಸರ್ವರ್ ಘೋಷಿಸುತ್ತದೆ `resources` ಮತ್ತು `io.modelcontextprotocol/skills` ರಲ್ಲಿ
   `server/discover`ಎಂದು ಘೋಷಣೆಯನ್ನು ಕಂಡ ನಂತರವೇ ಕ್ಲೈಂಟ್‌ಗಳು ಕರೆ ಮಾಡುತ್ತವೆ `skills/list` ಮತ್ತು `skills/get` ಮಾತ್ರ
   ಅವು ಆ ಘೋಷಣೆಯನ್ನು ನೋಡಿದರೆ.
2. `skills/list` ಪ್ರತಿ ಕೌಶಲ್ಯದ ಮುಂಭಾಗದ ಮಾಹಿತಿ ಮತ್ತು ಅದರ ಫೈಲ್‌ಗಳ ಸಂಪೂರ್ಣ ಮ್ಯಾನಿಫೆಸ್ಟ್ ಅನ್ನು
   SHA-256 ಡೈಜೆಸ್ಟ್‌ಗಳು ಮತ್ತು ಗಾತ್ರಗಳೊಂದಿಗೆ ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಹೋಸ್ಟ್‌ಗೆ URI ಮಾತ್ರ ಇದ್ದಾಗ,
   `skills/get` ಆ ಒಂದೇ ನಮೂದನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ತಿಳಿದಿಲ್ಲದ URI ಇದ್ದರೆ `-32602`.
3. ಹೋಸ್ಟ್ ಪಟ್ಟಿ ಮಾಡಲಾದ ಫೈಲ್ ಅನ್ನು ಓದುವಾಗ, ಅದು ಗಾತ್ರ ಮತ್ತು ಡೈಜೆಸ್ಟ್ ಅನ್ನು ಪರಿಶೀಲಿಸಲೇಬೇಕು, ಮತ್ತು
   ಹೊಂದಿಕೆಯಾಗದ ವಿಷಯವನ್ನು ಬಳಸಬಾರದು. ಅದು ನಮೂದಿನಲ್ಲಿರುವ
   `SKILL.md` ಮುಂಭಾಗದ ಮಾಹಿತಿಯನ್ನೂ ಹೋಲಿಸಬೇಕು.
4. ಹೋಸ್ಟ್‌ಗಳು ಕೌಶಲ್ಯದ ವಿಷಯವು ಮಾದರಿಯ ಸಂದರ್ಭಕ್ಕೆ ಪ್ರವೇಶಿಸುವ ಸ್ಥಳದಲ್ಲೇ ಅದರ ಮೂಲ ಸರ್ವರ್ ಅನ್ನು ಗುರುತಿಸಲೇಬೇಕು, ಮತ್ತು ಸರ್ವರ್‌ಗಳನ್ನು ಹೋಸ್ಟ್ ನಿಯೋಜಿಸಿದ ಲೇಬಲ್ ಮೂಲಕ ಗುರುತಿಸಬೇಕು,
   ಇದರಿಂದ
   ಅಲ್ಲ. `serverInfo.name`.
5. ಹೋಸ್ಟ್ ಅನುಮೋದನೆಯನ್ನು ಉಳಿಸಿಕೊಂಡರೆ, ಅದನ್ನು ನಮೂದಿನಲ್ಲಿರುವ ಪ್ರತಿಯೊಂದು `uri` ಮತ್ತು
   `digest` ಗಳಿಗೆ ಬದ್ಧಗೊಳಿಸಲೇಬೇಕು. ಬೇರೆ ಸಮೂಹವಿದ್ದರೆ ಅನುಮೋದನೆ ಹಿಂಪಡೆಯಲ್ಪಡುತ್ತದೆ, ಮತ್ತು
   ಲೋಡ್ ಮಾಡುವ ಅಥವಾ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಮೊದಲು ಹೋಸ್ಟ್ ಮತ್ತೆ ಕೇಳಲೇಬೇಕು.

ಅನ್ವೇಷಣೆ ಎಂದರೆ ಅನುಮತಿ ಅಲ್ಲ. ಹೋಸ್ಟ್‌ಗಳು ಕೌಶಲ್ಯದ ವಿಷಯವನ್ನು ವಿಶ್ವಾಸಾರ್ಹವಲ್ಲದ ಇನ್‌ಪುಟ್ ಎಂದು ಪರಿಗಣಿಸಲೇಬೇಕು
ಮತ್ತು ಅದನ್ನು ಇತರ ಸಂದರ್ಭಗಳಿಗಿಂತ ಹೆಚ್ಚಿನ ಅಧಿಕಾರ ಹೊಂದಿದೆ ಎಂದು ಪರಿಗಣಿಸಬಾರದು. ಹೋಸ್ಟ್‌ನಲ್ಲಿನ ಕೋಡ್
ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಮತ್ತು `allowed-tools` ಫೀಲ್ಡ್‌ಗೆ ಪ್ರತಿ ಕೌಶಲ್ಯಕ್ಕೂ ಸ್ಪಷ್ಟ ಅನುಮೋದನೆ ಅಗತ್ಯ. ಈ
ನಿರ್ದಿಷ್ಟ ವಿವರಣೆಯು ಹೋಸ್ಟ್‌ಗಳಿಗೆ ಅನುಮೋದನೆ ಸಿಗುವವರೆಗೆ ಲೋಡ್ ಮಾಡುವುದನ್ನೇ ತಡೆಯಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ; ಈ ಪ್ರಯೋಗಾಲಯದ ಕ್ರಮವೆಂದರೆ
ಹಾಗೆ ಮಾಡುವುದು ಮತ್ತು ಮ್ಯಾನಿಫೆಸ್ಟ್ ಬದಲಾದಾಗಲೆಲ್ಲ ಮತ್ತೆ ಕೇಳುವುದು.

ಈ [ಕೌಶಲ್ಯಗಳ ಆಯ್ಕೆ](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
ನಲ್ಲಿ ದಾಖಲಿತ ಸ್ನ್ಯಾಪ್‌ಶಾಟ್‌ಗಳ ವಿರುದ್ಧ ಸಂಖ್ಯೆಯಿರುವ ಪ್ರತಿಯೊಂದು ಹಂತವನ್ನೂ ಪರೀಕ್ಷಿಸುತ್ತದೆ
`SkillsElectiveTests` ರಲ್ಲಿ
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ ಸಕ್ರಿಯ `skills/list` ಸರ್ವರ್ ಇಲ್ಲ.

## ಸಾರ್ವಜನಿಕ ಸರ್ವರ್ ಕಾರ್ಡ್ ಪಡೆಯುವುದು

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. ಡೊಮೇನ್ ಮಟ್ಟದಲ್ಲಿ ಅನ್ವೇಷಣೆ ಮಾಡುವ ಕ್ಲೈಂಟ್‌ಗಳು ಇದನ್ನು ಪ್ರಯತ್ನಿಸಬೇಕು
   `/.well-known/ai-catalog.json`.
2. ಸರ್ವರ್ ಕಾರ್ಡ್ ನಮೂದಿನಲ್ಲಿ ಒಂದು `identifier`ಇರುತ್ತದೆ, ಒಂದು `type` ಇರುತ್ತದೆ
   `application/mcp-server-card+json`ಇಂದ ನಿಖರವಾಗಿ ಒಂದಿರುತ್ತದೆ `url` ಅಥವಾ `data`.
3. ಕ್ಲೈಂಟ್ ಈ ಹೆಡರ್ ಅನ್ನು ಕಳುಹಿಸಬೇಕು `Accept: application/mcp-server-card+json` ಅದು
   ಕಾರ್ಡ್ ಪಡೆಯುವಾಗ. ಸರ್ವರ್ ತನ್ನ ಕಾರ್ಡ್ ಅನ್ನು ಇಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಬಹುದು
   `<streamable-http-url>/server-card`.
4. ಹೋಸ್ಟ್ ಮಾಡಿದ ಕಾರ್ಡ್‌ಗಳು ಉತ್ಪಾದನಾ ಪರಿಸರದಲ್ಲಿ HTTPS ಬಳಸಲೇಬೇಕು. HTTP ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿಗೆ ಮಾತ್ರ
   ಅನ್ವಯಿಸುತ್ತದೆ; ಅದಕ್ಕಾಗಿಯೇ ಈ ಆಯ್ಕೆಯು `127.0.0.1`.
5. ನಲ್ಲೇ ಉಳಿಯುತ್ತದೆ. ಕ್ಲೈಂಟ್‌ಗಳು ಕಾರ್ಡ್‌ನ ಹೇಳಿಕೆಗಳನ್ನು ಸಕ್ರಿಯ ಸಂಪರ್ಕದೊಂದಿಗೆ ಪರಿಶೀಲಿಸಬೇಕು ಮತ್ತು
   ಅವು ಭಿನ್ನವಾಗಿದ್ದರೆ ರನ್‌ಟೈಮ್ ಮೌಲ್ಯಗಳಿಗೆ ಆದ್ಯತೆ ನೀಡಬೇಕು. ಭದ್ರತೆ ಅಥವಾ ಪ್ರವೇಶ-ನಿಯಂತ್ರಣ ನಿರ್ಧಾರಗಳಿಗೆ ಕ್ಲೈಂಟ್‌ಗಳು ಕಾರ್ಡ್‌ನ
   ವಿಷಯವನ್ನು ಅಧಿಕೃತವೆಂದು ಪರಿಗಣಿಸಬಾರದು.

ಅನ್ವೇಷಣೆ ಎಂದರೆ ಅನುಮತಿ ಅಲ್ಲ. ಕಾರ್ಡ್ ಸಾರ್ವಜನಿಕವಾದ, ಮುಂಚಿತ ವಿವರಣೆ. ಅದು
ಟೂಲ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದಿಲ್ಲ, ಪ್ರತಿ ಬಳಕೆದಾರನಿಗಾಗಿರುವುದಿಲ್ಲ, ಮತ್ತು ವಿಸ್ತರಣೆಯ ಬೆಂಬಲವನ್ನು
ನಲ್ಲಿ ಮಾತುಕತೆ ಮೂಲಕ ನಿರ್ಧರಿಸಲಾಗುತ್ತದೆ `server/discover`.

## ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಈವೆಂಟ್‌ಗಳ ವಿತರಣೆ

ಈ ಅನುಕ್ರಮವು ಪೋಲ್ ಮೂಲಕ ವಿತರಣೆಯನ್ನು ತೋರಿಸುತ್ತದೆ. ಪುಶ್ ಮತ್ತು ವೆಬ್‌ಹುಕ್‌ಗಳೂ ಇದೇ
ಘಟನೆಯ ಆಕಾರವನ್ನು ತಲುಪಿಸುತ್ತವೆ.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. ಕ್ಲೈಂಟ್ `events/*` ವಿಸ್ತರಣೆಯನ್ನು
   ಜಾಹೀರಾತು ಮಾಡದ ಸರ್ವರ್‌ಗೆ ವಿನಂತಿಗಳನ್ನು ಕಳುಹಿಸಬಾರದು.
2. `events/list` ಪ್ರತಿ ಈವೆಂಟ್ ಪ್ರಕಾರವನ್ನು ವಿವರಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್ ಹೆಸರಿನೊಂದಿಗೆ ಚಂದಾದಾರವಾಗುತ್ತದೆ
   ಮತ್ತು ವಾದಗಳು; ಒಂದು `null` ಕರ್ಸರ್ ಎಂದರೆ “ಇಂದಿನಿಂದ ಪ್ರಾರಂಭಿಸು” ಎಂಬರ್ಥ.
3. ಪ್ರತಿಯೊಂದು ಸಂಭವನೆಯೂ `{eventId, name, timestamp, data, cursor}`ಆಗಿರುತ್ತದೆ. ಕ್ಲೈಂಟ್
   ಕರ್ಸರ್ ಅನ್ನು ಸಂಗ್ರಹಿಸಿ ಅದರಿಂದ ಮುಂದುವರಿಯುತ್ತದೆ.
4. `truncated: true` ಎಂದರೆ ಈವೆಂಟ್‌ಗಳು ತಪ್ಪಿಹೋಗಿರಬಹುದು. ಕ್ಲೈಂಟ್‌ಗಳು
   ಅದನ್ನು ಅಂತರವೆಂದು ಪರಿಗಣಿಸಿ ಹೊಸ ಕರ್ಸರ್ ಅನ್ನು ಉಳಿಸಬೇಕು.
5. ಪೇಲೋಡ್‌ಗಳನ್ನು ಟೂಲ್ ಫಲಿತಾಂಶಗಳಷ್ಟೇ ಎಚ್ಚರಿಕೆಯಿಂದ ಪರಿಗಣಿಸಬೇಕು, ಮತ್ತು
   ಅವು ಮಾದರಿಯನ್ನು ತಲುಪುವ ಮೊದಲು ಕ್ಲೈಂಟ್‌ಗಳು ಅವನ್ನು ಶುದ್ಧೀಕರಿಸಬೇಕು ಅಥವಾ ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್‌ನಲ್ಲಿ ಇರಿಸಬೇಕು.

ಅನ್ವೇಷಣೆ ಎಂದರೆ ಅನುಮತಿ ಅಲ್ಲ. ಈವೆಂಟ್ ಸ್ವೀಕರಿಸುವುದರಿಂದ ಏಜೆಂಟ್‌ಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸಲು
ಅಧಿಕಾರ ದೊರೆಯುವುದಿಲ್ಲ. ಅದರ ಮುಂದಿನ ಟೂಲ್ ಕರೆಗಳು ಸಾಮಾನ್ಯ MCP ಅನುಮತಿ ಪ್ರಕ್ರಿಯೆಯ ಮೂಲಕ ಸಾಗುತ್ತವೆ, ಮತ್ತು
ಈ ಪ್ರಯೋಗಾಲಯದಂತಹ ಹೋಸ್ಟ್‌ನಲ್ಲಿ ಅದೇ ಟೂಲ್ ಅನುಮೋದನಾ ದ್ವಾರದ ಮೂಲಕ ಸಾಗುತ್ತವೆ.

> [!NOTE]
> ಈ ಮೂರು ಹರಿವುಗಳು ಬೀಟಾ ಹಂತದಲ್ಲಿವೆ ಮತ್ತು ಐಚ್ಛಿಕವಾಗಿವೆ. ಪ್ರಯೋಗಾಲಯವನ್ನು ಮುಗಿಸಲು ಇವುಗಳ ಅಗತ್ಯವಿಲ್ಲ.
> ನೀವು ಯಾವುದನ್ನಾದರೂ ಆಧರಿಸಿ ನಿರ್ಮಿಸುವ ಮೊದಲು ಪ್ರಸ್ತುತ ಹಂತವನ್ನು ತಿಳಿಯಲು [ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/overview)
> ನೋಡಿ.

## ಮೂಲಗಳ ವಿವರ

ಹಂತಗಳು ಮತ್ತು ಹಂತಗಳ ದಿನಾಂಕಗಳು:

- [ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/overview),
  ಪ್ರತಿ ಹಂತದ ಲೇಬಲ್ ಮತ್ತು ಬೀಟಾ ವಿವರಣೆಯ ಮೂಲ. ಅದರ ಇತಿಹಾಸದಲ್ಲಿ
  `modelcontextprotocol/modelcontextprotocol` ಲೇಬಲ್‌ಗಳ ದಿನಾಂಕಗಳು ಹೀಗಿವೆ:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills ಮತ್ತು Server
  Cards) ಮತ್ತು `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “Skills ನಿರ್ದಿಷ್ಟ ವಿವರಣೆಯನ್ನು specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “Events extension specification ಅನ್ನು Beta ಹಂತದಲ್ಲಿ ಸೇರಿಸಿ”, 2026-11-19.
- SEP ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ದಿನಾಂಕಗಳು GitHub ನಿಂದ ಬಂದಿವೆ:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  ಮತ್ತು [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

ಹರಿವುಗಳು ಮತ್ತು ನಿಯಮಗಳು:

- ಕೌಶಲ್ಯಗಳು:
  [ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/skills/overview) ಮತ್ತು
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (ಸಾಮರ್ಥ್ಯ ಮಾತುಕತೆ L35-67, ಕೌಶಲ್ಯ URI ಗಳು L196-205, ಸಮಗ್ರತೆ L476-512,
  ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು L921-958).
- ಸರ್ವರ್ ಕಾರ್ಡ್‌ಗಳು:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) ಮತ್ತು
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, ಕ್ಯಾಟಲಾಗ್ ನಮೂದುಗಳು L33-43, ಕ್ಲೈಂಟ್ ಹರಿವು L102-126,
  ಸ್ಥಿರತೆ L146-179, ಹೋಸ್ಟ್ ಮಾಡಿದ ಸ್ಥಳ L181-200, ಸಾರಿಗೆ ಭದ್ರತೆ
  L287-290).
- ಈವೆಂಟ್‌ಗಳು:
  [ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/events/overview) ಮತ್ತು
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (ಪರಿಚಯ L11-17, ಪರ್ಯಾಯ ವಿಧಾನ L78, ಪೋಲ್ ಕರ್ಸರ್ L281, ಅಂತರಗಳು L689,
  ವಿಶ್ವಾಸಾರ್ಹವಲ್ಲದ ಪೇಲೋಡ್‌ಗಳು L823-831, ಅನುಮತಿ L837-843).
- ಮಾರಾಟಗಾರರ ಕೌಶಲ್ಯಗಳು:
  [Microsoft Foundry ಏಜೆಂಟ್‌ಗಳೊಂದಿಗೆ ಕೌಶಲ್ಯಗಳನ್ನು ಬಳಸಿ (ಪೂರ್ವವೀಕ್ಷಣೆ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  ಆ ಸೌಲಭ್ಯವು MCP ಮೂಲಕ ಒದಗಿಸಲಾದ ಕೌಶಲ್ಯಗಳನ್ನು ಬಳಸಬಹುದೇ ಎಂಬುದು ಪರಿಶೀಲಿಸದ ವಿಷಯವಾಗಿದೆ.
- SDK ಬೆಂಬಲ: ಸ್ಥಾಪಿಸಲಾದ `mcp==2.3.0` ಪ್ಯಾಕೇಜ್‌ನಲ್ಲಿ ಮೇಲಿನ ವಿಧಾನ
  ಹೆಸರುಗಳು ಮತ್ತು ವಿಸ್ತರಣೆಯ ಗುರುತುಗಳನ್ನು ಹುಡುಕಿದಾಗ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಗಳು ಸಿಗಲಿಲ್ಲ.

ಹಿಂದಿರುಗಿ [ಪ್ರಯೋಗಾಲಯಕ್ಕೆ](README.md) ಅಥವಾ [ಸಮುದಾಯದ ಕೊಡುಗೆಗಳು](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
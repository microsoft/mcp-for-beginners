# Skills, Server Cards ಮತ್ತು Events ಹೋಲಿಕೆ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards ಮತ್ತು Events ಅಧಿಕೃತ MCP ವಿಸ್ತರಣೆಗಳಾಗಿವೆ. ಈ ಮೂರೂ
ರಲ್ಲಿ **Beta**: "ನೈಜ ಬಳಕೆಯನ್ನು ಸ್ವಾಗತಿಸಲಾಗುತ್ತದೆ. ಹಿನ್ನಡೆಯ ಬದಲಾವಣೆಗಳನ್ನು ದಾಖಲಿಸಲಾಗುತ್ತದೆ.” ಪ್ರತಿಯೊಂದನ್ನೂ
ಅಲ್ಲದ ಯಾವುದೋ ಎಂದು ತಪ್ಪಾಗಿ ಭಾವಿಸುವುದು ಸುಲಭ, ಮತ್ತು ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಏನನ್ನಾದರೂ ಮಾಡಲು ಅನುಮತಿ ನೀಡುವುದಿಲ್ಲ
ಎಂಬುದನ್ನು ನೆನಪಿಡಿ. ಪ್ರತಿಯೊಂದೂ ಏನನ್ನು ಪ್ರಮಾಣೀಕರಿಸುತ್ತದೆ, ಅದರ ಕಾರ್ಯಪ್ರವಾಹ ಹೇಗೆ
ಕೆಲಸ ಮಾಡುತ್ತದೆ ಮತ್ತು ಅದು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ ಎಂಬುದನ್ನು ಈ ಪುಟ ವಿವರಿಸುತ್ತದೆ.

ಒಂದು ಹೋಟೆಲ್ ಅನ್ನು ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ. Skill ಎಂದರೆ ಮುಂಭಾಗದ ಮೇಜಿನವರು ನಿಮಗೆ ನೀಡುವ, ಆ ಮೇಜಿನ ಮುದ್ರೆ ಹೊಂದಿರುವ
ಮುದ್ರಿತ ಕಾರ್ಯವಿಧಾನ. Server Card ಎಂದರೆ ಹೊರಗಿನ ಫಲಕ. Event ಎಂದರೆ ಪಾರ್ಸೆಲ್ ಬಂದಾಗ ಮೇಜಿನಿಂದ
ನಿಮ್ಮ ಕೊಠಡಿಗೆ ಮಾಡುವ ಕರೆ. ಅದನ್ನು ಅನುಸರಿಸುವ ಮೊದಲು ನೀವು ಕಾರ್ಯವಿಧಾನವನ್ನು ಓದುತ್ತೀರಿ, ಮೇಜಿನಲ್ಲಿರುವ ವ್ಯಕ್ತಿಯೊಂದಿಗೆ
ಫಲಕವನ್ನು ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸುತ್ತೀರಿ, ಆದರೂ ಪಾರ್ಸೆಲ್‌ಗಾಗಿ ಕೆಳಗೆ ಹೋಗಬೇಕೇ ಎಂಬುದನ್ನು
ನೀವೇ ನಿರ್ಧರಿಸುತ್ತೀರಿ.

ವಿಸ್ತರಣೆಗಳು ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ನಿಷ್ಕ್ರಿಯವಾಗಿರುತ್ತವೆ. ಸರ್ವರ್ ವಿಸ್ತರಣೆಯನ್ನು ಇಲ್ಲಿ ಜಾಹೀರಾತು ಮಾಡುತ್ತದೆ
`server/discover`, ಮತ್ತು ಕ್ಲೈಂಟ್ ಅದಕ್ಕೆ ಆಯ್ಕೆಮಾಡಿ ಒಪ್ಪಿಕೊಂಡು ಆ
ಜಾಹೀರಾತನ್ನು ನೋಡಿದ ನಂತರವೇ ಅದನ್ನು ಬಳಸುತ್ತದೆ. ಈ ಪ್ರಯೋಗಾಲಯವು ಪಿನ್ ಮಾಡಿರುವ Python SDK, `mcp==2.3.0`, ಇವುಗಳಲ್ಲಿ ಯಾವುದಕ್ಕೂ ಅಂತರ್ನಿರ್ಮಿತ
ಬೆಂಬಲ ಹೊಂದಿಲ್ಲ: ಅದರ ಮೂಲ ಕೋಡ್‌ನಲ್ಲಿ ಹುಡುಕಿದಾಗ `skills/list`,
`skills/get`, `events/list`, `events/poll`, ಅಥವಾ `server-card`ಯಾವುದೂ ಕಂಡುಬರುವುದಿಲ್ಲ. ಆದ್ದರಿಂದ
ಈ ಪುಟದ ಏಕೈಕ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಭಾಗವೆಂದರೆ Server Card ಐಚ್ಛಿಕ ವಿಭಾಗ; ಇದನ್ನು ಪ್ರಯೋಗಾಲಯವು
ಕೈಯಾರೆ ಅಳವಡಿಸುತ್ತದೆ.

## ಒಂದು ನೋಟದಲ್ಲಿ

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **ವಿಸ್ತರಣೆ** | `io.modelcontextprotocol/skills` | MCP Server Card, ಮಾಧ್ಯಮ ಪ್ರಕಾರ `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **ಹಂತ** | Beta, ಗುರಿ ಇನ್ನೂ ಪ್ರಕಟಿಸಿಲ್ಲ | Beta, ಗುರಿ ಇನ್ನೂ ಪ್ರಕಟಿಸಿಲ್ಲ | Beta, ಗುರಿ ಇನ್ನೂ ಪ್ರಕಟಿಸಿಲ್ಲ |
| **ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನದಲ್ಲಿ Beta ಎಂದು ಗುರುತಿಸಿದ ದಿನಾಂಕ** | 2026-10-29 (ಸ್ಪೆಕ್ ಕೂಡ ಸರಿದ ದಿನ `specification/beta/` ಆ ದಿನಕ್ಕೆ) | 2026-10-29 | 2026-11-20 (ಸ್ಪೆಕ್ ಅನ್ನು 2026-11-19ರಂದು Beta ಹಂತದಲ್ಲಿ ಸೇರಿಸಲಾಯಿತು) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), ಅಂತಿಮ. 2026-04-23ರಂದು ತೆರೆಯಲಾಯಿತು, 2026-09-13ರಂದು ವಿಲೀನಗೊಳಿಸಲಾಯಿತು. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), ಅಂತಿಮ. 2026-01-21ರಂದು ತೆರೆಯಲಾಯಿತು, 2026-10-06ರಂದು ವಿಲೀನಗೊಳಿಸಲಾಯಿತು. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), ಅಂತಿಮ. 2026-10-05ರಂದು ತೆರೆಯಲಾಯಿತು, 2026-11-19ರಂದು ವಿಲೀನಗೊಳಿಸಲಾಯಿತು. |
| **ಇದು ಏನನ್ನು ಪ್ರಮಾಣೀಕರಿಸುತ್ತದೆ** | MCP ಮೂಲಕ Agent Skills ಒದಗಿಸುವುದು: `skills/list`, `skills/get`, ಐಚ್ಛಿಕ `resources/directory/read`, ಮತ್ತು frontmatter ಜೊತೆಗೆ ಫೈಲ್ ಡೈಜೆಸ್ಟ್‌ಗಳ manifest ಹೊಂದಿರುವ skill ನಮೂದು. ಫೈಲ್‌ಗಳನ್ನು ಇದರಿಂದ ಓದಲಾಗುತ್ತದೆ `resources/read`. | ಸಂಪರ್ಕಿಸುವ ಮೊದಲು ಒಂದು ಸರ್ವರ್‌ನ ಗುರುತು ಮತ್ತು ಸಂಪರ್ಕ ವಿವರಗಳನ್ನು ವಿವರಿಸುವ JSON ಡಾಕ್ಯುಮೆಂಟ್; ಇದನ್ನು ಇಲ್ಲಿ AI Catalog ಮೂಲಕ ಕಂಡುಹಿಡಿಯಬಹುದು `/.well-known/ai-catalog.json` | ವಾದಗಳೊಂದಿಗೆ upstream events‌ಗೆ ಚಂದಾದಾರರಾಗುವುದು: `events/list`, ನಂತರ poll (`events/poll`), push (`events/stream`), ಅಥವಾ webhook (`events/subscribe`) ಮರುಪ್ರಾರಂಭಿಸಬಹುದಾದ cursor ಮೂಲಕ ವಿತರಣೆ |
| **ಯಾರು ಒದಗಿಸುತ್ತಾರೆ** | ನಿಮ್ಮ MCP ಸಂಪರ್ಕದ ಮೂಲಕ ಸಂಪರ್ಕಿತ MCP ಸರ್ವರ್ | HTTP origin‌ನಲ್ಲಿರುವ ಸರ್ವರ್ ಆಪರೇಟರ್. Catalog ಇತರ ಡೊಮೇನ್‌ಗಳಲ್ಲಿರುವ cards‌ಗಳಿಗೆ ಸೂಚಿಸಬಹುದು. | ಮೇಲ್ ಅಥವಾ ಘಟನೆಗಳಂತಹ upstream ವ್ಯವಸ್ಥೆಯನ್ನು ಸಂಪರ್ಕಿಸುವ MCP ಸರ್ವರ್ |
| **ನೀವು ಅದನ್ನು ಯಾವಾಗ ಓದುತ್ತೀರಿ** | ನಂತರ `server/discover` ವಿಸ್ತರಣೆಯನ್ನು ಜಾಹೀರಾತು ಮಾಡಿದಾಗ; host ತನ್ನ skill ಪಟ್ಟಿಯನ್ನು ರಚಿಸುವಾಗ ಅಥವಾ ಮಾದರಿ ಅಥವಾ ಬಳಕೆದಾರರು skill ಆಯ್ಕೆಮಾಡುವಾಗ | ದೂರದ HTTP ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸುವ ಮೊದಲು, ಉದಾಹರಣೆಗೆ ಸಂಪರ್ಕವನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಲು | ನಂತರ `server/discover` ವಿಸ್ತರಣೆಯನ್ನು ಜಾಹೀರಾತು ಮಾಡಿದಾಗ; ನೀವು ಚಂದಾದಾರರಾದಾಗ ಮತ್ತು ಪ್ರತಿ ಬಾರಿ event ಬಂದಾಗ |
| **ಇದು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ** | skill ಸುರಕ್ಷಿತವಾಗಿದೆ ಅಥವಾ ನೀವು ಭಾವಿಸಿದವರೇ ಅದನ್ನು ಬರೆದಿದ್ದಾರೆ ಎಂಬುದನ್ನು. ಡೈಜೆಸ್ಟ್‌ಗಳು ಫೈಲ್ ನಮೂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ; ಆದರೆ ಅವೆರಡೂ ವಿಶ್ವಾಸಾರ್ಹವೆಂದು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ. skill ಹೆಸರಿನಿಂದ ಕರ್ತೃತ್ವ ಅಥವಾ ಅನುಮೋದನೆ ತಿಳಿಯುವುದಿಲ್ಲ. | ಅಧಿಕೃತವಾದ ಯಾವುದನ್ನೂ ಅಲ್ಲ. ಸುರಕ್ಷತೆ ಅಥವಾ ಪ್ರವೇಶ-ನಿಯಂತ್ರಣ ನಿರ್ಧಾರಗಳಿಗೆ clients ಕಾರ್ಡ್‌ನ ವಿಷಯವನ್ನು ಅಧಿಕೃತವೆಂದು ಪರಿಗಣಿಸಬಾರದು. ಪ್ರತಿ ಬಳಕೆದಾರರಿಗೆ ವಿಸ್ತರಣೆ ಬೆಂಬಲ ಬದಲಾಗಬಹುದು. ಕಾರ್ಡ್‌ನಲ್ಲಿ ಯಾವುದೇ tools ಪಟ್ಟಿ ಇರುವುದಿಲ್ಲ. | payload ನಿಜ ಅಥವಾ ಸುರಕ್ಷಿತ ಎಂಬುದನ್ನು ಅಲ್ಲ. Tools ಫಲಿತಾಂಶಗಳಂತೆ payload‌ಗಳು ವಿಶ್ವಾಸಾರ್ಹವಲ್ಲ. Event ಸ್ವೀಕರಿಸುವುದರಿಂದ agent ಕಾರ್ಯನಿರ್ವಹಿಸಲು ಎಂದಿಗೂ ಅನುಮತಿ ದೊರೆಯುವುದಿಲ್ಲ. |
| **ಇದಕ್ಕೆ ಸಮಾನವಲ್ಲ** | ಉದಾಹರಣೆಗೆ ಮಾರಾಟಗಾರರ skills, [Microsoft Foundry agents‌ನಲ್ಲಿನ skills (ಪೂರ್ವವೀಕ್ಷಣೆ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), ಇವುಗಳನ್ನು ನೀವು ಆ ಉತ್ಪನ್ನದೊಳಗೆ ರಚಿಸಿ ಆವೃತ್ತಿಗೊಳಿಸುತ್ತೀರಿ. ಸ್ಥಳೀಯ ಫೈಲ್‌ಸಿಸ್ಟಮ್ skills ಅನ್ನು MCP ಮೂಲಕ ಒದಗಿಸಿದ skill ಅನುಕರಿಸಲು hosts ಎಂದಿಗೂ ಅನುಮತಿಸಬಾರದು. ಮಾದರಿಗೆ ಸೂಚನೆ ನೀಡುವುದಕ್ಕಿಂತ ಸರ್ವರ್‌ನಲ್ಲಿ ಕಾರ್ಯಗತಗೊಳ್ಳುವ tool. | ಒಂದು registry `server.json`, ಇದರಲ್ಲಿ ಪ್ರಕಾಶಕರು ದೃಢೀಕೃತ namespace ಅಡಿಯಲ್ಲಿ MCP Registryಗೆ ಸಲ್ಲಿಸುತ್ತಾರೆ. `server/discover`, ಇದು ಸಕ್ರಿಯವಾಗಿದ್ದು ಪ್ರತಿ ಸಂಪರ್ಕಕ್ಕೆ ಅನ್ವಯಿಸುತ್ತದೆ. ನೀವು ಕರೆ ಮಾಡಲು ಅನುಮತಿಸಲಾದ tools‌ಗಳ ಪ್ರತಿ-ಬಳಕೆದಾರ catalog. | `notifications/tools/list_changed` ಮತ್ತು ಉಳಿದ `list_changed` ಕುಟುಂಬ; ಇವು ಪಟ್ಟಿಯಲ್ಲಿ ಬದಲಾವಣೆ ಸಂಭವಿಸಿದೆ ಎಂದು ಮಾತ್ರ ತಿಳಿಸುತ್ತವೆ, ಯಾವುದೇ ವಾದ, payload ಅಥವಾ cursor ಅನ್ನು ಹೊಂದಿರುವುದಿಲ್ಲ. `notifications/resources/updated`. Tasks, ಕ್ಲೈಂಟ್ ಸ್ವತಃ ಪ್ರಾರಂಭಿಸಿದ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡುತ್ತವೆ. |
| **ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ ಬೆಂಬಲ `mcp==2.3.0`** | ಯಾವುದೂ ಇಲ್ಲ | ಯಾವುದೂ ಇಲ್ಲ. ಈ ಪ್ರಯೋಗಾಲಯವು ತನ್ನದೇ ಕೋಡ್ ಬಳಸಿ cards ಅನ್ನು ಪಡೆಯುತ್ತದೆ ಮತ್ತು ಮೌಲ್ಯೀಕರಿಸುತ್ತದೆ. | ಯಾವುದೂ ಇಲ್ಲ |
| **ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ** | ಇಲ್ಲಿ ಹೋಲಿಸಲಾಗಿದೆ, ಚಾಲನೆ ಮಾಡಿಲ್ಲ | ಇಲ್ಲಿನ [Beta ಐಚ್ಛಿಕ ವಿಭಾಗ](README.md#elective-check-a-server-card-against-serverdiscover) | ಇಲ್ಲಿ ಹೋಲಿಸಲಾಗಿದೆ, ಚಾಲನೆ ಮಾಡಿಲ್ಲ |

Registry ಪಟ್ಟಿ, Server Card, `server/discover`, ಮತ್ತು `tools/list`
ಇವುಗಳ ಪಕ್ಕಪಕ್ಕದ ಹೋಲಿಕೆಗೆ ನೋಡಿ
[ಸರ್ವರ್‌ ಬಗ್ಗೆ ತಿಳಿದುಕೊಳ್ಳುವ ನಾಲ್ಕು ವಿಧಾನಗಳು](README.md#four-ways-to-learn-about-a-server).

## ಮೂಲಕ್ಕೆ ಬದ್ಧವಾದ Skills ಅನ್ವೇಷಣೆ

ಒಂದು skill‌ನ ಗುರುತು ಎಂದರೆ ಅದನ್ನು ಒದಗಿಸಿದ ಸರ್ವರ್‌ಗೆ host ನೀಡಿದ ಹೆಸರು ಮತ್ತು skill‌ನ URI ಇವೆರಡರ ಜೋಡಿ
ಆಗಿದೆ. ಎರಡು ಸರ್ವರ್‌ಗಳು ಎರಡೂ
`skill://refunds/SKILL.md`ಅನ್ನು ಒದಗಿಸಬಹುದು; ಅವು ಪರಸ್ಪರ ಸಂಬಂಧವಿಲ್ಲದ ಎರಡು skills ಆಗಿರುತ್ತವೆ.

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

1. ಸರ್ವರ್ ಘೋಷಿಸುವುದು `resources` ಮತ್ತು `io.modelcontextprotocol/skills` ನಲ್ಲಿ
   `server/discover`ಎಂದು ಘೋಷಣೆಯನ್ನು ನೋಡಿದ ನಂತರವೇ clients ಕರೆಮಾಡುತ್ತವೆ `skills/list` ಮತ್ತು `skills/get` ಅನ್ನು ಮಾತ್ರ
   ಅವು ಆ ಘೋಷಣೆಯನ್ನು ನೋಡಿದ ನಂತರ ಬಳಸುತ್ತವೆ.
2. `skills/list` ಪ್ರತಿ skill‌ನ frontmatter ಮತ್ತು ಅದರ ಫೈಲ್‌ಗಳ ಸಂಪೂರ್ಣ manifest ಅನ್ನು
   SHA-256 ಡೈಜೆಸ್ಟ್‌ಗಳು ಮತ್ತು ಗಾತ್ರಗಳೊಂದಿಗೆ ಹಿಂತಿರುಗಿಸುತ್ತದೆ. host ಬಳಿ URI ಮಾತ್ರ ಇದ್ದಾಗ,
   `skills/get` ಆ ಒಂದು ನಮೂದನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಗೊತ್ತಿಲ್ಲದ URI ಇದ್ದರೆ `-32602`.
3. host ಪಟ್ಟಿ ಮಾಡಲಾದ ಫೈಲ್ ಓದುವಾಗ, ಅದು ಗಾತ್ರ ಮತ್ತು ಡೈಜೆಸ್ಟ್ ಅನ್ನು ಕಡ್ಡಾಯವಾಗಿ ಪರಿಶೀಲಿಸಬೇಕು; ಹೊಂದಿಕೆಯಾಗದ ವಿಷಯವನ್ನು
   ಖಂಡಿತವಾಗಿಯೂ ಬಳಸಬಾರದು. ಜೊತೆಗೆ ಅದು
   `SKILL.md` frontmatter ಅನ್ನು ನಮೂದಿನೊಂದಿಗೆ ಹೋಲಿಸಬೇಕು.
4. ಮಾದರಿಯ context‌ಗೆ ಪ್ರವೇಶಿಸುವ ಕ್ಷಣದಲ್ಲೇ, ಅದರ ಮೂಲ ಸರ್ವರ್‌ನ ಗುರುತನ್ನು host‌ಗಳು skill ವಿಷಯಕ್ಕೆ ಕಡ್ಡಾಯವಾಗಿ ಜೋಡಿಸಬೇಕು; ಹಾಗೆಯೇ ಸರ್ವರ್‌ಗಳನ್ನು
   host ನಿಗದಿಪಡಿಸಿದ ಹೆಸರಿನಿಂದಲೇ ಗುರುತಿಸಬೇಕು,
   ಇದರಿಂದಲ್ಲ `serverInfo.name`.
5. host ಅನುಮೋದನೆಯನ್ನು ಉಳಿಸಿಕೊಂಡರೆ, ಅದನ್ನು ನಮೂದಿನಲ್ಲಿರುವ ಪ್ರತಿಯೊಂದು `uri` ಮತ್ತು
   `digest` ಗಳಿಗೆ ಕಡ್ಡಾಯವಾಗಿ ಜೋಡಿಸಬೇಕು. ಬೇರೆ ಸಮೂಹವಿದ್ದರೆ ಅನುಮೋದನೆ ಹಿಂಪಡೆಯಲ್ಪಡುತ್ತದೆ;
   ಮತ್ತೆ ಲೋಡ್ ಮಾಡುವ ಅಥವಾ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಮೊದಲು host ಮತ್ತೆ ಕೇಳಬೇಕು.

ಅನ್ವೇಷಣೆ ಎಂದರೆ ಅನುಮತಿ ಅಲ್ಲ. Hosts skill ವಿಷಯವನ್ನು ವಿಶ್ವಾಸಾರ್ಹವಲ್ಲದ ಇನ್‌ಪುಟ್ ಎಂದು ಪರಿಗಣಿಸಬೇಕು
ಮತ್ತು ಇತರ context‌ಗಿಂತ ಹೆಚ್ಚಿನ ಅಧಿಕಾರ ಹೊಂದಿದೆ ಎಂದು ಪರಿಗಣಿಸಬಾರದು. Host ಬದಿಯ ಕೋಡ್
ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಮತ್ತು `allowed-tools` ಕ್ಷೇತ್ರಕ್ಕೆ ಪ್ರತಿ-skill ಅನುಮೋದನೆ ಸ್ಪಷ್ಟವಾಗಿ ಅಗತ್ಯ. ಈ
ಸ್ಪೆಕ್ ಅನುಮೋದನೆ ಸಿಗುವವರೆಗೆ ಲೋಡ್ ಮಾಡುವುದನ್ನೇ ತಡೆಹಿಡಿಯಲು hosts‌ಗೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ; ಈ ಪ್ರಯೋಗಾಲಯದ ರೂಢಿಯೆಂದರೆ
ಹಾಗೆ ಮಾಡುವುದು ಮತ್ತು manifest ಬದಲಾದಾಗಲೆಲ್ಲ ಮತ್ತೆ ಕೇಳುವುದು.

ಈ [Skills ಐಚ್ಛಿಕ ವಿಭಾಗವು](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
ದಾಖಲಿಸಿದ snapshots‌ಗೆ ಹೋಲಿಸಿ ಪ್ರತಿ ಸಂಖ್ಯೆಯ ಹಂತವನ್ನು ಪರೀಕ್ಷಿಸುತ್ತದೆ
`SkillsElectiveTests` ನಲ್ಲಿ
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ ನೇರ `skills/list` ಸರ್ವರ್ ಇಲ್ಲ.

## ಸಾರ್ವಜನಿಕ Server Card ಪಡೆಯುವುದು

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

1. ಡೊಮೇನ್-ಮಟ್ಟದ ಅನ್ವೇಷಣೆ ಮಾಡುವ clients ಪ್ರಯತ್ನಿಸಬೇಕು
   `/.well-known/ai-catalog.json`.
2. Server Card ನಮೂದಿನಲ್ಲಿ ಒಂದು `identifier`ಇರುತ್ತದೆ, ಒಂದು `type` ಇರುತ್ತದೆ
   `application/mcp-server-card+json`, ಮತ್ತು ಇವುಗಳಲ್ಲಿ ನಿಖರವಾಗಿ ಒಂದು ಇರುತ್ತದೆ `url` ಅಥವಾ `data`.
3. ಕ್ಲೈಂಟ್ ಕಳುಹಿಸಬೇಕು `Accept: application/mcp-server-card+json` ಅದು
   ಕಾರ್ಡ್ ಪಡೆದಾಗ. ಸರ್ವರ್ ತನ್ನ ಕಾರ್ಡ್ ಅನ್ನು ಇಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಬಹುದು
   `<streamable-http-url>/server-card`.
4. ಉತ್ಪಾದನಾ ಪರಿಸರದಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಿದ cards HTTPS ಬಳಸಲೇಬೇಕು. HTTP ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿಗಾಗಿ ಮಾತ್ರ
   ಆದ್ದರಿಂದಲೇ ಐಚ್ಛಿಕ ವಿಭಾಗವು `127.0.0.1`.
5. ನಲ್ಲಿ ಉಳಿಯುತ್ತದೆ. Clients ಕಾರ್ಡ್‌ನ ಹೇಳಿಕೆಗಳನ್ನು ಸಕ್ರಿಯ ಸಂಪರ್ಕದೊಂದಿಗೆ ಪರಿಶೀಲಿಸಬೇಕು ಮತ್ತು
   ಅವು ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ ಚಾಲನಾ ಸಮಯದ ಮೌಲ್ಯಗಳಿಗೆ ಆದ್ಯತೆ ನೀಡಬೇಕು. ಸುರಕ್ಷತೆ ಅಥವಾ ಪ್ರವೇಶ-ನಿಯಂತ್ರಣ ನಿರ್ಧಾರಗಳಿಗೆ ಕಾರ್ಡ್‌ನ
   ವಿಷಯವನ್ನು ಅಧಿಕೃತವೆಂದು clients ಪರಿಗಣಿಸಬಾರದು.

ಅನ್ವೇಷಣೆ ಎಂದರೆ ಅನುಮತಿ ಅಲ್ಲ. ಕಾರ್ಡ್ ಸಾರ್ವಜನಿಕ, ಮುಂಚಿತ ವಿವರಣೆ ಮಾತ್ರ. ಅದು
tools‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದಿಲ್ಲ, ಪ್ರತಿ ಬಳಕೆದಾರನಿಗೂ ಪ್ರತ್ಯೇಕವಾಗಿರುವುದಿಲ್ಲ, ಮತ್ತು ವಿಸ್ತರಣೆ ಬೆಂಬಲವನ್ನು
ಒಪ್ಪಂದದ ಮೂಲಕ ನಿರ್ಧರಿಸಲಾಗುತ್ತದೆ `server/discover`.

## Upstream Events ವಿತರಣೆ

ಈ ಕ್ರಮವು poll ವಿತರಣೆಯನ್ನು ತೋರಿಸುತ್ತದೆ. Push ಮತ್ತು webhook ಕೂಡ ಅದೇ
ಘಟನೆಯ ರೂಪವನ್ನು ತಲುಪಿಸುತ್ತವೆ.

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

1. ಕ್ಲೈಂಟ್ ಕಳುಹಿಸಬಾರದು `events/*` ವಿಸ್ತರಣೆಯನ್ನು ಜಾಹೀರಾತು ಮಾಡದ ಸರ್ವರ್‌ಗೆ ವಿನಂತಿಗಳನ್ನು
   ಕಳುಹಿಸಬಾರದು.
2. `events/list` ಪ್ರತಿ event ಪ್ರಕಾರವನ್ನು ವಿವರಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್ ಹೆಸರು
   ಮತ್ತು ವಾದಗಳೊಂದಿಗೆ ಚಂದಾದಾರವಾಗುತ್ತದೆ; ಹಾಗೆಯೇ `null` cursor ಎಂದರೆ “ಈಗಿನಿಂದ ಪ್ರಾರಂಭಿಸು” ಎಂದರ್ಥ.
3. ಪ್ರತಿ occurrence ಒಂದು `{eventId, name, timestamp, data, cursor}`ಆಗಿರುತ್ತದೆ. ಕ್ಲೈಂಟ್
   cursor ಅನ್ನು ಉಳಿಸಿ ಅದರಿಂದಲೇ ಪುನರಾರಂಭಿಸುತ್ತದೆ.
4. `truncated: true` ಎಂದರೆ ಕೆಲವು events ತಪ್ಪಿಹೋಗಿರಬಹುದು. Clients ಇದನ್ನು
   ಅಂತರವೆಂದು ಪರಿಗಣಿಸಿ ಹೊಸ cursor ಅನ್ನು ಉಳಿಸಬೇಕು.
5. Payload‌ಗಳನ್ನು tool ಫಲಿತಾಂಶಗಳಂತೆಯೇ ಎಚ್ಚರಿಕೆಯಿಂದ ಪರಿಗಣಿಸಬೇಕು; ಹಾಗೆಯೇ
   ಮಾದರಿಯನ್ನು ತಲುಪುವ ಮೊದಲು clients ಅವುಗಳನ್ನು ಶುದ್ಧೀಕರಿಸಬೇಕು ಅಥವಾ sandbox‌ನಲ್ಲಿ ಇರಿಸಬೇಕು.

ಅನ್ವೇಷಣೆ ಎಂದರೆ ಅನುಮತಿ ಅಲ್ಲ. Event ಸ್ವೀಕರಿಸುವುದರಿಂದ agent‌ಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸಲು
ಅನುಮತಿ ಸಿಗುವುದಿಲ್ಲ. ಅದರ ನಂತರದ tool ಕರೆಗಳು ಸಾಮಾನ್ಯ MCP ಅನುಮತಿಯ ಮೂಲಕ ಸಾಗುತ್ತವೆ;
ಈ ಪ್ರಯೋಗಾಲಯದಂತಹ host‌ನಲ್ಲಿ, ಅದೇ tool ಅನುಮೋದನೆ ಹಂತದ ಮೂಲಕ ಸಾಗುತ್ತವೆ.

> [!NOTE]
> ಈ ಮೂರು ಕಾರ್ಯಪ್ರವಾಹಗಳು Beta ಮತ್ತು ಐಚ್ಛಿಕವಾಗಿವೆ. ಪ್ರಯೋಗಾಲಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ಅವುಗಳ ಅಗತ್ಯವಿಲ್ಲ.
> ಯಾವುದನ್ನಾದರೂ ಆಧರಿಸಿ ನಿರ್ಮಿಸುವ ಮೊದಲು ಪ್ರಸ್ತುತ ಹಂತ ತಿಳಿಯಲು [ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನವನ್ನು](https://modelcontextprotocol.io/extensions/overview)
> ಪರಿಶೀಲಿಸಿ.

## ಮೂಲಗಳ ವಿವರ

ಹಂತಗಳು ಮತ್ತು ಹಂತಗಳ ದಿನಾಂಕಗಳು:

- [ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/overview),
  ಪ್ರತಿ ಹಂತದ ಲೇಬಲ್ ಮತ್ತು Beta ವಿವರಣೆಯ ಮೂಲ. ಇದರ ಇತಿಹಾಸದಲ್ಲಿ
  `modelcontextprotocol/modelcontextprotocol` ಲೇಬಲ್‌ಗಳ ದಿನಾಂಕಗಳಿವೆ:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29ರಂದು Skills ಮತ್ತು Server
  Cards) ಮತ್ತು `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20ರಂದು Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “Skills specification ಅನ್ನು specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “Events extension specification ಅನ್ನು Beta ಹಂತದಲ್ಲಿ ಸೇರಿಸಿ”, 2026-11-19.
- SEP pull request ದಿನಾಂಕಗಳು GitHub‌ನಿಂದ ಬಂದಿವೆ:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  ಮತ್ತು [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

ಕಾರ್ಯಪ್ರವಾಹಗಳು ಮತ್ತು ನಿಯಮಗಳು:

- Skills:
  [ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/skills/overview) ಮತ್ತು
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (ಸಾಮರ್ಥ್ಯ ಸಮಾಲೋಚನೆ L35-67, skill URIಗಳು L196-205, ಸಮಗ್ರತೆ L476-512,
  ಸುರಕ್ಷತಾ ಪರಿಗಣನೆಗಳು L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) ಮತ್ತು
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, catalog ನಮೂದುಗಳು L33-43, ಕ್ಲೈಂಟ್ ಕಾರ್ಯಪ್ರವಾಹ L102-126,
  ಸ್ಥಿರತೆ L146-179, ಹೋಸ್ಟ್ ಮಾಡಿದ ಸ್ಥಳ L181-200, ಸಾರಿಗೆ ಭದ್ರತೆ
  L287-290).
- Events:
  [ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/events/overview) ಮತ್ತು
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (ಪರಿಚಯ L11-17, fallback L78, poll cursor L281, ಅಂತರಗಳು L689,
  ವಿಶ್ವಾಸಾರ್ಹವಲ್ಲದ payload‌ಗಳು L823-831, ಅನುಮತಿ L837-843).
- ಮಾರಾಟಗಾರರ skills:
  [Microsoft Foundry agents‌ನೊಂದಿಗೆ skills ಬಳಸಿ (ಪೂರ್ವವೀಕ್ಷಣೆ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  ಆ ವೈಶಿಷ್ಟ್ಯವು MCP ಮೂಲಕ ಒದಗಿಸಿದ skills ಅನ್ನು ಬಳಸಬಹುದೇ ಎಂಬುದು ಪರಿಶೀಲಿಸದ ಸಂಗತಿ.
- SDK ಬೆಂಬಲ: ಸ್ಥಾಪಿಸಲಾದ `mcp==2.3.0` ಪ್ಯಾಕೇಜ್‌ನಲ್ಲಿ ಮೇಲಿನ method
  ಹೆಸರುಗಳು ಮತ್ತು ವಿಸ್ತರಣೆ ಗುರುತುಗಳನ್ನು ಹುಡುಕಿದಾಗ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಗಳು ಸಿಗಲಿಲ್ಲ.

ಹಿಂತಿರುಗಿ [ಪ್ರಯೋಗಾಲಯಕ್ಕೆ](README.md) ಅಥವಾ [ಸಮುದಾಯದ ಕೊಡುಗೆಗಳಿಗೆ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Foundry Toolbox ಬಳಸಿ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ನಿರ್ಮಿಸಿ

**ಐಚ್ಛಿಕ – ಕ್ಲೌಡ್ ಅಗತ್ಯವಿದೆ.** ಈ ಪಾಠವು ಉಚಿತ ಆರಂಭಿಕರ ಟ್ರ್ಯಾಕ್‌ನ ಭಾಗವಲ್ಲ.

**ಹಂತ 5 · ಮುಂದುವರಿದ · ಐಚ್ಛಿಕ.** **ಅಂದಾಜು ಸಮಯ:** 60–90 ನಿಮಿಷಗಳು,
ಕ್ಲೌಡ್ ಒದಗಿಸುವ ಸಮಯ ಹೊರತುಪಡಿಸಿ. **ಪೂರ್ವಾಪೇಕ್ಷೆ:**
[Foundry Toolbox ಎಂದರೇನು?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(ಪಾಠ 3.16) ಮತ್ತು
[Foundry ಏಜೆಂಟ್‌ಗಳೊಂದಿಗೆ MCP ಅನ್ನು ಸಂಯೋಜಿಸಿ](../mcp-foundry-agent-integration/README.md)
(ಪಾಠ 5.13).

> [!WARNING]
> **Azure ಅಗತ್ಯವಿದೆ (ಪಾವತಿಸಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳು).** ನಿಮಗೆ Azure ಚಂದಾದಾರಿಕೆ, ಒಂದು
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> toolbox ಹೊಂದಿರುವ ಯೋಜನೆ ಮತ್ತು ನಿಯೋಜಿತ ಮಾದರಿ ಅಗತ್ಯವಿದೆ. ಈ ಸಂಪನ್ಮೂಲಗಳು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವಾಗ ಅವುಗಳಿಗೆ ವೆಚ್ಚವಾಗಬಹುದು
> ನೀವು ಉಚಿತ ಆರಂಭಿಕರ ಟ್ರ್ಯಾಕ್ ಅನುಸರಿಸುತ್ತಿದ್ದರೆ ಈ ಪಾಠವನ್ನು ಬಿಟ್ಟುಬಿಡಿ;
> ಕೋರ್ಸ್‌ನ ಮುಂದಿನ ಯಾವುದೂ ಇದರ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿಲ್ಲ. ಮುಗಿಸಿದಾಗ, ಈ ಕ್ರಮವನ್ನು ಅನುಸರಿಸಿ
> [ಮುಗಿಸಿದಾಗ ಸ್ವಚ್ಛಗೊಳಿಸಿ](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಹೋಸ್ಟ್ ಮಾಡಿದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕುರಿತು ಎಚ್ಚರಿಕೆ:** ಆ ಗುರಿ ಈ ಕೋರ್ಸ್‌ನ ಸ್ಥಳೀಯ ಕೋಡ್ ಮತ್ತು
ಟೂಲಿಂಗ್‌ಗೆ ಅನ್ವಯಿಸುತ್ತದೆ; Microsoftನ ಹೋಸ್ಟ್ ಮಾಡಿದ ಸೇವೆಗೆ ಅಲ್ಲ. ಹೋಸ್ಟ್ ಮಾಡಿದ Foundry Toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್ ಯಾವ MCP
ಪರಿಷ್ಕರಣೆಯನ್ನು ಬಳಸುತ್ತದೆ ಎಂಬುದನ್ನು ಈ ಪಾಠವು ದೃಢೀಕರಿಸುವುದಿಲ್ಲ, ಮತ್ತು ಕೋರ್ಸ್ ಆ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು
ಇದರ ವಿರುದ್ಧ ಪರೀಕ್ಷಿಸಿಲ್ಲ `2026-07-28`. ಇಲ್ಲಿನ ಮಾದರಿಗಳು toolbox ಅನ್ನು
Microsoftನ agent ಲೈಬ್ರರಿಗಳ ಮೂಲಕ ಕರೆಯುತ್ತವೆ, ಆದ್ದರಿಂದ ಅವು ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು ತೋರಿಸುವುದಿಲ್ಲ.
ಯಾವುದೇ `2026-07-28` ವರ್ತನೆಯನ್ನು ಅವಲಂಬಿಸುವ ಮೊದಲು, ಪರಿಶೀಲಿಸಿ
[Foundry Toolbox ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ಮತ್ತು ಚಲಾಯಿಸಿ
[ಪಾಠ 3.16ರ ಪಟ್ಟಿ ಸ್ಕ್ರಿಪ್ಟ್](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
ಇದು ನಿಮ್ಮ toolbox ಮಾತುಕತೆ ನಡೆಸುವ ಆವೃತ್ತಿಯನ್ನು ತೋರಿಸುತ್ತದೆ. ಪ್ರಗತಿಯನ್ನು ಇಲ್ಲಿ ದಾಖಲಿಸಿ
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ನೀವು ಏನು ಕಲಿಯುವಿರಿ

ಈ ಪಾಠದ ಕೊನೆಯಲ್ಲಿ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- Foundry
  toolboxನಿಂದ ಉಪಕರಣಗಳನ್ನು ಪಡೆಯುವ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಅನ್ನು Python ಅಥವಾ .NETನಲ್ಲಿ ಚಲಾಯಿಸಿ.
- ತೋರಿಸಿ `require_approval=always` ಸ್ವತಃ ಉಪಕರಣದ ಕರೆಯನ್ನು ನಿಲ್ಲಿಸುವುದಿಲ್ಲ ಎಂಬುದನ್ನು, ಮತ್ತು
  ಮೊದಲು ಬಳಕೆದಾರರನ್ನು ಕೇಳುವ ಕರೆಮಾಡುವವರ ಅನುಮೋದನೆ ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸಿ.
- ಏಜೆಂಟ್ ಅನ್ನು ಒಂದು toolbox ಆವೃತ್ತಿಗೆ ನಿಗದಿಪಡಿಸಿ, ಮತ್ತು ಪ್ರಚಾರ ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ ಎಂಬುದನ್ನು ವಿವರಿಸಿ.
- ದೊಡ್ಡ toolboxಗೆ ಉಪಕರಣ ಹುಡುಕಾಟವನ್ನು ಯಾವಾಗ ಸಕ್ರಿಯಗೊಳಿಸಬೇಕು ಎಂಬುದನ್ನು ವಿವರಿಸಿ.
- ಬಳಕೆದಾರರ ಪರವಾಗಿ ಕೆಳಹಂತದ ಉಪಕರಣಕ್ಕೆ toolbox ಹೇಗೆ ಸೈನ್ ಇನ್ ಆಗುತ್ತದೆ ಎಂಬುದನ್ನು ವಿವರಿಸಿ.

## Toolkit, Toolbox ಮತ್ತು bridge ವಿಭಿನ್ನ ವಿಷಯಗಳು

**Foundry Toolkit** ಇದು ಆರಂಭಿಕ ಕೋಡ್ ರಚಿಸಬಲ್ಲ VS Code ವಿಸ್ತರಣೆಯಾಗಿದೆ;
toolbox. **Foundry Toolbox** ಈ ಪಾಠ ಬಳಸುವ ನಿರ್ವಹಿತ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಆಗಿದೆ.
**MCP bridge** ಯಲ್ಲಿ [ಪಾಠ 5.13](../mcp-foundry-agent-integration/README.md) ಎಂದರೆ
ನಿಮ್ಮದೇ ಕೋಡ್ MCP ಉಪಕರಣಗಳನ್ನು ಏಜೆಂಟ್‌ಗೆ ಒದಗಿಸುವ ಕೋರ್ಸ್‌ನ ಮಾದರಿ. ನೋಡಿ
[ಹೋಲಿಕೆ ಕೋಷ್ಟಕ](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ಮತ್ತು ಈ ಪದಕೋಶ ನಮೂದುಗಳು
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) ಮತ್ತು
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## ಮಾದರಿ ಹೇಗೆ ಒಟ್ಟಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ

ಪ್ರತಿಯೊಂದು ಮಾದರಿಯಲ್ಲೂ ಎರಡು ಪ್ರೋಗ್ರಾಂಗಳಿವೆ:

- ಒಂದು **ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್** ಇದು Responses ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಒದಗಿಸುತ್ತದೆ
  `http://localhost:8088`. ಇದು MCP ಮೂಲಕ ನಿಮ್ಮ toolboxಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ; ಇದರೊಂದಿಗೆ
  Microsoft Entra ಟೋಕನ್ ಬಳಸಿ, ಮಾದರಿಗೆ ಉಪಕರಣಗಳನ್ನು ಆಯ್ಕೆ ಮಾಡಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ.
- ಒಬ್ಬ ಸಣ್ಣ **ಕರೆಮಾಡುವವರು** ಏಜೆಂಟ್‌ಗೆ ಪ್ರಶ್ನೆ ಕಳುಹಿಸುವವರು. ಏಜೆಂಟ್‌ಗೆ ಅನುಮೋದನೆ ಅಗತ್ಯವಿರುವ ಉಪಕರಣವನ್ನು
  ಚಲಾಯಿಸಬೇಕಾದಾಗ, ಕರೆಮಾಡುವವರು ಉಪಕರಣದ ಹೆಸರು ಮತ್ತು
  ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ತೋರಿಸಿ, ಏನನ್ನಾದರೂ ಚಲಾಯಿಸುವ ಮೊದಲು ನಿಮ್ಮನ್ನು `y/N` ಕೇಳುತ್ತಾರೆ.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*ಪಠ್ಯ ಪರ್ಯಾಯ:* ನೀವು ಕರೆಮಾಡುವವರಿಗೆ ಪ್ರಶ್ನೆ ಕೇಳುತ್ತೀರಿ, ಮತ್ತು ಕರೆಮಾಡುವವರು ಅದನ್ನು
ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗೆ ಕಳುಹಿಸುತ್ತಾರೆ. ಏಜೆಂಟ್ toolboxನ ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. ಮಾದರಿ ಅನುಮೋದನೆ ಅಗತ್ಯವಿರುವ
ಉಪಕರಣವನ್ನು ಆರಿಸಿದಾಗ, ಅದನ್ನು ಕರೆಯುವ ಬದಲು ಏಜೆಂಟ್ ಅನುಮೋದನೆ ಕೋರಿಕೆಯನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.
ಕರೆಮಾಡುವವರು ಉಪಕರಣದ ಹೆಸರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ತೋರಿಸಿ, ನಿಮ್ಮ `y`.
ಉತ್ತರವನ್ನು ಕೇಳುತ್ತಾರೆ. ಅದು ನಿಮ್ಮ ಉತ್ತರವನ್ನು ಅದೇ ಸಂಭಾಷಣೆಗೆ ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ನೀವು ಅನುಮೋದಿಸಿದರೆ ಮಾತ್ರ ಏಜೆಂಟ್ ಉಪಕರಣವನ್ನು ಕರೆಯುತ್ತದೆ;
ಇಲ್ಲದಿದ್ದರೆ ಉಪಕರಣವಿಲ್ಲದೆ ಉತ್ತರಿಸುತ್ತದೆ.

| ಭಾಷೆ | ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ | ಕರೆಮಾಡುವವರು | ಅನುಮೋದನೆ ಪರಿಶೀಲನೆ |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

ಸೆಟಪ್ ಮತ್ತು ಚಲಾಯಿಸುವ ಹಂತಗಳು ಇಲ್ಲಿವೆ [Python README](python/README.md) ಮತ್ತು
[.NET README](dotnet/README.md).

## ಅನುಮೋದನೆ ನಿಮ್ಮ ಕೋಡ್‌ನ ಜವಾಬ್ದಾರಿ

toolboxನಲ್ಲಿ, ನೀವು ಉಪಕರಣವೊಂದಕ್ಕೆ ಹೀಗೆ ಗುರುತು ಹಾಕಬಹುದು `require_approval=always`
([ಕಾನ್ಫಿಗರ್ ಮಾಡಿ require_approval ಉಪಕರಣದಲ್ಲಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
ಆ ಸೆಟ್ಟಿಂಗ್ **ಮೆಟಾಡೇಟಾ**. toolbox MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ **ತಡೆಯುವುದಿಲ್ಲ**
`tools/call` ಆ ಉಪಕರಣಕ್ಕಾಗಿ, ಆದ್ದರಿಂದ ಯಾರನ್ನೂ
ಕೇಳದೆಯೇ ಏಜೆಂಟ್ ಅದನ್ನು ಕರೆಯಬಹುದು. “ಯಾವಾಗಲೂ ಮೊದಲು ಕೇಳಿ” ಎಂಬಂತಹ ಸಿಸ್ಟಂ ಪ್ರಾಂಪ್ಟ್‌ನ ವಾಕ್ಯವೂ
ಯಾವುದನ್ನೂ ಜಾರಿಗೊಳಿಸುವುದಿಲ್ಲ. ಏಜೆಂಟ್ ಅನ್ನು ಚಲಾಯಿಸುವ ಕೋಡ್ ವಿರಾಮಗೊಳಿಸಿ, ಬಳಕೆದಾರರನ್ನು ಕೇಳಿ,
ಹೌದು ಎಂದ ನಂತರವೇ ಮುಂದುವರಿಯಬೇಕು. ನೋಡಿ
[ಉಪಕರಣ ಅನುಮೋದನೆಯನ್ನು ಜಾರಿಗೊಳಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

ಏಜೆಂಟ್ ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳು ಸಹಾಯ ಮಾಡುತ್ತವೆ, ಆದರೆ ಅವು ಪರಿಶೀಲನೆಯಲ್ಲ:

- Pythonನಲ್ಲಿ, `FoundryToolbox` ಉಪಕರಣದ `require_approval` ಮೆಟಾಡೇಟಾವನ್ನು
  ನೀವು ಹೊಂದಿಸದಿದ್ದಾಗ ಓದುತ್ತದೆ `approval_mode`, ಮತ್ತು ಆ ಉಪಕರಣದ ಕರೆಯನ್ನು
  `mcp_approval_request`.
- ನಲ್ಲಿ .NET `AddFoundryToolboxes` ಸುತ್ತುವರಿಯುತ್ತದೆ `always` ಉಪಕರಣಗಳನ್ನು; ಇದರಿಂದ ಅವು
  ಚಲಾಯಿಸುವ ಬದಲು ಅನುಮೋದನೆ ಕೋರಿಕೆಯನ್ನು ಸೃಷ್ಟಿಸುತ್ತವೆ.

ಎರಡೂ ಕೇವಲ **ಸೃಷ್ಟಿಸುವುದು** ಕೋರಿಕೆಯನ್ನು ಮಾತ್ರ. ಅದನ್ನು ಒಬ್ಬ ವ್ಯಕ್ತಿಗೆ ತೋರಿಸಿ
ಉತ್ತರವನ್ನು ಹಿಂತಿರುಗಿಸುವ ಕೆಲಸ ಇನ್ನೂ ಬಾಕಿ ಇರುತ್ತದೆ. ಈ ಮಾದರಿಗಳಲ್ಲಿ ಅದನ್ನು ಕರೆಮಾಡುವವರು ಮಾಡುತ್ತಾರೆ, ಮತ್ತು ನಿರ್ಧಾರವನ್ನು
ನೀವು ಪರೀಕ್ಷಿಸಬಹುದಾದ ಒಂದು ಚಿಕ್ಕ ಫಂಕ್ಷನ್ ಮಾಡುತ್ತದೆ:

- ನೀವು ಟೈಪ್ ಮಾಡಿದಾಗ ಮಾತ್ರ ಅದು ಅನುಮೋದಿಸುತ್ತದೆ `y` ಅಥವಾ `yes`.
- ಇದು **ನಿರಾಕರಿಸುತ್ತದೆ** ಖಾಲಿ ಸಾಲು ಸೇರಿದಂತೆ ಉಳಿದ ಎಲ್ಲವನ್ನೂ.
- ಇದು **ನಿರಾಕರಿಸುತ್ತದೆ** ಕೇಳಲು ಯಾರೂ ಇಲ್ಲದಿದ್ದರೆ (ಉದಾಹರಣೆಗೆ, ಇನ್‌ಪುಟ್ ಪೈಪ್ ಮೂಲಕ ಬಂದಿದ್ದರೆ ಅಥವಾ
  ಪ್ರೋಗ್ರಾಂ CIನಲ್ಲಿ ಚಲಿಸುತ್ತಿದ್ದರೆ).
- ಇದು **ನಿರಾಕರಿಸುತ್ತದೆ** ತನ್ನಿಗೆ ಬಂದಿರದ ಕೋರಿಕೆಯನ್ನು, ಅಥವಾ ಉಪಕರಣದ ಹೆಸರು ಇಲ್ಲದಿರುವ ಅಥವಾ
  JSON ಆಬ್ಜೆಕ್ಟ್ ಆಗಿರದ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿರುವ ಕೋರಿಕೆಯನ್ನು.
- ಇದು ಉತ್ತರವನ್ನು `mcp_approval_response` ಹೊಂದಾಣಿಕೆಯಾಗುವ
  `approval_request_id`ಅದೇ ಸಂಭಾಷಣೆಯಲ್ಲಿ ಕಳುಹಿಸುತ್ತದೆ (`previous_response_id`).

Python (`approval.py`, ಸಂಕ್ಷಿಪ್ತ ರೂಪ; ಪೂರ್ಣ ಆವೃತ್ತಿಯು ನಿರಾಕರಣೆಯ ಕಾರಣವನ್ನೂ ತೋರಿಸುತ್ತದೆ):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) ನಲ್ಲಿ ಅದೇ ನಿಯಮಗಳನ್ನು ಅನುಸರಿಸುತ್ತದೆ `ApprovalGate.Decide`.

> [!IMPORTANT]
> **ಪ್ರತಿಕ್ರಿಯೆ ಸಂಗ್ರಹಣೆಯನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಬೇಡಿ.** ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಪ್ರತಿ ಬಾಕಿ ಇರುವ ಅನುಮೋದನೆ
> ಕೋರಿಕೆಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ, ಇದರಿಂದ ನಿಮ್ಮ ಉತ್ತರವನ್ನು ಅದಕ್ಕೆ ಹೊಂದಿಸಬಹುದು. ಕರೆಮಾಡುವವರು
> `"store": false`ಅನ್ನು ಕಳುಹಿಸಿದರೆ, Python ಹೋಸ್ಟ್ ಆ ಸ್ಥಿತಿಯನ್ನು ಉಳಿಸುವುದಿಲ್ಲ, ಮತ್ತು ನಿಮ್ಮ
> `mcp_approval_response` ಹೊಂದಾಣಿಕೆ ಮಾಡಲಾಗುವುದಿಲ್ಲ. ಮಾದರಿಗಳು ಎಂದಿಗೂ ಹೊಂದಿಸುವುದಿಲ್ಲ `store`.

Learn ಶಿಫಾರಸು ಮಾಡುವುದು `require_approval: never` ನಿಮ್ಮ ರನ್‌ಟೈಮ್ ವಿರಾಮಗೊಳಿಸಲು,
ಉತ್ತರವನ್ನು ಸಂಗ್ರಹಿಸಲು ಮತ್ತು ಮುಂದುವರಿಯಲು ಸಾಧ್ಯವಿಲ್ಲದ ಹೊರತು. ಈ ಮಾದರಿಗಳಿಗೆ ಅದು ಸಾಧ್ಯ; ಅದಕ್ಕಾಗಿಯೇ ಅವು
`always`ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ. ಇದನ್ನು ಕೋರ್ಸ್‌ನ ಇತರ ಅನುಮೋದನೆ ವಿಷಯಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ:

- ಇಲ್ಲಿನ ಅನುಮೋದನೆ ಮಾರ್ಗದರ್ಶನ [ನಿಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ LLM ಸೇರಿಸಿ](../../03-GettingStarted/03-llm-client/README.md).
- ಟೈಪ್ ಮಾಡಿದ-`yes` ಅನುಮೋದನೆ [ಪಾಠ 5.13](../mcp-foundry-agent-integration/README.md).
- [ಅನುಮೋದನೆ ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಜವಾಬ್ದಾರಿ](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  ಪಾಠ 3.16ರಲ್ಲಿ.
- ಇಲ್ಲಿ [ಭದ್ರತಾ ಮಾಡ್ಯೂಲ್](../../02-Security/README.md).

## toolbox ಆವೃತ್ತಿಯನ್ನು ನಿಗದಿಪಡಿಸಿ

toolboxಗೆ ಮಾಡುವ ಪ್ರತಿಯೊಂದು ಬದಲಾವಣೆಯೂ ಹೊಸ, ಬದಲಾಯಿಸಲಾಗದ **ಆವೃತ್ತಿಯನ್ನು**
([ಸೃಷ್ಟಿಸುತ್ತದೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
ಮೊದಲ ಆವೃತ್ತಿಯೇ toolboxನ `default_version`ಆಗುತ್ತದೆ. ನಂತರದ ಆವೃತ್ತಿಗಳು
ನೀವು
[ಒಂದನ್ನು ಡೀಫಾಲ್ಟ್ ಆಗಿ ಪ್ರಚಾರ ಮಾಡುವವರೆಗೆ ಏಜೆಂಟ್‌ಗಳಿಗೆ ತಲುಪುವುದಿಲ್ಲ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolboxಗೆ ಎರಡು ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳಿವೆ
([toolbox MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪಡೆಯಿರಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| ಪಾತ್ರ | ಎಂಡ್‌ಪಾಯಿಂಟ್ | ವರ್ತನೆ |
| --- | --- | --- |
| ಗ್ರಾಹಕ | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | ಯಾವಾಗಲೂ ಪ್ರಸ್ತುತ `default_version` |
| ಡೆವಲಪರ್ | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ನಿಖರವಾಗಿ ಆ ಆವೃತ್ತಿಯನ್ನೇ ಒದಗಿಸುತ್ತದೆ |

ಸೂಕ್ತವಾದದ್ದನ್ನು ಆರಿಸಿ
([toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್ ಆರಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **ಡೀಫಾಲ್ಟ್ ಅನ್ನು ಅನುಸರಿಸಿ** (ಗ್ರಾಹಕ ಎಂಡ್‌ಪಾಯಿಂಟ್). ಹೊಸ ಆವೃತ್ತಿಯನ್ನು ಪ್ರಚಾರ ಮಾಡುವುದರಿಂದ ಬದಲಾಗುವುದು
  ಮರುನಿಯೋಜನೆ ಮಾಡದೆಯೇ ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಉಪಕರಣಗಳು. ಎರಡೂ ಮಾದರಿಗಳಲ್ಲಿ ಇದು ಡೀಫಾಲ್ಟ್ ಆಗಿ ನಡೆಯುತ್ತದೆ.
- **ಒಂದು ಆವೃತ್ತಿಯನ್ನು ನಿಗದಿಪಡಿಸಿ** (ಡೆವಲಪರ್ ಎಂಡ್‌ಪಾಯಿಂಟ್). ನಿಮ್ಮ ಏಜೆಂಟ್ ಅದೇ ಉಪಕರಣಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ
  ನೀವು ಅದರ ಕಾನ್ಫಿಗರೇಶನ್ ಬದಲಾಯಿಸುವವರೆಗೆ. ಆವೃತ್ತಿಯನ್ನು ಪ್ರಚಾರ ಮಾಡುವ ಮೊದಲು ಪರೀಕ್ಷಿಸಲು, ಅಥವಾ
  ಬದಲಾವಣೆಗಳನ್ನು ಒಂದೊಂದೇ ಏಜೆಂಟ್‌ಗೆ ಬಿಡುಗಡೆ ಮಾಡಲು ಇದನ್ನು ಬಳಸಿ.

Python ಮಾದರಿಯಲ್ಲಿ, ಹೊಂದಿಸುವ ಮೂಲಕ ಆವೃತ್ತಿಯನ್ನು ನಿಗದಿಪಡಿಸಿ `TOOLBOX_ENDPOINT` ಅನ್ನು
ಡೆವಲಪರ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ; ಇದು `TOOLBOX_NAME`ಗಿಂತ ಆದ್ಯತೆ ಪಡೆಯುತ್ತದೆ. .NET ಮಾದರಿ
ಬಳಸುತ್ತದೆ `AddFoundryToolboxes` toolbox ಹೆಸರಿನೊಂದಿಗೆ; ಇದು ಗ್ರಾಹಕ
ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ ಡೀಫಾಲ್ಟ್ ಆವೃತ್ತಿಯನ್ನು ಅನುಸರಿಸುತ್ತದೆ.

## ದೊಡ್ಡ toolboxನಲ್ಲಿ ಉಪಕರಣಗಳನ್ನು ಹುಡುಕಿ

ಒಂದು toolboxನಲ್ಲಿ ಅನೇಕ ಉಪಕರಣಗಳಿದ್ದರೆ, ಅವುಗಳ ಎಲ್ಲಾ ವಿವರಣೆಗಳನ್ನು ಮಾದರಿಗೆ ಕಳುಹಿಸುವುದು
ಸಂದರ್ಭವನ್ನು ವ್ಯರ್ಥಮಾಡುತ್ತದೆ ಮತ್ತು ತಪ್ಪು ಆಯ್ಕೆಗಳ ಸಾಧ್ಯತೆಯನ್ನು ಹೆಚ್ಚಿಸುತ್ತದೆ.
[ಉಪಕರಣ ಹುಡುಕಾಟ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
ಇದನ್ನು ಪರಿಹರಿಸುತ್ತದೆ. toolboxಗೆ ಸೇರಿಸಿ `{"type": "toolbox_search"}` ಅಥವಾ ಆಯ್ಕೆಮಾಡಿ **ಉಪಕರಣ
ಹುಡುಕಾಟ** Foundry Toolkitನಲ್ಲಿ. ನಂತರ `tools/list` toolboxನ ಉಪಕರಣಗಳನ್ನು ಮರೆಮಾಡಿ, ಬದಲಿಗೆ
ಎರಡು ಸಹಾಯಕ ಉಪಕರಣಗಳನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ
([ಉಪಕರಣ ಹುಡುಕಾಟ ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` ಸ್ವಾಭಾವಿಕ ಭಾಷೆಯ `query` ಮತ್ತು ಐಚ್ಛಿಕ `limit`
  (ಡೀಫಾಲ್ಟ್ 5, ಗರಿಷ್ಠ 10) ಅನ್ನು ಸ್ವೀಕರಿಸಿ, ಅತ್ಯುತ್ತಮವಾಗಿ ಹೊಂದುವ ಉಪಕರಣಗಳ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಅವುಗಳನ್ನು
  BM25 ಮೂಲಕ ಶ್ರೇಣೀಕರಿಸಲಾಗುತ್ತದೆ.
- `call_tool` ಹುಡುಕಾಟದಲ್ಲಿ ಕಂಡುಬಂದ ಉಪಕರಣವನ್ನು ಹೆಸರಿನ ಮೂಲಕ ಚಲಾಯಿಸುತ್ತದೆ.

toolboxನಲ್ಲಿ 10–15ಕ್ಕಿಂತ ಹೆಚ್ಚು ಉಪಕರಣಗಳಿದ್ದರೆ ಉಪಕರಣ ಹುಡುಕಾಟವನ್ನು ಬಳಸುವಂತೆ Learn ಸೂಚಿಸುತ್ತದೆ. ಪ್ರಮುಖ ಉಪಕರಣಗಳನ್ನು
ಸುಲಭವಾಗಿ ಹುಡುಕಲು, ಹೊಂದಿಸಿ `pin` ಅಥವಾ `additional_search_text` ಉಪಕರಣದಲ್ಲಿ
([ಉಪಕರಣ ಅನ್ವೇಷಣೆಯನ್ನು ಸೂಕ್ಷ್ಮವಾಗಿ ಹೊಂದಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

ಅನುಮೋದನೆ ಇನ್ನೂ ಅನ್ವಯಿಸುತ್ತದೆ: ಕರೆಮಾಡುವವರ ಪರಿಶೀಲನೆಯು **ನಿಜವಾದ** ಉಪಕರಣದ ಹೆಸರು ಮತ್ತು
ಅನುಮೋದನೆ ಕೋರಿಕೆಯಲ್ಲಿನ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ನೋಡುತ್ತದೆ; ಆದ್ದರಿಂದ ಕೋರಿಕೆಯನ್ನು ಅನುಮೋದಿಸುವ ಮೊದಲು ಅವುಗಳನ್ನು ಎಚ್ಚರಿಕೆಯಿಂದ ಓದಿ.
`call_tool` ಉಪಕರಣ ಹುಡುಕಾಟ ಬಳಸಲು ಮಾದರಿಗಳಲ್ಲಿ ಕೋಡ್ ಬದಲಾವಣೆಗಳ ಅಗತ್ಯವಿಲ್ಲ.

## ಬಳಕೆದಾರರ ಪರವಾಗಿ ಸೈನ್ ಇನ್ ಮಾಡಿ

ನಿಮ್ಮ ಏಜೆಂಟ್ ಯಾವಾಗಲೂ ತನ್ನದೇ Entra ಗುರುತನ್ನು ಬಳಸಿ toolboxಗೆ ಸೈನ್ ಇನ್ ಆಗುತ್ತದೆ (ನಿಮ್ಮ
ಸ್ಥಳೀಯವಾಗಿ ಚಲಾಯಿಸುವಾಗ ಡೆವಲಪರ್ ರುಜುವಾತು). ಕೆಲವು ಕೆಳಹಂತದ ಉಪಕರಣಗಳಿಗೂ
ತಿಳಿಯಬೇಕಾಗುತ್ತದೆ **ಯಾವ ಬಳಕೆದಾರರು** ಕೇಳುತ್ತಿದ್ದಾರೆ ಎಂಬುದನ್ನು; ಉದಾಹರಣೆಗೆ, ಆ ಬಳಕೆದಾರರ ಮೇಲ್ ಅಥವಾ
ಫೈಲ್‌ಗಳನ್ನು ಮಾತ್ರ ಓದಲು. ಇದನ್ನು ಉಪಕರಣದ **ಯೋಜನಾ ಸಂಪರ್ಕದಲ್ಲಿ**, ಹೊಂದಿಸಿ; ಏಜೆಂಟ್‌ನ
ಕೋಡ್‌ನಲ್ಲಿ ಅಲ್ಲ ([Microsoft Entra ಬಳಕೆದಾರರ ನಿಯೋಜನೆಯನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

ಸಂಪರ್ಕಕ್ಕಾಗಿ ದೃಢೀಕರಣದ ಪ್ರಕಾರವನ್ನು ಆಯ್ಕೆಮಾಡಿ
([ದೃಢೀಕರಣದ ಪ್ರಕಾರವನ್ನು ಆಯ್ಕೆಮಾಡಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| ದೃಢೀಕರಣದ ಪ್ರಕಾರ | ಯಾರು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಾರೆ | ಟಿಪ್ಪಣಿಗಳು |
| --- | --- | --- |
| `UserEntraToken` | Foundry ಅಥವಾ ಏಜೆಂಟ್ ಗುರುತು, ಬಳಕೆದಾರರ ಪರವಾಗಿ | ಒಳಬರುವ ಏಜೆಂಟ್ ಕೋರಿಕೆಯಿಂದ ಬಳಕೆದಾರರ ಸಂದರ್ಭವನ್ನು ಬಳಸುತ್ತದೆ |
| `AgentOnBehalfOfUser` (**ಪೂರ್ವವೀಕ್ಷಣೆ**) | ಏಜೆಂಟ್ ಗುರುತು, ಬಳಕೆದಾರರ ಪರವಾಗಿ | ಇದಕ್ಕೆ ಅಗತ್ಯವಿದೆ `AgentBlueprint` ಎಂಡ್‌ಪಾಯಿಂಟ್ ಸ್ಕೀಮ್ |
| `OAuth2` | ಸಂಭಾಷಣೆಯ ಸಮಯದಲ್ಲಿ ಬಳಕೆದಾರರು ಉಪಕರಣಕ್ಕೆ ಸೈನ್ ಇನ್ ಆಗುತ್ತಾರೆ | ಬಳಕೆದಾರರು ಪ್ರತ್ಯೇಕ OAuth ಒಪ್ಪಿಗೆಯನ್ನು ಪೂರ್ಣಗೊಳಿಸುತ್ತಾರೆ |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*ಪಠ್ಯ ಪರ್ಯಾಯ:* ಬಳಕೆದಾರರು ಕ್ಲೈಂಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸೈನ್ ಇನ್ ಆಗುತ್ತಾರೆ; ಅದು
ಕೋರಿಕೆಯನ್ನು ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ. ಏಜೆಂಟ್ ತನ್ನದೇ ಟೋಕನ್ ಮತ್ತು ಕೋರಿಕೆಯ ಕಾಲ್ ID ಬಳಸಿ toolbox ಅನ್ನು ಕರೆಯುತ್ತದೆ.
toolbox ಉಪಕರಣದ ಸಂಪರ್ಕವನ್ನು ಹುಡುಕಿ, ಆ ಬಳಕೆದಾರರಿಗಾಗಿ
ನಿಯೋಜಿತ ಟೋಕನ್ ಪಡೆದು, ಕೆಳಹಂತದ ಉಪಕರಣವನ್ನು ಕರೆಯುತ್ತದೆ. ಉಪಕರಣವು
ಆ ಬಳಕೆದಾರರು ನೋಡಬಹುದಾದ ಡೇಟಾವನ್ನು ಮಾತ್ರ ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

ಈ ನಿಯಮಗಳನ್ನು ನೆನಪಿನಲ್ಲಿಡಿ:

- ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಸಂಯೋಜನೆಗಳು ಕೋರಿಕೆಯ ಕಾಲ್ IDಯನ್ನು toolboxಗೆ
  ನಿಮ್ಮ ಪರವಾಗಿ (ಆ `x-agent-foundry-call-id` ಹೆಡರ್‌ಗಾಗಿ)ಕಳುಹಿಸುತ್ತವೆ. ಅದನ್ನು ಎಂದಿಗೂ ಕೋಡ್‌ನಲ್ಲಿ ಸ್ಥಿರವಾಗಿ ಸೇರಿಸಬೇಡಿ ಅಥವಾ
  ಬೇರೆ ಕೋರಿಕೆಯಿಂದ ಬಂದದ್ದನ್ನು ಮರುಬಳಕೆ ಮಾಡಬೇಡಿ.
- [OpenAPI ಉಪಕರಣಗಳು OAuth ಗುರುತು ಪಾಸ್‌ಥ್ರೂ ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolboxನಲ್ಲಿಯೂ ಸಹ. ಅವುಗಳಿಗೆ ಅನಾಮಧೇಯ, ಕೀ-ಆಧಾರಿತ ಅಥವಾ ನಿರ್ವಹಿತ ಗುರುತು
  ದೃಢೀಕರಣವನ್ನು ಬಳಸಿ.
- ಎರಡು ವಿಭಿನ್ನ ಬಳಕೆದಾರರೊಂದಿಗೆ ಪರೀಕ್ಷಿಸಿ, ಪ್ರತಿಯೊಬ್ಬರೂ ತಮ್ಮದೇ ಡೇಟಾವನ್ನು ಮಾತ್ರ ನೋಡುತ್ತಾರೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.
  ಟೋಕನ್‌ಗಳು ಅಥವಾ ಒಪ್ಪಿಗೆ ಲಿಂಕ್‌ಗಳನ್ನು ಲಾಗ್ ಮಾಡಬೇಡಿ.

ಪರಿಕಲ್ಪನೆಗಳಿಗಾಗಿ ನೋಡಿ
[ಬಳಕೆದಾರರ ನಿಯೋಜನೆ ಆಯ್ಕೆಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
ಮತ್ತು
[ಏಜೆಂಟ್ ಅನ್ನು toolboxಗೆ ಸಂಪರ್ಕಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## ಪೂರ್ವವೀಕ್ಷಣೆ ವೈಶಿಷ್ಟ್ಯಗಳು

ಈ toolbox ವೈಶಿಷ್ಟ್ಯಗಳು **ಪೂರ್ವವೀಕ್ಷಣೆಯಲ್ಲಿವೆ**. ಅವು ಬದಲಾಗಬಹುದು, ಮತ್ತು ಅವು
ಪ್ರತಿಯೊಂದು ಪ್ರದೇಶದಲ್ಲೂ ಲಭ್ಯವಿರದೇ ಇರಬಹುದು:

- **ಕೌಶಲ್ಯಗಳು** (**ಪೂರ್ವವೀಕ್ಷಣೆ**):
  [ಕೌಶಲ್ಯಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **ನಿರ್ವಹಿತ ಕನೆಕ್ಟರ್‌ಗಳು** (**ಪೂರ್ವವೀಕ್ಷಣೆ**): ಇದರ ಮೂಲಕ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ನಿರ್ವಹಿತ MCP ಸರ್ವರ್‌ಗಳು
  [ಕನೆಕ್ಟರ್ ನೇಮ್‌ಸ್ಪೇಸ್‌ಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಕಾರ್ಯಗಳು** (**ಪೂರ್ವವೀಕ್ಷಣೆ**):
  [ದೀರ್ಘಕಾಲದ ಕಾರ್ಯಾಚರಣೆಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn ಈ ವೈಶಿಷ್ಟ್ಯವನ್ನು MCP ನಿರ್ದಿಷ್ಟತೆಗೆ ಲಿಂಕ್ ಮಾಡುತ್ತದೆ `2025-11-25`. ಈ ಕೋರ್ಸ್
  ಇದರ ವಿರುದ್ಧ ಇದನ್ನು ಪರೀಕ್ಷಿಸಿಲ್ಲ `2026-07-28`; ನೋಡಿ
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** ದೃಢೀಕರಣ (**ಪೂರ್ವವೀಕ್ಷಣೆ**): ನೋಡಿ
  [ಬಳಕೆದಾರರ ಪರವಾಗಿ ಸೈನ್ ಇನ್ ಮಾಡಿ](#sign-in-on-the-users-behalf).

ಮಾದರಿಗಳು ಯಾವುದೇ ಪೂರ್ವವೀಕ್ಷಣೆ ವೈಶಿಷ್ಟ್ಯವನ್ನು ಅವಲಂಬಿಸಿಲ್ಲ.

## ಮಾದರಿಗಳನ್ನು ಚಲಾಯಿಸಿ

1. ಕನಿಷ್ಠ ಒಂದು ಸಾಧನ ಹೊಂದಿರುವ ಟೂಲ್‌ಬಾಕ್ಸ್ ರಚಿಸಿ ಅಥವಾ ಮರುಬಳಸಿ. ಅನುಮೋದನೆ ಪರಿಶೀಲನೆಯು ಕಾರ್ಯನಿರ್ವಹಿಸುವುದನ್ನು ನೋಡಲು
   ಒಂದು ಸಾಧನವನ್ನು ಗುರುತಿಸಿ `require_approval=always`. ಅನುಸರಿಸಿ
   [ಟೂಲ್‌ಬಾಕ್ಸ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪಡೆಯಿರಿ](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   ಪಾಠ 3.16ರಲ್ಲಿ.
2. ಅನುಸರಿಸಿ [Python README](python/README.md) ಅಥವಾ
   [.NET README](dotnet/README.md) ಹೊಂದಿಸಲು `.env`, ಏಜೆಂಟ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ಚಲಾಯಿಸಲು
   ಕಾಲರ್.
3. ಅನುಮೋದನಾ ಸಾಧನದ ಅಗತ್ಯವಿರುವ ಪ್ರಶ್ನೆಯನ್ನು ಕೇಳಿ. ಉತ್ತರಿಸಿ `n` ಮೊದಲು ಮತ್ತು
   ಸಾಧನವು ಚಲಿಸುವುದಿಲ್ಲ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ. ನಂತರ ಮತ್ತೆ ಕೇಳಿ ಮತ್ತು ಉತ್ತರಿಸಿ `y`.
4. ಆಫ್‌ಲೈನ್ ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ. ಅವು Azure ಇಲ್ಲದೆ ಅನುಮೋದನಾ ನಿಯಮಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ.

## ಇತರ ಭಾಷೆಗಳು

Microsoft ಟೂಲ್‌ಬಾಕ್ಸ್ ಸಂಯೋಜನೆಗಳನ್ನು ನಿರ್ವಹಿಸುವುದು **Python ಮತ್ತು .NET** ಮಾತ್ರ; ಆದ್ದರಿಂದ ಈ
ಪಾಠದಲ್ಲಿ TypeScript, Java ಅಥವಾ Rust ಮಾದರಿಗಳಿಲ್ಲ. ಬೇರೆ ಭಾಷೆಗೆ
ಸರಳ MCP Streamable HTTP ಕ್ಲೈಂಟ್, ಅದರದೇ ಆದ Entra ಸೈನ್-ಇನ್
`https://ai.azure.com/.default`, ಮತ್ತು ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ನ ಸ್ವಂತ ಅನುಷ್ಠಾನ ಬೇಕಾಗುತ್ತದೆ
ರನ್‌ಟೈಮ್ ಒಪ್ಪಂದ
([ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಹೊಂದಿರುವ ಟೂಲ್‌ಬಾಕ್ಸ್ ಬಳಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ಇತರ ಭಾಷೆಗಳ ಮಾದರಿಗಳನ್ನು ಯೋಜಿಸಲಾಗಿದೆ. ಅವುಗಳನ್ನು ಇದರ ವಿರುದ್ಧ ಪರೀಕ್ಷಿಸುವುದಕ್ಕಾಗಿ ಕಾಯಲಾಗುತ್ತಿದೆ
MCP ನಿರ್ದಿಷ್ಟತೆ `2026-07-28`; ಪ್ರಗತಿಯನ್ನು ಇಲ್ಲಿ ಗಮನಿಸಿ
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ಮುಗಿದ ನಂತರ ಸ್ವಚ್ಛಗೊಳಿಸಿ

ನೀವು ರಚಿಸಿದವುಗಳನ್ನು ಅಳಿಸಿ, ಇದರಿಂದ ಅವುಗಳಿಗೆ ಹಣ ಪಾವತಿಸುವುದನ್ನು ನಿಲ್ಲಿಸಬಹುದು. ಬಳಸಿ
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 ಅಥವಾ ಅದಕ್ಕಿಂತ ಹೊಸ ಆವೃತ್ತಿಯ `microsoft.foundry` ವಿಸ್ತರಣೆಯೊಂದಿಗೆ):

1. ಸ್ಥಳೀಯ ಏಜೆಂಟ್ ನಿಲ್ಲಿಸಿ (Ctrl+C) ಮತ್ತು ನಿಮ್ಮ `.env`
   ಫೈಲ್ ಅನ್ನು ಅಳಿಸಿ. Python ಹೋಸ್ಟ್ ಅನ್ನು ಚಲಾಯಿಸಿದ್ದರೆ, ಅದರ ಸ್ಥಳೀಯ ಸ್ಥಿತಿ ಫೋಲ್ಡರ್ ಅನ್ನು ಸಹ ಅಳಿಸಬಹುದು
   (`~/.agentserver/state_stores`, ಅಥವಾ ಇದರಲ್ಲಿರುವ ಫೋಲ್ಡರ್ `AGENTSERVER_STATE_ROOT`).
2. ಟೂಲ್‌ಬಾಕ್ಸ್ ಅಳಿಸಿ. ನಂತರ ಅದರ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕಾರ್ಯನಿರ್ವಹಿಸುವುದಿಲ್ಲ:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ಟೂಲ್‌ಬಾಕ್ಸ್ ಅನ್ನು ನಿಮ್ಮ `azure.yaml`, `azd deploy --all`
   ನಲ್ಲಿ ಘೋಷಿಸಿದ್ದರೆ, ಅದನ್ನು ಮತ್ತೆ ರಚಿಸುತ್ತದೆ; ಅದನ್ನು ಅಲ್ಲಿಂದ ತೆಗೆದುಹಾಕಿ `azure.yaml` ಇಂದಲೂ.
3. ಈ ಪಾಠಕ್ಕಾಗಿ ಮಾತ್ರ ನೀವು ರಚಿಸಿದ ಯಾವುದೇ ಸಂಪರ್ಕಗಳನ್ನು ಅಳಿಸಿ:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. ಒಂದು ವೇಳೆ `azd` ಈ ಪಾಠಕ್ಕಾಗಿ Foundry ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ರಚಿಸಿದ್ದರೆ, ಇದನ್ನು ಚಲಾಯಿಸಿ `azd down` ಇಂದ
   ಆ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ. ಇದು ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ಮತ್ತು ಅದರಲ್ಲಿರುವ
   ಎಲ್ಲವನ್ನೂ ಶಾಶ್ವತವಾಗಿ ಅಳಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಹಂಚಿಕೊಂಡ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಇದನ್ನು ಚಲಾಯಿಸಬೇಡಿ. ನೀವು ಆಯ್ಕೆಮಾಡಿದ್ದು
   ಒಂದು **ಈಗಾಗಲೇ ಇರುವ** ಪ್ರಾಜೆಕ್ಟ್ ಆಗಿದ್ದರೆ, `azd down` ಪ್ರಾಜೆಕ್ಟ್, ಅದರ ಸಂಪನ್ಮೂಲ ಗುಂಪು
   ಮತ್ತು ನೀವು ನಿಯೋಜಿಸಿದ ಯಾವುದೇ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಅನ್ನು ಹಾಗೆಯೇ ಉಳಿಸುತ್ತದೆ; ಇನ್ನು ಅಗತ್ಯವಿಲ್ಲದವುಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಅಳಿಸಿ
   ಪ್ರತ್ಯೇಕವಾಗಿ (ಉದಾಹರಣೆಗೆ, Foundry ಪೋರ್ಟಲ್‌ನಲ್ಲಿ).
5. ಈ ಪಾಠಕ್ಕಾಗಿಯೇ ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ರಚಿಸಿದ್ದರೆ, ಬದಲಿಗೆ ಅದನ್ನು
   Azure ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಅಳಿಸಬಹುದು.

ನೋಡಿ [ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## ದೋಷನಿವಾರಣೆ

| ಲಕ್ಷಣ | ಏನು ಪರಿಶೀಲಿಸಬೇಕು |
| --- | --- |
| ಸೆಟ್ಟಿಂಗ್ ಇಲ್ಲ ಎಂಬ ದೋಷದೊಂದಿಗೆ ಏಜೆಂಟ್ ನಿರ್ಗಮಿಸುತ್ತದೆ | ನಕಲಿಸಿ `.env.example` ಗೆ `.env` ಮತ್ತು ಪ್ರತಿಯೊಂದು ಮೌಲ್ಯವನ್ನು ಭರ್ತಿ ಮಾಡಿ. |
| ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಿಂದ HTTP 401 ಅಥವಾ 403 | ಮತ್ತೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `az login`, ಮತ್ತು ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿನ ನಿಮ್ಮ ಪಾತ್ರವನ್ನು ಪರಿಶೀಲಿಸಿ. ನೋಡಿ [ಟೂಲ್‌ಬಾಕ್ಸ್‌ಗೆ ಏಜೆಂಟ್ ಅನ್ನು ದೃಢೀಕರಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| ಏಜೆಂಟ್ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ, ಆದರೆ ಯಾವುದೇ ಸಾಧನಗಳಿಲ್ಲ | ಪರಿಶೀಲಿಸಿ `TOOLBOX_NAME` ಮತ್ತು ಡೀಫಾಲ್ಟ್ ಆವೃತ್ತಿಯಲ್ಲಿ ಸಾಧನಗಳಿವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ. ನೋಡಿ [ಸಂಪರ್ಕದ ದೋಷನಿವಾರಣೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| ಅನುಮೋದನೆ ಕೇಳುವ ಸೂಚನೆ ಕಾಣಿಸುವುದಿಲ್ಲ | ಏಜೆಂಟ್ ಬಳಸುವ ಆವೃತ್ತಿಯಲ್ಲಿ ಸಾಧನವನ್ನು ಗುರುತಿಸಿಲ್ಲ. ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ ಅಥವಾ ಅದನ್ನು ಪಿನ್ ಮಾಡಿ. `require_approval=always` ಅನುಮೋದನೆಯ ಉತ್ತರವನ್ನು ತಿರಸ್ಕರಿಸಲಾಗಿದೆ |
| ಕಾಲರ್ ಉತ್ತರವನ್ನು ಹೊಸ ಸಂಭಾಷಣೆಯಲ್ಲಿ ಕಳುಹಿಸಿದೆ, ಅಥವಾ ಸಂಗ್ರಹಣೆಯನ್ನು ಆಫ್ ಮಾಡಲಾಗಿತ್ತು. ಇದನ್ನು ಬಳಸಿ ಉತ್ತರ ಕಳುಹಿಸಿ | ಮತ್ತು `previous_response_id` ಅನ್ನು ಹೊಂದಿಸಬೇಡಿ `store` ಗೆ `false`. |
| ಕೇಳದೆಯೇ ಕಾಲರ್ ನಿರಾಕರಿಸುತ್ತದೆ | ಇನ್‌ಪುಟ್ ಸಂವಾದಾತ್ಮಕವಾಗಿಲ್ಲ (ಪೈಪ್ ಮಾಡಲಾಗಿದೆ ಅಥವಾ CI). ಕಾಲರ್ ಅನ್ನು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಚಲಾಯಿಸಿ. |
| ಬೇರೆ ಯಾವುದಾದರೂ | ನೋಡಿ [ಪಾಠ 3.16ರ ದೋಷನಿವಾರಣೆ](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) ಮತ್ತು [ದೋಷನಿವಾರಣೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). ಬೆಂಬಲ ವಿನಂತಿಗಳಲ್ಲಿ ಟೋಕನ್‌ಗಳನ್ನು ಎಂದಿಗೂ ಸೇರಿಸಬೇಡಿ. |

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

1. ಒಂದು ಸಾಧನವನ್ನು ಹೀಗೆ ಗುರುತಿಸಲಾಗಿದೆ `require_approval=always`. ಅನುಮೋದಿಸದ ಕರೆಯನ್ನು ಯಾವುದು ತಡೆಯುತ್ತದೆ?
   *ನಿಮ್ಮ ಕೋಡ್: ಕಾಲರ್ ಬಳಕೆದಾರರನ್ನು ಕೇಳುತ್ತದೆ ಮತ್ತು ಸ್ಪಷ್ಟವಾದ ಹೌದು ಎಂದಾಗ ಮಾತ್ರ ಅನುಮೋದಿಸುತ್ತದೆ.
   ಟೂಲ್‌ಬಾಕ್ಸ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕರೆಯನ್ನು ನಿರ್ಬಂಧಿಸುವುದಿಲ್ಲ.*
2. ನಿಮ್ಮ ಕಾಲರ್ ಟರ್ಮಿನಲ್ ಇಲ್ಲದ CI ಪರಿಸರದಲ್ಲಿ ಚಲಿಸುತ್ತದೆ. ಅನುಮೋದನೆ ಪರಿಶೀಲನೆಯು ಏನು ಮಾಡಬೇಕು?
   *ಕರೆಯನ್ನು ನಿರಾಕರಿಸಬೇಕು.*
3. ನೀವು ಟೂಲ್‌ಬಾಕ್ಸ್‌ನ ಆವೃತ್ತಿ 3 ಅನ್ನು ರಚಿಸಿದ್ದೀರಿ, ಆದರೆ ಏಜೆಂಟ್‌ಗಳು ಇನ್ನೂ ಆವೃತ್ತಿ 2 ಅನ್ನು ಬಳಸುತ್ತಿವೆ. ಏಕೆ?
   *ಆವೃತ್ತಿ 3 ಅನ್ನು ಡೀಫಾಲ್ಟ್ ಆಗಿ ಪ್ರಚಾರ ಮಾಡಿಲ್ಲ. ಅದನ್ನು ಪ್ರಚಾರ ಮಾಡಿ ಅಥವಾ ಏಜೆಂಟ್‌ಗಳನ್ನು
   ಆವೃತ್ತಿ 3ರ ಡೆವಲಪರ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಪಿನ್ ಮಾಡಿ.*
4. ಸಾಧನಗಳ ಹುಡುಕಾಟವನ್ನು ಯಾವಾಗ ಸಕ್ರಿಯಗೊಳಿಸಬೇಕು? *ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಲ್ಲಿ ಅನೇಕ ಸಾಧನಗಳಿದ್ದಾಗ (Learn
   10–15ಕ್ಕಿಂತ ಹೆಚ್ಚು ಸಾಧನಗಳನ್ನು ಸೂಚಿಸುತ್ತದೆ).*

## ಸಾರಾಂಶ ಮತ್ತು ಮುಂದಿನ ಹಂತ

Foundry ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಿಂದ ತನ್ನ ಸಾಧನಗಳನ್ನು ಪಡೆಯುವ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಅನ್ನು ನೀವು ಚಲಾಯಿಸಿದ್ದೀರಿ, ಮತ್ತು
ಟೂಲ್‌ಬಾಕ್ಸ್ ಅದನ್ನು ಜಾರಿಗೊಳಿಸದ ಕಾರಣ ನಿಮ್ಮ ಸ್ವಂತ ಕೋಡ್‌ನಲ್ಲಿ ಅನುಮೋದನೆ ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸಿದ್ದೀರಿ
`require_approval`. ಆವೃತ್ತಿಗಳನ್ನು ಹೇಗೆ ಪಿನ್ ಮಾಡುವುದು, ದೊಡ್ಡ ಟೂಲ್‌ಬಾಕ್ಸ್‌ಗಳಲ್ಲಿ ಹುಡುಕುವುದು,
ಮತ್ತು ಬಳಕೆದಾರರ ಪರವಾಗಿ ಸೈನ್ ಇನ್ ಮಾಡುವುದನ್ನೂ ನೀವು ನೋಡಿದ್ದೀರಿ. ನೆನಪಿಡಿ [ಸ್ವಚ್ಛಗೊಳಿಸಲು](#clean-up-when-you-finish),
ನಂತರ ಹಿಂತಿರುಗಿ [ಸುಧಾರಿತ ವಿಷಯಗಳ ಅವಲೋಕನಕ್ಕೆ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
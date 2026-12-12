# Foundry Toolbox ಬಳಸಿ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ನಿರ್ಮಿಸಿ

**ಐಚ್ಛಿಕ – ಕ್ಲೌಡ್ ಅಗತ್ಯ.** ಈ ಪಾಠವು ಉಚಿತ ಆರಂಭಿಕರ ಟ್ರ್ಯಾಕ್‌ನ ಭಾಗವಲ್ಲ.

**ಹಂತ 5 · ಮುಂದುವರಿದ · ಐಚ್ಛಿಕ.** **ಅಂದಾಜು ಸಮಯ:** 60–90 ನಿಮಿಷಗಳು,
ಕ್ಲೌಡ್ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸುವ ಸಮಯವನ್ನು ಹೊರತುಪಡಿಸಿ. **ಪೂರ್ವಾಪೇಕ್ಷೆ:**
[Foundry Toolbox ಎಂದರೇನು?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(ಪಾಠ 3.16) ಮತ್ತು
[Foundry ಏಜೆಂಟ್‌ಗಳೊಂದಿಗೆ MCP ಅನ್ನು ಸಂಯೋಜಿಸಿ](../mcp-foundry-agent-integration/README.md)
(ಪಾಠ 5.13).

> [!WARNING]
> **Azure ಅಗತ್ಯವಿದೆ (ಪಾವತಿಸಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳು).** ನಿಮಗೆ Azure ಚಂದಾದಾರಿಕೆ,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> toolbox ಹೊಂದಿರುವ ಪ್ರಾಜೆಕ್ಟ್ ಮತ್ತು ನಿಯೋಜಿತ ಮಾದರಿ ಅಗತ್ಯವಿದೆ. ಈ ಸಂಪನ್ಮೂಲಗಳು ಲಭ್ಯವಿರುವ ಅವಧಿಯಲ್ಲಿ ಅವುಗಳಿಗೆ ಹಣ ವೆಚ್ಚವಾಗಬಹುದು
> ಉಚಿತ ಆರಂಭಿಕರ ಟ್ರ್ಯಾಕ್ ಅನುಸರಿಸುತ್ತಿದ್ದರೆ ಈ ಪಾಠವನ್ನು ಬಿಟ್ಟುಬಿಡಿ; ಕೋರ್ಸ್‌ನ ನಂತರದ ಯಾವುದೂ ಇದನ್ನು ಅವಲಂಬಿಸಿಲ್ಲ. ಮುಗಿಸಿದಾಗ,
> ನೀವು ಮುಗಿಸಿದಾಗ ಸ್ವಚ್ಛಗೊಳಿಸಿ
> [ಅನ್ನು ಅನುಸರಿಸಿ.](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಳ್ಳುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಹೋಸ್ಟ್ ಮಾಡಿದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕುರಿತು ಎಚ್ಚರಿಕೆ:** ಆ ಗುರಿ ಈ ಕೋರ್ಸ್‌ನ ಸ್ಥಳೀಯ ಕೋಡ್ ಮತ್ತು
ಟೂಲಿಂಗ್‌ಗೆ ಅನ್ವಯಿಸುತ್ತದೆ; Microsoft‌ನ ಹೋಸ್ಟ್ ಮಾಡಿದ ಸೇವೆಗೆ ಅಲ್ಲ. ಹೋಸ್ಟ್ ಮಾಡಿದ Foundry Toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್ ಯಾವ MCP
ಆವೃತ್ತಿಯನ್ನು ಬಳಸುತ್ತದೆ ಎಂಬುದನ್ನು ಈ ಪಾಠ ಖಚಿತಪಡಿಸುವುದಿಲ್ಲ, ಮತ್ತು ಆ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಕೋರ್ಸ್
ಇದರೊಂದಿಗೆ ಪರೀಕ್ಷಿಸಿಲ್ಲ `2026-07-28`. ಇಲ್ಲಿನ ಮಾದರಿಗಳು toolbox ಅನ್ನು
Microsoft‌ನ ಏಜೆಂಟ್ ಲೈಬ್ರರಿಗಳ ಮೂಲಕ ಕರೆಯುತ್ತವೆ, ಆದ್ದರಿಂದ ಅವು ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು ತೋರಿಸುವುದಿಲ್ಲ.
ಯಾವುದೇ `2026-07-28` ವರ್ತನೆಯನ್ನು ಅವಲಂಬಿಸುವ ಮೊದಲು,
[Foundry Toolbox ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ಪರಿಶೀಲಿಸಿ ಮತ್ತು
[ಪಾಠ 3.16ರ ಪಟ್ಟಿ ಸ್ಕ್ರಿಪ್ಟ್](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
ಚಲಾಯಿಸಿ; ಅದು ನಿಮ್ಮ toolbox ಒಪ್ಪಂದ ಮಾಡಿಕೊಳ್ಳುವ ಆವೃತ್ತಿಯನ್ನು ತೋರಿಸುತ್ತದೆ. ಪ್ರಗತಿಯನ್ನು ಇಲ್ಲಿ ಟ್ರ್ಯಾಕ್ ಮಾಡಿ
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ನೀವು ಏನು ಕಲಿಯುವಿರಿ

ಈ ಪಾಠದ ಅಂತ್ಯಕ್ಕೆ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- Foundry
  toolbox ನಿಂದ ತನ್ನ ಟೂಲ್‌ಗಳನ್ನು ಪಡೆಯುವ, Python ಅಥವಾ .NET ನಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಅನ್ನು ಚಲಾಯಿಸಿ.
- ಇದರಿಂದ `require_approval=always` ಟೂಲ್ ಕರೆಯುವಿಕೆ ಸ್ವತಃ ನಿಲ್ಲುವುದಿಲ್ಲ ಎಂಬುದನ್ನು ತೋರಿಸಿ, ಮತ್ತು
  ಬಳಕೆದಾರರನ್ನು ಮೊದಲು ಕೇಳುವ, ಕರೆ ಮಾಡುವವರ ಬದಿಯ ಅನುಮೋದನೆ ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸಿ.
- ಏಜೆಂಟ್ ಅನ್ನು ಒಂದು toolbox ಆವೃತ್ತಿಗೆ ಪಿನ್ ಮಾಡಿ, ಪ್ರಚಾರ ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ ಎಂಬುದನ್ನು ವಿವರಿಸಿ.
- ದೊಡ್ಡ toolbox ಗಾಗಿ ಟೂಲ್ ಹುಡುಕಾಟವನ್ನು ಯಾವಾಗ ಸಕ್ರಿಯಗೊಳಿಸಬೇಕು ಎಂದು ವಿವರಿಸಿ.
- ಬಳಕೆದಾರರ ಪರವಾಗಿ ಡೌನ್‌ಸ್ಟ್ರೀಮ್ ಟೂಲ್‌ಗೆ toolbox ಹೇಗೆ ಸೈನ್ ಇನ್ ಆಗುತ್ತದೆ ಎಂದು ವಿವರಿಸಿ.

## Toolkit, Toolbox ಮತ್ತು bridge ಬೇರೆಬೇರೆ ವಿಷಯಗಳು

**Foundry Toolkit** ಇದು ಆರಂಭಿಕ ಕೋಡ್ ರಚಿಸಬಲ್ಲ VS Code ವಿಸ್ತರಣೆಯಾಗಿದೆ; ಅದು
toolbox. **Foundry Toolbox** ಈ ಪಾಠ ಬಳಸುವ ನಿರ್ವಹಿತ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಆಗಿದೆ. ಈ ಪಾಠದಲ್ಲಿನ
**MCP bridge** ಎಂಬುದು [ಪಾಠ 5.13](../mcp-foundry-agent-integration/README.md) ರಲ್ಲಿ ಇರುವ
ನಿಮ್ಮದೇ ಕೋಡ್ MCP ಟೂಲ್‌ಗಳನ್ನು ಏಜೆಂಟ್‌ಗೆ ಒದಗಿಸುವ ಕೋರ್ಸ್ ಮಾದರಿಯಾಗಿದೆ. ನೋಡಿ
[ಹೋಲಿಕೆ ಕೋಷ್ಟಕ](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ಮತ್ತು ಪದಕೋಶದ ನಮೂದುಗಳನ್ನು ನೋಡಿ:
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) ಮತ್ತು
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## ಮಾದರಿ ಹೇಗೆ ಒಟ್ಟಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ

ಪ್ರತಿ ಮಾದರಿಯಲ್ಲಿ ಎರಡು ಪ್ರೋಗ್ರಾಂಗಳಿವೆ:

- ಒಂದು **ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್** ಇದು Responses ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಇಲ್ಲಿ ಒದಗಿಸುತ್ತದೆ
  `http://localhost:8088`. ಇದು MCP ಮೂಲಕ ನಿಮ್ಮ toolbox ಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ;
  Microsoft Entra ಟೋಕನ್ ಬಳಸಿ ಮಾದರಿಗೆ ಟೂಲ್‌ಗಳನ್ನು ಆಯ್ಕೆ ಮಾಡಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ.
- ಒಂದು ಚಿಕ್ಕ **ಕರೆ ಮಾಡುವ ಪ್ರೋಗ್ರಾಂ** ಇದು ಏಜೆಂಟ್‌ಗೆ ಪ್ರಶ್ನೆ ಕಳುಹಿಸುತ್ತದೆ. ಅನುಮೋದನೆ ಅಗತ್ಯವಿರುವ ಟೂಲ್ ಅನ್ನು ಏಜೆಂಟ್
  ಚಲಾಯಿಸಲು ಬಯಸಿದಾಗ, ಕರೆ ಮಾಡುವ ಪ್ರೋಗ್ರಾಂ ಟೂಲ್‌ನ ಹೆಸರು ಮತ್ತು
  ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ತೋರಿಸಿ, ಏನನ್ನೂ ಚಲಾಯಿಸುವ ಮೊದಲು ನಿಮ್ಮನ್ನು `y/N` ಕೇಳುತ್ತದೆ.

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

*ಪಠ್ಯ ಪರ್ಯಾಯ:* ನೀವು ಕರೆ ಮಾಡುವ ಪ್ರೋಗ್ರಾಂಗೆ ಪ್ರಶ್ನೆ ಕೇಳುತ್ತೀರಿ; ಅದು ಪ್ರಶ್ನೆಯನ್ನು
ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ. ಏಜೆಂಟ್ toolbox‌ನ ಟೂಲ್‌ಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆಯುತ್ತದೆ. ಮಾದರಿ ಅನುಮೋದನೆ ಅಗತ್ಯವಿರುವ ಟೂಲ್ ಆಯ್ಕೆಮಾಡಿದಾಗ, ಏಜೆಂಟ್
ಟೂಲ್ ಕರೆಯುವ ಬದಲು ಅನುಮೋದನೆ ವಿನಂತಿಯನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.
ಕರೆ ಮಾಡುವ ಪ್ರೋಗ್ರಾಂ ಟೂಲ್‌ನ ಹೆಸರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ನಿಮಗೆ ತೋರಿಸಿ, `y`.
ನಿಮ್ಮ ಉತ್ತರವನ್ನು ಅದೇ ಸಂಭಾಷಣೆಯಲ್ಲಿ ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ನೀವು ಅನುಮೋದಿಸಿದರೆ ಮಾತ್ರ ಏಜೆಂಟ್ ಟೂಲ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ; ಇಲ್ಲದಿದ್ದರೆ ಅದು ಟೂಲ್ ಇಲ್ಲದೆ ಉತ್ತರಿಸುತ್ತದೆ.
ಇಲ್ಲದಿದ್ದರೆ ಅದು ಟೂಲ್ ಬಳಸದೆ ಉತ್ತರಿಸುತ್ತದೆ.

| ಭಾಷೆ | ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ | ಕರೆ ಮಾಡುವ ಪ್ರೋಗ್ರಾಂ | ಅನುಮೋದನೆ ಪರಿಶೀಲನೆ |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

ಸೆಟಪ್ ಮತ್ತು ಚಲಾಯಿಸುವ ಹಂತಗಳು ಇಲ್ಲಿವೆ: [Python README](python/README.md) ಮತ್ತು
[.NET README](dotnet/README.md).

## ಅನುಮೋದನೆ ನಿಮ್ಮ ಕೋಡ್‌ನ ಜವಾಬ್ದಾರಿ

toolbox ನಲ್ಲಿ, ನೀವು ಒಂದು ಟೂಲ್ ಅನ್ನು ಹೀಗೆ ಗುರುತಿಸಬಹುದು `require_approval=always`
([Configure require_approval ಆ ಟೂಲ್‌ನಲ್ಲಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
ಆ ಸೆಟ್ಟಿಂಗ್ ಕೇವಲ **ಮೆಟಾಡೇಟಾ**. toolbox MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ **ತಡೆಯುವುದಿಲ್ಲ**
`tools/call` ಆ ಟೂಲ್‌ಗಾಗಿ, ಆದ್ದರಿಂದ ಯಾರನ್ನೂ
ಕೇಳದೆ ಏಜೆಂಟ್ ಅದನ್ನು ಇನ್ನೂ ಕರೆಯಬಹುದು. ಸಿಸ್ಟಮ್ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ “ಯಾವಾಗಲೂ ಮೊದಲು ಕೇಳಿ” ಎಂಬ ವಾಕ್ಯವಿದ್ದರೂ ಅದು
ಏನನ್ನೂ ಜಾರಿಗೊಳಿಸುವುದಿಲ್ಲ. ಏಜೆಂಟ್ ಅನ್ನು ಚಲಾಯಿಸುವ ಕೋಡ್ ನಿಲ್ಲಿಸಿ, ಬಳಕೆದಾರರನ್ನು ಕೇಳಿ, ಹೌದು ಎಂದ ನಂತರ ಮಾತ್ರ ಮುಂದುವರಿಯಬೇಕು. ನೋಡಿ
ಟೂಲ್ ಅನುಮೋದನೆಯನ್ನು ಜಾರಿಗೊಳಿಸಿ
[ಇದನ್ನು ನೋಡಿ.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

ಏಜೆಂಟ್ ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳು ಸಹಾಯ ಮಾಡುತ್ತವೆ, ಆದರೆ ಅವು ಪರಿಶೀಲನೆ ಮಾಡುವುದಿಲ್ಲ:

- Python ನಲ್ಲಿ, `FoundryToolbox` ಟೂಲ್‌ನ `require_approval` ಮೆಟಾಡೇಟಾವನ್ನು
  ನೀವು ಹೊಂದಿಸದಿದ್ದಾಗ `approval_mode`ಓದುತ್ತದೆ, ಮತ್ತು ಆ ಟೂಲ್‌ನ ಕರೆಯನ್ನು ಹೀಗೆ ಪರಿವರ್ತಿಸುತ್ತದೆ
  `mcp_approval_request`.
- .NET ನಲ್ಲಿ, `AddFoundryToolboxes` ಟೂಲ್‌ಗಳನ್ನು `always` ಸುತ್ತುವರಿದು, ಅವುಗಳಿಂದ
  ಚಲಾಯಿಸುವ ಬದಲು ಅನುಮೋದನೆ ವಿನಂತಿಯನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ.

ಎರಡೂ ಕೇವಲ ವಿನಂತಿಯನ್ನು **ಸೃಷ್ಟಿಸುತ್ತವೆ** . ಅದನ್ನು ವ್ಯಕ್ತಿಯೊಬ್ಬರಿಗೆ ತೋರಿಸಿ
ಉತ್ತರವನ್ನು ಹಿಂತಿರುಗಿಸುವ ಜವಾಬ್ದಾರಿ ಇನ್ನೂ ಯಾರಿಗಾದರೂ ಇರುತ್ತದೆ. ಈ ಮಾದರಿಗಳಲ್ಲಿ ಅದನ್ನು ಕರೆ ಮಾಡುವ ಪ್ರೋಗ್ರಾಂ ಮಾಡುತ್ತದೆ, ಮತ್ತು ನಿರ್ಧಾರವನ್ನು
ನೀವು ಪರೀಕ್ಷಿಸಬಹುದಾದ ಒಂದು ಚಿಕ್ಕ ಫಂಕ್ಷನ್ ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ:

- ನೀವು ಹೀಗೆ ಟೈಪ್ ಮಾಡಿದಾಗ ಮಾತ್ರ ಅದು ಅನುಮೋದಿಸುತ್ತದೆ `y` ಅಥವಾ `yes`.
- ಅದು **ನಿರಾಕರಿಸುತ್ತದೆ** ಖಾಲಿ ಸಾಲು ಸೇರಿದಂತೆ ಉಳಿದೆಲ್ಲವನ್ನೂ.
- ಅದು **ನಿರಾಕರಿಸುತ್ತದೆ** ಕೇಳಲು ಯಾರೂ ಇಲ್ಲದಿದ್ದರೆ (ಉದಾಹರಣೆಗೆ, ಇನ್‌ಪುಟ್ ಪೈಪ್ ಮೂಲಕ ಬಂದರೆ ಅಥವಾ
  ಪ್ರೋಗ್ರಾಂ CI ನಲ್ಲಿ ಚಲಿಸಿದರೆ).
- ಅದು **ನಿರಾಕರಿಸುತ್ತದೆ** ತಾನು ಸ್ವೀಕರಿಸದ ವಿನಂತಿಯನ್ನು, ಅಥವಾ ಟೂಲ್ ಹೆಸರು ಇಲ್ಲದ ಅಥವಾ
  ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು JSON ಆಬ್ಜೆಕ್ಟ್ ಆಗಿರದ ವಿನಂತಿಯನ್ನು.
- ಅದು ಉತ್ತರವನ್ನು ಹೊಂದಾಣಿಕೆಯ `mcp_approval_response` ಜೊತೆಗೆ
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

.NET (`ApprovalGate.cs`) ಇದೇ ನಿಯಮಗಳನ್ನು ಅನುಸರಿಸುತ್ತದೆ `ApprovalGate.Decide`.

> [!IMPORTANT]
> **ಪ್ರತಿಕ್ರಿಯೆ ಸಂಗ್ರಹಣೆಯನ್ನು ಆಫ್ ಮಾಡಬೇಡಿ.** ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಪ್ರತಿ ಬಾಕಿ ಇರುವ ಅನುಮೋದನೆ ವಿನಂತಿಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ,
> ಇದರಿಂದ ನಿಮ್ಮ ಉತ್ತರವನ್ನು ಅದಕ್ಕೆ ಹೊಂದಿಸಬಹುದು. ಕರೆ ಮಾಡುವ ಪ್ರೋಗ್ರಾಂ
> `"store": false`ಎಂದು ಕಳುಹಿಸಿದರೆ, Python ಹೋಸ್ಟ್ ಆ ಸ್ಥಿತಿಯನ್ನು ಉಳಿಸುವುದಿಲ್ಲ, ಮತ್ತು ನಿಮ್ಮ
> `mcp_approval_response` ಅದಕ್ಕೆ ಹೊಂದಿಸಲಾಗುವುದಿಲ್ಲ. ಮಾದರಿಗಳು ಎಂದಿಗೂ ಇದನ್ನು ಹೊಂದಿಸುವುದಿಲ್ಲ: `store`.

ಬಳಸಲು Learn ಶಿಫಾರಸು ಮಾಡುತ್ತದೆ `require_approval: never` ನಿಮ್ಮ ರನ್‌ಟೈಮ್ ನಿಲ್ಲಿಸಲು,
ಉತ್ತರ ಸಂಗ್ರಹಿಸಲು ಮತ್ತು ಮುಂದುವರಿಯಲು ಸಾಧ್ಯವಾದರೆ. ಈ ಮಾದರಿಗಳಿಗೆ ಅದು ಸಾಧ್ಯ; ಅದಕ್ಕಾಗಿಯೇ ಅವು
`always`ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ. ಇದನ್ನು ಕೋರ್ಸ್‌ನ ಇತರ ಅನುಮೋದನೆ ವಿಷಯಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ:

- ಇಲ್ಲಿನ ಅನುಮೋದನೆ ಮಾರ್ಗದರ್ಶನ [ನಿಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ LLM ಸೇರಿಸಿ](../../03-GettingStarted/03-llm-client/README.md).
- ಟೈಪ್ ಮಾಡಿದ-`yes` ಅನುಮೋದನೆ [ಪಾಠ 5.13](../mcp-foundry-agent-integration/README.md).
- [ಅನುಮೋದನೆ ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಜವಾಬ್ದಾರಿ](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  ಪಾಠ 3.16ರಲ್ಲಿ.
- ಇದನ್ನು ನೋಡಿ: [ಭದ್ರತಾ ಮಾಡ್ಯೂಲ್](../../02-Security/README.md).

## toolbox ಆವೃತ್ತಿಯನ್ನು ಪಿನ್ ಮಾಡಿ

toolbox ಗೆ ಮಾಡುವ ಪ್ರತಿಯೊಂದು ಬದಲಾವಣೆಯೂ ಹೊಸ, ಬದಲಾಯಿಸಲಾಗದ **ಆವೃತ್ತಿಯನ್ನು**
([ಸೃಷ್ಟಿಸುತ್ತದೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
ಮೊದಲ ಆವೃತ್ತಿಯೇ toolbox‌ನ `default_version`ಆಗುತ್ತದೆ. ನಂತರದ ಆವೃತ್ತಿಗಳು
ನೀವು ಒಂದನ್ನು
[ಡೀಫಾಲ್ಟ್ ಆಗಿ ಪ್ರಚಾರ ಮಾಡುವವರೆಗೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

ಏಜೆಂಟ್‌ಗಳನ್ನು ತಲುಪುವುದಿಲ್ಲ. toolbox ಗೆ ಎರಡು ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳಿವೆ
([toolbox MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪಡೆಯಿರಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| ಪಾತ್ರ | ಎಂಡ್‌ಪಾಯಿಂಟ್ | ವರ್ತನೆ |
| --- | --- | --- |
| ಗ್ರಾಹಕ | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | ಯಾವಾಗಲೂ ಪ್ರಸ್ತುತ `default_version` |
| ಆವೃತ್ತಿಯನ್ನು ಒದಗಿಸುತ್ತದೆ | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ನಿಖರವಾಗಿ ಆ ಆವೃತ್ತಿಯನ್ನು ಒದಗಿಸುತ್ತದೆ |

ನಿಮಗೆ ಸೂಕ್ತವಾದುದನ್ನು ಆರಿಸಿ
([toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್ ಆಯ್ಕೆಮಾಡಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **ಡೀಫಾಲ್ಟ್ ಅನ್ನು ಅನುಸರಿಸಿ** (ಗ್ರಾಹಕ ಎಂಡ್‌ಪಾಯಿಂಟ್). ಹೊಸ ಆವೃತ್ತಿಯನ್ನು ಪ್ರಚಾರ ಮಾಡಿದಾಗ
  ಮರುನಿಯೋಜನೆ ಇಲ್ಲದೆ ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಟೂಲ್‌ಗಳು ಬದಲಾಗುತ್ತವೆ. ಎರಡೂ ಮಾದರಿಗಳು ಇದನ್ನೇ ಡೀಫಾಲ್ಟ್ ಆಗಿ ಮಾಡುತ್ತವೆ.
- **ಒಂದು ಆವೃತ್ತಿಯನ್ನು ಪಿನ್ ಮಾಡಿ** (ಡೆವಲಪರ್ ಎಂಡ್‌ಪಾಯಿಂಟ್). ನೀವು ಅದರ ಕಾನ್ಫಿಗರೇಶನ್ ಬದಲಾಯಿಸುವವರೆಗೆ ನಿಮ್ಮ ಏಜೆಂಟ್ ಅದೇ ಟೂಲ್‌ಗಳನ್ನು ಬಳಸುತ್ತದೆ.
  ಆವೃತ್ತಿಯನ್ನು ಪ್ರಚಾರ ಮಾಡುವ ಮೊದಲು ಪರೀಕ್ಷಿಸಲು, ಅಥವಾ ಬದಲಾವಣೆಗಳನ್ನು ಒಂದೊಂದು ಏಜೆಂಟ್‌ಗೆ ಕ್ರಮೇಣ
  ಹೊರತರಲು ಇದನ್ನು ಬಳಸಿ.

Python ಮಾದರಿಯಲ್ಲಿ, ಹೀಗೆ ಹೊಂದಿಸುವ ಮೂಲಕ ಆವೃತ್ತಿಯನ್ನು ಪಿನ್ ಮಾಡಿ: `TOOLBOX_ENDPOINT` ಅನ್ನು
ಡೆವಲಪರ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ; ಇದು `TOOLBOX_NAME`ಗಿಂತ ಆದ್ಯತೆ ಪಡೆಯುತ್ತದೆ. .NET ಮಾದರಿ
ಇದನ್ನು `AddFoundryToolboxes` toolbox ಹೆಸರಿನೊಂದಿಗೆ ಬಳಸುತ್ತದೆ; ಇದು ಗ್ರಾಹಕ
ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ ಡೀಫಾಲ್ಟ್ ಆವೃತ್ತಿಯನ್ನು ಅನುಸರಿಸುತ್ತದೆ.

## ದೊಡ್ಡ toolbox ನಲ್ಲಿ ಟೂಲ್‌ಗಳನ್ನು ಹುಡುಕಿ

toolbox ನಲ್ಲಿ ಬಹಳಷ್ಟು ಟೂಲ್‌ಗಳಿದ್ದಾಗ, ಅವುಗಳ ಎಲ್ಲ ವಿವರಣೆಗಳನ್ನು ಮಾದರಿಗೆ ಕಳುಹಿಸುವುದು
ಸಂದರ್ಭವನ್ನು ವ್ಯರ್ಥಮಾಡುತ್ತದೆ ಮತ್ತು ತಪ್ಪು ಆಯ್ಕೆಗಳ ಸಾಧ್ಯತೆಯನ್ನು ಹೆಚ್ಚಿಸುತ್ತದೆ.
[ಟೂಲ್ ಹುಡುಕಾಟ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
ಇದನ್ನು ಪರಿಹರಿಸುತ್ತದೆ. ಇದನ್ನು `{"type": "toolbox_search"}` toolbox ಗೆ ಸೇರಿಸಿ, ಅಥವಾ **ಟೂಲ್
ಹುಡುಕಾಟವನ್ನು** Foundry Toolkit ನಲ್ಲಿ ಆಯ್ಕೆಮಾಡಿ. ನಂತರ `tools/list` toolbox‌ನ ಟೂಲ್‌ಗಳನ್ನು ಮರೆಮಾಡಿ,
ಬದಲಿಗೆ ಎರಡು ಸಹಾಯಕ ಟೂಲ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ
([ಟೂಲ್ ಹುಡುಕಾಟ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` ನೈಸರ್ಗಿಕ ಭಾಷೆಯ `query` ಮತ್ತು ಐಚ್ಛಿಕ `limit`
  (ಡೀಫಾಲ್ಟ್ 5, ಗರಿಷ್ಠ 10) ಅನ್ನು ಸ್ವೀಕರಿಸಿ, ಉತ್ತಮವಾಗಿ ಹೊಂದುವ ಟೂಲ್ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಅವುಗಳನ್ನು
  BM25 ಮೂಲಕ ಶ್ರೇಣೀಕರಿಸಲಾಗುತ್ತದೆ.
- `call_tool` ಹುಡುಕಲಾದ ಟೂಲ್ ಅನ್ನು ಹೆಸರಿನ ಮೂಲಕ ಚಲಾಯಿಸುತ್ತದೆ.

toolbox ನಲ್ಲಿ 10–15 ಕ್ಕಿಂತ ಹೆಚ್ಚು ಟೂಲ್‌ಗಳಿದ್ದರೆ ಟೂಲ್ ಹುಡುಕಾಟವನ್ನು ಬಳಸಲು Learn ಶಿಫಾರಸು ಮಾಡುತ್ತದೆ. ಮುಖ್ಯವಾದ ಟೂಲ್‌ಗಳನ್ನು ಸುಲಭವಾಗಿ ಹುಡುಕಲು,
ಅಥವಾ `pin` ಅನ್ನು ಹೊಂದಿಸಿ `additional_search_text` ಟೂಲ್‌ನಲ್ಲಿ
([ಟೂಲ್ ಪತ್ತೆಹಚ್ಚುವಿಕೆಯನ್ನು ಸೂಕ್ಷ್ಮವಾಗಿ ಹೊಂದಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

ಅನುಮೋದನೆ ಇನ್ನೂ ಅನ್ವಯಿಸುತ್ತದೆ: ಕರೆ ಮಾಡುವ ಪ್ರೋಗ್ರಾಂನ ಪರಿಶೀಲನೆಯು **ನಿಜವಾದ** ಟೂಲ್ ಹೆಸರು ಮತ್ತು
ಅನುಮೋದನೆ ವಿನಂತಿಯಲ್ಲಿನ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ನೋಡುತ್ತದೆ; ಆದ್ದರಿಂದ ವಿನಂತಿಯನ್ನು ಅನುಮೋದಿಸುವ ಮೊದಲು ಅವನ್ನು ಎಚ್ಚರಿಕೆಯಿಂದ ಓದಿ.
`call_tool` ಟೂಲ್ ಹುಡುಕಾಟ ಬಳಸಲು ಮಾದರಿಗಳಲ್ಲಿ ಕೋಡ್ ಬದಲಾವಣೆ ಅಗತ್ಯವಿಲ್ಲ.

## ಬಳಕೆದಾರರ ಪರವಾಗಿ ಸೈನ್ ಇನ್ ಮಾಡಿ

ನಿಮ್ಮ ಏಜೆಂಟ್ ಯಾವಾಗಲೂ ತನ್ನದೇ Entra ಗುರುತನ್ನು ಬಳಸಿ toolbox ಗೆ ಸೈನ್ ಇನ್ ಆಗುತ್ತದೆ (ನಿಮ್ಮ
ಸ್ಥಳೀಯವಾಗಿ ಚಲಾಯಿಸುವಾಗ ಡೆವಲಪರ್ ರುಜುವಾತು). ಕೆಲವು ಡೌನ್‌ಸ್ಟ್ರೀಮ್ ಟೂಲ್‌ಗಳಿಗೂ
ತಿಳಿಯಬೇಕಾಗುತ್ತದೆ **ಯಾವ ಬಳಕೆದಾರರು** ವಿನಂತಿಸುತ್ತಿದ್ದಾರೆ ಎಂಬುದನ್ನು; ಉದಾಹರಣೆಗೆ, ಆ ಬಳಕೆದಾರರ ಮೇಲ್ ಅಥವಾ
ಫೈಲ್‌ಗಳನ್ನು ಮಾತ್ರ ಓದಲು. ಇದನ್ನು ಟೂಲ್‌ನ **ಪ್ರಾಜೆಕ್ಟ್ ಸಂಪರ್ಕದಲ್ಲಿ**, ಹೊಂದಿಸಬೇಕು; ಏಜೆಂಟ್‌ನ
ಕೋಡ್‌ನಲ್ಲಿ ಅಲ್ಲ ([Microsoft Entra ಬಳಕೆದಾರರ ಪ್ರತಿನಿಧೀಕರಣವನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

ಸಂಪರ್ಕಕ್ಕಾಗಿ ದೃಢೀಕರಣದ ಪ್ರಕಾರವನ್ನು ಆಯ್ಕೆಮಾಡಿ
([ದೃಢೀಕರಣದ ಪ್ರಕಾರವನ್ನು ಆಯ್ಕೆಮಾಡಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| ದೃಢೀಕರಣದ ಪ್ರಕಾರ | ಯಾರು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಾರೆ | ಟಿಪ್ಪಣಿಗಳು |
| --- | --- | --- |
| `UserEntraToken` | ಬಳಕೆದಾರರ ಪರವಾಗಿ Foundry ಅಥವಾ ಏಜೆಂಟ್‌ನ ಗುರುತು | ಒಳಬರುವ ಏಜೆಂಟ್ ವಿನಂತಿಯಿಂದ ಬಳಕೆದಾರರ ಸಂದರ್ಭವನ್ನು ಬಳಸುತ್ತದೆ |
| `AgentOnBehalfOfUser` (**ಪೂರ್ವವೀಕ್ಷಣೆ**) | ಬಳಕೆದಾರರ ಪರವಾಗಿ ಏಜೆಂಟ್‌ನ ಗುರುತು | ಇದಕ್ಕೆ ಅಗತ್ಯವಿದೆ `AgentBlueprint` ಎಂಡ್‌ಪಾಯಿಂಟ್ ಸ್ಕೀಮ್ |
| `OAuth2` | ಸಂಭಾಷಣೆಯ ಸಮಯದಲ್ಲಿ ಬಳಕೆದಾರರು ಟೂಲ್‌ಗೆ ಸೈನ್ ಇನ್ ಆಗುತ್ತಾರೆ | ಬಳಕೆದಾರರು ಪ್ರತ್ಯೇಕ OAuth ಸಮ್ಮತಿಯನ್ನು ಪೂರ್ಣಗೊಳಿಸುತ್ತಾರೆ |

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

*ಪಠ್ಯ ಪರ್ಯಾಯ:* ಬಳಕೆದಾರರು ಕ್ಲೈಂಟ್ ಆ್ಯಪ್‌ಗೆ ಸೈನ್ ಇನ್ ಆಗುತ್ತಾರೆ; ಅದು
ವಿನಂತಿಯನ್ನು ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ. ಏಜೆಂಟ್ ತನ್ನದೇ ಟೋಕನ್ ಮತ್ತು
ವಿನಂತಿಯ call ID ಬಳಸಿ toolbox ಅನ್ನು ಕರೆಯುತ್ತದೆ. toolbox ಟೂಲ್‌ನ ಸಂಪರ್ಕವನ್ನು ಹುಡುಕಿ, ಆ ಬಳಕೆದಾರರ
ಪ್ರತಿನಿಧಿತ ಟೋಕನ್ ಪಡೆದು ಡೌನ್‌ಸ್ಟ್ರೀಮ್ ಟೂಲ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ. ಆ ಟೂಲ್
ಆ ಬಳಕೆದಾರರು ನೋಡಬಹುದಾದ ಡೇಟಾವನ್ನು ಮಾತ್ರ ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

ಈ ನಿಯಮಗಳನ್ನು ನೆನಪಿನಲ್ಲಿಡಿ:

- ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಸಂಯೋಜನೆಗಳು ವಿನಂತಿಯ call ID ಅನ್ನು toolbox ಗೆ
  ನಿಮ್ಮ ಪರವಾಗಿ (ಈ `x-agent-foundry-call-id` ಹೆಡರ್‌ಗೆ)ಕಳುಹಿಸುತ್ತವೆ. ಇದನ್ನು ಎಂದಿಗೂ ಹಾರ್ಡ್-ಕೋಡ್ ಮಾಡಬೇಡಿ ಅಥವಾ ಬೇರೆ ವಿನಂತಿಯಿಂದ ಮರುಬಳಕೆ ಮಾಡಬೇಡಿ
  .
- [OpenAPI ಟೂಲ್‌ಗಳು OAuth ಗುರುತು ವರ್ಗಾವಣೆಯನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolbox ನಲ್ಲಿಯೂ ಸಹ. ಅವುಗಳಿಗೆ ಅನಾಮಧೇಯ, ಕೀ-ಆಧಾರಿತ ಅಥವಾ ನಿರ್ವಹಿತ ಗುರುತು
  ದೃಢೀಕರಣವನ್ನು ಬಳಸಿ.
- ಎರಡು ವಿಭಿನ್ನ ಬಳಕೆದಾರರೊಂದಿಗೆ ಪರೀಕ್ಷಿಸಿ; ಪ್ರತಿಯೊಬ್ಬರೂ ತಮ್ಮದೇ ಡೇಟಾವನ್ನು ಮಾತ್ರ ನೋಡುತ್ತಾರೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.
  ಟೋಕನ್‌ಗಳು ಅಥವಾ ಸಮ್ಮತಿ ಲಿಂಕ್‌ಗಳನ್ನು ಲಾಗ್ ಮಾಡಬೇಡಿ.

ಪರಿಕಲ್ಪನೆಗಳಿಗಾಗಿ, ನೋಡಿ
[ಬಳಕೆದಾರರ ಪ್ರತಿನಿಧೀಕರಣದ ಆಯ್ಕೆಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
ಮತ್ತು
[ಏಜೆಂಟ್ ಅನ್ನು toolbox ಗೆ ಸಂಪರ್ಕಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## ಪೂರ್ವವೀಕ್ಷಣೆ ವೈಶಿಷ್ಟ್ಯಗಳು

ಈ toolbox ವೈಶಿಷ್ಟ್ಯಗಳು **ಪೂರ್ವವೀಕ್ಷಣೆಯಲ್ಲಿವೆ**. ಅವು ಬದಲಾಗಬಹುದು, ಮತ್ತು
ಪ್ರತಿಯೊಂದು ಪ್ರದೇಶದಲ್ಲೂ ಲಭ್ಯವಿರದೇ ಇರಬಹುದು:

- **ಕೌಶಲ್ಯಗಳು** (**ಪೂರ್ವವೀಕ್ಷಣೆ**):
  [ಕೌಶಲ್ಯಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **ನಿರ್ವಹಿತ ಕನೆಕ್ಟರ್‌ಗಳು** (**ಪೂರ್ವವೀಕ್ಷಣೆ**): ಕನೆಕ್ಟರ್ ನೇಮ್‌ಸ್ಪೇಸ್‌ಗಳಿಂದ ಚಾಲಿತವಾಗುವ ನಿರ್ವಹಿತ MCP ಸರ್ವರ್‌ಗಳು
  [ಕನೆಕ್ಟರ್ ನೇಮ್‌ಸ್ಪೇಸ್‌ಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಕಾರ್ಯಗಳು** (**ಪೂರ್ವವೀಕ್ಷಣೆ**):
  [ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಕಾರ್ಯಾಚರಣೆಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  ಈ ವೈಶಿಷ್ಟ್ಯವನ್ನು MCP ವಿವರಣೆಗೆ ಲಿಂಕ್ ಮಾಡುವುದನ್ನು Learn ಒಳಗೊಂಡಿದೆ `2025-11-25`. ಈ ಕೋರ್ಸ್
  ಇದಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆಯೇ ಎಂದು ಪರೀಕ್ಷಿಸಿಲ್ಲ `2026-07-28`; ನೋಡಿ
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** ದೃಢೀಕರಣ (**ಪೂರ್ವವೀಕ್ಷಣೆ**): ನೋಡಿ
  [ಬಳಕೆದಾರರ ಪರವಾಗಿ ಸೈನ್ ಇನ್ ಮಾಡಿ](#sign-in-on-the-users-behalf).

ಈ ಮಾದರಿಗಳು ಯಾವುದೇ ಪೂರ್ವವೀಕ್ಷಣೆ ವೈಶಿಷ್ಟ್ಯವನ್ನು ಅವಲಂಬಿಸಿಲ್ಲ.

## ಮಾದರಿಗಳನ್ನು ರನ್ ಮಾಡಿ

1. ಕನಿಷ್ಠ ಒಂದು ಸಾಧನ ಹೊಂದಿರುವ ಟೂಲ್‌ಬಾಕ್ಸ್ ರಚಿಸಿ ಅಥವಾ ಮರುಬಳಸಿ. ಅನುಮೋದನೆ ಪರಿಶೀಲನೆ ಕಾರ್ಯನಿರ್ವಹಿಸುವುದನ್ನು ನೋಡಲು
   ಒಂದು ಸಾಧನವನ್ನು ಹೀಗೆ ಗುರುತಿಸಿ `require_approval=always`. ಅನುಸರಿಸಿ
   [ಟೂಲ್‌ಬಾಕ್ಸ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪಡೆಯಿರಿ](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   ಪಾಠ 3.16ರಲ್ಲಿ.
2. ಅನುಸರಿಸಿ [Python README](python/README.md) ಅಥವಾ
   [.NET README](dotnet/README.md) ಹೊಂದಿಸಲು `.env`, ಏಜೆಂಟ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ರನ್ ಮಾಡಿ
   ಕಾಲರ್ ಅನ್ನು.
3. ಅನುಮೋದನೆ ಸಾಧನದ ಅಗತ್ಯವಿರುವ ಪ್ರಶ್ನೆಯನ್ನು ಕೇಳಿ. ಉತ್ತರಿಸಿ `n` ಮೊದಲು ಮತ್ತು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
   ಸಾಧನ ರನ್ ಆಗುವುದಿಲ್ಲ. ನಂತರ ಮತ್ತೆ ಕೇಳಿ ಮತ್ತು ಉತ್ತರಿಸಿ `y`.
4. ಆಫ್‌ಲೈನ್ ಪರೀಕ್ಷೆಗಳನ್ನು ರನ್ ಮಾಡಿ. ಅವು Azure ಇಲ್ಲದೆ ಅನುಮೋದನೆ ನಿಯಮಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ.

## ಇತರ ಭಾಷೆಗಳು

Microsoft ಟೂಲ್‌ಬಾಕ್ಸ್ ಸಂಯೋಜನೆಗಳನ್ನು ನಿರ್ವಹಿಸುವುದು **Python ಮತ್ತು .NET** ಗೆ ಮಾತ್ರ; ಆದ್ದರಿಂದ ಈ
ಪಾಠದಲ್ಲಿ TypeScript, Java ಅಥವಾ Rust ಮಾದರಿಗಳಿಲ್ಲ. ಮತ್ತೊಂದು ಭಾಷೆಗೆ
ಸರಳ MCP Streamable HTTP ಕ್ಲೈಂಟ್, ಅದರದೇ ಆದ Entra ಸೈನ್-ಇನ್
`https://ai.azure.com/.default`ಮತ್ತು ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ನ ಅದರದೇ ಆದ
ರನ್‌ಟೈಮ್ ಒಪ್ಪಂದ
([ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಹೊಂದಿರುವ ಟೂಲ್‌ಬಾಕ್ಸ್ ಬಳಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ಇತರ ಭಾಷೆಗಳ ಮಾದರಿಗಳನ್ನು ಯೋಜಿಸಲಾಗಿದೆ. ಅವುಗಳ ಪರೀಕ್ಷೆಗಾಗಿ ಕಾಯುತ್ತಿವೆ
MCP ವಿವರಣೆ `2026-07-28`; ಪ್ರಗತಿಯನ್ನು ಇಲ್ಲಿ ಗಮನಿಸಿ
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ಮುಗಿದ ನಂತರ ಸ್ವಚ್ಛಗೊಳಿಸಿ

ನೀವು ರಚಿಸಿದ್ದನ್ನು ಅಳಿಸಿ, ಅದಕ್ಕಾಗಿ ಹಣ ಪಾವತಿಸುವುದನ್ನು ನಿಲ್ಲಿಸಿ. ಬಳಸಿ
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಮತ್ತು `microsoft.foundry` ವಿಸ್ತರಣೆ):

1. ಸ್ಥಳೀಯ ಏಜೆಂಟ್ ಅನ್ನು ನಿಲ್ಲಿಸಿ (Ctrl+C) ಫೈಲ್. ನೀವು Python ಹೋಸ್ಟ್ ಅನ್ನು ರನ್ ಮಾಡಿದ್ದರೆ, ಅದರ ಸ್ಥಳೀಯ ಸ್ಥಿತಿ ಫೋಲ್ಡರ್ ಅನ್ನು ಸಹ ಅಳಿಸಬಹುದು `.env`
   ಫೈಲ್. ನೀವು Python ಹೋಸ್ಟ್ ಅನ್ನು ರನ್ ಮಾಡಿದ್ದರೆ, ಅದರ ಸ್ಥಳೀಯ ಸ್ಥಿತಿ ಫೋಲ್ಡರ್ ಅನ್ನು ಸಹ ಅಳಿಸಬಹುದು
   (`~/.agentserver/state_stores`ಅಥವಾ ಇದರಲ್ಲಿರುವ ಫೋಲ್ಡರ್ `AGENTSERVER_STATE_ROOT`).
2. ಟೂಲ್‌ಬಾಕ್ಸ್ ಅಳಿಸಿ. ಅದರ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬಳಿಕ ಕಾರ್ಯನಿರ್ವಹಿಸುವುದಿಲ್ಲ:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ಟೂಲ್‌ಬಾಕ್ಸ್ ಅನ್ನು ನಿಮ್ಮ `azure.yaml`, `azd deploy --all`
   ನಲ್ಲಿ ಘೋಷಿಸಿದ್ದರೆ, ಅದು ಅದನ್ನು ಮತ್ತೆ ರಚಿಸುತ್ತದೆ; ಅದರಿಂದ ತೆಗೆದುಹಾಕಿ `azure.yaml` ಕೂಡ.
3. ಈ ಪಾಠಕ್ಕಾಗಿ ಮಾತ್ರ ನೀವು ರಚಿಸಿದ ಯಾವುದೇ ಸಂಪರ್ಕಗಳನ್ನು ಅಳಿಸಿ:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. ಒಂದು ವೇಳೆ `azd` ಈ ಪಾಠಕ್ಕಾಗಿ Foundry ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಿದ್ದರೆ, ರನ್ ಮಾಡಿ `azd down` ಇಂದ
   ಆ ಫೋಲ್ಡರ್. ಇದು ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂಪನ್ಮೂಲ ಗುಂಪು ಮತ್ತು ಅದರಲ್ಲಿರುವ ಎಲ್ಲವನ್ನೂ ಶಾಶ್ವತವಾಗಿ ಅಳಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಹಂಚಿಕೊಂಡ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಇದನ್ನು ರನ್ ಮಾಡಬೇಡಿ. ನೀವು ಆಯ್ಕೆ ಮಾಡಿದ್ದು
   ಆ ಫೋಲ್ಡರ್. ಇದು ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂಪನ್ಮೂಲ ಗುಂಪು ಮತ್ತು ಅದರಲ್ಲಿರುವ ಎಲ್ಲವನ್ನೂ ಶಾಶ್ವತವಾಗಿ ಅಳಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಹಂಚಿಕೊಂಡ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಇದನ್ನು ರನ್ ಮಾಡಬೇಡಿ. ನೀವು ಆಯ್ಕೆ ಮಾಡಿದ್ದು
   ಒಂದು **ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ** ಪ್ರಾಜೆಕ್ಟ್ ಆಗಿದ್ದರೆ, `azd down` ಪ್ರಾಜೆಕ್ಟ್, ಅದರ ಸಂಪನ್ಮೂಲ ಗುಂಪು
   ಮತ್ತು ನೀವು ನಿಯೋಜಿಸಿದ ಯಾವುದೇ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಅನ್ನು ಹಾಗೆಯೇ ಉಳಿಸುತ್ತದೆ; ಇನ್ನು ಅಗತ್ಯವಿಲ್ಲದವುಗಳನ್ನು ಅಳಿಸಿ
   ಪ್ರತ್ಯೇಕವಾಗಿ (ಉದಾಹರಣೆಗೆ, Foundry ಪೋರ್ಟಲ್‌ನಲ್ಲಿ).
5. ಈ ಪಾಠಕ್ಕಾಗಿ ಮಾತ್ರ ನೀವು ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ರಚಿಸಿದ್ದರೆ, ಅದನ್ನು ಬದಲಿಗೆ
   Azure ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಅಳಿಸಬಹುದು.

ನೋಡಿ [ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## ಸಮಸ್ಯೆ ನಿವಾರಣೆ

| ಲಕ್ಷಣ | ಏನನ್ನು ಪರಿಶೀಲಿಸಬೇಕು |
| --- | --- |
| ಸೆಟ್ಟಿಂಗ್ ಇಲ್ಲ ಎಂಬ ದೋಷದೊಂದಿಗೆ ಏಜೆಂಟ್ ನಿರ್ಗಮಿಸುತ್ತದೆ | ನಕಲಿಸಿ `.env.example` ಗೆ `.env` ಮತ್ತು ಪ್ರತಿ ಮೌಲ್ಯವನ್ನು ಭರ್ತಿ ಮಾಡಿ. |
| ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಿಂದ HTTP 401 ಅಥವಾ 403 ದೋಷ | ಮತ್ತೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `az login`, ಮತ್ತು ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿನ ನಿಮ್ಮ ಪಾತ್ರವನ್ನು ಪರಿಶೀಲಿಸಿ. ನೋಡಿ [ಟೂಲ್‌ಬಾಕ್ಸ್‌ಗೆ ಏಜೆಂಟ್ ಅನ್ನು ದೃಢೀಕರಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| ಏಜೆಂಟ್ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ, ಆದರೆ ಯಾವುದೇ ಸಾಧನಗಳಿಲ್ಲ | ಪರಿಶೀಲಿಸಿ `TOOLBOX_NAME` ಮತ್ತು ಡೀಫಾಲ್ಟ್ ಆವೃತ್ತಿಯಲ್ಲಿ ಸಾಧನಗಳಿವೆಯೇ ಎಂದು ನೋಡಿ. ನೋಡಿ [ಸಂಪರ್ಕದ ಸಮಸ್ಯೆ ನಿವಾರಣೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| ಅನುಮೋದನೆ ಕೇಳುವ ಸೂಚನೆ ಕಾಣಿಸುವುದಿಲ್ಲ | ಆ ಸಾಧನಕ್ಕೆ ಗುರುತು ಹಾಕಿಲ್ಲ `require_approval=always` ನಿಮ್ಮ ಏಜೆಂಟ್ ಬಳಸುವ ಆವೃತ್ತಿಯಲ್ಲಿ. ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ ಅಥವಾ ಅದನ್ನು ನಿಗದಿಪಡಿಸಿ. |
| ಅನುಮೋದನೆಯ ಉತ್ತರವನ್ನು ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | ಕಾಲರ್ ಹೊಸ ಸಂಭಾಷಣೆಯಲ್ಲಿ ಉತ್ತರವನ್ನು ಕಳುಹಿಸಿದೆ, ಅಥವಾ ಸಂಗ್ರಹಣೆ ಆಫ್ ಆಗಿತ್ತು. ಇದರೊಂದಿಗೆ ಕಳುಹಿಸಿ `previous_response_id` ಮತ್ತು ಹೊಂದಿಸಬೇಡಿ `store` ಗೆ `false`. |
| ಕೇಳದೆಯೇ ಕಾಲರ್ ನಿರಾಕರಿಸುತ್ತದೆ | ಇನ್‌ಪುಟ್ ಸಂವಾದಾತ್ಮಕವಾಗಿಲ್ಲ (ಪೈಪ್ ಮೂಲಕ ನೀಡಲಾಗಿದೆ ಅಥವಾ CI). ಕಾಲರ್ ಅನ್ನು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ರನ್ ಮಾಡಿ. |
| ಬೇರೆ ಯಾವುದಾದರೂ | ನೋಡಿ [ಪಾಠ 3.16ರ ಸಮಸ್ಯೆ ನಿವಾರಣೆ](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) ಮತ್ತು [ಸಮಸ್ಯೆ ನಿವಾರಣೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). ಬೆಂಬಲ ವಿನಂತಿಗಳಲ್ಲಿ ಎಂದಿಗೂ ಟೋಕನ್‌ಗಳನ್ನು ಸೇರಿಸಬೇಡಿ. |

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

1. ಒಂದು ಸಾಧನಕ್ಕೆ ಗುರುತು ಹಾಕಲಾಗಿದೆ `require_approval=always`. ಅನುಮೋದಿಸದ ಕರೆಯನ್ನು ಯಾವುದು ತಡೆಯುತ್ತದೆ?
   *ನಿಮ್ಮ ಕೋಡ್: ಕಾಲರ್ ಬಳಕೆದಾರರನ್ನು ಕೇಳುತ್ತದೆ ಮತ್ತು ಸ್ಪಷ್ಟವಾದ ಹೌದು ಎಂದಾಗ ಮಾತ್ರ ಅನುಮೋದಿಸುತ್ತದೆ.
   ಟೂಲ್‌ಬಾಕ್ಸ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕರೆಯನ್ನು ತಡೆಯುವುದಿಲ್ಲ.*
2. ನಿಮ್ಮ ಕಾಲರ್ ಟರ್ಮಿನಲ್ ಇಲ್ಲದ CI ನಲ್ಲಿ ರನ್ ಆಗುತ್ತದೆ. ಅನುಮೋದನೆ ಪರಿಶೀಲನೆ ಏನು ಮಾಡಬೇಕು?
   *ಕರೆಯನ್ನು ನಿರಾಕರಿಸಬೇಕು.*
3. ನೀವು ಟೂಲ್‌ಬಾಕ್ಸ್‌ನ ಆವೃತ್ತಿ 3 ಅನ್ನು ರಚಿಸಿದ್ದೀರಿ, ಆದರೆ ಏಜೆಂಟ್‌ಗಳು ಇನ್ನೂ ಆವೃತ್ತಿ 2 ಅನ್ನು ಬಳಸುತ್ತಿವೆ. ಏಕೆ?
   *ಆವೃತ್ತಿ 3 ಅನ್ನು ಡೀಫಾಲ್ಟ್ ಆಗಿ ಬಡ್ತಿ ನೀಡಿಲ್ಲ. ಅದನ್ನು ಬಡ್ತಿ ನೀಡಿ ಅಥವಾ ಏಜೆಂಟ್‌ಗಳನ್ನು ಇದಕ್ಕೆ ನಿಗದಿಪಡಿಸಿ
   ಆವೃತ್ತಿ 3ರ ಡೆವಲಪರ್ ಎಂಡ್‌ಪಾಯಿಂಟ್.*
4. ಸಾಧನ ಹುಡುಕಾಟವನ್ನು ಯಾವಾಗ ಆನ್ ಮಾಡಬೇಕು? *ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಲ್ಲಿ ಹಲವು ಸಾಧನಗಳಿದ್ದಾಗ (ಕಲಿಯಿರಿ
   10–15ಕ್ಕಿಂತ ಹೆಚ್ಚು ಸಾಧನಗಳನ್ನು ಹೊಂದಿರಬೇಕೆಂದು ಸೂಚಿಸುತ್ತದೆ).*

## ಸಾರಾಂಶ ಮತ್ತು ಮುಂದಿನ ಹಂತ

Foundry ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಿಂದ ಸಾಧನಗಳನ್ನು ಪಡೆಯುವ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಅನ್ನು ನೀವು ರನ್ ಮಾಡಿದ್ದೀರಿ, ಮತ್ತು
ಟೂಲ್‌ಬಾಕ್ಸ್ ಅದನ್ನು ಜಾರಿಗೊಳಿಸದ ಕಾರಣ ನಿಮ್ಮದೇ ಕೋಡ್‌ನಲ್ಲಿ ಅನುಮೋದನೆ ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸಿದ್ದೀರಿ
`require_approval`. ಆವೃತ್ತಿಗಳನ್ನು ನಿಗದಿಪಡಿಸುವುದು, ದೊಡ್ಡ ಟೂಲ್‌ಬಾಕ್ಸ್‌ಗಳಲ್ಲಿ ಹುಡುಕುವುದು,
ಮತ್ತು ಬಳಕೆದಾರರ ಪರವಾಗಿ ಸೈನ್ ಇನ್ ಮಾಡುವುದನ್ನೂ ನೋಡಿದ್ದೀರಿ. ಮರೆಯದೆ [ಸ್ವಚ್ಛಗೊಳಿಸಿ](#clean-up-when-you-finish),
ನಂತರ ಇದಕ್ಕೆ ಹಿಂತಿರುಗಿ [ಸುಧಾರಿತ ವಿಷಯಗಳ ಅವಲೋಕನ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
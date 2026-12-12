# Foundry Toolbox ಎಂದರೇನು?

**ಐಚ್ಛಿಕ – ಕ್ಲೌಡ್ ಅಗತ್ಯವಿದೆ.** ಈ ಪಾಠ ಉಚಿತ ಆರಂಭಿಕರ ಕಲಿಕಾ ಮಾರ್ಗದ ಭಾಗವಲ್ಲ.

**ಮಟ್ಟ:** ಮಧ್ಯಂತರ; ಐಚ್ಛಿಕ. **ಯೋಜಿತ ಸಮಯ:** ಇದಕ್ಕಾಗಿ 15 ನಿಮಿಷ
ನಿಮ್ಮ ಬಳಿ ಈಗಾಗಲೇ ಟೂಲ್‌ಬಾಕ್ಸ್ ಇದ್ದರೆ ಪ್ರಾಯೋಗಿಕ ಹಂತಗಳಿಗೆ, ಮತ್ತು
ಓದುವುದು ಸೇರಿ 30–45 ನಿಮಿಷ. **ಪೂರ್ವಾಪೇಕ್ಷೆ:** [ಕ್ಲೈಂಟ್ ರಚಿಸಿ](../02-client/README.md),
[ಸರ್ವರ್ ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಡೀಬಗ್ ಮಾಡಿ](../13-mcp-inspector/README.md), ಮತ್ತು
[Toolkit ಮತ್ತು Toolbox ಹಾಗೂ bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ಐಚ್ಛಿಕ ಮಾರ್ಗ:** ನಂತರ [ಸರ್ವರ್ ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಡೀಬಗ್ ಮಾಡಿ](../13-mcp-inspector/README.md);
ನಂತರ ಹಿಂತಿರುಗಿ [ಕಲಿಕಾ ಮಾರ್ಗಕ್ಕೆ](../README.md#your-learning-path).

> [!WARNING]
> **Azure ಅಗತ್ಯವಿದೆ (ಪಾವತಿಸಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳು).** ನಿಮಗೆ Azure ಚಂದಾದಾರಿಕೆ, ಒಂದು
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> ಟೂಲ್‌ಬಾಕ್ಸ್ ಹೊಂದಿರುವ ಪ್ರಾಜೆಕ್ಟ್ ಮತ್ತು ನಿಯೋಜಿತ ಮಾದರಿ ಅಗತ್ಯವಿದೆ. ಈ ಸಂಪನ್ಮೂಲಗಳು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವಾಗ ಅವುಗಳಿಗೆ ಹಣ ಖರ್ಚಾಗಬಹುದು
> ನೀವು ಉಚಿತ ಆರಂಭಿಕರ ಕಲಿಕಾ ಮಾರ್ಗವನ್ನು ಅನುಸರಿಸುತ್ತಿದ್ದರೆ ಈ ಪಾಠವನ್ನು ಬಿಟ್ಟುಬಿಡಿ;
> ಕೋರ್ಸ್‌ನ ನಂತರದ ಯಾವುದೇ ಭಾಗ ಇದನ್ನು ಅವಲಂಬಿಸಿಲ್ಲ.

<!-- Separate callouts. -->

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಹೋಸ್ಟ್ ಮಾಡಿದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕುರಿತು ಸೂಚನೆ:** ಈ ಗುರಿ ಈ ಕೋರ್ಸ್‌ನ ಸ್ಥಳೀಯ ಕೋಡ್ ಮತ್ತು
ಟೂಲಿಂಗ್‌ಗೆ ಅನ್ವಯಿಸುತ್ತದೆ; Microsoft‌ನ ಹೋಸ್ಟ್ ಮಾಡಿದ ಸೇವೆಗೆ ಅಲ್ಲ. ಹೋಸ್ಟ್ ಮಾಡಿದ Foundry Toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್ ಯಾವ MCP
ಆವೃತ್ತಿಯನ್ನು ಬಳಸುತ್ತದೆ ಎಂಬುದನ್ನು ಈ ಪಾಠ ದೃಢೀಕರಿಸುವುದಿಲ್ಲ ಮತ್ತು ಕೋರ್ಸ್ ಆ
ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಇದರೊಂದಿಗೆ ಪರೀಕ್ಷಿಸಿಲ್ಲ `2026-07-28`. ಯಾವುದೇ `2026-07-28`
ವರ್ತನೆಯನ್ನು ಅವಲಂಬಿಸುವ ಮೊದಲು,
[Foundry Toolbox ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ಮತ್ತು ನಿಮ್ಮ ಕ್ಲೈಂಟ್ ನಿಜವಾಗಿ ಮಾತುಕತೆ ನಡೆಸುವ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ;
[ಹಂತ 3ರ ಸ್ಕ್ರಿಪ್ಟ್](#step-3-list-tools-with-python) ಅದನ್ನು ತೋರಿಸುತ್ತದೆ. ಪ್ರಗತಿಯನ್ನು ಇಲ್ಲಿ ಗಮನಿಸಿ
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ಮುಗಿದ ನಂತರ ಸ್ವಚ್ಛಗೊಳಿಸಿ

ಈ ಪಾಠವು ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಿಂದ ಮಾಹಿತಿಯನ್ನು ಮಾತ್ರ ಓದುತ್ತದೆ, ಆದ್ದರಿಂದ ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸುವುದಿಲ್ಲ. ಈ ಪಾಠಕ್ಕಾಗಿ ನೀವು
ಟೂಲ್‌ಬಾಕ್ಸ್ ಅಥವಾ ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಿದ್ದರೆ, ನಂತರ ಅದನ್ನು ಅಳಿಸಿ; ಹೀಗೆ ಮಾಡಿದರೆ
ಅದಕ್ಕಾಗಿ ಹಣ ಪಾವತಿಸುವುದನ್ನು ನಿಲ್ಲಿಸಬಹುದು:

1. ನಿಮ್ಮ ಶೆಲ್‌ನಿಂದ ಪ್ರವೇಶ ಟೋಕನ್ ಅಳಿಸಿ (ನೋಡಿ [ಹಂತ 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell‌ನಲ್ಲಿ, ಅಥವಾ `unset TOKEN` bash‌ನಲ್ಲಿ.
2. ಇದನ್ನು ಬಳಸಿ ಟೂಲ್‌ಬಾಕ್ಸ್ ಅಳಿಸಿ
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಮತ್ತು `microsoft.foundry` ವಿಸ್ತರಣೆ)ಹೊಂದಿರುವುದನ್ನು ಬಳಸಿ, ಅಥವಾ ಅದನ್ನು ಅಳಿಸಿ
   Foundry Toolkit‌ನ Toolboxes ಟ್ಯಾಬ್‌ನಿಂದ:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ಟೂಲ್‌ಬಾಕ್ಸ್ ಅಳಿಸಿದ ನಂತರ, ಅದರ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕಾರ್ಯನಿರ್ವಹಿಸುವುದಿಲ್ಲ.
3. ಈ ಪಾಠಕ್ಕಾಗಿ ಮಾತ್ರ ನೀವು ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ರಚಿಸಿದ್ದರೆ, Azure ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಆ ಸಂಪನ್ಮೂಲ
   ಗುಂಪನ್ನು ಅಳಿಸಿ, ಅಥವಾ ಪ್ರಾಜೆಕ್ಟ್ ಫೋಲ್ಡರ್‌ನಿಂದ `azd down` ಚಲಾಯಿಸಿ; ಇದನ್ನು
   ರಚಿಸಿರುವ ಪ್ರಾಜೆಕ್ಟ್‌ನಿಂದ ಚಲಾಯಿಸಿ. `azd down` ಇದು ಆ ಸಂಪನ್ಮೂಲ ಗುಂಪಿನಲ್ಲಿರುವ ಎಲ್ಲವನ್ನೂ ಶಾಶ್ವತವಾಗಿ ಅಳಿಸುತ್ತದೆ
   ಆದ್ದರಿಂದ ಹಂಚಿದ ಅಥವಾ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಇದನ್ನು ಚಲಾಯಿಸಬೇಡಿ. ನೋಡಿ
   [ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## ನೀವು ಏನು ಕಲಿಯುವಿರಿ

ಈ ಪಾಠದ ಕೊನೆಯಲ್ಲಿ, ನಿಮಗೆ ಸಾಧ್ಯವಾಗುವುದು:

- Foundry toolbox ಎಂದರೇನು ಮತ್ತು ಅದು ಯಾವ ಬಗೆಯ ಟೂಲ್‌ಗಳನ್ನು ಒಟ್ಟುಗೂಡಿಸಬಲ್ಲದು ಎಂಬುದನ್ನು ವಿವರಿಸುವುದು.
- ಏಜೆಂಟ್‌ಗಳು ಟೂಲ್‌ಬಾಕ್ಸ್‌ಗೆ ಹೇಗೆ ಸಂಪರ್ಕಿಸುತ್ತವೆ ಎಂಬುದನ್ನು ವಿವರಿಸುವುದು.
- Microsoft Entra ID ಮೂಲಕ ಸೈನ್ ಇನ್ ಮಾಡಿ, MCP Inspector ಮತ್ತು Python MCP ಕ್ಲೈಂಟ್ ಬಳಸಿ ಟೂಲ್‌ಬಾಕ್ಸ್‌ನ ಟೂಲ್‌ಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆಯುವುದು
  ಮತ್ತು Python MCP ಕ್ಲೈಂಟ್‌ನೊಂದಿಗೆ.
- ಏಕೆ ಎಂಬುದನ್ನು ವಿವರಿಸುವುದು `require_approval=always` ಸ್ವತಃ ಟೂಲ್ ಕರೆ ನಿಲ್ಲಿಸುವುದಿಲ್ಲ.

## Toolkit, Toolbox ಮತ್ತು bridge ವಿಭಿನ್ನ ವಿಷಯಗಳು

**Foundry Toolkit** ಒಂದು VS Code ವಿಸ್ತರಣೆಯಾಗಿದೆ. **Foundry Toolbox** ಒಂದು ನಿರ್ವಹಿತ
Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿರುವ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಆಗಿದೆ; ಈ ಪಾಠದಲ್ಲಿ ನಾವು ಇದರ ಬಗ್ಗೆ ಕಲಿಯುತ್ತೇವೆ. ಆದರೆ
**MCP bridge** ಇದು [ಪಾಠ 5.13ರಲ್ಲಿ](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ನಿಮ್ಮದೇ ಕೋಡ್ MCP ಟೂಲ್‌ಗಳನ್ನು ಏಜೆಂಟ್‌ಗೆ ಒದಗಿಸುವ ಕೋರ್ಸ್ ಮಾದರಿಯಾಗಿದೆ. ನೋಡಿ
ಆ [ಹೋಲಿಕೆ ಪಟ್ಟಿಯನ್ನು](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) ಮತ್ತು
ಪದಕೋಶವನ್ನು [ನೋಡಿ](../../00-Introduction/glossary.md#foundry-toolbox).

## ಟೂಲ್‌ಬಾಕ್ಸ್ ಎಂದರೇನು?

ಒಂದು [ಟೂಲ್‌ಬಾಕ್ಸ್](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ಎಂದರೆ Foundry ಈ ಕೆಳಗಿನ ಮೂಲಕ ಒದಗಿಸುವ ಆಯ್ದ ಟೂಲ್‌ಗಳ ಸಮೂಹ **ಒಂದೇ MCP-ಹೊಂದಾಣಿಕೆಯ
ಎಂಡ್‌ಪಾಯಿಂಟ್**. ನೀವು ಅದನ್ನು Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಒಮ್ಮೆ ನಿರ್ಮಿಸಿದರೆ, ಪ್ರವೇಶವಿರುವ ಯಾವುದೇ ಏಜೆಂಟ್ ಅಥವಾ MCP ಕ್ಲೈಂಟ್
ಅದರ ಟೂಲ್‌ಗಳನ್ನು ಕಂಡುಹಿಡಿದು ಬಳಸಬಹುದು. ಪ್ರತಿಯೊಂದು ಟೂಲ್‌ನ ರುಜುವಾತುಗಳು
ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಕೋಡ್‌ನಲ್ಲಿ ಅಲ್ಲ, ಪ್ರಾಜೆಕ್ಟ್ ಸಂಪರ್ಕಗಳಲ್ಲಿ ಇರುತ್ತವೆ.

ಟೂಲ್‌ಬಾಕ್ಸ್‌ಗೆ ಮಾಡುವ ಪ್ರತಿಯೊಂದು ಬದಲಾವಣೆಯೂ ಬದಲಾಯಿಸಲಾಗದ ಒಂದು **ಆವೃತ್ತಿಯನ್ನು ರಚಿಸುತ್ತದೆ**. ಮೊದಲ ಆವೃತ್ತಿ
ಆಗುತ್ತದೆ `default_version`; ನಂತರದ ಆವೃತ್ತಿಗಳನ್ನು ಏಜೆಂಟ್‌ಗಳು
ನೋಡುವ ಮೊದಲು ಉತ್ತೇಜಿಸಬೇಕು.

### ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಲ್ಲಿ ಒಟ್ಟುಗೂಡಿಸಬಹುದಾದ ಟೂಲ್ ಪ್ರಕಾರಗಳು

ಇದರ ಪ್ರಕಾರ [ಬೆಂಬಲಿತ ಟೂಲ್‌ಗಳ ಪಟ್ಟಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
ಒಂದು ಟೂಲ್‌ಬಾಕ್ಸ್ ಇವುಗಳನ್ನು ಒಟ್ಟುಗೂಡಿಸಬಹುದು:

- [MCP ಸರ್ವರ್‌ಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  ಇವುಗಳೂ ಸೇರಿ [ಕನೆಕ್ಟರ್ ನೇಮ್‌ಸ್ಪೇಸ್‌ಗಳಿಂದ ಚಾಲಿತ ನಿರ್ವಹಿತ MCP ಸರ್ವರ್‌ಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**ಪೂರ್ವವೀಕ್ಷಣೆ**)
- [OpenAPI ಟೂಲ್‌ಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [ಏಜೆಂಟ್‌ನಿಂದ ಏಜೆಂಟ್‌ಗೆ (A2A) ಟೂಲ್‌ಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [ವೆಬ್ ಹುಡುಕಾಟ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), ಕೋಡ್ ಇಂಟರ್ಪ್ರಿಟರ್, ಫೈಲ್ ಹುಡುಕಾಟ, ಬ್ರೌಸರ್
  ಸ್ವಯಂಚಾಲನೆ, Fabric IQ, Work IQ ಮತ್ತು ಜ್ಞಾಪನೆ ಟೂಲ್
- [ಟೂಲ್ ಹುಡುಕಾಟ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ಇದನ್ನು ಸೇರಿಸುತ್ತದೆ `tool_search` ಮತ್ತು `call_tool` ದೊಡ್ಡ ಟೂಲ್‌ಬಾಕ್ಸ್‌ಗಳಿಗಾಗಿ ಸಹಾಯಕಗಳು
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**ಪೂರ್ವವೀಕ್ಷಣೆ**)

ಕೆಲವು ಏಜೆಂಟ್ ಟೂಲ್‌ಗಳನ್ನು ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಲ್ಲಿ ಸೇರಿಸಲಾಗುವುದಿಲ್ಲ; ಉದಾಹರಣೆಗೆ
[ಫಂಕ್ಷನ್ ಕರೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
ಪ್ರತಿಯೊಂದು ಟೂಲ್ ಪ್ರಕಾರವೂ ಪ್ರತಿಯೊಂದು ಪ್ರದೇಶದಲ್ಲಿ ಅಥವಾ ಪ್ರತಿಯೊಂದು ಮಾದರಿಯೊಂದಿಗೆ ಲಭ್ಯವಿರುವುದಿಲ್ಲ.

## ಟೂಲ್‌ಬಾಕ್ಸ್ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಹೇಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ

ಟೂಲ್‌ಬಾಕ್ಸ್ ಎಂದರೆ Streamable HTTP ಮೂಲಕ ಸಂಪರ್ಕಿಸುವ MCP ಸರ್ವರ್. ಕರೆ ಮಾಡುವವರು ಕಳುಹಿಸುವುದು
scope ಗಾಗಿ Microsoft Entra bearer token `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*ಪಠ್ಯ ರೂಪದ ವಿವರಣೆ:* ಒಂದು ಏಜೆಂಟ್ ಅಥವಾ MCP ಕ್ಲೈಂಟ್, Entra ಟೋಕನ್ ಬಳಸಿ MCP ವಿನಂತಿಗಳನ್ನು ಒಂದೇ ಟೂಲ್‌ಬಾಕ್ಸ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ. ಟೂಲ್‌ಬಾಕ್ಸ್ ಪ್ರತಿ ಕರೆಯನ್ನು ಹೊಂದುವ
MCP ಸರ್ವರ್, OpenAPI ಟೂಲ್, A2A ಏಜೆಂಟ್ ಅಥವಾ ಅಂತರ್ನಿರ್ಮಿತ ಟೂಲ್‌ಗೆ,
ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂಪರ್ಕಗಳಲ್ಲಿ ಸಂಗ್ರಹಿಸಿರುವ ರುಜುವಾತುಗಳನ್ನು ಬಳಸಿ
ಮುಂದಕ್ಕೆ ರವಾನಿಸುತ್ತದೆ.

ಸಂಪರ್ಕಿಸುವ ಸಾಮಾನ್ಯ ವಿಧಾನಗಳು:

- **ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗಳು** Microsoft ನಿರ್ವಹಿಸುವ
  [Python ಮತ್ತು .NET ಸಂಯೋಜನೆಗಳೊಂದಿಗೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (ನೋಡಿ [ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** ಇದರೊಂದಿಗೆ [Foundry Toolbox ಅನ್ನು LangChain‌ನೊಂದಿಗೆ ಬಳಸಿ](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **ಯಾವುದೇ MCP ಕ್ಲೈಂಟ್**, ಉದಾಹರಣೆಗೆ MCP Inspector ಅಥವಾ ಈ ಪಾಠದಲ್ಲಿನ Python ಕ್ಲೈಂಟ್; ಇವು
  ಟೂಲ್‌ಬಾಕ್ಸ್ ಯಾವ ಟೂಲ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ ಎಂದು ಪರಿಶೀಲಿಸಲು ಸಹಾಯಕ.

ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಲ್ಲಿ ಎರಡು [ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮಾದರಿಗಳಿವೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| ಪಾತ್ರ | ಎಂಡ್‌ಪಾಯಿಂಟ್ | ಇದನ್ನು ಬಳಸಿ |
| --- | --- | --- |
| ಗ್ರಾಹಕ | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | ಏಜೆಂಟ್‌ಗಳನ್ನು ಸಂಪರ್ಕಿಸಿ; ಯಾವಾಗಲೂ ಒದಗಿಸುವುದು `default_version` |
| ಡೆವಲಪರ್ | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | ಉತ್ತೇಜಿಸುವ ಮೊದಲು ನಿರ್ದಿಷ್ಟ ಆವೃತ್ತಿಯನ್ನು ಪರೀಕ್ಷಿಸಿ |

`{project_endpoint}` ಈ ರೀತಿಯಾಗಿ ಕಾಣುತ್ತದೆ
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### ಅನುಮೋದನೆ ಪಡೆಯುವುದು ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಜವಾಬ್ದಾರಿ

ಟೂಲ್‌ಬಾಕ್ಸ್ ಒಂದು ಟೂಲ್‌ಗೆ ಹೀಗೆ ಗುರುತು ನೀಡಬಹುದು `require_approval=always`. ಎಂಡ್‌ಪಾಯಿಂಟ್ **ಆದರೆ
ನಿರ್ಬಂಧಿಸುವುದಿಲ್ಲ** `tools/call` ಆ ಟೂಲ್‌ಗಾಗಿ: ಯಾರ ಅನುಮತಿಯನ್ನೂ ಕೇಳದೆ ಏಜೆಂಟ್ ಅದನ್ನು ಇನ್ನೂ ಕರೆಯಬಹುದು. ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಸ್ವಂತ ಕೋಡ್‌ನಲ್ಲಿ ಟೂಲ್‌ನ ಹೆಸರು ಮತ್ತು
ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಬಳಕೆದಾರರಿಗೆ ತೋರಿಸಿ, ಅವರ ಒಪ್ಪಿಗೆಗಾಗಿ ಕಾಯಬೇಕು; ನಂತರವೇ ಕರೆ ಮಾಡಬೇಕು. ಸಿಸ್ಟಮ್ ಪ್ರಾಂಪ್ಟ್ ಮಾತ್ರ
ಇದನ್ನು ಜಾರಿಗೊಳಿಸುವುದಿಲ್ಲ. ನೋಡಿ
ಇದನ್ನೂ ನೋಡಿ
[ಟೂಲ್ ಅನುಮೋದನೆಯನ್ನು ಜಾರಿಗೊಳಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
ಇದರಲ್ಲಿನ ಅನುಮೋದನೆ ಮಾರ್ಗದರ್ಶನ [ನಿಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ LLM ಸೇರಿಸಿ](../03-llm-client/README.md),
ಮತ್ತು ಟೈಪ್ ಮಾಡಿದ`yes` ಅನುಮೋದನೆ ಇದರಲ್ಲಿ
[ಪಾಠ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

ಟೂಲ್‌ಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆಯುವುದರಿಂದ ಅವು ಕಾರ್ಯಗತವಾಗುವುದಿಲ್ಲ. ಈ ಪಾಠದ ಉದಾಹರಣೆಗಳು ಟೂಲ್‌ಗಳ ಪಟ್ಟಿಯನ್ನು ಮಾತ್ರ ಪಡೆಯುತ್ತವೆ.

## ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು

ನಿಮಗೆ ಇವು ಅಗತ್ಯವಿದೆ:

- ಈಗಾಗಲೇ ಟೂಲ್‌ಬಾಕ್ಸ್ ಹೊಂದಿರುವ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ Foundry ಪ್ರಾಜೆಕ್ಟ್. ಒಂದನ್ನು ರಚಿಸಲು, ಇದನ್ನು ಅನುಸರಿಸಿ
  [ಟೂಲ್‌ಬಾಕ್ಸ್ ರಚಿಸಿ ಮತ್ತು ನಿರ್ವಹಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  ಅಥವಾ [ಟೂಲ್‌ಬಾಕ್ಸ್ ತ್ವರಿತ ಪ್ರಾರಂಭ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ **Foundry User** ಪಾತ್ರ
  ([ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- ಇದನ್ನೂ ಹೊಂದಿರಬೇಕು [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ಸೈನ್ ಇನ್ ಆಗಿರಬೇಕು `az login` ಪ್ರಾಜೆಕ್ಟ್‌ನ ಮಾಲೀಕತ್ವ ಹೊಂದಿರುವ ಟೆನಂಟ್‌ಗೆ.
- MCP Inspector ಗಾಗಿ Node.js 26.14.0 LTS, ಮತ್ತು Python ಕ್ಲೈಂಟ್‌ಗಾಗಿ Python 3.13.

### ಟೂಲ್‌ಬಾಕ್ಸ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪಡೆಯಿರಿ

ಬಳಸಿ **ಗ್ರಾಹಕ** ಎಂಡ್‌ಪಾಯಿಂಟ್. ಕೆಳಗಿನ ಯಾವುದಾದರೂ ವಿಧಾನ ಬಳಸಿ:

- VS Code‌ನಲ್ಲಿ, ಆಯ್ಕೆಮಾಡಿ **Foundry Toolkit** Activity Bar‌ನಲ್ಲಿ. My Resources ಅಡಿಯಲ್ಲಿ
  **ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ವಿಸ್ತರಿಸಿ, ನಂತರ**, ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ವಿಸ್ತರಿಸಿ, ನಂತರ **Tools**. ಟ್ಯಾಬ್‌ನಲ್ಲಿ **Toolboxes**
  ಟ್ಯಾಬ್‌ನಲ್ಲಿ, ಈ ಕೆಳಗಿನ ಮೌಲ್ಯವನ್ನು ನಕಲಿಸಿ **Endpoint URL** ಕಾಲಮ್‌ನಿಂದ.
- ಅಥವಾ, ಚಲಾಯಿಸಿ `azd ai toolbox show <toolbox-name>` ಮತ್ತು ಮೇಲಿನ
  ಗ್ರಾಹಕ ಮಾದರಿಯಿಂದ URL ರಚಿಸಿ.

ಅದನ್ನು ಪರಿಸರ ಚರದಲ್ಲಿ ಸಂಗ್ರಹಿಸಿ. PowerShell‌ನಲ್ಲಿ:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash‌ನಲ್ಲಿ:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## ಹಂತ 1: ಸೈನ್ ಇನ್ ಮಾಡಿ ಟೋಕನ್ ಪಡೆಯಿರಿ

Inspector‌ಗೆ bearer token ಅಗತ್ಯವಿದೆ. Foundry ಗಾಗಿ ಅಲ್ಪಾವಧಿಯ Entra ಟೋಕನ್ ಪಡೆದು
ಅದನ್ನು ಪರಿಸರ ಚರದಲ್ಲಿ ಇರಿಸಿ. ಟೋಕನ್ ಅನ್ನು URL‌ನಲ್ಲಿ ಎಂದಿಗೂ ಸೇರಿಸಬೇಡಿ.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> ಟೋಕನ್ ಅನ್ನು ಪಾಸ್‌ವರ್ಡ್‌ನಂತೆ ಪರಿಗಣಿಸಿ. ಅದನ್ನು ಮುದ್ರಿಸಬೇಡಿ, ಹಂಚಿಕೊಳ್ಳಬೇಡಿ ಅಥವಾ ಕಮಿಟ್ ಮಾಡಬೇಡಿ.
> ಆಜ್ಞಾ ಸಾಲಿನಲ್ಲಿ ನಮೂದಿಸಿದ ಟೋಕನ್‌ಗಳು ಶೆಲ್ ಇತಿಹಾಸದಲ್ಲಿ ಅಥವಾ ಪ್ರಕ್ರಿಯೆಗಳ
> ಪಟ್ಟಿಯಲ್ಲಿ ಕಾಣಿಸಿಕೊಳ್ಳಬಹುದು; ಆದ್ದರಿಂದ ಮುಗಿಸಿದಾಗ ಚರವನ್ನು ತೆರವುಗೊಳಿಸಿ (ನೋಡಿ
> [ಸ್ವಚ್ಛಗೊಳಿಸಿ](#clean-up-when-you-finish)).

## ಹಂತ 2: MCP Inspector ಬಳಸಿ ಟೂಲ್‌ಗಳ ಪಟ್ಟಿ ಪಡೆಯಿರಿ

ಪಿನ್ ಮಾಡಲಾದ Inspector CLI ಅನ್ನು ಟೂಲ್‌ಬಾಕ್ಸ್ ವಿರುದ್ಧ ಚಲಾಯಿಸಿ. ಅದು ಕಳುಹಿಸುವುದು `tools/list` ಮತ್ತು
ಫಲಿತಾಂಶವನ್ನು ಮುದ್ರಿಸುತ್ತದೆ.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

ಫಲಿತಾಂಶದಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಟೂಲ್‌ಗೂ ಇರುತ್ತವೆ `name`, ಒಂದು `description`, ಒಂದು `inputSchema`, ಮತ್ತು,
ಟೂಲ್‌ಬಾಕ್ಸ್ ಟೂಲ್‌ಗಳಿಗಾಗಿ, ಒಂದು `_meta.tool_configuration.require_approval` ಮೌಲ್ಯ. ಈ
Inspector ಮುದ್ರಿಸುವಾಗ ಸೂಕ್ಷ್ಮ ಹೆಡರ್‌ಗಳನ್ನು ಮರೆಮಾಡುತ್ತದೆ. Inspector‌ನ ಹೆಚ್ಚಿನ ಆಯ್ಕೆಗಳಿಗಾಗಿ, ನೋಡಿ
ಇದನ್ನೂ ನೋಡಿ [ಸರ್ವರ್ ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಡೀಬಗ್ ಮಾಡಿ](../13-mcp-inspector/README.md).

## ಹಂತ 3: Python ಬಳಸಿ ಟೂಲ್‌ಗಳ ಪಟ್ಟಿ ಪಡೆಯಿರಿ

ಈ [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) ಸ್ಕ್ರಿಪ್ಟ್ ಸೈನ್ ಇನ್ ಮಾಡಲು ಬಳಸುತ್ತದೆ
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ಇದು ನಿಮ್ಮ `az login` ಸೆಷನ್ ಅನ್ನು ಮರುಬಳಕೆ ಮಾಡುತ್ತದೆ. ಅದು ಟೂಲ್‌ಬಾಕ್ಸ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ, ಪ್ರತಿಯೊಂದು
ಟೂಲ್‌ನ ಪಟ್ಟಿಯನ್ನು ಪಡೆದು ಅದರ ಹೆಸರು, ಅನುಮೋದನೆ ಸೆಟ್ಟಿಂಗ್ ಮತ್ತು ವಿವರಣೆಯನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. ಅದು ಎಂದಿಗೂ
ಟೂಲ್ ಕರೆಯುವುದಿಲ್ಲ ಅಥವಾ ಟೋಕನ್ ಮುದ್ರಿಸುವುದಿಲ್ಲ.

ಈ `16-foundry-toolbox/python` ಫೋಲ್ಡರ್‌ನಿಂದ:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

ಸ್ಕ್ರಿಪ್ಟ್ ಓದುವುದು `TOOLBOX_ENDPOINT` ಇದನ್ನು ಪರಿಸರದಿಂದ. ಬದಲಾಗಿ ನೀವು ನಕಲಿಸಬಹುದು
`.env.example` ಗೆ `.env` ಮತ್ತು ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಅಲ್ಲಿ ಅಂಟಿಸಬಹುದು; `.env` ಇದನ್ನು
Git ನಿರ್ಲಕ್ಷಿಸುತ್ತದೆ. ಚರ ಇಲ್ಲದಿದ್ದರೆ, ಸೈನ್ ಇನ್ ಮಾಡುವ ಮೊದಲು ಸ್ಕ್ರಿಪ್ಟ್ ನಿಲ್ಲುತ್ತದೆ.

ಸ್ಕ್ರಿಪ್ಟ್‌ನ ಮುಖ್ಯ ಭಾಗವು ಟೋಕನ್ ಅನ್ನು ಹೆಡರ್ ಆಗಿ ಕಳುಹಿಸಿ ಟೂಲ್‌ಗಳನ್ನು ಕೇಳುತ್ತದೆ:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` ಕ್ಲೈಂಟ್‌ಗೆ ಅಗತ್ಯವಿದ್ದಾಗ ಹಳೆಯ ಸಂಪರ್ಕ ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ಗೆ ಹಿಂತಿರುಗಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ
ಸರ್ವರ್‌ಗೆ ಅದು ಬೇಕಾದರೆ. ಕ್ಲೈಂಟ್ ನಿಜವಾಗಿ ಮಾತುಕತೆ ನಡೆಸಿದ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು ಸ್ಕ್ರಿಪ್ಟ್ ಮುದ್ರಿಸುತ್ತದೆ
ಆದ್ದರಿಂದ ನಿಮ್ಮ ಟೂಲ್‌ಬಾಕ್ಸ್ ಯಾವ ಆವೃತ್ತಿಯನ್ನು ಬಳಸಿತು ಎಂಬುದನ್ನು ನೀವು ನೋಡಬಹುದು.

ಔಟ್‌ಪುಟ್ ಉದಾಹರಣೆ (ವಿವರಣೆಗೆ ಮಾತ್ರ; ನಿಮ್ಮ ಟೂಲ್ ಹೆಸರುಗಳು, ಆವೃತ್ತಿ ಮತ್ತು ವಿವರಣೆಗಳು
ಬೇರೆ ಆಗಿರುತ್ತವೆ):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

ಒಂದು ವೇಳೆ `send_email` ಅನ್ನು ಏಜೆಂಟ್ ಬಳಸಿದರೆ, ಏಜೆಂಟ್‌ನ ಕೋಡ್ ಕರೆ ಮಾಡುವ ಮೊದಲು
ಬಳಕೆದಾರರನ್ನು ಕೇಳಬೇಕಾಗುತ್ತದೆ.

## ಇತರ ಭಾಷೆಗಳು

Microsoft ಟೂಲ್‌ಬಾಕ್ಸ್ ಸಂಯೋಜನೆಗಳನ್ನು ನಿರ್ವಹಿಸುವುದು **Python ಮತ್ತು .NET ಗಾಗಿ** ಮಾತ್ರ; ಆದ್ದರಿಂದ ಈ
ಪಾಠದಲ್ಲಿ TypeScript, Java ಅಥವಾ Rust ಉದಾಹರಣೆಗಳಿಲ್ಲ. ಬೇರೆ ಭಾಷೆಯಿಂದ ಟೂಲ್‌ಬಾಕ್ಸ್ ಕರೆಯಲು,
ಸಾಮಾನ್ಯ MCP Streamable HTTP ಕ್ಲೈಂಟ್ ಬಳಸಿ, ನಿಮ್ಮದೇ
Entra ಟೋಕನ್ ಅನ್ನು `https://ai.azure.com/.default`ಗಾಗಿ ಪಡೆದು, ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ನ
ರನ್‌ಟೈಮ್ ಒಪ್ಪಂದವನ್ನು ನೀವೇ ಜಾರಿಗೊಳಿಸಬೇಕು
([ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ನೊಂದಿಗೆ ಟೂಲ್‌ಬಾಕ್ಸ್ ಬಳಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ಕಸ್ಟಮ್ ಸೈನ್-ಇನ್ ಕೋಡ್ ಇಲ್ಲದೆ ತೋರಿಸಲು ಸಾಧ್ಯವಾದಾಗ, ಇತರ ಭಾಷೆಗಳ ಉದಾಹರಣೆಗಳನ್ನು
ಯೋಜಿಸಲಾಗಿದೆ.

## ದೋಷನಿವಾರಣೆ

| ಲಕ್ಷಣ | ಏನು ಪರಿಶೀಲಿಸಬೇಕು |
| --- | --- |
| HTTP 401 | ಟೋಕನ್ ಅವಧಿ ಮೀರಿದೆ ಅಥವಾ ತಪ್ಪಾದ scope ಬಳಸಿದೆ. ಇದಕ್ಕಾಗಿ ಹೊಸ ಟೋಕನ್ ಪಡೆಯಿರಿ `https://ai.azure.com/.default`. |
| HTTP 403 | ಎರಡು ಪ್ರವೇಶ ಪರಿಶೀಲನೆಗಳಿವೆ: ಟೂಲ್‌ಬಾಕ್ಸ್‌ಗೆ ಕರೆ ಮಾಡುವ ನಿಮ್ಮ ಗುರುತು, ಮತ್ತು ಟೂಲ್‌ಬಾಕ್ಸ್ ಪ್ರತಿಯೊಂದು ಮುಂದಿನ ಟೂಲ್‌ಗೆ ಕರೆ ಮಾಡುವುದು. ಮೊದಲು ಪ್ರಾಜೆಕ್ಟ್, ಆವೃತ್ತಿ ಮತ್ತು ನಿಮ್ಮ ಪಾತ್ರವನ್ನು ಪರಿಶೀಲಿಸಿ; ನೋಡಿ [Toolbox ದೃಢೀಕರಣ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| ಯಾವುದೇ ಟೂಲ್‌ಗಳಿಲ್ಲ, ಅಥವಾ ನಿರೀಕ್ಷೆಗಿಂತ ಕಡಿಮೆ ಟೂಲ್‌ಗಳಿವೆ | ಟೂಲ್‌ಬಾಕ್ಸ್ ಹೆಸರನ್ನು ಮತ್ತು ಡೀಫಾಲ್ಟ್ ಆವೃತ್ತಿಯಲ್ಲಿ ಟೂಲ್‌ಗಳಿವೆಯೇ ಎಂಬುದನ್ನು ಪರಿಶೀಲಿಸಿ. MCP, A2A ಅಥವಾ OpenAPI ಟೂಲ್‌ಗಳಿಗಾಗಿ, ಅವುಗಳ ಸಂಪರ್ಕಗಳು ಮತ್ತು ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಅಂತರ್ನಿರ್ಮಿತ ಟೂಲ್‌ಗಳು ಇನ್ನೂ ಸಿದ್ಧವಾಗುತ್ತಿರಬಹುದು; ಕೆಲವು ಸೆಕೆಂಡು ಕಾಯ್ದು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ. |
| ಹೊಸ ಆವೃತ್ತಿಯ ಸಾಧನಗಳು ಕಾಣಿಸುತ್ತಿಲ್ಲ | ಗ್ರಾಹಕ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಡೀಫಾಲ್ಟ್ ಆವೃತ್ತಿಯನ್ನು ಮಾತ್ರ ಒದಗಿಸುತ್ತದೆ. [ಆವೃತ್ತಿಯನ್ನು ಪ್ರಚಾರಗೊಳಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), ಅಥವಾ ಡೆವಲಪರ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ ಅದನ್ನು ಪರೀಕ್ಷಿಸಿ. |
| ಬೇರೆ ಯಾವುದಾದರೂ | ಅನುಸರಿಸಿ [ದೋಷನಿವಾರಣೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) ಮತ್ತು [ಅನ್ವೇಷಣೆ ವೈಫಲ್ಯಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). ಬೆಂಬಲ ವಿನಂತಿಗಳಲ್ಲಿ ಟೋಕನ್‌ಗಳನ್ನು ಎಂದಿಗೂ ಸೇರಿಸಬೇಡಿ. |

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

1. ನಿರ್ವಹಿತ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಯಾವುದು: Foundry Toolkit ಅಥವಾ Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit ಎಂಬುದು VS Code ವಿಸ್ತರಣೆಯಾಗಿದೆ.*
2. ಒಂದು ಸಾಧನವನ್ನು `require_approval=always`. Toolbox ಒಂದು ಸಾಧನವನ್ನು ನಿರಾಕರಿಸುತ್ತದೆಯೇ
   `tools/call` ಯಾರೂ ಅನುಮೋದಿಸದಿದ್ದರೆ? *ಇಲ್ಲ. ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಕೋಡ್ ಬಳಕೆದಾರರನ್ನು
   ಮೊದಲು.*
3. ಏಜೆಂಟ್‌ಗಳಲ್ಲಿ ಗ್ರಾಹಕ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಏಕೆ ಬಳಸಬೇಕು? *ಇದು ಯಾವಾಗಲೂ ಡೀಫಾಲ್ಟ್
   ಆವೃತ್ತಿಯನ್ನು ಒದಗಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಏಜೆಂಟ್ ಕೋಡ್ ಬದಲಾಯಿಸದೆ ಹೊಸ ಆವೃತ್ತಿಯನ್ನು ಪ್ರಚಾರಗೊಳಿಸಬಹುದು.*

## ಸಾರಾಂಶ ಮತ್ತು ಮುಂದಿನ ಹಂತ

Foundry toolbox ಹಲವು ಬಗೆಯ ಸಾಧನಗಳನ್ನು ಒಂದೇ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಹಿಂದೆ ಒದಗಿಸುತ್ತದೆ; ಸೈನ್ ಇನ್ ಆಗಿರುವುದು
Microsoft Entra ID ಮೂಲಕ. Inspector ಮತ್ತು Python ಬಳಸಿ ಅದರ ಸಾಧನಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿದ್ದೀರಿ
ಅವುಗಳಲ್ಲಿ ಯಾವುದನ್ನೂ ಚಲಾಯಿಸದೆ. ಮರೆಯಬೇಡಿ [ಸ್ವಚ್ಛಗೊಳಿಸಲು](#clean-up-when-you-finish),
ನಂತರ ಹಿಂತಿರುಗಿ [ಕಲಿಕಾ ಮಾರ್ಗಕ್ಕೆ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Foundry Toolbox ಎಂದರೇನು?

**ಐಚ್ಛಿಕ – ಕ್ಲೌಡ್ ಅಗತ್ಯವಿದೆ.** ಈ ಪಾಠವು ಉಚಿತ ಆರಂಭಿಕ ಹಂತದ ಮಾರ್ಗದ ಭಾಗವಲ್ಲ.

**ಮಟ್ಟ:** ಮಧ್ಯಂತರ; ಐಚ್ಛಿಕ. **ಯೋಜಿತ ಸಮಯ:** ಇದಕ್ಕೆ 15 ನಿಮಿಷಗಳು
ನೀವು ಈಗಾಗಲೇ toolbox ಹೊಂದಿದ್ದರೆ ಪ್ರಾಯೋಗಿಕ ಹಂತಗಳಿಗೆ, ಮತ್ತು
ಓದುವುದನ್ನೂ ಸೇರಿಸಿದರೆ 30–45 ನಿಮಿಷಗಳು. **ಪೂರ್ವಾಪೇಕ್ಷೆ:** [ಕ್ಲೈಂಟ್ ರಚಿಸಿ](../02-client/README.md),
[ಸರ್ವರ್ ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಡೀಬಗ್ ಮಾಡಿ](../13-mcp-inspector/README.md), ಮತ್ತು
[Toolkit ಮತ್ತು Toolbox ಮತ್ತು bridge ನಡುವಿನ ವ್ಯತ್ಯಾಸ](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ಐಚ್ಛಿಕ ಮಾರ್ಗ:** ನಂತರ [ಸರ್ವರ್ ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಡೀಬಗ್ ಮಾಡಿ](../13-mcp-inspector/README.md);
ನಂತರ ಹಿಂತಿರುಗಿ [ಕಲಿಕೆಯ ಮಾರ್ಗಕ್ಕೆ](../README.md#your-learning-path).

> [!WARNING]
> **Azure ಅಗತ್ಯವಿದೆ (ಪಾವತಿಸಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳು).** ನಿಮಗೆ Azure ಚಂದಾದಾರಿಕೆ, ಒಂದು
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> ಯೋಜನೆಯಲ್ಲಿ toolbox ಮತ್ತು ನಿಯೋಜಿಸಲಾದ ಮಾದರಿ ಅಗತ್ಯವಿದೆ. ಈ ಸಂಪನ್ಮೂಲಗಳು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವಾಗ ಹಣ ವೆಚ್ಚವಾಗಬಹುದು
> ಉಚಿತ ಆರಂಭಿಕ ಹಂತದ ಮಾರ್ಗವನ್ನು ಅನುಸರಿಸುತ್ತಿದ್ದರೆ ಈ ಪಾಠವನ್ನು ಬಿಟ್ಟುಬಿಡಿ;
> ಕೋರ್ಸ್‌ನ ಮುಂದಿನ ಯಾವುದಕ್ಕೂ ಇದು ಅವಲಂಬನೆಯಲ್ಲ.

<!-- Separate callouts. -->

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿಟ್ಟುಕೊಂಡಿರುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಹೋಸ್ಟ್ ಮಾಡಿದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕುರಿತು ಸೂಚನೆ:** ಆ ಗುರಿ ಈ ಕೋರ್ಸ್‌ನ ಸ್ಥಳೀಯ ಕೋಡ್ ಮತ್ತು
ಪರಿಕರಗಳಿಗೆ ಅನ್ವಯಿಸುತ್ತದೆ; Microsoft ನ ಹೋಸ್ಟ್ ಮಾಡಿದ ಸೇವೆಗೆ ಅಲ್ಲ. ಈ ಪಾಠವು ಹೋಸ್ಟ್ ಮಾಡಿದ Foundry Toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್ ಯಾವ MCP
ಆವೃತ್ತಿಯನ್ನು ಬಳಸುತ್ತದೆ ಎಂದು ದೃಢಪಡಿಸುವುದಿಲ್ಲ, ಮತ್ತು ಕೋರ್ಸ್ ಆ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು
ಇದರ ವಿರುದ್ಧ ಪರೀಕ್ಷಿಸಿಲ್ಲ `2026-07-28`. ಯಾವುದಾದರೂ `2026-07-28`
ವರ್ತನೆಯನ್ನು ಅವಲಂಬಿಸುವ ಮೊದಲು, ಪರಿಶೀಲಿಸಿ
[Foundry Toolbox ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ಮತ್ತು ನಿಮ್ಮ ಕ್ಲೈಂಟ್ ನಿಜವಾಗಿ ಒಪ್ಪಂದ ಮಾಡಿಕೊಳ್ಳುವ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು;
[ಹಂತ 3ರ ಸ್ಕ್ರಿಪ್ಟ್](#step-3-list-tools-with-python) ಅದನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. ಪ್ರಗತಿಯನ್ನು ಇಲ್ಲಿ ಗಮನಿಸಿ
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ಮುಗಿದ ನಂತರ ಸ್ವಚ್ಛಗೊಳಿಸಿ

ಈ ಪಾಠವು toolbox ನಿಂದ ಮಾತ್ರ ಓದುತ್ತದೆ, ಆದ್ದರಿಂದ ಇದು ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸುವುದಿಲ್ಲ. ಈ ಪಾಠಕ್ಕಾಗಿ
ಮಾತ್ರ toolbox ಅಥವಾ ಯೋಜನೆಯನ್ನು ರಚಿಸಿದ್ದರೆ, ನಂತರ ಅದನ್ನು ಅಳಿಸಿ, ಅದರ
ವೆಚ್ಚವನ್ನು ನಿಲ್ಲಿಸಿ:

1. ನಿಮ್ಮ ಶೆಲ್‌ನಿಂದ ಪ್ರವೇಶ ಟೋಕನ್ ತೆರವುಗೊಳಿಸಿ (ನೋಡಿ [ಹಂತ 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell ನಲ್ಲಿ, ಅಥವಾ `unset TOKEN` bash ನಲ್ಲಿ.
2. ಇದನ್ನು ಬಳಸಿ toolbox ಅಳಿಸಿ
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಮತ್ತು `microsoft.foundry` ವಿಸ್ತರಣೆ)ಅಥವಾ Foundry Toolkit ನ Toolboxes ಟ್ಯಾಬ್‌ನಿಂದ ಅದನ್ನು ಅಳಿಸಿ
   — ಹೀಗೆ:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ನೀವು toolbox ಅಳಿಸಿದ ನಂತರ, ಅದರ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕಾರ್ಯನಿರ್ವಹಿಸುವುದಿಲ್ಲ.
3. ಈ ಪಾಠಕ್ಕಾಗಿ ಮಾತ್ರ ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ರಚಿಸಿದ್ದರೆ, Azure ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಆ ಸಂಪನ್ಮೂಲ
   ಗುಂಪನ್ನು ಅಳಿಸಿ, ಅಥವಾ ಪ್ರಾಜೆಕ್ಟ್ ಫೋಲ್ಡರ್‌ನಿಂದ `azd down` ಚಲಾಯಿಸಿ; ಅದನ್ನು
   ರಚಿಸಿದ ಫೋಲ್ಡರ್. `azd down` ಇದು ಆ ಸಂಪನ್ಮೂಲ ಗುಂಪಿನಲ್ಲಿರುವ ಎಲ್ಲವನ್ನೂ ಶಾಶ್ವತವಾಗಿ ಅಳಿಸುತ್ತದೆ
   ಆದ್ದರಿಂದ ಹಂಚಿಕೊಂಡ ಅಥವಾ ಈಗಾಗಲೇ ಇರುವ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಇದನ್ನು ಚಲಾಯಿಸಬೇಡಿ. ನೋಡಿ
   [ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## ನೀವು ಕಲಿಯುವ ವಿಷಯಗಳು

ಈ ಪಾಠದ ಕೊನೆಯಲ್ಲಿ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- Foundry toolbox ಎಂದರೇನು ಮತ್ತು ಅದು ಯಾವ ಪರಿಕರ ಪ್ರಕಾರಗಳನ್ನು ಗುಂಪು ಮಾಡಬಲ್ಲದು ಎಂಬುದನ್ನು ವಿವರಿಸಿ.
- ಏಜೆಂಟ್‌ಗಳು toolbox ಗೆ ಹೇಗೆ ಸಂಪರ್ಕಿಸುತ್ತವೆ ಎಂಬುದನ್ನು ವಿವರಿಸಿ.
- Microsoft Entra ID ಬಳಸಿ ಸೈನ್ ಇನ್ ಮಾಡಿ ಮತ್ತು MCP Inspector ಮೂಲಕ toolbox ನ ಪರಿಕರಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆಯಿರಿ
  ಮತ್ತು Python MCP ಕ್ಲೈಂಟ್‌ನೊಂದಿಗೆ.
- ಏಕೆ ಎಂಬುದನ್ನು ವಿವರಿಸಿ `require_approval=always` ಸ್ವತಃ ಪರಿಕರ ಕರೆಯನ್ನು ನಿಲ್ಲಿಸುವುದಿಲ್ಲ.

## Toolkit, Toolbox ಮತ್ತು bridge ಬೇರೆ ಬೇರೆ ವಿಷಯಗಳು

**Foundry Toolkit** VS Code ವಿಸ್ತರಣೆಯಾಗಿದೆ. **Foundry Toolbox** ನಿರ್ವಹಿಸಲಾದ
Foundry ಯೋಜನೆಯಲ್ಲಿನ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಆಗಿದೆ; ಈ ಪಾಠದಲ್ಲಿ ಅದರ ಬಗ್ಗೆಯೇ ಇದೆ. ಆದರೆ
**MCP bridge** ಇದು [ಪಾಠ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ನಲ್ಲಿ ನಿಮ್ಮದೇ ಕೋಡ್ MCP ಪರಿಕರಗಳನ್ನು ಏಜೆಂಟ್‌ಗೆ ಒದಗಿಸುವ ಕೋರ್ಸ್‌ನ ಮಾದರಿಯಾಗಿದೆ. ನೋಡಿ
ಈ [ಹೋಲಿಕೆ ಪಟ್ಟಿಯನ್ನು](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) ಮತ್ತು
ಪದಕೋಶವನ್ನು [ಇಲ್ಲಿ ನೋಡಿ](../../00-Introduction/glossary.md#foundry-toolbox).

## toolbox ಎಂದರೇನು?

ಒಂದು [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ಎன்பುದು Foundry ಒದгодಿಸುವ, ಆಯ್ದ ಪರಿಕರಗಳ ಸಮೂಹವಾಗಿದ್ದು, ಅದನ್ನು ಈ ಮೂಲಕ ಪ್ರವೇಶಿಸಬಹುದು **ಒಂದೇ MCP-ಹೊಂದಾಣಿಕೆಯ
ಎಂಡ್‌ಪಾಯಿಂಟ್.**. ಇದನ್ನು Foundry ಯೋಜನೆಯಲ್ಲಿ ಒಮ್ಮೆ ನಿರ್ಮಿಸಿದರೆ, ಪ್ರವೇಶವಿರುವ ಯಾವುದೇ ಏಜೆಂಟ್ ಅಥವಾ MCP ಕ್ಲೈಂಟ್
ಅದರ ಪರಿಕರಗಳನ್ನು ಕಂಡುಹಿಡಿದು ಬಳಸಬಹುದು. ಪ್ರತಿಯೊಂದು ಪರಿಕರದ ರುಜುವಾತುಗಳು
ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಕೋಡ್‌ನಲ್ಲಿ ಅಲ್ಲ, ಯೋಜನೆಯ ಸಂಪರ್ಕಗಳಲ್ಲಿ ಇರುತ್ತವೆ.

toolbox ಗೆ ಮಾಡುವ ಪ್ರತಿಯೊಂದು ಬದಲಾವಣೆಯೂ ಬದಲಾಯಿಸಲಾಗದ ಒಂದು **ಆವೃತ್ತಿಯನ್ನು ರಚಿಸುತ್ತದೆ**. ಮೊದಲ ಆವೃತ್ತಿ
ಆಗುತ್ತದೆ `default_version`; ನಂತರದ ಆವೃತ್ತಿಗಳನ್ನು ಏಜೆಂಟ್‌ಗಳು ನೋಡುವ ಮೊದಲು ಉತ್ತೇಜಿಸಬೇಕು
.

### toolbox ಗುಂಪು ಮಾಡಬಹುದಾದ ಪರಿಕರ ಪ್ರಕಾರಗಳು

ಇದರ ಪ್ರಕಾರ [ಬೆಂಬಲಿತ ಪರಿಕರಗಳ ಪಟ್ಟಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
ಒಂದು toolbox ಇವುಗಳನ್ನು ಒಟ್ಟುಗೂಡಿಸಬಹುದು:

- [MCP ಸರ್ವರ್‌ಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  ಇವುಗಳನ್ನೂ ಒಳಗೊಂಡಂತೆ [connector namespace ಗಳಿಂದ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ನಿರ್ವಹಿತ MCP ಸರ್ವರ್‌ಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**ಪೂರ್ವವೀಕ್ಷಣೆ**)
- [OpenAPI ಪರಿಕರಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [ಏಜೆಂಟ್‌ನಿಂದ ಏಜೆಂಟ್‌ಗೆ (A2A) ಪರಿಕರಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [ವೆಬ್ ಹುಡುಕಾಟ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter, file search, browser
  automation, Fabric IQ, Work IQ ಮತ್ತು reminder tool
- [ಪರಿಕರ ಹುಡುಕಾಟ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ಇದು ಸೇರಿಸುತ್ತದೆ `tool_search` ಮತ್ತು `call_tool` ದೊಡ್ಡ toolbox ಗಳಿಗಾಗಿ ಸಹಾಯಕಗಳನ್ನು
- [ಕೌಶಲ್ಯಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**ಪೂರ್ವವೀಕ್ಷಣೆ**)

ಕೆಲವು ಏಜೆಂಟ್ ಪರಿಕರಗಳನ್ನು toolbox ನಲ್ಲಿ ಸೇರಿಸಲಾಗುವುದಿಲ್ಲ; ಉದಾಹರಣೆಗೆ
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
ಪ್ರತಿಯೊಂದು ಪರಿಕರ ಪ್ರಕಾರವೂ ಎಲ್ಲ ಪ್ರದೇಶಗಳಲ್ಲಿ ಅಥವಾ ಪ್ರತಿಯೊಂದು ಮಾದರಿಯೊಂದಿಗೂ ಲಭ್ಯವಿರುವುದಿಲ್ಲ.

## toolbox ಏಜೆಂಟ್‌ಗಳಿಗೆ ಹೇಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ

toolbox ಎಂಬುದು Streamable HTTP ಮೂಲಕ ತಲುಪುವ MCP ಸರ್ವರ್. ಕರೆ ಮಾಡುವವರು ಒಂದು
scope ಗಾಗಿ Microsoft Entra bearer token ಅನ್ನು ಕಳುಹಿಸುತ್ತಾರೆ `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*ಪಠ್ಯ ಪರ್ಯಾಯ:* ಏಜೆಂಟ್ ಅಥವಾ MCP ಕ್ಲೈಂಟ್, Entra
ಟೋಕನ್ ಬಳಸಿ ಒಂದು toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ MCP ವಿನಂತಿಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ. toolbox ಪ್ರತಿ ಕರೆಯನ್ನು ಹೊಂದಾಣಿಕೆಯ
MCP ಸರ್ವರ್, OpenAPI ಪರಿಕರ, A2A ಏಜೆಂಟ್ ಅಥವಾ ಅಂತರ್ನಿರ್ಮಿತ ಪರಿಕರಕ್ಕೆ,
ಯೋಜನೆಯ ಸಂಪರ್ಕಗಳಲ್ಲಿ ಸಂಗ್ರಹಿಸಲಾದ ರುಜುವಾತುಗಳನ್ನು ಬಳಸಿ ರವಾನಿಸುತ್ತದೆ.

ಸಂಪರ್ಕಿಸುವ ಸಾಮಾನ್ಯ ವಿಧಾನಗಳು:

- **ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗಳು** ಇವುಗಳೊಂದಿಗೆ, Microsoft ನಿರ್ವಹಿಸುವ
  [Python ಮತ್ತು .NET ಸಂಯೋಜನೆಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (ನೋಡಿ [ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** ಇದರೊಂದಿಗೆ [LangChain ಜೊತೆಗೆ Foundry Toolbox ಬಳಸಿ](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **ಯಾವುದೇ MCP ಕ್ಲೈಂಟ್**, ಉದಾಹರಣೆಗೆ MCP Inspector ಅಥವಾ ಈ
  ಪಾಠದಲ್ಲಿನ Python ಕ್ಲೈಂಟ್; toolbox ಯಾವ ಪರಿಕರಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ ಎಂದು ಪರಿಶೀಲಿಸಲು.

ಒಂದು toolbox ಗೆ ಎರಡು [ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮಾದರಿಗಳಿವೆ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| ಪಾತ್ರ | ಎಂಡ್‌ಪಾಯಿಂಟ್ | ಬಳಕೆ |
| --- | --- | --- |
| ಗ್ರಾಹಕ | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | ಏಜೆಂಟ್‌ಗಳನ್ನು ಸಂಪರ್ಕಿಸಿ; ಯಾವಾಗಲೂ ಒದಗಿಸುವುದು `default_version` |
| ಡೆವಲಪರ್ | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | ಉತ್ತೇಜಿಸುವ ಮೊದಲು ನಿರ್ದಿಷ್ಟ ಆವೃತ್ತಿಯನ್ನು ಪರೀಕ್ಷಿಸಿ |

`{project_endpoint}` ಹೀಗಿರುತ್ತದೆ
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### ಅನುಮೋದನೆ ನೀಡುವುದು ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಕೆಲಸ

ಒಂದು toolbox ಪರಿಕರವನ್ನು ಹೀಗೆ ಗುರುತಿಸಬಹುದು `require_approval=always`. ಆದರೆ ಎಂಡ್‌ಪಾಯಿಂಟ್ **ಅದನ್ನು
ತಡೆಯುವುದಿಲ್ಲ** `tools/call` ಆ ಪರಿಕರಕ್ಕಾಗಿ: ಯಾರ ಅನುಮತಿಯನ್ನೂ
ಕೇಳದೆ ಏಜೆಂಟ್ ಅದನ್ನು ಕರೆಯಬಹುದು. ನಿಮ್ಮ ಏಜೆಂಟ್‌ನದೇ ಕೋಡ್ ಬಳಕೆದಾರರಿಗೆ ಪರಿಕರದ ಹೆಸರು ಮತ್ತು
ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ತೋರಿಸಿ, ಸಮ್ಮತಿಗಾಗಿ ಕಾಯಬೇಕು, ನಂತರವಷ್ಟೇ ಕರೆಯನ್ನು ಮಾಡಬೇಕು. system prompt ಮಾತ್ರದಿಂದ
ಇದನ್ನು ಖಚಿತಪಡಿಸಲಾಗುವುದಿಲ್ಲ. ನೋಡಿ
[ಪರಿಕರ ಅನುಮೋದನೆಯನ್ನು ಜಾರಿಗೊಳಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
ಇದರಲ್ಲಿನ ಅನುಮೋದನೆ ಮಾರ್ಗದರ್ಶನವನ್ನು [ನಿಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ LLM ಸೇರಿಸಿ](../03-llm-client/README.md),
ಮತ್ತು ಪ್ರಕಾರ-ಸೂಚಿತ`yes` ಅನುಮೋದನೆಯನ್ನು
[ಪಾಠ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

ಪರಿಕರಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆಯುವುದರಿಂದ ಅವು ಕಾರ್ಯಗತಗೊಳ್ಳುವುದಿಲ್ಲ. ಈ ಪಾಠದ ಉದಾಹರಣೆಗಳು ಪರಿಕರಗಳ ಪಟ್ಟಿಯನ್ನು ಮಾತ್ರ ಪಡೆಯುತ್ತವೆ.

## ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು

ನಿಮಗೆ ಇವು ಬೇಕಾಗುತ್ತವೆ:

- ಈಗಾಗಲೇ toolbox ಹೊಂದಿರುವ Foundry ಯೋಜನೆ. ಒಂದನ್ನು ರಚಿಸಲು, ಈ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ
  [toolbox ರಚಿಸಿ ಮತ್ತು ನಿರ್ವಹಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  ಅಥವಾ [toolbox ತ್ವರಿತ ಪ್ರಾರಂಭ ಮಾರ್ಗದರ್ಶಿ.](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- ಯೋಜನೆಯಲ್ಲಿ **Foundry User** ಪಾತ್ರ
  ([ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- ದಿ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ಇದಕ್ಕೆ ಸೈನ್ ಇನ್ ಆಗಿರಬೇಕು `az login` ಯೋಜನೆಯ ಮಾಲೀಕತ್ವ ಹೊಂದಿರುವ tenant ಗೆ.
- MCP Inspector ಗಾಗಿ Node.js 26.14.0 LTS ಮತ್ತು Python ಕ್ಲೈಂಟ್‌ಗಾಗಿ Python 3.13.

### toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪಡೆಯಿರಿ

ಬಳಸಿ **ಗ್ರಾಹಕ** ಎಂಡ್‌ಪಾಯಿಂಟ್. ಕೆಳಗಿನ ಯಾವುದಾದರೂ ವಿಧಾನ ಬಳಸಿ:

- VS Code ನಲ್ಲಿ, ಆಯ್ಕೆಮಾಡಿ **Foundry Toolkit** Activity Bar ನಲ್ಲಿ. My Resources ಅಡಿಯಲ್ಲಿ
  **ನಿಮ್ಮ ಯೋಜನೆಯನ್ನು ವಿಸ್ತರಿಸಿ, ನಂತರ**, Tools **ಆಯ್ಕೆಮಾಡಿ**. Toolboxes **ಟ್ಯಾಬ್‌ನಲ್ಲಿ**
  ಮೌಲ್ಯವನ್ನು ನಕಲಿಸಿ **Endpoint URL** ಕಾಲಮ್‌ನಿಂದ.
- ಅಥವಾ ಚಲಾಯಿಸಿ `azd ai toolbox show <toolbox-name>` ಮತ್ತು ಮೇಲಿನ
  ಗ್ರಾಹಕ ಮಾದರಿಯಿಂದ URL ರಚಿಸಿ.

ಅದನ್ನು ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ನಲ್ಲಿ ಸಂಗ್ರಹಿಸಿ. PowerShell ನಲ್ಲಿ:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash ನಲ್ಲಿ:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## ಹಂತ 1: ಸೈನ್ ಇನ್ ಮಾಡಿ ಮತ್ತು ಟೋಕನ್ ಪಡೆಯಿರಿ

Inspector ಗೆ bearer token ಬೇಕಾಗುತ್ತದೆ. Foundry ಗಾಗಿ ಅಲ್ಪಾವಧಿಯ Entra ಟೋಕನ್ ಪಡೆದು
ಅದನ್ನು ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ನಲ್ಲಿ ಇರಿಸಿ. ಟೋಕನ್ ಅನ್ನು URL ನಲ್ಲಿ ಎಂದಿಗೂ ಸೇರಿಸಬೇಡಿ.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> ಟೋಕನ್ ಅನ್ನು ಪಾಸ್‌ವರ್ಡ್‌ನಂತೆ ರಕ್ಷಿಸಿ. ಅದನ್ನು ಮುದ್ರಿಸಬೇಡಿ, ಹಂಚಿಕೊಳ್ಳಬೇಡಿ ಅಥವಾ commit ಮಾಡಬೇಡಿ.
> ಕಮಾಂಡ್ ಲೈನ್‌ನಲ್ಲಿ ಟೈಪ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳು shell ಇತಿಹಾಸದಲ್ಲಿ ಅಥವಾ ಪ್ರಕ್ರಿಯೆಗಳ ಪಟ್ಟಿಯಲ್ಲಿ
> ಉಳಿಯಬಹುದು; ಆದ್ದರಿಂದ ಮುಗಿಸಿದಾಗ ವೇರಿಯೇಬಲ್ ತೆರವುಗೊಳಿಸಿ (ನೋಡಿ
> [ಸ್ವಚ್ಛಗೊಳಿಸಿ](#clean-up-when-you-finish)).

## ಹಂತ 2: MCP Inspector ಬಳಸಿ ಪರಿಕರಗಳ ಪಟ್ಟಿ ಪಡೆಯಿರಿ

toolbox ವಿರುದ್ಧ ನಿಗದಿಪಡಿಸಿದ Inspector CLI ಚಲಾಯಿಸಿ. ಅದು ಕಳುಹಿಸುತ್ತದೆ `tools/list` ಮತ್ತು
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

ಫಲಿತಾಂಶದಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಪರಿಕರಕ್ಕೂ ಒಂದು `name`, ಒಂದು `description`, ಒಂದು `inputSchema`, ಮತ್ತು
toolbox ಪರಿಕರಗಳಿಗೆ, ಒಂದು `_meta.tool_configuration.require_approval` ಮೌಲ್ಯ ಇರುತ್ತದೆ. ಅವುಗಳನ್ನು ಮುದ್ರಿಸುವಾಗ Inspector ಸೂಕ್ಷ್ಮ ಹೆಡರ್‌ಗಳನ್ನು
ಮರೆಮಾಡುತ್ತದೆ. ಹೆಚ್ಚಿನ Inspector ಆಯ್ಕೆಗಳಿಗಾಗಿ, ನೋಡಿ
ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಸರ್ವರ್ ಡೀಬಗ್ ಮಾಡಿ [ಸರ್ವರ್ ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಡೀಬಗ್ ಮಾಡಿ](../13-mcp-inspector/README.md).

## ಹಂತ 3: Python ಬಳಸಿ ಪರಿಕರಗಳ ಪಟ್ಟಿ ಪಡೆಯಿರಿ

ಈ [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) ಸ್ಕ್ರಿಪ್ಟ್ ಸೈನ್ ಇನ್ ಮಾಡಲು ಬಳಸುತ್ತದೆ
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ಇದು ನಿಮ್ಮ `az login` ಸೆಷನ್ ಅನ್ನು ಮರುಬಳಕೆ ಮಾಡುತ್ತದೆ. ಇದು toolbox ಗೆ ಸಂಪರ್ಕಿಸಿ, ಪ್ರತಿಯೊಂದು
ಪರಿಕರವನ್ನೂ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ ಮತ್ತು ಅದರ ಹೆಸರು, ಅನುಮೋದನೆ ಸೆಟ್ಟಿಂಗ್ ಹಾಗೂ ವಿವರಣೆಯನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. ಇದು ಎಂದಿಗೂ
ಪರಿಕರವನ್ನು ಕರೆಯುವುದಿಲ್ಲ ಅಥವಾ ಟೋಕನ್ ಅನ್ನು ಮುದ್ರಿಸುವುದಿಲ್ಲ.

ಇಂದ `16-foundry-toolbox/python` ಫೋಲ್ಡರ್:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

ಸ್ಕ್ರಿಪ್ಟ್ ಓದುವುದು `TOOLBOX_ENDPOINT` ಪರಿಸರದಿಂದ. ಬದಲಿಗೆ ನೀವು ನಕಲಿಸಬಹುದು
`.env.example` ಇದಕ್ಕೆ `.env` ಮತ್ತು ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಅಲ್ಲಿ ಅಂಟಿಸಬಹುದು; `.env` ಇದನ್ನು
Git ನಿರ್ಲಕ್ಷಿಸುತ್ತದೆ. ವೇರಿಯೇಬಲ್ ಇಲ್ಲದಿದ್ದರೆ, ಸೈನ್ ಇನ್ ಮಾಡುವ ಮೊದಲು ಸ್ಕ್ರಿಪ್ಟ್ ನಿಲ್ಲುತ್ತದೆ.

ಸ್ಕ್ರಿಪ್ಟ್‌ನ ಮುಖ್ಯ ಭಾಗವು ಟೋಕನ್ ಅನ್ನು ಹೆಡರ್ ಆಗಿ ಕಳುಹಿಸಿ, ಪರಿಕರಗಳನ್ನು ಕೇಳುತ್ತದೆ:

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

`mode="auto"` ಸರ್ವರ್‌ಗೆ ಅಗತ್ಯವಿದ್ದಾಗ ಕ್ಲೈಂಟ್ ಹಳೆಯ ಸಂಪರ್ಕ ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ಗೆ ಹಿಂತಿರುಗಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ
. ಕ್ಲೈಂಟ್ ನಿಜವಾಗಿ ಒಪ್ಪಂದ ಮಾಡಿಕೊಂಡ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು ಸ್ಕ್ರಿಪ್ಟ್ ಮುದ್ರಿಸುತ್ತದೆ
ಆದ್ದರಿಂದ ನಿಮ್ಮ toolbox ಯಾವ ಆವೃತ್ತಿಯನ್ನು ಬಳಸಿದೆ ಎಂದು ನೋಡಬಹುದು.

ಮಾದರಿ ಔಟ್‌ಪುಟ್ (ಕೇವಲ ಉದಾಹರಣೆಗೆ; ನಿಮ್ಮ ಪರಿಕರಗಳ ಹೆಸರುಗಳು, ಆವೃತ್ತಿ ಮತ್ತು ವಿವರಣೆಗಳು
ಬೇರೆ ಇರುತ್ತವೆ):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

ಒಂದು ವೇಳೆ `send_email` ಅನ್ನು ಏಜೆಂಟ್ ಬಳಸಿದರೆ, ಅದನ್ನು ಕರೆಯುವ ಮೊದಲು ಏಜೆಂಟ್‌ನ ಕೋಡ್
ಬಳಕೆದಾರರನ್ನು ಕೇಳಬೇಕಾಗುತ್ತದೆ.

## ಇತರ ಭಾಷೆಗಳು

Microsoft toolbox ಸಂಯೋಜನೆಗಳನ್ನು ನಿರ್ವಹಿಸುವುದು **Python ಮತ್ತು .NET** ಮಾತ್ರ; ಆದ್ದರಿಂದ ಈ
ಪಾಠದಲ್ಲಿ TypeScript, Java ಅಥವಾ Rust ಉದಾಹರಣೆಗಳಿಲ್ಲ. ಬೇರೆ ಭಾಷೆಯಿಂದ toolbox ಅನ್ನು ಕರೆಯಲು,
ಸಾಮಾನ್ಯ MCP Streamable HTTP ಕ್ಲೈಂಟ್ ಬಳಸಿ, ನಿಮ್ಮದೇ
Entra ಟೋಕನ್ ಪಡೆದು `https://ai.azure.com/.default`ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ನ
ರನ್‌ಟೈಮ್ ಒಪ್ಪಂದವನ್ನು ನೀವೇ ಜಾರಿಗೊಳಿಸಬೇಕು
([ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ನೊಂದಿಗೆ toolbox ಬಳಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ಕಸ್ಟಮ್ ಸೈನ್-ಇನ್ ಕೋಡ್ ಇಲ್ಲದೆ ತೋರಿಸಲು ಸಾಧ್ಯವಾದಾಗ, ಇತರ ಭಾಷೆಗಳ ಮಾದರಿಗಳನ್ನು
ಯೋಜಿಸಲಾಗಿದೆ.

## ದೋಷನಿವಾರಣೆ

| ಲಕ್ಷಣ | ಪರಿಶೀಲಿಸಬೇಕಾದದ್ದು |
| --- | --- |
| HTTP 401 | ಟೋಕನ್ ಅವಧಿ ಮೀರಿದೆ ಅಥವಾ ತಪ್ಪಾದ scope ಬಳಸಲಾಗಿದೆ. ಇದಕ್ಕಾಗಿ ಹೊಸ ಟೋಕನ್ ಪಡೆಯಿರಿ `https://ai.azure.com/.default`. |
| HTTP 403 | ಎರಡು ಪ್ರವೇಶ ಪರಿಶೀಲನೆಗಳಿವೆ: toolbox ಗೆ ಕರೆ ಮಾಡುವ ನಿಮ್ಮ ಗುರುತು ಮತ್ತು ಪ್ರತಿ ಕೆಳಹಂತದ ಪರಿಕರಕ್ಕೆ toolbox ಮಾಡುವ ಕರೆ. ಮೊದಲು ಯೋಜನೆ, ಆವೃತ್ತಿ ಮತ್ತು ನಿಮ್ಮ ಪಾತ್ರವನ್ನು ಪರಿಶೀಲಿಸಿ; ನೋಡಿ [Toolbox ದೃಢೀಕರಣ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| ಯಾವುದೇ ಪರಿಕರಗಳಿಲ್ಲ, ಅಥವಾ ನಿರೀಕ್ಷೆಗಿಂತ ಕಡಿಮೆ | toolbox ಹೆಸರು ಸರಿಯಾಗಿದೆಯೇ ಮತ್ತು ಡೀಫಾಲ್ಟ್ ಆವೃತ್ತಿಯಲ್ಲಿ ಪರಿಕರಗಳಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ. MCP, A2A ಅಥವಾ OpenAPI ಪರಿಕರಗಳಿಗಾಗಿ, ಅವುಗಳ ಸಂಪರ್ಕಗಳು ಮತ್ತು ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಅಂತರ್ನಿರ್ಮಿತ ಪರಿಕರಗಳ provision ಇನ್ನೂ ನಡೆಯುತ್ತಿರಬಹುದು; ಕೆಲವು ಸೆಕೆಂಡು ಕಾಯ್ದು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ. |
| ಹೊಸ ಆವೃತ್ತಿಯ ಪರಿಕರಗಳು ಕಾಣಿಸುವುದಿಲ್ಲ | ಗ್ರಾಹಕ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಡೀಫಾಲ್ಟ್ ಆವೃತ್ತಿಯನ್ನು ಮಾತ್ರ ಒದಗಿಸುತ್ತದೆ. [ಆವೃತ್ತಿಯನ್ನು ಪ್ರಚಾರಗೊಳಿಸಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), ಅಥವಾ ಡೆವಲಪರ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ ಅದನ್ನು ಪರೀಕ್ಷಿಸಿ. |
| ಬೇರೆ ಏನಾದರೂ | ಅನುಸರಿಸಿ [ದೋಷನಿವಾರಣೆ ಮಾಡಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) ಮತ್ತು [ಅನ್ವೇಷಣೆಯ ವೈಫಲ್ಯಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). ಬೆಂಬಲ ವಿನಂತಿಗಳಲ್ಲಿ ಟೋಕನ್‌ಗಳನ್ನು ಎಂದಿಗೂ ಸೇರಿಸಬೇಡಿ. |

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

1. ನಿರ್ವಹಿತ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಯಾವುದು: Foundry Toolkit ಅಥವಾ Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit ಎಂಬುದು VS Code ವಿಸ್ತರಣೆ.*
2. ಒಂದು ಪರಿಕರವನ್ನು ಹೀಗೆ ಗುರುತಿಸಲಾಗಿದೆ `require_approval=always`. ಟೂಲ್‌ಬಾಕ್ಸ್ ಒಂದು
   `tools/call` ಅನ್ನು ಯಾರೂ ಅನುಮೋದಿಸದಿದ್ದರೆ ನಿರಾಕರಿಸುತ್ತದೆಯೇ? *ಇಲ್ಲ. ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಕೋಡ್ ಬಳಕೆದಾರರನ್ನು ಕೇಳಬೇಕು
   ಮೊದಲು.*
3. ಏಜೆಂಟ್‌ಗಳಲ್ಲಿ ಗ್ರಾಹಕ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಏಕೆ ಬಳಸಬೇಕು? *ಇದು ಯಾವಾಗಲೂ ಡೀಫಾಲ್ಟ್
   ಆವೃತ್ತಿಯನ್ನು ಒದಗಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಏಜೆಂಟ್ ಕೋಡ್ ಬದಲಾಯಿಸದೆ ಹೊಸ ಆವೃತ್ತಿಯನ್ನು ಪ್ರಚಾರಗೊಳಿಸಬಹುದು.*

## ಸಾರಾಂಶ ಮತ್ತು ಮುಂದಿನ ಹಂತ

Foundry Toolbox ಹಲವು ಬಗೆಯ ಪರಿಕರಗಳನ್ನು ಒಂದೇ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನ ಹಿಂದೆ ಒದಗಿಸುತ್ತದೆ; ಇದಕ್ಕೆ
Microsoft Entra ID ಬಳಸಿ ಸೈನ್ ಇನ್ ಆಗಿ. ನೀವು Inspector ಮತ್ತು Python ಬಳಸಿ ಅದರ ಪರಿಕರಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿದ್ದೀರಿ
ಅವುಗಳಲ್ಲಿ ಯಾವುದನ್ನೂ ಚಲಾಯಿಸದೆ. ಸ್ವಚ್ಛಗೊಳಿಸಲು ಮರೆಯಬೇಡಿ [ಸ್ವಚ್ಛಗೊಳಿಸಿ](#clean-up-when-you-finish),
ನಂತರ ಹಿಂತಿರುಗಿ [ಕಲಿಕಾ ಪಥಕ್ಕೆ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
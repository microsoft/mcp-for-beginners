# Visual Studio Code ಗಾಗಿ Microsoft Foundry Toolkit ಬಳಸಿ ಸರ್ವರ್ ಅನ್ನು ಬಳಸುವುದು

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿರುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಆರಂಭಿಕ; ಐಚ್ಛಿಕ. **ಯೋಜಿತ ಸಮಯ:** 45–90 ನಿಮಿಷಗಳು, ಇದರಲ್ಲಿ
ಸೆಟಪ್ ಸೇರಿಲ್ಲ. **ಪೂರ್ವಾಪೇಕ್ಷೆ:** [ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್](../01-first-server/README.md).

**ಐಚ್ಛಿಕ ಮಾರ್ಗ:** ಇಂದ [ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್](../01-first-server/README.md);
ನಂತರ ಹಿಂತಿರುಗಿ [ಕಲಿಕಾ ಮಾರ್ಗಕ್ಕೆ](../README.md#your-learning-path).

AI ಏಜೆಂಟ್ ನಿರ್ಮಿಸುವಾಗ, ಕೇವಲ ಬುದ್ಧಿವಂತ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಸೃಷ್ಟಿಸುವುದಷ್ಟೇ ಮುಖ್ಯವಲ್ಲ; ನಿಮ್ಮ ಏಜೆಂಟ್‌ಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಸಾಮರ್ಥ್ಯ ನೀಡುವುದೂ ಮುಖ್ಯ. ಅಲ್ಲಿ Model Context Protocol (MCP) ಬಳಕೆಗೆ ಬರುತ್ತದೆ. MCP, ಏಜೆಂಟ್‌ಗಳಿಗೆ ಬಾಹ್ಯ ಸಾಧನಗಳು ಮತ್ತು ಸೇವೆಗಳನ್ನು ಒಂದೇ ರೀತಿಯಲ್ಲಿ ಸುಲಭವಾಗಿ ಪ್ರವೇಶಿಸಲು ನೆರವಾಗುತ್ತದೆ. ಇದನ್ನು ನಿಮ್ಮ ಏಜೆಂಟ್‌ಗೆ ಒಂದು ಸಾಧನಪೆಟ್ಟಿಗೆಯನ್ನು ಜೋಡಿಸಿದಂತೆ ಪರಿಗಣಿಸಿ; ಅದನ್ನು ಅದು *ನಿಜವಾಗಿಯೂ* ಬಳಸಬಹುದು.
ಇದು ಕೇವಲ ಒಂದು ಹೋಲಿಕೆ; Microsoft Foundry Toolbox ಉತ್ಪನ್ನವಲ್ಲ. ನೋಡಿ
[Toolkit ವಿರುದ್ಧ Toolbox ವಿರುದ್ಧ bridge](#toolkit-vs-toolbox-vs-bridge).

ನೀವು ಏಜೆಂಟ್ ಅನ್ನು ನಿಮ್ಮ calculator MCP ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಿದ್ದೀರಿ ಎಂದುಕೊಳ್ಳಿ. ಈಗ, “47 ಅನ್ನು 89ರಿಂದ ಗುಣಿಸಿದರೆ ಎಷ್ಟು?” ಎಂಬ ಪ್ರಾಂಪ್ಟ್ ಬಂದರೆ, ಯಾವುದೇ ತರ್ಕವನ್ನು ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡದೆ ಅಥವಾ ಕಸ್ಟಮ್ APIಗಳನ್ನು ನಿರ್ಮಿಸದೆ, ನಿಮ್ಮ ಏಜೆಂಟ್ ಗಣಿತದ ಕಾರ್ಯಗಳನ್ನು ಮಾಡಬಹುದು.

## ಅವಲೋಕನ

ಈ ಪಾಠದಲ್ಲಿ, calculator MCP ಸರ್ವರ್ ಅನ್ನು ಏಜೆಂಟ್‌ಗೆ ಹೇಗೆ ಸಂಪರ್ಕಿಸುವುದು ಎಂಬುದನ್ನು ಕಲಿಯುತ್ತೀರಿ
[Visual Studio Code ಗಾಗಿ Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
ಇದರಿಂದ ನಿಮ್ಮ ಏಜೆಂಟ್ ಸಹಜ ಭಾಷೆಯ ಮೂಲಕ ಗಣಿತದ ಕಾರ್ಯಗಳನ್ನು ಮಾಡಬಲ್ಲದು.

Microsoft Foundry Toolkit, ಸ್ಥಳೀಯ ಮತ್ತು ಕ್ಲೌಡ್‌ನಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಮಾದರಿಗಳೊಂದಿಗೆ ಜನರೇಟಿವ್
AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ಅಭಿವೃದ್ಧಿ ಮತ್ತು ಪರೀಕ್ಷೆಯನ್ನು ಸರಳಗೊಳಿಸುತ್ತದೆ.

*ಸೂಚನೆ*: Toolkit ಪ್ರಸ್ತುತ Python ಮತ್ತು TypeScript MCP ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.

## Toolkit ವಿರುದ್ಧ Toolbox ವಿರುದ್ಧ bridge

ಒಂದೇ ರೀತಿಯಂತೆ ಕಾಣುವ ಈ ಮೂರು ಹೆಸರುಗಳ ಅರ್ಥ ಬೇರೆಬೇರೆ
([ಪದಕೋಶ](../../00-Introduction/glossary.md#foundry-toolkit)).

| ಹೆಸರು | ಅದು ಏನು | ಯಾವಾಗ ಬಳಸಬೇಕು | ಇನ್ನಷ್ಟು ತಿಳಿಯಿರಿ |
| --- | --- | --- | --- |
| **Foundry Toolkit** | ಈ ಪಾಠದಲ್ಲಿ ಬಳಸುವ VS Code ವಿಸ್ತರಣೆ | ನಿಮ್ಮ ಎಡಿಟರ್‌ನಲ್ಲಿ ಏಜೆಂಟ್‌ಗಳು ಮತ್ತು MCP ಸರ್ವರ್‌ಗಳನ್ನು ಅಭಿವೃದ್ಧಿಪಡಿಸುತ್ತೀರಿ | [Toolkit ಅವಲೋಕನ](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | ಅನೇಕ ಸಾಧನಗಳಿಗಾಗಿ Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿರುವ ನಿರ್ವಹಿತ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್: MCP ಸರ್ವರ್‌ಗಳು, OpenAPI, A2A, ವೆಬ್ ಹುಡುಕಾಟ ಮತ್ತು ಇನ್ನಷ್ಟು | ಹಲವು ಏಜೆಂಟ್‌ಗಳಿಗೆ ಒಂದೇ ನಿಯಂತ್ರಿತ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬೇಕಾದಾಗ; Azure ಅಗತ್ಯವಿದೆ (ಪಾವತಿಸಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳು) | [Toolbox ಅವಲೋಕನ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | ಕೋರ್ಸ್‌ನ ವಿನ್ಯಾಸ: ನಿಮ್ಮ ಹೋಸ್ಟ್ ಕೋಡ್, Foundry ಏಜೆಂಟ್‌ಗೆ MCP ಸಾಧನಗಳನ್ನು function tools ಆಗಿ ಒದಗಿಸುತ್ತದೆ | ಪ್ರತಿಯೊಂದು ಕರೆಯನ್ನು ನಿಮ್ಮ ಕೋಡ್ ಅನುಮೋದಿಸಿ ಕಾರ್ಯಗತಗೊಳಿಸಬೇಕೆಂದು ನೀವು ಬಯಸುತ್ತೀರಿ | [ಪಾಠ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) ಮತ್ತು [function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit, toolbox ಗಾಗಿ ಆರಂಭಿಕ ಕೋಡ್ ಅನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರಚಿಸಬಹುದು. Toolbox ಸಾಧನವನ್ನು
`require_approval=always` ತಡೆಯುವುದಿಲ್ಲ `tools/call`ಎಂದು ಗುರುತಿಸಿದ್ದರೆ, ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಕೋಡ್ ಹೀಗೆ ಮಾಡಬೇಕು:
[ಮೊದಲು ಬಳಕೆದಾರರನ್ನು ಕೇಳಿ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **ಪ್ರೋಟೋಕಾಲ್ ಸೂಚನೆ:** MCP 2026-07-28 ಜೊತೆಗೆ Toolbox ಹೊಂದಾಣಿಕೆಯನ್ನು
> ಪರೀಕ್ಷಿಸಲಾಗಿಲ್ಲ; ಈ ಕೋರ್ಸ್ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಯ ಭರವಸೆ ನೀಡುವುದಿಲ್ಲ. ಇದನ್ನು ಇಲ್ಲಿ ಗಮನಿಸಿ
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಪಾಠದ ಕೊನೆಯಲ್ಲಿ, ನಿಮಗೆ ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- Visual Studio Code ಗಾಗಿ Microsoft Foundry Toolkit ಬಳಸಿ MCP ಸರ್ವರ್ ಅನ್ನು ಬಳಸುವುದು.
- MCP ಸರ್ವರ್ ಒದಗಿಸುವ ಸಾಧನಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಿ ಬಳಸುವಂತೆ ಏಜೆಂಟ್ ಸಂರಚನೆಯನ್ನು ಹೊಂದಿಸುವುದು.
- ಸಹಜ ಭಾಷೆಯ ಮೂಲಕ MCP ಸಾಧನಗಳನ್ನು ಬಳಸುವುದು.

## ವಿಧಾನ

ಉನ್ನತ ಮಟ್ಟದಲ್ಲಿ ನಾವು ಹೀಗೆ ಮುಂದುವರಿಯಬೇಕು:

- ಏಜೆಂಟ್ ರಚಿಸಿ, ಅದರ system prompt ಅನ್ನು ನಿರ್ಧರಿಸಿ.
- calculator ಸಾಧನಗಳೊಂದಿಗೆ MCP ಸರ್ವರ್ ರಚಿಸಿ.
- Agent Builder ಅನ್ನು MCP ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ.
- ಸಹಜ ಭಾಷೆಯ ಮೂಲಕ ಏಜೆಂಟ್‌ನ ಸಾಧನ ಕರೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ.

ಸರಿ, ಈಗ ಕಾರ್ಯಪ್ರವಾಹ ಅರ್ಥವಾಗಿರುವುದರಿಂದ, MCP ಮೂಲಕ ಬಾಹ್ಯ ಸಾಧನಗಳನ್ನು ಬಳಸುವಂತೆ AI ಏಜೆಂಟ್ ಅನ್ನು ಸಂರಚಿಸಿ ಅದರ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಹೆಚ್ಚಿಸೋಣ!

## ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code ಗಾಗಿ Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 ಮತ್ತು ಮಾದರಿ ನಿಯೋಜನೆ ಹೊಂದಿರುವ Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್.
  ಮಾದರಿಗೆ ಮಾಡುವ ವಿನಂತಿಗಳಿಗೆ ಶುಲ್ಕ ವಿಧಿಸಬಹುದು.

## ಅಭ್ಯಾಸ: ಸರ್ವರ್ ಬಳಸುವುದು

ಈ ಅಭ್ಯಾಸದಲ್ಲಿ, ನೀವು ಸಾಧನಗಳಿರುವ AI ಏಜೆಂಟ್ ಅನ್ನು ನಿರ್ಮಿಸಿ, ಚಾಲನೆ ಮಾಡಿ, ವಿಸ್ತರಿಸುತ್ತೀರಿ
Visual Studio Code ಒಳಗಿನ MCP ಸರ್ವರ್‌ನಿಂದ; ಇದಕ್ಕಾಗಿ Microsoft Foundry Toolkit ಬಳಸುತ್ತೀರಿ.

### -0- ಪೂರ್ವಹಂತ: Microsoft Foundry GPT-5.1 ನಿಯೋಜನೆಯನ್ನು ಸೇರಿಸಿ

Microsoft Foundry ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ, ನಿಯೋಜಿಸಿ **GPT-5.1**, ಮತ್ತು ನಿಯೋಜನೆಯನ್ನು ಸೇರಿಸಿ
ಗೆ **My Models**. ನಿಯೋಜನೆಯನ್ನು ಆಯ್ಕೆಮಾಡುವಾಗ ಪರಿಶೀಲಿಸಿ
[ಮಾದರಿ ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

1. ತೆರೆಯಿರಿ **Microsoft Foundry Toolkit** ಇಂದ **Activity Bar**.
1. ಇದರಲ್ಲಿರುವ **Catalog** ವಿಭಾಗದಲ್ಲಿ, ಆಯ್ಕೆಮಾಡಿ **Models** ತೆರೆಯಲು **Model Catalog**. ಆಯ್ಕೆ ಮಾಡಿದರೆ **Models** ತೆರೆಯುತ್ತದೆ **Model Catalog** ಹೊಸ ಎಡಿಟರ್ ಟ್ಯಾಬ್‌ನಲ್ಲಿ.
1. ನಿಮ್ಮ Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ ಮತ್ತು ನಿಮ್ಮ **GPT-5.1** ನಿಯೋಜನೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ.
1. ಕ್ಲಿಕ್ ಮಾಡಿ **+ Add** ನಿಮ್ಮ **My Models** ಪಟ್ಟಿಗೆ ನಿಯೋಜನೆಯನ್ನು ಸೇರಿಸಲು.
1. ಇದರಲ್ಲಿ **Activity Bar**, ಪಟ್ಟಿಯಲ್ಲಿ ನಿಯೋಜನೆ ಕಾಣಿಸುತ್ತಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

### -1- ಏಜೆಂಟ್ ರಚಿಸಿ

ಇದರ **Agent (Prompt) Builder** ನಿಮ್ಮದೇ AI-ಚಾಲಿತ ಏಜೆಂಟ್‌ಗಳನ್ನು ರಚಿಸಲು ಮತ್ತು ಕಸ್ಟಮೈಸ್ ಮಾಡಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ. ಈ ವಿಭಾಗದಲ್ಲಿ, ನೀವು ಹೊಸ ಏಜೆಂಟ್ ರಚಿಸಿ ಸಂಭಾಷಣೆಗೆ ಶಕ್ತಿ ನೀಡುವ ಮಾದರಿಯನ್ನು ಅದಕ್ಕೆ ನಿಯೋಜಿಸುತ್ತೀರಿ.

1. ತೆರೆಯಿರಿ **Microsoft Foundry Toolkit** ಇಂದ **Activity Bar**.
1. ಇದರಲ್ಲಿರುವ **Tools** ವಿಭಾಗದಲ್ಲಿ, ಆಯ್ಕೆಮಾಡಿ **Agent (Prompt) Builder**. ಆಯ್ಕೆ ಮಾಡಿದರೆ **Agent (Prompt) Builder** ತೆರೆಯುತ್ತದೆ **Agent (Prompt) Builder** ಹೊಸ ಎಡಿಟರ್ ಟ್ಯಾಬ್‌ನಲ್ಲಿ.
1. ಕ್ಲಿಕ್ ಮಾಡಿ **+ New Agent** ಬಟನ್. ವಿಸ್ತರಣೆಯು ಇದರ ಮೂಲಕ ಸೆಟಪ್ ವಿಝಾರ್ಡ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ **Command Palette**.
1. ಹೆಸರನ್ನು ನಮೂದಿಸಿ **Calculator Agent** ಮತ್ತು ಒತ್ತಿರಿ **Enter**.
1. ಇದರಲ್ಲಿ **Agent (Prompt) Builder**, ನಿಮ್ಮ **GPT-5.1** Foundry ನಿಯೋಜನೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ.

### -2- ಏಜೆಂಟ್‌ಗಾಗಿ system prompt ರಚಿಸಿ

ಏಜೆಂಟ್‌ನ ಮೂಲ ರಚನೆ ಸಿದ್ಧವಾದ ಮೇಲೆ, ಅದರ ವ್ಯಕ್ತಿತ್ವ ಮತ್ತು ಉದ್ದೇಶವನ್ನು ನಿರ್ಧರಿಸುವ ಸಮಯ. ಈ ವಿಭಾಗದಲ್ಲಿ, ನೀವು **Generate system prompt** ವೈಶಿಷ್ಟ್ಯವನ್ನು ಬಳಸಿ, ಏಜೆಂಟ್‌ನ ಉದ್ದೇಶಿತ ನಡವಳಿಕೆಯನ್ನು ವಿವರಿಸುತ್ತೀರಿ—ಈ ಸಂದರ್ಭದಲ್ಲಿ, calculator ಏಜೆಂಟ್—ಮತ್ತು ಮಾದರಿಯಿಂದ ನಿಮಗಾಗಿ system prompt ಬರೆಯಿಸುತ್ತೀರಿ.

1. ಇದರ **Prompts** ವಿಭಾಗದಲ್ಲಿ, ಕ್ಲಿಕ್ ಮಾಡಿ **Generate system prompt** ಬಟನ್. ಈ ಬಟನ್, ಏಜೆಂಟ್‌ಗಾಗಿ system prompt ರಚಿಸಲು AI ಬಳಸುವ prompt builder ಅನ್ನು ತೆರೆಯುತ್ತದೆ.
1. ಇದರಲ್ಲಿ **Generate a prompt** ವಿಂಡೋ, ಕೆಳಗಿನದನ್ನು ನಮೂದಿಸಿ: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. ಕ್ಲಿಕ್ ಮಾಡಿ **Generate** ಬಟನ್. system prompt ರಚನೆಯಾಗುತ್ತಿದೆ ಎಂದು ದೃಢಪಡಿಸುವ ಅಧಿಸೂಚನೆ ಕೆಳಗಿನ ಬಲ ಮೂಲೆಯಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ. prompt ರಚನೆ ಪೂರ್ಣಗೊಂಡ ಬಳಿಕ, prompt ಇಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ **System prompt** ಕ್ಷೇತ್ರದಲ್ಲಿ **Agent (Prompt) Builder**.
1. ಪರಿಶೀಲಿಸಿ **System prompt** ಮತ್ತು ಅಗತ್ಯವಿದ್ದರೆ ತಿದ್ದುಪಡಿ ಮಾಡಿ.

### -3- MCP ಸರ್ವರ್ ರಚಿಸಿ

ಈಗ ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ನಡವಳಿಕೆ ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಗಳಿಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡುವ system prompt ಅನ್ನು ನೀವು ನಿರ್ಧರಿಸಿದ್ದೀರಿ; ಏಜೆಂಟ್‌ಗೆ ಪ್ರಾಯೋಗಿಕ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಒದಗಿಸುವ ಸಮಯ. ಈ ವಿಭಾಗದಲ್ಲಿ, ಸಂಕಲನ, ವ್ಯವಕಲನ, ಗುಣಾಕಾರ ಮತ್ತು ಭಾಗಾಕಾರದ ಲೆಕ್ಕಾಚಾರಗಳನ್ನು ಮಾಡುವ ಸಾಧನಗಳಿರುವ calculator MCP ಸರ್ವರ್ ರಚಿಸುತ್ತೀರಿ. ಸಹಜ ಭಾಷೆಯ ಪ್ರಾಂಪ್ಟ್‌ಗಳಿಗೆ ಪ್ರತಿಕ್ರಿಯೆಯಾಗಿ ನೈಜ-ಸಮಯದ ಗಣಿತ ಕಾರ್ಯಗಳನ್ನು ಮಾಡಲು ಈ ಸರ್ವರ್ ನಿಮ್ಮ ಏಜೆಂಟ್‌ಗೆ ನೆರವಾಗುತ್ತದೆ.

![Visual Studio Code ಗಾಗಿ Microsoft Foundry Toolkit ನಲ್ಲಿರುವ Calculator Agent ಇಂಟರ್ಫೇಸ್‌ನ ಕೆಳಗಿನ ಭಾಗದ ಸ್ಕ್ರೀನ್‌ಶಾಟ್.](../../../../translated_images/kn/aitk-add-mcp-server.9742cfddfe808353.webp)

MCP ಸರ್ವರ್‌ಗಳನ್ನು ರಚಿಸಲು Microsoft Foundry Toolkit ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿದೆ. ನಾವು
calculator MCP ಸರ್ವರ್‌ಗಾಗಿ Python ಟೆಂಪ್ಲೇಟ್ ಬಳಸುತ್ತೇವೆ.

ಈ ಸ್ಥಳೀಯ ಅಭ್ಯಾಸಕ್ಕಾಗಿ ಸರ್ವರ್ ಅನ್ನು loopback ಗೆ ಮಾತ್ರ ಬಂಧಿಸಿ. ಸೂಕ್ಷ್ಮ
ಡೇಟಾವನ್ನು ಪ್ರಾಂಪ್ಟ್‌ಗಳಲ್ಲಿ ಕಳುಹಿಸಬೇಡಿ ಅಥವಾ ರುಜುವಾತುಗಳನ್ನು ಹಂಚಿಕೊಳ್ಳಬೇಡಿ; ಮಾದರಿ ಒದಗಿಸುವವರಿಗೆ ಪ್ರಾಂಪ್ಟ್‌ಗಳು ತಲುಪುತ್ತವೆ.

*ಸೂಚನೆ*: Toolkit ಪ್ರಸ್ತುತ Python ಮತ್ತು TypeScript MCP ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.

1. ಇದರ **Tools** ವಿಭಾಗದಲ್ಲಿ **Agent (Prompt) Builder**, ಕ್ಲಿಕ್ ಮಾಡಿ **+ MCP Server** ಬಟನ್. ವಿಸ್ತರಣೆಯು ಇದರ ಮೂಲಕ ಸೆಟಪ್ ವಿಝಾರ್ಡ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ **Command Palette**.
1. ಆಯ್ಕೆಮಾಡಿ **+ Add Server**.
1. ಆಯ್ಕೆಮಾಡಿ **Create a New MCP Server**.
1. ಆಯ್ಕೆಮಾಡಿ **python-weather** ಟೆಂಪ್ಲೇಟ್ ಆಗಿ.
1. ಆಯ್ಕೆಮಾಡಿ **Default folder** MCP ಸರ್ವರ್ ಟೆಂಪ್ಲೇಟ್ ಉಳಿಸಲು.
1. ಸರ್ವರ್‌ಗೆ ಕೆಳಗಿನ ಹೆಸರನ್ನು ನಮೂದಿಸಿ: **Calculator**
1. ಹೊಸ Visual Studio Code ವಿಂಡೋ ತೆರೆಯುತ್ತದೆ. ಆಯ್ಕೆಮಾಡಿ **Yes, I trust the authors**.
1. ಟರ್ಮಿನಲ್ ಬಳಸಿ (**Terminal** > **New Terminal**), ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸಿ: `python -m venv .venv`
1. ಟರ್ಮಿನಲ್ ಬಳಸಿ ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. ತೆರೆಯಿರಿ **pyproject.toml** ಮತ್ತು `mcp` ಈ ಪಾಠದಲ್ಲಿ ಬಳಸಿದ 2.x Python SDK ಗೆ ಅವಲಂಬನೆಯನ್ನು ಪಿನ್ ಮಾಡಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ: `"mcp[cli]>=2.3.0,<3"`.
1. ಟರ್ಮಿನಲ್ ಬಳಸಿ, ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ: `pip install -e .[dev]`
1. ಇದರ **Explorer** ವೀಕ್ಷಣೆಯಲ್ಲಿ **Activity Bar**, ವಿಸ್ತರಿಸಿ **src** ಡೈರೆಕ್ಟರಿಯನ್ನು, ನಂತರ ಆಯ್ಕೆಮಾಡಿ **server.py** ಎಡಿಟರ್‌ನಲ್ಲಿ ಫೈಲ್ ತೆರೆಯಲು.
1. ಇದರಲ್ಲಿರುವ ಕೋಡ್ ಅನ್ನು ಬದಲಾಯಿಸಿ **server.py** ಫೈಲ್‌ನಲ್ಲಿ ಕೆಳಗಿನ ಕೋಡ್ ಹಾಕಿ ಉಳಿಸಿ:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. ತೆರೆಯಿರಿ **src/\_\_init\_\_.py**. mcp 2.x ನಲ್ಲಿ, `host` ಮತ್ತು `port` ಇವುಗಳನ್ನು ಹೀಗೆ ನೀಡಲಾಗುತ್ತದೆ `server.run()` ಇದರ ಮೇಲೆ ಹೊಂದಿಸುವ ಬದಲು `server.settings`. ಟೆಂಪ್ಲೇಟ್‌ನಲ್ಲಿ `server.settings.port = port` ಮತ್ತು `server.settings.host = "127.0.0.1"`ಇದ್ದರೆ, ಆ ಎರಡು ಸಾಲುಗಳನ್ನು ತೆಗೆದುಹಾಕಿ ಮತ್ತು ಅದೇ branch ನಲ್ಲಿರುವ `server.run(...)` ಕರೆ ಬದಲಾಯಿಸಿ, ಇದರಿಂದ ಸರ್ವರ್ Streamable HTTP transport ಅನ್ನು ಬಳಸುತ್ತದೆ (ಎಂಡ್‌ಪಾಯಿಂಟ್ `/mcp`) ಹಳೆಯದಾದ SSE transport ಬದಲಿಗೆ:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. ತೆರೆಯಿರಿ **.aitk/mcp.json**. ಸರ್ವರ್ ನಮೂದಿನಲ್ಲಿ `"type": "sse"` ಇದರಿಂದ ಅಂತ್ಯಗೊಳ್ಳುವ URL ಇದ್ದರೆ `/sse`, Agent Builder Streamable HTTP ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಸಂಪರ್ಕಿಸುವಂತೆ ಅದನ್ನು ಬದಲಾಯಿಸಿ (ಟೆಂಪ್ಲೇಟ್ ರಚಿಸಿದ ಸರ್ವರ್ ಹೆಸರು ಮತ್ತು ಪೋರ್ಟ್ ಅನ್ನು ಹಾಗೆಯೇ ಇರಿಸಿ):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- calculator MCP ಸರ್ವರ್‌ನೊಂದಿಗೆ ಏಜೆಂಟ್ ಚಾಲನೆ ಮಾಡಿ

ಈಗ ನಿಮ್ಮ ಏಜೆಂಟ್‌ನಲ್ಲಿ ಸಾಧನಗಳಿವೆ; ಅವುಗಳನ್ನು ಬಳಸುವ ಸಮಯ! ಈ ವಿಭಾಗದಲ್ಲಿ, calculator MCP ಸರ್ವರ್‌ನ ಸೂಕ್ತ ಸಾಧನವನ್ನು ಏಜೆಂಟ್ ಬಳಸುತ್ತಿದೆಯೇ ಎಂದು ಪರೀಕ್ಷಿಸಿ ದೃಢೀಕರಿಸಲು ಏಜೆಂಟ್‌ಗೆ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸಲ್ಲಿಸುತ್ತೀರಿ.

![Microsoft Foundry Toolkit ನಲ್ಲಿ Calculator Agent MCP calculator ಸಾಧನಗಳನ್ನು ಕರೆಯುತ್ತಿರುವ ಸ್ಕ್ರೀನ್‌ಶಾಟ್.](../../../../translated_images/kn/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

ನಿಮ್ಮ ಸ್ಥಳೀಯ ಯಂತ್ರದಲ್ಲಿ calculator MCP ಸರ್ವರ್ ಅನ್ನು ಚಾಲನೆ ಮಾಡುತ್ತೀರಿ. ಅದರ **Agent
Builder** ಅದಕ್ಕೆ ಸಂಪರ್ಕಿಸುವ MCP ಕ್ಲೈಂಟ್ ಅನ್ನು ಹೋಸ್ಟ್ ಮಾಡುತ್ತದೆ.

1. ಒತ್ತಿರಿ `F5` MCP ಸರ್ವರ್‌ನ ಡೀಬಗ್ ಮಾಡುವಿಕೆಯನ್ನು ಪ್ರಾರಂಭಿಸಲು. ಇದರ **Agent (Prompt) Builder** ಹೊಸ ಎಡಿಟರ್ ಟ್ಯಾಬ್‌ನಲ್ಲಿ ತೆರೆಯುತ್ತದೆ. ಸರ್ವರ್‌ನ ಸ್ಥಿತಿಯನ್ನು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ನೋಡಬಹುದು.
1. ಇದರ **User prompt** ಕ್ಷೇತ್ರದಲ್ಲಿ **Agent (Prompt) Builder**, ಕೆಳಗಿನ ಪ್ರಾಂಪ್ಟ್ ನಮೂದಿಸಿ: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. ಕ್ಲಿಕ್ ಮಾಡಿ **Run** ಏಜೆಂಟ್‌ನ ಪ್ರತಿಕ್ರಿಯೆ ರಚಿಸಲು ಬಟನ್.
1. ಏಜೆಂಟ್‌ನ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ. ಸರಿಯಾದ ಅಂಕಗಣಿತದ ಫಲಿತಾಂಶ **$55**.
1. ಸಾಧನ-ಕರೆ ವಿವರಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಮಾದರಿಯು ಬೇರೆ ಸಾಧನಗಳನ್ನು ಆಯ್ಕೆಮಾಡಬಹುದು ಅಥವಾ
   ಯಾವುದನ್ನೂ ಬಳಸದೆಯೇ ಉತ್ತರಿಸಬಹುದು. ಸಾಧನವನ್ನು ಬಳಸಿದ ರನ್‌ನಲ್ಲಿ ಹೀಗೆ ನಡೆಯಬಹುದು:
    - ಏಜೆಂಟ್ ಆಯ್ಕೆಮಾಡುತ್ತದೆ **multiply** ಮತ್ತು **subtract** ಸಾಧನಗಳನ್ನು.
    - ಅನುಗುಣವಾದ `a` ಮತ್ತು `b` ಮೌಲ್ಯಗಳನ್ನು ಹೀಗೆ ನಿಗದಿಪಡಿಸಲಾಗುತ್ತದೆ **multiply** ಸಾಧನಕ್ಕೆ.
    - ಅನುಗುಣವಾದ `a` ಮತ್ತು `b` ಮೌಲ್ಯಗಳನ್ನು ಹೀಗೆ ನಿಗದಿಪಡಿಸಲಾಗುತ್ತದೆ **subtract** ಸಾಧನಕ್ಕೆ.
    - ಪ್ರತಿಯೊಂದು ಸಾಧನದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸಂಬಂಧಿತ **Tool Response**.
    - ಮಾದರಿಯ ಅಂತಿಮ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಕೊನೆಯ **Model Response**.
1. ಏಜೆಂಟ್ ಅನ್ನು ಮತ್ತಷ್ಟು ಪರೀಕ್ಷಿಸಲು ಹೆಚ್ಚುವರಿ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸಲ್ಲಿಸಿ. ಇದರಲ್ಲಿರುವ ಅಸ್ತಿತ್ವದಲ್ಲಿನ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಬದಲಾಯಿಸಬಹುದು **User prompt** ಕ್ಷೇತ್ರವನ್ನು ಕ್ಲಿಕ್ ಮಾಡಿ, ಪ್ರಸ್ತುತ ಪ್ರಾಂಪ್ಟ್ ಬದಲಿಗೆ ಹೊಸದನ್ನು ನಮೂದಿಸುವ ಮೂಲಕ.
1. ಏಜೆಂಟ್ ಪರೀಕ್ಷೆ ಮುಗಿದ ಬಳಿಕ, ಸರ್ವರ್ ಅನ್ನು ನಿಲ್ಲಿಸಲು **ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ** ಇದನ್ನು ನಮೂದಿಸಿ **CTRL/CMD+C** ನಿರ್ಗಮಿಸಲು.

## ಸಮಸ್ಯೆ ನಿವಾರಣೆ

ಅವಲಂಬನೆಗಳ ಸ್ಥಾಪನೆ ವಿಫಲವಾದರೆ, Python ಆವೃತ್ತಿ ಮತ್ತು ಟರ್ಮಿನಲ್
ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ, ನಂತರ ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ. ಏಜೆಂಟ್‌ಗೆ
ಸಂಪರ್ಕಿಸಲು ಸಾಧ್ಯವಾಗದಿದ್ದರೆ, ರಚಿಸಲಾದ ಪೋರ್ಟ್ ಮತ್ತು ಸರ್ವರ್‌ನ ಟರ್ಮಿನಲ್ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ.

## ಕಾರ್ಯ

ನಿಮ್ಮ **server.py** ಫೈಲ್‌ಗೆ ಹೆಚ್ಚುವರಿ ಸಾಧನ ನಮೂದನ್ನು ಸೇರಿಸಲು ಪ್ರಯತ್ನಿಸಿ (ಉದಾ: ಒಂದು ಸಂಖ್ಯೆಯ ವರ್ಗಮೂಲವನ್ನು ಹಿಂತಿರುಗಿಸಿ). ನಿಮ್ಮ ಹೊಸ ಸಾಧನ (ಅಥವಾ ಈಗಿರುವ ಸಾಧನಗಳನ್ನು)ಬಳಸಬೇಕಾಗುವ ಹೆಚ್ಚುವರಿ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸಲ್ಲಿಸಿ. ಹೊಸದಾಗಿ ಸೇರಿಸಿದ ಸಾಧನಗಳನ್ನು ಲೋಡ್ ಮಾಡಲು ಸರ್ವರ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ.

## ಪರಿಹಾರ

[ಪರಿಹಾರ](./solution/README.md)

## ಮುಖ್ಯ ಅಂಶಗಳು

ಈ ಅಧ್ಯಾಯದ ಮುಖ್ಯ ಅಂಶಗಳು ಇಂತಿವೆ:

- Microsoft Foundry Toolkit MCP ಸರ್ವರ್‌ಗಳು ಮತ್ತು ಅವುಗಳ ಸಾಧನಗಳನ್ನು ಬಳಸಬಹುದು.
- MCP ಸರ್ವರ್‌ಗಳಿಗೆ ಹೊಸ ಸಾಧನಗಳನ್ನು ಸೇರಿಸಿ, ಬದಲಾಗುವ ಅಗತ್ಯಗಳಿಗೆ ತಕ್ಕಂತೆ ಏಜೆಂಟ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ವಿಸ್ತರಿಸಬಹುದು.
- ಕಸ್ಟಮ್ ಸಾಧನಗಳನ್ನು ರಚಿಸಲು Microsoft Foundry Toolkit MCP ಸರ್ವರ್ ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿದೆ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಚಾಲನೆಯಲ್ಲಿರುವ ಸರ್ವರ್‌ಗೆ ಸಾಧನವನ್ನು ಸೇರಿಸಿದ ನಂತರ ಏನು ಮಾಡಬೇಕು?
ಸರ್ವರ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ, ನಂತರ ಹೋಸ್ಟ್ ಹೊಸ ಸಾಧನವನ್ನು ಪತ್ತೆಹಚ್ಚಿ ಬಳಸುತ್ತಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- [Microsoft Foundry Toolkit ದಸ್ತಾವೇಜು](https://aka.ms/AIToolkit/doc)

## ಮುಂದೇನು

ಹಿಂತಿರುಗಿ [ಕಲಿಕಾ ಮಾರ್ಗಕ್ಕೆ](../README.md#your-learning-path) ಮುಂದುವರಿಸಲು
ಮೂಲಭೂತ ಪಾಠಗಳು ಮತ್ತು ಭದ್ರತಾ ಹಂತ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# .NET ಮಾದರಿ: Foundry Toolbox ಹೊಂದಿರುವ ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಏಜೆಂಟ್

**ಐಚ್ಛಿಕ – ಕ್ಲೌಡ್ ಅಗತ್ಯವಿದೆ.** ಈ ಮಾದರಿಯು
[ಪಾಠ 5.18](../README.md), ಇದು ಉಚಿತ ಆರಂಭಿಕರ ಟ್ರ್ಯಾಕ್‌ನ ಹೊರಗಿದೆ.

> [!WARNING]
> **Azure ಅಗತ್ಯವಿದೆ (ಪಾವತಿಸಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳು).** ನಿಮಗೆ Azure subscription, ಒಂದು
> toolbox ಹೊಂದಿರುವ Microsoft Foundry project ಮತ್ತು ನಿಯೋಜಿಸಲಾದ model ಅಗತ್ಯವಿದೆ. ಈ
> ಸಂಪನ್ಮೂಲಗಳು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವವರೆಗೆ ಹಣ ವೆಚ್ಚವಾಗಬಹುದು. ಮುಗಿಸಿದಾಗ
> [ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿ](#clean-up) ಮುಗಿಸಿದಾಗ.

<!-- Separate callouts. -->

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿರುವುದು [MCP ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಹೋಸ್ಟ್ ಮಾಡಿದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕುರಿತು ಎಚ್ಚರಿಕೆ:** ಆ ಗುರಿಯು ಈ ಕೋರ್ಸ್‌ನ ಸ್ಥಳೀಯ ಕೋಡ್‌ಗೆ ಅನ್ವಯಿಸುತ್ತದೆ
ಮತ್ತು ಟೂಲಿಂಗ್‌ಗೆ; ಹೋಸ್ಟ್ ಮಾಡಲಾದ Foundry Toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಅಲ್ಲ. ಈ ಮಾದರಿಯು
ಆ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಯಾವ MCP ಪರಿಷ್ಕರಣೆಯನ್ನು ಬಳಸುತ್ತದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸುವುದಿಲ್ಲ. ಇದರಲ್ಲಿರುವ ಎಚ್ಚರಿಕೆಯನ್ನು ಓದಿ
[ಪಾಠ 5.18](../README.md) ಯಾವುದೇ ನಡವಳಿಕೆಯನ್ನು ಅವಲಂಬಿಸುವ ಮೊದಲು `2026-07-28` ನಡವಳಿಕೆ, ಮತ್ತು
ಇಲ್ಲಿ ಪ್ರಗತಿಯನ್ನು ಗಮನಿಸಿ [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ಇಲ್ಲಿ ಏನಿದೆ

| ಪ್ರಾಜೆಕ್ಟ್ | ಉದ್ದೇಶ |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | ಇಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಏಜೆಂಟ್ `http://localhost:8088`. ಇದರ ಉಪಕರಣಗಳನ್ನು toolbox ನಿಂದ ಪಡೆಯುತ್ತದೆ; ಅದರಲ್ಲಿ `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | ಏಜೆಂಟ್‌ಗೆ ಪ್ರಶ್ನೆಯನ್ನು ಕಳುಹಿಸುತ್ತದೆ ಮತ್ತು ಅನುಮೋದನೆ ಅಗತ್ಯವಿರುವ ಯಾವುದೇ ಉಪಕರಣವನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು ನಿಮ್ಮನ್ನು ಕೇಳುತ್ತದೆ. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | ಅನುಮೋದನೆ ಪರಿಶೀಲನೆ. ಪ್ಯಾಕೇಜ್ ಅವಲಂಬನೆಗಳಿಲ್ಲ, ಆದ್ದರಿಂದ ಪರೀಕ್ಷಿಸಲು ಸುಲಭ. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | ಅನುಮೋದನೆ ಪರಿಶೀಲನೆಯ ಆಫ್‌ಲೈನ್ ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಗಳು. Azure ಅಗತ್ಯವಿಲ್ಲ. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | ನಿಮ್ಮ ಸೆಟ್ಟಿಂಗ್‌ಗಳ ಟೆಂಪ್ಲೇಟ್. ಇದನ್ನು `.env`ಗೆ ನಕಲಿಸಿ; ಎಂದಿಗೂ commit ಮಾಡಬೇಡಿ. `.env`. |

`HostedAgent` ಬಳಸುತ್ತದೆ `Microsoft.Agents.AI.Foundry` ಮತ್ತು
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, ಇವು
ಪೂರ್ವ-ಬಿಡುಗಡೆ ಪ್ಯಾಕೇಜುಗಳಾಗಿವೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure subscription, Foundry project, ನಿಯೋಜಿಸಲಾದ chat model ಮತ್ತು ಒಂದು
  toolbox. ಅನುಮೋದನೆ ಡೆಮೊಗಾಗಿ, toolbox ಉಪಕರಣವೊಂದನ್ನು
  `require_approval=always`ಎಂದು ಗುರುತಿಸಿ. ನೋಡಿ
  [toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪಡೆಯಿರಿ](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ಈ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ಬಳಸಿ ಸೈನ್ ಇನ್ ಆಗಿರುವ `az login`, ಯೋಜನೆಗೆ ಪ್ರವೇಶ ಹೊಂದಿರುವ.

## ಸೆಟಪ್ ಮಾಡಿ

ಈ `dotnet` ಫೋಲ್ಡರ್‌ನಿಂದ ಈ ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸಿ:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ಸಂಪಾದಿಸಿ `.env` ಮತ್ತು ಇವುಗಳನ್ನು ಹೊಂದಿಸಿ:

- `FOUNDRY_PROJECT_ENDPOINT`: ನಿಮ್ಮ project endpoint,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: ನಿಮ್ಮ model deployment ಹೆಸರು.
- `TOOLBOX_NAME`: ನಿಮ್ಮ toolbox ಹೆಸರು.

ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಇಲ್ಲದಿದ್ದರೆ ಏಜೆಂಟ್ ದೋಷದೊಂದಿಗೆ ನಿಲ್ಲುತ್ತದೆ. `AddFoundryToolboxes`
toolbox ನ consumer endpoint ಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಈ ಮಾದರಿ ಯಾವಾಗಲೂ
toolbox ನ default version ಅನ್ನು ಅನುಸರಿಸುತ್ತದೆ. ಹೊಸ ಆವೃತ್ತಿಯನ್ನು ಬಳಸಲು, ಅದನ್ನು promote ಮಾಡಿ; ನೋಡಿ
[toolbox ಆವೃತ್ತಿಯನ್ನು ಪಿನ್ ಮಾಡಿ](../README.md#pin-a-toolbox-version).

## ಆಫ್‌ಲೈನ್ ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ

```bash
dotnet run --project tests
```

ಪ್ರತಿಯೊಂದು ಪರಿಶೀಲನೆಗೂ `PASS` ಅನ್ನು ಮುದ್ರಿಸುತ್ತದೆ ಮತ್ತು ಯಾವುದಾದರೂ
ಪರಿಶೀಲನೆ ವಿಫಲವಾದರೆ ಶೂನ್ಯವಲ್ಲದ ಕೋಡ್‌ನೊಂದಿಗೆ ನಿರ್ಗಮಿಸುತ್ತದೆ.

## ಏಜೆಂಟ್ ಮತ್ತು caller ಅನ್ನು ಚಲಾಯಿಸಿ

1. ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಏಜೆಂಟ್ ಅನ್ನು ಒಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಪ್ರಾರಂಭಿಸಿ:

   ```bash
   dotnet run --project HostedAgent
   ```

2. ಎರಡನೇ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, ನಿಮ್ಮ approval tool ಅಗತ್ಯವಿರುವ ಪ್ರಶ್ನೆಯನ್ನು ಕೇಳಿ:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. ಅನುಮೋದನೆ ಅಗತ್ಯವಿರುವ ಉಪಕರಣವನ್ನು ಬಳಸಲು ಏಜೆಂಟ್ ಬಯಸಿದಾಗ, caller ಉಪಕರಣದ
   ಹೆಸರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ತೋರಿಸಿ, ನಿಮ್ಮನ್ನು ಹೀಗೆ ಕೇಳುತ್ತದೆ `Approve this MCP tool call? (y/N):`. ಟೈಪ್ ಮಾಡಿ `n`
   ((ಅಥವಾ Enter ಒತ್ತಿರಿ)) ಮತ್ತು ಉಪಕರಣ ಚಲಾಯಿಸುವುದಿಲ್ಲವೆಂದು ಖಚಿತಪಡಿಸಿ. caller ಅನ್ನು
   ಮತ್ತೆ ಚಲಾಯಿಸಿ ಮತ್ತು ಟೈಪ್ ಮಾಡಿ `y` ಅದನ್ನು ಚಲಾಯಿಸಲು ಅನುಮತಿಸಿ.

caller ಗೆ ಇನ್‌ಪುಟ್ ಅನ್ನು ಮರುನಿರ್ದೇಶಿಸಿದರೆ, ಅದು ಕೇಳದೆಯೇ ಪ್ರತಿ ಅನುಮೋದನೆ ವಿನಂತಿಯನ್ನೂ ನಿರಾಕರಿಸುತ್ತದೆ
. caller ಎಂದಿಗೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `"store": false`, ಏಕೆಂದರೆ ನಿಮ್ಮ ಉತ್ತರವನ್ನು ಅದರ ವಿನಂತಿಯೊಂದಿಗೆ ಹೊಂದಿಸಲು host ಗೆ ಅಗತ್ಯವಿರುವುದು
ಸಂಗ್ರಹಿತ ಸ್ಥಿತಿ. ನೋಡಿ
[ಅನುಮೋದಿಸುವುದು ನಿಮ್ಮ ಕೋಡ್‌ನ ಜವಾಬ್ದಾರಿ](../README.md#approval-is-your-codes-job).

## ಸ್ವಚ್ಛಗೊಳಿಸಿ

1. Ctrl+C ಬಳಸಿ ಏಜೆಂಟ್ ಅನ್ನು ನಿಲ್ಲಿಸಿ ಮತ್ತು ಅಳಿಸಿ `.env`.
2. ನೀವು ರಚಿಸಿದ toolbox ಮತ್ತು ಇತರ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಅಳಿಸಿ. ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ
   [ಮುಗಿಸಿದಾಗ ಸ್ವಚ್ಛಗೊಳಿಸಿ](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
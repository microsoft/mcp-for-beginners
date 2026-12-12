# Foundry Toolbox ಹೊಂದಿರುವ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ನ Python ಮಾದರಿ

**ಐಚ್ಛಿಕ – ಕ್ಲೌಡ್ ಅಗತ್ಯವಿದೆ.** ಈ ಮಾದರಿ ಇದಕ್ಕೆ ಸೇರಿದೆ
[ಪಾಠ 5.18](../README.md), ಇದು ಉಚಿತ ಆರಂಭಿಕರ ಕಲಿಕಾ ಮಾರ್ಗದ ಭಾಗವಲ್ಲ.

> [!WARNING]
> **Azure ಅಗತ್ಯವಿದೆ (ಪಾವತಿಸಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳು).** ನಿಮಗೆ Azure ಚಂದಾದಾರಿಕೆ ಮತ್ತು
> toolbox ಹೊಂದಿರುವ Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್ ಹಾಗೂ ನಿಯೋಜಿಸಲಾದ ಮಾದರಿ ಬೇಕು. ಈ
> ಸಂಪನ್ಮೂಲಗಳು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವವರೆಗೆ ಹಣ ವೆಚ್ಚವಾಗಬಹುದು. ಮುಗಿಸಿದಾಗ
> [ಸ್ವಚ್ಛಗೊಳಿಸಿ](#clean-up) ಸ್ವಚ್ಛಗೊಳಿಸಿ.

<!-- Separate callouts. -->

> ಈ ಪಾಠದ ಗುರಿ [MCP ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಹೋಸ್ಟ್ ಮಾಡಿದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕುರಿತ ಎಚ್ಚರಿಕೆ:** ಆ ಗುರಿ ಈ ಕೋರ್ಸ್‌ನ ಸ್ಥಳೀಯ ಕೋಡ್‌ಗೆ
ಮತ್ತು ಟೂಲಿಂಗ್‌ಗೆ ಅನ್ವಯಿಸುತ್ತದೆ; ಹೋಸ್ಟ್ ಮಾಡಿದ Foundry Toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಅಲ್ಲ. ಈ ಮಾದರಿ
ಆ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಯಾವ MCP ಪರಿಷ್ಕರಣೆಯನ್ನು ಬಳಸುತ್ತದೆ ಎಂದು ದೃಢೀಕರಿಸುವುದಿಲ್ಲ. ಇದರಲ್ಲಿರುವ ಎಚ್ಚರಿಕೆಯನ್ನು ಓದಿ
[ಪಾಠ 5.18](../README.md) ಯಾವುದೇ ನಡವಳಿಕೆಯನ್ನು ಅವಲಂಬಿಸುವ ಮೊದಲು `2026-07-28` ನಡವಳಿಕೆ, ಮತ್ತು
ಇಲ್ಲಿ ಪ್ರಗತಿಯನ್ನು ದಾಖಲಿಸಿ [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ಇಲ್ಲಿ ಏನಿದೆ

| ಫೈಲ್ | ಉದ್ದೇಶ |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | ಇದರಲ್ಲಿನ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ `http://localhost:8088`. ಇದರ ಟೂಲ್‌ಗಳನ್ನು ಈ ಕೆಳಗಿನವುಗಳಿರುವ toolbox ನಿಂದ ಪಡೆಯುತ್ತದೆ `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | ಏಜೆಂಟ್‌ಗೆ ಪ್ರಶ್ನೆಯನ್ನು ಕಳುಹಿಸುತ್ತದೆ ಮತ್ತು ಅನುಮೋದನೆ ಅಗತ್ಯವಿರುವ ಯಾವುದೇ ಟೂಲ್‌ ಚಾಲನೆಯಾಗುವ ಮೊದಲು ನಿಮ್ಮನ್ನು ಕೇಳುತ್ತದೆ. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | ಅನುಮೋದನೆ ಪರಿಶೀಲನೆ: ಪ್ರಮಾಣಿತ ಲೈಬ್ರರಿ ಮಾತ್ರ; ಆದ್ದರಿಂದ ಪರೀಕ್ಷಿಸಲು ಸುಲಭ. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | ಅನುಮೋದನೆ ಪರಿಶೀಲನೆಯ ಆಫ್‌ಲೈನ್ ಪರೀಕ್ಷೆಗಳು. Azure ಅಗತ್ಯವಿಲ್ಲ. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | ನಿಮ್ಮ ಸೆಟ್ಟಿಂಗ್‌ಗಳ ಟೆಂಪ್ಲೇಟ್. ಇದಕ್ಕೆ ನಕಲಿಸಿ `.env`; ಎಂದಿಗೂ ಕಮಿಟ್ ಮಾಡಬೇಡಿ `.env`. |

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- Python 3.13 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ.
- Azure ಚಂದಾದಾರಿಕೆ, Foundry ಪ್ರಾಜೆಕ್ಟ್, ನಿಯೋಜಿಸಲಾದ ಚಾಟ್ ಮಾದರಿ ಮತ್ತು
  toolbox. ಅನುಮೋದನೆ ಡೆಮೊಗಾಗಿ, toolbox ಟೂಲ್‌ಗಳಲ್ಲಿ ಒಂದನ್ನು ಹೀಗೆ ಗುರುತಿಸಿ
  `require_approval=always`. ನೋಡಿ
  [toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪಡೆಯಿರಿ](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ಇದಕ್ಕೆ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ಇದರೊಂದಿಗೆ ಸೈನ್ ಇನ್ ಆಗಿರಬೇಕು `az login`, ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ಪ್ರವೇಶವೂ ಇರಬೇಕು.

## ಹೊಂದಿಸಿ

ಈ ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ಈ `python` ಫೋಲ್ಡರ್‌ನಿಂದ ಚಲಾಯಿಸಿ:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ಸಂಪಾದಿಸಿ `.env` ಮತ್ತು ಇವುಗಳನ್ನು ಹೊಂದಿಸಿ:

- `FOUNDRY_PROJECT_ENDPOINT`: ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: ನಿಮ್ಮ ಮಾದರಿ ನಿಯೋಜನೆಯ ಹೆಸರು.
- `TOOLBOX_NAME`: ನಿಮ್ಮ toolbox ಹೆಸರು. ಏಜೆಂಟ್ toolbox ನ ಡೀಫಾಲ್ಟ್
  ಆವೃತ್ತಿಯನ್ನು ಅನುಸರಿಸುತ್ತದೆ.
- ಐಚ್ಛಿಕ `TOOLBOX_ENDPOINT`: ಆವೃತ್ತಿ ಹೊಂದಿರುವ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಹೊಂದಿಸಿ
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) ಒಂದನ್ನು ನಿಗದಿಪಡಿಸಲು
  ಆವೃತ್ತಿ. ಇದು ಇದಕ್ಕಿಂತ ಆದ್ಯತೆ ಪಡೆಯುತ್ತದೆ `TOOLBOX_NAME`.

## ಆಫ್‌ಲೈನ್ ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ

ಈ ಪರೀಕ್ಷೆಗಳು Azure ಇಲ್ಲದೆ ಅನುಮೋದನೆ ನಿಯಮಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ:

```bash
python -m pytest -q
```

## ಏಜೆಂಟ್ ಮತ್ತು caller ಅನ್ನು ಚಲಾಯಿಸಿ

1. ಒಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ:

   ```bash
   python main.py
   ```

2. ಎರಡನೇ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ (ಅದೇ ವರ್ಚುವಲ್ ಪರಿಸರ ಸಕ್ರಿಯವಾಗಿರುವಾಗ), ಒಂದು
   ನಿಮ್ಮ ಅನುಮೋದನೆ ಟೂಲ್ ಅಗತ್ಯವಿರುವ ಪ್ರಶ್ನೆಯನ್ನು ಕೇಳಿ:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. ಅನುಮೋದನೆ ಅಗತ್ಯವಿರುವ ಟೂಲ್ ಅನ್ನು ಏಜೆಂಟ್ ಬಳಸಲು ಬಯಸಿದಾಗ, caller ಟೂಲ್‌ನ
   ಹೆಸರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ತೋರಿಸಿ ನಿಮ್ಮನ್ನು ಕೇಳುತ್ತದೆ `Approve this MCP tool call? (y/N):`. ಟೈಪ್ ಮಾಡಿ `n`
   (ಅಥವಾ Enter ಒತ್ತಿರಿ) ಮತ್ತು ಟೂಲ್ ಚಾಲನೆಯಾಗುವುದಿಲ್ಲ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ. caller ಅನ್ನು ಮತ್ತೆ
   ಚಲಾಯಿಸಿ ಮತ್ತು ಚಾಲನೆ ಮಾಡಲು ಟೈಪ್ ಮಾಡಿ `y` ಚಾಲನೆಗೊಳಿಸಲು.

ನೀವು caller ಗೆ ಇನ್‌ಪುಟ್ ಪೈಪ್ ಮಾಡಿದರೆ ಅಥವಾ ಟರ್ಮಿನಲ್ ಇಲ್ಲದೆ ಚಲಾಯಿಸಿದರೆ, ಅದು ಪ್ರತಿಯೊಂದು
ಅನುಮೋದನೆ ವಿನಂತಿಯನ್ನೂ ಕೇಳದೆ ನಿರಾಕರಿಸುತ್ತದೆ. caller ಎಂದಿಗೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `"store": false`,
ಏಕೆಂದರೆ ನಿಮ್ಮ ಉತ್ತರವನ್ನು ಅದರ ವಿನಂತಿಗೆ ಹೊಂದಿಸಲು ಹೋಸ್ಟ್‌ಗೆ ಸಂಗ್ರಹಿತ ಸ್ಥಿತಿ ಬೇಕಾಗುತ್ತದೆ. ನೋಡಿ
[ಅನುಮೋದನೆ ನೀಡುವುದು ನಿಮ್ಮ ಕೋಡ್‌ನ ಕೆಲಸ](../README.md#approval-is-your-codes-job).

## ಸ್ವಚ್ಛಗೊಳಿಸಿ

1. Ctrl+C ಮೂಲಕ ಏಜೆಂಟ್ ಅನ್ನು ನಿಲ್ಲಿಸಿ, ಅಳಿಸಿ `.env`, ಮತ್ತು
   ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿ ಹಾಗೂ ಅಳಿಸಿ `.venv` ಅದು ನಿಮಗೆ ಅಗತ್ಯವಿಲ್ಲದಿದ್ದರೆ.
2. toolbox ಮತ್ತು ನೀವು ರಚಿಸಿದ ಇತರ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಅಳಿಸಿ. ಮುಗಿಸಿದಾಗ
   [ಸ್ವಚ್ಛಗೊಳಿಸಿ](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
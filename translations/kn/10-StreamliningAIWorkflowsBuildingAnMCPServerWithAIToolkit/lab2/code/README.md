# ಬ್ರೌಸರ್ ಏಜೆಂಟ್ ಮಾದರಿ

CPython ಬಳಸಿ **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, ಮತ್ತು ಐಚ್ಛಿಕ debugpy **1.8.22**.
ಈ ಪಾಠವು [MCP ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
ಪಿನ್ ಮಾಡದ ಬಾಹ್ಯ
MCP ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುವ ಬದಲು, ಸರ್ವರ್ Playwright ಅನ್ನು ನೇರವಾಗಿ ಸುತ್ತುವರಿಯುತ್ತದೆ.

ಇದು ಇದರೊಂದಿಗೆ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಪೂರಕವಾಗಿದೆ [ಪ್ರಯೋಗಾಲಯ 2](../README.md). ಇದು MCP
ಒಳಗೊಂಡಿರುವ ಪುಟಕ್ಕಾಗಿ ಸರ್ವರ್ ಮತ್ತು ಅದರ ಏಕೈಕ ಓದಲು-ಮಾತ್ರ ಸಾಧನವನ್ನು ಕರೆಯುವ ಕ್ಲೈಂಟ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ.
ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು Python 3.13.17 ಅನ್ನು ಸ್ಥಾಪಿಸಿ.

## ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಚಲಾಯಿಸಿ

PowerShell ನಲ್ಲಿ ಈ ಡೈರೆಕ್ಟರಿಯಿಂದ:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

ರಹಸ್ಯಪದ ಅಗತ್ಯವಿಲ್ಲದ ಡೀಫಾಲ್ಟ್ stdio ಅನ್ನು ಬಳಸುತ್ತದೆ. ಇದು ಸರ್ವರ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಪತ್ತೆಹಚ್ಚಿ,
ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಮುದ್ರಿಸುತ್ತದೆ `2026-07-28`, ಮತ್ತು ಶೀರ್ಷಿಕೆಯಿರುವ ಪುಟದ ಸಾರಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ
`MCP browser lesson` ಮತ್ತು ಮೂರು ಶೀರ್ಷಿಕೆಗಳನ್ನು ಹೊಂದಿದೆ. Chromium ನ್ಯಾವಿಗೇಟ್ ಆಗುತ್ತದೆ
`https://lesson.invalid/`, ಆದರೆ Playwright ಆ ವಿನಂತಿಯನ್ನು ಇಲ್ಲಿಂದ ಪೂರೈಸುತ್ತದೆ
`lesson.html`; ಉಳಿದ ಎಲ್ಲಾ ನೆಟ್‌ವರ್ಕ್ ವಿನಂತಿಗಳನ್ನು ರದ್ದುಗೊಳಿಸಲಾಗುತ್ತದೆ.

uv ಗಾಗಿ, `UV_PROJECT_ENVIRONMENT` ಇದನ್ನು ಚಿಕ್ಕದಾದ, ಮೀಸಲಾದ ಪಥಕ್ಕೆ ಹೊಂದಿಸಿ
`$env:TEMP\mcp10-browser-uv` ಸಿಂಕ್ ಮಾಡುವ ಮೊದಲು. ಈ ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸಿ:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

ಇದರ
[ಮಾಡ್ಯೂಲ್‌ನ ಸೆಟಪ್ ಮತ್ತು ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ ಟಿಪ್ಪಣಿಗಳನ್ನು ನೋಡಿ](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP ಬಳಸಿ

ಒಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, ಈ ಮಾದರಿ ಡೈರೆಕ್ಟರಿಗೆ ಮರಳಿ ಹೋಗಿ ಮತ್ತು ಇದನ್ನು ಹೊಂದಿಸಿ `$python` ನೀವು ರಚಿಸಿದ ಪರಿಸರದ
ಇಂಟರ್ಪ್ರಿಟರ್‌ಗೆ. pip ಗಾಗಿ:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv ಗಾಗಿ, ಯೋಜನಾ ಪರಿಸರವನ್ನು ನೀವು ಇದಕ್ಕಾಗಿ ಬಳಸಿದ ಅದೇ ಪಥಕ್ಕೆ ಹೊಂದಿಸಿ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ:

```powershell
& $python .\browser_server.py http
```

ಎರಡನೇ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, ಈ ಮಾದರಿ ಡೈರೆಕ್ಟರಿಗೆ ಮರಳಿ ಹೋಗಿ ಮತ್ತು ಇದನ್ನು ಹೊಂದಿಸಿ `$python` ಇದಕ್ಕೆ
ನೀವು ರಚಿಸಿದ ಪರಿಸರದ ಇಂಟರ್ಪ್ರಿಟರ್‌ಗೆ. pip ಗಾಗಿ:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv ಗಾಗಿ, ಯೋಜನಾ ಪರಿಸರವನ್ನು ನೀವು ಇದಕ್ಕಾಗಿ ಬಳಸಿದ ಅದೇ ಪಥಕ್ಕೆ ಹೊಂದಿಸಿ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

ನಂತರ ಈ ಎರಡರಲ್ಲಿ ಯಾವುದಾದರೂ ಪರಿಸರವನ್ನು ಬಳಸಿ ಕ್ಲೈಂಟ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` ಲಿಸನರ್ ಮತ್ತು Host/Origin ಅನುಮತಿಸಲಾದ ಪಟ್ಟಿಯನ್ನು ಒಟ್ಟಿಗೆ ಬದಲಾಯಿಸುತ್ತದೆ. ಜೊತೆಗೆ
ಕ್ಲೈಂಟ್ URL ಅನ್ನೂ ನವೀಕರಿಸಿ. ಸರ್ವರ್ loopback ವಿಳಾಸಕ್ಕೆ ಮಾತ್ರ bind ಆಗುತ್ತದೆ; ಈ
ದೃಢೀಕರಣವಿಲ್ಲದ ಬೋಧನಾ ಸರ್ವರ್ ಅನ್ನು ಸಾರ್ವಜನಿಕವಾಗಿ ಬಹಿರಂಗಪಡಿಸಬೇಡಿ. ಮುಗಿದಾಗ Ctrl+C ಒತ್ತಿ ನಿಲ್ಲಿಸಿ.

## ಐಚ್ಛಿಕ Microsoft Foundry ನಿರ್ಣಯ

ಈಗಾಗಲೇ ಇರುವ, ಸಾಧನಗಳನ್ನು ಬಳಸಬಲ್ಲ deployment ಬಳಸಿ. endpoint HTTPS
ಸಂಪನ್ಮೂಲದ ಮೂಲ URL ಆಗಿರಬೇಕು; project URL ಆಗಿರಬಾರದು ಅಥವಾ ಕೊನೆಯಲ್ಲಿ `/openai/v1/`.
credentials ಅನ್ನು ನಿಮ್ಮ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಅಥವಾ ಅನುಮೋದಿತ ರಹಸ್ಯ ನಿರ್ವಾಹಕದಲ್ಲಿ ಹೊಂದಿಸಿ; ಮೂಲ
ನಿಯಂತ್ರಣದಲ್ಲಿ ಎಂದಿಗೂ ಇರಿಸಬೇಡಿ. ಉದಾಹರಣೆಗೆ:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

ಇದರಿಂದ ಶುಲ್ಕ ವಿಧಿಸಲಾಗುವ ನಿರ್ಣಯಕ್ಕೆ ಆಯ್ಕೆ ಮಾಡಲಾಗುತ್ತದೆ. ಕ್ಲೈಂಟ್
[v1 chat-completions API ಅನ್ನು](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
ನಿಮ್ಮ deployment ಹೆಸರಿನೊಂದಿಗೆ, ಅಸಮಕಾಲಿಕ ಕರೆಗಳು, ಸ್ವಯಂಚಾಲಿತ ನಿರ್ಣಯ ಮರುಪ್ರಯತ್ನಗಳಿಲ್ಲದೆ,
ಮತ್ತು ಮಿತಿಗೊಳಿಸಿದ ಸಾಧನ ಲೂಪ್‌ನೊಂದಿಗೆ ಬಳಸುತ್ತದೆ. ಇದು MCP Sampling ಅಥವಾ ನಿವೃತ್ತ GitHub Models
endpoint ಅನ್ನು ಬಳಸುವುದಿಲ್ಲ. credentials ಇಲ್ಲದಿದ್ದರೆ ಅಥವಾ deployment ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ಅವುಗಳನ್ನು ಕೃತಕವಾಗಿ ತುಂಬುವ ಬದಲು provider ದೋಷಗಳನ್ನು ವರದಿ ಮಾಡಿ.
ಅಥವಾ ಲಭ್ಯವಿಲ್ಲದ deployment ಗಳಿಗೆ ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡಿದ ಮಾದರಿಯನ್ನು ಬಳಸಬೇಡಿ.

## ಪರಿಶೀಲಿಸಿ, ಡೀಬಗ್ ಮಾಡಿ ಮತ್ತು ಪರೀಕ್ಷಿಸಿ

ಇದನ್ನು ಬಳಸಿ [ಹಂಚಿಕೊಂಡ Inspector ಸೂಚನೆಗಳನ್ನು](../../inspector/README.md) ಇದರೊಂದಿಗೆ
`browser_server.py stdio` ಅಥವಾ HTTP endpoint. ಇದನ್ನು ಕರೆ ಮಾಡಿ `inspect_lesson_page`
ಇದರೊಂದಿಗೆ `{}`Chromium ಇಲ್ಲದಿದ್ದರೆ ಸಾಧನದ ದೋಷ ಉಂಟಾಗುತ್ತದೆ: ಸಿಸ್ಟಮ್ ಬ್ರೌಸರ್ ಹೊಂದಿಕೊಳ್ಳುತ್ತದೆ ಎಂದು ಊಹಿಸುವ ಬದಲು, ಬ್ರೌಸರ್-ಸ್ಥಾಪನೆ
ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ.

Python breakpoints ಗಾಗಿ, VS Code ನಲ್ಲಿ ಈ ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು
Python Debugger ಮೂಲಕ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ, ಅಥವಾ ಚಲಾಯಿಸಿ:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

ಡೀಬಗ್ಗರ್ ಅನ್ನು port 5678 ಗೆ ಜೋಡಿಸಿ ಮತ್ತು ಕ್ಲೈಂಟ್ ಅನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಸಂಪರ್ಕಿಸಿ.
ಪೂರ್ವಸಂರಚಿತ Toolkit ಡೀಬಗ್ ಪ್ರೊಫೈಲ್ ಅನ್ನು ಸೇರಿಸಲಾಗಿಲ್ಲ.

ಎಲ್ಲಾ ಪರೀಕ್ಷೆಗಳಿಗಾಗಿ, ಇದನ್ನು ರಚಿಸಿ [ಮಾಡ್ಯೂಲ್-ಮೂಲದ ಪರಿಶೀಲನಾ ಪರಿಸರ](../../README.md#install-and-test-the-complete-module),
ನಂತರ ಮಾಡ್ಯೂಲ್ ಡೈರೆಕ್ಟರಿಯಿಂದ ಚಲಾಯಿಸಿ:

```powershell
& $python -m pytest -q tests
```

ಇದು ನೈಜ ಬ್ರೌಸರ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ, ಆಧುನಿಕ stdio/HTTP ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು wire
ಮೆಟಾಡೇಟಾ, ಟೈಪ್ ಮಾಡಲಾದ provider ಸಾಧನ ಸಂದೇಶಗಳು ಮತ್ತು ಅಮಾನ್ಯ provider ಕರೆಗಳನ್ನು ಒಳಗೊಳ್ಳುತ್ತದೆ. ಲೈವ್
Foundry ನಿರ್ಣಯ ಮತ್ತು ದೃಶ್ಯ ಹೋಸ್ಟ್‌ಗಳಿಗೆ ಪ್ರತ್ಯೇಕ ಸಂವಾದಾತ್ಮಕ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿದೆ.

## ದೋಷನಿವಾರಣೆ

- ಬ್ರೌಸರ್ ಸಾಧನವು Chromium ಇಲ್ಲ ಎಂದು ವರದಿ ಮಾಡಿದರೆ, ಇದನ್ನು ಚಲಾಯಿಸಿ
  `& $python -m playwright install chromium` ಅದೇ ಪರಿಸರದಲ್ಲಿ.
- HTTP ಸಂಪರ್ಕ ವಿಫಲವಾದರೆ, ಮೊದಲು ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ, URL ಮತ್ತು port ಪರಿಶೀಲಿಸಿ,
  ಮತ್ತು ಆ port ಅನ್ನು ಬಳಸುತ್ತಿರುವ ಇತರ ಸರ್ವರ್‌ಗಳನ್ನು ನಿಲ್ಲಿಸಿ.
- ಇದು `server/discover` ಸಮಯ ಮೀರಿದರೆ, ಆಯ್ಕೆಮಾಡಿದ Python ಆವೃತ್ತಿ ಮತ್ತು
  ಪರಿಸರವನ್ನು ಪರಿಶೀಲಿಸಿ ಹಾಗೂ ಸರ್ವರ್ ದೋಷಗಳಿವೆಯೇ ನೋಡಿ. ಸಮಯ ಮೀರಿದರೆ, ಪತ್ತೆಹಚ್ಚುವಿಕೆ
  ಪೂರ್ಣಗೊಂಡಿಲ್ಲ ಎಂದರ್ಥ; ಅದನ್ನು ಯಶಸ್ವಿ ಕಾರ್ಯಾಚರಣೆಯೆಂದು ಪರಿಗಣಿಸಬೇಡಿ ಅಥವಾ ಮೌನವಾಗಿ ಹಳೆಯ
  ಪ್ರೋಟೋಕಾಲ್ ಬಳಸಬೇಡಿ. stdio ಇನ್ನೂ ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ಸ್ಥಳೀಯ
  [Streamable HTTP ಹಂತಗಳನ್ನು](#use-streamable-http) ಬದಲಾಗಿ ಪ್ರಯತ್ನಿಸಿ.
- ಇದು `--model` ಪರಿಸರ ಚರಗಳು ಇಲ್ಲವೆಂದು ವರದಿ ಮಾಡಿದರೆ, ಮೇಲೆ ವಿವರಿಸಿದ ಮೂರು
  `AZURE_OPENAI_...` ಮೌಲ್ಯಗಳನ್ನು ಹೊಂದಿಸಿ. deployment ಪ್ರವೇಶ ಮತ್ತು
  ಮೂಲ ಫೈಲ್‌ಗಳಲ್ಲಿ credentials ಹಾಕುವ ಬದಲು, provider ದೋಷದ ವಿವರಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.

ಇದಕ್ಕೆ ಹಿಂತಿರುಗಿ [ಪ್ರಯೋಗಾಲಯ 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
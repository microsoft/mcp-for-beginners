# ಬ್ರೌಸರ್ ಏಜೆಂಟ್ ಮಾದರಿ

CPython ಬಳಸಿ **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, ಮತ್ತು ಐಚ್ಛಿಕ debugpy **1.8.22**.
ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿರುವುದು [MCP ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
ಪಿನ್ ಮಾಡದ ಬಾಹ್ಯ
MCP ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುವ ಬದಲು, ಈ ಸರ್ವರ್ Playwright ಅನ್ನು ನೇರವಾಗಿ ಸುತ್ತುವರಿಯುತ್ತದೆ.

ಇದು ಇದರೊಂದಿಗೆ ಚಲಾಯಿಸಬಹುದಾದ ಸಹಪಾಠಿ ಭಾಗವಾಗಿದೆ [ಲ್ಯಾಬ್ 2](../README.md). ಇದು ಒಂದು MCP ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ
ಒಳಗೊಂಡಿರುವ ಪುಟಕ್ಕಾಗಿ ಮತ್ತು ಅದರ ಒಂದೇ ಓದಲು-ಮಾತ್ರದ ಸಾಧನವನ್ನು ಕರೆಯುವ ಕ್ಲೈಂಟ್‌ಗಾಗಿ.
ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು Python 3.13.17 ಅನ್ನು ಸ್ಥಾಪಿಸಿ.

## ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಚಲಾಯಿಸಿ

PowerShell‌ನಲ್ಲಿ ಈ ಡೈರೆಕ್ಟರಿಯಿಂದ:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

ರಹಸ್ಯಸೂಚನೆಗಳ ಅಗತ್ಯವಿಲ್ಲದ ಡೀಫಾಲ್ಟ್ stdio ಅನ್ನು ಬಳಸುತ್ತದೆ. ಇದು ಸರ್ವರ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಪತ್ತೆಹಚ್ಚುತ್ತದೆ,
ಪ್ರೋಟೋಕಾಲ್ `2026-07-28`ಅನ್ನು ಮುದ್ರಿಸುತ್ತದೆ, ಮತ್ತು ಶೀರ್ಷಿಕೆ
`MCP browser lesson` ಹಾಗೂ ಮೂರು ಶೀರ್ಷಿಕೆಗಳಿರುವ ಪುಟದ ಸಾರಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. Chromium ನ್ಯಾವಿಗೇಟ್ ಮಾಡುತ್ತದೆ
`https://lesson.invalid/`, ಆದರೆ Playwright ಆ ವಿನಂತಿಯನ್ನು
`lesson.html`ನಿಂದ ಪೂರೈಸುತ್ತದೆ; ಉಳಿದ ಎಲ್ಲ ನೆಟ್‌ವರ್ಕ್ ವಿನಂತಿಗಳನ್ನು ಸ್ಥಗಿತಗೊಳಿಸಲಾಗುತ್ತದೆ.

uv ಗಾಗಿ, ಹೊಂದಿಸಿ `UV_PROJECT_ENVIRONMENT` ಚಿಕ್ಕದಾದ, ಪ್ರತ್ಯೇಕ ಮಾರ್ಗಕ್ಕೆ
`$env:TEMP\mcp10-browser-uv` ಸಿಂಕ್ ಮಾಡುವ ಮೊದಲು. ಈ ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸಿ:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

ಇದನ್ನು ನೋಡಿ
[ಮಾಡ್ಯೂಲ್‌ನ ಸೆಟಪ್ ಮತ್ತು ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ ಟಿಪ್ಪಣಿಗಳು](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP ಬಳಸಿ

ಒಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, ಈ ಮಾದರಿ ಡೈರೆಕ್ಟರಿಗೆ ಹಿಂತಿರುಗಿ ಮತ್ತು ಹೊಂದಿಸಿ `$python` ಅನ್ನು
ನೀವು ರಚಿಸಿದ ಪರಿಸರದ ಇಂಟರ್ಪ್ರಿಟರ್ ಆಗಿ. pip ಗಾಗಿ:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv ಗಾಗಿ, ಪ್ರಾಜೆಕ್ಟ್ ಪರಿಸರವನ್ನು ನೀವು ಬಳಸಿದ ಅದೇ ಮಾರ್ಗಕ್ಕೆ ಹೊಂದಿಸಿ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ:

```powershell
& $python .\browser_server.py http
```

ಎರಡನೇ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, ಈ ಮಾದರಿ ಡೈರೆಕ್ಟರಿಗೆ ಹಿಂತಿರುಗಿ ಮತ್ತು ಹೊಂದಿಸಿ `$python` ಅನ್ನು
ನೀವು ರಚಿಸಿದ ಪರಿಸರದ ಇಂಟರ್ಪ್ರಿಟರ್ ಆಗಿ. pip ಗಾಗಿ:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv ಗಾಗಿ, ಪ್ರಾಜೆಕ್ಟ್ ಪರಿಸರವನ್ನು ನೀವು ಬಳಸಿದ ಅದೇ ಮಾರ್ಗಕ್ಕೆ ಹೊಂದಿಸಿ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

ನಂತರ ಯಾವುದಾದರೂ ಪರಿಸರದೊಂದಿಗೆ ಕ್ಲೈಂಟ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` ಲಿಸನರ್ ಮತ್ತು Host/Origin ಅನುಮತಿಪಟ್ಟಿ ಎರಡನ್ನೂ ಬದಲಾಯಿಸುತ್ತದೆ. ಇದನ್ನೂ ನವೀಕರಿಸಿ
ಕ್ಲೈಂಟ್ URL ಅನ್ನು. ಸರ್ವರ್ loopback ಗೆ ಮಾತ್ರ ಬಂಧಿತವಾಗಿರುತ್ತದೆ; ಈ
ದೃಢೀಕರಣವಿಲ್ಲದ ಬೋಧನಾ ಸರ್ವರ್ ಅನ್ನು ಸಾರ್ವಜನಿಕವಾಗಿ ಬಹಿರಂಗಪಡಿಸಬೇಡಿ. ಮುಗಿದ ನಂತರ Ctrl+C ಒತ್ತಿ ನಿಲ್ಲಿಸಿ.

## ಐಚ್ಛಿಕ Microsoft Foundry ನಿರ್ಗಮನ

ಉಪಕರಣಗಳನ್ನು ಬಳಸಬಲ್ಲ ಈಗಿರುವ deployment ಒಂದನ್ನು ಬಳಸಿ. ಎಂಡ್‌ಪಾಯಿಂಟ್ HTTPS
ಸಂಪನ್ಮೂಲದ ಮೂಲ URL ಆಗಿರಬೇಕು; project URL ಅಥವಾ ಈಗಾಗಲೇ ಇದರಿಂದ ಕೊನೆಗೊಳ್ಳುವ URL ಆಗಿರಬಾರದು `/openai/v1/`.
ರಹಸ್ಯಸೂಚನೆಗಳನ್ನು ಎಂದಿಗೂ ಮೂಲ ಕೋಡ್‌ನಲ್ಲಿ ಇರಿಸದೆ, ನಿಮ್ಮ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಅಥವಾ ಅನುಮೋದಿತ ರಹಸ್ಯ ನಿರ್ವಹಣಾ ವ್ಯವಸ್ಥೆಯಲ್ಲಿ ಹೊಂದಿಸಿ
ನಿಯಂತ್ರಣ. ಉದಾಹರಣೆಗೆ:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

ಇದರಿಂದ ಪಾವತಿಸುವ ನಿರ್ಗಮನ ಸಕ್ರಿಯವಾಗುತ್ತದೆ. ಕ್ಲೈಂಟ್
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
ಅನ್ನು ನಿಮ್ಮ deployment ಹೆಸರಿನೊಂದಿಗೆ, ಅಸಮಕಾಲಿಕ ಕರೆಗಳೊಂದಿಗೆ, ಸ್ವಯಂಚಾಲಿತ ನಿರ್ಗಮನ ಮರುಪ್ರಯತ್ನಗಳಿಲ್ಲದೆ,
ಮತ್ತು ಮಿತಿಗೊಳಿಸಿದ ಸಾಧನ ಲೂಪ್‌ನೊಂದಿಗೆ ಕರೆಯುತ್ತದೆ. ಇದು MCP Sampling ಅಥವಾ ಬಳಕೆಯಿಂದ ಹಿಂತೆಗೆದ GitHub Models
ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಬಳಸುವುದಿಲ್ಲ. ಕಾಣೆಯಾದ ರಹಸ್ಯಸೂಚನೆಗಳು
ಅಥವಾ ಲಭ್ಯವಿಲ್ಲದ deployments ಗಳ ಬದಲಿಗೆ ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡಿದ ಮಾದರಿಯನ್ನು ಬಳಸದೆ, ಪೂರೈಕೆದಾರರ ದೋಷಗಳನ್ನು ವರದಿ ಮಾಡಿ.

## ಪರಿಶೀಲಿಸಿ, ಡೀಬಗ್ ಮಾಡಿ ಮತ್ತು ಪರೀಕ್ಷಿಸಿ

ಬಳಸಿ [ಹಂಚಿಕೊಂಡ Inspector ಸೂಚನೆಗಳು](../../inspector/README.md) ಇದನ್ನು
`browser_server.py stdio` ಅಥವಾ HTTP ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ. ಕರೆ ಮಾಡಿ `inspect_lesson_page`
ಇದನ್ನು `{}`ಇದರೊಂದಿಗೆ. Chromium ಇಲ್ಲದಿದ್ದರೆ ಸಾಧನ ದೋಷ ಕಾಣಿಸುತ್ತದೆ: ಸಿಸ್ಟಮ್ ಬ್ರೌಸರ್ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ ಎಂದು ಊಹಿಸುವ ಬದಲು, ಬ್ರೌಸರ್-ಸ್ಥಾಪನೆ
ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ.

Python breakpoints ಗಾಗಿ, VS Code ನಲ್ಲಿ ಈ ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು
Python Debugger ಮೂಲಕ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ, ಅಥವಾ ಚಲಾಯಿಸಿ:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

ಡೀಬಗ್ಗರ್ ಅನ್ನು 5678 ಪೋರ್ಟ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ ಮತ್ತು ಕ್ಲೈಂಟ್ ಅನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಸಂಪರ್ಕಿಸಿ.
ಪೂರ್ವಸಂರಚಿತ Toolkit ಡೀಬಗ್ ಪ್ರೊಫೈಲ್ ಇಲ್ಲ.

ಎಲ್ಲಾ ಪರೀಕ್ಷೆಗಳಿಗಾಗಿ, ರಚಿಸಿ [ಮಾಡ್ಯೂಲ್‌ನ ಮೂಲ ಡೈರೆಕ್ಟರಿಯ ಪರಿಶೀಲನಾ ಪರಿಸರ](../../README.md#install-and-test-the-complete-module),
ನಂತರ ಮಾಡ್ಯೂಲ್ ಡೈರೆಕ್ಟರಿಯಿಂದ ಚಲಾಯಿಸಿ:

```powershell
& $python -m pytest -q tests
```

ಇದು ನೈಜ ಬ್ರೌಸರ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ, ಆಧುನಿಕ stdio/HTTP ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು ವೈರ್
ಮೆಟಾಡೇಟಾ, ಟೈಪ್ ಮಾಡಲಾದ ಪೂರೈಕೆದಾರರ ಸಾಧನ ಸಂದೇಶಗಳು ಮತ್ತು ಅಮಾನ್ಯ ಪೂರೈಕೆದಾರ ಕರೆಗಳನ್ನು ಒಳಗೊಂಡಿದೆ. ನೇರ
Foundry ನಿರ್ಗಮನ ಮತ್ತು ದೃಶ್ಯ ಹೋಸ್ಟ್‌ಗಳಿಗೆ ಪ್ರತ್ಯೇಕ ಸಂವಾದಾತ್ಮಕ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿದೆ.

## ದೋಷನಿವಾರಣೆ

- ಬ್ರೌಸರ್ ಸಾಧನವು Chromium ಇಲ್ಲವೆಂದು ವರದಿ ಮಾಡಿದರೆ, ಚಲಾಯಿಸಿ
  `& $python -m playwright install chromium` ಅದೇ ಪರಿಸರದಲ್ಲಿ.
- HTTP ಸಂಪರ್ಕವಾಗದಿದ್ದರೆ, ಮೊದಲು ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ, URL ಮತ್ತು ಪೋರ್ಟ್ ಪರಿಶೀಲಿಸಿ,
  ಮತ್ತು ಆ ಪೋರ್ಟ್ ಬಳಸುತ್ತಿರುವ ಬೇರೆ ಯಾವುದೇ ಸರ್ವರ್ ಅನ್ನು ನಿಲ್ಲಿಸಿ.
- ಒಂದು ವೇಳೆ `server/discover` ಸಮಯ ಮೀರಿದರೆ, ಆಯ್ಕೆಮಾಡಿದ Python ಆವೃತ್ತಿ ಮತ್ತು
  ಪರಿಸರವನ್ನು ಪರಿಶೀಲಿಸಿ; ಸರ್ವರ್ ದೋಷಗಳಿವೆಯೇ ಎಂದು ನೋಡಿ. ಸಮಯ ಮೀರಿದರೆ ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಪೂರ್ಣಗೊಂಡಿಲ್ಲ ಎಂದರ್ಥ; ಅದನ್ನು ಯಶಸ್ವಿ ರನ್ ಎಂದು
  ಪರಿಗಣಿಸಬೇಡಿ ಅಥವಾ ಹಳೆಯ ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಮೌನವಾಗಿ ಬಳಸಬೇಡಿ. stdio ಇನ್ನೂ ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ಸ್ಥಳೀಯ
  ಆಯ್ಕೆಯನ್ನು ಪ್ರಯತ್ನಿಸಿ.
  [Streamable HTTP ಕ್ರಮಗಳು](#use-streamable-http) ಬದಲಾಗಿ.
- ಒಂದು ವೇಳೆ `--model` ಪರಿಸರ ಚರಗಳು ಕಾಣೆಯಾಗಿವೆ ಎಂದು ವರದಿ ಮಾಡಿದರೆ, ಮೇಲಿನಂತೆ ವಿವರಿಸಿದ ಮೂರು
  `AZURE_OPENAI_...` ಮೌಲ್ಯಗಳನ್ನು ಹೊಂದಿಸಿ. deployment ಪ್ರವೇಶ ಮತ್ತು
  ಮೂಲ ಫೈಲ್‌ಗಳಲ್ಲಿ ರಹಸ್ಯಸೂಚನೆಗಳನ್ನು ಇರಿಸದೆ, ಪೂರೈಕೆದಾರರ ದೋಷದ ವಿವರಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.

ಹಿಂತಿರುಗಿ [ಲ್ಯಾಬ್ 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
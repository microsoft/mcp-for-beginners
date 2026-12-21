# ਬ੍ਰਾਊਜ਼ਰ ਏਜੰਟ ਨਮੂਨਾ

CPython ਵਰਤੋ **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, ਅਤੇ ਵਿਕਲਪਿਕ debugpy **1.8.22**.
ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
ਸਰਵਰ ਕਿਸੇ ਬਾਹਰੀ, ਬਿਨਾਂ ਪਿੰਨ ਕੀਤੇ
MCP ਸਰਵਰ ਨੂੰ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਬਜਾਏ Playwright ਨੂੰ ਸਿੱਧੇ ਲਪੇਟਦਾ ਹੈ।

ਇਹ ਇਸ ਦਾ ਚੱਲਣਯੋਗ ਸਾਥੀ ਹੈ [ਲੈਬ 2](../README.md). ਇਹ ਇੱਕ MCP
ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਜੋ ਨਾਲ ਦਿੱਤੇ ਪੰਨੇ ਲਈ ਹੈ, ਅਤੇ ਇੱਕ ਕਲਾਇੰਟ ਜੋ ਇਸਦੇ ਇਕੱਲੇ ਸਿਰਫ਼-ਪੜ੍ਹਨ-ਯੋਗ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ।
ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ Python 3.13.17 ਇੰਸਟਾਲ ਕਰੋ।

## ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਚਲਾਓ

PowerShell ਵਿੱਚ ਇਸ ਡਾਇਰੈਕਟਰੀ ਤੋਂ:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

ਪਹਿਲਾਂ ਤੋਂ ਚੁਣਿਆ ਗਿਆ, ਬਿਨਾਂ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਵਾਲਾ ਵਿਕਲਪ stdio ਵਰਤਦਾ ਹੈ। ਇਹ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਸਰਵਰ ਦੀ ਖੋਜ ਕਰਦਾ ਹੈ,
ਪ੍ਰੋਟੋਕੋਲ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ `2026-07-28`ਅਤੇ ਸਿਰਲੇਖ ਸਮੇਤ ਪੰਨੇ ਦਾ ਸਾਰ ਦਿੰਦਾ ਹੈ
`MCP browser lesson` ਅਤੇ ਤਿੰਨ ਸਿਰਲੇਖ। Chromium ਨੈਵੀਗੇਟ ਕਰਦਾ ਹੈ
`https://lesson.invalid/`ਪਰ Playwright ਉਸ ਬੇਨਤੀ ਨੂੰ ਇੱਥੋਂ ਪੂਰਾ ਕਰਦਾ ਹੈ
`lesson.html`; ਬਾਕੀ ਹਰ ਨੈੱਟਵਰਕ ਬੇਨਤੀ ਰੱਦ ਕਰ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ।

uv ਲਈ, ਸੈੱਟ ਕਰੋ `UV_PROJECT_ENVIRONMENT` ਛੋਟੇ, ਇਸ ਕੰਮ ਲਈ ਸਮਰਪਿਤ ਪਾਥ 'ਤੇ
`$env:TEMP\mcp10-browser-uv` ਸਿੰਕ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ। ਇਹ ਕਮਾਂਡਾਂ ਚਲਾਓ:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

ਵੇਖੋ
[ਮੋਡੀਊਲ ਦੇ ਸੈੱਟਅੱਪ ਅਤੇ ਪਲੇਟਫਾਰਮ ਬਾਰੇ ਨੋਟਸ](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP ਵਰਤੋ

ਇੱਕ ਟਰਮੀਨਲ ਵਿੱਚ, ਇਸ ਨਮੂਨਾ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਵਾਪਸ ਜਾਓ ਅਤੇ ਸੈੱਟ ਕਰੋ `$python` ਉਸ
ਇੰਟਰਪ੍ਰੀਟਰ 'ਤੇ ਜੋ ਤੁਹਾਡੇ ਬਣਾਏ ਵਾਤਾਵਰਣ ਲਈ ਹੈ। pip ਲਈ:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv ਲਈ, ਪ੍ਰੋਜੈਕਟ ਵਾਤਾਵਰਣ ਨੂੰ ਉਸੇ ਪਾਥ 'ਤੇ ਸੈੱਟ ਕਰੋ ਜੋ ਤੁਸੀਂ ਇਸ ਲਈ ਵਰਤਿਆ ਸੀ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ:

```powershell
& $python .\browser_server.py http
```

ਦੂਜੇ ਟਰਮੀਨਲ ਵਿੱਚ, ਇਸ ਨਮੂਨਾ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਵਾਪਸ ਜਾਓ ਅਤੇ ਸੈੱਟ ਕਰੋ `$python` ਉਸ
ਇੰਟਰਪ੍ਰੀਟਰ 'ਤੇ ਜੋ ਤੁਹਾਡੇ ਬਣਾਏ ਵਾਤਾਵਰਣ ਲਈ ਹੈ। pip ਲਈ:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv ਲਈ, ਪ੍ਰੋਜੈਕਟ ਵਾਤਾਵਰਣ ਨੂੰ ਉਸੇ ਪਾਥ 'ਤੇ ਸੈੱਟ ਕਰੋ ਜੋ ਤੁਸੀਂ ਇਸ ਲਈ ਵਰਤਿਆ ਸੀ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

ਫਿਰ ਕਿਸੇ ਵੀ ਵਾਤਾਵਰਣ ਨਾਲ ਕਲਾਇੰਟ ਸ਼ੁਰੂ ਕਰੋ:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` listener ਅਤੇ Host/Origin ਦੀ ਮਨਜ਼ੂਰ-ਸੂਚੀ ਨੂੰ ਇਕੱਠੇ ਬਦਲਦਾ ਹੈ।
ਕਲਾਇੰਟ ਦਾ URL ਵੀ ਅੱਪਡੇਟ ਕਰੋ। ਸਰਵਰ ਸਿਰਫ਼ loopback ਨਾਲ ਬੱਝਦਾ ਹੈ; ਇਸ ਬਿਨਾਂ ਪ੍ਰਮਾਣੀਕਰਨ ਵਾਲੇ
ਸਿੱਖਿਆਤਮਕ ਸਰਵਰ ਨੂੰ ਜਨਤਕ ਤੌਰ 'ਤੇ ਉਪਲਬਧ ਨਾ ਕਰੋ। ਕੰਮ ਮੁਕਣ 'ਤੇ Ctrl+C ਨਾਲ ਇਸਨੂੰ ਰੋਕੋ।

## ਵਿਕਲਪਿਕ Microsoft Foundry ਇਨਫਰੈਂਸ

ਟੂਲ-ਸਮਰੱਥ ਮੌਜੂਦਾ deployment ਵਰਤੋ। endpoint HTTPS
resource base URL ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, project URL ਨਹੀਂ ਜਾਂ ਅਜਿਹਾ URL ਨਹੀਂ ਜੋ ਪਹਿਲਾਂ ਹੀ `/openai/v1/`.
ਪ੍ਰਮਾਣ-ਪੱਤਰ ਆਪਣੇ ਟਰਮੀਨਲ ਜਾਂ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਸੀਕ੍ਰੇਟ ਮੈਨੇਜਰ ਵਿੱਚ ਸੈੱਟ ਕਰੋ, ਸਰੋਤ
ਕੋਡ ਵਿੱਚ ਕਦੇ ਨਹੀਂ। ਉਦਾਹਰਨ ਲਈ:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

ਇਸ ਨਾਲ ਭੁਗਤਾਨਯੋਗ ਇਨਫਰੈਂਸ ਚਾਲੂ ਹੁੰਦਾ ਹੈ। ਕਲਾਇੰਟ ਕਾਲ ਕਰਦਾ ਹੈ
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
ਤੁਹਾਡੇ deployment ਨਾਮ ਨਾਲ, ਅਸਿੰਕ੍ਰੋਨਸ ਕਾਲਾਂ, ਇਨਫਰੈਂਸ ਦੀਆਂ ਆਟੋਮੈਟਿਕ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ਾਂ ਤੋਂ ਬਿਨਾਂ,
ਅਤੇ ਸੀਮਿਤ tool loop ਨਾਲ। ਇਹ MCP Sampling ਜਾਂ ਬੰਦ ਕੀਤੇ GitHub Models
endpoint ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰਦਾ। ਗੁੰਮ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਜਾਂ ਅਣਉਪਲਬਧ deployments ਦੀ ਥਾਂ
ਹਾਰਡਕੋਡ ਕੀਤਾ ਮਾਡਲ ਰੱਖਣ ਦੀ ਬਜਾਏ provider ਦੀਆਂ ਗਲਤੀਆਂ ਦੱਸੋ।

## ਜਾਂਚੋ, ਡੀਬੱਗ ਕਰੋ ਅਤੇ ਟੈਸਟ ਕਰੋ

ਵਰਤੋ [ਸਾਂਝੀਆਂ Inspector ਹਦਾਇਤਾਂ](../../inspector/README.md) ਨਾਲ
`browser_server.py stdio` ਜਾਂ HTTP endpoint। ਕਾਲ ਕਰੋ `inspect_lesson_page`
ਨਾਲ `{}`. Chromium ਨਾ ਹੋਣ 'ਤੇ tool error ਆਉਂਦੀ ਹੈ: browser-install ਕਮਾਂਡ ਚਲਾਓ
ਇਹ ਮੰਨਣ ਦੀ ਬਜਾਏ ਕਿ ਸਿਸਟਮ ਬ੍ਰਾਊਜ਼ਰ ਅਨੁਕੂਲ ਹੈ।

Python breakpoints ਲਈ, VS Code ਵਿੱਚ ਇਹ virtual environment ਚੁਣੋ ਅਤੇ
Python Debugger ਰਾਹੀਂ ਸਕ੍ਰਿਪਟ ਚਲਾਓ, ਜਾਂ ਇਹ ਚਲਾਓ:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

ਡੀਬੱਗਰ ਨੂੰ port 5678 ਨਾਲ ਜੋੜੋ ਅਤੇ ਕਲਾਇੰਟ ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਕਨੈਕਟ ਕਰੋ।
ਕੋਈ ਪਹਿਲਾਂ ਤੋਂ ਸੰਰਚਿਤ Toolkit debug profile ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ।

ਸਾਰੇ ਟੈਸਟਾਂ ਲਈ, ਬਣਾਓ [ਮੋਡੀਊਲ-ਰੂਟ ਪ੍ਰਮਾਣਿਕਤਾ ਵਾਤਾਵਰਣ](../../README.md#install-and-test-the-complete-module),
ਫਿਰ ਮੋਡੀਊਲ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਚਲਾਓ:

```powershell
& $python -m pytest -q tests
```

ਇਸ ਵਿੱਚ ਅਸਲ ਬ੍ਰਾਊਜ਼ਰ ਐਗਜ਼ੀਕਿਊਸ਼ਨ, ਆਧੁਨਿਕ stdio/HTTP ਖੋਜ ਅਤੇ ਵਾਇਰ
ਮੈਟਾਡੇਟਾ, ਟਾਈਪ ਕੀਤੇ provider tool ਸੁਨੇਹੇ ਅਤੇ ਅਵੈਧ provider ਕਾਲਾਂ ਸ਼ਾਮਲ ਹਨ। ਲਾਈਵ
Foundry ਇਨਫਰੈਂਸ ਅਤੇ ਵਿਜ਼ੂਅਲ ਹੋਸਟਾਂ ਲਈ ਵੱਖਰੀ ਇੰਟਰਐਕਟਿਵ ਜਾਂਚ ਲੋੜੀਂਦੀ ਹੈ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

- ਜੇ ਬ੍ਰਾਊਜ਼ਰ ਟੂਲ ਦੱਸੇ ਕਿ Chromium ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਤਾਂ ਚਲਾਓ
  `& $python -m playwright install chromium` ਉਸੇ ਵਾਤਾਵਰਣ ਵਿੱਚ।
- ਜੇ HTTP ਕਨੈਕਟ ਨਾ ਹੋਵੇ, ਤਾਂ ਪਹਿਲਾਂ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ, URL ਅਤੇ ਪੋਰਟ ਜਾਂਚੋ,
  ਅਤੇ ਉਸ ਪੋਰਟ ਦੀ ਵਰਤੋਂ ਕਰ ਰਹੇ ਕਿਸੇ ਹੋਰ ਸਰਵਰ ਨੂੰ ਰੋਕੋ।
- ਜੇ `server/discover` ਦਾ ਸਮਾਂ ਮੁੱਕ ਜਾਵੇ, ਤਾਂ ਚੁਣਿਆ Python ਸੰਸਕਰਣ ਅਤੇ
  ਵਾਤਾਵਰਣ ਜਾਂਚੋ ਅਤੇ ਸਰਵਰ ਦੀਆਂ ਗਲਤੀਆਂ ਵੇਖੋ। ਸਮਾਂ ਮੁੱਕਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਖੋਜ ਪੂਰੀ
  ਨਹੀਂ ਹੋਈ; ਇਸਨੂੰ ਸਫਲ ਰਨ ਨਾ ਸਮਝੋ ਅਤੇ ਚੁੱਪਚਾਪ ਪੁਰਾਣਾ
  ਪ੍ਰੋਟੋਕੋਲ ਨਾ ਵਰਤੋ। ਜੇ stdio ਫਿਰ ਵੀ ਉਪਲਬਧ ਨਾ ਹੋਵੇ, ਤਾਂ ਸਥਾਨਕ
  [Streamable HTTP ਕਦਮ](#use-streamable-http) ਇਸ ਦੀ ਬਜਾਏ ਅਜ਼ਮਾਓ।
- ਜੇ `--model` ਦੱਸੇ ਕਿ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਗੁੰਮ ਹਨ, ਤਾਂ ਉੱਪਰ ਦੱਸੇ ਤਿੰਨ
  `AZURE_OPENAI_...` ਮੁੱਲ ਸੈੱਟ ਕਰੋ। deployment ਦੀ ਪਹੁੰਚ ਅਤੇ
  provider ਦੀਆਂ ਗਲਤੀਆਂ ਦੇ ਵੇਰਵੇ ਜਾਂਚੋ, ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸਰੋਤ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਨਾ ਰੱਖੋ।

ਵਾਪਸ ਜਾਓ [ਲੈਬ 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 瀏覽器代理程式範例

使用 CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, 以及可選的 debugpy **1.8.22**.
本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
伺服器直接包裝 Playwright，而非啟動未固定版本的外部
MCP 伺服器。

這是 [Lab 2](../README.md)的可執行配套範例。它會啟動一個 MCP
伺服器，供隨附頁面使用，並啟動一個會呼叫其唯讀工具的用戶端。
請先安裝 Python 3.13.17，再執行以下命令。

## 安裝及執行

在 PowerShell 中，於此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

預設設定不需要憑證，並使用 stdio。它會明確探索伺服器、
顯示協定 `2026-07-28`，並傳回包含標題
`MCP browser lesson` 及三個標題的頁面摘要。Chromium 會導覽至
`https://lesson.invalid/`，但 Playwright 會從
`lesson.html`履行該要求；其他所有網絡要求都會中止。

如要使用 uv，請先將 `UV_PROJECT_ENVIRONMENT` 設為專用的短路徑
`$env:TEMP\mcp10-browser-uv` ，再同步環境。請執行以下命令：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

請參閱
[模組的設定及平台備註](../../README.md#install-and-test-the-complete-module).

## 使用 Streamable HTTP

在一個終端機中，返回此範例目錄，並將 `$python` 設為你建立的環境所用的
直譯器。如使用 pip：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

如使用 uv，請將專案環境設為與你用於 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

的相同路徑。啟動伺服器：

```powershell
& $python .\browser_server.py http
```

在第二個終端機中，返回此範例目錄，並將 `$python` 設為
你建立的環境所用的直譯器。如使用 pip：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

如使用 uv，請將專案環境設為與你用於 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

的相同路徑。然後使用任何一個環境啟動用戶端：

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` 會同時更改監聽器和 Host/Origin 允許清單。亦請更新
用戶端 URL。伺服器只會綁定至 loopback；請勿將這個未經驗證的教學伺服器公開。完成後按 Ctrl+C 停止伺服器。
完成後按 Ctrl+C 停止伺服器。

## 可選：Microsoft Foundry 推論

使用現有且支援工具的部署。端點必須是 HTTPS
資源基底 URL，而非專案 URL 或已以 `/openai/v1/`.
結尾的 URL。請在終端機或經批准的密碼管理程式中設定憑證，切勿將憑證放進原始碼
控制中。例如：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

這會啟用需要付費的推論。用戶端會呼叫
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
並使用你的部署名稱、非同步呼叫、不自動重試推論，
以及有上限的工具迴圈。它不會使用 MCP Sampling 或已停用的 GitHub Models
端點。請回報提供者錯誤，不要以硬編碼模型取代缺少的憑證
或無法使用的部署。

## 檢查、偵錯及測試

請按照 [共用的 Inspector 指示](../../inspector/README.md) ，使用
`browser_server.py stdio` 或 HTTP 端點。呼叫 `inspect_lesson_page`
並提供 `{}`。如缺少 Chromium，工具會傳回錯誤：請執行瀏覽器安裝
命令，而不要假設系統瀏覽器相容。

如要使用 Python 中斷點，請在 VS Code 中選取此虛擬環境，並
透過 Python Debugger 啟動指令碼，或執行：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

將偵錯工具附加至連接埠 5678，並另外連線用戶端。
不包含預先設定的 Toolkit 偵錯設定檔。

執行所有測試前，請建立 [模組根目錄驗證環境](../../README.md#install-and-test-the-complete-module),
，然後在模組目錄中執行：

```powershell
& $python -m pytest -q tests
```

這會涵蓋實際瀏覽器執行、現代 stdio/HTTP 探索及線上傳輸
中繼資料、具型別的提供者工具訊息，以及無效的提供者呼叫。即時
Foundry 推論及視覺主機需要另行互動驗證。

## 疑難排解

- 如果瀏覽器工具顯示缺少 Chromium，請在相同環境中執行
  `& $python -m playwright install chromium` 。
- 如果 HTTP 連線失敗，請先啟動伺服器，檢查 URL 和連接埠，
  並停止任何正在使用該連接埠的其他伺服器。
- 如果 `server/discover` 逾時，請檢查所選的 Python 版本及
  環境，並查看伺服器錯誤。逾時代表探索未能完成；請勿視之為成功執行，亦不要悄悄改用較舊的
  協定。
  如果 stdio 仍無法使用，請改試本機
  [Streamable HTTP 步驟](#use-streamable-http) 。
- 如果 `--model` 顯示缺少環境變數，請設定上述提及的三個
  `AZURE_OPENAI_...` 值。請檢查部署存取權及
  提供者錯誤詳細資料，而不要將憑證放進原始碼檔案。

返回 [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
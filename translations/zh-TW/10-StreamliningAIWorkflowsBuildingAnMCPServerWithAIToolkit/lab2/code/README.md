# 瀏覽器代理程式範例

使用 CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, 和選用的 debugpy **1.8.22**.
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
伺服器直接封裝 Playwright，而不是啟動未固定版本的外部
MCP 伺服器。

這是 [實驗 2](../README.md)的可執行配套範例。它會啟動 MCP
伺服器，提供一個打包在內的頁面，以及一個呼叫其唯一唯讀工具的用戶端。
請先安裝 Python 3.13.17，再執行下方的命令。

## 安裝並執行

在 PowerShell 中從此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

預設不需要憑證，並使用 stdio。它會明確探索伺服器、
列印協定 `2026-07-28`，並傳回包含標題
`MCP browser lesson` 和三個標題的頁面摘要。Chromium 會瀏覽
`https://lesson.invalid/`，但 Playwright 會從
`lesson.html`提供該請求；所有其他網路請求都會中止。

若使用 uv，請將 `UV_PROJECT_ENVIRONMENT` 設為專用的短路徑
`$env:TEMP\mcp10-browser-uv` 再進行同步。執行以下命令：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

請參閱
[模組的設定與平台注意事項](../../README.md#install-and-test-the-complete-module).

## 使用 Streamable HTTP

在一個終端機中，返回此範例目錄並將 `$python` 設為
你建立的環境所使用的直譯器。若使用 pip：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

若使用 uv，請將專案環境設為與你用於 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

啟動伺服器：

```powershell
& $python .\browser_server.py http
```

在第二個終端機中，返回此範例目錄並將 `$python` 設為
你建立的環境所使用的直譯器。若使用 pip：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

若使用 uv，請將專案環境設為與你用於 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

接著使用任一環境啟動用戶端：

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` 會一併變更監聽位址和 Host/Origin 允許清單。也請更新
用戶端 URL。伺服器僅綁定至迴圈位址；請勿將這個
未經驗證的教學伺服器公開到網際網路。完成後按 Ctrl+C 停止。

## 選用的 Microsoft Foundry 推論

使用現有且支援工具的部署。端點必須是 HTTPS
資源基底 URL，而非專案 URL 或已以 `/openai/v1/`.
結尾的 URL。請在終端機或核准的密鑰管理工具中設定憑證，切勿放在版本
控制中。舉例來說：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

這會選擇付費推論。用戶端會呼叫
[v1 聊天完成 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
並使用你的部署名稱、非同步呼叫、不自動重試推論，
以及有界限的工具迴圈。它不使用 MCP Sampling，也不使用已退役的 GitHub Models
端點。請回報提供者錯誤，而不要以硬編碼模型取代缺少的憑證
或無法使用的部署。

## 檢查、除錯與測試

使用 [共用的 Inspector 操作說明](../../inspector/README.md) 搭配
`browser_server.py stdio` 或 HTTP 端點。呼叫 `inspect_lesson_page`
並使用 `{}`。若缺少 Chromium，工具會回報錯誤：請執行瀏覽器安裝
命令，不要假設系統瀏覽器相容。

若要設定 Python 中斷點，請在 VS Code 中選取此虛擬環境，並
透過 Python Debugger 啟動指令碼，或執行：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

將偵錯工具附加至連接埠 5678，並另外連線用戶端。
未包含預先設定的 Toolkit 偵錯設定檔。

所有測試都請建立 [模組根目錄驗證環境](../../README.md#install-and-test-the-complete-module),
然後從模組目錄執行：

```powershell
& $python -m pytest -q tests
```

這涵蓋實際瀏覽器執行、現代 stdio/HTTP 探索與線上
中繼資料、具型別的提供者工具訊息，以及無效的提供者呼叫。即時
Foundry 推論與視覺主機需要另外進行互動式驗證。

## 疑難排解

- 如果瀏覽器工具回報缺少 Chromium，請在
  `& $python -m playwright install chromium` 相同環境中執行。
- 如果 HTTP 連線失敗，請先啟動伺服器，檢查 URL 和連接埠，
  並停止任何使用該連接埠的其他伺服器。
- 如果 `server/discover` 逾時，請檢查選取的 Python 版本及
  環境，並查看伺服器錯誤。逾時表示探索未
  完成；不要將其視為成功執行，也不要默默使用較舊的
  協定。如果 stdio 仍無法使用，請改試本機
  [Streamable HTTP 步驟](#use-streamable-http) 。
- 如果 `--model` 回報缺少環境變數，請設定上述三個
  `AZURE_OPENAI_...` 值。請檢查部署存取權，以及
  提供者錯誤詳細資料，不要將憑證放入原始程式檔。

返回 [實驗 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 瀏覽器代理程式範例

使用 CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, 及可選的 debugpy **1.8.22**.
本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
伺服器直接包裝 Playwright，而非啟動未固定版本的外部
MCP 伺服器。

這是 [Lab 2](../README.md)的可執行配套範例。它會啟動一個 MCP
伺服器，供內置頁面使用，並啟動一個呼叫其唯讀工具的用戶端。
請先安裝 Python 3.13.17，再執行以下命令。

## 安裝及執行

在 PowerShell 中，從此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

預設設定無需憑證，並使用 stdio。它會明確探索伺服器、
列印協定 `2026-07-28`，並傳回包含標題
`MCP browser lesson` 及三個標題。Chromium 會導覽至
`https://lesson.invalid/`，但 Playwright 會從
`lesson.html`回應此請求；所有其他網絡請求均會中止。

使用 uv 時，請先將 `UV_PROJECT_ENVIRONMENT` 設為專用的短路徑
`$env:TEMP\mcp10-browser-uv` 再同步。執行以下命令：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

請參閱
[模組的設定及平台備註](../../README.md#install-and-test-the-complete-module).

## 使用 Streamable HTTP

在一個終端機中，返回此範例目錄並將 `$python` 設為你建立的環境中的
解譯器。使用 pip 時：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

使用 uv 時，將專案環境設為你為 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

啟動伺服器：

```powershell
& $python .\browser_server.py http
```

在第二個終端機中，返回此範例目錄並將 `$python` 設為
你建立的環境中的解譯器。使用 pip 時：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

使用 uv 時，將專案環境設為你為 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

然後使用任一環境啟動用戶端：

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` 會同時更改接聽程式和 Host/Origin 允許清單。亦請更新
用戶端 URL。伺服器只會繫結至 loopback；請勿將這個
未經驗證的教學伺服器公開至互聯網。完成後按 Ctrl+C 停止。

## 可選的 Microsoft Foundry 推理

使用現有且支援工具的部署。端點必須是 HTTPS
資源基底 URL，不可為專案 URL，亦不可是已以 `/openai/v1/`.
請在終端機或核准的密碼管理程式中設定憑證，切勿將憑證放入原始碼
版本控制中。例如：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

這會選擇付費推理。用戶端會呼叫
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
，使用你的部署名稱、非同步呼叫、不自動重試推理，
並設有界限的工具迴圈。它不會使用 MCP Sampling 或已退役的 GitHub Models
端點。請回報供應商錯誤，而不要以硬編碼模型取代缺失的憑證
或不可用的部署。

## 檢查、除錯及測試

使用 [共用的 Inspector 指示](../../inspector/README.md) 配合
`browser_server.py stdio` 或 HTTP 端點。呼叫 `inspect_lesson_page`
並傳入 `{}`。若缺少 Chromium，工具會回報錯誤：請執行瀏覽器安裝
命令，而不要假設系統瀏覽器相容。

如要使用 Python 中斷點，請在 VS Code 中選取此虛擬環境，並
透過 Python Debugger 啟動指令碼，或執行：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

將除錯工具連接至連接埠 5678，並另外連接用戶端。
沒有預先設定的 Toolkit 除錯設定檔。

所有測試均須建立 [模組根目錄驗證環境](../../README.md#install-and-test-the-complete-module),
然後在模組目錄中執行：

```powershell
& $python -m pytest -q tests
```

這涵蓋真實瀏覽器執行、現代 stdio/HTTP 探索及線上
中繼資料、具型別的供應商工具訊息，以及無效的供應商呼叫。即時
Foundry 推理及視覺化主機須另行互動驗證。

## 疑難排解

- 如果瀏覽器工具表示缺少 Chromium，請執行
  `& $python -m playwright install chromium` 並確保在相同環境中執行。
- 如果 HTTP 無法連線，請先啟動伺服器，檢查 URL 和連接埠，
  並停止任何使用該連接埠的其他伺服器。
- 如果 `server/discover` 逾時，請檢查所選的 Python 版本及
  環境，並查看伺服器錯誤。逾時表示探索未能
  完成；不要將其視為成功執行，亦不要默默使用較舊的
  協定。如果 stdio 仍不可用，請改試本機
  [Streamable HTTP 步驟](#use-streamable-http) 。
- 如果 `--model` 回報缺少環境變數，請設定上述三個
  `AZURE_OPENAI_...` 值。請檢查部署存取權及
  供應商錯誤詳細資料，切勿將憑證放入原始碼檔案。

返回 [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
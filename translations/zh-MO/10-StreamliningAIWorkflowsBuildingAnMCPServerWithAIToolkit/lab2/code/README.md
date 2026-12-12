# 瀏覽器代理程式範例

使用 CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, 以及可選的 debugpy **1.8.22**.
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
伺服器會直接包裝 Playwright，而不是啟動未固定版本的外部
MCP 伺服器。

這是 [實驗 2](../README.md)的可執行配套。它會啟動一個 MCP
伺服器，供內置頁面使用，並啟動一個呼叫其唯讀工具的用戶端。
請先安裝 Python 3.13.17，再執行以下指令。

## 安裝及執行

在 PowerShell 中從此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

不需憑證的預設設定會使用 stdio。它會明確探索伺服器，
列印協定 `2026-07-28`，並傳回包含標題
`MCP browser lesson` 及三個標題的頁面摘要。Chromium 會導覽至
`https://lesson.invalid/`，但 Playwright 會從
`lesson.html`提供該請求；所有其他網絡請求都會中止。

使用 uv 時，請將 `UV_PROJECT_ENVIRONMENT` 設為專用的較短路徑
`$env:TEMP\mcp10-browser-uv` ，然後再同步。請執行以下指令：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

請參閱
[模組的設定及平台注意事項](../../README.md#install-and-test-the-complete-module).

## 使用 Streamable HTTP

在一個終端機中，返回此範例目錄，並將 `$python` 設為
你所建立環境的直譯器。使用 pip 時：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

使用 uv 時，請將專案環境設為與你用於 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

的相同路徑，然後啟動伺服器：

```powershell
& $python .\browser_server.py http
```

在第二個終端機中，返回此範例目錄，並將 `$python` 設為
你所建立環境的直譯器。使用 pip 時：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

使用 uv 時，請將專案環境設為與你用於 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

的相同路徑，然後使用其中一個環境啟動用戶端：

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` 會一併變更接聽位址和 Host/Origin 允許清單。亦請更新
用戶端 URL。伺服器只會繫結至迴路位址；請勿將這個未經驗證的教學伺服器公開至互聯網。完成後，請按 Ctrl+C 停止伺服器。
完成後，請按 Ctrl+C 停止伺服器。

## 可選的 Microsoft Foundry 推論

使用現有且支援工具的部署。端點必須是 HTTPS
資源基底 URL，不可是專案 URL，也不可是已以 `/openai/v1/`.
結尾的 URL。請在終端機或經批准的密碼管理工具中設定憑證，絕不可放在原始碼
控制中。例如：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

這會啟用付費推論。用戶端會呼叫
[v1 聊天完成 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
並使用你的部署名稱、非同步呼叫、不自動重試推論，以及有上限的工具迴圈。它不會使用 MCP Sampling，也不會使用已退役的 GitHub Models
端點。請回報提供者錯誤，而不要在憑證缺失或部署無法使用時改用
硬編碼的模型。
硬編碼的模型。

## 檢查、偵錯及測試

請使用 [共用的 Inspector 指示](../../inspector/README.md) ，並配合
`browser_server.py stdio` 或 HTTP 端點。呼叫 `inspect_lesson_page`
時使用 `{}`。若缺少 Chromium，工具會回報錯誤：請執行瀏覽器安裝指令，而不要假設系統瀏覽器相容。
。若缺少 Chromium，工具會回報錯誤：請執行瀏覽器安裝指令，而不要假設系統瀏覽器相容。

如要設定 Python 中斷點，請在 VS Code 中選取此虛擬環境，並
透過 Python Debugger 啟動指令碼，或執行：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

將偵錯工具連接至連接埠 5678，並另外連接用戶端。
此範例未包含預先設定的 Toolkit 偵錯設定檔。

所有測試均須先建立 [模組根目錄的驗證環境](../../README.md#install-and-test-the-complete-module),
，然後從模組目錄執行：

```powershell
& $python -m pytest -q tests
```

這涵蓋真實瀏覽器執行、現代 stdio/HTTP 探索和線路
中繼資料、具型別的提供者工具訊息，以及無效的提供者呼叫。即時
Foundry 推論及視覺主機需要另外進行互動式驗證。

## 疑難排解

- 如果瀏覽器工具提示缺少 Chromium，請執行
  `& $python -m playwright install chromium` ，並確保使用相同的環境。
- 如果 HTTP 連線失敗，請先啟動伺服器，檢查 URL 和連接埠，
  並停止任何正在使用該連接埠的其他伺服器。
- 如果 `server/discover` 逾時，請檢查所選的 Python 版本以及
  環境，並查看伺服器錯誤。逾時表示探索未能完成；不要將其視為成功執行，
  也不要悄悄改用較舊的
  協定。如果 stdio 仍無法使用，請改試本機的
  [Streamable HTTP 步驟](#use-streamable-http) 。
- 如果 `--model` 回報缺少環境變數，請設定上述三個
  `AZURE_OPENAI_...` 值。請檢查部署存取權及
  提供者錯誤詳情，而不要將憑證放入原始碼檔案。

返回 [實驗 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
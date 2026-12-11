# 使用 MCP 搜尋文件及制定學習計劃

使用官方 MCP Python SDK 搜尋文件，並制定一份
按星期編排的學習計劃。兩個命令列情境預設都會連接真正的本機
MCP 伺服器；安裝後無需憑證或網絡連線。
相同的用戶端亦支援遠端 Streamable HTTP 端點。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本解決方案支援 [文件搜尋情境](../../README.md)，這是一項
中級練習，預計需時 45–90 分鐘，不包括設定時間。請先完成
用戶端 [簡介](../../../../03-GettingStarted/02-client/README.md)
。用戶端會提出搜尋請求；本機伺服器會提供一小組精選參考資料。以下教學會連接至本機伺服器，
用戶端會連接至本機伺服器
並透過 Streamable HTTP `--server`通訊。如果不使用 `--server` (，或者使用
`--server demo`)，用戶端會啟動本機伺服器，並透過
標準輸入和輸出 (stdio) 進行通訊。

## 先決條件及安裝

請使用 Python 3.10 或更新版本。本範例已使用 Python 3.13.17 測試，並
`mcp==2.3.0`。在此目錄中執行：

```shell
python -m venv .venv
```

啟用環境：

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

無需 Azure OpenAI 模型、Azure 憑證或付費部署。

## 啟動離線伺服器

在此目錄中，於已啟用環境的終端機啟動示範，並將其繫結至 loopback：

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

練習期間讓伺服器保持執行，並在同一目錄的第二個已啟用環境終端機中執行以下用戶端命令。
完成後，按 Ctrl+C 停止伺服器。Loopback 只接受來自你電腦的連線；此示範
沒有驗證機制，亦非供正式環境使用的部署。
本示範不設驗證，並非正式環境部署。

## 情境 1：搜尋文件

執行互動式搜尋：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

輸入 `Azure Functions`, `Key Vault`，或 `MCP`；輸入 `exit` 或 `quit` 即可停止。
如要執行可重現的單一查詢：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

此 `demo_server.py` 伺服器會透過 `microsoft_docs_search` 工具，使用
`MCPServer`。該工具會搜尋一小組精選參考資料，並為
每個回應加上標籤 `OFFLINE DEMO`；它不會假裝取得即時 Learn 內容。
如果找不到相符主題，便會明確顯示「沒有符合條件的本機參考資料」。
執行單一查詢命令時，預期會取得 `MCP 2026-07-28: server discovery verified.`
及一項 `OFFLINE DEMO` 包含 Azure Functions 概覽網址的結果。

## 情境 2：產生學習計劃

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

省略引數即可互動輸入主題和時間。為限制遠端請求，學習時間
限定為 1 至 12 週。用戶端會搜尋
第一週的基礎知識、中間各週的教學，以及/最後一週的
專案檢視。一週計劃會從基礎知識開始。

輸出會按星期分節，並包含工具找到的文件內容，
包括任何來源網址。這是以搜尋為基礎、結果固定的計劃， <strong>並非</strong>
由 LLM 產生的答案，也不是經核實的認證課程大綱。不同週的結果可能重疊；離線示範刻意只提供少量參考資料。請檢視
來源，並按你的學習目標調整練習。
請檢視來源，並按你的學習目標調整練習。
執行以上命令後，請確認有 `# Study plan: Azure Functions` ，並有由
`## Week 1` 至 `## Week 4`的各節。連線前會拒絕零週的設定。

## 疑難排解

- **`No module named mcp`:** 啟用虛擬環境，然後使用相同的
  執行檔重新執行以上 `python` 安裝命令。
- **PowerShell 封鎖環境啟用:** 直接使用虛擬環境的
  直譯器執行 `-m pip` 進行安裝，以及執行以上伺服器
  和用戶端命令，並將 `python` 替換為 `.\.venv\Scripts\python.exe`.
- **沒有符合條件的本機參考資料:** 請嘗試 `Azure Functions`, `Key Vault`，或 `MCP`.
  離線示範不會搜尋任意主題。
- **遠端探索失敗:** 請檢查網址和提供者支援的修訂版本。
  只在較舊的端點上 `--legacy-server` 刻意使用；這不能
  證明端點支援目前的通訊協定。
- **找不到搜尋工具:** 請確認所選伺服器有提供
  `microsoft_docs_search`；並非所有 MCP 伺服器都提供此工具。
- **本機 stdio 探索逾時:** 在使用 Python 3.13.14 的 Windows 環境中，若使用
  `mcp==2.3.0`，預設示範在 `server/discover` 期間
  會逾時。在該 `$env:PYTHONUNBUFFERED = "1"` 環境中，於 PowerShell 設定
  後，部分 stdio 呼叫可以成功，但並非所有
  逾時都能避免。如果呼叫仍然失敗，請改用 [loopback HTTP 伺服器](#start-the-offline-server) 。
  如果呼叫仍然失敗，請改用 loopback HTTP 伺服器。其他設定可能會有不同結果。

## 新式遠端伺服器

使用 `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

選擇你自己的新式端點。以上的 [離線伺服器](#start-the-offline-server) 只是其中一個例子。請讓它
繫結至 loopback；它沒有驗證機制。

用戶端會明確使用 **MCP 2026-07-28** 。它會傳送 `server/discover`,
，驗證伺服器的 `supportedVersions`，採用該結果、列出工具，然後
呼叫 `microsoft_docs_search`。僅在 SDK 中設定日期模式，可能只會在本機為探索設定初始版本
，因此在檢查伺服器時，明確指定 `send_discover` 非常重要。
新式 `initialize` 交握程序。SDK 會提供每個請求的中繼資料
及 HTTP 路由標頭，包括 `Mcp-Method` 和 `Mcp-Name` ，供工具呼叫使用。

如果探索遭拒，程序會以非零狀態碼結束。用戶端絕不會
自動降級。系統不會假設文字內容是 JSON；只含結構化資料的
結果會序列化，而工具錯誤、空結果及不支援的非文字內容會明確報錯，
不會被當成成功的學習計劃。

## Microsoft Learn：明確使用舊版互通性

在 **2026 年 12 月 3 日**, ，對
`https://learn.microsoft.com/api/mcp` 發出的實際 SDK 請求傳回
`Method 'server/discover' is not available.` 即時搜尋和兩週計劃
只有明確使用舊版互通性並協商至 **2025-06-18**.
才成功。這並不能證明外部服務支援 MCP 2026-07-28。

在 [12 月 5 日的線路觀察記錄](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
中，現代探索錯誤仍然存在，並另有舊版交握程序的/目錄
清單。記錄再次觀察到 2025-06-18，但沒有呼叫任何工具。這些有日期的
記錄是對 12 月 3 日觀察結果的補充，並非取代它。

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

這些都是唯讀網絡呼叫。 `--legacy-server` 會將實際協商的
修訂版本輸出至 stderr，並要求明確選取端點。只有在
打算測試較舊的外部伺服器時才使用它；它不能用來認證對新式版本的支援。
提供者升級後，請移除旗標並重新執行嚴格的探索檢查。
執行這些 Learn 查詢無需 API 金鑰或 Azure 帳戶。

## 可重現的離線驗證

在存放庫根目錄安裝此範例所需套件後，執行：

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

測試會啟動實際的 `MCPServer` 實例、使用已安裝的 `Client`，並只注入文件提供者的輸出。
HTTP 測試會檢查實際經 loopback 傳送的請求，包括探索、工具清單
呼叫、版本中繼資料、/，以及沒有初始化交握程序或工作階段
`Mcp-Method`, `Mcp-Name`標頭。測試亦會涵蓋 CLI 子程序、預設的 stdio、每週內容、輸入限制及錯誤傳遞。它們不會連接雲端服務。
測試亦會涵蓋 CLI 子程序、預設的 stdio、每週內容、輸入限制及錯誤傳遞。
測試不會連接雲端服務。

離線測試不能證明 VS Code、已驗證的提供者或
第三方雲端部署支援目標修訂版本。

## 情境 3：在編輯器中查閱文件

如需原生 Copilot 設定，請參閱 `mcpServers` 中的範例
[編輯器內教學](../scenario3/README.md)。隨附的
[設定檔](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 只為兼容現有的 Local harness 而使用編輯器管理的 `servers`
格式；請勿將它用作原生
工作區根目錄的 `.mcp.json`。VS Code 會自行處理通訊協定兼容性，因此
單靠此設定並不能確認是否支援目標修訂版本。

## 資料來源

- [v2.3.0 版官方 Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [用戶端實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [工作階段探索實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP 伺服器](https://github.com/MicrosoftDocs/mcp)

## 下一步

返回 [個案研究](../../README.md#check-your-understanding) 以比較
本機與遠端搜尋，或試用選用的 [VS Code 分支版本。](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
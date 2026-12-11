# 使用 MCP 搜尋文件及制定學習計劃

使用官方 MCP Python SDK 搜尋文件並制定
逐週學習計劃。兩種命令列情境預設都會連接到真正的本機
MCP 伺服器，安裝後無須憑證或網絡存取。
同一批用戶端亦支援遠端 Streamable HTTP 端點。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此方案支援 [文件情境](../../README.md)，這是一項
中級練習，預計需時 45–90 分鐘，不包括設定。請先完成
以下 [用戶端簡介](../../../../03-GettingStarted/02-client/README.md)
。用戶端會提出搜尋請求；本機伺服器會提供一小組精選參考資料。以下操作示範如何連接本機伺服器
本機伺服器
透過 Streamable HTTP 使用 `--server`。如不使用 `--server` (或使用
`--server demo`)，用戶端會啟動本機伺服器，並透過
標準輸入和輸出 (標準輸入輸出) 進行通訊。

## 先決條件及安裝

請使用 Python 3.10 或更新版本。本範例使用 Python 3.13.17 測試，並且
`mcp==2.3.0`。請在此目錄執行：

```shell
python -m venv .venv
```

啟動環境：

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

無須使用 Azure OpenAI 模型、Azure 憑證或付費部署。

## 啟動離線伺服器

在已啟動的終端機中，於此目錄啟動繫結至 loopback 的示範：

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

練習期間請讓伺服器保持運行，並在同一目錄的另一個已啟動終端機中執行以下用戶端命令。
完成後，使用 Ctrl+C 停止伺服器。Loopback 只接受來自你電腦的連線；此示範
沒有驗證機制，亦不是正式環境部署。
此示範沒有驗證機制，亦不是正式環境部署。

## 情境 1：搜尋文件

進行互動式搜尋：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

輸入 `Azure Functions`, `Key Vault`或 `MCP`；輸入 `exit` 或 `quit` 即可停止。
如要執行可重現的單一查詢：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

此 `demo_server.py` 伺服器使用 `microsoft_docs_search` 工具，透過
`MCPServer`進行搜尋。它會搜尋一小組精選參考資料，並為
每個回應標示來源 `OFFLINE DEMO`；它不會假稱能擷取即時 Learn 內容。
如找不到相符主題，會明確顯示「沒有符合的本機參考資料」。
執行單一查詢命令時，預期會看到 `MCP 2026-07-28: server discovery verified.`
以及一項 `OFFLINE DEMO` 包含 Azure Functions 概覽網址的結果。

## 情境 2：制定學習計劃

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

省略引數即可互動式輸入主題和時長。時長
限制為 1 至 12 週，以限制遠端請求數量。用戶端會搜尋
第一週的基礎知識、中間各週的教學內容，以及專案/回顧
最後一週。為期一週的計劃會以基礎知識開始。

輸出會按週分節，並包含工具提供的文件內容，
包括任何來源網址。這是一個以搜尋為基礎、結果確定的計劃， <strong>並非</strong>
由 LLM 生成的答案，也不是經核實的認證課程大綱。不同週的結果可能重疊
；離線示範刻意只包含少量參考資料。請查看
來源，並按你的學習目標調整練習。
執行上述命令時，請確認有 `# Study plan: Azure Functions` 和以下各週的分節：
`## Week 1` 至 `## Week 4`。在連線前會拒絕零週的值。

## 疑難排解

- **`No module named mcp`:** 啟動虛擬環境，然後使用相同的
  可執行檔重新執行上述安裝命令。 `python` 可執行檔。
- **PowerShell 封鎖環境啟動:** 直接使用虛擬環境的
  直譯器，並在安裝、伺服器及上述用戶端命令中使用 `-m pip` ；請將
  替換為 `python` 。 `.\.venv\Scripts\python.exe`.
- **沒有符合的本機參考資料:** 請嘗試 `Azure Functions`, `Key Vault`或 `MCP`.
  離線示範不會搜尋任意主題。
- **遠端探索失敗:** 請檢查網址和供應商支援的修訂版本。
  只在舊版端點上刻意使用 `--legacy-server` ；這不能
  證明端點支援目前的通訊協定。
- **找不到搜尋工具:** 請確認所選伺服器提供
  `microsoft_docs_search`；並非每個 MCP 伺服器都提供該工具。
- **本機 stdio 探索逾時:** 在使用 Python 3.13.14 和
  `mcp==2.3.0`的 Windows 環境中，預設示範在 `server/discover` 時
  其中一個環境中發生逾時。設定 `$env:PYTHONUNBUFFERED = "1"` 後，該環境中的部分 stdio 呼叫得以成功，
  但並未消除所有
  逾時。如仍有呼叫失敗，請改用 [loopback HTTP 伺服器](#start-the-offline-server) 。
  如果呼叫仍然失敗，請改用 loopback HTTP 伺服器。其他配置的結果可能有所不同。

## 現代遠端伺服器

使用 `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

以下的 [離線伺服器](#start-the-offline-server) 作為一個範例。請確保它
繫結至 loopback；它沒有驗證機制。

用戶端明確使用 **MCP 2026-07-28** 。它會傳送 `server/discover`,
驗證伺服器的 `supportedVersions`，採用該結果、列出工具，然後
呼叫 `microsoft_docs_search`。SDK 的日期模式本身可在本機預設探索版本
，因此在檢查伺服器時，明確指定 `send_discover` 非常重要。
沒有現代版 `initialize` 握手。SDK 會提供每個請求的中繼資料
和 HTTP 路由標頭，包括 `Mcp-Method` 及 `Mcp-Name` 供工具呼叫使用。

如探索遭拒，程序會以非零狀態碼結束。用戶端絕不會
自動降級。文字內容不會被視為 JSON；僅含結構化資料的結果
會序列化；工具錯誤、空結果及不支援的非文字內容
會明確報錯，而不會被當成成功的學習計劃。

## Microsoft Learn：明確的舊版互通性

在 **2026 年 12 月 3 日**, 向
`https://learn.microsoft.com/api/mcp` 發出真實 SDK 請求時，結果為
`Method 'server/discover' is not available.` 即時搜尋和為期兩週的計劃
只有在明確啟用舊版互通性的情況下才成功，並協商使用 **2025-06-18**.
這並不證明外部服務支援 MCP 2026-07-28。

這些 [12 月 5 日的線上通訊觀察記錄](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
保留了現代探索錯誤，以及獨立的舊版握手/目錄
清單。記錄再次觀察到 2025-06-18，期間沒有呼叫任何工具。這些附有日期的
擷取記錄是對 12 月 3 日觀察結果的補充，而非取代。

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

這些都是唯讀網絡呼叫。 `--legacy-server` 會將實際協商的
版本輸出至 stderr，並要求明確選取端點。只有在
打算測試較舊的外部伺服器時才使用此功能，不要用來證明現代版本支援。
供應商升級後，請移除旗標並重新執行嚴格的探索檢查。
這些 Learn 查詢無須 API 金鑰或 Azure 帳戶。

## 可重現的離線驗證

在安裝此範例的需求套件後，於儲存庫根目錄執行：

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

測試會啟動實際的 `MCPServer` 執行個體，使用已安裝的 `Client`，並且
只注入文件供應商輸出。HTTP 測試會檢查實際透過 loopback 傳送的請求：探索、工具清單
呼叫、版本中繼資料、/以及是否缺少初始化握手或工作階段
`Mcp-Method`, `Mcp-Name`標頭。測試亦會涵蓋 CLI 子程序、預設的 stdio、每週內容、輸入限制及錯誤傳遞。它們不會連接雲端服務。
測試亦會涵蓋 CLI 子程序、預設的 stdio、每週內容、輸入限制及錯誤傳遞。
測試不會連接雲端服務。

離線測試無法證明 VS Code、需要驗證的供應商或
第三方雲端部署支援目標修訂版本。

## 情境 3：在編輯器內查看文件

如需原生 Copilot 設定，請參閱 `mcpServers` 中的範例
[編輯器內操作指南](../scenario3/README.md)。隨附的
[設定檔](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 使用編輯器管理的 `servers`
格式，僅為了與現有的 Local harness 相容；請勿將它用作原生
工作區根目錄的 `.mcp.json`。VS Code 會自行處理通訊協定相容性，因此
單憑設定檔並不能確認支援目標修訂版本。

## 來源

- [v2.3.0 版官方 Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [用戶端實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [工作階段探索實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP 伺服器](https://github.com/MicrosoftDocs/mcp)

## 下一步

返回 [個案研究](../../README.md#check-your-understanding) 比較
本機及遠端搜尋，或試用可選的 [VS Code 分支版本](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
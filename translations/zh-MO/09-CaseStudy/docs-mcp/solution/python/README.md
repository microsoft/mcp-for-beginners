# 使用 MCP 搜尋文件及制定學習計劃

使用官方 MCP Python SDK 搜尋文件，並制定一份
逐週學習計劃。兩種命令列情境預設都會連接至真實的本機
MCP 伺服器，安裝後無需憑證或網絡連線。
相同的用戶端亦支援遠端 Streamable HTTP 端點。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本方案支援 [文件案例](../../README.md)，這是一項
中級練習，預計需時 45–90 分鐘（不包括設定時間）。請先完成
「 [用戶端簡介](../../../../03-GettingStarted/02-client/README.md)
」。用戶端會提出搜尋要求；本機伺服器會提供一小組精選參考資料。以下操作示範會
使用 Streamable HTTP 連接至本機伺服器
，並透過 `--server`。如不使用 `--server` (或使用
`--server demo`)，用戶端會啟動本機伺服器，並透過
標準輸入和輸出 (（stdio）) 通訊。

## 先決條件及安裝

請使用 Python 3.10 或更新版本。本範例已使用 Python 3.13.17 測試，並
`mcp==2.3.0`。請在此目錄中執行：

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

在已啟用環境的終端機中，從此目錄於 loopback 位址啟動示範：

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

練習期間請讓伺服器保持運行，並在同一目錄的另一個已啟用環境終端機中執行以下用戶端命令。
完成後按 Ctrl+C 停止伺服器。Loopback 只接受來自你電腦的連線；此示範
沒有驗證機制，並非用於正式環境的部署。
此示範沒有驗證機制，並非用於正式環境的部署。

## 情境 1：搜尋文件

執行互動式搜尋：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

輸入 `Azure Functions`, `Key Vault`，或 `MCP`；輸入 `exit` 或 `quit` 即可停止。
如要重現單一查詢，請執行：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

此 `demo_server.py` 伺服器會透過 `microsoft_docs_search` 工具，使用
`MCPServer`。它會搜尋一小組精選參考資料，並為
每個回應加上標籤 `OFFLINE DEMO`；不會假裝擷取即時 Learn 內容。
如找不到相符主題，會明確顯示「找不到相符的本機參考資料」。
執行單一查詢命令時，預期會有 `MCP 2026-07-28: server discovery verified.`
，以及一項 `OFFLINE DEMO` 結果，其中包含 Azure Functions 概覽網址。

## 情境 2：制定學習計劃

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

省略引數即可互動輸入主題和時長。時長限制為 1 至 12 週，以控制遠端要求數量。用戶端會搜尋
第一週的基礎知識、中間各週的教學內容，以及
最後一週的專案/回顧。
一週計劃會以基礎知識開始。

輸出內容包括每週一個章節，以及工具提供的文件內容，
包括任何來源網址。這是一項確定性的搜尋式計劃， <strong>並非</strong>
由 LLM 生成的答案，也不是經核實的認證課綱。不同週的結果可能重疊；離線示範刻意只提供少量參考資料。請檢視
來源，並按你的學習目標調整練習。
請檢視來源，並按你的學習目標調整練習。
對於上述命令，請確認有 `# Study plan: Azure Functions` 以及從
`## Week 1` 至 `## Week 4`的章節。零週的數值會在連線前被拒絕。

## 疑難排解

- **`No module named mcp`:** 啟用虛擬環境，並使用相同的
  可執行檔重新執行上述 `python` 安裝命令。
- **PowerShell 封鎖了環境啟用:** 直接使用虛擬環境的
  直譯器，並在安裝以及上述伺服器和用戶端命令中使用 `-m pip` ，將
  替換為 `python` 。 `.\.venv\Scripts\python.exe`.
- **找不到相符的本機參考資料:** 請嘗試 `Azure Functions`, `Key Vault`，或 `MCP`.
  離線示範不會搜尋任意主題。
- **遠端探索失敗:** 請檢查網址及提供者支援的修訂版本。
  只在舊端點上 `--legacy-server` 刻意使用；這並不能
  證明端點支援目前的協定。
- **找不到搜尋工具:** 請確認所選伺服器提供
  `microsoft_docs_search`；並非所有 MCP 伺服器都有這項工具。
- **本機 stdio 探索逾時:** 在使用 Python 3.13.14 的 Windows 上，若設定為
  `mcp==2.3.0`，預設示範會在 `server/discover` 期間逾時，
  環境中。於 PowerShell 設定 `$env:PYTHONUNBUFFERED = "1"` 後，該環境中的部分 stdio 呼叫可以成功，
  但並未消除所有逾時。
  如仍有呼叫失敗，請改用 [loopback HTTP 伺服器](#start-the-offline-server) 。
  其他設定可能會有不同結果。

## 現代遠端伺服器

使用 `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

選取自己的現代端點。上述的 [離線伺服器](#start-the-offline-server) 只是其中一個例子。請確保它
綁定至 loopback；它沒有驗證機制。

用戶端明確使用 **MCP 2026-07-28** 。它會傳送 `server/discover`,
，驗證伺服器的 `supportedVersions`，採用該結果、列出工具，然後
呼叫 `microsoft_docs_search`。SDK 的日期模式本身可以在本機預先設定探索版本，因此
在檢查伺服器時， `send_discover` 這一步很重要。
現代協定沒有 `initialize` 握手。SDK 會提供每項要求的中繼資料
及 HTTP 路由標頭，包括 `Mcp-Method` 和 `Mcp-Name` （用於工具呼叫）。

如探索遭拒絕，程序會以非零結束碼結束。用戶端絕不會
自動降級。系統不會假設文字內容為 JSON；系統會序列化僅有結構化內容的
結果，並明確指出工具錯誤、空結果及不支援的非文字內容，而不會將它們視為成功的學習計劃。
系統會明確指出工具錯誤、空結果及不支援的非文字內容，而不會將它們視為成功的學習計劃。

## Microsoft Learn：明確的舊版互通性

在 **2026 年 12 月 3 日**, 對
`https://learn.microsoft.com/api/mcp` 發出的真實 SDK 要求，回應為
`Method 'server/discover' is not available.` 只有透過明確的舊版互通性協商，才能成功進行即時搜尋及制定兩週計劃，
並協商至 **2025-06-18**.
這並不能證明外部服務支援 MCP 2026-07-28。

這些 [12 月 5 日的線上觀察記錄](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
保留了現代探索錯誤，以及另一項舊版握手/目錄
清單。它們再次觀察到 2025-06-18，但沒有呼叫任何工具。這些有日期的
記錄是對 12 月 3 日觀察結果的補充，而非取代。

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

這些都是唯讀網絡呼叫。 `--legacy-server` 會將實際協商的
修訂版本列印至 stderr，並要求明確選取端點。只有在
打算測試較舊的外部伺服器時才使用它，切勿用來證明對現代版本的支援。
提供者升級後，請移除旗標並重新執行嚴格的探索檢查。
這些 Learn 查詢無需 API 金鑰或 Azure 帳戶。

## 可重現的離線驗證

在安裝此範例的需求套件後，從儲存庫根目錄執行：

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

測試會啟動實際的 `MCPServer` 執行個體，使用已安裝的 `Client`，並且只注入文件提供者輸出。
HTTP 測試會檢查透過 loopback 實際傳送的要求：探索、工具清單、
呼叫、版本中繼資料、/，以及沒有初始化握手或工作階段
`Mcp-Method`, `Mcp-Name`標頭的情況。測試亦會執行 CLI 子程序、stdio 預設值、每週內容、輸入限制及錯誤傳遞。它們不會連接雲端服務。
測試亦會執行 CLI 子程序、stdio 預設值、每週內容、輸入限制及錯誤傳遞。它們不會連接雲端服務。
它們不會連接雲端服務。

離線測試無法證明 VS Code、已驗證的提供者或
第三方雲端部署支援目標修訂版本。

## 情境 3：在編輯器中使用文件

如需原生 Copilot 設定，請參閱 `mcpServers` 中的範例
[編輯器內操作指南](../scenario3/README.md)。隨附的
[設定檔](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 使用編輯器管理的 `servers`
格式，僅為了兼容現有的 Local harness；切勿將它用作原生
工作區根目錄 `.mcp.json`。VS Code 會自行處理協定兼容性，因此
單靠此設定檔無法確認其支援目標修訂版本。

## 資料來源

- [v2.3.0 版官方 Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [用戶端實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [工作階段探索實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP 伺服器](https://github.com/MicrosoftDocs/mcp)

## 下一步

返回 [案例研究](../../README.md#check-your-understanding) 以比較
本機和遠端搜尋，或嘗試選用的 [VS Code 分支。](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
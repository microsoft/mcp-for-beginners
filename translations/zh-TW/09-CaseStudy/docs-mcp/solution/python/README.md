# 使用 MCP 搜尋文件並規劃學習計畫

使用官方 MCP Python SDK 搜尋文件並建立
逐週學習計畫。這兩種命令列情境預設都會連線至實際的本機
MCP 伺服器；安裝後不需要憑證或網路存取。
相同的用戶端也支援遠端 Streamable HTTP 端點。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此解決方案支援 [文件案例](../../README.md)，這是一項
中階練習，預估需時 45–90 分鐘，不含設定時間。請先完成
「 [用戶端簡介](../../../../03-GettingStarted/02-client/README.md)
」。用戶端會提出搜尋請求；本機伺服器則提供一小組精選參考資料。以下逐步說明使用 Streamable HTTP 連線至本機伺服器
的方式
透過 `--server`。若不使用 `--server` (，或使用
`--server demo`)，用戶端會啟動本機伺服器，並透過
標準輸入與輸出 (stdio) 進行通訊。

## 先決條件與安裝

請使用 Python 3.10 或更新版本。本範例已使用 Python 3.13.17 測試，並且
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

不需要 Azure OpenAI 模型、Azure 認證或付費部署。

## 啟動離線伺服器

在此目錄中，於已啟用環境的終端機啟動示範程式，並繫結至 loopback：

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

讓伺服器在練習期間持續執行，並在同一目錄的第二個已啟用終端機中執行以下用戶端命令。
完成後，按 Ctrl+C 停止伺服器。Loopback 僅接受來自您電腦的連線；此示範程式
沒有驗證機制，也不是正式環境部署。
」

## 情境 1：搜尋文件

執行互動式搜尋：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

輸入 `Azure Functions`, `Key Vault`，或 `MCP`；輸入 `exit` 或 `quit` 即可停止。
若要執行可重現的單一查詢：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

此 `demo_server.py` 伺服器會透過 `microsoft_docs_search` 工具，使用
`MCPServer`。此工具會搜尋一小組精選參考資料，並為
每個回應加上標籤 `OFFLINE DEMO`；它不會假裝取得即時 Learn 內容。
找不到符合條件的主題時，會明確顯示「沒有相符的本機參考資料」訊息。
執行單一查詢命令時，預期會得到 `MCP 2026-07-28: server discovery verified.`
以及一筆 `OFFLINE DEMO` 包含 Azure Functions 概觀 URL 的結果。

## 情境 2：產生學習計畫

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

省略引數即可互動輸入主題和期間。期間限制為
1 到 12 週，以限制遠端請求數量。用戶端會搜尋
第一週的基礎知識、中間各週的教學課程，以及最後一週的專案/檢視
。一週的計畫會從基礎知識開始。

輸出內容包含每週一個章節，以及工具提供的文件內容，
包括任何來源 URL。這是一份以搜尋為基礎、結果固定的計畫， <strong>不是</strong>
由 LLM 產生的答案，也不是經過驗證的認證課綱。不同週的結果可能重疊；離線示範刻意只收錄少數參考資料。請檢視
來源，並依照您的學習目標調整練習。
。
對於上述命令，請確認輸出包含 `# Study plan: Azure Functions` 以及從
`## Week 1` 到 `## Week 4`的各個章節。週數為 0 時，系統會在連線前拒絕該值。

## 疑難排解

- **`No module named mcp`:** 啟用虛擬環境，並使用相同的
  可執行檔，重新執行上述 `python` 安裝命令。
- **PowerShell 封鎖了環境啟用:** 直接使用虛擬環境的
  直譯器執行 `-m pip` 進行安裝，並執行上述伺服器
  和用戶端命令，將 `python` 替換為 `.\.venv\Scripts\python.exe`.
- **沒有相符的本機參考資料:** 請嘗試 `Azure Functions`, `Key Vault`，或 `MCP`.
  離線示範不會搜尋任意主題。
- **遠端探索失敗:** 請確認 URL 和提供者支援的修訂版本。
  請只在較舊端點上刻意使用 `--legacy-server` ；這不能
  證明目前通訊協定受到支援。
- **找不到搜尋工具:** 請確認所選伺服器提供
  `microsoft_docs_search`；並非每個 MCP 伺服器都提供該工具。
- **本機 stdio 探索逾時:** 在使用 Python 3.13.14 的 Windows 環境中，搭配
  `mcp==2.3.0`時，預設示範程式在執行 `server/discover` 期間於某個
  環境中逾時。使用 PowerShell 設定 `$env:PYTHONUNBUFFERED = "1"` 後，該環境中的部分 stdio 呼叫得以成功，
  但並未消除所有逾時情形。若呼叫仍然失敗，請改用
  「 [loopback HTTP 伺服器](#start-the-offline-server) 」。
  其他設定可能會有不同結果。

## 新式遠端伺服器

使用 `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

選取您自己的新式端點。上述 [離線伺服器](#start-the-offline-server) 就是一個範例。請讓它
繫結至 loopback；此伺服器沒有驗證機制。

用戶端會明確使用 **MCP 2026-07-28** 。它會傳送 `server/discover`,
，驗證伺服器的 `supportedVersions`，採用該結果、列出工具，然後
呼叫 `microsoft_docs_search`。僅設定 SDK 日期模式時，探索可以在本機預先初始化，
因此在檢查伺服器時，明確指定 `send_discover` 很重要。
新式 `initialize` 交握。SDK 會為每個請求提供中繼資料
及 HTTP 路由標頭，包括 `Mcp-Method` 和 `Mcp-Name` （用於工具呼叫）。

探索遭拒時，程序會以非零狀態碼結束。用戶端絕不會
自動降級。系統不會假設文字內容為 JSON；若結果僅含結構化資料，則會將其序列化；工具錯誤、空結果，以及不支援的非文字
內容都會明確報錯，而不會被當成成功的學習計畫。
。

## Microsoft Learn：明確的舊版互通性

在 **2026 年 12 月 3 日**, 發出的實際 SDK 請求中，
`https://learn.microsoft.com/api/mcp` 回傳了
`Method 'server/discover' is not available.` 即時搜尋和兩週學習計畫
只有在明確啟用舊版互通性的情況下才成功，並協商使用 **2025-06-18**.
這並不能證明外部服務支援 MCP 2026-07-28。

「 [12 月 5 日的線路觀察紀錄](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
保留了新式探索錯誤，並另外記錄舊版交握時的/目錄
清單。這些紀錄再次觀察到 2025-06-18，且未呼叫任何工具。這些標註日期的
擷取紀錄是對 12 月 3 日觀察結果的補充，而非取代。

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

這些都是唯讀網路呼叫。 `--legacy-server` 會將實際協商的修訂版本
輸出至 stderr，並要求明確選取端點。只有在您確實要測試較舊的外部伺服器時才使用，
不要用它來認證新式支援。
提供者升級後，請移除旗標並重新執行嚴格的探索檢查。
這些 Learn 查詢不需要 API 金鑰或 Azure 帳戶。

## 可重現的離線驗證

在存放庫根目錄安裝本範例的需求套件後，執行：

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

這些測試會啟動實際的 `MCPServer` 執行個體、使用已安裝的 `Client`，並且
只注入文件提供者的輸出。HTTP 測試會檢查透過 loopback 實際傳送的請求：探索、工具清單、
呼叫、版本中繼資料、/，以及未使用初始化交握或工作階段
`Mcp-Method`, `Mcp-Name`標頭的情況。測試也涵蓋 CLI 子程序、預設的 stdio、每週內容、輸入限制和錯誤傳遞。這些測試不會連線至雲端服務。
。
。

離線測試無法證明 VS Code、需要驗證的提供者或
第三方雲端部署支援目標修訂版本。

## 情境 3：在編輯器中檢視文件

如需原生 Copilot 設定，請參閱 `mcpServers` 範例，位於
[編輯器內操作指南](../scenario3/README.md)。隨附的
[設定檔](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 僅為了與現有的 Local harness 相容而使用編輯器管理的 `servers`
格式；請勿將其用作原生的
工作區根目錄 `.mcp.json`。VS Code 會自行處理通訊協定相容性，因此
僅憑設定檔無法確認是否支援目標修訂版本。

## 來源

- [v2.3.0 版官方 Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [用戶端實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [工作階段探索實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP 伺服器](https://github.com/MicrosoftDocs/mcp)

## 接下來

返回 [案例研究](../../README.md#check-your-understanding) 以比較
本機與遠端搜尋，或試試選用的 [VS Code 分支](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
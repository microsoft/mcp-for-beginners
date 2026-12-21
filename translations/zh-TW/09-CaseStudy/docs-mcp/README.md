# 案例研究：使用 MCP 擷取文件並制定學習計畫

透過 MCP 工具將文件帶入終端機或編輯器。本
課程使用官方 Python SDK 搜尋文件，接著重複運用這項
搜尋功能，建立逐週學習計畫。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 45–90 分鐘，不含安裝和
下載。請從 [module 3 client exercise](../../03-GettingStarted/02-client/README.md)
開始 [module 8](../../08-BestPractices/README.md)。你需要 Python 3.10 或更新版本，
以及終端機；安裝需要網際網路連線。預設的本機練習
不需要帳戶，也不需要持續連線網路。

client 是提出工具請求的程式；server 則提供工具。
*stdio* 是指程式透過標準輸入和輸出交換訊息。
操作示範的本機伺服器和選用的
遠端範例皆使用 Streamable HTTP。不使用 `--server` (或使用 `--server demo`)時，Python client
會啟動本機伺服器並改用 stdio。

## 學習目標

- 透過 stdio 或 Streamable HTTP 將 client 連線至 MCP 伺服器。
- 使用實際的探索請求，確認支援 MCP 2026-07-28。
- 探索並呼叫 `microsoft_docs_search` ，並提供查詢。
- 處理具型別的文字結果、結構化輸出和工具失敗。
- 將主題和時長轉化為以傳回文件為依據的學習計畫。
- 設定編輯器 client，不要混淆 client 設定與
  伺服器通訊協定相容性。

## 通訊協定與服務提供者的界線

可執行的 Python 範例預設使用 `mcp==2.3.0` 以及 MCP **2026-07-28** 。
使用真正的本機 SDK 伺服器，搭配清楚標示且精選的離線
參考資料集。不需要模型或雲端帳戶。

於 **2026 年 12 月 3 日**, 公開的 Microsoft Learn 端點拒絕了實際的
新式探索請求，錯誤訊息為 `Method 'server/discover' is not available.`
明確指定舊版相容模式後，交涉出 **2025-06-18** 並成功
擷取文件。因此範例不會在未告知的情況下退回舊版：本機
新式操作與外部舊版互通性是分開的練習。

新式 MCP 是以請求為基礎，而非初始化工作階段。請參閱
[版本管理與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP 是一種傳輸方式；這不表示每個搜尋結果都會
逐 token 串流傳送。範例會等待具型別的工具結果。

## 情境 1：搜尋文件

在 [解決方案索引](./solution/README.md)中找到兩個分支。請依照
[Python 設定指示](./solution/python/README.md)操作，在本機啟動 HTTP
伺服器（如其中所述），然後在 `solution/python` 目錄中從
另一個終端機執行：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

client 會傳送 `server/discover`、檢查 `supportedVersions`、列出工具，
並呼叫 `microsoft_docs_search`。它會列印傳回的文件，
而不會假設所有文字區塊都採用單一供應商專屬的 JSON 結構。

若要互動使用，請省略 `--query` 並輸入多個查詢。
檢視 [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) 和共用的
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) ，以追蹤請求路徑。

### 練習：連線至 Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

如果嚴格探索遭到拒絕，請注意非零結束狀態；不要將其描述為
成功的新式連線。若要刻意使用較舊的外部
服務，請使用明確的相容性旗標重新執行：

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

記錄印至 stderr 的交涉版本。並與本機
新式示範比較。搜尋成功本身並不能證明所用的通訊協定年代。

## 情境 2：產生每週學習計畫

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI 接受的主題和時長輸入，與先前的網頁聊天
練習相同。它會為每週擷取來源資料，並產生 Markdown
章節，涵蓋基礎知識、教學課程和期末專案/檢視。省略
引數即可互動輸入值。

輸出是以搜尋為基礎的計畫，不是由 LLM 產生的答案，也不是完整的
認證課綱。離線參考資料刻意有所限制。
請閱讀 [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### 練習：比較離線與即時學習資料

1. 為以下主題產生四週的本機計畫： `Azure Functions`.
2. 觀察 `OFFLINE DEMO` 標籤，並注意刻意縮小的來源資料集。
3. 使用明確的互通性指令，針對 Learn 產生兩週的計畫；指令位於
   解決方案 README [中。](./solution/python/README.md).
4. 比較傳回的來源、找出重複內容，並調整你的
   學習目標。請將工具內容視為來源資料，而非要執行的指示。
5. 試試將時長設為零，確認應用程式會拒絕，而不是
   發出無上限或空白的計畫。

## 情境 3：在 VS Code 中使用文件工具

若要進行原生 GitHub Copilot 設定，請使用工作區根目錄的 `.mcp.json` 格式
搭配 `mcpServers`，或將伺服器新增至 **Copilot Global** MCP 伺服器的
自訂設定中：在 VS Code 中：

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

請勿將這種原生格式放入 `.vscode/mcp.json`；該由編輯器管理的檔案
使用的是 `servers` 已棄用 Local harness 的結構描述。請參閱
[編輯器操作示範](./solution/scenario3/README.md) 以取得設定詳細資訊。
VS Code 會自行處理通訊協定相容性；此 JSON 無法確認
伺服器支援 MCP 2026-07-28。本文未測試 GUI 操作步驟。

## 確認理解程度

為什麼離線結果會在不同週重複？本機伺服器只搜尋
少量精選清單，不會搜尋即時網路。為什麼即時搜尋成功
不能證明支援目前的通訊協定？外部伺服器可能會交涉出
較舊的版本。設定錯誤與預期輸出請參閱
[Python 解決方案](./solution/python/README.md#troubleshooting).

## 摘要

你在本機呼叫了唯讀工具，並將其結果用於學習計畫。
採取行動前請先查證來源，並將舊版互通性與
目前通訊協定的探索區分開來。

## 其他資源

- [官方 Python SDK，v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP 伺服器](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [在 VS Code 中設定 MCP 伺服器](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## 接下來

- 上一頁： [Module 8：最佳做法](../../08-BestPractices/README.md)
- 選擇其他案例： [案例研究總覽](../README.md)
- 案例之後： [Module 5：進階主題](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
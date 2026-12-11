# 案例研究：透過 MCP 擷取文件並制定學習計劃

透過 MCP 工具，將文件引入終端機或編輯器。本
課程會使用官方 Python SDK 搜尋文件，然後重用該
搜尋功能，制定逐週學習計劃。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 45–90 分鐘，不包括安裝及
下載。請先完成 [模組 3 用戶端練習](../../03-GettingStarted/02-client/README.md)
及 [模組 8](../../08-BestPractices/README.md)。你需要 Python 3.10 或更新版本
及終端機；安裝需要連線至互聯網。預設的本機練習
無需帳戶或持續的網絡連線。

用戶端是要求使用工具的程式；伺服器則提供該工具。
*stdio* 即程式透過標準輸入和輸出交換訊息。
示範會在本機伺服器和可選的
遠端範例。若不加上 `--server` (或加上 `--server demo`)，Python 用戶端
會啟動本機伺服器，並改用 stdio。

## 學習目標

- 透過 stdio 或 Streamable HTTP 將用戶端連接至 MCP 伺服器。
- 透過實際的探索請求，確認支援 MCP 2026-07-28。
- 探索並呼叫 `microsoft_docs_search` 並附上查詢。
- 處理具型別的文字結果、結構化輸出及工具失敗。
- 將主題和時長轉化為以傳回的文件為依據的學習計劃。
- 設定編輯器用戶端，但不要混淆用戶端設定與
  伺服器協定相容性。

## 協定與供應者界線

可執行的 Python 範例預設使用 `mcp==2.3.0` 及 MCP **2026-07-28** 作為預設設定。
它們使用真實的本機 SDK 伺服器，並附有清楚標示、經整理的離線
參考資料集。無需模型或雲端帳戶。

於 **2026 年 12 月 3 日**, 公開的 Microsoft Learn 端點拒絕了實際的
現代探索請求，並回應 `Method 'server/discover' is not available.`
明確指定的舊版相容性執行，交涉使用 **2025-06-18** 並成功
擷取文件。因此範例絕不會靜默降級：本機
現代模式操作與外部舊版互通是兩個獨立練習。

現代 MCP 以請求為基礎，並非初始化工作階段。請參閱
[版本管理與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP 是傳輸方式；這不代表每個搜尋結果都會
逐個 token 串流傳送。範例會等待具型別的工具結果。

## 情境 1：搜尋文件

在 [解決方案索引](./solution/README.md)中找出兩個分支。請依照
[Python 設定指示](./solution/python/README.md)，啟動本機 HTTP
伺服器（如其中所述），然後在另一個 `solution/python` 目錄中
的另一個終端機執行：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

用戶端會傳送 `server/discover`，檢查 `supportedVersions`，列出工具，
並呼叫 `microsoft_docs_search`。它會印出傳回的文件，而
不會假設所有文字區塊都採用某種供應商專屬的 JSON 結構。

如需互動使用，請省略 `--query` 並輸入多個查詢。
檢視 [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) 及共用的
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) 以追蹤請求路徑。

### 練習：連接至 Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

如果嚴格探索遭拒，請留意非零結束狀態；不要將其描述為
成功的現代連線。若要刻意使用較舊的外部
服務，請使用明確的相容性旗標重新執行：

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

記錄 stderr 印出的交涉版本。將其與本機
現代示範比較。搜尋成功本身並不能確定使用的是哪個協定年代。

## 情境 2：產生每週學習計劃

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI 接受的主題和時長輸入，與先前的網頁聊天
練習相同。它會為每週擷取來源資料，並產生 Markdown
章節，涵蓋基礎知識、教學及最終專案/檢討。省略
參數即可互動輸入數值。

輸出是以搜尋為基礎的計劃，而非由 LLM 產生的答案或完整的
認證課程大綱。離線參考資料刻意設得有限。
請閱讀 [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### 練習：比較離線與即時學習資料

1. 為 `Azure Functions`.
2. 產生為期四週的本機計劃。留意 `OFFLINE DEMO` 標籤及刻意設得很少的來源集。
3. 使用明確的互通
   命令，為 Learn 產生為期兩週的計劃，該命令位於 [solution README](./solution/python/README.md).
4. 比較傳回的來源，找出重複內容，並調整你的
   學習目標。將工具內容視為來源資料，而非要執行的指示。
5. 試用零時長，確認應用程式會拒絕，而非
   發出無上限或空白的計劃。

## 情境 3：在 VS Code 使用文件工具

如要以原生方式設定 GitHub Copilot，請使用工作區根目錄的 `.mcp.json` 格式
並配合 `mcpServers`，或將伺服器新增至 **Copilot Global** （由 MCP 伺服器提供）
在 VS Code 中的自訂項目：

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
使用已棄用的 Local harness 所採用的 `servers` 結構描述。請參閱
[編輯器操作指南](./solution/scenario3/README.md) 以了解設定詳情。
VS Code 會自行處理協定相容性；此 JSON 並不能確認
伺服器支援 MCP 2026-07-28。此處未測試 GUI 步驟。

## 檢查你的理解

為甚麼離線結果會在不同週重複？本機伺服器只會搜尋
小型的整理清單；不會搜尋即時網絡。為甚麼即時
搜尋成功不能證明支援目前的協定？外部伺服器可能會交涉使用
較舊版本。設定錯誤及預期輸出，請參閱
[Python 解決方案](./solution/python/README.md#troubleshooting).

## 摘要

你在本機呼叫了唯讀工具，並在學習計劃中使用其結果。
採取行動前先核實來源，並將舊版互通與
目前協定的探索區分開來。

## 其他資源

- [官方 Python SDK，v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP 伺服器](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [在 VS Code 設定 MCP 伺服器](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## 下一步

- 上一頁： [模組 8：最佳實踐](../../08-BestPractices/README.md)
- 選擇其他案例： [案例研究總覽](../README.md)
- 完成案例後： [模組 5：進階主題](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
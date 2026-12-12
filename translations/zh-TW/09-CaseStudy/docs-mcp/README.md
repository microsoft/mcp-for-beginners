# 案例研究：使用 MCP 進行文件檢索與學習計畫

透過 MCP 工具，將文件帶入終端機或編輯器。本
課程使用官方 Python SDK 搜尋文件，接著重複使用這項
搜尋功能，制定逐週學習計畫。

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 45–90 分鐘，不含安裝和
下載。請先完成 [模組 3 用戶端練習](../../03-GettingStarted/02-client/README.md)
以及 [模組 8](../../08-BestPractices/README.md)。您需要 Python 3.10 或更新版本
和終端機；安裝需要網際網路連線。預設的本機練習
不需要帳戶，也不需要持續連線至網路。

用戶端是提出工具請求的程式；伺服器則提供工具。
*stdio* 表示程式透過標準輸入和標準輸出交換訊息。
操作指南中的本機伺服器和選用的
遠端範例都使用 Streamable HTTP。若不使用 `--server` (或使用 `--server demo`)，Python 用戶端
會改為啟動本機伺服器並使用 stdio。

## 學習目標

- 透過 stdio 或 Streamable HTTP 將用戶端連線至 MCP 伺服器。
- 透過實際的探索請求，確認支援 MCP 2026-07-28。
- 探索並呼叫 `microsoft_docs_search` 並提供查詢。
- 處理具型別的文字結果、結構化輸出和工具失敗。
- 將主題和時間長度轉化為以檢索到的文件為依據的學習計畫。
- 設定編輯器用戶端，同時避免混淆用戶端設定與
  伺服器通訊協定相容性。

## 通訊協定與服務提供者的界線

可執行的 Python 範例使用 `mcp==2.3.0` 以及 MCP **2026-07-28** 2026-07-28，作為預設設定。
這些範例使用真正的本機 SDK 伺服器，並搭配明確標示且經過整理的離線
參考資料集。不需要模型或雲端帳戶。

在 **2026 年 12 月 3 日**, ，Microsoft Learn 公開端點拒絕了一項實際的
現代探索請求，並回傳 `Method 'server/discover' is not available.`
明確指定的舊版相容性執行則成功交涉出 **2025-06-18** 並成功
擷取文件。因此，範例絕不會在未明示的情況下降級：本機的
現代操作與外部舊版互通性是分開的練習。

現代 MCP 是以請求為基礎，而非初始化工作階段。請參閱
[版本管理與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP 是一種傳輸方式；這不代表每筆搜尋結果都會
逐一以 token 串流傳送。範例會等待具型別的工具結果。

## 情境 1：搜尋文件

在 [解決方案索引](./solution/README.md)中找到兩個分支。請依照
[Python 設定說明](./solution/python/README.md)，啟動其中所述的本機 HTTP
伺服器，接著在另一個終端機中，從 `solution/python` 目錄執行：
另一個終端機：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

用戶端會傳送 `server/discover`、檢查 `supportedVersions`、列出工具，
並呼叫 `microsoft_docs_search`。它會印出檢索到的文件，而
不是假設所有文字區塊都有單一廠商專用的 JSON 結構。

如要互動使用，請省略 `--query` 並輸入多個查詢。
檢視 [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) 以及共用的
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) ，追蹤請求路徑。

### 練習：連線至 Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

如果嚴格探索遭到拒絕，請注意非零結束碼；不要將它描述
為成功的現代連線。若要刻意使用較舊的外部
服務，請加上明確的相容性旗標重新執行：

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

記錄印到 stderr 的交涉版本。並將它與本機
現代示範比較。搜尋成功本身並不能證明使用的是哪個通訊協定時代。

## 情境 2：產生每週學習計畫

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI 接受的主題與時間長度輸入，和先前網頁聊天
練習相同。它會為每週擷取來源資料，並產生 Markdown
章節，涵蓋基礎知識、教學課程和期末專案/複習。省略
引數即可互動輸入值。

這是以搜尋結果為依據的計畫，不是由 LLM 產生的答案，也不是完整的
認證課綱。離線參考資料刻意有所限制。
請閱讀 [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### 練習：比較離線與即時學習資料

1. 產生一份為期四週的本機學習計畫，主題為 `Azure Functions`.
2. 留意 `OFFLINE DEMO` 標籤，以及刻意精簡的來源集。
3. 使用
   中的明確互通性 [解決方案 README](./solution/python/README.md).
4. 比較檢索到的來源、找出重複內容，並調整你的
   學習目標。請將工具內容視為來源資料，而非要執行的指令。
5. 試試看將時間長度設為零，確認應用程式會拒絕，而不是
   產生沒有上限或空白的計畫。

## 情境 3：在 VS Code 中使用文件工具

如要使用原生 GitHub Copilot 設定，請採用工作區根目錄的 `.mcp.json` 格式
搭配 `mcpServers`，或將伺服器新增至 **Copilot 全域** 設定，並透過 VS Code 中 MCP 伺服器的
自訂項目進行設定：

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

請勿將此原生格式放入 `.vscode/mcp.json`；該由編輯器管理的檔案
使用的是已棄用 Local harness 的 `servers` 結構描述。設定詳細資訊請參閱
[編輯器操作指南](./solution/scenario3/README.md) 。
VS Code 會自行處理通訊協定相容性；這份 JSON 無法確認
伺服器是否支援 MCP 2026-07-28。此處尚未測試 GUI 操作步驟。

## 確認你的理解

為什麼離線結果會在各週重複？本機伺服器搜尋的是
少量經過整理的清單；它不會搜尋即時網頁。為什麼即時搜尋成功
不能證明目前的通訊協定支援情況？外部伺服器可能會交涉出
較舊的版本。設定錯誤和預期輸出，請參閱
[Python 解決方案](./solution/python/README.md#troubleshooting).

## 摘要

你在本機呼叫了唯讀工具，並將其結果用於學習計畫。
採取行動前請先確認來源，並將舊版互通性與
目前通訊協定的探索區分開來。

## 其他資源

- [官方 Python SDK，v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP 伺服器](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [在 VS Code 中設定 MCP 伺服器](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## 接下來

- 上一個： [模組 8：最佳實務](../../08-BestPractices/README.md)
- 選擇其他案例： [案例研究總覽](../README.md)
- 完成案例後： [模組 5：進階主題](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
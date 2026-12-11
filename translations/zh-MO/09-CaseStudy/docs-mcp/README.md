# 案例研究：使用 MCP 檢索文件及制定學習計劃

透過 MCP 工具，將文件帶入終端機或編輯器。本
課程使用官方 Python SDK 搜尋文件，然後重用該
搜尋功能，制定逐週學習計劃。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 45–90 分鐘，不包括安裝及
下載。請先完成 [第 3 模組客戶端練習](../../03-GettingStarted/02-client/README.md)
及 [第 8 模組](../../08-BestPractices/README.md)。你需要 Python 3.10 或更新版本
以及終端機；安裝需要互聯網連線。預設的本機練習
不需要帳戶，也不需要持續的網絡連線。

客戶端是提出工具請求的程式；伺服器則提供工具。
*stdio* 表示程式透過標準輸入和輸出交換訊息。
操作示範會對本機伺服器及可選的
遠端範例使用 Streamable HTTP。不使用 `--server` (或使用 `--server demo`)，Python 客戶端都會
啟動本機伺服器，並改用 stdio。

## 學習目標

- 透過 stdio 或 Streamable HTTP 將客戶端連接至 MCP 伺服器。
- 透過實際的探索請求，驗證對 MCP 2026-07-28 的支援。
- 探索並呼叫 `microsoft_docs_search` ，並提供查詢。
- 處理具類型的文字結果、結構化輸出及工具失敗。
- 將主題和時長轉化為以檢索到的文件為依據的學習計劃。
- 設定編輯器客戶端時，不要將客戶端設定與
  伺服器協定相容性混淆。

## 協定與供應方界線

可執行的 Python 範例預設使用 `mcp==2.3.0` 及 MCP **2026-07-28** 。
範例使用真正的本機 SDK 伺服器，並採用清楚標示、經整理的離線
參考資料集。不需要模型或雲端帳戶。

於 **2026 年 12 月 3 日**, ，公開的 Microsoft Learn 端點拒絕了一個實際的
現代探索請求 `Method 'server/discover' is not available.`
。明確指定舊版相容模式後，協商出 **2025-06-18** 並成功
擷取文件。因此，範例絕不會在不作提示的情況下降級：本機
現代模式操作與外部舊版互通性是兩項不同的練習。

現代 MCP 是以請求為基礎，而非初始化工作階段。請參閱
[版本管理與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP 是一種傳輸方式；這不代表每項搜尋結果都會以
逐個 token 的方式串流。範例會等候具類型的工具結果。

## 情境 1：搜尋文件

在 [解決方案索引](./solution/README.md)中找出兩個分支。請按照
[Python 設定指示](./solution/python/README.md)，啟動本機 HTTP
伺服器，然後在另一個終端機中，於 `solution/python` 所述的目錄執行：
：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

客戶端會傳送 `server/discover`、檢查 `supportedVersions`、列出工具，
並呼叫 `microsoft_docs_search`。它會列印傳回的文件，而
不會假設所有文字區塊都具有某個供應商專屬的 JSON 結構。

如要互動使用，請省略 `--query` 並輸入多個查詢。
檢視 [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) 及共用的
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) ，以追蹤請求路徑。

### 練習：連接至 Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

如果嚴格探索遭拒，請留意非零結束狀態；不要將其描述
為成功的現代連線。如要刻意使用較舊的外部
服務，請使用明確的相容性旗標重新執行：

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

記錄輸出至 stderr 的協商版本。將其與本機
現代示範作比較。搜尋成功本身並不能證明所用的協定年代。

## 情境 2：制定每週學習計劃

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI 接受與先前網頁聊天
練習相同的主題及時長輸入。它會為每週檢索來源資料，並產生 Markdown
章節，涵蓋基礎知識、教學課程及最終專案/檢視。省略
參數即可互動輸入值。

輸出是以搜尋為基礎的計劃，並非由 LLM 生成的答案，也不是完整的
認證課程大綱。離線參考資料刻意有所限制。
請閱讀 [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### 練習：比較離線與即時學習資料

1. 為 `Azure Functions`.
2. 產生為期四週的本機計劃 `OFFLINE DEMO` ，並留意標籤及刻意精簡的來源集。
3. 使用 Learn 的明確互通性
   指令，產生為期兩週的計劃；該指令位於 [解決方案 README](./solution/python/README.md).
4. 中。比較傳回的來源，找出重複內容，並調整你的
   學習目標。請將工具內容視為來源資料，而非要執行的指示。
5. 試用零時長，並確認應用程式會拒絕，而非
   發出沒有上限或空白的計劃。

## 情境 3：在 VS Code 中使用文件工具

如要原生設定 GitHub Copilot，請使用工作區根目錄的 `.mcp.json` 格式
，並加入 `mcpServers`；或將伺服器加入 **Copilot Global** 的 MCP 伺服器
自訂設定中：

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

不要將此原生格式放進 `.vscode/mcp.json`；該由編輯器管理的檔案
使用已棄用的 Local harness `servers` 結構描述。請參閱
[編輯器操作指南](./solution/scenario3/README.md) 了解設定詳情。
VS Code 會自行處理協定相容性；這個 JSON 並不能確認
伺服器支援 MCP 2026-07-28。此處未有測試 GUI 操作步驟。

## 理解程度檢查

為甚麼離線結果會在不同週重複？本機伺服器會搜尋一個
小型的整理清單；不會搜尋即時網絡。為甚麼即時
搜尋成功不能證明目前協定支援？外部伺服器可能會協商
較舊版本。如需設定錯誤及預期輸出，請參閱
[Python 解決方案](./solution/python/README.md#troubleshooting).

## 摘要

你已在本機呼叫唯讀工具，並將其結果用於學習計劃。
採取行動前請先核實來源，並將舊版互通性與
目前協定的探索區分開來。

## 其他資源

- [Official Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [在 VS Code 設定 MCP 伺服器](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## 下一步

- 上一項： [第 8 模組：最佳實踐](../../08-BestPractices/README.md)
- 選擇另一個案例： [案例研究概覽](../README.md)
- 完成案例後： [第 5 模組：進階主題](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 個案研究：使用 MCP 擷取文件及制定學習計劃

透過 MCP 工具，將文件帶到終端機或編輯器中。本
課程使用官方 Python SDK 搜尋文件，然後重用這項
搜尋功能，制定逐週學習計劃。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 45–90 分鐘，不包括安裝及
下載。請先完成 [模組 3 客戶端練習](../../03-GettingStarted/02-client/README.md)
及 [模組 8](../../08-BestPractices/README.md)。你需要 Python 3.10 或以上版本
及終端機；安裝需要互聯網連線。預設的本機練習
毋須帳戶，亦毋須持續連接網絡。

客戶端是提出工具請求的程式；伺服器則提供工具。
*stdio* 表示程式透過標準輸入及輸出交換訊息。
本指南的本機伺服器及可選的
遠端範例均使用 Streamable HTTP。不使用 `--server` (或使用 `--server demo`)，Python 客戶端都會
啟動本機伺服器，並改用 stdio。

## 學習目標

- 透過 stdio 或 Streamable HTTP 將客戶端連接至 MCP 伺服器。
- 透過實際的探索請求，確認支援 MCP 2026-07-28。
- 探索並呼叫 `microsoft_docs_search` ，並提供查詢。
- 處理具類型的文字結果、結構化輸出及工具錯誤。
- 將主題及時長轉化為以所傳回文件為依據的學習計劃。
- 設定編輯器客戶端時，不要混淆客戶端設定與
  伺服器通訊協定相容性。

## 通訊協定與服務提供者的界線

可執行的 Python 範例預設使用 `mcp==2.3.0` 及 MCP **2026-07-28** 。
範例會使用真正的本機 SDK 伺服器，並附有清楚標示、經整理的離線
參考資料集。毋須模型或雲端帳戶。

在 **2026 年 12 月 3 日**, ，Microsoft Learn 公開端點拒絕了一項實際的
現代探索請求，並回傳 `Method 'server/discover' is not available.`
明確指定的舊版相容性執行則協商使用 **2025-06-18** 並成功
擷取文件。因此，範例絕不會在未有提示的情況下降級：本機
現代操作與外部舊版互通是兩項不同的練習。

現代 MCP 以請求為基礎，並非初始化工作階段。請參閱
[版本控制與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP 是一種傳輸方式；這不代表每個搜尋結果
都會以逐個 token 的方式串流傳送。範例會等待具類型的工具結果。

## 情境 1：搜尋文件

在 [解決方案索引](./solution/README.md)中找出兩個分支。按照
[Python 設定指引](./solution/python/README.md)啟動本機 HTTP
伺服器，然後在另一個終端機中，從 `solution/python` 目錄執行：
：

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

客戶端會傳送 `server/discover`、檢查 `supportedVersions`、列出工具，
並呼叫 `microsoft_docs_search`。它會列印傳回的文件，
而非假設所有文字區塊都採用同一種供應商專屬的 JSON 結構。

如要互動使用，請省略 `--query` 並輸入多個查詢。
檢視 [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) 及共用的
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) ，以了解請求路徑。

### 練習：連接至 Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

如果嚴格探索遭拒，請留意非零結束狀態；不要將之描述為
成功的現代連線。如要刻意使用較舊的外部服務，請使用明確的相容性旗標
重新執行：

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

記錄列印到 stderr 的協商版本，並與本機的
現代示範比較。搜尋成功本身並不足以證明使用的是哪個通訊協定時期。

## 情境 2：制定每週學習計劃

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI 接受的主題及時長輸入，與先前網頁聊天
練習相同。它會為每週擷取來源資料，並以 Markdown 格式產生
基礎知識、教學及最終專題/回顧等部分。省略
參數即可互動輸入數值。

輸出是以搜尋結果為基礎的計劃，並非由 LLM 生成的答案，也不是完整的
認證課程大綱。離線參考資料刻意限制在較小範圍。
請閱讀 [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### 練習：比較離線與即時學習資料

1. 為 `Azure Functions`.
2. 制定四週本機計劃，並留意 `OFFLINE DEMO` 標籤及刻意縮小的來源集。
3. 使用
   中的明確互通指令，制定一份以 Learn 為資料來源的兩週計劃。 [解決方案 README](./solution/python/README.md).
4. 比較傳回的來源，找出重複內容，並調整你的
   學習目標。請將工具內容視為來源資料，而非要執行的指令。
5. 試用零時長，確認應用程式會拒絕，而不是
   產生沒有上限或內容為空的計劃。

## 情境 3：在 VS Code 中使用文件工具

如要原生設定 GitHub Copilot，請使用工作區根目錄的 `.mcp.json` 格式
，並加入 `mcpServers`；或將伺服器加入 **Copilot 全域** 設定，位置是 VS Code 中 MCP 伺服器的
自訂設定：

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

不要將這種原生格式放進 `.vscode/mcp.json`；該編輯器管理的檔案
使用已棄用的 Local harness 的 `servers` 結構描述。設定詳情請參閱
[編輯器操作指南](./solution/scenario3/README.md) 。
VS Code 會處理自己的通訊協定相容性；這份 JSON 並不能確認
伺服器支援 MCP 2026-07-28。此處未有測試圖形介面的操作步驟。

## 理解檢查

為甚麼離線結果會在不同週重複？本機伺服器只會搜尋
少量經整理的清單，不會搜尋即時網絡。為甚麼即時搜尋成功並不能證明
目前的通訊協定支援？外部伺服器可能會協商使用
較舊版本。如要查看設定錯誤及預期輸出，請參閱
[Python 解決方案](./solution/python/README.md#troubleshooting).

## 摘要

你在本機呼叫了唯讀工具，並在學習計劃中使用其結果。
採取行動前請核實來源，並將舊版互通與
目前通訊協定的探索分開處理。

## 其他資源

- [官方 Python SDK，v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP 伺服器](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [在 VS Code 中設定 MCP 伺服器](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## 下一步

- 上一項： [模組 8：最佳實踐](../../08-BestPractices/README.md)
- 選擇另一個個案： [個案研究總覽](../README.md)
- 完成個案後： [模組 5：進階主題](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 工具開發

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
所有工具都位於 [標準伺服器](../../../../11-MCPServerHandsOnLabs/solution/server.py)；不要拼湊
部分程式碼片段來建立第二個應用程式。
預留 45–90 分鐘，不包括設定時間。請完成
[伺服器實作](../05-MCP-Server/README.md) 並安裝
[測試所需套件](../solution/README.md#run-without-external-services).

## 學習目標

- 使用經驗證的參數設計工具。
- 實作可抵禦 SQL 注入的資料庫存取。
- 提供實用的結構描述檢視功能。
- 建立自訂銷售分析。
- 明確呈現錯誤，並在無法取得資料時降級處理，而非捏造資料。
- 限制工具的工作量並量度效能。

## 選擇範圍精簡的合約

| 工具 | 必要的業務參數 | 結果 |
| --- | --- | --- |
| `health` | `store_id` | 資料庫就緒狀態 |
| `schema` | `store_id` | 可見的零售資料表/欄位中繼資料 |
| `sales_summary` | `start`, `end`; `store_id` 由 MRTR 提供或選取 | 銷售額最高的 50 項產品彙總 |
| `search_products` | `store_id`, `query`；可選的有限 `limit`, `mode` | 語義或混合式產品匹配 |
| `recommend_products` | `store_id`，正數 `product_id`；可選的有限 `limit` | 相似且獲授權的產品，不包括種子產品 |

日期表示一個左閉右開區間 `[start, end)` ，最長為 366 日。搜尋
文字長度為 1 至 1000 個字元；結果數量上限為 1 至 50。儲存區識別碼的格式
受到限制，但 <strong>主體的允許清單</strong>, 才會授予存取權。

唯讀工具註解有助主機作出決定，但不會強制執行
權限。授權、唯讀交易、僅限 SELECT 的權限、RLS
及參數化才會強制執行。

## 以具名查詢取代任意 SQL

應用程式透過明確的
操作支援結構描述探索及銷售額分析。模型無法提交 SQL、選擇連線
角色、直接設定 RLS 上下文，或提供任意識別碼。

請參閱 `SALES_SQL` 及 `SEARCH_SQL` 中的 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
儲存區 ID、日期、向量、文字及數量上限均以繫結值傳入。關鍵字封鎖清單
或「僅限 SELECT」的字串檢查並非 SQL 剖析器，也不是安全防線。

如要新增報告，請指定其業務參數、編寫固定查詢、
限制其租戶聯結範圍，並在註冊工具前測試授權及 SQL 繫結
。如果識別碼必須可變，請將一個小型明確列舉對應至固定 SQL
片段；佔位符可繫結值，而不能繫結 SQL 語法。

## 遵循 MRTR 流程

呼叫 `sales_summary` 並提供日期，但不提供儲存區：

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

這是工具呼叫參數物件，並非完整的原始 JSON-RPC 封套。
SDK 會加入目前的請求中繼資料。

伺服器會傳回 `input_required` ，其中有一個 `inputRequests.store` 項目，其
方法為 `elicitation/create` ，而其 `params.requestedSchema` 是物件
結構描述。相容的用戶端會收集所選項目，然後以相同工具和
參數重試，並附上 `inputResponses`。如果 `requestState` 有回傳不透明值，請原樣
保留。

處理常式會在 Python 中使用 `ctx.input_responses` 及 `types.ElicitResult` ，
而非猜測線上格式的 camelCase 屬性。它會檢查接受/、拒絕/或取消，
驗證所選值，並在查詢前重新授權。在提問回合或取消時，不會進行任何資料庫
操作。

目前的流程毋須應用程式延續控制代碼：日期仍然是
明確的，而儲存區答案並非存取憑證。不要將重播或
非預期的輸入回應視為授權。如果之後的練習加入
須經批准的工作，請將批准/狀態繫結至已驗證的呼叫者及
確切操作；這個儲存區選擇範例並不代表已批准副作用。

## 傳回事實及實用的失敗資訊

報告會使用 `CallToolResult` 及人類可讀的內容，並
`structured_content`。其他工具會傳回字典，由 SDK 封裝成
目前的結果。儲存區存取被拒、範圍無效、缺少嵌入向量或相依項目
失敗，都應回報為錯誤，絕不可偽裝成成功但結果為空。

嵌入服務失敗時，搜尋不會靜默地改為傳回關鍵字結果。
請明確呈現失敗，讓主機可以向使用者解釋、在明確且有上限的
政策下重試，或選擇其他工具。不要向模型洩露供應商回應或
資料庫連線詳細資料。

## 練習

在 `solution`中執行 MRTR 及驗證測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

比較缺少儲存區、取消儲存區及未獲授權儲存區的呼叫。
[測試原始碼](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py)。確認
在只獲授權存取西雅圖的主體下選取 Redmond 時，不會觸及
儲存庫或供應商。

使用現有的產品庫存欄位，設計一份範圍受限的庫存報告。
新增報告前，先說明授權及輸出合約。請在實際資料上量度
查詢效能，不要把小型離線測試的用時當作負載
測試結果。

檢查你是否理解：透過 MRTR 請求儲存區只會提供輸入，
而非權限。伺服器必須先授權所選儲存區，然後才可存取
儲存庫或供應商。

## 你學到的內容

優質工具會提供業務操作，而非原始權限。
[上一頁：伺服器實作](../05-MCP-Server/README.md) |
[下一頁：語義搜尋](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
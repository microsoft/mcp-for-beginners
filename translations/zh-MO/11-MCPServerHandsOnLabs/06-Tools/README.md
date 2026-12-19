# 工具開發

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
所有工具均位於 [標準伺服器](../../../../11-MCPServerHandsOnLabs/solution/server.py)中；不要拼湊
零散片段來組成第二個應用程式。
預留 45–90 分鐘，不包括設定時間。完成
[伺服器實作](../05-MCP-Server/README.md) 並安裝
[測試需求套件](../solution/README.md#run-without-external-services).

## 學習目標

- 設計具備已驗證參數的工具。
- 實作可抵禦 SQL 注入的資料庫存取。
- 提供實用的結構描述檢視功能。
- 建立自訂銷售分析。
- 明確呈現錯誤，並在無法取得資料時妥善處理，而非捏造資料。
- 限制工具的工作量並量度效能。

## 選擇精簡的合約

| 工具 | 必要的業務參數 | 結果 |
| --- | --- | --- |
| `health` | `store_id` | 資料庫就緒狀態 |
| `schema` | `store_id` | 可檢視的零售資料表/欄位中繼資料 |
| `sales_summary` | `start`, `end`; `store_id` 由 MRTR 提供或選取 | 產品收入總額排名前 50 |
| `search_products` | `store_id`, `query`；可選的有界 `limit`, `mode` | 語意或混合式產品匹配結果 |
| `recommend_products` | `store_id`，且數量為正數 `product_id`；可選的有界 `limit` | 相似且獲授權的產品，不包括種子產品 |

日期表示一個左閉右開的區間 `[start, end)` ，最長為 366 天。搜尋
文字長度為 1 至 1000 個字元；結果數量限制為 1 至 50。儲存位置識別碼的格式
有所限制，但 <strong>主體的允許清單</strong>, 而非該格式，才會授予存取權。

唯讀工具註釋有助主機作出決策，但不會強制執行
權限。真正起作用的是授權、唯讀交易、僅限 SELECT 的授權、RLS
及參數化。

## 以具名查詢取代任意 SQL

應用程式透過明確的操作支援結構描述探索及收入分析。
模型不能提交 SQL、選擇連線
角色、直接設定 RLS 上下文，或提供任意識別碼。

請檢視 `SALES_SQL` 及 `SEARCH_SQL` ，位置在 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
儲存位置 ID、日期、向量、文字及限制均以繫結值傳入。關鍵字封鎖清單
或「SELECT-only」字串檢查並非 SQL 剖析器，也不是安全邊界。

如要新增報告，請指定其業務參數、撰寫固定查詢、
限定其租戶連接範圍，並在註冊工具前測試授權及 SQL 繫結。
如識別碼必須有所不同，請將小型的明確列舉值對應至固定 SQL
片段；佔位符繫結的是值，而非 SQL 語法。

## 遵循 MRTR 流程

呼叫 `sales_summary` 並提供日期，但不提供儲存位置：

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

這是工具呼叫的參數物件，並非完整的原始 JSON-RPC 封套。
SDK 會加入目前的請求中繼資料。

伺服器會傳回 `input_required` 一個帶有 `inputRequests.store` 項目，而該項目的
方法為 `elicitation/create` ，而其 `params.requestedSchema` 則是物件
結構描述。相容的用戶端會收集選項，然後以相同的工具及參數
重試，並附上 `inputResponses`。原樣回傳不透明的 `requestState` ，前提是
SDK 有傳回該值。

處理常式在 Python 中會使用 `ctx.input_responses` 及 `types.ElicitResult` ，
而非猜測線路格式的 camelCase 屬性。它會檢查接受、/拒絕/及取消，
驗證所選值，並在查詢前重新授權。在提問回合或取消時，不會執行任何資料庫
操作。

目前的流程不需要應用程式續接控制代碼：日期仍是
明確提供的，而儲存位置的答案並非權限憑證。不要把重播或
未經請求的輸入回應視為授權。如日後的練習加入
需要核准的操作，請將核准/狀態繫結至已驗證的呼叫者及
確切操作；此儲存位置選取範例並不代表已核准副作用。

## 傳回事實及實用錯誤

報告使用 `CallToolResult` 包含易讀內容的
`structured_content`。其他工具會傳回字典，由 SDK 封裝成
目前的結果。存取被拒的儲存位置、無效的日期範圍、缺少嵌入向量或相依項目
故障均屬錯誤，絕不可當作成功的空結果處理。

嵌入服務故障時，搜尋不會靜默地改為傳回關鍵字結果。
請讓故障清楚可見，以便主機向用戶解釋、按照明確的
有界政策重試，或選擇其他工具。不要向模型洩露供應商回應或
資料庫連線詳細資料。

## 練習

在 `solution`執行 MRTR 及驗證測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

比較缺少儲存位置、取消儲存位置及未獲授權的儲存位置呼叫，並檢視
[測試原始碼](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py)。確認
僅允許西雅圖的主體選取雷德蒙德時，既不會存取
儲存庫，也不會呼叫供應商。

使用現有的產品庫存欄位，設計一份有界的庫存報告。
新增報告前，先說明授權及輸出合約。請以
真實資料量度查詢效能，不要把小型離線測試的計時結果當作負載
測試結果。

檢查你是否理解：透過 MRTR 請求儲存位置只會提供輸入，
不代表獲得權限。伺服器必須先授權所選的儲存位置，才可存取
儲存庫或供應商。

## 所學內容

優質工具會提供業務操作，而非原始權限。
[上一頁：伺服器實作](../05-MCP-Server/README.md) |
[下一頁：語意搜尋](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
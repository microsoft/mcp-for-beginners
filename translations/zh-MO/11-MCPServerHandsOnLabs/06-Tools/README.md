# 工具開發

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
所有工具均位於 [標準伺服器](../../../../11-MCPServerHandsOnLabs/solution/server.py)；不要把
零散程式碼片段拼湊成另一個應用程式。
預留 45 至 90 分鐘，不包括設定時間。完成
[伺服器實作](../05-MCP-Server/README.md) 並安裝
[測試需求套件](../solution/README.md#run-without-external-services).

## 學習目標

- 設計具有已驗證參數的工具。
- 實作可防止 SQL 注入的資料庫存取。
- 提供實用的結構描述檢視功能。
- 建立自訂銷售分析。
- 明確呈現錯誤，並在無法取得資料時停止，而非捏造資料。
- 限制工具的工作量並量度效能。

## 選擇精簡的介面合約

| 工具 | 必要的業務參數 | 結果 |
| --- | --- | --- |
| `health` | `store_id` | 資料庫就緒狀態 |
| `schema` | `store_id` | 可見的零售資料表/欄位中繼資料 |
| `sales_summary` | `start`, `end`; `store_id` 由 MRTR 提供或選取 | 按產品收入彙總的前 50 項 |
| `search_products` | `store_id`, `query`；可選的有限 `limit`, `mode` | 語意或混合式產品配對 |
| `recommend_products` | `store_id`，僅限正數 `product_id`；可選的有限 `limit` | 相似的已授權產品，不包括種子產品 |

日期表示半開區間 `[start, end)` 最長為 366 日。搜尋
文字長度為 1 至 1000 個字元；結果數量限制為 1 至 50。商店識別碼具有
有限的格式，但 <strong>主體的允許清單</strong>, 才是授予存取權的依據，而非識別碼格式。

唯讀工具註解有助主機作出決定，但不會強制執行
權限。真正執行這些限制的是授權、唯讀交易、僅限 SELECT 的授權、RLS，
以及參數化。

## 以具名查詢取代任意 SQL

此應用程式透過明確的
操作支援結構描述探索和收入分析。模型不能提交 SQL、選擇連線
角色、直接設定 RLS 內容，或提供任意識別碼。

請參閱 `SALES_SQL` 和 `SEARCH_SQL` 中的 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
商店 ID、日期、向量、文字和數量限制均以繫結值傳入。關鍵字封鎖清單
或「僅限 SELECT」字串檢查並非 SQL 解析器，也不是安全邊界。

如要新增報表，請指定其業務參數、編寫固定查詢、
限制其租戶聯結範圍，並在註冊工具前測試授權和 SQL 繫結。
如果識別碼必須變動，請將小型明確列舉值對應至固定 SQL
片段；佔位符可繫結值，不能繫結 SQL 語法。

## 遵循 MRTR 流程

呼叫 `sales_summary` 並提供日期，但不提供商店：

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

伺服器會傳回 `input_required` 其中包含一個 `inputRequests.store` 項目，而該項目的
方法為 `elicitation/create` ，其 `params.requestedSchema` 則為物件
結構描述。相容的用戶端會收集選項，然後以相同工具和參數
重新呼叫，並附上 `inputResponses`。若 SDK 傳回不透明 `requestState` 值，請原樣回傳
。

處理常式在 Python 中使用 `ctx.input_responses` 和 `types.ElicitResult` ，
而非猜測線上格式的 camelCase 屬性。它會檢查使用者是/還是/取消，
驗證所選值，並在查詢前重新授權。在提問回合或取消時，不會進行任何資料庫
操作。

目前的流程不需要應用程式延續控制代碼：日期仍是
明確提供，而商店答覆並非權限憑證。不要將重播或
未經請求的輸入回應視為授權。如果後續練習加入
須經核准的操作，請將核准/狀態繫結至已驗證的呼叫者及
確切操作；此商店選取範例並不代表已核准副作用。

## 傳回事實和有用的錯誤資訊

報表會使用 `CallToolResult` 以及具有人類可讀內容的
`structured_content`。其他工具會傳回字典，SDK 會將其包裝在
目前的結果中。商店存取遭拒、範圍無效、缺少嵌入向量或相依項目
失敗都應回報錯誤，絕不可成功地以空結果代替。

如果嵌入服務失敗，搜尋不會暗中改為傳回關鍵字搜尋結果。
應讓錯誤清楚可見，讓主機可以解釋、在明確的有限
政策下重試，或改用其他工具。不要向模型洩露供應商回應或
資料庫連線詳細資料。

## 練習

在 `solution`中執行 MRTR 和驗證測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

比較缺少商店、取消商店和未獲授權商店的呼叫，並查看
[測試來源](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py)。確認
僅有西雅圖權限的主體選取雷德蒙德時，既不會存取
儲存庫，也不會呼叫供應商。

使用現有的產品庫存欄位，設計一份範圍受限的庫存報表。
新增報表前，先說明授權和輸出合約。請以真實資料量度
查詢效能，不要把小型離線測試的耗時當作負載
測試結果。

檢查你是否理解：透過 MRTR 要求選取商店只是提供輸入，
並不代表已獲授權。伺服器必須先授權所選商店，才能存取
儲存庫或供應商。

## 學習所得

優質工具會提供業務操作，而非原始權限。
[上一頁：伺服器實作](../05-MCP-Server/README.md) |
[下一頁：語意搜尋](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
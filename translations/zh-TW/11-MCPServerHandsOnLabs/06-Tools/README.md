# 工具開發

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
所有工具都位於 [標準伺服器](../../../../11-MCPServerHandsOnLabs/solution/server.py)；不要從零散片段組裝
另一個應用程式。
預留 45–90 分鐘，不含設定時間。請完成
[伺服器實作](../05-MCP-Server/README.md) 並安裝
[測試需求套件](../solution/README.md#run-without-external-services).

## 學習目標

- 設計具有驗證參數的工具。
- 實作可防止 SQL 注入的資料庫存取。
- 提供實用的結構描述自省功能。
- 建立自訂銷售分析。
- 明確呈現錯誤，並在無法取得資料時降級處理，不得捏造資料。
- 限制工具的工作量並衡量效能。

## 選擇範圍明確的介面契約

| 工具 | 必要的業務參數 | 結果 |
| --- | --- | --- |
| `health` | `store_id` | 資料庫就緒狀態 |
| `schema` | `store_id` | 可見的零售資料表/欄位中繼資料 |
| `sales_summary` | `start`, `end`; `store_id` 由 MRTR 提供或選取 | 前 50 名產品的營收彙總 |
| `search_products` | `store_id`, `query`；可選的有限範圍 `limit`, `mode` | 語意或混合式產品比對 |
| `recommend_products` | `store_id`，且為正數 `product_id`；可選的有限範圍 `limit` | 相似且已授權的產品，不包含種子產品 |

日期表示一個左閉右開區間 `[start, end)` 最多 366 天。搜尋
文字長度為 1–1000 個字元；結果筆數限制為 1–50。店面識別碼有
格式限制，但 <strong>主體的允許清單</strong>, 才是授予存取權的依據，而非該格式。

唯讀工具註記可協助主機做出決策，但不會強制執行
權限。授權、唯讀交易、僅限 SELECT 的權限授予、RLS
和參數化才會強制執行。

## 以具名查詢取代任意 SQL

此應用程式透過明確的
操作支援結構描述探索與營收分析。模型無法提交 SQL、選擇連線
角色、直接設定 RLS 內容，或提供任意識別碼。

請查看 `SALES_SQL` 和 `SEARCH_SQL` 中的 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
店面 ID、日期、向量、文字和限制值都會以繫結值傳入。關鍵字封鎖清單
或「僅限 SELECT」字串檢查，都不是 SQL 剖析器，也不是安全界線。

若要新增報表，請指定其業務參數、撰寫固定查詢、
限定其租戶聯結範圍，並在註冊工具前測試授權和 SQL 繫結。
若識別碼必須變動，請將小型明確列舉值對應至固定 SQL
片段；佔位符只能繫結值，不能繫結 SQL 語法。

## 遵循 MRTR 流程

呼叫 `sales_summary` 並提供日期，但不提供店面：

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

這是工具呼叫參數物件，不是完整的原始 JSON-RPC 封套。
SDK 會加入目前的請求中繼資料。

伺服器會傳回 `input_required` 其中包含一個 `inputRequests.store` 項目，其
方法為 `elicitation/create` 且其 `params.requestedSchema` 是物件
結構描述。相容的用戶端會收集選取結果，然後以相同的工具和參數
重新呼叫，並附上 `inputResponses`。不透明的 `requestState` 若 SDK 有傳回，請原樣回傳
。

處理常式會在 Python 中使用 `ctx.input_responses` 和 `types.ElicitResult` ，
而不是猜測線路格式的 camelCase 屬性。它會檢查接受/拒絕/或取消，
驗證選取的值，並在查詢前重新授權。在提問回合或取消時，
都不會執行任何資料庫作業。

目前的流程不需要應用程式延續控制代碼：日期仍是
明確提供的，而且店面答案不是能力憑證。不要將重播或
非預期的輸入回應視為授權。如果後續練習加入
需要核准的作業，請將核准/狀態繫結至已驗證的呼叫者及
確切動作；此店面選取範例並不代表已核准副作用。

## 傳回事實與實用的錯誤資訊

此報表會使用 `CallToolResult` 搭配易讀的內容，以及
`structured_content`。其他工具會傳回字典，由 SDK 將其包裝在
目前的結果中。店面存取遭拒、範圍無效、缺少嵌入向量或相依項目
失敗都應回報為錯誤，絕不可成功地以空結果作為備援。

若嵌入服務失敗，搜尋不會悄悄改為傳回關鍵字結果。
請明確呈現失敗，讓主機可以向使用者說明、在明確限制的
政策下重試，或選擇其他工具。不要向模型洩漏供應商回應或
資料庫連線詳細資訊。

## 練習

在 `solution`中執行 MRTR 與驗證測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

比較缺少店面、取消店面和未獲授權店面的呼叫。請在
[測試原始碼](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py)中確認
僅限西雅圖的主體選取雷德蒙德時，不會觸及
存放庫或供應商。

使用現有的產品庫存欄位，設計一份範圍受限的庫存報表。
新增報表前，先明確訂出授權與輸出契約。請在真實資料上衡量
查詢效能，不要將離線小型測試的時間視為負載
測試結果。

確認你是否理解：透過 MRTR 請求店面只是在提供輸入，
而非取得權限。伺服器必須先授權所選店面，才能存取
存放庫或供應商。

## 學習成果

優良工具提供的是業務操作，而非原始權限。
[上一頁：伺服器實作](../05-MCP-Server/README.md) |
[下一頁：語意搜尋](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
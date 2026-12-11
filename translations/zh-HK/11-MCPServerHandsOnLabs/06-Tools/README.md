# 工具開發

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及選用的 Inspector **2.18.0**.
所有工具均位於 [標準伺服器](../../../../11-MCPServerHandsOnLabs/solution/server.py)；不要拼湊
由零散程式碼片段組成第二個應用程式。
預留 45–90 分鐘（不包括設定時間）。完成
[伺服器實作](../05-MCP-Server/README.md) 並安裝
[測試所需套件](../solution/README.md#run-without-external-services).

## 學習目標

- 設計具備已驗證參數的工具。
- 實作可抵禦 SQL 注入的資料庫存取。
- 提供實用的結構描述檢視功能。
- 建立自訂銷售分析功能。
- 明確呈現錯誤，並在功能降級時不捏造資料。
- 限制工具工作量並衡量效能。

## 選擇範圍明確的契約

| 工具 | 必要的業務參數 | 結果 |
| --- | --- | --- |
| `health` | `store_id` | 資料庫就緒狀態 |
| `schema` | `store_id` | 可見的零售資料表/欄位中繼資料 |
| `sales_summary` | `start`, `end`; `store_id` 透過 MRTR 提供或選取 | 收入最高的 50 項產品彙總 |
| `search_products` | `store_id`, `query`；可選且有上限的 `limit`, `mode` | 語意或混合式產品匹配結果 |
| `recommend_products` | `store_id`，正數 `product_id`；可選且有上限的 `limit` | 相似且已獲授權的產品（不包括種子項目） |

日期表示半開區間 `[start, end)` 最長為 366 天。搜尋
文字長度為 1 至 1000 個字元；結果上限為 1 至 50。儲存區識別碼的格式
有範圍限制，但 <strong>主體的允許清單</strong>, 才會授予存取權，而非該格式本身。

唯讀工具註解有助主機作出決策，但不會強制執行
權限。真正提供保障的是授權、唯讀交易、僅限 SELECT 的權限、RLS
及參數化查詢。

## 以具名查詢取代任意 SQL

應用程式透過明確的操作支援結構描述探索及收入分析。
模型無法提交 SQL、選擇連線
角色、直接設定 RLS 情境，或提供任意識別碼。

檢視 `SALES_SQL` 及 `SEARCH_SQL` 中的 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
店舖 ID、日期、向量、文字及限制值均以繫結值傳入。關鍵字封鎖清單
或「僅限 SELECT」字串檢查，並非 SQL 剖析器或安全邊界。

如要新增報表，請指定業務參數、編寫固定查詢、
限定租戶聯結範圍，並在註冊工具前測試授權及 SQL 參數繫結。
如識別碼必須可變，請將小型明確列舉值對應至固定 SQL
片段；佔位符可繫結值，不能繫結 SQL 語法。

## 遵循 MRTR 流程

呼叫 `sales_summary` 提供日期但不提供店舖：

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

伺服器會傳回 `input_required` 並附有一個 `inputRequests.store` 項目，其
方法為 `elicitation/create` 而其 `params.requestedSchema` 是物件
結構描述。相容的用戶端會收集選項，然後以相同工具
及參數，並附上 `inputResponses`。原樣回傳不透明的 `requestState` （如果
SDK 有傳回）。

處理常式會使用 `ctx.input_responses` 及 `types.ElicitResult` （在 Python 中），
而非猜測線上格式的 camelCase 屬性。它會檢查接受/拒絕/或取消，
驗證所選值，並在查詢前重新授權。無論是提出問題的回合還是取消操作，都不會執行資料庫
工作。

目前的流程不需要應用程式延續控制代碼：日期仍然是
明確指定的，而店舖答案並非存取憑證。不要將重播或
未經請求的輸入回應視為授權。如果之後的練習加入
需要核准的工作，請將核准/狀態繫結至已驗證的呼叫者及
確切操作；這個店舖選取範例並不代表核准執行副作用。

## 傳回事實及實用錯誤

報表會使用一個 `CallToolResult` 包含易讀內容及
`structured_content`。其他工具會傳回字典，由 SDK 封裝成
目前的結果。店舖存取遭拒、範圍無效、缺少嵌入向量或相依項目
失敗時，都應傳回錯誤，絕不能以成功的空結果作為後備。

搜尋不會在嵌入服務失敗時悄悄改為傳回關鍵字搜尋結果。
請明確顯示失敗，讓主機可以向使用者說明、按明確且有上限的
政策重試，或選擇其他工具。不要向模型洩漏服務供應商的回應或
資料庫連線詳細資料。

## 練習

在 `solution`執行 MRTR 及驗證測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

在
[測試原始碼](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py)中比較缺少店舖、已取消店舖及未獲授權店舖的呼叫。確認
在只獲授權存取 Seattle 的主體下選取 Redmond，既不會觸及
儲存庫，也不會觸及服務供應商。

使用現有的產品庫存欄位，設計有明確上限的庫存報表。
新增報表前，先說明授權及輸出契約。請在
真實資料上衡量查詢效能，不要把離線測試中的短暫執行時間當作負載
測試結果。

檢查你是否理解：透過 MRTR 請求選取店舖只會提供輸入，
不會授予權限。伺服器必須在存取
儲存庫或服務供應商之前，先授權所選店舖。

## 你學到的內容

優質工具提供業務操作，而非原始權限。
[上一頁：伺服器實作](../05-MCP-Server/README.md) |
[下一頁：語意搜尋](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
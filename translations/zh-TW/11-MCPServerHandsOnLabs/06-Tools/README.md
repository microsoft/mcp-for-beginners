# 工具開發

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector。 **2.18.0**.
所有工具都位於 [標準伺服器](../../../../11-MCPServerHandsOnLabs/solution/server.py)；請勿拼湊
零散片段來組成第二個應用程式。
預留 45–90 分鐘，不含環境設定。請完成
[伺服器實作](../05-MCP-Server/README.md) 並安裝
[測試需求](../solution/README.md#run-without-external-services).

## 學習目標

- 使用經過驗證的參數來設計工具。
- 實作可防止 SQL 注入的資料庫存取。
- 提供實用的結構描述內省功能。
- 建置自訂銷售分析。
- 明確呈現錯誤，且在無法取得資料時，不得捏造資料。
- 限制工具的工作量並衡量效能。

## 選擇範圍明確的契約

| 工具 | 必要的業務參數 | 結果 |
| --- | --- | --- |
| `health` | `store_id` | 資料庫就緒狀態 |
| `schema` | `store_id` | 可見的零售資料表/欄位中繼資料 |
| `sales_summary` | `start`, `end`; `store_id` 由 MRTR 提供或選取 | 前 50 名產品的營收彙總 |
| `search_products` | `store_id`, `query`；選用且有界限的 `limit`, `mode` | 語意或混合式產品比對 |
| `recommend_products` | `store_id`，正值 `product_id`；選用且有界限的 `limit` | 相似且已授權的產品，不包含種子產品 |

日期表示半開區間 `[start, end)` ，最長為 366 天。搜尋
文字長度為 1–1000 個字元；結果筆數限制為 1–50。儲存區識別碼具有
受限的格式，但 <strong>主體的允許清單</strong>, 才是授予存取權限的依據。

唯讀工具註記有助於主機做出決策，但不會強制執行
權限。授權、唯讀交易、僅限 SELECT 的授權、RLS
以及參數化才會做到。

## 以具名查詢取代任意 SQL

此應用程式透過明確的操作支援結構描述探索與營收分析。
模型無法提交 SQL、選擇連線
角色、直接設定 RLS 情境，或提供任意識別碼。

請檢視 `SALES_SQL` 與 `SEARCH_SQL` 中的 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
儲存區 ID、日期、向量、文字和限制值都是繫結值。關鍵字封鎖清單
或「僅限 SELECT」字串檢查，都不是 SQL 剖析器，也不是安全防線。

若要新增報表，請指定其業務參數、撰寫固定查詢、
限定租戶聯結範圍，並在註冊工具前測試授權與 SQL 繫結
。若識別碼必須變動，請將一小組明確列舉值對應至固定 SQL
片段；佔位符可繫結值，不能繫結 SQL 語法。

## 依照 MRTR 流程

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

這是工具呼叫的參數物件，不是完整的原始 JSON-RPC 封套。
SDK 會加入目前的請求中繼資料。

伺服器會傳回 `input_required` 其中包含一個 `inputRequests.store` 項目，其
方法為 `elicitation/create` 且其 `params.requestedSchema` 是物件
結構描述。相容的用戶端會收集選擇，接著以相同的工具和參數
重新呼叫，並附上 `inputResponses`。若 SDK 有傳回不透明 `requestState` 值，請原封不動地回傳
。

處理常式會在 Python 中使用 `ctx.input_responses` 和 `types.ElicitResult` ，
而不是猜測線路格式的 camelCase 屬性。它會檢查接受/拒絕/取消，
驗證所選值，並在查詢前重新授權。提問回合或取消時，都不會執行資料庫
操作。

目前的流程不需要應用程式的延續控制代碼：日期仍是
明確指定的，而儲存區答案並非權能。請勿將重播或
未經請求的輸入回應視為授權。若後續練習加入
需要核准的工作，請將核准/狀態綁定至已驗證的呼叫者和
確切動作；此儲存區選取範例並不代表已核准副作用。

## 回傳事實與實用錯誤

此報表使用 `CallToolResult` 搭配人類可讀的內容，並
`structured_content`。其他工具會回傳字典，再由 SDK 封裝為
目前結果。儲存區存取遭拒、範圍無效、缺少嵌入向量或相依項目
失敗時，都應回報錯誤，絕不可成功地回傳空結果作為替代。

嵌入服務失敗時，搜尋不會默默改為回傳關鍵字結果。
應讓錯誤明確可見，讓主機能向使用者說明、在明確限定的
政策下重試，或選擇其他工具。請勿向模型洩漏提供者回應或
資料庫連線詳細資訊。

## 練習

在 `solution`中執行 MRTR 與驗證測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

比較缺少儲存區、取消儲存區和未經授權的儲存區呼叫，並查看
[測試原始碼](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py)。確認
僅限 Seattle 的主體選取 Redmond 時，不會觸及
儲存庫或提供者。

使用現有的產品庫存欄位，設計一份有界限的庫存報表。
新增報表前，先明確說明授權與輸出契約。請在真實資料上衡量
查詢效能，不要將離線測試的小型計時結果視為負載
測試結果。

確認你是否理解：透過 MRTR 要求選取儲存區，只是提供輸入，
並非取得權限。伺服器必須先授權所選的儲存區，才能存取
儲存庫或提供者。

## 學習重點

好的工具提供的是業務操作，而非原始權限。
[上一頁：伺服器實作](../05-MCP-Server/README.md) |
[下一頁：語意搜尋](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
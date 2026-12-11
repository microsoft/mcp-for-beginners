# 資料庫設計與結構描述

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 和選用的 Inspector **2.18.0**.
本課程中的 SQL 用於資料庫設定，不是獨立的 MCP 伺服器。
預留 45–90 分鐘，不包括安裝與佈建。請完成
[設定](../03-Setup/README.md)；實作練習還需要一個
可丟棄的 PostgreSQL 安裝環境、pgvector， `psql`，以及佈建角色。

## 學習目標

- 設計多租戶零售業結構描述。
- 使用 PostgreSQL 與 pgvector。
- 設定 RLS 以隔離資料。
- 產生合成測試資料。
- 根據實測的執行計畫最佳化零售查詢。
- 實作並驗證備份/與復原程序。

## 建立完整的零售資料模型

從頭到尾閱讀 [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 再套用它。
它會建立六個含有租戶索引鍵的資料表：

| 資料表 | 用途 | 重要關聯 |
| --- | --- | --- |
| `stores` | 租戶登錄表 | `store_id` 主索引鍵 |
| `products` | 商品目錄、價格與庫存 | `(store_id, product_id)` |
| `customers` | 合成客戶記錄 | `(store_id, customer_id)` |
| `sales` | 有日期的客戶購買紀錄 | 複合客戶外部索引鍵 |
| `sale_items` | 銷售時的商品數量與價格 | 複合銷售與商品外部索引鍵 |
| `product_embeddings` | 搜尋向量 | 複合商品外部索引鍵 |

銷售時的價格應記錄在明細項目上，這樣日後目錄價格變更就不會
改寫歷史營收。數值限制可防止價格和
庫存為負數，以及銷售數量非正數。複合索引鍵可防止跨商店
參照，即使商店重複使用相同數值的商品/客戶 ID。

六個資料表皆啟用並強制執行 RLS。SELECT 政策會將 `store_id`
與交易區域設定進行比對；如果該設定
缺少或/為空。該 `mcp_reader` 角色僅獲得 SELECT 權限。

## 佈建可丟棄的實驗資料庫

使用已安裝 pgvector 的隔離 PostgreSQL 環境，並透過
受密碼保護的迴路介面監聽器或核准的私有服務連線。請勿啟用
信任式驗證、公開共用主機，或重複使用正式環境資料庫。

以操作人員身分建立 <strong>新的專用空資料庫</strong> 並使用核准的
資料庫工具。例如，若已安裝 PostgreSQL 的 `createdb` 和 `psql` 工具，
請先透過受保護的 libpq 設定選取預定的主機與佈建使用者。佈建身分必須有權限
建立資料庫、角色和擴充功能。在共用叢集上，請先確認
角色名稱
和 `mcp_reader` 都 `mcp_ingest` 尚未被使用：角色是
叢集層級的。

下列指令是在 `solution`中執行。請使用密碼提示或受保護的
憑證檔案，不要將密碼直接寫入指令：

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` 成功時通常不會輸出任何內容；每個 `psql` 指令都以
`COMMIT`結尾。若任何指令失敗，請停止。這些檔案會建立物件，不會刪除
既有資料庫，也不會悄悄覆寫先前的實驗資料。種子資料需要
佈建超級使用者，因為強制 RLS 會套用至一般擁有者。

在該專用叢集中，佈建一個繼承
`mcp_reader`的非擁有者登入角色。請使用互動式密碼提示，不要提交含密碼的 SQL：

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

在 psql 中執行 `\password zava_app`，然後視資料庫存取政策的需要，授予該角色對專用實驗資料庫的 CONNECT 權限。請將佈建角色
和擷取角色與
分開。請確認執行階段登入角色無法 `zava_app`在
或 `public` 中建立物件；如果叢集的預設設定仍允許建立， `retail`請撤銷 public 結構描述的建立權限。
若叢集預設值仍授予這些權限，請撤銷 public 結構描述的建立權限。

至於嵌入階段，請建立一個 <strong>不同的</strong> 登入角色，並使其繼承 `mcp_ingest`
，然後以互動方式設定其密碼：

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

結構描述會授予此群組讀取權限，並且只能對嵌入資料執行 INSERT/和 UPDATE，
並使用以商店為範圍的寫入政策。它不會授予對銷售資料/或客戶資料的寫入權限，也不會授予
執行階段登入角色此群組的成員資格。僅在 `INGEST_DATABASE_URL`.

種子檔案包含兩家商店、三項商品、合成客戶，以及
總額已知的銷售資料。檔案中 <strong>沒有捏造的嵌入向量</strong>. 請以
專用佈建超級使用者身分執行；強制 RLS 並不是授予執行階段角色
寫入權限的理由。

## 驗證實際隔離效果

使用受限制的執行階段登入角色設定 `TEST_DATABASE_URL` ，並執行
[即時 RLS 測試](../solution/README.md#verify-real-postgresql-isolation).
它會檢查缺少情境、單一連線集區上的兩家商店、並行請求、復原時的清理，以及遭拒的寫入。
離線交易模擬無法證明 RLS 正常運作。PostgreSQL 剖析器也無法證明

pgvector 擴充功能存在，或角色授權與政策可正常運作。請在自己的
資料庫上執行即時測試，檢查這些屬性。
請在自己的資料庫上執行即時測試，確認這些屬性。

## 了解向量儲存與索引

範例使用 `vector(1536)`、餘弦距離和 HNSW 索引。這是明確的
結構描述選擇，並非宣稱所有模型的輸出都如此。擷取與
查詢所用的嵌入向量必須使用相同的部署/模型設定與維度。
請先閱讀 [語意搜尋](../07-Semantic-Search/README.md) 再產生向量。
餘弦距離會比較向量的方向。分層可導覽小世界
(HNSW) 是一種用於有效尋找鄰近向量的索引。

有範圍限制的銷售查詢使用 `(store_id, sold_on)` 索引。商品描述
使用廣義倒排索引 (GIN) 進行全文搜尋。簡單的
混合排名查詢可能無法
最佳化使用文字或/向量索引；小型實驗資料集可維持精確排名，
之後再以真實資料評估候選項目檢索/融合與租戶選擇性執行計畫。

在測試 `EXPLAIN (ANALYZE, BUFFERS)` 資料庫中，針對具代表性的唯讀查詢使用
。請在索引前後比較執行計畫與結果。不要強制指定/，不要在一般連線集區
`enable_seqscan=off`連線上設定具權限的伺服器設定，也不要在未經測量時宣稱處理量數據。
也不要在未經測量時宣稱處理量數據。

## 備份與復原練習

使用核准的 `pg_dump`工具，以自訂格式僅備份專用的實驗資料庫。
請還原至 <strong>另一個可丟棄的空資料庫</strong> 並在遇到錯誤時停止。角色是叢集層級的物件；請刻意重新建立受限制角色的 `pg_restore`
成員資格，並在還原後檢查授權。
在還原後檢查授權。

請對照還原後的資料庫，驗證資料列數、已知營收總額、向量維度、
缺少情境時的 RLS 拒絕，以及授權商店的查詢結果。檔案
存在磁碟上並不代表復原測試成功。請將備份檔案視為
敏感資料加以保護，並遵循組織的保留政策。

確認你已理解：執行階段登入角色不得擁有資料表，也不得繞過
RLS。種子資料中，兩件雨衣的西雅圖營收為 `"160.00"` ；
即時測試會在真實資料庫中驗證此金額。

## 你學到的內容

結構描述完整性、最小權限、RLS 與交易範圍彼此相輔相成。
彼此相輔相成。 [上一頁：設定](../03-Setup/README.md) |
[下一頁：伺服器實作](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
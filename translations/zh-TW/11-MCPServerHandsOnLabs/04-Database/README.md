# 資料庫設計與結構描述

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
本課程中的 SQL 用於資料庫設定，而非獨立的 MCP 伺服器。
預留 45–90 分鐘，不含安裝與佈建。請完成
[設定](../03-Setup/README.md)；此外，實作練習還需要一套
可丟棄的 PostgreSQL 安裝環境、pgvector `psql`以及一個佈建角色。

## 學習目標

- 設計多租戶零售業結構描述。
- 使用 PostgreSQL 與 pgvector。
- 設定 RLS 以隔離資料。
- 產生合成測試資料。
- 根據實測計畫最佳化零售業查詢。
- 實作並驗證備份/復原程序。

## 建立完整一致的零售業模型

從頭到尾閱讀 [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 再套用它。
它會建立六個含有租戶索引鍵的資料表：

| 資料表 | 用途 | 重要關聯 |
| --- | --- | --- |
| `stores` | 租戶登錄表 | `store_id` 主索引鍵 |
| `products` | 型錄、價格與庫存 | `(store_id, product_id)` |
| `customers` | 合成客戶記錄 | `(store_id, customer_id)` |
| `sales` | 有日期的客戶購買記錄 | 複合客戶外部索引鍵 |
| `sale_items` | 銷售時的商品數量與價格 | 複合銷售與商品外部索引鍵 |
| `product_embeddings` | 搜尋向量 | 複合商品外部索引鍵 |

銷售時的價格應存放在明細項目中，這樣之後型錄價格變更時就不會
改寫歷史營收。數值限制可防止價格與
庫存為負數，以及銷售數量非正數。複合索引鍵可避免跨商店參照，
即使商店重複使用相同的數值商品/與客戶 ID 也一樣。

所有六個資料表都啟用並強制執行 RLS。SELECT 政策會比對 `store_id`
交易本機設定；若該設定
不存在或為/空值，則不會傳回任何資料列。此 `mcp_reader` 角色僅獲授予 SELECT 權限。

## 佈建專用的可丟棄實驗資料庫

使用可取得 pgvector 的隔離 PostgreSQL 安裝環境，並設定
受密碼保護的本機迴圈監聽器，或經核准的私人服務。請勿啟用
trust 驗證、公開共用主機，或重複使用正式環境資料庫。

以操作人員身分，建立一個 <strong>全新且專用的空資料庫</strong> 並使用經核准的
資料庫工具。例如，若已安裝 PostgreSQL 的 `createdb` 與 `psql` 工具
，請先透過受保護的 libpq 設定選取預定的主機與佈建使用者。
佈建身分必須具有建立資料庫、角色與擴充功能的權限。在共用叢集上，
請先確認
角色名稱 `mcp_reader` 與 `mcp_ingest` 尚未被使用：角色的作用範圍涵蓋整個
叢集。

以下指令是在 `solution`中執行。請使用密碼提示，或受保護的
憑證檔案，而不要將密碼直接寫入指令：

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` 成功時通常不會輸出任何內容；每個 `psql` 指令都以
`COMMIT`結尾。若有任何指令失敗，請停止。這些檔案會建立物件，不會刪除
現有資料庫，也不會在無提示下覆寫先前的實驗環境。種子資料需要
佈建超級使用者，因為強制 RLS 也會套用至一般擁有者。

在該專用叢集中，佈建一個繼承
`mcp_reader`的非擁有者登入角色。請使用互動式密碼提示，而非將 SQL 密碼提交至版本庫：

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

在 psql 中，執行 `\password zava_app`，然後視資料庫存取政策的需要，授予此角色對專用實驗資料庫的 CONNECT 權限。
請將佈建角色與資料擷取角色和
分開。確認執行階段登入角色無法 `zava_app`在
或 `public` 中建立物件；若叢集預設值仍授予 `retail`建立 schema 的權限，請予以撤銷。
以確保權限設定正確。

若要進行嵌入階段，請建立一個 <strong>不同的</strong> 登入角色，並使其繼承 `mcp_ingest`
，再以互動方式設定其密碼：

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

結構描述會授予此群組讀取權限，以及僅限於嵌入資料的 INSERT/與 UPDATE 權限，
並搭配商店範圍的寫入政策。它不會授予銷售資料或/客戶資料的寫入權限，也不會授予
執行階段登入角色成員資格。請僅使用此登入角色來 `INGEST_DATABASE_URL`.

種子檔包含兩間商店、三項商品、合成客戶，以及
總額已知的銷售記錄。檔案中 <strong>沒有偽造的嵌入向量</strong>. 請以
專用佈建超級使用者身分執行；刻意啟用的強制 RLS 並非授予
執行階段角色寫入權限的理由。

## 驗證實際隔離效果

使用受限制的執行階段登入角色設定 `TEST_DATABASE_URL` ，並執行
[即時 RLS 測試](../solution/README.md#verify-real-postgresql-isolation).
測試會檢查缺少內容時的情況、單一連線集區中的兩間商店、並行
要求、回復後的清理，以及遭拒的寫入。

離線交易模擬無法證明 RLS 有效。PostgreSQL 剖析器無法證明
pgvector 擴充功能確實存在，也無法證明角色授權與政策可正常運作。請對
自己的資料庫執行即時測試，以檢查這些特性。

## 了解向量儲存與索引

範例使用 `vector(1536)`、餘弦距離與 HNSW 索引。這是明確的
結構描述選擇，並非聲稱所有模型都會產生相同輸出。資料擷取與
查詢嵌入向量必須使用相同的部署/模型設定與維度。
請先檢視 [語意搜尋](../07-Semantic-Search/README.md) 再產生向量。
餘弦距離用於比較向量方向。分層可導航小世界
(（HNSW）) 是一種可有效率尋找鄰近向量的索引。

有界銷售查詢具有 `(store_id, sold_on)` 索引。商品描述
則具有廣義倒排索引 (（GIN）) 以支援全文搜尋。簡單的
混合排序查詢可能無法
最佳化使用文字或/向量索引；小型實驗環境可維持精確排序，
之後再以真實資料評估候選項目擷取、/融合方式與租戶選擇性計畫。

在測試 `EXPLAIN (ANALYZE, BUFFERS)` 資料庫中，對具代表性的唯讀查詢使用
。請在建立索引前後比較計畫與結果。不要強制設定/、
`enable_seqscan=off`在一般連線集區連線上設定具權限的伺服器設定，或在未測量的情況下宣稱吞吐量數據。
並以實測結果佐證。

## 備份與復原練習

使用經核准的 `pg_dump`工具，僅以自訂
格式備份專用實驗資料庫。請使用 <strong>另一個全新且可丟棄的資料庫</strong> 進行還原， `pg_restore`
並在發生錯誤時停止。角色是叢集層級物件；請刻意重建受限制角色的
成員資格，並在還原後檢查授權。

請驗證資料列數、已知營收總額、向量維度、未提供內容時 RLS 的拒絕
結果，以及還原資料庫中已授權商店的查詢結果。檔案
存在磁碟上並不代表成功完成復原測試。請將備份檔案視為
敏感資料加以保護，並遵循組織的保留政策。

確認你是否理解：執行階段登入角色不得擁有資料表，也不得略過
RLS。種子資料中，西雅圖兩件雨衣的營收為 `"160.00"` ；
即時測試會對照實際資料庫驗證此金額。

## 你學到的內容

結構描述完整性、最低權限、RLS 與交易範圍彼此相輔相成。
前往 [上一課：設定](../03-Setup/README.md) |
[下一課：伺服器實作](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
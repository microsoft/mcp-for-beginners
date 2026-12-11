# 資料庫設計與結構描述

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選用的 Inspector **2.18.0**.
本課程中的 SQL 用於設定資料庫，並非獨立的 MCP 伺服器。
預留 45–90 分鐘，不包括安裝及佈建時間。請先完成
[設定](../03-Setup/README.md)；此外，實作練習亦需要
一個可棄用的 PostgreSQL 安裝、pgvector， `psql`以及一個佈建角色。

## 學習目標

- 設計多租戶零售結構描述。
- 使用 PostgreSQL 和 pgvector。
- 設定 RLS 以隔離資料。
- 產生合成測試資料。
- 根據實際測量的執行計劃，最佳化零售查詢。
- 實作並驗證備份/及復原程序。

## 建立完整的零售資料模型

由頭到尾閱讀 [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) ，然後才套用。
該檔案會建立六個帶有租戶鍵的資料表：

| 資料表 | 用途 | 重要關聯 |
| --- | --- | --- |
| `stores` | 租戶登錄表 | `store_id` 主鍵 |
| `products` | 目錄、價格及庫存 | `(store_id, product_id)` |
| `customers` | 合成客戶記錄 | `(store_id, customer_id)` |
| `sales` | 有日期的客戶購買記錄 | 複合客戶外鍵 |
| `sale_items` | 銷售時的產品數量及價格 | 複合銷售及產品外鍵 |
| `product_embeddings` | 搜尋向量 | 複合產品外鍵 |

售出時的價格應屬於明細項目，這樣日後目錄價格變更就不會
改寫歷史收入。數值限制可防止價格及
庫存為負數，以及銷售數量不大於零。複合鍵可防止跨店
參照，即使各店重用相同的數字產品/及客戶 ID 亦然。

全部六個資料表都啟用並強制執行 RLS。SELECT 政策會比較 `store_id`
交易本地設定，若該設定
缺失或/空白，便不會傳回任何資料列。 `mcp_reader` 角色只獲授予 SELECT 權限。

## 佈建可棄用的實驗資料庫

使用一個已安裝 pgvector 的隔離 PostgreSQL 環境，並採用
設有密碼的 loopback 接聽程式，或經批准的私人服務。不要啟用
trust 驗證、公開共用主機，或重用正式環境資料庫。

以操作員身分，使用經批准的 <strong>新建專用空白資料庫</strong> 及
資料庫工具來建立資料庫。例如，若已安裝 PostgreSQL 的 `createdb` 和 `psql` 工具
，請先透過受保護的 libpq 設定選取預定的主機及佈建使用者。佈建身分必須有權限
建立資料庫、角色及擴充功能。在共用叢集上，請先檢查
角色名稱
和 `mcp_reader` 是否 `mcp_ingest` 已被使用：角色的作用範圍是
整個叢集。

以下指令需在 `solution`中執行。請使用密碼提示，或受保護的
憑證檔案，不要在指令中直接寫入密碼：

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` 成功時通常不會輸出任何內容；每個 `psql` 指令都以
`COMMIT`結尾。任何指令失敗時請停止。這些檔案會建立物件；不會刪除
現有資料庫，也不會在無提示下覆寫先前的實驗環境。種子資料需要
佈建超級使用者，因為強制 RLS 適用於一般擁有者。

在該專用叢集中，佈建一個非擁有者登入角色，並讓它繼承
`mcp_reader`。請使用互動式密碼提示，不要提交含有 SQL 密碼的內容：

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

在 psql 中執行 `\password zava_app`，然後按你的資料庫存取政策，授予該角色對專用實驗
資料庫的 CONNECT 權限。請將佈建角色及資料匯入角色與
分開。請確認執行階段登入角色無法在 `zava_app`中建立物件，亦無法在
或 `public` 中建立物件；如果叢集的預設設定仍授予建立權限， `retail`請撤銷 public 結構描述的建立權限。
以

建立一個 <strong>不同的</strong> 登入角色，並讓它繼承 `mcp_ingest`
；然後以互動方式設定其密碼：

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

此結構描述會授予這個群組讀取權限，以及僅限於 embeddings 的 INSERT/和 UPDATE 權限，
並設有按商店範圍限定的寫入政策。它不會授予對銷售或/客戶資料的寫入權限，也不會將
成員資格授予執行階段登入角色。只將此登入角色用於 `INGEST_DATABASE_URL`.

種子檔案包含兩間商店、三種產品、合成客戶，以及
總額已知的銷售記錄。檔案中 **沒有虛構的 embeddings**. 請以
專用佈建超級使用者身分執行；強制 RLS 並非授予
執行階段角色寫入權限的理由。

## 驗證實際隔離效果

以受限制的執行階段登入角色設定 `TEST_DATABASE_URL` ，然後執行
[即時 RLS 測試](../solution/README.md#verify-real-postgresql-isolation).
測試會檢查缺少內容、單一連線集區中的兩間商店、並行要求、
回滾清理，以及遭拒的寫入操作。

離線交易模擬無法證明 RLS 有效。PostgreSQL 剖析器無法證明
pgvector 擴充功能存在，亦無法證明角色授權及政策正常運作。請在
你自己的資料庫執行即時測試，以檢查這些特性。

## 了解向量儲存及索引

範例使用 `vector(1536)`、cosine 距離及 HNSW 索引。這是
明確的結構描述選擇，並非聲稱所有模型的輸出都如此。資料匯入與
查詢時使用的 embeddings 必須採用相同的部署/模型設定及維度。
產生向量前，請先查看 [語意搜尋](../07-Semantic-Search/README.md) 。
Cosine 距離會比較向量的方向。Hierarchical Navigable Small World
(（HNSW）) 是一種用來高效尋找鄰近向量的索引。

有限範圍的銷售查詢有一個 `(store_id, sold_on)` 索引。產品描述
則有 Generalized Inverted Index (（GIN）) 用於全文搜尋。簡單的
混合排序查詢可能不會
最佳化地使用文字或/向量索引；小型實驗環境可採用精確排序，
然後評估候選項目的檢索/融合方式，以及真實資料上的租戶選擇性執行計劃。

在測試 `EXPLAIN (ANALYZE, BUFFERS)` 資料庫中，對具代表性的唯讀查詢使用
。建立索引前後，請比較執行計劃及結果。不要強制使用/，也不要在一般連線集區
`enable_seqscan=off`連線上設定特權伺服器設定，或在沒有測量的情況下聲稱吞吐量數字。
。

## 備份及復原練習

使用經批准的 `pg_dump`工具，只以自訂格式備份專用實驗資料庫。使用
將資料還原至另一個 <strong>全新且可棄用的資料庫</strong> ，並在發生錯誤時停止。角色屬於叢集層級的物件；請刻意重新建立受限制 `pg_restore`
角色的成員資格，並在還原後檢查授權。
請對照還原後的資料庫，驗證資料列數、已知收入總額、向量維度、

缺少內容時的 RLS 拒絕結果，以及獲授權商店的查詢結果。檔案
存在磁碟上並不代表復原測試成功。請將備份檔案視為
敏感資料加以保護，並遵循機構的保留政策。
。

檢查你是否理解：執行階段登入角色不得擁有資料表或略過
RLS。種子資料中，西雅圖兩件雨衣的收入為 `"160.00"` ；
即時測試會對照真實資料庫驗證此數值。

## 你學到的內容

結構描述完整性、最小權限、RLS 及交易範圍會互相
配合。 [上一課：設定](../03-Setup/README.md) |
[下一課：伺服器實作](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
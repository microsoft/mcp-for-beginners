# 資料庫設計與結構描述

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選用的 Inspector **2.18.0**.
本課程中的 SQL 用於資料庫設定，並非獨立的 MCP 伺服器。
預留 45–90 分鐘，不包括安裝及佈建時間。請先完成
[設定](../03-Setup/README.md)；實作練習另需一套
可棄置的 PostgreSQL 安裝、pgvector， `psql`以及一個佈建角色。

## 學習目標

- 設計多租戶零售結構描述。
- 使用 PostgreSQL 與 pgvector。
- 設定 RLS 以隔離資料。
- 產生合成測試資料。
- 根據實際量測的計劃最佳化零售查詢。
- 實作並驗證備份/復原程序。

## 建立一致的零售資料模型

由上而下閱讀 [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 後再套用。
此檔案會建立六個含租戶鍵的資料表：

| 資料表 | 用途 | 重要關聯 |
| --- | --- | --- |
| `stores` | 租戶登記 | `store_id` 主鍵 |
| `products` | 產品目錄、價格及庫存 | `(store_id, product_id)` |
| `customers` | 合成客戶記錄 | `(store_id, customer_id)` |
| `sales` | 按日期記錄的客戶購買 | 複合客戶外鍵 |
| `sale_items` | 售出時的產品數量及價格 | 複合銷售及產品外鍵 |
| `product_embeddings` | 搜尋向量 | 複合產品外鍵 |

銷售時的價格應記錄在明細項目中，這樣日後目錄價格變更時便不會
改寫歷史收入。數值限制可防止價格及
庫存為負數，以及銷售數量為非正數。複合鍵可防止跨店
參照，即使各店重用相同的數值產品/及客戶 ID 亦然。

六個資料表均啟用並強制執行 RLS。SELECT 政策會比較 `store_id`
與交易本機設定，若該設定
缺失/或為空。該 `mcp_reader` 角色只會獲授予 SELECT 權限。

## 佈建可棄置的實驗資料庫

使用隔離的 PostgreSQL 安裝，並確保可使用 pgvector，且設有
受密碼保護的迴路位址監聽器，或經核准的私人服務。不要啟用
信任驗證、公開共用主機，或重用生產資料庫。

以操作員身分，建立一個 <strong>全新的專用空資料庫</strong> 並使用經核准的
資料庫工具。例如，若已安裝 PostgreSQL 的 `createdb` 及 `psql` 工具，
請先透過受保護的 libpq 設定選取預定的主機及佈建使用者。佈建身分必須有權
建立資料庫、角色及擴充功能。在共用叢集中，請先確認
角色名稱
和 `mcp_reader` 並 `mcp_ingest` 未被使用：角色的作用範圍是
整個叢集。

以下命令會在 `solution`中執行。請使用密碼提示，或受保護的
認證檔案，不要在命令中直接寫入密碼：

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` 成功時通常不會輸出任何內容；每個 `psql` 命令均以
`COMMIT`結尾。若任何命令失敗，請停止。這些檔案會建立物件；不會刪除
現有資料庫，亦不會靜默覆寫先前的實驗資料。種子資料需要
佈建超級使用者，因為強制 RLS 亦適用於一般擁有者。

在該專用叢集中，佈建一個會繼承
`mcp_reader`的非擁有者登入角色。請使用互動式密碼提示，不要提交 SQL 密碼：

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

在 psql 中執行 `\password zava_app`，然後按資料庫存取政策的需要，授予其對專用實驗資料庫的 CONNECT 權限。
請按需要授予專用實驗資料庫的 CONNECT 權限。請將佈建角色
及資料匯入角色與 `zava_app`分開。請確認執行階段登入角色無法
在 `public` 或 `retail`中建立物件；若叢集的預設設定仍授予建立權限，
請撤銷 public 結構描述的建立權限。

至於嵌入向量階段，請建立一個 <strong>不同的</strong> 並繼承 `mcp_ingest`
的登入角色，然後以互動方式設定其密碼：

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

結構描述會授予此群組讀取權限，以及/僅能在嵌入向量上執行 INSERT
和 UPDATE，並設有以商店為範圍的寫入政策。此群組不會獲授予銷售資料的寫入權限，/客戶資料的寫入權限，亦不會獲授予
成為執行階段登入角色成員的權限。此登入角色只用於 `INGEST_DATABASE_URL`.

種子檔案包含兩間商店、三種產品、合成客戶，以及
總額已知的銷售資料。檔案內 <strong>沒有偽造的嵌入向量</strong>. 請以
專用佈建超級使用者身分執行；不應以強制 RLS 為由
向執行階段角色授予寫入權限。

## 驗證實際隔離效果

使用受限制的執行階段登入角色設定 `TEST_DATABASE_URL` ，然後執行
[即時 RLS 測試](../solution/README.md#verify-real-postgresql-isolation).
該測試會檢查缺失的內容、單一連線集區中的兩間商店、並行請求、
回滾後的清理，以及遭拒的寫入操作。

離線交易模擬無法證明 RLS 有效。PostgreSQL 剖析器也無法證明
pgvector 擴充功能存在，或角色授權及政策能正常運作。請在自己的
資料庫上執行即時測試，以檢查這些特性。

## 了解向量儲存及索引

範例採用 `vector(1536)`、餘弦距離及 HNSW 索引。這是明確的
結構描述選擇，並非聲稱所有模型的輸出都相同。資料匯入及
查詢所用的嵌入向量必須採用相同的部署/模型設定及維度。
請先檢視 [語意搜尋](../07-Semantic-Search/README.md) 再產生向量。
餘弦距離用於比較向量的方向。分層可導覽小世界
(（HNSW）) 是一種用來有效尋找附近向量的索引。

有界銷售查詢設有 `(store_id, sold_on)` 索引。產品描述
則設有通用倒排索引 (（GIN）) 以供全文搜尋。簡單的
混合排序查詢未必能
最佳化使用文字或/向量索引；小型實驗環境可保留精確排序，
其後再評估候選項目檢索/融合，以及針對真實資料的租戶選擇性計劃。

在測試 `EXPLAIN (ANALYZE, BUFFERS)` 資料庫中，對具代表性的唯讀查詢使用
。在建立索引前後，比較查詢計劃及結果。不要強制設定/。
`enable_seqscan=off`，不要在一般連線集區
連線上設定特權伺服器設定，也不要在沒有量測的情況下聲稱吞吐量數字。

## 備份及復原練習

使用經核准的 `pg_dump`工具，以自訂格式備份專用實驗資料庫。請還原至
一個 <strong>不同的可棄置空資料庫</strong> ，並在發生錯誤時停止。角色屬於叢集層級物件；請刻意重新建立受限制的 `pg_restore`
角色成員關係，並在還原後檢視授權。
請刻意重新建立受限制角色的成員關係，並在還原後檢視授權。

對照還原後的資料庫，驗證資料列數量、已知收入總額、向量維度、
未提供內容時 RLS 的拒絕效果，以及獲授權商店的查詢結果。檔案
存在磁碟上並不代表復原測試成功。請將備份檔案視為
敏感資料加以保護，並遵守所屬機構的保留政策。

檢查你是否理解：執行階段登入角色不得擁有資料表，也不得繞過
RLS。種子資料包括西雅圖兩件雨衣的收入，合共 `"160.00"` ；
即時測試會在實際資料庫中驗證此數值。

## 你學到的內容

結構完整性、最低權限、RLS 及交易範圍彼此相輔相成。
彼此相輔相成。 [上一課：設定](../03-Setup/README.md) |
[下一課：伺服器實作](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
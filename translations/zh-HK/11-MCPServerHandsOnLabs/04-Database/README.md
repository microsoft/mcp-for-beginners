# 資料庫設計與結構描述

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
本課程中的 SQL 用於設定資料庫，並非獨立的 MCP 伺服器。
安裝及佈建所需時間不計在內，請預留 45–90 分鐘。請完成
[設定](../03-Setup/README.md)；此外，實作練習亦需要
可棄置的 PostgreSQL 安裝、pgvector、 `psql`及一個佈建角色。

## 學習目標

- 設計多租戶零售資料庫結構。
- 使用 PostgreSQL 和 pgvector。
- 設定 RLS 以隔離資料。
- 產生合成測試資料。
- 根據量度所得的計劃，最佳化零售查詢。
- 實作並驗證備份/及復原程序。

## 建立完整的零售資料模型

由上而下閱讀 [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) ，然後才套用。
此檔案會建立六個含有租戶鍵的資料表：

| 資料表 | 用途 | 重要關聯 |
| --- | --- | --- |
| `stores` | 租戶登記資料 | `store_id` 主鍵 |
| `products` | 目錄、價格及庫存 | `(store_id, product_id)` |
| `customers` | 合成客戶記錄 | `(store_id, customer_id)` |
| `sales` | 有日期的客戶購買記錄 | 複合客戶外鍵 |
| `sale_items` | 銷售時的產品數量及價格 | 複合銷售記錄及產品外鍵 |
| `product_embeddings` | 搜尋向量 | 複合產品外鍵 |

售出時的價格應記錄在項目明細中，這樣日後目錄價格變更時便不會
改寫歷史收入。數值限制可防止價格及
庫存為負數，以及銷售數量為零或負數。複合鍵可防止跨店舖
參照，即使不同店舖重用了相同的數字產品/及客戶 ID。

六個資料表全部啟用並強制執行 RLS。SELECT 政策會將 `store_id`
與交易本機設定進行比較；如果該設定
缺失/或為空，則 `mcp_reader` 角色只會獲授予 SELECT 權限。

## 佈建可棄置的實驗資料庫

使用已安裝 pgvector 的隔離 PostgreSQL，並確保有
受密碼保護的 loopback 監聽器，或使用獲批准的私人服務。不要啟用
trust 驗證、公開共用主機，或重用正式環境資料庫。

以操作員身分建立一個 <strong>全新且專用的空資料庫</strong> ，並使用獲批准的
資料庫工具。例如，安裝 PostgreSQL 的 `createdb` 和 `psql` 工具後，
先透過受保護的 libpq 設定選擇預期的主機及佈建使用者。佈建身分必須有權
建立資料庫、角色及擴充功能。在共用叢集上，先檢查
以下角色名稱是否已在使用：角色的作用範圍是整個
叢集 `mcp_reader` ，而 `mcp_ingest` 並非
資料庫層級。

以下指令會在 `solution`中執行。請使用密碼提示，或使用受保護的
認證檔案，不要將密碼直接寫入指令：

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` 通常在成功時不會輸出任何內容；每個 `psql` 指令都以
`COMMIT`結尾。如果任何指令失敗，請停止。這些檔案會建立物件，但不會刪除
現有資料庫，也不會在無提示下覆寫之前的實驗資料。由於強制 RLS 適用於一般擁有者，因此種子資料需要由
佈建超級使用者執行。

在該專用叢集中，佈建一個繼承
`mcp_reader`的非擁有者登入角色。請使用互動式密碼提示，不要提交含有 SQL 密碼的內容：

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

在 psql 中執行 `\password zava_app`，然後根據資料庫存取政策的需要，授予該角色對專用實驗資料庫的 CONNECT 權限。
請將佈建角色及資料匯入角色與
分開。請確認執行階段登入角色無法 `zava_app`在
或 `public` 中建立物件；如果叢集的預設設定仍然授予建立權限，請撤銷公開結構描述的建立權限 `retail`。
在向量嵌入階段，建立一個

不同的 **登入角色，並令其繼承** ；然後以互動方式設定其密碼： `mcp_ingest`
結構描述會向此群組授予讀取權限，以及只對嵌入資料授予 INSERT

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

和 UPDATE 權限，/並設有以店舖為範圍的寫入政策。它不會授予對銷售記錄
或客戶資料的寫入權限，/也不會將群組成員資格授予執行階段登入角色。只在
中使用此登入角色。 `INGEST_DATABASE_URL`.

種子檔案包含兩間店舖、三件產品、合成客戶，以及總額已知的
銷售記錄。檔案不含 <strong>虛構的嵌入向量</strong>. 請以
專用佈建超級使用者身分執行；不應以強制執行 RLS 為由，
向執行階段角色授予寫入權限。

## 驗證實際隔離效果

以受限制的執行階段登入角色設定 `TEST_DATABASE_URL` ，然後執行
[即時 RLS 測試](../solution/README.md#verify-real-postgresql-isolation).
。測試會檢查缺少上下文時的情況、單一連線集區中的兩間店舖、並行要求、復原清理，以及遭拒的寫入操作。
離線交易模擬無法證明 RLS 有效。PostgreSQL 剖析器亦無法證明 pgvector 擴充功能存在，或角色授權及政策能否正常運作。請在自己的資料庫上執行

即時測試，以檢查這些特性。
了解向量儲存及索引
範例使用

## 、餘弦距離及 HNSW 索引。這是明確的

結構描述選擇，並非聲稱所有模型的輸出都相同。資料匯入及 `vector(1536)`查詢所用的嵌入向量必須採用相同的部署
模型設定及維度。
產生向量前，請先檢視/語義搜尋
。 [餘弦距離用於比較向量方向。Hierarchical Navigable Small World](../07-Semantic-Search/README.md) （HNSW）
是一種用於高效尋找鄰近向量的索引。
(有界銷售查詢設有) 索引。產品描述

設有 Generalized Inverted Index `(store_id, sold_on)` （GIN）
索引，用於全文搜尋。簡單的 (混合排名查詢可能無法) 最佳地使用文字或
向量索引；小型實驗資料庫可沿用精確排名，
然後在真實資料上評估候選項目檢索/融合及按租戶選取資料的查詢計劃。
在測試/資料庫中，對具代表性的唯讀查詢使用

。建立索引前後，比較查詢計劃及結果。不要強制設定 `EXPLAIN (ANALYZE, BUFFERS)` 、在一般連線集區連線上設定具特權的伺服器設定，
或在未經量度的情況下聲稱有特定吞吐量。/備份及復原練習
`enable_seqscan=off`使用獲批准的
工具，以自訂格式只備份專用實驗資料庫。將備份還原至另一個

## 全新且可棄置的空資料庫

，並使用 `pg_dump`，遇到錯誤時立即停止。角色屬於叢集層級物件；請審慎重新建立受限制的
角色成員資格，並在還原後檢視授權。 **請對照還原後的資料庫，驗證資料列數目、已知收入總額、向量維度、** 缺少上下文時的 RLS 拒絕結果，以及獲授權店舖的查詢結果。檔案 `pg_restore`
存在磁碟上並不代表復原測試成功。請將備份檔案視為敏感資料加以保護，
並遵守機構的保留政策。

檢查你是否理解：執行階段登入角色不得擁有資料表，亦不得繞過
RLS。種子資料中的西雅圖收入為
，對應兩件雨衣；
即時測試會在真實資料庫中驗證此結果。

你學到的內容
結構完整性、最低權限、RLS 及交易範圍彼此相輔相成。 `"160.00"` 上一課：設定
下一課：伺服器實作

## 上一課：設定

下一課：伺服器實作
結構完整性、最低權限、RLS 及交易範圍彼此相輔相成。 [上一課：設定](../03-Setup/README.md) |
[下一課：伺服器實作](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
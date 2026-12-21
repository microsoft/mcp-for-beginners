# 資料庫設計及結構描述

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選用的 Inspector **2.18.0**.
本課程中的 SQL 用於資料庫設定，並非獨立的 MCP 伺服器。
預留 45–90 分鐘，不包括安裝及佈建時間。完成
[設定](../03-Setup/README.md)；即時練習亦需要一個
可棄用的 PostgreSQL 安裝環境、pgvector， `psql`以及佈建角色。

## 學習目標

- 設計多租戶零售結構描述。
- 使用 PostgreSQL 與 pgvector。
- 設定 RLS 以隔離資料。
- 產生合成測試資料。
- 根據已量度的執行計劃，最佳化零售查詢。
- 實作並驗證備份/及復原程序。

## 建立一致的零售資料模型

由頭到尾閱讀 [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 再套用。
此檔案會建立六個帶有租戶鍵的資料表：

| 資料表 | 用途 | 重要關聯 |
| --- | --- | --- |
| `stores` | 租戶登記資料 | `store_id` 主鍵 |
| `products` | 產品目錄、價格及庫存 | `(store_id, product_id)` |
| `customers` | 合成客戶記錄 | `(store_id, customer_id)` |
| `sales` | 附有日期的客戶購買記錄 | 複合客戶外鍵 |
| `sale_items` | 售出時的產品數量及價格 | 複合銷售記錄及產品外鍵 |
| `product_embeddings` | 搜尋向量 | 複合產品外鍵 |

售出時的價格應記錄在明細項目中，這樣日後產品目錄價格變更時便不會
改寫歷史收入。數值限制可防止價格及
庫存為負數，以及銷售數量為非正數。複合鍵可防止跨店參照，即使不同店舖重用相同的數字型
產品/客戶 ID 亦然。

六個資料表都啟用並強制執行 RLS。SELECT 政策會比較 `store_id`
與交易本機設定的值；若該設定
缺失/／空值，便不會傳回任何資料列。該 `mcp_reader` 角色只獲授予 SELECT 權限。

## 佈建專用的臨時實驗資料庫

使用已安裝 pgvector 的隔離 PostgreSQL 環境，並設定
受密碼保護的本機迴圈監聽器或經批准的私人服務。不要啟用
trust 驗證，不要對外公開共用主機，也不要重用正式環境資料庫。

以操作人員身分，使用經批准的 <strong>新建空白專用資料庫</strong> 以及你獲准使用的
資料庫工具。例如，使用 PostgreSQL 的 `createdb` 及 `psql` 工具
時，請先透過受保護的 libpq 設定選取預期的主機及佈建使用者。佈建身分必須具備
建立資料庫、角色及擴充功能的權限。在共用叢集上，請先確認
角色名稱
及 `mcp_reader` 尚未被使用：角色是 `mcp_ingest` 整個叢集共用的。
以下指令會從

執行。請使用密碼提示，或受保護的 `solution`憑證檔案，而不要在指令中直接填入密碼：
成功時通常不會顯示任何內容；每個

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` 指令都以 `psql` 結尾。若有任何指令失敗，請停止。這些檔案會建立物件，不會刪除
`COMMIT`現有資料庫，也不會靜默覆寫之前的實驗資料。種子資料需要
佈建超級使用者，因為強制 RLS 適用於一般擁有者。
在該專用叢集中，建立一個非擁有者登入帳戶，並讓它繼承

。請使用互動式密碼提示，不要提交包含 SQL 密碼的內容：
`mcp_reader`在 psql 中執行

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

，然後按資料庫存取政策的需要，授予該帳戶對專用實驗資料庫的 CONNECT 權限。請將佈建角色 `\password zava_app`及資料匯入角色與
分開。請確認執行階段登入帳戶無法
在 `zava_app`或
中建立物件；若叢集的預設設定仍授予建立權限， `public` 請撤銷 public 結構描述的建立權限。 `retail`如要進行嵌入向量階段，請建立一個
不同的

登入帳戶，並讓它繼承 **；請以互動方式設定密碼：** 結構描述會授予此群組讀取權限，以及僅限嵌入向量的 INSERT `mcp_ingest`
／UPDATE 權限，

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

並設有以店舖為範圍的寫入政策。此設定不會授予對銷售記錄／客戶資料的寫入權限，亦不會授予/執行階段登入帳戶成員資格。此登入帳戶只可用於
結構描述/已授予權限的資料庫。請按需要授予 CONNECT 權限。佈建角色
及資料匯入角色必須與 `INGEST_DATABASE_URL`.

分開。請確認執行階段登入帳戶無法
在 <strong>或</strong>. 中建立物件；若叢集的預設設定仍授予建立權限，
請撤銷 public 結構描述的建立權限。
如要進行嵌入向量階段，請建立一個

## 專用的實驗資料庫

使用限制權限的執行階段登入帳戶設定 `TEST_DATABASE_URL` ，然後執行
[即時 RLS 測試](../solution/README.md#verify-real-postgresql-isolation).
。測試會檢查缺少內容的情況、單一連線集區中的兩間店舖、並行請求、回滾清理，以及被拒絕的寫入操作。
離線交易模擬無法證明 RLS 正常運作。PostgreSQL 剖析器無法證明 pgvector 擴充功能存在，也無法證明角色授權及政策正常運作。請在自己的資料庫上執行

即時測試，以檢查這些特性。
了解向量儲存及索引
範例使用

## 、餘弦距離及 HNSW 索引。這是

明確的結構描述選擇，並不代表所有模型都會輸出此類結果。資料匯入及 `vector(1536)`查詢嵌入向量必須使用相同的部署
模型設定及維度。
產生向量前，請先查閱/語義搜尋
。 [餘弦距離會比較向量方向。Hierarchical Navigable Small World](../07-Semantic-Search/README.md) （HNSW）
是一種能有效率地尋找相近向量的索引。
(有限範圍的銷售查詢有一個) 索引。產品描述

使用 Generalized Inverted Index `(store_id, sold_on)` （GIN）
進行全文搜尋。簡單的 (混合排名查詢可能無法) 最佳化地使用文字索引
或向量索引；小型實驗可維持精確排名，
之後再以真實資料評估候選項目檢索/融合及按租戶篩選的執行計劃。
在測試/資料庫中，使用

執行具代表性、唯讀的查詢。比較執行計劃及結果，並在建立索引 `EXPLAIN (ANALYZE, BUFFERS)` 前後進行檢查。不要強制指定
，不要在一般連線集區連線上設定伺服器特權設定，也不要在沒有量度的情況下聲稱吞吐量數據。/備份及復原練習
`enable_seqscan=off`使用經批准的
工具，只以自訂格式備份專用實驗資料庫。使用

## 將資料還原至另一個空白的臨時資料庫，並在發生錯誤時停止。角色是叢集層級物件；請謹慎重新建立受限制角色的成員資格，並在還原後檢查授權。

在還原的資料庫中，驗證資料列數、已知收入總額、向量維度、缺少內容時 RLS 會拒絕存取，以及已獲授權店舖的查詢結果。檔案存在磁碟上並不代表復原測試成功。請將備份檔案視為敏感資料加以保護，並遵守機構的保留政策。 `pg_dump`檢查你是否理解：執行階段登入帳戶不得擁有資料表，也不得繞過
RLS。種子資料中西雅圖的兩件雨衣收入為 **；** 即時測試會在真實資料庫中驗證此數值。 `pg_restore`
所學內容
結構描述完整性、最小權限、RLS 及交易範圍彼此相輔相成。

。
上一課：設定
下一課：伺服器實作
了解向量儲存及索引

範例使用
、餘弦距離及 HNSW 索引。這是 `"160.00"` 明確的結構描述選擇，並不代表所有模型都會輸出此類結果。資料匯入及
查詢嵌入向量必須使用相同的部署

## 模型設定及維度。

產生向量前，請先查閱
語義搜尋 [上一課：設定](../03-Setup/README.md) |
[下一課：伺服器實作](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
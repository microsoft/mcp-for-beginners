# 語義搜尋整合

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
此 [供應商及存放庫介接器](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 和
[資料匯入指令](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) 是本階段可執行的程式碼來源。
預留 45–90 分鐘，不包括環境設定和雲端資源配置。請完成
[工具開發](../06-Tools/README.md)。即時資料匯入和搜尋需要
實驗 04 的資料庫，以及實驗 03 中可選的供應商設定；
介接器測試則不需要這兩項服務。

## 學習目標

- 整合 Microsoft Foundry 中的 Azure OpenAI 嵌入。
- 使用 pgvector 餘弦相似度。
- 建立自然語言產品搜尋。
- 結合全文搜尋和向量訊號。
- 量度及最佳化向量查詢。
- 根據產品相似度產生推薦。

## 保持資料匯入與檢索相容

嵌入是數值表示方式，不是文件識別碼，也不是
權限。只有在向量由相容的
模型/部署設定和維度所產生時，才可比較。此範例要求 1536 個維度，
並儲存 `vector(1536)`。請選用支援此要求的部署；
不要單憑使用者自訂的部署名稱推斷相容性。

應用程式的供應商介接器會使用資源端點，以及
`/openai/v1/embeddings`。要求中的 `model` 才是真正的部署名稱。
它會為供應商另外取得 Entra 存取權杖，不會轉發
MCP 權杖。請參閱 [官方嵌入指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

系統不會以隨機向量或虛構排名作後備方案。HTTP 失敗會顯示為
可見的錯誤；格式錯誤、非有限值、零值或長度不符的向量都會被拒絕。
注入式供應商測試會驗證送出的要求及回應格式，
但要檢查實際部署和身分，必須使用
適當的憑證進行即時呼叫。

## 產生產品向量

完成 [資料庫設定](../04-Database/README.md) 和
[供應商設定](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
在將描述傳送給任何外部供應商之前，請先檢視內容。
隨附的記錄是合成資料；真實目錄中的/客戶資料可能還有其他
資料駐留和保密要求。

請只向 `INGEST_DATABASE_URL` 操作人員的資料匯入程序提供，並使用
繼承自實驗 04 的獨立受限登入。它可以讀取 `mcp_ingest` 產品描述，並在依存放區範圍設定的政策下新增或更新嵌入，但不能
修改銷售或客戶資料。這個登入與執行階段登入不同。資料匯入
不會接收來自 MCP 呼叫者的任意文字，也不會公開為工具。
請從

執行： `solution`另外提供

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

和 `DATABASE_URL` ，如 `ALLOWED_STORES` 解決方案設定
[所述，並提供實驗 03 的供應商設定。資料匯入程式不會顯示成功提示：](../solution/README.md#run-against-real-dependencies)正常結束即表示已完成；若失敗則會顯示錯誤。完成後，請從終端機清除
資料匯入 DSN。
資料匯入會按存放區範圍處理每項交易，在交易外呼叫真正的供應商，
然後將傳回的向量作為 SQL 值繫結。程式不會在等待外部嵌入要求時 `Remove-Item Env:INGEST_DATABASE_URL`.

一直保持資料庫交易開啟。
重新執行會更新現有的
嵌入。
這個小型實驗使用一個已設定的部署，且不設嵌入快取。若要遷移 `(store_id, product_id)` 模型，請在有版本控制的資料表中重建向量語料庫，並建立

索引，然後
以原子方式切換查詢；不要混用舊/和新向量。正式環境的快取鍵
必須包含租戶/資料分類、模型版本、維度，以及
正規化文字，並設有大小上限、到期時間和失效機制。/比較語義檢索和混合檢索
透過相容的主機呼叫

## ，例如可選的

VS Code 設定 `search_products` ，並使用：
[這是工具的引數物件。工具會在](../09-VS-Code/README.md)呼叫供應商之前檢查授權，因此遭拒的存放區不會消耗供應商資源，也不會

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

執行資料庫讀取。提供的 <strong>只會示範</strong>
；它不會執行這項搜尋。若沒有相容的主機，請改用離線
供應商和通訊協定測試；這些測試不會執行即時搜尋。 `client.py` 語義模式按 `sales_summary` 排序。混合模式會將該分數
與 PostgreSQL 全文搜尋排名結合，使用明確的範例權重 0.7 和 0.3。
這些分數並非經校準的相關性機率，而這些權重也不是

有證據支持的最佳值。使用確定性的產品 ID 作為次級排序條件，讓 `1 - cosine_distance`分數相同時的排名保持穩定。
固定的混合查詢設計著重清晰度，並適用於小型資料集的精確評估。
它並未宣稱能有效率地擷取 HNSW 候選項目。對於較大型的資料，請先比較
按租戶篩選的候選集合、倒數排名融合和精確基準，
再改變檢索行為。倒數排名融合會根據各項目在清單中的位置來合併排名；

召回率則量度搜尋找到多少相關項目。請在 RLS 篩選後評估召回率。
推薦相關產品
會在相同的存放區情境下讀取種子產品向量，
查詢相似產品，並排除種子產品。
來自其他存放區的產品 ID 無法繞過 RLS 或應用程式的存放區
檢查。若缺少嵌入，系統會明確報錯。

## 搜尋會傳回來源產品 ID、名稱、描述及相似度。主機

`recommend_products(store_id, product_id, limit)` 可將這些資料作為檢索增強生成的上下文，並附上引文
及指令
資料分隔。此範例不會虛構聊天模型
部署，也不會在沒有提示的情況下將搜尋結果傳送給第二個供應商。

練習
準備一組小型相關性資料：查詢文字、獲授權的存放區、預期產品，
以及刻意選取的不相關項目。比較固定結果上限下的語義和混合召回率、/延遲及供應商成本。納入空結果，以及沒有向量的存放區。切勿聲稱這些
量度結果是根據模擬供應商回應得出的。

## 先從

執行供應商介接器測試：
測試應能順利完成，不會出現失敗；測試使用注入式供應商。
即時資料匯入後，請核對每個存放區的向量數量
及維度，並以執行階段角色執行搜尋。記錄實際的模型

部署 `solution` 版本和日期，以及

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

你的量度結果。
檢查你是否理解：如果供應商嵌入失敗，搜尋會傳回/錯誤，而非虛構結果。要進行即時相關性比較，必須使用相容的模型和維度設定
產生的真實向量。/你學到的內容/有效的檢索需要相容的向量、租戶隔離，以及經量度的
相關性。

上一課：工具開發
下一課：測試與除錯
（保留）

## （保留）

（保留）
（保留） [上一課：工具開發](../06-Tools/README.md) |
[下一課：測試與除錯](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 語意搜尋整合

本課程的目標是 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
此 [提供者與儲存庫介接器](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 以及
[資料匯入指令](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) 是此階段可執行的來源。
預留 45–90 分鐘，不含環境設定和雲端資源佈建。請先完成
[工具開發](../06-Tools/README.md)。即時資料匯入和搜尋需要
實驗 04 的資料庫，以及實驗 03 中選用的提供者設定；
介接器測試不需要這兩項服務。

## 學習目標

- 整合 Microsoft Foundry 中的 Azure OpenAI 嵌入向量。
- 使用 pgvector 餘弦相似度。
- 建構自然語言產品搜尋。
- 結合全文與向量訊號。
- 測量並最佳化向量查詢。
- 根據產品相似度產生推薦。

## 確保資料匯入與檢索相容

嵌入向量是數值表示法，不是文件識別碼，也不是
權限。只有在向量是使用相容的
模型/部署設定和維度產生時，才能比較這些向量。此範例要求 1536 個維度
並儲存 `vector(1536)`。請選擇支援此要求的部署；
不要只根據使用者自行命名的部署名稱推斷相容性。

應用程式的提供者介接器會使用資源端點，以及
`/openai/v1/embeddings`。要求中的 `model` 是實際的部署名稱。
它會為提供者另外取得 Entra 存取權杖，不會轉送 MCP 權杖。請參閱
官方 [嵌入向量指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

不會退回使用隨機向量或捏造排名。HTTP 失敗會明確顯示為錯誤；格式錯誤、非有限值、全零或長度不符的向量都會遭到拒絕。
注入的提供者測試會驗證送出的要求和回應格式，
但若要檢查實際部署和身分識別，必須使用
適當的認證進行即時呼叫。
。

## 產生產品向量

請先完成 [資料庫設定](../04-Database/README.md) 和
[提供者設定](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
將描述傳送給任何外部提供者之前，請先檢視內容。隨附的
記錄為合成資料；實際目錄中的/客戶資料可能有額外的
資料落地位置和機密性要求。

提供 `INGEST_DATABASE_URL` 給操作人員的資料匯入程序使用，並使用
繼承自實驗 04 的另一個受限登入帳戶。此帳戶可以讀取 `mcp_ingest` 產品描述，並在依商店範圍套用的原則下新增或更新嵌入向量，但不能
修改銷售或客戶資料。這與執行階段登入帳戶不同。資料匯入程序
不會接收 MCP 呼叫端提供的任意文字，也不會公開為工具。
。

從 `solution`執行：

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

另外提供 `DATABASE_URL` 和 `ALLOWED_STORES` （如
[解決方案設定](../solution/README.md#run-against-real-dependencies)所述），以及
實驗 03 的提供者設定。資料匯入程式不會顯示成功訊息：
正常結束表示作業已完成；若失敗，則會印出錯誤。完成後，請從終端機清除
資料匯入 DSN，使用 `Remove-Item Env:INGEST_DATABASE_URL`.

資料匯入會將每筆交易限定在特定商店範圍內，在交易外呼叫實際的提供者，
然後將回傳的向量繫結為 SQL 值。它不會在等待外部嵌入向量要求時，
持續開啟資料庫交易。
重新執行會更新現有的 `(store_id, product_id)` 嵌入向量。

此小型實驗使用一個已設定的部署，且不使用嵌入向量快取。若要遷移
模型，請在具版本控管的資料表中重建向量語料庫/和索引，並
以原子方式切換查詢；不要混用舊/向量與新向量。正式環境中的快取索引鍵
必須包含租用戶、/資料分類、模型版本、維度，以及
正規化文字，並設定大小上限、到期時間和失效機制。

## 比較語意與混合檢索

透過相容的主機呼叫 `search_products` ，例如選用的
[VS Code 設定](../09-VS-Code/README.md)：

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

這是工具的引數物件。工具會在 <strong>呼叫</strong>
提供者之前檢查授權，因此遭拒的商店不會耗用提供者資源，也不會
讀取資料庫。隨附的 `client.py` 僅示範 `sales_summary` ；
不會執行這項搜尋。若沒有相容的主機，請改用離線
提供者和通訊協定測試；這些測試不會執行即時搜尋。

語意模式依據 `1 - cosine_distance`排序。混合模式會將此分數
與 PostgreSQL 全文排名結合，使用明確的範例權重 0.7 和 0.3。
這些分數並非經校準的相關性機率，這些權重也不是
有證據支持的最佳值。使用確定性的產品 ID 作為排序的決勝條件，可讓
分數相同時的排名保持穩定。

固定的混合查詢著重清晰度，並適用於小型資料集上的精確評估。
它不代表能有效率地擷取 HNSW 候選項目。面對較大型資料時，請先比較
經租用戶篩選的候選集合、倒數排名融合和精確基準
再變更檢索行為。倒數排名融合會根據各項目在清單中的位置來合併排名；
召回率則衡量搜尋找出多少相關
項目。請在 RLS 篩選後評估召回率。

## 推薦相關產品

`recommend_products(store_id, product_id, limit)` 會在相同的商店情境中讀取種子產品向量
，查詢相似產品，並排除種子產品。
其他商店的產品 ID 不會繞過 RLS 或應用程式的商店
檢查。若缺少嵌入向量，會明確回報錯誤。

搜尋會回傳來源產品 ID、名稱、描述和相似度。主機
可以將這些資訊作為檢索增強生成的情境資料，並附上引用
，且將指令與/資料分開。此範例不會捏造聊天模型
部署，也不會在未告知的情況下將搜尋結果傳送給第二個提供者。

## 實作練習

準備一組小型相關性資料：查詢文字、已授權的商店、預期產品，
以及刻意挑選的不相關項目。比較固定筆數下語意和混合模式的召回率、
延遲時間和提供者成本。納入空結果，以及沒有
向量的商店。切勿根據模擬的提供者回應宣稱這些測量結果。

先執行來自 `solution` 的提供者介接器測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

測試應在沒有失敗的情況下完成；測試使用注入的提供者。
即時資料匯入後，請確認向量數量、/每個商店的維度，並以執行階段角色執行搜尋。
請將實際的模型/部署/版本和日期與
測量結果一併記錄。

確認你是否理解：若提供者嵌入向量失敗，搜尋會回傳
錯誤，而不是捏造結果。即時相關性比較需要使用相容的模型和維度設定，
產生實際的向量。

## 學習成果

要實用地進行檢索，必須使用相容的向量、隔離租用戶，並測量
相關性。 [上一課：工具開發](../06-Tools/README.md) |
[下一課：測試與偵錯](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
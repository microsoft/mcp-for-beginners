# 語意搜尋整合

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
這些 [提供者與儲存庫介接器](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 和
[擷取指令](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) 是此階段可執行的原始碼。
預留 45–90 分鐘，不含環境設定與雲端資源佈建。請完成
[工具開發](../06-Tools/README.md)。即時擷取與搜尋需要
實驗 04 的資料庫，以及實驗 03 的選用提供者設定；
介接器測試不需要這兩項服務。

## 學習目標

- 在 Microsoft Foundry 中整合 Azure OpenAI 嵌入。
- 使用 pgvector 餘弦相似度。
- 建立自然語言產品搜尋。
- 結合全文與向量訊號。
- 測量並最佳化向量查詢。
- 根據產品相似度產生推薦。

## 確保擷取與檢索相容

嵌入是數值表示，不是文件識別碼或
權限。只有在向量是以相容的
模型/部署設定與維度產生時，才能比較向量。此範例要求 1536 個維度，
並儲存 `vector(1536)`。請選擇支援此要求的部署；
不要根據使用者自行選定的部署名稱推斷相容性。

應用程式的提供者介接器會使用資源端點以及
`/openai/v1/embeddings`。請求中的 `model` 是實際的部署名稱。
它會為提供者取得獨立的 Entra 存取權杖，不會轉送 MCP 權杖。請參閱
官方的嵌入指南 [官方嵌入指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

不會退回使用隨機向量或捏造排名。HTTP 失敗會顯示為錯誤；格式錯誤、非有限、為零或長度不符的向量都會遭到拒絕。
注入式提供者測試會驗證送出的請求與回應格式，
但若要檢查實際部署與身分，必須使用
適當的憑證進行即時呼叫。
並提供適當的憑證。

## 產生產品向量

請完成 [資料庫設定](../04-Database/README.md) 以及
[提供者設定](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
在將描述傳送給任何外部提供者之前，請先檢視內容。所包含的
記錄皆為合成資料；真實的目錄/與客戶資料可能另有
資料落地位置與機密性要求。

提供 `INGEST_DATABASE_URL` 僅供操作人員的擷取程序使用，並使用
繼承自實驗 04 的另一個受限登入帳戶。它可以讀取 `mcp_ingest` 產品描述，並在依商店範圍設定的原則下新增或更新嵌入，但不能
修改銷售或客戶資料。這與執行階段登入帳戶不同。擷取程序
不會接收 MCP 呼叫者提供的任意文字，也不會公開為工具。
擷取程序不會接收 MCP 呼叫者提供的任意文字，也不會公開為工具。

從 `solution`執行：

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

也提供 `DATABASE_URL` 和 `ALLOWED_STORES` 如
[解決方案設定](../solution/README.md#run-against-real-dependencies)所述，並提供實驗 03 的提供者設定。擷取程式不會顯示成功橫幅：
正常結束表示程序已完成；若失敗則會印出錯誤。完成後，請從終端機清除
擷取 DSN，方法是使用
使用 `Remove-Item Env:INGEST_DATABASE_URL`.

擷取程序會將每個交易限定在單一商店範圍內，在交易外呼叫實際的提供者，
然後將回傳的向量繫結為 SQL 值。它不會在等待外部嵌入請求時
維持資料庫交易開啟。
重新執行會更新現有的 `(store_id, product_id)` 嵌入。

這個小型實驗使用一個已設定的部署，且不使用嵌入快取。若要
遷移模型，請在具版本控管的資料表中重建向量語料庫/索引，並
以原子方式切換查詢；不要混用舊/向量與新向量。正式環境的快取鍵
必須包含租戶/資料分類、模型版本、維度，以及
正規化文字，並設定大小上限、到期時間與失效機制。

## 比較語意與混合檢索

透過相容的主機呼叫 `search_products` ，例如選用的
[VS Code 設定](../09-VS-Code/README.md)，並提供：

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

這是工具的引數物件。工具會在 <strong>呼叫提供者</strong>
之前檢查授權，因此遭拒的商店不會耗用提供者資源，也不會進行資料庫讀取。提供的
範例只會 `client.py` 展示 `sales_summary` ；
不會執行這項搜尋。若沒有相容的主機，請改用離線的提供者與通訊協定測試；這些測試不會執行即時搜尋。
這些測試不會執行即時搜尋。

語意模式依據 `1 - cosine_distance`進行排名。混合模式會將該分數
與 PostgreSQL 全文排名結合，並使用明確設定的範例權重 0.7 和 0.3。
這些分數並非經過校準的相關性機率，權重也不是
有證據支持的最佳值。使用確定性的產品 ID 作為平手時的排序依據，能讓
同分結果的排名保持穩定。

固定的混合查詢著重於清晰度，以及在小型資料集上進行精確評估。
它並未聲稱能有效率地透過 HNSW 擷取候選項目。若資料量較大，請先比較
租戶篩選後的候選集合、倒數排名融合，以及精確基準結果，再
變更檢索行為。倒數排名融合會依據各項目在清單中的位置來合併排名；
召回率則衡量搜尋找到多少相關項目。請在 RLS 篩選後評估召回率。
請在 RLS 篩選後評估召回率。

## 推薦相關產品

`recommend_products(store_id, product_id, limit)` 會在相同商店情境下讀取種子產品向量
，查詢相似產品，並排除種子產品。
來自其他商店的產品 ID 不會繞過 RLS 或應用程式的商店
檢查。缺少嵌入時會明確回報錯誤。

搜尋會傳回來源產品 ID、名稱、描述與相似度。主機
可以將這些資訊作為檢索增強生成的內容，並附上引文
並區隔指令與/資料。此範例不會捏造聊天模型
部署，也不會在未告知的情況下將搜尋結果傳送給第二個提供者。

## 實作練習

準備一組小型相關性資料：查詢文字、授權商店、預期產品，
以及刻意選入的不相關項目。比較固定上限下的語意與混合召回率、
延遲時間及提供者成本。納入沒有結果的情況，以及沒有
向量的商店。不要根據模擬的提供者回應宣稱這些測量結果。

先從 `solution` 執行提供者介接器測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

測試應順利完成且沒有失敗；測試使用注入的提供者。
即時擷取完成後，請驗證向量數量/以及每個商店的維度，並使用執行階段角色執行搜尋
。請將實際模型/部署/版本與日期一併記錄
在測量結果中。

確認你是否理解：如果提供者嵌入失敗，搜尋會回傳
錯誤，而不是捏造結果。即時相關性比較需要使用相容的模型與維度設定
所產生的真實向量。

## 你學到的內容

有效的檢索需要相容的向量、租戶隔離，以及經過測量的
相關性。 [上一課：工具開發](../06-Tools/README.md) |
[下一課：測試與偵錯](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
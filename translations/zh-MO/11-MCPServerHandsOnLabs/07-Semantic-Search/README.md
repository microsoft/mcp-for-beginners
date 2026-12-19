# 語義搜尋整合

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及選用的 Inspector **2.18.0**.
此階段可執行的原始碼包括 [提供者和儲存庫介接器](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 以及
[資料匯入指令](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) 。
預留 45–90 分鐘，不包括設定和雲端資源配置。請完成
[工具開發](../06-Tools/README.md)。即時資料匯入和搜尋需要
實驗 04 的資料庫，以及實驗 03 中選用的提供者設定；
介接器測試則不需要上述任何服務。

## 學習目標

- 整合 Microsoft Foundry 中的 Azure OpenAI 嵌入向量。
- 使用 pgvector 餘弦相似度。
- 建立自然語言產品搜尋。
- 結合全文和向量訊號。
- 測量並最佳化向量查詢。
- 根據產品相似度產生推薦。

## 確保資料匯入和檢索相容

嵌入向量是數值表示，並非文件識別碼或
權限。只有在向量由相容的
模型/部署設定及維度產生時，才可互相比較。此範例要求 1536 個維度
並儲存 `vector(1536)`。請選擇支援此要求的部署；
不要單憑使用者自選的部署名稱推斷其相容性。

應用程式的提供者介接器會使用資源端點及
`/openai/v1/embeddings`。請求中的 `model` 才是實際的部署名稱。
它會為提供者另外取得 Entra 存取權杖，不會轉送 MCP 權杖。請參閱
官方 [嵌入向量指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

不會退回使用隨機向量或捏造排名。HTTP 失敗會以錯誤明確顯示；格式錯誤、非有限、為零或長度不符的向量會被拒絕。
不會退回使用隨機向量或捏造排名。HTTP 失敗會以錯誤明確顯示；格式錯誤、非有限、為零或長度不符的向量會被拒絕。
注入式提供者測試會驗證傳出的請求和回應格式，
但要檢查實際部署和身分識別，則需要使用
適當的認證資料進行即時呼叫。

## 產生產品向量

完成 [資料庫設定](../04-Database/README.md) 及
[提供者設定](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
將描述傳送至任何外部提供者前，請先檢查內容。
所含記錄均為合成資料；真實目錄中的/客戶資料可能另有
資料駐留和保密要求。

提供 `INGEST_DATABASE_URL` 僅供操作員的資料匯入程序使用，並使用
繼承自實驗 04 的另一個受限登入帳戶。它可讀取 `mcp_ingest` 產品描述，並在商店範圍的政策下新增或更新嵌入向量，但不可
修改銷售或客戶資料。這與執行階段登入帳戶不同。資料匯入
程序不會接收來自 MCP 呼叫者的任意文字，也不會以工具形式公開。
從

執行： `solution`也請提供

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

及 `DATABASE_URL` ，如 `ALLOWED_STORES` 解決方案設定
[所述，並提供實驗 03 的提供者設定。資料匯入程式不會顯示成功訊息：](../solution/README.md#run-against-real-dependencies)正常結束即表示已完成；若失敗則會列印錯誤。之後請從終端機清除
資料匯入 DSN。
資料匯入會按商店限定每筆交易，在交易之外呼叫真正的提供者，
然後將傳回的向量繫結為 SQL 值。它不會在等待外部嵌入向量請求時， `Remove-Item Env:INGEST_DATABASE_URL`.

一直保持資料庫交易開啟。
重新執行會更新現有的
嵌入向量。
這個小型實驗使用一個已設定的部署，且不設嵌入向量快取。若要 `(store_id, product_id)` 遷移模型，請在版本化的資料表和索引中重建向量語料庫，

然後
原子性地切換查詢；不要混用新舊向量。正式環境的快取鍵/必須包括租戶、
資料分類、模型版本、維度，以及/已正規化的文字，並設有大小上限、到期時間和失效機制。
比較語義檢索和混合檢索/透過相容的主機呼叫
，例如選用的

## VS Code 設定

，並使用： `search_products` 這是工具的引數物件。工具會先檢查授權
[再](../09-VS-Code/README.md)呼叫提供者，因此被拒絕的商店不會耗用提供者資源或觸發資料庫讀取。所提供的

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

範例只示範 **；**
不會執行此搜尋。若沒有相容的主機，請改用離線
提供者和協定測試；這些測試不會執行即時搜尋。 `client.py` 語義模式按 `sales_summary` 排序。混合模式會將此分數
與 PostgreSQL 全文排名結合，並使用明確的範例權重 0.7 和 0.3。
這些分數並非經校準的相關性機率，而這些權重也不是

有證據支持的最佳值。以確定性的產品 ID 作為平分時的排序依據，可讓 `1 - cosine_distance`相同分數的排名保持穩定。
固定的混合查詢著重清晰度，並適用於小型資料集的精確評估。
它並不聲稱能有效地使用 HNSW 擷取候選項目。對於較大型的資料，請先比較
按租戶篩選的候選集合、倒數排名融合，以及精確基準，
再改變檢索行為。倒數排名融合會根據每個項目在清單中的位置

合併排名；召回率則衡量搜尋找到多少相關項目。請在 RLS 篩選後評估召回率。
推薦相關產品
會在相同商店情境下讀取種子產品的向量
，查詢相似產品，並排除種子產品。
其他商店的產品 ID 不會繞過 RLS 或應用程式的商店
檢查。缺少嵌入向量時會明確回報錯誤。

## 搜尋會傳回來源產品 ID、名稱、描述和相似度。主機

`recommend_products(store_id, product_id, limit)` 可將這些資料作為檢索增強生成的上下文，並附上引文
，同時分隔指令和
資料。此範例不會臆造聊天模型
部署，也不會在未告知的情況下將搜尋結果傳送至第二個提供者。

練習
準備一組小型的相關性資料：查詢文字、獲授權的商店、預期產品，
以及刻意加入的不相關項目。以固定筆數上限比較語義和混合檢索的/召回率、延遲和提供者成本。包括沒有結果的情況，以及沒有
向量的商店。切勿根據模擬提供者回應聲稱這些測量結果。

## 請先從

執行提供者介接器測試：
測試應在沒有失敗的情況下完成；測試會使用注入的提供者。
完成即時資料匯入後，請確認各商店的向量數量
和維度，並使用執行階段角色執行搜尋

。請在測量結果中記錄實際模型 `solution` 部署版本和日期

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

。
請確認你是否理解：如果提供者嵌入向量失敗，搜尋會傳回/錯誤，而非捏造結果。即時相關性比較需要使用相容的模型和維度設定
產生的真實向量。/你學到的內容/有效的檢索需要相容的向量、租戶隔離，以及經測量的
相關性。

上一節：工具開發
下一節：測試和偵錯
補充

## 與

、
等相關內容。 [前一項：工具開發](../06-Tools/README.md) |
[下一項：測試和偵錯](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
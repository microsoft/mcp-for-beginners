# 語義搜尋整合

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
以下 [提供者及儲存庫介面卡](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 和
[資料匯入指令](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) 是本階段可執行的範例程式碼。
預留 45–90 分鐘，不包括設定及雲端資源配置時間。請完成
[工具開發](../06-Tools/README.md)。即時資料匯入及搜尋需要
實驗 04 的資料庫，以及實驗 03 中可選的提供者設定；
介面卡測試則不需要這兩項服務。

## 學習目標

- 整合 Microsoft Foundry 中的 Azure OpenAI 嵌入向量。
- 使用 pgvector 餘弦相似度。
- 建立自然語言產品搜尋。
- 結合全文及向量訊號。
- 量度並最佳化向量查詢。
- 根據產品相似度產生推薦。

## 保持資料匯入與檢索相容

嵌入向量是數值表示，並非文件識別碼或
權限。只比較使用相容的
模型/部署設定及維度所產生的向量。此範例要求 1536 個維度，
並儲存於 `vector(1536)`。請選擇支援此要求的部署；
不要根據使用者自訂的部署名稱推斷相容性。

應用程式的提供者介面卡使用資源端點及
`/openai/v1/embeddings`。請求中的 `model` 是實際的部署名稱。
它會為提供者取得獨立的 Entra 存取權杖，不會轉發
MCP 權杖。請參閱 [官方嵌入向量指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

此處不會以隨機向量或虛構排名作為後備方案。HTTP 失敗會
顯示為錯誤；格式錯誤、非有限、零值或長度不符的向量都會被拒絕。
注入式提供者測試會驗證送出的請求及回應格式，
但要檢查實際部署及身分識別，則必須使用
適當的憑證進行即時呼叫。

## 產生產品向量

完成 [資料庫設定](../04-Database/README.md) 及
[提供者設定](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
在將描述傳送至任何外部提供者之前，請先檢視內容。
隨附的記錄均為合成資料；實際目錄/客戶資料可能另有
資料存放地及保密要求。

只向 `INGEST_DATABASE_URL` 提供此項資料，並只供營運人員的資料匯入程序使用；該程序使用
繼承自實驗 04 的獨立受限登入帳戶。它可以讀取 `mcp_ingest` 產品描述，並在商店範圍政策下新增或更新嵌入向量，但不能
修改銷售或客戶資料。這與執行階段登入帳戶分開。資料匯入程序
不會接收來自 MCP 呼叫方的任意文字，也不會以工具形式公開。
從

開始 `solution`執行：

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

另外提供 `DATABASE_URL` 及 `ALLOWED_STORES` ，詳情請參閱
[解決方案設定](../solution/README.md#run-against-real-dependencies)；並
提供實驗 03 中的提供者設定。資料匯入程式不會顯示成功橫幅：
正常結束即表示已完成；若失敗則會列印錯誤。完成後，請從終端機清除
資料匯入 DSN，方法是執行 `Remove-Item Env:INGEST_DATABASE_URL`.

資料匯入會將每項交易限制在指定商店範圍內，在交易外呼叫
實際的提供者，然後將傳回的向量作為 SQL 值繫結。它不會
在等待外部嵌入向量請求時，讓資料庫交易持續開啟。
重新執行會更新現有的 `(store_id, product_id)` 嵌入向量。

這個小型實驗使用一個已設定的部署，且不設嵌入向量快取。若要遷移
模型，請在具版本控制的資料表中重建向量語料庫/索引，並
以原子方式切換查詢；不要混合新舊/向量。正式環境中的快取鍵
必須包含租戶、/資料分類、模型版本、維度，以及
正規化文字，並設定大小上限、有效期及失效機制。

## 比較語義檢索與混合檢索

透過相容的主機呼叫 `search_products` ，例如可選的
[VS Code 設定](../09-VS-Code/README.md)，並使用：

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

這是工具的引數物件。工具會先檢查授權， <strong>再</strong>
呼叫提供者，因此遭拒的商店不會耗用提供者資源，亦不會
讀取資料庫。所提供的 `client.py` 僅示範 `sales_summary` ；
並不會執行此搜尋。若沒有相容的主機，請改用離線
提供者及通訊協定測試；這些測試不會進行即時搜尋。

語義模式按 `1 - cosine_distance`排序。混合模式會將此分數
與 PostgreSQL 全文排名結合，並使用明確的範例權重 0.7 及 0.3。
這些分數並非經校準的相關性概率，而這些權重也不是
有證據支持的最佳值。以確定性的產品 ID 作為平分時的排序依據，令
相同分數的排名保持穩定。

固定的混合查詢以清晰易懂及在小型資料集上精確評估為優先。
它並不聲稱能有效檢索 HNSW 候選項目。對於較大型的資料，請先比較
按租戶篩選的候選集合、倒數排名融合及精確基準
再改變檢索行為。倒數排名融合會根據每個項目在清單中的位置
合併排名；召回率則量度搜尋找到多少相關項目。請在套用 RLS 篩選後評估召回率。
。

## 推薦相關產品

`recommend_products(store_id, product_id, limit)` 會在相同商店環境中讀取種子產品向量，
查詢相似產品，並排除種子產品。
來自其他商店的產品 ID 不會繞過 RLS 或應用程式的商店
檢查。缺少嵌入向量時會明確報錯。

搜尋會傳回來源產品 ID、名稱、描述及相似度。主機
可將這些資料作為檢索增強生成的上下文，並附上引文，
同時確保指令與/資料分開。此範例不會虛構聊天模型的
部署，也不會在沒有提示的情況下將搜尋結果傳送至另一個提供者。

## 練習

準備一組小型相關性資料：查詢文字、獲授權的商店、預期產品，
以及刻意選入的不相關項目。比較固定結果上限下的語義及混合召回率、
延遲及提供者成本。測試空結果，以及沒有
向量的商店。切勿根據模擬的提供者回應聲稱這些量度結果。

先從 `solution` 執行提供者介面卡測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

測試應在沒有失敗的情況下完成；測試使用注入的提供者。
即時匯入資料後，請核實每個商店的向量數量/及維度，並使用執行階段角色進行搜尋
。請將實際模型/部署/版本及日期與
量度結果一併記錄。

檢查你是否理解：若提供者嵌入向量失敗，搜尋會傳回
錯誤，而非捏造結果。即時相關性比較需要使用相容的模型及維度設定
產生的真實向量。

## 你學到的內容

要有效檢索，需要相容的向量、租戶隔離，以及經量度的
相關性。 [上一課：工具開發](../06-Tools/README.md) |
[下一課：測試與除錯](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
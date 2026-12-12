# 語義搜尋整合

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
「 [provider 和 repository 配接器](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 及
[資料匯入指令](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) 是此階段可執行的原始碼。
預留 45–90 分鐘，不包括設定及雲端資源佈建。完成
[工具開發](../06-Tools/README.md)。即時資料匯入及搜尋需要
lab 04 的資料庫及 lab 03 的可選 provider 設定；
adapter 測試則不需要任何一項服務。

## 學習目標

- 整合 Microsoft Foundry 中的 Azure OpenAI 嵌入向量。
- 使用 pgvector 餘弦相似度。
- 建立自然語言產品搜尋。
- 結合全文及向量訊號。
- 量度及最佳化向量查詢。
- 根據產品相似度產生推薦。

## 確保資料匯入與檢索相容

嵌入向量是數值表示，並非文件識別碼或
權限。只有在向量使用相容的
模型/部署設定及維度產生時，才可比較。本範例要求 1536 個維度，並將向量
儲存 `vector(1536)`。請選擇支援此要求的部署；
不要單憑使用者自行選定的部署名稱推斷相容性。

應用程式的 provider 配接器會使用資源端點，以及
`/openai/v1/embeddings`。要求中的 `model` 才是實際的部署名稱。
它會為 provider 另外取得 Entra 存取權杖，不會轉送
MCP 權杖。請參閱 [官方嵌入向量指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

系統不會退回使用隨機向量或捏造排名。HTTP 失敗會顯示為錯誤；格式錯誤、非有限值、零值或長度不符的向量都會遭到拒絕。
注入的 provider 測試會驗證送出的要求及回應格式，
但要檢查實際部署及身分識別，必須使用
適當的認證進行即時呼叫。
」

## 產生產品向量

完成 [資料庫設定](../04-Database/README.md) 及
[provider 設定](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
將描述傳送至任何外部 provider 前，請先檢視內容。
隨附的記錄均為合成資料；真實目錄/客戶資料可能另有
資料駐留及保密要求。

提供 `INGEST_DATABASE_URL` 只供操作人員的資料匯入程序使用，並使用
繼承自 lab 04 的另一個受限登入帳戶 `mcp_ingest` 。此帳戶可讀取
產品描述，並在按店舖範圍套用的政策下新增或更新嵌入向量，但不可
修改銷售或客戶資料。這與執行階段登入帳戶分開。資料匯入
不會接收來自 MCP 呼叫者的任意文字，也不會以工具形式公開。

在 `solution`中執行：

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

另外提供 `DATABASE_URL` 及 `ALLOWED_STORES` ，詳情請參閱
[解決方案設定](../solution/README.md#run-against-real-dependencies)，以及
lab 03 的 provider 設定。資料匯入程式不會顯示成功提示：
正常結束即表示已完成；如有失敗，系統會列印錯誤。完成後，請清除終端機中的
資料匯入 DSN，方法是使用 `Remove-Item Env:INGEST_DATABASE_URL`.

資料匯入會將每個交易限定於單一店舖，在交易以外呼叫真正的 provider，
然後將傳回的向量繫結為 SQL 值。程式不會在等待外部嵌入向量要求期間
保持資料庫交易開啟。
重新執行會更新現有的 `(store_id, product_id)` 嵌入向量。

此小型實驗只使用一個已設定的部署，亦不設嵌入向量快取。如要
遷移模型，請在具版本控制的資料表中重建向量語料庫、/索引，並
以原子方式切換查詢；不要混合新舊/向量。正式環境的快取鍵
必須包括租戶、/資料分類、模型版本、維度及
正規化文字，並設有大小上限、到期時間及失效機制。

## 比較語義及混合檢索

透過相容的主機呼叫 `search_products` ，例如可選的
[VS Code 設定](../09-VS-Code/README.md)：

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

這是工具的引數物件。工具會先檢查授權， <strong>然後才</strong>
呼叫 provider，因此遭拒的店舖不會耗用 provider 資源，也不會讀取資料庫。隨附的
範例 `client.py` 只展示 `sales_summary` 用途；
並不會執行此搜尋。如沒有相容的主機，請改用離線
provider 和通訊協定測試；這些測試不會涵蓋即時搜尋。

語義模式按 `1 - cosine_distance`排序。混合模式會將該分數
與 PostgreSQL 全文排名結合，並使用明確的範例權重 0.7 和 0.3。
這些分數並非經校準的相關性機率，而這些權重亦非
有證據支持的最佳選擇。以確定性的產品 ID 作為平分時的排序準則，可令
相同分數的排名保持穩定。

固定的混合查詢著重清晰度，並適用於小型資料集上的精確評估。
它並不聲稱能有效率地使用 HNSW 擷取候選項目。對於較大型的資料，請先比較
按租戶篩選的候選集合、倒數排名融合及精確基準，
再決定是否改變檢索行為。倒數排名融合會根據每個項目在清單中的位置，
合併各項排名；召回率則量度搜尋找到多少相關
項目。請在套用 RLS 篩選後評估召回率。

## 推薦相關產品

`recommend_products(store_id, product_id, limit)` 會在相同的店舖內容中讀取種子產品的向量，
查詢相似產品，並排除種子產品。
來自其他店舖的產品 ID 不會繞過 RLS 或應用程式的店舖
檢查。缺少嵌入向量時會明確回報錯誤。

搜尋會傳回來源產品 ID、名稱、描述及相似度。主機
可將這些資料用作檢索增強生成的上下文，並附上引文
，同時將指令與/資料分開。此範例不會虛構聊天模型
部署，也不會在沒有提示的情況下將搜尋結果傳送至第二個 provider。

## 實踐

準備一組小型相關性資料：查詢文字、獲授權的店舖、預期產品，
以及刻意加入的不相關項目。比較固定上限下語義及混合搜尋的召回率、
延遲及 provider 成本。包括沒有結果的情況，以及沒有
向量的店舖。切勿根據模擬的 provider 回應聲稱這些量度結果。

先從 `solution` 執行 provider 配接器測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

測試應可在沒有失敗的情況下完成；測試會使用注入的 provider。
即時資料匯入後，請核實向量數量、/每間店舖的維度，並使用執行階段角色執行搜尋
。請將實際模型/部署/版本及日期與
量度結果一併記錄。

檢查你是否理解：如果 provider 嵌入向量失敗，搜尋會傳回
錯誤，而非捏造結果。即時相關性比較需要使用相容的模型及維度設定
產生的真實向量。

## 學到的內容

有效的檢索需要相容的向量、租戶隔離，以及經量度的
相關性。 [上一課：工具開發](../06-Tools/README.md) |
[下一課：測試與除錯](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
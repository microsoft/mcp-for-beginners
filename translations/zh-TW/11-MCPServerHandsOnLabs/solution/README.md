# 零售資料庫與檢索解決方案

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 **CPython 3.13.17**, **mcp 2.3.0**, 以及選用的 **Inspector 2.18.0**.
這是供
[所有 13 個 module 11 實驗](../README.md)使用的共用可執行應用程式。請從
[介紹](../00-Introduction/README.md)開始，然後使用本指南進行設定。
每個實驗需 45–90 分鐘，不含設定、下載和佈建。

## 您將建置的內容

此應用程式提供唯讀的健康狀態、結構描述、銷售摘要、語意/混合式搜尋，
以及推薦工具。伺服器使用官方的 `MCPServer` 路由器。
用戶端會明確透過 `mode="2026-07-28"`進行探索。若未選取商店
則會使用多輪往返請求 (MRTR)：伺服器會要求輸入，而用戶端
會使用回應重試。測試會檢查實際 stdio 傳輸上的已完成與需要輸入結果
。

正式環境使用 PostgreSQL/pgvector 和 Microsoft Foundry 中的 Azure OpenAI。
測試只會透過建構函式注入，替換這些外部界線。
正式環境沒有模擬切換選項、假的向量備援、任意 SQL 工具，
也沒有未經驗證的 HTTP 接聽程式。

## 不使用外部服務執行

在 PowerShell 中從儲存庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認 Python 顯示 `3.13.17`。在 macOS/和 Linux 上，請改用
`.venv/bin/python` 以及對應的 shell 語法。

測試需求包含執行階段需求。所有直接的執行階段
版本都已固定於 [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)。測試需求
也會安裝 PostgreSQL 剖析器，以檢查 SQL 語法。不需要雲端登入、
資料庫、Docker daemon、付費服務或桌面主機。

若未提供 `TEST_DATABASE_URL` ，就會明確略過一項即時資料庫測試。
成功的離線執行不會有失敗的測試；略過測試不會驗證 RLS。
離線替身是僅供測試使用的程式碼，位於 `tests/fakes.py` 和
`tests/stdio_server.py`；請勿將它們作為正式環境伺服器啟動。

## 設定實際應用程式

請檢視 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example)。如有需要，可複製到本機，但請注意
Python 不會自動載入 `.env` 。請透過 shell
或主機提供這些值。絕不可提交已填入內容的連線字串或權杖。

| 設定 | 意義 |
| --- | --- |
| `DATABASE_URL` | 受限、受密碼保護的 asyncpg PostgreSQL DSN；不是佈建用的/超級使用者登入 |
| `ALLOWED_STORES` | 由受信任的本機操作員選取、以逗號分隔的商店 ID，例如 `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 搜尋/資料擷取前可不設定：不含專案路徑的 HTTPS 資源端點 |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 您實際使用且相容的嵌入部署名稱 |
| `EMBEDDING_DIMENSIONS` | `1536`，需與結構描述和介接器相符 |
| `INGEST_DATABASE_URL` | 僅供操作員使用的資料擷取 DSN；絕不可提供給 MCP 主機 |
| `TEST_DATABASE_URL` | 選擇性啟用的種子資料暫用資料庫，使用受限的執行階段登入 |

這是 **本機 stdio 信任界線**. 請勿接受 `ALLOWED_STORES` 來自
工具呼叫者、用戶端中繼資料或未經驗證的 HTTP 標頭。若要提供遠端/多使用者
服務，請先完成 [額外的授權設計](../02-Security/README.md)
再公開接聽程式。

## 佈建 PostgreSQL

請使用新的專用暫用資料庫，確保已提供 pgvector，並設定適當的
密碼/TLS/網路設定。請以佈建操作員身分套用
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 一次，接著套用 [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
請依照 [資料庫實驗](../04-Database/README.md) 中的角色/密碼步驟操作。

結構描述會建立僅供 SELECT 使用的 `mcp_reader` 角色，並對所有租戶
資料表強制啟用 RLS。請提供應用程式一個繼承此角色的獨立非擁有者登入。絕不可
授予它超級使用者、 `BYPASSRLS`寫入權限或任意建立結構描述的權限。
啟動時會拒絕明顯可繞過限制的角色；資料庫授權/和擁有權仍需經過
操作員審查及即時驗證。

種子資料為合成資料，且總額已知：西雅圖雨衣營收為
`"160.00"` ，共兩件；雷德蒙德園藝手套營收為 `"36.00"` ，共三件。
種子指令碼不會捏造任何嵌入向量。

## 使用實際相依服務執行

提供 `DATABASE_URL` 和 `ALLOWED_STORES=seattle` 後，請執行：

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

在遮蔽的提示中輸入完整的執行階段 DSN，例如
`postgresql://zava_app:<password>@<host>:5432/zava_lab` 並填入您實際使用的
密碼和主機。請依 PostgreSQL 連線 URI 的要求，對密碼中的保留字元進行百分比編碼。請勿將憑證貼入受版本控制的
檔案或問題回報中。
。
產生的環境變數可由此程序及其
子程序讀取；請使用受信任的終端機，並在完成後清除變數
`Remove-Item Env:DATABASE_URL`.

用戶端會使用此環境中的 Python 啟動 `server.py`，並明確
進行探索，然後要求取得西雅圖銷售報告。伺服器本身的主機指令是
； `python server.py` 請使用此虛擬環境。
它會等待 MCP stdio 輸入；它不是瀏覽器網址。

只有搜尋和資料擷取需要設定 Foundry。請使用
[搜尋實驗](../07-Semantic-Search/README.md) 授予獨立的提供者
身分存取權，使用 `python ingest.py`產生實際向量，並比較
語意/混合式/與推薦結果。若更換模型，必須相容地
重新擷取資料，而不能混用不同的向量空間。

## 驗證實際 PostgreSQL 隔離

將 `TEST_DATABASE_URL` 設為已填入種子資料的
專用資料庫所使用的受限執行階段登入。然後從 `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

首先設定 `DATABASE_URL` ，請使用上方的遮蔽提示。即時測試需要
存取兩個已填入種子資料的商店，因此請使用實驗 04 的受限資料庫登入，
而非佈建登入。完成即時操作後，請清除這兩個環境變數。
。

此測試不會佈建/或刪除資料庫、建立角色或部署任何項目。
它會檢查沒有內容時實際 RLS 是否拒絕存取、在重複使用的連線上存取兩個商店、
並行操作、回滾清理及遭拒絕的寫入。若未提供 DSN，
pytest 會略過這些檢查；模擬無法證明實際的 RLS 行為。

## 您學到的內容

一個完整一致的應用程式，就能教會您通訊協定路由、安全資料庫存取、檢索
和操作界線，而不必重複撰寫不完整的程式片段。
返回 [課程地圖](../README.md) 或開始閱讀
[介紹](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
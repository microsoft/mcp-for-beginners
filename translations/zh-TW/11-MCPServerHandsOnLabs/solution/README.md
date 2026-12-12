# 零售資料庫與檢索解決方案

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 **CPython 3.13.17**, **mcp 2.3.0**, 以及選用的 **Inspector 2.18.0**.
這是供
[全部 13 個模組 11 實驗使用的共用可執行應用程式](../README.md)。請從
[簡介](../00-Introduction/README.md)開始，然後使用本指南進行設定。
每個實驗需 45–90 分鐘，不含設定、下載與佈建。

## 建置內容

應用程式提供唯讀的健康狀態、結構描述、銷售摘要、語意/混合式搜尋、
以及推薦工具。伺服器使用官方的 `MCPServer` 路由器。
用戶端會明確探索 `mode="2026-07-28"`。若未選取商店
則會使用多輪往返請求 (MRTR)：伺服器會要求輸入，而用戶端會
收到回應後重試。測試會檢查已完成與需要輸入的結果
在實際 stdio 線路上的情況。

正式環境使用 PostgreSQL/pgvector 與 Azure OpenAI in Microsoft Foundry。
測試只透過建構函式注入替換這些外部邊界。
沒有正式環境模擬開關、虛假的向量備援、任意 SQL 工具，
或未經驗證的 HTTP 監聽器。

## 不使用外部服務執行

在 PowerShell 的儲存庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認 Python 顯示 `3.13.17`。在 macOS/和
`.venv/bin/python` Linux 環境中，請改用對應的 shell 語法。

測試需求包含執行階段需求。所有直接執行階段
版本皆固定於 [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)。測試需求
也會安裝 PostgreSQL 剖析器以檢查 SQL 語法。不需要雲端登入、
資料庫、Docker daemon、付費服務或桌面主機。

若未提供 `TEST_DATABASE_URL` ，會明確略過一項即時資料庫測試。若
離線執行成功，則不會有失敗的測試；略過不代表已驗證 RLS。
離線替身是位於 `tests/fakes.py` 和
`tests/stdio_server.py`的測試專用程式碼；請勿將它們作為正式環境伺服器啟動。

## 設定實際應用程式

請檢視 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example)。如有需要可在本機複製，但請注意
Python 不會自動載入 `.env` 。請透過 shell
或主機提供值。絕不要提交已填入的連線字串或權杖。

| 設定 | 意義 |
| --- | --- |
| `DATABASE_URL` | 受限制且受密碼保護的 asyncpg PostgreSQL DSN；不是佈建用/超級使用者登入 |
| `ALLOWED_STORES` | 由受信任的本機操作人員選取、以逗號分隔的商店 ID，例如 `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 搜尋之前為選用/擷取：不含專案路徑的 HTTPS 資源端點 |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 您實際使用的相容嵌入部署名稱 |
| `EMBEDDING_DIMENSIONS` | `1536`，須符合結構描述與介面卡 |
| `INGEST_DATABASE_URL` | 僅供操作人員使用的擷取 DSN；絕不提供給 MCP 主機 |
| `TEST_DATABASE_URL` | 使用受限執行階段登入的選用種子一次性資料庫 |

這是 **本機 stdio 信任邊界**. 請勿接受 `ALLOWED_STORES` 來自
工具呼叫者、用戶端中繼資料或未經驗證的 HTTP 標頭。若要提供遠端/多使用者
服務，請先完成 [額外的授權設計](../02-Security/README.md)
再公開監聽器。

## 佈建 PostgreSQL

使用新的專用一次性資料庫，並提供 pgvector 與適當的
密碼/TLS/網路組態。以佈建操作人員身分套用
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 一次，接著套用 [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
請依照 [資料庫實驗](../04-Database/README.md) 中的角色/密碼設定步驟。

結構描述會建立僅供 SELECT 使用的 `mcp_reader` 角色，並對所有租戶
資料表強制啟用 RLS。請讓應用程式使用繼承此角色的另一個非擁有者登入。絕不要
授予它超級使用者、 `BYPASSRLS`、寫入權限或任意建立結構描述的權限。
啟動時會拒絕明顯可繞過限制的角色；資料庫授權/所有權仍需
操作人員審查與即時驗證。

種子資料為合成資料，且總額已知：西雅圖雨衣營收為
`"160.00"` 兩件；雷德蒙德園藝手套營收為 `"36.00"` 三件。
種子指令碼不會虛構任何嵌入向量。

## 使用真實相依項目執行

若已提供 `DATABASE_URL` 和 `ALLOWED_STORES=seattle` ，請執行：

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

在遮罩提示字元輸入完整執行階段 DSN，例如
`postgresql://zava_app:<password>@<host>:5432/zava_lab` 使用您實際的
密碼與主機。依 PostgreSQL 連線 URI 的規定，必要時請對保留字元進行百分比編碼。不要將憑證貼入受版本控制的
檔案或問題回報中。
產生的環境變數可供此程序及其
子程序讀取；請使用受信任的終端機，並在完成後清除
。
`Remove-Item Env:DATABASE_URL`.

用戶端會使用此環境的 Python 啟動 `server.py`，明確地
進行探索，並要求西雅圖銷售報告。伺服器本身的主機命令為
本身的主機命令為 `python server.py` （使用此虛擬環境）。
它會等待 MCP stdio 輸入；這不是瀏覽器網址。

只有搜尋與擷取需要 Foundry 設定。請使用
[搜尋實驗](../07-Semantic-Search/README.md) 授予個別提供者
身分存取權，使用 `python ingest.py`產生真實向量，並比較
語意/混合式/與推薦結果。變更模型時必須相容地
重新擷取資料，而不是混用不同的向量空間。

## 驗證真實 PostgreSQL 隔離

將 `TEST_DATABASE_URL` 設定為已填入種子資料的
專用資料庫的受限執行階段登入。接著從 `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

先設定 `DATABASE_URL` （使用上述遮罩提示字元）。即時測試需要
存取兩個已填入種子資料的商店，因此請使用實驗 04 的受限資料庫登入
而非佈建登入。完成即時練習後，請清除兩個環境變數。
完成即時練習後，請清除兩個環境變數。

測試不會佈建/／刪除資料庫、建立角色或部署任何項目。
它會檢查沒有內容時的實際 RLS 拒絕、在重複使用的連線上存取兩個商店、
並行作業、復原清理，以及遭拒的寫入。若未提供 DSN，
pytest 會略過這些檢查；模擬無法證明實際的 RLS 行為。

## 學習成果

一個完整一致的應用程式，就能教授通訊協定路由、安全的資料庫存取、檢索，
以及作業邊界，無須重複不完整的程式碼片段。
返回 [課程地圖](../README.md) 或開始閱讀
[簡介](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
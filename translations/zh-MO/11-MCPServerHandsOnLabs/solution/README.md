# 零售資料庫及檢索方案

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 **CPython 3.13.17**, **mcp 2.3.0**, 以及可選用的 **Inspector 2.18.0**.
這是以下項目共用的可執行應用程式：
[全部 13 個 module 11 實驗](../README.md)開始閱讀
[介紹](../00-Introduction/README.md)，然後使用本指南進行設定。
每個實驗需時 45–90 分鐘，不包括設定、下載及佈建時間。

## 您將建立的內容

應用程式會提供唯讀的健康狀態、結構描述、銷售摘要、語義/混合式搜尋，
以及推薦工具。伺服器使用官方 `MCPServer` 路由器。
用戶端會明確探索 `mode="2026-07-28"`。未選擇商店時
會使用多輪往返請求 (MRTR)：伺服器會要求輸入，而用戶端
會連同回應重試。測試會檢查實際 stdio 通訊上的已完成及需要輸入結果
。

生產環境使用 PostgreSQL/pgvector 及 Microsoft Foundry 中的 Azure OpenAI。
測試只會透過建構函式注入，替換這些外部邊界。
不設生產環境模擬開關、虛假向量後備方案、任意 SQL 工具，
或未經驗證的 HTTP 監聽器。

## 無需外部服務即可執行

在 PowerShell 的儲存庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認 Python 顯示 `3.13.17`。在 macOS/及 Linux 上，請替換為
`.venv/bin/python` 及相應的 shell 語法。

測試需求包括執行階段需求。所有直接執行階段
版本均已固定於 [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)。測試需求
亦會安裝 PostgreSQL 剖析器以檢查 SQL 語法。不需要雲端登入、
資料庫、Docker daemon、付費服務或桌面主機。

若沒有 `TEST_DATABASE_URL` ，會明確略過一項即時資料庫測試。一次
成功的離線執行不會有失敗測試；略過該測試並不會驗證 RLS。
離線模擬程式是位於 `tests/fakes.py` 及
`tests/stdio_server.py`的僅供測試程式碼；請勿將它們作為生產伺服器啟動。

## 設定實際應用程式

查看 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example)。如有需要，可複製到本機，但請注意，
Python 不會自動載入 `.env` 。請透過 shell
或主機提供這些值。切勿提交已填入內容的連線字串或 token。

| 設定項目 | 意義 |
| --- | --- |
| `DATABASE_URL` | 受限制且受密碼保護的 asyncpg PostgreSQL DSN；不可使用佈建用/超級使用者登入 |
| `ALLOWED_STORES` | 由受信任的本機操作員選取、以逗號分隔的商店 ID，例如 `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 搜尋/擷取之前為可選設定：不含專案路徑的 HTTPS 資源端點 |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 相容 embedding 部署的實際名稱 |
| `EMBEDDING_DIMENSIONS` | `1536`，須符合 schema 及 adapter |
| `INGEST_DATABASE_URL` | 僅供操作員使用的擷取 DSN；絕不提供給 MCP 主機 |
| `TEST_DATABASE_URL` | 使用受限制的執行階段登入，選擇加入載入種子資料的一次性資料庫 |

這是一個 **本機 stdio 信任邊界**. 請勿接受 `ALLOWED_STORES` 來自
工具呼叫者、用戶端中繼資料或未經驗證的 HTTP 標頭。若要提供遠端/多用戶
服務，請先完成 [額外的授權設計](../02-Security/README.md)
才公開監聽器。

## 佈建 PostgreSQL

使用一個全新、專用的一次性資料庫，確保可使用 pgvector，並配置適當的
密碼/TLS/網絡設定。作為佈建操作員，套用
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 一次，然後套用 [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
請按照 [資料庫實驗](../04-Database/README.md) 的角色/密碼設定步驟操作。

結構描述會建立僅具 SELECT 權限的 `mcp_reader` 角色，並對所有租戶
資料表強制啟用 RLS。讓應用程式使用繼承此角色的獨立非擁有者登入。切勿
授予它超級使用者權限、 `BYPASSRLS`、寫入權限或任意建立 schema 的權限。
啟動時會拒絕明顯可繞過限制的角色；資料庫授權/擁有權仍須由
操作員審查及即時驗證。

種子資料為合成資料，總額已知：西雅圖雨衣收入為
`"160.00"` 兩件；雷德蒙德園藝手套收入為 `"36.00"` 三件。
種子指令碼不會虛構任何 embedding。

## 使用實際相依服務執行

提供 `DATABASE_URL` 及 `ALLOWED_STORES=seattle` 後，執行：

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

在遮蔽輸入提示中輸入完整執行階段 DSN，例如
`postgresql://zava_app:<password>@<host>:5432/zava_lab` 使用您實際的
密碼及主機。按 PostgreSQL 連線 URI 的要求，對密碼中的保留字元進行百分比編碼。不要將認證資料貼入受版本控制的
檔案或問題回報。
產生的環境變數可由此程序及其
子程序讀取；請使用可信任的終端機，並在完成後清除
。
`Remove-Item Env:DATABASE_URL`.

用戶端會使用此環境的 Python 啟動 `server.py`，並明確
探索伺服器，並要求西雅圖銷售報告。伺服器本身的主機命令是
伺服器本身是 `python server.py` 使用此虛擬環境。
它會等待 MCP stdio 輸入；這不是瀏覽器 URL。

只有搜尋及擷取需要 Foundry 設定。請使用
[搜尋實驗](../07-Semantic-Search/README.md) 授予獨立 provider
身分存取權，使用 `python ingest.py`產生實際向量，並比較
語義/混合式/推薦結果。更改模型時，必須使用相容設定
重新擷取，而非混合不同向量空間。

## 驗證實際 PostgreSQL 隔離

將 `TEST_DATABASE_URL` 設為已填入種子資料的
專用資料庫的受限制執行階段登入。然後從 `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

先使用上方的遮蔽提示設定 `DATABASE_URL` 。即時測試需要
權限以存取兩個已填入種子資料的商店，因此請使用實驗 04 中的受限制資料庫登入
，而非佈建登入。完成即時練習後，請清除這兩個環境變數。
完成即時練習後，請清除這兩個環境變數。

測試不會佈建或/刪除資料庫、建立角色或部署任何項目。
它會檢查沒有上下文時實際 RLS 的拒絕行為、重用連線時的兩個商店、
並行操作、回滾清理及遭拒的寫入。若沒有 DSN，
pytest 會略過這些檢查；模擬程式無法證明實際 RLS 行為。

## 您學到的內容

單一協調一致的應用程式，可教授通訊協定路由、安全資料庫存取、檢索，
以及操作邊界，而無需重複不完整的程式碼片段。
返回 [課程地圖](../README.md) 或開始閱讀
[介紹](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
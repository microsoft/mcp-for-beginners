# 零售資料庫與檢索方案

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

請使用 **CPython 3.13.17**, **mcp 2.3.0**, 以及可選的 **Inspector 2.18.0**.
這是以下項目共用的可執行應用程式：
[第 11 模組的全部 13 個實驗](../README.md)。請先閱讀
[簡介](../00-Introduction/README.md)，然後使用本指南進行設定。
每個實驗需時 45–90 分鐘，不包括設定、下載及佈建所需時間。

## 您將建立的內容

應用程式會提供唯讀的健康狀態、結構描述、銷售摘要、語義/混合搜尋，
以及推薦工具。伺服器使用官方的 `MCPServer` 路由器。
用戶端會明確探索 `mode="2026-07-28"`。如果沒有選擇商店
，則會使用多輪往返請求 (MRTR)：伺服器會要求輸入，而用戶端
會連同回應重試。測試會檢查實際 stdio 線路上的已完成及需要輸入結果
。

正式環境使用 PostgreSQL/pgvector 和 Microsoft Foundry 中的 Azure OpenAI。
測試只會透過建構函式注入，替換這些外部邊界。
正式環境沒有模擬切換選項、虛假的向量備援、任意 SQL 工具，
亦沒有未經驗證的 HTTP 接聽程式。

## 無須外部服務即可執行

在 PowerShell 中，從儲存庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認 Python 顯示 `3.13.17`。在 macOS/及 Linux 上，請改用
`.venv/bin/python` 及相應的殼層語法。

測試需求包括執行時需求。所有直接執行時相依項目的
版本均已固定在 [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)中。測試需求
亦會安裝 PostgreSQL 剖析器，以檢查 SQL 語法。無須雲端登入、
資料庫、Docker daemon、付費服務或桌面主機。

若未提供 `TEST_DATABASE_URL` ，則會明確略過一項即時資料庫測試。成功的離線執行不會有失敗測試；略過測試不會驗證 RLS。
成功的離線執行不會有失敗測試；略過測試不會驗證 RLS。
離線假物件是位於 `tests/fakes.py` 及
`tests/stdio_server.py`中的僅供測試程式碼；請勿將它們作為正式環境伺服器啟動。

## 設定實際應用程式

請查看 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example)。如有需要，可在本機複製一份，但請注意，
Python 不會 `.env` 自動載入。請透過殼層
或主機提供這些值。切勿提交已填入內容的連線字串或權杖。

| 設定 | 含義 |
| --- | --- |
| `DATABASE_URL` | 受限制且受密碼保護的 asyncpg PostgreSQL DSN；並非佈建用/超級使用者登入 |
| `ALLOWED_STORES` | 由受信任的本機操作員選取、以逗號分隔的商店 ID，例如 `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 在搜尋/資料擷取之前可選填：不含專案路徑的 HTTPS 資源端點 |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 您實際使用且相容的嵌入部署名稱 |
| `EMBEDDING_DIMENSIONS` | `1536`，須與結構描述及介接器相符 |
| `INGEST_DATABASE_URL` | 僅供操作員使用的資料擷取 DSN；絕不會提供給 MCP 主機 |
| `TEST_DATABASE_URL` | 選擇性使用受限制的執行時登入資料連線至已植入種子資料的一次性資料庫 |

這是 **本機 stdio 信任邊界**. 請勿接受 `ALLOWED_STORES` 來自
工具呼叫者、用戶端中繼資料或未經驗證的 HTTP 標頭。若要提供遠端/多用戶
服務，請先完成 [額外的授權設計](../02-Security/README.md)
才可公開接聽程式。

## 佈建 PostgreSQL

使用全新、專用的一次性資料庫，並確保可使用 pgvector，且具備適當的
密碼/TLS/網絡設定。請以佈建操作員身分，套用
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 一次，然後套用 [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
請按照 [資料庫實驗](../04-Database/README.md) 中的角色/密碼設定步驟操作。

結構描述會建立一個僅具 SELECT 權限的 `mcp_reader` 角色，並對所有租戶
資料表強制啟用 RLS。請讓應用程式使用繼承此角色的獨立非擁有者登入。切勿
授予其超級使用者權限， `BYPASSRLS`、寫入權限或任意建立結構描述的權限。
啟動時會拒絕明顯可繞過限制的角色；資料庫權限/及擁有權仍須由
操作員檢查並透過即時環境驗證。

種子資料是合成資料，已知總額如下：西雅圖雨衣收入為
`"160.00"` （兩件）；雷德蒙德園藝手套收入為 `"36.00"` （三件）。
種子指令碼不會虛構嵌入向量。

## 使用實際相依服務執行

提供 `DATABASE_URL` 和 `ALLOWED_STORES=seattle` 後，請執行：

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

在遮罩提示字元處輸入完整的執行時 DSN，例如
`postgresql://zava_app:<password>@<host>:5432/zava_lab` 並使用您實際的
密碼及主機。請按 PostgreSQL 連線 URI 的要求，對密碼中的保留字元進行百分比編碼。請勿將憑證貼到受版本控制的
檔案或問題回報中。
請勿將憑證貼到受版本控制的檔案或問題回報中。
產生的環境變數可由此程序及其子程序讀取；請使用可信任的終端機，並在完成後
清除該變數
`Remove-Item Env:DATABASE_URL`.

用戶端會使用此環境中的 Python 啟動 `server.py`，明確
進行探索，並要求取得西雅圖銷售報告。伺服器本身的主機指令為
，使用此虛擬環境。 `python server.py` 伺服器會等待 MCP stdio 輸入；它不是瀏覽器網址。
伺服器會等待 MCP stdio 輸入；它不是瀏覽器網址。

只有搜尋及資料擷取需要 Foundry 設定。請使用
[搜尋實驗](../07-Semantic-Search/README.md) 授予獨立的提供者
身分存取權，使用 `python ingest.py`產生實際向量，並比較
語義/混合/推薦結果。變更模型後，必須重新擷取資料，不能混用不同的向量空間。
變更模型後，必須重新擷取資料，不能混用不同的向量空間。

## 驗證實際 PostgreSQL 隔離

將 `TEST_DATABASE_URL` 設為已植入種子資料的專用
資料庫之受限制執行時登入。然後從 `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

首先使用上方的遮罩提示字元設定 `DATABASE_URL` 。即時測試需要
存取兩個已植入種子資料的商店，因此請使用實驗 04 的受限制資料庫登入
而非佈建登入。完成即時練習後，請清除兩個環境變數。
完成即時練習後，請清除兩個環境變數。

此測試不會佈建/或刪除資料庫、建立角色，亦不會部署任何內容。
此測試會檢查在沒有內容時實際的 RLS 拒絕行為、重用連線時對兩個商店的操作、並行作業、回滾清理，以及遭拒的寫入操作。沒有 DSN 時，
pytest 會略過這些檢查；模擬物件無法證明實際的 RLS 行為。
pytest 會略過這些檢查；模擬物件無法證明實際的 RLS 行為。

## 您學到的內容

一個完整連貫的應用程式，便能教授協定路由、安全資料庫存取、檢索
及營運邊界，而無須重複提供不完整的程式碼片段。
返回 [課程地圖](../README.md) 或開始閱讀
[簡介](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 零售資料庫及檢索方案

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 **CPython 3.13.17**, **mcp 2.3.0**, 及選用 **Inspector 2.18.0**.
這是以下內容共用的可執行應用程式：
[全部 13 個第 11 模組實驗](../README.md)。先從
[介紹](../00-Introduction/README.md)開始，然後使用本指南進行設定。
每個實驗需時 45–90 分鐘，不包括設定、下載和佈建時間。

## 你將建置的內容

應用程式會提供唯讀的健康狀態、結構描述、銷售摘要、語義/混合式搜尋，
以及推薦工具。伺服器使用官方 `MCPServer` 路由器。
用戶端會明確探索 `mode="2026-07-28"`。如果沒有選取商店
，便會使用多輪往返要求 (MRTR)：伺服器會要求輸入資料，而用戶端會
以回應重試。測試會檢查實際 stdio 傳輸上的已完成及需要輸入的結果
。

正式環境使用 PostgreSQL/pgvector 及 Microsoft Foundry 中的 Azure OpenAI。
測試只會透過建構函式注入，替換這些外部邊界。
正式環境沒有模擬切換開關、假向量後備方案、任意 SQL 工具，
或未經驗證的 HTTP 接聽程式。

## 無需外部服務即可執行

在 PowerShell 中，從儲存庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認 Python 顯示 `3.13.17`。在 macOS/和 Linux 上，請改用
`.venv/bin/python` 及相應的 Shell 語法。

測試需求包括執行時需求。所有直接執行時
版本都已在 [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)中固定。測試需求
亦會安裝 PostgreSQL 剖析器，以檢查 SQL 語法。無需雲端登入、
資料庫、Docker daemon、付費服務或桌面主機。

如果沒有 `TEST_DATABASE_URL` ，便會明確略過一次即時資料庫測試。一次
成功的離線執行不會有失敗的測試；略過測試並不會驗證 RLS。
離線模擬程式是位於 `tests/fakes.py` 和
`tests/stdio_server.py`中的測試專用程式碼；請勿將它們作為正式伺服器啟動。

## 設定正式應用程式

查看 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example)。如有需要，可在本機複製一份，但請注意
Python 不會自動載入 `.env` 。請透過 Shell
或主機提供相關值。切勿提交已填入內容的連線字串或權杖。

| 設定項目 | 含義 |
| --- | --- |
| `DATABASE_URL` | 受限制且受密碼保護的 asyncpg PostgreSQL DSN；並非佈建/超級使用者登入資料 |
| `ALLOWED_STORES` | 由受信任的本機操作員選取、以逗號分隔的商店 ID，例如 `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 搜尋前可選填/擷取：不含專案路徑的 HTTPS 資源端點 |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 你實際使用的相容嵌入部署名稱 |
| `EMBEDDING_DIMENSIONS` | `1536`，須符合結構描述和介接器 |
| `INGEST_DATABASE_URL` | 僅供操作員使用的擷取 DSN；絕不會提供給 MCP 主機 |
| `TEST_DATABASE_URL` | 使用受限制執行時登入資料的選用種子臨時資料庫 |

這是一個 **本機 stdio 信任邊界**. 不要接受 `ALLOWED_STORES` 來自
工具呼叫者、用戶端中繼資料或未經驗證的 HTTP 標頭。若要提供遠端/多用戶
服務，請先完成 [額外的授權設計](../02-Security/README.md)
，再公開接聽程式。

## 佈建 PostgreSQL

使用全新的專用臨時資料庫，確保可使用 pgvector，並設定適當的
密碼/TLS/網絡設定。由佈建操作員執行，套用
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 一次，然後套用 [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
請按照 [資料庫實驗](../04-Database/README.md) 中的角色/密碼步驟操作。

結構描述會建立一個僅能執行 SELECT 的 `mcp_reader` 角色，並在所有租戶
資料表上強制啟用 RLS。請讓應用程式使用繼承此角色的獨立非擁有者登入資料。絕不要
授予它超級使用者、 `BYPASSRLS`寫入權限或任意建立結構描述的權限。
啟動時會拒絕明顯可繞過限制的角色；資料庫授權/擁有權仍須由
操作員審查並進行即時驗證。

種子資料是合成資料，已知總額如下：西雅圖雨褸的收益為
`"160.00"` ，共售出兩件；雷德蒙德園藝手套的收益為 `"36.00"` ，共售出三件。
種子指令碼不會虛構嵌入向量。

## 使用真實相依項目執行

提供 `DATABASE_URL` 和 `ALLOWED_STORES=seattle` 後，執行：

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

在遮蔽輸入的提示中輸入完整的執行時 DSN，例如
`postgresql://zava_app:<password>@<host>:5432/zava_lab` 並使用你實際的
密碼和主機。請按照 PostgreSQL 連線 URI 的要求，將密碼中的保留字元百分比編碼。不要將憑證貼到受版本控制的
檔案或問題中。
此程序產生的環境變數可供此程序及其
子程序讀取；請使用受信任的終端機，並在完成後清除該變數，方法是
使用
`Remove-Item Env:DATABASE_URL`.

用戶端會使用此環境的 Python 來啟動 `server.py`，明確地
進行探索，並要求取得西雅圖銷售報告。伺服器本身的主機指令是
，使用此虛擬環境。 `python server.py` 它會等待 MCP stdio 輸入；它不是瀏覽器網址。
只有搜尋和擷取需要 Foundry 設定。請使用

搜尋實驗
[以授予獨立供應者](../07-Semantic-Search/README.md) 身分存取權、使用
產生真實向量，並比較 `python ingest.py`語義
混合式/推薦結果。變更模型後，必須重新擷取資料，並使用相容的/向量空間，不要混用。
。

## 驗證真實 PostgreSQL 隔離

將 `TEST_DATABASE_URL` 設為已完成種子資料載入的專用
資料庫所使用的受限制執行時登入資料。然後從 `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

執行。先使用上方的遮蔽提示設定 `DATABASE_URL` 。即時測試需要
存取兩間種子商店的權限，因此請使用實驗 04 的受限制資料庫登入資料，
而非佈建登入資料。完成即時練習後，請清除這兩個環境變數。
。

此測試不會佈建/或刪除資料庫、建立角色或部署任何項目。
它會檢查沒有內容時真實的 RLS 拒絕行為、重用連線時的兩間商店、
並行作業、回滾清理及被拒絕的寫入操作。如果沒有 DSN，
pytest 會略過這些檢查；模擬程式無法證明真實的 RLS 行為。

## 你學到的內容

一個完整一致的應用程式，便能涵蓋協定路由、安全資料庫存取、檢索
及操作邊界，無需重複使用不完整的程式碼片段。
返回 [課程地圖](../README.md) 或開始閱讀
[介紹](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
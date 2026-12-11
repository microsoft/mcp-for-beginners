# 零售資料庫及檢索方案

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 **CPython 3.13.17**, **mcp 2.3.0**, 及可選用的 **Inspector 2.18.0**.
這是以下項目共用的可執行應用程式：
[全部 13 個第 11 模組實驗](../README.md)。請先閱讀
[介紹](../00-Introduction/README.md)，然後使用本指南進行設定。
每個實驗需時 45–90 分鐘，不包括設定、下載及佈建。

## 你將會建置的內容

應用程式提供唯讀的健康狀態、結構描述、銷售摘要、語意/混合式搜尋，
以及推薦工具。伺服器使用官方的 `MCPServer` 路由器。
用戶端會明確探索 `mode="2026-07-28"`。如果未有選擇商店，
就會使用多輪往返請求 (MRTR)：伺服器會要求輸入資料，而用戶端會
連同回應重試。測試會檢查實際 stdio 線路上的已完成及需要輸入結果
。

正式環境使用 PostgreSQL/pgvector 及 Microsoft Foundry 中的 Azure OpenAI。
測試只會透過建構函式注入來替換這些外部邊界。
正式環境沒有模擬切換選項、假的向量後備方案、任意 SQL 工具，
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

確認 Python 顯示 `3.13.17`。在 macOS/或 Linux 上，請改用
`.venv/bin/python` 及相應的 shell 語法。

測試需求包括執行階段需求。所有直接執行階段
版本均已固定在 [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)。測試需求
亦會安裝 PostgreSQL 剖析器，以檢查 SQL 語法。無需雲端登入、
資料庫、Docker daemon、付費服務或桌面主機。

若未有 `TEST_DATABASE_URL` ，系統會明確略過一項即時資料庫測試。一次
成功的離線執行不會有失敗測試；略過測試並不能驗證 RLS。
離線模擬程式是 `tests/fakes.py` 及
`tests/stdio_server.py`中的僅供測試程式碼；不要將它們用作正式環境伺服器。

## 設定實際應用程式

檢視 [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example)。如有需要，可複製到本機，但請注意
Python 不會自動載入 `.env` 。請透過 shell
或主機提供相關值。切勿提交已填入內容的連線字串或權杖。

| 設定 | 含義 |
| --- | --- |
| `DATABASE_URL` | 受限制並受密碼保護的 asyncpg PostgreSQL DSN；不是佈建用的/超級使用者登入資料 |
| `ALLOWED_STORES` | 由受信任的本機操作員選取、以逗號分隔的商店 ID，例如 `seattle` |
| `AZURE_OPENAI_ENDPOINT` | 搜尋前可選擇不設定/匯入：不含專案路徑的 HTTPS 資源端點 |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | 你實際使用的相容嵌入部署名稱 |
| `EMBEDDING_DIMENSIONS` | `1536`，並須符合結構描述及配接器 |
| `INGEST_DATABASE_URL` | 僅供操作員使用的匯入 DSN；絕不可提供給 MCP 主機 |
| `TEST_DATABASE_URL` | 使用受限制的執行階段登入資料、並選擇啟用的種子資料庫；資料庫可隨時棄置 |

這是 **本機 stdio 信任邊界**. 不要接受 `ALLOWED_STORES` 來自
工具呼叫者、用戶端中繼資料或未經驗證的 HTTP 標頭。若要提供遠端/多用戶
服務，請先完成 [額外的授權設計](../02-Security/README.md)
才公開接聽程式。

## 佈建 PostgreSQL

使用一個全新、專用且可棄置的資料庫，確保可使用 pgvector，並設定適當的
密碼、/TLS 及/網絡設定。以佈建操作員身分，套用
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 一次，然後套用 [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
請依照 [資料庫實驗](../04-Database/README.md) 中的角色/及密碼設定步驟操作。

結構描述會建立一個只可執行 SELECT 的 `mcp_reader` 角色，並強制對所有租戶
資料表啟用 RLS。為應用程式提供一個繼承此角色的獨立非擁有者登入帳戶。切勿
授予它超級使用者、 `BYPASSRLS`、寫入權限或任意建立結構描述的權限。
啟動程序會拒絕明顯可繞過限制的角色；資料庫權限/擁有權仍須經過
操作員審核及即時驗證。

種子資料是合成資料，且總額已知：西雅圖雨衣的收入為
`"160.00"` （兩件）；雷德蒙德園藝手套的收入為 `"36.00"` （三件）。
種子指令碼不會虛構任何嵌入向量。

## 使用實際相依項目執行

提供 `DATABASE_URL` 及 `ALLOWED_STORES=seattle` 後，請執行：

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

在遮蔽輸入的提示中輸入完整的執行階段 DSN，例如
`postgresql://zava_app:<password>@<host>:5432/zava_lab` 使用你實際的
密碼及主機。按 PostgreSQL 連線 URI 的要求，對密碼中的保留字元進行百分比編碼。不要將憑證貼到受版本控制的
檔案或問題追蹤項目中。
環境變數
可供此程序及其
子程序讀取；請使用受信任的終端機，並在完成後清除該變數，方法是執行
`Remove-Item Env:DATABASE_URL`.

用戶端會使用此環境的 Python 啟動 `server.py`，並明確
探索伺服器，然後要求西雅圖銷售報告。伺服器本身的主機指令是
，使用此虛擬環境。 `python server.py` 它會等待 MCP stdio 輸入；它不是瀏覽器 URL。
只有搜尋及匯入需要 Foundry 設定。請使用

搜尋實驗
[授予獨立供應者](../07-Semantic-Search/README.md) 身分存取權，並使用
產生真實向量，再比較 `python ingest.py`結果。模型變更後，必須重新匯入相容資料，
語意/混合式/及推薦結果。切勿混合不同向量空間。
重新匯入，而不是混合向量空間。

## 驗證實際 PostgreSQL 隔離

將 `TEST_DATABASE_URL` 設為已完成種子資料的專用資料庫所使用的受限制執行階段登入帳戶。然後從
執行。首先使用上方的遮蔽提示設定 `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

。即時測試需要 `DATABASE_URL` 存取兩個已填入種子資料的商店，因此請使用實驗 04 的受限制資料庫登入帳戶，
而非佈建登入帳戶。完成即時練習後，請清除兩個環境變數。
即時練習結束後，請清除兩個環境變數。
測試不會佈建

、刪除資料庫、建立角色或部署任何內容。/它會檢查沒有上下文時實際的 RLS 拒絕行為、在重用的連線上存取兩個商店、
並行操作、回滾清理及遭拒的寫入。若沒有 DSN，
pytest 會略過這些檢查；模擬程式無法證明實際的 RLS 行為。
你學到的內容

## 同一個完整的應用程式可教授通訊協定路由、安全的資料庫存取、檢索，

以及操作邊界，而無需複製不完整的程式碼片段。
返回
課程地圖 [，或開始閱讀](../README.md) 介紹
[。](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 驗證證據

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

驗證日期： **2026-12-03 UTC**. 環境：Windows x64、隔離環境
**CPython 3.13.17** 虛擬環境，官方 **mcp 2.3.0**.

## 重現檢查

從 `11-MCPServerHandsOnLabs/solution`，執行：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

此虛擬環境是使用選定的 CPython 3.13.17
直譯器建立的。使用一般 pip 安裝相依套件，且
憑證驗證成功；此前 uv 套件下載的 TLS 交握失敗。
未使用任何全域套件或略過 TLS 驗證的旗標。

## 觀察到的證據

| 檢查項目 | 結果與範圍界線 |
| --- | --- |
| 還原相依套件 | PASS：在新的隔離環境中使用鎖定的需求套件完成 |
| 預設 pytest 測試套件 | PASS： **39 個通過、1 個略過**, 並將警告視為錯誤 (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`)；不再有 SDK 棄用警告 |
| 相依套件一致性 | PASS： `python -m pip check` 未回報任何損壞的需求套件 |
| Python 編譯 | PASS：執行階段原始碼與測試皆可編譯 |
| Markdown lint | PASS：markdownlint-cli2 0.24.2、17 個 Markdown 檔案、零項問題；長表格/程式碼行由模組的限定範圍設定排除 |
| PowerShell 範例 | PASS：所有 PowerShell 程式碼區塊皆由原生 PowerShell 剖析器解析；僅因語法可解析，不代表已執行外部命令 |
| 官方 SDK 工具路由 | PASS：涵蓋全部五個工具、兩種搜尋模式、驗證、拒絕的儲存區、取消與相依性錯誤案例；明確的線路探索會驗證/採用伺服器回應並斷言所選版本 |
| Stdio JSON-RPC | PASS：探索、必要結果型別、不支援版本錯誤 `-32022`、資源不存在錯誤 `-32602`、MRTR、操作員日誌寫入 stderr，以及即使提供 `logLevel` 也不會發出協定日誌通知 |
| 資料庫邊界 | PASS：使用注入的連線池，涵蓋交易區域的租用戶脈絡、繫結的 SQL 值、復原/發生錯誤或取消時釋放資源 |
| 提供者邊界 | PASS：使用實際 HTTP 用戶端與注入的傳輸，涵蓋部署、範圍、請求本文、向量驗證及已遮蔽的失敗資訊 |
| 文件範例 | Python 原始碼摘錄與 SQL/設定語法/形狀檢查已納入預設 pytest 測試套件；這些檢查並非外部服務執行 |
| Inspector 2.17.0 | PASS：現代版 `tools/list` 和 `tools/call` 針對實際 stdio 應用程式路由器的全部五個工具/使用僅供測試的外部相依套件 |

Inspector 是從官方 2.17.0 版原始碼建置，來源位於
`2069a1a4d8c777360621f4c90c04017012bd5fae`，使用 Node.js **26.14.0**.
這是 <strong>原始碼建置的互通性證據</strong>, 並非聲稱已安裝
已發布的 npm 成品。CLI 呼叫使用應用程式的 Python
直譯器與
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`，以及
`--connect-timeout 15000`。接著以 `--method tools/call`,
其 `--tool-name`呼叫每個工具，並明確指定 `--tool-args-json`.

SDK 已將其日誌通知輔助函式標示為棄用 (SEP-2577)。
應用程式不再呼叫此函式：報告工具會透過 Python 的
模組，將已清理的列數記錄到 stderr。變更前，測試套件會 `logging` 從輔助函式呼叫
發出四則 `MCPDeprecationWarning` 訊息；現在將
警告視為錯誤時，測試套件也能順利通過。stdio 線路測試會斷言，即使請求提供
也不會傳送 `notifications/message` ，且會出現 stderr 行，並且不會
`io.modelcontextprotocol/logLevel`，也不會出現持續性的日誌層級變更。
存在持續性的日誌層級變更。

### 2026-12-04 日誌變更重新驗證

測試套件於 2026-12-04 UTC 使用 CPython 3.13.17 與鎖定的相依套件重新執行，
`mcp 2.3.0`. `httpx2` 解析為 **2.16.2** 而非鎖定的
**2.17.0**: 可連線的套件索引最高只提供 2.16.2，而 PyPI 檔案
主機在該電腦上的 TLS 交握失敗。 `mcp 2.3.0` 只要求
`httpx2>=2.10.0`，但確切的 **2.17.0 固定版本在此尚未驗證** 。未使用
略過 TLS 驗證的旗標或全域安裝。Inspector <strong>並未</strong> 因應
此日誌變更而重新執行；上方的 Inspector 證據早於此變更。

## 固定模式探索回歸測試

SDK 2.3.0 會為 `Client(mode="2026-07-28")`;
`session.discover()` 預先載入合成的探索結果，因此可以不送出請求就回傳該結果。範例與
通訊協定測試現在會呼叫 `send_discover("2026-07-28")`、驗證原始回應
為 `DiscoverResult`、採用該回應，並檢查 `session.protocol_version`.

新的範例進入點回歸測試在原始用戶端上失敗：
測試觀察到沒有送出探索請求。使用修正後的用戶端，透過
實際 SDK 路由後，測試便會通過。針對協定、stdio 與文件的重點檢查結果為
**24 個通過** (當時有四則 SDK 日誌輔助函式警告，現已移除):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

完整測試套件已重新執行，結果如上。較早的 Inspector 證據
仍屬獨立結果；Python 用戶端修正後未重新執行 Inspector。

## 明確標示為尚未驗證

- **即時 PostgreSQL/pgvector/RLS:** 未設定已植入測試資料的資料庫。
  `test_live_database.py` 會明確略過，不會將 `TEST_DATABASE_URL`.
  模擬物件與 SQL 剖析器的結果當作 RLS 證明。
- **Foundry:** 沒有即時端點、部署或 Azure 認證；實際資料擷取、
  提供者授權、相似度品質、延遲與配額行為皆未驗證。
- **VS Code:** 未進行桌面互動或精確的主機建置互通性測試。
- **容器:** 未執行 Docker 建置/或基底映像檔/平台驗證。
- **雲端:** 未進行 Azure 部署、HTTP 授權伺服器/閘道測試、
  PostgreSQL HA/容錯移轉、Application Insights 接收驗證，或雲端成本測量。
- **負載/備份:** 未進行正式環境規模的效能基準測試或即時備份/還原測試。

這些是具備明確前置條件的外部驗收測試，並非
讓可執行的 MCP 應用程式繼續使用較舊通訊協定的理由。
[課程/原始碼對照表](../README.md) 會區分實作內容與引導式
操作員工作。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
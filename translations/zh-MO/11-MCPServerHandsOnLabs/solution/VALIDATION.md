# 驗證證據

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

驗證日期： **2026-12-03 UTC**. 環境：Windows x64，隔離式
**CPython 3.13.17** 虛擬環境，官方 **mcp 2.3.0**.

## 重現檢查

在 `11-MCPServerHandsOnLabs/solution`中使用：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

虛擬環境是使用選定的 CPython 3.13.17
直譯器建立的。uv 套件下載的 TLS 握手失敗後，依賴項仍透過一般 pip 及
憑證驗證成功安裝。
沒有使用全域套件或略過 TLS 驗證的旗標。

## 觀察所得證據

| 檢查項目 | 結果及界限 |
| --- | --- |
| 還原依賴項 | PASS：在全新隔離環境中使用固定版本的 requirements |
| 預設 pytest 測試套件 | PASS： **39 個通過，1 個略過**, 並將警告視為錯誤 (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`)；不再有 SDK 棄用警告 |
| 依賴項一致性 | PASS： `python -m pip check` 沒有回報損壞的 requirements |
| Python 編譯 | PASS：執行階段原始碼及測試均可編譯 |
| Markdown lint | PASS：markdownlint-cli2 0.24.2，17 個 Markdown 檔案，零個問題；長表格/程式碼行由模組的局部設定豁免 |
| PowerShell 範例 | PASS：所有 PowerShell 程式碼區塊均可由原生 PowerShell 剖析器剖析；外部命令不會僅因可剖析而執行 |
| 官方 SDK 工具路由 | PASS：涵蓋全部五項工具、兩種搜尋模式、驗證、拒絕的儲存庫、取消及依賴項錯誤情況；明確線路探索驗證/會採用伺服器回應並斷言所選版本 |
| Stdio JSON-RPC | PASS：探索、必要結果類型、不支援的版本錯誤 `-32022`、缺少資源錯誤 `-32602`、MRTR、操作員日誌寫入 stderr，以及即使提供 `logLevel` 也不會發出協定日誌通知 |
| 資料庫界限 | PASS：使用注入的 pool：交易局部租戶內容、已繫結的 SQL 值、回滾/發生錯誤或取消時釋放 |
| 供應商界限 | PASS：使用真實 HTTP 用戶端及注入的傳輸：部署、範圍、請求本文、向量驗證及已遮蔽的錯誤 |
| 文件範例 | Python 原始碼摘錄及 SQL/設定語法/形狀檢查在預設 pytest 測試套件中執行；這些並非外部服務執行 |
| Inspector 2.17.0 | PASS：現代版 `tools/list` 及 `tools/call` 針對真實 stdio 應用程式的全部五項工具/路由器，使用僅供測試的外部依賴項 |

Inspector 是從官方 2.17.0 版本原始碼建置，位於
`2069a1a4d8c777360621f4c90c04017012bd5fae`，使用 Node.js **26.14.0**.
這是 <strong>原始碼建置互通性證據</strong>, 並非聲稱已安裝
已發佈的 npm 成品。CLI 呼叫使用了應用程式的 Python
直譯器及
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`，以及
`--connect-timeout 15000`。之後每項工具均以 `--method tools/call`,
其 `--tool-name`及明確的 `--tool-args-json`.

SDK 將其日誌通知輔助函式標記為已棄用 (SEP-2577)。
應用程式不再呼叫它：報告工具會透過 Python 的
模組將已清理的行數記錄至 stderr。這項變更之前，測試套件 `logging` 因呼叫該輔助函式而
發出四則 `MCPDeprecationWarning` 訊息；現在將
警告視為錯誤時，測試亦可順利通過。stdio 線路測試會斷言，即使請求提供
也不會傳送 `notifications/message` ，並會檢查 stderr 行是否出現，以及沒有
`io.modelcontextprotocol/logLevel`，
持續性的日誌級別變更。

### 2026-12-04 日誌變更的重新驗證

測試套件於 2026-12-04 UTC 使用 CPython 3.13.17 及固定版本重新執行，
`mcp 2.3.0`. `httpx2` 解析為 **2.16.2** 而非固定版本
**2.17.0**: 可連線的套件索引只提供至 2.16.2，而 PyPI 檔案
無法在該電腦完成 TLS 握手。 `mcp 2.3.0` 只要求
`httpx2>=2.10.0`，但確切的 **2.17.0 固定版本在此未獲驗證** 。沒有使用
略過 TLS 驗證的旗標或全域安裝。Inspector <strong>沒有</strong> 因這項
日誌變更而重新執行；上述 Inspector 證據是在變更之前取得。

## 固定模式探索回歸問題

SDK 2.3.0 會預先載入合成探索資料，供 `Client(mode="2026-07-28")`;
`session.discover()` 使用，並可不傳送請求而直接回傳。範例及
協定測試現在會呼叫 `send_discover("2026-07-28")`，驗證原始回應
為 `DiscoverResult`，採用該回應，並檢查 `session.protocol_version`.

新的範例進入點回歸測試在原始用戶端上失敗：
測試沒有觀察到探索請求。使用修正後的用戶端，透過
真實 SDK 路由後，測試便會通過。針對協定、stdio 及文件的重點檢查結果為
**24 個通過** (當時仍有四則 SDK 日誌輔助函式警告，現已移除):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

完整測試套件已重新執行，結果如上。較早的 Inspector 證據
仍屬獨立證據；這項 Python 用戶端修正沒有重新執行 Inspector。

## 明確未驗證項目

- **即時 PostgreSQL/pgvector/RLS:** 沒有已設定且已植入測試資料的資料庫。
  `test_live_database.py` 會明確略過，且不會 `TEST_DATABASE_URL`.
  不會將模擬及 SQL 剖析器視為 RLS 證明。
- **Foundry:** 沒有即時端點、部署或 Azure 憑證；真實資料擷取、
  供應商授權、相似度品質、延遲及配額行為均未經驗證。
- **VS Code:** 沒有桌面互動或針對確切主機組建的互通性測試。
- **容器:** 沒有執行 Docker 組建/或基礎映像/平台驗證。
- **雲端:** 沒有 Azure 部署、HTTP 授權伺服器/閘道測試、
  PostgreSQL HA/容錯移轉、Application Insights 接收確認或雲端成本測量。
- **負載/備份:** 沒有生產規模基準測試或即時備份/還原測試。

這些是有明確前置條件的外部驗收工作，並非將可執行的 MCP 應用程式
繼續保留在較舊協定上的理由。
[課程/原始碼對照表](../README.md) 會區分實作與指引式
操作員工作。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 驗證證據

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

驗證日期： **2026-12-03 UTC**. 環境：Windows x64，隔離
**CPython 3.13.17** 虛擬環境，官方 **mcp 2.3.0**.

## 重現檢查

在 `11-MCPServerHandsOnLabs/solution`中使用：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

虛擬環境使用所選的 CPython 3.13.17
直譯器建立。使用一般 pip 成功安裝相依項目，並啟用
憑證驗證；此前 uv 套件下載的 TLS 握手失敗。
沒有使用全域套件或略過 TLS 驗證的旗標。

## 觀察到的證據

| 檢查項目 | 結果及範圍 |
| --- | --- |
| 還原相依項目 | 通過：在全新的隔離環境中使用固定版本的需求項目 |
| 預設 pytest 測試套件 | 通過： **39 個通過，1 個略過**, 並將警告視為錯誤 (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`)；已沒有 SDK 棄用警告 |
| 相依項目一致性 | 通過： `python -m pip check` 報告沒有損壞的需求項目 |
| Python 編譯 | 通過：執行階段原始碼及測試均可編譯 |
| Markdown lint | 通過：markdownlint-cli2 0.24.2，17 個 Markdown 檔案，零問題；長表格/程式碼行由模組的限定範圍設定豁免 |
| PowerShell 範例 | 通過：所有 PowerShell 程式碼區塊均由原生 PowerShell 剖析器解析；外部命令不會僅因成功解析便執行 |
| 官方 SDK 工具路由 | 五個工具、兩種搜尋模式、驗證、拒絕的儲存區、取消及相依項目錯誤案例全部通過；明確的線上探索會驗證/採用伺服器回應並斷言所選版本 |
| Stdio JSON-RPC | 通過：探索、必要的結果類型、不支援的版本錯誤 `-32022`、資源不存在錯誤 `-32602`、MRTR、操作員記錄寫入 stderr，以及即使提供 `logLevel` 亦不會發出協定記錄通知 |
| 資料庫邊界 | 使用注入的集區通過：交易本地租戶內容、繫結的 SQL 值、回滾/發生錯誤及取消時釋放資源 |
| 提供者邊界 | 使用真實 HTTP 用戶端及注入的傳輸通過：部署、範圍、要求本文、向量驗證及經編輯的失敗資訊 |
| 文件範例 | Python 原始碼摘錄及 SQL/設定語法/形狀檢查會在預設 pytest 測試套件中執行；這些不是外部服務執行 |
| Inspector 2.17.0 | 通過：現代 `tools/list` 及 `tools/call` 五個工具均使用測試專用的外部相依項目，對真實 stdio 應用程式/路由器進行測試 |

Inspector 由官方 2.17.0 發佈版本的原始碼建置，位於
`2069a1a4d8c777360621f4c90c04017012bd5fae`，使用 Node.js **26.14.0**.
這是 <strong>原始碼建置的互通性證據</strong>, 並非聲稱已安裝
已發佈的 npm 成品。CLI 呼叫使用應用程式的 Python
直譯器及
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`，以及
`--connect-timeout 15000`。之後會呼叫每個工具，並使用 `--method tools/call`,
其 `--tool-name`及明確的 `--tool-args-json`.

SDK 將其記錄通知 helper 標記為已棄用 (SEP-2577)。
應用程式已不再呼叫它：報告工具會透過 Python 的
模組將經清理的列數記錄至 stderr。此前此變更 `logging` 測試套件會輸出四條
由 helper 呼叫產生的 `MCPDeprecationWarning` 訊息；現在將
警告視為錯誤時，測試便可乾淨地通過。stdio 線上測試會斷言
即使要求提供了 `notifications/message` ，也不會傳送；同時會出現 stderr 行，而且不會有
`io.modelcontextprotocol/logLevel`存在，並且不會
持續變更記錄級別。

### 2026-12-04 記錄變更的重新驗證

測試套件於 2026-12-04 UTC 使用 CPython 3.13.17 及固定版本的
`mcp 2.3.0`. `httpx2` 解析為 **2.16.2** 而非固定版本的
**2.17.0**: 當時可連線的套件索引只提供至 2.16.2，而 PyPI 檔案
主機與該電腦進行 TLS 握手時失敗。 `mcp 2.3.0` 只要求
`httpx2>=2.10.0`，但確切的 **2.17.0 固定版本尚未驗證** 此處。沒有使用
略過 TLS 驗證的旗標或全域安裝。Inspector <strong>沒有</strong> 因這項記錄變更而重新執行
；以上 Inspector 證據是在該變更之前取得。

## 固定模式探索回歸問題

SDK 2.3.0 會預先載入 `Client(mode="2026-07-28")`;
`session.discover()` 的合成探索資料，因此可在不傳送要求的情況下回傳。範例及
協定測試現在會呼叫 `send_discover("2026-07-28")`、驗證原始回應
為 `DiscoverResult`、採用該回應，並檢查 `session.protocol_version`.

新的範例進入點回歸測試在原本的用戶端上失敗：
測試觀察到沒有探索要求。使用修正後的用戶端，透過
真實 SDK 路由便可通過。針對性的協定、stdio 及文件檢查結果為
**24 個通過** (當時有四則 SDK 記錄 helper 警告，現已移除):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

其後以以上結果重新執行完整測試套件。較早的 Inspector 證據
仍然獨立；Python 用戶端修正後沒有重新執行 Inspector。

## 明確未經驗證的項目

- **即時 PostgreSQL/pgvector/RLS:** 沒有已設定並預先填入資料的測試資料庫。
  `test_live_database.py` 會明確略過，且不會將 `TEST_DATABASE_URL`.
  模擬及 SQL 剖析器視為 RLS 證明。
- **Foundry:** 沒有即時端點、部署或 Azure 憑證；實際資料匯入、
  提供者授權、相似度品質、延遲及配額行為均未經驗證。
- **VS Code:** 沒有桌面互動或針對確切主機建置版本的互通性測試。
- **容器:** 沒有執行 Docker 建置/或基礎映像/平台驗證。
- **雲端:** 沒有 Azure 部署、HTTP 授權伺服器/閘道測試、
  PostgreSQL HA/容錯移轉、Application Insights 接收確認或雲端成本量度。
- **負載/備份:** 沒有大規模生產環境基準測試或即時備份/還原測試。

這些是有明確先決條件的外部驗收工作，而不是
讓可執行的 MCP 應用程式繼續使用舊版協定的理由。此
[課程/原始碼對照表](../README.md) 區分了實作工作與指引式
操作員工作。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
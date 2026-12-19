# 驗證證據

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

驗證日期： **2026-12-03 UTC**. 環境：Windows x64，隔離式
**CPython 3.13.17** 虛擬環境，官方 **mcp 2.3.0**.

## 重現檢查

從 `11-MCPServerHandsOnLabs/solution`開始，使用：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

虛擬環境使用所選的 CPython 3.13.17
直譯器建立。依賴項已透過一般 pip 成功安裝，並啟用
憑證驗證；此前 uv 套件下載的 TLS 握手失敗。
未使用全域套件或略過 TLS 驗證的旗標。

## 觀察到的證據

| 檢查項目 | 結果及界限 |
| --- | --- |
| 還原依賴項 | 通過：在使用固定需求項目的全新隔離環境中完成 |
| 預設 pytest 測試套件 | 通過： **39 項通過，1 項略過**, 並將警告視為錯誤 (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`)；不再有 SDK 棄用警告 |
| 依賴項一致性 | 通過： `python -m pip check` 未回報任何不符合要求的項目 |
| Python 編譯 | 通過：執行階段原始碼及測試均可編譯 |
| Markdown lint | 通過：markdownlint-cli2 0.24.2，17 個 Markdown 檔案，零問題；長表格/程式碼行由模組的限定設定豁免檢查 |
| PowerShell 範例 | 通過：所有 PowerShell 程式碼區塊均由原生 PowerShell 剖析器解析；僅因語法可解析，並不代表已執行外部命令 |
| 官方 SDK 工具路由 | 五項工具、兩種搜尋模式、驗證、拒絕的儲存區、取消及依賴項錯誤案例均通過；明確的線路探索會驗證/採用伺服器回應並斷言所選版本 |
| Stdio JSON-RPC | 通過：探索、必要的結果類型、不支援的版本錯誤 `-32022`、缺少資源錯誤 `-32602`、MRTR、操作員記錄寫入 stderr，以及即使提供 `logLevel` ，也不會發出協定記錄通知 |
| 資料庫界限 | 使用注入的連線池通過：交易本地租戶內容、繫結的 SQL 值、回滾/發生錯誤或取消時釋放連線 |
| 提供者界限 | 使用真實 HTTP 用戶端及注入的傳輸通過：部署、範圍、請求本文、向量驗證及已遮蔽的失敗資訊 |
| 文件範例 | Python 原始碼摘錄及 SQL/設定語法/形狀檢查均在預設 pytest 測試套件中執行；這些並非外部服務執行 |
| Inspector 2.17.0 | 通過：新版本 `tools/list` 及 `tools/call` 針對真實 stdio 應用程式路由器中的五項工具/（外部依賴項僅用於測試） |

Inspector 是從位於
`2069a1a4d8c777360621f4c90c04017012bd5fae`的官方 2.17.0 發佈原始碼建置，使用 Node.js **26.14.0**.
這是 <strong>原始碼建置互通性證據</strong>, 而非聲稱已安裝
已發佈的 npm 套件。CLI 呼叫使用應用程式的 Python
直譯器及
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`，並使用
`--connect-timeout 15000`。然後逐一呼叫每項工具，並使用 `--method tools/call`,
其 `--tool-name`，以及明確的 `--tool-args-json`.

SDK 將其記錄通知 helper 標記為已棄用 (SEP-2577)。
應用程式不再呼叫它：報告工具透過 Python 的
模組將已清理的列數記錄至 stderr。此變更之前，測試套件 `logging` 會
由 helper 呼叫發出四則 `MCPDeprecationWarning` 訊息；現在將
警告視為錯誤時，測試套件可以順利通過。stdio 線路測試會斷言，即使請求提供
，也不會傳送 `notifications/message` ；亦會檢查 stderr 行有否出現，以及是否沒有
`io.modelcontextprotocol/logLevel`，亦會檢查 stderr 行有否出現，以及是否沒有
持續性的記錄層級變更。

### 2026-12-04 記錄變更重新驗證

測試套件於 2026-12-04 UTC 使用 CPython 3.13.17 及固定的
`mcp 2.3.0`. `httpx2` 解析為 **2.16.2** 而非固定的
**2.17.0**: 可連線的套件索引只提供至 2.16.2，而 PyPI 檔案
主機在該電腦上 TLS 握手失敗。 `mcp 2.3.0` 只要求
`httpx2>=2.10.0`，但確切的 **2.17.0 固定版本在此尚未驗證** 。沒有使用
略過 TLS 驗證的旗標或全域安裝。Inspector <strong>沒有</strong> 因這項記錄變更而重新執行
；以上 Inspector 證據早於此變更。

## 固定模式探索回歸問題

SDK 2.3.0 會預先載入供 `Client(mode="2026-07-28")`;
`session.discover()` 使用的合成探索結果，因此毋須傳送請求便可回傳。範例及
協定測試現在會呼叫 `send_discover("2026-07-28")`、驗證原始回應
作為 `DiscoverResult`採用該回應，並檢查 `session.protocol_version`.

新的範例入口點回歸測試在原始用戶端上失敗：
測試未觀察到探索請求。修正後的用戶端透過
真實 SDK 路由後，測試便會通過。針對性的協定、stdio 及文件檢查結果為
**24 項通過** (當時仍有四則 SDK 記錄 helper 警告，現已移除):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

完整測試套件已重新執行，結果如上。較早的 Inspector 證據
仍然獨立；Python 用戶端修正後並未重新執行 Inspector。

## 明確未驗證的項目

- **即時 PostgreSQL/pgvector/RLS:** 沒有已設定且已植入測試資料的資料庫。
  `test_live_database.py` 會明確略過，不會以 `TEST_DATABASE_URL`.
  模擬及 SQL 剖析器的結果不會被視為 RLS 證明。
- **Foundry:** 沒有即時端點、部署或 Azure 認證；真實資料匯入、
  提供者授權、相似度品質、延遲及配額行為均未驗證。
- **VS Code:** 沒有桌面互動或針對確切主機建置版本的互通性測試。
- **容器:** 沒有執行 Docker 建置/或基礎映像/平台驗證。
- **雲端:** 沒有 Azure 部署或 HTTP 授權伺服器/閘道測試、
  PostgreSQL 高可用性/容錯移轉、Application Insights 接收確認或雲端成本量度。
- **負載/備份:** 沒有生產規模基準測試或即時備份/還原測試。

這些是有明確先決條件的外部驗收工作，並非
讓可執行的 MCP 應用程式繼續使用舊版協定的理由。
[課程/原始碼對照表](../README.md) 會區分實作與引導式
操作員工作。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 驗證證據

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

驗證日期： **2026-12-03 UTC**. 環境：Windows x64，隔離式
**CPython 3.13.17** 虛擬環境、官方 **mcp 2.3.0**.

## 重現檢查

從 `11-MCPServerHandsOnLabs/solution`使用：

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

虛擬環境是使用選定的 CPython 3.13.17
直譯器建立的。使用一般 pip 並啟用
憑證驗證，成功安裝相依套件；先前 uv 套件下載的 TLS 交握失敗。
未使用任何全域套件或略過 TLS 驗證的旗標。

## 觀察到的證據

| 檢查項目 | 結果與範圍 |
| --- | --- |
| 還原相依套件 | 通過：在新的隔離環境中使用鎖定的需求項目 |
| 預設 pytest 測試套件 | 通過： **39 項通過，1 項略過**, 並將警告視為錯誤 (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`)；不再有 SDK 棄用警告 |
| 相依套件一致性 | 通過： `python -m pip check` 未回報任何損壞的需求項目 |
| Python 編譯 | 通過：執行階段原始碼與測試皆可編譯 |
| Markdown lint | 通過：markdownlint-cli2 0.24.2，17 個 Markdown 檔案，零問題；長表格/程式碼行由模組的範圍設定排除檢查 |
| PowerShell 範例 | 通過：所有 PowerShell 程式碼區塊皆由原生 PowerShell 剖析器剖析；命令即使能剖析，也不代表有執行外部命令 |
| 官方 SDK 工具路由 | 五個工具、兩種搜尋模式、驗證、拒絕的儲存區、取消及相依套件錯誤案例皆通過；明確的線路探索會驗證/採用伺服器回應並確認所選版本 |
| Stdio JSON-RPC | 通過：探索、必要的結果類型、不支援的版本錯誤 `-32022`、缺少資源錯誤 `-32602`、MRTR、操作人員記錄寫入 stderr，且即使提供 `logLevel` 也不會傳送協定記錄通知 |
| 資料庫界線 | 使用注入的 pool 通過：交易區域的租用戶內容、繫結的 SQL 值、復原/發生錯誤與取消時釋放資源 |
| 提供者界線 | 使用實際 HTTP 用戶端和注入的傳輸通過：部署、範圍、請求本文、向量驗證及已遮蔽的失敗資訊 |
| 文件範例 | Python 原始碼摘錄與 SQL/設定語法/形狀檢查皆在預設 pytest 測試套件中執行；這些並非外部服務執行結果 |
| Inspector 2.17.0 | 通過：現代版 `tools/list` 與 `tools/call` 在實際 stdio app 路由器上對五個工具進行檢查，外部相依套件僅供測試使用/的路由器，外部相依套件僅供測試使用 |

Inspector 是從官方 2.17.0 版原始碼建置，位於
`2069a1a4d8c777360621f4c90c04017012bd5fae`，使用 Node.js **26.14.0**.
這是 <strong>以原始碼建置進行互通性測試的證據</strong>, 並非宣稱已安裝
已發布的 npm 成品。CLI 呼叫使用 app 的 Python
直譯器以及
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`，並使用
`--connect-timeout 15000`。接著各工具皆以 `--method tools/call`,
其 `--tool-name`及明確的 `--tool-args-json`.

SDK 已將其記錄通知輔助函式標記為已棄用 (SEP-2577)。
應用程式不再呼叫該函式：報告工具會透過 Python 的
模組將已清理的資料列數寫入 stderr。這項變更之前，測試套件 `logging` 透過輔助函式呼叫發出四則
訊息；現在將 `MCPDeprecationWarning` 警告視為錯誤時，測試可順利通過。stdio 線路測試會確認
即使請求提供
也不會傳送 `notifications/message` ，stderr 行會出現，且不存在
`io.modelcontextprotocol/logLevel`任何持續性的記錄層級變更。
不存在任何持續性的記錄層級變更。

### 2026-12-04 記錄變更重新驗證

測試套件於 2026-12-04 UTC 使用 CPython 3.13.17 及鎖定的相依套件重新執行
`mcp 2.3.0`. `httpx2` 解析為 **2.16.2** 而非鎖定的
**2.17.0**: 可連線的套件索引僅提供至 2.16.2，而 PyPI 檔案
主機在該機器上 TLS 交握失敗。 `mcp 2.3.0` 僅要求
`httpx2>=2.10.0`，但確切的 **2.17.0 鎖定版本在此未經驗證** 。未使用
略過 TLS 驗證的旗標或全域安裝。Inspector <strong>未</strong> 針對
這項記錄變更重新執行；上方的 Inspector 證據是在此變更之前取得。

## 固定模式探索回歸測試

SDK 2.3.0 會預先載入 `Client(mode="2026-07-28")`;
`session.discover()` 的合成探索結果，因此無須傳送請求即可傳回。範例和
協定測試現在會呼叫 `send_discover("2026-07-28")`、驗證原始回應
為 `DiscoverResult`、採用該回應，並確認 `session.protocol_version`.

新的範例進入點回歸測試在原始用戶端上失敗：
測試觀察到沒有發出探索請求。使用修正後的用戶端，透過
實際 SDK 路由即可通過。針對協定、stdio 和文件的重點檢查結果為
**24 項通過** (當時有四則 SDK 記錄輔助函式警告，現已移除):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

完整測試套件已重新執行，結果如上。較早取得的 Inspector 證據
仍具獨立性；這次 Python 用戶端修正未重新執行 Inspector。

## 明確未驗證項目

- **即時 PostgreSQL/pgvector/RLS:** 未設定已填入測試資料的資料庫。
  `test_live_database.py` 會明確略過，不會將 `TEST_DATABASE_URL`.
  Mock 和 SQL 剖析器結果視為 RLS 證明。
- **Foundry:** 沒有即時端點、部署或 Azure 認證；實際資料擷取、
  提供者授權、相似度品質、延遲與配額行為皆未經驗證。
- **VS Code:** 沒有桌面互動或精確的主機建置互通性測試。
- **容器:** 未執行 Docker 建置/或基礎映像/平台驗證。
- **雲端:** 沒有 Azure 部署、HTTP 授權伺服器/閘道測試、
  PostgreSQL HA/容錯移轉、Application Insights 接收確認或雲端成本估算。
- **負載/備份:** 沒有生產規模基準測試或即時備份/還原測試。

這些是有明確先決條件的外部驗收作業，並非讓可執行的 MCP app 繼續使用舊版協定的理由。
課程
[課程/原始碼對照表](../README.md) 區分實作與引導式
操作人員的工作。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
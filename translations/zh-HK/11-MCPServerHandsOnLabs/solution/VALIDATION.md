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
直譯器建立。依賴項使用一般 pip 成功安裝，並啟用
憑證驗證；uv 的套件下載 TLS 握手失敗後改用此方式。
沒有使用全域套件或略過 TLS 驗證的旗標。

## 觀察到的證據

| 檢查項目 | 結果及界線 |
| --- | --- |
| 還原依賴項 | 通過：在全新的隔離環境中使用已鎖定的 requirements |
| 預設 pytest 測試套件 | 通過： **39 個通過，1 個略過**, 並將警告視為錯誤 (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`)；已沒有 SDK 棄用警告 |
| 依賴項一致性 | 通過： `python -m pip check` 沒有回報任何損壞的依賴項 |
| Python 編譯 | 通過：執行階段原始碼及測試均可編譯 |
| Markdown lint | 通過：markdownlint-cli2 0.24.2，17 個 Markdown 檔案，零個問題；長表格/程式碼行由模組的限定設定豁免檢查 |
| PowerShell 範例 | 通過：所有 PowerShell 程式碼區塊均以原生 PowerShell 剖析器剖析；外部命令不會只因為能夠剖析便被執行 |
| 官方 SDK 工具路由 | 五個工具、兩種搜尋模式、驗證、拒絕的儲存項目、取消及依賴項錯誤案例全部通過；明確的 wire discovery 會驗證/採用伺服器回應並斷言所選版本 |
| Stdio JSON-RPC | 通過：探索、必要的結果類型、不支援版本錯誤 `-32022`、缺少資源錯誤 `-32602`、MRTR、在 stderr 上記錄操作員日誌，而且即使提供 `logLevel` 也不會發出協定日誌通知 |
| 資料庫界線 | 使用注入的 pool 通過：交易本機租戶內容、繫結 SQL 值、回復/發生錯誤及取消時釋放資源 |
| Provider 界線 | 使用真正的 HTTP 用戶端及注入的傳輸通過：部署、範圍、請求本文、向量驗證及已隱去敏感資料的失敗資訊 |
| 文件範例 | Python 原始碼摘錄及 SQL/設定語法/形狀檢查已納入預設 pytest 測試套件；這些檢查並非外部服務執行 |
| Inspector 2.17.0 | 通過：現代版 `tools/list` 及 `tools/call` 適用於使用測試專用外部依賴項的真正 stdio app router 中全部五個工具/測試專用外部依賴項 |

Inspector 是從官方 2.17.0 發佈原始碼建置，位於
`2069a1a4d8c777360621f4c90c04017012bd5fae`，並使用 Node.js **26.14.0**.
這是 <strong>以原始碼建置的互通性證據</strong>, 而非聲稱已安裝
已發佈的 npm 套件。CLI 呼叫使用 app 的 Python
直譯器及
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`，以及
`--connect-timeout 15000`。之後以每個工具呼叫 `--method tools/call`,
其 `--tool-name`，以及明確的 `--tool-args-json`.

SDK 已將其日誌通知輔助函式標示為棄用 (SEP-2577)。
應用程式已不再呼叫它：report 工具會透過 Python 的
模組，在 stderr 記錄經清理的資料列數目。 `logging` 作出此變更前，測試套件會
從輔助函式呼叫發出四則 `MCPDeprecationWarning` 訊息；現在將警告視為錯誤後，測試便能乾淨地通過。stdio wire 測試會斷言
即使請求提供
，也不會傳送 `notifications/message` ，並會顯示 stderr 訊息，而且不存在
`io.modelcontextprotocol/logLevel`的持續性日誌級別變更。
2026-12-04 日誌變更重新驗證

### 測試套件於 2026-12-04 UTC 使用 CPython 3.13.17 及已鎖定的版本重新執行

解析為
`mcp 2.3.0`. `httpx2` 而非已鎖定的 **2.16.2** 2.17.0：可連線的套件索引只提供至 2.16.2，而 PyPI 檔案
**2.17.0**: 主機在該機器上 TLS 握手失敗。
只要求 `mcp 2.3.0` ，但此處
`httpx2>=2.10.0`確切的 **2.17.0 鎖定版本尚未驗證** 。沒有使用
略過 TLS 驗證的旗標或全域安裝。Inspector <strong>沒有</strong> 為這項日誌變更重新執行
；以上 Inspector 證據早於此變更。

## 固定模式探索回歸測試

SDK 2.3.0 會預先載入合成的探索結果，供 `Client(mode="2026-07-28")`;
`session.discover()` 使用，無須傳送請求便可回傳。範例及
通訊協定測試現在會呼叫 `send_discover("2026-07-28")`，驗證原始回應
為 `DiscoverResult`，採用該回應，並檢查 `session.protocol_version`.

新的範例進入點回歸測試在原始用戶端上失敗：
測試觀察到沒有發出探索請求。使用修正後的用戶端，透過
真正的 SDK 路由即可通過。針對性通訊協定、stdio 及文件檢查結果為
**24 個通過** (當時有四則 SDK 日誌輔助函式警告，現已移除):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

完整測試套件已重新執行，結果如上。較早的 Inspector 證據
仍然獨立；Python 用戶端修正後沒有重新執行 Inspector。

## 明確未驗證項目

- **即時 PostgreSQL/pgvector/RLS:** 沒有已設定並載入種子資料的測試資料庫。
  `test_live_database.py` 會明確略過，且不會把 `TEST_DATABASE_URL`.
  Mock 及 SQL 剖析器結果當作 RLS 證據。
- **Foundry:** 沒有即時端點、部署或 Azure 憑證；實際資料匯入、
  Provider 授權、相似度品質、延遲及配額行為均未驗證。
- **VS Code:** 沒有桌面互動或針對特定主機組建的互通性測試。
- **容器:** 沒有執行 Docker 建置/或基礎映像/平台驗證。
- **雲端:** 沒有 Azure 部署、HTTP 授權伺服器/閘道測試，
  PostgreSQL HA/容錯移轉、Application Insights 收件確認或雲端成本量度。
- **負載/備份:** 沒有生產規模基準測試或即時備份/還原測試。

這些是具備明確先決條件的外部驗收工作，並非
讓可執行的 MCP app 繼續使用較舊協定的理由。此
[課程/原始碼對應表](../README.md) 區分了實作與引導式
操作員工作。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
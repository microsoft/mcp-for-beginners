# 測試及除錯

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及選用的 Inspector **2.18.0**.
此 [測試目錄](../../../../11-MCPServerHandsOnLabs/solution/tests) 是可執行的原始碼，並非偽代碼。
預留 45–90 分鐘，不包括設定時間。請先完成
[工具開發](../06-Tools/README.md) 及
[離線設定](../solution/README.md#run-without-external-services).
即時資料庫及供應商檢查需要實驗 04
及 07 中的選用服務；即使沒有這些服務，你仍可完成離線部分。

## 學習目標

- 實作單元及整合測試套件。
- 選擇合適的工具/／資料庫測試界線。
- 除錯協定、應用程式、資料庫及供應商故障。
- 在符合實際情況的負載下驗證效能。
- 使用具體可行的遙測資料監察結果。
- 在 CI 中自動執行確定性檢查。

## 執行離線測試套件

在 `solution`安裝 `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| 測試檔案 | 證據 | 未能證明 |
| --- | --- | --- |
| `test_protocol.py` | 真實的官方用戶端/伺服器路由、所有工具、確定的清單排序、MRTR、驗證、遭拒的儲存區、依賴項錯誤 | 資料庫政策執行 |
| `test_stdio.py` | 真實的 JSON-RPC 子程序傳輸、探索、 `resultType`、版本錯誤、缺少資源錯誤、MRTR，以及不透過協定記錄通知來記錄 stderr | HTTP 授權或主機互通性 |
| `test_database.py` | 交易本機設定、參數綁定、回復/發布合約 | PostgreSQL 強制執行 RLS |
| `test_embeddings.py` | 注入傳輸的真實 HTTP 用戶端、部署/本文/受眾合約、供應商錯誤 | 即時 Foundry 請求 |
| `test_documents.py` | 目前的目標陳述式、Python/SQL 語法、JSON 結構、原始碼摘錄、本機連結 | 雲端/設定的執行時行為 |
| `test_live_database.py` | 已設定時，使用真實受限角色驗證 RLS 及連線池重用 | 雲端 HA 或正式環境規模 |

測試替身會實作外部儲存庫/供應商介面。應用程式
不包含模擬模式或繞過旗標。線路測試架構會執行僅供測試使用的
組合根，並使用相同的工具註冊及真實 SDK。

## 檢查多輪往返行為

手動 MRTR 測試會檢查中間的 `InputRequiredResult`，確認
方法/結構，並使用 `ElicitResult`重試。它亦會測試
未授權的儲存區回應及拒絕/取消結果。JSON-RPC 測試
會透過真實的 stdio 管道觀察相同流程。

測試用戶端會使用目前模式，並明確傳送 `server/discover`,
驗證並採用回應，並檢查所選的協定版本。
迴歸測試會透過真實 SDK 路由執行範例用戶端的進入點
並要求發出探索請求，即使固定模式使用合成的探索快取亦然。
它不會初始化舊版工作階段，也不會單憑套件
版本推斷協定支援。
`input_required` 是中間結果，並非成功完成的報告。

## 另外驗證真實的 PostgreSQL

按照
[實驗 04](../04-Database/README.md)所述佈建及植入專用資料庫。設定 `TEST_DATABASE_URL` 為受限的
執行時登入帳戶，然後執行：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

測試不會建立或刪除資料庫。它不會把超級使用者或
`BYPASSRLS` 憑證視為有效證據。測試會使用單一連線的連線池來
測試內容重用、驗證已知的西雅圖/和雷德蒙德總數、檢查沒有內容時會否拒絕、
強制回復，並嘗試執行被禁止的寫入。

如沒有該 DSN，pytest 會略過即時檢查。測試套件的其餘部分不能
證明 PostgreSQL 曾強制執行 RLS。請使用供測試的一次性植入資料庫，不要
使用正式環境憑證。

## 按界線除錯

先使用 `test_protocol.py` 檢查業務行為，然後使用 `test_stdio.py` 檢查
序列化/及框架。即時測試失敗時，請先使用受限登入帳戶檢查資料庫連線，再啟動 MCP 主機。獨立驗證供應商設定
，並使用經清理的記錄。
」

在 `operation`、儲存庫交易及供應商
配接器中使用中斷點。記錄工具名稱、結果及所需時間，不要記錄輸入值或存取權杖。
讓操作人員可查看 stderr；切勿加入診斷 `print` 呼叫至
stdio 伺服器的 stdout。

伺服器會透過 Python 的 `logging` 模組將記錄寫入 stderr。MCP 協定
記錄功能已於 2026-07-28 棄用，因此範例不會呼叫 SDK 的
記錄通知輔助程式。線路測試會檢查提供
該 `io.modelcontextprotocol/logLevel` 中繼資料鍵的請求仍不會收到
`notifications/message`，操作人員的記錄行會出現在 stderr，而且
stdout 會保持純 JSON-RPC。測試不會呼叫已移除的持續
記錄層級方法。請在將警告視為錯誤的情況下執行測試套件，以證明應用程式沒有使用
已棄用的 SDK 輔助程式：

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## 設計有意義的負載測試

延遲是請求所需的時間。p95 延遲是指 95% 的觀察請求延遲等於或低於此值。連續整合
工作 (CI)
會在有變更時自動執行檢查。

使用合成資料及獨立的負載身分。分階段增加並行量，
同時固定查詢/相關性語料庫。量度 p50/p95/p99 延遲、逾時
率、連線池等候時間、資料庫 CPU/I/O、供應商節流及跨儲存區
正確性。包括取消、供應商 429/5xx、冷快取，以及在另一個儲存區運作時的一個緩慢
查詢。

列明資料集大小、連線池上限、索引設定、硬件/服務級別、
請求組合及觀察時間。快速的模擬工具迴圈是路由
微基準測試，並非正式環境的吞吐量或租戶隔離結果。

## CI 合約

CI 應使用 CPython 3.13.17、安裝 `solution/requirements-test.txt`，並執行
`python -m pytest -q` （來自 `solution`）。若結束代碼非零，工作便應判定為失敗。
預設檢查不需要即時憑證。整合測試憑證應
限制於需明確啟用的受保護工作；不要向不受信任的程式碼公開。

容器建置、雲端部署及 UI 互動是獨立檢查，
而非綠色單元測試所附帶的假設。

## 測試

在僅供測試使用的請求中加入錯誤的儲存區，並在模擬傳輸中加入格式錯誤的供應商
回應。確認兩者都在預期的界線失敗。
然後還原變更並重新執行。記下在真實環境中檢查
各項外部依賴項所需的證據。

檢查你是否理解：測試 `test_database.py` 只會顯示模擬的
交易合約，並非實際的 RLS 強制執行結果。若要檢查政策本身，
則需要執行已設定的即時資料庫測試。

## 你學到的內容

測試只會確立其實際執行所在界線的屬性。
[上一課：語意搜尋](../07-Semantic-Search/README.md) |
[下一課：VS Code 整合](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 測試與除錯

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
該 [測試目錄](../../../../11-MCPServerHandsOnLabs/solution/tests) 是可執行的原始碼，而非偽程式碼。
預留 45–90 分鐘，不含環境設定。請先完成
[工具開發](../06-Tools/README.md) 與
[離線設定](../solution/README.md#run-without-external-services).
即時資料庫與 provider 檢查需要實驗 04
和 07 中的選用服務；沒有這些服務仍可完成離線流程。

## 學習目標

- 實作單元測試與整合測試套件。
- 選擇適當的工具/／資料庫測試界線。
- 除錯通訊協定、應用程式、資料庫與 provider 故障。
- 在符合實際情況的負載下驗證效能。
- 使用可採取行動的遙測資料監控結果。
- 在 CI 中自動執行確定性檢查。

## 執行離線測試套件

在 `solution`之後，安裝 `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| 測試檔案 | 證據 | 無法證明 |
| --- | --- | --- |
| `test_protocol.py` | 真正的官方用戶端/伺服器路由、所有工具、確定的清單順序、MRTR、驗證、遭拒的儲存區、相依性錯誤 | 資料庫原則執行 |
| `test_stdio.py` | 真正的 JSON-RPC 子程序傳輸、探索、 `resultType`、版本錯誤、資源不存在錯誤、MRTR，以及不透過通訊協定記錄通知的 stderr 記錄 | HTTP 授權或主機互通性 |
| `test_database.py` | 交易區域設定、參數繫結、復原/發布合約 | PostgreSQL 強制執行 RLS |
| `test_embeddings.py` | 使用注入式傳輸的真正 HTTP 用戶端、部署/本文/受眾合約、provider 錯誤 | 即時的 Foundry 請求 |
| `test_documents.py` | 目前目標陳述、Python/SQL 語法、JSON 結構、原始碼摘錄、本機連結 | 雲端/組態執行階段行為 |
| `test_live_database.py` | 已設定時，使用真正受限角色的 RLS 與連線集區重複使用 | 雲端 HA 或正式環境規模 |

測試替身實作外部儲存庫/provider 介面。應用程式
不包含模擬模式或略過旗標。線路測試框架會執行僅供測試使用的
組合根，並使用相同的工具註冊與真正的 SDK。

## 檢查多次往返行為

手動 MRTR 測試會檢查中間的 `InputRequiredResult`，確認
方法/結構，並使用 `ElicitResult`重試。測試也會嘗試
未授權的儲存區回應，以及拒絕/取消結果。JSON-RPC 測試會
在真正的 stdio 管線上觀察相同流程。

測試用戶端會使用目前模式，並明確傳送 `server/discover`,
驗證並採用回應，並檢查選取的通訊協定版本。
回歸測試會透過真正的 SDK 路由執行範例用戶端的進入點，
並要求即使固定模式使用合成的探索快取，仍要送出探索請求。
它不會初始化舊版工作階段，也不會只根據套件
版本推斷通訊協定支援情況。
`input_required` 是中間結果，不代表報告已成功完成。

## 另外驗證真正的 PostgreSQL

依照
[實驗 04](../04-Database/README.md)所述佈建並植入專用資料庫。將 `TEST_DATABASE_URL` 設為受限的
執行階段登入帳戶，然後執行：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

測試絕不會建立或刪除資料庫，也不會將超級使用者或
`BYPASSRLS` 憑證視為有效證據。測試會使用單一連線的集區來
測試內容脈絡重複使用、驗證已知的西雅圖/和雷德蒙的總計、檢查無內容脈絡時會遭拒、強制復原，並嘗試執行遭禁止的寫入。
。

若未提供該 DSN，pytest 會略過即時檢查。其餘測試套件無法
證明 PostgreSQL 已強制執行 RLS。請使用可丟棄且已植入資料的資料庫，不要使用
正式環境憑證。

## 依界線除錯

先從 `test_protocol.py` 著手檢查商業邏輯，再使用 `test_stdio.py` 檢查
序列化/框架。若遇到即時執行失敗，請先使用受限登入帳戶檢查資料庫連線，再啟動 MCP 主機。使用核准的工具與經去識別化的記錄，獨立驗證 provider 組態。
。
。

在 `operation`、儲存庫交易與 provider
介面卡中使用中斷點。記錄工具名稱、結果與耗時，不要記錄輸入值或存取權杖。
讓操作人員能看到 stderr；絕不要將診斷 `print` 呼叫加入
stdio 伺服器的 stdout。

伺服器會透過 Python 的 `logging` 模組將記錄寫入 stderr。MCP 通訊協定
記錄功能已在 2026-07-28 棄用，因此範例不會呼叫 SDK 的
記錄通知輔助函式。線路測試會確認，即使請求提供
該 `io.modelcontextprotocol/logLevel` 中繼資料鍵，仍不會收到
`notifications/message`，操作人員的記錄行會出現在 stderr，且
stdout 保持純粹的 JSON-RPC。它不會呼叫已移除的持續性
記錄層級方法。以警告視為錯誤的方式執行測試套件，以證明應用程式未使用
任何已棄用的 SDK 輔助函式：

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## 設計有意義的負載測試

延遲是請求所花費的時間。p95 延遲是觀察到的請求延遲中，95% 小於或等於的數值。持續整合
工作 (CI)
會在變更時自動執行檢查。

使用合成資料與獨立的負載身分。逐步提高並行程度，
同時維持固定的查詢/相關性語料。測量 p50/p95/p99 延遲、逾時
率、連線集區等待時間、資料庫 CPU/I/O、provider 節流，以及跨儲存區
正確性。納入取消、provider 429/與 5xx、快取未命中，以及某個儲存區運作時另一個緩慢的
查詢。

說明資料集大小、連線集區界限、索引組態、硬體/與服務層級、
請求組成及觀察時長。快速的模擬工具迴圈是路由
微基準測試，不能代表正式環境的處理量或租戶隔離結果。

## CI 合約

CI 應使用 CPython 3.13.17、安裝 `solution/requirements-test.txt`，並執行
`python -m pytest -q` ，來源為 `solution`。結束代碼非零時，工作應判定失敗。
預設檢查不需要即時憑證。請將整合測試憑證
限制在選擇性執行且受保護的工作中；不要將憑證暴露給不受信任的程式碼。

容器建置、雲端部署與 UI 操作是獨立檢查，
而非綠燈單元測試所附帶的假設。

## 實際測試

在僅供測試的請求中加入錯誤的儲存區，並在模擬傳輸中加入格式錯誤的 provider
回應。確認兩者都在預期的界線失敗。
接著移除這些變更並重新執行。寫下需要哪些證據，
才能在真實環境中檢查每個外部相依項目。

確認你是否理解：通過 `test_database.py` 可證明模擬的
交易合約，但無法證明實際的 RLS 強制執行。需要執行已設定的即時資料庫
測試，才能檢查原則本身。

## 學習重點

測試只能證明其實際執行之界線上的屬性。
[上一課：語意搜尋](../07-Semantic-Search/README.md) |
[下一課：VS Code 整合](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 測試與偵錯

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
這個 [測試目錄](../../../../11-MCPServerHandsOnLabs/solution/tests) 是可執行的原始碼，不是虛構的範例。
請預留 45–90 分鐘，不含環境設定時間。請先完成
[工具開發](../06-Tools/README.md) 以及
[離線設定](../solution/README.md#run-without-external-services).
即時資料庫與提供者檢查需要實驗 04
和 07 中的選用服務；即使沒有這些服務，仍可完成離線流程。

## 學習目標

- 實作單元與整合測試套件。
- 選擇適當的工具/與資料庫測試界線。
- 偵錯通訊協定、應用程式、資料庫與提供者的故障。
- 在真實情境負載下驗證效能。
- 使用具體可行的遙測資料監控結果。
- 在 CI 中自動執行確定性檢查。

## 執行離線測試套件

在安裝 `solution`之後，從 `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| 測試檔案 | 可驗證的證據 | 無法證明 |
| --- | --- | --- |
| `test_protocol.py` | 真實的官方用戶端/伺服器路由、所有工具、確定性清單順序、MRTR、驗證、遭拒的儲存區、相依性錯誤 | 資料庫原則的執行 |
| `test_stdio.py` | 真實的 JSON-RPC 子程序傳輸、探索、 `resultType`版本錯誤、資源不存在錯誤、MRTR，以及不透過通訊協定記錄通知的 stderr 記錄 | HTTP 授權或主機互通性 |
| `test_database.py` | 交易區域設定、參數繫結、復原/發布合約 | PostgreSQL 強制執行 RLS |
| `test_embeddings.py` | 注入傳輸的真實 HTTP 用戶端、部署/本文/受眾合約、提供者錯誤 | 即時 Foundry 請求 |
| `test_documents.py` | 目前目標陳述式、Python/SQL 語法、JSON 結構、原始碼摘錄、本機連結 | 雲端/設定的執行階段行為 |
| `test_live_database.py` | 設定完成時，真實受限角色的 RLS 與連線集區重複使用 | 雲端 HA 或正式環境規模 |

測試替身實作外部儲存庫/提供者介面。應用程式
不包含模擬模式或略過旗標。線路測試工具會執行僅供測試使用的
組合根，並使用相同的工具註冊和真實 SDK。

## 檢查多次往返行為

手動 MRTR 測試會檢查中間的 `InputRequiredResult`，確認
方法/結構，並使用 `ElicitResult`重試。它也會測試
未授權的儲存區回應，以及拒絕/取消的結果。JSON-RPC 測試
會在真實的 stdio 管道上觀察相同流程。

測試用戶端會使用目前模式，並明確傳送 `server/discover`,
驗證並採用回應，且檢查所選的通訊協定版本。
迴歸測試會透過真實 SDK 路由執行範例用戶端的進入點
並要求即使固定模式使用合成的探索快取，也必須送出探索請求。
它不會初始化舊版工作階段，也不會只根據套件
版本推斷通訊協定支援。
`input_required` 是中間結果，不代表已成功完成報告。

## 另外驗證真實的 PostgreSQL

依照
[實驗 04](../04-Database/README.md)中所述佈建並填入專用資料庫。將 `TEST_DATABASE_URL` 設定為受限的
執行階段登入，然後執行：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

測試絕不會建立或刪除資料庫，也不會將超級使用者或
`BYPASSRLS` 認證資料視為有效證據。它使用單一連線的集區來
測試內容重複使用，驗證已知的 Seattle/／Redmond 總計，檢查沒有內容時是否遭拒、
強制復原，並嘗試執行禁止的寫入。

如果沒有該 DSN，pytest 會略過即時檢查。測試套件的其餘部分無法
證明 PostgreSQL 已強制執行 RLS。請使用填入資料的一次性資料庫，而非
正式環境的認證資料。

## 依界線偵錯

先從 `test_protocol.py` 檢查商業邏輯行為，再用 `test_stdio.py` 檢查
序列化/分框。若要處理即時故障，請先使用
受限登入檢查資料庫連線，再啟動 MCP 主機。使用核准的工具和經過清理的記錄
獨立驗證提供者設定。

在 `operation`、儲存庫交易和提供者
介面卡中使用中斷點。記錄工具名稱、結果與耗時，不要記錄輸入值或存取權杖。
讓操作人員能看見 stderr；絕不可將診斷 `print` 呼叫加入
stdio 伺服器的 stdout。

伺服器會透過 Python 的 `logging` 模組將記錄寫入 stderr。MCP 通訊協定
記錄功能已在 2026-07-28 弃用，因此範例不會呼叫 SDK 的
記錄通知輔助函式。線路測試會檢查：即使請求提供了
該 `io.modelcontextprotocol/logLevel` 中繼資料索引鍵，仍不會收到
`notifications/message`；操作人員的記錄行會出現在 stderr，且
stdout 仍維持純 JSON-RPC。它不會呼叫已移除的持續性
記錄層級方法。請將警告視為錯誤來執行測試套件，以證明應用程式沒有使用
已棄用的 SDK 輔助函式：

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## 設計有意義的負載測試

延遲是請求所需的時間。p95 延遲是觀察到的請求延遲中，95% 小於或等於的數值。持續整合
（CI） (工作)
會自動在變更時執行檢查。

使用合成資料和分開的負載身分。分階段提高並行數，
同時固定查詢/相關性語料。測量 p50/、p95/、p99 延遲、逾時
率、連線集區等待時間、資料庫 CPU/與/I/O、提供者節流，以及跨儲存區
正確性。納入取消、提供者 429/與 5xx、冷快取，以及一個緩慢
查詢，同時另一個儲存區仍在運作的情況。

說明資料集大小、連線集區界限、索引設定、硬體/服務層級、
請求組合和觀察到的持續時間。快速執行模擬工具迴圈是路由
微基準測試，並不能代表正式環境的處理量或租戶隔離結果。

## CI 合約

CI 應使用 CPython 3.13.17，安裝 `solution/requirements-test.txt`，並執行
`python -m pytest -q` （來自 `solution`）。若結束代碼非零，工作就應失敗。
預設檢查不需要即時認證資料。整合測試認證資料應
僅限選擇加入且受保護的工作使用；不要將其暴露給不受信任的程式碼。

容器建置、雲端部署與 UI 互動是獨立的檢查，
不應被視為通過單元測試就必然成立的假設。

## 練習

在僅供測試使用的請求中放入錯誤的儲存區，並將格式錯誤的提供者
回應傳入模擬傳輸。確認每項都在預期的界線失敗。
接著移除這些變更並重新執行。記下要在真實環境中檢查每項外部相依性
需要哪些證據。

檢查你的理解：通過 `test_database.py` 只能證明模擬的
交易合約，不能證明實際的 RLS 強制執行。必須執行已設定的即時資料庫
測試，才能檢查原則本身。

## 你學到的內容

測試只能驗證其實際執行的界線上的屬性。
[上一課：語意搜尋](../07-Semantic-Search/README.md) |
[下一課：VS Code 整合](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
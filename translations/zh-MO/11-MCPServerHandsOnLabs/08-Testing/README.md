# 測試與除錯

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
該 [測試目錄](../../../../11-MCPServerHandsOnLabs/solution/tests) 是可執行的原始碼，並非偽程式碼。
預留 45–90 分鐘，不包括設定時間。請先完成
[工具開發](../06-Tools/README.md) 及
[離線設定](../solution/README.md#run-without-external-services).
即時資料庫及服務提供者檢查需要實驗 04
及 07 中的可選服務；即使沒有這些服務，你仍可完成離線部分。

## 學習目標

- 實作單元測試及整合測試套件。
- 選擇合適的工具/和資料庫測試界線。
- 除錯協定、應用程式、資料庫及服務提供者故障。
- 在真實負載下驗證效能。
- 透過可採取行動的遙測資料監察結果。
- 在 CI 中自動執行確定性檢查。

## 執行離線測試套件

在 `solution`之後，安裝 `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| 測試檔案 | 可驗證的內容 | 無法證明 |
| --- | --- | --- |
| `test_protocol.py` | 真正的官方用戶端/伺服器路由、所有工具、確定的清單排序、MRTR、驗證、被拒絕的儲存區、相依項目錯誤 | 資料庫政策執行 |
| `test_stdio.py` | 真正的 JSON-RPC 子程序傳輸、探索、 `resultType`、版本錯誤、資源不存在錯誤、MRTR，以及不透過協定日誌通知記錄標準錯誤 | HTTP 授權或主機互通性 |
| `test_database.py` | 交易本機設定、參數綁定、回滾/發佈合約 | PostgreSQL 的 RLS 強制執行 |
| `test_embeddings.py` | 使用注入式傳輸的真正 HTTP 用戶端、部署/本文/受眾合約、服務提供者錯誤 | 即時 Foundry 請求 |
| `test_documents.py` | 目前目標陳述、Python/SQL 語法、JSON 結構、原始碼片段、本機連結 | 雲端/設定在執行階段的行為 |
| `test_live_database.py` | 已設定時，真正的受限角色 RLS 及連線池重用 | 雲端 HA 或生產環境規模 |

測試替身實作外部儲存庫/服務提供者介面。應用程式
不包含模擬模式或繞過旗標。線路測試工具會執行僅供測試使用的
組合根，並使用相同的工具註冊及真正的 SDK。

## 檢查多次往返行為

手動 MRTR 測試會檢查中間的 `InputRequiredResult`，確認
該方法的/結構形狀，並以 `ElicitResult`重試。測試亦會嘗試
未獲授權的儲存區回應，以及拒絕/和取消結果。JSON-RPC 測試
會在真正的標準輸入／輸出管道上觀察相同流程。

測試用戶端會使用目前模式，並明確傳送 `server/discover`,
會驗證及採用回應，並檢查所選的協定版本。
回歸測試會透過真正的 SDK 路由，執行範例用戶端的進入點
即使固定模式使用合成的探索快取，仍要求發出探索請求。
它不會初始化舊版工作階段，也不會單憑套件
版本推斷協定支援。
`input_required` 是中間結果，並非成功完成的報告。

## 另外驗證真正的 PostgreSQL

按實驗 04 所述佈建並植入資料的專用資料庫。
[實驗 04](../04-Database/README.md)。設定 `TEST_DATABASE_URL` 為受限的
執行階段登入，然後執行：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

測試不會建立或刪除資料庫。它不會將超級使用者或
`BYPASSRLS` 憑證視為有效證據。測試會使用單一連線的連線池來
測試內容重用，驗證已知的 Seattle/和 Redmond 總額，檢查沒有內容時會否遭拒，
強制回滾，並嘗試執行被禁止的寫入操作。

若沒有該 DSN，pytest 會略過即時檢查。其餘測試套件並不能
證明 PostgreSQL 有強制執行 RLS。請使用可棄置且已植入資料的資料庫，而非
生產環境憑證。

## 按界線除錯

先從 `test_protocol.py` 檢查業務行為，再用 `test_stdio.py` 檢查
序列化/框架。若即時檢查失敗，請先使用受限登入檢查資料庫連線，
然後才啟動 MCP 主機。使用獲批准的工具及已清除敏感資料的日誌，
獨立驗證服務提供者設定。

在 `operation`、儲存庫交易及服務提供者
配接器中使用中斷點。記錄工具名稱、結果及所需時間，不要記錄輸入值或存取權杖。
讓操作人員看得到標準錯誤；切勿加入診斷用的 `print` 呼叫至
標準輸出串流伺服器的標準輸出。

伺服器會透過 Python 的 `logging` 模組將日誌寫入標準錯誤。MCP 協定
日誌功能已於 2026-07-28 起棄用，因此範例不會呼叫 SDK 的
日誌通知輔助程式。線路測試會檢查提供
該 `io.modelcontextprotocol/logLevel` 中繼資料鍵的請求仍不會收到
`notifications/message`；操作人員的日誌行會出現在標準錯誤，並且
不會呼叫已移除的持續
日誌級別方法。以將警告視為錯誤的方式執行測試套件，證明應用程式
沒有使用任何已棄用的 SDK 輔助程式：

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## 設計有意義的負載測試

延遲是請求所需的時間。p95 延遲是指 95% 的已觀察請求延遲不高於
該數值。持續整合 (CI)
工作會在程式碼變更時自動執行檢查。

使用合成資料及獨立的負載身分。分階段增加並行程度，
同時固定查詢/相關性語料庫。測量 p50/p95/p99 延遲、逾時
比率、連線池等待時間、資料庫 CPU/I/O、服務提供者節流，以及跨儲存區的
正確性。加入取消操作、服務提供者 429/和 5xx 錯誤、快取未命中，以及在另一個儲存區運作時的一個慢速
查詢。

列明資料集大小、連線池上限、索引設定、硬件/服務級別、
請求組合及觀察時長。快速執行模擬工具迴圈只屬路由
微基準測試，並非生產環境吞吐量或租戶隔離結果。

## CI 合約

CI 應使用 CPython 3.13.17、安裝 `solution/requirements-test.txt`，並執行
`python -m pytest -q` 來自 `solution`。若結束代碼非零，工作便應判定失敗。
預設檢查不需要即時憑證。整合測試憑證應
僅限於選擇啟用且受保護的工作；不要向不受信任的程式碼公開。

容器建置、雲端部署及 UI 互動是獨立檢查，
不應視為單元測試通過便必然涵蓋的內容。

## 測試

在僅供測試使用的請求中加入錯誤的儲存區，並將格式錯誤的服務提供者
回應傳入模擬傳輸。確認各項錯誤都在預期界線被發現。
然後移除變更並重新執行。記下要在真實環境檢查各項外部相依項目，
需要哪些證據。

檢查你是否理解：通過 `test_database.py` 只顯示模擬的
交易合約，並非實際的 RLS 強制執行。要檢查政策本身，
必須執行已設定的即時資料庫測試。

## 學習重點

測試只能證明在其執行範圍內的界線所具備的特性。
[上一課：語義搜尋](../07-Semantic-Search/README.md) |
[下一課：VS Code 整合](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
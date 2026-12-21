# 核心架構概念

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
這是一堂針對 [共用應用程式](../solution/README.md),
的架構課程，而不是第二個獨立伺服器。
預留 45–90 分鐘，不含設定與下載。請先閱讀
[導言](../00-Introduction/README.md) 再進行；離線練習
也需要 [解決方案設定](../solution/README.md#run-without-external-services).

## 學習目標

- 分析通訊協定、業務、資料與基礎架構層。
- 說明各元件的職責。
- 設計多租戶關聯式結構描述。
- 實作連線集區與資源生命週期管理。
- 套用錯誤處理與記錄模式。
- 評估架構取捨。

## 依照相依性圖表逐步閱讀

| 檔案 | 職責 | 閱讀重點 |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`、工具、主體檢查、MRTR | 請求邊界 |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | 設定、儲存庫與嵌入器通訊協定、實際轉接器 | 資源生命週期與 SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | 零售資料表、索引鍵、RLS 與索引 | 資料完整性 |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | 官方用戶端、明確的探索與呼叫 | 主機端通訊協定流程 |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | 僅供操作人員使用的嵌入資料匯入 | 讀取與寫入權限分離 |

`create_server(repository, embedder, principal)` 將官方 SDK 與
注入的外部相依項目組合使用。正式環境會在
`dependencies`；測試則會在測試套件中建立替身。正式環境中沒有任何
可停用安全性或以假資料取代資料庫的環境變數。

正式環境的生命週期管理會開啟一個連線集區與 HTTP 用戶端，並在
關閉時將其關閉。每次資料庫操作都會取得自己的連線與交易。
絕不可將已取出的連線、商店選擇或持有人權杖存放在
程序全域的「目前使用者」物件上。

## 將傳輸生命週期與權限分開

MCP 2026-07-28 的請求都是自含式的。重複使用 HTTP 連線或 stdio
管道並不會驗證新的操作。本機程序的主體由
受信任的操作人員固定，而每次工具呼叫都會提供商店與
查詢參數。

若要支援遠端多使用者操作，請從每個 HTTP 請求中經過驗證的權杖推導主體，
**並在每個 HTTP 請求上**, 使用該請求範圍的主體，且維持在相同的服務
邊界中。不要讓 `ALLOWED_STORES` 由用戶端控制，也不要在沒有受保護且經驗證的閘道合約時，將轉送標頭
用作身分。

這些範圍明確的查詢不需要跨呼叫的應用程式控制代碼。如果你
新增分頁或報表工作，請讓控制代碼明確、不可推測、存續時間短、
可撤銷，並綁定至已驗證的呼叫者、租戶、操作與
正規化參數。每次查詢都要重新授權。控制代碼不是持有人
憑證，也不代表可以變更商店的權限。

## 設計資料庫層

每個租戶所屬的資料表都包含 `store_id`。複合外鍵可避免
某個商店的明細項目指向另一個商店的商品或銷售資料。
查詢會明確指定商店條件 <strong>並</strong> 將 RLS 作為縱深防禦。

`PostgresRepository.connection` 會開啟 `transaction(readonly=True)` 並呼叫
`set_config('app.store_id', $1, true)`。最後的 `true` 會讓內容
只在交易範圍內有效。提交、回復與取消都必須釋放
連線，且不能讓下一位呼叫者沿用前一個商店設定。

執行階段角色不是資料表擁有者、超級使用者，也不是 `BYPASSRLS` 角色。它只有
SELECT 權限。連線集區會將並行連線數限制為五，並
強制執行十秒的命令/陳述式逾時。這些是範例限制，
並非通用的容量規劃建議。

## 選擇適當的錯誤與遙測資料

預期中的輸入、授權與相依性錯誤會轉換為工具錯誤，
而不是空的成功報表。資料庫/供應商的詳細資訊僅以經清理的失敗類型呈現在操作人員
診斷資訊中。工具名稱與經過時間是
安全的操作標籤；原始提示、SQL 值、權杖與客戶資料列
則不是。

報表工具會透過 Python 的
`logging` 模組將經過清理的資料列數寫入 stderr。它不會傳送 MCP 記錄通知：通訊協定記錄
(`logging/setLevel`, `notifications/message`) 已在 2026-07-28 棄用，因此
此範例不依賴 SDK 中已棄用的記錄輔助工具。即使請求
提供了 `io.modelcontextprotocol/logLevel` 中繼資料索引鍵，仍不會收到任何
通訊協定記錄通知。操作人員記錄會保留在 stderr，讓 stdout 維持為 MCP
JSON-RPC。

## 練習

執行 [離線測試套件](../solution/README.md#run-without-external-services).
沿著原始碼與測試，追查一次成功的報表操作，以及一次資料庫失敗。
接著，為遠端且使用權杖驗證的主體繪製你自己的層級邊界，
同時不變更儲存庫介面。

比較共用結構描述搭配 RLS 的設計，以及每個租戶使用獨立資料庫的設計。討論
連線數、遷移、備份復原、操作人員失誤與
影響範圍。說明為何強制索引掃描，或在沒有測量的情況下擴大連線集區，
可能會讓效能變差。

檢查你的答案：交易範圍內的商店設定會在交易結束時一併結束，
而連線集區可能會重複使用該連線。每個租戶使用獨立資料庫提供
不同的隔離邊界，但會增加佈建與遷移工作。

## 你學到的內容

共用基礎架構，不共用隱含的使用者權限。
[上一頁：導言](../00-Introduction/README.md) |
[下一頁：安全性與多租戶](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
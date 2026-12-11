# 核心架構概念

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
這是一節針對 [共享應用程式](../solution/README.md),
的架構課程，而非另一個獨立伺服器。
預留 45–90 分鐘，不包括安裝和下載時間。請先閱讀
[簡介](../00-Introduction/README.md) ；離線練習
亦需要先完成 [解決方案設定](../solution/README.md#run-without-external-services).

## 學習目標

- 分析協定、業務、資料及基礎設施層。
- 說明各元件的職責。
- 設計多租戶關聯式結構描述。
- 實作連線池和資源生命週期管理。
- 應用錯誤處理和記錄模式。
- 評估架構取捨。

## 沿着相依關係圖逐步了解

| 檔案 | 職責 | 閱讀時留意 |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`、工具、主體檢查、MRTR | 請求邊界 |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | 設定、儲存庫和嵌入器協定、實際介接器 | 資源生命週期和 SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | 零售資料表、鍵、RLS 和索引 | 資料完整性 |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | 官方用戶端、明確探索和呼叫 | 主機端協定流程 |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | 僅供操作人員使用的嵌入資料匯入 | 讀取與寫入權限分離 |

`create_server(repository, embedder, principal)` 將官方 SDK 與
注入的外部相依項目組合。正式環境會在
`dependencies`中建構實際介接器；測試則會在測試套件中建構假元件。正式環境沒有
可停用安全機制或以假資料取代資料庫的環境變數。

正式環境的生命週期會開啟一個連線池和 HTTP 用戶端，並在
關閉時將其關閉。每項資料庫操作都會取得自己的連線和交易。
切勿將已取出的連線、商店選擇或 bearer token 保存在
處理程序全域的「目前使用者」物件上。

## 將傳輸生命週期與權限分開

MCP 2026-07-28 的請求均為自成一體。重用 HTTP 連線或 stdio
管道，並不會為新操作進行身份驗證。本機處理程序的主體由可信任的
操作人員固定，而每次工具呼叫都會提供其商店和
查詢參數。

若要支援遠端多使用者操作，請從每個 HTTP 請求中驗證過的 token 推導主體，
**並在每個 HTTP 請求中**, 驗證後，再於相同服務邊界中使用該請求範圍的主體。不要令其由
用戶端控制，亦不要將轉送標頭 `ALLOWED_STORES` 當作身份，除非有受保護且經身份驗證的閘道合約
作為依據。

這些範圍明確的查詢不需要跨呼叫的應用程式控制代碼。如果你
加入分頁或報告工作，請令控制代碼明確、不透明、有效期短、
可撤銷，並綁定至經身份驗證的呼叫者、租戶、操作及
已正規化的引數。每次查找都要重新授權。控制代碼不是 bearer
憑證，也不代表有權更改商店。

## 設計資料庫層

每個由租戶擁有的資料表都包含 `store_id`。複合外鍵可防止
某商店的明細項目指向另一商店的產品或銷售記錄。
查詢會包含明確的商店條件 **，並** 以 RLS 作為縱深防禦。

`PostgresRepository.connection` 開啟 `transaction(readonly=True)` 並呼叫
`set_config('app.store_id', $1, true)`。最後的 `true` 會令上下文僅限於交易範圍
。提交、回滾和取消都必須釋放連線，且不能讓下一位呼叫者沿用前一位的商店設定。
執行階段角色不是資料表擁有者、超級使用者，也不是

角色。它只有 `BYPASSRLS` 權限。連線池會將並行連線數限制為五個，並
只提供 SELECT 權限。連線池會將並行連線數限制為五個，並
設定十秒的命令/陳述式逾時。這些是範例限制，
並非通用的容量配置建議。

## 選擇適當的錯誤訊息和遙測資料

預期中的輸入、授權和相依項目失敗會轉為工具錯誤，
而不是空白但成功的報告。資料庫/供應商的詳細資料只會以已清理的失敗類型，保留在操作人員的
診斷資料中。工具名稱和所用時間是
安全的操作標籤；原始提示、SQL 值、token 和客戶資料列
則不是。

報告工具會透過 Python 的
`logging` 模組將已清理的資料列數量寫入 stderr。它不會傳送 MCP 記錄通知：協定記錄
(`logging/setLevel`, `notifications/message`) 功能已於 2026-07-28 棄用，因此
範例不會依賴 SDK 中已棄用的記錄輔助工具。若請求
提供了 `io.modelcontextprotocol/logLevel` 中繼資料鍵，仍不會收到任何
協定記錄通知。操作人員的記錄會保留在 stderr，確保 stdout 只包含 MCP
JSON-RPC。

## 練習

執行 [離線測試套件](../solution/README.md#run-without-external-services).
沿着原始碼和測試，追蹤一次成功的報告及一次資料庫失敗。然後為一個遠端、以 token 驗證的
主體繪製你自己的分層邊界，但不要更改儲存庫介面。
比較共用結構描述的 RLS 設計與每個租戶各自使用獨立資料庫的做法。討論

連線數量、遷移、備份復原、操作人員失誤和影響範圍。解釋為何強制使用索引掃描，或在沒有測量數據的情況下擴大連線池，
可能會令效能變差。
檢查你的答案：交易範圍內的商店設定會在交易結束時終止，
而連線池可以重用該連線。每個租戶使用獨立資料庫可提供

另一種隔離邊界，但會增加資源配置和遷移工作。
學習所得
共用基礎設施，而非隱含的使用者權限。

## 上一頁：簡介

下一頁：安全性和多租戶
[上一頁：簡介](../00-Introduction/README.md) |
[下一頁：安全性和多租戶](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
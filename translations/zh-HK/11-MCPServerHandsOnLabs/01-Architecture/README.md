# 核心架構概念

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
這是一堂關於 [共用應用程式](../solution/README.md),
的架構課程，而不是另一個獨立伺服器。
預留 45–90 分鐘，不包括設定及下載時間。請先閱讀
[簡介](../00-Introduction/README.md) ；離線練習
亦需要先完成 [解決方案設定](../solution/README.md#run-without-external-services).

## 學習目標

- 分析協定、業務、資料及基礎設施層。
- 解釋各個元件的職責。
- 設計多租戶關聯式結構描述。
- 實作連線池及資源生命週期管理。
- 套用錯誤處理及記錄模式。
- 評估架構上的取捨。

## 沿着相依關係圖逐步了解

| 檔案 | 職責 | 閱讀重點 |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`、工具、主體檢查、MRTR | 請求邊界 |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | 設定、儲存庫及嵌入器協定、實際介接器 | 資源生命週期及 SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | 零售資料表、鍵、RLS 及索引 | 資料完整性 |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | 官方用戶端、明確探索及呼叫 | 主機端協定流程 |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | 僅供操作人員使用的嵌入資料匯入 | 讀取及寫入權限分離 |

`create_server(repository, embedder, principal)` 將官方 SDK 與
注入的外部相依項目組合起來。正式環境會在
`dependencies`中建立實際介接器；測試則會在測試套件中建立替身。正式環境沒有
可停用安全機制或以假資料取代資料庫的環境變數。

正式環境的生命週期會開啟一個連線池及 HTTP 用戶端，並在
關閉時將其關閉。每項資料庫操作都會取得自己的連線及交易。
切勿將已簽出的連線、商店選擇或 bearer token 存放在程序全域的
「目前使用者」物件上。

## 分開傳輸生命週期與權限

MCP 2026-07-28 的請求均為自成一體。重用 HTTP 連線或 stdio
管道並不會為新的操作進行驗證。本機程序的主體由受信任的操作人員
固定，而每次工具呼叫都會提供商店及
查詢參數。

如要支援遠端多使用者操作，請從每個 HTTP 請求中驗證的 token 衍生主體，
**並在每個 HTTP 請求中**, 使用該請求範圍內的主體，並在相同的服務
邊界中處理。不要將 `ALLOWED_STORES` 由用戶端控制的內容視為身分，也不要使用轉送的標頭
作為身分，除非有受保護且經過驗證的閘道合約。

這些有限查詢不需要跨呼叫的應用程式控制代碼。如要
加入分頁或報告工作，請令控制代碼明確、不可讀取、有效期短、
可撤銷，並綁定至經驗證的呼叫者、租戶、操作及
標準化參數。每次查詢都要重新授權。控制代碼並非 bearer
憑證，也不代表有權更改商店。

## 設計資料庫層

每個由租戶擁有的資料表都包含 `store_id`。複合外鍵可防止
一間商店的項目列指向另一間商店的產品或銷售記錄。
查詢會明確指定商店條件 **，並** 使用 RLS 作為縱深防禦。

`PostgresRepository.connection` 會開啟 `transaction(readonly=True)` 並呼叫
`set_config('app.store_id', $1, true)`。最後的 `true` 會將內容設為
交易本機。提交、回滾及取消都必須釋放連線，不可讓下一位呼叫者沿用上一位的商店設定。
執行階段角色不是資料表擁有者、超級使用者或

角色。它只有 `BYPASSRLS` 權限。連線池會將並行連線數限制為五個，並
只授予 SELECT 權限。連線池會將並行連線數限制為五個，並設定十秒的指令
逾時。這些是範例限制，/並非普遍適用的容量設定建議。
選用合適的錯誤及遙測資料

## 預期會出現的輸入、授權及相依項目錯誤會轉為工具錯誤，

而不是空白的成功報告。資料庫
供應商的詳細資料只會以已清理的失敗類型，保留在操作人員/診斷資料中。工具名稱及所用時間是安全的操作標籤；原始提示、SQL 值、token 及客戶資料列
則不會記錄。
報告工具會透過 Python 的
模組，將已清理的資料列數目寫入 stderr。它不會傳送 MCP 記錄通知：協定記錄

在 2026-07-28 已棄用，因此
`logging` 範例不會依賴 SDK 中已棄用的記錄輔助函式。即使請求
(`logging/setLevel`, `notifications/message`) 提供
中繼資料鍵，仍不會收到
協定記錄通知。操作人員的記錄會留在 stderr，確保 stdout 仍然是 MCP `io.modelcontextprotocol/logLevel` JSON-RPC。
練習
執行

## 離線測試套件

沿着原始碼及測試，追蹤一次成功的報告及一次資料庫錯誤。然後畫出你為遠端、使用 token 驗證的主體所設計的 [層界線，不要更改儲存庫介面。](../solution/README.md#run-without-external-services).
比較共用結構描述加 RLS 的設計，以及每個租戶使用獨立資料庫的設計。討論
連線數量、資料庫遷移、備份復原、操作人員失誤及
影響範圍。解釋為何強制使用索引掃描，或未經量度便擴大連線池，

可能會令效能變差。
檢查答案：交易本機的商店設定會在交易結束時消失，
而連線池可以重用該連線。每個租戶使用獨立資料庫會提供
不同的隔離界線，但會增加佈建及資料庫遷移工作。

所學內容
共用基礎設施，不要隱含使用者權限。
上一頁：簡介

## 下一頁：安全及多租戶

分享基礎設施，而非隱含的使用者權限。
[上一頁：簡介](../00-Introduction/README.md) |
[下一頁：安全及多租戶](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
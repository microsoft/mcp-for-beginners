# 核心架構概念

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 和可選用的 Inspector **2.18.0**.
這是一堂關於 [共享應用程式](../solution/README.md),
的架構課程，而非另一個獨立伺服器。
預留 45–90 分鐘，不包括設定和下載所需時間。請先閱讀
[簡介](../00-Introduction/README.md) ；離線練習
亦需要 [解決方案設定](../solution/README.md#run-without-external-services).

## 學習目標

- 分析協定、業務、資料和基礎架構各層。
- 說明各元件的職責。
- 設計多租戶關聯式結構描述。
- 實作連線池和資源生命週期管理。
- 套用錯誤處理和記錄模式。
- 評估架構上的取捨。

## 沿依賴關係圖逐步了解

| 檔案 | 職責 | 閱讀重點 |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`、工具、主體檢查、MRTR | 請求邊界 |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | 設定、儲存庫和嵌入器協定、實際介接器 | 資源生命週期和 SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | 零售資料表、鍵、RLS 和索引 | 資料完整性 |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | 官方用戶端、明確探索和呼叫 | 主機端協定流程 |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | 僅供操作員使用的嵌入資料匯入 | 讀取和寫入權限分離 |

`create_server(repository, embedder, principal)` 將官方 SDK 與
注入的外部依賴項組合起來。正式環境會在
`dependencies`；測試則會在測試套件中建立替身。正式環境沒有
可停用安全性或以假資料取代資料庫的環境變數。

正式環境的生命週期會開啟一個連線池和 HTTP 用戶端，並在
關閉時將它們關閉。每項資料庫操作都會各自取得連線和交易。
切勿將已借出的連線、店舖選擇或 Bearer 權杖存放在
程序全域的「目前使用者」物件上。

## 將傳輸生命週期與權限分開

MCP 2026-07-28 的請求均為自包含。重用 HTTP 連線或 stdio
管道並不會為新的操作進行驗證。本機程序的主體由可信任的操作員
固定，而每次工具呼叫都會提供其店舖和
查詢參數。

對於遠端多使用者操作，請從每次 HTTP 請求
<strong>都會驗證的權杖</strong>, 衍生主體，然後在相同的服務邊界中使用該請求範圍主體。切勿讓
成為 `ALLOWED_STORES` 由用戶端控制，亦不可在沒有受保護且經驗證的閘道合約下，將轉送標頭
用作身份識別。

這些範圍有限的查詢無須跨呼叫的應用程式控制代碼。如果你
加入分頁或報告工作，請明確設定該控制代碼，並令其不透明、有效期短、
可撤銷，且繫結至已驗證的呼叫者、租戶、操作和
標準化參數。每次查找都要重新授權。控制代碼並非 Bearer
憑證，也不代表有權更改店舖。

## 設計資料庫層

每個屬於租戶的資料表都包含 `store_id`。複合外鍵可防止
某店舖的明細項目指向另一店舖的產品或銷售記錄。
查詢會明確加入店舖條件 **，並** 以 RLS 作為縱深防禦。

`PostgresRepository.connection` 會開啟 `transaction(readonly=True)` 並呼叫
`set_config('app.store_id', $1, true)`。最後的 `true` 會令上下文
只在交易期間有效。提交、回滾和取消都必須釋放
連線，且不可讓下一位呼叫者沿用前一位呼叫者的店舖設定。

執行階段角色並非資料表擁有者、超級使用者或 `BYPASSRLS` 角色。它只有
SELECT 權限。連線池將同時連線數限制為五個，並
強制執行十秒的命令/陳述式逾時。這些只是範例限制，
並非普遍適用的容量設定建議。

## 選用實用的錯誤和遙測方式

預期之內的輸入、授權和依賴項失敗會轉為工具錯誤，
而非回傳空白的成功報告。資料庫/供應商的詳細資訊只會以經淨化的失敗類型保留在操作員
診斷資料中。工具名稱和經過時間是
安全的操作標籤；原始提示、SQL 值、權杖和客戶資料列
則不安全。

報告工具會透過 Python 的
`logging` 模組將經淨化的資料列數目寫入 stderr。它不會傳送 MCP 記錄通知：協定記錄
(`logging/setLevel`, `notifications/message`) 在 2026-07-28 中已棄用，因此
範例不會依賴 SDK 中已棄用的記錄輔助程式。即使請求
提供了 `io.modelcontextprotocol/logLevel` 中繼資料鍵，仍不會收到任何
協定記錄通知。操作員記錄會保留在 stderr，確保 stdout 維持 MCP
JSON-RPC。

## 練習

執行 [離線測試套件](../solution/README.md#run-without-external-services).
透過原始碼和測試，追蹤一個成功報告和一個資料庫失敗。然後為遠端、以權杖驗證的
主體繪製你自己的分層邊界，不要更改儲存庫介面。
。

比較共享結構描述的 RLS 設計與每個租戶使用獨立資料庫的設計。討論
連線數量、遷移、備份復原、操作員失誤和影響範圍。說明為何強制索引掃描或在沒有測量的情況下
擴大連線池
可能會令效能變差。

核對答案：交易期間的店舖設定會隨交易結束，
但連線池可重用該連線。每個租戶使用獨立資料庫會提供
不同的隔離邊界，但會增加佈建和遷移工作。

## 你學到的內容

共用基礎架構，不要隱含使用者權限。
[上一頁：簡介](../00-Introduction/README.md) |
[下一頁：安全性和多租戶](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
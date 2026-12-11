# 在不更改 MCP 的情況下調整傳輸方式

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 和官方 `mcp` SDK **2.3.0**, 中固定的版本
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括環境設定、下載，
以及雲端資源佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
傳輸方式會在用戶端與伺服器之間傳送 MCP 訊息。
毒性訊息會在處理時不斷失敗，因此需要明確的
處理政策，而不是無止境地重試。
冪等操作可重複執行，而不會產生額外影響。
伺服器傳送事件 (SSE) 是一種讓伺服器透過 HTTP 傳送事件的方式。
JSON-RPC 是用於請求和回應的訊息格式。
多輪往返請求 (MRTR) 讓伺服器可在用戶端
收到回應後重試操作之前，先要求輸入。

## 學習目標

- 區分 JSON-RPC/的 MCP 語義與傳輸方式的傳送機制。
- 實作有界佇列、回應關聯，以及取消後的清理。
- 保留每個請求的中繼資料和目前的探索行為。
- 評估 Event Grid/和 Event Hubs 設計，不要憑空捏造 SDK 介面。
- 當需要互通的用戶端連線時，優先採用標準傳輸方式。

## 執行範例

這個 [佇列傳輸方式](../../../../05-AdvancedTopics/samples/queue_transport.py) 示範了
介接層。它使用公開的低階 `Server` 回呼、
官方 SDK 記憶體串流，以及 `ClientSession`.

從 `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

佇列範例會列出一個 `echo` 工具並輸出 `Bounded queue transport`.
測試會顯示通過和/失敗的摘要。如果 `mcp` 無法匯入，請啟用
模組設定中的 [環境](../README.md#run-and-validate).

兩個有界的單訊息佇列會在用戶端和 `SessionMessage` 伺服器之間傳遞物件。SDK 會處理請求 ID、探索、版本中繼資料、
結構描述和回應封套。介接層會在工作群組中啟動伺服器，
並在連線關閉時取消
及等待伺服器結束。酬載驗證會/將回音輸入限制為 1,000 個字元。
這個

是 **用於教學的程序內傳輸方式，**, 並非訊息代理程式的線上格式、
持久佇列或分散式授權機制。它不宣稱可連線至
Event Grid、Event Hubs、Kafka 或 Pulsar。真正的網絡介接層
必須自行序列化並驗證訊框，以及驗證其通訊對象的身分。

## 保留目前的合約

每個請求都是自足的；探索不會建立工作階段。
使用 `server/discover`、每個請求的版本和用戶端功能，以及
`resultType` 作為結果。穩定清單會包含目前的快取提示。請保持
傳輸方式的訊息識別碼與 JSON-RPC 請求 ID 各自獨立。

傳送與請求相關的進度和診斷通知，並使其關聯至
發起的操作。傳回 MRTR `input_required` 結果並處理
用戶端的重試，而不是主動發起反向 RPC。驗證任何
延續狀態，且不要根據佇列分區推斷授權。

持久訊息代理程式的至少一次傳送機制，不代表有副作用的工具能
恰好執行一次。請定義應用程式冪等性、重複抑制、有界
保留期限、截止時間、取消及毒性訊息處理方式。在結果不確定時重新傳送，
不得在沒有提示的情況下，讓收費操作執行兩次。

## 標準 HTTP 替代方案

這個 [HTTP 範例](../../../../05-AdvancedTopics/samples/http_server.py) 採用官方 Streamable HTTP
傳輸方式和迴環 Host/Origin 檢查。請在模組目錄中執行：

```powershell
python samples\http_server.py
```

目前的 POST 請求會帶有 `Mcp-Method` 和 `Mcp-Name` （在必要時）。
`MCP-Protocol-Version` 並且本文中繼資料必須一致。GET 串流、SSE 事件
ID、 `Last-Event-ID` 重新傳送及協定工作階段標頭，都不屬於
目前的傳輸方式。長時間執行的變更通知會使用經明確選用的
`subscriptions/listen` POST 串流。

本機算術伺服器刻意不設驗證，且不包含任何
受保護的資料。在設計受保護的遠端部署之前，請先使用 [OAuth 範例](../mcp-oauth2-demo/README.md) 。
設計受保護的遠端部署。

## Event Grid 和 Event Hubs 設計練習

在邊緣保留標準 MCP 端點，並在工具後方使用訊息代理程式，
除非用戶端和伺服器都刻意採用相同的自訂
傳輸方式。這樣可保留用戶端互通性，並將訊息代理程式的
傳送語義與協定行為分開。

對於 Event Grid，請決定 webhook 如何在確認收到事件時，與
工具完成時分別回覆；如何偵測重複事件；以及可在哪裡
取得回覆。對於 Event Hubs，請定義分區索引鍵、取用者檢查點、
排序和保留期限。兩種設計都應使用受管理的憑證、最低
權限、加密、安全的遙測資料，以及每項操作的授權。

測試亂序傳送、重複傳送、超大訊息、
取消、請求逾期及回覆遺失。在有界工作負載下測量延遲和佇列
深度。佇列範例的測試並未證明 Azure 訊息代理程式的即時
傳送、部署或效能；這些都需要已佈建的
資源和獨立測試。

## 檢查與回顧

程序內佇列範例是否提供持久傳送？否。其有界
佇列只是在單一程序中示範訊息交換和清理。分散式
介接層需要獨立驗證驗證、傳送和重播
行為，同時保留 MCP 請求與回應合約。

## 參考資料

- [傳輸要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 下一步

**上一頁:** [情境工程](../mcp-contextengineering/README.md) ·
**下一頁:** [協定功能](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 改編傳輸方式而不變更 MCP

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 和官方 `mcp` SDK **2.3.0**, 固定於
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載
和雲端資源佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
傳輸方式會在用戶端與伺服器之間傳遞 MCP 訊息。
毒化訊息會在處理時一再失敗，因此需要明確的
處理政策，而不是無止盡地重試。
冪等操作可重複執行，而不會造成額外效果。
伺服器傳送事件 (SSE) 是一種讓伺服器透過 HTTP 傳送事件的方式。
JSON-RPC 是用於請求與回應的訊息格式。
多輪往返請求 (MRTR) 可讓伺服器在用戶端
收到回應後重試操作之前，先要求輸入。

## 學習目標

- 區分 JSON-RPC/MCP 語意與傳輸方式的傳遞機制。
- 實作有界佇列、回應關聯，以及取消後的清理作業。
- 保留每個請求的中繼資料和目前的探索行為。
- 評估 Event Grid/與 Event Hubs 設計，而不憑空捏造 SDK 介面。
- 需要與可互通的用戶端連線時，優先採用標準傳輸方式。

## 執行範例

這個 [佇列傳輸範例](../../../../05-AdvancedTopics/samples/queue_transport.py) 示範了
介接器的邊界。它使用公開的低階 `Server` 回呼、
官方 SDK 記憶體串流，以及 `ClientSession`.

從 `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

佇列範例會列出一個 `echo` 工具並輸出 `Bounded queue transport`.
測試會回報通過/或失敗的摘要。如果 `mcp` 無法匯入，請啟用
模組設定中 [的環境](../README.md#run-and-validate).

兩個有界的單訊息佇列會傳遞 `SessionMessage` 物件，往返於
用戶端與伺服器之間。SDK 會處理請求 ID、探索、版本中繼資料、結構描述和回應封套。介接器會在工作群組中啟動伺服器，
並在連線關閉時
取消並/等待伺服器結束。承載資料驗證會
將回音輸入限制為 1,000 個字元。

這是一種 <strong>程序內教學用傳輸方式</strong>, 不是訊息代理程式的線上格式、
持久佇列或分散式授權機制。它並未宣稱可連線至
Event Grid、Event Hubs、Kafka 或 Pulsar。真正的網路介接器
必須自行序列化並驗證訊框，以及驗證對等端身分。

## 保留目前的契約

每個請求都是自足的；探索不會建立工作階段。
使用 `server/discover`、每個請求的版本與用戶端功能，以及
`resultType` 於結果中。穩定清單會包含目前的快取提示。請讓
傳輸方式的訊息識別碼與 JSON-RPC 請求 ID 保持不同。

傳遞與
原始操作相關的請求範圍進度與診斷通知。傳回 MRTR `input_required` 結果，並處理
用戶端的重試，而不是主動發起反向 RPC。請驗證任何
延續狀態，且不要根據佇列分割區推斷授權。

持久訊息代理程式的至少一次傳遞，並不會讓有副作用的工具
達到恰好一次執行。請定義應用程式冪等性、重複抑制、有界
保留期限、截止時間、取消方式和毒化訊息處理政策。若結果不確定而重新傳遞，
不得在未提示的情況下再次執行付費操作。

## 標準 HTTP 替代方案

這個 [HTTP 範例](../../../../05-AdvancedTopics/samples/http_server.py) 使用官方的 Streamable HTTP
傳輸方式及迴路傳回 Host/Origin 檢查。請從模組目錄執行：

```powershell
python samples\http_server.py
```

目前的 POST 請求會帶有 `Mcp-Method` 以及 `Mcp-Name` （必要時）。
`MCP-Protocol-Version` 與本文中繼資料必須一致。GET 串流、SSE 事件
ID、 `Last-Event-ID` 重新傳遞和協定工作階段標頭都不屬於
目前的傳輸方式。長時間存在的變更通知會使用明確選擇啟用的
`subscriptions/listen` POST 串流。

本機算術伺服器刻意不進行驗證，也不包含任何
受保護資料。請先使用 [OAuth 範例](../mcp-oauth2-demo/README.md) 再
設計受保護的遠端部署。

## Event Grid 與 Event Hubs 設計練習

在邊緣保留標準 MCP 端點，並在工具後方使用訊息代理程式，
除非用戶端與伺服器都刻意實作相同的自訂
傳輸方式。如此可保留用戶端互通性，並將訊息代理程式的傳遞
語意與協定行為隔離。

對於 Event Grid，請決定 webhook 如何將收到事件的確認與
工具完成的確認分開處理、如何偵測重複事件，以及在哪裡
取得回覆。對於 Event Hubs，請定義分割區索引鍵、取用者檢查點、
排序和保留期限。兩種設計都應使用受控認證、最低
權限、加密、安全遙測，以及個別操作授權。

測試亂序傳遞、重複傳遞、超大訊息、
取消、已過期請求和遺失回覆。並在有界工作負載下測量延遲與佇列
深度。佇列範例的測試並未證明 Azure 訊息代理程式的實際
傳遞、部署或效能；這些都需要已佈建的
資源和另外執行的測試。

## 檢查與回顧

程序內佇列範例是否提供持久傳遞？否。它的有界
佇列只示範在單一程序內交換訊息和清理作業。分散式
介接器需要自行驗證驗證、傳遞和重播
行為，同時保留 MCP 請求與回應契約。

## 參考資料

- [傳輸要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 接下來

**上一頁:** [上下文工程](../mcp-contextengineering/README.md) ·
**下一頁:** [協定功能](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
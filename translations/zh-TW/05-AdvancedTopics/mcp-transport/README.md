# 在不變更 MCP 的情況下調整傳輸方式

本課程使用 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 以及官方 `mcp` SDK **2.3.0**, 固定於
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載，
以及雲端資源佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
傳輸方式負責在用戶端與伺服器之間傳遞 MCP 訊息。
毒性訊息會一再處理失敗，因此需要明確的
處理政策，而不是無止盡地重試。
冪等作業可以重複執行，而不會產生額外效果。
伺服器傳送事件 (SSE) 是伺服器透過 HTTP 傳送事件的方式。
JSON-RPC 是要求與回應所使用的訊息格式。
多輪往返要求 (MRTR) 可讓伺服器在用戶端
收到回應後重試作業之前，先要求輸入。

## 學習目標

- 區分 JSON-RPC/MCP 語意與傳輸方式的傳遞機制。
- 實作有界佇列、回應關聯，以及取消後的清理作業。
- 保留每個要求的中繼資料與目前的探索行為。
- 評估 Event Grid/與 Event Hubs 設計，不要憑空杜撰 SDK 介面。
- 若需要可互通的用戶端連線，請優先採用標準傳輸方式。

## 執行範例

此 [佇列傳輸範例](../../../../05-AdvancedTopics/samples/queue_transport.py) 示範
介接器的界線。它使用公開的低階 `Server` 回呼，
官方 SDK 記憶體串流，以及 `ClientSession`.

從 `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

佇列範例會列出一個 `echo` 工具並輸出 `Bounded queue transport`.
測試會顯示通過與/失敗的摘要。如果 `mcp` 無法匯入，請啟用
模組設定中的 [環境](../README.md#run-and-validate).

兩個有界的單訊息佇列會傳遞 `SessionMessage` 用戶端與伺服器之間的物件。SDK 會處理要求 ID、探索、版本中繼資料、
結構描述及回應封裝。介接器會在工作群組中啟動伺服器，
並在連線關閉時取消
並等待它結束。酬載驗證會/將回音輸入限制為 1,000 個字元。
這是

程序內教學用傳輸方式 **而不是訊息代理程式的線路格式、**, 持久佇列或分散式授權機制。它不宣稱
可連線至 Event Grid、Event Hubs、Kafka 或 Pulsar。真正的網路介接器
必須自行序列化及驗證訊框，並驗證對等端的身分。
保留目前的契約

## 每個要求都是自足的；探索不會建立工作階段。

使用
，並在每個要求中包含版本與用戶端功能，且在結果中使用 `server/discover`。穩定清單會包含目前的快取提示。請確保
`resultType` 傳輸方式的訊息識別碼與 JSON-RPC 要求 ID 各自獨立。
傳遞與要求範圍相關的進度與診斷通知，並將其與

發起的作業一併傳送。傳回 MRTR
結果，並處理 `input_required` 用戶端的重試，而不是主動發出反向 RPC。請驗證任何
延續狀態，且不要根據佇列分割區推斷授權。
持久訊息代理程式的至少一次傳遞，不代表有副作用的工具能保證恰好執行一次。請定義應用程式冪等性、重複抑制、有界

保留期限、截止時間、取消，以及毒性訊息處理方式。在結果不確定後重新傳遞，
不得在未提示的情況下，讓付費作業重複執行。
標準 HTTP 替代方案
此

## HTTP 範例

使用官方的 Streamable HTTP [傳輸方式以及迴圈位址 Host](../../../../05-AdvancedTopics/samples/http_server.py) Origin 檢查。請從模組目錄執行：
目前的 POST 要求會攜帶/以及

```powershell
python samples\http_server.py
```

（若有需要）。 `Mcp-Method` 與本文中繼資料必須一致。GET 串流、SSE 事件 `Mcp-Name` ID、
`MCP-Protocol-Version` 重新傳遞及通訊協定工作階段標頭，都不屬於
目前的傳輸方式。長時間執行的變更通知會使用明確啟用的 `Last-Event-ID` POST 串流。
本機算術伺服器刻意不進行驗證，也不包含受保護的資料。若要
`subscriptions/listen` 設計受保護的遠端部署，請先參考

OAuth 範例
。 [Event Grid 與 Event Hubs 設計練習](../mcp-oauth2-demo/README.md) 在邊緣保留標準 MCP 端點，並在工具後方使用訊息代理程式，
除非用戶端與伺服器都刻意採用相同的自訂

## 傳輸方式。這能維持用戶端互通性，並將訊息代理程式的

傳遞語意與通訊協定行為隔離。
針對 Event Grid，請決定 Webhook 如何在確認收到事件時，與工具作業完成分開處理；如何偵測重複事件；以及要在哪裡
取得回覆。針對 Event Hubs，請定義分割區金鑰、取用者檢查點、
排序方式及保留期限。這兩種設計都應使用受控認證、最低權限、

加密、安全的遙測資料，以及每項作業的授權。
測試亂序傳遞、重複傳遞、超大訊息、
取消、過期要求及遺失的回覆。在有界工作負載下測量延遲與佇列
深度。佇列範例的測試無法證明 Azure 訊息代理程式的即時
傳遞、部署或效能；這些都需要已佈建的資源及獨立測試。

檢查與回顧
程序內佇列範例是否提供持久傳遞？否。其有界
佇列示範的是單一程序中的訊息交換與清理。分散式
介接器必須獨立驗證驗證、傳遞及重播
行為，同時保留 MCP 要求與回應契約。

## 參考資料

傳輸需求
Streamable HTTP
Python SDK v2.3.0
接下來

## 上一頁

- [脈絡工程](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [下一頁](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [通訊協定功能](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 上一頁

**脈絡工程:** [下一頁](../mcp-contextengineering/README.md) ·
**通訊協定功能:** [通訊協定功能](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 改造傳輸方式而不更改 MCP

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 及官方 `mcp` SDK **2.3.0**, 固定於
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載、
及雲端資源佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
傳輸方式負責在用戶端與伺服器之間傳遞 MCP 訊息。
毒性訊息會反覆處理失敗，因此需要有明確的
處理政策，而非無止境地重試。
冪等操作可以重複執行，而不會造成額外效果。
伺服器傳送事件 (SSE) 是伺服器透過 HTTP 傳送事件的方式。
JSON-RPC 是用於請求和回應的訊息格式。
多輪往返請求 (MRTR) 讓伺服器可以在用戶端
以回應重試操作之前先要求輸入資料。

## 學習目標

- 區分 JSON-RPC/MCP 語義與傳輸方式的傳遞機制。
- 實作有界佇列、回應關聯及取消後的清理。
- 保留每個請求的中繼資料及現有的探索行為。
- 評估 Event Grid/和 Event Hubs 設計，而不自行編造 SDK 介面。
- 如互通性用戶端需要連線，應優先選用標準傳輸方式。

## 執行範例

這個 [佇列傳輸範例](../../../../05-AdvancedTopics/samples/queue_transport.py) 示範了
介接器的界線。它使用公開的低階 `Server` 回呼、
官方 SDK 記憶體串流，以及 `ClientSession`.

以下是 `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

佇列範例會列出一項 `echo` 工具並列印 `Bounded queue transport`.
測試會顯示通過/和失敗的摘要。如果 `mcp` 無法匯入，請啟用
模組設定中的環境 [模組設定](../README.md#run-and-validate).

兩個有界單訊息佇列用來傳遞 `SessionMessage` 物件，在
用戶端與伺服器之間。SDK 會處理請求 ID、探索、版本中繼資料、結構描述及回應封套。介接器會在工作群組中啟動伺服器，
並在連線關閉時取消
及等待其結束。酬載驗證會/將回音輸入限制為 1,000 個字元。
酬載驗證會將回音輸入限制為 1,000 個字元。

這是一種 **程序內教學用傳輸方式，**, 並非訊息代理程式線路格式、
持久佇列或分散式授權機制。它不代表
可連線至 Event Grid、Event Hubs、Kafka 或 Pulsar。真正的網絡介接器
必須自行序列化及驗證訊框，並驗證其對等端的身份。

## 保留現有合約

每個請求都是自成一體；探索不會建立工作階段。
使用 `server/discover`、每個請求的版本及用戶端功能，並在結果上使用
`resultType` 。穩定清單會包含目前的快取提示。請將
傳輸方式的訊息識別碼與 JSON-RPC 請求 ID 區分開來。

傳送與請求相關的進度及診斷通知，並附上
起始操作。傳回 MRTR `input_required` 結果並處理
用戶端的重試，而非自行發起反向 RPC。驗證任何
延續狀態，亦不要根據佇列分割區推斷授權。

持久訊息代理程式的至少一次傳遞，並不代表有副作用的工具
可以恰好執行一次。請定義應用程式冪等性、重複抑制、有界
保留期限、截止時間、取消及毒性訊息處理方式。在結果不確定時重新傳遞，
不得在無提示的情況下再次執行付費操作。

## 標準 HTTP 替代方案

這個 [HTTP 範例](../../../../05-AdvancedTopics/samples/http_server.py) 使用官方 Streamable HTTP
傳輸方式及 loopback Host/Origin 檢查。請在模組目錄中執行：

```powershell
python samples\http_server.py
```

目前的 POST 請求會帶有 `Mcp-Method` 以及 `Mcp-Name` （如有需要）。
`MCP-Protocol-Version` 及本文中繼資料必須一致。GET 串流、SSE 事件
ID、 `Last-Event-ID` 重新傳遞及協定工作階段標頭，均不屬於
目前的傳輸方式。長時間存續的變更通知會使用已選擇加入的
`subscriptions/listen` POST 串流。

本機算術伺服器刻意不設驗證，亦不包含任何
受保護資料。請先參考 [OAuth 範例](../mcp-oauth2-demo/README.md) 再
設計受保護的遠端部署。

## Event Grid 和 Event Hubs 設計練習

除非用戶端和伺服器都刻意實作相同的自訂
傳輸方式，否則應在邊緣保留標準 MCP 端點，並在工具後方使用訊息代理程式。這樣可保持用戶端互通性，並將訊息代理程式的
傳遞語義與協定行為分開。
傳遞語義與協定行為分開。

對於 Event Grid，請決定 webhook 如何分別確認已收到事件與工具已完成，
如何偵測重複事件，以及如何取回回覆。對於 Event Hubs，請定義分割區索引鍵、
取用者檢查點、排序及保留期限。兩種設計都應使用受管理的
認證、最低權限、加密、安全的遙測資料，以及逐項操作授權。
認證、最低權限、加密、安全的遙測資料，以及逐項操作授權。

測試亂序傳遞、重複傳遞、超大訊息、
取消、過期請求及遺失回覆。在有界工作負載下測量延遲及佇列
深度。佇列範例的測試並不能證明 Azure 訊息代理程式能在實際環境中傳遞訊息，
亦不能證明其部署或效能；這些都需要已佈建的
資源及獨立測試。

## 檢查與回顧

程序內佇列範例是否提供持久傳遞？不是。其有界
佇列只示範同一程序中的訊息交換及清理。分散式
介接器需要獨立驗證身份驗證、傳遞及重播
行為，同時保留 MCP 請求及回應合約。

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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
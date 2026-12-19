# 適配一種傳輸方式而不改變 MCP

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 及官方 `mcp` SDK **2.3.0**, 固定於
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預計 60–120 分鐘**, 不包括設定、下載，
及雲端資源配置。完成 [模組 09](../../09-CaseStudy/README.md)
並準備 [本機測試環境](../README.md#run-and-validate).
傳輸方式會在用戶端與伺服器之間傳送 MCP 訊息。
毒訊息會反覆處理失敗，因此需要審慎制定
處理政策，而不是無止境地重試。
冪等操作可以重複執行，而不會產生額外效果。
伺服器傳送事件 (SSE) 是一種讓伺服器透過 HTTP 傳送事件的方式。
JSON-RPC 是請求和回應所使用的訊息格式。
多輪往返請求 (MRTR) 讓伺服器可以在用戶端
以回應重試操作之前先要求輸入。

## 學習目標

- JSON-RPC／MCP 語義/與傳輸方式的傳遞機制區分開來。
- 實作有界佇列、回應關聯及取消清理。
- 保留每個請求的中繼資料及目前的探索行為。
- 評估 Event Grid/及 Event Hubs 設計，而不自行杜撰 SDK 介面。
- 當需要互通的用戶端連線時，優先使用標準傳輸方式。

## 執行範例

此 [佇列傳輸方式](../../../../05-AdvancedTopics/samples/queue_transport.py) 示範了
適配器邊界。它使用公開的低階 `Server` 回呼、
官方 SDK 記憶體串流，以及 `ClientSession`.

從 `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

佇列範例會列出一項 `echo` 工具並輸出 `Bounded queue transport`.
測試會報告通過／/失敗摘要。如果 `mcp` 無法匯入，請從
模組設定啟用 [環境](../README.md#run-and-validate).

兩個有界的單訊息佇列會在 `SessionMessage` 用戶端與伺服器之間傳遞物件。
SDK 會處理請求 ID、探索、版本中繼資料、結構描述及回應封套。適配器會在任務群組中啟動伺服器，
並在連線關閉時取消並
等待其結束。酬載驗證會/將回音輸入限制為 1,000 個字元。
這是

進程內教學用途的傳輸方式， **而非訊息代理的線路格式、**, 持久佇列或分散式授權機制，
亦不聲稱支援 Event Grid、Event Hubs、Kafka 或 Pulsar 連線。真正的網絡適配器
必須自行序列化及驗證訊框，並驗證對等端的身份。
保留目前的合約

## 每個請求都是自成一體的；探索不會建立工作階段。

使用
，每個請求的版本及用戶端功能，以及 `server/discover`用於結果。穩定清單包含目前的快取提示。請保持
`resultType` 傳輸方式的訊息識別碼與 JSON-RPC 請求 ID 有所區別。
傳送與請求相關的進度及診斷通知，並關聯至

發起操作。傳回 MRTR
結果，並處理 `input_required` 用戶端的重試，而不是發出未經請求的反向 RPC。驗證任何
延續狀態，切勿根據佇列分區推斷授權。
持久訊息代理的至少一次傳遞，並不代表有副作用的工具可保證恰好執行一次。請定義應用程式冪等性、重複項抑制、有界

保留期限、截止時間、取消及毒訊息處理方式。若結果不確定後重新傳遞，
不得在沒有提示的情況下令付費操作執行兩次。
標準 HTTP 替代方案
此

## HTTP 範例

使用官方的 Streamable HTTP [傳輸方式及迴環 Host](../../../../05-AdvancedTopics/samples/http_server.py) Origin 檢查。請從模組目錄執行：
目前的 POST 請求會帶上/及

```powershell
python samples\http_server.py
```

（如有需要）。 `Mcp-Method` 及本文中繼資料必須一致。GET 串流、SSE 事件 `Mcp-Name` ID、
`MCP-Protocol-Version` 重新傳遞及協定工作階段標頭均不屬於
目前的傳輸方式。長時間運行的變更通知會使用明確選用的 `Last-Event-ID` POST 串流。
本機算術伺服器刻意不設身份驗證，亦不包含任何
`subscriptions/listen` 受保護資料。請先使用

OAuth 範例
再 [設計受保護的遠端部署。](../mcp-oauth2-demo/README.md) Event Grid 及 Event Hubs 設計練習
在邊緣保留標準 MCP 端點，並在工具後方使用訊息代理，

## 除非用戶端與伺服器都刻意實作相同的自訂傳輸方式。這樣可保留用戶端互通性，並將訊息代理的

傳遞語義與協定行為分開。
對於 Event Grid，請決定 webhook 如何在確認收到事件時，與工具完成操作分開處理；如何偵測重複事件；以及可以在哪裏
取得回覆。對於 Event Hubs，請定義分區鍵、取用者檢查點、
排序及保留期限。在兩種設計中，均應使用受管理的認證、最低

權限、加密、安全的遙測資料，以及每項操作的授權。
測試亂序傳遞、重複傳遞、超大訊息、
取消、過期請求及遺失回覆。在有界工作負載下量度延遲和佇列
深度。佇列範例的測試並不能證明 Azure 訊息代理的實際
傳遞、部署或效能；這些都需要已配置的資源及獨立測試。

檢查及回顧
進程內佇列範例是否提供持久傳遞？否。其有界
佇列示範的是單一進程內的訊息交換及清理。分散式
適配器需要獨立驗證身份驗證、傳遞及重播
行為，同時保留 MCP 請求和回應合約。

## 參考資料

傳輸方式要求
Streamable HTTP
Python SDK v2.3.0
接下來

## 上一頁

- [上下文工程](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [下一頁](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [協定功能](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 下一步

**上一頁:** [上下文工程](../mcp-contextengineering/README.md) ·
**下一頁:** [協定功能](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
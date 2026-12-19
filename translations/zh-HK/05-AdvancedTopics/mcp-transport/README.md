# 在不更改 MCP 的情況下改造傳輸方式

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 及官方 `mcp` SDK **2.3.0**, 固定於
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載及
雲端資源佈建。請先完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
傳輸方式負責在用戶端與伺服器之間傳送 MCP 訊息。
毒性訊息會重複處理失敗，因此需要制定明確的
處理政策，而非無止境地重試。
冪等操作可以重複執行而不會產生額外效果。
伺服器傳送事件 (SSE) 是伺服器透過 HTTP 傳送事件的方式。
JSON-RPC 是用於請求和回應的訊息格式。
多輪往返請求 (MRTR) 可讓伺服器在用戶端
收到回應後重試操作之前，先要求輸入資料。

## 學習目標

- 區分 JSON-RPC/MCP 語義與傳輸方式的傳遞機制。
- 實作有界限的佇列、回應關聯及取消清理。
- 保留每個請求的中繼資料及目前的探索行為。
- 評估 Event Grid/和 Event Hubs 設計，但不要憑空杜撰 SDK 介面。
- 若需要可互通的用戶端連線，應優先採用標準傳輸方式。

## 執行範例

這個 [佇列傳輸方式](../../../../05-AdvancedTopics/samples/queue_transport.py) 示範了
介接器的邊界。它使用公開的低階 `Server` 回呼，
官方 SDK 記憶體串流，以及 `ClientSession`.

從 `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

佇列範例會列出一項 `echo` 工具並印出 `Bounded queue transport`.
測試會顯示通過/或失敗的摘要。如果 `mcp` 無法匯入，請啟用
環境，並參閱 [模組設定](../README.md#run-and-validate).

兩個有界限、每個只容納一則訊息的佇列會傳送 `SessionMessage` 用戶端與伺服器之間的物件。SDK 會處理請求 ID、探索、版本中繼資料、
結構描述及回應封套。介接器會在工作群組中啟動伺服器，
並在連線關閉時取消
及等待其結束。酬載驗證會/將回聲輸入限制為 1,000 個字元。
這是一種

用於教學的程序內傳輸方式 **，並非訊息代理程式的線路格式、**, 持久佇列或分散式授權機制。它並不聲稱支援
Event Grid、Event Hubs、Kafka 或 Pulsar 連線。真正的網絡介接器
必須自行序列化及驗證訊框，並驗證通訊對等端的身份。
保留目前的合約

## 每個請求都是獨立完整的；探索不會建立工作階段。

使用
、每個請求的版本和用戶端功能，以及 `server/discover`處理結果時所用的
`resultType` 。穩定清單會包括目前的快取提示。請將
傳輸方式的訊息識別碼與 JSON-RPC 請求 ID 區分開來。

傳送與原始操作相關的請求範圍進度及診斷通知。傳回 MRTR
結果，並處理 `input_required` 用戶端的重試，而非主動發出反向 RPC。驗證任何
延續狀態，亦不要根據佇列分區推斷授權。
持久訊息代理程式的至少一次傳遞，不代表具有副作用的工具

就能恰好執行一次。請定義應用程式冪等性、重複抑制、有界限的
保留期限、截止時間、取消及毒性訊息處理方式。在結果不確定時重新傳遞，
不得在不作提示的情況下，令付費操作執行兩次。
標準 HTTP 替代方案

## 這個

HTTP 範例 [使用官方 Streamable HTTP](../../../../05-AdvancedTopics/samples/http_server.py) 傳輸方式及迴圈主機
Origin 檢查。請在模組目錄中執行：/目前的 POST 請求會在

```powershell
python samples\http_server.py
```

及 `Mcp-Method` （如有需要時）傳送。 `Mcp-Name` 與本文中繼資料必須一致。GET 串流、SSE 事件
`MCP-Protocol-Version` ID、
重新傳遞及協定工作階段標頭，均不屬於 `Last-Event-ID` 目前的傳輸方式。長時間存在的變更通知會使用選擇啟用的
POST 串流。
`subscriptions/listen` 本機算術伺服器刻意不設驗證，亦不包含任何

受保護資料。設計受保護的遠端部署之前，請先使用
OAuth 範例 [。](../mcp-oauth2-demo/README.md) Event Grid 和 Event Hubs 設計練習
除非用戶端和伺服器都刻意實作相同的自訂傳輸方式，否則應在邊緣保留標準 MCP 端點，並在工具後方使用訊息代理程式。這樣可維持用戶端互通性，並將訊息代理程式的傳遞語義與協定行為分開。

## 對於 Event Grid，請決定 webhook 如何在工具完成之前確認已收到事件、如何偵測重複事件，以及在哪裏可以取得回覆。對於 Event Hubs，請定義分區索引鍵、取用者檢查點、排序及保留期限。兩種設計都應使用受管理的憑證、最低權限、加密、安全的遙測資料，以及逐項操作的授權。

測試亂序傳遞、重複傳遞、超大訊息、取消、過期請求及遺失回覆。在有界限的工作負載下量度延遲及佇列深度。佇列範例的測試並不能證明 Azure 訊息代理程式在實際環境中的傳遞、部署或效能；這些都需要佈建資源並另行測試。
檢查與回顧
程序內佇列範例會否提供持久傳遞？不會。其有界限的佇列只示範同一程序內的訊息交換及清理。分散式介接器需要獨立驗證驗證、傳遞及重播行為，同時保留 MCP 請求和回應合約。
參考資料

傳輸要求
Streamable HTTP
Python SDK v2.3.0
下一步
上一頁

上下文工程
下一頁
協定功能
上一頁
下一頁

## 參考資料

傳輸要求
Streamable HTTP
Python SDK v2.3.0
下一步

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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
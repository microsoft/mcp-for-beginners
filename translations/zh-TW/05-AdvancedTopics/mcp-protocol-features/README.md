# 無狀態 MCP 應用程式中的通訊協定功能

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
所有可執行的 Python 範例皆使用 **3.13.17** 以及官方 `mcp` SDK
**2.3.0**. 安裝 [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) 以使用
`pytest` **9.2.0** 和固定版本的相依套件組合。

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載，
以及雲端資源佈建。請完成 [模組 09](../../09-CaseStudy/README.md),
然後準備好 [本機測試環境](../README.md#run-and-validate).
存留時間 (TTL) 表示快取結果可重複使用的時間長度。
JSON-RPC 是請求、回應和錯誤所使用的訊息格式。
伺服器傳送事件 (SSE) 透過 HTTP 傳送伺服器事件。

## 學習目標

- 不經初始化交握即可探索伺服器功能。
- 操作工具、資源、資源範本和提示。
- 回報請求範圍內的進度，並清理已取消的工作。
- 完成多次往返請求 (MRTR).
- 區分通訊協定錯誤與工具執行失敗。
- 套用目前的快取提示、記錄規則和擴充邊界。

## 執行實際範例

從 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

這個 [伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 和
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 是本
課程的可執行原始碼。用戶端會以 `sys.executable`,
使用 `Client(..., mode="2026-07-28")`，並呼叫探索、列出工具、
讀取資源、取得提示，以及呼叫會請求輸入的工具。它不會呼叫
`initialize()` ，也不會宣告 Roots、Sampling 或 Logging。

用戶端會輸出 `Protocol: 2026-07-28 complete`、工具清單、資源，
以及簡介和觀察工具的結果。測試命令會回報
通過/失敗摘要。如果 `mcp` 匯入失敗，請從
模組設定 [啟用環境](../README.md#run-and-validate) 並再次執行命令。

## 探索與請求中繼資料

`server/discover` 會宣告支援的版本、功能和伺服器
識別資訊。每個請求都會各自帶上版本和用戶端
功能，記錄用戶端身分則是建議做法。在 `_meta`中，SDK 會加上這些欄位。探索不代表已建立經過驗證的工作階段，也不會授予權限。
不要將用戶端身分中繼資料視為呼叫者身分的證明。
用戶端會明確呼叫

、驗證傳回的 `client.session.send_discover("2026-07-28")`,
，並採用該版本。在 SDK 2.3.0 中，強制使用 `DiscoverResult`現代模式可能會預先填入合成的探索資訊；僅僅呼叫
並不能證明曾進行線路探測。
`session.discover()` 採用實際結果會更新本機中繼資料，但不會建立通訊協定工作階段。
一般成功結果會帶有
。探索、

清單、資源讀取和資源範本清單也會帶有 `resultType: "complete"`和
。TTL 為零表示不重複使用任何新鮮度快取。即使資源 URI 相符，私人快取資料仍 `ttlMs`
必須限定在獲授權的呼叫者範圍內。 `cacheScope`請以確定性的順序傳回工具，不必按字母排序。
。
。

## 多次往返請求

這個 `prepare_brief` 工具需要一個不含敏感資訊的受眾選項：

1. 用戶端會以主題呼叫工具。
2. 伺服器會檢查用戶端是否具備 elicitation 功能，並傳回一個
   `InputRequiredResult` ，其中包含 `elicitation/create` 請求和物件結構描述。
3. 用戶端收集受眾資訊，並以
   `inputResponses`再次呼叫相同工具，這次使用新的 JSON-RPC 請求 ID。
4. 伺服器會讀取 `ctx.input_responses`、驗證答案，並傳回
   已完成的簡介。

高階 `Client` 會透過其回呼處理重試。測試也會
使用 `client.session.call_tool(..., allow_input_required=True)` 檢視
中間結果並明確提供回應。刻意不使用 SDK 2.3.0 的舊版
`ctx.elicit()` 回傳通道輔助程式 **，** 現代
伺服器也不使用它。在答案經過驗證之前，不會執行任何有副作用的工作。

若有提供不透明的 `requestState`，必須原樣回傳。會影響存取權或商業邏輯的伺服器狀態，應綁定完整性、主體、
請求參數和到期時間。一次性動作也需要伺服器端
重放防護。這個唯讀的受眾範例不需要延續狀態，
也不會將 elicitation 視為身分驗證或動作核准。
。

## 進度與取消

`stream_observations` 會處理有界限的合成批次。每完成一筆
記錄，就會產生 `ctx.report_progress(...)`；只有整個批次完成後才會傳回結果。
用戶端會提供進度回呼，以接收這些請求範圍內的通知。
。

請使用可感知取消的 await、有界限的批次、截止時間和 `finally`
清理程序。不要捕捉 `BaseException` 或抑制取消。取消
MCP 請求不會復原下游寫入。重試中斷的請求之前，請先判斷應用程式是否需要冪等性金鑰。
。

長時間執行的變更通知屬於 `subscriptions/listen`，也就是使用者選擇啟用的
POST 回應串流，而不是獨立的 GET 或整個工作階段共用的 SSE 通道。
單一作業的進度會留在該作業的回應串流中。

## 。

資源、提示與錯誤 `lesson://catalog`伺服器提供
`lesson://documents/{document}`、範本 `review_evidence`和提示。文件參數會採用允許清單，而不會被解讀為檔案系統路徑。提示
會建立建議提供給模型的輸入；它不是可執行的授權政策。
。

| 失敗情況 | 目前的處理方式 |
| --- | --- |
| 不支援的版本 | JSON-RPC `-32022`，並附上支援的版本 |
| HTTP 路由/標頭不一致 | JSON-RPC `-32020` |
| 缺少必要功能 | JSON-RPC `-32021` |
| 找不到資源或參數無效 | JSON-RPC `-32602` |
| 未知的方法 | JSON-RPC `-32601` |
| 工具驗證/提供者失敗 | 工具結果包含 `isError: true` |

透過 Streamable HTTP 傳輸時，狀態碼也會傳達部分結果：

- 例如已移除的 `ping`這類不支援的方法，會傳回 HTTP `404` ，並附上
  `-32601`。這與端點完全不支援 `404` MCP
  時僅傳回的錯誤不同。
- 已接受的通知 POST 會傳回 `202 Accepted` ，且沒有本文。七月版核心
  沒有定義任何 HTTP 用戶端必須傳送的用戶端通知；若要取消 HTTP 請求，請關閉其回應。
  。
- 當呼叫在完成前送出進度時，伺服器會提交一個
  `text/event-stream` 回應。伺服器應傳送 `X-Accel-Buffering: no` ，避免
  代理伺服器緩衝資料，並以定期傳送的 SSE 註解維持連線。若呼叫沒有傳送任何內容，則會傳回一般 JSON。
  。

`test_http_request_contract_and_boundary` 和
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
中的 [測試/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) 會檢查每個案例。

對預期的工具失敗情況，請使用 SDK 的 `ToolError` ；不要傳回看似成功、但以「Error」開頭的字串。不要暴露包含金鑰、權杖或原始例外負載的提供者
URL。
。

## 記錄與擴充

stdio 的作業記錄請寫入 stderr，絕不可寫入 stdout。部署後的遙測建議使用
OpenTelemetry。Protocol Logging 已淘汰；若仍維護此功能，請在每個
請求上設定 `io.modelcontextprotocol/logLevel` ，並對每個 <strong>提出</strong> 請求的呼叫
發出記錄；未提出此要求的呼叫則不要傳送任何通訊協定訊息。 `logging/setLevel`
和 `ping` 已移除。

長時間執行的 Tasks 已移出核心，成為
[Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks).
。請明確協商擴充功能支援。不要將先前的實驗性
`tasks/result` 或 `tasks/list` 範例複製到目前的實作中。這個
有界限的核心範例不會宣告 Tasks。

## 練習

在測試中檢視原始 MRTR 結果。拒絕 elicitation，並確認不會傳回簡介。請在你能控制的提供者作業周圍新增取消測試，
並涵蓋其資源清理；不要假設取消會復原外部動作。
。
。

## 檢查與回顧

一個 `input_required` 結果是否授權副作用？否。它會要求
額外輸入；授權以及任何必要的核准仍是獨立步驟。
探索會描述功能，而目前的每個請求都會攜帶自己的中繼資料，
而非依賴通訊協定工作階段。

## 參考資料

- [修訂記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [多次往返請求](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [v2.3.0 的 Python SDK 原始碼](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 接下來

**上一頁:** [自訂傳輸](../mcp-transport/README.md) ·
**下一頁:** [對抗式多代理推理](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
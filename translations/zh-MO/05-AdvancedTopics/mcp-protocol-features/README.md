# 無狀態 MCP 應用程式中的協定功能

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
所有可執行 Python 範例均使用 **3.13.17** 及官方 `mcp` SDK
**2.3.0**. 安裝 [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) 以取得
`pytest` **9.2.0** 及已鎖定的相依項目集合。

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載、
以及雲端資源配置。請完成 [Module 09](../../09-CaseStudy/README.md),
然後準備好 [本機測試環境](../README.md#run-and-validate).
存活時間 (TTL) 表示快取結果可重用多久。
JSON-RPC 是用於請求、回應和錯誤的訊息格式。
伺服器傳送事件 (SSE) 透過 HTTP 傳送伺服器事件。

## 學習目標

- 無需初始化握手即可探索伺服器功能。
- 測試工具、資源、資源範本和提示。
- 回報請求範圍內的進度，並妥善清理已取消的工作。
- 完成一個多輪往返請求 (MRTR).
- 區分協定錯誤與工具執行失敗。
- 套用現行快取提示、記錄規則及擴充功能界線。

## 執行實際範例

在 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

此 [伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 和
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 是本課程的可執行來源
。用戶端會啟動一個真實的 stdio 子程序，並透過 `sys.executable`,
使用 `Client(..., mode="2026-07-28")`，以及呼叫探索、工具清單、
資源讀取、提示擷取和一個會要求使用者輸入的工具。它不會呼叫
`initialize()` 或宣告 Roots、Sampling 或 Logging。

用戶端會輸出 `Protocol: 2026-07-28 complete`、工具清單、資源
以及簡報和觀察工具的結果。測試命令會顯示
通過/失敗摘要。如果 `mcp` 匯入失敗，請從
模組設定 [啟用環境](../README.md#run-and-validate) 並再次執行命令。

## 探索與請求中繼資料

`server/discover` 會宣告支援的版本、功能及伺服器
身分。每個請求都會獨立攜帶其版本和用戶端
功能，位於 `_meta`；建議識別用戶端。SDK
會填入這些欄位。探索並非經驗證的工作階段或權限
授予。不要將用戶端身分中繼資料視為呼叫方身分的證明。

用戶端會明確呼叫 `client.session.send_discover("2026-07-28")`,
驗證傳回的 `DiscoverResult`，並採用該值。在 SDK 2.3.0 中，強制使用
現代模式可能會預先填入合成的探索資料；之後只呼叫
`session.discover()` 本身，並不能證明曾進行線路探測。
採用實際結果會更新本機中繼資料，而不會建立協定
工作階段。

一般成功結果會帶有 `resultType: "complete"`。探索、
清單、資源讀取和資源範本清單也會帶有 `ttlMs`
及 `cacheScope`。TTL 為零表示不重用新鮮資料。私人快取資料
即使資源 URI 相同，也必須限定於獲授權的呼叫方。
傳回確定性的工具排序；不必按字母順序排列。

## 多輪往返請求

此 `prepare_brief` 工具需要選擇非敏感的受眾：

1. 用戶端以主題呼叫工具。
2. 伺服器會檢查用戶端的 elicitation 功能，然後傳回一個
   `InputRequiredResult` ，並附有一個 `elicitation/create` 請求和物件結構描述。
3. 用戶端收集受眾資料，然後以
   `inputResponses`重試相同工具，並使用新的 JSON-RPC 請求 ID。
4. 伺服器讀取 `ctx.input_responses`、驗證答案，然後傳回
   已完成的簡報。

高階 `Client` 會透過其回呼處理重試。測試亦
使用 `client.session.call_tool(..., allow_input_required=True)` 檢查
中間結果並明確提供回應。SDK 2.3.0 的舊式
`ctx.elicit()` 反向通道輔助程式刻意 <strong>不</strong> 由現代
伺服器使用。在答案獲驗證前，不會執行任何有副作用的工作。

不透明的 `requestState`（如有）必須原樣回傳。請以完整性、主體、
請求參數及有效期繫結，保護會影響存取或商業邏輯的伺服器狀態。
一次性操作亦需要伺服器端
重播防護。此唯讀受眾範例不需要延續
狀態，亦不會將 elicitation 視為驗證或操作核准。

## 進度與取消

`stream_observations` 會處理有界限的合成批次。每完成一筆
記錄便會產生 `ctx.report_progress(...)`；只有在
批次完成後才會傳回結果。用戶端提供進度回呼，以接收這些
限定於請求的通知。

使用可感知取消的 await、有界限的批次、期限及 `finally`
清理程序。不要捕捉 `BaseException` 或抑制取消。取消一個
MCP 請求不會復原下游寫入。重試失敗的
請求前，請先判斷應用程式是否需要冪等性金鑰。

長期變更通知屬於 `subscriptions/listen`，即選擇加入的
POST 回應串流，而非獨立 GET 或工作階段層級的 SSE 通道。
單一操作的進度會留在該操作的回應串流中。

## 資源、提示與錯誤

伺服器提供 `lesson://catalog`、範本
`lesson://documents/{document}`及 `review_evidence`。文件參數採用允許清單，而非當作檔案系統路徑解讀。提示
會建立建議的模型輸入；它並非可執行的授權政策。
對應目前的

| 失敗 | 現行處理方式 |
| --- | --- |
| 不支援的版本 | JSON-RPC `-32022`，並附上支援的版本 |
| HTTP 路由/標頭不符 | JSON-RPC `-32020` |
| 缺少必要功能 | JSON-RPC `-32021` |
| 找不到資源或參數無效 | JSON-RPC `-32602` |
| 未知方法 | JSON-RPC `-32601` |
| 工具驗證/提供者失敗 | 帶有 `isError: true` |

在 Streamable HTTP 上，狀態碼亦承載部分回應：

- 已移除的 `ping`等不支援的方法會傳回 HTTP `404` ，狀態為
  `-32601`。這與端點完全不支援 `404` MCP 時傳回的單獨
  不同。
- 已接受的通知 POST 會傳回 `202 Accepted` 並且不含本文。7 月核心規範
  並未定義 HTTP 用戶端必須傳送的用戶端通知；若要取消
  HTTP 請求，請關閉其回應。
- 呼叫在完成前發出進度時，伺服器會提交一個
  `text/event-stream` 回應。伺服器 SHOULD 傳送 `X-Accel-Buffering: no` ，以便
  代理伺服器不會緩衝資料，並以定期 SSE 註解保持連線。沒有
  發出任何內容的呼叫會傳回純 JSON。

`test_http_request_contract_and_boundary` 及
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
位於 [測試/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) 會檢查每個案例。

對預期的工具失敗，請引發 SDK 的 `ToolError` ；不要傳回一個
看似成功且以「Error」開頭的字串。不要公開含有金鑰、權杖或原始例外負載的提供者
URL。

## 記錄與擴充功能

stdio 的操作記錄寫入 stderr，絕不可寫入 stdout。已部署的遙測資料宜使用
OpenTelemetry。協定 Logging 已棄用；如
仍在維護，請在 `io.modelcontextprotocol/logLevel` 每個 <strong>請求</strong> 呼叫中設定
，並且對沒有提供此設定的呼叫不發出協定訊息。 `logging/setLevel`
Tasks `ping` 及 Notifications 已移除。

長時間執行的 Tasks 已移出核心，成為
[Tasks extension](https://modelcontextprotocol.io/extensions/tasks).
請明確協商擴充功能支援。不要將過往實驗性的
`tasks/result` 或 `tasks/list` 範例照搬到目前的實作中。此
有界限的核心範例不會宣告 Tasks。

## 練習

在測試中檢查原始 MRTR 結果。拒絕 elicitation，並確認不會傳回
簡報。為你控制的提供者操作加入取消測試，
並包括其資源清理，而不是假設取消
能撤銷外部操作。

## 檢查與回顧

一個 `input_required` 結果是否授權副作用？否。它只是要求
額外輸入；授權及任何必要的核准仍須分開處理。
探索會描述功能，而每個現行請求都會攜帶自己的
中繼資料，不會依賴協定工作階段。

## 參考資料

- [修訂記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [多輪往返請求](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python SDK v2.3.0 原始碼](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 下一步

**上一篇:** [自訂傳輸](../mcp-transport/README.md) ·
**下一篇:** [對抗式多代理推理](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
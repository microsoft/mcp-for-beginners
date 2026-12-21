# 無狀態 MCP 應用程式中的通訊協定功能

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
所有可執行的 Python 範例皆使用 **3.13.17** 和官方 `mcp` SDK
**2.3.0**. 安裝 [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) 以取得
`pytest` **9.2.0** 及固定版本的相依套件組合。

**第 5 階段 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載
與雲端資源佈建。請先完成 [模組 09](../../09-CaseStudy/README.md),
然後準備 [本機測試環境](../README.md#run-and-validate).
存留時間 (TTL) 表示快取結果可重複使用的時間長度。
JSON-RPC 是用於要求、回應及錯誤的訊息格式。
伺服器傳送事件 (SSE) 會透過 HTTP 傳送伺服器事件。

## 學習目標

- 不進行初始化交握，探索伺服器功能。
- 操作工具、資源、資源範本及提示。
- 回報要求範圍內的進度，並清理已取消的工作。
- 完成多次往返要求 (MRTR).
- 區分通訊協定錯誤與工具執行失敗。
- 套用目前的快取提示、記錄規則及擴充功能界線。

## 執行實際範例

從 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

伺服器 [和](../../../../05-AdvancedTopics/samples/advanced_server.py) 以及
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 是本
課程的可執行原始碼。用戶端會啟動真正的 stdio 子程序，並 `sys.executable`,
使用 `Client(..., mode="2026-07-28")`，並呼叫探索、工具清單、
讀取資源、取得提示，以及呼叫會引發要求的工具。它不會呼叫
`initialize()` 或宣告 Roots、Sampling 或 Logging。

用戶端會印出 `Protocol: 2026-07-28 complete`、工具清單、資源，
以及簡報與觀察工具的結果。測試命令會顯示
通過/／失敗摘要。如果 `mcp` 匯入失敗，請從
模組設定 [啟用環境，](../README.md#run-and-validate) 然後重新執行命令。

## 探索與要求中繼資料

`server/discover` 會宣告支援的版本、功能及伺服器
身分。每個要求都會各自帶有版本及用戶端
功能，位於 `_meta`；建議提供用戶端識別資訊。SDK 會
自動填入這些欄位。探索並非經過驗證的工作階段，也不會授予權限。不要將用戶端身分中繼資料視為呼叫者身分的證明。
用戶端會明確呼叫

，驗證傳回的 `client.session.send_discover("2026-07-28")`,
，並採用該結果。在 SDK 2.3.0 中，強制使用 `DiscoverResult`現代模式可能會預先填入合成的探索資料；之後單純呼叫
並不能證明曾進行線上探測。
`session.discover()` 採用實際結果會更新本機中繼資料，而不會建立通訊協定工作階段。
一般成功結果會帶有
。探索、

清單、資源讀取及資源範本清單也會帶有 `resultType: "complete"`和
。TTL 為零表示不重複使用新鮮度資料。私人快取資料 `ttlMs`
即使資源 URI 相符，仍必須限定於獲授權的呼叫者。 `cacheScope`請採用確定性的工具排序；不必依字母順序排列。
MRTR
這項

## 工具需要選擇不敏感的對象：

用戶端會以主題呼叫工具。 `prepare_brief` 伺服器會檢查用戶端是否具備引發要求的能力，並傳回一個

1. 其中包含
2. 要求和物件結構描述。
   `InputRequiredResult` 用戶端收集對象資訊，並以 `elicitation/create` 再次呼叫同一工具，
3. 使用新的 JSON-RPC 要求 ID。
   `inputResponses`伺服器讀取
4. ，驗證答案，並傳回 `ctx.input_responses`已完成的簡報。
   高階

會透過其回呼處理重試。測試也會 `Client` 使用
檢視 `client.session.call_tool(..., allow_input_required=True)` 中間結果，並明確提供回應。SDK 2.3.0 的舊版
反向通道輔助程式刻意不
`ctx.elicit()` 使用 **；現代** 伺服器不會使用它。在答案通過驗證前，不會執行任何有副作用的工作。
不透明的

若有提供，必須原樣回傳。請保護 `requestState`會影響存取權或商業邏輯的伺服器狀態，並將其繫結至完整性、主體、
要求參數及到期時間。單次操作也需要伺服器端
重播防護。這個唯讀對象範例不需要延續狀態，
也不會將引發要求視為驗證身分或核准操作。
進度與取消

## 會處理有上限的合成批次。每完成一筆

`stream_observations` 記錄就會產生
；只有在 `ctx.report_progress(...)`批次完成後才會傳回結果。用戶端提供進度回呼，以接收這些
要求範圍內的通知。
使用可感知取消的 await、有上限的批次、期限及

清理程序。不要攔截 `finally`
或抑制取消。取消 `BaseException` MCP 要求不會復原下游寫入。重試失敗的
要求前，請先判斷應用程式是否需要冪等性金鑰。
長時間存在的變更通知應使用

，這是選擇加入的 `subscriptions/listen`POST 回應串流，而非獨立的 GET 或整個工作階段共用的 SSE 通道。
單一作業的進度會保留在該作業的回應串流中。
資源、提示與錯誤

## 伺服器提供

、範本 `lesson://catalog`及
`lesson://documents/{document}`。文件參數 `review_evidence`採用允許清單，而非解讀為檔案系統路徑。提示
會建立建議的模型輸入；它不是可執行的授權政策。
失敗情況

| 目前的處理方式 | 不支援的版本 |
| --- | --- |
| JSON-RPC | ，並附上支援的版本 `-32022`HTTP 路由 |
| 標頭不符/JSON-RPC | 缺少必要功能 `-32020` |
| JSON-RPC | 找不到資源或參數無效 `-32021` |
| JSON-RPC | 未知的方法 `-32602` |
| JSON-RPC | 工具驗證 `-32601` |
| 提供者失敗/含有 | 的工具結果 `isError: true` |

使用 Streamable HTTP 時，狀態碼也會傳達部分回應內容：

- 已移除的方法（例如 `ping`）會傳回 HTTP `404` ，並附上
  `-32601`。這與端點完全不支援 `404` 時只傳回
  的情況不同。
- 已接受的通知 POST 會傳回 `202 Accepted` ，且不含本文。七月版核心規格
  沒有定義 HTTP 用戶端必須傳送的用戶端通知；若要取消 HTTP 要求，請關閉其回應。
  如果呼叫在完成前送出進度，伺服器會提交一個
- 回應。伺服器應傳送
  `text/event-stream` ，避免 `X-Accel-Buffering: no` 代理伺服器緩衝資料，並以定期的 SSE 註解維持連線。沒有
  送出任何內容的呼叫則會傳回純 JSON。
  以及

`test_http_request_contract_and_boundary` 位於
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
的 [tests/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) 會檢查每個案例。

對預期的工具失敗，請引發 SDK 的 `ToolError` ；不要傳回看似成功、但以「Error」開頭的字串。不要公開包含金鑰、權杖或原始例外內容的提供者
URL。
記錄與擴充功能

## stdio 的作業記錄請寫入 stderr，絕不可寫入 stdout。部署遙測時，建議使用

OpenTelemetry。通訊協定 Logging 已棄用；若仍維護此功能，請在
每個
提出要求的 `io.modelcontextprotocol/logLevel` 呼叫中設定 **，而對於未提出要求的呼叫，不要傳送任何通訊協定訊息。** 及
已移除。 `logging/setLevel`
長時間執行的 Tasks 已從核心規格移至 `ping` Tasks 擴充功能

請明確協商擴充功能支援。不要將過去的實驗性
[或](https://modelcontextprotocol.io/extensions/tasks).
範例複製到目前的實作中。這個
`tasks/result` 有界的核心範例不會宣告 Tasks。 `tasks/list` 實作練習
在測試中檢查原始 MRTR 結果。拒絕引發要求，並確認不會傳回簡報。針對你能控制的提供者作業加入取消測試，並測試其資源清理；不要假設取消會復原外部操作。

## 檢查與回顧

一個
結果能授權副作用嗎？不能。它只是要求
額外輸入；授權及任何必要的核准仍須分開處理。
探索會說明功能，而目前的每個要求都會攜帶自己的

## 中繼資料，不會依賴通訊協定工作階段。

參考資料 `input_required` 修訂紀錄
MRTR
Python SDK v2.3.0 原始碼
接下來

## 上一頁

- [自訂傳輸](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [下一頁](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [對抗式多代理推理](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 上一頁

**：:** [自訂傳輸](../mcp-transport/README.md) ·
**下一頁:** [對抗式多代理推理](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 無狀態 MCP 應用程式中的協定功能

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
所有可執行的 Python 範例均使用 **3.13.17** 及官方 `mcp` SDK
**2.3.0**. 安裝 [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) 以取得
`pytest` **9.2.0** 及已固定版本的相依套件集。

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括環境設定、下載、
及雲端佈建。請先完成 [Module 09](../../09-CaseStudy/README.md),
然後準備好 [本機測試環境](../README.md#run-and-validate).
存留時間 (TTL) 表示快取結果可重用多久。
JSON-RPC 是用於請求、回應及錯誤的訊息格式。
伺服器傳送事件 (SSE) 透過 HTTP 傳送伺服器事件。

## 學習目標

- 無需初始化握手即可探索伺服器功能。
- 使用工具、資源、資源範本及提示。
- 回報要求範圍內的進度，並清理已取消的工作。
- 完成多輪往返請求 (MRTR).
- 區分協定錯誤與工具執行失敗。
- 套用目前的快取提示、記錄規則及擴充功能界線。

## 執行實際範例

由 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

此 [伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 及
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 是本
課程的可執行原始碼。用戶端會啟動真正的 stdio 子程序，並 `sys.executable`,
使用 `Client(..., mode="2026-07-28")`，以及呼叫探索、列出工具、
讀取資源、擷取提示，並呼叫會要求額外輸入的工具。它不會呼叫
`initialize()` 或宣告 Roots、Sampling 或 Logging。

用戶端會列印 `Protocol: 2026-07-28 complete`、工具清單、資源，
以及簡報和觀察工具的結果。測試命令會顯示
通過/失敗摘要。如果 `mcp` 匯入失敗，請啟用
模組設定 [中的](../README.md#run-and-validate) 環境，然後再次執行命令。

## 探索與請求中繼資料

`server/discover` 會宣告支援的版本、功能及伺服器
身分。每個請求都會各自包含版本及用戶端
功能（位於 `_meta`）；建議提供用戶端識別資料。SDK 會
為這些欄位加上標記。探索不代表已驗證的工作階段或已授予權限。不要把用戶端識別中繼資料當作呼叫者身分的證明。
用戶端會明確呼叫

、驗證回傳的 `client.session.send_discover("2026-07-28")`,
，並採用該結果。在 SDK 2.3.0 中，強制使用 `DiscoverResult`現代模式可能會預先填入合成的探索資料；事後單純呼叫
並不能證明曾進行線上探測。
`session.discover()` 採用真實結果會更新本機中繼資料，但不會建立協定工作階段。
一般成功結果會帶有
。探索、

清單、資源讀取及資源範本清單也會帶有 `resultType: "complete"`及
。TTL 為零表示不重用仍新鮮的快取。私人快取資料 `ttlMs`
即使資源 URI 相同，也必須限定在獲授權的呼叫者範圍內。 `cacheScope`工具排序應具確定性，但不必按字母排序。
多輪往返請求
此

## 工具需要一個不涉及敏感資料的對象選項：

用戶端以一個主題呼叫工具。 `prepare_brief` 伺服器會檢查用戶端是否具備 elicitation 功能，並回傳一個

1. 包含
2. 請求及物件結構描述的
   `InputRequiredResult` 。 `elicitation/create` 用戶端收集對象資料，然後以
3. 再次呼叫同一工具，並使用新的 JSON-RPC 請求 ID。
   `inputResponses`。
4. 伺服器讀取 `ctx.input_responses`、驗證答案，然後回傳
   已完成的簡報。

高階 `Client` 會透過其回呼處理重試。測試亦會
使用 `client.session.call_tool(..., allow_input_required=True)` 檢視
中途結果並明確提供回應。SDK 2.3.0 的舊版
`ctx.elicit()` 反向通道輔助程式特意 <strong>不</strong> 用於現代
伺服器。在答案驗證完成前，不會執行任何具副作用的工作。

如有不透明的 `requestState`，必須原樣回傳。請透過完整性、主體、請求參數及到期時間綁定，保護會影響存取權或業務邏輯的
伺服器狀態。一次性操作亦需要伺服器端
重播保護。這個唯讀的對象範例不需要延續狀態，
亦不會把 elicitation 視為驗證或操作核准。
進度與取消

## 會處理有上限的合成批次。每完成一筆

`stream_observations` 記錄便會產生
；只有在整個批次完成後，才會回傳結果。用戶端可提供進度回呼，以接收這些 `ctx.report_progress(...)`限定於該請求的通知。
使用可配合取消的 await、有上限的批次、期限及
清理程序。不要捕捉

或壓制取消。取消 `finally`
MCP 請求不會還原下游寫入。重試已中斷的 `BaseException` 請求前，請先判斷應用程式是否需要冪等性金鑰。
長時間運作的變更通知應使用
，即須選擇啟用的

POST 回應串流，而非獨立 GET 或整個工作階段共用的 SSE 通道。 `subscriptions/listen`單一操作的進度會保留在該操作的回應串流中。
資源、提示與錯誤
伺服器會提供

## 、範本

及 `lesson://catalog`。文件參數會採用允許清單驗證，而不會被當作檔案系統路徑解讀。提示
`lesson://documents/{document}`會建立建議的模型輸入；它並非可執行的授權政策。 `review_evidence`失敗情況
目前的處理方式
不支援的版本

| JSON-RPC 錯誤，並附上支援的版本 | HTTP 路由 |
| --- | --- |
| 標頭不符 | JSON-RPC 錯誤 `-32022`缺少必要功能 |
| JSON-RPC 錯誤/找不到資源或參數無效 | JSON-RPC 錯誤 `-32020` |
| 未知的方法 | JSON-RPC 錯誤 `-32021` |
| 工具驗證 | 提供者失敗 `-32602` |
| 工具結果包含 | 使用 Streamable HTTP 時，狀態碼會承載部分答案： `-32601` |
| 已移除的方法（例如/）會回傳 HTTP | ，並附上 `isError: true` |

。這與不支援

- MCP 的端點只回傳裸 `ping`的情況不同。 `404` 已接受的通知 POST 會回傳
  `-32601`，且沒有內文。7 月版核心規格 `404` 沒有定義任何 HTTP 用戶端必須傳送的用戶端通知；如要取消 HTTP
  請求，請關閉其回應。
- 如果呼叫在完成前發出進度通知，伺服器便會提交 `202 Accepted` 回應。伺服器 SHOULD 傳送
  ，以免代理伺服器緩衝資料；定期傳送 SSE 註解可令串流保持連線。若呼叫
  沒有發出任何內容，則會回傳一般 JSON。
- 以及
  `text/event-stream` 中的 `X-Accel-Buffering: no` 會逐一檢查各個情況。
  。
  SDK 的

`test_http_request_contract_and_boundary` 對於預期中的工具失敗，請擲出 SDK 的
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
；不要回傳一個看似成功、但以「Error」開頭的字串。不要公開包含金鑰、權杖或原始例外內容的提供者 [URL。/test_advanced記錄與擴充功能](../../../../05-AdvancedTopics/tests/test_advanced.py) stdio 的操作記錄應寫入 stderr，絕不可寫入 stdout。部署遙測時，優先使用

OpenTelemetry。Protocol Logging 已棄用；如仍要維護，請在 `ToolError` 每個
要求
的呼叫中設定

## ，並且不要為省略該設定的呼叫發出協定訊息。

及
已移除。
長時間運作的 Tasks 已從核心移至 `io.modelcontextprotocol/logLevel` Tasks 擴充功能 **。** 請明確協商擴充功能支援。不要把先前的實驗性
或 `logging/setLevel`
範例複製到目前的實作中。這個 `ping` 有界核心範例不會宣告 Tasks。

練習
[在測試中檢視原始 MRTR 結果。拒絕 elicitation，並確認沒有回傳任何簡報。為你可控制的提供者操作加入取消測試](https://modelcontextprotocol.io/extensions/tasks).
，並涵蓋其資源清理；不要假設取消
`tasks/result` 會還原外部操作。 `tasks/list` 檢查與總結
一個

## 結果能否授權副作用？不能。它只是要求

提供額外輸入；授權及任何必要的核准仍須分開處理。
探索用於描述功能，而每個目前的請求都會帶有自己的
中繼資料，不會依賴協定工作階段。
參考資料

## 修訂記錄

MRTR `input_required` Python SDK v2.3.0 原始碼
下一步
上一頁
自訂傳輸

## 下一頁

- [對抗式多智能體推理](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [.](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [。](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 。

**。:** [。](../mcp-transport/README.md) ·
**。:** [。](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 無狀態 MCP 應用程式中的協定功能

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
所有可執行的 Python 範例均使用 **3.13.17** 及官方 `mcp` SDK
**2.3.0**. 安裝 [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) 以供
`pytest` **9.2.0** 及已鎖定的依賴項集合使用。

**第 5 階段 · 進階 · 預計需時 60–120 分鐘**, 不包括環境設定、下載，
及雲端資源配置。請先完成 [模組 09](../../09-CaseStudy/README.md),
然後準備好 [本機測試環境](../README.md#run-and-validate).
存留時間 (TTL) 表示快取結果可重用的時間長度。
JSON-RPC 是用於請求、回應及錯誤的訊息格式。
伺服器傳送事件 (SSE) 透過 HTTP 傳送伺服器事件。

## 學習目標

- 無需初始化交握即可探索伺服器功能。
- 測試工具、資源、資源範本及提示。
- 回報請求範圍內的進度，並清理已取消的工作。
- 完成多次往返請求 (MRTR).
- 區分協定錯誤與工具執行失敗。
- 套用目前的快取提示、記錄規則及擴充功能邊界。

## 執行實際範例

從 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

此 [伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 及
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 是本課程的可執行原始碼。
本課程。用戶端會啟動真正的 stdio 子程序，並 `sys.executable`,
使用 `Client(..., mode="2026-07-28")`，以及呼叫探索、工具清單，
讀取資源、擷取提示，以及呼叫一個會請求補充資料的工具。它不會呼叫
`initialize()` ，亦不會宣告 Roots、Sampling 或 Logging。

用戶端會列印 `Protocol: 2026-07-28 complete`、工具清單、資源，
以及簡介和觀察工具的結果。測試指令會顯示
通過/／失敗摘要。如果 `mcp` 匯入失敗，請從
模組設定 [中](../README.md#run-and-validate) 啟用環境，然後再次執行指令。

## 探索與請求中繼資料

`server/discover` 會宣告支援的版本、功能及伺服器
身分。每個請求都會各自附帶其版本及用戶端
功能，並置於 `_meta`中；建議識別用戶端。SDK
會為這些欄位加上標記。探索並非已驗證的工作階段，也不會授予權限。請勿將用戶端身分中繼資料視為呼叫者身分的證明。
請勿將用戶端身分中繼資料視為呼叫者身分的證明。

用戶端會明確呼叫 `client.session.send_discover("2026-07-28")`,
並驗證返回的 `DiscoverResult`，然後採用該結果。在 SDK 2.3.0 中，強制啟用
現代模式可能會預先填入合成的探索資料；之後單純呼叫
`session.discover()` 並不能證明曾進行線上探測。
採用真實結果會更新本機中繼資料，而不會建立協定
工作階段。

成功的一般結果會帶有 `resultType: "complete"`。探索、
清單、資源讀取及資源範本清單亦會帶有 `ttlMs`
以及 `cacheScope`。TTL 為零表示不重用新鮮度。私有快取資料
必須限制在獲授權的呼叫者範圍內，即使資源 URI 相符亦然。
請使用確定性的工具排序；不必按字母順序排列。

## MRTR

此 `prepare_brief` 工具需要選擇非敏感的受眾：

1. 用戶端會以一個主題呼叫該工具。
2. 伺服器會檢查用戶端是否具備補充資料請求功能，並返回一個
   `InputRequiredResult` ，附有 `elicitation/create` 請求及物件結構描述。
3. 用戶端收集受眾資料後，會使用
   `inputResponses`再次呼叫同一工具，並使用新的 JSON-RPC 請求 ID。
4. 伺服器會讀取 `ctx.input_responses`、驗證答案，並返回
   已完成的簡介。

高階 `Client` 會透過其回呼處理重試。測試亦會
使用 `client.session.call_tool(..., allow_input_required=True)` 檢視
中間結果並明確提供回應。SDK 2.3.0 的舊式
`ctx.elicit()` 後通道輔助工具特意 <strong>不</strong> 由現代
伺服器使用。答案獲驗證前，不會執行任何具副作用的工作。

不透明的 `requestState`如有提供，必須原樣回傳。請確保
會影響存取或業務邏輯的伺服器狀態，具備完整性、主體、
請求參數及到期時間綁定。一次性操作亦需要伺服器端
重播防護。此唯讀受眾範例不需要延續
狀態，亦不會將補充資料請求視為身份驗證或操作核准。

## 進度與取消

`stream_observations` 會處理有上限的合成批次。每完成一筆
記錄便會產生 `ctx.report_progress(...)`；只有在
整個批次完成後才會返回結果。用戶端可提供進度回呼，以接收這些
請求範圍內的通知。

使用可回應取消的 await、有上限的批次、期限，以及 `finally`
清理程序。請勿捕捉 `BaseException` 或抑制取消。取消一個
MCP 請求不會復原下游寫入操作。重試失敗的
請求前，請先判斷應用程式是否需要冪等性金鑰。

長時間存在的變更通知應使用 `subscriptions/listen`，即選擇加入的
POST 回應串流，而非獨立 GET 或工作階段範圍內的 SSE 通道。
單一操作的進度會留在該操作的回應串流中。

## 資源、提示及錯誤

伺服器提供 `lesson://catalog`、範本
`lesson://documents/{document}`及 `review_evidence`。文件參數會採用允許清單，而不會被解讀為檔案系統路徑。提示
會建立建議的模型輸入；它不是可執行的授權政策。
提示會建立建議的模型輸入；它不是可執行的授權政策。

| 失敗情況 | 目前的處理方式 |
| --- | --- |
| 不支援的版本 | JSON-RPC `-32022`，並列出支援的版本 |
| HTTP 路由/標頭不符 | JSON-RPC `-32020` |
| 缺少必要功能 | JSON-RPC `-32021` |
| 缺少資源或參數無效 | JSON-RPC `-32602` |
| 未知方法 | JSON-RPC `-32601` |
| 工具驗證/提供者失敗 | 帶有 `isError: true` |

工具結果。在 Streamable HTTP 上，狀態碼會承載部分回應：

- 不支援的方法，例如已移除的 `ping`，會返回 HTTP `404` 及
  `-32601`。這與端點不支援 `404` MCP 時單純返回
  的情況不同。
- 已接受的通知 POST 會返回 `202 Accepted` 且沒有本文。七月版核心規格
  未定義任何 HTTP 用戶端必須傳送的用戶端通知；若要取消 HTTP 請求，請關閉其回應。
  未定義任何 HTTP 用戶端必須傳送的用戶端通知；若要取消 HTTP 請求，請關閉其回應。
- 若呼叫在完成前發出進度通知，伺服器會提交一個
  `text/event-stream` 回應。伺服器應傳送 `X-Accel-Buffering: no` ，以便
  代理伺服器不會緩衝資料；定期傳送 SSE 註解則可保持連線。若呼叫沒有發出任何內容，便會返回一般 JSON。
  若呼叫沒有發出任何內容，便會返回一般 JSON。

`test_http_request_contract_and_boundary` 以及
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
中的 [測試/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) 會逐一檢查每種情況。

對預期的工具失敗，請擲出 SDK 的 `ToolError` ；請勿返回一個看似成功、但以「Error」開頭的字串。請勿公開提供者
網址中包含的金鑰、權杖或原始例外酬載。
網址中包含的金鑰、權杖或原始例外酬載。

## 記錄與擴充功能

stdio 的操作記錄應寫入 stderr，絕不可寫入 stdout。部署遙測時，宜使用
OpenTelemetry。協定 Logging 已棄用；如仍需維護，請在
每個 `io.modelcontextprotocol/logLevel` 請求上設定 **，並且對沒有要求** 的呼叫，不要發出任何協定訊息。
以及 `logging/setLevel`
和 `ping` 已移除。

長時間執行的 Tasks 已移出核心，並移至
[Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks).
明確協商擴充功能支援。請勿將舊有實驗性
`tasks/result` 或 `tasks/list` 範例複製到目前的實作中。此
有界核心範例不會宣告 Tasks。

## 練習

檢查測試中的原始 MRTR 結果。拒絕補充資料請求，並確認不會返回簡介。
針對你可控制的提供者操作加入取消測試，並包括資源清理；不要假設取消
會復原外部操作。
會復原外部操作。

## 檢查與回顧

一個 `input_required` 結果能否授權副作用？不能。它只是要求
額外輸入；授權及任何所需核准仍須分開處理。
探索會說明功能，而目前的每個請求都會附帶自己的
中繼資料，而非依賴協定工作階段。

## 參考資料

- [修訂紀錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python SDK v2.3.0 原始碼](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 下一步

**上一頁:** [自訂傳輸](../mcp-transport/README.md) ·
**下一頁:** [對抗式多代理推理](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
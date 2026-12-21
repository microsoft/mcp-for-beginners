# 透過 MCP 處理即時資料

> 本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

可執行範例使用 Python **3.13.17** 及 `mcp` **2.3.0** 中列出的
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載，
以及雲端資源配置。請先完成 [第 09 模組](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
代理程式是一項在應用程式之間接收和分發事件的服務。
Pulsar 訂閱會定義消費者如何共用及確認訊息。
伺服器傳送事件 (SSE) 是一種讓伺服器透過 HTTP 傳送事件的方式。

## 學習目標

- 區分代理程式資料串流與 MCP 回應串流。
- 使用以請求為範圍的進度，處理有限批次的事件。
- 套用背壓、取消、排序及重播政策。
- 選擇工作控制代碼、訂閱或請求進度，並
  從各自的故障中復原。
- 設計 Kafka/／Pulsar 整合，並透過可互通的 MCP 端點提供服務。

## 執行範例

從 `stream_observations` 開始
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)。它會處理 1 至 10 個
合成觀測資料，每處理一筆便回報進度，最後傳回
結構化結果。這些合成值是明確的測試資料，並非
代理程式故障時的正式環境後備方案。

從 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

測試會透過官方 SDK 呼叫，驗證觀測資料的順序和
三次進度更新，並檢查最終的 `resultType: "complete"`.
在用戶端輸出中，請找出包含三筆觀測資料的結果，其
序列值為 `0`, `1`，而 `2`則為。如果 Python 匯入失敗，請啟用
模組設定中的 [環境。](../README.md#run-and-validate).
此 [佇列介接器](../../../../05-AdvancedTopics/samples/queue_transport.py) 示範有界的
單訊息佇列和確定性的傳輸清理。

## 三種不同的串流

| 串流 | 用途 | 存續時間 |
| --- | --- | --- |
| 代理程式主題 | 持久事件和檢查點 | 獨立於 MCP |
| 工具回應/進度 | 回報單一操作的工作進度 | 該請求 |
| `subscriptions/listen` | 選擇接收的變更通知 | 單一 POST 串流 |

不要將任意遙測資料當作 MCP 資源變更通知傳送，也不要
將工具請求無限期保持開啟，充當通用代理程式訂閱。應提供有界的
查詢、快照或由伺服器簽發的游標控制代碼，以配合
應用程式需求。控制代碼必須設有到期時間、可撤銷，並於每次使用時進行授權。

MCP 沒有連線範圍的初始化或協定工作階段。中斷的
回應串流會遺失正在處理中的請求；目前的 Streamable HTTP 不會透過 SSE 事件 ID 或
來 `Last-Event-ID`恢復。應用程式游標可以
支援有意的重播，但這不代表傳輸可恢復。

## 稍後再問、變更時通知我，或告訴我進度

當用戶端不能單純等待回覆時，它實際上是在問三個
問題。MCP 2026-07-28 會以不同機制回答每個問題，而且每種機制
的故障方式也各不相同。請根據你提出的問題選擇，而不是根據
「串流」一詞：

| 模式 | MCP 機制 | 所用串流 | 由誰啟動 | 故障時會怎樣 | 用戶端接下來要做甚麼 | 實驗 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再問</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`。這是須選擇啟用的 Beta 擴充功能，並非核心協定。呼叫會傳回工作控制代碼；接着你使用 `tasks/get`, `tasks/update`及 `tasks/cancel`. | 不會有任何串流保持開啟。每次輪詢都是獨立的短請求，並有自己的回應。 | 用戶端會宣告該擴充功能。伺服器會按每個請求決定是否傳回控制代碼。 | 另一位呼叫者的 `tasks/get` 會收到 `-32602`。當工作仍在執行時， `tasks/cancel` 會獲確認。 `working`. | 將工作 ID 儲存在持久儲存空間，並以 `pollIntervalMs` 輪詢，直至工作進入終止狀態。 | [Tasks 實驗](../mcp-tasks/README.md#run-the-lab) |
| <strong>目錄變更時通知我</strong> | 核心 `subscriptions/listen`，並可使用例如 `toolsListChanged` 或 `resourceSubscriptions`等篩選條件、確認訊息，以及帶有訂閱 ID 標記的通知。 | 監聽請求本身的長時間回應串流。 | 用戶端透過指定所需的通知類型來啟動。 | 串流結束時不會有 `subscriptions/listen` 結果。串流中斷期間發生的變更不會重播。 | 使用新的請求 ID 再次監聽，等待新的確認訊息，然後重新讀取所需資料。 | [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我此請求的進度</strong> | 核心 `notifications/progress`，與該請求傳送的 `progressToken` 相符 `_meta`. | 該單一請求的回應串流。 | 用戶端透過傳送 `progressToken`來啟動。伺服器會決定是否回報進度。 | 進度已達 2/2 後，回覆遺失。沒有任何機制會恢復串流或重新傳送回覆。 | 重新讀取以了解結果，或使用新的請求 ID 傳送新請求。寫入操作時請附上操作鍵。 | [訂閱實驗、呼叫串流](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

你可以同時使用它們。訂閱實驗會保持監聽串流開啟，
同時呼叫一個會回報進度的工具，而用戶端透過以下項目區分這兩種串流：
和 `subscriptionId` 。 `progressToken`.

### 擷取並檢查追蹤記錄

以下每個故障追蹤記錄都來自實驗自有伺服器程式碼的實際執行，
而非手寫範例。 [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) 會
在各自獨立的 Python 程序中執行每種情境，記錄每則訊息，並注入
一次故障。請從 `05-AdvancedTopics/mcp-realtimestreaming/traces`執行：

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` 會重新執行兩個實驗，並將新擷取的記錄與已儲存的
測試資料比較。它會輸出 `Checked 3 fixtures: a fresh capture of each lab matches.`
執行此指令碼時，不要使用 `--check` ，以免實驗變更後覆寫測試資料。
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) 只會讀取已儲存的測試資料，因此
不需要網絡。最後會輸出 `Ran 19 tests` 和 `OK`，而且每項測試都會
以其驗證的主張命名，例如
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

每段摘錄都會濃縮為每則訊息一行：

- `->` 表示用戶端傳送至伺服器， `<-` 表示伺服器傳送至用戶端，而 `XX` 表示測試中繼轉送器丟棄的伺服器
  訊息。
- `#` 各行顯示用戶端應用程式所看到的內容，或實驗執行的步驟。
- 摘錄省略了 `jsonrpc`、每個請求的 `_meta` (協定版本、
  用戶端資訊和能力)、快取提示、TTL、工作時間戳記、
  `isError: false`、內容 `type`，以及資源的 `uri` 和 `mimeType` （位於
  讀取結果中）。此外亦省略了 `server/discover` 和 `tools/list`
  交換內容。摘錄保留了 `progressToken` 和訂閱 ID。測試資料
  包含所有訊息，而 `test_readme_excerpts_come_from_the_fixtures`
  會根據它們檢查每行摘錄。

### 故障追蹤：稍後再問

來源： [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
擷取自 [Python Tasks 實驗](../mcp-tasks/solution/python/README.md)
在記憶體中的 Streamable HTTP 上執行。每組 `->` 和 `<-` 配對都代表一次 POST 及其
HTTP 回應。Alice 和 Bob 是兩位不同的用戶端，各自持有自己的 bearer
權杖，因此每位用戶端都從請求 ID 1 開始； `server/discover`. `<taskId>`
會取代隨機工作 ID，而測試資料不會記錄 `Authorization`
標頭。

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**顯示內容:** 工作控制代碼並非憑證，而取消
確認訊息亦不代表工作已結束。Bob 的請求遭拒，而 Alice 的工作
仍保持 `working` 狀態，直到稍後輪詢顯示 `cancelled`.

在 `tasks/get` 回覆中， `resultType: "complete"` 描述回覆本身，
而 `status` 描述工作。這些規則源自
[Tasks 規範](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [工作取消](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  「成功時，伺服器 <strong>必須</strong> 以空的
  結果確認請求。」工作可觀察到的狀態 "<strong>可以</strong> 維持 `working` (或其他
  非終止狀態) ，即使已確認亦然」。「取消屬於
  <strong>協作式</strong>: 請求表示取消意向，而伺服器會決定是否
  以及何時予以配合。」
- [安全考量](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  「伺服器 <strong>必須</strong> 對每個與工作相關的請求執行驗證和授權檢查，
  以確保用戶端有權存取該
  工作。」
- [工作輪詢](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  「用戶端 <strong>應</strong> 將工作 ID 儲存在持久儲存空間，以便在當機或重新啟動後
  繼續輪詢。」

對於「無效或不存在的 `taskId`」，規範中的
[協定錯誤](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
指出「伺服器 <strong>必須</strong> 對 `tasks/get`傳回此錯誤」，也就是 `-32602`。」
規範沒有為其他呼叫者的工作定義錯誤。傳回相同的
`-32602` 是實驗採用的
[做法](../mcp-tasks/README.md#practice-in-this-lab)，因此呼叫者無法
得知其他人的工作是否存在。規範亦允許用戶端在呼叫
後停止輪詢。 `tasks/cancel`。如果結果對你很重要，請繼續
輪詢：工作仍可能以以下狀態完成 `completed`.

### 故障追蹤：目錄變更時通知我

來源：
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
擷取自 [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md)
透過官方 SDK 的記憶體內串流執行；這些串流承載的訊息與
stdio 相同。 `A`, `writer`，而 `B` 代表連線至同一伺服器和
同一個看板的三個用戶端連線。請求 ID 是 SDK 自行產生的，沒有任何內容經過遮蔽。

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**顯示內容:** 新的監聽串流會取得新的 ID 和新的
確認訊息，但不會取得錯過的變更。用戶端只能透過重新讀取看板來得知變更，
`Missed during disconnect` 而看板已從
修訂版本 0 更新至修訂版本 1。

這些規則源自
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
頁面：

- [確認訊息](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  「伺服器 <strong>必須</strong> 傳送 `notifications/subscriptions/acknowledged` 作為
  在 `_meta` 之下，帶有訂閱 ID 的首則訊息。」
  `io.modelcontextprotocol/subscriptionId`".
- [順利關閉](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  傳輸若在沒有完成結果的情況下關閉，「表示發生非預期中斷連線，客戶端
  可以 <strong>將其</strong> 視為重新連線的觸發條件。」在 stdio 上，「用戶端
  必須 <strong>重新傳送</strong> 以 `subscriptions/listen` 重新建立訂閱——伺服器不會在重新連線期間
  保留任何訂閱狀態。」
  」

新串流不會重新傳送錯過的變更，因此用戶端會在收到
新的確認訊息後重新讀取，以追上最新狀態。實驗會訂閱單一
資源的更新。 `toolsListChanged`, `promptsListChanged`，而
`resourcesListChanged` 篩選器會使用相同的監聽串流、確認訊息和
復原機制，但此追蹤記錄並未測試這些項目。

### 故障追蹤：告訴我此請求的進度

來源： [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
擷取自訂閱實驗中的 `import_tasks` 和 `add_task` 工具，透過
相同的記憶體內串流執行。連線 `C` 已保持監聽串流
`listen-1` 開啟。中繼轉送器丟棄了兩個回覆：所有進度通知之後的 `import_tasks` 結果，以及對帶有鍵值的
請求的回覆。SDK 的 `add_task`一秒逾時隨後會回報
。 `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**顯示內容:** 進度已達 2/2，但回覆始終沒有送達，因此
進度通知讓客戶端知道工作正在進行，但沒有告知結果。客戶端
透過讀取結果得知匯入的結果，並以新的請求重試寫入
(請求 ID 4，而非 3) 並使用相同的操作金鑰，伺服器不會再次套用該操作
兩次。

這些規則源自規格：

- [變更記錄，重大變更 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「請求範圍內的通知，例如 `notifications/progress` 和
  `notifications/message` 會繼續透過相關
  請求的回應串流傳送，而不是透過 `subscriptions/listen` 串流。」
- [變更記錄，重大變更 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「回應串流中斷會令進行中的請求遺失；客戶端 <strong>必須</strong>
  以新的請求 ID 重新發出請求。」
- [進度](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  「進度通知 <strong>必須</strong> 在完成後停止。」
- [取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  在 stdio 上，「客戶端 <strong>必須</strong> 傳送一則 `notifications/cancelled`
  引用該請求 ID 的通知。」在 Streamable HTTP 上，「關閉
  SSE 回應串流就是取消訊號。」

在這些記憶體內串流上，與 stdio 一樣，監聽更新和進度
共用同一個通道； `subscriptionId` 並 `progressToken` 將兩者分開。在
Streamable HTTP 上，進度會透過 `tools/call` POST 自身的 SSE
回應串流傳送。 `-32001` 是 Python SDK 的逾時程式碼，並非規格錯誤：
變更記錄將 `-32000` 交由 `-32019` 實作自行定義。
`operation_key` 參數是實驗室的工程實務，並非協定
功能；請參閱 [可靠性輔助機制](../../08-BestPractices/reliability-sidecars/README.md).

## 在工具背後連接 Kafka 或 Pulsar

保留標準 MCP 伺服器作為公開介面，並在內部使用代理
消費者。對於 Kafka，請設定主題/分區授權、
消費者群組的擁有權、位移提交及重複項目處理。對於 Pulsar，
請設定訂閱類型、確認、否定確認及
重新投遞政策。不要使用模型提供的主題或訂閱來繞過
允許清單。

限制內部佇列，並使用背壓，而非讓記憶體無限制增長。
傳遞截止時間和取消訊號，並在生命週期
清理時關閉消費者。將接收確認與成功處理分開。
只有在應用程式的不變條件獲滿足後，才記錄安全的檢查點。
MCP 和代理都不會自動令副作用達到恰好一次。

對於物聯網，請使用事件時間，並容許讀數延遲。對於財務或營運
決策，不要將低延遲等同正確性；請訂明過時資料及
亂序資料的處理政策。對於分析，請將重播/回填工作負載與
互動式請求分開，並保障共用配額。

## 測試及限制證據

將合成觀測資料產生器換成由你控制的代理，同時保留
有界工具介面。測試重複和亂序事件、消費者
故障、游標過期、取消及內部佇列已滿的情況。量度
端對端事件時延，以及請求延遲。

本機範例測試的是 MCP 邊界；它並不能證明即時
Kafka/或 Pulsar 連接、持久重播、雲端部署、吞吐量或
完整事件處理平台的能力。請使用已配置的代理進行這些測試。

故障追蹤使用記憶體內傳輸和模擬時鐘。它們並未展示
真實網絡中斷、Streamable HTTP 回應串流在傳送進度期間
中途斷開，或 C# Tasks 實驗。

## 檢查與回顧

某次工具呼叫的進度串流，是持久代理訂閱嗎？
不是。它屬於該請求；持久重播和檢查點是另外的
應用程式及代理問題。本機範例處理的是有界的
合成批次，而非即時事件。

伺服器已確認你的 `tasks/cancel`。工作已停止嗎？不
一定如此。取消是合作式的，因此如果結果很重要，請繼續輪詢。
另外，如果你的監聽串流中斷，請重新監聽並再次讀取：新
串流不會重播你錯過的內容。

## 下一步

**上一頁:** [網絡搜尋](../web-search-mcp/README.md) ·
**下一頁:** [即時網絡搜尋](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 透過 MCP 處理即時資料

> 本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

可執行範例使用 Python **3.13.17** 和 `mcp` **2.3.0** ，版本來自
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載
和雲端資源佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
代理程式是一種服務，負責接收應用程式之間的事件並分發給它們。
Pulsar 訂閱會定義消費者如何共用訊息並確認訊息。
伺服器傳送事件 (SSE) 是一種讓伺服器透過 HTTP 傳送事件的方式。

## 學習目標

- 區分代理程式資料串流與 MCP 回應串流。
- 使用與請求範圍相關的進度處理有界事件批次。
- 套用背壓、取消、排序和重播政策。
- 選擇工作控制代碼、訂閱或請求進度，並
  從各自的故障中復原。
- 設計 Kafka/Pulsar 整合，並透過可互通的 MCP 端點提供服務。

## 執行範例

從 `stream_observations` 開始，使用
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)。它會處理 1 到 10 個
合成觀測值，每處理一個就回報進度，並傳回最終的
結構化結果。這些合成值是明確指定的測試資料，不是
代理程式故障時的正式環境替代方案。

從 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

測試會透過官方 SDK 呼叫，確認觀測值順序和
三次進度更新，並檢查最終的 `resultType: "complete"`.
在用戶端輸出中，尋找包含三筆觀測值且
序號值為 `0`, `1`，以及 `2`的結果。如果 Python 匯入失敗，請啟用
模組設定中的 [模組設定](../README.md#run-and-validate).
佇列 [介接器](../../../../05-AdvancedTopics/samples/queue_transport.py) 展示了有界
單訊息佇列，以及確定性的傳輸清理。

## 三種不同的串流

| 串流 | 用途 | 存續時間 |
| --- | --- | --- |
| 代理程式主題 | 持久事件與檢查點 | 獨立於 MCP |
| 工具回應/進度 | 回報單一作業的進度 | 該請求 |
| `subscriptions/listen` | 選擇加入的變更通知 | 單一 POST 串流 |

不要將任意遙測資料當成 MCP 資源變更通知傳送，也不要讓
工具請求永遠保持開啟，充當通用代理程式訂閱。請提供有界的
查詢、快照或由伺服器簽發的游標控制代碼，以符合
應用程式需求。控制代碼必須設有到期時間、可撤銷，且每次使用時都必須經過授權。

MCP 沒有跨連線的初始化或通訊協定工作階段。回應
串流中斷時，進行中的請求就會遺失；目前的 Streamable HTTP 不會透過 SSE 事件 ID 或
來 `Last-Event-ID`續傳。應用程式游標可
支援刻意重播，但這不代表傳輸層可續傳。

## 稍後再詢問、告訴我變更時機，或告訴我目前進度

用戶端無法只等待回覆時，實際上是在提出三種
問題。MCP 2026-07-28 會用不同機制回答每個問題，而且每種機制
的故障方式也不同。請根據你提出的問題來選擇，而不要只看「串流」
一詞：

| 模式 | MCP 機制 | 使用的串流 | 由誰啟動 | 故障時會發生什麼事 | 用戶端接下來要做什麼 | 實驗 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再詢問</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`。這是必須選擇加入的 Beta 擴充功能，並非核心通訊協定。呼叫會傳回工作控制代碼；接著你會使用 `tasks/get`, `tasks/update`和 `tasks/cancel`. | 不會有任何串流保持開啟。每次輪詢都是具有獨立回應的短請求。 | 用戶端宣告使用此擴充功能。伺服器會針對每個請求自行決定是否傳回控制代碼。 | 另一個呼叫者的 `tasks/get` 會收到 `-32602`。如果工作仍在 `tasks/cancel` 期間收到確認， `working`. | 請將工作 ID 儲存在持久儲存空間，並以 `pollIntervalMs` 輪詢，直到工作進入終止狀態。 | [Tasks 實驗](../mcp-tasks/README.md#run-the-lab) |
| <strong>目錄變更時告訴我</strong> | 核心 `subscriptions/listen`，可使用 `toolsListChanged` 或 `resourceSubscriptions`等篩選條件，並提供確認訊息，以及帶有訂閱 ID 標記的通知。 | 監聽請求本身的長時間回應串流。 | 用戶端透過指定想要的通知類型來啟動。 | 串流結束時沒有 `subscriptions/listen` 結果。串流中斷期間發生的變更不會重播。 | 使用新的請求 ID 重新監聽，等待新的確認訊息，然後重新讀取你所依賴的內容。 | [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我這個請求的進度</strong> | 核心 `notifications/progress`，由該請求傳送的 `progressToken` 配對，位於 `_meta`. | 該單一請求的回應串流。 | 用戶端透過傳送 `progressToken`來啟動。伺服器會自行決定是否回報。 | 進度到達 2/2 後，回覆遺失。串流不會續傳，也不會重新傳送回覆。 | 重新讀取以得知結果，或使用新的請求 ID 傳送新請求。執行寫入時，請一併傳送作業索引鍵。 | [訂閱實驗、呼叫串流](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

你可以同時使用這些機制。訂閱實驗會保持監聽串流開啟
並呼叫會回報進度的工具，而用戶端會透過
和 `subscriptionId` 區分兩者 `progressToken`.

### 擷取並檢查追蹤記錄

以下每個故障追蹤記錄都來自實驗本身的伺服器程式碼實際執行結果，
不是手寫的範例。 [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) 會
在不同的 Python 程序中執行每種情境、記錄每則訊息，並注入
一次故障。請從 `05-AdvancedTopics/mcp-realtimestreaming/traces`執行：

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` 會重新執行兩個實驗，並將新的擷取結果與已儲存的
測試資料比對。它會列印 `Checked 3 fixtures: a fresh capture of each lab matches.`
執行指令碼時不要加上 `--check` ，除非實驗有所變更，需要重新產生測試資料。
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) 只會讀取已儲存的測試資料，因此
不需要網路。最後會顯示 `Ran 19 tests` 和 `OK`，而每項測試都會
以其驗證的主張命名，例如
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

每段摘錄都會精簡成每則訊息一行：

- `->` 表示用戶端傳送至伺服器， `<-` 表示伺服器傳送至用戶端，而 `XX` 表示伺服器
  訊息遭測試轉送器丟棄。
- `#` 這些行會顯示用戶端應用程式所看到的內容，或實驗執行的步驟。
- 摘錄省略了 `jsonrpc`、每個請求的 `_meta` (通訊協定版本、
  用戶端資訊和功能)、快取提示、TTL、工作時間戳記、
  `isError: false`、內容 `type`，以及資源的 `uri` 和 `mimeType` （位於
  讀取結果中）。也省略了 `server/discover` 和 `tools/list`
  交換訊息，但保留了 `progressToken` 和訂閱 ID。測試資料
  包含所有訊息，而 `test_readme_excerpts_come_from_the_fixtures`
  會逐行檢查每段摘錄是否與它們相符。

### 故障追蹤：稍後再詢問

來源： [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
擷取自 [Python Tasks 實驗](../mcp-tasks/solution/python/README.md)
在記憶體內透過 Streamable HTTP 執行。每一組 `->` 和 `<-` 配對都由一個 POST 及其
HTTP 回應組成。Alice 和 Bob 是使用各自 bearer
權杖的不同用戶端，因此兩者的請求 ID 都從 1 開始，並且 `server/discover`. `<taskId>`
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

**結果說明:** 工作控制代碼不是憑證，而且取消
確認訊息不代表工作已結束。Bob 的請求遭拒，而 Alice 的工作仍
維持 `working` 狀態，直到稍後輪詢時顯示 `cancelled`.

在 `tasks/get` 回覆中， `resultType: "complete"` 描述回覆本身，
而 `status` 則描述工作。這些規則來自
[Tasks 規範](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [工作取消](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  「成功時，伺服器 <strong>必須</strong> 以空的
  結果確認請求。」工作可觀察到的狀態 "<strong>可以</strong> 維持 `working` (或其他某種
  非終止狀態) ，即使已收到確認。」」「取消是
  <strong>合作式的</strong>: 請求會表達取消意圖，而伺服器會決定是否
  以及何時遵從。」
- [安全性考量](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  「伺服器 <strong>必須</strong> 對每個工作相關請求執行身分驗證與授權檢查，
  以確保用戶端有權存取該
  工作。」
- [工作輪詢](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  「用戶端 <strong>應</strong> 將工作 ID 儲存在持久儲存空間，以便在當機或重新啟動後
  繼續輪詢。」

若發生「無效或不存在的 `taskId`」，規範中的
[通訊協定錯誤](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
指出：「伺服器 <strong>必須</strong> 針對 `tasks/get`傳回此錯誤」，也就是 `-32602`。」
規範沒有定義其他呼叫者存取工作時應傳回的錯誤。傳回相同的
`-32602` 錯誤是實驗採用的
[做法](../mcp-tasks/README.md#practice-in-this-lab)，這樣呼叫者就無法
得知其他人的工作是否存在。規範也允許用戶端在呼叫
後停止輪詢。如果結果對你很重要，請繼續 `tasks/cancel`輪詢：工作仍可能完成，並進入
狀態 `completed`.

### 故障追蹤：目錄變更時告訴我

來源：
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
擷取自 [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md)
透過官方 SDK 的記憶體內串流執行，其承載的訊息與
stdio 相同。 `A`, `writer`、和 `B` 是連線至同一伺服器及
同一個面板的三個用戶端連線。請求 ID 使用 SDK 自己產生的值，沒有經過遮蔽。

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

**結果說明:** 新的監聽串流會取得新的 ID 和新的
確認訊息，但不會收到錯過的變更。用戶端只能透過重新讀取面板得知
`Missed during disconnect` 該變更，面板的版本也從
修訂版 0 更新為修訂版 1。

這些規則來自
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
頁面：

- [確認](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  「伺服器 <strong>必須</strong> 傳送 `notifications/subscriptions/acknowledged` 作為訂閱 ID 在
  中所對應的第一則訊息， `_meta` 依據
  `io.modelcontextprotocol/subscriptionId`".
- [正常關閉](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  若傳輸在未收到完成結果的情況下關閉，「表示發生
  非預期的中斷，用戶端 <strong>可以</strong> 將其視為觸發
  重新連線的條件。」在 stdio 上，「用戶端 <strong>必須</strong> 重新傳送 `subscriptions/listen` 以
  重新建立訂閱 — 伺服器不會在重新連線後保留任何訂閱狀態。」
  」

新串流不會重新傳送錯過的變更，因此用戶端會在收到新
確認訊息後重新讀取，以取得最新狀態。此實驗會訂閱單一
資源的更新。 `toolsListChanged`, `promptsListChanged`和
`resourcesListChanged` 篩選條件會使用相同的監聽串流、確認訊息及
復原機制，但此追蹤並未測試這些項目。

### 故障追蹤：告訴我這個請求的進度

來源： [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
擷取自訂閱實驗的 `import_tasks` 和 `add_task` 工具，使用
相同的記憶體內串流。連線 `C` 已開啟監聽串流
`listen-1` 。轉送器會丟棄兩個回覆：在 `import_tasks` 之後的
結果，以及對帶有索引鍵的 `add_task`請求的回覆。接著 SDK 的
一秒逾時會回報 `-32001`.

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

**結果說明:** 進度已達到 2/2，但回覆始終沒有送達，因此
進度通知讓用戶端知道工作正在進行，卻沒有說明結果。用戶端
透過讀取結果得知匯入作業的結果，並以新的請求重試寫入
(請求 ID 4，而非 3) 使用相同的操作鍵，而伺服器不會將其套用
兩次。

這些規則來自規格：

- [變更記錄，重大變更 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「與請求範圍相關的通知，例如 `notifications/progress` 和
  `notifications/message` 會繼續透過
  所屬請求的回應串流傳送，而不是透過 `subscriptions/listen` 串流。」
- [變更記錄，重大變更 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「回應串流中斷會使處理中的請求遺失；用戶端 <strong>必須</strong>
  以新的請求 ID 將其作為新請求重新送出。」
- [進度](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  「進度通知 <strong>必須</strong> 在完成後停止。」
- [取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  在 stdio 上，「用戶端 <strong>必須</strong> 傳送一則 `notifications/cancelled`
  通知，其中包含請求 ID。」在 Streamable HTTP 上，「關閉
  SSE 回應串流就是取消訊號。」

在這些記憶體內串流上，如同在 stdio 上，監聽更新和進度
共用同一個通道； `subscriptionId` 以及 `progressToken` 會將它們分開。在
Streamable HTTP 上，進度會透過 `tools/call` POST 自己的 SSE
回應串流傳送。 `-32001` 是 Python SDK 的逾時程式碼，不是規格錯誤：
變更記錄將 `-32000` 交由 `-32019` 實作自行定義。
`operation_key` 參數是實驗室的工程實務，而非通訊協定
功能；請參閱 [可靠性輔助元件](../../08-BestPractices/reliability-sidecars/README.md).

## 在工具後方連接 Kafka 或 Pulsar

保留標準 MCP 伺服器作為公開介面，並在內部使用訊息代理程式
主題/分割區授權、
消費者群組的擁有權、位移提交和重複項目處理。對於 Pulsar，
請定義訂閱類型、確認、負向確認和
重新傳遞政策。不要使用模型提供的主題或訂閱來繞過
允許清單。

限制內部佇列，並使用背壓，而不是讓記憶體無限制增長。
傳遞期限和取消訊號，並在生命週期
清理時關閉消費者。將接收確認與成功處理分開。
只有在滿足應用程式不變條件後，才記錄安全的檢查點。
MCP 和訊息代理程式都不會自動讓副作用達到恰好一次。

對於 IoT，請使用事件時間，並容許延遲抵達的讀值。對於金融或營運
決策，不要將低延遲等同於正確性；請定義過時資料和
亂序資料的政策。對於分析，請將重播/回補工作負載與
互動式請求分開，並保護共用配額。

## 限制測試與證據

將合成觀測資料產生器換成由你控制的訊息代理程式，同時保留
受限的工具介面。測試重複和亂序事件、消費者
故障、過期游標、取消和已滿的內部佇列。測量
端對端事件資料的時效，以及請求延遲。

本機範例測試的是 MCP 邊界；它並未證明實際的
Kafka/或 Pulsar 連線能力、持久重播、雲端部署、吞吐量，或完整的
事件處理平台。請使用已佈建的訊息代理程式進行這些測試。

故障追蹤使用記憶體內傳輸和假時鐘。它們沒有展示
真實網路中斷、Streamable HTTP 回應串流在傳送進度時中途
中斷，或 C# Tasks 實驗室。

## 檢查與回顧

單一工具呼叫的進度串流，是持久的訊息代理程式訂閱嗎？
不是。它屬於該請求；持久重播和檢查點是另外的
應用程式與訊息代理程式事項。本機範例處理的是受限的
合成批次資料，而非即時事件。

伺服器已確認你的 `tasks/cancel`。工作已停止了嗎？不
一定是。取消採取協作式方式，因此如果結果
很重要，請繼續輪詢。如果你的監聽串流中斷，請重新監聽並再次讀取：新的
串流不會重播你錯過的內容。

## 接下來

**上一頁:** [網頁搜尋](../web-search-mcp/README.md) ·
**下一頁:** [即時網頁搜尋](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
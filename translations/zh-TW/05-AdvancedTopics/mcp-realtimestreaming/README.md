# 透過 MCP 處理即時資料

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

可執行範例使用 Python **3.13.17** 與 `mcp` **2.3.0** 中的內容
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載，
以及雲端佈建。請先完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
Broker 是一種接收並在應用程式之間分發事件的服務。
Pulsar 訂閱會定義消費者如何共用訊息並確認訊息。
伺服器傳送事件 (SSE) 是一種伺服器透過 HTTP 傳送事件的方式。

## 學習目標

- 區分 Broker 資料串流與 MCP 回應串流。
- 以限時進度處理有界事件批次。
- 套用背壓、取消、排序與重播政策。
- 選擇工作控制代碼、訂閱或請求進度，並
  從各自的失敗中復原。
- 設計 Kafka/／Pulsar 整合，並透過可互通的 MCP 端點提供服務。

## 執行範例

從 `stream_observations` 開始
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)。它會處理 1 到 10 筆
合成觀測資料，每筆完成後回報進度，並傳回最終的
結構化結果。這些合成值是明確的測試資料，而非在 Broker
故障時使用的正式環境備援方案。

從 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

測試會透過官方 SDK 呼叫，驗證觀測資料的順序與三次
進度更新，並檢查最終的 `resultType: "complete"`.
在用戶端輸出中，請尋找包含三筆觀測資料的結果，其
序號值為 `0`, `1`，且 `2`。如果 Python 匯入失敗，請啟用
中的環境 [模組設定](../README.md#run-and-validate).
這個 [佇列介接器](../../../../05-AdvancedTopics/samples/queue_transport.py) 示範有界的
單訊息佇列與確定性的傳輸清理。

## 三種不同的串流

| 串流 | 用途 | 存續時間 |
| --- | --- | --- |
| Broker 主題 | 持久事件與檢查點 | 與 MCP 無關 |
| 工具回應/進度 | 回報單一作業的工作進度 | 該請求 |
| `subscriptions/listen` | 選擇加入的變更通知 | 單一 POST 串流 |

不要將任意遙測資料當成 MCP 資源變更通知傳送，也不要讓
工具請求永遠保持開啟，充當通用 Broker 訂閱。請提供有界的
查詢、快照或由伺服器產生的游標控制代碼，以符合
應用程式需求。控制代碼必須設有到期時間、可撤銷，且每次使用時都須授權。

MCP 沒有跨連線的初始化或通訊協定工作階段。回應
串流中斷會使進行中的請求遺失；目前的 Streamable HTTP 不會透過 SSE 事件 ID 或
來恢復。應用程式游標可以 `Last-Event-ID`支援刻意重播，但這不代表傳輸可續傳。
支援刻意重播，但這不代表傳輸可續傳。

## 稍後再問、變更時通知我，或告訴我進度如何

當用戶端無法直接等待回覆時，它提出的問題有三種。
MCP 2026-07-28 以不同機制回答每種問題，而且每種機制
的失敗方式也不同。請依照你提出的問題選擇，而不要只看
「串流」這個詞：

| 模式 | MCP 機制 | 使用的串流 | 由誰啟動 | 發生故障時的情況 | 用戶端接下來的動作 | 實驗 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再問</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`。這是 Beta 擴充功能，需選擇加入，並非核心通訊協定。呼叫會傳回工作控制代碼；接著使用 `tasks/get`, `tasks/update`和 `tasks/cancel`. | 不會有任何串流持續開啟。每次輪詢都是帶有各自回應的短請求。 | 用戶端宣告要使用此擴充功能。伺服器會針對每個請求決定是否傳回控制代碼。 | 另一個呼叫者的 `tasks/get` 會得到 `-32602`。工作仍在執行時， `tasks/cancel` 會收到確認。 `working`. | 將工作 ID 儲存在持久性儲存空間，並持續輪詢 `pollIntervalMs` 直到工作進入終止狀態。 | [Tasks 實驗](../mcp-tasks/README.md#run-the-lab) |
| <strong>目錄變更時通知我</strong> | 核心 `subscriptions/listen`，可使用以下篩選條件 `toolsListChanged` 或 `resourceSubscriptions`，並傳送確認與帶有訂閱 ID 標記的通知。 | 監聽請求本身的長時間回應串流。 | 由用戶端指定想接收的通知類型。 | 串流結束時沒有 `subscriptions/listen` 結果。串流中斷期間發生的變更不會重播。 | 使用新的請求 ID 重新監聽，等待新的確認，然後重新讀取所依賴的資料。 | [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我這個請求的進度</strong> | 核心 `notifications/progress`，與請求傳送的 `progressToken` 相符，該請求是在 `_meta`. | 單一請求的回應串流。 | 用戶端透過傳送 `progressToken`來啟動。伺服器決定是否回報進度。 | 進度已到達 2/2 後，回覆遺失。串流不會續傳，也不會重新傳送回覆。 | 重新讀取以了解結果，或使用新的請求 ID 傳送新請求。執行寫入時請傳送作業索引鍵。 | [訂閱實驗、呼叫串流](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

你可以一起使用這些機制。訂閱實驗會讓監聽串流保持開啟，
同時呼叫會回報進度的工具，而用戶端會透過
和 `subscriptionId` 來區分兩者 `progressToken`.

### 擷取並檢查追蹤記錄

以下每段失敗追蹤記錄都來自實驗室伺服器程式碼的實際執行結果，
並非手寫範例。 [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) 會
在獨立的 Python 程序中執行每個情境，記錄所有訊息，並注入
一項故障。請從 `05-AdvancedTopics/mcp-realtimestreaming/traces`執行：

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` 會重新執行兩個實驗，並將新的擷取資料與已儲存的
測試資料進行比較。它會印出 `Checked 3 fixtures: a fresh capture of each lab matches.`
執行指令碼時不要加上 `--check` ，除非要在實驗內容變更後重寫測試資料。
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) 只會讀取已儲存的測試資料，因此
不需要網路。執行結果會以 `Ran 19 tests` 和 `OK`結束，而且每項測試都會
以其驗證的主張命名，例如
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

每段摘錄都濃縮為每則訊息一行：

- `->` 表示用戶端傳送至伺服器， `<-` 表示伺服器傳送至用戶端，而 `XX` 表示伺服器
  訊息遭測試轉送器丟棄。
- `#` 這些行顯示用戶端應用程式看到的內容，或實驗採取的步驟。
- 摘錄省略了 `jsonrpc`、每個請求的 `_meta` (通訊協定版本、
  用戶端資訊與能力)、快取提示、TTL、工作時間戳記、
  `isError: false`、內容 `type`，以及資源的 `uri` 和 `mimeType` （位於
  讀取結果中）。它們也省略了 `server/discover` 與 `tools/list`
  交換過程。摘錄保留了 `progressToken` 和訂閱 ID。測試資料
  包含所有訊息，而 `test_readme_excerpts_come_from_the_fixtures`
  會逐行檢查每段摘錄是否與測試資料相符。

### 失敗追蹤：稍後再問

來源： [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
擷取自 [Python Tasks 實驗](../mcp-tasks/solution/python/README.md)
透過記憶體內的 Streamable HTTP 執行。每組 `->` 與 `<-` 配對都代表一次 POST 及其
HTTP 回應。Alice 和 Bob 是使用各自 Bearer 權杖的不同用戶端，因此兩者的請求 ID 都從 1 開始，並以
取代隨機工作 ID，而測試資料不會記錄 `server/discover`. `<taskId>`
標頭。 `Authorization`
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

**結果說明:** 工作控制代碼不是憑證，而取消
確認不代表工作已結束。Bob 的請求遭拒，而 Alice 的工作仍
處於 `working` 狀態，直到稍後輪詢顯示 `cancelled`.

在 `tasks/get` 回覆中， `resultType: "complete"` 描述回覆本身，
而 `status` 描述工作。這些規則來自
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [工作取消](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  「成功時，伺服器 <strong>必須</strong> 以空的
  結果確認此請求。」工作可觀察到的狀態 "<strong>可以</strong> 維持 `working` (或其他
  非終止狀態) 「即使收到確認後亦然。」。「取消屬於
  <strong>合作式</strong>: 此請求表示取消意圖，而伺服器決定是否
  以及何時遵從。」
- [安全性考量](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  「伺服器 <strong>必須</strong> 針對每個與工作相關的請求執行驗證與授權檢查，
  以確保用戶端有權存取該
  工作。」
- [工作輪詢](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  「用戶端 <strong>應</strong> 將工作 ID 儲存在持久性儲存空間，以便在當機或重新啟動後
  繼續輪詢。」

對於「無效或不存在的 `taskId`」，規格中的
[通訊協定錯誤](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
指出「伺服器 <strong>必須</strong> 針對以下情況傳回此錯誤： `tasks/get`」，也就是 `-32602`。
規格沒有定義其他呼叫者的工作所適用的錯誤。傳回相同的
`-32602` 錯誤是實驗採用的
[做法](../mcp-tasks/README.md#practice-in-this-lab)，因此呼叫者無法
得知其他人的工作是否存在。規格也允許用戶端在呼叫
後停止輪詢。如果結果對你很重要，請繼續 `tasks/cancel`輪詢：工作仍可能以
狀態完成 `completed`.

### 失敗追蹤：目錄變更時通知我

來源：
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
擷取自 [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md)
，使用官方 SDK 的記憶體內串流；這些串流承載的訊息與
stdio 相同。 `A`, `writer`、以及 `B` 是連至同一台伺服器與
同一個看板的三個用戶端連線。請求 ID 是 SDK 自行產生的，且沒有遮蔽任何內容。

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

**結果說明:** 新的監聽串流會取得新的 ID 與新的
確認，但不會收到錯過的變更。用戶端只能透過重新讀取看板得知
`Missed during disconnect` 變更，而看板已從
修訂版 0 變為修訂版 1。

這些規則來自
[訂閱](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
頁面：

- [確認](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  「伺服器 <strong>必須</strong> 傳送 `notifications/subscriptions/acknowledged` 作為在
  中帶有訂閱 ID 的第一則訊息 `_meta` ，且依照
  `io.modelcontextprotocol/subscriptionId`".
- [正常關閉](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  如果傳輸在未傳送完成結果的情況下關閉，「表示發生非預期的
  中斷；用戶端 <strong>可以</strong> 將其視為觸發
  重新連線的原因。」對於 stdio，「用戶端 <strong>必須</strong> 重新傳送 `subscriptions/listen` 以
  重新建立訂閱──伺服器不會在重新連線後保留訂閱狀態。」
  重新建立訂閱──伺服器不會在重新連線後保留訂閱狀態。」

新串流不會重新傳送錯過的變更，因此在收到新確認後重新讀取，是用戶端追上進度的方式。實驗會訂閱單一
資源的更新。
這些 `toolsListChanged`, `promptsListChanged`以及
`resourcesListChanged` 篩選條件使用相同的監聽串流、確認與
復原機制，但此追蹤並未測試這些項目。

### 失敗追蹤：告訴我這個請求的進度

來源： [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
擷取自訂閱實驗的 `import_tasks` 與 `add_task` 工具，透過
相同的記憶體內串流執行。連線 `C` 已開啟監聽串流。
`listen-1` 。轉送器丟棄了兩個回覆： `import_tasks` 兩則進度通知之後的結果，以及對帶有索引鍵的
呼叫的回覆。SDK 的 `add_task`一秒逾時隨後回報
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

**結果說明:** 進度已到達 2/2，但回覆始終未送達，因此
進度通知告訴用戶端工作正在進行，而不是工作如何結束。用戶端
會透過讀取結果得知匯入的結果，並以新的請求重試寫入
(ID 4，而非 3) 並使用相同的操作金鑰；伺服器不會重複套用該操作
兩次。

這些規則來自規格：

- [變更記錄，重大變更 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「請求範圍的通知，例如 `notifications/progress` 以及
  `notifications/message` 會繼續透過其所屬
  請求的回應串流傳送，而不是透過 `subscriptions/listen` 串流。」
- [變更記錄，重大變更 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「回應串流中斷會使進行中的請求遺失；用戶端 <strong>必須</strong>
  以新的請求 ID 重新發出該請求。」
- [進度](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  「進度通知 <strong>必須</strong> 在作業完成後停止。」
- [取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  在 stdio 上，「用戶端 <strong>必須</strong> 傳送一則 `notifications/cancelled`
  引用該請求 ID 的通知。」在 Streamable HTTP 上，「關閉
  SSE 回應串流就是取消訊號。」

在這些記憶體內串流上，與 stdio 一樣，監聽更新和進度
共用一個通道； `subscriptionId` 而且 `progressToken` 會將它們分開。在
Streamable HTTP 上，進度會透過 `tools/call` POST 自己的 SSE
回應串流傳送。 `-32001` 是 Python SDK 的逾時程式碼，並非規格錯誤：
變更記錄將 `-32000` 的設定留給 `-32019` 實作自行決定。
`operation_key` 引數是實驗室的工程實務，而非通訊協定功能；請參閱
可靠性附加元件 [。](../../08-BestPractices/reliability-sidecars/README.md).

## 在工具後方連接 Kafka 或 Pulsar

將標準 MCP 伺服器保留為公開介面，並在內部使用訊息代理程式
消費者。對於 Kafka，請定義主題/分區授權、
消費者群組所有權、位移提交及重複訊息處理。對於 Pulsar，請
定義訂閱類型、確認、否定確認及
重新投遞政策。不要使用模型提供的主題或訂閱來繞過
允許清單。

限制內部佇列大小，並使用背壓，而非不受限制地使用記憶體。
傳遞期限與取消訊號，並在生命週期
清理時關閉消費者。將接收確認與成功處理分開。
只有在應用程式不變條件獲得滿足後，才記錄安全的檢查點。
MCP 和訊息代理程式都不會自動讓副作用達到恰好一次。

對於 IoT，請使用事件時間並容許延遲讀值。對於財務或營運
決策，不要將低延遲等同於正確性；請定義過期資料與
亂序資料的處理政策。對於分析，請將重播/回填工作負載與
互動式請求分開，並保護共用配額。

## 限制的演練與佐證

將合成觀測資料產生器換成你所控管的訊息代理程式，同時保留
有界限的工具介面。測試重複與亂序事件、消費者
故障、游標過期、取消及內部佇列已滿等情況。測量
端對端事件延遲時間，以及請求延遲。

本機範例演練的是 MCP 邊界；它並未證明實際的
Kafka/或 Pulsar 連線能力、持久化重播、雲端部署、吞吐量，或完整的
事件處理平台。請使用已佈建的訊息代理程式進行這些測試。

故障追蹤使用記憶體內傳輸與假時鐘。它們沒有呈現
真實的網路中斷、Streamable HTTP 回應串流中途斷線，或 C
任務實驗室。# 任務實驗室

## 檢查與回顧

單次工具呼叫的進度串流是持久化的訊息代理程式訂閱嗎？
不是。它隸屬於該請求；持久化重播與檢查點是不同的
應用程式與訊息代理程式議題。本機範例處理的是有界限的
合成批次，而非即時事件。

伺服器已確認收到你的 `tasks/cancel`。工作已停止了嗎？不
一定如此。取消是協作式的，因此若結果很重要，請持續輪詢。若你的
監聽串流中斷，請重新監聽並重新讀取：新的
串流不會重播你錯過的內容。

## 接下來

**上一頁:** [網頁搜尋](../web-search-mcp/README.md) ·
**下一頁:** [即時網頁搜尋](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
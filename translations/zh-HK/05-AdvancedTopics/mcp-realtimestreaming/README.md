# 透過 MCP 處理即時資料

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

可執行範例使用 Python **3.13.17** 和 `mcp` **2.3.0** 來自
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載、
及雲端資源配置。請先完成 [Module 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
Broker 是接收應用程式之間事件並將其分發的服務。
Pulsar 訂閱會定義消費者如何共用及確認訊息。
伺服器傳送事件 (SSE) 是伺服器透過 HTTP 傳送事件的一種方式。

## 學習目標

- 區分 broker 資料串流與 MCP 回應串流。
- 使用請求範圍內的進度，處理有界事件批次。
- 套用背壓、取消、排序及重播政策。
- 選擇工作控制代碼、訂閱或請求進度，並
  從各自的失敗中復原。
- 設計 Kafka/與 Pulsar 整合，並透過可互通的 MCP 端點提供服務。

## 執行範例

先從 `stream_observations` 開始，位於
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)。它會處理 1 至 10 個
合成觀測值，每處理一個便回報進度，並傳回最終的
結構化結果。這些合成值是明確的測試資料，而不是
broker 發生故障時的正式環境後備方案。

從 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

測試會透過官方 SDK 呼叫，驗證觀測值的順序及
三次進度更新，並檢查最終的 `resultType: "complete"`.
在用戶端輸出中，查看是否有包含三個觀測值的結果，其
序列值為 `0`, `1`，而 `2`。如果 Python 匯入失敗，請啟用
來自 [模組設定](../README.md#run-and-validate).
這個 [佇列介接器](../../../../05-AdvancedTopics/samples/queue_transport.py) 示範有界的
單訊息佇列及確定性的傳輸清理。

## 三種不同的串流

| 串流 | 用途 | 生命週期 |
| --- | --- | --- |
| Broker 主題 | 持久事件及檢查點 | 獨立於 MCP |
| 工具回應/進度 | 回報一項操作的工作情況 | 該請求 |
| `subscriptions/listen` | 選擇接收的變更通知 | 單一 POST 串流 |

不要將任意遙測資料當作 MCP 資源變更通知傳送，也不要讓
工具請求無限期保持開啟，充當通用 broker 訂閱。請提供有界的
查詢、快照或由伺服器簽發的游標控制代碼，以配合
應用程式需要。控制代碼必須設有到期時間、可撤銷，並且每次使用時都要獲得授權。

MCP 沒有涵蓋整個連線的初始化或協定工作階段。回應串流
中斷會令進行中的請求遺失；目前的 Streamable HTTP 不會透過 SSE 事件 ID 或
來 `Last-Event-ID`繼續串流。應用程式游標可以
支援刻意重播，但這不代表傳輸可以續傳。

## 稍後再問、變更時通知我，還是告訴我目前進度

當用戶端不能只等候回覆時，它其實是在問三個
問題。MCP 2026-07-28 會以不同機制回答每個問題，而每種機制
失敗的方式也各有不同。應按你提出的問題選擇，而不是按「串流」一詞
來選：

| 模式 | MCP 機制 | 使用的串流 | 由誰啟動 | 失敗時會怎樣 | 用戶端接下來要做甚麼 | 實驗 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再問</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`。這是需要自行選用的 Beta 擴充功能，並非核心協定。呼叫會傳回工作控制代碼；然後你會使用 `tasks/get`, `tasks/update`和 `tasks/cancel`. | 不會保持任何串流開啟。每次輪詢都是一個有獨立回應的短請求。 | 用戶端會宣告該擴充功能。伺服器會按個別請求決定是否傳回控制代碼。 | 另一個呼叫者的 `tasks/get` 會收到 `-32602`。當工作仍在 `tasks/cancel` 進行時，系統會確認 `working`. | 將工作 ID 儲存在持久儲存空間，並以 `pollIntervalMs` 輪詢，直至工作進入終結狀態。 | [Tasks 實驗](../mcp-tasks/README.md#run-the-lab) |
| <strong>目錄變更時通知我</strong> | 核心 `subscriptions/listen`，可使用例如 `toolsListChanged` 或 `resourceSubscriptions`等篩選條件、確認，以及附有訂閱 ID 標記的通知。 | 監聽請求本身的長時間回應串流。 | 用戶端負責啟動，並指定想接收的通知類型。 | 串流結束時沒有 `subscriptions/listen` 結果。離線期間發生的變更不會重播。 | 使用新的請求 ID 重新監聽，等候新的確認，然後重新讀取所依賴的資料。 | [Subscriptions 實驗](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我這項請求的進度</strong> | 核心 `notifications/progress`，與請求傳送的 `progressToken` 相符，位於 `_meta`. | 該單一請求的回應串流。 | 用戶端透過傳送 `progressToken`啟動。伺服器決定是否回報進度。 | 進度到達 2/2 後，回覆遺失。串流不會繼續，也不會重新傳送回覆。 | 重新讀取以了解結果，或使用新的請求 ID 傳送新請求。執行寫入時，請附上操作金鑰。 | [Subscriptions 實驗、呼叫串流](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

你可以同時使用這些機制。Subscriptions 實驗會保持監聽串流開啟，
同時呼叫一個會回報進度的工具，而用戶端會透過
和 `subscriptionId` 區分兩者。 `progressToken`.

### 擷取並檢查追蹤記錄

以下每段失敗追蹤記錄都來自實驗本身的伺服器程式碼實際執行，
並非手寫範例。 [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) 會
在個別的 Python 程序中執行每個情境，記錄每則訊息，並注入
一項故障。請從 `05-AdvancedTopics/mcp-realtimestreaming/traces`執行：

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` 會重新執行兩個實驗，並將新擷取的記錄與已儲存的
測試資料比較。它會輸出 `Checked 3 fixtures: a fresh capture of each lab matches.`
執行指令碼時不要加上 `--check` ，除非實驗有變更，需要重寫測試資料。
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) 只會讀取已儲存的測試資料，因此
不需要網絡。結束時會顯示 `Ran 19 tests` 及 `OK`，而每項測試都會
以所驗證的主張命名，例如
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

每段摘錄都會精簡為每則訊息一行：

- `->` 代表用戶端傳送至伺服器， `<-` 代表伺服器傳送至用戶端，而 `XX` 代表測試中繼器丟棄的伺服器
  訊息。
- `#` 行會顯示用戶端應用程式所見的內容，或實驗執行的步驟。
- 摘錄省略了 `jsonrpc`、每個請求的 `_meta` (協定版本、
  用戶端資訊及功能，)快取提示、TTL、工作時間戳記、
  `isError: false`內容 `type`，以及資源的 `uri` 和 `mimeType` 讀取結果中的
  。它們亦省略了 `server/discover` 和 `tools/list`
  交換，但保留了 `progressToken` 及訂閱 ID。測試資料
  包含所有訊息，而 `test_readme_excerpts_come_from_the_fixtures`
  會逐行檢查每段摘錄是否與其相符。

### 失敗追蹤：稍後再問

來源： [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
擷取自 [Python Tasks 實驗](../mcp-tasks/solution/python/README.md)
在記憶體內使用 Streamable HTTP 執行。每組 `->` 和 `<-` 配對各自是一個 POST 及其
HTTP 回應。Alice 和 Bob 是使用各自 bearer token 的不同用戶端，
因此兩者的請求 ID 都從 1 開始，並以 `server/discover`. `<taskId>`
取代隨機工作 ID；測試資料不會記錄 `Authorization`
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
確認也不代表工作已結束。Bob 的請求被拒絕，而 Alice 的工作仍然
維持 `working` 狀態，直至稍後輪詢顯示 `cancelled`.

在 `tasks/get` 回覆中， `resultType: "complete"` 描述回覆本身，
而 `status` 描述工作。這些規則來自
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [工作取消](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  「成功時，伺服器 <strong>必須</strong> 以空的
  結果確認請求。」工作的可觀察狀態 "<strong>可以</strong> 維持 `working` (或其他某種
  非終結狀態) 在確認後。」 「取消是
  <strong>協作式的</strong>: 請求會表明取消意圖，而伺服器決定是否以及
  何時執行。」
- [安全性注意事項](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  「伺服器 <strong>必須</strong> 針對每個與工作相關的請求執行驗證及授權檢查，
  以確保用戶端有權存取該
  工作。」
- [工作輪詢](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  「用戶端 <strong>應</strong> 將工作 ID 儲存至持久儲存空間，以便在崩潰或重新啟動後
  繼續輪詢。」

對於「無效或不存在的 `taskId`」，規格中的
[協定錯誤](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
指出：「伺服器 <strong>必須</strong> 針對 `tasks/get`傳回此錯誤」，即 `-32602`。
規格沒有定義另一位呼叫者存取工作時的錯誤。傳回相同的
`-32602` 是實驗採用的
[做法](../mcp-tasks/README.md#practice-in-this-lab)，因此呼叫者無法
得知其他人的工作是否存在。規格亦容許用戶端在呼叫
後停止輪詢。如果結果對你很重要，請繼續 `tasks/cancel`輪詢：工作仍可能以
狀態完成。 `completed`.

### 失敗追蹤：目錄變更時通知我

來源：
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
擷取自 [Subscriptions 實驗](../../03-GettingStarted/19-subscriptions/README.md)
透過官方 SDK 的記憶體內串流執行；這些串流承載的訊息與
stdio 相同。 `A`, `writer`、和 `B` 是連接至同一伺服器的三個用戶端連線，並共用
一個目錄板。請求 ID 是 SDK 自行產生的，沒有任何內容被遮蔽。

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

**顯示內容:** 新的監聽串流取得新的 ID 及新的
確認，但不會收到錯過的變更。用戶端只能透過重新讀取目錄板，得知
`Missed during disconnect` ，而目錄板已從
修訂版本 0 更新至修訂版本 1。

這些規則來自
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
頁面：

- [確認](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  「伺服器 <strong>必須</strong> 傳送 `notifications/subscriptions/acknowledged` 作為在
  中帶有該訂閱 ID 的第一則訊息， `_meta` 其下
  `io.modelcontextprotocol/subscriptionId`".
- [正常關閉](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  傳輸在未收到完成結果的情況下關閉，「表示發生了意外中斷；用戶端
  可以 <strong>將其</strong> 視為觸發
  重新連線的原因。」使用 stdio 時，「用戶端 <strong>必須</strong> 重新傳送 `subscriptions/listen` 以
  重新建立訂閱——伺服器不會在重新連線後保留訂閱狀態。」
  跨重新連線時不會保留訂閱狀態。」

新串流不會重新傳送錯過的變更，因此在收到
新的確認後重新讀取，就是用戶端追上進度的方法。實驗會訂閱一個
資源的更新。 `toolsListChanged`, `promptsListChanged`，和
`resourcesListChanged` 篩選條件會使用相同的監聽串流、確認及
復原機制，但此追蹤記錄沒有測試這些項目。

### 失敗追蹤：告訴我這項請求的進度

來源： [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
擷取自 Subscriptions 實驗的 `import_tasks` 及 `add_task` 工具，並透過
相同的記憶體內串流執行。連線 `C` 已開啟監聽串流
`listen-1` 。中繼器丟棄了兩個回覆： `import_tasks` 所有進度通知發出後的
結果，以及對帶有金鑰的 `add_task`請求的回覆。SDK 的
一秒逾時接着會回報 `-32001`.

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

**顯示內容:** 進度已到達 2/2，但回覆始終沒有送達，因此
進度通知告訴用戶端工作正在進行，而不是工作如何結束。用戶端
透過讀取結果得知匯入的結果，並以新要求重試寫入
(要求 ID 4，而非 3) 使用相同的操作鍵，伺服器不會再次套用該操作
。

這些規則來自規格：

- [變更記錄，重大變更 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「要求範圍內的通知，例如 `notifications/progress` 和
  `notifications/message` 會繼續透過其所屬
  要求的回應串流傳送，而不是透過 `subscriptions/listen` 串流。」
- [變更記錄，重大變更 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「回應串流中斷會令進行中的要求遺失；用戶端 **MUST**
  以新的要求 ID 重新發出該要求。」
- [進度](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  「進度通知 **MUST** 在完成後停止。」
- [取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio 上，『用戶端 **MUST** 傳送一則 `notifications/cancelled`
  引用該要求 ID 的通知。』在 Streamable HTTP 上，『關閉
  SSE 回應串流就是取消訊號。』

在這些記憶體內串流上，與 stdio 一樣，監聽更新和進度
共用同一個通道； `subscriptionId` 和 `progressToken` 則會將兩者分開。在
Streamable HTTP 上，進度會透過 `tools/call` POST 自己的 SSE
回應串流傳送。 `-32001` 是 Python SDK 的逾時程式碼，不是規格錯誤：
變更記錄將 `-32000` 至 `-32019` 留待實作自行定義。
`operation_key` 參數
是實驗室的工程實務，而非通訊協定 [功能；請參閱可靠性輔助元件](../../08-BestPractices/reliability-sidecars/README.md).

## 在工具後端連接 Kafka 或 Pulsar

保留標準 MCP 伺服器作為公開介面，並在內部使用訊息代理
消費者。對於 Kafka，請定義主題/分區授權、
消費者群組擁有權、位移提交和重複項目處理。對於 Pulsar，
請定義訂閱類型、確認、否定確認和
重新投遞政策。不要使用模型提供的主題或訂閱來繞過
允許清單。

限制內部佇列大小，並使用背壓，而非無上限地佔用記憶體。
傳遞期限和取消訊號，並在生命週期
清理時關閉消費者。將收到訊息的確認與成功處理分開。
只有在應用程式的不變條件已獲滿足後，才記錄安全檢查點。
MCP 和訊息代理都不會自動令副作用達到恰好一次。

對於 IoT，請使用事件時間，並容許延遲讀數。對於金融或營運
決策，不要將低延遲等同正確；請定義過時資料和
亂序資料的處理政策。對於分析，請將重播/回填工作與
互動式要求分開，並保護共用配額。

## 測試與證據限制

將合成觀測資料產生器替換為你控制的訊息代理，同時保留
有界限的工具介面。測試重複和亂序事件、消費者
故障、過期的游標、取消和已滿的內部佇列。量度
端對端事件延遲時間，以及要求延遲。

本機範例測試的是 MCP 邊界；它並未證明實際的
Kafka/或 Pulsar 連線能力、持久重播、雲端部署、輸送量，或完整的
事件處理平台。請使用已配置的訊息代理進行這些測試。

故障追蹤使用記憶體內傳輸和虛擬時鐘。它們沒有展示
真實網絡中斷、Streamable HTTP 回應串流在傳送
進度期間中途斷開，或 C# Tasks 實驗。

## 檢查與回顧

某個工具呼叫的進度串流，是持久的訊息代理訂閱嗎？
不是。它屬於該項要求；持久重播和檢查點則是獨立的
應用程式和訊息代理事項。本機範例處理的是有界限的
合成批次，而非即時事件。

伺服器已確認你的 `tasks/cancel`。工作已停止嗎？不
一定。取消是協作式的，因此如果結果很重要，請繼續輪詢。還有，如果你的監聽串流中斷，請重新監聽並重新讀取：新的
串流不會重播你錯過的內容。
（保留空白）

## 下一步

**上一頁:** [網頁搜尋](../web-search-mcp/README.md) ·
**下一頁:** [即時網頁搜尋](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
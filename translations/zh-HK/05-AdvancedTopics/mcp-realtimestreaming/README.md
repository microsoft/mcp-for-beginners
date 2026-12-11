# 透過 MCP 處理即時資料

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

可執行範例使用 Python **3.13.17** 及 `mcp` **2.3.0** 取自
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載
及雲端配置。請先完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
Broker 是一種服務，負責接收應用程式之間的事件並分發。
Pulsar 訂閱會定義消費者如何共用及確認訊息。
伺服器傳送事件 (SSE) 是一種讓伺服器透過 HTTP 傳送事件的方式。

## 學習目標

- 區分 broker 資料串流與 MCP 回應串流。
- 透過按請求範圍的進度處理有界事件批次。
- 套用背壓、取消、排序及重播政策。
- 選擇工作控制代碼、訂閱或請求進度，並
  從各自的故障中復原。
- 設計 Kafka/與 Pulsar 整合，並透過可互通的 MCP 端點提供服務。

## 執行範例

先從 `stream_observations` 開始，位於
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)。它會處理 1–10 個
合成觀測資料，每處理一個便回報進度，最後傳回一個
結構化結果。這些合成值是明確的測試資料，並非
broker 故障時的正式環境後備方案。

在 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

測試會透過官方 SDK 呼叫，驗證觀測資料的順序及三次
進度更新，並檢查最後的 `resultType: "complete"`.
在用戶端輸出中，請尋找包含三個觀測資料的結果，其
序列值為 `0`, `1`，而且 `2`。如果 Python 匯入失敗，請啟用
來自 [模組設定](../README.md#run-and-validate).
的環境。 [佇列介面卡](../../../../05-AdvancedTopics/samples/queue_transport.py) 示範有界
單訊息佇列，以及確定性的傳輸清理。

## 三種不同的串流

| 串流 | 用途 | 生命週期 |
| --- | --- | --- |
| Broker 主題 | 持久事件及檢查點 | 不受 MCP 影響 |
| 工具回應/進度 | 回報某項操作的工作進度 | 該請求 |
| `subscriptions/listen` | 選擇接收的變更通知 | 單一 POST 串流 |

不要將任意遙測資料當作 MCP 資源變更通知傳送，也不要讓
工具請求一直保持開啟，充當通用 broker 訂閱。請提供有界
查詢、快照或由伺服器簽發的游標控制代碼，以配合
應用程式需要。控制代碼必須設有到期時間、可撤銷，而且每次使用時都必須獲得授權。

MCP 沒有連線範圍的初始化或協定工作階段。中斷的
回應串流會令進行中的請求遺失；目前的 Streamable HTTP 不會透過 SSE 事件 ID 或
恢復。應用程式游標可以 `Last-Event-ID`支援有意進行的重播，但這不代表傳輸可以續傳。
稍後再問、在有變更時通知我，或告訴我目前進度

## 當用戶端不能只等候回覆時，它其實是在問三種

問題之一。MCP 2026-07-28 會以不同機制回答每種問題，而且每種機制
的故障方式都不同。請根據你提出的問題作選擇，而不是根據
「串流」一詞：
模式

| MCP 機制 | 使用的串流 | 由誰啟動 | 故障時會怎樣 | 用戶端接下來要做甚麼 | 實驗 | 稍後再問 |
| --- | --- | --- | --- | --- | --- | --- |
| **Tasks 擴充功能，** | 。這是可選擇啟用的 Beta 擴充功能，並非核心協定。呼叫會傳回一個工作控制代碼；然後你會使用 `io.modelcontextprotocol/tasks`及 `tasks/get`, `tasks/update`。不會有串流一直保持開啟。每次輪詢都是獨立的短請求，並有自己的回應。 `tasks/cancel`. | 用戶端會聲明使用此擴充功能。伺服器會按每個請求決定是否傳回控制代碼。 | 另一個呼叫者的 | 會收到 `tasks/get` 。即使工作仍在進行中， `-32602`也會獲確認。 `tasks/cancel` 將工作 ID 儲存在持久儲存空間，並每隔 `working`. | 輪詢一次，直至工作到達終結狀態。 `pollIntervalMs` Tasks 實驗 | [在目錄有變更時通知我](../mcp-tasks/README.md#run-the-lab) |
| <strong>核心功能</strong> | ，可配合例如 `subscriptions/listen`或 `toolsListChanged` 等篩選條件、確認訊息，以及附有訂閱 ID 標籤的通知。 `resourceSubscriptions`監聽請求本身的長時間回應串流。 | 用戶端透過指定想接收的通知類型來啟動。 | 串流結束時沒有 | 結果。串流中斷期間發生的變更不會重播。 `subscriptions/listen` 使用新的請求 ID 再次監聽，等候新的確認訊息，然後重新讀取你所依賴的資料。 | 訂閱實驗 | [告訴我這個請求的進度](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>核心功能</strong> | ，由請求傳送的 `notifications/progress`配對，該請求會在 `progressToken` 中傳送 `_meta`. | 該單一請求的回應串流。 | 用戶端透過傳送 `progressToken`來啟動。伺服器會決定是否回報進度。 | 進度到達 2/2 後，回覆遺失。沒有任何機制會恢復串流或重新傳送回覆。 | 重新讀取以了解結果，或使用新的請求 ID 傳送新請求。寫入操作時請傳送操作鍵。 | [訂閱實驗、呼叫串流](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

你可以同時使用這些機制。訂閱實驗會保持監聽串流開啟，
同時呼叫會回報進度的工具，而用戶端會透過
及 `subscriptionId` 區分兩者。 `progressToken`.

### 擷取及檢查追蹤記錄

以下每個故障追蹤記錄都來自實驗本身的伺服器程式碼實際執行，
並非手寫範例。 [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) 會在獨立的 Python 程序中執行
每個情境，記錄每則訊息，並注入
一項故障。請在 `05-AdvancedTopics/mcp-realtimestreaming/traces`中執行：

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` 會重新執行兩個實驗，並將新的擷取記錄與已儲存的
固定資料比較。它會輸出 `Checked 3 fixtures: a fresh capture of each lab matches.`
執行指令碼時請勿加上 `--check` ，除非要在實驗有變更後重寫固定資料。
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) 只會讀取已儲存的固定資料，因此
不需要網絡。最後會顯示 `Ran 19 tests` 及 `OK`，而且每項測試都會
以其驗證的主張命名，例如
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

每段摘錄都會精簡為每則訊息一行：

- `->` 代表用戶端傳送至伺服器， `<-` 代表伺服器傳送至用戶端，而 `XX` 代表伺服器
  訊息被測試中繼服務丟棄。
- `#` 各行顯示用戶端應用程式看到的內容，或實驗執行的步驟。
- 摘錄省略 `jsonrpc`、每個請求的 `_meta` (協定版本、
  用戶端資訊及功能)、快取提示、TTL、工作時間戳記、
  `isError: false`、內容 `type`，以及資源的 `uri` 和 `mimeType` 讀取結果。它們亦省略
  及 `server/discover` 交換。摘錄保留 `tools/list`
  及訂閱 ID。固定資料 `progressToken` 包含所有訊息，而
  會逐行核對每段摘錄與固定資料。 `test_readme_excerpts_come_from_the_fixtures`
  故障追蹤：稍後再問

### 來源：

tasks-ask-again-later.json [擷取自](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
Python Tasks 實驗 [，透過記憶體內的 Streamable HTTP 傳輸。每組](../mcp-tasks/solution/python/README.md)
及 `->` 配對都代表一次 POST 及其 `<-` HTTP 回應。Alice 和 Bob 是各自帶有 bearer token 的獨立用戶端，
因此兩者都會從請求 ID 1 開始，並以
取代隨機工作 ID，而固定資料不會記錄 `server/discover`. `<taskId>`
標頭。 `Authorization`
內容顯示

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

**工作控制代碼並非憑證，而取消:** 確認訊息亦不代表工作已結束。Bob 的請求被拒絕，而 Alice 的工作
仍然處於
狀態，直至較後的輪詢顯示 `working` 在 `cancelled`.

回覆中， `tasks/get` 描述的是回覆本身， `resultType: "complete"` 而
描述的是工作。這些規則來自 `status` Tasks 規格
[工作取消](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [「如成功，伺服器](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  必須 <strong>以空的</strong> 結果確認請求。」工作可觀察到的狀態
  可以 "<strong>在確認後仍然維持</strong> 或其他 `working` (非終結狀態
  。」 「取消是) 合作式的
  **請求會表明意圖，而伺服器會決定是否以及**: 何時遵從。」
  安全性考量
- [「伺服器](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  必須 <strong>對每項與工作相關的請求</strong> 執行身份驗證及授權檢查，以確保用戶端有權存取該
  工作。」
  工作輪詢
- [「用戶端](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  應 **將工作 ID 儲存在持久儲存空間，以便在當機或重新啟動後** 繼續輪詢。」
  如果是「無效或不存在的

」，規格中的 `taskId`協定錯誤
[規定「伺服器](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
必須 <strong>對</strong> 傳回此錯誤」，即 `tasks/get`。規格 `-32602`沒有定義另一位呼叫者的工作應傳回甚麼錯誤。實驗傳回相同的
是實驗採用的
`-32602` 做法
[，讓呼叫者無法](../mcp-tasks/README.md#practice-in-this-lab)得知其他人的工作是否存在。規格亦容許用戶端在呼叫
後停止輪詢。如果你在意結果，請繼續
輪詢：工作仍可能以 `tasks/cancel`狀態完成。
故障追蹤：在目錄有變更時通知我 `completed`.

### 來源：

subscriptions-catalog-changes.json
[擷取自](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
訂閱實驗 [，透過官方 SDK 的記憶體內串流傳輸；這些串流承載的訊息與](../../03-GettingStarted/19-subscriptions/README.md)
stdio 相同。
、 `A`, `writer`及 `B` 代表三個用戶端連線至同一伺服器及同一個看板。請求 ID 是 SDK 本身產生的，沒有任何內容被遮蔽。
內容顯示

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

**新的監聽串流會取得新的 ID 及新的:** 確認訊息，但不會收到錯過的變更。用戶端只能透過重新讀取看板得知
該變更；看板的修訂版本已由
`Missed during disconnect` 0 變成 1。
這些規則來自

訂閱
[頁面：](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
確認訊息

- [「伺服器](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  必須 <strong>傳送</strong> 作為 `notifications/subscriptions/acknowledged` 中第一則帶有訂閱 ID 的訊息，該訊息位於
  之下 `_meta` 正常關閉
  `io.modelcontextprotocol/subscriptionId`".
- [「傳輸在未傳送完成結果的情況下關閉，表示出現非預期中斷；用戶端](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  可以
  將此視為觸發 **重新連線的訊號。」在 stdio 上，「用戶端** 必須
  重新傳送 <strong>以</strong> 重新建立訂閱；伺服器不會在重新連線後保留訂閱狀態。」 `subscriptions/listen` 新串流不會重新傳送錯過的變更，因此收到新的
  確認訊息後重新讀取，是用戶端追上進度的方法。實驗會訂閱單一資源的更新。
  而

篩選條件會使用相同的監聽串流、確認訊息及
復原方式，但此追蹤記錄沒有測試這些項目。
故障追蹤：告訴我這個請求的進度 `toolsListChanged`, `promptsListChanged`來源：
`resourcesListChanged` progress-request-status.json
擷取自訂閱實驗的

### 及

工具，透過相同的 [記憶體內串流。連線](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
已開啟監聽串流。中繼服務會丟棄兩個回覆： `import_tasks` 在 `add_task` 兩次進度通知後傳送的結果，以及對帶有鍵的
請求的回覆。SDK 的 `C` 一秒逾時隨後會回報
`listen-1` 內容顯示 `import_tasks` 進度已達 2/2，但回覆始終沒有送達，因此
. `add_task`What it shows
進度已達 2/2，但回覆始終沒有送達，因此 `-32001`.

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

**內容顯示:** 進度已達 2/2，但回覆始終沒有送達，因此
進度讓客戶端知道工作正在進行，卻不知道結果如何。客戶端
會透過讀取結果得知匯入的結果，並以新請求重試寫入
(請求 ID 4，而非 3) 並使用相同的操作鍵，伺服器不會重複套用該操作
次。

這些規則來自規格：

- [變更記錄，重大變更 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「請求範圍的通知，例如 `notifications/progress` 和
  `notifications/message` 會繼續透過其所屬
  請求的回應串流傳送，而非透過 `subscriptions/listen` 串流。」
- [變更記錄，重大變更 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「回應串流中斷會令進行中的請求遺失；客戶端 <strong>必須</strong>
  以新的請求 ID 重新發出該請求。」
- [進度](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  「進度通知 <strong>必須</strong> 在完成後停止。」
- [取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  在 stdio 上，「客戶端 <strong>必須</strong> 傳送一則 `notifications/cancelled`
  引用該請求 ID 的通知。」在 Streamable HTTP 上，「關閉
  SSE 回應串流就是取消訊號。」

在這些記憶體內串流上，與 stdio 一樣，監聽更新和進度
共用一個通道； `subscriptionId` 並 `progressToken` 將兩者分開。在
Streamable HTTP 上，進度會透過 `tools/call` POST 本身的 SSE
回應串流傳送。 `-32001` 是 Python SDK 的逾時程式碼，並非規格錯誤：
變更記錄將 `-32000` 留待 `-32019` 實作自行決定。
`operation_key` 這項論點是實驗室的工程實務，而非協定
功能；請參閱 [可靠性輔助工具](../../08-BestPractices/reliability-sidecars/README.md).

## 在工具背後連接 Kafka 或 Pulsar

將標準 MCP 伺服器保留為公開介面，並在內部使用代理
消費者。對 Kafka 而言，請定義主題/分區授權、
消費者群組擁有權、位移提交，以及重複訊息處理。對 Pulsar 而言，
請定義訂閱類型、確認、否定確認，以及
重新傳送政策。不要讓模型提供的主題或訂閱用來繞過
允許清單。

限制內部佇列容量，並使用背壓，而非讓記憶體無限制增長。
傳遞期限和取消訊號，並在生命週期
清理時關閉消費者。將接收確認與成功處理分開。
只有在符合應用程式不變條件後，才記錄安全檢查點。
MCP 和代理都不會自動令副作用達到恰好一次。

對 IoT 而言，使用事件時間並容許遲到的讀數。對財務或營運
決策而言，不要將低延遲等同正確；請定義過時資料和
亂序處理政策。對分析而言，請將重播/回填工作與
互動式請求分開，並保護共用配額。

## 測試與證據限制

將合成觀測資料產生器換成由你控制的代理，同時保留
有界限的工具介面。測試重複及亂序事件、消費者
故障、游標過期、取消，以及內部佇列已滿的情況。量度
端對端事件時效，以及請求延遲。

本機範例測試的是 MCP 邊界；它並未證明可連接實際的
Kafka/或 Pulsar、進行持久重播、部署至雲端、達到特定吞吐量，或提供
完整的事件處理平台。請使用已配置的代理進行這些測試。

故障追蹤使用記憶體內傳輸和假時鐘，並未展示
真實網絡中斷、Streamable HTTP 回應串流在傳送
進度期間中途斷開，或 C# Tasks 實驗室

## 檢查與回顧

單一工具呼叫的進度串流，是持久代理訂閱嗎？
不是。它屬於該請求；持久重播和檢查點屬於獨立的
應用程式和代理問題。本機範例處理的是有界限的
合成批次，而非即時事件。

伺服器已確認你的 `tasks/cancel`。工作已停止嗎？未必
如此。取消是協作式的，所以如果結果很重要，請繼續輪詢。還有，如果你的監聽串流中斷，請重新監聽並再次讀取：新
串流不會重播你錯過的內容。
。

## 下一步

**上一頁:** [網絡搜尋](../web-search-mcp/README.md) ·
**下一頁:** [即時網絡搜尋](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
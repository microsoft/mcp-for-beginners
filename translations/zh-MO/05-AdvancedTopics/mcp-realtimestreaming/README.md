# 透過 MCP 處理即時資料

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

可執行範例使用 Python **3.13.17** 及 `mcp` **2.3.0** 中的
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載，
以及雲端資源配置。請先完成 [Module 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
代理程式是接收並在應用程式之間分發事件的服務。
Pulsar 訂閱會定義消費者如何共享及確認訊息。
伺服器傳送事件 (SSE) 是伺服器透過 HTTP 傳送事件的一種方式。

## 學習目標

- 區分代理程式資料串流與 MCP 回應串流。
- 使用限定範圍的事件批次，並提供請求範圍內的進度。
- 套用背壓、取消、排序及重播政策。
- 選擇工作代號、訂閱或請求進度，並
  從各自的失敗中復原。
- 設計 Kafka/Pulsar 整合，並置於可互通的 MCP 端點之後。

## 執行範例

先從 `stream_observations` 開始，位於
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)。它會處理 1 至 10 個
合成觀測資料，每處理一筆便回報進度，並傳回最終的
結構化結果。這些合成值是明確的測試資料，並非
代理程式失效時的正式環境後備方案。

在 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

測試會透過官方 SDK 呼叫，驗證觀測資料的順序及
三次進度更新，並檢查最終的 `resultType: "complete"`.
在用戶端輸出中，請查看是否有一個包含三筆觀測資料的結果，其
序列值為 `0`, `1`，以及 `2`。如果 Python 匯入失敗，請啟用
模組設定中的 [模組設定](../README.md#run-and-validate).
此 [佇列介面卡](../../../../05-AdvancedTopics/samples/queue_transport.py) 展示有界的
單訊息佇列及確定性的傳輸清理。

## 三種不同的串流

| 串流 | 用途 | 生命週期 |
| --- | --- | --- |
| 代理程式主題 | 持久事件及檢查點 | 獨立於 MCP |
| 工具回應/進度 | 回報單一操作的工作進度 | 該請求 |
| `subscriptions/listen` | 已選擇加入的變更通知 | 單一 POST 串流 |

不要將任意遙測資料當作 MCP 資源變更通知傳送，也不要讓
工具請求永遠保持開啟，充當通用代理程式訂閱。請提供有界的
查詢、快照或由伺服器產生的游標代號，以配合
應用程式需要。代號必須會過期、可撤銷，並且每次使用時都要授權。

MCP 沒有跨連線的初始化或協定工作階段。回應串流中斷時，
進行中的請求便會遺失；目前的 Streamable HTTP 不會透過 SSE 事件 ID 或
來恢復。應用程式游標可以 `Last-Event-ID`支援刻意執行的重播，但這並不代表傳輸可恢復。
恢復。

## 稍後再問、告訴我有變更時，或告訴我進度如何

當用戶端無法單純等待回覆時，它其實是在提出三個問題
之一。MCP 2026-07-28 會以不同機制回答每個問題，而每種機制
的失敗方式亦各不相同。應按你提出的問題選擇，而不是按
「串流」這個詞：

| 模式 | MCP 機制 | 使用的串流 | 由誰啟動 | 失敗時會怎樣 | 用戶端接下來的操作 | 實驗 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再問</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`。這是需要選擇加入的 Beta 擴充功能，並非核心協定。呼叫會傳回工作代號；接著你會使用 `tasks/get`, `tasks/update`及 `tasks/cancel`. | 不會保持任何串流開啟。每次輪詢都是一個有獨立回應的短請求。 | 用戶端會宣告該擴充功能。伺服器會按每個請求決定是否傳回代號。 | 另一個呼叫者的 `tasks/get` 會取得 `-32602`。當工作仍在 `tasks/cancel` 時， `working`. | 請將工作 ID 存入持久儲存，並以 `pollIntervalMs` 輪詢，直至工作進入終止狀態。 | [Tasks 實驗](../mcp-tasks/README.md#run-the-lab) |
| <strong>有目錄變更時通知我</strong> | 核心 `subscriptions/listen`，並可使用例如 `toolsListChanged` 或 `resourceSubscriptions`等篩選條件、確認訊息，以及附有訂閱 ID 標記的通知。 | 監聽請求本身的長時間回應串流。 | 用戶端透過指定所需的通知類型來啟動。 | 串流結束時不會有 `subscriptions/listen` 結果。串流中斷期間發生的變更不會重播。 | 使用新的請求 ID 再次監聽，等待新的確認訊息，然後重新讀取你所依賴的內容。 | [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我這個請求的進度</strong> | 核心 `notifications/progress`，由該請求傳送的 `progressToken` 與 `_meta`. | 該單一請求的回應串流。 | 用戶端透過傳送 `progressToken`啟動。伺服器會決定是否回報。 | 進度到達 2/2 後，回覆遺失。串流不會恢復，回覆也不會重新傳送。 | 重新讀取以了解結果，或使用新的請求 ID 傳送新請求。若要寫入，請一併傳送操作鍵。 | [訂閱實驗、呼叫串流](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

你可以同時使用這些機制。訂閱實驗會保持監聽串流開啟，
同時呼叫一個會回報進度的工具，而用戶端會透過
及 `subscriptionId` 將兩者區分開來 `progressToken`.

### 擷取並檢查追蹤記錄

以下各項失敗追蹤記錄均來自實驗本身的伺服器程式碼實際執行，
並非手寫範例。 [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) 會
在獨立的 Python 程序中執行每個情境，記錄每則訊息，並注入
一項故障。請從 `05-AdvancedTopics/mcp-realtimestreaming/traces`執行：

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` 會重新執行兩個實驗，並將新擷取的內容與已儲存的
測試資料比較。它會列印 `Checked 3 fixtures: a fresh capture of each lab matches.`
執行指令碼時不要加上 `--check` ，以免實驗有變更後覆寫測試資料。
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) 只會讀取已儲存的測試資料，因此
不需要網絡。它會以 `Ran 19 tests` 及 `OK`結束，而每項測試均會
以其驗證的聲明命名，例如
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

每段摘錄均會濃縮為每則訊息一行：

- `->` 表示用戶端至伺服器， `<-` 表示伺服器至用戶端，而 `XX` 表示測試轉送器捨棄的伺服器
  訊息。
- `#` 各行會顯示用戶端應用程式所見的內容，或實驗執行的步驟。
- 摘錄會省略 `jsonrpc`、每個請求的 `_meta` (協定版本、
  用戶端資訊及能力)、快取提示、TTL、工作時間戳記、
  `isError: false`、內容 `type`，以及資源的 `uri` 和 `mimeType` 在
  讀取結果中的內容。亦會省略 `server/discover` 及 `tools/list`
  交換內容，但會保留 `progressToken` 及訂閱 ID。測試資料
  包含所有訊息，而 `test_readme_excerpts_come_from_the_fixtures`
  會逐行檢查每段摘錄是否與之相符。

### 失敗追蹤記錄：稍後再問

來源： [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
擷取自 [Python Tasks 實驗](../mcp-tasks/solution/python/README.md)
在記憶體內透過 Streamable HTTP 執行。每組 `->` 及 `<-` 配對均為一次 POST 及其
HTTP 回應。Alice 和 Bob 是不同的用戶端，各自持有 bearer
權杖，因此兩者的請求 ID 都從 1 開始，並以 `server/discover`. `<taskId>`
取代隨機工作 ID，而測試資料不會記錄 `Authorization`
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

**顯示內容:** 工作代號並非憑證，而取消
確認訊息亦不代表工作已結束。Bob 的請求遭拒，而 Alice 的工作仍然
保持 `working` 狀態，直至之後的輪詢顯示 `cancelled`.

在 `tasks/get` 回覆中， `resultType: "complete"` 描述回覆本身，
而 `status` 描述工作。這些規則來自
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [工作取消](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  「成功時，伺服器 <strong>必須</strong> 以空的
  結果確認該請求。」工作的可觀察狀態 "<strong>可以</strong> 維持 `working` (或其他某種
  非終止狀態) ，即使已確認取消亦然」。「取消屬於
  <strong>協作式</strong>: 該請求會表明取消意圖，而伺服器會決定是否
  以及何時予以處理。」
- [安全注意事項](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  「伺服器 <strong>必須</strong> 對每個與工作相關的請求執行身份驗證及授權檢查，
  以確保用戶端有權存取該
  工作。」
- [工作輪詢](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  「用戶端 <strong>應</strong> 將工作 ID 儲存於持久儲存，以便在當機或重新啟動後
  恢復輪詢。」

對於「無效或不存在的 `taskId`」，規格中的
[協定錯誤](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
規定「伺服器 <strong>必須</strong> 對此情況傳回此錯誤，」 `tasks/get`即 `-32602`。
規格沒有為其他呼叫者的工作定義錯誤。傳回相同的
`-32602` 是實驗採用的
[做法](../mcp-tasks/README.md#practice-in-this-lab)，因此呼叫者無法
得知其他人的工作是否存在。規格亦容許用戶端在呼叫
後停止輪詢。如果結果對你很重要，請繼續 `tasks/cancel`輪詢：工作仍可能以
狀態完成 `completed`.

### 失敗追蹤記錄：有目錄變更時通知我

來源：
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
擷取自 [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md)
透過官方 SDK 的記憶體內串流執行，這些串流承載的訊息與
stdio 相同。 `A`, `writer`、及 `B` 是連接至同一伺服器及
同一個看板的三個用戶端連線。請求 ID 是 SDK 自行產生的，沒有任何內容被遮蔽。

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

**顯示內容:** 新的監聽串流會取得新的 ID 及新的
確認訊息，但不會收到錯過的變更。用戶端只能透過重新讀取看板，才會得知
`Missed during disconnect` 該變更；看板版本已由
版本 0 更新至版本 1。

這些規則來自
[訂閱](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
頁面：

- [確認](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  「伺服器 <strong>必須</strong> 傳送 `notifications/subscriptions/acknowledged` 作為在
  中承載訂閱 ID 的第一則訊息， `_meta` 並遵循
  `io.modelcontextprotocol/subscriptionId`".
- [正常關閉](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  若傳輸在未傳送完成結果的情況下關閉，表示發生「意外中斷；用戶端
  可以 <strong>將其視為</strong> 重新連線的觸發條件。」在 stdio 上，「用戶端
  必須 <strong>重新傳送</strong> 以 `subscriptions/listen` 重新建立其訂閱——伺服器不會在重新連線之間
  保留任何訂閱狀態。」
  」

新串流不會重新傳送錯過的變更，因此在收到新的
確認訊息後重新讀取，便可讓用戶端追上最新狀態。實驗會訂閱單一
資源的更新。 `toolsListChanged`, `promptsListChanged`而
`resourcesListChanged` 篩選條件會使用相同的監聽串流、確認訊息及
復原方式，但此追蹤記錄並未測試這些功能。

### 失敗追蹤記錄：告訴我這個請求的進度

來源： [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
擷取自訂閱實驗的 `import_tasks` 及 `add_task` 工具，並透過
相同的記憶體內串流執行。連線 `C` 已開啟監聽串流
`listen-1` 。轉送器會捨棄兩個回覆： `import_tasks` 兩次進度通知之後的結果，以及對帶有鍵的
的回覆。SDK 的 `add_task`一秒逾時隨後會回報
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

**顯示內容:** 進度已到達 2/2，但回覆始終未到，因此
進度通知告訴客戶端工作正在進行，而不是工作如何結束。客戶端
會透過讀取結果得知匯入的結果，並以新的請求重試寫入
(ID 4，而非 3) 並使用相同的操作金鑰，伺服器不會再次套用
。

這些規則來自規格：

- [更新記錄，重大變更 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「請求範圍內的通知，例如 `notifications/progress` 及
  `notifications/message` 會繼續透過其所屬
  請求的回應串流傳送，而非透過 `subscriptions/listen` 串流。」
- [更新記錄，重大變更 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  「回應串流中斷會令進行中的請求遺失；客戶端 <strong>必須</strong>
  以新的請求 ID 重新發出該請求。」
- [進度](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  「進度通知 <strong>必須</strong> 在完成後停止。」
- [取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  在 stdio 上，「客戶端 <strong>必須</strong> 傳送一則 `notifications/cancelled`
  引用該請求 ID 的通知。」在 Streamable HTTP 上，「關閉
  SSE 回應串流就是取消訊號。」

在這些記憶體內串流上，與 stdio 一樣，監聽更新和進度通知
共用同一個通道； `subscriptionId` 並且 `progressToken` 將兩者分開。在
Streamable HTTP 上，進度通知會透過 `tools/call` POST 自己的 SSE
回應串流傳送。 `-32001` 是 Python SDK 的逾時程式碼，並非規格錯誤：
更新記錄將 `-32000` 交由 `-32019` 實作自行決定。
`operation_key` 這個論點屬於實驗室的工程實踐，而非協定
功能；請參閱 [可靠性附加元件](../../08-BestPractices/reliability-sidecars/README.md).

## 在工具後方連接 Kafka 或 Pulsar

保留標準 MCP 伺服器作為公開介面，並在內部使用訊息代理
消費者。對於 Kafka，請定義主題/分區授權、
消費者群組所有權、位移提交及重複項目處理。對於 Pulsar，
請定義訂閱類型、確認、否定確認及
重新投遞政策。不要使用模型提供的主題或訂閱來繞過
允許清單。

限制內部佇列容量，並使用背壓，而非讓記憶體無限增長。
傳遞期限和取消訊號，並在生命週期
清理時關閉消費者。將收到訊息的確認與成功處理分開。
只有在應用程式的不變條件得到滿足後，才記錄安全檢查點。
MCP 和訊息代理都不會自動令副作用達到恰好一次。

對於物聯網，請使用事件時間並容許延遲讀數。對於金融或營運
決策，不要將低延遲等同於正確性；請定義資料過期和
亂序處理政策。對於分析，請將重播/回填工作負載與
互動式請求分開，並保護共用配額。

## 限制測試與證據

將合成觀測資料產生器換成由你控制的訊息代理，同時保留
有界限的工具介面。測試重複和亂序事件、消費者
故障、游標過期、取消及內部佇列已滿的情況。量度
端到端事件時延，以及請求延遲。

本機範例測試 MCP 邊界；它並不能證明即時
Kafka/或 Pulsar 連線、持久重播、雲端部署、吞吐量，或完整的
事件處理平台。請使用已配置的訊息代理進行這些測試。

故障追蹤使用記憶體內傳輸和虛擬時鐘。它們並未呈現
真實網絡中斷、Streamable HTTP 回應串流在傳送進度時
中途斷開，或 C# Tasks 實驗。

## 檢查與回顧

某次工具呼叫的進度串流，是持久的訊息代理訂閱嗎？
不是。它屬於該請求；持久重播和檢查點是另外的
應用程式和訊息代理事項。本機範例處理的是有界限的
合成批次，而非即時事件。

伺服器已確認你的 `tasks/cancel`。工作已停止嗎？未必
如此。取消是協作式的，所以如果結果很重要，請繼續輪詢。若監聽
串流中斷，請重新監聽並重新讀取：新的
串流不會重播你錯過的內容。

## 下一步

**上一頁:** [網頁搜尋](../web-search-mcp/README.md) ·
**下一頁:** [即時網頁搜尋](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
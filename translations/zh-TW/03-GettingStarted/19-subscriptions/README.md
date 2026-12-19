# 訂閱與變更事件

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解如何接收變更通知，而不必持續輪詢。用戶端會開啟一個
`subscriptions/listen` 串流，指出關心哪些變更，並只在伺服器回報變更時重新擷取
資料。你也會學到串流結束時該怎麼處理，因為你錯過的事件不會重新
傳送。

把訂閱想成送貨通知。你不會一直查看家門口，而是等收到訊息後再去
拿包裹。如果手機關機了，等它重新開機後，你只要查看一次家門口。
就好。

## 學習目標

- 開啟 `subscriptions/listen` 串流並設定通知篩選條件。
- 檢查確認的篩選條件與訂閱 ID。
- 在收到 `ResourceUpdated` 事件時重新擷取資源，並了解為何
  SDK 會先移除快取中的副本。
- 判斷串流是正常關閉還是意外中斷。
- 串流結束後再次監聽並重新擷取資料。
- 使用已記錄的線路追蹤，區分監聽串流與回報進度的個別呼叫，
  並了解兩者的不同。
- 使用應用程式層級的作業金鑰，重試回覆遺失的寫入要求，同時避免重複套用。
  作業金鑰。

## 必要條件

請先完成 [用戶端課程](../02-client/README.md) 以及
[無狀態要求](../17-stateless-core/README.md)。
[快取實驗](../../04-PracticalImplementation/caching/README.md) 會說明
`ttlMs` 與 `cache_mode`，本課程會使用這些內容。

| 語言 | 執行環境 | 固定版本的 SDK | 操作說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |

不需要雲端資源或模型憑證。本實驗只使用 stdio
傳輸。這裡尚未實作 TypeScript 和 C# 版本；它們未實作
並不代表 SDK 有任何限制。

## 訂閱的運作方式

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

用戶端透過這些篩選欄位選擇想接收的事件。這些欄位皆為
選填；省略欄位代表不會收到該事件。

| 篩選欄位 | 用戶端收到的事件 |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` 適用於列出的 URI |

此 [訂閱規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
訂定了以下規則：

- 伺服器 <strong>不得</strong> 傳送用戶端未要求的通知類型。
- 伺服器 <strong>必須</strong> 先傳送 `notifications/subscriptions/acknowledged` 確認訊息。
  其篩選條件是伺服器同意採用的子集。用戶端 <strong>應</strong>
  將其與原先要求的內容比較。
- 串流上的每則訊息都會在
  `io.modelcontextprotocol/subscriptionId` 中包含 `_meta`。其值是該
  要求的 JSON-RPC ID。使用 stdio 時，用戶端 `subscriptions/listen` 要求的 JSON-RPC ID。使用 stdio 時，用戶端
  <strong>必須</strong> 用它將通知與其訂閱相互對應。
- 用戶端 <strong>可以</strong> 同時持有多個訂閱。
- 伺服器自行結束訂閱時， <strong>應</strong> 以原始
  `subscriptions/listen` 要求回覆 `complete` 結果。這就是正常
  關閉。
- 使用 stdio 時，重新連線後，用戶端 <strong>必須</strong> 再次傳送
  `subscriptions/listen` 該要求。伺服器不會保留訂閱狀態。

## 執行實驗

請依照 [Python 解答 README](solution/python/README.md)中的說明操作。用戶端
會以子程序方式啟動伺服器，接著：

1. 讀取空白看板。
2. 監聽 `board://tasks`.
3. 新增一項任務，等待事件，然後再次讀取看板。
4. 呼叫 `import_tasks` 並使用進度回呼，同時保持監聽串流開啟。
   進度會隨呼叫傳回；監聽串流上則會收到一個變更事件。
   監聽串流上。
5. 呼叫 `drain_subscriptions`，使伺服器正常關閉所有
   開啟中的串流，就像部署時可能發生的情況。
6. 在沒有人監聽時新增另一項任務。
7. 再次監聽，然後讀取看板兩次：一次讀取快取中的資料，一次
   使用 `cache_mode="refresh"`.

預期輸出（已合併空白字元）。看板的 `revision` 是其任務
數量：

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| 輸出 | 顯示內容 |
| --- | --- |
| `honored` | 伺服器同意採用完整的篩選條件。請與你的要求比較。 |
| `board_after_event` | 看板的 `ttlMs` 有效時間為 60 秒，但讀取仍傳回最新資料。SDK 在將事件交給你之前，先移除了快取中的看板。 |
| `import_progress` | `[done, total]` 來自 `notifications/progress`的配對項目。它們屬於 `import_tasks` 該呼叫，而非訂閱。 |
| `import_event` | 這批操作在監聽串流上產生了一個變更事件。 |
| `first_stream_end` | 迴圈正常結束，沒有錯誤，因此伺服器是刻意關閉串流。 |
| `cached_board_revision` | 沒有人監聽時新增了第四項任務。因為沒有事件傳入，快取仍保留修訂版 3。 |
| `refetched_board` | 再次監聽後重新擷取資料，就能取得你錯過的變更。 |

## 區分監聽串流與呼叫串流

訂閱與回報進度的呼叫是個別要求，而且各自
都有自己的訊息。請勿混淆：

| 你想知道的事 | 使用以下內容提出要求 | 訊息所帶的內容 |
| --- | --- | --- |
| 「看板變更時通知我」 | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`，其值等於監聽要求的 ID |
| 「告訴我這項要求的進度」 | 任何帶有 `_meta.progressToken` | `params.progressToken`的要求，其值等於該要求傳送的權杖 |

記錄實際流量即可查看。 `--record` 會在
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)後方啟動伺服器；這是一個 stdio Proxy，會
每則訊息各寫入一個 JSON 物件：

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

以下是記錄結果中的一段節錄，顯示兩個串流如何在同一個
stdio 連線上交錯傳送，並將每則訊息濃縮為一行：

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

如果追蹤中除了 `server/discover` 以外的要求缺少
通訊協定版本 `2026-07-28`，確認訊息沒有訂閱 ID，
更新未與監聽要求相互對應，回報進度的
呼叫重複使用監聽 ID，進度訊息帶有訂閱 ID，或
呼叫始終沒有傳回結果，檢查器就會判定追蹤失敗。完整追蹤的最後一行通常是針對開啟中的
要求傳回錯誤 `listen-2` 錯誤 `-32000 Connection closed`：用戶端在結束監聽之前，
就關閉了連線。

此記錄器適用於任何語言。請將它放在用戶端啟動的伺服器命令前方：
用戶端啟動的伺服器命令前方：

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## 重試遺失的寫入而不重複執行

2026-07-28 版傳輸不會接續遺失的回覆。若回覆始終
未傳回，用戶端只能再次傳送要求，而重試會是一個 **新的
要求，並使用新的 JSON-RPC ID**. 通訊協定無法判斷用戶端
第一次嘗試是否已執行。讀取操作不受影響；寫入操作則可能
重複套用變更。

`add_task` 接受選用的 `operation_key` 長度為 8 到 128 個字元的
。用戶端會為每項預定變更建立一個金鑰，並在每次重試該變更時傳送相同的金鑰。伺服器會記錄每個金鑰的執行結果。重複要求會傳回
每次重試該變更時傳送相同的金鑰。伺服器會記錄每個金鑰的執行結果。重複要求會傳回
相同結果 `Already applied: <original message>` ，且不會再次寫入或
發布事件。

測試會模擬回覆遺失：記錄 Relay 會丟棄第一個
`add_task` 回覆，因此用戶端在一秒後逾時，並收到
`MCPError(-32001, "Request 'tools/call' timed out")`，接著 SDK 會傳送
`notifications/cancelled`。寫入其實已經完成。之後用戶端會重試：

| 重試 | 之後的看板狀態 | 線路上的更新 | 重試的回覆 |
| --- | --- | --- | --- |
| 使用 `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| 未使用金鑰 | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK 會合併尚未讀取的相同事件，因此
> 監聽串流在 <strong>兩次</strong> 執行中都只產生一個事件，但伺服器在未使用金鑰時傳送了兩個
> 。請將事件視為重新擷取資料的提示，而不是變更記錄。
> 請根據資料或線路上的訊息計算變更次數，絕不可根據產生的事件計算。

以下是工程實務建議，不是通訊協定規則：

- 遇到逾時或連線中斷時，使用相同的金鑰重試。不要在未告知的情況下
  重試驗證或授權失敗。工具結果若為
  `isError: true` ，代表呼叫已執行；不要盲目重試。
- 取消是一項要求，不是保證。伺服器可能在收到
  之前就完成寫入。 `notifications/cancelled`.
- 此看板只有一位使用者，因此金鑰的適用範圍是整個看板。實際服務會將
  金鑰限定於呼叫者和工具，在保留期限過後使金鑰失效，並將每個金鑰
  與寫入操作儲存在同一筆交易中。

## 處理串流結束的所有情況

事件不會重新傳送，因此無論串流如何結束，都要採取相同的復原方式：再次監聽，
然後略過快取副本，重新擷取所有依賴的資料。差別只在於你如何得知串流已結束。
。差別只在於你如何得知串流已結束。

| 結束方式 | Python SDK 的處理方式 | 你要做的事 |
| --- | --- | --- |
| 正常關閉：伺服器傳送 `complete` 結果 | 迴圈 `async for` 正常結束 | 準備好後再次監聽，然後重新擷取資料 |
| 串流中斷：連線失敗且沒有結果 | 迴圈會擲回 `SubscriptionLost` | 必要時重新連線，再次監聽，然後重新擷取資料 |
| 你的程式碼離開 `async with` 區塊 | SDK 會取消 `subscriptions/listen` 要求 | 無須處理，除非你仍需要接收事件 |
| 未讀事件超過 1,024 個 | SDK 會將串流視為遺失並結束，且擲回 `SubscriptionLost` | 及時讀取事件；再次監聽並重新擷取資料 |

用戶端中斷連線後，不要反覆呼叫 `listen()` 。
[連線中斷測試](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) 展示了
復原流程：

1. 在伺服器的傳輸輸出關閉時，觀察 `SubscriptionLost` 傳輸輸出關閉時，觀察
   最後一個 `subscriptions/listen` 結果。
2. 離開舊的訂閱與用戶端內容區塊，讓其中的工作得以清理。
3. 開啟 <strong>新的傳輸與用戶端</strong>. 共用回應快取中仍可能有
   看似最新、實際上已過時的看板；重新連線不會讓資料自動變成最新。
4. 再次傳送 `subscriptions/listen` ，並檢查新的確認訊息與篩選條件。
5. 使用 `cache_mode="refresh"` 讀取看板，以同步錯過的變更。
6. 照常處理後續事件。SDK 會在將每個事件交給你之前，移除相符的快取項目，因此這些讀取不需要
   重新擷取資料。 `refresh`.

測試會在替換連線時，將看板保留在記憶體中。它會關閉
SDK 記憶體串流傳輸以產生 EOF，而非注入
`SubscriptionLost` 或在第一個串流上呼叫正常排空工具。
接著，它會在中斷連線期間進行變更，證明錯過的事件不會
重新傳送，並在復原後收到新的更新。這是可確定重現的
傳輸中斷測試，不是 TCP 故障或子程序重新啟動測試。

正式環境的復原迴圈應回報中斷連線，採用有上限且加入隨機抖動的
退避策略，並遵循取消要求。不要在未告知的情況下重試驗證或授權
失敗。重複使用共用快取前，請重新驗證授權內容；
； [快取分區](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
在重新連線後仍然適用。

> [!TIP]
> 請在 <em>之後</em> 新串流確認後再重新擷取資料，而不是之前。否則，在重新擷取資料與確認訊息之間發生的變更
> 可能會被錯過。

## 了解伺服器

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) 使用低階 `Server` ，以便
保留對其監聽處理常式的參照：

- `InMemorySubscriptionBus` 會在單一程序內傳遞事件。 `add_task`
  會在變更看板後，透過它 `ResourceUpdated(uri="board://tasks")` 發布事件
  。
- `ListenHandler(bus)` 負責提供 `subscriptions/listen`。它會傳送
  確認訊息、依串流篩選事件，並為每個訊框標上
  訂閱 ID。 `drain_subscriptions` 會呼叫其 `close()` 方法，而該方法
  會開始正常關閉所有串流，但不會等待它們結束。
- 看板結果有 `ttlMs: 60000`。已送達的更新事件會在到期前將用戶端的
  副本逐出，但遺漏的事件無法做到這一點。重新聆聽後請重新整理。

`MCPServer` 會為你建立匯流排和處理常式。使用帶有
`await ctx.notify_resource_updated(uri)` 或
`await ctx.notify_tools_changed()`的工具發布。傳入 `subscriptions=False` 以
`subscriptions/listen` 關閉。

看板和匯流排都在記憶體中：重新啟動範例子程序會使其
任務遺失。若要在伺服器
重新啟動後復原狀態，請使用持久性應用程式儲存空間；僅重新連線並不會讓資料持久化。

記憶體內的匯流排只會傳送給連線至同一個程序的用戶端。如果你
在負載平衡器後方執行多個複本，請傳入 `MCPServer` 或
`ListenHandler` 一個 `SubscriptionBus` 以共用發布-訂閱
服務為基礎的實作，讓每個複本都能看到每個事件。

## 驗證行為

在 [`solution/python`](solution/python/README.md)中，執行 14 項測試。
`test_subscriptions.py`這些測試會使用實際的 SDK 用戶端，並驗證以下內容：

- 確認回覆包含訂閱 ID 和要求的篩選條件。
- 更新事件會逐出快取的看板，因此下一次讀取會連到伺服器。
- 若沒有訂閱，快取的看板會維持過時狀態，直到 TTL 到期
  或你重新整理為止。
- 事件只會傳送至篩選條件相符的串流。
- 正常關閉會讓迴圈結束且不產生錯誤；再次聆聽會取得新的
  ID，而重新擷取會傳回遺漏的變更。
- 傳輸 EOF 會引發 `SubscriptionLost`。新的用戶端和傳輸
  會以新的 ID 重新聆聽、重新整理仍在快取中的看板、不會收到遺漏事件的重播，
  並正常接收後續更新。
- 來自 `import_tasks` 的進度會帶有呼叫的進度權杖，且不含
  訂閱 ID，而其變更事件會透過聆聽串流送達。
- 遺失回覆後重試時會使用新的 JSON-RPC ID。使用作業金鑰時，
  看板會保留一項任務，線路上也只會傳送一次更新。未使用金鑰時，
  看板會保留兩項任務，線路上也會傳送兩次更新。
- 追蹤記錄檢查器會拒絕未關聯的更新、帶有
  訂閱 ID 的進度，以及宣告 `2025-11-25`.
- `add_task` 會拒絕空白標題和短於八個字元的作業金鑰；
  ； `import_tasks` 會拒絕空批次。
- 文件中說明的用戶端會印出前面顯示的輸出，其記錄的
  stdio 追蹤記錄也會通過檢查器。

## 這取代了什麼

`subscriptions/listen` 取代了 `resources/subscribe`,
`resources/unsubscribe`以及獨立的 HTTP GET 事件串流。在 HTTP 上，
每個聆聽要求都會取得自己的回應串流，而用戶端會透過
關閉串流來取消。在協商較早期通訊協定版本的連線上，
Python SDK 會引發 `ListenNotSupportedError` 並引導你使用較舊的
`subscribe_resource()` API。請參閱
[2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
以及 [2026-07-28 的變更內容](../../01-CoreConcepts/mcp-2026-07-28.md).

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`，以及
  `src/mcp/server/mcpserver/context.py`.
- 傳輸中斷測試案例使用
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Subscriptions 規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
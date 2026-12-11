# 訂閱與變更事件

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習如何接收變更通知，而非不斷輪詢。用戶端會開啟一條
`subscriptions/listen` 串流，指出關注哪些變更，並只在伺服器報告變更時重新擷取
資料。你亦會學習串流結束時應如何處理，因為你錯過的事件不會重新
播放。

把訂閱想像成送貨通知。你不會一直查看門口，而是等待通知，然後
出去取包裹。如果手機關了，你會在重新開機後查看一次門口。
手機恢復使用後，只需查看一次門口。

## 學習目標

- 開啟一條 `subscriptions/listen` 帶有通知篩選條件的串流。
- 檢查已確認的篩選條件和訂閱 ID。
- 在收到 `ResourceUpdated` 事件時重新擷取資源，並了解為何
  SDK 會先從快取中移除該副本。
- 分辨正常關閉與串流中斷。
- 重新開始監聽，並在串流結束後重新擷取資料。
- 分辨監聽串流與用來報告進度的獨立呼叫，
  並使用已記錄的線路追蹤記錄。
- 使用應用程式層級的操作鍵，重試回覆遺失的寫入操作而不會重複套用，
  。

## 先備知識

完成 [用戶端課程](../02-client/README.md) 及
[無狀態請求](../17-stateless-core/README.md)。
[快取實驗](../../04-PracticalImplementation/caching/README.md) 會說明
`ttlMs` 和 `cache_mode`，本課程會使用這些內容。

| 語言 | 執行環境 | 固定版本 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |

無需雲端資源或模型憑證。本實驗只使用 stdio
傳輸。此處尚未實作 TypeScript 和 C# 版本；它們缺席並不代表
SDK 有所限制。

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

用戶端透過以下篩選欄位選擇所需的事件。這些欄位全部
都是可選的；省略某欄位即表示你不會收到該事件。

| 篩選欄位 | 用戶端收到的事件 |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` 適用於所列 URI |

《 [訂閱規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
》訂明以下規則：

- 伺服器 <strong>不得</strong> 傳送用戶端未要求的通知類型。
- 伺服器 <strong>必須</strong> 先傳送 `notifications/subscriptions/acknowledged` 。
  其篩選條件是伺服器同意遵守的子集。用戶端 <strong>應</strong>
  將其與所要求的內容比較。
- 串流上的每則訊息都會帶有
  `io.modelcontextprotocol/subscriptionId` 中的 `_meta`。其值是
  請求的 JSON-RPC ID。使用 stdio 時，用戶端 `subscriptions/listen` 會帶上
  <strong>必須</strong> 用它將通知配對至其訂閱。
- 用戶端 <strong>可以</strong> 同時維持多個訂閱。
- 由伺服器自行結束訂閱時，伺服器 <strong>應</strong> 以一個
  `subscriptions/listen` 結果回覆原本的 `complete` 請求。這便是正常
  關閉。
- 使用 stdio 時，重新連線後，用戶端 <strong>必須</strong> 再次傳送
  `subscriptions/listen` 。伺服器不會保留訂閱狀態。

## 執行實驗

請按照 [Python 解決方案 README](solution/python/README.md)操作。用戶端
會以子程序方式啟動伺服器，然後：

1. 讀取空白棋盤。
2. 監聽 `board://tasks`.
3. 棋盤更新。加入一項工作，等待事件，然後再次讀取棋盤。
4. 呼叫 `import_tasks` 時使用進度回呼，同時保持監聽串流
   開啟。進度會隨呼叫傳送；監聽串流則會收到一個變更事件。
   。
5. 呼叫 `drain_subscriptions`，令伺服器正常關閉所有
   開啟的串流，就像部署期間可能發生的情況。
6. 在無人監聽時加入另一項工作。
7. 再次開始監聽，然後讀取棋盤兩次：一次使用快取，另一次
   使用 `cache_mode="refresh"`.

預期輸出（已合併空白字元）。棋盤的 `revision` 是其工作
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

| 輸出 | 說明 |
| --- | --- |
| `honored` | 伺服器同意了整個篩選條件。請與你的要求比較。 |
| `board_after_event` | 棋盤的 `ttlMs` 是 60 秒，但讀取結果仍是最新資料。SDK 在將事件交給你之前，已先從快取中移除棋盤。 |
| `import_progress` | `[done, total]` 來自 `notifications/progress`的配對項目。它們屬於 `import_tasks` 該呼叫，而非訂閱。 |
| `import_event` | 批次操作在監聽串流上產生了一個變更事件。 |
| `first_stream_end` | 迴圈在沒有錯誤的情況下結束，因此伺服器是有意關閉串流。 |
| `cached_board_revision` | 沒有人監聽時加入了第四項工作。沒有事件送達，因此快取仍保存第 3 個修訂版本。 |
| `refetched_board` | 重新開始監聽後重新擷取資料，就會取得錯過的變更。 |

## 分辨監聽串流與呼叫串流

訂閱和報告進度的呼叫是獨立請求，而且各自
都有自己的訊息。不要混淆兩者：

| 你想知道 | 使用以下方式請求 | 訊息帶有 |
| --- | --- | --- |
| 「棋盤有變更時通知我」 | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`，等於監聽請求的 ID |
| 「告訴我此請求的進度」 | 任何帶有 `_meta.progressToken` | `params.progressToken`的請求，等於該請求傳送的權杖 |

記錄實際通訊以查看內容。 `--record` 會在
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)後方啟動伺服器；這是一個 stdio 代理，會
每則訊息寫成一個 JSON 物件：

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

以下節錄自一次已記錄的執行，展示兩條串流如何在同一個
stdio 連線上交錯傳送；每則訊息各佔一行：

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

如果追蹤記錄中非 `server/discover` 的請求缺少
協定版本 `2026-07-28`、確認訊息沒有訂閱 ID、
更新未與監聽請求關聯、報告進度的
呼叫重用了監聽 ID、進度訊息帶有訂閱 ID，或
呼叫未傳回結果，檢查程式便會判定追蹤記錄失敗。完整追蹤記錄的最後一行通常是針對仍開啟的
請求所傳回的錯誤 `listen-2` ， `-32000 Connection closed`：用戶端在結束監聽前便關閉了
連線。

此記錄器適用於任何語言。將它放在用戶端啟動的伺服器命令
前面：

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## 重試遺失的寫入而不重複執行

2026-07-28 版傳輸不會恢復遺失的回應。當回覆沒有
送達時，用戶端只能再次傳送請求，而重試會成為一個帶有新 JSON-RPC ID 的 **新
請求**. 協定無法告知用戶端
第一次嘗試是否已執行。對讀取操作而言，這沒有影響；但對寫入操作，可能會
重複套用變更。

`add_task` 接受可選的 `operation_key` ，長度為 8 至 128 個字元。
用戶端會為每項預定的變更建立一個鍵，並在該變更的
每次重試時傳送相同的鍵。伺服器會記錄每個鍵的執行結果。重複請求會傳回
相同結果 `Already applied: <original message>` ，而且不會再次寫入或
發布。

測試會模擬回覆遺失：記錄中繼端丟棄第一個
`add_task` 回應，因此用戶端在一秒後逾時，並收到
`MCPError(-32001, "Request 'tools/call' timed out")`；SDK 隨後會傳送
`notifications/cancelled`。寫入操作其實已經完成。接著用戶端會重試：

| 重試 | 之後的棋盤 | 線路上的更新 | 重試的回覆 |
| --- | --- | --- | --- |
| 有鍵 `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| 沒有鍵 | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK 會合併尚未讀取的相同事件，因此
> 監聽串流在 <strong>兩次</strong> 執行中都只傳出一個事件，儘管伺服器在沒有鍵時傳送了兩個事件
> 。將事件視為重新擷取資料的提示，而非變更記錄。
> 應根據資料或線路上的訊息計算變更數量，切勿根據傳出的事件計算。

以下是工程實務，而非協定規則：

- 逾時或連線中斷時，使用相同的鍵重試。不要默默重試驗證或授權失敗。工具結果若帶有
  ，表示呼叫已執行；不要盲目重試。
  `isError: true` 。
- 取消是一項請求，而非保證。伺服器可能在收到
  之前已完成寫入。 `notifications/cancelled`.
- 此棋盤只有一位使用者，因此其鍵的範圍是整個棋盤。實際服務會按呼叫者和工具劃分
  鍵的範圍，在保留期限過後使其失效，並在與寫入相同的交易中
  儲存每個鍵。

## 處理串流結束的所有情況

事件永不會重新播放，因此無論串流以何種方式結束，都要採取相同的復原方式：重新
開始監聽，然後重新擷取所有依賴的資料，並略過快取副本。不同之處
只在於你如何得知串流已結束。

| 結束方式 | Python SDK 的處理方式 | 你的處理方式 |
| --- | --- | --- |
| 正常關閉：伺服器傳送一個 `complete` 結果 | 迴圈 `async for` 正常結束 | 準備好後重新開始監聽，然後重新擷取資料 |
| 串流中斷：連線失敗，沒有結果 | 迴圈會引發 `SubscriptionLost` | 如有需要便重新連線，再次開始監聽，然後重新擷取資料 |
| 你的程式碼離開了 `async with` 區塊 | SDK 會取消該 `subscriptions/listen` 請求 | 除非仍需要接收事件，否則無需處理 |
| 未讀事件超過 1,024 個 | SDK 會將串流結束狀態設為遺失，並引發 `SubscriptionLost` | 及時讀取事件；再次開始監聽並重新擷取資料 |

不要在用戶端已斷線時反覆呼叫 `listen()` 。
[連線中斷測試](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) 展示
復原流程：

1. 觀察到 `SubscriptionLost` 伺服器的傳輸輸出在沒有
   最後一個 `subscriptions/listen` 結果的情況下關閉。
2. 離開舊訂閱和用戶端內容區域，讓其工作得以清理。
3. 開啟一個 <strong>新的傳輸和用戶端</strong>. 共用回應快取中仍可能有
   看起來是最新、實際上已過時的棋盤；重新連線不會令資料自動更新。
4. 再次傳送 `subscriptions/listen` ，並檢查新的確認訊息和篩選條件。
5. 使用 `cache_mode="refresh"` 讀取棋盤，以便核對錯過的變更。
6. 照常處理後續事件。SDK 會在將每個事件交給你之前移除相符的項目，因此這些讀取不需要
   。 `refresh`.

測試會在更換連線期間將棋盤保留在記憶體中。它會關閉
SDK 記憶體串流傳輸以產生 EOF，而不是注入
`SubscriptionLost` 或在第一條串流上呼叫正常排空工具。
接著，它會在斷線期間作出變更，證明錯過的事件不會重新播放，
並在復原後收到新的更新。這是一項確定性的
傳輸中斷測試，而非 TCP 故障或子程序重啟測試。

正式環境的復原迴圈應回報斷線情況、採用有上限且帶隨機抖動的
退避策略，並遵從取消操作。不要默默重試驗證或
授權失敗。重用共用快取前，應重新驗證授權內容；
而 [快取分區](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
在重新連線後仍然適用。

> [!TIP]
> 請在 <em>新的串流</em> 獲得確認後才重新擷取資料，而不是之前。否則，在重新擷取資料與確認之間發生的變更
> 便會被錯過。

## 了解伺服器

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) 使用低階 `Server` ，以便
保留對其監聽處理程序的參照：

- `InMemorySubscriptionBus` 會在單一程序內傳送事件。 `add_task`
  在變更 `ResourceUpdated(uri="board://tasks")` 棋盤後，會在其上
  發布事件。
- `ListenHandler(bus)` 會提供 `subscriptions/listen`。它會傳送
  確認訊息、按串流篩選事件，並為每個訊息框加上
  訂閱 ID。 `drain_subscriptions` 會呼叫其 `close()` 方法，該方法會
  開始正常關閉所有串流，而不會等待它們完成。
- 看板結果設有 `ttlMs: 60000`。已送達的更新事件會在到期前從用戶端的
  快取中逐出資料，但遺漏的事件無法做到這一點。重新監聽後請重新整理。

`MCPServer` 會為你建立匯流排和處理常式。使用
`await ctx.notify_resource_updated(uri)` 或
`await ctx.notify_tools_changed()`從工具發佈。傳入 `subscriptions=False` 以
`subscriptions/listen` 關閉。

看板和匯流排都儲存在記憶體中：重新啟動範例子程序會令其
工作遺失。若需要在伺服器
重新啟動後恢復狀態，請使用持久化的應用程式儲存空間；單靠重新連線並不能令資料持久化。

記憶體中的匯流排只會將事件傳送給連接到同一程序的用戶端。如果你
在負載平衡器後方執行多個副本，請傳入 `MCPServer` 或
`ListenHandler` 由共用發佈-訂閱 `SubscriptionBus` 服務支援的
，讓每個副本都能收到每個事件。

## 驗證行為

在 [`solution/python`](solution/python/README.md)中，執行這 14 項測試
`test_subscriptions.py`。這些測試使用真實的 SDK 用戶端，並驗證以下事項：

- 確認回覆包含訂閱 ID 和所要求的篩選條件。
- 更新事件會逐出快取中的看板，因此下一次讀取會向伺服器發出請求。
- 沒有訂閱時，快取中的看板會一直過時，直至 TTL 到期
  或你重新整理為止。
- 事件只會傳送到篩選條件相符的資料流。
- 正常關閉會讓迴圈無錯誤地結束；再次監聽會取得新的
  ID，重新擷取則會取得遺漏的變更。
- 傳輸 EOF 會引發 `SubscriptionLost`。新的用戶端和傳輸
  會以新的 ID 重新監聽、重新整理仍在快取中的看板、不會收到遺漏事件的重播，
  並會正常收到後續更新。
- 來自 `import_tasks` 的進度會帶有呼叫的進度權杖，但不會帶有
  訂閱 ID；其變更事件則會在監聽資料流中送達。
- 遺失回覆後重試會使用新的 JSON-RPC ID。使用操作鍵時，
  看板只會有一項工作，線路上也只會傳送一次更新。不使用操作鍵時，
  看板會有兩項工作，線路上也會傳送兩次更新。
- 追蹤記錄檢查器會拒絕未能關聯的更新、帶有訂閱 ID 的進度，以及宣告
  訂閱 ID 的請求。 `2025-11-25`.
- `add_task` 會拒絕空白標題，以及短於八個
  字元的操作鍵； `import_tasks` 會拒絕空批次。
- 文件中所述的用戶端會輸出先前顯示的內容，而其記錄下來的
  stdio 追蹤記錄亦能通過檢查器。

## 取代的內容

`subscriptions/listen` 取代 `resources/subscribe`,
`resources/unsubscribe`，以及獨立的 HTTP GET 事件資料流。在 HTTP 上，
每個監聽請求都會取得自己的回應資料流，而用戶端會透過
關閉該資料流來取消請求。在協商使用較早協定版本的連線上，
Python SDK 會引發 `ListenNotSupportedError` ，並指示你使用較舊的
`subscribe_resource()` API。請參閱
[2026-07-28 變更紀錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
以及 [2026-07-28 的變更內容](../../01-CoreConcepts/mcp-2026-07-28.md).

## 來源資訊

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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
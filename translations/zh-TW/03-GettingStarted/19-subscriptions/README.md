# 訂閱與變更事件

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習如何接收變更通知，而不是不斷輪詢。用戶端會開啟一個
`subscriptions/listen` 串流，指定感興趣的變更，並在
伺服器回報變更時才重新擷取資料。你也會學到串流
結束時該怎麼做，因為你錯過的事件永遠不會重播。

可以把訂閱想成送貨通知。你不會一直查看
家門口，而是等通知來了再去拿包裹。如果手機關機了，
重新開機後就查看一次家門口。

## 學習目標

- 開啟一個 `subscriptions/listen` 串流並設定通知篩選條件。
- 檢查已確認的篩選條件和訂閱 ID。
- 在收到 `ResourceUpdated` 事件時重新擷取資源，並了解為什麼
  SDK 會先移除快取的副本。
- 辨別正常關閉與串流中斷。
- 串流每次結束後都重新監聽並重新擷取資料。
- 透過記錄的線路追蹤，區分監聽串流與回報進度的
  個別呼叫。
- 使用應用程式層級的操作鍵，重試回覆遺失的寫入，避免
  重複套用。

## 先備知識

完成 [用戶端課程](../02-client/README.md) 以及
[無狀態要求](../17-stateless-core/README.md)。
[快取實驗](../../04-PracticalImplementation/caching/README.md) 會說明
`ttlMs` 和 `cache_mode`，本課程會使用這些內容。

| 語言 | 執行階段 | 固定版本的 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |

不需要雲端資源或模型憑證。實驗僅使用 stdio
傳輸。這裡尚未實作 TypeScript 和 C# 版本；它們未出現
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

用戶端透過這些篩選欄位選擇想接收的事件。欄位都是
選填；省略欄位代表不會收到該事件。

| 篩選欄位 | 用戶端收到的事件 |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` （適用於列出的 URI） |

《 [訂閱規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
訂定了以下規則：

- 伺服器 <strong>不得</strong> 傳送用戶端未要求的通知類型。
- 伺服器 <strong>必須</strong> 先傳送 `notifications/subscriptions/acknowledged` 。
  其篩選條件是伺服器同意遵循的子集合。用戶端 <strong>應</strong>
  將它與自己要求的內容比較。
- 串流上的每則訊息都會帶有
  `io.modelcontextprotocol/subscriptionId` 於 `_meta`。其值是
  要求的 JSON-RPC ID。在 stdio 上，用戶端 `subscriptions/listen` 的 JSON-RPC ID。
  <strong>必須</strong> 用它將通知與其訂閱相互對應。
- 用戶端 <strong>可以</strong> 同時保有多個訂閱。
- 自行結束訂閱的伺服器 <strong>應</strong> 以結果回覆原始
  `subscriptions/listen` 要求，並傳回 `complete` 結果。這就是正常
  關閉。
- 在 stdio 上重新連線後，用戶端 <strong>必須</strong> 再次傳送
  `subscriptions/listen` 。伺服器不會保留訂閱狀態。

## 執行實驗

請依照 [Python 解答 README](solution/python/README.md)操作。用戶端會
以子處理程序啟動伺服器，接著：

1. 讀取空白看板。
2. 監聽 `board://tasks`.
3. 看板更新。新增一項工作，等待事件，然後再次讀取看板。
4. 呼叫 `import_tasks` 並使用進度回呼，同時保持監聽串流
   開啟。進度會隨呼叫傳回；監聽串流則會收到一個變更事件。
   （這些訊息各自來自不同串流。）
5. 呼叫 `drain_subscriptions`，使伺服器正常關閉所有
   開啟的串流，就像部署時可能發生的情況。
6. 在沒有人監聽時新增另一項工作。
7. 再次監聽，然後讀取看板兩次：一次從快取讀取，一次
   使用 `cache_mode="refresh"`.

預期輸出（已合併空白字元）。看板的 `revision` 是其工作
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
| `honored` | 伺服器同意採用完整篩選條件。請與你的要求比較。 |
| `board_after_event` | 看板的 `ttlMs` 為 60 秒，但讀取仍傳回最新資料。SDK 在將事件交給你之前，先移除了快取的看板。 |
| `import_progress` | `[done, total]` 來自 `notifications/progress`的配對。它們屬於 `import_tasks` 呼叫，而非訂閱。 |
| `import_event` | 這批操作在監聽串流上產生了一個變更事件。 |
| `first_stream_end` | 迴圈正常結束，沒有發生錯誤，因此是伺服器主動關閉串流。 |
| `cached_board_revision` | 第四項工作是在沒有人監聽時新增的。沒有事件送達，因此快取仍保留修訂版本 3。 |
| `refetched_board` | 再次監聽後重新擷取資料，就能取得錯過的變更。 |

## 區分監聽串流與呼叫串流

訂閱與回報進度的呼叫是不同的要求，而且各自
都有自己的訊息。不要混淆它們：

| 你想知道的事 | 使用以下方式提出要求 | 訊息所帶的內容 |
| --- | --- | --- |
| 「看板變更時通知我」 | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`，等於監聽要求的 ID |
| 「告訴我這項要求的進度」 | 任何帶有 `_meta.progressToken` | `params.progressToken`的要求，其值等於該要求傳送的權杖 |

記錄實際流量即可查看。 `--record` 會在
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)後方啟動伺服器；這是 stdio Proxy，會
為每則訊息寫入一個 JSON 物件：

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

以下是記錄執行過程的節錄，顯示兩個串流如何在同一個
stdio 連線上交錯；每則訊息濃縮為一行：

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

如果追蹤記錄中的要求不是 `server/discover` 卻缺少
協定版本 `2026-07-28`，或確認回覆沒有訂閱 ID，或
更新未與監聽要求關聯，或回報進度的
呼叫重用了監聽 ID，或進度訊息帶有訂閱 ID，或
呼叫未傳回結果，檢查器就會判定追蹤記錄失敗。完整追蹤記錄的最後一行，通常會是開啟中的
要求發生錯誤 `listen-2` ，因為 `-32000 Connection closed`用戶端關閉了連線
，卻未先結束該監聽。

記錄器適用於任何語言。將它放在用戶端啟動的伺服器命令
前面：

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## 重試遺失的寫入而不重複執行

2026-07-28 版的傳輸不會繼續傳送遺失的回覆。若回覆一直
沒有到達，用戶端只能再次傳送要求，而重試會成為一個 **新的
要求，並使用新的 JSON-RPC ID**. 協定無法告知用戶端
第一次嘗試是否已執行。對讀取而言，這沒有影響；對寫入而言，則可能
重複套用變更。

`add_task` 接受選填的 `operation_key` ，長度為 8 到 128 個字元。
用戶端會為每項預定變更建立一個鍵，並在
該變更的每次重試中傳送相同的鍵。伺服器會記錄每個鍵的結果。重複要求會傳回
相同結果 `Already applied: <original message>` ，而且不會再次寫入或
發布。

測試會模擬回覆遺失：記錄用的中繼會丟棄第一個
`add_task` 回覆，因此用戶端在一秒後逾時，收到
`MCPError(-32001, "Request 'tools/call' timed out")`，接著 SDK 傳送
`notifications/cancelled`。寫入其實已經完成。然後用戶端重試：

| 重試 | 之後的看板狀態 | 線路上的更新 | 重試的回覆 |
| --- | --- | --- | --- |
| 有鍵 `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| 沒有鍵 | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK 會合併尚未讀取的相同事件，因此
> 監聽串流在 <strong>兩次</strong> 執行中都只產生一個事件，儘管伺服器在沒有鍵時傳送了兩個事件。
> 請將事件視為重新擷取資料的提示，而非變更記錄。
> 變更次數應以資料或線路流量計算，絕不可依據產生的事件數量。

以下是工程實務做法，不是協定規則：

- 逾時或連線中斷時，使用相同的鍵重試。不要默默重試
  驗證或授權失敗。工具結果若為
  `isError: true` ，代表呼叫已執行；不要盲目重試。
- 取消是一項要求，不是保證。伺服器可能在收到
  取消要求之前就已完成寫入。 `notifications/cancelled`.
- 這個看板只有一位使用者，因此其鍵適用於整個看板。實際服務會將
  鍵限定於呼叫者和工具，在保留期限後使其失效，並在與寫入相同的交易中儲存每個鍵。
  （如此可確保鍵與寫入保持一致。）

## 處理串流結束的各種情況

事件永遠不會重播，因此不論串流如何結束，都採取相同的復原方式：重新
監聽，然後重新擷取所有依賴的資料，並略過快取副本。差別
只在於你如何得知串流已結束。

| 結束方式 | Python SDK 的行為 | 你的處理方式 |
| --- | --- | --- |
| 正常關閉：伺服器傳送 `complete` 結果 | 迴圈 `async for` 正常結束 | 準備好後再次監聽，然後重新擷取資料 |
| 串流中斷：連線失敗，且沒有結果 | 迴圈會引發 `SubscriptionLost` | 錯誤 |
| 重新連線（如有需要），再次監聽，然後重新擷取資料 `async with` 你的程式離開 | 區塊 `subscriptions/listen` SDK 會取消 | 要求 |
| 除非你仍需要接收事件，否則不必採取任何動作 | 未讀事件超過 1,024 個 `SubscriptionLost` | SDK 會以遺失狀態結束串流並引發 |

例外 `listen()` 用戶端中斷連線時，不要反覆呼叫
[。](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) 中斷連線測試
示範了復原流程：

1. 當伺服器的傳輸輸出關閉，且沒有 `SubscriptionLost` 收到最後一個
   結果時，偵測到 `subscriptions/listen` 這種情況。
2. 離開舊的訂閱和用戶端內容區塊，讓它們的工作得以清理。
3. 開啟新的 <strong>傳輸和用戶端</strong>. 共用的回應快取仍可能包含
   看似最新、實際上已過時的看板；重新連線不會讓它變成最新。
4. 再次傳送 `subscriptions/listen` ，並檢查新的確認回覆和篩選條件。
5. 使用 `cache_mode="refresh"` 讀取看板，以調和錯過的變更。
6. 之後照常處理事件。SDK 會在將每個事件交給你之前移除相符的快取項目，因此這些讀取不需要
   額外處理快取失效。 `refresh`.

測試會在替換連線時，將看板保留在記憶體中。它會關閉
SDK 記憶體串流傳輸以產生 EOF，而不是注入
`SubscriptionLost` 錯誤，或在第一個串流上呼叫正常排空工具。
接著，測試會在中斷連線期間進行變更，確認錯過的事件不會重播，
並在復原後收到新的更新。這是可確定重現的
傳輸遺失測試，不是 TCP 失敗或子處理程序重新啟動測試。

正式環境的復原迴圈應回報中斷，採用有上限且帶有隨機抖動的
退避策略，並遵循取消要求。不要默默重試驗證
或授權失敗。再次使用共用快取前，請重新驗證授權
情境； [快取分區](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
在重新連線後仍然適用。

> [!TIP]
> 請在新串流 <em>於</em> 確認收到後再重新擷取資料，而不是之前。否則，若變更發生在
> 重新擷取與確認回覆之間，就會被錯過。

## 了解伺服器

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) 使用底層的 `Server` ，因此可以
保留監聽處理常式的參照：

- `InMemorySubscriptionBus` 會在單一處理程序內傳遞事件。 `add_task`
  在看板變更後，會透過它 `ResourceUpdated(uri="board://tasks")` 發布
  事件。
- `ListenHandler(bus)` 負責 `subscriptions/listen`。它會傳送
  確認回覆、依各串流篩選事件，並在每個訊框上標記
  訂閱 ID。 `drain_subscriptions` 會呼叫它的 `close()` 方法，以
  開始正常關閉所有串流，但不會等待它們結束。
- 看板結果具有 `ttlMs: 60000`。已送達的更新事件會使用戶端的
  快取在到期前失效，但遺漏的事件無法做到這一點。重新聆聽後請重新整理。

`MCPServer` 會為你建立 bus 和 handler。使用帶有
`await ctx.notify_resource_updated(uri)` 或
`await ctx.notify_tools_changed()`的工具發布。傳入 `subscriptions=False` 以關閉
`subscriptions/listen` 。

看板和 bus 都儲存在記憶體中：重新啟動範例子程序會失去其
工作。若要在伺服器重新啟動後復原狀態，請使用持久化的應用程式儲存空間；
僅重新連線並不會讓資料變得持久。

記憶體內的 bus 只會將事件傳送給連線到同一個程序的用戶端。如果你
在負載平衡器後方執行多個副本，請傳入 `MCPServer` 或
`ListenHandler` 一個 `SubscriptionBus` 以共用發布／訂閱
服務為基礎的項目，讓每個副本都能收到每個事件。

## 驗證行為

在 [`solution/python`](solution/python/README.md)中執行 14 項測試，這些測試位於
`test_subscriptions.py`。測試使用真實的 SDK 用戶端，並驗證以下項目：

- 確認回應會帶有訂閱 ID 和要求的篩選條件。
- 更新事件會使快取的看板失效，因此下一次讀取會送達伺服器。
- 未訂閱時，快取的看板會維持過期狀態，直到 TTL 到期
  或你重新整理為止。
- 事件只會送達篩選條件相符的串流。
- 正常關閉會在沒有錯誤的情況下結束迴圈；再次監聽會取得新的
  ID，而重新擷取會傳回遺漏的變更。
- 傳輸 EOF 會引發 `SubscriptionLost`。新的用戶端和傳輸會
  以新的 ID 重新監聽、重新整理仍在快取中的看板、不會收到遺漏事件的
  重播，並正常收到後續更新。
- 來自 `import_tasks` 的進度會帶有呼叫的進度權杖，而不會帶有
  訂閱 ID；其變更事件則會在監聽串流上送達。
- 遺失回覆後重試會使用新的 JSON-RPC ID。使用操作鍵時，
  看板只會有一個工作，線上也只會傳送一次更新。不使用操作鍵時，
  看板會有兩個工作，線上也會傳送兩次更新。
- 追蹤記錄檢查器會拒絕未關聯的更新、帶有訂閱 ID 的進度，以及宣告
  的要求。 `2025-11-25`.
- `add_task` 會拒絕空白標題，以及短於八個字元的操作鍵；
  ； `import_tasks` 會拒絕空批次。
- 文件中所述的用戶端會印出前面顯示的輸出，而其記錄的
  stdio 追蹤記錄也會通過檢查器。

## 取代了什麼

`subscriptions/listen` 取代 `resources/subscribe`,
`resources/unsubscribe`，以及獨立的 HTTP GET 事件串流。在 HTTP 上，
每個監聽要求都會取得自己的回應串流，而用戶端會透過
關閉串流來取消。在使用較早協定版本進行交涉的連線上，
Python SDK 會引發 `ListenNotSupportedError` ，並引導你使用較舊的
`subscribe_resource()` 。請參閱
[2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
以及 [2026-07-28 的變更內容](../../01-CoreConcepts/mcp-2026-07-28.md).

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`，以及
  `src/mcp/server/mcpserver/context.py`.
- 傳輸中斷的測試案例使用
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [訂閱規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
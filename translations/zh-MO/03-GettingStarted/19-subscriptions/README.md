# 訂閱與變更事件

本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習如何接收變更通知，而不必輪詢。用戶端會開啟一條
`subscriptions/listen` 串流，指出關注哪些變更，並在伺服器回報變更時重新擷取
資料。你亦會學習當
串流結束時該怎樣做，因為錯過的事件永遠不會重播。

可以把訂閱想像成送貨通知。你不會不停查看
門前，而是等候訊息，然後去取包裹。如果你的
電話關機了，重新開機後查看一次門前便可。

## 學習目標

- 開啟一條 `subscriptions/listen` 串流，並設定通知篩選條件。
- 檢查已確認的篩選條件和訂閱 ID。
- 當收到 `ResourceUpdated` 事件時重新擷取資源，並了解為甚麼
  SDK 會先清除快取副本。
- 分辨正常關閉和串流中斷。
- 串流結束後重新監聽並重新擷取資料。
- 根據已記錄的線路追蹤，分辨監聽串流與回報進度的獨立呼叫，
  並使用已記錄的線路追蹤。
- 使用應用程式層級的操作鍵，重試回覆遺失的寫入操作而不會重複執行，
  並使用應用程式層級的操作鍵。

## 先備知識

完成 [用戶端課程](../02-client/README.md) 以及
[無狀態請求](../17-stateless-core/README.md)。
[快取實驗](../../04-PracticalImplementation/caching/README.md) 會說明
`ttlMs` 和 `cache_mode`，本課會用到這些內容。

| 語言 | 執行環境 | 固定版本的 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |

無須雲端資源或模型憑證。本實驗只使用 stdio
傳輸。此處尚未實作 TypeScript 和 C# 版本；它們未有實作，
並不代表 SDK 有任何限制。

## 訂閱如何運作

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

用戶端透過以下篩選欄位選擇想接收的事件。這些欄位全部
皆為選填；省略某項欄位，即表示你不會收到該事件。

| 篩選欄位 | 用戶端收到的事件 |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` 適用於列出的 URI |

《 [訂閱規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
》訂明以下規則：

- 伺服器 <strong>不得</strong> 傳送用戶端未有要求的通知類型。
- 伺服器 <strong>必須</strong> 先傳送 `notifications/subscriptions/acknowledged` 。
  這是伺服器同意遵守的篩選條件子集。用戶端 <strong>應</strong>
  將其與自己要求的條件比較。
- 串流上的每則訊息都帶有
  `io.modelcontextprotocol/subscriptionId` 欄位 `_meta`。其值是
  請求的 JSON-RPC ID。使用 stdio 時，用戶端 `subscriptions/listen` 必須
  **用它將通知與其訂閱配對。** 。
- 用戶端 <strong>可以</strong> 同時維持多個訂閱。
- 伺服器自行結束訂閱時， <strong>應</strong> 以一個
  `subscriptions/listen` 結果回覆原本的 `complete` 請求。這樣便是正常
  關閉。
- 使用 stdio 時，重新連線後，用戶端 <strong>必須</strong> 再次傳送
  `subscriptions/listen` 。伺服器不會保留訂閱狀態。

## 執行實驗

按照 [Python 解決方案 README](solution/python/README.md)中的指示。用戶端
會以子程序啟動伺服器，然後：

1. 讀取空白看板。
2. 監聽 `board://tasks`.
3. 新增一項任務，等候事件，然後再次讀取看板。
4. 呼叫 `import_tasks` 時使用進度回呼，同時讓監聽串流保持
   開啟。進度會隨呼叫送達；監聽串流上則會收到一個變更事件。
   開啟。進度會隨呼叫送達；監聽串流上則會收到一個變更事件。
5. 呼叫 `drain_subscriptions`，讓伺服器正常關閉所有
   開啟中的串流，例如部署期間可能發生的情況。
6. 在沒有人監聽時新增另一項任務。
7. 再次監聽，然後讀取看板兩次：一次從快取讀取，一次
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
| `honored` | 伺服器同意了完整的篩選條件。請與你的要求比較。 |
| `board_after_event` | 看板的 `ttlMs` 為 60 秒，但讀取仍取得了最新資料。SDK 在將事件交給你之前，先清除了快取中的看板。 |
| `import_progress` | `[done, total]` 來自 `notifications/progress`的配對。它們屬於 `import_tasks` 該呼叫，而非訂閱。 |
| `import_event` | 這批操作在監聽串流上產生了一個變更事件。 |
| `first_stream_end` | 迴圈結束時沒有錯誤，因此伺服器是有意關閉串流。 |
| `cached_board_revision` | 沒有人監聽期間新增了第四項任務。沒有收到事件，因此快取仍保留第 3 版。 |
| `refetched_board` | 重新監聽後重新擷取資料，便能取得錯過的變更。 |

## 分辨監聽串流與呼叫串流

訂閱和回報進度的呼叫是兩個獨立請求，各自
都有自己的訊息。不要混淆兩者：

| 你想知道甚麼 | 使用甚麼請求 | 訊息攜帶甚麼 |
| --- | --- | --- |
| 「看板有變更時通知我」 | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`，等於監聽請求的 ID |
| 「告訴我這個請求的進度」 | 任何帶有 `_meta.progressToken` | `params.progressToken`的請求，等於該請求傳送的權杖 |

記錄實際傳輸的資料即可查看。 `--record` 會在
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)後方執行伺服器；這是一個 stdio 代理，會
為每則訊息寫入一個 JSON 物件：

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

以下摘錄自已記錄的執行資料，顯示兩個串流如何在同一條
stdio 連線上交錯傳送；每則訊息濃縮為一行：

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

如果請求（ `server/discover` 除外）缺少
協定版本 `2026-07-28`、確認訊息沒有訂閱 ID、
更新未與監聽請求關聯、回報進度的
呼叫重用了監聽 ID、進度訊息帶有訂閱 ID，或
呼叫從未傳回結果，檢查器便會判定追蹤失敗。完整追蹤的最後一行通常是
開啟中的 `listen-2` 請求 `-32000 Connection closed`的錯誤：用戶端在尚未結束監聽前，
便關閉了連線。

記錄器適用於任何語言。將它放在用戶端啟動的伺服器指令
前方：

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## 重試遺失的寫入操作而不重複執行

2026-07-28 版傳輸方式不會恢復遺失的回覆。回覆一直
未有送達時，用戶端只能再次傳送請求，而重試會成為一個 **新的
請求，並使用新的 JSON-RPC ID**. 協定無法讓用戶端得知
第一次嘗試是否已執行。對讀取操作來說，這並無影響；但寫入操作可能會
將變更套用兩次。

`add_task` 接受可選的 `operation_key` 長度為 8 至 128 個字元的鍵。
用戶端會為每項計劃執行的變更建立一個鍵，並在該變更的每次
重試中使用相同的鍵。伺服器會記錄每個鍵的執行結果。重複請求會
傳回 `Already applied: <original message>` 而且不會再次寫入或
發佈。

測試會模擬回覆遺失：記錄中繼會丟棄第一個
`add_task` 回覆，因此用戶端在一秒後逾時，並收到
`MCPError(-32001, "Request 'tools/call' timed out")`；SDK 隨後傳送
`notifications/cancelled`。寫入操作其實已經執行。接著用戶端重試：

| 重試 | 操作後的看板 | 在線路上的更新 | 重試的回覆 |
| --- | --- | --- | --- |
| 使用 `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| 不使用鍵 | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK 會合併你尚未讀取的相同事件，因此
> 監聽串流在 <strong>兩次</strong> 執行中都只產生一個事件，儘管伺服器在未使用鍵時傳送了兩個事件。
> 應把事件視為重新擷取資料的提示，而非變更記錄。請根據資料或線路上的訊息計算變更，切勿根據收到的事件計算。
> 請根據資料或線路上的訊息計算變更，切勿根據收到的事件計算。

以下是工程實務，而非協定規則：

- 逾時或連線中斷時，使用相同的鍵重試。不要在未提示下
  重試驗證或授權失敗。工具結果若帶有
  `isError: true` ，表示呼叫已執行；不要盲目重試。
- 取消是一項請求，不是保證。伺服器可能會在收到
  之前完成寫入操作 `notifications/cancelled`.
- 此看板只有一位使用者，因此其鍵適用於整個看板。實際服務會按呼叫者和工具劃分鍵的適用範圍、在保留期限後令鍵過期，並且
  將每個鍵與寫入操作存放在同一筆交易中。
  將每個鍵與寫入操作存放在同一筆交易中。

## 處理串流結束的所有情況

事件永遠不會重播，因此任何結束情況都需要相同的復原程序：重新
監聽，然後重新擷取所有依賴的資料，並略過快取副本。
差別只在於你如何得知串流已結束。

| 結束方式 | Python SDK 的行為 | 你要做甚麼 |
| --- | --- | --- |
| 正常關閉：伺服器傳送一個 `complete` 結果 | 迴圈 `async for` 正常結束 | 準備好後重新監聽，然後重新擷取資料 |
| 串流中斷：連線失敗且沒有結果 | 迴圈會引發 `SubscriptionLost` | 如有需要便重新連線、重新監聽，然後重新擷取資料 |
| 你的程式碼離開 `async with` 區塊 | SDK 會取消 `subscriptions/listen` 請求 | 除非仍需要接收事件，否則毋須處理 |
| 未讀事件超過 1,024 個 | SDK 會將串流標記為遺失並引發 `SubscriptionLost` | 及時讀取事件；重新監聽並重新擷取資料 |

不要在用戶端已斷線時反覆呼叫 `listen()` 。
[連線中斷測試](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) 展示
復原程序：

1. 當伺服器的傳輸輸出在沒有 `SubscriptionLost` 最終
   結果 `subscriptions/listen` 的情況下關閉時，觀察
2. 讓舊的訂閱和用戶端內容區塊離開作用範圍，令其工作可以清理。
3. 開啟一個 <strong>新的傳輸和用戶端</strong>. 共用的回應快取仍可能包含
   看起來仍然新鮮、實際上已過時的看板；重新連線不會令資料變成最新。
4. 再次傳送 `subscriptions/listen` ，並檢查新的確認訊息和篩選條件。
5. 使用 `cache_mode="refresh"` 讀取看板，以便核對錯過的變更。
6. 正常處理後續事件。SDK 會在交給你每個事件之前清除相符的項目，因此這些讀取不需要
   。 `refresh`.

測試會在替換連線期間將看板保留在記憶體中。它會關閉
SDK 記憶體串流傳輸以產生 EOF，而不是注入
`SubscriptionLost` ，或在第一條串流上呼叫正常排空工具。
接著，測試會在斷線期間進行變更，證明錯過的事件不會重播，並在復原後收到新更新。這是一項確定性的
傳輸遺失測試，而非 TCP 故障或子程序重新啟動測試。
這是一項確定性的傳輸遺失測試，而非 TCP 故障或子程序重新啟動測試。

正式環境中的復原迴圈應回報斷線，採用有上限且帶隨機抖動的
退避策略，並遵從取消要求。不要在未提示下重試驗證或授權失敗。
重用共用快取前，請重新驗證授權內容；
； [快取分區](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
在重新連線後仍然適用。

> [!TIP]
> 請在 <em>新串流</em> 獲得確認後，而非之前，重新擷取資料。否則，在重新擷取與確認之間發生的變更
> 便會被錯過。

## 了解伺服器

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) 使用低階 `Server` ，讓它可以
保留對監聽處理程序的參照：

- `InMemorySubscriptionBus` 會在同一個程序內傳送事件。 `add_task`
  會在 `ResourceUpdated(uri="board://tasks")` 上發佈事件，並在其後變更
  看板。
- `ListenHandler(bus)` 會提供 `subscriptions/listen`。它會傳送
  確認訊息、按串流篩選事件，並為每個訊息框標記訂閱 ID。
  確認訊息、按串流篩選事件，並為每個訊息框標記訂閱 ID。 `drain_subscriptions` 會呼叫其 `close()` 方法，該方法會
  開始正常關閉所有串流，但不會等候它們完成。
- 看板結果有 `ttlMs: 60000`。
  副本會在到期前被已傳遞的更新事件清除，但遺漏的事件無法清除副本。重新監聽後請重新整理。

`MCPServer` 會為你建立事件匯流排和處理常式。使用
`await ctx.notify_resource_updated(uri)` 或
`await ctx.notify_tools_changed()`。傳入 `subscriptions=False` 以關閉
`subscriptions/listen` 。

看板和事件匯流排都儲存在記憶體中：重新啟動範例子程序會令其
工作遺失。若要在伺服器重新啟動後復原狀態，請使用持久化的應用程式儲存空間；
單靠重新連線並不能令資料持久保存。

記憶體內的事件匯流排只會將事件傳送給連線至同一個程序的用戶端。如果你
在負載平衡器後方執行多個副本，請傳入 `MCPServer` 或
`ListenHandler` 一個 `SubscriptionBus` 以共用發佈－訂閱
服務為後端的事件匯流排，讓每個副本都能收到每個事件。

## 驗證行為

從 [`solution/python`](solution/python/README.md)執行其中的 14 項測試。
`test_subscriptions.py`這些測試使用真實的 SDK 用戶端，並驗證以下內容：

- 確認回覆包含訂閱 ID 和所要求的篩選條件。
- 更新事件會清除快取中的看板，因此下一次讀取會向伺服器發出請求。
- 沒有訂閱時，快取中的看板會一直過時，直至 TTL 到期
  或你重新整理為止。
- 事件只會傳送至篩選條件與之相符的串流。
- 正常關閉會令迴圈結束而不產生錯誤；再次監聽時會取得新的
  ID，而重新擷取會傳回遺漏的變更。
- 傳輸 EOF 會引發 `SubscriptionLost`。新的用戶端和傳輸
  會以新的 ID 重新監聽、重新整理仍在快取中的看板、不會重播遺漏的事件，
  並正常接收後續更新。
- 來自 `import_tasks` 的進度會帶有呼叫的進度權杖，但不會帶有
  訂閱 ID；其變更事件則會在監聽串流上送達。
- 遺失回覆後重試會使用新的 JSON-RPC ID。使用操作鍵時，
  看板只會保留一項工作，線路上也只會傳送一次更新。不使用操作鍵時，
  看板會保留兩項工作，線路上也會傳送兩次更新。
- 追蹤記錄檢查器會拒絕未關聯的更新、帶有訂閱 ID 的進度，以及宣告
  訂閱 ID 的請求； `2025-11-25`.
- `add_task` 會拒絕空白標題，以及少於八個字元的操作鍵；
  ； `import_tasks` 會拒絕空批次。
- 文件所示的用戶端會列印先前展示的輸出，而其記錄的
  stdio 追蹤記錄會通過檢查器。

## 這取代了甚麼

`subscriptions/listen` 取代了 `resources/subscribe`,
`resources/unsubscribe`，以及獨立的 HTTP GET 事件串流。在 HTTP 中，
每個監聽請求都會取得自己的回應串流，而用戶端會透過
關閉串流來取消。在協商使用較舊協定版本的連線上，
Python SDK 會引發 `ListenNotSupportedError` ，並指示你使用較舊的
`subscribe_resource()` API。請參閱
[2026-07-28 變更日誌](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
以及 [2026-07-28 的變更內容](../../01-CoreConcepts/mcp-2026-07-28.md).

## 來源沿革

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`，以及
  `src/mcp/server/mcpserver/context.py`.
- 傳輸中斷測試樣本使用
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [訂閱規範](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
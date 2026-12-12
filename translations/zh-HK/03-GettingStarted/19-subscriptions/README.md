# 訂閱及變更事件

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習如何接收變更通知，而非不斷輪詢。用戶端會開啟一條
`subscriptions/listen` 串流，說明關注哪些變更，並只在伺服器報告變更時重新擷取
資料。你亦會學習串流結束時該怎樣做，因為你錯過的事件不會重新傳送。
串流結束後，因為你錯過的事件不會重新傳送。

可以把訂閱想像成送貨通知。你不會一直查看門口，而是等候訊息，
然後去取包裹。如果手機關了，你會在重新開機後查看一次門口。
重新開機後查看一次門口。

## 學習目標

- 開啟一條 `subscriptions/listen` 串流並設定通知篩選條件。
- 檢查已確認的篩選條件和訂閱 ID。
- 在收到 `ResourceUpdated` 事件時重新擷取資源，並了解為何
  SDK 會先移除快取副本。
- 分辨正常關閉和串流中斷。
- 重新監聽，並在任何串流結束後重新擷取資料。
- 根據已記錄的線路追蹤，分辨監聽串流和回報進度的獨立呼叫。
  使用已記錄的線路追蹤。
- 使用應用程式層級的操作鍵重試回覆遺失的寫入，而不會重複套用。
  應用程式層級的操作鍵。

## 先備知識

完成 [用戶端課程](../02-client/README.md) 以及
[無狀態請求](../17-stateless-core/README.md)。
[快取實驗](../../04-PracticalImplementation/caching/README.md) 會說明
`ttlMs` 以及 `cache_mode`，本課程會用到這些內容。

| 語言 | 執行環境 | 固定版本的 SDK | 操作指示 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |

無須雲端資源或模型憑證。本實驗只使用 stdio 傳輸。TypeScript 和 C
版本在此並未實作；# 它們缺席並不代表
SDK 有任何限制。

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

用戶端會使用以下篩選欄位選擇所需事件。所有欄位均為選填；省略某欄
即表示你不會收到該類事件。

| 篩選欄位 | 用戶端收到的事件 |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` 適用於列出的 URI |

《 [訂閱規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
訂明以下規則：

- 伺服器 <strong>不得</strong> 傳送用戶端沒有要求的通知類型。
- 伺服器 <strong>必須</strong> 先傳送 `notifications/subscriptions/acknowledged` 。
  這是伺服器同意遵從的篩選條件子集。用戶端 <strong>應</strong>
  將它與所要求的篩選條件比較。
- 串流上的每則訊息都會帶有
  `io.modelcontextprotocol/subscriptionId` 中的 `_meta`。其值是該
  請求的 JSON-RPC ID。在 stdio 上，用戶端 `subscriptions/listen` 應以它把通知配對至其訂閱。
  <strong>必須</strong> 用它把通知配對至其訂閱。
- 用戶端 <strong>可以</strong> 同時維持多個訂閱。
- 伺服器自行結束訂閱時， <strong>應</strong> 以一個
  `subscriptions/listen` 結果回覆原本的 `complete` 請求。這樣便是正常
  關閉。
- 在 stdio 上，重新連線後，用戶端 <strong>必須</strong> 再次傳送
  `subscriptions/listen` 。伺服器不會保留任何訂閱狀態。

## 執行實驗

按照 [Python 解決方案 README](solution/python/README.md)操作。用戶端
會將伺服器作為子程序啟動，然後：

1. 讀取空白棋盤。
2. 監聽 `board://tasks`.
3. 新增一項工作，等待事件，然後再次讀取棋盤。
4. 呼叫 `import_tasks` 並傳入進度回呼，同時保持監聽串流
   開啟。進度會隨呼叫傳來；監聽串流則會收到一個變更事件。
   監聽串流則會收到一個變更事件。
5. 呼叫 `drain_subscriptions`，令伺服器正常關閉每條
   開啟中的串流，就像部署期間可能發生的情況。
6. 在沒有人監聽時新增另一項工作。
7. 再次監聽，然後讀取棋盤兩次：一次從快取讀取，另一次
   使用 `cache_mode="refresh"`.

預期輸出（已收窄空白字元）。棋盤的 `revision` 是其工作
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

| 輸出 | 所顯示的內容 |
| --- | --- |
| `honored` | 伺服器同意採用完整篩選條件。請與你的請求比較。 |
| `board_after_event` | 棋盤的 `ttlMs` 為 60 秒，但讀取仍取得了最新資料。SDK 在把事件交給你之前，先移除了快取中的棋盤。 |
| `import_progress` | `[done, total]` 來自 `notifications/progress`的配對項目。它們屬於 `import_tasks` 呼叫，而非訂閱。 |
| `import_event` | 批次在監聽串流上產生了一個變更事件。 |
| `first_stream_end` | 迴圈結束時沒有錯誤，因此伺服器是刻意關閉串流。 |
| `cached_board_revision` | 沒有人監聽時新增了第四項工作。沒有事件傳來，因此快取仍保存版本 3。 |
| `refetched_board` | 重新監聽後重新擷取資料，便會取得你錯過的變更。 |

## 分辨監聽串流和呼叫串流

訂閱和回報進度的呼叫是兩個獨立請求，而且各自
都有自己的訊息。不要混淆兩者：

| 你想知道的內容 | 使用以下方式提出請求 | 訊息包含 |
| --- | --- | --- |
| 「棋盤有變更時通知我」 | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`，與監聽請求的 ID 相同 |
| 「告訴我這個請求的進度」 | 任何帶有 `_meta.progressToken` | `params.progressToken`的請求，其值與該請求傳送的 token 相同 |

記錄實際流量即可看清楚。 `--record` 會在
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)後方啟動伺服器；這是一個 stdio proxy，會
每則訊息寫入一個 JSON 物件：

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

以下節錄自一次已記錄的執行，顯示兩條串流如何在同一條
stdio 連線上交錯傳送，並將每則訊息收窄為一行：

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

如果追蹤中除了 `server/discover` 以外的請求缺少
協定版本 `2026-07-28`、確認訊息沒有訂閱 ID、
更新未與監聽請求關聯、回報進度的
呼叫重用了監聽 ID、進度訊息帶有訂閱 ID，或
呼叫未傳回結果，檢查程式便會判定追蹤失敗。完整追蹤的最後一行通常是針對尚未關閉的
請求 `listen-2` 傳回錯誤 `-32000 Connection closed`：用戶端關閉連線前，
沒有先結束該監聽。

記錄器適用於任何語言。將它放在用戶端啟動的伺服器命令前面：
：

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## 重試回覆遺失的寫入而不重複操作

2026-07-28 版傳輸不會恢復遺失的回覆。回覆沒有傳回時，用戶端
只能再次傳送請求，而重試會成為一個 **新的
請求，並使用新的 JSON-RPC ID**. 協定無法告訴用戶端
第一次嘗試是否已執行。讀取操作不受影響；寫入操作則可能
把變更套用兩次。

`add_task` 接受選填的 `operation_key` ，長度介乎 8 至 128 個字元。
用戶端會為每項計劃執行的變更建立一個鍵，並在
該變更的每次重試中傳送相同的鍵。伺服器會記錄每個鍵的結果。重複請求會傳回
相同結果 `Already applied: <original message>` ，而且不會再次寫入或
發布。

測試會模擬回覆遺失：記錄轉送器會丟棄第一個
`add_task` 回覆，因此用戶端在一秒後逾時，並收到
`MCPError(-32001, "Request 'tools/call' timed out")`；SDK 隨後會傳送
`notifications/cancelled`。寫入操作其實已經完成。然後用戶端重試：

| 重試 | 之後的棋盤狀態 | 線路上的更新 | 重試的回覆 |
| --- | --- | --- | --- |
| 使用 `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| 不使用鍵 | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK 會合併尚未讀取的相同事件，因此監聽串流在
> 兩次執行中都只傳出一個事件， <strong>雖然</strong> 在沒有使用鍵時，伺服器傳送了兩個事件
> 。請把事件視為重新擷取資料的提示，而非變更記錄。請以資料或線路上的訊息計算變更次數，而非以傳出的事件計算。
> 請以資料或線路上的訊息計算變更次數，而非以傳出的事件計算。

以下是工程實踐，而非協定規則：

- 使用相同的鍵重試逾時和連線中斷。不要在未提示的情況下
  重試驗證或授權失敗。工具結果若為
  `isError: true` ，代表呼叫已執行；不要盲目重試。
- 取消是一項請求，並非保證。伺服器可能會在收到
  之前完成寫入。 `notifications/cancelled`.
- 這個棋盤只有一位使用者，因此其鍵適用於整個棋盤。實際服務會按呼叫者和工具
  限定鍵的範圍，並在保留期限後讓鍵過期，且會在與寫入相同的交易中
  儲存每個鍵。

## 處理串流結束的各種情況

事件不會重新傳送，因此每種結束情況都需要相同的復原方式：重新
監聽，然後重新擷取所有依賴的資料，並略過快取副本。不同之處只在於
你如何得知串流已結束。

| 結束方式 | Python SDK 的行為 | 你要做的事 |
| --- | --- | --- |
| 正常關閉：伺服器傳送一個 `complete` 結果 | 迴圈 `async for` 正常結束 | 準備好後重新監聽，然後重新擷取資料 |
| 串流中斷：連線失敗，沒有傳回結果 | 迴圈會引發錯誤 `SubscriptionLost` | 如有需要便重新連線，再次監聽，然後重新擷取資料 |
| 你的程式碼離開 `async with` 區塊 | SDK 會取消 `subscriptions/listen` 請求 | 除非你仍需要事件，否則毋須處理 |
| 未讀事件超過 1,024 個 | SDK 會以遺失狀態結束串流並引發錯誤 `SubscriptionLost` | 盡快讀取事件；再次監聽並重新擷取資料 |

不要在用戶端斷線時反覆呼叫 `listen()` 。
[連線中斷測試](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) 示範
復原步驟：

1. 觀察 `SubscriptionLost` 當伺服器的傳輸輸出在沒有
   最後一個 `subscriptions/listen` 結果的情況下關閉。
2. 離開舊的訂閱和用戶端內容區域，讓相關工作得以清理。
3. 開啟新的 <strong>傳輸和用戶端</strong>. 共用回應快取仍可能包含
   看似最新但其實過時的棋盤；重新連線不會令資料自動更新。
4. 再次傳送 `subscriptions/listen` 並檢查新的確認訊息和篩選條件。
5. 使用 `cache_mode="refresh"` 讀取棋盤，以便調和錯過的變更。
6. 照常處理後續事件。SDK 會在交出每個事件前移除相符的快取項目，因此這些讀取不需要
   額外指定。 `refresh`.

測試會在替換連線時將棋盤保留在記憶體中。它會關閉
SDK 的記憶體串流傳輸以產生 EOF，而不是注入
`SubscriptionLost` 或在第一條串流上呼叫正常排空工具。
接著，測試會在斷線期間作出變更，證明錯過的事件不會重新傳送，
並在復原後收到新的更新。這是一項確定性的
傳輸中斷測試，並非 TCP 故障或子程序重新啟動測試。

正式環境的復原迴圈應回報斷線、採用有上限且加入隨機抖動的
退避機制，並遵從取消要求。不要在未提示的情況下重試驗證或授權
失敗。重用共用快取前，請重新驗證授權環境；
快取分區 [在重新連線後仍然適用。](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
在重新連線後仍然適用。

> [!TIP]
> 重新擷取資料 <em>須在</em> 新串流獲得確認後進行，而非之前。否則，在你重新擷取資料至收到確認之間作出的變更會被錯過。
> 否則，在你重新擷取資料至收到確認之間作出的變更會被錯過。

## 了解伺服器

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) 使用低階 `Server` ，以便
保留對其監聽處理常式的參照：

- `InMemorySubscriptionBus` 會在單一程序內傳送事件。 `add_task`
  會在變更 `ResourceUpdated(uri="board://tasks")` 棋盤後，在其中發布
  事件。
- `ListenHandler(bus)` 會提供 `subscriptions/listen`。它會傳送
  確認訊息、按串流篩選事件，並為每個訊息框加上
  訂閱 ID。 `drain_subscriptions` 會呼叫其 `close()` 方法，該方法會
  開始正常關閉所有串流，但不會等待它們完成。
- 看板結果有 `ttlMs: 60000`。已傳遞的更新事件會在到期前清除用戶端的
  副本，但遺漏的事件無法做到這一點。重新監聽後請重新整理。

`MCPServer` 會為你建立事件匯流排和處理常式。從工具發佈時使用
`await ctx.notify_resource_updated(uri)` 或
`await ctx.notify_tools_changed()`。傳入 `subscriptions=False` 即可將其
`subscriptions/listen` 關閉。

看板和事件匯流排都在記憶體中：重新啟動範例子程序會遺失其
工作。如要在伺服器重新啟動後還原狀態，請使用持久化的應用程式儲存空間；
單靠重新連線並不能令資料持久保存。

記憶體內的事件匯流排只會將事件傳送給連接到同一個程序的用戶端。如果你
在負載平衡器後方執行多個複本，請傳入 `MCPServer` 或
`ListenHandler` 一個 `SubscriptionBus` 以共用發佈訂閱
服務為後端的事件匯流排，讓每個複本都能收到每個事件。

## 驗證行為

在 [`solution/python`](solution/python/README.md)中執行
`test_subscriptions.py`的 14 項測試。它們會使用真正的 SDK 用戶端，並驗證以下內容：

- 確認回應包含訂閱 ID 和所要求的篩選條件。
- 更新事件會清除快取中的看板，因此下一次讀取會向伺服器發出請求。
- 如沒有訂閱，快取中的看板會一直過時，直至 TTL 到期
  或你重新整理為止。
- 事件只會傳送至篩選條件相符的串流。
- 正常關閉會在沒有錯誤的情況下結束迴圈；再次監聽會取得新的
  ID，而重新擷取會傳回遺漏的變更。
- 傳輸 EOF 會引發 `SubscriptionLost`。新的用戶端和傳輸會
  以新的 ID 重新監聽、重新整理仍在快取中的看板、不會收到遺漏事件的重播，
  並正常接收其後的更新。
- 來自 `import_tasks` 的進度會攜帶呼叫的進度權杖，而不會攜帶
  訂閱 ID；其變更事件則會在監聽串流上傳送。
- 回覆遺失後重試會使用新的 JSON-RPC ID。使用操作鍵時，看板會保留一項工作，
  而線路上會傳送一次更新。不使用操作鍵時，
  看板會保留兩項工作，而線路上會傳送兩次更新。
- 追蹤記錄檢查器會拒絕未能關聯的更新、攜帶
  訂閱 ID 的進度，以及宣告 `2025-11-25`.
- `add_task` 會拒絕空白標題和少於八個字元的操作鍵；
  字符； `import_tasks` 會拒絕空批次。
- 文件所述的用戶端會列印前面顯示的輸出，而其記錄下來的
  stdio 追蹤記錄亦會通過檢查器。

## 此方案取代的內容

`subscriptions/listen` 取代了 `resources/subscribe`,
`resources/unsubscribe`以及獨立的 HTTP GET 事件串流。在 HTTP 上，
每個監聽請求都會取得自己的回應串流，而用戶端會透過
關閉該串流來取消請求。在協商使用較舊協定版本的連線上，
Python SDK 會引發 `ListenNotSupportedError` ，並指引你使用較舊的
`subscribe_resource()` API。請參閱
[2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
以及 [2026-07-28 的變更內容](../../01-CoreConcepts/mcp-2026-07-28.md).

## 來源資料

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`和
  `src/mcp/server/mcpserver/context.py`.
- 傳輸中斷測試樣例使用
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [訂閱規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
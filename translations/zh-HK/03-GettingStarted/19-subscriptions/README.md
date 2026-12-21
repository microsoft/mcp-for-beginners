# 訂閱及變更事件

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習如何接收變更通知，而不是不斷輪詢。用戶端會開啟一條
`subscriptions/listen` 資料流，指出關注哪些變更，並只在伺服器報告變更時重新擷取
資料。你亦會學習資料流結束時應如何處理，因為你錯過的事件永遠不會重播。
資料流結束時應如何處理，因為你錯過的事件永遠不會重播。

你可以把訂閱想像成送貨通知。你不會一直查看門口，而是等候通知，然後去取包裹。如果手機關了，你只需在重新開機後查看一次門口。
而是等候通知，然後去取包裹。如果手機關了，你只需在重新開機後查看一次門口。
手機重新開機後查看一次門口。

## 學習目標

- 開啟 `subscriptions/listen` 資料流並設定通知篩選器。
- 檢查已確認的篩選器和訂閱 ID。
- 在收到 `ResourceUpdated` 事件時重新擷取資源，並了解 SDK 為何會先移除快取副本。
  SDK 為何會先移除快取副本。
- 分辨正常關閉和資料流中斷。
- 再次監聽，並在任何資料流結束後重新擷取資料。
- 根據已記錄的線路追蹤，分辨監聽資料流與另一個用來報告進度的獨立呼叫。
  根據已記錄的線路追蹤。
- 使用應用程式層級的操作鍵，重試回覆遺失的寫入而不重複套用。
  應用程式層級的操作鍵。

## 先決條件

完成 [用戶端課程](../02-client/README.md) 及
[無狀態請求](../17-stateless-core/README.md)。
[快取實驗](../../04-PracticalImplementation/caching/README.md) 會說明
`ttlMs` 及 `cache_mode`，本課程會用到這些內容。

| 語言 | 執行環境 | 固定版本的 SDK | 指示 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |

毋須雲端資源或模型憑證。實驗只會使用 stdio
傳輸。這裡尚未實作 TypeScript 和 C# 版本；其
缺少並不代表 SDK 有限制。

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

用戶端會使用這些篩選欄位選擇所需事件。這些欄位全部
都是可選的；省略某欄位代表你不會收到該類事件。

| 篩選欄位 | 用戶端收到的事件 |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` 適用於列出的 URI |

這份 [訂閱規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
訂明以下規則：

- 伺服器 <strong>不得</strong> 傳送用戶端未要求的通知類型。
- 伺服器 <strong>必須</strong> 先傳送 `notifications/subscriptions/acknowledged` 其篩選器是伺服器同意採用的子集。用戶端
  應 **將它與自己要求的內容比較。**
  將它與自己要求的內容比較。
- 資料流上的每則訊息都帶有
  `io.modelcontextprotocol/subscriptionId` ，其值是 `_meta`請求的 JSON-RPC ID。在 stdio 上，用戶端
  請求的 JSON-RPC ID。在 stdio 上，用戶端 `subscriptions/listen` 必須
  <strong>必須</strong> 用它將通知配對至相應的訂閱。
- 用戶端 <strong>可以</strong> 同時保留多個訂閱。
- 伺服器自行結束訂閱時， <strong>應</strong> 以
  `subscriptions/listen` 結果回覆原本的 `complete` 請求。這就是正常的
  關閉。
- 在 stdio 上，重新連線後，用戶端 <strong>必須</strong> 再次傳送
  `subscriptions/listen` 。伺服器不會保留訂閱狀態。

## 執行實驗

按照 [Python 解決方案 README](solution/python/README.md)中的指示。用戶端會
以子程序方式啟動伺服器，然後：

1. 讀取空白棋盤。
2. 監聽 `board://tasks`.
3. 新增工作，等候事件，再次讀取棋盤。
4. 呼叫 `import_tasks` 並使用進度回呼，同時保持監聽資料流
   開啟。呼叫期間會收到進度，而監聽資料流上會收到一個變更事件。
   開啟。呼叫期間會收到進度，而監聽資料流上會收到一個變更事件。
5. 呼叫 `drain_subscriptions`，令伺服器正常關閉所有
   開啟中的資料流，類似部署期間的情況。
6. 在沒有人監聽時新增另一項工作。
7. 再次監聽，然後讀取棋盤兩次：一次從快取讀取，另一次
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

| 輸出 | 顯示內容 |
| --- | --- |
| `honored` | 伺服器同意採用完整篩選器。請將它與你的請求比較。 |
| `board_after_event` | 棋盤的 `ttlMs` 是 60 秒，但讀取仍然取得最新資料。SDK 在把事件交給你之前，先移除了棋盤的快取內容。 |
| `import_progress` | `[done, total]` 來自 `notifications/progress`的配對項目。它們屬於 `import_tasks` 呼叫，而不是訂閱。 |
| `import_event` | 批次處理在監聽資料流上產生了一個變更事件。 |
| `first_stream_end` | 迴圈結束時沒有錯誤，因此是伺服器刻意關閉資料流。 |
| `cached_board_revision` | 沒有人監聽期間新增了第四項工作。沒有事件傳來，因此快取仍保存第 3 版。 |
| `refetched_board` | 再次監聽後重新擷取資料，就會取得錯過的變更。 |

## 分辨監聽資料流和呼叫資料流

訂閱和報告進度的呼叫是兩個獨立請求，而每個請求
都有自己的訊息。不要混淆兩者：

| 你想知道 | 使用以下內容提出請求 | 訊息所帶的內容 |
| --- | --- | --- |
| 「棋盤有變更時通知我」 | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`，等於監聽請求的 ID |
| 「告訴我這個請求的進度」 | 任何帶有 `_meta.progressToken` | `params.progressToken`的請求；其值等於該請求傳送的 token |

記錄實際流量即可看清楚。 `--record` 會在
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)之後啟動伺服器；這是 stdio 代理，會
每則訊息寫入一個 JSON 物件：

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

以下摘錄自一次已記錄的執行，展示兩條資料流如何在同一條
stdio 連線上交錯出現；每則訊息各佔一行：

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

如果追蹤記錄中有任何請求（ `server/discover` 除外）缺少
協定版本 `2026-07-28`，確認訊息沒有訂閱 ID，更新沒有關聯至監聽請求，報告進度的呼叫重用了監聽 ID，進度訊息帶有訂閱 ID，或呼叫從未傳回結果，檢查程式便會判定失敗。完整追蹤記錄的最後一行通常是針對仍然開啟的
請求的錯誤
請求的錯誤
請求的錯誤
請求的錯誤 `listen-2` 請求的錯誤 `-32000 Connection closed`用戶端先關閉連線，
卻沒有先結束該監聽。

記錄工具適用於任何語言。把它放在用戶端啟動的伺服器指令前面：
啟動的伺服器指令前面：

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## 重試回覆遺失的寫入而不重複執行

2026-07-28 版傳輸不會恢復遺失的回覆。回覆一直未到時，用戶端只能再次傳送請求，而重試會成為一個
新的 **新的
新 JSON-RPC ID 的請求**. 協定無法告訴用戶端
第一次嘗試是否已經執行。對讀取而言無傷大雅；對寫入而言，
卻可能重複套用變更。

`add_task` 接受可選的 `operation_key` ，長度為 8 至 128 個字元。
用戶端會為每項打算執行的變更建立一個鍵，並在該變更的
每次重試中傳送同一個鍵。伺服器會記錄每個鍵的執行結果。重複的請求會傳回
並且不會再次寫入或 `Already applied: <original message>` 再次發佈。
再次發佈。

測試會模擬回覆遺失：記錄中繼會丟棄第一個
`add_task` 回覆，因此用戶端會在一秒後逾時，並收到
`MCPError(-32001, "Request 'tools/call' timed out")`；然後 SDK 會傳送
`notifications/cancelled`。寫入其實已經完成。接着用戶端會重試：

| 重試 | 之後的棋盤狀態 | 線路上的更新 | 重試的回覆 |
| --- | --- | --- | --- |
| 有使用 `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| 沒有使用鍵 | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK 會合併尚未讀取的相同事件，因此
> 監聽資料流在兩次執行中都只傳出一個事件， <strong>兩次</strong> 即使伺服器在沒有使用鍵時傳送了兩個事件。請把事件視為重新擷取資料的提示，而不是變更記錄。
> 請從資料或線路上的訊息計算變更次數，切勿根據傳出的事件計算。
> 請從資料或線路上的訊息計算變更次數，切勿根據傳出的事件計算。

以下是工程實務，而非協定規則：

- 使用相同的鍵重試逾時和連線中斷。不要默默重試驗證或授權失敗。工具結果帶有
  代表呼叫已執行；不要盲目重試。
  `isError: true` 代表呼叫已執行；不要盲目重試。
- 取消是一項請求，而非保證。伺服器可能會在收到
  之前完成寫入。 `notifications/cancelled`.
- 這個棋盤只有一位使用者，因此其鍵適用於整個棋盤。實際服務會按呼叫者和工具設定鍵的範圍，在保留期限過後讓鍵到期，並在同一個交易中儲存每個鍵和寫入內容。
  在保留期限過後讓鍵到期，並
  在同一個交易中儲存每個鍵和寫入內容。

## 處理資料流結束的所有情況

事件永遠不會重播，因此無論資料流如何結束，復原方式都相同：再次監聽，然後重新擷取所有依賴的資料，並繞過快取副本。
唯一差別在於你如何得知資料流已結束。
唯一差別在於你如何得知資料流已結束。

| 結束方式 | Python SDK 的處理方式 | 你應做的事 |
| --- | --- | --- |
| 正常關閉：伺服器傳送 `complete` 結果 | 迴圈 `async for` 正常結束 | 準備好後再次監聽，然後重新擷取資料 |
| 資料流中斷：連線失敗且沒有結果 | 迴圈會引發 `SubscriptionLost` | 如有需要便重新連線，再次監聽，然後重新擷取資料 |
| 程式碼離開 `async with` 區塊時 | SDK 會取消 `subscriptions/listen` 請求 | 除非你仍需要事件，否則無須處理 |
| 未讀事件超過 1,024 個 | SDK 會將資料流標記為遺失並引發 `SubscriptionLost` | 盡快讀取事件；再次監聽並重新擷取資料 |

不要在用戶端已中斷連線時反覆呼叫 `listen()` 。
[連線中斷測試](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) 展示
復原流程：

1. 當伺服器的傳輸輸出在沒有 `SubscriptionLost` 最後一個
   結果的情況下關閉時，觀察 `subscriptions/listen` 結果。
2. 離開舊的訂閱和用戶端內容區域，讓相關工作得以清理。
3. 開啟一個 <strong>新的傳輸和用戶端</strong>. 共享的回應快取仍可能包含
   看似最新、實際上已過時的棋盤；重新連線不會令它變成最新。
4. 再次傳送 `subscriptions/listen` ，並檢查新的確認訊息和篩選器。
5. 使用 `cache_mode="refresh"` 讀取棋盤，以同步錯過的變更。
6. 如常處理其後的事件。SDK 會在把事件交給你之前移除相符的快取項目，因此這些讀取不需要
   。 `refresh`.

測試會在更換連線期間將棋盤保留在記憶體中。它會關閉 SDK 的記憶體資料流傳輸以產生 EOF，而不是注入
或在第一條資料流上呼叫正常排空工具。
`SubscriptionLost` 或在第一條資料流上呼叫正常排空工具。
接着，測試會在中斷連線期間作出變更，證明錯過的事件不會重播，並在復原後收到新的更新。這是可確定重現的傳輸中斷測試，而非 TCP 失敗或子程序重新啟動測試。
並在復原後收到新的更新。這是可確定重現的傳輸中斷測試，而非 TCP 失敗或子程序重新啟動測試。
而非 TCP 失敗或子程序重新啟動測試。

正式環境中的復原迴圈應回報中斷，採用有上限並加入隨機抖動的退避策略，並遵從取消要求。不要默默重試驗證或授權失敗。重用共享快取前，請重新驗證授權內容；
採用有上限並加入隨機抖動的退避策略，並遵從取消要求。不要默默重試驗證或授權失敗。重用共享快取前，請重新驗證授權內容；
重用共享快取前，請重新驗證授權內容；
快取 [分區](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
在重新連線後仍然適用。

> [!TIP]
> 在 <em>之後</em> 新資料流獲確認後再重新擷取資料，而非之前。否則，在重新擷取資料和確認訊息之間作出的變更會被錯過。
> 在重新擷取資料和確認訊息之間作出的變更會被錯過。

## 了解伺服器

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) 使用低階 `Server` ，因此可以
保留對其監聽處理程序的參照：

- `InMemorySubscriptionBus` 會在單一程序中傳遞事件。 `add_task`
  會在變更 `ResourceUpdated(uri="board://tasks")` 棋盤
  後於其上發佈事件。
- `ListenHandler(bus)` 會處理 `subscriptions/listen`。它會傳送
  確認訊息、按資料流篩選事件，並為每個訊息框架標記訂閱 ID。
  訂閱 ID。 `drain_subscriptions` 會呼叫其 `close()` 方法，以
  啟動所有資料流的正常關閉，而且不會等候它們完成。
- 看板結果的有效期為 `ttlMs: 60000`。已送達的更新事件會將用戶端的
  副本逐出，讓其在到期前失效，但遺漏的事件無法做到這點。重新聆聽後請重新整理。

`MCPServer` 會為你建立匯流排和處理常式。使用
`await ctx.notify_resource_updated(uri)` 或
`await ctx.notify_tools_changed()`。傳入 `subscriptions=False` 以關閉
`subscriptions/listen` 。

看板和匯流排都在記憶體中：重新啟動範例子程序會令其
工作遺失。若要在伺服器重新啟動後復原狀態，請使用持久化的應用程式儲存空間；
單靠重新連線並不能令資料持久保存。

記憶體內的匯流排只會將事件傳送給連接至同一程序的用戶端。如果你
在負載平衡器後方執行多個複本，請傳入 `MCPServer` 或
`ListenHandler` 一個 `SubscriptionBus` ，並以共用的發佈／訂閱
服務為後端，讓每個複本都能收到所有事件。

## 驗證行為

在 [`solution/python`](solution/python/README.md)中執行
`test_subscriptions.py`的 14 項測試。測試會使用真實的 SDK 用戶端，並驗證以下項目：

- 確認訊息會包含訂閱 ID 和所要求的篩選條件。
- 更新事件會逐出快取的看板，因此下一次讀取會連接伺服器。
- 沒有訂閱時，快取的看板會一直維持過時狀態，直至 TTL 到期
  或你重新整理為止。
- 事件只會傳送至篩選條件符合該事件的串流。
- 正常關閉會令迴圈結束而不產生錯誤；再次聆聽會取得新的
  ID，而重新擷取會傳回遺漏的變更。
- 傳輸 EOF 會引發 `SubscriptionLost`。新的用戶端和傳輸會
  以新的 ID 重新聆聽、重新整理仍在快取中的看板、不會收到遺漏事件的重播，
  並會如常收到後續更新。
- 來自 `import_tasks` 的進度會帶有呼叫的進度權杖，而不會帶有
  訂閱 ID；其變更事件則會在聆聽串流中送達。
- 回覆遺失後重試會使用新的 JSON-RPC ID。使用操作鍵時，
  看板會保留一項工作，而線路上會傳送一次更新。不使用操作鍵時，
  看板會保留兩項工作，而線路上會傳送兩次更新。
- 追蹤記錄檢查器會拒絕未關聯的更新，以及帶有
  訂閱 ID 的進度，亦會拒絕宣告 `2025-11-25`.
- `add_task` 會拒絕空白標題，以及短於八個
  字元的操作鍵； `import_tasks` 則會拒絕空批次。
- 文件所述的用戶端會列印前文所示的輸出，而其記錄下來的
  stdio 追蹤記錄亦能通過檢查器。

## 此方案取代的內容

`subscriptions/listen` 取代了 `resources/subscribe`,
`resources/unsubscribe`，以及獨立的 HTTP GET 事件串流。在 HTTP 上，
每個聆聽請求都會取得自己的回應串流，而用戶端會透過
關閉串流來取消請求。若連線協商使用較早版本的協定，
Python SDK 會引發 `ListenNotSupportedError` ，並指引你使用較舊的
`subscribe_resource()` API。請參閱
[2026-07-28 變更紀錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
以及 [2026-07-28 的變更內容](../../01-CoreConcepts/mcp-2026-07-28.md).

## 來源溯源

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`和
  `src/mcp/server/mcpserver/context.py`.
- 傳輸中斷測試案例使用
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Subscriptions 規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
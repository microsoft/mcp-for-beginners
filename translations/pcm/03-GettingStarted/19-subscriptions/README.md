# Subscription and change event dem

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn how to hear about changes instead of dey poll for dem. Client go open one
`subscriptions/listen` stream, talk which changes e care about, and fetch
data again only when server report say change don happen. You go learn wetin to do when di
stream end too, because dem no dey replay events wey you miss.

Think of subscription like notification say dem don deliver something. You no dey keep checking
your doorstep. You wait for di message, then go collect di parcel. If your
phone dey off, check di doorstep once e don come back on.

## Wetin you go learn

- Open one `subscriptions/listen` stream wey get notification filter.
- Check di filter wey dem acknowledge and di subscription ID.
- Fetch resource again when `ResourceUpdated` event reach, and understand why
  SDK dey remove di cached copy first.
- Know di difference between normal close and stream wey cut off.
- Listen again and fetch again after any stream end.
- Know di difference between di listen stream and separate call wey dey report progress,
  using recorded wire trace.
- Retry write wey reply lost without applying am two times, using
  operation key for application level.

## Wetin you need before you start

Complete [di client lesson](../02-client/README.md) and
[stateless requests](../17-stateless-core/README.md). Di
[caching lab](../../04-PracticalImplementation/caching/README.md) explain
`ttlMs` and `cache_mode`, wey dis lesson dey use.

| Language | Runtime | SDK wey version don lock | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |

You no need cloud resources or model credentials. Di lab dey use only di stdio
transport. Dem never implement TypeScript and C# versions for here; dem no dey here no mean say SDK get limitation.
Their absence no show say SDK get limitation.

## How subscription dey work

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

Client dey choose di events wey e want with dis filter fields. All of dem
optional; if you leave one out, you no go receive dat event.

| Filter field | Event wey client go receive |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` for di URIs wey dem list |

Di [subscriptions specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
set dis rules:

- Server **no fit** send notification type wey client no request.
- Server **must** send `notifications/subscriptions/acknowledged` first.
  Na di subset wey server agree to honor be its filter. Client **suppose**
  compare am with wetin e request.
- Every message for di stream get
  `io.modelcontextprotocol/subscriptionId` inside `_meta`. Na di value be di
  JSON-RPC ID of di `subscriptions/listen` request. For stdio, clients
  **must** use am match notifications with their subscription.
- Client **fit** get plenty subscriptions at once.
- Server wey end subscription by itself **suppose** answer di original
  `subscriptions/listen` request with one `complete` result. Na normal
  close be dat.
- For stdio, after reconnect, client **must** send
  `subscriptions/listen` again. Server no dey keep subscription state.

## Run di lab

Follow di [Python solution README](solution/python/README.md). Di client
go start server as subprocess, then:

1. Read di board wey empty.
2. Listen for updates to `board://tasks`.
3. Add one task, wait for event, then read di board again.
4. Call `import_tasks` with progress callback while di listen stream still dey
   open. Progress go reach together with di call; one change event go reach for di
   listen stream.
5. Call `drain_subscriptions`, wey go make server close every
   open stream normally, as e fit do during deployment.
6. Add another task while nobody dey listen.
7. Listen again, then read di board two times: once from cache and once
   with `cache_mode="refresh"`.

Expected output, with spaces reduced. Di `revision` of one board na its task
count:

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

| Output | Wetin e show |
| --- | --- |
| `honored` | Server agree to di full filter. Compare am with wetin you request. |
| `board_after_event` | Di board `ttlMs` na 60 seconds, but di read still return fresh data. SDK remove di cached board before e give you di event. |
| `import_progress` | `[done, total]` pairs from `notifications/progress`. Dem belong to di `import_tasks` call, no be to subscription. |
| `import_event` | Di batch produce one change event for di listen stream. |
| `first_stream_end` | Di loop end without error, so na server close di stream on purpose. |
| `cached_board_revision` | Dem add di fourth task while nobody dey listen. No event reach, so cache still get revision 3. |
| `refetched_board` | If you fetch again after you listen again, you go get di change wey you miss. |

## Know di difference between listen stream and call stream

Subscription and call wey dey report progress na separate requests, and each
get its own messages. No mix dem up:

| Wetin you wan know | Ask with | Messages get |
| --- | --- | --- |
| "Tell me when di board change" | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, wey equal di listen request ID |
| "Tell me how dis request dey go" | Any request wey get `_meta.progressToken` | `params.progressToken`, wey equal di token wey dat request send |

Record di real traffic make you see am. `--record` run server behind
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), one stdio proxy wey
dey write one JSON object for each message:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Dis excerpt from recorded run show di two streams mix together for one
stdio connection, shortened to one line for each message:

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

Di checker go fail di trace if any request wey no be `server/discover` no get
protocol version `2026-07-28`, if acknowledgment no get subscription ID, if
update no match di listen request, if di progress-reporting
call use di listen ID again, if progress get subscription ID, or if di
call no return result. Di last line for full trace plenty times na error
for di open `listen-2` request, `-32000 Connection closed`: client close
di connection without ending dat listen first.

Di recorder dey work with any language. Put am in front of di server command
wey your client dey launch:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Retry write wey reply lost without doing am two times

Di 2026-07-28 transports no dey resume response wey dem lose. If reply no
reach, client fit only send di request again, and retry na **new
request with new JSON-RPC ID**. Protocol no fit tell client whether
di first attempt don already run. For read, no wahala. For write, e fit
apply di change two times.

`add_task` accept optional `operation_key` wey get between 8 and 128 characters. Di
client dey create one key for each change wey e plan to make, then send di same key for
every retry of dat change. Server dey record wetin happen for each key. If na
repeat, e go return `Already applied: <original message>` and e no go write or
publish again.

Di tests dey act like reply loss: recording relay drop di first
`add_task` response, so client timeout after one second with
`MCPError(-32001, "Request 'tools/call' timed out")`, and SDK send
`notifications/cancelled`. Di write don already happen. Client come retry:

| Retry | Board after | Updates for wire | Retry reply |
| --- | --- | --- | --- |
| With `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Without key | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK dey join identical events wey you never read, so di
> listen stream return one event for **both** runs, even though server send two
> without key. Treat event like hint to fetch again, no be change log.
> Count changes from di data or from wire, never from events wey stream return.

Dis na engineering practices, no be protocol rules:

- Retry timeouts and connections wey cut off with di same key. No dey silently
  retry authentication or authorization failures. Tool result wey get
  `isError: true` mean say di call don run; no retry am just like dat.
- Cancellation na request, e no be guarantee. Server fit finish di write
  before e see `notifications/cancelled`.
- Dis board get one user, so its keys apply to di whole board. Real service dey scope
  keys to di caller and tool, expire dem after one retention window, and
  store each key for di same transaction as di write.

## Handle all di ways wey stream fit end

Dem no dey replay events, so any kind of ending need di same recovery: listen
again, then fetch anything wey you depend on, no use cached copy. Di
only difference na how you know say stream don end.

| How e end | Wetin Python SDK dey do | Wetin you go do |
| --- | --- | --- |
| Normal close: server send one `complete` result | Di `async for` loop end normally | Listen again when you ready, then fetch again |
| Stream cut off: connection fail without result | Di loop go raise `SubscriptionLost` | Reconnect if you need am, listen again, then fetch again |
| Your code comot from di `async with` block | SDK cancel di `subscriptions/listen` request | Nothing, unless you still need events |
| More than 1,024 unread events | SDK end di stream as lost and raise `SubscriptionLost` | Read events quickly; listen again and fetch again |

No dey call `listen()` again and again on client wey disconnect. Di
[dropped-connection test](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) show
di recovery steps:

1. Notice `SubscriptionLost` when server transport output close without
   final `subscriptions/listen` result.
2. Comot from di old subscription and client contexts make their tasks fit clean up.
3. Open **new transport and client**. Shared response cache fit still get board wey look fresh but don old; reconnecting no make am current.
   Board wey look fresh fit don old, and reconnecting no make am current.
4. Send `subscriptions/listen` again and check di new acknowledgment and filter.
5. Read di board with `cache_mode="refresh"` to make missed changes balance.
6. Handle later events as usual. SDK dey remove di matching entry before
   e give you each event, so those reads no need `refresh`.

Di test keep di board for memory while e change di connection. E close
SDK memory-stream transport to create EOF, instead of injecting
`SubscriptionLost` or calling di graceful-drain tool for di first stream.
Then e make one change while connection no dey, prove say dem no replay any missed event,
and receive new update after recovery. Na deterministic
transport-loss test, no be TCP-failure or subprocess-restart test.

Production recovery loop suppose report di disconnection, use limited
backoff with jitter, and respect cancellation. No dey silently retry authentication
or authorization failures. Check di authorization context again before you reuse
shared cache; [cache partitioning](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
still dey apply after reconnect.

> [!TIP]
> Fetch again *after* dem acknowledge di new stream, no be before. Otherwise, change wey happen
> between when you fetch again and when dem acknowledge am go get missed.

## Understand di server

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) use di low-level `Server` make e fit
keep reference to its listen handler:

- `InMemorySubscriptionBus` carry events inside one process. `add_task`
  publish `ResourceUpdated(uri="board://tasks")` on am after e change di
  board.
- `ListenHandler(bus)` serve `subscriptions/listen`. E send di
  acknowledgment, filter events for each stream, and tag each frame with di
  subscription ID. `drain_subscriptions` call its `close()` method, wey
  start normal close for every stream and no wait for dem to finish.
- Di board result get `ttlMs: 60000`. Update event wey don deliver go comot di client own
  copy before e expire, but event wey e miss no fit do am. Refresh am after you listen again.

`MCPServer` go create bus and handler for you. Publish from one tool wit
`await ctx.notify_resource_updated(uri)` or
`await ctx.notify_tools_changed()`. Pass `subscriptions=False` make e turn
`subscriptions/listen` off.

Di board and bus dey memory: if you restart di example subprocess, e go lose im
tasks. Use application storage wey dey persist if you need recover state after
server restart; reconnect alone no go make data last.

Bus wey dey memory only reach clients wey connect to di same process. If you
run plenty replicas behind load balancer, pass `MCPServer` or
`ListenHandler` one `SubscriptionBus` wey dey use shared publish-subscribe
service so every replica go see every event.

## Check how e dey work

From [`solution/python`](solution/python/README.md), run di 14 tests inside
`test_subscriptions.py`. Dem use real SDK clients and check say:

- Di acknowledgment get subscription ID and di filter wey you request.
- Update event dey remove di cached board, so di next read go reach di server.
- If subscription no dey, di cached board go stay stale until im TTL expire
  or you refresh am.
- Event go reach only streams wey dia filter match am.
- If you close am well, di loop go end without error; if you listen again, e go get new
  ID, and if you fetch again, e go return di change wey you miss.
- If transport EOF happen, e go raise `SubscriptionLost`. New client and transport go
  listen again wit fresh ID, refresh di board wey still dey cached, no replay go come for events wey dem miss
  and e go receive new updates normally.
- Progress from `import_tasks` get di call progress token and no
  subscription ID, while im change event dey come through di listen stream.
- If you retry after reply loss, e go use new JSON-RPC ID. If operation key dey, di
  board go get one task and di wire go carry one update. If key no dey, di
  board go get two tasks and di wire go carry two updates.
- Di trace checker dey reject update wey no connect to any call, progress wey get
  subscription ID, and request wey declare `2025-11-25`.
- `add_task` go reject title wey blank and operation key wey shorter dan eight
  characters; `import_tasks` go reject batch wey empty.
- Di documented client go print di output wey dem show earlier, and im recorded
  stdio trace go pass di checker.

## Wetin dis one dey replace

`subscriptions/listen` dey replace `resources/subscribe`,
`resources/unsubscribe`, and di standalone HTTP GET event stream. For HTTP,
each listen request get im own response stream, and client dey cancel am by
closing am. For connection wey negotiate earlier protocol version, di
Python SDK go raise `ListenNotSupportedError` and direct you to di old
`subscribe_resource()` API. See di
[changelog for 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
and [wetin change for 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Source provenance

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, and
  `src/mcp/server/mcpserver/context.py`.
- Di transport-loss fixture dey use
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Subscriptions specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Go back to di [module learning path](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
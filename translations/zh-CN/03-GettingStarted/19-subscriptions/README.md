# 订阅与变更事件

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

学习如何获知变更，而不是轮询。客户端打开一个
`subscriptions/listen` 流，声明自己关心哪些变更，并仅在服务器报告变更时重新获取
数据。你还将学习在
流结束时该怎么做，因为错过的事件永远不会重放。

可以把订阅想象成送货通知。你不会一直查看
家门口，而是等消息，然后去取包裹。如果
手机关机了，开机后再查看一次家门口。

## 学习目标

- 打开一个 `subscriptions/listen` 带有通知筛选条件的流。
- 检查已确认的筛选条件和订阅 ID。
- 在收到 `ResourceUpdated` 事件时重新获取资源，并了解为什么
  SDK 会先清除缓存副本。
- 区分正常关闭和流意外中断。
- 再次监听，并在流结束后重新获取数据。
- 根据记录的线路跟踪，区分监听流和用于报告进度的单独调用，
  并借助记录的线路跟踪进行判断。
- 使用应用层操作键重试回复丢失的写入，而不会重复应用更改。
  应用层操作键。

## 先决条件

完成 [客户端课程](../02-client/README.md) 以及
[无状态请求](../17-stateless-core/README.md)。
[缓存实验](../../04-PracticalImplementation/caching/README.md) 介绍了
`ttlMs` 和 `cache_mode`，本课程会用到这些内容。

| 语言 | 运行时 | 固定版本的 SDK | 说明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解决方案](solution/python/README.md) |

无需云资源或模型凭据。实验仅使用 stdio
传输。此处尚未实现 TypeScript 和 C# 版本；它们的
缺失并不意味着 SDK 有所限制。

## 订阅的工作方式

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

客户端使用这些筛选字段选择所需事件。它们都是
可选的；省略某一项意味着你不会收到对应事件。

| 筛选字段 | 客户端收到的事件 |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` 针对列出的 URI |

该 [订阅规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
规定了以下规则：

- 服务器 <strong>不得</strong> 发送客户端未请求的通知类型。
- 服务器 <strong>必须</strong> 先发送 `notifications/subscriptions/acknowledged` 确认。
  其筛选条件是服务器同意遵循的子集。客户端 <strong>应</strong>
  将其与自己请求的内容进行比较。
- 流上的每条消息都包含
  `io.modelcontextprotocol/subscriptionId` 其中 `_meta`的值是该
  请求的 JSON-RPC ID。使用 stdio 时，客户端 `subscriptions/listen` 必须使用它将通知与其订阅相匹配。
  <strong>必须</strong> 用它将通知与其订阅相匹配。
- 客户端 <strong>可以</strong> 同时持有多个订阅。
- 主动结束订阅的服务器 <strong>应</strong> 通过一个
  `subscriptions/listen` 结果响应原始 `complete` 请求。这属于正常
  关闭。
- 在 stdio 上重新连接后，客户端 <strong>必须</strong> 再次发送
  `subscriptions/listen` 。服务器不会保留订阅状态。

## 运行实验

按照 [Python 解决方案 README](solution/python/README.md)中的说明操作。客户端
会将服务器作为子进程启动，然后：

1. 读取空白任务板。
2. 监听 `board://tasks`.
3. 任务板更新。添加一个任务，等待事件，然后再次读取任务板。
4. 调用 `import_tasks` 时使用进度回调，同时保持监听流
   打开。进度随调用一起到达；一个变更事件则到达
   监听流。
5. 调用 `drain_subscriptions`，使服务器正常关闭每个
   打开的流，就像部署期间可能发生的那样。
6. 在无人监听时再添加一个任务。
7. 再次监听，然后读取任务板两次：一次从缓存读取，一次
   使用 `cache_mode="refresh"`.

预期输出（已压缩空白字符）。任务板的 `revision` 是其任务
数量：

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

| 输出 | 说明 |
| --- | --- |
| `honored` | 服务器接受了完整的筛选条件。将其与你的请求进行比较。 |
| `board_after_event` | 任务板的 `ttlMs` 为 60 秒，但读取仍返回了最新数据。SDK 在将事件交给你之前清除了任务板缓存。 |
| `import_progress` | `[done, total]` 来自 `notifications/progress`的配对值。它们属于 `import_tasks` 调用，而不是订阅。 |
| `import_event` | 这批操作在监听流上产生了一个变更事件。 |
| `first_stream_end` | 循环正常结束，没有错误，因此服务器是有意关闭该流的。 |
| `cached_board_revision` | 无人监听时添加了第四个任务。没有事件到达，因此缓存仍保存着版本 3。 |
| `refetched_board` | 再次监听后重新获取数据，就能得到错过的变更。 |

## 区分监听流与调用流

订阅和报告进度的调用是两个独立请求，各自
都有自己的消息。不要混淆它们：

| 你想了解什么 | 使用什么请求 | 消息携带什么 |
| --- | --- | --- |
| “任务板变更时告诉我” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`，其值等于监听请求的 ID |
| “告诉我此请求的进度” | 任何带有 `_meta.progressToken` | `params.progressToken`的请求，其值等于该请求发送的令牌 |

记录实际通信流来查看这些内容。 `--record` 会在
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)后面启动服务器；这是一个 stdio 代理，会
为每条消息写入一个 JSON 对象：

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

这段摘自一次记录运行的内容展示了两个流如何在同一个
stdio 连接上交错传输，每条消息压缩为一行：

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

如果除 `server/discover` 之外的请求缺少
协议版本 `2026-07-28`，或者确认消息没有订阅 ID，检查器就会判定跟踪失败；如果
更新未关联到监听请求、报告进度的调用复用了监听 ID、进度携带订阅 ID，或者
调用始终没有返回结果，也会判定失败。完整跟踪的最后一行通常是针对仍打开的
请求的错误
，原因是客户端在结束监听之前就 `listen-2` 关闭了连接。 `-32000 Connection closed`连接
。

此记录器适用于任何语言。将它置于客户端启动的服务器命令
之前：

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## 重试丢失的写入而不重复执行

2026-07-28 版传输不支持恢复丢失的响应。回复始终未
到达时，客户端只能再次发送请求，而重试会成为一个 **新的
请求，并使用新的 JSON-RPC ID。**. 协议无法告知客户端
第一次尝试是否已经执行。对于读取操作，这没有影响；但对于写入操作，可能会
将更改应用两次。

`add_task` 接受一个可选的 `operation_key` 参数，长度为 8 到 128 个字符。
客户端为每项计划执行的更改创建一个键，并在该更改的
每次重试中发送相同的键。服务器会记录每个键对应的结果。重复请求会返回
该结果， `Already applied: <original message>` 且不会再次写入或
发布。

测试会模拟回复丢失：记录中继会丢弃第一个
`add_task` 响应，因此客户端在一秒后超时并收到
`MCPError(-32001, "Request 'tools/call' timed out")`，然后 SDK 会发送
`notifications/cancelled`。写入其实已经完成。随后客户端进行重试：

| 重试 | 之后的任务板 | 线路上的更新 | 重试的回复 |
| --- | --- | --- | --- |
| 使用键 `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| 不使用键 | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK 会合并尚未读取的相同事件，因此
> 监听流在 <strong>两次</strong> 运行中都只产生一个事件，尽管服务器在未使用键时发送了两个事件。
> 将事件视为重新获取数据的提示，而不是变更日志。
> 应根据数据或线路上的消息来统计变更，绝不要根据产生的事件来统计。

以下是工程实践，而不是协议规则：

- 使用相同的键重试超时和连接中断。不要静默
  重试身份验证或授权失败。工具结果若为
  `isError: true` ，表示调用已执行；不要盲目重试。
- 取消是一项请求，并非保证。服务器可能会在收到
  之前完成写入。 `notifications/cancelled`.
- 此任务板只有一个用户，因此它的键是全局适用于整个任务板的。实际服务应将键的作用域限定到调用者和工具，在保留期限过后使其失效，并
  将每个键与写入保存在同一个事务中。
  将每个键与写入保存在同一个事务中。

## 处理流结束的所有情况

事件永远不会重放，因此无论流如何结束，都要进行相同的恢复操作：重新
监听，然后绕过缓存副本，重新获取所有依赖的数据。
区别仅在于你如何得知流已结束。

| 结束方式 | Python SDK 的行为 | 你的操作 |
| --- | --- | --- |
| 正常关闭：服务器发送一个 `complete` 结果 | 后， `async for` 循环正常结束 | 准备好后再次监听，然后重新获取数据 |
| 流意外中断：连接失败且没有结果 | 循环抛出异常 `SubscriptionLost` | 如有需要则重新连接，然后再次监听并重新获取数据 |
| 你的代码退出了 `async with` 代码块 | SDK 会取消该 `subscriptions/listen` 请求 | 如果仍需要事件，则采取相应操作；否则无需操作 |
| 未读事件超过 1,024 个 | SDK 会将流判定为丢失并抛出异常 `SubscriptionLost` | 及时读取事件；再次监听并重新获取数据 |

不要在已断开连接的客户端上反复调用 `listen()` 。
[连接中断测试](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) 展示了
恢复顺序：

1. 在服务器的传输输出关闭且没有 `SubscriptionLost` 最终
   结果时，观察到 `subscriptions/listen` 这一情况。
2. 退出旧的订阅和客户端上下文，以便清理其中的任务。
3. 打开一个 <strong>新的传输和客户端</strong>. 共享响应缓存中仍可能包含
   看起来是最新、实际却过时的任务板；重新连接不会让它自动变为最新。
4. 再次发送 `subscriptions/listen` ，并检查新的确认消息和筛选条件。
5. 使用 `cache_mode="refresh"` 读取任务板，以协调错过的变更。
6. 正常处理后续事件。SDK 会在将每个事件交给你之前清除匹配的缓存条目，因此这些读取操作无需
   额外操作。 `refresh`.

测试在替换连接时将任务板保留在内存中。它关闭
SDK 内存流传输以产生 EOF，而不是注入
`SubscriptionLost` 错误，或在第一个流上调用正常排空工具。
随后它会在断开连接期间进行更改，证明错过的事件不会重放，
并在恢复后收到新更新。这是一项确定性的传输丢失
测试，而不是 TCP 故障或子进程重启测试。

生产环境中的恢复循环应报告断开连接，采用有上限的退避并加入抖动，
同时遵循取消请求。不要静默重试身份验证或
授权失败。重新使用共享缓存前，应重新验证授权上下文；
缓存 [分区](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
在重新连接后仍然适用。

> [!TIP]
> 在 <em>新的流获得确认</em> 后再重新获取数据，不要提前操作。否则，在重新获取数据与收到确认之间发生的更改可能会被错过。
> 在重新获取数据与收到确认之间发生的更改可能会被错过。

## 了解服务器

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) 使用底层的 `Server` ，这样就能
保留对其监听处理程序的引用：

- `InMemorySubscriptionBus` 在单个进程内承载事件。 `add_task`
  在任务板更改后，通过它发布 `ResourceUpdated(uri="board://tasks")` 事件。
  任务板。
- `ListenHandler(bus)` 处理 `subscriptions/listen`请求。它会发送
  确认消息，按流筛选事件，并为每个帧标记订阅 ID。
  订阅 ID。 `drain_subscriptions` 调用它的 `close()` 方法，该方法
  会开始正常关闭所有流，但不会等待它们完成。
- 看板结果包含 `ttlMs: 60000`。已送达的更新事件会在过期前逐出客户端的
  副本，但遗漏的事件无法做到这一点。重新监听后刷新。

`MCPServer` 会为你创建总线和处理程序。使用以下内容从工具发布：
`await ctx.notify_resource_updated(uri)` 或
`await ctx.notify_tools_changed()`。传入 `subscriptions=False` 以关闭
`subscriptions/listen` 。

看板和总线都驻留在内存中：重启示例子进程会丢失其
任务。如果需要在
服务器重启后恢复状态，请使用持久化的应用程序存储；仅重新连接并不会使数据持久化。

内存总线只能触达连接到同一进程的客户端。如果你
在负载均衡器后运行多个副本，请传入 `MCPServer` 或
`ListenHandler` 一个 `SubscriptionBus` 由共享发布订阅
服务提供支持的总线，以便每个副本都能看到每个事件。

## 验证行为

从 [`solution/python`](solution/python/README.md)开始，运行其中的 14 项测试，文件为
`test_subscriptions.py`。它们使用真实 SDK 客户端，并验证以下内容：

- 确认消息携带订阅 ID 和请求的筛选条件。
- 更新事件会逐出缓存的看板，因此下一次读取会访问服务器。
- 没有订阅时，缓存的看板会保持过期状态，直到其 TTL 过期
  或你刷新它。
- 事件只会到达筛选条件与其匹配的流。
- 正常关闭会无错误地结束循环；第二次监听会获得新的
  ID，重新获取会返回遗漏的更改。
- 传输 EOF 会引发 `SubscriptionLost`。新客户端和传输
  会使用新的 ID 重新监听、刷新仍缓存的看板、不会收到遗漏事件的重放
  ，并正常接收后续更新。
- 来自 `import_tasks` 的进度携带调用的进度令牌，且不携带
  订阅 ID，而其更改事件会在监听流上到达。
- 丢失回复后的重试会使用新的 JSON-RPC ID。带操作键时，
  看板中有一个任务，线路上携带一次更新。不带操作键时，
  看板中有两个任务，线路上携带两次更新。
- 跟踪检查器会拒绝未关联的更新、携带
  订阅 ID 的进度，以及声明 `2025-11-25`.
- `add_task` 的请求会拒绝空白标题和长度少于八个
  字符； `import_tasks` 会拒绝空批次。
- 文档中的客户端会打印前面显示的输出，其记录的
  stdio 跟踪也能通过检查器。

## 取代了什么

`subscriptions/listen` 取代 `resources/subscribe`,
`resources/unsubscribe`，以及独立的 HTTP GET 事件流。在 HTTP 上，
每个监听请求都会获得自己的响应流，客户端通过
关闭该流来取消。对于协商了较早协议版本的连接，
Python SDK 会引发 `ListenNotSupportedError` ，并指引你使用旧版
`subscribe_resource()` API。请参阅
[2026-07-28 更新日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
和 [2026-07-28 的变更内容](../../01-CoreConcepts/mcp-2026-07-28.md).

## 来源溯源

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`以及
  `src/mcp/server/mcpserver/context.py`.
- 传输丢失测试夹具使用
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [订阅规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

返回 [模块学习路径](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
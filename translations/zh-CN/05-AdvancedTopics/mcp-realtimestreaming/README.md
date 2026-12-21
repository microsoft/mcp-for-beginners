# 通过 MCP 处理实时数据

> 本课面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

可运行示例使用 Python **3.13.17** 和 `mcp` **2.3.0** 来自
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**阶段 5 · 高级 · 预计 60–120 分钟**, 不包括设置、下载
以及云端资源配置。完成 [Module 09](../../09-CaseStudy/README.md)
并准备好 [本地测试环境](../README.md#run-and-validate).
Broker 是一种在应用程序之间接收和分发事件的服务。
Pulsar 订阅定义了消费者如何共享和确认消息。
服务器发送事件 (SSE) 是一种服务器通过 HTTP 发送事件的方式。

## 学习目标

- 区分 Broker 数据流与 MCP 响应流。
- 使用请求级进度处理有界事件批次。
- 应用背压、取消、排序和重放策略。
- 选择任务句柄、订阅或请求进度，并
  从各自的故障中恢复。
- 设计 Kafka/和 Pulsar 集成，并通过可互操作的 MCP 端点提供服务。

## 运行示例

从 `stream_observations` 中的
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)开始。它会处理 1–10 条
合成观测数据，每处理一条就报告一次进度，并返回最终的
结构化结果。这些合成值是明确的测试样例，而不是在 Broker
故障时使用的生产环境后备方案。

通过 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

进行的测试会调用官方 SDK，验证观测数据的顺序和
三次进度更新，并检查最终的 `resultType: "complete"`.
在客户端输出中，查找一个包含三条观测数据且其
序列值为 `0`, `1`，并且 `2`的结果。如果 Python 导入失败，请激活
中的环境 [模块设置](../README.md#run-and-validate).
该 [队列适配器](../../../../05-AdvancedTopics/samples/queue_transport.py) 展示了有界
单消息队列和确定性的传输清理。

## 三种不同的流

| 流 | 用途 | 生命周期 |
| --- | --- | --- |
| Broker 主题 | 持久化事件和检查点 | 独立于 MCP |
| 工具响应/进度 | 报告单次操作的工作进展 | 该请求 |
| `subscriptions/listen` | 选择加入的变更通知 | 单个 POST 流 |

不要将任意遥测数据作为 MCP 资源变更通知发送，也不要让
工具请求无限期保持打开状态，以充当通用 Broker 订阅。应提供有界
查询、快照或由服务器签发的游标句柄，并使其适用于
应用场景。句柄必须会过期、可撤销，并且每次使用时都要进行授权。

MCP 没有连接级初始化或协议会话。响应流中断会丢失正在进行的
请求；当前的 Streamable HTTP 不会通过 SSE 事件 ID 或
恢复。 `Last-Event-ID`应用程序游标可以
支持有意进行的重放，但这不代表传输可恢复。

## 稍后再问、告诉我有变化时通知我，或告诉我进展如何

当客户端无法直接等待回复时，它实际上是在询问三个
问题。MCP 2026-07-28 使用不同机制回答每个问题，而且每种机制
的故障方式也不同。应根据你要问的问题来选择，而不是依据
“流式传输”这个词：

| 模式 | MCP 机制 | 使用的流 | 由谁发起 | 发生故障时会怎样 | 客户端接下来要做什么 | 实验 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍后再问</strong> | Tasks 扩展， `io.modelcontextprotocol/tasks`。它是一个可选择加入的 Beta 扩展，并非核心协议。调用会返回一个任务句柄；随后你可以使用 `tasks/get`, `tasks/update`和 `tasks/cancel`. | 不会保持任何流打开。每次轮询都是一个短请求，并有自己的响应。 | 客户端声明该扩展。服务器会针对每个请求决定是否返回句柄。 | 另一个调用方的 `tasks/get` 会得到 `-32602`。当任务仍处于 `tasks/cancel` 状态时， `working`. | 会被确认。 `pollIntervalMs` 将任务 ID 保存在持久存储中，并以 | [为间隔轮询，直到任务进入终止状态。](../mcp-tasks/README.md#run-the-lab) |
| **Tasks 实验** | 告诉我目录发生变化时 `subscriptions/listen`核心 `toolsListChanged` ，可使用诸如 `resourceSubscriptions`或 | 等筛选条件、确认消息以及带有订阅 ID 标签的通知。 | 监听请求自身的长期响应流。 | 客户端通过指定所需的通知类型来发起。 `subscriptions/listen` 流结束时不会有 | 结果。如果客户端离线期间发生了变更，该变更不会重放。 | [使用新的请求 ID 重新监听，等待新的确认，然后重新读取所依赖的数据。](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Subscriptions 实验** | 告诉我这个请求的进展如何 `notifications/progress`核心 `progressToken` ，由请求发送的 `_meta`. | 进行匹配，且该值位于 | 该单个请求的响应流。 `progressToken`客户端通过发送一个 | 来发起。服务器决定是否报告进度。 | 进度到达 2/2 后，回复丢失。没有任何机制会恢复流或重新发送回复。 | [重新读取以了解结果，或使用新的请求 ID 发送新请求。写入操作应附带操作键。](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Subscriptions 实验，调用流
你可以同时使用它们。Subscriptions 实验会保持一个监听流打开，
同时调用一个报告进度的工具；客户端通过 `subscriptionId` 和 `progressToken`.

### 捕获并检查跟踪记录

以下每条故障跟踪记录都来自实验自身服务器代码的实际运行，
而非手写示例。 [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) 会在独立的 Python 进程中运行
每个场景，记录每条消息，并注入
一次故障。从 `05-AdvancedTopics/mcp-realtimestreaming/traces`运行：

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` 会重新运行两个实验，并将新的捕获结果与保存的
样例进行比较。它会输出 `Checked 3 fixtures: a fresh capture of each lab matches.`
不带 `--check` 运行脚本，可在实验发生变化后重写样例。
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) 仅读取保存的样例，因此
无需网络。运行结束时会显示 `Ran 19 tests` 和 `OK`，并且每项测试都
以其验证的断言命名，例如
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

每段摘录都被压缩为每条消息一行：

- `->` 表示客户端到服务器， `<-` 表示服务器到客户端，而 `XX` 表示服务器发出的
  但被测试中继丢弃的消息。
- `#` 各行显示客户端应用程序看到的内容，或实验执行的步骤。
- 摘录省略了 `jsonrpc`、每个请求的 `_meta` (协议版本、
  客户端信息和能力)、缓存提示、TTL、任务时间戳、
  `isError: false`、内容 `type`以及资源的 `uri` 和 `mimeType` 等信息
  读取结果。它们也省略了 `server/discover` 和 `tools/list`
  交互。它们保留了 `progressToken` 和订阅 ID。样例
  包含所有消息，而 `test_readme_excerpts_come_from_the_fixtures`
  会将摘录中的每一行与样例逐一核对。

### 故障跟踪：稍后再问

来源： [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
从 [Python Tasks 实验](../mcp-tasks/solution/python/README.md)
在内存中的 Streamable HTTP 上捕获。每个 `->` 和 `<-` 对都由一个 POST 及其
HTTP 响应组成。Alice 和 Bob 是使用各自 Bearer 令牌的独立客户端，
因此每个客户端都从请求 ID 1 开始； `server/discover`. `<taskId>`
会替换随机任务 ID，而样例中从不记录 `Authorization`
标头。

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

**结果说明:** 任务句柄不是凭据，取消
确认也不代表工作已经结束。Bob 的请求被拒绝，而 Alice 的任务
仍处于 `working` 状态，直到稍后的轮询显示 `cancelled`.

在一个 `tasks/get` 回复中， `resultType: "complete"` 描述回复本身，
而 `status` 描述任务。这些规则来自
[Tasks 规范](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [任务取消](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “成功时，服务器 <strong>必须</strong> 使用空
  结果确认该请求。”任务的可观察状态 "<strong>可以</strong> 仍保持 `working` (或其他某种
  非终止状态) 在确认后。” “取消是
  **协作式的。**: 请求表示取消意图，服务器决定是否
  以及何时遵从。”
- [安全注意事项](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “服务器 <strong>必须</strong> 对每个与任务相关的请求
  执行身份验证和授权检查，以确保客户端有权访问该
  任务。”
- [任务轮询](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “客户端 <strong>应该</strong> 将任务 ID 持久化保存，以便轮询能够在崩溃或
  重启后继续。”

对于“无效或不存在的 `taskId`”，规范的
[协议错误](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
规定：“服务器 <strong>必须</strong> 针对 `tasks/get`返回此错误”，也就是说 `-32602`。
规范没有为其他调用方的任务定义错误。返回相同的
`-32602` 是该实验采用的
[做法](../mcp-tasks/README.md#practice-in-this-lab)，这样调用方就无法
获知其他人的任务是否存在。规范还允许客户端在调用
后停止轮询。如果你关心结果，就继续 `tasks/cancel`轮询：工作仍可能以
状态完成。 `completed`.

### 故障跟踪：告诉我目录发生变化时

来源：
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
从 [Subscriptions 实验](../../03-GettingStarted/19-subscriptions/README.md)
通过官方 SDK 的内存流捕获，这些流传递的消息与
stdio 相同。 `A`, `writer`、以及 `B` 是连接到同一服务器和
同一面板的三个客户端连接。请求 ID 使用 SDK 自身生成的值，没有进行任何掩盖。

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

**结果说明:** 新的监听流会获得新的 ID 和新的
确认消息，但不会收到错过的变更。客户端只能通过重新读取面板来获知
`Missed during disconnect` 变更；面板的版本从
版本 0 变为版本 1。

这些规则来自
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
页面：

- [确认](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “服务器 <strong>必须</strong> 发送 `notifications/subscriptions/acknowledged` 作为
  首条携带该订阅 ID 的消息，位于 `_meta` 之下
  `io.modelcontextprotocol/subscriptionId`".
- [正常关闭](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  如果传输在未发送完成结果的情况下关闭，“表示发生了意外断开，客户端
  可以 <strong>将其视为</strong> 重新连接的触发条件。”在 stdio 上，“客户端
  必须 <strong>重新发送</strong> 以 `subscriptions/listen` 重新建立订阅——服务器不会在重新连接后保留任何订阅状态。”
  因此，新流不会重新发送错过的变更；在收到新的确认后重新读取，是客户端追上进度的方式。实验订阅了一个
  资源的更新。

，并且
筛选器使用相同的监听流、确认消息和
恢复机制，但这条跟踪记录并未测试它们。 `toolsListChanged`, `promptsListChanged`故障跟踪：告诉我这个请求的进展如何
`resourcesListChanged` 来源：
progress-request-status.json

### 从 Subscriptions 实验的

和 [工具中捕获，使用的是](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
相同的内存流。连接 `import_tasks` 已经有一个监听流 `add_task` 处于打开状态。中继丢弃了两条回复：
所有进度通知之后的 `C` 结果，以及对带键的
`listen-1` 请求的回复。SDK 的 `import_tasks` 一秒超时随后报告
结果说明 `add_task`进度已达到 2/2，但回复始终没有到达，因此
进度已达到 2/2，但回复始终没有到达，因此 `-32001`.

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

**结果说明:** 进度已达到 2/2，但回复始终没有到达，因此
进度告知客户端工作正在进行，却没有说明结果。客户端
通过读取来了解导入结果，并以新的请求重试写入
(请求 ID 4，而不是 3) 使用相同的操作键，服务器不会再次执行该操作
。

这些规则来自规范：

- [变更日志，重大变更 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “请求范围内的通知，例如 `notifications/progress` 和
  `notifications/message` 会继续通过其所属
  请求的响应流传输，而不是通过 `subscriptions/listen` 流传输。”
- [变更日志，重大变更 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “响应流中断会导致正在处理的请求丢失；客户端 <strong>必须</strong>
  以新的请求 ID 作为新请求重新发送该请求。”
- [进度](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  “进度通知 <strong>必须</strong> 在完成后停止。”
- [取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  在 stdio 上，“客户端 <strong>必须</strong> 发送一个 `notifications/cancelled`
  引用该请求 ID 的通知。”在 Streamable HTTP 上，“关闭
  SSE 响应流就是取消信号。”

在这些内存流上，与 stdio 一样，监听更新和进度
共用一个通道； `subscriptionId` 并且 `progressToken` 将它们分开。在
Streamable HTTP 上，进度会通过 `tools/call` POST 自己的 SSE
响应流传输。 `-32001` 是 Python SDK 的超时代码，不是规范错误：
变更日志将 `-32000` 留给 `-32019` 实现自行定义。
`operation_key` 参数是实验室的工程实践，而不是协议
功能；参见 [可靠性辅助组件](../../08-BestPractices/reliability-sidecars/README.md).

## 在工具后端连接 Kafka 或 Pulsar

将标准 MCP 服务器保留为公共接口，并在内部使用代理
对于 Kafka，定义主题/分区授权、
消费者组所有权、偏移量提交和重复处理。对于 Pulsar，
定义订阅类型、确认、否定确认和
重新投递策略。不要使用模型提供的主题或订阅来绕过
允许列表。

限制内部队列大小，并使用背压，而不是无限占用内存。
传递截止时间和取消信号，并在生命周期
清理时关闭消费者。将接收确认与成功处理区分开来。
只有在满足应用程序不变量后，才记录安全检查点。
MCP 和代理都不会自动让副作用实现恰好一次。

对于 IoT，使用事件时间并容忍迟到的读数。对于财务或运营
决策，不要把低延迟等同于正确性；要定义数据过时和
乱序处理策略。对于分析，将重放/回填工作负载与
交互式请求分开，并保护共享配额。

## 演练和证据范围

将合成观测数据生成器替换为你控制的代理，同时保留
受限的工具接口。测试重复和乱序事件、消费者
故障、游标过期、取消以及内部队列已满的情况。测量
端到端事件延迟以及请求延迟。

本地示例演练了 MCP 边界；它并未证明实时
Kafka/或 Pulsar 连接、持久化重放、云部署、吞吐量或
完整的事件处理平台。请使用已配置的代理进行这些测试。

故障跟踪使用内存传输和假时钟。它们并未展示
真实的网络中断、Streamable HTTP 响应流在传输进度时
中途断开，或 C# 任务实验室。

## 检查与回顾

某个工具调用的进度流是持久化的代理订阅吗？
不是。它属于该请求；持久化重放和检查点属于单独的
应用程序和代理层面的关注事项。本地示例处理的是一个有界的
合成批次，而不是实时事件。

服务器已确认你的 `tasks/cancel`。工作停止了吗？不
一定是。取消是协作式的，因此如果结果
很重要，请继续轮询。如果你的监听流断开，也请重新监听并重新读取：新
流不会重放你错过的内容。

## 接下来

**上一页:** [网页搜索](../web-search-mcp/README.md) ·
**下一页:** [实时网页搜索](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
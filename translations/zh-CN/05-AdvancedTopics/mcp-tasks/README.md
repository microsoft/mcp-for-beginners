# Tasks 扩展：返回任务，而不是 promise

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

有些工具调用耗时较长，不适合让客户端一直等待。借助 Tasks
扩展，服务器可以返回一个 `tools/call` 任务句柄，而不是
结果。客户端保存该句柄、断开连接，稍后再来查询。
即使客户端重启后，也仍然可以查询。

可以把任务想象成寄存衣物时拿到的取衣牌。你把外套交给服务员，拿到一张
牌子，而不是在柜台前等待。你可以先离开，之后只带着
牌子回来，询问外套是否准备好了。不过，牌子并不能证明
外套属于你，因此服务员仍会核实你的身份。

> [!IMPORTANT]
> Tasks 是一项正式的 MCP <strong>扩展</strong>, ，不属于核心协议。
> [扩展概览](https://modelcontextprotocol.io/extensions/overview)
> 将其列为 **Beta 阶段**, ，正在迈向 Core (（核查日期：2026-12-04）；该页面
> 未提供进入该阶段的日期)。客户端和服务器只有在
> 协商启用后才会使用它。Python SDK 2.3.0 没有内置的 Tasks 实现。
> 它仅包含较早的 2025-11-25 实验性任务类型。本实验
> 使用 SDK 的扩展
> 钩子自行实现该扩展的线路协议契约： `Extension` 和 `MethodBinding` （用于服务器端），以及 `ClientExtension`
> 和 `ResultClaim` （用于客户端）。

## 学习目标

- 按请求选择启用 `io.modelcontextprotocol/tasks` ，并证明服务器不会对未选择启用的客户端使用 Tasks。
  服务器绝不会对未选择启用的客户端使用 Tasks。
- 处理同一工具的两种返回结果：立即返回的 `CallToolResult` 结果
  以及 `CreateTaskResult` 任务句柄 `resultType: "task"`.
- 保存任务句柄，重启客户端和服务器，并轮询同一
  句柄，直到任务完成；使用 `tasks/get`.
- 遵循服务器建议的 `pollIntervalMs`间隔；如果服务器未提供建议，则采用带抖动的退避
  策略。
- 使用 `tasks/update`.
- 响应任务执行期间的输入请求。读取终态结果和错误，并将 `tasks/cancel` 视为请求
  而不是保证。
- 拒绝向其他调用者提供任务句柄。
- 将 SEP-2133 中的一般扩展协商规则应用于任意
  扩展，而不仅限于 Tasks。

## 先决条件

请先完成 [无状态请求](../../03-GettingStarted/17-stateless-core/README.md),
[多轮往返请求](../../03-GettingStarted/18-multi-round-trip/README.md),
和 [高级协议功能](../mcp-protocol-features/README.md)。
多轮往返课程介绍了 `inputRequests` 和 `inputResponses`；
Tasks 也会复用这两者。

| 语言 | 运行时 | 固定版本的 SDK | 说明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解决方案](solution/python/README.md) |

无需云资源或模型凭据。本演示使用
stdio 传输。测试还会在内存中通过 Streamable HTTP 运行服务器，使用两个演示调用者。
预计用时约 60 至 75 分钟。

## 了解何时使用任务

有几项 MCP 功能都涉及“这需要一些时间”。它们回答的问题各不相同。
各自回答不同的问题。

| 机制 | 所回答的问题 | 持续时间 |
| --- | --- | --- |
| 进度通知 | “这个请求进行得如何？” | 仅在请求的响应流保持打开时有效。参见 [高级协议功能](../mcp-protocol-features/README.md#progress-and-cancellation). |
| 订阅 | “目录有变更时通知我。” | 仅在 `subscriptions/listen` 流保持打开时有效。参见 [订阅](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “我稍后再来查询。” | 服务器会保存任务状态，因此即使断开连接也不会丢失，直到 TTL 到期。 |
| 幂等键或操作键 | “你已经执行过了吗？” | 只要应用程序保存该键，它就一直有效。这是应用程序的设计选择，而非 MCP 功能。 |

幂等键可以防止重试调用重复产生副作用。工具以文本形式返回的作业
ID 只是普通结果中的内容。无论哪种情况，通用 MCP 客户端都无法轮询结果，服务器也不会
返回
。使用 Tasks 时，协议本身定义了 `resultType: "task"`句柄、轮询方法、输入交换和终态，因此
任何支持该扩展的客户端都能跟踪任务。
任何支持该扩展的客户端都可以跟踪任务。

## 协商扩展

无论使用哪项扩展，协商规则都相同。
[版本控制页面](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
规定：

- 扩展标识符 <strong>必须</strong> 遵循 `_meta` 键的命名规则，并带有
  必需的前缀。像 `tasks` 这样的标识符本身无效。
- 如果一方支持某项扩展，而另一方不支持，支持该扩展的一方
  必须 <strong>要么</strong> 退回到核心协议行为，要么使用适当的错误
  拒绝该请求。
- 扩展 <strong>应当</strong> 记录预期的回退行为。

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) 还指出，
供应商前缀 <strong>应当</strong> 采用反向域名，例如
`io.modelcontextprotocol` 或 `com.example`。官方扩展使用
`io.modelcontextprotocol` 前缀。

在 2026-07-28 版本中没有握手过程，因此每个请求都要进行协商。
客户端在请求的 `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

中声明扩展。服务器在 `capabilities.extensions` 其
结果中的 `server/discover` 字段下公布相同的标识符。该值 `{}` 表示“已支持，无设置项”。

本实验对回退行为的说明如下：

| 客户端未声明 Tasks，却调用了…… | 服务器…… | 原因 |
| --- | --- | --- |
| `generate_report` | 同步运行报告，并返回普通的完整结果。 | 回退到核心行为可行，因此服务器能够平稳降级。 |
| `generate_report` 在 `require_approval: true` | 返回错误 `-32021` 时 `data.requiredCapabilities.extensions`. | 执行期间的审批需要任务，因此服务器必须拒绝该请求。 |
| `tasks/get`, `tasks/update`或者 `tasks/cancel` | 返回错误 `-32021`. | Tasks 规范要求对未声明该扩展的客户端执行此操作。 |

SDK 也会强制执行前缀规则。定义一个 `Extension` 子类，其标识符
没有前缀时，会在 Python 读取 `TypeError` 该
类时立即引发异常。

## 任务的工作方式

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

任务始终处于五种状态之一。

| 状态 | 终态 | 内容 `tasks/get` 包括 |
| --- | --- | --- |
| `working` | 否 | `pollIntervalMs` （服务器提供建议时） |
| `input_required` | 否 | `inputRequests`，并保留所有尚未完成的请求 |
| `completed` | 是 | `result`，原始请求的结果，即使它包含 `isError: true` |
| `failed` | 是 | `error`，结束任务的 JSON-RPC 错误 |
| `cancelled` | 是 | 无额外内容 |

## 运行实验

设置 [Python 解决方案](solution/python/README.md)，然后从
`solution/python`:

```powershell
python -W error client.py
```

运行。客户端通过 stdio 启动三个独立的服务器进程。三者使用
同一个 SQLite 文件。你会看到类似以下的输出：

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| 输出 | 说明 |
| --- | --- |
| `protocolVersion` | 客户端和服务器使用了 2026-07-28。 |
| `withoutExtension` | 未选择启用时，同一工具返回了普通结果。未创建任务。 |
| `approvalWithoutExtension` | 无法在没有任务的情况下完成的调用被拒绝，并返回 `-32021`. |
| `handle` | 选择启用后，服务器返回了任务句柄。客户端保存句柄后断开连接。 |
| `input requested` | 新客户端与新的服务器进程通信，轮询已保存的句柄，并发现任务需要审批。 |
| `resumed` | 审批通过后，任务完成并返回相同的报告文本。 |

### 阅读线路跟踪

通过 Streamable HTTP 运行时的跟踪记录保存在
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
其中展示了八次交互： `server/discover`一次 `tools/call` 并返回一个
任务的请求、四次 `tasks/get` 轮询、一次 `tasks/update`，以及最后一次 `tasks/get`.
每个请求都带有 `io.modelcontextprotocol/protocolVersion: 2026-07-28`
，位于 `_meta`中。任务 ID 已替换为 `<taskId>`。下面是发现任务正在等待输入的轮询：
任务正在等待输入：

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

此摘录省略了一些字段，例如 `createdAt`, `ttlMs`、
请求中的 `requestedSchema`以及服务器的 `_meta`。请注意，
`tasks/get` 结果使用 `resultType: "complete"`。只有 `CreateTaskResult`
中的 `tools/call` 使用 `"task"`.

要检查已提交的跟踪记录，请运行 `python -W error wire_trace.py --check`
（位于 `solution/python`.

## 了解规则

这些规则来自
[Tasks 规范](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
，除非表格另有说明。关键字与规范完全一致。

| 规则 | 关键字 | 在实验中的体现 | 来源 |
| --- | --- | --- | --- |
| 服务器返回 `CreateTaskResult` 给在该请求中未包含此扩展的客户端 | <strong>不得</strong> | `intercept_tool_call` 首先检查请求中声明的扩展。 | [能力协商][spec-negotiation] |
| 服务器自行决定是否返回 `CreateTaskResult` ，每个请求均可单独决定 | <strong>可以</strong> | `word_count` 始终立即返回结果。 `generate_report` 会返回任务。 | [能力协商][spec-negotiation] |
| 声明扩展的客户端能够处理 `CallToolResult` 或 `CreateTaskResult` | <strong>必须</strong> | `TasksClientExtension` 声称 `resultType: "task"`. | [能力协商][spec-negotiation] |
| 无法在不使用任务的情况下为未声明扩展的客户端提供服务时，服务器会返回 `-32021` 并指出该扩展 | <strong>必须</strong> | `require_approval` 未选择启用时 | [能力协商][spec-negotiation] |
| `resultType` 仅在 `"task"` 中 `CreateTaskResult` 包含，其他任何结果中都不会出现 | <strong>必须</strong>, <strong>不得</strong> | 句柄使用 `"task"`. `tasks/*` 结果使用 `"complete"`. | [多态结果][spec-polymorphic] |
| 服务器返回 `CreateTaskResult` 之前，必须确保任务已持久创建 | <strong>不得</strong> | 返回句柄前，SQLite 插入操作会先提交。 | [任务创建][spec-creation] |
| 客户端遵循 `pollIntervalMs`；该值在任务执行期间可能变化 | <strong>应当</strong>, <strong>可以</strong> | `TaskClient.wait` 使用最新间隔：执行中为 250 毫秒，等待输入时为 1000 毫秒。 | [任务轮询][spec-polling] |
| 客户端持久化任务 ID，以便重启后继续轮询 | <strong>应当</strong> | `save_handle` 和 `load_handle` | [任务轮询][spec-polling] |
| 对于 `input_required`, `inputRequests` 包含所有尚未完成的请求 | <strong>必须</strong> | `tasks/get` 会返回 `approval-1` ，直至获得答复。 | [任务轮询][spec-polling] |
| 客户端将每个 `inputRequests` 条目视为等同的独立请求 | <strong>必须</strong> | 默认答复策略 `decline_all`会拒绝任何未经人工审核的内容。 | [任务更新请求][spec-update] |
| 每个 `inputRequests` 键在任务的整个生命周期内都必须唯一 | <strong>必须</strong> | `approval-1` 只发出一次。客户端对每个键也只回答一次。 | [任务更新请求][spec-update] |
| 服务器会确认 `tasks/update` 并返回空结果，同时忽略不属于待处理请求的键 | <strong>必须</strong>, <strong>应该</strong> | 未知键和重复键会得到确认，但不会产生任何影响。 | [任务更新请求][spec-update] |
| 取消操作使用 `tasks/cancel`，绝不使用 `notifications/cancelled` | <strong>不得</strong> | `TaskClient.cancel` | [任务取消][spec-cancel] |
| 收到取消确认后，状态仍可保持为 `working` ，最终也可进入 `cancelled` | <strong>可以</strong> | 正在运行的任务会在下一步停止。已完成的任务则保持 `completed`. | [任务取消][spec-cancel] |
| `failed` 绝不会用于状态为 `isError: true`的工具结果。失败的任务包含 `error`，并且应该包含 `statusMessage` | <strong>不得</strong>, <strong>必须</strong>, <strong>应该</strong> | 被拒绝的审批状态为 `completed` 且为 `isError`。渲染器故障状态为 `failed` 且为 `-32603`. | [任务执行错误][spec-exec-errors] |
| 对于 Streamable HTTP，客户端将 `Mcp-Name` 设为 `params.taskId` 以用于 `tasks/get`, `tasks/update`，并且 `tasks/cancel` | <strong>必须</strong> | 请求模型会设置 `name_param = "taskId"`，因此 SDK 会填充该请求头。 | [路由请求头][spec-routing] |
| 无效或未知的 `taskId` 会返回 `-32602` | <strong>必须</strong> 对于 `tasks/get`, <strong>应该</strong> 对于更新和取消 | 这三种方法都会返回 `-32602` “获取任务失败：找不到任务”。 | [协议错误][spec-protocol-errors] |
| 未声明扩展的客户端发送 `tasks/get`, `tasks/update`或 `tasks/cancel` 时，会得到 `-32021` | <strong>必须</strong> | `_load` 调用 SDK 的 `require_client_extension`. | [协议错误][spec-protocol-errors] |
| 任务 ID 的熵足够高，第三方无法猜出它们 | <strong>必须</strong> | `secrets.token_urlsafe(32)` | [安全注意事项][spec-security] |
| 服务器会对每个任务请求进行身份验证和授权 | <strong>必须</strong> | 每个任务都会与其所有者一同存储，并且只会为该所有者加载。 | [安全注意事项][spec-security] |
| TTL 到期后，服务器可以将任务标记为 `failed` 并将其删除 | <strong>可以</strong> | 实验会删除已过期的任务，并返回 `-32602` “任务已过期”。 | [任务轮询][spec-polling] |
| 对于 HTTP，服务器会拒绝与请求正文不匹配的 `Mcp-Name` 请求头，并返回 HTTP 400 和 `-32020` | <strong>必须</strong> (核心规范) | `check_routing_header` | [Streamable HTTP 服务器验证](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### 本实验中的实践做法

这些选择不是规范要求，而是工程实践，旨在
让实验更安全或更易于理解。

- **对其他调用者的任务返回相同错误.** 规范要求对每个任务请求进行
  授权检查，但没有规定对
  错误调用者返回什么错误。实验会对错误调用者返回与缺少任务相同的 `-32602` “找不到任务”错误，
  这样调用者就无法得知其他人的任务是否
  存在。
- **带抖动的退避.** 服务器建议了间隔时，客户端会
  等待该时长，再加上最多 10% 的随机抖动，以分散大量
  客户端的请求。如果服务器未提供建议，客户端会从 1 秒开始退避，逐渐增加到最多 30
  秒。
- **`Mcp-Name` 对 `tasks/*`.** 核心请求头表仅列出了
  `Mcp-Name` 适用于 `tools/call`, `resources/read`和 `prompts/get`的情况，
  SDK 也只会检查这些方法。由于 Tasks 规范要求客户端发送
  用于路由的 `Mcp-Name` ，因此实验也将核心服务器验证
  规则应用于 `tasks/*` ，这样路由器和服务器就不会对请求对应的
  任务产生分歧。
- **惰性工作器.** 模拟报告会根据时钟，在每次
  加载任务时推进一步。这样可以确保测试具有确定性。
  真实服务器会在后台或队列中运行工作。
- **SQLite 存储.** SQLite 足以证明任务在
  重启后仍然存在。包含多个服务器实例的部署需要使用共享存储，
  或者通过 `Mcp-Name` 将请求路由到持有该任务的实例。
- **stdio 上的本地主体.** stdio 没有身份验证，因此所有
  stdio 任务都属于本地用户。通过 HTTP 发起的任务则属于经过
  身份验证的调用者。
- **固定演示令牌.** HTTP 测试接受 `alice-token` 和
  `bob-token`。真实服务器会验证由授权服务器
  签发的令牌。

> [!WARNING]
> 任务 ID 并不能证明调用者有权查看该任务。规范
> 允许服务器将任务 ID 视为访问其自身已存储状态的持有者令牌，但
> 仍要求对每个任务请求进行身份验证和
> 授权检查。应将每个任务绑定到创建它的调用者。

## 了解服务器

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) 定义了一个扩展类。
`intercept_tool_call` 会在 SDK 的常规工具处理之前运行，因此可以
选择结果形态：

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` 注册 `tasks/get`, `tasks/update`，并且 `tasks/cancel` 作为
`MethodBinding` 对象，由 SDK 仅在协议版本
2026-07-28 下提供服务。每种任务方法都会按相同顺序加载任务：

1. 检查 `Mcp-Name` 是否与 `params.taskId` 在 HTTP 上匹配。
2. 检查此请求是否声明了该扩展。
3. 仅为任务所有者加载任务。
4. 如果任务的 TTL 已过期，则删除任务并返回错误。
5. 将模拟工作推进到当前时间。

`tasks/cancel` 只会记录取消意图。正在运行的任务会在下一个
步骤边界停止。等待输入的任务没有正在执行的工作，因此会立即
取消。已经结束的任务则保留其终止状态。

本实验不实现 `tasks/result` 或 `tasks/list`。它们属于
较早的实验性 Tasks API，并不存在于此扩展中。

## 了解客户端

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) 提供了两种使用任务的方式。

- **透明模式.** `TasksClientExtension` 会声明该扩展，并将
  结果视为 `resultType: "task"`. `Client.call_tool` ，然后自动轮询任务
  并返回最终的 `CallToolResult`，因此你的代码看起来与从未使用任务时
  相同。
- **显式模式.** `session.call_tool(..., allow_claimed=True)` 会返回原始
  句柄。保存它，之后将其传递给 `TaskClient.wait`，后者会轮询、对每个输入请求
  回答一次，并返回终止状态。

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` 会将终止状态的任务转换为 `tools/call` 原本会
返回的结果。它会针对 `MCPError` 抛出 `failed` ，并针对 `TaskCancelledError` 抛出
`cancelled`.

> [!NOTE]
> 演示会自动批准输入请求，因此无需
> 你介入即可运行。在真实的宿主环境中，应像处理直接的
> 请求一样，向用户 `elicitation/create` 展示引导请求。任务并不是更高信任级别的通道。

## 验证行为

在 [`solution/python`](solution/python/README.md)中运行 21 个测试：
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

大多数测试还会检查一个负面用例，因此如果行为出现问题，
测试会因正确的原因而失败。

| 测试 | 验证内容 |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | 未选择加入时，调用会返回完整结果，任务存储为空。同一调用选择加入后会创建一个任务。 |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`，而且 `tasks/cancel` 未声明扩展的客户端会返回 `-32021` 并指出该扩展。被拒绝的取消请求不会产生任何影响。 |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | 无法在不使用任务的情况下运行的调用会被拒绝，并且不会创建任务。 |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 在 2026-07-28 发布该扩展。不带前缀的标识符会被拒绝。 |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | 选择加入的客户端会从 `word_count` 获得即时结果，并从 `generate_report`获得任务。无效参数会返回工具错误，而不是任务。 |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` 会返回任务的最终结果。 |
| `test_task_survives_client_and_server_restart` | 在同一个 SQLite 文件上启动的新服务器和新客户端可以恢复已保存的句柄并完成任务。已保存的句柄不包含所有者信息。空存储会返回“找不到任务”。 |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | 关闭抖动并使用模拟时钟时，客户端会严格按照建议的间隔等待 (等待输入时先等待 250 毫秒，然后等待 1000 毫秒)。每个 `tasks/*` 请求都会在 `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 中携带其任务 ID。实践：抖动只会增加等待时间，且不超过 10%。如果没有建议间隔，延迟会逐次翻倍，最多为 30 秒。 |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | 错误或缺失的 `Mcp-Name` 会返回 HTTP 400 和 `-32020`。正确的请求头会返回任务。 |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` 会回答 `approval-1`，随后任务恢复并完成。未知键和重复键会被忽略。 |
| `test_declined_input_completes_with_tool_error_not_failed` | 被拒绝的审批最终状态为 `completed` ，其状态为 `isError: true`，而不是 `failed`. |
| `test_completed_task_carries_the_tool_result` | 已完成的任务会携带工具结果。正在运行的任务尚无结果。 |
| `test_failed_task_carries_the_json_rpc_error` | 失败的任务会携带 `-32603` 和状态消息。 `final_result` 会引发该错误。 |
| `test_cancel_is_intent_and_task_stops_at_next_step` | 收到取消确认后，任务仍处于 `working`状态。只有在完成下一步后，它才会 `cancelled` 取消。 |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | 取消已完成的任务不会改变其 `completed`状态。等待输入的任务会立即取消。 |
| `test_different_principal_is_denied_the_handle` | 持有正确任务 ID 的其他调用者，从三种任务方法中都会得到“找不到任务”。所有者的任务仍会完成。 |
| `test_unknown_and_expired_task_ids_are_invalid_params` | 未知或过期的任务 ID 会返回 `-32602`，过期任务会被删除。 |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | 已提交的跟踪记录显示，每个请求都发送了 2026-07-28。降级的版本或缺少 `Mcp-Name` 都会被检测到。 |
| `test_fresh_capture_matches_the_committed_trace` | 新捕获的跟踪记录与已提交的跟踪记录一致。 |
| `test_documented_client_resumes_in_new_processes` | `client.py` 会在真实的子进程中运行，打印前面展示的报告，并删除其状态目录。 |

## 故障排除

| 症状 | 原因及解决方法 |
| --- | --- |
| `-32021` “客户端未声明必需的扩展” | 该请求没有声明 `io.modelcontextprotocol/tasks`。请将 `extensions=[TasksClientExtension()]` 传递给 `Client`。声明针对每个请求，因此每个任务请求都必须包含该声明。 |
| `-32602` “获取任务失败：找不到任务” | ID 错误、任务属于其他调用者，或者服务器启动时使用了不同的 `--db` 文件。 |
| `-32602` “获取任务失败：任务已过期” | 任务的 15 分钟 TTL 已过期。请启动一个新任务。 |
| HTTP 400，且 `-32020` | `Mcp-Name` 与 `params.taskId`不匹配。请从 `client.py`发送任务请求模型，它会为你设置请求头。 |
| `UnexpectedClaimedResult` | 你在任务结果上调用了 `session.call_tool` ，但没有提供 `allow_claimed=True`。请使用 `Client.call_tool`，或者传入 `allow_claimed=True` 并自行处理该句柄。 |
| `test_fresh_capture_matches_the_committed_trace` 在 SDK 升级后失败 | 跟踪记录了 SDK 的客户端名称和版本。使用以下命令重新生成 `python -W error wire_trace.py` 并检查差异。 |

## 取代的内容

2025-11-25 规范中有一个实验性的
[tasks 实用工具](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
位于核心协议中。它使用了一个 `task` 请求参数、一个阻塞式
`tasks/result` 方法，以及 `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) 将
任务移入此扩展，并更改了设计：

- 服务器按请求决定是否返回任务。客户端只需
  声明自己能够处理任务。
- `tasks/get` 直接内联返回最终结果，因此没有 `tasks/result`.
- 没有 `tasks/list`，因此一个调用方无法发现另一个调用方的
  任务。
- 处理中途的输入使用 `inputRequests` 和 `tasks/update`，形状与
  多轮往返请求相同。

此扩展与实验版本在线路上不兼容。不要将较早的
复制 `tasks/result` 或 `tasks/list` 示例用到当前的
实现中。本实验的服务器对这两种方法都返回 `-32601` Method
not found。

本实验是对
[高级协议功能](../mcp-protocol-features/README.md#logging-and-extensions),
中 Tasks 段落的实践延伸；该段有意不介绍 Tasks。有关其他 Beta 扩展，请参阅
[Beta 扩展](../mcp-beta-extensions/README.md).

## 限制

这些部分未经测试。请将它们视为 <strong>未经验证</strong>.

- 其他语言。此处仅记录了 Python 解决方案。
- 真实的 OAuth、TLS 和网络侦听器。HTTP 测试使用内存中的
  ASGI 传输和固定的演示令牌。
- `notifications/tasks` 通过 `subscriptions/listen`。服务器 **MAY** 推送
  任务状态，但本实验只进行轮询。
- 对轮询频率高于
  `pollIntervalMs`.
- 的客户端进行服务器端限流。 `Mcp-Name` 跨多个服务器实例。
- 对 `-32601` 的响应 `tasks/result` 和 `tasks/list` 已通过
  手动请求检查，而非通过测试检查。

## 来源出处

- [Tasks 扩展概述](https://modelcontextprotocol.io/extensions/tasks/overview)
  和 [扩展概述](https://modelcontextprotocol.io/extensions/overview),
  其中说明了 Beta 阶段。各阶段由
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks 规范和架构，固定在 `modelcontextprotocol/ext-tasks`
  提交 `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  以及
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663：Tasks 扩展](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  和 [SEP-2133：扩展](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 页面：
  [扩展协商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [错误代码](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  和 [Streamable HTTP 服务器验证](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (已安装的 wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` 处理),
  `mcp/server/request_state.py` (`authenticated_principal`)，以及
  `mcp_types/_types.py` (仅适用于 2025-11-25 的任务类型).

返回到 [模块学习路径](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
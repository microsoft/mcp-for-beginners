# MCP 工具的安全重试：可靠性 sidecar 模式

未收到响应并不意味着操作没有发生。一个支持工单工具
可能会创建工单 `T-0001` 然后在客户端收到
结果之前断开连接。如果客户端盲目重试，可能会创建 `T-0002`.

本课程将介绍如何识别这种结果未知的情况，为预期操作保留一个稳定的
标识，并在再次尝试之前检查工单系统。配套的 Python 练习可在本地使用标准库
和 SQLite 运行。
。

> 本课程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**难度:** 中级。 **时长:** 60–120 分钟，不包括设置和下载时间。
此可选分支遵循 [MCP development best practices](../README.md);
并先完成文档查找。你应能阅读 Python、
运行命令，并识别 MCP 工具和 JSON 对象。无需云账户
或模型 API 密钥。

## 学习目标

完成本课程后，你将能够：

- 说明为什么响应丢失不能证明写入失败。
- 区分操作键与请求 ID、任务 ID 或工单 ID。
- 使用提供的测试比较盲目重试和有保护的重试。
- 判断何时应核对结果，以及何时应停止而不是重试。
- 区分任务、订阅和进度的协议恢复机制与
  你自己的 sidecar 恢复机制。

## 为什么超时意味着“结果未知”

假设客户端调用 `create_support_ticket` 并传入操作键
`op-login-ticket-0001`。操作键是一个稳定标识，用于标识一项
预期操作；如果必须重试该操作，就重复使用此键：

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

工单提交后、结果返回前，连接断开。
客户端只知道回复没有收到，并不知道
工单是否不存在。重复使用操作键，可让工具查找并返回
`T-0001` 而不是创建 `T-0002`.

## 可靠性 sidecar 的作用

可靠性 sidecar 是围绕某个工具保存恢复状态的应用程序代码。它可以是
一个库、中间件、由数据库支持的服务，也可以只是
工具实现的一部分。它不必是一个独立进程，
也不是 MCP 协议功能。

sidecar 有四项职责：

1. 调用外部系统之前保存预期操作；
2. 只允许一个工作线程认领该操作；
3. 记住足够的状态，以便在崩溃后恢复；以及
4. 结果不确定时检查外部系统。

在 MCP `2026-07-28`中，MCP 没有
协议层面的会话，因此操作键是一个普通工具参数，
由持久化的应用程序状态提供支持。相同模式也适用于较早的
MCP 版本。

## 解决不同问题的四种 ID

这些标识彼此相关，但不能互换：

| 标识符 | 标识的对象 | 重试后仍保留？ |
| --- | --- | --- |
| JSON-RPC ID | 一次请求及其响应 | 否；使用新的请求 ID |
| MCP Task ID | 一个长时间运行的任务 | 是；轮询时保留它 |
| 操作键 | 一项预期操作 | 是；对该操作重复使用 |
| 工单 ID | 已存储的结果 | 是；验证后返回它 |

进度通知和跟踪上下文有助于观察请求。
取消会请求停止工作。它们都不能防止创建重复工单。

## 构建保护机制

在第一次调用工具之前创建操作键，并将其与
工作流一起保存。每次尝试创建同一张预期工单时，都使用相同的键：

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

不同的预期工单应使用新的键。在生产环境中，应生成不透明且
难以猜测的值，而不是将客户数据放入键中。

下面是一个围绕该辅助程序的适配器所拟定的 MCP 工具定义。
下面的练习调用普通 Python 方法：它不会注册此
定义、验证这些架构，也不会公开 MCP 线端点。

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

已认证的调用者身份来自服务器上下文，而不是
模型提供的工具输入。每个已存储的操作都应限定在以下范围内：

- 该调用者、租户或服务账户；
- 工具名称和版本；以及
- 用于定义外部操作的规范化输入的哈希值。

输入哈希用于回答一个简单问题：“这次重试要求的是同一张
工单吗？”如果该键已对应不同的标题，就拒绝此次调用。
对已更改的输入返回先前的结果，会掩盖契约错误。

使用一次原子数据库操作保存认领记录。“原子”意味着两个工作线程
不能同时观察到空记录并都成为所有者。当另一台服务器实例也可能收到重试时，进程本地
锁并不足够。

工作流在操作 `planned`时创建键。示例随后
会持久化以下状态：

- `claimed`：一个工作线程已预留该操作；
- `completed`：工单系统已返回结果；以及
- `verified`：从工单系统读取并确认了该结果。

即使工单已经 `claimed` 创建，崩溃仍可能使已存储状态停留在
。在外部证据明确结果之前，应将所有非终止的认领状态视为不确定。不要认为
意味着“什么都没发生”。 `claimed` 。

## 重试之前先恢复

工具调用失败时，在再次发送外部
写入之前，先判断已知情况：

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

如果在调用工单 API 之前验证失败，那么这是已知失败。
不要用相同的无效输入重试：先修正输入。如果修正改变了
预期工单，就为这项新操作创建一个新键。

如果请求可能已到达工单系统，应先核对。
核对是指将已保存的认领记录与权威工单
记录进行比较。如果恰好找到一条匹配记录，就返回现有工单。
只有在能够确定工单不存在，且下游契约
保证再次尝试安全时，才重试。

“未找到”并不总能得出确定结论。对于搜索结果最终一致的
提供方，可能需要在有限等待后再次检查。如果无法搜索系统、
搜索结果相互冲突，或者无法安全地再次去重
尝试，就停止并报告 `outcome unknown`。这种停止方式有时称为
“失败时关闭”：工作流拒绝猜测。

## 证据、Tasks 与取消

工具响应说明工具报告了什么。已存储的检查点说明
工作流记录了什么。最有力的证据来自拥有该
结果的系统：在此示例中，就是从工单系统读取，并找到恰好一张
匹配的工单。

证据应与风险相匹配。对于
低风险通知，提供方消息 ID 可能就足够了。支付、部署和破坏性操作可能
需要提供方状态、账本或人工审核证据。

MCP Tasks 扩展可补充此模式，用于处理长时间运行的工作。Task
ID 让客户端在断开连接后能够恢复轮询，但它不能标识
或去重工单本身。使用 Tasks 时，这些标识的关联方式如下：
：

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

取消是协作式的，并非回滚。即使已确认取消，工单仍可能被创建，
因此结果不确定时仍需进行
核对。

## 从各种等待方式中恢复

sidecar 要回答一个问题：我的写入是否已发生？MCP 2026-07-28 为
客户端提供了另外三种等待工作的方式，而每种方式的失败情况都不同。它们都不会替你
回答这个问题：

| 模式 | MCP 机制 | 使用的流 | 由谁发起 | 发生故障时的情况 | 客户端接下来要做什么 | 实验 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍后再问</strong> | Tasks 扩展， `io.modelcontextprotocol/tasks`：一种由你选择启用的 Beta 扩展，而非核心协议。调用会返回一个 task ID，供你用于轮询 `tasks/get`. | 没有保持打开状态的流。每次轮询都是独立请求。 | 客户端声明该扩展。服务器决定是否针对每个请求返回一个 task。 | 一个 `tasks/cancel` 会在任务仍处于 `working`. | 状态时得到确认。将 task ID 与操作键一起保存。取消后，应先核对，再次写入。 | [Tasks 实验](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| <strong>告诉我目录何时发生变化</strong> | 核心 `subscriptions/listen`. | listen 请求的长时响应流。 | 客户端通过指定所需的通知类型来发起。 | 流结束时没有结果。流断开期间发生的更改不会重放。 | 使用新的请求 ID 再次监听，然后重新读取你所依赖的记录。 | [Subscriptions 实验](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告诉我这个请求的进展</strong> | 核心 `notifications/progress` 针对该请求的 `progressToken`. | 该请求的响应流。 | 客户端通过发送一个 `progressToken`来发起。服务器决定是否报告。 | 写入执行后，回复丢失。 | 发送一个带有新请求 ID 的新请求，并使用 <strong>相同的</strong> 操作键。 | [Subscriptions 实验](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

区分这两个层面：

- <strong>协议机制</strong> 决定接下来使用哪个请求、流或句柄。
  丢失的回复无法恢复：“响应流中断会丢失正在传输的
  请求；客户端 <strong>必须</strong> 以新请求的形式重新发送该请求，使用新的请求
  ID” ([变更日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  如果监听流中断，要继续接收更改，就打开一个新流，
  而 task ID 可让你再次轮询。
- **本地 sidecar 恢复** 属于工程实践：操作键、
  原子认领、与权威系统核对，以及在
  结果未知时停止。只有这一层能够防止重试创建
  `T-0002`重复项。无论协议如何运行，它都在你的代码中执行。

以下跟踪记录来自实验使用内存传输的实际运行，
因此并未展示真实的网络中断。
[实时流式传输课程](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
完整展示了每种情况，以及用于捕获和检查它们的命令。
每个摘录每条消息占一行，其中 `->` 表示客户端到服务器， `<-`
表示服务器到客户端， `XX` 表示测试中继丢弃的回复， `#` 而
表示客户端应用程序 `jsonrpc`观察到的内容。摘录省略了
、请求元数据和一些结果字段；该课程列出了所有省略内容。

### 取消确认不等于回滚

摘自 [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
其中 `<taskId>` 会屏蔽随机 ID：

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**展示内容:** 服务器确认了取消，而下一次轮询仍然
显示 `working`。
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
指出，确认后状态 "<strong>可以</strong> 保持为 `working` (或其他某种非终止状态)
，并且 <strong>可以</strong> 最终到达除
`cancelled` 之外的某个终止状态，前提是工作在取消生效前已完成。”如果
该工作是工单写入，你仍然需要核对。

### 遗漏的更改不会重放

摘自 [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
连接后 `A`的 listen 流 `listen-1` 断开：

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**展示内容:** 新的流有新的 ID 和新的确认，但
流未打开期间发生的写入，只能通过读取获取。
应将通知视为读取权威系统的提示，而不是更改
日志。

### 回复丢失时必须使用相同的操作键

摘自 [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
其中测试中继丢弃了对带键的 `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**的回复:** 展示内容 `T-0001` 这就是以真实 MCP 消息呈现的
过程。回复丢失前，写入 (已经执行。重试是一个新请求，) ID 为 4
但使用相同的
操作键，因此服务器会返回原始结果，而不是添加第二个任务。 `-32001` 是 Python SDK 自身的超时代码，并非规范错误。

## 运行故障注入练习

示例使用两个 SQLite 文件：一个代表操作存储，另一个代表
外部工单系统。两个文件之间没有跨文件事务。故障被注入在工单
提交之后、sidecar 记录完成之前。
。

直接调用的 Python 方法接受 `caller_id` 作为已认证的
服务器上下文的替代值。不要将 `caller_id` 添加到由模型控制的 MCP 输入
架构中。

运行测试之前，先预测结果：

| 路径 | 重试后的结果 | 工单数量 |
| --- | --- | --- |
| 盲目重试 | 创建 `T-0002` 在响应丢失后创建的工单数量 `T-0001` | 2 |
| 带保护的重试 | 查找并返回 `T-0001` | 1 |

安装 Python 3.13 及其标准 `sqlite3` 模块。请从仓库
根目录运行：

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

在 Windows 上，也可以在 PowerShell 中运行相同的命令；如有必要，将
`python` 替换为 `py -3.13`。该命令以 `Ran 6 tests` 和 `OK`.
结尾。它会创建临时 SQLite 文件，并在测试后将其删除。

如果找不到 Python，请安装 Python 3.13 并重新打开终端。如果
命令报告 `No module named 'sqlite3'`，请使用
包含 SQLite 的 Python 安装。如果没有找到测试，请检查当前目录是否为
`08-BestPractices/reliability-sidecars/python` ，然后重新运行该命令。

这六项测试表明：

1. 盲目重试会创建重复项；
2. 响应丢失并重启后，可以从持久化声明中恢复一个工单；
3. 经过验证的重试会复用已保存的结果；
4. 输入发生变化或外部证据相互冲突时会被拒绝；
5. 存在声明但没有外部证据时会安全地停止；并且
6. 并发声明只允许一个所有者，同时不会使已验证的结果倒退。

打开示例：

- [Python 实现](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [确定性测试](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

在测试文件中追踪 `test_guarded_retry_reconciles_after_response_loss` ：
找出第一次调用丢失响应的位置、重启后的 sidecar
复用密钥的位置，以及关于工单数量和最终状态的断言。将其与
进行比较 `test_naive_retry_repeats_a_committed_effect`。然后解释为什么为同一操作使用新的
密钥会破坏保护机制。

检查你的解释：创建工单后，第一次调用会留下持久化的 `claimed` 记录
。重启后的 sidecar 会通过相同的密钥找到工单，返回
，并记录 `T-0001`；工单数量保持为 `verified`。新密钥代表不同的操作，无法恢复该声明。
一。

现在追踪 `test_existing_claim_without_evidence_does_not_repeat_effect` 和
`test_same_key_with_different_input_is_rejected`。对于每种情况，记下
存储的状态或发生变化的输入、引发的异常，以及是否创建了第二张
工单。将你的记录与断言进行比较：不确定的声明会引发
异常 `OperationInProgress`，输入发生变化会引发 `OperationKeyConflict`,
，这两种情况都不能作为再次创建工单的理由。冲突测试还
会检查不匹配的外部证据是否会引发 `ReconciliationConflict`.

最后，设想一下你自己的写入操作如何通过操作密钥查找目标位置的
记录。如果目标无法确定操作是否已提交，请描述你将如何向
操作员说明结果尚不确定，而不是妄加猜测。
该示例有意省略了过期声明租约。生产环境中的接管

策略需要有时限的租约、原子化的所有权转移，以及执行前的另一次外部
检查。
可选的社区实现

## Agent Enhancer Utilities 是这种

应用层模式的一种社区实现。它的规划器会选择一种恢复方法，而它的
检查点会记录声明和结果不确定状态。领域工具或 MCP
服务器仍负责执行并验证实际操作。此服务不是
MCP 规范的一部分，也不是本课程所必需的。
课程概念

| Agent Enhancer 组件 | 重要限制 | 恢复计划 |
| --- | --- | --- |
| 不会调用领域工具 | `workflow-guard-planner` | 声明与恢复 |
| 保持 | `workflow-checkpoint` | `external_proof` 精确的 sidecar 重放 `false` |
| 使用单独的幂等密钥 | `lab.invoke_tool` | 验证实际操作 |
| 目标搜索 | 读取回查/由领域 MCP 负责 | 对于同一次 sidecar 调用的精确重试， |

会接受一个外层 `lab.invoke_tool` 。该密钥标识 sidecar 调用；它不是
`idempotency_key`工单使用的业务
密钥。 `operation_key` 带标签的公开契约和可选的联网示例见

此处：
Reliability Sidecar Contract v1

- [规划器与模拟领域示例](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [这些链接展示了应用层模式。它们并未声称托管服务符合 MCP](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

，检查点状态也绝不能算作
工单的外部证据。 `2026-07-28`生产环境检查清单
在首次尝试外部操作之前创建并保存操作密钥。

## 将密钥绑定到调用方、工具版本和规范化输入哈希。

- [ ] 拒绝在已有密钥下使用发生变化的输入。
- [ ] 通过共享存储中的原子操作确保只有一个所有者。
- [ ] 如果下游提供方支持幂等性，则将密钥传递给它。
- [ ] 在再次写入之前，先核实结果不确定的操作。
- [ ] 在整个重试时限内保留已验证的结果和证据。
- [ ] 如果无法安全地确定外部操作结果，则停止并交由人工审查。
- [ ] 总结与后续步骤
- [ ] 超时会导致写入结果未知。保持操作密钥不变，

## 核实目标位置的记录；如果证据缺失或

相互冲突，就停止。本地示例展示的是应用层恢复，而不是 MCP
端点或完整的生产实现。
上一页：
MCP 开发最佳实践

下一页： [案例研究](../README.md).
参考资料 [MCP 规范](../../09-CaseStudy/README.md).

## MCP

- [工具指南 `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP Tasks 扩展 `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [订阅](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` 取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` 变更日志](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [JSON-RPC 2.0 规范 `2026-07-28` 参考资料](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 规范](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
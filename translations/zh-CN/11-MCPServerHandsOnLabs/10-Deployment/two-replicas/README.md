# 在两个真实副本上运行相同的调用

> 本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本选修课扩展了 [实验 10：部署策略](../README.md)。你将启动
两个独立操作系统进程中的 MCP 服务器，在它们前面放置一个轮询代理
，并让它们共用一个存储。然后故意让其中一个服务器
发生故障，并检查调用方是否察觉不到。

想象一个有两位服务员和一个衣帽架的寄存处。你的号码放在
衣帽架上，而不在某位服务员的记忆里，因此任一位服务员都能取回你的
外套。服务员仍会检查号码是否属于你。如果一位服务员
去休息，另一位仍能从同一个衣帽架取衣服。

本地部分预计需要 45–60 分钟。Azure 部分为可选内容。

## 你将学到什么

- 为什么 2026-07-28 版服务器不需要会话亲和性，以及什么机制取代了它。
- 服务器签发的句柄如何始终绑定到创建它的调用方，并且在
  每个副本上都如此。
- 副本在提交后宕机时如何安全重试：使用新的 JSON-RPC
  `id`请求、相同的应用操作键，并且不产生重复副作用。
- 如何使用 W3C `traceparent` 追踪上下文 `_meta` 将不同副本中的跨度关联起来
  。
- 如何衡量冷启动和热启动延迟、每个副本的调用次数以及存储
  操作，然后将这些计数转换为成本 <em>估算</em>.
- 为什么长时间运行的 `subscriptions/listen` 流与无服务器环境的时间限制之间存在
  冲突。

## 先决条件

- 完成 [无状态请求和显式句柄](../../../03-GettingStarted/17-stateless-core/README.md).
  本实验会将其中的进程内副本迁移到真实进程中。
- 阅读 [订阅和变更事件](../../../03-GettingStarted/19-subscriptions/README.md)
  以便查看本实验后面的对照表。
- CPython 3.13.17 (课程指定版本) 以及 `mcp==2.3.0`。记录的运行结果
  来自 Windows 上的 CPython 3.13.14。
- 本地部分无需 Docker、云帐户、模型 API 或凭据。

## 各组件如何配合

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| 文件 | 作用 |
| --- | --- |
| `server.py` | 一个副本。无状态 Streamable HTTP `MCPServer` 采用 JSON 响应。工具 `create_basket`, `add_item`、以及 `view_basket`。将 bearer token 映射到主体，添加 `x-replica` 和 `x-replica-pid` 响应标头，并提供 `/healthz`. |
| `balancer.py` | 一个小型轮询反向代理。它绝不会将调用方固定到某个副本。如果无法连接，它会尝试下一个副本。如果请求已发送后副本宕机，它会返回 `502` 以及 `x-upstream-error: after-send`，因为它无法确定工具是否已提交。 |
| `fleet.py` | 在临时回环端口上启动两个副本和负载均衡器，等待 `/healthz` 在截止时间内就绪，并终止或重启副本。 |
| `client.py` | 运行场景，记录每个请求由哪个副本处理，安全重试，并打印测量结果。 |
| `cost_estimate.py` | 将测得的计数转换为带标签的成本估算。 |
| `test_two_replicas.py` | 七个用于验证不变量的测试。 |
| `Dockerfile`, `../infra/` | 可选的 Azure Container Apps 部署。课程作者未运行此部署。 |

负载均衡器是独立进程，而不是客户端侧的轮询逻辑。客户端侧
循环也可以自行选择副本，但这样客户端就会知道副本的存在，
而这正是现实中的负载均衡器会隐藏的信息。使用代理时，
客户端只会看到一个 URL，就像在 Azure 中一样。

## 运行

在仓库根目录中执行：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

在 macOS 或 Linux 上，使用 `python3` ，如果 `python` 不在你的 PATH 中。

### 预期输出

每次运行的进程 ID、端口、追踪 ID 和计时结果都不同。副本
顺序可能从 `B`开始。以下内容来自一次记录的运行：

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

每条 `[A#9:502 -> B#10:200]` 执行轨迹都会列出副本、JSON-RPC `id`请求，以及
每次尝试对应的 HTTP 状态码。Windows 上被终止进程的退出代码是
`1`。退出代码 `70` 来自一个测试钩子：它会在副本
提交后将其崩溃。

## 为什么不需要会话亲和性

该规范将 MCP 定义为无状态协议。在
[无状态性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
服务器 <strong>不应</strong> 要求客户端重复使用同一连接或
进程，并且跨请求的状态 <strong>必须</strong> 通过显式
标识符引用，客户端会在每个请求中传递该标识符。
[Streamable HTTP 传输](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
移除了协议级会话，因此没有 `Mcp-Session-Id` 可用于路由的会话 ID。

这样一来，代码只需完成两项工作：

1. **将状态保存在进程之外.** 两个副本都打开同一个 SQLite 文件。
   每次工具调用都会开启一个简短事务，写入操作使用
   `BEGIN IMMEDIATE`，因此两个进程不会交错执行未完成的写入。
2. **每次使用句柄时都进行授权.** `create_basket` 会返回一个
   不可预测的 `basket_id`句柄，存储还会记录其所有者主体。
   。 `view_basket` 和 `add_item` 会查询购物篮 <em>及</em> 其所有者。对于别人的购物篮，bob
   得到的回答与查询一个 `Basket unavailable` 不存在的购物篮时相同，因此错误不会确认句柄是否
   真实存在。
   。

由于这两项工作都由代码和数据承担，Azure Container Apps 中的
[会话亲和性](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
保持默认设置即可， `none`.

## 回收副本并保留状态

`fleet.kill("A")` 会结束副本 A 的进程。负载均衡器的连接尝试
会失败，因此它会将请求发送给 B，由 B 从存储中读取购物篮。
`fleet.restart("A")` 会启动一个新进程，具有新的进程 ID 和新的
端口，随后负载均衡器会收到新地址。重启后的 A 随即处理一个它从未见过创建过程的
购物篮。这就是横向扩展特性：没有任何副本
拥有任何状态。

## 重试时不产生重复副作用

危险的故障情形是：副本已提交，然后在
返回响应之前宕机。测试钩子会针对 `cheese` 调用精确模拟这一情况：

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

两条规则可确保重试安全：

- **每次尝试都使用新的 JSON-RPC `id` 请求 ID.** 请求 ID `id` 只会将响应与其请求配对。规范要求它与发送方仍在等待响应的任何请求 ID
  都不同，但它并不能说明操作是否
  已经执行。SDK 会为每次尝试分配新的
  请求 ID，因此不要 `id` 使用
  请求 ID `id` 来检测重复操作。
- **同一意图使用相同的操作键.** `add_item` 并
  `create_basket` 要求提供一个 `operation_key`操作键。存储会按主体记录每个键，并将参数指纹和结果与变更保存在同一
  事务中。使用相同参数重复请求时，会返回
  已存储的结果，并带有
  重放标记。使用 `replayed: true`不同 *参数重复请求时，会* 以
  拒绝请求。 `Operation key already used for a different request`.

`client.py` 只对只读工具或携带操作键的调用进行重试。
键和购物篮都会过期，因此存储大小有上限。

## 关联跨副本的追踪

该规范为 `traceparent`, `tracestate`标头以及 `baggage` 标头预留了
，用于 W3C Trace Context。 [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
。 `client.py` 会为整个操作使用一个追踪 ID，并为每次尝试生成一个新的跨度 ID： `cheese`
。

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

负载均衡器会记录其转发的追踪 ID，每个副本都会写入一行 JSON
`tool_call` 日志，包含 `trace_id`, `parent_span_id`, `jsonrpc_id`和
`operation_key`。在预期输出中，副本 A 记录了已提交的
尝试，副本 B 记录了重放；两者都属于追踪
`ba68082fee58d280957fa593d06a6a0d`。搜索该 ID 即可找到这两个跨度。
格式错误的 `traceparent` 会被忽略，副本会开始一条新的追踪。

本实验写入日志行，而不导出 OpenTelemetry 跨度，因此无需收集器
也能直接阅读。字段名称与导出器
发送的内容一致。

## 衡量延迟、调用次数和存储操作

延迟表为每个副本进程 *分别列出一行，*, 因此重启后的副本
会有新的一行：

- **启动时间（毫秒）**: 从生成进程到其 `/healthz`.
- **冷启动时间（毫秒）**: 该进程处理的第一个 MCP 请求。
- **热启动 p50（毫秒）**: 其余请求的中位数。
- <strong>请求数</strong> 和 <strong>存储操作数</strong>: 由客户端、每个副本的
  路由 `/stats` 以及日志行分别计数。测试会检查这
  三者是否一致。

这些是在单台机器上通过回环网络测得的数据。它们能显示时间花在了哪里，
例如解释器启动，但并不代表云端延迟。测试验证的是不变量，
而不是计时阈值：两个副本都处理过请求，并且状态得以保留。

## 根据测量结果估算成本

`cost_estimate.py` 是一项 <strong>估算</strong>, ，属于带标签的工程实践。它
不是账单、价目表或协议要求：

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

课程不附带价格，因为价格会变化且因区域而异。复制
示例文件 `prices.example.json` 到 `prices.json`相应位置，填写链接的 Azure 定价页面上的单价，
然后运行：

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

该估算使用与 `infra/main.bicep`匹配的 vCPU 和内存规格。它
不会扣除每月免费额度，因为该额度由订阅中的所有
应用共享。线性扩展会高估繁忙应用的计算成本；当
保留空闲副本运行时，又会低估成本，因此部署后应 `minReplicas` 与实际数据比较。
。

## 长时间运行的流与托管限制

短工具调用几乎适用于任何托管环境。 `subscriptions/listen` 流则
有所不同：它是一个响应保持打开状态的请求。

| 问题 | `subscriptions/listen` (协议) | Azure Container Apps | Azure Functions，HTTP 触发器 |
| --- | --- | --- | --- |
| 单个请求可以持续多久？ | 协议没有最长时限。流会一直保持打开状态，直到客户端取消、服务器结束流或传输连接关闭。 | 入口 [请求超时为 240 秒](https://learn.microsoft.com/azure/container-apps/ingress-overview)。高级入口在按量计费的专用工作负载配置文件上运行，其 [空闲请求超时为 4–30 分钟](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (，默认值为 4). | HTTP 触发的函数必须在 [230 秒](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) 内响应，适用于所有计划。超时后，调用方会收到 `502` 超时响应，而函数仍会继续运行。 |
| 单独的执行时限 | 无。 | 除入口限制外，每个请求没有单独限制。副本会运行到缩容为止。 | 函数超时：Consumption 默认 5 分钟，最长 10 分钟。Flex Consumption、Premium 和 Dedicated：默认 30 分钟。 |
| 流意外结束时会发生什么？ | 传输 [会关闭连接，但不会返回完成结果](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)。客户端可以重新连接，必须再次发送 `subscriptions/listen` 请求，并且应获取当前状态，因为错过的通知不会重放。 | 协议规则相同。缩容或新修订版本也可能结束打开的流。 | 协议规则相同，但这种情况发生得频繁得多。 |
| 是否适合本实验 | 不使用。此实验中的工具调用时间很短。 | 适合短调用。长流需要客户端实现断线重连并重新获取状态。 | 适合短调用。长时间运行的监听流不适合 HTTP 时限。 |

托管限制是平台事实。是否接受频繁重连属于
工程实践，而非协议要求。持续发送事件的流是否会被 240 秒的
Container Apps 限制中断，目前尚未在
此处验证。依赖这一行为之前，请在自己的部署中进行测试。

## 可选：以低预算部署到 Azure Container Apps

> [!IMPORTANT]
> **未经验证的部署.** 课程作者使用 Bicep CLI 0.49.2 编译并通过了 lint 检查，
> `infra/main.bicep` 但没有构建镜像，也没有
> 部署它。以下步骤会创建会产生费用的资源：一个 Basic
> 容器注册表、一个存储帐户、一个 Log Analytics 工作区，以及一个
> 容器应用。预算会发送警报，但不会阻止支出；成本
> 数据可能会延迟 8–24 小时。完成后请删除所有资源。

`infra/main.bicep` 可让部署保持精简：

- `minReplicas: 0` 默认情况下，应用 [缩容至零](https://learn.microsoft.com/azure/container-apps/scale-app)
  因此空闲时不会产生使用费用。
- `maxReplicas: 2`，这是模板允许的最大值。
- 会话亲和性 `none`，单修订模式，以及每个副本 0.25 个 vCPU 和 0.5 GiB
  内存。
- Log Analytics 每日摄取量上限和 30 天保留期。
- 每月预算，并在实际成本达到 50% 和 90%，以及
  预测成本达到 100% 时发送警报。
- 使用托管标识拉取映像，并将随机承载令牌作为
  机密传入。如果服务器绑定到环回地址之外，则拒绝使用公开示例
  令牌启动。

> [!WARNING]
> 模板会从 Azure Files 共享装载 SQLite 文件。这使
> 本练习只涉及一个活动组件，但在网络文件系统上运行 SQLite
> 仅适用于低并发场景，详见
> [SQLite 自己的指南](https://www.sqlite.org/useovernet.html)。对于实际
> 流量，请将相同的存储接口用于托管数据库。

使用 PowerShell 7 和 Azure CLI 进行部署。 `az acr build` 会在
Azure 中构建映像，因此无需 Docker：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

脚本会输出 MCP URL，并在你的 PowerShell 会话中设置 `TWO_REPLICAS_TOKEN` 和
`TWO_REPLICAS_BOB_TOKEN` ，但不会将它们打印出来。

要测量两个已预热副本，请仅在测量期间提高下限：

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

要测量冷启动，请等到应用缩容至零。缩容
会在冷却时间后发生，因此请使用
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
进行检查，然后再次运行客户端。它的第一个请求会包含副本启动时间。

副本名称来自 `CONTAINER_APP_REPLICA_NAME` 环境变量。
存储操作和跟踪关联信息来自
[Log Analytics 中的控制台日志](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

在 Azure 门户中测量实际成本：打开 <strong>成本管理</strong> > **成本
分析<strong>, 将范围设为你的资源组，并按 </strong>计量器**, 分组，使用
每日粒度。将结果与 `cost_estimate.py` 输出进行比较，并调整
你的假设。请预留一天时间等待数据到达。

删除所有资源：

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

第二条命令会在删除完成时输出 `false` 。

## 验证

从 `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

运行测试。预期结果： `7 passed`。每项测试都会启动一对独立的副本，因此
整个测试套件需要一两分钟。添加 `-s` 以查看延迟表。

| 标准 | 测试 |
| --- | --- |
| 调用会在两个进程之间交替进行；来自一个副本的句柄无需会话标头即可在另一个副本上使用 | `test_calls_alternate_and_handle_works_on_both_replicas` |
| 另一个主体在两个副本上都会被拒绝，而没有令牌的请求会得到 `401` | `test_other_principal_is_denied_on_either_replica` |
| 终止创建句柄的副本，在另一个副本上继续操作，重启该副本，并在两边读取相同状态；bob 仍然会被拒绝 | `test_recycling_a_replica_preserves_authorized_state` |
| 提交后发生崩溃时，使用新的 JSON-RPC `id` 和相同的操作键进行重试，且不会产生重复项目；如果使用不同参数重用该键，则会被拒绝 | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| 一个跟踪 ID 会关联负载均衡器和两个副本；格式错误的 `traceparent` 请求会启动新的跟踪 | `test_traceparent_correlates_spans_across_replicas` |
| 冷启动和预热延迟、每个副本的请求数以及存储操作都会被测量、以三种方式计数，并用于生成带标签的估算值 | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| 绑定到环回地址之外的副本会拒绝公开示例令牌 | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

检查一下自己：

- 为什么负载均衡器可以在连接错误时进行故障转移，却不能在它已经
  发送请求后进行故障转移？
- 如果重试时复用了操作键，却更改了
  项目，会出什么问题？
- 表中的哪些数字在 Azure 上会改变，哪些会
  保持不变？

## 来源出处

规范 (2026-07-28):

- [无状态性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  和 [`_meta` 跟踪上下文](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP 传输](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [订阅和取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`，以及 `streamable_http_app()` 配合
  `stateless_http=True` 和 `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` 携带客户端的 `_meta`，包括
  `traceparent`: `src/mcp/server/mcpserver/context.py` 和
  `src/mcp/server/context.py`.
- 每个请求一个新的 JSON-RPC `id` ： `src/mcp/shared/jsonrpc_dispatcher.py`.
- 一个 `502` 由负载均衡器返回的 `MCPError` ，错误代码为 `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure 相关内容，来源于 Microsoft Learn：

- [入口概述](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [会话亲和性](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  和 [环境入口设置](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [缩放规则和副本限制](https://learn.microsoft.com/azure/container-apps/scale-app),
  [运行状况探测](https://learn.microsoft.com/azure/container-apps/health-probes),
  和 [Azure Files 存储装载](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [计费和免费额度](https://learn.microsoft.com/azure/container-apps/billing)
  以及 [内置环境变量](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions 超时](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  和 [HTTP 触发器限制](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [创建预算](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  以及 [Log Analytics 每日上限](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- 价格： [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)和
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

课程作者使用 `infra/main.bicep` (Bicep CLI 0.49.2 编译并运行了 lint 检查，
没有警告，) 并且解析 `infra/deploy.ps1` 时没有错误。未经验证的内容包括：
模板的部署、映像构建、部署脚本的运行，
Azure Files 上的 SQLite 锁定、预算删除、KQL 查询、实际成本，
以及 Container Apps 或 Functions 如何处理长 `subscriptions/listen`
流。

## 接下来

返回 [实验 10：部署策略](../README.md)，或阅读
[扩展无状态 MCP 应用](../../../05-AdvancedTopics/mcp-scaling/README.md)
，了解生产环境模式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
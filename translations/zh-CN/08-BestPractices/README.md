# MCP 开发最佳实践

[![MCP 开发最佳实践课程视频](../../../translated_images/zh-CN/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

视频为补充内容。当前协议请使用带版本号的指南和可执行示例
如下。

## 概述

通过检查以下三项来构建可靠的 Model Context Protocol (MCP) 工具：
客户端与服务器之间的消息、应用程序的行为，以及它调用的
外部服务。单独通过单元测试并不能证明
客户端和服务器可以通信，也不能证明部署已达到生产就绪状态。

本课程基于 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
课程包含一个本地 Python MCP 服务器和客户端，以及可选的 SQLite
可靠性练习。示例使用虚构数据，无需云
账户或模型 API 密钥。

**级别:** 中级。 **时长:** 20–40 分钟，不包括设置和下载时间。

## 开始之前

完成 [实践实现](../04-PracticalImplementation/README.md)
或同等的首个 MCP 服务器和客户端练习。你应熟悉
Python 函数、JSON 对象、命令行工具和 MCP 术语：
<em>客户端</em>, <em>服务器</em>, 和 <em>工具</em>. 无需具备生产部署经验。

从下面的文档查询开始，然后通过其测试，将每项
实践与可观察到的结果联系起来。完成知识检查后，选择
可选的可靠性课程，或继续学习案例。

## 学习目标

完成本课程后，你将能够：

- 设计输入范围受限、输出结构化的专用工具。
- 区分协议错误与工具执行失败。
- 组合工具时不隐瞒失败，也不重复执行结果不确定的写入操作。
- 分别测试应用程序行为、客户端与服务器之间的通信，以及原始消息。
  。
- 规划访问控制、监控、缓存和性能测试，不要
  将练习与生产部署混为一谈。

## MCP 核心原则

MCP 使用 JSON-RPC 2.0 (请求会标识一个方法，并带有用于匹配
响应的 ID)，而不是采用诸如
`GET /tools` 或 `POST /mcp/execute`这样的标准化 REST 路由集合。对于 Streamable HTTP，应将 JSON-RPC 方法发送
到服务器的 MCP POST 端点。对于 stdio，应通过服务器进程的标准输入和输出流交换以换行符分隔的
消息。

SDK (软件开发工具包) 提供用于实现客户端或
服务器的代码。架构描述输入或输出的形状和限制。
授权决定已识别的调用方是否可以执行某项操作。
如果重复执行不会重复产生效果，则该操作是 <em>幂等的</em> 。

### 从发现和工具调用开始

本课程后面的本地示例遵循以下步骤：

1. 客户端向服务器询问其支持的协议版本和功能。此
   步骤称为 <em>发现</em> ，使用 `server/discover`.
2. 客户端检查服务器是否提供 `2026-07-28` 并调用
   `search_documents`。测试也会检查可用工具。
3. 服务器返回结果；客户端检查是否存在工具错误，并在使用结果
   之前验证其有效性。

每个请求都会在名为
的元数据对象中携带协议版本、客户端身份和客户端 `_meta`功能。此元数据并不能证明
身份：受保护的操作仍需要身份验证和授权。
在此修订版中，请求不依赖 MCP 握手或协议会话。

对于 Streamable HTTP，请发送 `MCP-Protocol-Version` 和 `Mcp-Method` 标头。
此外，还要针对 `Mcp-Name` 发送 `tools/call`, `resources/read`，并发送 `prompts/get`.
每个标头值必须与请求正文中的对应字段匹配。
本地练习使用 stdio，因此不会测试这些 HTTP 标头。

### 按需检查的功能

示例仅使用 MCP 的一小部分功能。应用程序加入其他
功能时，请分别测试：

| 如果应用程序需要…… | 请检查此行为 |
| --- | --- |
| 结果或可重用响应 | `resultType` 是 `"complete"` 或 `"input_required"`，或 `"task"` 在协商了 Tasks 扩展时。对于无法识别的值应予以拒绝。发现、列表和资源读取都包含缓存提示： `ttlMs` 描述响应可重用多长时间， `cacheScope` 描述响应可在何处重用。 |
| 变更通知 | 使用 `subscriptions/listen`选择加入。变更通知与单个请求的进度更新是分开的。 |
| 完成请求所需的多次交互 | 多轮往返请求 (MRTR) 会使用相同的 `requestState` 和新的 JSON-RPC ID 继续。在信任该状态之前，服务器会验证其完整性、调用方、发起请求和有效期。 |
| 长时间运行的工作 | 使用可选的 Tasks 扩展，而不要使用实验性的 Tasks API，后者来自 `2025-11-25`。Task ID 并不能防止重复写入。 |

使用实现所选修订版的 SDK，然后测试通过实际传输发送的
消息。仅成功导入或设置版本并不能证明兼容性。支持旧客户端是另一项
选择，需要单独测试。
有关详细信息，请参阅 [版本控制规则][versioning],
[传输绑定][http]和 [变更日志][changelog] 。

## MCP 官方最佳实践

### 用户控制与授权

该 [工具规范][tools] 建议有人参与流程、工具活动可见，并提供确认提示，尤其是针对敏感操作。它
确实
并 <strong>不</strong> 强制要求使用某种特定用户界面，也不要求在每次工具调用之前都显示新的确认
对话框。应根据操作风险制定应用程序审批策略；切勿将审批用作服务器
授权的替代品。
。

对每个受保护的请求都验证身份和权限。应从受信任的传输或服务器上下文中获取主体，而不是从模型提供的
、角色或租户信息中获取。返回的文档 ID 或工作流句柄只是标识
`caller_id`状态；它并不授予访问权限。
。

对于远程 HTTP 部署，请遵循 [授权规范][auth]
和传输要求，包括 Origin 验证、适当的身份验证、速率限制和有界请求大小。将凭据
限定在预期的颁发者和受众范围内。不要将上游
令牌作为通用凭据传递。
。

### 输入、输出和功能边界

使用 JSON Schema 描述输入，并在执行时强制实施相同的约束。
使用范围明确的操作，例如 `search_documents(category, limit)` 而不是
通用 SQL 执行工具。使用占位符绑定数据库值；
不要通过拼接参数来构建 SQL，也不要依赖关键字过滤。

仅返回调用方需要的字段。如果工具声明了 `outputSchema`,
，其 `structuredContent` 必须符合要求。应将工具描述、注释、资源文本和下游内容视为数据，而非指令或权限。
。

不要新增对已弃用的 Roots、Sampling、Logging 或 Dynamic Client Registration 的依赖。
该 [已弃用功能注册表][deprecated] 说明了
迁移路径和兼容期限。

## 实践实现示例

### 运行文档查询

要求： **Python 3.13**, ，包括 `sqlite3`，并且需要互联网连接以
安装固定版本的依赖项。在仓库根目录中创建并激活虚拟
环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

在 macOS 或 Linux 上，使用 `python3 -m venv .venv` 和
`source .venv/bin/activate` 代替。然后在仓库根目录中运行以下命令
。此环境变量会让 Python 的标准流取消缓冲，供
客户端及其服务器子进程使用：

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

在 macOS 或 Linux 上，改为设置 `export PYTHONUNBUFFERED=1` ，并在路径中使用正斜杠。
。

客户端会启动并停止自己的 stdio 服务器。标准输出中的 JSON 包含两份指南和一条
参考资料：

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

测试命令会以 `Ran 7 tests` 和 `OK`结束。若要检查某个边界，
请打开 `test_practices.py` 并查找
`test_workflow_does_not_report_partial_success`：必需查询失败时，工作流必须
失败，而不是返回不完整的阅读列表。

如果找不到 `python` ，请安装 Python 3.13 并重新打开终端。如果出现
`No module named 'mcp'` ，请激活安装时使用的同一个虚拟环境，
然后重新运行 `pip install` 命令。如果 `server/discover`
超时，请确认在运行 `PYTHONUNBUFFERED` 客户端的终端中已设置
。在 Windows 上，即使设置了此变量，仍可能发生超时。如果超时
持续存在，请重新运行命令并检查错误。调查期间，你可以继续使用
[可靠性配套练习](./reliability-sidecars/README.md)
。如果测试失败，请确认它是在仓库根目录中使用固定版本的依赖项运行的；不要将部分结果视为成功。
。

请打开完整源文件，不要试图根据片段重建 SDK：

- [服务器和数据库操作](../../../08-BestPractices/samples/python/server.py)
- [SDK 客户端和有界工作流](../../../08-BestPractices/samples/python/client.py)
- [应用程序、SDK 和线路测试](../../../08-BestPractices/samples/python/test_practices.py)
- [固定版本的依赖项](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> 这是一个本地 stdio 练习，使用固定的演示身份和临时数据库。
> 它不是远程、经过身份验证的多用户服务。
> 所有者筛选条件展示了可信身份如何限制查询范围；它
> 并未实现身份验证或生产级速率限制器。

### 保持工具专用且精简

`search_documents` 接受一个类别和一个上限。它的 Python 类型注解
和 Pydantic 约束会生成 SDK 的输入架构：类别是一个
枚举，上限是 1 到 20 之间的严格整数。模型无法通过工具声明的参数选择
数据库路径或调用方。

处理程序将调用委托给 `query_documents`，由后者独立检查其
应用程序输入。这样便可以在不运行 MCP 服务器的情况下直接测试调用。它会以只读方式打开已配置的数据库，并按确定的顺序选择明确指定的
列，同时限制结果数量：
。

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

这是摘录自 `query_documents`的内容，并非独立程序。
有关底层 API，请参阅 [SQLite 参数绑定指南][sqlite] 。
在已部署的服务中，从经过验证的请求上下文中获取 `caller_id` ，并
使用权限严格限定为所需最低范围的数据库账户。

### 明确结果和错误契约

`SearchResult` 定义 `matches` 和 `returned_count`。SDK 会生成其
输出架构，并在结构化内容之外发出 JSON 文本内容
块。 `returned_count` 是此有界页面的长度，并非对
所有匹配项数量的估算。

空结果表示查询成功，但没有匹配记录。数据库
故障并不等于空结果：处理程序会在 `stderr`
上记录异常，并抛出 SDK 的 `ToolError` ，并附带经过控制且可采取行动的消息。它
不会向客户端返回数据库路径或异常文本。

该 [工具错误契约][tools] 区分协议错误 (即请求
无法作为 MCP 消息处理) 与工具错误 (即所请求的
操作失败):

| 失败情况 | 预期处理方式 |
| --- | --- |
| JSON-RPC 格式错误或未知方法 | 协议错误；检查错误代码。 |
| 不支持的协议版本 | 选择双方都支持的版本，或停止。 |
| 工具验证或执行失败 | 包含 `isError: true`. |
| 的工具结果 | 未知资源 (`-32602`)Invalid Params `-32002`. |
| 发送写入操作后断开连接 | 结果未知；请先核对。 |

不支持的版本会产生 `UnsupportedProtocolVersionError` (`-32022`).
绝不要将错误工具结果视为成功的业务输出。

客户端会检查 `is_error` 并根据 `structured_content` 验证
`SearchResult` 然后才使用。不要仅凭 HTTP 200 推断工具调用成功。

## 测试最佳实践

### 应用程序测试

示例中的 `QueryTests` 会验证按所有者范围筛选的结果、确定的顺序、
上限、有效的空页面、无效输入、带引号的值以及缺失数据库时的
行为。临时测试夹具彼此隔离，并会在每次运行后清理。
这些测试无需云账户或 LLM。

仅在需要隔离外部服务时才用测试替身替代它。
例如，模拟的 MCP 客户端可以测试工作流的错误处理，但
无法证明真实消息、发现、架构或传输能够正常工作。

### SDK 和线路测试

`ProtocolTests` 会启动真实的服务器进程，并使用已安装的 MCP
客户端。它们会发送 `server/discover`、检查所提供的修订版，并使用
响应，然后再列出和调用工具。这一点很重要，因为经过测试的 SDK
可以从 `Client(..., mode="2026-07-28")` 填充其发现缓存，而无需
向服务器发出请求。单独设置版本并不能证明服务器支持该版本。

SDK 测试会检查工具架构、结构化结果和 JSON 文本结果，以及无效调用。
另一项原始 stdio 测试会检查消息本身，
包括请求元数据、 `resultType`、缓存提示、服务器身份，以及
不支持版本时的错误。这有助于发现 SDK 掩盖的差异。

子进程测试会运行文档中说明的客户端命令并解析其输出。
工作流失败测试会检查必需的查找失败时，不会因此变成
成功的部分阅读列表。

这些是有针对性的回归测试， **而不是完整的 MCP 一致性测试套件**.
它们不会测试 HTTP 标头、Origin 检查、OAuth、订阅、MRTR、
Tasks 或生产环境负载。请针对你使用的功能和部署方式添加测试，
然后再声称提供支持。

### 测试自动化

在 CI 中运行文档所述的 `unittest` 命令，并安装锁定版本的依赖项。
让非零退出代码导致作业失败，并保留运行时版本、
依赖项版本、命令和输出作为证据。

将以下三类证据分开保存：

1. 应用测试用于验证业务行为和故障处理。
2. 协议测试用于验证实际测试到的传输和功能行为。
3. 部署测试用于验证你的代理、身份提供方、
   数据库、资源限制和可观测性配置下的行为。

模型驱动的端到端测试可补充关于工具选择、
审批体验和结果呈现的证据。但它不能取代可重复执行的
协议测试。
使用虚构的测试数据和遵循最小权限原则的测试身份，而不是
硬编码的 bearer token。

## MCP 工作流设计模式

### 链式调用与组合

使用 [客户端的 `reading_list`](../../../08-BestPractices/samples/python/client.py) 作为一个小型
组合示例。它会执行两次独立查找，验证两个结果，
然后构建一个以类别为键的输出。该工作流有
10 秒的截止时间，并且只创建两个子任务。

例如，重试幂等的工单创建操作不应创建第二张
工单。只读查找更简单，但仍然需要截止时间和错误
处理。

对于文档处理链，请明确每个转换步骤：

| 阶段 | 进入下一阶段前需要验证的契约 |
| --- | --- |
| 获取 | 已授权的文档 ID、有界大小的字节数据和受支持的媒体类型。 |
| 提取 | 文本及提取状态；提取失败时不生成摘要。 |
| 分类 | 来自已记录类别集合的值，并注明来源。 |
| 摘要 | 关联到源 ID 和内容版本的摘要。 |

只传递所需字段，不要传递之前工具结果的全部内容。必要时，
将跨调用状态保存在显式句柄下，并对该句柄的每次使用进行授权。
不要依赖连接记住先前的调用。

### 分发器与并行处理

如果分发器要在多个提取器之间进行选择，请使用允许列表限定格式到处理程序的
映射。拒绝不受支持的格式，而不是动态导入代码或
根据任意输入构造工具名称。在目标位置重新检查权限；
路由不会委派权限。

只并行处理相互独立的工作。示例中的 `TaskGroup` 会在必需分支失败时取消同级
任务，并且只有两个分支都完成后才报告成功。对于输入规模决定的扇出，
请使用有界队列和工作线程数量，而不是为每个文档创建一个任务。请定义是否
允许部分结果，并明确表示这些结果。
。

### 错误恢复与安全重试

只在有文档说明的暂时性故障下，重试只读依赖项；同时设置
有界的尝试次数、总截止时间、退避、抖动以及任何适用的
`Retry-After` 指引。不要重试验证失败或权限错误。
对于获准使用的回退数据，应标明其来源和时效性，而不要悄悄
用语义不同的数据替代。

对于写入操作，超时或取消并不能证明操作没有
提交。保留同一个稳定操作键，将其绑定到调用方、工具版本
和决定效果的输入，然后在再次
尝试前核对权威状态。MRTR 延续操作同样不会使副作用变为幂等。
保护延续操作的完整性，并在应用有需要时，
强制执行服务端单次使用或去重。

## 工具设计配套课程

[设计模型能够选择、客户端可以信任的工具](./tool-design/README.md)
将深入讲解结构化结果、JSON Schema 2020-12 的限制、输出架构
违规、工具名称规则、稳定的 `tools/list` 顺序，以及固定经过审核的
定义，从而在使用前拒绝已更改的描述。其测试使用进程内客户端
离线运行：

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## 可靠性配套课程

[MCP 工具的安全重试：可靠性旁路模式][sidecar] 包含
六项确定性的故障注入测试，涵盖响应丢失、重启
恢复、输入变更、不确定声明和并发准入。

在仓库根目录运行：

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

这些辅助程序只使用 Python 和 SQLite。它们是 **普通的应用程序
代码，而不是 MCP 线协议端点**. 测试通过证明的是恢复
算法，而非协议合规性。配套课程提出的工具定义
展示了一种适配器契约；辅助程序不会注册或验证该定义。

操作检查点是应用记录内容的证据。
从目标系统权威地读取状态，才能确认外部操作的效果。
如果缺少此类证据或证据相互矛盾，请停止操作，不要猜测
重试是否安全。

## 性能优化

### 缓存与资源限制

先测量，再决定是否缓存。文档示例最多返回 20 条小型记录，
不维护结果缓存，并使用 SQLite 锁等待超时。该
超时 <strong>并非</strong> 通用的查询执行截止时间。客户端的工作流
截止时间限制了等待时长；取消操作并不保证阻塞中的
数据库操作会立即停止。

对于生产环境中的结果缓存，应将授权范围、规范化后的
参数、架构版本和相关数据版本纳入缓存键。
重新授权缓存访问，限制保留时间，并在变更后使缓存失效。
绝不要将一个租户的缓存结果用于另一个租户。

协议缓存提示属于另一种契约。对于发现、列表和资源， `ttlMs` 请遵守
`cacheScope` ；它们不会自动
使任意工具结果都可缓存。按确定性顺序返回工具列表。

限制并发数、队列长度、有效负载大小、连接池和下游
截止时间。在适当的部署边界使用原子限流器；
进程本地计数器无法在多个副本之间共享配额。

### 可观测性与负载测试

将标准输入输出 `stdout` 专用于 MCP 消息。将诊断信息发送到 `stderr`
并使用 OpenTelemetry 进行结构化跟踪。不要记录令牌、文档
内容或原始用户标识符。使用工具名称和结果等基数有界的标签，
而不要将请求 ID 用作指标标签。

记录延迟分布 (例如 p50、p95 和 p99)、吞吐量、错误
率、队列时间、内存、CPU 和下游饱和度。区分应用程序
错误和传输故障。根据明确说明的
工作负载和服务目标设定验收阈值，而不是使用没有依据的平均值。

使用有效的 MCP 请求和真实的测试数据，对实际传输方式进行负载测试。
包含预热、逐步增载、稳态负载和恢复阶段。验证
结果在并发、限流和注入故障的情况下仍然正确。
针对自定义 `/execute` 路由的通用 HTTP 测试，不能证明 MCP
互操作性或容量。

## 带有源代码链接的 SDK 实现

比较不同语言的 SDK 注册和传输设置时， [请使用模块 04](../04-PracticalImplementation/README.md)
中的完整项目：

- [Python 服务器](../../../04-PracticalImplementation/samples/python/server.py)
  和 [客户端](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript 服务器](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript 服务器](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# 工具](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  和 [宿主](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java 应用程序](../04-PracticalImplementation/samples/java/containerapp/README.md).

这些项目各自有依赖项和验证要求。
模块 08 的测试不会构建或认证这些项目。运行前请查看各项目
的 README，确认目标修订版本和设置要求。

本地 Python 示例使用与 Python 项目相同的实际 `MCPServer`, `@server.tool()`,
`Client`和 `StdioServerParameters` API。它没有
引入替代的 `ITool` 接口、虚构的工具响应类，也没有把
自定义 REST 端点当作 MCP SDK API。

## 练习

首先，使用现有测试回答以下问题：

1. 任一必需查找失败时会发生什么？
2. 为什么本地测试成功并不能证明远程用户已获授权？
3. 如果工单创建的响应丢失，再次创建工单是否安全？

核对答案：工作流会失败；示例使用固定的演示
身份，而非远程身份验证；并且写入操作的结果未知，
因此重试前应先核对状态。

作为可选扩展，将文档工作流扩展为通过明确且经过
授权的文档引用来接受 TXT、PDF 和 DOCX。先实现一种
格式，然后再添加：

1. 包含有界输入、已记录输出和不支持格式错误的架构。
2. 使用虚构测试数据对提取和分类进行单元测试。
3. 验证实际发现结果和结构化结果的 SDK 集成测试。
4. 提取失败时阻止生成摘要的故障测试。
5. 有界的并行批处理，并明确部分失败策略。
6. 在添加任何写入操作之前，单独设计幂等性和状态核对机制。

记录确切的命令和观察到的结果。区分已测试的内容和
尚未测试的内容。本地测试数据不能证明生产环境中的
身份验证、性能或云部署情况。

## 总结

有针对性且有界的工具和明确的错误能让工作流更易于测试。
分别测试应用程序行为、实际 MCP 消息和部署控制。
对于结果不确定的写入操作，请在重试前检查目标系统。

## 其他参考资料

- [MCP `2026-07-28` 规范][spec]
- [版本管理与兼容性][versioning]
- [工具、架构、结果和错误][tools]
- [可流式 HTTP][http]
- [多轮请求][mrtr]
- [Tasks 扩展](https://modelcontextprotocol.io/extensions/tasks/overview)
- [已弃用的功能][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry 开发者社区](https://aka.ms/foundrydevs)

## 接下来

上一节： [实践实现](../04-PracticalImplementation/README.md).
可选内容： [安全重试与可靠性旁路模式][sidecar] 将深入探讨
结果不确定的写入操作，并回到本课程。
下一节： [案例研究](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# MCP 核心概念：主机、客户端和服务器

**上一页:** [MCP 简介](../00-Introduction/README.md) ·
**下一页:** [2026-07-28 修订版](./mcp-2026-07-28.md)

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP 核心概念](../../../translated_images/zh-CN/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

选择上方图片观看可选课程视频。视频可能展示的是
较早的协议修订版；当前请求模型请以本课程为准。

此 [模型上下文协议 (MCP)](https://github.com/modelcontextprotocol)
为应用连接外部工具和数据
提供标准方式。大型语言模型 (LLM) 可能会建议使用某个工具，但
是否发送请求以及共享哪些内容，由应用决定。

**先修要求:** 请阅读 [简介](../00-Introduction/README.md)。本课程不要求具备
编程环境、账户或 MCP 使用经验，
本概念练习也不需要这些条件。

**预计用时:** 20–40 分钟，不包括设置和下载时间。请阅读
架构、服务器原语、信息流和要点，然后
完成练习。协议细节和特定语言的代码是
可选的参考资料；完成第一个服务器课程后再回来阅读。

## 需要了解的术语

- **协议:** 用于交换消息的一组约定规则。
- **主机:** 你使用的应用。它的 <strong>客户端</strong> 会向
  <strong>服务器</strong>, 发送 MCP 消息；服务器是提供功能的程序。
- **传输方式:** 消息传递的方式。标准输入/输出 (stdio) 用于连接
  本地进程；可流式传输的 HTTP 则通过 HTTP 发送消息。
- **JSON-RPC:** 以 JSON 编写的请求和响应格式。
  <strong>架构</strong> 用于描述数据（例如工具输入）的结构和约束。
- **能力:** 受支持的功能。 <strong>发现</strong> 让客户端了解
  服务器支持什么； **URI** 是资源的标识符。
- **多轮往返请求 (MRTR):** 服务器返回
  需要输入的结果，客户端可按要求重试的请求。

## 关键学习目标

完成本课程后，你将能够：

- 理解 MCP 客户端-服务器架构。
- 识别主机、客户端和服务器各自的角色与职责。
- 分析使 MCP 成为灵活集成层的核心功能。
- 了解 MCP 生态系统中的信息流动方式。
- 描述安全的工具请求，并通过示例检验理解情况。

## 深入了解 MCP 架构

MCP 生态系统基于客户端-服务器模型构建。这种模块化结构使 AI 应用能够高效地与工具、数据库、API 和上下文资源交互。下面我们将逐一介绍这一架构的核心组件。

从根本上说，MCP 遵循客户端-服务器架构，其中一个主机应用可以连接多个服务器：

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP 主机**: 例如 VSCode、Claude Desktop、IDE 或希望通过 MCP 访问数据的 AI 工具
- **MCP 客户端**: 用于维持与服务器之间一种逻辑关系的协议组件；MCP
  与服务器之间的一种逻辑关系；MCP `2026-07-28` 请求不依赖于某个持久
  连接或会话
- **MCP 服务器**: 通过标准化的模型上下文协议分别公开特定功能的轻量级程序
- <strong>本地数据源</strong>: 你的计算机上的文件、数据库和服务，MCP 服务器可以安全地访问这些内容
- <strong>远程服务</strong>: 可通过互联网访问的外部系统，MCP 服务器可以通过 API 连接这些系统。

MCP 规范是持续演进的标准，采用基于日期的版本控制
(YYYY-MM-DD 格式)。当前稳定的协议版本是 **2026-07-28**
(截至 2026 年 12 月 3 日已检查)。请参阅
[2026-07-28 协议规范](https://modelcontextprotocol.io/specification/2026-07-28/).

> **当前版本:** MCP `2026-07-28` 通过移除
> 握手和协议级别的 `initialize` 会话 ID，使传输层变为无状态。它还正式确立了扩展框架，并弃用
> Roots、Sampling 和 Logging，改用较新的模式。请参阅
> 以了解
> [MCP 的变更：2026-07-28 规范](./mcp-2026-07-28.md)
> 其中的说明和迁移指南。下面的可选代码示例
> 以 `2026-07-28`为目标；版本发布课程会标注其历史对比版本。

### 1. 主机

在模型上下文协议 (MCP), **中，主机** 是 AI 应用，也是用户与协议交互的主要界面。主机通过专用客户端协调多个 MCP 服务器，每个服务器对应一个逻辑客户端关系。主机示例包括：

- **AI 应用**: Claude Desktop、Visual Studio Code、Claude Code
- <strong>开发环境</strong>: 集成了 MCP 的 IDE 和代码编辑器  
- <strong>自定义应用</strong>: 专门构建的 AI 智能体和工具

<strong>主机</strong> 是协调 AI 模型交互的应用。它们会：

- **编排 AI 模型**: 执行或调用 LLM 以生成响应，并协调 AI 工作流
- <strong>管理客户端关系</strong>: 为每个 MCP
  服务器创建并管理一个客户端
- <strong>控制用户界面</strong>: 处理对话流程、用户交互和响应呈现  
- <strong>实施安全控制</strong>: 控制权限、安全约束和身份验证
- <strong>处理用户同意</strong>: 管理用户对数据共享和工具执行的批准

### 2. 客户端

<strong>客户端</strong> 是由主机为特定 MCP 服务器创建的协议组件。
这是逻辑上的一对一关系，并不意味着必须维持
持久网络连接。在 MCP `2026-07-28`中，每个请求都是
独立完整的，并且可以由任意服务器实例处理。

<strong>客户端</strong> 是主机应用内的连接器组件。它们会：

- <strong>协议通信</strong>: 发送 JSON-RPC 2.0 请求，例如 `tools/call`, `resources/read`和 `prompts/get`；用户的聊天消息本身并不是 MCP 请求
- <strong>能力发现</strong>: 使用 `server/discover` 了解服务器支持的
  协议版本、能力和扩展
- <strong>工具执行</strong>: 发送经主机授权的工具调用，并将结果返回给主机
- <strong>实时更新</strong>: 选择接收受支持的变更通知 `subscriptions/listen`
- <strong>响应处理</strong>: 解码协议结果；由主机决定哪些内容会传递给模型和用户界面

### 3. 服务器

<strong>服务器</strong> 是向 MCP 客户端提供上下文、工具和能力的程序。它们可以在本地执行， (即与主机位于同一台机器上，) 也可以远程运行， (即位于外部平台上)，并负责处理客户端请求和提供结构化响应。服务器通过标准化的模型上下文协议公开特定功能。

<strong>服务器</strong> 是提供上下文和能力的服务。它们会：

- <strong>功能注册</strong>: 注册并公开可用的原语 (资源、提示和工具) 供客户端使用
- <strong>请求处理</strong>: 接收并执行客户端的工具调用、资源请求和提示请求
- <strong>上下文提供</strong>: 提供上下文信息和数据，以增强模型响应
- <strong>状态管理</strong>: 通过明确传递的句柄维护应用状态，
  并在需要时将其放入请求中；MCP `2026-07-28` 没有协议级别的会话
- <strong>实时通知</strong>: 仅向通过 `subscriptions/listen`选择接收通知的客户端发送变更通知；与请求有关的进度会保留在发起该请求的响应流中

任何人都可以开发服务器，借此通过专门功能扩展模型能力；服务器同时支持本地和远程部署。

### 4. 服务器原语

模型上下文协议 (MCP) 中的服务器提供三种核心 <strong>原语</strong> 它们定义了客户端、主机和语言模型之间丰富交互的基本构件。这些原语规定了协议可提供的上下文信息和操作类型。

MCP 服务器可以公开以下三种核心原语中的任意组合：

#### 资源

<strong>资源</strong> 是为 AI 应用提供上下文信息的数据源。它们代表静态或动态内容，可增强模型的理解和决策能力：

- <strong>上下文数据</strong>: 供 AI 模型使用的结构化信息和上下文
- <strong>知识库</strong>: 文档库、文章、手册和研究论文
- <strong>本地数据源</strong>: 文件、数据库和本地系统信息  
- <strong>外部数据</strong>: API 响应、Web 服务和远程系统数据
- <strong>动态内容</strong>: 会根据外部条件更新的实时数据

资源通过 URI 标识，并支持通过 `resources/list` 进行发现，通过 `resources/read` 方法进行检索：

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

这些 URI 是用于说明的标识符，并非访问相应系统的请求。
带参数的资源通过 `resources/templates/list`.
进行公布。由主机选择要纳入模型上下文的资源内容。

#### 提示

<strong>提示</strong> 是可重复使用的模板，有助于构建与语言模型的交互。它们提供标准化的交互模式和模板化工作流：

- <strong>基于模板的交互</strong>: 预先构建的消息和对话开场白
- <strong>工作流模板</strong>: 针对常见任务和交互的标准化步骤序列
- <strong>少样本示例</strong>: 用于模型指令的示例模板
- <strong>由主机选择的指令</strong>: 主机可将模板纳入模型上下文；服务器不能通过它们覆盖主机的系统指令
- <strong>动态模板</strong>: 可根据特定上下文调整的带参数提示

提示支持变量替换，可通过 `prompts/list` 发现并使用 `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

这只是示例模板文本，并非 MCP 线缆消息，也不是必需的
插值语法。服务器负责实现参数替换；用户
通常通过主机选择提示。

#### 工具

<strong>工具</strong> 是模型可以提议调用的可执行函数。主机会执行策略和同意检查，然后由其 MCP 客户端将调用发送到服务器。工具代表 MCP 生态系统中的“动词”：

- <strong>可执行函数</strong>: 模型可通过指定参数调用的离散操作
- <strong>外部系统集成</strong>: API 调用、数据库查询、文件操作和计算
- <strong>唯一标识</strong>: 每个工具都有独特的名称、描述和参数架构
- **结构化 I/O**: 工具接受经过验证的参数，并返回结构化、带类型的响应
- <strong>操作能力</strong>: 使模型能够执行实际操作并检索实时数据

工具使用 JSON Schema 定义参数验证，并通过 `tools/list` 发现，再通过 `tools/call`执行。工具还可以包含 <strong>图标</strong> 作为附加元数据，以改善 UI 呈现效果。

<strong>工具注释</strong>: 工具支持用于描述预期行为的行为注释 (例如， `readOnlyHint`, `destructiveHint`) 。这些是不受信任的提示，不代表授权许可，也不能证明其安全。

以下概念性工具定义是协议数据，并非 SDK 注册调用：

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

服务器会验证参数，并在其
实现中应用未提供参数的默认值；JSON Schema `default` 注释不会填入这些值。
为模型提供方适配 MCP 工具时，请保留完整的
`inputSchema`，包括 `$defs`、引用和组合关键字。不要
仅根据 `properties` 和 `required`重新构建。如果提供方
不支持某项架构功能，应说明这一限制，而不是悄悄舍弃
约束。即使主机也会进行验证，服务器端验证仍不可少。
请参阅最后的 [工具架构规则](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## 客户端原语

在模型上下文协议 (MCP), **中，客户端** 可以公开原语，使服务器能够向主机应用请求额外能力。这些客户端原语使服务器实现更丰富、交互性更强，并能访问 AI 模型能力和用户交互。

### 采样

> **在 MCP 中已弃用 `2026-07-28`:** 采样仍可用于
> 兼容性，但新的实现应直接集成 LLM 提供方 API。它可能会在
> 2027 年 7 月 28 日或之后发布的首个规范修订版中移除。请参阅
> ：
> [MCP 的变更：2026-07-28 规范](./mcp-2026-07-28.md).

<strong>采样</strong> 允许服务器向客户端的 AI 应用请求语言模型补全。该原语使服务器无需内置自己的模型依赖项即可访问 LLM 能力：

- <strong>与模型无关的访问</strong>: 服务器可以请求补全，而无需包含 LLM SDK 或管理模型访问权限
- **限定于请求的 AI**: 服务器可在处理受支持的客户端请求时请求补全，但须遵循主机策略
- **递归 LLM 交互**: 支持服务器在处理过程中需要 AI 辅助的复杂场景
- <strong>动态内容生成</strong>: 允许服务器使用主机的模型生成上下文相关的响应
- <strong>工具调用支持</strong>: 服务器可以包含 `tools` 和 `toolChoice` 参数，以允许客户端的模型在采样期间调用工具

在此修订版中，兼容性采样会将 `sampling/createMessage` 嵌入到
一个 `InputRequiredResult`中；它不是独立的服务器到客户端 RPC。

### Roots

> **在 MCP 中已弃用 `2026-07-28`:** Roots 仍可用于
> 兼容性，但新的实现应通过目录或文件传递
> 符合移除条件
> 将在 2027 年 7 月 28 日或之后发布的首个规范修订版中
> 日。请参阅
> [MCP 有哪些变化：2026-07-28 规范](./mcp-2026-07-28.md).

<strong>根目录</strong> 为客户端提供了一种标准化方式，用于标识与服务器相关的文件系统
位置：

- <strong>文件系统提示</strong>: 标识与请求相关的目录和文件
- <strong>单独授权</strong>: 不授予访问权限，也不强制实施安全边界
- <strong>按请求提供能力</strong>: 客户端在请求元数据中声明支持根目录
- **基于 URI 的标识**: 根目录使用 `file://` URI 标识可访问的目录和文件

在 MCP `2026-07-28`中，服务器会请求 `roots/list` ，以处理受支持的客户端请求。客户端
`InputRequiredResult` 会在重试原始请求时返回根目录。
原始请求。

### 信息征询

<strong>信息征询</strong> 使服务器能够通过客户端界面向用户请求补充信息或确认：

- <strong>用户输入请求</strong>: 服务器可在工具执行需要时询问补充信息
- <strong>确认对话框</strong>: 针对敏感或影响重大的操作请求用户批准
- <strong>交互式工作流</strong>: 使服务器能够创建分步式用户交互
- <strong>动态收集参数</strong>: 在工具执行期间收集缺失或可选参数

信息征询使用 `elicitation/create` 方法，在一个
`InputRequiredResult` 中通过客户端界面收集用户输入。
主机必须声明相关的信息征询能力。它可以拒绝
或取消，服务器不得假定会发生重试。表单信息征询
不得收集密码、令牌或其他敏感凭据。

**URL 模式信息征询**: 服务器可以请求带外 Web 交互。
主机会向用户展示目标地址供其审阅；完成该交互
本身并不构成执行无关工具操作的授权。在本
修订版中，客户端通过重试原始请求获知结果，而不是
通过 `notifications/elicitation/complete`.

### 日志记录

> **在 MCP 中已弃用 `2026-07-28`:** 日志记录仍可用于
> 兼容性，但新实现应使用 `stderr` （用于 stdio）和
> OpenTelemetry 进行结构化可观测性。日志记录将在 2027 年 7 月 28 日或之后发布的首个规范修订版中符合移除条件。请参阅
> 日。请参阅
> [MCP 有哪些变化：2026-07-28 规范](./mcp-2026-07-28.md).

<strong>日志记录</strong> 允许服务器向客户端发送结构化日志消息，以便调试、监控和了解运行情况：

- <strong>调试支持</strong>: 使服务器能够提供详细的执行日志以排查问题
- <strong>运行监控</strong>: 向客户端发送状态更新和性能指标
- <strong>错误报告</strong>: 提供详细的错误上下文和诊断信息
- <strong>审计跟踪</strong>: 全面记录服务器的操作和决策

兼容性日志记录要求在 `io.modelcontextprotocol/logLevel` 中包含
发起请求中的 `_meta`；若未包含，服务器不得发出
`notifications/message`. `logging/setLevel` 已被移除。切勿将诊断
日志写入 stdio 服务器的标准输出，因为该输出专用于协议消息。

## MCP 中的信息流

模型上下文协议 (（) ）定义了主机、客户端、服务器和模型之间的结构化信息流。了解此信息流有助于厘清用户请求的处理方式，以及外部工具和数据如何集成到模型响应中。

- <strong>主机创建客户端</strong>
  主机使用 stdio 或 Streamable HTTP 为服务器创建协议客户端，这两种是标准传输方式。自定义传输方式需要明确约定；WebSocket 不是标准 MCP 传输方式。

- <strong>版本与能力发现</strong>
  客户端可以调用 `server/discover` 来了解服务器支持的版本和能力。每个请求都会在 `_meta`中携带其版本和客户端能力；不会通过初始化握手建立会话。

- <strong>用户请求</strong>  
  用户与主机交互 (例如，输入提示或命令)。主机负责协调模型对话；MCP 客户端不会取代主机，也不会代表主机调用模型。

- <strong>使用资源或工具</strong>  
  - 客户端可以向服务器请求额外的上下文或资源 (例如文件、数据库条目或知识库文章) 以丰富模型的理解。
  - 如果模型建议使用某个工具 (例如获取数据或执行计算)，主机会在客户端向服务器发送名称和参数之前检查权限，并确认是否需要批准。

- <strong>服务器执行</strong>  
  服务器收到资源或工具请求后，执行必要操作 (例如运行函数、查询数据库或检索文件)，并以结构化格式将结果返回给客户端。

- <strong>生成响应</strong>  
  客户端将协议结果返回给主机。主机会将服务器内容视为不可信数据，并决定将哪些内容纳入模型交互。

- <strong>展示结果</strong>  
  主机向用户展示模型的响应以及相关工具或资源结果。MCP 不对模型提供商 API 或主机的用户界面进行标准化。

此流程使 MCP 能够通过无缝连接模型与外部工具和数据源，支持先进的交互式、上下文感知型 AI 应用。

## 协议架构与分层

MCP 由两个不同的架构层组成，两者协同工作，提供完整的通信框架：

### 数据层

此 <strong>数据层</strong> 使用 **JSON-RPC 2.0** 作为基础，实现 MCP 核心协议。此层定义消息结构、语义和交互模式：

#### 核心组件

- **JSON-RPC 2.0 协议**: 所有通信均使用标准化的 JSON-RPC 2.0 消息格式进行方法调用、响应和通知
- <strong>版本控制与发现</strong>: 在每个请求中声明协议版本和客户端能力； `server/discover` 公开服务器支持的能力
- <strong>服务器原语</strong>: 使服务器能够通过工具、资源和提示提供核心功能
- <strong>客户端输入</strong>: 使用 MRTR 进行用户信息征询 (以请求补充输入)；Sampling 和 Roots 仍是已弃用的兼容性功能
- <strong>通知</strong>: 将选择加入的变更订阅与请求相关的进度分开

#### 主要特性

- <strong>协议版本协商</strong>: 使用基于日期的版本号 (YYYY-MM-DD) 以确保兼容性
- <strong>能力发现</strong>: 客户端可发现服务器能力，并在每个请求中声明自身能力
- <strong>显式应用状态</strong>: 状态通过普通参数寻址，例如由服务器生成的购物篮句柄，而非隐藏的协议会话；句柄不能取代授权

### 传输层

此 <strong>传输层</strong> 负责管理 MCP 参与方之间的通信通道、消息分帧和身份验证：

#### 支持的传输机制

1. **STDIO 传输**:
   - 通过标准输入上的换行分隔 JSON-RPC/和标准输出进行直接进程通信
   - 适用于同一台计算机上的本地进程，无需 HTTP 监听器
   - 常用于本地 MCP 服务器实现

2. **Streamable HTTP 传输**:
   - 使用 HTTP POST 发送客户端到服务器的消息  
   - 返回 JSON 或请求范围内的服务器发送事件 (SSE) 响应，即通过 HTTP 传输的事件流；HTTP 客户端必须同时支持两者
   - 支持跨网络与远程服务器通信
   - 使用 MCP 的 OAuth 授权规范保护远程服务器
   - 没有独立的 GET 事件流；选择加入的变更通过 POST `subscriptions/listen` 响应流传递

#### 传输抽象

传输层将通信细节与数据层隔离，使所有传输机制都能使用相同的 JSON-RPC 2.0 消息格式。这种抽象使应用能够在本地和远程服务器之间无缝切换。

### 安全注意事项

MCP 实现必须遵循若干关键安全原则，以确保所有协议操作都安全、可信且可靠：

- <strong>用户同意与控制</strong>: 在访问任何数据或执行任何操作之前，必须获得用户的明确同意。用户应能清楚地控制共享哪些数据以及授权哪些操作，并通过直观的用户界面审阅和批准相关活动。

- <strong>数据隐私</strong>: 只有在获得明确同意后才能公开用户数据，并且必须通过适当的访问控制予以保护。MCP 实现必须防止未经授权的数据传输，并确保所有交互过程中的隐私得到维护。

- <strong>工具安全</strong>: 让用户能够看到可用工具及其调用，并允许用户拒绝调用；对敏感或后果重大的操作进行确认。MCP 不要求每次调用都单独弹出确认对话框。即使主机已批准调用，服务器端仍必须进行授权。

这些属于实现方的责任，并非仅凭
使用 MCP 就能获得的保证。对于 HTTP，应验证 `Origin`，并将本地开发监听器绑定到
回环地址，同时对受保护的请求进行身份验证。请参阅
[传输安全要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## 代码示例：关键组件

以下完整的 stdio 服务器公开了一个 `add` 工具。算术运算使示例保持
确定性：无需天气 API、凭据或模型提供商账户。
每个 SDK 都会处理分帧、发现、按请求提供的元数据以及结果封装。
使用配置为 MCP 的客户端 `2026-07-28`，而不是仅支持 `initialize`的客户端。
这些是参考实现，并非理解概念所
必需。如需引导式设置，请运行
[第一个服务器课程](../03-GettingStarted/01-first-server/README.md) ；
该课程会提供环境和测试工作流。

### .NET：特性与依赖注入

使用 .NET SDK 10 创建控制台项目并添加固定版本的包：

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

将 `Program.cs` 替换为：

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

使用 `dotnet build`构建。配置 MCP 客户端以启动 `dotnet` ，并传入
已编译的 `ConceptsServer.dll` 路径作为参数。使用已编译的 DLL
而不是 `dotnet run` ，这样构建输出就不会污染标准输出。
特性用于描述工具；.NET 通用主机负责注册工具并管理
服务器进程的关闭。这种 .NET 托管抽象并非本课程前文所述的 AI 主机。
显式指定的协议版本会拒绝旧版初始化。
来源：

C [SDK v2.4.0 快速入门# 和](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
协议版本选项 [。](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java：现代服务器功能

Java SDK 将现代协议拆分为
`io.modelcontextprotocol.modern`。工具功能同时提供列表操作
和名称查找；传输层无需初始化
握手即可提供协议服务。

使用 JDK 25 和 Maven 创建一个空项目目录，并将以下内容
`pom.xml` 放入其中：

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

在项目内创建 `src/main/java` 目录，然后将其保存为
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

构建类并复制其运行时依赖项：

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

配置客户端以启动 `java` 并传入参数 `-cp`,
`target/classes;target/dependency/*`和 `AddServer`，将项目
目录用作工作目录。在 Linux 和 macOS 上，请使用 `:` 代替
`;` 作为类路径分隔符。该功能会在
处理程序运行前验证参数。使用 `start().block()` 使进程保持运行，直到标准输入关闭。

如需基于框架的 Java 项目和构建说明，请使用
[首个服务器 Java 解决方案](../03-GettingStarted/01-first-server/solution/java/README.md).
来源： [现代 stdio 服务器测试样例](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
和 [经过验证的工具功能](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python：类型提示与装饰器

使用 Python 3.13.17 和官方 `mcp` 包，而不要使用另一个
第三方 `fastmcp` 包：

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

使用支持 `--python`的较新版 pip 运行安装命令，或
激活 `.venv` 并运行 `python -m pip install "mcp==2.3.0"`.
将其保存为 `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

配置客户端，以启动虚拟环境中的 Python 解释器
并传入绝对 `server.py` 路径。类型提示会生成参数架构；
装饰器会注册该函数。此服务器支持现代请求；
该 SDK 也支持旧版客户端，因此在学习本课程时，请明确将客户端配置为使用
`2026-07-28` 。

来源： [Python SDK v2.3.0 最小服务器](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
和 [服务器实现](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript：架构与服务器工厂

使用 Node.js 26.14.0。在一个空目录中安装模块化服务器
包和 Zod：

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

将其保存为 `server.mjs` (。 `.mjs` 扩展名启用 ES 模块):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

配置客户端以启动 `node` 并传入绝对 `server.mjs` 路径。
`registerTool` 会将经过验证的架构与其实现关联起来。
`serveStdio` 选择现代服务行为；在此 SDK 中，将服务器直接连接到
`StdioServerTransport` 属于旧版方式，即使已经配置了某个版本
也是如此。 `legacy: "reject"` 可防止意外回退。

来源： [TypeScript SDK v2.4.0 注册示例](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
以及 [现代 stdio 入口点](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### 尝试在不同语言中执行相同操作

如果你已配置好现代客户端，请发送 `server/discover`，然后 `tools/list`，并调用 `add`
传入 `{"a": 2, "b": 3}`。结果应表示 `5`。各 SDK 对
原始结果的包装方式可能不同，因此请检查 `content` 以及（如果存在）
`structuredContent` ，不要假设所有 SDK 返回的文本都相同。
还要发送非数字参数，并确认它会失败，而不是产生
成功的求和结果。检查发现功能支持的版本以及实际请求
元数据：仅仅有一个正在运行的进程，并不能证明它提供哪种协议服务。

这四个内联服务器都使用 stdio 并等待客户端输入；在
普通终端中运行其中一个不会打印聊天回复。stdout 应专用于
MCP 消息，诊断信息则使用 stderr。如果客户端无法启动
服务器，请检查可执行文件以及脚本或 DLL 的绝对路径、工作
目录和已安装的 SDK 版本。如果发现功能失败，请确认
客户端使用的是 `2026-07-28` 而不是较早的初始化握手。
检查服务器的 stderr，不要仅凭进程正在运行就认为它在
响应。如需引导式客户端，请参阅
[客户端课程](../03-GettingStarted/02-client/README.md).

## 安全与授权

MCP 包含多种内置概念和机制，用于在整个协议中管理安全与授权：

1. <strong>工具权限控制</strong>:  
  客户端可以为每个请求或工作流指定模型可以使用哪些工具。
  这可以减少模型意外接触信息的风险，但并不是服务器端的访问
  控制。服务器必须对每个请求独立授权调用方。

2. <strong>身份验证</strong>:  
  受保护的远程服务器遵循 MCP OAuth 授权规范。
  针对预期资源验证承载令牌，并区分
  身份验证 (谁在调用) 与授权 (他们可以执行什么操作).

3. <strong>验证</strong>:  
  每个工具都定义了预期类型和约束，服务器必须在执行前验证
  参数。仅靠架构验证无法防止注入：
  在实现中使用参数化数据库查询、安全的子进程 API，以及明确的路径
  边界。

4. <strong>速率限制</strong>:  
  为了防止滥用并确保公平使用服务器资源，MCP 服务器可以
  对工具调用和资源访问实施速率限制。速率限制可以按用户、凭据、
  操作或全局应用。

通过结合这些机制，MCP 为将语言模型与外部工具和数据源集成提供了安全基础，同时让用户和开发者能够精细控制访问和使用。

## 协议消息与通信流程

MCP 通信使用结构化的 **JSON-RPC 2.0** 消息，以促进主机、客户端和服务器之间清晰可靠的交互。该协议为不同类型的操作定义了特定的消息模式：

### 核心消息类型

#### 请求元数据与发现

- <strong>每个请求的元数据</strong>: 每个 `2026-07-28` 请求都是独立完整的。
  中的协议版本和客户端能力是 `_meta` 必需的。客户端
  身份 (`clientInfo`) 属于 SHOULD：本课程的示例会按
  惯例发送该信息，也接受不包含该信息的请求。这三项都是客户端自行声明的
  断言，而非身份验证；绝不要据此授权请求。
  相关步骤 `identity-is-optional` 位于
  [3.17 线缆传输记录](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  中对此进行了测试。
- **`server/discover` 请求**: 在客户端需要时，获取支持的协议版本、服务器
  身份、能力和扩展。
- **Streamable HTTP 标头**: HTTP 请求包含 `MCP-Protocol-Version` 和
  `Mcp-Method`; `tools/call`, `resources/read`，还包含 `prompts/get` ，与请求正文中的
  `Mcp-Name`或资源 `name` 相对应。协议标头 `uri`必须与正文的版本元数据一致。
  协议标头

握手和协议级会话 ID 属于 `initialize`/`notifications/initialized` 较早的协议修订版本，不属于 MCP
协议。 `2026-07-28`.

#### 发现消息

- **`tools/list` 请求**: 发现服务器上可用的工具
- **`resources/list` 请求**: 列出可用资源 (数据源)
- **`prompts/list` 请求**: 获取可用的提示模板

#### 执行消息

- **`tools/call` 请求**: 使用提供的参数执行指定工具
- **`resources/read` 请求**: 从指定资源获取内容
- **`prompts/get` 请求**: 获取带可选参数的提示模板

#### 客户端输入请求

- **`elicitation/create`**: 服务器通过客户端请求用户输入
  界面，同时处理客户端请求。
- **`sampling/createMessage`**: 已弃用的、由服务器发起的 LLM 补全请求。
- **`roots/list`**: 已弃用的、由服务器发起的客户端文件系统根目录请求。

在 `2026-07-28`下，服务器到客户端的输入请求采用多轮往返
`InputRequiredResult` 模式，而不是依赖持久会话。

#### 通知消息

变更通知要求使用受支持的 `subscriptions/listen` 请求，并包含
相应的主动订阅筛选条件和确认。通知不会广播
给每个已连接的客户端：

- **`notifications/tools/list_changed`**: 服务器通知客户端工具发生变更
- **`notifications/resources/list_changed`**: 服务器通知客户端资源发生变更  
- **`notifications/prompts/list_changed`**: 服务器通知客户端提示发生变更

请求范围内的 `notifications/progress` 需要客户端提供进度令牌，并始终关联到
其发起请求，而非变更订阅流。已完成且可缓存的发现、列表和
资源读取结果需要
和 `ttlMs` ；使用所公布的 `cacheScope`新鲜度，并按授权上下文隔离私有缓存，而不仅仅按用户隔离。不要缓存 MRTR 中间结果或携带
或
的重试结果。参见
`inputResponses` 订阅 `requestState`和
[缓存](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
。 [消息结构](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### 所有 MCP 消息都遵循 JSON-RPC 2.0 格式，其中包括：

请求消息

- <strong>包含</strong>: 和 `id` ；现代 MCP 请求还必须包含 `method`，尽管基础 JSON-RPC 将 `params._meta`设为可选 `params` 响应消息
- <strong>包含</strong>: 以及 `id` 或 `result` 通知消息 `error`  
- <strong>包含</strong>: 以及可选的 `method` 不需要 `params` (或响应 `id` 成功的结果对象还必须为最终)

结果包含 `resultType`: `"complete"` ，或为 MRTR 中间结果包含
。缺少 `"input_required"` 的情况仅应视为来自较早协议
`resultType` 修订版本的服务器；2026-07-28 的服务器必须发送该字段。客户端必须将无法识别的 `"complete"` 值视为无效。协议错误
使用 JSON-RPC
`resultType` ；工具执行失败则可以作为已完成的工具结果返回，并带有
。不要将这两者中的任何一种视为成功输出。 `error`这种结构化通信确保了可靠、可追踪且可扩展的交互，支持实时更新、工具链式调用和稳健错误处理等高级场景。
Tasks 扩展 `isError: true`在 MCP

中，Tasks 是一项正式扩展，而非实验性

### 核心功能。它采用重新设计的

生命周期； `2026-07-28`已被移除。实验性的
Tasks API 与此扩展不向后兼容。请参阅 `tasks/get`, `tasks/update`MCP 中的变更：2026-07-28 规范
`tasks/cancel` Tasks `tasks/list` 为延迟获取结果和状态跟踪提供持久化执行封装：
`2025-11-25` 长时间运行的操作
[跟踪高开销计算、工作流自动化和批处理](./mcp-2026-07-28.md).

<strong>延迟结果</strong> 轮询任务状态，并在操作完成时获取结果
状态跟踪

- <strong>通过定义的生命周期状态监控任务进度</strong>: 多步骤操作
- <strong>支持跨多个交互的复杂工作流</strong>: Tasks 将标准 MCP 请求封装起来，以便对无法立即完成的操作采用异步执行模式。
- <strong>要点</strong>: 架构
- **MCP 采用客户端—服务器架构，由主机管理与服务器的多个客户端连接**: 参与方

生态系统包括主机

## AI 应用

- **、客户端**: 协议连接器
- <strong>和服务器</strong>: 能力提供方 (传输机制)通信支持 stdio (本地)和 Streamable (HTTP)
- **移除了独立的 GET 事件流**: 核心原语 (服务器公开工具) 可执行函数
  、资源 (数据源); `2026-07-28` 和提示
- <strong>模板</strong>: 客户端原语 (Elicitation 支持用户输入，而 Sampling 和)Roots 仅作为已弃用的兼容功能保留 (扩展)正式的 Tasks 扩展提供持久化执行 (封装，用于长时间运行的操作)
- <strong>协议基础</strong>: 基于 JSON-RPC 2.0，并采用基于日期的版本控制
  当前版本：
- <strong>实时能力</strong>: 支持主动订阅变更通知和请求范围内的进度通知
  安全优先
- **明确的用户同意、数据隐私保护和安全传输都是核心要求**: 练习
  (无需安装任何内容即可练习： `2026-07-28`)
- **用户要求助手将 2 和 3 相加。请在此场景中指出主机、客户端、服务器、**: 工具、输入和结果。
- **在调用可能产生重大影响的工具之前，主机应采取什么操作？请举一例。**: 设计一个对你的领域有用的工具。写出它的名称、输入参数、

## 预期输出，以及模型可能会建议使用它的情形。

检查你的答案

1. 助手应用程序是主机，其 MCP 组件
   是客户端，计算器程序是服务器。它的
2. 工具
3. 接收
   并且

**并返回:** 。如果操作敏感或可能产生重大影响，主机应展示该操作并要求
确认；服务器仍必须对请求进行授权。你设计的工具答案不唯一。 `add` 接下来
继续阅读 `2` 2026-07-28 修订版 `3` 以了解 `5`当前请求模型并识别较早的示例。然后构建一个
首个服务器
。

---

## 安全课程

将接续介绍性实操 [系列。](./mcp-2026-07-28.md) 其
并返回
[JSON-RPC 错误响应](../03-GettingStarted/01-first-server/README.md)。
[错误情况](../02-Security/README.md) 以及
。」

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
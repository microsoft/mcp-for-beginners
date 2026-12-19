# MCP 术语表

遇到不熟悉的术语时，请查阅此术语表，然后返回
[学习指南](../study_guide.md) 或 [简介](./README.md).
这些定义描述的是 MCP，而非任何特定宿主应用程序的界面。
最后三项介绍 Microsoft Foundry 产品和一种课程模式。

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
以下协议参考资料已于 2026 年 12 月 3 日核对。

## 查找术语

[MCP](#model-context-protocol-mcp), [宿主](#host), [客户端](#client),
[服务器](#server), [大语言模型](#large-language-model-llm), [智能体](#agent),
[工具](#tool), [资源](#resource), [提示](#prompt),
[上下文](#context), [传输](#transport), [stdio](#stdio),
[可流式传输的 HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [架构](#schema), [SDK](#software-development-kit-sdk),
[发现](#discovery), [功能](#capability),
[请求元数据](#request-metadata), [结果类型](#result-type),
[无状态](#stateless), [征询](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [扩展](#extension),
[任务](#task), [身份验证](#authentication),
[授权](#authorization), [OAuth](#oauth), [令牌](#access-token),
[范围](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[提示注入](#prompt-injection), [工具注释](#tool-annotation),
[分页](#pagination), [RAG](#retrieval-augmented-generation-rag),
[嵌入](#embedding), [根](#roots), [采样](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP 桥接](#mcp-bridge)

## 模型上下文协议 (MCP)

一种开放协议，用于在以下对象之间交换上下文并调用功能：
应用程序与服务器。MCP 标准化了客户端/与服务器之间的边界，而非
用于调用模型的 API。请从 [简介](./README.md).

## 宿主

负责协调用户界面、模型访问权限、授权，
以及 MCP 客户端的应用程序。例如，编辑器可以是宿主。宿主决定是否
发送模型提出的工具调用；模型本身并不是 MCP 客户端。

## 客户端

由宿主创建、用于与某个 MCP 服务器通信的协议组件。
一个宿主可以管理多个客户端，每个客户端对应不同的服务器。
在 [核心概念](../01-CoreConcepts/README.md).

## 服务器

公开 MCP 功能（如工具、
资源和提示）的本地进程或远程服务。计算器服务器可以提供一个 `add` 工具，而无需
运行 LLM。试试 [第一个服务器](../03-GettingStarted/01-first-server/README.md).

## 大语言模型 (LLM)

处理并生成语言的模型。应用程序可以向 LLM 提供
工具描述，并让它提出调用建议。应用程序仍负责控制
执行过程以及与模型共享的结果。

## 智能体

利用模型帮助选择行动以实现目标的应用程序工作流。
智能体可能会使用 MCP 工具，但 MCP 不定义其规划循环，也不会
自动授予它执行操作的权限。

## 工具

客户端可以使用结构化参数调用的命名操作，例如
`add(a, b)` 或文档搜索。工具可能产生副作用。输入架构
描述有效参数，但不代表已获得执行权限。

## 资源

服务器通过 URI 公开的数据，例如文档或数据库架构。
资源模板描述一组带参数的 URI。知道一个
资源 URI 并不意味着有权访问其内容。

## 提示

在一般 AI 使用场景中，提供给模型的输入或指令。 **MCP 提示**
是由服务器提供的可重复使用的消息模板，客户端可以检索它，
并可选择提供参数。检索提示本身不会调用模型。
比较 [工具、资源和提示](../04-PracticalImplementation/README.md).

## 上下文

为帮助模型或应用程序完成任务而提供的信息，例如
文档摘录或工具结果。上下文并非自动可信，
也不会覆盖权限。了解
[显式上下文](../05-AdvancedTopics/mcp-root-contexts/README.md).

## 传输

承载协议消息的机制。MCP 定义了 stdio 和可流式传输的
HTTP 绑定；两者承载相同的核心消息语义。请参阅官方
[传输概览](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

标准输入和标准输出，用于与由
客户端启动的子进程交换消息。诊断日志应发送到标准错误， (`stderr`),
而不是协议的标准输出 (`stdout`)。试试
[stdio 课程](../03-GettingStarted/05-stdio-server/README.md).

## 可流式传输的 HTTP

MCP 的标准 HTTP 传输。每条消息都是发送到 MCP
端点的 HTTP POST；响应可以是 JSON，也可以是请求范围内的 SSE 流。它
不要求 MCP 协议会话。试试
[HTTP 流式传输](../03-GettingStarted/06-http-streaming/README.md).

## 服务器发送事件 (SSE)

用于从服务器流式传输事件的 HTTP 响应格式。可流式传输的 HTTP
可以使用 SSE 帧格式；这与已弃用的 HTTP+SSE 传输并不相同。
SSE 响应并不能证明模型正在流式生成文本。

## JSON-RPC

用于请求、响应、错误和通知的结构化消息格式。
MCP 使用 JSON-RPC 2.0。请求带有 ID，以便匹配其响应；
通知则不要求响应。

## 架构

对数据结构的机器可读描述。工具输入架构使用
JSON Schema 描述参数，例如必需属性和数字类型。
验证会检查结构，但不会判断某项操作是否获得授权。

## 软件开发工具包 (SDK)

用于以某种
编程语言实现客户端或服务器的库及辅助工具。SDK 包版本与 MCP 规范修订版本
是不同的标识符。请分别检查示例的依赖项和支持的
协议修订版本，详见 [入门](../03-GettingStarted/README.md).

## 发现

查找服务器通过
`server/discover`公布的版本和功能。发现并非身份验证，公布了支持某项功能也不代表
有权调用工具。请参阅
[服务器发现](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## 功能

声明客户端或服务器支持某项功能。客户端会在每个请求中包含自己的
功能；服务器则通过发现来公布其功能。
可选功能需要双方都支持相应功能。
请参阅官方 [架构](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## 请求元数据

请求中携带的协议相关信息，位于 `_meta` 字段中，包括其
版本和客户端功能。可流式传输的 HTTP 还会在标头中映射某些字段。
元数据不能证明调用者的身份。

## 结果类型

标识成功协议结果类型的 `resultType` 字段，
例如 `complete` 或 `input_required`。JSON-RPC 错误是单独的错误
响应，而非成功结果。请通过
[协议功能课程](../05-AdvancedTopics/mcp-protocol-features/README.md).

## 无状态

每个协议请求都是独立完整的，不依赖先前的
初始化握手或协议会话。应用程序仍可显式管理
状态，例如通过经授权的句柄。无状态并不意味着
每项操作都可重复执行或可安全重试。

## 征询

服务器在响应过程中请求用户补充输入的一种方式。
宿主会呈现请求并收集获准的输入。在当前
协议中，这使用 MRTR 模式，而非服务器主动发起的回调。

## 多轮往返请求 (MRTR)

一种模式：服务器返回 `input_required`，客户端获取
所请求的输入，然后携带输入响应
和不透明的请求状态重试操作。新请求仍须获得授权。
请参阅官方 [MRTR 定义](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## 扩展

需要显式功能支持的 MCP 可选附加项。
并非每个宿主或服务器都会自动提供扩展。
例如 Tasks 和 MCP Apps；请参阅
[规范概览](https://modelcontextprotocol.io/specification/2026-07-28).

## 任务

在可选的 Tasks 扩展中，长时间运行的操作会以
句柄表示，客户端可用它检查进度并获取结果。
这不同于普通工具调用或课程练习。
使用此扩展前，请阅读 [核心概念](../01-CoreConcepts/README.md) 。

## 身份验证

确认发出请求的主体或对象。例如，验证凭据
可以确认调用者的身份。这不同于决定该身份
可以执行哪些特定操作。

## 授权

决定经过身份验证的调用者可以访问或执行什么。应针对每项
操作和所请求的资源实施授权，而不只是连接时进行检查。
请从 [MCP 安全](../02-Security/README.md).

## OAuth

一种使用访问令牌实现委托访问的框架。在 MCP 的 HTTP
授权流程中，MCP 服务器是受保护的资源服务器，MCP
客户端从授权服务器获取令牌。OAuth 本身并非用户
登录协议；OpenID Connect 增加了身份层。
请参阅 [MCP 授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
和 [OAuth 练习](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## 访问令牌

向受保护服务出示的凭据。服务器必须验证
令牌，包括其颁发者、预期受众、有效期以及适用的
权限。切勿记录令牌，也不要为了图方便而将面向某个服务的令牌转发给
另一个服务。

## 范围

通过授权流程请求或授予的命名权限。
范围会限制访问，但不能取代对特定数据或
操作的检查。只请求所需权限。

## 用于代码交换的证明密钥 (PKCE)

一种 OAuth 保护机制，可将授权码交换绑定到由
客户端生成的秘密值，即代码验证器。授权请求会发送
从验证器派生的质询；令牌请求则证明客户端知晓该验证器。
MCP 授权使用 S256 质询方法。

## JSON Web Token (JWT)

一种用于表示声明的格式，常用于访问令牌。不能仅仅因为已签名的 JWT
可以解码就信任它：接受之前请验证其签名、颁发者、
受众、有效期以及适用权限。
请参阅 [简单身份验证](../03-GettingStarted/11-simple-auth/README.md).

## 客户端 ID 元数据文档 (CIMD)

使用 HTTPS URL 作为客户端 ID 获取的 OAuth 客户端元数据文档。
授权服务器会验证该文档及其注册的重定向
位置。该文档描述客户端，但不会授予数据访问权限。
请参阅 [MCP 授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 动态客户端注册 (DCR)

一种以编程方式注册客户端的 OAuth 机制。DCR 已在 MCP 2026-07-28 中弃用；
新的集成应酌情使用客户端 ID 元数据文档
或预先注册。
[对比示例](../02-Security/samples/cimd-dcr-auth/README.md)
保留了一条旧版流程供学习使用，并非新项目的默认做法。

## 提示注入

试图使模型或应用程序偏离预期指令的不可信内容。
检索到的网页或工具结果可能包含此类
内容。应将外部文本视为数据，并在模型之外实施权限控制。
了解 [安全控制](../02-Security/mcp-security-controls.md).

## 工具注释

关于工具的元数据提示，例如 `readOnlyHint`, `destructiveHint`或
`idempotentHint`。提示有助于客户端说明或处理调用；它们不是
安全执行机制，也不能证明工具是安全的。

## 分页

返回列表中有界的一部分，并附带用于获取后续页面的游标。
这可以限制响应大小，并让客户端按需获取其余内容。
尝试 [分页](../04-PracticalImplementation/pagination/README.md).

## 检索增强生成 (RAG)

一种应用模式：先检索相关信息，并在生成答案之前将其提供给
模型。MCP 可以提供检索工具或数据，
但它不会定义或保证 RAG 流程的质量。
探索 [数据库和 RAG 实验](../11-MCPServerHandsOnLabs/README.md).

## 嵌入

内容的数值表示，可用于相似度
搜索等操作。相似并不能证明结果正确，也不能证明你有权访问该结果。
尝试 [语义搜索](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

一种已弃用的 MCP 功能，用于描述相关的文件系统位置。
Roots 仅提供信息，并非访问控制边界。对于新的工作，
请通过工具参数、资源 URI 或服务器配置传递已批准的路径，
并独立实施访问控制。

## Sampling

一种已弃用的 MCP 功能，服务器可借此请求客户端
生成模型内容。这并不意味着普通的模型生成已弃用。
对于新的服务器端集成，请使用经明确授权的模型提供商
API；请参阅 [直接调用提供商生成内容](../05-AdvancedTopics/mcp-sampling/README.md).
官方 [弃用注册表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
会区分已弃用的功能和已移除的功能。

## Foundry Toolkit

适用于 Visual Studio Code 的 Microsoft Foundry Toolkit：一款扩展，可用于在编辑器中构建
和测试代理、模型及 MCP 服务器。它是一个
开发工具，而不是 MCP 端点，但可以为
生成初始代码 [Foundry Toolbox](#foundry-toolbox)。它不是 [MCP bridge](#mcp-bridge).
试试 [Foundry Toolkit 课程](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
或阅读 [Learn 概览](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Microsoft Foundry 项目中的托管 MCP 端点。它为代理提供一个
端点，以访问多种工具，例如 MCP 服务器、OpenAPI、A2A 和 Web 搜索，
并且需要 Azure (付费资源)。标记为 `require_approval=always`
不会阻止 `tools/call`；代理代码必须先征求用户同意。
尚未测试与 MCP 2026-07-28 的兼容性
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
比较 [Foundry Toolkit](#foundry-toolkit) 和 [MCP bridge](#mcp-bridge)，或
阅读 [Toolbox 概览](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

在本课程中，主机代码会将 MCP 服务器提供的工具作为函数工具提供给 Foundry 代理
使用。主机会检查允许列表，请求你批准每次
调用，使用 MCP 客户端运行调用，并返回结果。这是一种课程中的
模式，并非 Microsoft 产品，且与
[Foundry Toolbox](#foundry-toolbox) 和 [Foundry Toolkit](#foundry-toolkit).
请参阅 [第 5.13 课](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
和 [Foundry 函数调用](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## 继续学习

返回 [五阶段学习路径](../study_guide.md#five-stage-learning-path)
或 [核心概念](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
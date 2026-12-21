# 案例研究：Azure AI Travel Agents

## 概述

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
是一个多智能体参考应用。其协调器会解析旅行
请求，并通过 MCP 客户端调用专用工具。MCP 规范化这些
工具交互；它本身不会协调智能体或存储对话。

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **时长:** 20–40 分钟，不包括设置、下载
和云资源配置。请先完成 [文档案例](./docs-mcp/README.md)
。本次调查需要浏览器和链接的源代码；运行
应用并非必需。

一个 <em>协调器</em> 是用于协调各步骤的应用代码。MCP 客户端
将该应用连接到服务器，服务器提供称为工具的操作。

此说明依据上游
[README at revision c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
，于 2026 年 12 月 3 日审阅。此处尚未验证外部应用与
MCP 2026-07-28 的兼容性。架构说明并不能证明
协议支持或已达到生产就绪状态。

## 学习目标

- 区分应用编排与 MCP 工具访问。
- 跟踪用户请求经过专用服务并返回 UI 的过程。
- 比较不同的编排框架，同时保持工具边界一致。
- 识别部署、身份、模型推理和可观测性各自所属的位置。

## 架构

![旅行应用 UI、编排器和独立托管的 MCP 工具服务器](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

上游应用文档介绍了三种可独立使用的编排方案：
**LangChain.js**, **LlamaIndex.TS**, 以及 **Microsoft Agent Framework**. 每个
编排器都会协调智能体和 MCP 客户端。MCP 服务器分别以
Python、Node.js、Java 和 .NET 实现。

文档所述的智能体职责如下：

| 组件 | 职责 |
|---|---|
| 客户查询理解 | 从用户请求中提取旅行偏好。 |
| 目的地推荐 | 根据这些偏好推荐目的地。 |
| 行程规划 | 编排行程和旅行计划。 |
| Echo Ping | 提供一个用于连接检查的小型 MCP 服务器示例。 |

容器支持部署到 Azure Container Apps。上游 README
还介绍了 OpenTelemetry 检测和 Aspire Dashboard。
编排器、模型提供商和 MCP 服务器是彼此独立的部分：更改
模型端点不一定需要更改工具的输入架构。

不要假定每种部署都包含 Azure AI Search，也不要认为 MCP
服务器会管理对话，或仅仅因为应用运行在 Azure 中就启用了身份控制。
请检查所选的上游变体
及其部署配置，确认这些属性。

## 跟踪旅行请求

考虑以下请求：“规划一次为期三天的巴黎之旅，游览博物馆并乘坐公共
交通工具。”

1. UI 会将请求发送给所选的应用编排器。
2. 查询理解组件会提取目的地、时长和
   偏好。宿主会保留所需的任何对话状态。
3. 编排器使用 MCP 客户端调用相应的目的地和
   行程工具。每个服务器都会独立验证其工具参数。
4. 编排器会将工具结果与模型输出结合，并向 UI
   返回计划。
5. 可观测性会记录各项调用，以便将故障
   与不完整或不受支持的推荐区分开来。

这是对文档所述组件的概念性跟踪，并非实际捕获的
执行过程。旅行推荐并非已确认的预订。任何用于预订
或付款的扩展都需要明确批准和服务器端授权；
工具注释只是提示，并非权限执行机制。

## 动手调查

请按照所选版本的上游
[设置和架构说明](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
操作，而不要照搬旧的部署脚本。

1. 在链接的 README 中找到架构图，并选择一种
   编排器。在图中找出 UI、编排器和工具服务器。
2. 记录巴黎请求从用户到行程服务再返回的路径。
   将它与 [上面的概念性跟踪](#follow-a-travel-request).
3. 进行比较。可选：检查所选实现，跟踪一个工具的架构和
   实现。记录其输入、输出、数据源和故障情况。
4. 如果在自己的环境中运行，请检查实际使用的协议版本。
   对于 MCP 2026-07-28，发送一个请求，并在 `2026-07-28` 中包含版本
   `_meta` (例如 `server/discover`，然后检查 `supportedVersions`),
   接着列出并调用一个只读工具。成功的 `initialize` 握手只能证明
   与旧版互操作，不能证明支持当前协议。
5. 在另一种编排变体中比较相同的工具边界。区分
   特定于框架的状态与协议消息和业务逻辑。

上游本地预览使用 Docker Model Runner 和大型模型；它
不属于本模块的离线 Python 测试套件。部署到 Azure 可能会创建
会产生费用的资源。运行前请检查先决条件、费用估算、身份设置
和清理说明。

如果源代码路径已更改，请使用上方固定版本的 README，不要假设
最新分支与之完全相同。如果本地模型或容器无法启动，
请检查上游先决条件和日志；完成架构图练习
不需要部署。

## 检查理解情况

哪个组件负责协调智能体？由编排器负责；MCP 承载
客户端与服务器之间的工具请求。推荐结果并非已确认的预订。
对于预订工具，要求明确批准，并在服务器端
执行授权，而不仅仅是在提示中要求。

## 可迁移的模式

将编排保留在应用中，公开范围明确的工具接口，并
在服务器边界验证数据。对受保护的 HTTP 工具，使用逐请求的身份和授权，
而不要依赖先前的连接或
会话标识符。对于受保护的远程服务器，优先使用
[当前 MCP 授权流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
；从环境中获取 stdio 凭据。

这些是针对你自己的实现提出的设计建议，并非断言
每个上游变体都已实现这些做法。

## 参考资料

- [Azure AI Travel Agents 源代码](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [本地现代 MCP 文档客户端](./docs-mcp/solution/python/README.md)

## 接下来

- 上一主题： [文档检索](./docs-mcp/README.md)
- 可选的下一个案例： [从 YouTube 更新 Azure DevOps 工作项](./UpdateADOItemsFromYT.md)
- 返回： [案例研究概览](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
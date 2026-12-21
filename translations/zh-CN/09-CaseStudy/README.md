# MCP 实战：真实案例研究

[![MCP 实战：真实案例研究](../../../translated_images/zh-CN/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(点击上方图片观看本课视频)_

模型上下文协议 (MCP) 正在改变 AI 应用与数据、工具和服务交互的方式。本节介绍真实案例研究，展示 MCP 在各种企业场景中的实际应用。

## 概述

本节展示 MCP 实施的具体案例，重点介绍各组织如何利用这一协议解决复杂的业务挑战。通过考察这些案例研究，你将深入了解 MCP 在真实场景中的多功能性、可扩展性和实际优势。

本课针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
外部服务器可能支持不同的修订版本；连接前请检查其兼容性
。本地文档示例支持目标修订版本。

## 案例学习路线

完成 [模块 8](../08-BestPractices/README.md)之后，先从
[文档案例](./docs-mcp/README.md)开始：其离线练习需要 Python，
但不需要云帐户。然后选择你感兴趣的案例。其他案例
主要是设计探讨；其可选的实时工作流需要使用
外部服务，并且可能产生费用。

| 案例 | 你将练习的内容 | 级别和时长 |
|---|---|---|
| [文档检索](./docs-mcp/README.md) | 运行本地客户端，并将离线结果与实时文档进行比较。 | 中级，45–90 分钟 |
| [旅行代理](./travelagentsample.md) | 跟踪请求在应用程序和 MCP 工具之间的流转。 | 中级，20–40 分钟 |
| [Azure DevOps 和 YouTube](./UpdateADOItemsFromYT.md) | 设计经过批准且经过修订版本检查的更新。 | 中级，20–40 分钟 |
| [API Management](./apimsample.md) | 将 REST 操作公开为工具，并考虑访问控制。 | 中级，20–40 分钟 |
| [社交媒体发布](./publora-social-publishing.md) | 为可更改外部数据的工具设计保护措施。 | 中级，20–40 分钟 |
| [GitHub MCP 目录](#7-github-mcp-registry--accelerating-agentic-integration) | 在信任集成之前对其进行评估。 | 中级，20–40 分钟 |

估算时长不包括安装、下载、帐户设置和云资源
预配。索引仅供导航，不是额外的限时课程。
开始前，请完成
[模块 3](../03-GettingStarted/README.md) 中的核心服务器和客户端练习，并复习
[安全性](../02-Security/README.md)。MCP <em>宿主</em> 是用于
通过 MCP 客户端与服务器通信的应用程序； <em>工具</em> 是服务器公开的
操作。参见 [核心概念](../01-CoreConcepts/README.md) 进行复习。

## 关键学习目标

通过探索这些案例研究，你将：

- 了解如何应用 MCP 解决特定业务问题
- 了解不同的集成模式和架构方法
- 认识在企业环境中实施 MCP 的最佳实践
- 深入了解真实实施过程中遇到的挑战及解决方案
- 发现将类似模式应用于自己项目的机会

## 精选案例研究

### 1. [Azure AI 旅行代理——参考实现](./travelagentsample.md)

跟踪旅行请求在应用程序协调器和独立
托管的 MCP 工具之间的流转。协调器负责协调代理；MCP 则提供
客户端与服务器之间的工具边界。

### 2. [根据 YouTube 数据更新 Azure DevOps 工作项](./UpdateADOItemsFromYT.md)

计划使用 YouTube 观看次数
更新 Azure DevOps 工作项。执行任何写入操作之前，请检查来源、计数、时间戳和工作项修订版本。

### 3. [使用 MCP 实时检索文档](./docs-mcp/README.md)

运行 Python 客户端，连接本地精选文档服务器。也可以
通过明确的旧版兼容性设置，将结果与实时 Microsoft Learn 搜索进行比较。
兼容性。

### 4. [使用 MCP 的交互式学习计划生成器](./docs-mcp/README.md)

在同一文档案例中，输入主题和时长，以便根据搜索结果生成每周
学习单元。输出并非由 LLM 生成的答案，也不是
经过验证的认证考试大纲。

### 5. [在 VS Code 中使用 MCP 服务器获取编辑器内文档](./docs-mcp/README.md)

同一文档案例还提供可选的 VS Code 演练。配置
远程服务器，发起只读搜索，并检查其来源。

### 6. [创建 APIM MCP 服务器](./apimsample.md)

选择要公开为工具的 API 操作，并考虑访问控制。
可选演练使用 Azure API Management (APIM)，这可能会产生费用。

### 7. [GitHub MCP 注册表——加速智能体集成](https://github.com/mcp)

GitHub MCP 目录可帮助你查找服务器集成。

#### 概述
服务器将应用程序连接到外部工具和数据。目录可以帮助
你查找候选项；但它无法证明这些候选项安全或兼容。

#### 问题陈述
服务器在发布者、权限、质量和所支持的协议版本方面各不相同。
连接不熟悉的集成之前，需要先进行审查。

#### 解决方案架构
检查列表以及发布者的来源和设置说明。连接之前，检查
所请求的权限，以及它与客户端的兼容性。

#### 潜在优势
列表可以让配置详情更容易查找。它们是评估的起点，
而非认可背书。

#### 战略价值
记录你审查过的版本和权限，以便其他人能够
重复评估。

#### 试试看：评估一个列表

打开 [GitHub MCP 目录](https://github.com/mcp)，选择一个列表，
并记录其发布者、源代码仓库、所请求的权限以及
文档中说明的协议版本。本练习不需要安装它。如果其中任何
一项详情缺失，请将其标记为未知，并在连接前检查发布者的
文档。目录列表只是发现工具，并不能
证明服务器安全或支持特定的协议修订版本。

### 8. [通过智能体向社交网络发布内容](./publora-social-publishing.md)

本案例研究探讨一种 **可执行写入操作的远程 MCP 服务器** ——其工具
可以执行外部操作——并以社交媒体发布作为示例。它
会考虑草稿、人工审批和定时发布，无需实际发布内容。

请考虑授权、人工审批、安全重试和隔离测试。
工具注解只是提示，不会强制执行权限。

## 结论

这些案例展示了 MCP 的不同用途：读取文档、连接
现有 API，以及协调可能更改外部数据的工作。请将这些
模式作为起点，而非生产就绪认证。
请在计划运行每项集成的环境中，验证所选协议修订版本、SDK、提供商行为和授权机制。
并验证相应的授权机制。

## 其他资源

- [Azure AI Travel Agents GitHub 存储库](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP 工具](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP 工具](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP 服务器](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP 注册表——加速智能体集成](https://github.com/mcp)
- [MCP 社区示例](https://github.com/microsoft/mcp)

## 检查你的理解

选择一个案例，并说明哪个应用程序负责协调工作、哪个
操作属于 MCP 工具，以及该工具需要什么权限。例如，在
文档案例中，Python 客户端调用只读搜索工具；
服务器不会协调学习计划。

## 接下来

- 上一页： [模块 8：最佳实践](../08-BestPractices/README.md)
- 开始： [文档检索](./docs-mcp/README.md)
- 案例之后： [模块 5：高级主题](../05-AdvancedTopics/README.md)
- 稍后可选实验： [模块 10：AI 工作流](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
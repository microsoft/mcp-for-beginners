# 模型上下文协议 (MCP) 入门

![MCP 入门](../../translated_images/zh-CN/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub 贡献者](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub 问题](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub 拉取请求](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![欢迎提交 PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP 排行榜](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub 关注者](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub 复刻数](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub 星标数](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

本开源课程通过 .NET (MCP) 中真实、跨语言的示例，介绍模型上下文协议的基础知识 (C#)、Java、TypeScript、JavaScript、Rust 和 Python。课程面向开发者，重点介绍构建模块化、可扩展且安全的 AI 工作流的实用技巧，涵盖从第一个基于请求的服务器，到发现、授权、测试、部署、路由和扩展。

## 你将学到的内容

- 说明 MCP 主机、客户端、服务器及其功能。
- 说明 MCP 无状态、基于请求的模型如何工作：无需设置会话，服务器通过 `server/discover`自我描述，并且每个请求都携带自己的元数据。
- 构建并测试 MCP 服务器，然后连接客户端。
- 将安全实践应用于 MCP 应用程序。
- 在实际项目中使用 MCP，并探索高级模式。

## 快速入门

你需要具备基本的编程知识、 [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)以及 [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)（包含 npm）。

1. 克隆代码库并在 VS Code 中打开：

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   若要下载不含翻译的版本，请使用 [多语言支持](#multi-language-support).
2. 安装并构建 [TypeScript 首个服务器示例](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. 按照示例中的说明运行 `npm run inspector` 。使用修补后的 Inspector 2.18.0 版本，选择现代协议、连接，然后调用 `add` 时使用 `1` 和 `2`；结果应为 `3`。 [Inspector 指南](./03-GettingStarted/13-mcp-inspector/README.md) 介绍了该工具和 2.17.0 安全公告。

   如果你的注册表中没有 Inspector 软件包，请按照 [从源代码构建的说明](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)，然后从示例目录运行此命令，并将 `<inspector-cli-path>` 替换为构建后的 CLI 路径：

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. 继续学习 [首个服务器课程](./03-GettingStarted/01-first-server/README.md) 和 [学习路线](#your-learning-journey)。若要使用其他语言，请选择一个 [计算器示例](#basic-mcp-calculator-samples)，例如 [Python 计算器](./03-GettingStarted/samples/python/README.md).

## MCP 版本

本课程以 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)为目标版本。MCP 使用基于日期的协议版本；详情请参阅 [规范版本管理](https://modelcontextprotocol.io/specification/versioning) 和 [MCP 的变更内容](./01-CoreConcepts/mcp-2026-07-28.md) 。

版本 `2026-07-28` 移除了 `initialize` 握手和 `Mcp-Session-Id` 协议会话。调用工具前无需打开会话：每个请求都包含协议版本和客户端功能，而且客户端可以先调用 `server/discover` 来了解服务器支持的内容。应用程序仍可保留自己的状态；MCP 只是不要求协议携带状态。刻意保留旧行为的课程会标记为旧版。

## 当前状态

截至 2026 年 12 月 4 日，模块 00-12 中的课程和第一方示例均以 MCP `2026-07-28`为目标版本。课程中提及的外部服务器、主机和提供商可能支持其他修订版本。

- **自动化检查:** 已通过 [示例验证工作流](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([定义](../../.github/workflows/samples-ci.yml)) 中的 60 项作业 `main` ，提交版本为 `7977ad14`；另有一项条件作业被跳过。检查涵盖 Rust、Java、JavaScript 和 TypeScript、.NET 以及 Python。部分作业是覆盖多个示例的共享测试套件。后续更改会在各自的拉取请求中验证。
- **这些检查无法证明的内容:** 检查会运行离线构建和测试，但不会运行课程中的每段代码片段，也不会测试在线模型或云提供商、登录流程或图形工具。对于需要你自己的帐户或资源的步骤，请查看每节课的先决条件。
- **详情与历史记录:** 此 [变更日志](./changelog.md) 按日期列出课程更改。 [整改报告](./REMEDIATION_REPORT.md) 记录了验证范围和遗留差距； [审计报告](./AUDIT_REPORT.md) 则是 12 月 2 日的历史基线。
- **翻译:** 只有英文文件会手动更新。翻译版本自动生成，可能会落后于最新的英文更改。

## 你的学习路线

按顺序完成这些阶段，或使用课程表选择主题。

1. **理解:** 从 [简介](./00-Introduction/README.md) 和 [核心概念](./01-CoreConcepts/README.md).
2. **构建:** 创建一个 [首个服务器](./03-GettingStarted/01-first-server/README.md), [客户端](./03-GettingStarted/02-client/README.md)以及 [LLM 客户端](./03-GettingStarted/03-llm-client/README.md)。然后探索 [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)和 [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)。还可以尝试 [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) 以及其他 [MCP 主机](./03-GettingStarted/12-mcp-hosts/README.md).
3. **保护:** 学习 [安全](./02-Security/README.md), [简单身份验证](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)和 [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **应用:** 探索 [测试](./03-GettingStarted/08-testing/README.md), [部署](./03-GettingStarted/09-deployment/README.md), [实际实现](./04-PracticalImplementation/README.md), [最佳实践](./08-BestPractices/README.md)和 [案例研究](./09-CaseStudy/README.md).
5. **深入学习:** 从其余内容中选择 [高级主题](./05-AdvancedTopics/README.md), [社区贡献](./06-CommunityContributions/README.md), [早期采用课程](./07-LessonsfromEarlyAdoption/README.md), [研讨会](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [数据库实验](./11-MCPServerHandsOnLabs/README.md)和 [工具](./12-tooling/README.md)。还可以探索 [高级服务器用法](./03-GettingStarted/10-advanced/README.md), [MRTR 引导](./05-AdvancedTopics/mcp-protocol-features/README.md)和 [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## 完整课程

时长为近似规划估算值，并非实测时长；不包括设置、下载和云资源配置时间。索引仅用于导航，不代表额外计时的课程。 <strong>初级</strong> 表示无需 MCP 经验； <strong>中级</strong> 表示能够构建本地工具； <strong>高级</strong> 表示能够保护并测试此类工具。每节课程均列有自己的先决条件。

| 模块 | 主题 | 说明 | 链接 | 级别 | 预计时长 |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP 简介 | 模型上下文协议概述及其在 AI 流水线中的重要性 | [了解更多](./00-Introduction/README.md) | 初级 | 20–40 分钟 |
| 0.1 | MCP 术语表 | 以通俗语言解释主机、客户端、服务器、发现、授权等核心术语 | [术语表](./00-Introduction/glossary.md) | 初级 | 参考 |
| 01 | 核心概念详解 | 深入探索 MCP 核心概念 | [了解更多](./01-CoreConcepts/README.md) | 初级 | 20–40 分钟 |
| 1.1 | MCP 的变更内容 (2026-07-28) | 当前规范中的无状态协议、扩展框架和功能弃用 | [指南](./01-CoreConcepts/mcp-2026-07-28.md) | 初级 | 20–40 分钟 |
| 02 | MCP 安全 | 安全威胁和最佳实践；企业检查清单为可选内容 | [了解更多](./02-Security/README.md) | 初级 | 20–40 分钟 |
| 2.1 | CIMD 和 DCR 授权 | 使用受保护的 MCP 服务器，对比优先采用的 CIMD 注册与已弃用的 DCR 回退方式 | [示例](./02-Security/samples/cimd-dcr-auth/README.md) | 高级 | 60–120 分钟 |
| 03 | MCP 入门 | 环境设置、基础服务器/客户端、集成 | [了解更多](./03-GettingStarted/README.md) | 初级 | 导航 |
| 3.1 | 首个服务器 | 创建你的第一个 MCP 服务器 | [指南](./03-GettingStarted/01-first-server/README.md) | 初级 | 45–90 分钟 |
| 3.2 | 首个客户端 | 开发基础 MCP 客户端 | [指南](./03-GettingStarted/02-client/README.md) | 初级 | 45–90 分钟 |
| 3.3 | 带 LLM 的客户端 | 集成大型语言模型 | [指南](./03-GettingStarted/03-llm-client/README.md) | 初级 | 45–90 分钟 |
| 3.4 | VS Code 集成 | 在 VS Code 中使用 MCP 服务器 | [指南](./03-GettingStarted/04-vscode/README.md) | 初级 | 45–90 分钟 |
| 3.5 | stdio 服务器 | 使用 stdio 传输创建服务器 | [指南](./03-GettingStarted/05-stdio-server/README.md) | 初级 | 45–90 分钟 |
| 3.6 | HTTP 流式传输 | 在 MCP 中实现 HTTP 流式传输 | [指南](./03-GettingStarted/06-http-streaming/README.md) | 初级 | 45–90 分钟 |
| 3.7 | Microsoft Foundry Toolkit | 将 Microsoft Foundry Toolkit 与 MCP 配合使用 | [指南](./03-GettingStarted/07-aitk/README.md) | 初级 | 45–90 分钟 |
| 3.8 | 测试 | 测试你的 MCP 服务器实现 | [指南](./03-GettingStarted/08-testing/README.md) | 中级 | 45–90 分钟 |
| 3.9 | 部署 | 将 MCP 服务器部署到生产环境 | [指南](./03-GettingStarted/09-deployment/README.md) | 中级 | 60–120 分钟 |
| 3.10 | 高级服务器用法 | 使用高级服务器实现高级功能并改进架构 | [指南](./03-GettingStarted/10-advanced/README.md) | 高级 | 60–120 分钟 |
| 3.11 | 简单身份验证 | 从入门开始讲解身份验证和 RBAC 的章节 | [指南](./03-GettingStarted/11-simple-auth/README.md) | 中级 | 60–120 分钟 |
| 3.12 | MCP 主机 | 配置 Claude Desktop、Cursor、Cline 和其他 MCP 主机 | [指南](./03-GettingStarted/12-mcp-hosts/README.md) | 初级 | 45–90 分钟 |
| 3.13 | MCP Inspector | 使用 Inspector 工具调试和测试 MCP 服务器 | [指南](./03-GettingStarted/13-mcp-inspector/README.md) | 初级 | 30–45 分钟 |
| 3.14 | 向用户或模型提问 (已移动) | 保留供旧书签使用：在 3.18 中向用户提问，在 5.6 或 3.3 中向模型提问 | [接下来学习什么](./03-GettingStarted/14-sampling/README.md) | 参考 | 5 分钟 |
| 3.15 | MCP Apps | 构建 MCP Apps | [指南](./03-GettingStarted/15-mcp-apps/README.md) | 高级 | 60–120 分钟 |
| 3.16 | 什么是 Foundry Toolbox？ | **可选——需要云资源.** 使用 MCP Inspector 和 Python 列出 Microsoft Foundry 工具箱中的工具；需要 Azure (付费资源) | [指南](./03-GettingStarted/16-foundry-toolbox/README.md) | 中级 | 30–45 分钟 |
| 3.17 | 无状态请求与显式句柄 | 发现、元数据、调用方绑定的篮子，以及通过轮询路由的两个副本；Python、TypeScript、C#，以及核心交换的 Java 和 Rust 移植版 | [指南](./03-GettingStarted/17-stateless-core/README.md) | 中级 | 45–60 分钟 |
| 3.18 | 多轮用户输入 | 引导、明确同意、受保护的续接状态和安全重试；URL 模式可在浏览器中发起请求而不暴露凭据；Python、TypeScript、C#，以及 Java URL 模式兼容客户端 | [指南](./03-GettingStarted/18-multi-round-trip/README.md) | 中级 | 45–60 分钟 |
| 3.19 | 订阅与变更事件 | 监听变更、确认、筛选、在流中断后重新监听，并使用操作键去重重试；Python | [指南](./03-GettingStarted/19-subscriptions/README.md) | 中级 | 30–45 分钟 |
| 3.20 | 迁移 November 对等端 | 探测新旧对等端，仅在允许时回退，绝不在授权错误时回退，并通过线路跟踪证明运行的是哪个版本；Python 实验，附有 Python、TypeScript、C 的迁移卡#、Java 和 Rust | [指南](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 高级 | 60–75 分钟 |
| 04 | 实用实现 | SDK、调试、测试、可复用提示模板 | [了解更多](./04-PracticalImplementation/README.md) | 中级 | 60–120 分钟 |
| 4.1 | 分页 | 使用基于游标的分页处理大型结果集 | [指南](./04-PracticalImplementation/pagination/README.md) | 中级 | 45–90 分钟 |
| 4.2 | 缓存 | 缓存目录，同时不共享租户数据： `ttlMs`, `cacheScope`、为每个授权上下文设置专用缓存，并在发生变更时使缓存失效 | [指南](./04-PracticalImplementation/caching/README.md) | 中级 | 30–45 分钟 |
| 05 | MCP 高级主题 | 多模态 AI、扩展、企业级应用 | [了解更多](./05-AdvancedTopics/README.md) | 高级 | 导航 |
| 5.1 | Azure 集成 | 与 Azure 集成 MCP | [指南](./05-AdvancedTopics/mcp-integration/README.md) | 高级 | 60–120 分钟 |
| 5.2 | 多模态 | 使用多种模态 | [指南](./05-AdvancedTopics/mcp-multi-modality/README.md) | 高级 | 60–120 分钟 |
| 5.3 | OAuth2 演示 | 实现 OAuth2 身份验证 | [指南](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 中级 | 60–120 分钟 |
| 5.4 | 显式上下文 | 使用参数、资源 URI 和服务器签发的句柄；旧版 Roots 已在 MCP 中弃用 `2026-07-28` | [指南](./05-AdvancedTopics/mcp-root-contexts/README.md) | 高级 | 60–120 分钟 |
| 5.5 | 路由 | MCP 路由策略 | [指南](./05-AdvancedTopics/mcp-routing/README.md) | 高级 | 60–120 分钟 |
| 5.6 | 直接调用模型 | 直接通过模型提供商生成内容，并设置成本上限和单独的同意机制；旧版 Sampling 已在 MCP 中弃用 `2026-07-28` | [指南](./05-AdvancedTopics/mcp-sampling/README.md) | 高级 | 60–120 分钟 |
| 5.7 | 扩展 | 扩展 MCP 实现 | [指南](./05-AdvancedTopics/mcp-scaling/README.md) | 高级 | 60–120 分钟 |
| 5.8 | 安全 | 高级安全注意事项 | [指南](./05-AdvancedTopics/mcp-security/README.md) | 高级 | 60–120 分钟 |
| 5.9 | 网络搜索 | 实现网络搜索功能 | [指南](./05-AdvancedTopics/web-search-mcp/README.md) | 高级 | 60–120 分钟 |
| 5.10 | 实时流式传输 | 构建实时流式传输功能 | [指南](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 高级 | 60–120 分钟 |
| 5.11 | 实时搜索 | 实现实时搜索 | [指南](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 高级 | 60–120 分钟 |
| 5.12 | Entra ID 身份验证 | 使用 Microsoft Entra ID 进行身份验证 | [指南](./05-AdvancedTopics/mcp-security-entra/README.md) | 中级 | 60–120 分钟 |
| 5.13 | Foundry 集成 | 与 Microsoft Foundry 集成 | [指南](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 高级 | 60–120 分钟 |
| 5.14 | 上下文工程 | 有效上下文工程的技巧 | [指南](./05-AdvancedTopics/mcp-contextengineering/README.md) | 高级 | 60–120 分钟 |
| 5.15 | MCP 自定义传输 | 自定义传输实现 | [指南](./05-AdvancedTopics/mcp-transport/README.md) | 高级 | 60–120 分钟 |
| 5.16 | 协议功能 | 进度通知、取消、资源模板 | [指南](./05-AdvancedTopics/mcp-protocol-features/README.md) | 高级 | 60–120 分钟 |
| 5.17 | 对抗式多智能体推理 | 两个智能体使用共享 MCP 工具对立论证，再由评审智能体进行评估 | [指南](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 高级 | 60–120 分钟 |
| 5.18 | 使用 Foundry Toolbox 的托管智能体 | **可选 – 需要云服务.** 使用 Foundry toolbox 的 Python 或 .NET 托管智能体，带有调用方审批检查、版本固定和工具搜索；需要 Azure (付费资源) | [指南](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 高级 | 60–90 分钟 |
| 5.19 | Beta 扩展 | **选修.** 按生命周期阶段比较 Skills、Server Cards 和 Events；运行本地轮询模式的 Events 测试装置 | [指南](./05-AdvancedTopics/mcp-beta-extensions/README.md) | 高级 | 45–60 分钟 |
| 5.20 | Tasks 扩展 | 返回一个任务，而非一个承诺：选择加入、轮询、提供输入、取消，并在重启后恢复 (Beta 扩展)；Python、C# | [指南](./05-AdvancedTopics/mcp-tasks/README.md) | 高级 | 60–75 分钟 |
| 5.21 | 网关策略 | 授权网关实际转发的请求：检查路由以及 `Mcp-Param-*` 请求头与请求正文是否一致，根据令牌进行授权，提高所需作用域，传播 W3C 跟踪上下文，并安全重试丢失的写入；Python、TypeScript；可选 APIM 策略 | [指南](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 高级 | 75–90 分钟 |
| 5.22 | 企业身份验证 (选修) | 此令牌由谁签发，面向谁？比较用户委托、客户端凭据 (M2M) 以及 Enterprise-Managed Authorization ID-JAG 交换，按签发者和受众进行比较；仅使用本地签发者；Python、TypeScript | [指南](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | 高级 | 60–90 分钟 |
| 06 | 社区贡献 | 如何为 MCP 生态系统做贡献 | [指南](./06-CommunityContributions/README.md) | 中级 | 20–40 分钟 |
| 6.1 | 发现不等于信任 | 验证注册表条目、固定工具定义，并将发现与权限分开处理 | [指南](./06-CommunityContributions/discover-vs-trust/README.md) | 中级 | 45–60 分钟 |
| 07 | 早期采用经验 | 真实世界的实现案例 | [指南](./07-LessonsfromEarlyAdoption/README.md) | 中级 | 20–40 分钟 |
| 7.1 | Microsoft MCP 服务器 | 探索 Microsoft MCP 服务器示例 | [指南](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 中级 | 20–40 分钟 |
| 08 | MCP 最佳实践 | 性能、容错性、弹性 | [指南](./08-BestPractices/README.md) | 中级 | 20–40 分钟 |
| 8.1 | 可靠性 Sidecar | 探索可靠性模式 | [指南](./08-BestPractices/reliability-sidecars/README.md) | 中级 | 60–120 分钟 |
| 8.2 | 工具设计 | 设计出模型能够选择、客户端能够信任的工具：结构化结果、模式限制、固定定义 | [指南](./08-BestPractices/tool-design/README.md) | 中级 | 60–90 分钟 |
| 09 | MCP 案例研究 | 实际实现示例 | [指南](./09-CaseStudy/README.md) | 中级 | 20–40 分钟 |
| 9.1 | 文档 MCP 案例研究 | 探索文档服务器场景 | [指南](./09-CaseStudy/docs-mcp/README.md) | 中级 | 45–90 分钟 |
| 10 | 动手工作坊 | 使用 Microsoft Foundry Toolkit 构建 MCP 服务器 | [工作坊](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | 中级 | 导航 |
| 10.1 | 模型与智能体 | 探索模型与智能体 | [实验 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 中级 | 45–90 分钟 |
| 10.2 | 浏览器智能体 | 连接浏览器智能体 | [实验 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 中级 | 45–90 分钟 |
| 10.3 | 天气服务器 | 构建天气服务器 | [实验 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 中级 | 45–90 分钟 |
| 10.4 | 开发工作流 | 自动化 Git 和编辑器工作流 | [实验 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 中级 | 45–90 分钟 |
| 11 | MCP 服务器数据库集成 | 全面的 13 个实验动手学习路径，涵盖 PostgreSQL 集成 | [实验](./11-MCPServerHandsOnLabs/README.md) | 高级 | 导航 |
| 11.1 | 简介 | MCP 与数据库集成概述及零售分析用例 | [实验 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 高级 | 每个 45–90 分钟 |
| 11.2 | 核心架构 | 了解 MCP 服务器架构、数据库层和安全模式 | [实验 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 高级 | 每个 45–90 分钟 |
| 11.3 | 安全与多租户 | 行级安全、身份验证和多租户数据访问 | [实验 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | 高级 | 每个 45–90 分钟 |
| 11.4 | 环境设置 | 设置开发环境、Docker 和 Azure 资源 | [实验 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 高级 | 每个 45–90 分钟 |
| 11.5 | 数据库设计 | PostgreSQL 设置、零售架构设计和示例数据 | [实验 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | 高级 | 每个 45–90 分钟 |
| 11.6 | MCP 服务器实现 | 构建集成数据库的服务器 | [实验 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 高级 | 每个 45–90 分钟 |
| 11.7 | 工具开发 | 创建数据库查询工具和架构自省功能 | [实验 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 高级 | 每个 45–90 分钟 |
| 11.8 | 语义搜索 | 使用 Azure OpenAI 和 pgvector 实现向量嵌入 | [实验 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 高级 | 每个 45–90 分钟 |
| 11.9 | 测试与调试 | 测试策略、调试工具和验证方法 | [实验 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 高级 | 每个 45–90 分钟 |
| 11.10 | VS Code 集成 | 配置 VS Code MCP 集成和 AI Chat 使用 | [实验 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 高级 | 每个 45–90 分钟 |
| 11.11 | 部署策略 | Docker 部署、Azure Container Apps 和扩展注意事项 | [实验 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 高级 | 每个 45–90 分钟 |
| 11.11a | 两个真实副本 | **选修.** 使用共享存储在两个副本进程上运行相同调用，重启其中一个，安全重试并关联跟踪；可选设置预算上限的 Azure 模板 | [指南](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 高级 | 45–60 分钟 |
| 11.12 | 监控 | Application Insights、日志记录、性能监控 | [实验 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 高级 | 每个 45–90 分钟 |
| 11.13 | 最佳实践 | 性能优化、安全加固和生产环境建议 | [实验 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 高级 | 每个 45–90 分钟 |
| 12 | 工具 | 将 MCP 服务器连接到宿主应用程序 | [指南](./12-tooling/README.md) | 中级 | 20–40 分钟 |
| 12.1 | Copilot 应用 | 在 Copilot 应用中使用 MCP 服务器 | [指南](./12-tooling/01-copilot-app/README.md) | 中级 | 45–90 分钟 |

## 示例代码项目

选择一个计算器示例作为起点，然后探索实际实现。

### 基础 MCP 计算器示例

| 语言 | 描述 | 链接 |
|----------|-------------|------|
| C# | MCP 服务器示例 | [查看代码](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP 计算器 | [查看代码](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP 演示 | [查看代码](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP 服务器 | [查看代码](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP 示例 | [查看代码](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP 示例 | [查看代码](./03-GettingStarted/samples/rust/README.md) |

### 高级 MCP 实现

| 语言 | 描述 | 链接 |
|----------|-------------|------|
| C# | 高级示例 | [查看代码](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | 容器应用示例 | [查看代码](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | 高级示例 | [查看代码](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | 复杂实现 | [查看代码](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | 容器示例 | [查看代码](./04-PracticalImplementation/samples/typescript/README.md) |

## 必备背景知识

MCP 是一种协议：一套用于交换信息的通用规则。MCP <strong>主机</strong> 是一个管理与模型交互的应用程序，并为每个 MCP <strong>客户端</strong> 创建一个。它连接到的每个 MCP <strong>服务器</strong> 都只与一个服务器通信。服务器会提供工具、资源和提示等功能。模型本身并不是 MCP 客户端。

## 帮助与资源

- 使用 [学习指南](./study_guide.md) 查看可视化路线图和推荐的学习路径，使用 [术语表](./00-Introduction/glossary.md) 了解不熟悉的术语，并通过 [更新日志](./changelog.md) 了解课程更新。
- 加入 [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) 讨论 MCP，或访问 [Microsoft Foundry 开发者论坛](https://aka.ms/foundry/forum) 提供产品反馈并报告错误。
- 探索 [MCP 文档](https://modelcontextprotocol.io/) 和 [MCP 社区](https://modelcontextprotocol.io/community/communication).

### 多语言支持

#### 翻译由以下项目维护： [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯语](../ar/README.md) | [孟加拉语](../bn/README.md) | [保加利亚语](../bg/README.md) | [缅甸语 (缅甸)](../my/README.md) | [中文 (简体)](./README.md) | [中文 (繁体，香港)](../zh-HK/README.md) | [中文 (繁体，澳门)](../zh-MO/README.md) | [中文 (繁体，台湾)](../zh-TW/README.md) | [克罗地亚语](../hr/README.md) | [捷克语](../cs/README.md) | [丹麦语](../da/README.md) | [荷兰语](../nl/README.md) | [爱沙尼亚语](../et/README.md) | [芬兰语](../fi/README.md) | [法语](../fr/README.md) | [德语](../de/README.md) | [希腊语](../el/README.md) | [希伯来语](../he/README.md) | [印地语](../hi/README.md) | [匈牙利语](../hu/README.md) | [印度尼西亚语](../id/README.md) | [意大利语](../it/README.md) | [日语](../ja/README.md) | [卡纳达语](../kn/README.md) | [高棉语](../km/README.md) | [韩语](../ko/README.md) | [立陶宛语](../lt/README.md) | [马来语](../ms/README.md) | [马拉雅拉姆语](../ml/README.md) | [马拉地语](../mr/README.md) | [尼泊尔语](../ne/README.md) | [尼日利亚皮钦语](../pcm/README.md) | [挪威语](../no/README.md) | [波斯语 (法尔西语)](../fa/README.md) | [波兰语](../pl/README.md) | [葡萄牙语 (巴西)](../pt-BR/README.md) | [葡萄牙语 (葡萄牙)](../pt-PT/README.md) | [旁遮普语 (古尔穆基文)](../pa/README.md) | [罗马尼亚语](../ro/README.md) | [俄语](../ru/README.md) | [塞尔维亚语 (西里尔字母)](../sr/README.md) | [斯洛伐克语](../sk/README.md) | [斯洛文尼亚语](../sl/README.md) | [西班牙语](../es/README.md) | [斯瓦希里语](../sw/README.md) | [瑞典语](../sv/README.md) | [他加禄语 (菲律宾语)](../tl/README.md) | [泰米尔语](../ta/README.md) | [泰卢固语](../te/README.md) | [泰语](../th/README.md) | [土耳其语](../tr/README.md) | [乌克兰语](../uk/README.md) | [乌尔都语](../ur/README.md) | [越南语](../vi/README.md)

> **优先克隆到本地?**
>
> 此存储库包含 50 多种语言的翻译，这会显著增加下载大小。若要在不下载翻译的情况下克隆，请使用稀疏检出：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 这样即可获取完成课程所需的所有内容，同时大幅缩短下载时间。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 为学习社区贡献力量

在像你这样的学习者的贡献下，本课程内容会不断完善! 无论是修正错别字、建议更清晰的说明，还是添加新示例，你的贡献都能帮助其他初学者取得成功。

感谢 Microsoft 最有价值专家 [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) 贡献代码示例。

我们致力于营造友好、互助的贡献流程。大多数贡献都需要签署贡献者许可协议 (CLA)，但自动化工具会顺利引导你完成整个流程。

## 📜 开源学习

本课程采用 MIT [许可证](../../LICENSE)授权，这意味着你可以自由使用、修改和分享。本课程旨在让世界各地的开发者都能轻松获取 MCP 知识，而这正是对这一使命的支持。
## 🤝 贡献指南

本项目欢迎大家贡献和提出建议。大多数贡献都需要你同意
贡献者许可协议 (CLA) ，声明你有权授予我们相关权利，并且确实授予了我们
使用你所提交贡献的权利。详情请访问 <https://cla.opensource.microsoft.com>.

提交拉取请求后，CLA 机器人会自动判断你是否需要提供
CLA，并在 PR 中添加相应标记 (例如，状态检查、评论)。只需按照机器人提供的说明操作即可
。在所有使用我们 CLA 的存储库中，你只需完成一次此流程。

本项目已采用 [Microsoft 开源行为准则](https://opensource.microsoft.com/codeofconduct/).
如需了解更多信息，请参阅 [行为准则常见问题](https://opensource.microsoft.com/codeofconduct/faq/) 或
联系 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他问题或意见。

---

*准备好开启 MCP 之旅了吗？从 [模块 00 - MCP 简介](./00-Introduction/README.md) 开始，迈出探索模型上下文协议开发世界的第一步!*



## 🎒 其他课程
我们的团队还制作了其他课程! 欢迎查看：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![面向初学者的 LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![面向初学者的 LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![面向初学者的 LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / 边缘计算 / MCP / 智能体
[![面向初学者的 AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![面向初学者的边缘 AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![面向初学者的 MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![面向初学者的 AI 智能体](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![面向初学者的生成式 AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心学习
[![面向初学者的机器学习](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![面向初学者的数据科学](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![面向初学者的 AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![面向初学者的网络安全](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![面向初学者的 Web 开发](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![面向初学者的物联网](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR 开发入门](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![用于 AI 结对编程的 Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![适用于 C 的 Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 探索之旅](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
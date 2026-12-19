# MCP 初学者学习指南

按照五个阶段，从了解 MCP 到构建、保护并应用
自己的集成。请从 [主 README](./README.md)开始，使用课程
地图规划学习，并将
[术语表](./00-Introduction/glossary.md) 放在手边，以便查阅不熟悉的术语。

本课程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
为目标版本。我们于
2026 年 12 月 3 日检查了该规范和链接的课程入口。课程的目标版本并不保证所有
外部主机或服务都支持该版本；请遵循相应课程中的兼容性说明。

## 选择你的学习路径

- **MCP 新手:** 从 [了解](#stage-1-understand)开始，然后完成
  [构建](#stage-2-build), [保护](#stage-3-secure)和
  [应用](#stage-4-apply) 阶段，再选择一个 [深入探索](#stage-5-go-further) 主题。
- **可选快速通道:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **预计 180–345 分钟 (约 3–6 小时)，不含环境设置.** 此路径
  跳过构建阶段的课程；在 [第 2 阶段](#stage-2-build) 之前重新学习这些课程，
  然后再依赖 LLM 客户端、主机集成或远程传输。
- **已构建本地服务器:** 查看了解和构建阶段的里程碑，
  然后从保护阶段开始。选择一种语言即可，无需尝试每种实现。
- **在没有云访问权限的情况下探索:** 学习了解阶段，并在构建阶段完成本地
  服务器/和客户端练习。模型提供商、身份提供商和
  部署练习有各自的先决条件；不要仅仅为了阅读课程就配置服务。
  。

## 开始之前

了解阶段不需要 MCP 经验或云帐户。要完成构建阶段，请熟悉在一种受支持的语言中
编辑文件和运行终端命令。
使用 [入门指南](./03-GettingStarted/README.md) 来准备该语言的
运行时、包管理器和编辑器。每个示例 README 都会提供自己的
依赖项和命令。

一个 [主机](./00-Introduction/glossary.md#host) 管理模型访问和权限；
其 [客户端](./00-Introduction/glossary.md#client) 与
[服务器](./00-Introduction/glossary.md#server)通信。模型可以提议发起一次
[工具](./00-Introduction/glossary.md#tool) 调用，但模型本身不是 MCP 客户端。
在连接真实数据或具有写入能力的工具之前，先从本地计算器开始。

**级别说明入门所需技能:** 初级表示没有 MCP 相关经验；
中级表示能够构建并检查本地工具；高级表示还能够测试该工具，并说明其授权边界。
。

**所有时间均为规划估算值，并非实测完成时间.** 概念或案例阅读预留
20–40 分钟，普通实践课程预留 45–90 分钟，高级集成预留 60–120 分钟。例外情况
会在下方标出。时间不包括运行时安装、下载、云资源配置
和故障排查。导航索引和其他语言的解决方案
不计为额外的限时课程。
。

## 五阶段学习路径

| 阶段 | 目标 | 达到以下条件后即可继续…… |
| --- | --- | --- |
| [1. 了解](#stage-1-understand) | 说明协议及其边界 | 区分主机、客户端、服务器、工具、资源和提示。 |
| [2. 构建](#stage-2-build) | 运行并检查本地服务器和客户端 | 调用工具、检查其参数和结果，并说明所用传输方式。 |
| [3. 保护](#stage-3-secure) | 在共享集成之前保护访问 | 区分身份验证与授权，并拒绝未经授权的操作。 |
| [4. 应用](#stage-4-apply) | 在实际场景中测试并使用集成 | 展示一项通过的测试、说明失败原因，并证明部署控制措施合理。 |
| [5. 深入探索](#stage-5-go-further) | 选择一个专攻方向或参与贡献 | 完成所选分支，并记录其假设和局限。 |

每门课程在下方都有一个 <strong>所属阶段</strong> 。文件夹编号保持不变：
学习顺序不只是目录顺序。配套示例和解决方案
README 与其父课程属于同一阶段。参考资料和
术语表可以在任何阶段查阅。

## 第 1 阶段：了解

**入门要求:** 无 MCP 经验。 **级别:** 初级。
按以下顺序阅读；将术语表用作参考，而不是背诵材料。

| 顺序 | 课程 | 预计时间 |
| --- | --- | --- |
| 1 | [00 引言](./00-Introduction/README.md) | 20–40 分钟 |
| 2 | [01 核心概念](./01-CoreConcepts/README.md) | 20–40 分钟 |
| 3 | [2026-07-28 规范](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 分钟 |

**检查点:** 说明主机如何通过客户端调用服务器，并分别举例说明一个
资源、一个 [资源](./00-Introduction/glossary.md#resource),
[提示](./00-Introduction/glossary.md#prompt)和一个工具。说明为什么工具
描述并不授予执行该工具的权限。然后继续构建阶段。

## 第 2 阶段：构建

**入门要求:** 通过了解阶段检查点，并配置好一个编程环境。
**级别:** 初级。先完成
[环境设置](./03-GettingStarted/README.md)，然后按核心顺序进行。
LLM 客户端需要按照该课程中的说明配置提供商；
不要将凭据放入源文件。

| 顺序 | 课程 | 预计时间 |
| --- | --- | --- |
| 1 | [03.01 第一个服务器](./03-GettingStarted/01-first-server/README.md) | 45–90 分钟 |
| 2 | [03.02 客户端](./03-GettingStarted/02-client/README.md) | 45–90 分钟 |
| 3 | [03.03 使用 LLM 的客户端](./03-GettingStarted/03-llm-client/README.md) | 45–90 分钟 |
| 4 | [03.04 VS Code 集成](./03-GettingStarted/04-vscode/README.md) | 45–90 分钟 |
| 5 | [03.05 stdio 传输](./03-GettingStarted/05-stdio-server/README.md) | 45–90 分钟 |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 分钟 |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 分钟 |
| 可选 | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 分钟 |
| 可选 | [03.12 配置 MCP 主机](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 分钟 |
| 可选 – 需要云环境 | [03.16 什么是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure、付费资源) | 30–45 分钟 |

对于 03.02， [完整的客户端示例](./03-GettingStarted/02-client/complete_examples.md)
属于可选的配套材料，不是另一个限时核心步骤。

可选课程是用于练习其他主机/工具的内容，并非
后续所有课程的先决条件。请遵循课程中列出的编辑器和帐户要求。
如果没有模型提供商帐户，请先完成本地服务器/客户端
和传输练习，之后再回来完成 LLM 练习。

使用 Inspector 时，请使用修补后的 2.18.0 版本，并选择现代协议。
如果你的注册表中没有此版本，
[Inspector 指南](./03-GettingStarted/13-mcp-inspector/README.md) 会链接到一个
从源代码构建的 CLI 替代方案。不要改用受影响的 2.17.0 版本。

**检查点:** 通过客户端发起计算器调用，检查结果，
并说明 [stdio](./00-Introduction/glossary.md#stdio) 与
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
的区别。如果有帮助，现在可以 [03.08 测试](./03-GettingStarted/08-testing/README.md)
中练习本地检查；该课程所属阶段为应用。在本地使用未经身份验证的示例，
然后再继续保护阶段，之后才能使用敏感数据或共享服务器。

## 第 3 阶段：保护

**入门要求:** 通过构建阶段检查点。 **级别:** 实践部分为中级；
安全概述适合初学者。配套阅读材料
的级别会在下方分别列出。
在向应用添加凭据之前，请先阅读概述。

| 顺序 | 课程 | 预计时间 |
| --- | --- | --- |
| 1 | [02 安全概述](./02-Security/README.md) | 20–40 分钟 |
| 2 | [03.11 简单身份验证](./03-GettingStarted/11-simple-auth/README.md) | 60–120 分钟 |
| 3 | [05 OAuth 授权](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 分钟 |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 分钟 |

Entra 练习需要租户/应用配置，相关说明见其
README。如果没有相应访问权限，请只阅读设计内容，不要配置资源。
基本身份验证或独立的
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) 演示不能替代
MCP HTTP 授权流程。

根据需要阅读以下配套材料；它们都属于保护阶段。企业
检查清单只是可选参考资料，并非启动首个本地服务器的先决条件。

| 阅读材料或练习 | 级别 | 预计时间 |
| --- | --- | --- |
| [安全最佳实践](./02-Security/mcp-security-best-practices.md) | 中级至高级 | 30 分钟 |
| [安全控制](./02-Security/mcp-security-controls.md) | 高级 | 40 分钟 |
| [最佳实践速查参考](./02-Security/mcp-best-practices.md) | 中级 | 30 分钟 |
| [Azure Content Safety 概念](./02-Security/azure-content-safety.md) | 初级至中级 | 20 分钟 |
| [Azure Content Safety 实现](./02-Security/azure-content-safety-implementation.md) (设计参考) | 中级 | 20 分钟 |
| [CIMD 与旧版 DCR 对比](./02-Security/samples/cimd-dcr-auth/README.md) | 高级 | 60–120 分钟 |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) 用于描述
客户端元数据； [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
是已弃用的注册替代方案。

**检查点:** 说明 [身份验证](./00-Introduction/glossary.md#authentication)
与 [授权](./00-Introduction/glossary.md#authorization)的区别，指出
访问令牌的目标服务，并在本地练习中演示如何拒绝
未经授权的请求。OAuth 和 Entra 课程位于此阶段，
尽管它们存放在模块 05 中。请在
部署课程以及任何依赖身份验证的深入探索集成之前重新学习这些内容。

## 第 4 阶段：应用

**入门要求:** 通过保护阶段检查点。 **级别:** 中级。
返回模块 03 学习测试和部署，然后在
模块 04 中应用这些技能，在模块 08 中查看可靠性内容，并从模块 09 中选择一个案例研究。
部署需要满足课程中列出的平台特定先决条件，并可能
产生费用；部署设计并不能证明环境已准备就绪。

| 顺序 | 课程 | 预计时间 |
| --- | --- | --- |
| 1 | [03.08 测试](./03-GettingStarted/08-testing/README.md) | 45–90 分钟 |
| 2 | [03.09 部署](./03-GettingStarted/09-deployment/README.md) | 60–120 分钟 |
| 3 | [04 实践实现](./04-PracticalImplementation/README.md) | 60–120 分钟 |
| 4 | [04 分页](./04-PracticalImplementation/pagination/README.md) | 45–90 分钟 |
| 可选练习 | [04 缓存](./04-PracticalImplementation/caching/README.md) | 30–45 分钟 |
| 5 | [08 最佳实践](./08-BestPractices/README.md) | 20–40 分钟 |
| 可选练习 | [08 可靠性 Sidecar](./08-BestPractices/reliability-sidecars/README.md) | 60–120 分钟 |
| 可选练习 | [08 工具设计](./08-BestPractices/tool-design/README.md) | 60–90 分钟 |
| 6 | [09 案例研究概述](./09-CaseStudy/README.md) | 20–40 分钟 |

完成核心练习后再选择案例研究。这些案例是可选项，并非要求
部署所有提及的服务：

| 案例研究 | 预计时间 |
| --- | --- |
| [旅行代理](./09-CaseStudy/travelagentsample.md) | 20–40 分钟 |
| [Azure DevOps 和 YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 分钟 |
| [文档检索、学习计划和编辑器集成](./09-CaseStudy/docs-mcp/README.md) | 45–90 分钟 |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 分钟 |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 分钟 |
| [社交发布](./09-CaseStudy/publora-social-publishing.md) | 20–40 分钟 |

**检查点:** 运行所选示例的检查，说明一种预期的
失败情况，并指出其外部服务和权限要求。
分享之前，请返回“安全”部分，并在配置
更改后再次进行测试。继续学习一个“深入探索”分支；无需完成所有分支。

## 阶段 5：深入探索

**入门要求:** 完成检查点，并满足下方分支的先决条件。
选择符合你目标的主题，而不是按目录顺序阅读所有高级课程。
高级主题索引 [高级主题索引](./05-AdvancedTopics/README.md)
和 [示例索引](./05-AdvancedTopics/samples/README.md) 将阅读内容与
相应实现联系起来。OAuth 和 Entra 仍归入“安全”部分。

### 扩展你的实现

**级别:** 高级。以经过测试的本地服务器作为起点。
需要使用提供商支持的主题要求提供相应课程中列出的凭据和
资源；直接由提供商生成内容并不是已弃用的 MCP Sampling 功能。
对于直接生成练习，请选择与 Responses API 和推理力度设置
兼容的受支持部署。查看课程的
先决条件和费用；本地测试无需云帐户。

| 课程 | 其他先决条件或重点 | 预计时间 |
| --- | --- | --- |
| [03.10 高级服务器用法](./03-GettingStarted/10-advanced/README.md) | 工具、资源和提示 | 60–120 分钟 |
| [03.14 询问用户或模型 (已迁移)](./03-GettingStarted/14-sampling/README.md) | 保留供旧书签使用；指向 3.18 (询问用户) 以及 5.6 或 3.3 中的 (询问模型) | 5 分钟 |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | 支持 Apps 的兼容宿主 | 60–120 分钟 |
| [03.16 什么是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md) (可选——需要云服务) | Azure 订阅，以及包含 toolbox 的 Foundry 项目 (付费资源) | 30–45 分钟 |
| [03.17 无状态请求和显式句柄](./03-GettingStarted/17-stateless-core/README.md) | 首个服务器/客户端课程；Python、TypeScript 或 C# (Java 和 Rust 端口仅涵盖核心交互)；不依赖云服务 | 45–60 分钟 |
| [03.18 多轮往返的用户输入](./03-GettingStarted/18-multi-round-trip/README.md) | 无状态请求；Python、TypeScript 或 C#；非敏感的本地输入；Python 中的 URL 模式，以及用于验证 Java URL 模式一致性的客户端 | 45–60 分钟 |
| [03.19 订阅和变更事件](./03-GettingStarted/19-subscriptions/README.md) | 无状态请求和缓存实验；仅 Python；不依赖云服务 | 30–45 分钟 |
| [03.20 迁移一个 November 对等端并验证运行的协议](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 无状态请求；Python 实验，以及适用于 Python、TypeScript、C#、Java 和 Rust 的迁移卡片；不依赖云服务 | 60–75 分钟 |
| [05 Azure 集成](./05-AdvancedTopics/mcp-integration/README.md) | 用于实际工作的 Azure 配置 | 60–120 分钟 |
| [05 多模态](./05-AdvancedTopics/mcp-multi-modality/README.md) | 模型/提供商对所选媒体的支持 | 60–120 分钟 |
| [05 OAuth 部署设计附录](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (可选) | [本地 OAuth 课程](./05-AdvancedTopics/mcp-oauth2-demo/README.md) 和 [案例研究](./09-CaseStudy/README.md) | 60–120 分钟 |
| [05 显式上下文](./05-AdvancedTopics/mcp-root-contexts/README.md) | 资源 URI 和授权 | 60–120 分钟 |
| [05 路由](./05-AdvancedTopics/mcp-routing/README.md) | 请求处理和工具架构 | 60–120 分钟 |
| [05 直接调用模型](./05-AdvancedTopics/mcp-sampling/README.md) | 显式模型提供商配置、费用限制和用户同意 | 60–120 分钟 |
| [05 扩展](./05-AdvancedTopics/mcp-scaling/README.md) | 应用可靠性和部署课程 | 60–120 分钟 |
| [05 安全强化](./05-AdvancedTopics/mcp-security/README.md) | 先重温“安全”部分 | 60–120 分钟 |
| [05 Web 搜索工具示例](./05-AdvancedTopics/web-search-mcp/README.md) | 用于实时搜索的 SerpAPI 凭据 | 60–120 分钟 |
| [05 实时流式传输](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 可流式传输的 HTTP 和取消 | 60–120 分钟 |
| [05 实时搜索](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 搜索工作流和结果处理 | 60–120 分钟 |
| [05 Foundry 代理集成](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 用于实时集成的 Foundry 配置 | 60–120 分钟 |
| [05 上下文工程](./05-AdvancedTopics/mcp-contextengineering/README.md) | 显式上下文和工具结果 | 60–120 分钟 |
| [05 自定义传输](./05-AdvancedTopics/mcp-transport/README.md) | 标准传输和 JSON-RPC | 60–120 分钟 |
| [05 协议功能](./05-AdvancedTopics/mcp-protocol-features/README.md) | 发现、元数据和错误 | 60–120 分钟 |
| [05 对抗性多代理推理](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 代理编排和受限的工具访问 | 60–120 分钟 |
| [05.18 使用 Foundry Toolbox 的托管代理](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (可选——需要云服务) | 课程 03.16；Azure 订阅、包含 toolbox 的 Foundry 项目，以及已部署的模型 (付费资源)；仅 Python 或 .NET | 60–90 分钟 |
| [05.19 Beta 扩展：Skills、Server Cards 和 Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (选修) | 协议功能；仅 Python；本地轮询模式 Events 测试夹具 | 45–60 分钟 |
| [05.20 Tasks 扩展：返回任务，而非承诺](./05-AdvancedTopics/mcp-tasks/README.md) | 协议功能；Python 或 C#；本地任务存储 | 60–75 分钟 |
| [05.21 网关策略：授权网关实际转发的请求](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 无状态请求和 OAuth 基础知识；Python 或 TypeScript；本地颁发者；可选的 APIM 策略未应用 | 75–90 分钟 |
| [05.22 企业身份验证：此令牌由谁颁发，又是颁发给谁的？](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth 基础知识和 [安全课程](./02-Security/README.md)；Python 或 TypeScript；仅使用本地颁发者，不使用 Entra 或 Okta 租户 | 60–90 分钟 |

### 向社区学习

**级别:** 中级。带着具体问题或小改动来讨论。
先阅读 06，再阅读 07；将服务器指南用作参考，而不是视为对
其中列出的所有集成的认可。

| 课程 | 预计时间 |
| --- | --- |
| [06 社区贡献](./06-CommunityContributions/README.md) | 20–40 分钟 |
| [06 发现不等于信任](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 分钟 |
| [07 早期采用经验](./07-LessonsfromEarlyAdoption/README.md) | 20–40 分钟 |
| [07 Microsoft MCP 服务器指南](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 分钟 |

### 构建完整工作流

**级别:** 中级。遵循
[模块 10 的先决条件](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
准备 Python、Git、编辑器，以及所选浏览器/模型练习。
按顺序完成以下实验：

| 实验 | 预计时间 |
| --- | --- |
| [10.1 探索模型和代理](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 分钟 |
| [10.2 连接浏览器代理](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 分钟 |
| [10.3 构建天气服务器](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 分钟 |
| [10.4 自动化开发工作流](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 分钟 |

### 添加数据库检索

**级别:** 高级。使用
[数据库和 RAG 实验概览](./11-MCPServerHandsOnLabs/README.md)
来选择离线练习或已配置 PostgreSQL/Azure 练习。
学习 [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
和 [embeddings](./00-Introduction/glossary.md#embedding) 这些应用概念，
而不是额外的 MCP 原语。按顺序完成实验；它们共同构建一个应用。

| 实验 | 预计时间 |
| --- | --- |
| [11.00 简介](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 分钟 |
| [11.01 架构](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 分钟 |
| [11.02 安全](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 分钟 |
| [11.03 设置](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 分钟 |
| [11.04 数据库](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 分钟 |
| [11.05 MCP 服务器](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 分钟 |
| [11.06 工具](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 分钟 |
| [11.07 语义搜索](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 分钟 |
| [11.08 测试](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 分钟 |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 分钟 |
| [11.10 部署](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 分钟 |
| [11.10 选修：两个真实副本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 分钟 |
| [11.11 监控](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 分钟 |
| [11.12 最佳实践](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 分钟 |

### 探索另一个宿主

**级别:** 中级。使用
[工具概览](./12-tooling/README.md) 并在连接服务器之前检查宿主支持的
协议修订版本和权限模型。

| 课程 | 预计时间 |
| --- | --- |
| [12.01 GitHub Copilot 应用中的 MCP](./12-tooling/01-copilot-app/README.md) | 45–90 分钟 |

**检查点:** 说明所选分支新增的内容，在可用时重现其本地
练习，并区分本地测试夹具与实时提供商
行为。更改传输方式、
凭据、数据访问或副作用时，请返回“测试”和“安全”部分。

## 继续学习

使用 [术语表](./00-Introduction/glossary.md) 查看定义，
[使用 MCP 官方文档](https://modelcontextprotocol.io/) 了解协议
指南，并通过 [MCP GitHub 组织](https://github.com/modelcontextprotocol)
了解 SDK 和规范的开发情况。

如需贡献小幅改进，请遵循
[社区贡献](./06-CommunityContributions/README.md).
课程包含特定语言的示例、源代码插图和
自动生成的翻译；进行源代码更改时，请以英文课程及其示例
README 为起点。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
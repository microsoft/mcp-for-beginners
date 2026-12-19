# 高级 MCP 主题

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python 示例使用 **3.13.17** 和官方 `mcp` SDK **2.3.0**.
OAuth 示例使用 Java **25.0.5.1+2**, Spring AI **2.1.0**, 和 MCP Java
SDK **2.2.0**. 请参阅 [可运行示例](./samples/README.md) 了解所有提供程序版本固定信息
以及 [OAuth 配置](./mcp-oauth2-demo/README.md) 了解 Maven 和 Spring Boot 版本。

[![高级 MCP：安全、可扩展的多模态 AI 代理](../../../translated_images/zh-CN/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

选择图像观看课程视频。

探索多模态集成、可扩展性、安全性和企业级
Model Context Protocol 应用中的集成 (MCP) 应用。

## 本模块在学习路径中的位置

模块编号并不表示每节课的阅读顺序。在学习旅程的两个节点返回此
索引：

1. **第 3 阶段：授权.** 完成 [模块 02 安全](../02-Security/README.md)
   和 [简单身份验证](../03-GettingStarted/11-simple-auth/README.md).
   然后学习 [OAuth](./mcp-oauth2-demo/README.md) 和
   [Microsoft Entra ID](./mcp-security-entra/README.md)，按此顺序。然后返回
   到 [测试](../03-GettingStarted/08-testing/README.md) 和部署。
2. **第 5 阶段：高级主题.** 学完 [模块 09](../09-CaseStudy/README.md),
   后返回此处，根据目标选择其他课程。可以从
   [集成](./mcp-integration/README.md)开始，也可以从表格中选择主题。

OAuth 和 Entra 课程属于中级；其他课程属于高级。
预计安排 **每节课 60–120 分钟**, 不包括环境设置、下载
和云资源配置。此索引用于导航，而非定时课程。

## 概述

使用本地示例了解协议行为，然后在部署前分别评估身份、
服务可用性和容量。

可运行课程使用现代发现机制和逐请求元数据，不需要
初始化握手或协议会话。已弃用的 Roots 和 Sampling
示例已替换为显式上下文和直接提供程序调用。
Tasks 是可选扩展，而非实验性核心功能。
多轮往返请求 (MRTR) 允许服务器请求额外输入，并让
客户端使用响应重试操作。

## 学习目标

完成本课程后，你将能够：

- 在 MCP 框架中实现多模态功能
- 为高需求场景设计可扩展的 MCP 架构
- 应用符合 MCP 安全原则的最佳安全实践
- 将 MCP 与企业 AI 系统和框架集成
- 优化生产环境中的性能和可靠性

## 课程与示例项目

| 链接 | 标题 | 说明 |
| ------ | ------- | ------------- |
| [5.1 与 Azure 集成](./mcp-integration/README.md) | 与 Azure 集成 | 了解如何在 Azure 上集成 MCP 服务器 |
| [5.2 多模态示例](./mcp-multi-modality/README.md) | MCP 多模态示例 | 音频、图像和多模态响应示例 |
| [5.3 MCP OAuth2 示例](./mcp-oauth2-demo/README.md) | OAuth2 演示 | 本地资源绑定授权和真实 MCP 工具；部署到 Azure 需要单独配置和验证。 |
| [5.4 显式上下文](./mcp-root-contexts/README.md) | 显式上下文 | 通过参数、资源 URI 和经授权的服务器签发句柄传递上下文 |
| [5.5 路由](./mcp-routing/README.md) | 路由 | 了解不同类型的路由 |
| [5.6 直接调用模型](./mcp-sampling/README.md) | 直接调用模型 | 使用有界且经过显式配置的提供程序调用，替代已弃用的 Sampling |
| [5.7 扩展](./mcp-scaling/README.md) | 扩展 | 了解扩展 |
| [5.8 安全](./mcp-security/README.md) | 安全 | 保护 MCP 服务器 |
| [5.9 Web 搜索示例](./web-search-mcp/README.md) | Web 搜索 MCP | 集成 SerpAPI 的 Python MCP 服务器和客户端，可进行实时网页、新闻、产品搜索和问答。演示多工具编排、外部 API 集成和健壮的错误处理。 |
| [5.10 实时流式传输](./mcp-realtimestreaming/README.md) | 流式传输 | 在当今数据驱动的世界中，实时数据流已变得至关重要，企业和应用需要即时访问信息，以便及时做出决策。 |
| [5.11 实时 Web 搜索](./mcp-realtimesearch/README.md) | Web 搜索 | 了解 MCP 如何通过为 AI 模型、搜索引擎和应用提供标准化的上下文管理方式，改变实时 Web 搜索。 |
| [5.12 Model Context Protocol 服务器的 Entra ID 身份验证](./mcp-security-entra/README.md) | Entra ID 身份验证 | Microsoft Entra ID 提供强大的云端身份和访问管理解决方案，有助于确保只有经授权的用户和应用才能与 MCP 服务器交互。 |
| [5.13 Microsoft Foundry 代理集成](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry 集成 | 了解如何将 Model Context Protocol 服务器与 Microsoft Foundry 代理集成，通过标准化的外部数据源连接，实现强大的工具编排和企业 AI 功能。 |
| [5.14 上下文工程](./mcp-contextengineering/README.md) | 上下文工程 | 探索 MCP 服务器上下文工程技术的未来机遇，包括上下文优化、动态上下文管理，以及在 MCP 框架内有效进行提示工程的策略。 |
| [5.15 MCP 自定义传输](./mcp-transport/README.md) | 自定义传输 | 了解如何为专门的 MCP 通信场景实现自定义传输机制。 |
| [5.16 深入了解协议功能](./mcp-protocol-features/README.md) | 协议功能 | 掌握高级协议功能，包括进度通知、请求取消、资源模板和错误处理模式。 |
| [5.17 对抗式多智能体推理](./mcp-adversarial-agents/README.md) | 对抗式代理 | 让两个立场相反的代理共享同一组 MCP 工具，通过结构化辩论发现幻觉、揭示边缘案例，并生成校准得更好的输出。 |
| [5.18 使用 Foundry Toolbox 托管代理](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **可选——需要云资源.** 构建一个 Python 或 .NET 托管代理，从 Microsoft Foundry toolbox 获取工具；对于需要审批的工具，先询问用户；固定 toolbox 版本，并使用工具搜索。需要 Azure (付费资源). |
| [5.19 Beta 扩展](./mcp-beta-extensions/README.md) | 扩展 | **选修.** 按生命周期阶段和日期比较 Skills、Server Cards 和 Events，然后运行本地轮询模式的 Events 测试装置。这些都不是必需的核心功能。 |
| [5.20 Tasks 扩展：返回任务，而非承诺](./mcp-tasks/README.md) | 扩展 | 协商 Beta Tasks 扩展，为耗时较长的工具调用返回持久任务句柄，然后轮询、提供输入 `tasks/update`、取消，并在重启后恢复。未选择加入时，Tasks 不会启用。 |
| [5.21 网关策略：授权网关实际转发的请求](./mcp-gateway-policy/README.md) | 网关 | 检查路由和 `Mcp-Param-*` 标头是否与正文一致，根据令牌授权，逐步提升所需作用域，传递 W3C 跟踪上下文，并安全重试丢失的写入。支持 Python 和 TypeScript，并可选用 APIM 策略。 |
| [5.22 企业身份验证：此令牌由谁签发，面向谁？](./mcp-enterprise-auth/README.md) | 企业授权 (选修) | 使用本地签发方，按签发方和受众比较用户委托、客户端凭据和 Enterprise-Managed Authorization ID-JAG 交换。支持 Python 和 TypeScript。 |
## 运行和验证

对于本地 Python 示例，请在以下位置打开 PowerShell： `05-AdvancedTopics` 并
创建并激活虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

客户端会打印所选协议、工具、资源和有界的
观测结果。测试命令会报告通过//失败摘要。如果
PowerShell 执行策略阻止激活，请在每条命令中使用 `.\.venv\Scripts\python.exe`
代替 `python` 。如果无法安装依赖项，
请检查 Python 版本和软件包错误，然后再试。

在安装 Python 3.13.14 的 Windows 上，stdio 客户端和离线笔记本在发现过程中超时，未能完成
；按如下所示设置该项后， `PYTHONUNBUFFERED=1`两者都能运行。
根本原因尚不明确，而且此解决方法在 Python 3.13.17 中的表现可能
有所不同。如果发现过程仍然超时，请使用
进程内队列练习，并报告失败，而不要将其视为
成功运行。

此 [示例索引](./samples/README.md) 将每节课程映射到可执行源代码。
测试使用带有模拟云/提供程序边界的实际官方 MCP 客户端。
此 [离线笔记本](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
无需云凭据。对于代理集成，请使用 Python 桥接程序
和离线协议练习。

**未经验证:** 此处尚未测试 Azure/Foundry、外部身份提供程序、SerpAPI
和代理部署，因为无法获取所需的资源
和凭据。尚未测量负载特性；请根据你的部署环境进行
测量。
合成的本地数据已明确标注，
绝不会作为生产环境的备用方案。本地算术 HTTP 示例并非安全部署；
如需受保护的传输，请使用 OAuth 示例，并查看当前的
[授权](./mcp-security/README.md) 要求。

## 更多参考资料

如需了解最新的 MCP 高级主题信息，请参阅：

- [MCP 文档](https://modelcontextprotocol.io/)
- [MCP 规范 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub 仓库](https://github.com/modelcontextprotocol)
- [开放全球应用安全项目 (OWASP) 风险][owasp] -
  安全风险与缓解措施
- [Sherpa 安全研讨会](https://azure-samples.github.io/sherpa/) -
  实践安全培训

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## 要点

- 多模态 MCP 实现将 AI 能力扩展到文本处理之外
- 通过有测量依据的水平和垂直扩展来扩展企业部署
- 全面的安全措施可保护数据并确保适当的访问控制
- 通过明确的边界集成 Azure OpenAI 和 Microsoft Foundry
- 优化架构并有计划地管理资源

## 练习

针对具体用例设计企业级 MCP 实现：

1. 确定用例的多模态需求
2. 概述保护敏感数据所需的安全控制措施
3. 设计能够应对负载变化的可扩展架构
4. 规划与企业 AI 系统的集成点
5. 记录潜在的性能瓶颈和缓解策略

## 更多资源

- [Azure OpenAI 文档](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry 文档](https://learn.microsoft.com/azure/foundry/)

---

## 接下来

在第 3 阶段，从 [OAuth](./mcp-oauth2-demo/README.md)开始。在第 5 阶段，
从 [集成](./mcp-integration/README.md) 开始，或使用课程表
选择高级主题。完成所选主题后，继续了解
[社区贡献](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
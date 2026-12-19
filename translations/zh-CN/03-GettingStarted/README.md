# 入门

本课程针对 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![构建你的第一个 MCP 服务器](../../../translated_images/zh-CN/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(点击上方图片观看本课程视频)_

## 你的学习路径

首先完成 [核心概念](../01-CoreConcepts/README.md)。然后按顺序学习以下
课程。一个 <strong>服务器</strong> 会提供工具或数据；一个 <strong>客户端</strong> 会连接
到服务器。大型语言模型 (LLM) 在前两课中并非必需。
Stdio 指标准输入和标准输出：主机用于与本地服务器进程交换
消息的数据流。

1. [构建你的第一个服务器](01-first-server/README.md).
2. [创建客户端](02-client/README.md).
3. [为客户端添加 LLM](03-llm-client/README.md).
4. [在 Visual Studio Code 中使用服务器](04-vscode/README.md).
5. [使用本地 stdio 传输](05-stdio-server/README.md).
6. [使用 Streamable HTTP](06-http-streaming/README.md).
7. [检查和调试服务器](13-mcp-inspector/README.md).

接下来，学习 [MCP 安全](../02-Security/README.md)，然后学习
[简单身份验证](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)，以及
[Microsoft Entra 安全](../05-AdvancedTopics/mcp-security-entra/README.md).
之后返回这里学习 [测试](08-testing/README.md) 和
[部署](09-deployment/README.md)，然后继续学习
[实践实现](../04-PracticalImplementation/README.md).

### 可选学习路径

探索 [Microsoft Foundry Toolkit](07-aitk/README.md) 或
[其他 MCP 主机](12-mcp-hosts/README.md) （在你能够运行本地服务器之后）。
完成核心学习路径后，试试 [高级服务器用法](10-advanced/README.md),
[无状态请求和显式句柄](17-stateless-core/README.md),
[多轮用户输入](18-multi-round-trip/README.md) (包括
URL 模式：在浏览器中提问，无需暴露凭据),
[订阅和变更事件](19-subscriptions/README.md),
[迁移 November 对等端，并验证运行的是哪种协议](20-migrate-legacy-peer/README.md)，或者
[MCP Apps](15-mcp-apps/README.md)。这些内容超出了初学者学习路径的范围。

独立的 Sampling 演示已移除。请参阅
[第 3.14 课的迁移位置](14-sampling/README.md)：在第 3.18 课中询问用户，或在
第 5.6 课中直接调用模型。

**可选——需要云服务:** [什么是 Foundry Toolbox？](16-foundry-toolbox/README.md)
列出了 Microsoft Foundry 工具箱中的工具。它需要 Azure (付费资源)
，不属于免费的初学者课程。

模型上下文协议 (MCP) 是一种开放协议，用于规范应用程序向 LLM 提供上下文的方式。可以把 MCP 想象成 AI 应用的 USB-C 接口——它提供了一种标准化方式，可将 AI 模型连接到不同的数据源和工具。

## 学习目标

完成本课后，你将能够：

- 为 C#、Java、Python、TypeScript 和 JavaScript 设置 MCP 开发环境
- 构建和部署具有自定义功能的基础 MCP 服务器 (资源、提示和工具)
- 创建可连接到 MCP 服务器的主机应用程序
- 测试和调试 MCP 实现
- 了解常见的设置难题及其解决方案
- 将 MCP 实现连接到常用 LLM 服务

## 设置 MCP 环境

开始使用 MCP 之前，先准备好开发环境并了解基本工作流程非常重要。本节将引导你完成初始设置步骤，确保顺利开始使用 MCP。

### 先决条件

开始 MCP 开发之前，请确保你已准备好：

- <strong>开发环境</strong>: 适用于你所选语言的 (C#、Java、Python、TypeScript 或 JavaScript)
- **IDE/编辑器**: Visual Studio、Visual Studio Code、IntelliJ、Eclipse、PyCharm 或任何现代代码编辑器
- <strong>包管理器</strong>: NuGet、Maven/Gradle、pip 或 npm/yarn
- **API 密钥**: 仅用于调用外部 AI 服务的示例；第一个
  本地服务器和客户端不需要密钥。请勿将密钥提交到源代码管理中。


### 官方 SDK

在接下来的章节中，你将看到使用 Python、TypeScript、
Java 和 .NET 构建的解决方案。以下是官方 SDK。

MCP 的 SDK 支持 `2026-07-28` 正按不同语言分别推出。
运行示例前，请检查其包版本和 SDK 的发行说明，
以确认支持的协议修订版本。请参阅
[官方 SDK 列表](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - 与 Microsoft 合作维护
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - 与 Spring AI 合作维护
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 官方 TypeScript 实现
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 官方 Python 实现 (`MCPServer`，在 `FastMCP` SDK 2.x 之前称为)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - 官方 Kotlin 实现
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - 与 Loopwork AI 合作维护
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - 官方 Rust 实现
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - 官方 Go 实现

## 检查理解情况

1. MCP 客户端和 MCP 服务器有什么区别？
2. 哪种传输方式会将本地服务器作为子进程启动？
3. 向其他用户开放服务器之前，你应该学习什么？

MCP 客户端连接到服务器，而服务器会提供工具等功能。
stdio 传输使用本地子进程。在向他人开放服务器之前，
请先学习安全阶段的内容。

## 要点总结

- 借助特定语言的 SDK，设置 MCP 开发环境很简单
- 构建 MCP 服务器需要创建工具并使用清晰的架构注册工具
- MCP 客户端连接到服务器和模型，以利用扩展功能
- 测试和调试对于实现可靠的 MCP 至关重要
- 部署选项涵盖从本地开发到基于云的解决方案

## 练习

我们提供了一组示例，用于补充本节各章节中的练习。此外，每章还包含自己的练习和作业

- [Java 计算器](./samples/java/calculator/README.md)
- [.NET 计算器](./samples/csharp/README.md)
- [JavaScript 计算器](./samples/javascript/README.md)
- [TypeScript 计算器](./samples/typescript/README.md)
- [Python 计算器](./samples/python/README.md)

## 其他资源

- [在 Azure 上使用模型上下文协议构建代理](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## 接下来是什么

从第一课开始： [创建你的第一个 MCP 服务器](01-first-server/README.md)

完成 Inspector 后，请按照
[你的学习路径](#your-learning-path) 继续学习模块 4 之前，先完成安全和测试阶段。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
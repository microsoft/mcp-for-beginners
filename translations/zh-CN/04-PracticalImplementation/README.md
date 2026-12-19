# 实践实现

[![构建、测试和部署 MCP 应用程序](../../../translated_images/zh-CN/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

当视频展示的是较旧的 SDK 语法时，请使用下方带版本的源代码。

本章将 MCP 概念转化为可用的工具、资源、提示和
客户端。先从本地示例开始，验证其协议行为，然后
考虑远程部署所需的其他控制措施。

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **预计练习时间:** 60–120 分钟，
不包括环境设置、下载和云资源配置。

## 开始之前

请先完成 [测试](../03-GettingStarted/08-testing/README.md) 和
[部署](../03-GettingStarted/09-deployment/README.md) 课程。
你应能够运行本地服务器，使用客户端调用工具，并
说明远程访问为何需要身份验证和授权。选择
一种你看得懂的语言；无需安装每种运行时。

一个 **SDK** (软件开发工具包) 是一组用于构建软件的库。
软件。 **stdio** (标准输入/输出) 允许客户端与其启动的进程交换消息。
在进程之间交换消息。 <strong>缓存</strong> 会存储结果以供可能的重复使用；
缓存元数据会告知客户端是否可以重复使用结果，以及可以重复使用多久。
<strong>网关</strong> 位于客户端和服务器之间，可以检查或路由网络
请求。

## 学习目标

完成本课程后，你将能够：

- 使用官方 SDK 实现 MCP 功能。
- 调试并测试实际的客户端与服务器交互。
- 构建可重复使用的工具、资源和提示。
- 设计可组合多个工具的工作流。
- 说明分页、故障处理和远程部署边界。

## 练习：选择一个示例

1. 选择一行，并按照其中的设置和测试说明操作。如果想同时查看服务器和客户端，Python 是一个
   不错的入门选择。
2. 找到一个已注册的工具，并跟踪其输入如何经由客户端调用传递
   及其结果。然后，如果示例提供资源或提示，也找到一个。
3. 在示例的测试中运行一次无效输入检查。判断该
   故障属于验证错误、工具错误还是连接问题。
4. 然后返回此处完成练习和下面的知识检查。

示例 README 使用 PowerShell 命令；请在其指定的
目录中运行。设置步骤和依赖项因语言而异。

| 示例 | SDK 目标 | 运行时目标 | 重点 |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP 服务器和本地 Aspire 编排 |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`、Spring AI `2.1.0` | JDK `25.0.5.1+2`、Maven `3.9.16` | Spring 集成和提供方边界 |
| [JavaScript](samples/javascript/README.md) | 模块化服务器/客户端 `2.4.0` | Node.js `26.14.0` | 补全工具、资源模板、事件 |
| [TypeScript](samples/typescript/README.md) | 模块化服务器/客户端 `2.4.0` | Node.js `26.14.0` | 类型化对应版本和共享协议测试 |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | 工具、资源、提示、完整客户端 |
| [分页](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | 有界目录分页和经过验证的游标 |
| [缓存](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` 和 `cacheScope` 提示、缓存模式、共享存储 |

这些是验证目标，并不保证每个外部主机或
服务都支持此修订版。SDK 版本和协议修订版使用
不同的版本号。请遵循各示例自身的设置说明和依据。

Node 和 Python 的补全工具使用 `demo-model` 以及模拟响应。
它们不会调用提供方，也不能证明真实模型的质量、延迟或令牌
用量。适用时，测试会注入提供方边界；实时云调用
仍需单独检查。

官方参考资料：

- [SDK 概览](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [当前规范](https://modelcontextprotocol.io/specification/2026-07-28/)

## 实现服务器原语

<strong>资源</strong> 通过 URI 提供上下文。列出资源或资源模板，
然后读取特定 URI。Python 示例提供了 `models://` 和一个
`greeting://{name}` 模板。如果数据并非公开，访问资源仍需授权。
数据不是公开的。

<strong>提示</strong> 提供可重复使用的消息，供应用程序呈现给
模型。Python 的 `review_code` 提示会将提供的代码插入审查
请求；它不会运行代码或自行执行审查。

<strong>工具</strong> 通过输入架构提供可调用的操作。模型可以提出
调用，但执行、用户批准和访问权限由宿主控制。验证
参数，授权所请求的操作，并在
失败时返回清晰可见的错误。仅进行架构验证并不能授权操作。

请阅读链接的源代码，而不要复制较旧的 `.tool(...)`、初始化或
服务器到客户端回调片段。Node 示例使用模块化 SDK
注册方式和现代的 `serveStdio` 入口点。Python 客户端固定
该修订版并显式发送发现请求，从而避免其 SDK 的合成
固定发现缓存。

## 测试协议行为

现代协议不使用 `initialize`,
`notifications/initialized`，也不使用 `Mcp-Session-Id`。每个请求都带有其
版本和客户端元数据。服务器实现 `server/discover`，返回
服务器元数据，并拒绝不受支持的修订版。

测试会启动真实的客户端和服务器。有些测试通过 stdio 在
进程之间交换消息；另一些测试则向环回地址发送 HTTP 请求，该地址
仅在你自己的机器上可用。有些测试还会检查原始消息，
包括结果类型和缓存元数据，而不只是 Inspector 格式化后的
显示内容。

Node 共享测试套件会安装两种语言版本、构建 TypeScript，
并从 JavaScript 启动运行。Python 测试套件也会启动分页
和缓存程序。具体命令请参阅各自的 README。

对于 stdio 服务器，请勿将日志输出到 stdout。重试之前先诊断故障；
如果没有应用操作键和对账机制，重试写入操作可能会
重复其副作用。应用程序使用操作键这一标识符来识别同一写入操作的重试；
服务器必须检查并记录该键，保护措施才能生效。对账是指在决定下一步操作之前，
先检查写入是否已经生效。对于较大的
列表，请参阅
分页练习 [分页练习](pagination/README.md).

## Inspector CLI 设置

Inspector 是一种可选工具，用于向 MCP 服务器发送请求；
示例测试并不需要它。请参阅 [从源代码构建的说明](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
以构建 Inspector `2.18.0`，然后在 PowerShell 中设置 CLI 路径：

```powershell
$env:INSPECTOR_CLI = $inspector
```

返回所选示例的目录，并运行其文档中列出的 CLI 命令。
务必指定 `--protocol-era modern`：否则，即席命令默认使用
旧版。 `--connect-timeout 15000` 以毫秒为单位。使用一个可变参数
`--tool-arg` 选项来传入多个 `key=value` 参数。

这会构建 CLI，而不是交互式 Web 应用程序。仅使用
非敏感的示例数据；使用私有数据前请先检查依赖项。

## 保护远程部署

本地 stdio 示例依赖受信任的进程启动方式。将其置于
网络监听器后面，并不会自动添加身份验证或授权。
对于 Streamable HTTP，每个请求都需要匹配的 `Mcp-Method` ，并且在
需要时还需提供 `Mcp-Name` 标头。网关必须保留请求正文和必需的
元数据，验证或转发适当的身份验证质询，并且
不得重新引入已移除的会话 ID 或旧版 `/sse` 流程。

Azure API Management 是网关的一个示例。它可以应用策略并
限制请求速率，但服务器仍必须检查令牌是否为其签发，
以及调用方是否有权执行所请求的操作。不要将面向其他资源的令牌直接传递给下游服务。
不要将面向其他资源的令牌直接传递给下游服务。
从日志中删除凭据和敏感请求正文。

本地示例通过后，请使用以下部署练习：

1. 选择 HTTP 示例，并记录其实际端口、端点和运行时。
2. 打包当前源代码，不要假定旧版外部模板与协议兼容。
   将机密保存在平台的机密存储中。
3. 开放公共访问前，先配置 HTTPS 和授权。检查令牌是否
   面向此服务器，并且只授予
   调用方所需的权限。
4. 配置网关请求/标头处理和有界请求大小，
   执行时间和速率。
5. 使用真实的 SDK 客户端，通过网关验证发现请求和获准的操作。
   同时验证缺少令牌、受众错误、权限不足
   以及冲突的方法/名称标头都会导致失败。
6. 在不记录令牌或原始私密内容的前提下，测试清理、凭据轮换和可观测性。
   测试清理、凭据轮换和可观测性，且不要记录令牌或原始私密内容。

本地示例不会配置远程部署、身份提供方
或网关策略。公开服务之前，请分别验证这些内容。
配置资源可能产生费用；请使用测试订阅并清理
资源。

请参阅 [授权规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及 [安全课程](../02-Security/README.md) 再进行部署。

## 练习

为你所在领域的问题设计一个工作流：

1. 确定三到四个有用的操作及其所需权限。
2. 绘制宿主、模型提供方、MCP 客户端和服务器之间的交互关系。
3. 使用可运行示例实际采用的 SDK 模式实现一个操作。
4. 添加一条提示，说明如何使用它，但不授予额外权限。
5. 测试成功执行、无效输入、拒绝访问和重复请求。
6. 确定哪些状态需要显式句柄、到期时间或操作键。

## 检查理解情况

1. 工具、资源和提示有什么区别？
2. 为什么仅进行架构验证并不能授权工具调用？
3. 客户端必须如何处理分页游标？

**答案:** 工具执行操作，资源提供上下文，
提示则提供可重复使用的消息。授权会单独决定调用方是否可以执行该操作。
按原样传回游标，直到服务器不再返回下一个游标。
按原样传回游标，直到服务器不再返回下一个游标。

## 总结和后续步骤

你已经跟踪了一个本地 MCP 操作，并考虑了跨越网络
边界后有哪些变化。接下来学习 [分页](pagination/README.md) 和
[缓存](caching/README.md) ，完成针对性可选练习，然后将所学内容
应用到
[最佳实践](../08-BestPractices/README.md) 和
[案例研究](../09-CaseStudy/README.md)中。若要深入探索可选分支，请参阅
[高级主题](../05-AdvancedTopics/README.md).

**上一课:** [部署 MCP 服务器](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
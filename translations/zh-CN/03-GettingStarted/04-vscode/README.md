# 在 GitHub Copilot Agent 模式中使用服务器

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 初级。 **预计时长:** 45–90 分钟，不包括设置时间。
**先决条件:** [创建客户端](../02-client/README.md)、一个本地 MCP
服务器、Visual Studio Code 和 GitHub Copilot 扩展。
本练习使用 Node.js 26.14.0 LTS 和完整的仓库克隆。

**学习路径:** [上一课：带有 LLM 的客户端](../03-llm-client/README.md) |
[下一课：stdio 传输](../05-stdio-server/README.md).

Visual Studio Code 搭配 GitHub Copilot 是一个 MCP 主机。该主机会为每个服务器创建一个
MCP 客户端，使该服务器的工具可在编辑器中使用。例如，GitHub MCP 服务器可以让你通过提示
与 GitHub 交互，而不必在终端中逐一输入每条命令。
（此片段在布局中无对应内容）

## 概述

本课程介绍如何将 MCP 服务器连接到 Visual Studio Code 中的
Copilot 会话。

## 学习目标

完成本课程后，你将能够：

- 通过 Visual Studio Code 使用 MCP 服务器。
- 通过 GitHub Copilot 运行工具等功能。
- 配置 Visual Studio Code 以查找和管理 MCP 服务器。

## 使用方法

使用 VS Code 界面将服务器添加到 Copilot 会话。在启动服务器之前，检查
服务器的命令和权限。

### 较早版本的界面示例

这些屏幕截图展示的是较早版本的界面。请按照下面的当前步骤
操作 Copilot 会话。

![较早版本的聊天模式菜单，已选择 Agent。](../../../../translated_images/zh-CN/chat-mode-agent.729a22473f822216.webp)
![较早版本的工具选择器，列出了 fetch 和 memory 服务器工具。](../../../../translated_images/zh-CN/agent-mode-select-tools.522c7ba5df0848f8.webp)
![较早版本的服务器列表，显示已停止的 fetch 和 memory 服务器。](../../../../translated_images/zh-CN/mcp-list-servers.fce89eefe3f30032.webp)

接下来的章节将进一步介绍如何使用可视化界面。

## 方法

总体而言，我们需要按以下方式进行：

- 配置文件以查找 MCP 服务器。
- 启动/连接到该服务器，以便它列出自身的功能。
- 通过 GitHub Copilot Chat 界面使用这些功能。

现在我们已经了解了整个流程，接下来通过练习尝试在 Visual Studio Code 中使用 MCP 服务器。

## 练习：使用服务器

在本练习中，我们将配置 Visual Studio Code 来查找你的 MCP 服务器，以便通过 GitHub Copilot Chat 界面使用它。

### -1- 构建服务器

本示例假设你已在 VS Code 中打开此仓库，并开始介绍
[TypeScript 第一个服务器](../01-first-server/solution/typescript/README.md).
首先在该服务器自己的项目文件夹中构建它：

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- 将服务器添加到 Copilot

1. 在 VS Code 聊天会话中，选择 **Copilot** 作为会话目标。
1. 打开命令面板，运行 **MCP: Add Server**, 并选择 **Command
   (stdio)**.
1. 输入 `node` 后接已构建文件的绝对路径
   `01-first-server/solution/typescript/build/index.js` ，该文件位于你的检出目录中。
   如果路径中包含空格，请将其放在引号中。
1. 为服务器命名 `hello-mcp`，然后选择 **Global** > **Copilot 全局**.
   接受服务器信任提示之前，请先仔细检查。

引导式设置使用 Copilot 的原生配置。较旧的
`.vscode/mcp.json` `servers` 格式由编辑器管理，属于已弃用的
Local harness；符合条件的现有条目可以转发，但
不应作为新 Copilot 设置的默认选项。请参阅
[配置参考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
，了解工作区共享和兼容性。

### -3- 运行工具

1. 请 Copilot 使用 `hello-mcp` addition 工具计算 22 加 1。
1. 如果出现提示，请检查并批准工具调用。查看工具调用详情，
   确认它使用了 `add` 工具并返回了 23。

如果服务器未能启动，请检查绝对路径，并确认 `node` 已在
你的 PATH 中，然后通过 **MCP: List Servers**. 检查服务器输出。
如需 [更多帮助，请参阅](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## MCP 故障排除

将服务器添加到 Copilot，调用其 `add` 工具，并检查结果。
不再需要服务器时，请将其禁用。

## 解决方案

[解决方案](./solution/README.md)

## 要点

本章要点如下：

- 搭配 GitHub Copilot 的 Visual Studio Code 是一个主机，它会为
  连接的每个 MCP 服务器创建一个客户端。
- 你可以通过 GitHub Copilot Chat 界面与服务器交互。
- Copilot 原生配置与较旧的编辑器管理格式不同。
  不要将 API 密钥放入共享配置文件中。

## 检查你的理解

为什么除了聊天回复之外还要检查工具调用？工具调用详情会
显示调用了哪个 MCP 工具以及它返回了什么。

## 示例

- [Java 计算器](../samples/java/calculator/README.md)
- [.NET 计算器](../samples/csharp/README.md)
- [JavaScript 计算器](../samples/javascript/README.md)
- [TypeScript 计算器](../samples/typescript/README.md)
- [Python 计算器](../samples/python/README.md)

## 其他资源

- [Visual Studio 文档](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## 下一步

- 下一课： [创建 stdio 服务器](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
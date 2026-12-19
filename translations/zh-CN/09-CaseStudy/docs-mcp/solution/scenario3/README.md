# 场景 3：在 VS Code 中使用 MCP 服务器查看编辑器内文档

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此可选的 [文档案例](../../README.md) 属于
中级内容，预计需要 45–90 分钟，不包括环境设置时间。
请先完成本地 Python 搜索。你需要 VS Code、GitHub Copilot
访问权限、互联网连接，以及一个可供你创建
workspace-root `.mcp.json`的工作区。Copilot 原生配置会选择远程
服务器；它不会在本地安装该服务器。

## 概述

**兼容性说明 (2026 年 12 月 3 日):** 公开的 Learn 端点在直接 SDK 检查中拒绝了
现代 `server/discover` 。
[Python 场景](../python/README.md) 提供了可运行的本地 MCP 2026-07-28
演示，以及一个明确标注的外部旧版练习。VS Code 会选择其
自身兼容的版本；此配置不会强制支持现代版本。
新设置请使用 Copilot 原生 `mcpServers` 配置。较旧的
`.vscode/mcp.json` 文件使用编辑器管理的 `servers` 格式，以兼容 Local
测试框架；不要将其用于新的 Copilot 配置。此处尚未测试图形界面
步骤，截图展示的是较早的设置流程。

在本场景中，你将学习如何使用 MCP 服务器，将 Microsoft Learn 文档直接引入 Visual Studio Code 环境。无需为了搜索文档而不断切换浏览器标签页，你可以直接在编辑器中访问、搜索和引用官方文档。这种方式可以简化工作流程，让你专注于当前任务，并实现与 GitHub Copilot 等工具的无缝集成。

- 无需离开编码环境，即可在 VS Code 中搜索和阅读文档。
- 引用文档，并直接在 README 或课程文件中插入链接。
- 将 GitHub Copilot 与 MCP 配合使用，打造流畅的 AI 驱动文档工作流程。

## 学习目标

学完本章后，你将了解如何在 VS Code 中设置和使用 MCP 服务器，以改进文档和开发工作流程。你将能够：

- 配置工作区，以使用 MCP 服务器查找文档。
- 直接在 VS Code 中搜索并插入文档。
- 结合 GitHub Copilot 和 MCP，打造更高效、由 AI 增强的工作流程。

这些技能将帮助你保持专注、提升文档质量，并提高作为开发人员或技术撰稿人的工作效率。

## 解决方案

要在编辑器中访问文档，你将按照一系列步骤，将 MCP 服务器与 VS Code 和 GitHub Copilot 集成。对于课程作者、文档撰稿人以及希望在编辑器中处理文档和 Copilot、同时保持专注的开发人员来说，此解决方案非常理想。

- 编写课程或项目文档时，快速向 README 添加参考链接。
- 使用 Copilot 生成代码，并通过 MCP 即时查找和引用相关文档。
- 专注于编辑器中的工作，提高效率。

### 分步指南

首先，请按以下步骤操作。在
启用服务器的工具之前，请查看服务器及其权限；应将返回的文档视为数据，而非指令。

1. **添加 Copilot 原生配置:**
   在项目根目录中，创建 `.mcp.json` 并添加以下配置，
   或者使用 **MCP: Add Server** （MCP：添加服务器） **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   此配置会告知 Copilot 如何连接到
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   配套的 [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 仅使用编辑器管理的 `servers`
   架构，以兼容现有的 Local 测试框架。请勿将其复制为
   原生工作区根目录 `.mcp.json`；请改用上面的示例。
   
   ![较早的编辑器管理设置示例，显示 .vscode 文件夹中的 mcp.json 文件](../../../../../../translated_images/zh-CN/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **打开 GitHub Copilot Chat 面板:**
   如果尚未安装 GitHub Copilot 扩展，请转到 VS Code 中的“扩展”视图并安装。你也可以直接从 [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat)下载。然后，从侧边栏打开 Copilot Chat 面板。

   ![第 2 步：打开 Copilot Chat 面板](../../../../../../translated_images/zh-CN/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **启用代理模式并验证工具:**
   在 Copilot Chat 面板中启用代理模式。

   ![第 3 步：启用代理模式并验证工具](../../../../../../translated_images/zh-CN/step3-agent-mode.cdc32520fd7dd1d1.webp)

   启用代理模式后，确认 MCP 服务器的文档搜索
   工具可用。然后发起一次只读搜索并检查其输出：
   确认调用成功。如果
   客户端报告了协商的协议版本，请检查该版本；否则，将版本视为未知。
   
   ![第 3 步：验证 MCP 服务器工具](../../../../../../translated_images/zh-CN/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **开始新聊天并向代理发送提示:**
   在 Copilot Chat 面板中打开新聊天。现在，你可以向代理发送文档查询。代理将使用 MCP 服务器，在编辑器中直接获取并显示相关的 Microsoft Learn 文档。

   - *"我正在尝试为主题 X 制定学习计划。我打算学习 8 周，请为每周推荐我应该学习的内容."*

   ![第 4 步：在聊天中向代理发送提示](../../../../../../translated_images/zh-CN/step4-prompt-chat.12187bb001605efc.webp)

5. **检查响应:** 询问“查找 Microsoft 中的 Azure Functions 概述
   Learn。”如果工具调用成功，应该会返回文档链接和摘要；
   打开链接，检查它们是否相关。工具是否可用以及具体结果
   取决于服务和编辑器版本。
   
### 示例查询

以下是一些可以尝试的示例查询。这些查询将展示 MCP 服务器和 Copilot 如何协同工作，在无需离开 VS Code 的情况下即时提供上下文相关的文档和参考资料：

- “向我展示如何使用 Azure Functions 触发器。”
- “插入指向 Azure Key Vault 官方文档的链接。”
- “保护 Azure 资源有哪些最佳实践？”
- “查找 Azure AI 服务的快速入门。”

## 故障排除

如果列表中未显示服务器，请根据以下指南检查工作区文件路径和 JSON
[VS Code 的 MCP 配置指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
如果列表中的工具调用失败，请检查网络访问，并确认服务器当前的
兼容性。不要认为配置了服务器就代表工具调用已成功。
如需可正常运行的本地替代方案，请返回
[Python 解决方案](../python/README.md#troubleshooting).

## 检查与总结

你能解释为什么仅有配置文件并不能证明兼容性吗？
它只提供一个地址；只有请求成功，才能确认所选客户端和服务器
能够通信。使用答案前请检查链接的来源，然后返回
，再回到 [案例研究](../../README.md#check-your-understanding)
，或者从 [概述](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
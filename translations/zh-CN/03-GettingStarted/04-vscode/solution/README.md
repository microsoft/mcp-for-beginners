# VS Code 配置示例

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

为 VS Code 中的 Copilot 配置本地服务器，然后对比旧版
由编辑器管理的配置格式。

## 学习内容

添加 stdio 服务器并检查工具调用结果。

## 先决条件

使用配备 Copilot 的 VS Code，以及 [TypeScript 第一个服务器](../../01-first-server/solution/typescript/README.md)
（在完整仓库克隆中构建）。

## 当前 Copilot 设置

构建 [TypeScript 第一个服务器](../../01-first-server/solution/typescript/README.md).
在 Copilot 会话中，运行 **MCP: Add Server**, 选择 **Command (stdio)**,
并输入 `node` 然后输入已构建的 `build/index.js`.
将其命名为 `hello-mcp` 并选择 **Global** > **Copilot Global**. 让 Copilot
使用其 `add` 工具并检查工具结果。查看 [课程](../README.md)
了解完整步骤。

## 旧版配置示例

以下配置是一个较旧的、由编辑器管理的示例，适用于已弃用的
Local harness。本地条目可以转发给 Copilot，但
.NET 示例中的 Local 专用输入提示无法转发。查看
[配置参考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
然后再重复使用它。

### 旧版编辑器管理的 mcp.json

这是一个供你参考的文件， [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)。将其复制到 `.vscode` 你在 VS Code 中打开的工作区文件夹。

根据需要更改服务器条目以指向你的服务器，包括运行它的完整命令。使用绝对路径，或 `${workspaceFolder}`：相对路径，例如 `build/index.js` 只有在你打开的工作区是服务器自身文件夹时才有效。

在上面提到的示例文件中，服务器条目如下所示。它假定你将此仓库作为工作区打开，并从 [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)启动 TypeScript 服务器，因此请先构建该服务器：

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

你可能需要输入 GitHub 仓库根目录，该目录可通过命令获取： `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js 条目对应于运行 `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`。.NET 条目也可以使用 `${workspaceFolder}` 代替 `${input:repository-root}` （如果你将该仓库作为工作区打开）。

- 根据服务器文件的位置或启动服务器所需内容，按照所选运行时和服务器位置调整此服务器条目。

## 使用旧版服务器中的功能

- 点击 `play` 图标（在将 *mcp.json* 添加到 *.vscode* 文件夹后），

    注意工具图标发生变化，表示可用工具数量增加。工具图标位于 GitHub Copilot 聊天输入框正上方。

## 在旧版界面中运行工具

- 在聊天窗口中输入与你的工具描述相符的提示。例如，要触发工具 `add` 输入类似“将 3 加到 20 上”的内容。

    你应该会看到聊天文本框上方出现一个工具选项，提示你选择并运行该工具，如下图所示：

    ![较早的聊天界面请求批准运行 add 工具。](../../../../../translated_images/zh-CN/vscode-agent.d5a0e0b897331060.webp)

    选择该工具后，如果你的提示与前面所述类似，应该会得到数值结果“23”。

## 故障排除

如果 Copilot 无法启动服务器，请检查服务器是否已构建，以及
配置的绝对路径是否指向 `build/index.js`.

## 检查你的理解

什么 `${workspaceFolder}` 在由编辑器管理的示例中指的是？它是
你在 VS Code 中打开的文件夹，因此服务器路径必须相对于该
文件夹。原生 Copilot 配置使用不同的格式。

## 总结

当前 Copilot 设置和旧版编辑器管理配置使用不同的
服务器注册格式。

## 下一步

继续学习 [stdio 传输](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
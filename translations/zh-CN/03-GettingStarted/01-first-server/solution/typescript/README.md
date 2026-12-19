# 运行此示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你将学到什么

启动服务器并检查它的工具、资源和提示。

## 先决条件

你需要 [Node.js](https://nodejs.org/) 26.14.0 LTS，其中包含 `npm` 和 `npx`。请使用受支持的 LTS 版本。
此示例配套于 [你的第一个服务器](../../README.md)。它提供一个
加法工具、一个问候资源和一个代码审查提示。请运行以下命令
（在此目录中）。

## 概念

工具用于执行操作，资源用于提供数据，提示则提供可
重复使用的消息。Stdio 通过进程的标准
输入和输出传输 MCP 消息。

## -1- 安装依赖项

```bash
npm ci
```

## -2- 构建示例

```bash
npm run build
```

这会将 `src/index.ts` 编译到 `build/index.js`.

## -3- 运行示例

```bash
npm start
```

服务器使用 stdio 传输，因此不会输出任何内容，并会等待客户端通过 stdin 连接。按 `Ctrl+C` 即可停止它。

## -4- 测试示例

你无需让第 3 步中的服务器持续运行：Inspector 会启动服务器的一个独立副本。运行以下命令：

```bash
npm run inspector
```

这应该会启动一个 Web 服务器，并提供可用于测试此示例的可视化界面。

连接服务器后：

- 尝试列出工具并运行 `add`，参数设为 2 和 4，你应该会在结果中看到 6。
- 前往资源和资源模板，然后选择 `greeting`，输入一个名称，你应该会看到包含所输入名称的问候语。
- 前往提示并选择 `review-code`，输入一些代码，你应该会看到要求审查代码的提示。

### 在 CLI 模式下测试

你运行的 Inspector 是一个 Node.js 应用。也可以通过运行以下命令以 CLI 模式启动它：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

这会列出服务器的工具。输出中包含一个 `add` 工具，其数值
`a` 和 `b` 输入类似如下所示；也可能会显示其他元数据：

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

要调用工具，请输入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

返回的文本包含 `3`，类似如下所示；也可能会显示其他元
数据：

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

要读取问候资源，请输入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

返回的内容包含问候语，类似如下所示；也可能会显示其他
元数据：

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> 了解更多关于 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## 故障排除

如果你的 npm 注册表中找不到 Inspector 2.18.0，请使用
[从源代码构建的说明](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
来构建其 CLI。通过源代码构建的 CLI 与 Web UI 相互独立。

## 检查你是否理解

Inspector 是否需要第 3 步中的服务器持续运行？不需要。Inspector
会启动自己的服务器。

## 摘要

该服务器通过 stdio 提供工具、资源模板和提示。

## 接下来

继续学习 [你的第一个客户端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# .NET 可流式传输 HTTP 服务器

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 以及官方 C# SDK 2.4.1。

通过可流式传输 HTTP 运行本地计算器服务器。

## 学习内容

发现并调用 HTTP 服务器的加法工具。

## 先决条件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (运行时 10.0.15) 和 [Node.js 26.14.0 LTS](https://nodejs.org/) (来运行 Inspector 2.18.0).
请在此目录中运行以下命令。
查看 [可流式传输 HTTP 课程](../../README.md).

SDK 以无状态方式处理请求，提供 `server/discover`，每个请求均包含版本和功能元数据，以及 `resultType` 字段。当前 HTTP 客户端会发送 `Mcp-Method` 并且在调用工具时还会发送 `Mcp-Name`；无需初始化握手或协议会话。

## -1- 安装依赖项

```bash
dotnet restore
```

## -2- 运行示例

```bash
dotnet run
```

服务器默认绑定到 `127.0.0.1:3001` ，并通过可流式传输
HTTP 在 `/mcp`上提供 MCP 服务。默认 Host 允许列表仅允许环回名称和
地址。不带 `Origin` 标头的请求会被接受；如果提供了
`Origin` ，则必须与请求的方案和授权部分完全匹配。本地
演示没有身份验证。添加 HTTPS 和授权，并配置
`AllowedHosts` 以使用你的部署主机名，然后再将其远程公开。

## -3- 测试示例

在运行以下命令之前，请先启动另一个终端，以 (确保服务器仍在运行).

在一个终端中运行服务器后，在另一个终端中打开终端并运行以下命令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

这应该会启动一个带有可视化界面的 Web 服务器，让你能够测试示例。

> 选择 **Streamable HTTP** 作为传输类型，并将 URL 设置为 `http://127.0.0.1:3001/mcp`.

连接服务器后： 

- 尝试列出工具并运行 `add_numbers`，参数为 2 和 4 时，你应该会在结果中看到 6。

> [!NOTE]
> C# 方法名为 `AddNumbers`；MCP C# SDK 会将其以 snake_case 形式发布为 `add_numbers`.

### 在 CLI 模式下测试

你可以通过运行以下命令直接在 CLI 模式下启动它：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

列表应包含 `add_numbers` ，输入为整数 `a` 和 `b`。完整的
响应还包括 `resultType`, `ttlMs`，以及 `cacheScope`.

要调用工具，请输入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

工具结果应包含 `3`.

> [!TIP]
> 详细了解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自动化协议测试

从完整的仓库克隆开始，按照 [.NET 测试说明](../../../tests/dotnet/README.md)执行。测试套件会检查工具发现、列表、 `add_numbers`不支持的版本错误、HTTP 元数据标头、无协议会话，以及对不受信任的来源、未列出的主机和独立 GET 流的拒绝。

如果你的 npm 注册表中没有固定版本的 Inspector，链接的
测试说明会解释如何从源代码构建它。请保留
`--protocol-era modern` 以避免 CLI 使用旧版默认值。

## 故障排除

如果 Inspector 无法连接，请检查服务器是否正在端口 3001 上运行，并且
已选择 Streamable HTTP，且使用上方显示的端点。

## 检查你的理解

这个环回演示会对调用方进行身份验证吗？不会。添加适当的授权
和部署控制措施，然后再远程开放访问。

## 总结

本地服务器通过 Streamable HTTP 处理计算器工具调用。

## 下一步

继续阅读 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
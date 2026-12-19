# .NET 第一个服务器

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ，使用官方 C# SDK 2.4.1。

运行一个本地 .NET 服务器，并让它提供一个加法工具。

## 你将学到

通过 stdio 启动服务器并检查其工具。

## 先决条件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (运行时 10.0.15)。要使用 Inspector 2.18.0，请安装 [Node.js 26.14.0 LTS](https://nodejs.org/).
在此目录中运行以下命令。
查看 [第一个服务器课程](../../README.md).

SDK 会处理 `server/discover`，每个请求的版本和能力元数据，以及 `resultType` 字段。自动化测试会固定协议版本，以免它悄然回退到较旧的握手版本。

## -1- 安装依赖项

```bash
dotnet restore
```

## -2- 运行示例

```bash
dotnet run
```

服务器使用 stdio 传输：它会等待客户端通过 stdin 连接，并将日志消息写入 stderr。按 `Ctrl+C` 即可停止它。

## -3- 测试示例

Inspector 会启动它自己的服务器副本，因此不必让第 2 步中启动的服务器继续运行。运行以下命令：

先进行构建，然后启动已编译的服务器，以免包还原或构建输出干扰协议：

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

这应该会启动一个带有可视化界面的 Web 服务器，让你可以测试该示例。

连接服务器后，尝试列出工具并运行 `add`，参数使用 2 和 4，你应该会看到 `Sum 6` 出现在结果中。

### 在 CLI 模式下测试

你可以运行以下命令，直接以 CLI 模式启动：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

列表中应包含 `add` 及其整数参数 `a` 和 `b`。完整
响应会包含协议字段，例如 `resultType`, `ttlMs`，以及
`cacheScope`。服务器日志也可能出现在 stderr 上。

> [!NOTE]
> C# 方法名为 `Add`，但 MCP C# SDK 会以 snake_case命名工具，因此该工具名为 `add`.

要调用工具，请输入：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

工具结果应包含 `Sum 3`.

> [!TIP]
> 了解更多关于 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自动化协议测试

如果你克隆了完整代码仓库，请按照 [.NET 测试说明](../../../tests/dotnet/README.md)。这些说明会构建此服务器并检查发现、工具列表、 `add`，以及对不受支持的协议版本的拒绝。

如果你的 npm 注册表中没有固定版本的 Inspector，链接的
测试说明会介绍如何从源代码构建它。请保留
`--protocol-era modern` 以避免使用 CLI 的旧版默认值。

## 故障排除

如果 Inspector 无法启动服务器，请检查是否已 `dotnet build` 完成，以及
已编译的 DLL 是否存在于上方所示的路径中。

## 检查你的理解

为什么要在启动 Inspector 前进行构建？启动已编译的服务器可以避免
将构建输出写入 stdio 协议流。

## 总结

Inspector 会启动服务器，并通过 stdio 调用其加法工具。

## 接下来

继续学习 [你的第一个客户端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
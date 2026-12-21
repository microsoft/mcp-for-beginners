# 面向 .NET 客户端的计算器服务器

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 以及官方 C# SDK 2.4.1。

构建 .NET 客户端使用的计算器服务器。

## 你将学到什么

启动一个 stdio 服务器，并将其连接到配套客户端。

## 先决条件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (运行时 10.0.15) 并克隆完整的代码仓库。
请先阅读 [第一个客户端课程](../../README.md).

## 构建和运行

在此目录中运行：

```shell
dotnet build
dotnet run --no-build
```

服务器会等待 stdio 请求，并将日志写入 stderr。SDK 会处理服务发现、每个请求的协议元数据以及结果封装。它的 `add` 工具接受整数参数 `a` 并 `b`; `a=2, b=4` 返回 `Sum 6`.

这个 [基础客户端](../dotnet/README.md) 会自动启动已构建的服务器。不要为它单独运行一个服务器进程。

## 测试

在代码仓库根目录中，按照 [.NET 测试说明](../../../tests/dotnet/README.md)进行操作。测试套件会使用严格的 `2026-07-28` 客户端来发现服务器、列出并调用 `add`，并在不进行初始化握手的情况下验证不支持的版本错误。

## 故障排除

如果客户端无法启动服务器，请在此目录中运行 `dotnet build` 并检查是否选中了 .NET 10 SDK。
并检查是否选中了 .NET 10 SDK。

## 检查你是否理解

是否需要为 .NET 客户端单独运行一个服务器进程？不需要。客户端
会自动启动编译后的服务器。

## 总结

配套客户端会将这个编译后的服务器作为子进程启动。

## 接下来

运行 [基础 .NET 客户端](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
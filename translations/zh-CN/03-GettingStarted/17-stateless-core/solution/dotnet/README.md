# 无状态的 .NET 核心

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

学习真实的发现、每个请求的元数据、显式句柄以及跨副本
授权。请先阅读 [课程和仅限本地的身份警告](../../README.md)
再运行 HTTP 模式。

## 先决条件和设置

标准库测试运行器使用 .NET SDK 10.0.404 和 Python 3.13.17。
在此目录中：

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` 和 `ModelContextProtocol.AspNetCore` 固定为
2.4.1，目标为 `net10.0`。SDK 支持的最低版本为 2.0.0；此示例使用
较新的仓库目标版本。编译时会将警告视为错误。

## 运行

```powershell
dotnet run --no-build -- --client
```

预期 `Discovered 2026-07-28`，两个工具名称，以及一个包含以下内容的结果 `guide`.
客户端固定了修订版本，并执行真实发现，不使用旧版回退机制。

对于 HTTP，请让此服务器保持运行：

```powershell
dotnet run --no-build -- --http
```

在另一个终端中：

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

预期得到一个包含以下内容的 JSON 结果 `guide`。测试会验证创建和
后续调用使用不同的副本。按 Ctrl+C 停止服务器。

## 验证

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

预期五项测试全部通过，并列出两个工具。测试会启动并停止各自的
服务器。API 来源信息和证据限制请参阅 [课程](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
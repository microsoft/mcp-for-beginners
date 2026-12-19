# 使用 .NET 的多轮往返输入

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解 `InputRequiredException`、有时限的受保护状态，以及一个 SDK
用于征询用户意见的处理程序，它会请求用户作出实际决定。阅读
[身份验证和重放边界](../../README.md#protect-continuation-state).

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

预期 `input_required: original request has ended`。输入 `brief` 时
出现提示后，然后预期 `complete: brief note about MCP`。使用 `decline`
或 `cancel`；预期不会出现提示。SDK 会回显状态，并且只会在
处理程序返回用户的决定后重试。

对于 HTTP，请保持此服务器运行：

```powershell
dotnet run --no-build -- --http
```

在另一个终端中：

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

交互过程相同。按 Ctrl+C 停止服务器。

## 验证

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

预期五项测试全部通过，并且 `preview_note` 工具。测试会启动并停止
各自的服务器。Inspector 会检查发现功能；SDK 客户端测试会验证
完整的往返过程。请参阅 [API 源码和证据](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
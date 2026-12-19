# Rust Streamable HTTP 服务器

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

通过 Streamable HTTP 运行本地 Rust 计算器服务器。

## 你将学到

通过 HTTP 提供并测试一个加法工具。

## 先决条件

使用官方 Rust SDK `rmcp` 3.12.1 和 Node.js 运行 Inspector。
使用 Rust 1.100.1 (edition 2024).
在此目录中运行以下命令。
请参阅 [Streamable HTTP 课程](../../../README.md).

## -1- 安装依赖并构建项目

```bash
cargo build --locked
```

## -2- 运行示例

```bash
cargo run --locked
```

服务器监听于 `http://127.0.0.1:8000` 并通过 Streamable HTTP 提供 MCP 服务
地址为 `/mcp`。按照
[第一个服务器教程](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
中的说明准备从源码构建的 Inspector 2.18.0 CLI，然后在现代协议模式下进行测试：

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

工具调用会返回文本 `6` 其中包含 `isError: false`。在 PowerShell 中，请使用
`$env:INSPECTOR_CLI` 来代替 `"$INSPECTOR_CLI"` 并将每个末尾的
`\` 替换为反引号。

这是一个用于学习的本地、未进行身份验证的示例，并非生产部署。
它仅绑定到 loopback，并检查 `Host` 标头。带有
`Origin` 标头的浏览器请求会被拒绝；不带 `Origin` 的命令行客户端则会被允许。

每个请求都在 `_meta` 中携带自己的协议上下文，并使用标准的
`Mcp-Method` 标头 (`Mcp-Name` （用于工具调用）)。服务器使用无状态
响应，不使用初始化握手、会话 ID 或 GET 事件流。

## -3- 测试示例

```bash
cargo test --locked
```

测试会绑定到一个未使用的 loopback 端口，并通过官方 Rust 客户端和原始 HTTP 请求测试发现、列表和加法功能。
它们会检查结果类型、
列表缓存提示、不支持的版本、被拒绝的浏览器来源和主机，
以及不存在会话 ID 和 GET 端点的情况。

## 你学到了什么

使用无状态 Streamable HTTP 和每请求上下文来提供计算器工具。

## 故障排除

如果 Inspector 无法连接，请检查服务器是否正在端口 8000 上运行，并确认
没有其他进程正在使用该端口。

## 检查你的理解

这个 loopback 服务器是生产部署吗？不是。它不会对
调用方进行身份验证，仅供本地学习使用。

## 总结

该服务器通过 HTTP 提供一个本地、未进行身份验证的加法工具。

## 下一步

继续学习 [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
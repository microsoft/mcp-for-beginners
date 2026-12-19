# Rust 流式 HTTP 客户端

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行 Rust 客户端，连接单独运行的本地计算器服务器。

## 你将学到

通过流式 HTTP 发现并调用 MCP 工具。

## 先决条件

使用官方 Rust SDK `rmcp` 3.12.1，并完整克隆包含
同级服务器的仓库。
使用 Rust 1.100.1 (edition 2024).
请先阅读 [流式 HTTP 课程](../../../README.md).

## -1- 运行流式 HTTP 服务器

在此客户端目录中打开终端并运行：

```bash
cd ../calculator-httpserver
cargo run --locked
```

保持服务器终端处于打开状态。在此客户端目录中打开另一个终端
以继续后续步骤。

## -2- 安装依赖并构建项目

```bash
cargo build --locked
```

## -3- 运行示例

```bash
cargo run --locked
```

客户端会列出 `add` 工具并报告 `Result: 5`。其他发现
详情取决于服务器。

默认端点为 `http://127.0.0.1:8000/mcp`。若要选择其他本地
服务器，请传入其 URL： `cargo run --locked -- http://127.0.0.1:8001/mcp`.

客户端会显式选择发现模式。SDK 会在每个请求中发送协议
版本和客户端能力，以及 `_meta`中的标准
`Mcp-Method` 和 `Mcp-Name` 标头。不会使用初始化握手或会话 ID
。

## -4- 测试示例

```bash
cargo test --locked
```

此测试会让客户端连接到环回测试夹具，并检查实际的
请求元数据和标头、发现、列表以及加法功能。

## 你学到了什么

通过无状态流式 HTTP 发现并调用工具。

## 故障排除

如果客户端无法连接，请确认同级服务器正在客户端提供的
URL 上运行，并且该端口未被其他进程占用。

## 检查你是否理解

HTTP 客户端会启动服务器吗？不会。运行客户端之前，请先在单独的
终端中启动服务器。

## 总结

客户端通过 HTTP 发现并调用计算器服务器。

## 接下来

继续学习 [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
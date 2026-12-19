# Rust 计算器客户端

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此示例使用官方 Rust SDK `rmcp` 3.12.1.

运行一个启动本地 Rust 计算器服务器的客户端。

## 学习内容

通过 stdio 发现服务器并调用其加法工具。

## 前置条件

使用 Rust 1.100.1 (（2024 版）)。此客户端会启动
[第一个 Rust 服务器](../../../01-first-server/solution/rust/README.md) 并使用
`cargo run --quiet --locked`；无需安装 .NET。
使用完整的仓库克隆，并从此目录运行命令。
查看 [第一篇客户端教程](../../README.md).

## -1- 安装依赖并构建项目

```bash
cargo build --locked
```

## -2- 运行示例

```bash
cargo run --locked
```

无需自行启动服务器。客户端会列出 `add` 工具
并报告 `Result: 5`；服务器日志也会显示在 stderr 上。其他发现
详情取决于服务器。

客户端明确选择发现模式，而非 SDK 的旧版
初始化模式。每个请求都携带其版本和客户端功能；
服务器会拒绝不支持的版本。

## -3- 测试示例

```bash
cargo test --locked
```

冒烟测试会启动此客户端，由它发现真实的 Rust 服务器并列出
其工具，然后调用 `add`.

## 学到的内容

启动子进程服务器，并使用发现功能、工具列表和工具调用
通过 stdio。

## 故障排除

如果客户端无法启动服务器，请检查 Rust 和 Cargo 是否可用
并确认链接的 first-server 解决方案存在于仓库克隆中。

## 检查理解情况

需要单独启动服务器吗？不需要。客户端会将其作为子
进程启动。

## 总结

客户端会启动 Rust 服务器并调用其加法工具。

## 下一步

继续学习 [LLM 客户端教程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Rust 计算器示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此可选示例配合 [你的第一个服务器](../../01-first-server/README.md)
，并使用官方 Rust SDK `rmcp` 3.12.1.

使用 Rust 1.100.1 (edition 2024).

## 你将学到什么

运行本地计算器，并了解它如何报告无效除法。

## 前提条件

请先阅读上面关于第一个服务器的课程，并使用 Rust 1.100.1。Inspector 还
需要 Node.js。

以下是 [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## 安装

在 `03-GettingStarted/samples/rust`中运行：

```bash
cargo build --locked
```

## 运行

```bash
cargo run --locked
```

服务器会在 stdin 上等待客户端，并将 stdout 保留用于协议消息。
Stdio 是客户端使用的标准输入和标准输出连接。
客户端会在每个请求中包含协议版本和客户端功能，
因此无需初始化握手。客户端可以先调用 `server/discover`
来了解服务器支持的内容，也可以发送普通请求，例如
`tools/list` ；这两种方式都有效。

## 测试

```bash
cargo test --locked
```

测试涵盖算术运算、除零，以及一个官方 SDK 客户端，该客户端会
发现服务器、按确定性顺序列出工具，并调用每个工具。
除零是工具错误 (`isError: true`)，而非成功的文本结果。

按照
[第一个服务器的说明](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
准备从源代码构建的 Inspector 2.18.0 CLI。要检查工具调用，请在现代协议模式下运行：

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

在 PowerShell 中，使用 `$env:INSPECTOR_CLI` 替代 `"$INSPECTOR_CLI"` ，并且
将末尾的 `\` 替换为反引号。
加法结果应包含 `5`.

## 你学到的内容

通过 stdio 暴露多个类型化工具，并明确报告计算错误。

## 检查你的理解

当除数为零时会发生什么？该工具会返回错误结果。

## 故障排除

如果服务器无法构建，请检查是否已安装 Rust 和 Cargo，并确认
你是在此目录中运行构建命令的。

## 总结

本地服务器提供算术工具，并拒绝除零运算。

## 接下来

继续学习 [你的第一个客户端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Rust calculator sample

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis optional sample dey come with [ya first server](../../01-first-server/README.md)
and e dey use the official Rust SDK `rmcp` 3.12.1.

Use Rust 1.100.1 (edition 2024).

## Wetin you go learn

Run one local calculator and find out how e dey report division wey no valid.

## Wetin you need before you start

Read the first-server lesson wey dey above and use Rust 1.100.1. Inspector too
need Node.js.

Na calculator part of [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Install am

From `03-GettingStarted/samples/rust`, run am:

```bash
cargo build --locked
```

## Run am

```bash
cargo run --locked
```

Server dey wait make client connect for stdin, and e dey keep stdout for protocol messages.
Stdio na the standard-input and standard-output connection wey client dey use.
Clients dey put protocol version and client capabilities inside every request,
so dem no need initialization handshake. Client fit call `server/discover`
first to know wetin server dey support, or send normal request like
`tools/list` first; both of dem dey valid.

## Test am

```bash
cargo test --locked
```

Tests cover arithmetic, division by zero, and one official SDK client wey
finds the server, lists tools in fixed order, and calls every tool.
Division by zero na tool error (`isError: true`), no be successful text result.

Prepare the Inspector 2.18.0 CLI wey you build from source, using the
[instructions for your first server](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
To check one tool call, run am for modern protocol mode:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

For PowerShell, use `$env:INSPECTOR_CLI` instead of `"$INSPECTOR_CLI"` and
change the one for the end `\` to one backtick.
The addition result suppose contain `5`.

## Wetin you don learn

Expose plenty typed tools over stdio and report calculation errors clearly.

## Check wetin you understand

Wetin dey happen when divisor na zero? The tool dey return an error result.

## How to solve wahala

If server no build, check say Rust and Cargo dey installed, and say
you run the build command inside dis directory.

## Summary

The local server dey provide arithmetic tools and reject division by zero.

## Wetin next

Make you continue with [ya first client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
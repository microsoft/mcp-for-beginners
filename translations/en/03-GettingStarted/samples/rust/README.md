# Rust calculator sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This optional sample accompanies [your first server](../../01-first-server/README.md)
and uses the official Rust SDK `rmcp` 3.12.1.

Use Rust 1.100.1 (edition 2024).

## What you'll learn

Run a local calculator and identify how it reports an invalid division.

## Prerequisites

Review the first-server lesson above and use Rust 1.100.1. Inspector also
requires Node.js.

Here's the calculator portion of [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Install

From `03-GettingStarted/samples/rust`, run:

```bash
cargo build --locked
```

## Run

```bash
cargo run --locked
```

The server waits for a client on stdin and keeps stdout for protocol messages.
Stdio is the standard-input and standard-output connection used by the client.
Clients include the protocol version and client capabilities in each request,
so no initialization handshake is needed. A client may call `server/discover`
first to learn what the server supports, or send an ordinary request such as
`tools/list` first; both are valid.

## Test

```bash
cargo test --locked
```

Tests cover arithmetic, division by zero, and an official SDK client that
discovers the server, lists tools in deterministic order, and calls every tool.
Division by zero is a tool error (`isError: true`), not a successful text result.

Prepare the source-built Inspector 2.17.0 CLI using the
[first server instructions](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2170).
To inspect a tool call, run in modern protocol mode:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

In PowerShell, use `$env:INSPECTOR_CLI` in place of `"$INSPECTOR_CLI"` and
replace the trailing `\` with a backtick.
The addition result should contain `5`.

## What you learned

Expose multiple typed tools over stdio and report calculation errors explicitly.

## Check your understanding

What happens when the divisor is zero? The tool returns an error result.

## Troubleshooting

If the server doesn't build, check that Rust and Cargo are installed and that
you ran the build command in this directory.

## Summary

The local server exposes arithmetic tools and rejects division by zero.

## What's next

Continue with [your first client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
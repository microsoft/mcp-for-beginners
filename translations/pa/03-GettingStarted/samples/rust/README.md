# Rust ਕੈਲਕੁਲੇਟਰ ਨਮੂਨਾ

ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ ਵਿਕਲਪਿਕ ਨਮੂਨਾ ਇਸ ਦੇ ਨਾਲ ਹੈ [ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../../01-first-server/README.md)
ਅਤੇ ਅਧਿਕਾਰਕ Rust SDK ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ `rmcp` 3.12.1.

ਵਰਤੋ Rust 1.100.1 (ਐਡੀਸ਼ਨ 2024).

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਇੱਕ ਸਥਾਨਕ ਕੈਲਕੁਲੇਟਰ ਚਲਾਓ ਅਤੇ ਪਛਾਣੋ ਕਿ ਇਹ ਗਲਤ ਭਾਗ ਦੀ ਸੂਚਨਾ ਕਿਵੇਂ ਦਿੰਦਾ ਹੈ।

## ਪੂਰਵ-ਲੋੜਾਂ

ਉੱਪਰ ਦਿੱਤਾ ਪਹਿਲੇ ਸਰਵਰ ਵਾਲਾ ਪਾਠ ਪੜ੍ਹੋ ਅਤੇ Rust 1.100.1 ਵਰਤੋ। Inspector ਨੂੰ ਇਹ ਵੀ
Node.js ਦੀ ਲੋੜ ਹੈ।

ਇੱਥੇ ਕੈਲਕੁਲੇਟਰ ਵਾਲਾ ਭਾਗ ਹੈ [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## ਇੰਸਟਾਲ ਕਰੋ

ਤੋਂ `03-GettingStarted/samples/rust`, ਚਲਾਓ:

```bash
cargo build --locked
```

## ਚਲਾਓ

```bash
cargo run --locked
```

ਸਰਵਰ stdin ਉੱਤੇ ਕਲਾਇੰਟ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ ਅਤੇ stdout ਨੂੰ ਪ੍ਰੋਟੋਕੋਲ ਸੁਨੇਹਿਆਂ ਲਈ ਰੱਖਦਾ ਹੈ।
Stdio ਉਹ ਸਟੈਂਡਰਡ-ਇਨਪੁੱਟ ਅਤੇ ਸਟੈਂਡਰਡ-ਆਉਟਪੁੱਟ ਕਨੈਕਸ਼ਨ ਹੈ ਜੋ ਕਲਾਇੰਟ ਵਰਤਦਾ ਹੈ।
ਕਲਾਇੰਟ ਹਰ ਬੇਨਤੀ ਵਿੱਚ ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ ਅਤੇ ਕਲਾਇੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਸ਼ਾਮਲ ਕਰਦੇ ਹਨ,
ਇਸ ਲਈ initialization handshake ਦੀ ਲੋੜ ਨਹੀਂ। ਕਲਾਇੰਟ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ `server/discover`
ਪਹਿਲਾਂ ਇਹ ਜਾਣਨ ਲਈ ਕਿ ਸਰਵਰ ਕੀ ਸਹੂਲਤਾਂ ਦਿੰਦਾ ਹੈ, ਜਾਂ ਇਸ ਤਰ੍ਹਾਂ ਦੀ ਆਮ ਬੇਨਤੀ ਭੇਜ ਸਕਦਾ ਹੈ
`tools/list` ਪਹਿਲਾਂ; ਦੋਵੇਂ ਵੈਧ ਹਨ।

## ਜਾਂਚੋ

```bash
cargo test --locked
```

ਟੈਸਟਾਂ ਵਿੱਚ ਅੰਕਗਣਿਤ, ਸਿਫ਼ਰ ਨਾਲ ਭਾਗ ਅਤੇ ਇੱਕ ਅਧਿਕਾਰਕ SDK ਕਲਾਇੰਟ ਸ਼ਾਮਲ ਹਨ ਜੋ
ਸਰਵਰ ਨੂੰ ਖੋਜਦਾ ਹੈ, ਟੂਲਾਂ ਦੀ ਸਥਿਰ ਕ੍ਰਮ ਵਿੱਚ ਸੂਚੀ ਦਿੰਦਾ ਹੈ ਅਤੇ ਹਰ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ।
ਸਿਫ਼ਰ ਨਾਲ ਭਾਗ ਇੱਕ ਟੂਲ ਦੀ ਗਲਤੀ ਹੈ (`isError: true`), ਨਾ ਕਿ ਸਫਲ ਟੈਕਸਟ ਨਤੀਜਾ।

ਸਰੋਤ ਤੋਂ ਬਣੇ Inspector 2.18.0 CLI ਨੂੰ ਇਸ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਤਿਆਰ ਕਰੋ
[ਪਹਿਲੇ ਸਰਵਰ ਦੀਆਂ ਹਦਾਇਤਾਂ](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
ਟੂਲ ਕਾਲ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ, ਆਧੁਨਿਕ ਪ੍ਰੋਟੋਕੋਲ ਮੋਡ ਵਿੱਚ ਚਲਾਓ:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell ਵਿੱਚ, ਵਰਤੋ `$env:INSPECTOR_CLI` ਦੀ ਥਾਂ `"$INSPECTOR_CLI"` ਅਤੇ
ਅੰਤ ਵਾਲੇ `\` ਦੀ ਥਾਂ ਬੈਕਟਿਕ ਲਗਾਓ।
ਜੋੜ ਦੇ ਨਤੀਜੇ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ `5`.

## ਤੁਸੀਂ ਕੀ ਸਿੱਖਿਆ

stdio ਰਾਹੀਂ ਕਈ ਟਾਈਪ ਕੀਤੇ ਟੂਲ ਉਪਲਬਧ ਕਰਵਾਓ ਅਤੇ ਗਣਨਾ ਦੀਆਂ ਗਲਤੀਆਂ ਦੀ ਸਪਸ਼ਟ ਸੂਚਨਾ ਦਿਓ।

## ਆਪਣੀ ਸਮਝ ਪਰਖੋ

ਜਦੋਂ ਭਾਜਕ ਸਿਫ਼ਰ ਹੋਵੇ ਤਾਂ ਕੀ ਹੁੰਦਾ ਹੈ? ਟੂਲ ਗਲਤੀ ਦਾ ਨਤੀਜਾ ਦਿੰਦਾ ਹੈ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

ਜੇ ਸਰਵਰ ਬਣਦਾ ਨਹੀਂ ਹੈ, ਤਾਂ ਜਾਂਚੋ ਕਿ Rust ਅਤੇ Cargo ਇੰਸਟਾਲ ਹਨ ਅਤੇ
ਤੁਸੀਂ ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਬਿਲਡ ਕਮਾਂਡ ਚਲਾਈ ਸੀ।

## ਸੰਖੇਪ

ਸਥਾਨਕ ਸਰਵਰ ਅੰਕਗਣਿਤ ਵਾਲੇ ਟੂਲ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ ਅਤੇ ਸਿਫ਼ਰ ਨਾਲ ਭਾਗ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ।

## ਅੱਗੇ ਕੀ

ਅੱਗੇ ਜਾਰੀ ਰੱਖੋ [ਤੁਹਾਡਾ ਪਹਿਲਾ ਕਲਾਇੰਟ](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
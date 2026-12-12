# Rust ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಮಾದರಿ

ಈ ಪಾಠವು [MCP specification 2026-07-28 ಅನ್ನು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿದೆ](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಐಚ್ಛಿಕ ಮಾದರಿಯು [ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್ ಪಾಠದೊಂದಿಗೆ ಬರುತ್ತದೆ](../../01-first-server/README.md)
ಮತ್ತು ಅಧಿಕೃತ Rust SDK ಅನ್ನು ಬಳಸುತ್ತದೆ `rmcp` 3.12.1.

Rust 1.100.1 ಅನ್ನು ಬಳಸಿ (edition 2024).

## ನೀವು ಏನು ಕಲಿಯುವಿರಿ

ಸ್ಥಳೀಯ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಅನ್ನು ಚಲಾಯಿಸಿ ಮತ್ತು ಅಮಾನ್ಯ ಭಾಗಾಕಾರವನ್ನು ಅದು ಹೇಗೆ ವರದಿ ಮಾಡುತ್ತದೆ ಎಂಬುದನ್ನು ಗುರುತಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಮೇಲಿನ ಮೊದಲ ಸರ್ವರ್ ಪಾಠವನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು Rust 1.100.1 ಬಳಸಿ. Inspector ಗೂ
Node.js ಅಗತ್ಯವಿದೆ.

ಇಲ್ಲಿದೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ನ ಭಾಗ [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## ಸ್ಥಾಪನೆ

ಇಂದ `03-GettingStarted/samples/rust`, ಚಲಾಯಿಸಿ:

```bash
cargo build --locked
```

## ಚಲಾಯಿಸಿ

```bash
cargo run --locked
```

ಸರ್ವರ್ stdin ನಲ್ಲಿ ಕ್ಲೈಂಟ್‌ಗಾಗಿ ಕಾಯುತ್ತದೆ ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್ ಸಂದೇಶಗಳಿಗಾಗಿ stdout ಅನ್ನು ಮೀಸಲಿಡುತ್ತದೆ.
Stdio ಎಂದರೆ ಕ್ಲೈಂಟ್ ಬಳಸುವ ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್ ಮತ್ತು ಪ್ರಮಾಣಿತ ಔಟ್‌ಪುಟ್ ಸಂಪರ್ಕ.
ಕ್ಲೈಂಟ್‌ಗಳು ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ ಮತ್ತು ಕ್ಲೈಂಟ್ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಸೇರಿಸುತ್ತವೆ,
ಆದ್ದರಿಂದ ಆರಂಭಿಕ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅಗತ್ಯವಿಲ್ಲ. ಕ್ಲೈಂಟ್ `server/discover`
ಸರ್ವರ್ ಏನನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ ಎಂದು ತಿಳಿಯಲು ಮೊದಲು ಕರೆ ಮಾಡಬಹುದು, ಅಥವಾ ಈ ರೀತಿಯ ಸಾಮಾನ್ಯ ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸಬಹುದು
`tools/list` ಮೊದಲು; ಎರಡೂ ಮಾನ್ಯವಾಗಿವೆ.

## ಪರೀಕ್ಷಿಸಿ

```bash
cargo test --locked
```

ಪರೀಕ್ಷೆಗಳು ಅಂಕಗಣಿತ, ಶೂನ್ಯದಿಂದ ಭಾಗಿಸುವಿಕೆ, ಮತ್ತು ಸರ್ವರ್ ಅನ್ನು
ಪತ್ತೆಹಚ್ಚಿ, ಸಾಧನಗಳನ್ನು ನಿಶ್ಚಿತ ಕ್ರಮದಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಿ, ಪ್ರತಿಯೊಂದು ಸಾಧನವನ್ನೂ ಕರೆಯುವ ಅಧಿಕೃತ SDK ಕ್ಲೈಂಟ್ ಅನ್ನು ಒಳಗೊಂಡಿವೆ.
ಶೂನ್ಯದಿಂದ ಭಾಗಿಸುವುದು ಸಾಧನದ ದೋಷವಾಗಿದೆ (`isError: true`), ಯಶಸ್ವಿ ಪಠ್ಯ ಫಲಿತಾಂಶವಲ್ಲ.

ಮೂಲದಿಂದ ನಿರ್ಮಿಸಿದ Inspector 2.18.0 CLI ಅನ್ನು ಸಿದ್ಧಪಡಿಸಲು
[ಮೊದಲ ಸರ್ವರ್ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
ಸಾಧನ ಕರೆಯನ್ನು ಪರಿಶೀಲಿಸಲು, ಆಧುನಿಕ ಪ್ರೋಟೋಕಾಲ್ ಮೋಡ್‌ನಲ್ಲಿ ಚಲಾಯಿಸಿ:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell ನಲ್ಲಿ, `$env:INSPECTOR_CLI` ಬದಲಿಗೆ ಬಳಸಿ `"$INSPECTOR_CLI"` ಮತ್ತು
ಕೊನೆಯಲ್ಲಿ ಇರುವ `\` ಅನ್ನು ಬ್ಯಾಕ್‌ಟಿಕ್‌ನಿಂದ ಬದಲಾಯಿಸಿ.
ಸಂಕಲನದ ಫಲಿತಾಂಶದಲ್ಲಿ `5`.

## ನೀವು ಕಲಿತದ್ದು

stdio ಮೂಲಕ ಹಲವು ಪ್ರಕಾರ-ನಿರ್ದಿಷ್ಟ ಸಾಧನಗಳನ್ನು ಒದಗಿಸಿ ಮತ್ತು ಲೆಕ್ಕಾಚಾರದ ದೋಷಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ವರದಿ ಮಾಡಿ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಭಾಜಕ ಶೂನ್ಯವಾಗಿದ್ದರೆ ಏನಾಗುತ್ತದೆ? ಸಾಧನವು ದೋಷದ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

## ದೋಷನಿವಾರಣೆ

ಸರ್ವರ್ ನಿರ್ಮಾಣವಾಗದಿದ್ದರೆ, Rust ಮತ್ತು Cargo ಸ್ಥಾಪಿತವಾಗಿವೆಯೇ ಮತ್ತು
ನೀವು ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ನಿರ್ಮಾಣ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿದ್ದೀರೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.

## ಸಾರಾಂಶ

ಸ್ಥಳೀಯ ಸರ್ವರ್ ಅಂಕಗಣಿತದ ಸಾಧನಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ ಮತ್ತು ಶೂನ್ಯದಿಂದ ಭಾಗಿಸುವಿಕೆಯನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ.

## ಮುಂದೇನು

ಮುಂದುವರಿಯಿರಿ: [ನಿಮ್ಮ ಮೊದಲ ಕ್ಲೈಂಟ್](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
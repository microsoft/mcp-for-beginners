# Rust 計算機範例

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個選用範例搭配 [你的第一個伺服器](../../01-first-server/README.md)
，並使用官方 Rust SDK `rmcp` 3.12.1.

使用 Rust 1.100.1 (版).

## 你將學到什麼

執行本機計算機，並了解它如何回報無效的除法。

## 先決條件

請先閱讀上方的第一個伺服器課程，並使用 Rust 1.100.1。Inspector 也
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

## 安裝

在 `03-GettingStarted/samples/rust`中執行：

```bash
cargo build --locked
```

## 執行

```bash
cargo run --locked
```

伺服器會在 stdin 等待用戶端連線，並保留 stdout 傳送通訊協定訊息。
Stdio 是用戶端使用的標準輸入與標準輸出連線。
用戶端會在每個要求中附上通訊協定版本和用戶端功能，
因此不需要初始化交握。用戶端可以呼叫 `server/discover`
來了解伺服器支援的項目，或傳送一般要求，例如
`tools/list` ；兩者都有效。

## 測試

```bash
cargo test --locked
```

測試涵蓋算術、除以零，以及一個官方 SDK 用戶端；該用戶端會
探索伺服器、依固定順序列出工具，並呼叫每一個工具。
除以零會回傳工具錯誤 (`isError: true`)，而非成功的文字結果。

依照
[第一個伺服器的指示](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
準備由原始碼建置的 Inspector 2.18.0 CLI。若要檢視工具呼叫，請以現代通訊協定模式執行：

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

在 PowerShell 中，使用 `$env:INSPECTOR_CLI` 取代 `"$INSPECTOR_CLI"` ，並且
將結尾的 `\` 換成反引號。
加法結果應包含 `5`.

## 你學到的內容

透過 stdio 提供多個具型別的工具，並明確回報計算錯誤。

## 確認你是否理解

除數為零時會發生什麼事？工具會回傳錯誤結果。

## 疑難排解

如果伺服器無法建置，請確認已安裝 Rust 和 Cargo，並且
你是在此目錄中執行建置命令。

## 摘要

本機伺服器提供算術工具，並會拒絕除以零。

## 接下來

繼續閱讀 [你的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
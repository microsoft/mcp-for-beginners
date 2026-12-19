# Rust 計算機範例

本課程適用於 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此選用範例搭配 [您的第一個伺服器](../../01-first-server/README.md)
並使用官方 Rust SDK `rmcp` 3.12.1.

使用 Rust 1.100.1 (2024 版).

## 您將學到的內容

執行本機計算機，並了解它如何回報無效的除法。

## 先決條件

請複習上方的第一個伺服器課程，並使用 Rust 1.100.1。Inspector 也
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

伺服器會等待用戶端透過 stdin 連線，並保留 stdout 傳送通訊協定訊息。
Stdio 是用戶端使用的標準輸入與標準輸出連線。
用戶端會在每個請求中包含通訊協定版本和用戶端功能，
因此不需要初始化握手。用戶端可以先呼叫 `server/discover`
來了解伺服器支援哪些功能，或傳送一般請求，例如
`tools/list` 先呼叫；兩種方式都有效。

## 測試

```bash
cargo test --locked
```

測試涵蓋算術運算、除以零，以及一個官方 SDK 用戶端；該用戶端會
探索伺服器、依確定順序列出工具，並呼叫每個工具。
除以零會產生工具錯誤 (`isError: true`)，而不是成功的文字結果。

請依照
[第一個伺服器的指示，準備從原始碼建置的 Inspector 2.18.0 CLI](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
若要檢查工具呼叫，請在現代通訊協定模式中執行：

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

在 PowerShell 中，使用 `$env:INSPECTOR_CLI` 取代 `"$INSPECTOR_CLI"` 並
將結尾的 `\` 替換為反引號。
加法結果應包含 `5`.

## 您學到的內容

透過 stdio 公開多個具型別的工具，並明確回報計算錯誤。

## 確認您是否理解

除數為零時會發生什麼情況？工具會傳回錯誤結果。

## 疑難排解

如果伺服器無法建置，請確認已安裝 Rust 和 Cargo，並且
您是在此目錄中執行建置命令。

## 摘要

本機伺服器會公開算術工具，並拒絕除以零的運算。

## 下一步

繼續進行 [您的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
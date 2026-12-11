# Rust 計算機範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此可選範例配合 [你的第一個伺服器](../../01-first-server/README.md)
，並使用官方 Rust SDK `rmcp` 3.12.1.

請使用 Rust 1.100.1 (版本 2024).

## 你將學到的內容

執行本機計算機，並了解它如何回報無效除法。

## 先決條件

請先閱讀上方的第一個伺服器課程，並使用 Rust 1.100.1。Inspector 亦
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

伺服器會在 stdin 等候用戶端，並將 stdout 保留作協定訊息之用。
Stdio 是用戶端使用的標準輸入和標準輸出連線。
用戶端會在每個請求中附上協定版本和用戶端功能，
因此無需進行初始化交握。用戶端可以呼叫 `server/discover`
先了解伺服器支援哪些功能，或傳送一般請求，例如
`tools/list` 先呼叫；兩種方式都有效。

## 測試

```bash
cargo test --locked
```

測試涵蓋算術運算、除以零，以及一個官方 SDK 用戶端；該用戶端會
探索伺服器、按確定順序列出工具，並呼叫每個工具。
除以零會產生工具錯誤 (`isError: true`)，而不是成功的文字結果。

按照
[第一個伺服器的指示](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
如要檢查工具呼叫，請在現代協定模式下執行：

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

在 PowerShell 中，使用 `$env:INSPECTOR_CLI` 代替 `"$INSPECTOR_CLI"` ，並
將結尾的 `\` 替換為反引號。
加法結果應包含 `5`.

## 你學到的內容

透過 stdio 提供多個具型別的工具，並明確回報計算錯誤。

## 測試一下你的理解

除數為零時會怎樣？工具會傳回錯誤結果。

## 疑難排解

如果伺服器無法建置，請檢查是否已安裝 Rust 和 Cargo，以及
你是否在此目錄中執行了建置命令。

## 摘要

本機伺服器提供算術工具，並拒絕除以零的運算。

## 下一步

繼續閱讀 [你的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
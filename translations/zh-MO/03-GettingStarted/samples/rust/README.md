# Rust 計算機範例

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此可選範例配合 [您的第一個伺服器](../../01-first-server/README.md)
並使用官方 Rust SDK `rmcp` 3.12.1.

使用 Rust 1.100.1 (2024 版本).

## 您將學到甚麼

執行本機計算機，並了解它如何回報無效的除法。

## 前置條件

閱讀上方的第一個伺服器課程，並使用 Rust 1.100.1。Inspector 亦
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

從 `03-GettingStarted/samples/rust`，執行：

```bash
cargo build --locked
```

## 執行

```bash
cargo run --locked
```

伺服器會在 stdin 上等待客戶端，並保留 stdout 用於協定訊息。
Stdio 是客戶端使用的標準輸入和標準輸出連線。
客戶端會在每個請求中包含協定版本及客戶端功能，
因此無需初始化握手。客戶端可以呼叫 `server/discover`
先了解伺服器支援甚麼，或傳送一般請求，例如
`tools/list` 先；兩者皆有效。

## 測試

```bash
cargo test --locked
```

測試涵蓋算術、除以零，以及一個官方 SDK 客戶端；該客戶端會
探索伺服器、按固定順序列出工具，並呼叫每個工具。
除以零會產生工具錯誤 (`isError: true`)，而非成功的文字結果。

準備從原始碼建置的 Inspector 2.18.0 CLI 時，請按照
[第一個伺服器的指示](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
如要檢視工具呼叫，請以現代協定模式執行：

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

在 PowerShell 中，使用 `$env:INSPECTOR_CLI` 代替 `"$INSPECTOR_CLI"` 並
將末尾的 `\` 替換為反引號。
加法結果應包含 `5`.

## 您學到的內容

透過 stdio 公開多個具型別的工具，並明確回報計算錯誤。

## 檢查您是否理解

除數為零時會怎樣？工具會傳回錯誤結果。

## 疑難排解

如果伺服器無法建置，請檢查是否已安裝 Rust 和 Cargo，並確認
您在此目錄中執行了建置指令。

## 摘要

本機伺服器會公開算術工具，並拒絕除以零。

## 下一步

繼續學習 [您的第一個客戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
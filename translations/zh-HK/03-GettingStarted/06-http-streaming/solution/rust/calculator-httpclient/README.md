# Rust Streamable HTTP 用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為目標

## 你將學到

透過 Streamable HTTP 探索並呼叫 MCP 工具。

## 先決條件

使用官方 Rust SDK `rmcp` 3.12.1，並完整複製包含
同級伺服器的程式碼庫。
使用 Rust 1.100.1 (2024 版).
請參閱 [Streamable HTTP 課程](../../../README.md).

## -1- 執行 Streamable HTTP 伺服器

在這個用戶端目錄中開啟終端機並執行：

```bash
cd ../calculator-httpserver
cargo run --locked
```

保持伺服器的終端機開啟。再於這個用戶端目錄中開啟另一個終端機
以進行以下步驟。

## -2- 安裝相依項目並建置專案

```bash
cargo build --locked
```

## -3- 執行範例

```bash
cargo run --locked
```

用戶端會列出 `add` 工具並回報 `Result: 5`。其他探索
詳細資料視乎伺服器而定。

預設端點為 `http://127.0.0.1:8000/mcp`。如要選擇另一個本機
伺服器，請傳入其 URL： `cargo run --locked -- http://127.0.0.1:8001/mcp`.

用戶端會明確選擇探索模式。SDK 會在每個請求中傳送協定
版本和用戶端功能，並包括標準的 `_meta`、
`Mcp-Method` 和 `Mcp-Name` 標頭。不會使用初始化交握或工作階段 ID
。

## -4- 測試範例

```bash
cargo test --locked
```

此測試會使用回環測試 fixture 執行這個用戶端，並檢查實際的
請求中繼資料和標頭、探索、列出工具，以及加法功能。

## 你學到的內容

透過無狀態的 Streamable HTTP 探索並呼叫工具。

## 疑難排解

如果用戶端無法連線，請檢查同級伺服器是否正在用戶端提供的
URL 上執行，以及該連接埠是否被其他程序佔用。

## 檢查你的理解

HTTP 用戶端會啟動伺服器嗎？不會。執行用戶端前，請先在另一個
終端機中啟動伺服器。

## 摘要

用戶端會透過 HTTP 探索並呼叫計算器伺服器。

## 下一步

繼續閱讀 [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
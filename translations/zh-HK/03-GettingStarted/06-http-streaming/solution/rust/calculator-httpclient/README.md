# Rust Streamable HTTP 用戶端

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Rust 用戶端連接另一個本機計算機伺服器。

## 學習內容

透過 Streamable HTTP 探索並呼叫 MCP 工具。

## 先決條件

使用官方 Rust SDK `rmcp` 3.12.1，以及包含
同級伺服器的完整儲存庫複本。
使用 Rust 1.100.1 (2024 版本).
請參閱 [Streamable HTTP 課程](../../../README.md).

## -1- 執行 Streamable HTTP 伺服器

在此用戶端目錄中開啟終端機並執行：

```bash
cd ../calculator-httpserver
cargo run --locked
```

請保持伺服器終端機開啟。在此用戶端目錄中開啟另一個終端機
以進行下一步。

## -2- 安裝相依項並建置專案

```bash
cargo build --locked
```

## -3- 執行範例

```bash
cargo run --locked
```

用戶端會列出 `add` 工具並回報 `Result: 5`。其他探索
細節取決於伺服器。

預設端點是 `http://127.0.0.1:8000/mcp`。如要選擇其他本機
伺服器，請傳入其 URL： `cargo run --locked -- http://127.0.0.1:8001/mcp`.

用戶端會明確選取探索模式。SDK 會在每個要求中傳送協定
版本和用戶端功能，並在每個要求的 `_meta`，以及標準的
`Mcp-Method` 和 `Mcp-Name` 標頭。不會使用初始化交握或工作階段 ID
。

## -4- 測試範例

```bash
cargo test --locked
```

測試會透過迴路介面測試裝置執行此用戶端，並檢查實際的
要求中繼資料和標頭、探索、清單列出及加法運算。

## 所學內容

透過無狀態 Streamable HTTP 探索並呼叫工具。

## 疑難排解

如果用戶端無法連線，請檢查同級伺服器是否正在用戶端提供的 URL 上執行，
以及該連接埠是否被其他程序佔用。

## 檢查你是否理解

HTTP 用戶端會啟動伺服器嗎？不會。執行用戶端前，請先在另一個
終端機中啟動伺服器。

## 摘要

用戶端會透過 HTTP 探索並呼叫計算機伺服器。

## 下一步

繼續了解 [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
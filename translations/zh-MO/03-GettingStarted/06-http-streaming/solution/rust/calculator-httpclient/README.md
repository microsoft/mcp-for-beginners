# Rust Streamable HTTP 客戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為目標

## 您將學到

透過 Streamable HTTP 探索及呼叫 MCP 工具。

## 先決條件

使用官方 Rust SDK `rmcp` ，以及一份包含
同級伺服器的完整儲存庫。
使用 Rust 1.100.1 (2024 版).
請先閱讀 [Streamable HTTP 課程](../../../README.md).

## -1- 執行 Streamable HTTP 伺服器

在此客戶端目錄中開啟終端機並執行：

```bash
cd ../calculator-httpserver
cargo run --locked
```

保持伺服器終端機開啟。在此客戶端目錄中開啟另一個終端機
以執行接下來的步驟。

## -2- 安裝相依項目並建置專案

```bash
cargo build --locked
```

## -3- 執行範例

```bash
cargo run --locked
```

客戶端會列出 `add` 工具並回報 `Result: 5`。其他探索
詳細資料視乎伺服器而定。

預設端點為 `http://127.0.0.1:8000/mcp`。如要選擇另一部本機
伺服器，請傳入其 URL： `cargo run --locked -- http://127.0.0.1:8001/mcp`.

客戶端會明確選擇探索模式。SDK 會在每個要求中傳送協定
版本和客戶端功能，並附上標準的 `_meta`以及
`Mcp-Method` 標頭。 `Mcp-Name` 不會使用初始化握手或工作階段 ID
。

## -4- 測試範例

```bash
cargo test --locked
```

測試會透過回送測試裝置執行此客戶端，並檢查實際的
要求中繼資料和標頭、探索、列出工具及加法功能。

## 您學到的內容

透過無狀態 Streamable HTTP 探索及呼叫工具。

## 疑難排解

如果客戶端無法連線，請檢查同級伺服器是否正在客戶端所提供的
URL 上執行，以及該連接埠是否被其他程序佔用。

## 檢查您是否理解

HTTP 客戶端會啟動伺服器嗎？不會。執行客戶端前，請先在另一個
終端機中啟動伺服器。

## 摘要

客戶端會透過 HTTP 探索計算機伺服器並呼叫其工具。

## 下一步

繼續學習 [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Rust 可串流 HTTP 用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Rust 用戶端連線至另一個本機計算機伺服器。

## 你將學到的內容

透過可串流 HTTP 探索及呼叫 MCP 工具。

## 先決條件

使用官方 Rust SDK `rmcp` 3.12.1，以及包含
同級伺服器的完整存放庫。
使用 Rust 1.100.1 (（2024 版）).
請先閱讀 [可串流 HTTP 課程](../../../README.md).

## -1- 執行可串流 HTTP 伺服器

在此用戶端目錄中開啟終端機，然後執行：

```bash
cd ../calculator-httpserver
cargo run --locked
```

保持伺服器終端機開啟。在另一個終端機中開啟此用戶端目錄
以進行後續步驟。

## -2- 安裝相依項並建置專案

```bash
cargo build --locked
```

## -3- 執行範例

```bash
cargo run --locked
```

用戶端會列出 `add` 工具，並回報 `Result: 5`。其他探索
細節視乎伺服器而定。

預設端點為 `http://127.0.0.1:8000/mcp`。如要選擇其他本機
伺服器，請傳入其 URL： `cargo run --locked -- http://127.0.0.1:8001/mcp`.

用戶端會明確選擇探索模式。SDK 會在每個要求中傳送協定
版本及用戶端功能，並包含在每個要求的 `_meta`，以及標準的
`Mcp-Method` 及 `Mcp-Name` 標頭。不會使用初始化握手或工作階段 ID
。

## -4- 測試範例

```bash
cargo test --locked
```

測試會將此用戶端連線至迴環測試環境，並檢查實際的
要求中繼資料和標頭、探索、列出工具及加法功能。

## 你已學到的內容

透過無狀態可串流 HTTP 探索及呼叫工具。

## 疑難排解

如果用戶端無法連線，請檢查同級伺服器是否正在用戶端提供的 URL 上執行，並確認該連接埠沒有被其他程序佔用。
請檢查用戶端提供的 URL，以及該連接埠是否被其他程序佔用。

## 理解測試

HTTP 用戶端會啟動伺服器嗎？不會。執行用戶端之前，請先在另一個
終端機中啟動伺服器。

## 摘要

用戶端會透過 HTTP 探索計算機伺服器並呼叫其工具。

## 下一步

繼續閱讀 [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
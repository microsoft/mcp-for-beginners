# Rust Streamable HTTP 用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Rust 用戶端連線至另一個本機計算機伺服器。

## 你將學到什麼

透過 Streamable HTTP 探索並呼叫 MCP 工具。

## 先備條件

使用官方 Rust SDK `rmcp` 3.12.1，以及完整複製的儲存庫，其中包含
同層目錄中的伺服器。
使用 Rust 1.100.1 (edition 2024).
請參閱 [Streamable HTTP 課程](../../../README.md).

## -1- 執行 Streamable HTTP 伺服器

在這個用戶端目錄中開啟終端機並執行：

```bash
cd ../calculator-httpserver
cargo run --locked
```

保持伺服器終端機開啟。再於這個用戶端目錄中開啟另一個終端機
以進行接下來的步驟。

## -2- 安裝相依項目並建置專案

```bash
cargo build --locked
```

## -3- 執行範例

```bash
cargo run --locked
```

用戶端會列出 `add` 工具並回報 `Result: 5`。其他探索
細節取決於伺服器。

預設端點為 `http://127.0.0.1:8000/mcp`。若要選擇其他本機
伺服器，請傳入其 URL： `cargo run --locked -- http://127.0.0.1:8001/mcp`.

用戶端會明確選取探索模式。SDK 會在每個請求中傳送通訊協定
版本和用戶端功能，並在 `_meta`中加入標準
`Mcp-Method` 和 `Mcp-Name` 標頭。此流程不會使用初始化交握或工作階段 ID
。

## -4- 測試範例

```bash
cargo test --locked
```

此測試會讓這個用戶端連線至迴路傳回測試裝置，並檢查實際的
請求中繼資料和標頭、探索、列出工具及加法運算。

## 你學到的內容

透過無狀態 Streamable HTTP 探索並呼叫工具。

## 疑難排解

如果用戶端無法連線，請確認同層目錄中的伺服器正在用戶端指定的
URL 上執行，且該連接埠未被其他程序占用。

## 確認你是否理解

HTTP 用戶端會啟動伺服器嗎？不會。執行用戶端之前，請先在另一個
終端機中啟動伺服器。

## 摘要

用戶端會透過 HTTP 探索並呼叫計算機伺服器。

## 接下來

繼續閱讀 [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
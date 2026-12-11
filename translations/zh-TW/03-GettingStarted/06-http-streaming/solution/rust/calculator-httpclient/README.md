# Rust Streamable HTTP 用戶端

本課程以 [MCP 規格 2026-07-28 為準](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Rust 用戶端連線至另一個本機計算機伺服器。

## 學習內容

透過 Streamable HTTP 探索並呼叫 MCP 工具。

## 先備條件

使用官方 Rust SDK `rmcp` ，以及完整的儲存庫複本，其中包含
同層伺服器。
使用 Rust 1.100.1 (edition 2024).
請先參閱 [Streamable HTTP 課程](../../../README.md).

## -1- 執行 Streamable HTTP 伺服器

在此用戶端目錄中開啟終端機並執行：

```bash
cd ../calculator-httpserver
cargo run --locked
```

請保持伺服器終端機開啟。請在此用戶端目錄中再開啟一個終端機
以進行後續步驟。

## -2- 安裝相依套件並建置專案

```bash
cargo build --locked
```

## -3- 執行範例

```bash
cargo run --locked
```

用戶端會列出 `add` 工具，並回報 `Result: 5`。其他探索
細節取決於伺服器。

預設端點為 `http://127.0.0.1:8000/mcp`。若要選擇其他本機
伺服器，請傳入其 URL： `cargo run --locked -- http://127.0.0.1:8001/mcp`.

用戶端會明確選擇探索模式。SDK 會在每個請求中傳送通訊協定
版本和用戶端功能，並包含在每個請求的 `_meta`，以及標準的
`Mcp-Method` 和 `Mcp-Name` 標頭。不會使用初始化交握或工作階段 ID
。

## -4- 測試範例

```bash
cargo test --locked
```

測試會讓此用戶端與迴送測試環境互動，並檢查實際的
請求中繼資料與標頭、探索、清單列出及加法操作。

## 學習成果

透過無狀態的 Streamable HTTP 探索並呼叫工具。

## 疑難排解

如果用戶端無法連線，請確認同層伺服器正在用戶端提供的 URL 上執行，
且該連接埠未被其他程序占用。

## 確認你是否理解

HTTP 用戶端會啟動伺服器嗎？不會。執行用戶端前，請先在另一個
終端機中啟動伺服器。

## 摘要

用戶端會透過 HTTP 探索並呼叫計算機伺服器。

## 接著閱讀

MCP Inspector [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Rust Streamable HTTP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

透過 Streamable HTTP 執行本機 Rust 計算機伺服器。

## 你將學到什麼

透過 HTTP 提供並測試加法工具。

## 先決條件

使用官方 Rust SDK `rmcp` 3.12.1 和 Node.js 搭配 Inspector。
使用 Rust 1.100.1 (edition 2024).
請在此目錄中執行下列命令。
請參閱 [Streamable HTTP 課程](../../../README.md).

## -1- 安裝相依套件並建置專案

```bash
cargo build --locked
```

## -2- 執行範例

```bash
cargo run --locked
```

伺服器會在 `http://127.0.0.1:8000` 上接聽，並透過 Streamable HTTP 提供 MCP
位於 `/mcp`。請依照
[第一個伺服器的指示](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
中的說明，準備從原始碼建置的 Inspector 2.18.0 CLI，然後以現代通訊協定模式進行測試：

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

工具呼叫會傳回文字 `6` 並附有 `isError: false`。在 PowerShell 中，請使用
`$env:INSPECTOR_CLI` 而非 `"$INSPECTOR_CLI"` ，並將每個結尾的
`\` 替換為反引號。

這是供學習使用的本機範例，未經驗證且不適用於正式環境部署。
它只會繫結至迴送位址，並檢查 `Host` 標頭。帶有
`Origin` 標頭的瀏覽器要求會遭拒；未包含 `Origin` 標頭的命令列用戶端則可使用。

每個要求都會在 `_meta` 中攜帶自己的通訊協定內容，以及工具呼叫所使用的標準
`Mcp-Method` 標頭 (`Mcp-Name` 。)。伺服器使用無狀態
回應，不需要初始化交握、工作階段 ID 或 GET 事件串流。

## -3- 測試範例

```bash
cargo test --locked
```

測試會繫結至未使用的迴送連接埠，並使用官方 Rust 用戶端和原始 HTTP 要求測試探索、清單和加法功能
。測試會檢查結果類型、清單快取提示、不支援的版本、遭拒的瀏覽器來源和主機，
以及是否未提供工作階段 ID 和 GET 端點。
以及是否未提供工作階段 ID 和 GET 端點。

## 你學到的內容

透過無狀態 Streamable HTTP 提供計算機工具，並為每個要求提供各自的內容。

## 疑難排解

如果 Inspector 無法連線，請確認伺服器正在連接埠 8000 上執行，
且沒有其他程序正在使用該連接埠。

## 確認你是否理解

這個迴送伺服器是正式環境部署嗎？不是。它不會驗證呼叫端，
且僅供本機學習使用。

## 摘要

此伺服器透過 HTTP 提供本機且未經驗證的加法工具。

## 下一步

繼續閱讀 [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
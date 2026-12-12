# Rust Streamable HTTP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

透過 Streamable HTTP 執行本機 Rust 計算器伺服器。

## 你將學到的內容

透過 HTTP 提供及測試加法工具。

## 先決條件

使用官方 Rust SDK `rmcp` 3.12.1 及 Node.js 作為 Inspector。
使用 Rust 1.100.1 (edition 2024).
請在此目錄中執行以下命令。
請參閱 [Streamable HTTP 課程](../../../README.md).

## -1- 安裝相依項目並建置專案

```bash
cargo build --locked
```

## -2- 執行範例

```bash
cargo run --locked
```

伺服器會在 `http://127.0.0.1:8000` 上監聽，並透過 Streamable HTTP 提供 MCP
。位置是 `/mcp`。按照
[第一個伺服器指引](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
中的說明，準備從原始碼建置的 Inspector 2.18.0 CLI，然後在現代協定模式下進行測試：

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

工具呼叫會傳回文字 `6` ，其中包含 `isError: false`。在 PowerShell 中，請使用
`$env:INSPECTOR_CLI` 代替 `"$INSPECTOR_CLI"` ，並將每個結尾的
`\` 替換為反引號。

這是一個本機、未經驗證的學習範例，並非供正式環境部署使用。
它只會繫結至迴送位址，並檢查 `Host` 標頭。帶有
`Origin` 標頭的瀏覽器請求會遭拒；不帶 `Origin` 的命令列用戶端則可使用。

每個請求都會在 `_meta` 中攜帶自己的協定上下文，以及標準的
`Mcp-Method` 標頭 (`Mcp-Name` （用於工具呼叫）)。伺服器使用無狀態
回應，不會進行初始化握手，也不使用工作階段 ID 或 GET 事件串流。

## -3- 測試範例

```bash
cargo test --locked
```

測試會繫結至一個未使用的迴送連接埠，並透過官方 Rust 用戶端及原始 HTTP 請求測試探索、清單列舉和加法功能
。測試會檢查結果類型、
清單快取提示、不支援的版本、遭拒的瀏覽器來源及主機，
以及是否沒有工作階段 ID 和 GET 端點。

## 你學到的內容

透過具備逐請求上下文的無狀態 Streamable HTTP，提供計算器工具。

## 疑難排解

如果 Inspector 無法連線，請檢查伺服器是否正在連接埠 8000 上執行，
以及是否有其他程序正在使用該連接埠。

## 檢查你是否理解

迴送伺服器是供正式環境部署使用的嗎？不是。它不會驗證
呼叫者， предназнач предназнач。

## 摘要

伺服器透過 HTTP 提供本機、未經驗證的加法工具。

## 下一步

繼續學習 [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
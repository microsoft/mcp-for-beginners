# Rust Streamable HTTP 伺服器

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

透過 Streamable HTTP 執行本機 Rust 計算機伺服器。

## 你將學到甚麼

透過 HTTP 提供並測試加法工具。

## 先決條件

使用官方 Rust SDK `rmcp` 3.12.1，並使用 Node.js 執行 Inspector。
使用 Rust 1.100.1 (edition 2024).
請在此目錄中執行以下指令。
參閱 [Streamable HTTP 教學](../../../README.md).

## -1- 安裝相依套件並建置專案

```bash
cargo build --locked
```

## -2- 執行範例

```bash
cargo run --locked
```

伺服器會在 `http://127.0.0.1:8000` 上接聽，並透過 Streamable HTTP 提供 MCP 服務
位於 `/mcp`。請參照
[第一個伺服器指示](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
，然後在現代協定模式中測試：

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

工具呼叫會傳回文字 `6` ，內容為 `isError: false`。在 PowerShell 中，請使用
`$env:INSPECTOR_CLI` 代替 `"$INSPECTOR_CLI"` ，並將每個結尾的
`\` 換成反引號。

這是供學習用途的本機範例，沒有驗證機制，並非供正式環境部署。
它只會繫結至 loopback，並檢查 `Host` 標頭。帶有
`Origin` 標頭的瀏覽器要求會被拒絕；不帶有 `Origin` 的命令列用戶端則會獲准。

每個要求都會在 `_meta` 標頭中攜帶自己的協定內容，並使用標準
`Mcp-Method` 標頭（用於 (`Mcp-Name` 工具呼叫)）。伺服器使用無狀態
回應，而非初始化握手、工作階段 ID 或 GET 事件串流。

## -3- 測試範例

```bash
cargo test --locked
```

測試會繫結至未使用的 loopback 埠，並透過官方 Rust 用戶端及原始 HTTP 要求測試探索、清單及加法功能
。它們會檢查結果類型、
清單快取提示、不支援的版本、被拒絕的瀏覽器來源和主機，
以及沒有工作階段 ID 和 GET 端點。

## 你已學到的內容

使用無狀態 Streamable HTTP 提供計算機工具，並在每個要求中傳遞內容。

## 疑難排解

如果 Inspector 無法連線，請確認伺服器正在連接埠 8000 上執行，並且
沒有其他程序正在使用該連接埠。

## 測試一下你的理解

這個 loopback 伺服器是供正式環境部署的嗎？不是。它不會驗證
呼叫者，適用於本機學習用途。

## 摘要

伺服器透過 HTTP 提供本機、沒有驗證機制的加法工具。

## 下一步

繼續了解 [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
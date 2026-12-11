# Rust 計算機用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此範例使用官方 Rust SDK `rmcp` 3.12.1.

執行一個會啟動本機 Rust 計算機伺服器的用戶端。

## 學習內容

透過 stdio 探索伺服器並呼叫其加法工具。

## 先決條件

使用 Rust 1.100.1 (edition 2024)。此用戶端會啟動
[第一個 Rust 伺服器](../../../01-first-server/solution/rust/README.md) 並使用
`cargo run --quiet --locked`；不需要安裝 .NET。
請完整複製儲存庫，並從此目錄執行命令。
參閱 [第一個用戶端課程](../../README.md).

## -1- 安裝相依套件並建置專案

```bash
cargo build --locked
```

## -2- 執行範例

```bash
cargo run --locked
```

你不需要自行啟動伺服器。用戶端會列出 `add` 工具
並回報 `Result: 5`；伺服器記錄也會出現在 stderr。其他探索
詳細資訊則取決於伺服器。

用戶端明確選擇探索模式，而非 SDK 的舊版
初始化模式。每個請求都會帶上其版本與用戶端功能；
伺服器會拒絕不支援的版本。

## -3- 測試範例

```bash
cargo test --locked
```

冒煙測試會啟動此用戶端，由它探索實際的 Rust 伺服器並列出
其工具，並呼叫 `add`.

## 你學到的內容

啟動子程序伺服器，並透過探索、工具列舉和工具呼叫
來使用 stdio。

## 疑難排解

如果用戶端無法啟動伺服器，請確認 Rust 和 Cargo 可供使用
並確認連結的第一個伺服器解決方案存在於你的儲存庫複本中。

## 確認你的理解

你需要另外啟動伺服器嗎？不需要。用戶端會將它當作子
程序啟動。

## 摘要

用戶端會啟動 Rust 伺服器並呼叫其加法工具。

## 接下來

繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
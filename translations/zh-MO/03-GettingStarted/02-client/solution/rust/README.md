# Rust 計算器客戶端

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此範例使用官方 Rust SDK `rmcp` 3.12.1.

執行會啟動本機 Rust 計算器伺服器的客戶端。

## 你將學到的內容

透過 stdio 探索伺服器，並呼叫其加法工具。

## 先決條件

使用 Rust 1.100.1 (edition 2024)。此客戶端會啟動
[首個 Rust 伺服器](../../../01-first-server/solution/rust/README.md) ，使用
`cargo run --quiet --locked`；無需安裝 .NET。
請完整複製整個儲存庫，並在此目錄中執行指令。
請參閱 [首個客戶端課程](../../README.md).

## -1- 安裝相依套件並建置專案

```bash
cargo build --locked
```

## -2- 執行範例

```bash
cargo run --locked
```

你無需自行啟動伺服器。客戶端會列出 `add` 工具
並回報 `Result: 5`；伺服器記錄亦會顯示於 stderr。其他探索
細節則視乎伺服器而定。

客戶端明確選擇探索模式，而非 SDK 的舊版
初始化模式。每個請求都會帶上其版本及客戶端功能；
伺服器會拒絕不支援的版本。

## -3- 測試範例

```bash
cargo test --locked
```

冒煙測試會啟動此客戶端，由它探索實際的 Rust 伺服器並列出
其工具，然後呼叫 `add`.

## 你學到的內容

啟動子程序伺服器，並透過 stdio 使用探索、工具列表及工具呼叫
。

## 疑難排解

如果客戶端無法啟動伺服器，請檢查 Rust 和 Cargo 是否可用，
並確認儲存庫複本中存在所連結的 first-server 解決方案。

## 檢查你對內容的理解

需要另外啟動伺服器嗎？不需要。客戶端會將它作為子
程序啟動。

## 摘要

客戶端會啟動 Rust 伺服器，並呼叫其加法工具。

## 下一步

繼續閱讀 [LLM 客戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
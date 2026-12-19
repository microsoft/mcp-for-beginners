# MCP stdio 伺服器方案

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

完成 [stdio 課程](../README.md)後，請選擇一種方案。每份指南會說明
其執行階段的必要條件，以及如何執行。stdio (標準輸入與輸出)
會將用戶端連接至本機程序。若要使用個別
代管的伺服器，請使用 Streamable HTTP；舊版 HTTP+SSE 已棄用。

選擇執行環境：

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

這些方案示範如何透過 stdio 提供工具。stdio 不需要本機 HTTP 接聽器，
但不能取代安全的工具實作或授權。請遵循各份
指南中針對支援目標通訊協定之用戶端的說明。

## 接下來呢

接著閱讀 [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
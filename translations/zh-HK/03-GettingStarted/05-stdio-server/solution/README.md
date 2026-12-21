# MCP stdio 伺服器方案

本課程針對 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

完成 [stdio 課程](../README.md)後，選擇一個方案。每份指南都會說明
其執行階段的先決條件，以及如何執行。stdio (標準輸入和輸出)
會將用戶端連接至本機程序。如要使用獨立
託管的伺服器，請使用 Streamable HTTP；舊版 HTTP+SSE 已棄用。

選擇執行環境：

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

這些方案示範如何透過 stdio 提供工具。stdio 不需要本機 HTTP 接聽程式，
但不能取代安全的工具實作或授權。請按照各份
指南的指示，使用支援目標協定的用戶端。

## 下一步

繼續閱讀 [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# MCP stdio 伺服器方案

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在 [stdio 課程之後](../README.md)，選擇一個方案。每份指南都會說明
其執行階段的先決條件，以及如何執行。Stdio (標準輸入和輸出)
將用戶端連接至本機程序。若要連接至獨立
託管的伺服器，請使用 Streamable HTTP；舊版 HTTP+SSE 已棄用。

選擇執行環境：

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

各方案示範透過 stdio 使用工具。Stdio 不需要本機 HTTP 監聽器
但不能取代安全的工具實作或授權。請按照每份
指南中的指示，使用支援目標通訊協定的用戶端。

## 下一步

繼續了解 [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
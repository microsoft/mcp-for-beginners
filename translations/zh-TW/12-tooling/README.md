# MCP 工具

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 最後階段：深入探索

**上一個單元:** [MCP 資料庫與 RAG 實作課程](../11-MCPServerHandsOnLabs/README.md)

**程度:** 中級。 **所需時間:** 花費 20–40 分鐘探索此概覽及
相關資源，不包括安裝、下載和佈建雲端資源所需的時間。

完成資料庫與 RAG 實作課程後，可選擇進入此最後階段，了解 MCP
伺服器如何連接至主應用程式：也就是
讓 AI 代理程式使用伺服器工具的程式。此處的練習不需要
Azure 部署或正在執行的資料庫。

你應已從以下內容了解用戶端、伺服器、工具及安全使用工具的概念：
[核心概念](../01-CoreConcepts/README.md) 以及
[安全性](../02-Security/README.md)。如果你不熟悉其中任何術語，
請先複習這些模組。

## 選擇下一步

1. 按照 [在 GitHub Copilot 應用程式中使用 MCP 伺服器](./01-copilot-app/README.md)
   連接公開文件伺服器和本機計算機，然後檢視
   實際的工具結果。完成此逐步指南需時 45–90 分鐘，不包括設定時間。
2. 比對主應用程式與伺服器的行為是否符合目前的規格。
   僅有成功的工具呼叫，並不能證明使用的是哪個通訊協定版本。
3. 使用下方資源探索與你工作相關的伺服器。連接前，請先檢視
   其發布者、權限和安全性指引。

## 檢查你是否理解

繼續之前，請說明 AI 回答與工具
結果的差異。回答可能是在未呼叫伺服器的情況下產生；工具結果
則會顯示伺服器呼叫及其傳回的資料。

## MCP 官方資源

- 📘 [MCP 文件](https://modelcontextprotocol.io/) –
  詳細教學課程和使用者指南
- 📜 [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  通訊協定架構和技術參考資料
- 🧑‍💻 [MCP GitHub 組織](https://github.com/modelcontextprotocol) –
  開放原始碼 SDK、工具和程式碼範例
- 🌐 [MCP 社群](https://modelcontextprotocol.io/community/communication) –
  加入討論並為社群貢獻心力
- 🔒 [MCP Azure 安全性指南](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  安全性最佳做法和風險緩解措施

## 社群與支援

### 取得協助

- **Azure AI Discord**: [加入以取得專家支援](https://discord.com/invite/ByRwuEEgH4)
- **MCP 社群**: [加入更廣泛的 MCP 討論](https://modelcontextprotocol.io/community/communication)

## 完成學習旅程

完成逐步指南後，選擇一項想透過 MCP 改善的工作，找出它所需的
最少工具和資料，並在連接伺服器前檢視其權限。
請回到 [課程首頁](../README.md) 重溫某個主題，或
與上方的社群分享你的所學。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
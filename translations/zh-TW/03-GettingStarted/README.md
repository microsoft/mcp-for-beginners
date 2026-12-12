# 開始使用

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![建置你的第一個 MCP 伺服器](../../../translated_images/zh-TW/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(點擊上方圖片觀看本課程影片)_

## 你的學習路徑

首先完成 [核心概念](../01-CoreConcepts/README.md)。接著依序學習以下
課程。 <strong>伺服器</strong> 會提供工具或資料； <strong>用戶端</strong> 會連線
至該伺服器。大型語言模型 (LLM) 在前兩堂課中並非必要。
Stdio 指標準輸入與輸出：主機用來與本機伺服器程序交換
訊息的資料流。

1. [建置你的第一個伺服器](01-first-server/README.md).
2. [建立用戶端](02-client/README.md).
3. [在用戶端加入 LLM](03-llm-client/README.md).
4. [在 Visual Studio Code 中使用伺服器](04-vscode/README.md).
5. [使用本機 stdio 傳輸](05-stdio-server/README.md).
6. [使用 Streamable HTTP](06-http-streaming/README.md).
7. [檢查並偵錯伺服器](13-mcp-inspector/README.md).

接下來，學習 [MCP 安全性](../02-Security/README.md)，然後學習
[簡易驗證](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)，以及
[Microsoft Entra 安全性](../05-AdvancedTopics/mcp-security-entra/README.md).
回到這裡進行 [測試](08-testing/README.md) 與
[部署](09-deployment/README.md)，接著繼續學習
[實務實作](../04-PracticalImplementation/README.md).

### 選修路徑

探索 [Microsoft Foundry Toolkit](07-aitk/README.md) 或
[其他 MCP 主機](12-mcp-hosts/README.md) （在你能執行本機伺服器之後）。
完成核心學習路徑後，試試 [進階伺服器用法](10-advanced/README.md),
[無狀態要求與明確控制代碼](17-stateless-core/README.md),
[多輪使用者輸入](18-multi-round-trip/README.md) (包括
URL 模式：在瀏覽器中提問，無須暴露認證資訊),
[訂閱與變更事件](19-subscriptions/README.md),
[遷移 November 對等端，並確認實際執行的是哪個通訊協定](20-migrate-legacy-peer/README.md)，或是
[MCP Apps](15-mcp-apps/README.md)。這些內容超出初學者的學習路徑。

獨立的 Sampling 示範已移除。請參閱
[第 3.14 課的移動位置](14-sampling/README.md)：在 3.18 詢問使用者，或在 5.6
直接呼叫模型。

**選修－需要雲端服務:** [什麼是 Foundry Toolbox？](16-foundry-toolbox/README.md)
列出 Microsoft Foundry 工具箱中的工具。它需要 Azure (付費資源)
，不屬於免費的初學者課程。

Model Context Protocol (MCP) 是一種開放通訊協定，能標準化應用程式向 LLM 提供內容的方式。可以把 MCP 想成 AI 應用程式的 USB-C 連接埠——它提供標準化方式，讓 AI 模型連接至不同的資料來源與工具。

## 學習目標

完成本課程後，你將能夠：

- 為 MCP 設定 C#、Java、Python、TypeScript 和 JavaScript 的開發環境
- 建置並部署具備自訂功能的基本 MCP 伺服器 (資源、提示和工具)
- 建立可連線至 MCP 伺服器的主機應用程式
- 測試並偵錯 MCP 實作
- 了解常見的設定問題及其解決方法
- 將 MCP 實作連線至熱門的 LLM 服務

## 設定 MCP 環境

開始使用 MCP 之前，請先準備好開發環境並了解基本工作流程。本節將引導你完成初始設定步驟，確保順利開始使用 MCP。

### 先決條件

開始 MCP 開發之前，請確認你已具備：

- <strong>開發環境</strong>: 適用於你所選語言的 (C#、Java、Python、TypeScript 或 JavaScript)
- **IDE/／編輯器**: Visual Studio、Visual Studio Code、IntelliJ、Eclipse、PyCharm 或任何新式程式碼編輯器
- <strong>套件管理工具</strong>: NuGet、Maven/Gradle、pip 或 npm/yarn
- **API 金鑰**: 僅供呼叫外部 AI 服務的範例使用；第一個
  本機伺服器和用戶端不需要 API 金鑰。請勿將金鑰納入原始碼控制。


### 官方 SDK

在接下來的章節中，你會看到使用 Python、TypeScript、
Java 和 .NET 建置的解決方案。以下是官方 SDK。

MCP 的 SDK 支援 `2026-07-28` 正依各語言分別推出。
執行範例之前，請確認其套件版本，以及 SDK 版本資訊中
支援的通訊協定修訂版本。請參閱
[官方 SDK 清單](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - 與 Microsoft 合作維護
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - 與 Spring AI 合作維護
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 官方 TypeScript 實作
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 官方 Python 實作 (`MCPServer`，在 `FastMCP` SDK 2.x 之前稱為)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - 官方 Kotlin 實作
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - 與 Loopwork AI 合作維護
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - 官方 Rust 實作
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - 官方 Go 實作

## 檢查你的理解

1. MCP 用戶端和 MCP 伺服器有什麼差異？
2. 哪種傳輸方式會以子程序啟動本機伺服器？
3. 將伺服器開放給其他使用者之前，應該先學習什麼？

MCP 用戶端會連線至伺服器，而伺服器會提供工具等功能。
stdio 傳輸會使用本機子程序。在
讓其他人使用伺服器之前，請先學習安全性階段的內容。

## 重點摘要

- 透過各語言專用的 SDK，設定 MCP 開發環境相當簡單
- 建置 MCP 伺服器時，需建立並註冊具有明確結構描述的工具
- MCP 用戶端會連線至伺服器和模型，以運用擴充功能
- 測試與偵錯是確保 MCP 實作可靠的重要步驟
- 部署方式涵蓋本機開發到雲端解決方案

## 實作練習

我們提供一組範例，搭配本節各章節中的練習使用。此外，每個章節也各自附有練習和作業

- [Java 計算機](./samples/java/calculator/README.md)
- [.NET 計算機](./samples/csharp/README.md)
- [JavaScript 計算機](./samples/javascript/README.md)
- [TypeScript 計算機](./samples/typescript/README.md)
- [Python 計算機](./samples/python/README.md)

## 其他資源

- [在 Azure 上使用 Model Context Protocol 建置代理程式](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## 接下來呢

從第一堂課開始： [建立你的第一個 MCP 伺服器](01-first-server/README.md)

完成 Inspector 之後，請依照
[你的學習路徑](#your-learning-path) 繼續學習第 4 模組之前，先完成安全性與測試階段。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
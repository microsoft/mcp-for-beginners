# MCP stdio 伺服器 - .NET 解決方案

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C# SDK 2.4.1 為目標。

## 概覽

此解決方案透過標準輸入及輸出進行通訊，而不會開啟 HTTP 接聽程式。SDK 會實作探索、每個要求的版本及功能中繼資料，以及 `resultType` 欄位。

## 你將學到

啟動 stdio 伺服器，並檢視其四項工具。

## 先決條件

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) 供 Inspector 2.18.0 使用
- 具備 .NET 依賴項注入的基本認識
- 請先閱讀 [stdio 課程](../../README.md).

## 設定指示

請在此目錄中執行以下命令。

### 步驟 1：還原相依項目

```bash
dotnet restore
```

### 步驟 2：建置專案

```bash
dotnet build
```

## 執行伺服器

stdio 伺服器的執行方式與舊版以 HTTP 為基礎的伺服器不同。它不會啟動 Web 伺服器，而是透過 stdin/stdout 通訊：

```bash
dotnet run
```

<strong>重要</strong>: 伺服器看起來會像是卡住了——這是正常情況! 它正在等待來自 stdin 的 JSON-RPC 訊息。
伺服器會將提供的名稱及數字記錄至 stderr。請使用非敏感的
範例，並在分享記錄前先檢查內容。

## 測試伺服器

如需進行自動化檢查，請按照完整儲存庫複本中的 [.NET 測試指示](../../../tests/dotnet/README.md) 操作。這些指示會固定協定版本 `2026-07-28` ，並測試探索功能及全部四項工具。

### 方法 1：使用 MCP Inspector (建議)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

此操作會：
1. 以子程序形式啟動伺服器
2. 開啟用於測試的網頁介面
3. 讓你以互動方式測試所有伺服器工具

### 方法 2：直接使用命令列測試

列出工具，而不開啟互動介面：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

如果你的 npm 登錄檔沒有固定版本的 Inspector 發行版，
[.NET 測試指示](../../../tests/dotnet/README.md) 會說明如何
從原始碼建置。請保留 `--protocol-era modern` 以避免使用 CLI 的舊版
預設值。

### 可用工具

伺服器提供以下工具：

- **add_numbers(a, b)**: 將兩個數字相加
- **multiply_numbers(a, b)**: 將兩個數字相乘
- **get_greeting(name)**: 產生個人化問候語
- **get_server_info()**: 取得伺服器的相關資訊

此# 方法的名稱為 `AddNumbers`, `MultiplyNumbers`，依此類推；MCP C# SDK 會以 snake_casesnake_case 發佈這些名稱，因此呼叫工具時請使用這些名稱。

### 使用 Claude Desktop 進行測試

如要在 Claude Desktop 中使用此伺服器，請將以下設定加入 `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

請先建置，並使用已編譯 DLL 的絕對路徑，因為 Claude
Desktop 不會從此資料夾啟動伺服器。這樣亦可確保建置輸出不會
進入 stdio 協定串流。

## 專案結構

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## 傳輸方式選擇

此主控台應用程式使用 `Host.CreateApplicationBuilder()` 及 `WithStdioServerTransport()`。如要建立網絡服務，請使用獨立的 [Streamable HTTP 範例](../../../06-http-streaming/solution/dotnet/README.md)，該範例使用 ASP.NET Core 及 `app.MapMcp()`.

**舊版注意事項:** HTTP+SSE 已被棄用。Streamable HTTP 仍受支援；它與已棄用的 HTTP+SSE 方式並非相同的傳輸方式。

## 開發功能

- <strong>依賴項注入</strong>: 為服務及記錄提供完整的 DI 支援
- <strong>結構化記錄</strong>: 使用 `ILogger<T>`
- <strong>工具屬性</strong>: 使用 `[McpServerTool]` 屬性簡潔地定義工具
- <strong>非同步支援</strong>: 所有工具均支援非同步操作
- <strong>錯誤處理</strong>: 妥善處理錯誤並記錄相關資訊

## 開發提示

- 使用 `ILogger` 進行記錄 (切勿直接寫入 stdout)
- 先使用 `dotnet build` 建置，再進行測試
- 使用 Inspector 進行測試，以便透過視覺介面除錯
- 所有記錄都會寫入 stderr： `Program.cs` 會將 `LogToStandardErrorThreshold = LogLevel.Trace` 設為主控台記錄器的值，其預設目標為 stdout
- 伺服器會妥善處理關閉訊號

此解決方案示範如何使用 .NET 及現行 MCP
規範實作 stdio 傳輸。

## 疑難排解

如果 Inspector 無法啟動伺服器，請檢查是否已 `dotnet build` 完成建置，以及
已編譯的 DLL 是否存在於上述路徑。

## 檢查你的理解

為甚麼伺服器記錄應寫入 stderr？stdout 用於將 MCP 訊息傳送至用戶端。

## 摘要

伺服器透過 stdio 處理工具呼叫，無須開啟 HTTP 埠。

## 下一步

請繼續學習 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# MCP stdio 伺服器 - .NET 解決方案

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C# SDK 2.4.1 為目標。

## 概覽

此解決方案透過標準輸入和輸出通訊，而不會開啟 HTTP 接聽程式。SDK 會實作探索、每個要求的版本和功能中繼資料，以及 `resultType` 欄位。

## 你將學到

啟動 stdio 伺服器，並檢視其四個工具。

## 先決條件

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) 供 Inspector 2.18.0 使用
- 具備 .NET 依賴注入的基本認識
- 請先參閱 [stdio 課程](../../README.md).

## 設定指示

請在此目錄執行以下指令。

### 步驟 1：還原相依項目

```bash
dotnet restore
```

### 步驟 2：建置專案

```bash
dotnet build
```

## 執行伺服器

stdio 伺服器的執行方式與舊式 HTTP 伺服器不同。它不會啟動網頁伺服器，而是透過 stdin/和 stdout 通訊：

```bash
dotnet run
```

<strong>重要</strong>: 伺服器看起來會像是停住了——這是正常的! 它正在等待來自 stdin 的 JSON-RPC 訊息。
伺服器會將提供的名稱和數字記錄到 stderr。請使用非敏感的
範例，並在分享記錄前先檢查內容。

## 測試伺服器

如要進行自動化檢查，請按照 [.NET 測試指示](../../../tests/dotnet/README.md) 在完整的儲存庫複本中操作。這些指示會固定協定版本 `2026-07-28` 並測試探索功能及全部四個工具。

### 方法 1：使用 MCP Inspector (建議)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

這會：
1. 以子程序方式啟動伺服器
2. 開啟網頁介面以供測試
3. 讓你以互動方式測試所有伺服器工具

### 方法 2：直接使用命令列測試

列出工具而不開啟互動式介面：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

如果你的 npm registry 沒有指定版本的 Inspector 發行版，
[.NET 測試指示](../../../tests/dotnet/README.md) 會說明如何
從原始碼建置。請保留 `--protocol-era modern` 以避免使用 CLI 的舊式
預設值。

### 可用工具

伺服器提供以下工具：

- **add_numbers(a, b)**: 將兩個數字相加
- **multiply_numbers(a, b)**: 將兩個數字相乘
- **get_greeting(name)**: 產生個人化問候語
- **get_server_info()**: 取得伺服器資訊

C# 方法的名稱為 `AddNumbers`, `MultiplyNumbers`等等；MCP C# SDK 會以 snake_casesnake_case 發佈這些名稱，因此呼叫工具時請使用這些名稱。

### 使用 Claude Desktop 測試

如要在 Claude Desktop 中使用此伺服器，請將以下設定加入你的 `claude_desktop_config.json`:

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
Desktop 不會從此資料夾啟動伺服器。這亦可避免建置輸出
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

此主控台應用程式使用 `Host.CreateApplicationBuilder()` 和 `WithStdioServerTransport()`。如要建立網絡服務，請使用獨立的 [Streamable HTTP 範例](../../../06-http-streaming/solution/dotnet/README.md)，它使用 ASP.NET Core 和 `app.MapMcp()`.

**舊式方案提示:** HTTP+SSE 已棄用。Streamable HTTP 仍受支援；它與已棄用的 HTTP+SSE 方案並非同一種傳輸方式。

## 開發功能

- <strong>依賴注入</strong>: 完整支援服務和記錄功能的 DI
- <strong>結構化記錄</strong>: 使用 `ILogger<T>`
- <strong>工具屬性</strong>: 使用 `[McpServerTool]` 屬性，簡潔地定義工具
- <strong>非同步支援</strong>: 所有工具均支援非同步操作
- <strong>錯誤處理</strong>: 完善的錯誤處理和記錄功能

## 開發提示

- 使用 `ILogger` 進行記錄 (切勿直接寫入 stdout)
- 使用 `dotnet build` 建置後再測試
- 使用 Inspector 進行測試，以便透過視覺介面除錯
- 所有記錄都會寫入 stderr： `Program.cs` 設定 `LogToStandardErrorThreshold = LogLevel.Trace` 主控台記錄器的目標；其預設目標為 stdout
- 伺服器會妥善處理關閉訊號

此解決方案示範如何使用 .NET 和目前的 MCP
規格實作 stdio 傳輸。

## 疑難排解

如果 Inspector 無法啟動伺服器，請檢查 `dotnet build` 是否已完成，並確認
已編譯的 DLL 存在於上文所示的路徑。

## 檢查你是否理解

為甚麼伺服器記錄應寫入 stderr？stdout 會承載傳送給用戶端的 MCP 訊息。

## 總結

伺服器透過 stdio 處理工具呼叫，而不會開啟 HTTP 連接埠。

## 下一步

繼續閱讀 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
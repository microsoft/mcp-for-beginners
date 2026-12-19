# 執行此範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ，並使用官方 C# SDK 2.4.1。

執行一個將模型連接至本機計算器伺服器的 .NET 用戶端。

## 你將學到

將 MCP 工具轉換為模型工具定義，並執行所選的工具。

## 先決條件

> [!NOTE]
> 部署一個使用中的模型，例如 `gpt-5.1` ，並在 Microsoft Foundry 中設定
> 其端點、API 金鑰和部署名稱。
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15).
請完整複製儲存庫，並在此目錄中執行命令。向服務供應商發出的
請求可能會產生費用。固定的算術提示和工具定義
會傳送至模型供應商；如需修改，請使用不含敏感資料的範例。
工具呼叫引數會列印出來，因此分享輸出前請先檢查。

MCP 用戶端會固定使用協定版本 `2026-07-28` 因此探索和每個請求的中繼資料不會在不知情下退回舊版交握。OpenAI 用戶端會直接呼叫模型；此範例不會使用由伺服器啟動的 MCP 抽樣。

## 建置伺服器

用戶端會啟動已編譯的 .NET 伺服器，位置為 `02-client/solution/server`，因此請先建置：

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## 安裝程式庫

```sh
dotnet restore
```

這會安裝 OpenAI .NET 用戶端和 Model Context Protocol SDK。

## 執行

```sh
dotnet run
```

當模型選取 `add` 工具時，請檢視其名稱和引數，然後
輸入 `y` 以批准。若遭拒絕或輸入為非互動式，系統會預設拒絕。輸出
可能會類似以下內容；模型的選擇和回應可能有所不同。

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

用戶端會列出伺服器工具，將其定義提供給模型，
並在模型選取工具時列印結果。此範例不會將
工具結果傳回模型以取得另一個回應。

## 在沒有雲端認證的情況下測試

請在完整複製的儲存庫中，按照 [.NET 測試指示](../../../tests/dotnet/README.md)操作。測試套件會啟動本機模擬模型端點、檢查產生的工具定義，並驗證非互動式工具呼叫會遭拒。測試不會呼叫雲端，也不需要認證。

即時執行 Microsoft Foundry 需要認證和使用中的部署。
模擬測試不會驗證雲端授權或模型是否可用。

## 疑難排解

如果用戶端無法啟動伺服器，請檢查伺服器目錄中的 `dotnet build` 是否已完成。若出現供應商錯誤，請在同一個終端機中檢查端點、部署名稱，
以及 API 金鑰；請勿分享金鑰。
檢查你的理解

## 離線模擬測試會驗證你能否存取雲端部署嗎？不會。它會在不發出雲端請求的情況下測試

用戶端和 MCP 伺服器。
摘要

## 用戶端會將 MCP 工具定義提供給模型，並呼叫伺服器。

下一步

## 繼續參閱

在 VS Code 中使用伺服器 [。](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
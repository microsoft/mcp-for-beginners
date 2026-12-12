# 執行此範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C# SDK 2.4.1。

執行 .NET 用戶端，將模型連接至本機計算器伺服器。

## 你將學到

將 MCP 工具轉換為模型工具定義，並執行所選工具。

## 先決條件

> [!NOTE]
> 在 Microsoft Foundry 部署一個啟用中的模型，例如 `gpt-5.1` ，並設定
> 其端點、API 金鑰及部署名稱。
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
使用完整的儲存庫複本，並在此目錄中執行命令。提供者
請求可能會產生費用。固定的算術提示和工具定義
會傳送至模型提供者；如要修改，請使用不含敏感資訊的範例。
系統會列印工具呼叫引數，因此分享前請先檢查輸出。

MCP 用戶端會固定使用通訊協定版本 `2026-07-28` ，因此探索和每個請求的中繼資料不會在沒有提示的情況下退回使用舊版交握。OpenAI 用戶端會直接呼叫模型；此範例不會使用伺服器發起的 MCP 取樣。

## 建置伺服器

用戶端會從 `02-client/solution/server`啟動已編譯的 .NET 伺服器，因此請先建置：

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

使用會選擇 `add` 工具的模型，檢查其名稱和引數，然後
輸入 `y` 以批准。拒絕操作或使用非互動式輸入時，系統會安全地拒絕執行。輸出
可能會如下所示；模型的選擇和回應可能有所不同。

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
並在模型選擇工具時列印結果。此範例不會將
工具結果傳回模型以取得另一個回應。

## 在沒有雲端憑證的情況下進行測試

使用完整的儲存庫複本，並按照 [.NET 測試指示](../../../tests/dotnet/README.md)操作。測試套件會啟動本機模擬模型端點、檢查產生的工具定義，並驗證非互動式工具呼叫會遭到拒絕。它不會呼叫雲端，也不需要憑證。

即時執行 Microsoft Foundry 需要憑證和啟用中的部署。
模擬程式不會驗證雲端授權或模型是否可用。

## 疑難排解

如果用戶端無法啟動伺服器，請檢查 `dotnet build` 是否已在
伺服器目錄中完成。若提供者回報錯誤，請在同一個終端機中檢查端點、部署名稱
和 API 金鑰；請勿分享金鑰。

## 檢查你是否理解

離線模擬程式會驗證你是否能存取雲端部署嗎？不會。它會在不發出雲端請求的情況下測試
用戶端和 MCP 伺服器。

## 摘要

用戶端會將 MCP 工具定義提供給模型，並呼叫伺服器。

## 下一步

繼續閱讀 [，在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
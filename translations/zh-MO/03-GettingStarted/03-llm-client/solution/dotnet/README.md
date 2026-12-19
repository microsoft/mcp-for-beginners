# 執行此範例

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C# SDK 2.4.1。

執行一個連接模型與本機計算器伺服器的 .NET 用戶端。

## 你將學到

將 MCP 工具轉換為模型工具定義，並執行所選工具。

## 先決條件

> [!NOTE]
> 在 Microsoft Foundry 中部署一個使用中的模型，例如 `gpt-5.1` ，並設定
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
完整複製整個存放庫，並在此目錄中執行命令。供應商
要求可能會產生費用。固定的算術提示及工具定義
會傳送至模型供應商；如要更改，請使用非敏感範例。
工具呼叫引數會列印出來，因此分享前請先檢查輸出。

MCP 用戶端固定使用通訊協定版本 `2026-07-28` 因此，工具探索及每個請求的中繼資料不會悄悄退回舊式交握方式。OpenAI 用戶端會直接呼叫模型；此範例不會使用伺服器發起的 MCP 取樣。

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

這會安裝 OpenAI .NET 用戶端及 Model Context Protocol SDK。

## 執行

```sh
dotnet run
```

使用會選擇 `add` 工具的模型時，請檢查其名稱及引數，然後
輸入 `y` 以批准。拒絕批准或使用非互動式輸入時，操作會以拒絕方式結束。輸出
可能類似以下內容；模型的選擇及回應可能有所不同。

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

## 無需雲端憑證的測試

從完整複製的存放庫開始，按照 [.NET 測試指示](../../../tests/dotnet/README.md)進行。測試套件會啟動本機模擬模型端點、檢查產生的工具定義，並確認非互動式工具呼叫會遭拒。它不會呼叫雲端，也不需要憑證。

在 Microsoft Foundry 中進行即時執行需要憑證及使用中的部署。
模擬程式不會驗證雲端授權或模型是否可用。

## 疑難排解

如果用戶端無法啟動其伺服器，請檢查是否已在 `dotnet build` 伺服器目錄中完成。若遇到供應商錯誤，請在同一個終端機檢查端點、部署名稱，
及 API 金鑰；請勿分享金鑰。
請勿分享金鑰。

## 檢查你是否理解

離線模擬程式會驗證你能否存取雲端部署嗎？不會。它會在不發出雲端請求的情況下測試
用戶端及 MCP 伺服器。

## 摘要

用戶端會向模型提供 MCP 工具定義，並呼叫伺服器。

## 下一步

繼續閱讀 [，了解如何在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
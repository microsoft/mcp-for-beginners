# 執行此範例

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ，並使用官方 C# SDK 2.4.1

執行一個 .NET 用戶端，將模型連接至本機計算器伺服器。

## 你將學到的內容

將 MCP 工具轉換為模型工具定義，並執行所選工具。

## 先決條件

> [!NOTE]
> 在 Microsoft Foundry 部署一個作用中的模型，例如 `gpt-5.1` ，並設定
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
請完整複製存放庫，並在此目錄中執行命令。供應商
請求可能會產生費用。固定的算術提示和工具定義
會傳送至模型供應商；如有修改，請使用非敏感範例。
系統會列印工具呼叫引數，因此分享前請先檢查輸出。

MCP 用戶端會固定使用協定版本 `2026-07-28` 因此，工具探索和每個請求的中繼資料不會在沒有提示的情況下退回至舊版交握方式。OpenAI 用戶端會直接呼叫模型；此範例不會使用由伺服器發起的 MCP 抽樣。

## 建置伺服器

用戶端會從 `02-client/solution/server`啟動已編譯的 .NET 伺服器，因此請先建置伺服器：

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

使用會選取 `add` 工具的模型，檢查工具名稱和引數，然後
輸入 `y` 以批准。拒絕或非互動式輸入會以安全方式拒絕操作。輸出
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
工具結果傳回模型以取得後續回應。

## 不使用雲端認證資料進行測試

如已完整複製存放庫，請按照 [.NET 測試說明](../../../tests/dotnet/README.md)進行操作。測試套件會啟動本機模擬模型端點、檢查產生的工具定義，並確認非互動式工具呼叫會遭到拒絕。測試不會呼叫雲端，也不需要認證資料。

要在 Microsoft Foundry 中實際執行，需要認證資料和作用中的部署。
模擬器不會驗證雲端授權或模型是否可用。

## 疑難排解

如果用戶端無法啟動伺服器，請確認 `dotnet build` 已在
伺服器目錄中完成。若出現供應商錯誤，請在同一個終端機中檢查端點、部署名稱
和 API 金鑰；請勿分享金鑰。

## 檢查你是否理解

離線模擬器會驗證你是否能存取雲端部署嗎？不會。它會在不發出雲端
請求的情況下測試用戶端和 MCP 伺服器。

## 摘要

用戶端會向模型提供 MCP 工具定義，並呼叫伺服器。

## 下一步

繼續閱讀 [使用 VS Code 中的伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
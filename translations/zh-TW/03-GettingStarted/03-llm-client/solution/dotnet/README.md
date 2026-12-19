# 執行此範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 搭配官方的 C# SDK 2.4.1。

執行 .NET 用戶端，將模型連線至本機計算機伺服器。

## 您將學到

將 MCP 工具轉換為模型工具定義，並執行所選的工具。

## 必要條件

> [!NOTE]
> 在 Microsoft Foundry 部署並啟用模型，例如 `gpt-5.1` ，並設定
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
請完整複製存放庫，並從此目錄執行命令。
向提供者發出的要求可能會產生費用。固定的算術提示和工具定義
會傳送給模型提供者；若要變更內容，請使用不含敏感資訊的範例。
工具呼叫引數會列印出來，因此分享前請先檢查輸出。

MCP 用戶端會固定使用通訊協定版本 `2026-07-28` 因此工具探索和每個要求的中繼資料不會在無聲無息中退回舊版交握方式。OpenAI 用戶端會直接呼叫模型；此範例不使用由伺服器發起的 MCP 取樣。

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
輸入 `y` 以核准。拒絕或非互動式輸入都會以安全方式拒絕。輸出
可能類似以下內容；模型的選擇和回應可能有所不同。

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
工具結果傳回模型以取得後續回應。

## 不使用雲端認證進行測試

請從完整複製的存放庫中，依照 [.NET 測試指示](../../../tests/dotnet/README.md)操作。測試套件會啟動本機模擬模型端點、檢查產生的工具定義，並確認非互動式工具呼叫會遭到拒絕。測試不會呼叫雲端，也不需要認證。

若要在 Microsoft Foundry 中即時執行，必須具備認證和已啟用的部署。
模擬環境不會驗證雲端授權或模型是否可用。

## 疑難排解

如果用戶端無法啟動伺服器，請確認 `dotnet build` 已在
伺服器目錄中完成。若發生提供者錯誤，請在同一個終端機中檢查端點、部署名稱
和 API 金鑰；請勿分享金鑰。

## 確認您是否理解

離線模擬環境會驗證您是否能存取雲端部署嗎？不會。它會在不發出雲端要求的情況下測試
用戶端和 MCP 伺服器。

## 摘要

用戶端會將 MCP 工具定義提供給模型，並呼叫伺服器。

## 接下來

繼續閱讀 [在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
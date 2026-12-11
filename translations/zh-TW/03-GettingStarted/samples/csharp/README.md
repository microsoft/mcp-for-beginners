# 基本計算機 MCP 服務

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ，並搭配官方的 C# SDK 2.4.1。

此服務透過 Model Context Protocol 提供基本的計算機運算功能 (MCP)。這是一個簡單範例，專為初學 MCP 實作的開發者設計。

如需更多資訊，請參閱 [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## 您將學到什麼

將主機連線至本機計算機，並檢視工具結果。

## 先決條件與自動化測試

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15)。若您已完整複製整個儲存庫，請依照 [.NET 測試說明](../../tests/dotnet/README.md) 建置範例，並執行算術單元測試及嚴格的 `2026-07-28` stdio 冒煙測試。
請參閱 [第一個伺服器課程](../../01-first-server/README.md).

SDK 會處理探索、每個要求的中繼資料，以及結果封裝。冒煙測試會呼叫每個工具，並確認除以零時會傳回工具錯誤。

## 功能

此計算機服務提供下列功能：

1. <strong>基本算術運算</strong>:
   - 兩個數字相加
   - 以一個數字減去另一個數字
   - 兩個數字相乘
   - 以一個數字除以另一個數字 (並檢查是否除以零)

## 設定

若要開始新的 Copilot 工作階段，請依照 [VS Code 課程](../../04-vscode/README.md)
新增 **命令 (stdio)** 伺服器。使用 `dotnet run --project` 後接
您簽出內容中的絕對路徑。如果路徑包含空格，請以引號括住。 `03-GettingStarted/samples/csharp/src/calculator.csproj`
於您的簽出內容中。若路徑包含空格，請以引號括住。

以下由編輯器管理的設定適用於已淘汰的 Local
測試框架。其輸入提示無法轉送給 Copilot。請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
再決定是否重複使用。

1. **設定舊版 MCP 伺服器**:
   - 在 VS Code 中開啟您的工作區。
   - 在工作區資料夾中建立 `.vscode/mcp.json` 檔案以設定 MCP 伺服器。設定範例如下：

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - 系統會提示您輸入 GitHub 儲存庫根目錄；您可以從命令取得該路徑， `git rev-parse --show-toplevel`.

## 使用服務

此服務透過 MCP 通訊協定提供下列 API 端點：

- `add(numberA, numberB)`：將兩個數字相加
- `subtract(numberA, numberB)`：以第一個數字減去第二個數字
- `multiply(numberA, numberB)`：將兩個數字相乘
- `divide(numberA, numberB)`：以第一個數字除以第二個數字 (並檢查是否除以零)
- `is_prime(number)`：檢查數字是否為質數

## 使用 VS Code 中的 Github Copilot Chat 進行測試

1. 嘗試使用 MCP 通訊協定向服務發出要求。例如，您可以詢問：
   - 「將 5 和 3 相加」
   - 「用 10 減去 4」
   - 「將 6 和 7 相乘」
   - 「將 8 除以 2」
   - 「37854 是質數嗎？」
2. 在 Copilot 中選取已設定的計算機伺服器工具。檢視
   工具呼叫詳細資料和結果，以確認工具已執行。


## 容器化版本

如果已安裝 .NET SDK 且所有相依項目都已就緒，前面的解決方案就很適合使用。不過，如果您想分享此解決方案或在不同環境中執行，可以使用容器化版本。

1. 啟動 Docker，並確認它正在執行。
1. 在終端機中，切換至資料夾 `03-GettingStarted\samples\csharp\src` 
1. 若要為計算機服務建置本機 Docker 映像，請執行：
   ```bash
   docker build -t mcp-calculator .
   ``` 

發布映像是選擇性的，且需要有登錄檔及適當的存取權限。
本機範例不需要上傳。

## 使用舊版設定執行 Docker 化版本

下列 `servers` 和 `envFile` 範例由編輯器管理，並非
原生 Copilot 設定。若要開始新的 Copilot 工作階段，請新增命令
`docker run --rm -i mcp-calculator` 並使用 **MCP：新增伺服器** 取代。

1. 在 `.vscode/mcp.json` 檔案中，將伺服器設定替換為下列內容：
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   這個 `--rm` 旗標會在容器停止後移除容器，而 `-i` 則會讓
   標準輸入保持開啟，以接收 MCP 訊息。最後一個引數是本機映像。

## 測試 Docker 化版本

在舊版由編輯器管理的設定中，使用其
<strong>啟動</strong> 動作啟動伺服器。在 Copilot 工作階段中，請改用已設定的命令。
接著要求計算機執行一項運算，並檢視工具結果。

## 疑難排解

如果伺服器無法啟動，請檢查專案路徑和選取的 .NET SDK。
若使用容器選項，請確認 Docker 正在執行，且本機映像
已成功建置。

## 確認您是否了解

為什麼 Docker 命令會使用 `-i`？這會讓標準輸入保持開啟，以接收 MCP
訊息。

## 摘要

本機計算機透過 stdio 提供算術和質數檢查工具。

## 接下來

繼續學習 [您的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
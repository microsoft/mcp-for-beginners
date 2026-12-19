# 基本計算機 MCP 服務

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C# SDK 2.4.1 為目標。

此服務透過 Model Context Protocol (MCP)提供基本的計算機運算。這是為初學 MCP 實作的人所設計的簡單範例。

如需詳細資訊，請參閱 [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## 你將學到什麼

將主機連線至本機計算機，並檢視工具結果。

## 先決條件與自動化測試

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15)。若是從完整的存放庫複本開始，請依照 [.NET 測試指示](../../tests/dotnet/README.md) 來建置範例並執行算術單元測試，以及嚴格的 `2026-07-28` stdio 冒煙測試。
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
新增 **Command (stdio)** 伺服器。使用 `dotnet run --project` 後接
存放庫中的絕對路徑 `03-GettingStarted/samples/csharp/src/calculator.csproj`
。如果路徑包含空格，請以引號括住。

下列由編輯器管理的設定適用於已棄用的 Local
測試工具。其輸入提示無法轉送至 Copilot。請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
再重複使用。

1. **設定舊版 MCP 伺服器**:
   - 在 VS Code 中開啟你的工作區。
   - 在工作區資料夾中建立 `.vscode/mcp.json` 檔案，以設定 MCP 伺服器。設定範例如下：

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

   - 系統會要求你輸入 GitHub 存放庫根目錄，可從此命令取得： `git rev-parse --show-toplevel`.

## 使用服務

此服務透過 MCP 通訊協定公開下列 API 端點：

- `add(numberA, numberB)`：將兩個數字相加
- `subtract(numberA, numberB)`：以第一個數字減去第二個數字
- `multiply(numberA, numberB)`：將兩個數字相乘
- `divide(numberA, numberB)`：以第一個數字除以第二個數字 (並檢查是否除以零)
- `is_prime(number)`：檢查數字是否為質數

## 在 VS Code 中使用 Github Copilot Chat 測試

1. 嘗試使用 MCP 通訊協定向服務發出要求。例如，你可以詢問：
   - 「將 5 和 3 相加」
   - 「用 10 減去 4」
   - 「將 6 和 7 相乘」
   - 「將 8 除以 2」
   - 「37854 是質數嗎？」
2. 在 Copilot 中選取已設定的計算機伺服器工具。檢視
   工具呼叫詳細資料與結果，以確認工具確實執行。


## 容器化版本

如果已安裝 .NET SDK，且所有相依項目都已就緒，前一種做法非常適合。不過，如果你想分享此解決方案，或在不同環境中執行，可以使用容器化版本。

1. 啟動 Docker，並確認它正在執行。
1. 在終端機中，切換至資料夾 `03-GettingStarted\samples\csharp\src` 
1. 若要為計算機服務建置本機 Docker 映像，請執行：
   ```bash
   docker build -t mcp-calculator .
   ``` 

發布映像是選擇性的，且需要登錄檔與適當的存取權限。
本機範例不需要上傳。

## 搭配舊版設定使用 Docker 化版本

以下 `servers` 與 `envFile` 範例由編輯器管理，並非
原生的 Copilot 設定。若要開始新的 Copilot 工作階段，請改為新增命令
`docker run --rm -i mcp-calculator` 並使用 **MCP：新增伺服器** 。

1. 在 `.vscode/mcp.json` 檔案中，以下列設定取代伺服器設定：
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
   此 `--rm` 旗標會在容器停止後移除它，而 `-i` 則會保持
   標準輸入開啟，以接收 MCP 訊息。最後一個引數是本機映像。

## 測試 Docker 化版本

在舊版的編輯器管理設定中，使用伺服器的
<strong>啟動</strong> 動作來啟動伺服器。在 Copilot 工作階段中，請改用已設定的命令。
接著要求計算機執行一項運算，並檢視工具結果。

## 疑難排解

如果伺服器無法啟動，請檢查專案路徑與所選的 .NET SDK。
若使用容器選項，請確認 Docker 正在執行，且本機映像
已成功建置。

## 確認你是否理解

為什麼 Docker 命令會使用 `-i`？它會保持標準輸入開啟，以接收 MCP
訊息。

## 摘要

本機計算機透過 stdio 提供算術與質數檢查工具。

## 下一步

繼續學習 [你的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
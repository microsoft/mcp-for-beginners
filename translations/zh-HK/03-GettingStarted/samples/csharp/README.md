# 基本計算機 MCP 服務

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C# SDK 2.4.1 為目標。

此服務透過 Model Context Protocol (（MCP）)提供基本計算機操作。這是為初學者了解 MCP 實作而設計的簡單範例。

如需更多資訊，請參閱 [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## 你將學到的內容

將主機連線至本機計算機，並檢視工具結果。

## 先決條件及自動化測試

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15)。從完整的存放庫複本開始，按照 [.NET 測試指引](../../tests/dotnet/README.md) 建置範例，並執行算術單元測試及嚴格的 `2026-07-28` stdio 冒煙測試。
請參閱 [第一個伺服器課程](../../01-first-server/README.md).

SDK 會處理探索、每個要求的中繼資料，以及結果封套。冒煙測試會呼叫每項工具，並確認除以零會傳回工具錯誤。

## 功能

此計算機服務提供以下功能：

1. <strong>基本算術運算</strong>:
   - 兩個數字相加
   - 用一個數字減去另一個數字
   - 兩個數字相乘
   - 用一個數字除以另一個數字 (並檢查是否除以零)

## 設定

如要開始新的 Copilot 工作階段，請按照 [VS Code 課程](../../04-vscode/README.md)
新增 **命令 (stdio)** 伺服器的指示。使用 `dotnet run --project` 再接上
你複本中的絕對路徑 `03-GettingStarted/samples/csharp/src/calculator.csproj`
。如果路徑包含空格，請用引號括住。

以下由編輯器管理的設定適用於已棄用的 Local
harness。其輸入提示無法轉送至 Copilot。重新使用前，請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
。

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

   - 系統會要求你輸入 GitHub 存放庫根目錄；你可以透過該命令取得此路徑， `git rev-parse --show-toplevel`.

## 使用服務

此服務透過 MCP 通訊協定提供以下 API 端點：

- `add(numberA, numberB)`：將兩個數字相加
- `subtract(numberA, numberB)`：用第一個數字減去第二個數字
- `multiply(numberA, numberB)`：將兩個數字相乘
- `divide(numberA, numberB)`：用第一個數字除以第二個數字 (並檢查是否除以零)
- `is_prime(number)`：檢查數字是否為質數

## 在 VS Code 中使用 Github Copilot Chat 進行測試

1. 嘗試使用 MCP 通訊協定向服務發出要求。例如，你可以詢問：
   - 「將 5 和 3 相加」
   - 「用 4 減去 10」
   - 「將 6 和 7 相乘」
   - 「8 除以 2」
   - 「37854 是質數嗎？」
2. 在 Copilot 中選取已設定的計算機伺服器工具。檢視
   工具呼叫詳細資料及結果，以確認工具已執行。


## 容器化版本

如果已安裝 .NET SDK 並備妥所有相依項目，上一個方案便非常適合。不過，如果你想分享此方案，或在不同環境中執行，可以使用容器化版本。

1. 啟動 Docker，並確認它正在執行。
1. 在終端機中，切換至該資料夾 `03-GettingStarted\samples\csharp\src` 
1. 如要為計算機服務建置本機 Docker 映像，請執行：
   ```bash
   docker build -t mcp-calculator .
   ``` 

發佈映像並非必要，而且需要有登錄檔及適當的存取權限。
本機範例不需要上載。

## 使用舊版設定執行 Docker 版本

以下 `servers` 及 `envFile` 範例由編輯器管理，並非
原生 Copilot 設定。如要開始新的 Copilot 工作階段，請改為新增命令
`docker run --rm -i mcp-calculator` 並使用 **MCP: Add Server** 。

1. 在 `.vscode/mcp.json` 檔案中，將伺服器設定替換為以下內容：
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
   此 `--rm` 旗標會在容器停止後移除容器，而 `-i` 會保持
   標準輸入開啟，以接收 MCP 訊息。最後一個引數是本機映像。

## 測試 Docker 版本

在舊版、由編輯器管理的設定中，使用伺服器的
<strong>啟動</strong> 動作啟動伺服器。在 Copilot 工作階段中，請改用已設定的命令。
然後要求計算機執行一項運算，並檢查工具結果。

## 疑難排解

如果伺服器無法啟動，請檢查專案路徑及所選的 .NET SDK。
如使用容器選項，請確認 Docker 正在執行，而且本機映像
已成功建置。

## 檢查你是否理解

Docker 命令為何使用 `-i`？這會保持標準輸入開啟，以接收 MCP
訊息。

## 摘要

本機計算機透過 stdio 提供算術及質數檢查工具。

## 下一步

繼續閱讀 [你的第一個用戶端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
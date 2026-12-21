# VS Code 設定範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在 VS Code 中為 Copilot 設定本機伺服器，接著比較舊版
由編輯器管理的設定格式。

## 您將學到什麼

新增 stdio 伺服器並檢查工具呼叫的結果。

## 先決條件

使用搭配 Copilot 的 VS Code，以及 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md)
在完整複製的存放庫中建置。

## 目前的 Copilot 設定

建置 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md).
在 Copilot 工作階段中，執行 **MCP: Add Server**, 選擇 **Command (stdio)**,
並輸入 `node` 後面接上建置完成的 `build/index.js`.
將它命名為 `hello-mcp` 並選擇 **Global** > **Copilot Global**. 請 Copilot
使用其 `add` 工具並檢查工具結果。請參閱 [課程](../README.md)
以取得完整步驟。

## 舊版設定範例

以下設定是已淘汰的舊版編輯器管理範例，適用於
Local harness。符合資格的項目可以轉送至 Copilot，但
.NET 範例中的 Local 專用輸入提示無法轉送。請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
再重複使用之前。

### 舊版編輯器管理的 mcp.json

以下是供您參考的檔案： [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)。將它複製到您在 VS Code 中開啟的工作區中的 `.vscode` 資料夾。

視需要變更伺服器項目，讓它指向您的伺服器，並包含執行伺服器的完整命令。請使用絕對路徑，或 `${workspaceFolder}`：相對路徑，例如 `build/index.js` 只有在您開啟的工作區就是伺服器所在資料夾時才有效。

前面提到的範例檔案中的伺服器項目如下所示。假設您將此存放庫開啟為工作區，並從 [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)啟動 TypeScript 伺服器，因此請先建置該伺服器：

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

您可能需要輸入 GitHub 存放庫根目錄，該路徑可以從命令取得， `git rev-parse --show-toplevel`.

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
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js 項目相當於執行 `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`。.NET 項目也可以搭配 `${workspaceFolder}` 取代 `${input:repository-root}` （當您將存放庫作為工作區開啟時）。

- 請變更此伺服器項目，使其符合伺服器檔案的位置，或依您選擇的執行階段和伺服器位置，設定啟動伺服器所需的內容。

## 使用舊版伺服器中的功能

- 按一下 `play` 圖示；新增 *mcp.json* 至 *.vscode* 資料夾後，

    請注意，工具圖示會變更，以顯示可用工具數量增加。工具圖示位於 GitHub Copilot 聊天欄位正上方。

## 在舊版介面中執行工具

- 在聊天視窗中輸入符合工具描述的提示。例如，若要觸發工具 `add` 輸入類似「add 3 to 20」的內容。

    您應該會看到聊天文字方塊上方顯示一個工具，提示您選取並執行該工具，如下圖所示：

    ![較早期的聊天介面要求核准執行 add 工具。](../../../../../translated_images/zh-TW/vscode-agent.d5a0e0b897331060.webp)

    選取該工具後應會產生數值結果「23」，前提是您的提示如前述範例。

## 疑難排解

如果 Copilot 無法啟動伺服器，請確認伺服器已建置，並確認
設定的絕對路徑指向 `build/index.js`.

## 檢查您是否理解

在編輯器管理範例中， `${workspaceFolder}` 是指什麼？它是
您在 VS Code 中開啟的資料夾，因此伺服器路徑必須相對於該
資料夾。原生 Copilot 設定使用不同的格式。

## 摘要

目前的 Copilot 設定與舊版編輯器管理設定使用不同的
伺服器註冊格式。

## 接下來

繼續閱讀 [stdio 傳輸](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
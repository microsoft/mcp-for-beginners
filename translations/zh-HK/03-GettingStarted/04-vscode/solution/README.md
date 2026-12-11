# VS Code 設定範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為 VS Code 中的 Copilot 設定本機伺服器，然後比較舊版
由編輯器管理的設定格式。

## 你將學到的內容

新增 stdio 伺服器，並查看工具呼叫的結果。

## 先決條件

使用配備 Copilot 的 VS Code，以及 [TypeScript first server](../../01-first-server/solution/typescript/README.md)
（在完整複製的儲存庫中建置）。

## 目前的 Copilot 設定

建置 [TypeScript first server](../../01-first-server/solution/typescript/README.md).
在 Copilot 工作階段中，執行 **MCP: Add Server**, 選擇 **Command (stdio)**,
並輸入 `node` 然後加上已建置的檔案的絕對路徑 `build/index.js`.
將其命名為 `hello-mcp` 並選擇 **Global** > **Copilot Global**. 要求 Copilot
使用其 `add` 工具，並查看工具結果。完整步驟請參閱 [課程](../README.md)
。

## 舊版設定範例

以下設定是較舊的編輯器管理範例，適用於已棄用的
Local harness。符合條件的項目可轉交給 Copilot，但
.NET 範例中僅限 Local 使用的輸入提示則不可以。請先參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
再重用這些設定。

### 舊版由編輯器管理的 mcp.json

以下是供你參考的檔案， [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)。請將它複製到你在 VS Code 中開啟的工作區內的 `.vscode` 資料夾。

按需要修改伺服器項目，讓它指向你的伺服器，包括用來執行伺服器的完整命令。請使用絕對路徑，或 `${workspaceFolder}`：例如相對路徑 `build/index.js` 只有在你開啟的工作區就是伺服器本身的資料夾時才會生效。

上文提及的範例檔案中的伺服器項目如下。這假設你已將此儲存庫開啟為工作區，並會從 [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)啟動 TypeScript 伺服器，因此請先建置該伺服器：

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

你可能需要輸入 GitHub 儲存庫根目錄；可以透過命令取得該路徑， `git rev-parse --show-toplevel`.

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

node.js 項目相當於執行 `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`。.NET 項目亦可使用 `${workspaceFolder}` 代替 `${input:repository-root}` （前提是你已將該儲存庫開啟為工作區）。

- 請按伺服器檔案的位置，或所選執行階段及伺服器位置所需的設定，修改此伺服器項目。

## 使用舊版伺服器的功能

- 按一下 `play` 圖示；新增 *mcp.json* 至 *.vscode* 資料夾後，

    留意工具圖示的變化，可用工具的數量會隨之增加。工具圖示位於 GitHub Copilot 聊天輸入欄的正上方。

## 在舊版介面中執行工具

- 在聊天視窗中輸入符合工具描述的提示。例如，要觸發工具 `add` 可輸入類似「add 3 to 20」的內容。

    你應該會看到聊天文字方塊上方顯示一個工具，提示你選取並執行該工具，如下圖所示：

    ![舊版聊天介面要求批准執行 add 工具。](../../../../../translated_images/zh-HK/vscode-agent.d5a0e0b897331060.webp)

    選取該工具後，應會顯示數值結果「23」，前提是你輸入的提示如上文所述。

## 疑難排解

如果 Copilot 無法啟動伺服器，請檢查伺服器是否已建置，以及
已設定的絕對路徑是否指向 `build/index.js`.

## 檢查你是否理解

在由編輯器管理的範例中， `${workspaceFolder}` 代表甚麼？它指的是
你在 VS Code 中開啟的資料夾，因此伺服器路徑必須相對於該
資料夾。Copilot 原生設定使用不同格式。

## 摘要

目前的 Copilot 設定與舊版由編輯器管理的設定使用不同
格式來登記伺服器。

## 接下來

繼續了解 [stdio 傳輸](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
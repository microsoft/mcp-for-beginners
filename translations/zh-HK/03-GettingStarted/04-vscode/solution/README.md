# VS Code 設定範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為 VS Code 中的 Copilot 設定本機伺服器，然後比較舊版
由編輯器管理的設定格式。

## 你將學到甚麼

新增 stdio 伺服器，並查看工具呼叫的結果。

## 先決條件

使用 VS Code 和 Copilot，以及 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md)
（在完整的儲存庫複本中建立）。

## 目前的 Copilot 設定

建立 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md).
在 Copilot 工作階段中，執行 **MCP: Add Server**, 選擇 **Command (stdio)**,
並輸入 `node` 然後附上已建置的 `build/index.js`.
將其命名為 `hello-mcp` 並選擇 **Global** > **Copilot Global**. 要求 Copilot
使用其 `add` 工具，並查看工具結果。完整步驟請參閱 [課程](../README.md)
。

## 舊版設定範例

以下設定是較舊的編輯器管理範例，適用於已棄用的
Local harness。符合資格的項目可以轉交給 Copilot，但 .NET 範例中
僅適用於 Local 的輸入提示則不可以。請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
再重用此設定。

### 舊版編輯器管理的 mcp.json

以下是供你參考的檔案， [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)。將它複製到你在 VS Code 中開啟的工作區 `.vscode` 資料夾。

按需要修改伺服器項目，指向你的伺服器，包括執行伺服器所需的完整命令。請使用絕對路徑，或 `${workspaceFolder}`：相對路徑，例如 `build/index.js` 只有在你開啟的工作區正是伺服器所在的資料夾時才可使用。

上文所述的範例檔案中，伺服器項目如下。此設定假設你已將這個儲存庫開啟為工作區，並會從 [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)啟動 TypeScript 伺服器，因此請先建置該伺服器：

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

你可能需要輸入 GitHub 儲存庫根目錄；可透過該命令取得， `git rev-parse --show-toplevel`.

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

node.js 項目對應於執行 `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`。.NET 項目亦可使用 `${workspaceFolder}` 代替 `${input:repository-root}` （前提是你已將該儲存庫開啟為工作區）。

- 請根據伺服器檔案的位置，或所選執行階段及伺服器位置所需的啟動方式，修改此伺服器項目。

## 使用舊版伺服器的功能

- 按一下 `play` 圖示；新增 *mcp.json* 至 *.vscode* 資料夾後，

    留意工具圖示的變化，可用工具數量會有所增加。工具圖示位於 GitHub Copilot 聊天欄位正上方。

## 在舊版介面中執行工具

- 在聊天視窗輸入符合工具描述的提示。例如，要觸發工具， `add` 可以輸入類似「將 3 加到 20」的內容。

    你應該會看到聊天文字方塊上方顯示一個工具，提示你選取並執行工具，如下圖所示：

    ![較早期的聊天介面要求批准執行 add 工具。](../../../../../translated_images/zh-HK/vscode-agent.d5a0e0b897331060.webp)

    選取工具後，如果你輸入的提示如上所述，應會得到「23」這個數值結果。

## 疑難排解

如果 Copilot 無法啟動伺服器，請確認伺服器已建置，而且
設定的絕對路徑指向 `build/index.js`.

## 檢查你的理解

在編輯器管理範例中， `${workspaceFolder}` 指的是甚麼？它是
你在 VS Code 中開啟的資料夾，因此伺服器路徑必須相對於該
資料夾。Copilot 原生設定使用不同的格式。

## 摘要

目前的 Copilot 設定和舊版編輯器管理設定，使用不同的
伺服器註冊格式。

## 下一步

繼續閱讀 [stdio 傳輸](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
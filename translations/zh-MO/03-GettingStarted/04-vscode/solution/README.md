# VS Code 設定範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為 Copilot in VS Code 設定本機伺服器，然後比較舊有的
由編輯器管理的設定格式。

## 你將學到的內容

新增 stdio 伺服器，並檢查工具呼叫的結果。

## 先決條件

使用搭配 Copilot 的 VS Code，以及在完整儲存庫複本中建立的 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md)
。

## 目前的 Copilot 設定

建置 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md).
在 Copilot 工作階段中，執行 **MCP: Add Server**, 選擇 **Command (stdio)**,
然後輸入 `node` 後接已建置的 `build/index.js`.
將其命名為 `hello-mcp` 並選擇 **Global** > **Copilot Global**. 要求 Copilot
使用其 `add` 工具，並檢查工具結果。請參閱 [課程](../README.md)
以了解完整步驟。

## 舊有設定範例

以下設定是舊式的編輯器管理範例，適用於已棄用的
Local harness。符合資格的項目可轉送至 Copilot，但
.NET 範例中的 Local 專用輸入提示則無法轉送。請參閱
[設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
再重用此設定。

### 舊式編輯器管理的 mcp.json

以下是供你參考的檔案， [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)。將它複製到你在 VS Code 中開啟的工作區內的 `.vscode` 資料夾。

按需要修改伺服器項目，讓它指向你的伺服器，包括執行伺服器的完整命令。請使用絕對路徑或 `${workspaceFolder}`：例如 `build/index.js` 這類相對路徑，只有在你開啟的工作區是伺服器本身的資料夾時才會生效。

在上文提及的範例檔案中，伺服器項目如下。假設你將此儲存庫開啟為工作區，並從 [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)啟動 TypeScript 伺服器，因此請先建置該伺服器：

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

你可能需要輸入 GitHub 儲存庫根目錄；可從命令取得該路徑， `git rev-parse --show-toplevel`.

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

node.js 項目相當於執行 `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`.NET 項目也可使用 `${workspaceFolder}` 代替 `${input:repository-root}` ，前提是你將該儲存庫開啟為工作區。

- 請按伺服器檔案的位置，或按所選執行階段及伺服器位置所需的啟動方式，修改此伺服器項目。

## 使用舊有伺服器的功能

- 按一下 `play` 圖示；新增 *mcp.json* 至 *.vscode* 資料夾後，

    留意工具圖示的可用工具數量會增加。工具圖示位於 GitHub Copilot 聊天輸入欄的正上方。

## 在舊有介面中執行工具

- 在聊天視窗輸入符合工具描述的提示。例如，要觸發工具 `add` 可輸入類似「將 3 加到 20」的內容。

    你應該會看到工具顯示在聊天文字方塊上方，提示你選擇並執行工具，如下圖所示：

    ![較早期的聊天介面要求批准執行 add 工具。](../../../../../translated_images/zh-MO/vscode-agent.d5a0e0b897331060.webp)

    如果你的提示如上所述，選擇該工具後應會得出數值結果「23」。

## 疑難排解

如果 Copilot 無法啟動伺服器，請檢查伺服器是否已建置，以及
所設定的絕對路徑是否指向 `build/index.js`.

## 檢查你的理解

在編輯器管理範例中， `${workspaceFolder}` 指的是甚麼？它是
你在 VS Code 中開啟的資料夾，因此伺服器路徑必須相對於該
資料夾。Copilot 原生設定使用不同的格式。

## 摘要

目前的 Copilot 設定與舊式的編輯器管理設定，在登錄伺服器時使用不同的
格式。

## 下一步

繼續了解 [stdio 傳輸](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
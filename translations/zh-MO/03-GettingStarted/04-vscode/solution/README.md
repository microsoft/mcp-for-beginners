# VS Code 設定範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為 Copilot 在 VS Code 中設定本機伺服器，然後比較舊版
由編輯器管理的設定格式。

## 你將學到的內容

新增 stdio 伺服器，並檢查工具呼叫的結果。

## 先決條件

使用 VS Code 搭配 Copilot，並完成完整儲存庫複本中的 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md)
。

## 目前的 Copilot 設定

建置 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md).
在 Copilot 工作階段中，執行 **MCP: Add Server**, 選擇 **Command (stdio)**,
並輸入 `node` ，然後輸入已建置項目的絕對路徑 `build/index.js`.
將其命名為 `hello-mcp` 並選擇 **Global** > **Copilot Global**. 請 Copilot
使用其 `add` 工具，並檢查工具結果。請參閱 [課程](../README.md)
以了解完整步驟。

## 舊版設定範例

以下設定是較舊的編輯器管理範例，適用於已棄用的
Local harness。符合資格的項目可以轉送至 Copilot，但
.NET 範例中僅適用於 Local 的輸入提示則無法轉送。請參閱
[設定參考資料](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
再重新使用。

### 舊版由編輯器管理的 mcp.json

以下是可供參考的檔案， [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)。將其複製到 `.vscode` 你在 VS Code 中開啟的工作區資料夾。

視需要變更伺服器項目，讓它指向你的伺服器，包括執行伺服器的完整命令。請使用絕對路徑，或 `${workspaceFolder}`：相對路徑，例如 `build/index.js` 只有在你開啟的工作區是伺服器本身的資料夾時才會生效。

上述範例檔案中的伺服器項目如下。假設你已將此儲存庫開啟為工作區，並從 [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)啟動 TypeScript 伺服器，因此請先建置該伺服器：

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

你可能需要輸入 GitHub 儲存庫根目錄；可從命令中取得該路徑， `git rev-parse --show-toplevel`.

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

node.js 項目相當於執行 `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`。.NET 項目也可以使用 `${workspaceFolder}` 代替 `${input:repository-root}` ，前提是你已將儲存庫開啟為工作區。

- 請變更此伺服器項目，使其符合伺服器檔案所在位置，或根據你選擇的執行環境及伺服器位置，調整為啟動伺服器所需的設定。

## 使用舊版伺服器的功能

- 按一下 `play` 圖示；新增 *mcp.json* 至 *.vscode* 資料夾後，

    請留意工具圖示上的工具數量會增加。工具圖示位於 GitHub Copilot 聊天輸入欄正上方。

## 在舊版介面中執行工具

- 在聊天視窗中輸入符合工具描述的提示。例如，要觸發工具 `add` 輸入類似「將 3 加到 20」的內容。

    你應該會看到聊天文字方塊上方顯示一個工具，提示你選取它來執行，畫面如下：

    ![舊版聊天介面要求核准執行 add 工具。](../../../../../translated_images/zh-MO/vscode-agent.d5a0e0b897331060.webp)

    如果你輸入的提示如上所述，選取該工具後應會得出「23」這個數值結果。

## 疑難排解

如果 Copilot 無法啟動伺服器，請確認伺服器已建置，並確認
設定的絕對路徑指向 `build/index.js`.

## 檢查你是否理解

在由編輯器管理的範例中， `${workspaceFolder}` 指的是甚麼？它是你在 VS Code 中開啟的
資料夾，因此伺服器路徑必須相對於該資料夾。Copilot 原生設定使用不同格式。
資料夾。原生 Copilot 設定使用不同格式。

## 摘要

目前的 Copilot 設定和舊版由編輯器管理的設定，使用不同的
格式來註冊伺服器。

## 下一步

繼續學習 [stdio 傳輸](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
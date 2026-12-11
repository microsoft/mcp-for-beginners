# 執行此範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你將學到的內容

啟動伺服器，並檢視其工具、資源和提示詞。

## 先決條件

你需要 [Node.js](https://nodejs.org/) 26.14.0 LTS，其中包含 `npm` 和 `npx`。請使用受支援的 LTS 版本。
此範例配合 [你的第一個伺服器](../../README.md)。它提供一個
加法工具、一個問候語資源，以及一個程式碼審查提示詞。請在此目錄中執行
以下指令。

## 概念

工具會執行操作，資源會提供資料，而提示詞則會提供可重用的訊息。
Stdio 會透過程序的標準
輸入和輸出傳輸 MCP 訊息。

## -1- 安裝相依項目

```bash
npm ci
```

## -2- 建置範例

```bash
npm run build
```

這會將 `src/index.ts` 編譯成 `build/index.js`.

## -3- 執行範例

```bash
npm start
```

伺服器使用 stdio 傳輸，因此不會輸出任何內容，並會在 stdin 等待用戶端。按 `Ctrl+C` 即可停止。

## -4- 測試範例

你不需要讓步驟 3 中的伺服器繼續執行：Inspector 會自行啟動伺服器副本。執行以下指令：

```bash
npm run inspector
```

這應會啟動一個網絡伺服器，並提供可供你測試此範例的視覺介面。

連線至伺服器後：

- 嘗試列出工具並執行 `add`，輸入引數 2 和 4，你應會在結果中看到 6。
- 前往資源和資源範本，然後選取 `greeting`，輸入名稱後，你應會看到包含所輸入名稱的問候語。
- 前往提示詞並選取 `review-code`，輸入一些程式碼後，你應會看到要求審查程式碼的提示詞。

### 以 CLI 模式測試

你執行的 Inspector 是一個 Node.js 應用程式。你也可以執行以下指令，以 CLI 模式啟動它：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

這會列出伺服器的工具。輸出內容包括一個 `add` 工具，其數值
`a` 和 `b` 輸入如下所示；亦可能會顯示其他中繼資料：

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

如要呼叫工具，請輸入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

傳回的文字包括 `3`，如下所示；亦可能會顯示
其他中繼資料：

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

如要讀取問候語資源，請輸入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

傳回的內容包括問候語，如下所示；亦可能會顯示其他
中繼資料：

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> 進一步了解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## 疑難排解

如果你的 npm registry 找不到 Inspector 2.18.0，請使用
[從原始碼建置的指示](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
來建置其 CLI。從原始碼建置的 CLI 與網頁介面是分開的。

## 檢查你的理解

Inspector 是否需要步驟 3 中的伺服器繼續執行？不需要。Inspector
會自行啟動伺服器。

## 摘要

此伺服器會透過 stdio 提供工具、資源範本和提示詞。

## 下一步

繼續學習 [你的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
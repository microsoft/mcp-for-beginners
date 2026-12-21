# 執行此範例

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你將學到的內容

啟動伺服器並檢視其工具、資源和提示詞。

## 先決條件

你需要 [Node.js](https://nodejs.org/) 26.14.0 LTS，其中包含 `npm` 和 `npx`。請使用受支援的 LTS 版本。
此範例搭配 [你的第一個伺服器](../../README.md)。其中提供一個
加法工具、問候資源和程式碼審查提示詞。請執行
以下指令，並在此目錄中執行。

## 概念

工具會執行動作，資源會提供資料，而提示詞則提供可重複使用的訊息。
Stdio 會透過程序的標準
輸入和輸出傳輸 MCP 訊息。

## -1- 安裝相依套件

```bash
npm ci
```

## -2- 建置範例

```bash
npm run build
```

這會編譯 `src/index.ts` 到 `build/index.js`.

## -3- 執行範例

```bash
npm start
```

伺服器使用 stdio 傳輸，因此不會輸出任何內容，而是等待用戶端從 stdin 傳送資料。按下 `Ctrl+C` 即可停止。

## -4- 測試範例

你不需要讓步驟 3 中的伺服器持續執行：Inspector 會啟動自己的伺服器副本。請執行以下指令：

```bash
npm run inspector
```

這應該會啟動一個網頁伺服器，並提供可供測試此範例的視覺化介面。

連線至伺服器後：

- 嘗試列出工具並執行 `add`，帶入參數 2 和 4，結果應會顯示 6。
- 前往資源和資源範本，然後選取 `greeting`，輸入名稱後，應會看到包含你所輸入名稱的問候訊息。
- 前往提示詞並選取 `review-code`，輸入一些程式碼後，應會看到要求審查程式碼的提示詞。

### 在 CLI 模式中測試

你執行的 Inspector 是一個 Node.js 應用程式。你也可以執行以下指令，以 CLI 模式啟動它：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

這會列出伺服器的工具。輸出內容會包含一個 `add` 工具，其輸入值為數值型的
`a` 和 `b` 輸入欄位，類似以下內容；也可能會顯示其他中繼資料：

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

若要呼叫工具，請輸入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

回傳的文字包含 `3`，類似以下內容；其他中繼資料
也可能會顯示：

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

若要讀取問候資源，請輸入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

回傳的內容包含問候訊息，類似以下內容；其他
中繼資料也可能會顯示：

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

如果你的 npm 登錄檔找不到 Inspector 2.18.0，請使用
[從原始碼建置的指示](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
來建置其 CLI。從原始碼建置的 CLI 與網頁 UI 是分開的。

## 確認你是否理解

Inspector 是否需要步驟 3 中的伺服器持續執行？不需要。Inspector
會啟動自己的伺服器。

## 摘要

此伺服器透過 stdio 公開一個工具、一個資源範本和一個提示詞。

## 接下來

繼續進行 [你的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 執行此範例

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 您將學到的內容

啟動伺服器並檢視其工具、資源和提示。

## 先決條件

您需要 [Node.js](https://nodejs.org/) 26.14.0 LTS，其中包含 `npm` 以及 `npx`。請使用受支援的 LTS 版本。
此範例搭配 [您的第一個伺服器](../../README.md)。它提供一個
加法工具、問候資源和程式碼審查提示。請執行
下方的命令。

## 概念

工具會執行動作，資源會提供資料，而提示會提供可
重複使用的訊息。Stdio 會透過程序的標準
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

伺服器使用 stdio 傳輸，因此不會輸出任何內容，並會在 stdin 等候用戶端。按下 `Ctrl+C` 即可停止。

## -4- 測試範例

您不必讓步驟 3 中的伺服器持續執行：Inspector 會啟動伺服器的另一個執行個體。請執行以下命令：

```bash
npm run inspector
```

這會啟動一個網頁伺服器，並提供可用來測試此範例的視覺化介面。

伺服器連線後：

- 嘗試列出工具並執行 `add`，使用 2 和 4 作為引數，您應該會在結果中看到 6。
- 前往資源和資源範本，然後選取 `greeting`，輸入名稱後，您應該會看到包含所輸入名稱的問候訊息。
- 前往提示並選取 `review-code`，輸入一些程式碼後，您應該會看到要求檢閱程式碼的提示。

### 在 CLI 模式中測試

您執行的 Inspector 是 Node.js 應用程式。您也可以執行以下命令，以 CLI 模式啟動它：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

這會列出伺服器的工具。輸出內容包含一個 `add` 工具，其數值
`a` 和 `b` 輸入如下；也可能會顯示其他中繼資料：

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

傳回的文字包含 `3`，類似如下；也可能會顯示其他中繼資料
：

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

傳回的內容包含問候訊息，類似如下；也可能會顯示其他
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
> 進一步瞭解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## 疑難排解

如果您的 npm 登錄檔找不到 Inspector 2.18.0，請使用
[從原始碼建置的說明](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
來建置其 CLI。從原始碼建置的 CLI 與網頁 UI 是分開的。

## 檢查您是否理解

Inspector 是否需要步驟 3 中的伺服器持續執行？不需要。Inspector
會自行啟動伺服器。

## 摘要

伺服器透過 stdio 提供工具、資源範本和提示。

## 下一步

繼續閱讀 [您的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
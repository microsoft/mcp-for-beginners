# 執行此範例

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你將學到的內容

啟動伺服器並檢視其工具、資源及提示。

## 先決條件

你需要 [Node.js](https://nodejs.org/) 26.14.0 LTS，其中包括 `npm` 及 `npx`。請使用受支援的 LTS 版本。
此範例配合 [你的第一個伺服器](../../README.md)。它提供一個
加法工具、問候資源及程式碼檢閱提示。請從此目錄執行以下命令
。

## 概念

工具會執行動作，資源會提供資料，而提示會提供
可重用的訊息。Stdio 會透過程序的標準
輸入及輸出傳輸 MCP 訊息。

## -1- 安裝依賴項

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

伺服器使用 stdio 傳輸，因此不會輸出任何內容，並會在 stdin 等待用戶端。按下 `Ctrl+C` 以停止它。

## -4- 測試範例

你不必讓第 3 步中的伺服器持續執行：Inspector 會自行啟動伺服器副本。請執行以下命令：

```bash
npm run inspector
```

這應會啟動一個網頁伺服器，提供可用來測試此範例的視覺化介面。

伺服器連線後：

- 試著列出工具並執行 `add`，引數為 2 和 4，結果應會顯示 6。
- 前往資源和資源範本，然後選取 `greeting`，輸入名稱後，你應會看到包含所提供名稱的問候語。
- 前往提示並選取 `review-code`，輸入一些程式碼後，你應會看到要求檢閱程式碼的提示。

### 在 CLI 模式下測試

你執行的 Inspector 是一個 Node.js 應用程式。你也可以執行以下命令，以 CLI 模式啟動它：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

這會列出伺服器的工具。輸出內容包括一個 `add` 工具，具有數值型的
`a` 及 `b` 輸入，內容如下；亦可能會顯示其他中繼資料：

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

傳回的文字包括 `3`，內容類似以下範例；亦可能會顯示其他中繼資料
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

傳回的內容會包含問候語，類似以下範例；亦可能會顯示其他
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
> 詳細了解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## 疑難排解

如果你的 npm registry 找不到 Inspector 2.18.0，請使用
[從原始碼建置的指示](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
以建置其 CLI。從原始碼建置的 CLI 與網頁介面分開。

## 檢查你是否理解

Inspector 是否需要第 3 步中的伺服器持續執行？不需要。Inspector
會自行啟動伺服器。

## 摘要

伺服器透過 stdio 提供工具、資源範本及提示。

## 下一步

繼續閱讀 [你的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
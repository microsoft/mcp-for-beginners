# 執行此範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個會啟動本機 MCP 伺服器並與其通訊的用戶端。

## 你將學到的內容

取得提示詞、讀取資源並呼叫工具。

## 先決條件

你需要 [Node.js](https://nodejs.org/) 26.14.0 LTS。請使用受支援的 LTS 版本。
此範例配合 [用戶端課程](../../README.md).
請在此目錄中執行以下指令。

## -1- 安裝依賴項

```bash
npm ci
```

## -2- 建置範例

```bash
npm run build
```

這會編譯伺服器 (`src/index.ts`) 和用戶端 (`src/client.ts`)
至 `build/`.

## -3- 執行用戶端

```sh
npm run client
```

用戶端會透過標準輸入和輸出啟動伺服器 (stdio)，因此你
不需要另外開啟伺服器終端機。它會取得一個提示詞 (可重複使用的訊息),
列出資源範本 (資源位址的模式)，讀取
`greeting://hello` 資源、呼叫 `add` 工具，然後結束。

你應該會看到類似以下的結果：

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

工具結果可能包含其他中繼資料。

## 疑難排解

如果用戶端找不到伺服器，請先執行 `npm ci` 以及 `npm run build` 目錄中。用戶端會啟動
本身。 `build/index.js` 本身。

## 檢查你是否理解

需要另外開啟伺服器終端機嗎？不需要。用戶端會啟動 stdio 伺服器。

## 摘要

用戶端會啟動伺服器、使用其提示詞、資源和工具，然後關閉伺服器。

## 下一步

繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
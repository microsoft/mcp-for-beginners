# 執行此範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行會啟動並與本機 MCP 伺服器通訊的用戶端。

## 您將學到什麼

取得提示、讀取資源並呼叫工具。

## 先決條件

您需要 [Node.js](https://nodejs.org/) 26.14.0 LTS。請使用受支援的 LTS 版本。
此範例搭配 [用戶端課程](../../README.md).
請在此目錄中執行下列指令。

## -1- 安裝相依項目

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

用戶端會透過標準輸入和輸出啟動伺服器 (標準輸入／輸出)，因此您
不需要另外開啟伺服器終端機。它會取得提示 (可重複使用的訊息),
列出資源範本 (資源位址的模式)，讀取
`greeting://hello` 資源、呼叫 `add` 工具，然後結束。

您應該會看到類似以下的結果：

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

如果用戶端找不到伺服器，請先在 `npm ci` 和 `npm run build` 此
目錄中執行。用戶端會啟動 `build/index.js` 自身。

## 確認您是否理解

需要另外開啟伺服器終端機嗎？不需要。用戶端會啟動標準輸入／輸出伺服器。

## 摘要

用戶端會啟動伺服器、使用其提示、資源和工具，然後關閉伺服器。

## 接下來

繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# TypeScript stdio 伺服器

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個透過標準輸入與輸出通訊的本機 MCP 伺服器。
主機會將伺服器啟動為子處理程序，並透過這些串流交換結構化的 JSON-RPC
要求與回應。

## 您將學到什麼

使用 stdio 傳輸探索及呼叫工具。

## 先決條件

使用 Node.js 26.14.0 LTS 和模組化 SDK 2.4.0。
此範例搭配 [stdio 課程](../../README.md).

## 設定並執行

在此目錄中執行：

```sh
npm ci
npm run build
npm run inspector
```

在 Inspector 中選取現代協定時代。若只要使用 CLI 檢查：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

工具清單包含 `add`, `multiply`, `get_greeting`，以及 `get_server_info`.
例如， `add` 設為 `a` 設為 `2` 並 `b` 設為 `3` 會傳回
`2 + 3 = 5`.

如果您的套件登錄檔找不到 Inspector 2.18.0，請使用
[從原始碼建置的說明](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
作為僅使用 CLI 的替代方案。

呼叫 `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`，而且 `get_server_info()`.
`serveStdio(createServer)` 會處理探索和現代要求封裝
(每個要求隨附的資訊)。SDK 會加入線路 `resultType`
和快取欄位，用來描述回應的完整性與重用方式；呼叫端不會
初始化 MCP 工作階段。啟動診斷訊息會送至 stderr，而不會送至 stdout。

`npm start` 會等待 JSON-RPC 輸入，不會開啟 HTTP 連接埠。主機
通常會自行啟動此程序。請使用支援 `2026-07-28`
探索功能的主機，並固定使用該版本，而不要假設 SDK 的預設版本。

## 疑難排解

如果 Inspector 無法啟動伺服器，請確認 `npm ci` 和 `npm run build`
已在此目錄中完成，再重試。

## 檢查您是否理解

是否會 `npm start` 開啟 HTTP 連接埠？不會。伺服器會等待 stdio 訊息。

## 摘要

MCP 主機會將伺服器啟動為子處理程序，並透過 stdio 交換訊息。

## 接下來

繼續閱讀 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# TypeScript stdio 伺服器

本課程針對 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個透過標準輸入和輸出通訊的本機 MCP 伺服器。
主機會將伺服器作為子程序啟動，並透過這些資料流交換結構化的 JSON-RPC
要求和回應。

## 你將學到

使用 stdio 傳輸方式探索及呼叫工具。

## 先決條件

使用 Node.js 26.14.0 LTS 和模組化 SDK 2.4.0。
此範例配合 [stdio 課程](../../README.md).

## 設定及執行

在此目錄中執行：

```sh
npm ci
npm run build
npm run inspector
```

在 Inspector 中選取現代協定世代。若只想使用 CLI 檢查：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

工具清單包括 `add`, `multiply`, `get_greeting`，以及 `get_server_info`.
例如， `add` 並以 `a` 設為 `2` 並 `b` 設為 `3` 會傳回
`2 + 3 = 5`.

如果你的套件登錄找不到 Inspector 2.18.0，請使用
[從原始碼建置的指示](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
作為只使用 CLI 的替代方法。

呼叫 `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`，以及 `get_server_info()`.
`serveStdio(createServer)` 會處理探索及現代要求封套
(每個要求附帶的資訊)。SDK 會加入傳輸層 `resultType`
和快取欄位，以描述回應的完整程度及重用情況；呼叫端不會
初始化 MCP 工作階段。啟動診斷資訊會輸出至 stderr，而非 stdout。

`npm start` 會等待 JSON-RPC 輸入，而且不會開啟 HTTP 連接埠。主機
通常會自行啟動此程序。請使用支援 `2026-07-28`
探索功能的主機，並固定使用該版本，而不要假設 SDK 的預設版本。

## 疑難排解

如果 Inspector 無法啟動伺服器，請確認 `npm ci` 及 `npm run build`
已在此目錄中完成，然後再試一次。

## 測試你是否理解

會否 `npm start` 開啟 HTTP 連接埠？不會。伺服器會等待 stdio 訊息。

## 摘要

MCP 主機會將伺服器作為子程序啟動，並透過 stdio 交換訊息。

## 下一步

繼續學習 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
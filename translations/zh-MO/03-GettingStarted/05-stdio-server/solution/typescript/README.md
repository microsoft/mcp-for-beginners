# TypeScript stdio 伺服器

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個透過標準輸入及標準輸出通訊的本機 MCP 伺服器。
主機會以子程序方式啟動伺服器，並透過這些串流交換結構化的 JSON-RPC
請求及回應。

## 你將學到的內容

透過 stdio 傳輸探索及呼叫工具。

## 先決條件

使用 Node.js 26.14.0 LTS 及模組化 SDK 2.4.0。
此範例配合 [stdio 課程](../../README.md).

## 設定及執行

在此目錄中執行：

```sh
npm ci
npm run build
npm run inspector
```

在 Inspector 中選取現代協定時代。若只需使用 CLI 檢查：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

工具清單會包含 `add`, `multiply`, `get_greeting`，以及 `get_server_info`.
例如， `add` 設為 `a` ，並將 `2` 設為 `b` 時會傳回 `3` 。
`2 + 3 = 5`.

如果套件登錄庫找不到 Inspector 2.18.0，請使用
[從原始碼建置的指示](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
作為僅限 CLI 的替代方案。

呼叫 `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`及 `get_server_info()`.
`serveStdio(createServer)` 負責探索功能及現代請求封套
(隨每個請求附帶的資訊)。SDK 會加入 wire `resultType`
及快取欄位，用以描述回應是否完整及可否重用；呼叫端毋須
初始化 MCP 工作階段。啟動診斷訊息會寫入 stderr，絕不會寫入 stdout。

`npm start` 會等待 JSON-RPC 輸入，不會開啟 HTTP 埠。主機
通常會自行啟動此程序。請使用支援 `2026-07-28`
探索功能的主機，並固定使用該版本，而不要假設 SDK 的預設版本符合需要。

## 疑難排解

如果 Inspector 無法啟動伺服器，請檢查 `npm ci` 及 `npm run build`
已在此目錄中完成，然後再試一次。

## 檢查你是否理解

會否 `npm start` 開啟 HTTP 埠？不會。伺服器會等待 stdio 訊息。

## 摘要

MCP 主機會以子程序方式啟動伺服器，並透過 stdio 交換訊息。

## 接下來

繼續學習 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
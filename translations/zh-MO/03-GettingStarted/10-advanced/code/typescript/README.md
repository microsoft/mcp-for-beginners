# 低階工具處理函式

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為目標。

## 你將學到

列出工具，並在呼叫處理函式前驗證其參數。

## 先決條件

請使用 Node.js 26.14.0 LTS 和模組化 SDK 2.4.0。本範例會保留一個有型別的
工具登錄表，並為 `tools/list`
和 `tools/call` 至 `McpServer.server`安裝低階字串方法處理函式。Zod 會在
回呼函式執行前驗證參數；SDK 則會加入新式的請求和回應封套。
請先閱讀 [進階伺服器課程](../../README.md) 。

## 安裝、建置及執行

在此目錄中執行：

```sh
npm ci
npm run build
npm start
```

伺服器會將啟動診斷訊息寫入標準錯誤，並等待從標準輸入接收 JSON-RPC 請求。
標準輸出沒有內容並不代表失敗。請按 **Ctrl+C**.

## 測試

```sh
npm test
```

測試會建置範例、檢查算術回呼函式和 JSON 結構描述，
並透過固定使用官方 SDK 用戶端的版本呼叫這兩個工具，版本為 `2026-07-28`.

使用 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

清單包含 `add` 及 `subtract`，兩者均要求數值型的 `a` 及 `b`.
。呼叫會傳回文字結果，其中包含回呼函式的答案 `3`.
。工具結果亦會包含所提供的參數；試用範例時，請使用非敏感
值。

使用 `--tool-name add2` 嘗試呼叫未知工具，或使用 `--tool-arg a=1 c=2`
省略必填的 `b`。Inspector 可能會在分派前拒絕未知名稱；
直接呼叫則會傳回伺服器的 `isError: true` 結果。無效的
參數會傳回含有 Zod 診斷資訊的工具錯誤，而不會傳回成功的
算術結果。

請參閱 [共用通訊協定測試套件](../../../tests/javascript/README.md) ，以進行
原始線路檢查，以及在工具登錄表中
找不到固定版本時使用官方來源 Inspector 作為後備方案。

## 疑難排解

如果指令找不到已建置的檔案或套件，請在重試前於此目錄執行 `npm ci` 及
`npm run build` 。

## 檢查你是否理解

呼叫端省略必填參數時會怎樣？驗證器會回報
工具錯誤，而不會傳回算術結果。

## 摘要

登錄表會描述工具，並在分派前驗證其參數。

## 接下來

返回 [進階伺服器課程](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
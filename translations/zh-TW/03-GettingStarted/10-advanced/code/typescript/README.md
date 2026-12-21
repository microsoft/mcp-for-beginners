# 低階工具處理常式

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機伺服器，並使用具型別的工具註冊表和低階請求處理常式。

## 你將學到什麼

列出工具，並在呼叫處理常式前驗證其引數。

## 先備條件

使用 Node.js 26.14.0 LTS 和模組化 SDK 2.4.0。此範例會保留具型別的
工具註冊表，並為以下字串方法安裝低階處理常式： `tools/list`
和 `tools/call` 透過 `McpServer.server`。Zod 會在
回呼執行前驗證引數；SDK 則會加入新版請求與回應封裝。
請先參閱 [進階伺服器課程](../../README.md) 。

## 安裝、建置與執行

在此目錄中執行：

```sh
npm ci
npm run build
npm start
```

伺服器會將啟動診斷資訊寫入 stderr，並等待 stdin 上的 JSON-RPC 請求。
stdout 沒有輸出並不代表失敗。使用 **Ctrl+C**.

## 測試

```sh
npm test
```

測試會建置範例、檢查算術回呼與 JSON 結構描述，
並透過官方 SDK 用戶端呼叫這兩個工具；該用戶端固定使用 `2026-07-28`.

使用 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

清單包含 `add` 和 `subtract`，兩者都需要數值型的 `a` 和 `b`.
呼叫會傳回一個文字結果，其中包含回呼的答案 `3`.
工具結果也會包含提供的引數；試用範例時請使用非敏感
值。

使用 `--tool-name add2` 來試用未知工具，或使用 `--tool-arg a=1 c=2`
來省略必要的 `b`。Inspector 可能會在分派前拒絕未知名稱；
直接呼叫則會抵達伺服器的 `isError: true` 結果。無效的
引數會傳回包含 Zod 診斷資訊的工具錯誤，而非成功的
算術結果。

請參閱 [共用通訊協定測試套件](../../../tests/javascript/README.md) ，了解
原始線路檢查，以及當註冊表中沒有固定使用的版本時，如何改用 Inspector 官方來源。
。

## 疑難排解

如果指令找不到已建置的檔案或套件，請在重試前於此目錄中執行 `npm ci` 和
`npm run build` 。

## 確認你是否理解

呼叫端省略必要引數時會發生什麼事？驗證器會回報
工具錯誤，而不是傳回算術結果。

## 摘要

註冊表會描述工具，並在分派前驗證其引數。

## 接下來

返回 [進階伺服器課程](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
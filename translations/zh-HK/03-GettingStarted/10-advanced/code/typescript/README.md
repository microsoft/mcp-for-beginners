# 低階工具處理常式

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機伺服器，使用具型別的工具註冊表和低階請求處理常式。

## 你將學到

列出工具，並在呼叫處理常式前驗證其引數。

## 先決條件

使用 Node.js 26.14.0 LTS 和 modular SDK 2.4.0。此範例會保留一個具型別的
工具註冊表，並安裝低階字串方法處理常式，以處理 `tools/list`
和 `tools/call` 至 `McpServer.server`。Zod 會在
回呼執行前驗證引數；SDK 會加入新式的請求和回應封套。
請先參閱 [進階伺服器課程](../../README.md) 。

## 安裝、建置及執行

在此目錄中執行：

```sh
npm ci
npm run build
npm start
```

伺服器會將啟動診斷訊息寫入 stderr，並等待 stdin 上的 JSON-RPC 請求。stdout 沒有輸出並不代表失敗。使用
停止伺服器。 **Ctrl+C**.

## 測試

```sh
npm test
```

測試會建置範例、檢查算術回呼和 JSON 結構描述，
並透過釘選至指定版本的官方 SDK 用戶端呼叫兩個工具 `2026-07-28`.

使用 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

清單包含 `add` 和 `subtract`，兩者均需要數值 `a` 和 `b`.
呼叫會傳回包含回呼答案的文字結果 `3`.
工具結果亦會包含提供的引數；試用此範例時，請使用非敏感
值。

使用 `--tool-name add2` 試用未知工具，或使用 `--tool-arg a=1 c=2`
省略必填 `b`。Inspector 可以在派送前拒絕未知名稱；
直接呼叫則會到達伺服器的 `isError: true` 無效的
引數會傳回附有 Zod 診斷訊息的工具錯誤，而非成功的
算術結果。

如需 [共用通訊協定測試套件](../../../tests/javascript/README.md) ，請參閱
原始線路檢查，以及當註冊表中沒有釘選版本時，以官方來源的 Inspector 作為後備方案。
（空）

## 疑難排解

如果命令找不到已建置的檔案或套件，請先在此目錄中執行 `npm ci` ，然後
`npm run build` 再重試。

## 檢查你是否理解

呼叫方省略必填引數時會發生甚麼事？驗證器會回報
工具錯誤，而非傳回算術結果。

## 摘要

註冊表會描述工具，並在派送前驗證其引數。

## 下一步

返回 [進階伺服器課程](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 低階工具處理程序

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機伺服器，使用具型別的工具註冊表和低階請求處理程序。

## 你將學到

列出工具，並在呼叫處理程序之前驗證其引數。

## 先決條件

使用 Node.js 26.14.0 LTS 和模組化 SDK 2.4.0。此範例會保留具型別的
工具註冊表，並為字串方法安裝低階處理程序，支援 `tools/list`
及 `tools/call` 至 `McpServer.server`。Zod 會在
回呼執行之前驗證引數；SDK 會加入現代化的請求和回應封套。
請先閱讀 [進階伺服器課程](../../README.md) 。

## 安裝、建置及執行

在此目錄中執行：

```sh
npm ci
npm run build
npm start
```

伺服器會將啟動診斷資訊寫入 stderr，並等待透過
stdin 接收 JSON-RPC。stdout 沒有輸出並不代表失敗。使用 **Ctrl+C**.

## 測試

```sh
npm test
```

測試會建置範例、檢查算術回呼和 JSON 結構描述，
並透過固定使用 `2026-07-28`.

使用 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

清單包含 `add` 和 `subtract`，每個工具都要求數值 `a` 及 `b`.
。呼叫會傳回包含回呼答案的文字結果。 `3`.
工具結果亦會包含提供的引數；試用範例時請使用非敏感
值。

使用 `--tool-name add2` 試用未知工具，或 `--tool-arg a=1 c=2`
來省略必需的 `b`。Inspector 可能會在分派之前拒絕未知名稱；
直接呼叫則會取得伺服器的 `isError: true` 結果。無效的
引數會傳回附有 Zod 診斷資訊的工具錯誤，而非成功的
算術結果。

請參閱 [共用協定測試套件](../../../tests/javascript/README.md) ，以進行
原始線路檢查；若註冊表不包含指定版本，亦可使用以官方來源為基礎的 Inspector 後備方案。
。

## 疑難排解

如果指令找不到已建置的檔案或套件，請在重試之前於此目錄中執行 `npm ci` 及
`npm run build` 。

## 檢查你是否理解

呼叫者省略必需引數時會發生甚麼事？驗證器會回報
工具錯誤，而不會傳回算術結果。

## 摘要

註冊表會描述工具，並在分派之前驗證其引數。

## 下一步

返回 [進階伺服器課程](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
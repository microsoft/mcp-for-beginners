# 剪刀、石頭、布應用程式作業

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是一個 stdio 入門範例，不是一組可複製到其他專案的檔案。

## 你將學到

擴充 MCP App 中工具結果的呈現方式。

## 先備條件

請先閱讀 [MCP Apps 課程](../../README.md) 並使用 Node.js 26.14.0 LTS
以及完整的儲存庫複本。

## 建置及執行

在此目錄中：

```sh
cd my-app
npm ci
npm run build
```

從 `my-app`，設定一個支援 MCP Apps 的現代主機以啟動伺服器
使用 `node --import tsx main.ts`，或使用 Inspector 啟動伺服器並呼叫它：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

結果會回報勝、負或和局；伺服器會隨機選擇。
主機或 Inspector 會透過標準輸入和輸出啟動伺服器
(stdio)，因此不要為該連線另外啟動一個 `npm start` 伺服器。

## 擴充應用程式

此 `play-rps` 工具會連結至隨附的 `ui://get-time/mcp-app.html` 資源。
在 `src/mcp-app.ts`中擴充結果的呈現方式，然後重新建置。使用
[完整的 HTTP 範例](../../code/typescript/README.md) 連接至
隨附的瀏覽器主機，而不要設定桌面 stdio 主機。

## 疑難排解

如果 UI 資源無法載入，請從 `my-app` 重新建置以產生其 HTML。
如果 Inspector 無法從你的登錄檔安裝，請參閱
[從原始碼建置的替代方法](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## 檢查你是否理解

這個 stdio 入門範例有包含瀏覽器主機嗎？沒有。請使用連結的 HTTP
範例及其主機進行瀏覽器測試。

## 摘要

主機會呈現連結至 `play-rps` 工具的應用程式資源。

## 下一步

將你的變更與 [完整的 HTTP 範例比較。](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
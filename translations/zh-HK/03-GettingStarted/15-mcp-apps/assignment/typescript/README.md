# 剪刀石頭布 App 作業

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是 stdio 起始範本，並非可複製到其他專案的檔案集。

## 你會學到甚麼

擴充 MCP App 中工具結果的呈現方式。

## 先決條件

請先完成 [MCP Apps 課程](../../README.md) 並使用 Node.js 26.14.0 LTS
以及完整的儲存庫複本。

## 建置及執行

在此目錄中：

```sh
cd my-app
npm ci
npm run build
```

在 `my-app`，設定支援 MCP Apps 的新式主機來啟動伺服器
使用 `node --import tsx main.ts`，或使用 Inspector 啟動伺服器並呼叫它：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

結果會顯示勝出、落敗或平手；伺服器會隨機選擇。
主機或 Inspector 會透過標準輸入和輸出啟動伺服器
(stdio)，因此不要另外執行 `npm start` 來建立該連線。

## 擴充 App

此 `play-rps` 工具連結至隨附的 `ui://get-time/mcp-app.html` 資源。
在 `src/mcp-app.ts`中擴充結果的呈現方式，然後重新建置。使用
[完整的 HTTP 範例](../../code/typescript/README.md) 來連接
隨附的瀏覽器主機，而不是設定桌面 stdio 主機。

## 疑難排解

如果無法載入 UI 資源，請從 `my-app` 重新建置，以產生其 HTML。
如果 Inspector 無法從你的登錄檔安裝，請參閱
[從原始碼建置的替代方法](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## 檢查你是否理解

此 stdio 起始範本有包含瀏覽器主機嗎？沒有。請使用連結的 HTTP
範例及其主機進行瀏覽器測試。

## 摘要

主機會顯示連結至 `play-rps` 工具的 App 資源。

## 下一步

將你的變更與 [完整的 HTTP 範例](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
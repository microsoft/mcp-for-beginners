# 剪刀、石頭、布 App 作業

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是 stdio 入門範例，不是一組可複製到其他專案的檔案。

## 你將學到什麼

擴充 MCP App 中工具結果的呈現方式。

## 先備條件

請先閱讀 [MCP Apps 課程](../../README.md) 並使用 Node.js 26.14.0 LTS
以及完整的儲存庫複本。

## 建置與執行

從此目錄執行：

```sh
cd my-app
npm ci
npm run build
```

從 `my-app`，設定支援 MCP Apps 的現代主機來啟動伺服器
使用 `node --import tsx main.ts`，或使用 Inspector 啟動並呼叫它：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

結果會顯示勝利、落敗或平手；伺服器會隨機選擇。
主機或 Inspector 會透過標準輸入與輸出啟動伺服器
(stdio)，因此不要為該連線另外啟動 `npm start` 。

## 擴充 App

這個 `play-rps` 工具會連結至隨附的 `ui://get-time/mcp-app.html` 資源。
在 `src/mcp-app.ts`中擴充結果的呈現方式，然後重新建置。使用
[完整的 HTTP 範例](../../code/typescript/README.md) 來連接
隨附的瀏覽器主機，而不是設定桌面 stdio 主機。

## 疑難排解

如果 UI 資源無法載入，請從 `my-app` 重新建置，以產生其 HTML。
如果 Inspector 無法從你的登錄檔安裝，請參閱
[從原始碼建置的替代方案](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## 確認你是否理解

這個 stdio 入門範例包含瀏覽器主機嗎？不包含。請使用連結的 HTTP
範例及其主機進行瀏覽器測試。

## 摘要

主機會呈現連結至 `play-rps` 工具的 App 資源。

## 接下來

將你的變更與 [完整的 HTTP 範例進行比較](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
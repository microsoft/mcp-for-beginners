# 範例：基本主機

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

一個本機參考主機，可連線至目前的 MCP 伺服器，並呈現
工具 UI，並將其置於不同來源的 iframe 沙箱中。它不是適用於任意不受信任應用程式的正式環境
安全邊界。

這個基本主機也可用於在本機開發期間測試 MCP Apps。

## 你將學到什麼

將主機連線至本機應用程式伺服器，並檢視它如何呈現工具 UI。

## 先決條件

使用 Node.js 26.14.0 LTS 和瀏覽器。請從完整的儲存庫複本開始，並
檢視 [MCP Apps 課程](../../../README.md).

## 重要檔案

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) －React 主機
  ，用於工具選取、參數設定和 iframe 管理。
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) －外層
  iframe Proxy，負責驗證及雙向訊息轉送。
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) －伺服器連線、
  工具呼叫和 AppBridge 設定。

## 開始使用

執行 `npm test` 以 Vitest 4 執行主題回歸檢查，並
`npm run build` 對兩個主機頁面進行型別檢查和打包。
首先建置並啟動 [應用程式伺服器](../../../code/typescript/README.md).
接著，在此目錄中啟動主機：

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

根據預設，主機會連線至 `http://127.0.0.1:3001/mcp` ，並使用固定版本的
`2026-07-28` 探索功能，不使用 SSE 或舊版備援。主機的連接埠
8080 和 8081 必須可用。伺服器只會繫結至 `127.0.0.1` ，並拒絕
未列出的 Hosts 和 Origins。請使用 JSON 陣列設定不同的 MCP 端點，並將其
放在 `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

在瀏覽器中選取伺服器和 `get-time` 工具，接著選取 **呼叫
工具**. 檢查傳回的時間戳記和呈現的介面；時間戳記
會有所不同。

## 架構

此範例使用雙 iframe 沙箱模式來隔離 UI：

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**為什麼要使用兩個 iframe？?**

- 外層 iframe 在不同來源上執行 (連接埠 8081)，以避免直接
  存取主機。
- 內層 iframe 會透過 `srcdoc` 接收 HTML，並受到沙箱
  屬性的限制。
- 訊息會經由外層 iframe 傳遞，由它驗證並轉送。

來源分隔和沙箱限制可降低應用程式存取主機 DOM 的能力。
在信任外部應用程式內容之前，請檢視訊息驗證、CSP、允許的資源網域、授權
和部署設定。

## 疑難排解

如果主機無法連線，請確認應用程式伺服器正在
`http://127.0.0.1:3001/mcp` 執行，且連接埠 8080 和 8081 可用。
如果介面沒有出現，請檢查工具結果，並重新建置應用程式
伺服器的 UI。

## 確認你是否理解

iframe 限制能取代對應用程式安全控制措施的檢視嗎？不能。
也請檢視訊息驗證、權限和部署設定。

## 摘要

主機會連線至 MCP 伺服器，並呈現其連結的應用程式資源。

## 接下來

返回 [MCP Apps 課程](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 範例：基本主機

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

一個本機參考主機，可連線至目前的 MCP 伺服器並透過
獨立來源的 iframe 沙箱呈現工具介面。它並非適用於任意不受信任應用程式的正式環境
安全邊界。

此基本主機亦可用於本機開發期間測試 MCP Apps。

## 你將學到

將主機連線至本機應用程式伺服器，並查看它如何呈現工具介面。

## 先決條件

使用 Node.js 26.14.0 LTS 和瀏覽器。從完整的儲存庫複本開始，並
參閱 [MCP Apps 課程](../../../README.md).

## 重要檔案

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React 主機
  ，用於選擇工具、設定參數及管理 iframe。
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - 外層
  iframe 代理，負責驗證及雙向轉送訊息。
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - 伺服器連線、
  工具呼叫及 AppBridge 設定。

## 開始使用

執行 `npm test` 以使用 Vitest 4 進行主題迴歸檢查，並
`npm run build` 以對兩個主機頁面進行型別檢查及打包。
首先建置並啟動 [應用程式伺服器](../../../code/typescript/README.md).
然後在此目錄中啟動主機：

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

預設情況下，主機會連線至 `http://127.0.0.1:3001/mcp` 並使用固定的
`2026-07-28` 探索方式，不使用 SSE 或舊版後備機制。兩個主機連接埠
8080 和 8081 必須可用。伺服器只會繫結至 `127.0.0.1` 並拒絕
未列出的 Hosts 和 Origins。使用 JSON
陣列，在 `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

在瀏覽器中選取伺服器和 `get-time` 工具，然後選取 **呼叫
工具**. 檢查傳回的時間戳記和呈現的介面；時間戳記會
有所不同。

## 架構

此範例採用雙 iframe 沙箱模式來隔離介面：

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**為何使用兩個 iframe？?**

- 外層 iframe 在獨立來源上執行 (連接埠 8081)，從而防止直接
  存取主機。
- 內層 iframe 會透過 `srcdoc` 接收 HTML，並受沙箱
  屬性限制。
- 訊息會經由外層 iframe 傳遞，該 iframe 會驗證並轉送訊息。

來源隔離和沙箱限制可減少對主機 DOM 的存取。
在信任外部應用程式內容之前，請檢查訊息驗證、CSP、允許的資源網域、授權
及部署設定。

## 疑難排解

如果主機無法連線，請檢查應用程式伺服器是否正在
`http://127.0.0.1:3001/mcp` 執行，並確認連接埠 8080 和 8081 可用。
如果介面沒有顯示，請檢查工具結果，並重新建置應用程式
伺服器的介面。

## 檢查你是否理解

iframe 限制能否取代對應用程式安全控制的檢查？不能。
亦須檢查訊息驗證、權限及部署設定。

## 摘要

主機會連線至 MCP 伺服器，並呈現其連結的應用程式資源。

## 下一步

返回 [MCP Apps 課程](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
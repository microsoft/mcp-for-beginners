# 執行 MCP App 範例

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機 MCP 伺服器，為相容的
主機提供互動式應用程式介面。

## 學習內容

啟動伺服器、連線至主機，並檢視工具結果及其介面。

## 先決條件

完成 [MCP Apps 課程](../../README.md)、使用 Node.js 26.14.0 LTS，並
從完整的儲存庫複本開始。您需要安裝 Copilot 的 VS Code，或使用
隨附的基本主機和瀏覽器。

## 安裝

1. 前往 *my-app* 資料夾
1. 執行 `npm ci` 以安裝鎖定版本的前端和後端相依性。

啟動伺服器前，先建置後端宣告和前端 UI：

```sh
npm run build
```

建置會對後端執行型別檢查，並將 UI 套件寫入 `dist/mcp-app.html`.
產生的輸出不會提交至版本控制。執行 `npm test` 以重新建置，並在沒有 UI 功能主機的情況下測試
伺服器。

## 執行後端

`npm start` 會執行兩個程序：Vite 會在應用程式 UI 變更時重新建置 (`mcp-app.html`)
而 `tsx` 則會執行伺服器 (`main.ts`)。此指令碼也適用於
Windows。

此應用程式包含兩個部分：後端和主機。

呼叫以下指令來啟動後端：

```sh
npm start
```

這會在 `http://127.0.0.1:3001/mcp`啟動後端。它會公開 `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`，以及應用程式
名為 `ping` (的工具（不是已移除的通訊協定 ping 方法）)。除了 `ping`
之外，其餘項目都會 (`ui://...`) 連結至主機所呈現的 UI 資源。

此範例僅限迴路介面，並允許瀏覽器來源 `http://127.0.0.1:8080`
和 `http://localhost:8080`。不要公開轉送連接埠。遠端
部署需要明確設定受信任的 Host/Origin，使用 HTTPS，以及
驗證；部署不在本機練習範圍內。

## 選項 1：在 Visual Studio Code 中測試應用程式

後端執行時，選取 **Copilot** 作為 VS Code 工作階段目標。
執行 **MCP: Add Server**, 選擇 **HTTP**, 並輸入
`http://127.0.0.1:3001/mcp`。為伺服器命名，選擇 **Global** >
**Copilot Global**, 並檢視任何信任提示。

要求 Copilot 使用伺服器的 `get-faq` 工具並檢查工具結果。
支援 MCP Apps 的主機可以呈現相關介面，如同這個
較早的 VS Code 範例：

![常見問題介面，顯示保固回覆和查詢欄位。](../../../../../../translated_images/zh-TW/vscode-ui.f2771dcfce25ca0f.webp)

## 選項 2：使用主機測試應用程式

本課程包含一份基本主機的複本，取自
<https://github.com/modelcontextprotocol/ext-apps> 位於
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
它會自行安裝並建置，因此您不需要複製上游
儲存庫。該儲存庫還包含更多主機，您可以試用其他主機。

讓上一步的後端繼續執行，然後在另一個終端機中：

1. 前往 *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. 安裝相依性：

    ```sh
    npm ci
    ```

1. 建置並啟動主機：

    ```sh
    npm start
    ```

    這會在 `http://localhost:8080` (提供主機服務，並在連接埠
    8081)提供其沙箱服務。在瀏覽器中開啟；它會連線至位於
    `http://127.0.0.1:3001/mcp`的後端。主機會顯示伺服器和工具選擇器：

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/zh-TW/mcp-app.50dd20a779bea32f.webp)

隨附的主機固定使用 `2026-07-28` ，且不會改用舊版 SSE
傳輸。請使用 Node.js 26.14.0 LTS，以及支援此
通訊協定修訂版的 MCP Apps 主機。

## 測試應用程式

請依照以下方式試用應用程式：

- 選取 <strong>呼叫工具</strong> 按鈕，並選取 `get-time` 。傳回的
  時間戳記會有所不同：

    ![工具結果顯示時間戳記，以及介面的載入指示器。](../../../../../../translated_images/zh-TW/tool-result.cfec4814ce8e0146.webp)

繼續之前，請檢查工具結果和呈現的介面。

## 疑難排解

如果主機無法連線，請確認後端仍在
`http://127.0.0.1:3001/mcp`執行。如果介面未顯示，請確認
您的主機支援 MCP Apps，並檢查工具結果。

## 確認理解程度

本機應用程式範例是否提供正式環境驗證？否。它會繫結至
迴路介面，遠端部署前還需要額外的控制措施。

## 摘要

MCP Apps 主機可以呈現與工具相關聯的 UI 資源。

## 下一步

查看 [基本主機](../../ext-apps/examples/basic-host/README.md) 以瞭解
它如何呈現應用程式介面。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
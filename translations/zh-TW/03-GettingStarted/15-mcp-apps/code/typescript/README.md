# 執行 MCP App 範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行提供互動式應用程式介面的本機 MCP 伺服器，供相容的
主機使用。

## 你將學到的內容

啟動伺服器、連線至主機，並檢視工具結果及其介面。

## 必要條件

完成 [MCP Apps 課程](../../README.md)，使用 Node.js 26.14.0 LTS，並
從完整的儲存庫複本開始。你需要安裝 Copilot 的 VS Code，或使用內附的
基本主機與瀏覽器。

## 安裝

1. 切換至 *my-app* 資料夾
1. 執行 `npm ci` 以安裝鎖定版本的前端和後端相依套件。

啟動伺服器前，先建置後端宣告與前端 UI：

```sh
npm run build
```

建置程序會對後端進行型別檢查，並將 UI 套件寫入 `dist/mcp-app.html`.
產生的輸出不會提交至版本控制。執行 `npm test` 即可重新建置，並在沒有支援 UI 的主機上測試
伺服器。

## 執行後端

`npm start` 會執行兩個程序：Vite 會在應用程式 UI 有變更時重新建置 (`mcp-app.html`)
，而 `tsx` 則會執行伺服器 (`main.ts`)。此指令碼也適用於
Windows。

這個應用程式分為兩個部分：後端與主機端。

呼叫以下指令以啟動後端：

```sh
npm start
```

這會在 `http://127.0.0.1:3001/mcp`上啟動後端。它會公開 `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`，以及應用程式
工具，名稱為 `ping` (不是已移除的通訊協定 ping 方法)。 `ping`
會連結至 UI 資源 (`ui://...`) ，由主機呈現。

此範例僅限迴送位址，並允許瀏覽器來源 `http://127.0.0.1:8080`
以及 `http://localhost:8080`。遠端
部署需要明確設定受信任的 Host/Origin 設定、HTTPS，以及
驗證；部署不在本次本機練習的範圍內。

## 選項 1：在 Visual Studio Code 中測試應用程式

後端執行時，請選取 **Copilot** 作為 VS Code 工作階段目標。
執行 **MCP: Add Server**, 選擇 **HTTP**, 並輸入
`http://127.0.0.1:3001/mcp`。為伺服器命名，選擇 <strong>全域</strong> >
**Copilot 全域**, 並檢視任何信任提示。

請 Copilot 使用伺服器的 `get-faq` 工具，並檢視工具結果。
支援 MCP Apps 的主機可以呈現相關聯的介面，例如這個
較早的 VS Code 範例：

![FAQ 介面顯示保固回覆和查詢欄位。](../../../../../../translated_images/zh-TW/vscode-ui.f2771dcfce25ca0f.webp)

## 選項 2：使用主機測試應用程式

本課程包含一份基本主機的複本，取自
<https://github.com/modelcontextprotocol/ext-apps> 中的
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
它可獨立安裝與建置，因此不需要複製上游
儲存庫。該儲存庫還包含其他主機，可供你試用。

讓前一個步驟中的後端保持執行，接著在另一個終端機中：

1. 切換至 *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. 安裝相依套件：

    ```sh
    npm ci
    ```

1. 建置並啟動主機：

    ```sh
    npm start
    ```

    主機會在 `http://localhost:8080` (提供服務，其沙箱則在連接埠
    8081)。在瀏覽器中開啟它；它會連線至位於
    `http://127.0.0.1:3001/mcp`的後端。主機會顯示伺服器和工具選取器：

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/zh-TW/mcp-app.50dd20a779bea32f.webp)

內附的主機會固定使用 `2026-07-28` ，且不會在失敗時改用舊版 SSE 傳輸
。請使用 Node.js 26.14.0 LTS，以及支援此
通訊協定修訂版的 MCP Apps 主機。

## 試用應用程式

請依照以下方式試用應用程式：

- 選取 <strong>呼叫工具</strong> 按鈕，並選取 `get-time` 。傳回的
  時間戳記會有所不同：

    ![工具結果顯示時間戳記，以及介面的載入指示器。](../../../../../../translated_images/zh-TW/tool-result.cfec4814ce8e0146.webp)

繼續之前，請檢查工具結果和呈現的介面。

## 疑難排解

如果主機無法連線，請確認後端仍在
`http://127.0.0.1:3001/mcp`執行。如果介面沒有出現，請確認
你的主機支援 MCP Apps，並檢視工具結果。

## 確認你是否理解

本機應用程式範例是否提供正式環境驗證？否。它會繫結至
迴送位址，遠端部署前還需要額外的安全控管。

## 摘要

MCP Apps 主機可以呈現與工具相關聯的 UI 資源。

## 接下來

請檢視 [基本主機](../../ext-apps/examples/basic-host/README.md) 以了解
它如何呈現應用程式介面。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
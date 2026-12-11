# 執行 MCP App 範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機 MCP 伺服器，為相容的
主機提供互動式應用程式介面。

## 學習內容

啟動伺服器、連接主機，並檢視工具結果及其介面。

## 先決條件

完成 [MCP Apps 課程](../../README.md)，使用 Node.js 26.14.0 LTS，並
從完整的儲存庫複本開始。你需要安裝 Copilot 的 VS Code，或使用
隨附的基本主機及瀏覽器。

## 安裝

1. 前往 *my-app* 資料夾
1. 執行 `npm ci` 以安裝鎖定版本的前端及後端相依項目。

啟動伺服器前，先建置後端宣告及前端 UI：

```sh
npm run build
```

建置程序會對後端進行型別檢查，並將 UI 套件寫入 `dist/mcp-app.html`.
產生的輸出不會提交至儲存庫。執行 `npm test` 以重新建置，並在沒有支援 UI 的主機上測試
伺服器。

## 執行後端

`npm start` 會執行兩個程序：Vite 會在應用程式 UI 有變更時重新建置 (`mcp-app.html`)
而 `tsx` 會執行伺服器 (`main.ts`)。此指令碼亦適用於
Windows。

此應用程式分為兩部分：後端部分及主機部分。

呼叫以下指令以啟動後端：

```sh
npm start
```

這會在 `http://127.0.0.1:3001/mcp`啟動後端。它會公開 `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`，以及應用程式
名為 `ping` (的工具（不是已移除的協定 ping 方法）)。除了 `ping`
以外，全部都會連結至 UI 資源 (`ui://...`) ，由主機呈現。

此範例僅限迴路位址使用，並允許以下瀏覽器來源 `http://127.0.0.1:8080`
及 `http://localhost:8080`。不要將已轉送的連接埠公開至公眾網絡。遠端
部署需要明確設定受信任的 Host/Origin 設定、HTTPS 及
驗證；部署不屬於本機練習的範圍。

## 選項 1：在 Visual Studio Code 中測試應用程式

後端執行期間，選取 **Copilot** 作為 VS Code 工作階段目標。
執行 **MCP: Add Server**, 選擇 **HTTP**, 並輸入
`http://127.0.0.1:3001/mcp`。為伺服器命名，選擇 **Global** >
**Copilot Global**, 並檢視任何信任提示。

要求 Copilot 使用伺服器的 `get-faq` 工具，並檢視工具結果。
支援 MCP Apps 的主機可以呈現相關介面，如這個
較早的 VS Code 範例所示：

![FAQ 介面，顯示保用期回覆及查詢欄位。](../../../../../../translated_images/zh-MO/vscode-ui.f2771dcfce25ca0f.webp)

## 選項 2：使用主機測試應用程式

本課程附有基本主機的複本，取自
<https://github.com/modelcontextprotocol/ext-apps> 中的
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
此複本可自行安裝及建置，因此你無須複製上游
儲存庫。該儲存庫包含更多主機，你可以按需要試用。

讓上一步的後端繼續執行，然後在另一個終端機中：

1. 前往 *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. 安裝相依項目：

    ```sh
    npm ci
    ```

1. 建置並啟動主機：

    ```sh
    npm start
    ```

    這會在 `http://localhost:8080` (提供主機，並在連接埠
    8081)提供其沙箱。在瀏覽器中開啟；它會連接至位於
    `http://127.0.0.1:3001/mcp`的後端。主機會顯示伺服器及工具選擇器：

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/zh-MO/mcp-app.50dd20a779bea32f.webp)

隨附的主機會固定使用 `2026-07-28` ，而且不會改用舊版 SSE 傳輸方式重試。
請使用 Node.js 26.14.0 LTS，以及支援此
協定修訂版本的 MCP Apps 主機。

## 試用應用程式

請按以下方式試用應用程式：

- 選取 **Call Tool** 按鈕，並在 `get-time` 已選取的情況下操作。傳回的
  時間戳記會有所不同：

    ![工具結果顯示時間戳記，以及介面的載入指示器。](../../../../../../translated_images/zh-MO/tool-result.cfec4814ce8e0146.webp)

繼續之前，請檢查工具結果及呈現的介面。

## 疑難排解

如果主機無法連接，請確認後端仍在
`http://127.0.0.1:3001/mcp`執行。如果介面沒有顯示，請確認
你的主機支援 MCP Apps，並檢查工具結果。

## 檢查你是否理解

本機應用程式範例是否提供正式環境驗證？否。它會繫結至
迴路位址，並且在遠端部署前需要額外的控制措施。

## 摘要

MCP Apps 主機可以呈現與工具相關聯的 UI 資源。

## 下一步

檢視 [basic host](../../ext-apps/examples/basic-host/README.md) 以了解
它如何呈現應用程式介面。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
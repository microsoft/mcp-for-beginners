# 執行 MCP App 範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行本機 MCP 伺服器，為相容的
主機提供互動式 App 介面。

## 你會學到甚麼

啟動伺服器、連接主機，並查看工具結果及其介面。

## 先決條件

完成 [MCP Apps lesson](../../README.md)，使用 Node.js 26.14.0 LTS，並
由完整的儲存庫複本開始。你需要安裝 Copilot 的 VS Code，或使用
隨附的基本主機和瀏覽器。

## 安裝

1. 前往 *my-app* 資料夾
1. 執行 `npm ci` 以安裝已鎖定版本的前端和後端相依項目。

啟動伺服器前，先建置後端宣告和前端 UI：

```sh
npm run build
```

建置會對後端執行型別檢查，並將 UI 套件寫入 `dist/mcp-app.html`.
產生的輸出不會提交至儲存庫。執行 `npm test` 以重新建置並在沒有支援 UI 的主機下測試
伺服器。

## 執行後端

`npm start` 會執行兩個程序：Vite 會在 App UI 有變更時重新建置 (`mcp-app.html`)
而 `tsx` 則會執行伺服器 (`main.ts`)。此指令碼亦適用於
Windows。

此 App 由兩個部分組成：後端部分和主機部分。

透過以下指令啟動後端：

```sh
npm start
```

這會在 `http://127.0.0.1:3001/mcp`啟動後端。它會提供 `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`，以及名為
的應用程式工具 `ping` (並非已移除的通訊協定 ping 方法)。除了 `ping`
之外，其他工具都會連結至 UI 資源 (`ui://...`) ，由主機轉譯。

此範例僅限 loopback 連線，並允許以下瀏覽器來源 `http://127.0.0.1:8080`
和 `http://localhost:8080`。不要將轉送的連接埠公開。遠端
部署需要明確設定受信任的 Host/Origin 設定、HTTPS，以及
驗證；本機練習不包括部署。

## 選項 1：在 Visual Studio Code 中測試 App

後端執行期間，選取 **Copilot** 作為 VS Code 工作階段目標。
執行 **MCP: Add Server**, 選擇 **HTTP**, 並輸入
`http://127.0.0.1:3001/mcp`。為伺服器命名，選擇 **Global** >
**Copilot Global**, 並查看任何信任提示。

要求 Copilot 使用伺服器的 `get-faq` 工具，並查看工具結果。
支援 MCP Apps 的主機可以轉譯相關介面，如同這個
較早的 VS Code 範例：

![FAQ 介面顯示保養回覆和查詢欄位。](../../../../../../translated_images/zh-HK/vscode-ui.f2771dcfce25ca0f.webp)

## 選項 2：使用主機測試 App

本課程包含一份基本主機的複本，取自
<https://github.com/modelcontextprotocol/ext-apps> 中的
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
此複本會自行安裝和建置，因此你不需要複製上游
儲存庫。該儲存庫包含更多主機，你可以試用其他主機。

讓上一個步驟中的後端繼續執行，然後在另一個終端機中：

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
    8081)提供其沙盒。請在瀏覽器中開啟；它會連接至位於
    `http://127.0.0.1:3001/mcp`的後端。主機會顯示伺服器和工具選擇器：

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/zh-HK/mcp-app.50dd20a779bea32f.webp)

隨附的主機固定使用 `2026-07-28` ，不會重試使用舊版 SSE
傳輸方式。請使用 Node.js 26.14.0 LTS，以及支援此通訊協定修訂版本的 MCP Apps 主機。
。

## 試用 App

請按以下方式試用 App：

- 選取 **Call Tool** 按鈕，並確保已選取 `get-time` 。傳回的
  時間戳記會有所不同：

    ![工具結果顯示時間戳記，以及介面的載入指示器。](../../../../../../translated_images/zh-HK/tool-result.cfec4814ce8e0146.webp)

繼續之前，請檢查工具結果和已轉譯的介面。

## 疑難排解

如果主機無法連線，請檢查後端是否仍在
`http://127.0.0.1:3001/mcp`執行。如果介面沒有顯示，請確認
你的主機支援 MCP Apps，並查看工具結果。

## 檢查你的理解

本機 App 範例有提供正式環境驗證嗎？沒有。它只會繫結至
loopback，遠端部署前需要額外的控制措施。

## 摘要

MCP Apps 主機可以轉譯與工具相關聯的 UI 資源。

## 下一步

查看 [basic host](../../ext-apps/examples/basic-host/README.md) 以了解
它如何轉譯 App 介面。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
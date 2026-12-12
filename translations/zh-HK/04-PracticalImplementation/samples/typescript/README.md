# TypeScript 實作伺服器

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`，以及 Zod
`4.6.7`。這是以下其中一個選項：
[實作課程](../../README.md)，預計需時 60–120
分鐘（不包括設定及下載時間）。請先具備 TypeScript 和 MCP 工具的基本知識。
你會建置並執行伺服器、試用其具型別的工具和資源，並
識別哪些回應是模擬的。
SDK 是用來建置伺服器的程式庫。資源範本會定義
包含可變部分的位址，而驗證則會檢查工具引數的類型。
監察事件是程式發出的訊息，用來記錄發生了甚麼事。

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) 示範具型別的工具註冊、驗證、
監察事件，以及 `test://{query}` 資源範本。其 `demo-model`
完成結果和搜尋結果均為模擬結果；無需提供服務供應商憑證。
完成選項並不構成真正的串流或模型
生成實作。

## 安裝、建置及執行

在這個目錄中執行：

```powershell
npm ci
npm run build
npm start
```

伺服器會透過標準輸入/標準輸出 (stdio)。它會使用
`serveStdio` 啟動目前的通訊協定，並拒絕較舊的連線
啟動方式。記錄會輸出至標準錯誤 (stderr)，而非承載通訊協定訊息的標準輸出 (stdout),
。
按 Ctrl+C 停止伺服器。如要在不使用 Inspector 的情況下試用，請先停止伺服器，再執行下方的共用測試；測試會啟動自己的伺服器。
，測試會啟動自己的伺服器。

## 測試兩個 Node 實作

共用測試套件位於
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
也請安裝其用戶端相依項目：

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

探索功能讓用戶端得知伺服器支援哪些功能。四項檢查會啟動
兩個伺服器，並涵蓋探索、工具和資源操作、無效模型，
以及不支援的版本。它們亦會檢查
結果和快取中繼資料：快取中繼資料說明結果是否可以
儲存及重用。
預期會有四項測試通過，而且沒有失敗項目。如缺少相依項目，請檢查
是否已 `npm ci` 在兩個目錄中成功執行。如缺少建置結果，請在此目錄中
`npm run build` 重新執行。

## 檢視編譯後的伺服器

請先按照 [Inspector CLI 設定](../../README.md#inspector-cli-setup) 的指示：

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

此範例沒有 HTTP 監聽器或 OAuth 實作。OAuth 是一種
授予服務存取權的架構。請勿將這個子程序傳輸方式
暴露為未經驗證的遠端服務。

## 檢查並繼續

找出具型別的 `completion` 註冊程式碼，位置在 [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
在不連接模型的情況下，它會傳回甚麼？

伺服器會使用具型別的工具註冊，並驗證輸入。其完成結果
和資源結果均為模擬結果；不會連接任何服務供應商。返回
[課程練習](../../README.md#exercise) 或試試
[分頁](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# TypeScript 實作伺服器

本課程適用於 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`以及 Zod
`4.6.7`。這是「
[實作示範課程](../../README.md)」，預計需時 60–120
分鐘（不包括設定及下載）。需具備 TypeScript 基礎知識及 MCP 工具知識。
你會建置並執行伺服器、測試其具型別的工具和資源，並
辨識哪些回應是模擬資料。
SDK 是用來建置伺服器的程式庫。資源範本會定義
帶有可變部分的位址，而驗證會檢查工具引數的類型。
監察事件是程式發出的訊息，用來記錄發生的事情。

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) 會示範具型別的工具註冊、驗證、
監察事件，以及 `test://{query}` 資源範本。其 `demo-model`
補全及搜尋結果均為模擬資料；不需要服務提供者憑證。
補全選項並不代表真正的串流或模型
生成實作。

## 安裝、建置及執行

在此目錄中：

```powershell
npm ci
npm run build
npm start
```

伺服器會等待用戶端透過標準輸入/輸出 (stdio)。它會使用
`serveStdio` 啟動目前的協定並拒絕較舊的連線
啟動。記錄會寫到標準錯誤 (stderr)，而非標準輸出 (stdout),
（標準輸出用來傳送協定訊息）。
按 Ctrl+C 停止。若要在不使用 Inspector 的情況下測試，請先停止伺服器，然後執行
以下共用測試；測試會啟動自己的伺服器。

## 測試兩種 Node 實作

共用測試套件位於
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
亦請安裝其用戶端相依套件：

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

探索功能讓用戶端了解伺服器支援哪些功能。以下四項檢查會啟動
兩部伺服器，並涵蓋探索、工具和資源操作、無效模型，
以及不支援的版本。它們亦會檢查
結果及快取中繼資料：快取中繼資料說明結果是否可以
儲存及重用。
預期會有四項測試通過且沒有失敗。如缺少相依套件，請檢查
是否 `npm ci` 已在兩個目錄中成功執行。
`npm run build` 請在此目錄中重新執行。

## 檢視編譯後的伺服器

請先按照 [Inspector CLI 設定](../../README.md#inspector-cli-setup) 操作：

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

此範例沒有 HTTP 監聽器或 OAuth 實作。OAuth 是一種
用於授權存取服務的架構。切勿將此子程序傳輸方式
暴露為未經驗證的遠端服務。

## 檢查並繼續

找出具型別的 `completion` 註冊，位於 [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
不聯絡模型時，它會傳回甚麼？

伺服器會使用具型別的工具註冊並驗證輸入。其補全
及資源結果均為模擬資料；不會聯絡任何服務提供者。返回
[課程練習](../../README.md#exercise) 或試試
[分頁](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
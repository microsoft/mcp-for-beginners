# TypeScript 實作伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`和 Zod
`4.6.7`。這是
[實作課程](../../README.md)中的一種選擇，估計需 60–120
分鐘（不含設定與下載時間）。請具備 TypeScript 和 MCP 工具的基本知識。
你將建置並執行伺服器、測試其具型別的工具與資源，並
辨別哪些回應是模擬的。
SDK 是用來建置伺服器的程式庫。資源範本會定義
含有變動部分的位址，而驗證則會檢查工具引數的型別。
監控事件是程式用來記錄發生事項而發出的訊息。

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) 示範具型別的工具註冊、驗證、
監控事件，以及 `test://{query}` 資源範本。其 `demo-model`
完成與搜尋結果皆為模擬內容；不需要
提供者憑證。完成選項不代表已實作真正的串流或模型
生成。

## 安裝、建置並執行

在此目錄中執行：

```powershell
npm ci
npm run build
npm start
```

伺服器會透過標準輸入/輸出 (stdio)等待用戶端連線。它會使用
`serveStdio` 來啟動目前的通訊協定，並拒絕較舊的連線
開啟方式。記錄會寫入標準錯誤 (stderr)，而非標準輸出 (stdout),
，因為標準輸出承載通訊協定訊息。
按 Ctrl+C 停止伺服器。若要不使用 Inspector 進行測試，請先停止伺服器，再執行
下方的共用測試；測試會自行啟動伺服器。

## 測試兩種 Node 實作

共用測試套件位於
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
也請安裝其用戶端相依套件：

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

探索功能讓用戶端得知伺服器支援哪些功能。這四項檢查會啟動
兩個伺服器，並涵蓋探索、工具與資源操作、無效模型，
以及不支援的版本。檢查也會查看
結果和快取中繼資料：快取中繼資料會說明結果是否可以
儲存並重複使用。
預期四項測試皆通過，且沒有失敗。如果缺少相依套件，請確認
在兩個目錄中 `npm ci` 都已成功完成。如果缺少建置產物，請在此目錄中
`npm run build` 重新執行。

## 檢視編譯後的伺服器

請先依照 [Inspector CLI 設定](../../README.md#inspector-cli-setup) 完成設定：

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

此範例沒有 HTTP 監聽器，也未實作 OAuth。OAuth 是一種
授權使用者存取服務的架構。請勿將這個子程序傳輸方式
暴露為未經驗證的遠端服務。

## 檢查並繼續

找出具型別的 `completion` 註冊程式碼，它位於 [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
它在未聯絡模型的情況下會回傳什麼？

伺服器使用具型別的工具註冊並驗證輸入。其完成
與資源結果皆為模擬內容；不會聯絡任何提供者。請返回
[課程練習](../../README.md#exercise) 或試試
[分頁](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# JavaScript 伺服器實作實戰

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Node.js `26.14.0`, `@modelcontextprotocol/server` 及測試用戶端 `2.4.0`,
及 Zod `4.6.7`。這是以下其中一個選項：
[實作教學](../../README.md)，預計需時 60–120
分鐘（不包括設定及下載時間）。你應具備 JavaScript 和 MCP 工具的基本知識。
你會執行伺服器、測試工具和資源，並了解哪些
回應是模擬的。
SDK 是用來建置伺服器的程式庫。資源範本會定義
包含變數部分的地址；結構描述驗證會檢查工具引數
是否符合預期格式。監察事件是程式發出的訊息，用來
記錄發生的事情。

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) 示範補全工具、範本化
`search://{query}` 資源、結構描述驗證及本機監察事件。
模型識別碼為 `demo-model`：回應、token 數量及延遲均為
模擬結果。程式不會連接任何 AI 或搜尋服務供應商，而且這並非串流
生成範例。Token 是模型使用的文字片段；本範例中的
token 數量是模擬值，並非模型用量的實際測量結果。

## 安裝及執行

在此目錄中執行：

```powershell
npm ci
npm start
```

標準輸入/標準輸出 (stdio)。請勿在其中輸入
Shell 指令。記錄會輸出至標準錯誤輸出 (stderr)；標準輸出
(stdout) 則專供 MCP 訊息使用。
按 Ctrl+C 停止伺服器。如要在不使用 Inspector 的情況下測試，請停止伺服器，
然後執行下方的共用測試套件；該套件會啟動自己的伺服器。

此實作使用 SDK 的 `registerTool` 及 `registerResource`
方法。 `serveStdio` 會使用目前的協定啟動通訊，並
拒絕較舊的連線初始化方式。僅列出支援的版本，並不足以
決定訊息的傳送方式。

## 執行共用協定測試

此測試套件會同時啟動此伺服器和 TypeScript 建置版本：

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

用戶端可透過探索了解伺服器支援的功能。四項測試會
實際測試探索、補全工具、無效的模型
輸入、資源範本及讀取、一致的工具清單、請求及
快取中繼資料、不支援的版本，以及是否不存在舊式握手。快取
中繼資料會說明結果是否可以儲存及重用。
測試使用真正的官方 SDK 和原始 stdio 訊息，而非模擬協定。
預期會有四項測試通過且沒有失敗項目。若 `npm ci` 失敗，請檢查 Node.js 的
版本及套件登錄站連線。如果測試套件找不到
TypeScript 建置版本，請重新執行安裝及建置步驟，然後再執行 `npm test`.

## 檢查伺服器

先按照 [Inspector CLI 設定](../../README.md#inspector-cli-setup) 進行。
在此目錄中執行：

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

否則，直接執行的 Inspector 指令會預設使用舊版協定。
此範例沒有遠端監聽器或 OAuth 實作。OAuth 是一種
授權存取服務的架構；在此，信任邊界是
啟動伺服器的本機程序。

## 檢查及繼續

找出 `completion` 在 [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js)中的註冊項目。它會
在不聯絡模型的情況下傳回甚麼？

伺服器會驗證工具輸入，並提供資源範本；其補全和
搜尋回應都是模擬的。返回
[課程練習](../../README.md#exercise) 或試試
[分頁](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# JavaScript 實用伺服器

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 `26.14.0`, `@modelcontextprotocol/server` 及 `2.4.0`,
及 `4.6.7`。這是以下
[實作課程](../../README.md)，預計需時 60–120
分鐘（不包括設定及下載）。請具備 JavaScript 和 MCP 工具的基本知識。
並辨識
哪些回應是模擬的。
資源範本會定義包含變數部分的位址；結構描述驗證會檢查工具引數
是否符合預期格式。監察事件是程式發出的訊息，用以記錄發生的事情。
監察事件是程式發出的訊息，用以記錄發生的事情。
監察事件是程式發出的訊息，用以記錄發生的事情。

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) 展示一個自動補全工具、一個範本化的
`search://{query}` 資源、結構描述驗證及本機監察事件。
模型識別碼為 `demo-model`：回應、Token 數量和延遲均為
模擬內容。程式不會連接任何 AI 或搜尋服務供應商，而且這並非串流
生成範例。Token 是模型使用的文字片段；此範例中的
Token 數量是模擬數字，並非模型用量的實際測量結果。

## 安裝及執行

在此目錄中執行：

```powershell
npm ci
npm start
```

伺服器會透過標準輸入/輸出 (（stdio）)。請勿在其中輸入
Shell 命令。記錄會輸出至標準錯誤 (（stderr）)；標準輸出
(（stdout）) 則保留作傳送 MCP 訊息之用。
按 Ctrl+C 停止伺服器。如不使用 Inspector 進行測試，請先停止伺服器，
然後執行下方的共用測試套件；套件會自行啟動伺服器。

此實作使用 SDK 的 `registerTool` 及 `registerResource`
方法。 `serveStdio` 會使用目前協定開始通訊，並
拒絕較舊的連線開啟方式。單靠支援版本清單，並不能決定訊息的傳送方式。
單靠支援版本清單，並不能決定訊息的傳送方式。

## 執行共用協定測試

測試套件會啟動此伺服器及已建置的 TypeScript 版本：

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

探索功能讓用戶端得知伺服器支援甚麼。四項測試會
實際測試探索功能、自動補全工具、無效的模型
輸入、資源範本及讀取、一致的工具清單、請求及
快取中繼資料、不支援的版本，以及舊式握手不存在的情況。快取
中繼資料說明結果是否可儲存及重用。
測試使用真正的官方 SDK 和原始 stdio 訊息，而非模擬協定。
預期四項測試均會通過，且沒有失敗項目。若 `npm ci` 失敗，請檢查 Node 的
版本及套件登錄檔連線。若測試套件找不到
TypeScript 建置，請先重做安裝及建置步驟，再執行 `npm test`.

## 檢視伺服器

先按照 [Inspector CLI 設定](../../README.md#inspector-cli-setup) 的指示。
在此目錄中執行：

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

否則，臨時執行的 Inspector 命令會預設使用舊版協定。
此範例沒有遠端監聽程式，也沒有 OAuth 實作。OAuth 是一種
用於授予服務存取權的框架；在此，信任邊界是
啟動伺服器的本機程序。

## 檢查並繼續

找出 `completion` 在 [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js)。它會
在未聯絡模型的情況下傳回甚麼？

伺服器會驗證工具輸入並提供資源範本；其
自動補全及搜尋回應均為模擬內容。返回
[課程練習](../../README.md#exercise) 或試試
[分頁](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
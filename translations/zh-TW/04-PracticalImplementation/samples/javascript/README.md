# JavaScript 實作伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Node.js `26.14.0`, `@modelcontextprotocol/server` 和測試用戶端 `2.4.0`,
與 Zod `4.6.7`。這是「
[實作導向課程](../../README.md)，預估需 60–120
分鐘（不含設定與下載）。請具備 JavaScript 和 MCP 工具的基本知識。
你將執行伺服器、測試工具和資源，並辨別哪些
回應是模擬的。
SDK 是用來建置伺服器的程式庫。資源範本會定義
含有變數部分的位址；結構描述驗證會檢查工具引數
是否符合預期格式。監控事件是程式發出的訊息，用來
記錄發生的情況。

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) 示範補全工具、範本化的
`search://{query}` 資源、結構描述驗證和本機監控事件。
模型識別碼為 `demo-model`：回應、Token 數量和延遲都是
模擬的。不會連線至任何 AI 或搜尋服務供應商，而且這不是串流
生成範例。Token 是模型使用的文字片段；此範例中的
Token 數量是模擬值，並非模型用量的測量結果。

## 安裝並執行

在此目錄中：

```powershell
npm ci
npm start
```

伺服器會透過標準輸入/輸出 (（stdio）)。請勿在其中輸入
shell 命令。記錄會寫入標準錯誤 (（stderr）)；標準輸出
(（stdout）) 則保留給 MCP 訊息使用。
按下 Ctrl+C 停止伺服器。若要不使用 Inspector 進行測試，請停止伺服器，
並執行下方的共用測試套件；套件會啟動自己的伺服器。

此實作使用 SDK 的 `registerTool` 和 `registerResource`
方法。 `serveStdio` 會使用目前的通訊協定開始通訊，並
拒絕較舊的連線啟動方式。僅列出支援的版本，
並不會選擇訊息的傳送方式。

## 執行共用通訊協定測試

此套件會同時啟動這個伺服器和建置好的 TypeScript 版本：

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

探索功能可讓用戶端了解伺服器支援哪些項目。這四項測試會
實際測試探索功能、補全工具、無效的模型
輸入、資源範本和讀取、一致的工具清單、要求和
快取中繼資料、不支援的版本，以及舊式交握方式不存在的情況。快取
中繼資料會說明結果是否可以儲存並重複使用。
測試使用正式的官方 SDK 和原始 stdio 訊息，而非模擬通訊協定。
預期會有四項測試通過且沒有失敗項目。如果 `npm ci` 失敗，請檢查 Node.js 的
版本和套件登錄檔連線。如果套件找不到
TypeScript 建置版本，請先重做安裝與建置步驟，再執行 `npm test`.

## 檢查伺服器

先按照 [Inspector CLI 設定](../../README.md#inspector-cli-setup) 進行。
在此目錄中：

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

臨時執行的 Inspector 命令預設會使用舊版通訊協定時期的設定。
此範例沒有遠端監聽器或 OAuth 實作。OAuth 是一種
授予服務存取權的架構；在此，信任邊界是
啟動伺服器的本機程序。

## 檢查並繼續

找出 `completion` 位於 [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js)中的註冊內容。它會
在未連線至模型的情況下傳回什麼？

伺服器會驗證工具輸入並提供資源範本；其補全和搜尋回應
都是模擬的。返回
[課程練習](../../README.md#exercise) 或試試
[分頁功能](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
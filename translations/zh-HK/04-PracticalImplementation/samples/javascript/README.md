# JavaScript 實用伺服器

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 Node.js `26.14.0`, `@modelcontextprotocol/server` 及測試用戶端 `2.4.0`,
及 Zod `4.6.7`。這是「
[實作教學](../../README.md)」，預計需時 60–120
分鐘（不包括設定及下載時間）。需具備 JavaScript 基礎及了解 MCP 工具。
你會執行伺服器、測試工具及資源，並辨別哪些
回應是模擬的。
SDK 是用來建置伺服器的程式庫。資源範本會定義
含有變動部分的地址；結構描述驗證會檢查工具引數是否
符合預期格式。監察事件是程式發出的訊息，用以
記錄發生的事情。

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) 示範完成工具、範本化
`search://{query}` 資源、結構描述驗證，以及本機監察事件。
模型識別碼為 `demo-model`：回應、token 數量及延遲均為
模擬結果。系統不會連接任何 AI 或搜尋服務供應商，而這亦不是串流
生成範例。Token 是模型使用的文字片段；此範例中的
token 數量是模擬值，並非模型使用量的實際測量結果。

## 安裝及執行

在此目錄中執行：

```powershell
npm ci
npm start
```

伺服器會透過標準輸入/輸出 (stdio)。請勿在其中輸入
shell 指令。記錄會輸出至標準錯誤 (stderr)；標準輸出
(stdout) 保留作 MCP 訊息之用。
按 Ctrl+C 停止伺服器。若要在不使用 Inspector 的情況下測試，請先停止伺服器
再執行下方的共用測試套件；套件會自行啟動伺服器。

此實作使用 SDK 的 `registerTool` 及 `registerResource`
方法。 `serveStdio` 會使用目前的通訊協定開始通訊，並
拒絕較舊的連線開啟方式。僅列出支援的版本
並不能決定訊息的傳送方式。

## 執行共用通訊協定測試

測試套件會啟動此伺服器及已建置的 TypeScript 版本：

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

探索功能讓用戶端得知伺服器支援哪些內容。這四項測試會
實際測試探索功能、完成工具、無效的模型
輸入、資源範本及讀取、一致的工具清單、請求及
快取中繼資料、不支援的版本，以及未使用舊式交握方式。快取
中繼資料會說明結果能否儲存及重用。
測試使用官方 SDK 及原始 stdio 訊息，而非模擬通訊協定。
預期會有四項測試通過且沒有失敗項目。如果 `npm ci` 失敗，請檢查 Node.js 的
版本及套件登錄檔連線。如果測試套件找不到
TypeScript 建置結果，請先重做其安裝及建置步驟，再執行 `npm test`.

## 檢查伺服器

請先按照 [Inspector CLI 設定指引](../../README.md#inspector-cli-setup) 操作。
在此目錄中執行：

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

否則，臨時執行的 Inspector 指令預設會使用舊版通訊協定。
此範例沒有遠端監聽器或 OAuth 實作。OAuth 是一種
用來授予服務存取權限的架構；在此範例中，信任邊界是
啟動伺服器的本機程序。

## 檢查並繼續

找出 `completion` 在 [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js)。它在
未連接模型的情況下會傳回甚麼？

伺服器會驗證工具輸入並提供資源範本；其完成及
搜尋回應均為模擬結果。返回
[課程練習](../../README.md#exercise) 或試試
[分頁](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
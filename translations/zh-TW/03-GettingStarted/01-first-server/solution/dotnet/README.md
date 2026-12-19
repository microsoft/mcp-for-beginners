# 第一個 .NET 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 規格搭配官方 C# SDK 2.4.1。

執行一個本機 .NET 伺服器，提供加法工具。

## 您將學到

透過 stdio 啟動伺服器並檢視其工具。

## 先決條件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15)。若要使用 Inspector 2.18.0，請安裝 [Node.js 26.14.0 LTS](https://nodejs.org/).
請在此目錄中執行以下命令。
請參閱 [第一個伺服器課程](../../README.md).

SDK 會處理 `server/discover`、每個要求的版本與能力中繼資料，以及 `resultType` 欄位。自動化測試會固定通訊協定版本，避免意外退回較舊的交握版本。

## -1- 安裝相依項目

```bash
dotnet restore
```

## -2- 執行範例

```bash
dotnet run
```

伺服器使用 stdio 傳輸：它會等待用戶端從 stdin 連線，並將記錄訊息寫入 stderr。按下 `Ctrl+C` 即可停止。

## -3- 測試範例

Inspector 會啟動自己的伺服器副本，因此不需要讓步驟 2 啟動的伺服器繼續執行。請執行以下命令：

先建置，再啟動已編譯的伺服器，避免套件還原或建置輸出干擾通訊協定：

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

這會啟動一個網頁伺服器，並提供可用來測試範例的視覺化介面。

伺服器連線後，試著列出工具並執行 `add`，並傳入 2 和 4 作為引數，您應該會在結果中看到 `Sum 6` 。

### 以 CLI 模式測試

您可以執行以下命令，直接以 CLI 模式啟動：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

清單中應包含 `add` 及其整數引數 `a` 和 `b`。完整
回應會包含通訊協定欄位，例如 `resultType`, `ttlMs`，以及
`cacheScope`。伺服器記錄也可能出現在 stderr。

> [!NOTE]
> C# 方法會被呼叫 `Add`，但 MCP C# SDK 會以此格式發布工具名稱： snake_casesnake_case `add`.

若要呼叫工具，請輸入：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

工具結果應包含 `Sum 3`.

> [!TIP]
> 深入了解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自動化通訊協定測試

從完整的儲存庫複本開始，依照 [.NET 測試指示](../../../tests/dotnet/README.md)操作。這些指示會建置此伺服器，並檢查探索、工具清單、 `add`，以及對不支援通訊協定版本的拒絕處理。

如果您的 npm 登錄沒有固定版本的 Inspector，連結的
測試指示會說明如何從原始碼建置。請保留
`--protocol-era modern` 以避免使用 CLI 的舊版預設值。

## 疑難排解

如果 Inspector 無法啟動伺服器，請確認 `dotnet build` 已完成，且
上述路徑中存在已編譯的 DLL。

## 確認您是否理解

為什麼要在啟動 Inspector 前先建置？啟動已編譯的伺服器可避免
將建置輸出寫入 stdio 通訊協定資料流。

## 摘要

Inspector 會啟動伺服器，並透過 stdio 呼叫其加法工具。

## 接下來

繼續閱讀 [您的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
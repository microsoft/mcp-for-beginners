# .NET 首個伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 為目標，並使用官方 C# SDK 2.4.1。

執行一個本機 .NET 伺服器，讓它提供加法工具。

## 你將學到的內容

透過 stdio 啟動伺服器，並檢查其工具。

## 先決條件

請使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15)。如要使用 Inspector 2.18.0，請安裝 [Node.js 26.14.0 LTS](https://nodejs.org/).
請在此目錄中執行以下指令。
請參閱 [首個伺服器課程](../../README.md).

SDK 會處理 `server/discover`、每個請求的版本和能力中繼資料，以及 `resultType` 欄位。自動化測試會鎖定通訊協定版本，確保不會在沒有提示的情況下退回較舊的交握方式。

## -1- 安裝相依項目

```bash
dotnet restore
```

## -2- 執行範例

```bash
dotnet run
```

伺服器使用 stdio 傳輸方式：它會等待用戶端從 stdin 傳入資料，並將記錄訊息寫入 stderr。按下 `Ctrl+C` 即可停止。

## -3- 測試範例

Inspector 會自行啟動伺服器，因此你不必讓步驟 2 中啟動的伺服器繼續執行。請執行以下指令：

請先建置，然後啟動已編譯的伺服器，避免套件還原或建置輸出干擾通訊協定：

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

這應會啟動一個網頁伺服器，並提供可用來測試範例的圖像介面。

連線伺服器後，試著列出工具並執行 `add`，並以 2 和 4 作為引數，應會在結果中看到 `Sum 6` 。

### 以 CLI 模式測試

你可以執行以下指令，直接以 CLI 模式啟動：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

清單應包括 `add` 及其整數引數 `a` 和 `b`。完整
回應會包含通訊協定欄位，例如 `resultType`, `ttlMs`，以及
`cacheScope`。伺服器記錄也可能會顯示在 stderr。

> [!NOTE]
> C# 方法會被呼叫 `Add`，但 MCP C# SDK 會以 snake_case發佈工具名稱，因此該工具名稱為 `add`.

如要呼叫工具，請輸入：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

工具結果應包含 `Sum 3`.

> [!TIP]
> 進一步了解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自動化通訊協定測試

如要從完整的程式碼庫複本開始，請按照 [.NET 測試指示](../../../tests/dotnet/README.md)。這些指示會建置此伺服器，並檢查探索、工具清單、 `add`，以及對不支援的通訊協定版本的拒絕處理。

如果你的 npm 登錄檔沒有指定版本的 Inspector，連結中的
測試指示會說明如何從原始碼建置。請保留
`--protocol-era modern` ，以避免使用 CLI 的舊版預設值。

## 疑難排解

如果 Inspector 無法啟動伺服器，請檢查 `dotnet build` 是否已完成，並確認
編譯後的 DLL 位於上方所示的路徑。

## 檢查你是否理解

為甚麼要在啟動 Inspector 前先進行建置？啟動已編譯的伺服器可避免
將建置輸出寫入 stdio 通訊協定資料流。

## 摘要

Inspector 會啟動伺服器，並透過 stdio 呼叫其加法工具。

## 下一步

繼續閱讀 [你的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
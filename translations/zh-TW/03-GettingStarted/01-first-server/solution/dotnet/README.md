# .NET 第一個伺服器

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 搭配官方 C# SDK 2.4.1。

執行一個公開加法工具的本機 .NET 伺服器。

## 你將學到

透過 stdio 啟動伺服器，並檢視其工具。

## 必要條件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15)。若要使用 Inspector 2.18.0，請安裝 [Node.js 26.14.0 LTS](https://nodejs.org/).
請在此目錄中執行以下命令。
請參閱 [第一個伺服器課程](../../README.md).

SDK 會處理 `server/discover`每個要求的版本與功能中繼資料，以及 `resultType` 欄位。自動化測試會固定通訊協定版本，避免意外回退到較舊的交握流程。

## -1- 安裝相依項目

```bash
dotnet restore
```

## -2- 執行範例

```bash
dotnet run
```

伺服器使用 stdio 傳輸：它會在 stdin 等待用戶端連線，並將記錄訊息寫入 stderr。按下 `Ctrl+C` 即可停止。

## -3- 測試範例

Inspector 會自行啟動伺服器，因此不必讓步驟 2 中啟動的伺服器繼續執行。請執行以下命令：

先建置，再啟動編譯後的伺服器，避免套件還原或建置輸出干擾通訊協定：

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

這應會啟動一個網頁伺服器，並顯示可供你測試範例的視覺化介面。

伺服器連線後，試著列出工具並執行 `add`，使用參數 2 和 4，結果中應會顯示 `Sum 6` 。

### 在 CLI 模式中測試

你可以執行以下命令，直接以 CLI 模式啟動：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

清單應包含 `add` 以及其整數參數 `a` 和 `b`。完整
回應會包含通訊協定欄位，例如 `resultType`, `ttlMs`和
`cacheScope`。伺服器記錄也可能出現在 stderr。

> [!NOTE]
> C# 方法會呼叫 `Add`，但 MCP C# SDK 會以 snake_case格式公布工具名稱，因此工具名稱為 `add`.

若要呼叫工具，請輸入：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

工具結果應包含 `Sum 3`.

> [!TIP]
> 深入了解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自動化通訊協定測試

在完整的儲存庫複本中，請依照 [.NET 測試說明](../../../tests/dotnet/README.md)操作。這些指示會建置此伺服器，並檢查探索、工具清單、 `add`以及拒絕不支援的通訊協定版本等項目。

如果你的 npm 登錄檔沒有固定版本的 Inspector，連結中的
測試說明會說明如何從原始碼建置。請保留
`--protocol-era modern` ，避免使用 CLI 的舊版預設值。

## 疑難排解

如果 Inspector 無法啟動伺服器，請確認 `dotnet build` 已完成，且
編譯後的 DLL 位於上方所示的路徑。

## 檢查你的理解

為什麼要在啟動 Inspector 前先建置？啟動編譯後的伺服器可避免
將建置輸出寫入 stdio 通訊協定串流。

## 摘要

Inspector 會啟動伺服器，並透過 stdio 呼叫其加法工具。

## 接下來

繼續閱讀 [你的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
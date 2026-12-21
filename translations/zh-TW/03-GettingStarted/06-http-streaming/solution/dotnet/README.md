# .NET Streamable HTTP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 為目標，並使用官方 C# SDK 2.4.1。

透過 Streamable HTTP 執行本機計算機伺服器。

## 你將學到什麼

探索並呼叫 HTTP 伺服器的加法工具。

## 先決條件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15) 以及 [Node.js 26.14.0 LTS](https://nodejs.org/) (來執行 Inspector 2.18.0).
請在此目錄中執行下列指令。
請參閱 [Streamable HTTP 課程](../../README.md).

SDK 會以無狀態方式處理請求，並提供 `server/discover`、每個請求的版本與能力中繼資料，以及 `resultType` 欄位。目前的 HTTP 用戶端會傳送 `Mcp-Method` 而呼叫工具時還會傳送 `Mcp-Name`；不需要初始化交握或通訊協定工作階段。

## -1- 安裝相依項目

```bash
dotnet restore
```

## -2- 執行範例

```bash
dotnet run
```

伺服器預設會繫結至 `127.0.0.1:3001` ，並透過 Streamable HTTP 提供 MCP 服務
於 `/mcp`。預設的 Host 允許清單只允許迴路位址名稱和
位址。沒有 `Origin` 標頭的請求會被接受；若有提供
`Origin` ，則必須與請求的配置和授權單位完全相符。這個本機
示範沒有驗證機制。新增 HTTPS 和授權，並在對外公開前，將
`AllowedHosts` 設為您的部署主機名稱。

## -3- 測試範例

請先開啟另一個終端機，再執行下列指令 (（並確認伺服器仍在執行）).

伺服器在一個終端機中執行時，請開啟另一個終端機並執行以下指令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

這會啟動一個網頁伺服器，並提供可用來測試範例的視覺化介面。

> 選取 **Streamable HTTP** 作為傳輸類型，並將 URL 設為 `http://127.0.0.1:3001/mcp`.

伺服器連線後： 

- 試著列出工具並執行 `add_numbers`，引數設為 2 和 4，結果應會顯示 6。

> [!NOTE]
> C# 方法會被呼叫 `AddNumbers`；MCP C# SDK 會以 snake_case snake_case `add_numbers`.

### 以 CLI 模式測試

您可以直接以 CLI 模式啟動，執行以下指令即可：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

清單應包含 `add_numbers` ，其整數輸入為 `a` 和 `b`。完整
回應也會包含 `resultType`, `ttlMs`，以及 `cacheScope`.

若要呼叫工具，請輸入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

工具結果應包含 `3`.

> [!TIP]
> 進一步了解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自動化通訊協定測試

從完整的儲存庫複本開始，依照 [.NET 測試指示](../../../tests/dotnet/README.md)操作。測試套件會檢查探索、列出工具、 `add_numbers`、不支援的版本錯誤、HTTP 中繼資料標頭、未使用通訊協定工作階段，以及拒絕不受信任的來源、未列入允許清單的主機和獨立的 GET 串流。

如果您的 npm 登錄中沒有指定版本的 Inspector，連結的
測試指示會說明如何從原始碼建置。請保留
`--protocol-era modern` ，以避免使用 CLI 的舊版預設值。

## 疑難排解

如果 Inspector 無法連線，請確認伺服器正在連接埠 3001 上執行，
並確認您選取了 Streamable HTTP，且使用上方顯示的端點。

## 確認您是否理解

這個迴路位址示範會驗證呼叫者身分嗎？不會。請在對外公開前加入適當的授權
和部署控制措施。

## 摘要

本機伺服器透過 Streamable HTTP 處理計算機工具呼叫。

## 接下來

繼續閱讀 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
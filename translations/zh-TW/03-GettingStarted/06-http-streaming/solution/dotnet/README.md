# .NET Streamable HTTP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 搭配官方 C# # SDK 2.4.1。

透過 Streamable HTTP 執行本機計算機伺服器。

## 您將學到

探索 HTTP 伺服器的加法工具並呼叫它。

## 先決條件

請使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15) 以及 [Node.js 26.14.0 LTS](https://nodejs.org/) (來執行 Inspector 2.18.0).
請在此目錄中執行下列命令。
請參閱 [Streamable HTTP 課程](../../README.md).

SDK 會以無狀態方式處理請求，並提供 `server/discover`，每個請求都包含版本和功能中繼資料，以及 `resultType` 欄位。目前的 HTTP 用戶端會傳送 `Mcp-Method` ，而工具呼叫還會傳送 `Mcp-Name`；不需要初始化交握或通訊協定工作階段。

## -1- 安裝相依套件

```bash
dotnet restore
```

## -2- 執行範例

```bash
dotnet run
```

伺服器預設繫結至 `127.0.0.1:3001` ，並透過 Streamable HTTP 提供 MCP 服務，網址為
HTTP 位址： `/mcp`。預設的 Host 允許清單只允許迴路位址名稱和
位址。不含 `Origin` 標頭的請求會獲得接受；若有提供
`Origin` ，其值必須與請求的配置和授權機構完全相符。這個本機
示範沒有驗證機制。對外公開前，請新增 HTTPS 和授權機制，並為部署主機名稱設定
`AllowedHosts` 。

## -3- 測試範例

執行下列指令前，請先開啟另一個終端機 (確認伺服器仍在執行).

在一個終端機中執行伺服器後，開啟另一個終端機並執行下列命令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

這會啟動一個網頁伺服器，並提供可用來測試範例的視覺化介面。

> 選取 **Streamable HTTP** 作為傳輸類型，並將 URL 設為 `http://127.0.0.1:3001/mcp`.

伺服器連線後： 

- 嘗試列出工具並執行 `add_numbers`，使用引數 2 和 4，結果應會顯示 6。

> [!NOTE]
> C# 方法的呼叫方式為 `AddNumbers`；MCP C# SDK 會將它發布於 snake_case 中，名稱為 `add_numbers`.

### 以 CLI 模式測試

您可以直接在 CLI 模式中執行下列命令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

清單應包含 `add_numbers` ，輸入整數 `a` 和 `b`。完整
回應也會包含 `resultType`, `ttlMs`，以及 `cacheScope`.

若要呼叫工具，請輸入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

工具結果應包含 `3`.

> [!TIP]
> 深入瞭解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自動化通訊協定測試

從完整的儲存庫複本開始，依照 [.NET 測試指示](../../../tests/dotnet/README.md)進行。此測試套件會檢查探索、清單、 `add_numbers`、不支援的版本錯誤、HTTP 中繼資料標頭、沒有通訊協定工作階段，以及拒絕不受信任的來源、未列入清單的主機和獨立 GET 串流。

如果您的 npm 登錄中沒有指定版本的 Inspector，連結的
測試指示會說明如何從原始碼建置。請保留
`--protocol-era modern` ，以免使用 CLI 的舊版預設值。

## 疑難排解

如果 Inspector 無法連線，請確認伺服器正在連接埠 3001 上執行，並且
您選取了 Streamable HTTP，且端點與上方所示相同。

## 確認您是否理解

這個迴路位址示範會驗證呼叫端嗎？不會。請新增適當的授權機制
和部署控管措施，再對外公開。

## 摘要

本機伺服器會透過 Streamable HTTP 處理計算機工具呼叫。

## 下一步

接著閱讀 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
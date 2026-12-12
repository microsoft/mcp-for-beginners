# .NET Streamable HTTP 伺服器

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 以及官方 C# SDK 2.4.1。

透過 Streamable HTTP 執行本機計算機伺服器。

## 你將學到的內容

探索 HTTP 伺服器的加法工具並呼叫它。

## 先決條件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) 以及 [Node.js 26.14.0 LTS](https://nodejs.org/) (作為 Inspector 2.18.0 的執行環境).
請在此目錄中執行以下命令。
請參閱 [Streamable HTTP 課程](../../README.md).

SDK 會以無狀態方式處理請求，並提供 `server/discover`、每個請求的版本及功能中繼資料，以及 `resultType` 欄位。目前的 HTTP 用戶端會傳送 `Mcp-Method` 而工具呼叫則會傳送 `Mcp-Name`；不需要初始化交握，也不會建立通訊協定工作階段。

## -1- 安裝相依項

```bash
dotnet restore
```

## -2- 執行範例

```bash
dotnet run
```

伺服器預設會繫結至 `127.0.0.1:3001` ，並透過 Streamable
HTTP 在 `/mcp`提供 MCP 服務。預設的 Host 允許清單只允許迴路名稱及
地址。沒有 `Origin` 標頭的請求會獲接受；如有提供
`Origin` ，則必須與請求的配置及授權機構完全相符。這個本機
示範沒有驗證機制。請加入 HTTPS 和授權機制，並為部署設定
`AllowedHosts` ，再將服務公開至遠端。

## -3- 測試範例

執行以下內容前，請先開啟另一個終端機， (確保伺服器仍在執行).

在一個終端機中執行伺服器後，開啟另一個終端機並執行以下命令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

這會啟動一個網頁伺服器，並提供可供測試範例的視覺化介面。

> 選擇 **Streamable HTTP** 作為傳輸類型，並將 URL 設定為 `http://127.0.0.1:3001/mcp`.

伺服器連線後： 

- 嘗試列出工具並執行 `add_numbers`，參數為 2 和 4，結果應會顯示 6。

> [!NOTE]
> C# 方法會被呼叫 `AddNumbers`；MCP C# SDK 會將其發佈至 snake_case 中，名稱為 `add_numbers`.

### 在 CLI 模式中測試

你可以執行以下命令，直接以 CLI 模式啟動：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

清單中應包含 `add_numbers` ，其整數輸入為 `a` 和 `b`。完整
回應亦會包含 `resultType`, `ttlMs`，以及 `cacheScope`.

如要呼叫工具，請輸入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

工具結果應包含 `3`.

> [!TIP]
> 進一步了解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自動化通訊協定測試

如要從完整的儲存庫複本開始，請按照 [.NET 測試指示](../../../tests/dotnet/README.md)操作。測試套件會檢查探索、列出工具、 `add_numbers`、不支援的版本錯誤、HTTP 中繼資料標頭、沒有通訊協定工作階段，以及拒絕不受信任的來源、不在清單中的主機和獨立 GET 串流。

如果你的 npm 登錄檔沒有固定版本的 Inspector，連結的
測試指示會說明如何從原始碼建置。請保留
`--protocol-era modern` ，以避免使用 CLI 的舊版預設值。

## 疑難排解

如果 Inspector 無法連線，請檢查伺服器是否正在連接埠 3001 上執行，並確認
你已選擇 Streamable HTTP，且使用上方顯示的端點。

## 檢查你是否理解

這個迴路示範會驗證呼叫者嗎？不會。請加入適當的授權機制
及部署控制措施，再將其公開至遠端。

## 摘要

本機伺服器透過 Streamable HTTP 處理計算機工具呼叫。

## 下一步

繼續了解 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
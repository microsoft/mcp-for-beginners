# .NET Streamable HTTP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C# SDK 2.4.1。

透過 Streamable HTTP 執行本機計算機伺服器。

## 你將學到甚麼

探索 HTTP 伺服器的加法工具並呼叫它。

## 先決條件

請使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15) 及 [Node.js 26.14.0 LTS](https://nodejs.org/) (以執行 Inspector 2.18.0).
請在此目錄執行以下命令。
請參閱 [Streamable HTTP 課程](../../README.md).

SDK 會以 `server/discover`，並提供每個要求的版本和功能中繼資料，以及 `resultType` 欄位。目前的 HTTP 用戶端會傳送 `Mcp-Method` 而在呼叫工具時亦會傳送 `Mcp-Name`；不需要初始化交握或通訊協定工作階段。

## -1- 安裝相依項目

```bash
dotnet restore
```

## -2- 執行範例

```bash
dotnet run
```

伺服器預設會繫結至 `127.0.0.1:3001` ，並透過 Streamable
HTTP 在此提供 MCP 服務 `/mcp`。預設的 Host 允許清單只允許迴送名稱及
位址。不含 `Origin` 標頭的要求會獲接受；如有提供
`Origin` ，其值必須與要求的配置及授權機構完全相符。這個本機
示範沒有驗證機制。請加入 HTTPS 和授權，並在遠端公開服務前，為部署主機名稱設定
`AllowedHosts` 。

## -3- 測試範例

執行以下命令前，請開啟另一個終端機 (（確保伺服器仍在執行）).

伺服器在一個終端機中執行時，請開啟另一個終端機並執行以下命令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

這應會啟動網頁伺服器，並提供可供你測試範例的視覺化介面。

> 選取 **Streamable HTTP** 作為傳輸類型，並將 URL 設為 `http://127.0.0.1:3001/mcp`.

連線至伺服器後： 

- 試試列出工具，並執行 `add_numbers`，使用引數 2 和 4，結果應會顯示 6。

> [!NOTE]
> C# 方法會以 `AddNumbers`方式呼叫；MCP C# SDK 會將其發佈為 snake_case 中的 snake_case `add_numbers`.

### 在 CLI 模式下測試

你可以直接在 CLI 模式下啟動，方法是執行以下命令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

清單應包含 `add_numbers` ，其整數輸入為 `a` 和 `b`。完整的
回應亦會包含 `resultType`, `ttlMs`，以及 `cacheScope`.

如要呼叫工具，請輸入：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

工具結果應包含 `3`.

> [!TIP]
> 進一步了解 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### 自動化通訊協定測試

如你已完整複製存放庫，請按照 [.NET 測試指示](../../../tests/dotnet/README.md)。測試套件會檢查探索、列出項目、 `add_numbers`、不支援的版本錯誤、HTTP 中繼資料標頭、沒有通訊協定工作階段，以及拒絕不受信任的來源、未列入允許清單的主機和獨立 GET 串流。

如果你的 npm 登錄不包含指定版本的 Inspector，連結的
測試指示會說明如何從原始碼建置。請保留
`--protocol-era modern` ，以免使用 CLI 的舊版預設值。

## 疑難排解

如果 Inspector 無法連線，請檢查伺服器是否正在連接埠 3001 上執行，並確認
你已選取 Streamable HTTP，且使用上方顯示的端點。

## 檢查你是否理解

這個迴送示範會驗證呼叫者的身分嗎？不會。請加入適當的授權
及部署控制措施，然後才可遠端公開服務。

## 摘要

本機伺服器會透過 Streamable HTTP 處理計算機工具呼叫。

## 下一步

繼續閱讀 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
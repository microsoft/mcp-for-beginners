# 使用 .NET 的無狀態核心

本課程以 [MCP 規格 2026-07-28 為目標](https://modelcontextprotocol.io/specification/2026-07-28).

了解實際探索、每個請求的中繼資料、明確的控制代碼，以及跨副本
授權。請先閱讀 [課程及僅限本機的身分警告](../../README.md)
再執行 HTTP 模式。

## 先決條件與設定

標準函式庫測試執行器使用 .NET SDK 10.0.404 和 Python 3.13.17。
在此目錄中：

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` 以及 `ModelContextProtocol.AspNetCore` 固定為
2.4.1，目標為 `net10.0`。SDK 支援下限為 2.0.0；此範例使用
較新的存放庫目標。編譯時會將警告視為錯誤。

## 執行

```powershell
dotnet run --no-build -- --client
```

預期會有 `Discovered 2026-07-28`、兩個工具名稱，以及包含 `guide`.
用戶端會固定使用該修訂版本，並執行實際探索，不會退回使用舊版機制。

若要使用 HTTP，請讓此伺服器保持執行：

```powershell
dotnet run --no-build -- --http
```

在另一個終端機中：

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

預期會得到包含 `guide`。測試會驗證建立作業與
繼續作業會使用不同副本。使用 Ctrl+C 停止伺服器。

## 驗證

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

預期會有五個通過的測試和兩個列出的工具。測試會啟動並停止它們的
自有伺服器。API 來源與證據限制請參閱 [課程](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
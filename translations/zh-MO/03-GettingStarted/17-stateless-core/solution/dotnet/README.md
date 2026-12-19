# 使用 .NET 的無狀態核心

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習真正的探索、每個請求的中繼資料、明確控制代碼，以及跨副本
授權。請先閱讀 [課程及僅限本機的身分識別警告](../../README.md)
然後再執行 HTTP 模式。

## 先決條件及設定

標準程式庫測試執行器使用 .NET SDK 10.0.404 和 Python 3.13.17。
在此目錄中：

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` 及 `ModelContextProtocol.AspNetCore` 固定為
2.4.1，目標為 `net10.0`。SDK 支援的最低版本為 2.0.0；此範例使用
較新的儲存庫目標。編譯時會將警告視為錯誤。

## 執行

```powershell
dotnet run --no-build -- --client
```

預期會看到 `Discovered 2026-07-28`、兩個工具名稱，以及包含 `guide`.
客戶端會固定修訂版本，並進行真正的探索，不會使用舊版回退機制。

使用 HTTP 時，請讓此伺服器保持執行：

```powershell
dotnet run --no-build -- --http
```

在另一個終端機中：

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

預期會得到包含 `guide`的 JSON 結果。測試會驗證建立及
延續操作使用不同的副本。按 Ctrl+C 停止伺服器。

## 驗證

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

預期會有五項測試通過，並列出兩個工具。測試會啟動並停止自己的伺服器。
API 的來源及證據限制請參閱 [課程](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 使用 .NET 的多輪往返輸入

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解 `InputRequiredException`、有時限的受保護狀態，以及 SDK
會要求使用者作出實際決定的 elicitation 處理常式。請閱讀
[身分識別和重播界線](../../README.md#protect-continuation-state).

## 先決條件和設定

使用 .NET SDK 10.0.404 和 Python 3.13.17 執行標準程式庫測試執行程式。
在此目錄中：

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` 和 `ModelContextProtocol.AspNetCore` 固定為
2.4.1，目標為 `net10.0`。SDK 支援的最低版本為 2.0.0；此範例使用
較新的儲存庫目標。編譯時會將警告視為錯誤。

## 執行

```powershell
dotnet run --no-build -- --client
```

預期會看到 `input_required: original request has ended`。輸入 `brief` 時
出現提示時，然後預期會看到 `complete: brief note about MCP`。再試一次，輸入 `decline`
或 `cancel`；預期不會有提示。SDK 會回傳狀態，並只會在
處理常式傳回使用者的決定後重試。

使用 HTTP 時，請讓此伺服器保持執行：

```powershell
dotnet run --no-build -- --http
```

在另一個終端機中：

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

互動方式相同。使用 Ctrl+C 停止伺服器。

## 驗證

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

預期五項測試全部通過，並看到 `preview_note` 工具。測試會啟動和停止
各自的伺服器。Inspector 會檢查探索功能；SDK 用戶端測試則會測試
請參閱 [API 原始碼和佐證](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
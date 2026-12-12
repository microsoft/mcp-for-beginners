# 使用 .NET 進行多輪往返輸入

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習 `InputRequiredException`、有時限的受保護狀態，以及 SDK
徵詢處理常式，讓使用者做出實際決策。請閱讀
[身分識別與重放邊界](../../README.md#protect-continuation-state).

## 先備條件與設定

標準測試執行器使用 .NET SDK 10.0.404 和 Python 3.13.17。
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

預期 `input_required: original request has ended`。輸入 `brief` 時
出現提示時，然後預期 `complete: brief note about MCP`使用以下項目重試 `decline`
或 `cancel`；預期不會有提示。SDK 會回傳狀態，並且只會在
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

預期五個測試通過，並出現 `preview_note` 工具。測試會啟動並停止
各自的伺服器。Inspector 會檢查探索功能；SDK 用戶端測試則會測試
完整的往返流程。請參閱 [API 原始碼與佐證](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# .NET 計算機用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C## SDK 2.4.1 為目標。

執行用戶端，以啟動本機 .NET 計算機伺服器。

## 你將學到

透過 stdio 探索伺服器，並呼叫其加法工具。

## 先決條件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15).
使用完整的存放庫複本，並在此目錄中執行指令。
參閱 [第一課用戶端教學](../../README.md).

用戶端固定使用 `McpClientOptions.ProtocolVersion` 至 `2026-07-28`，以避免退回使用舊版交握方式。SDK 會探索伺服器，並在每個請求中傳送版本和功能資料。

## -1- 建置伺服器

用戶端會從同級的
[伺服器](../server/README.md) 專案啟動已編譯的伺服器，因此請先建置該專案：

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- 安裝相依項目

```bash
dotnet restore
```

## -3- 執行範例

```bash
dotnet run
```

用戶端會列出 `add` 工具，並回報 `Result: Sum 4`。伺服器記錄訊息亦可能出現在 stderr。
訊息亦可能出現在 stderr。

## 自動化測試

如要從完整的存放庫複本執行，請依照 [.NET 測試指示](../../../tests/dotnet/README.md)。測試套件會執行此用戶端，並檢查 `Result: Sum 4` 以及伺服器的通訊協定回應。

## 疑難排解

如果用戶端無法啟動伺服器，請按上述方式建置同級的 `server` 專案
，並檢查 SDK 版本。然後在此目錄中執行用戶端。

## 檢查你是否理解

為甚麼要先建置伺服器？此用戶端會啟動已編譯的伺服器組件。

## 摘要

用戶端會啟動伺服器、探索其工具，並呼叫該工具。

## 下一步

繼續閱讀 [LLM 用戶端教學](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
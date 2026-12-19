# .NET 計算機用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 為目標，並採用官方 C# SDK 2.4.1。

執行會啟動本機 .NET 計算機伺服器的用戶端。

## 你將學到

透過 stdio 尋找伺服器，並呼叫其加法工具。

## 先決條件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15).
使用完整的儲存庫複本，並從此目錄執行命令。
參閱 [第一個用戶端課程](../../README.md).

用戶端將 `McpClientOptions.ProtocolVersion` 固定為 `2026-07-28`，以防退回使用舊式交握。SDK 會探索伺服器，並在每個要求中傳送版本和功能中繼資料。

## -1- 建置伺服器

用戶端會從同級的
[伺服器](../server/README.md) 專案啟動已編譯的伺服器，因此請先建置：

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- 安裝相依項

```bash
dotnet restore
```

## -3- 執行範例

```bash
dotnet run
```

用戶端會列出 `add` 工具並回報 `Result: Sum 4`. 伺服器記錄
訊息亦可能顯示在 stderr。

## 自動化測試

在完整的儲存庫複本中，按照 [.NET 測試指示](../../../tests/dotnet/README.md)。測試套件會執行此用戶端，並檢查 `Result: Sum 4` 以及伺服器的協定回應。

## 疑難排解

如果用戶端無法啟動伺服器，請建置同級的 `server` 專案，方法如
上文所示，並檢查 SDK 版本。然後從此目錄執行用戶端。

## 檢查你是否理解

為甚麼要先建置伺服器？此用戶端會啟動已編譯的伺服器組件。

## 摘要

用戶端會啟動伺服器、探索其工具，並呼叫該工具。

## 下一步

繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
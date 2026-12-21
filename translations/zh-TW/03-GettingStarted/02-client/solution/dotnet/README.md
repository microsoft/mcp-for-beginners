# .NET 計算機用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ，並搭配官方 C# SDK 2.4.1。

執行會啟動本機 .NET 計算機伺服器的用戶端。

## 學習目標

探索伺服器，並透過 stdio 呼叫其加法工具。

## 必要條件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15).
使用完整的儲存庫複本，並從此目錄執行命令。
請參閱 [第一個用戶端課程](../../README.md).

用戶端會將 `McpClientOptions.ProtocolVersion` 固定為 `2026-07-28`，以避免回退至舊版交握。SDK 會探索伺服器，並在每個要求中傳送版本和功能中繼資料。

## -1- 建置伺服器

用戶端會從同層的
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

用戶端會列出 `add` 工具並回報 `Result: Sum 4`。伺服器記錄
訊息也可能出現在 stderr。

## 自動化測試

使用完整的儲存庫複本，依照 [.NET 測試指示](../../../tests/dotnet/README.md)操作。測試套件會執行此用戶端，並檢查 `Result: Sum 4` 以及伺服器的通訊協定回應。

## 疑難排解

如果用戶端無法啟動伺服器，請建置同層的 `server` 專案，方式如
上所示，並檢查 SDK 版本。接著從此目錄執行用戶端。

## 確認你是否理解

為什麼要先建置伺服器？此用戶端會啟動已編譯的伺服器組件。

## 摘要

用戶端會啟動伺服器、探索其工具，並呼叫該工具。

## 接下來

繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
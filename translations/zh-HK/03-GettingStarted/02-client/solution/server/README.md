# .NET 客戶端的計算機伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 並使用官方 C# SDK 2.4.1。

建置 .NET 客戶端所用的計算機伺服器。

## 你將學到

啟動 stdio 伺服器，並將其連接至配套客戶端。

## 先決條件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15) 以及完整的儲存庫複本。
參閱 [第一個客戶端課程](../../README.md).

## 建置及執行

在此目錄中：

```shell
dotnet build
dotnet run --no-build
```

伺服器會等待 stdio 要求，並將記錄寫入 stderr。SDK 會處理探索、每個要求的通訊協定中繼資料，以及結果封套。其 `add` 工具會接受整數引數 `a` 並 `b`; `a=2, b=4` 傳回 `Sum 6`.

該 [基本客戶端](../dotnet/README.md) 會自動啟動已建置的伺服器。不要為此讓另一個獨立伺服器程序持續執行。

## 測試

在儲存庫根目錄中，按照 [.NET 測試指示](../../../tests/dotnet/README.md)。測試套件會使用嚴格的 `2026-07-28` 客戶端來探索伺服器、列出並呼叫 `add`，並在沒有初始化交握的情況下驗證不支援的版本錯誤。

## 疑難排解

如果客戶端無法啟動伺服器，請在 `dotnet build` 此目錄中執行
並檢查是否選取了 .NET 10 SDK。

## 檢查你是否理解

.NET 客戶端是否需要獨立的伺服器程序？不需要。客戶端
會自動啟動已編譯的伺服器。

## 摘要

配套客戶端會以子程序方式啟動這個已編譯的伺服器。

## 下一步

執行 [基本 .NET 客戶端](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
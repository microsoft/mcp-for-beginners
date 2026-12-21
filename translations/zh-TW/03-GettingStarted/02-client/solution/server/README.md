# .NET 用戶端的計算機伺服器

本課程適用於 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ，以及官方的 C# SDK 2.4.1。

建置 .NET 用戶端所使用的計算機伺服器。

## 您將學到什麼

啟動 stdio 伺服器，並將其連線至配套用戶端。

## 必要條件

請使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15) 以及完整的儲存庫複本。
請先閱讀 [第一堂用戶端課程](../../README.md).

## 建置並執行

在此目錄中執行：

```shell
dotnet build
dotnet run --no-build
```

伺服器會等待 stdio 要求，並將記錄寫入 stderr。SDK 會處理探索、每個要求的通訊協定中繼資料，以及結果封裝。其 `add` 工具會接受整數引數 `a` 並 `b`; `a=2, b=4` 傳回 `Sum 6`.

這個 [基本用戶端](../dotnet/README.md) 會自動啟動已建置的伺服器。請勿為它另行啟動伺服器程序。

## 測試

從儲存庫根目錄開始，依照 [.NET 測試指示](../../../tests/dotnet/README.md)操作。測試套件會使用嚴格的 `2026-07-28` 用戶端來探索伺服器、列出並呼叫 `add`，並在不進行初始化交握的情況下，驗證不支援的版本所產生的錯誤。

## 疑難排解

如果用戶端無法啟動伺服器，請在 `dotnet build` 此目錄中
執行，並確認已選取 .NET 10 SDK。

## 確認您是否理解

.NET 用戶端需要另外啟動伺服器程序嗎？不需要。用戶端會
自動啟動已編譯的伺服器。

## 摘要

配套用戶端會以子程序的方式啟動這個已編譯的伺服器。

## 接下來

執行 [基本 .NET 用戶端](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
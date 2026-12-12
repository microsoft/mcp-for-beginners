# 適用於 .NET 用戶端的計算機伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C# SDK 2.4.1。

建置 .NET 用戶端所使用的計算機伺服器。

## 你將學到的內容

啟動 stdio 伺服器，並將其連接至配套用戶端。

## 先決條件

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (執行階段 10.0.15) 以及完整的存放庫複本。
請先閱讀 [第一篇用戶端課程](../../README.md).

## 建置及執行

在此目錄中執行：

```shell
dotnet build
dotnet run --no-build
```

伺服器會等待 stdio 請求，並將記錄寫入 stderr。SDK 會處理探索、每個請求的通訊協定中繼資料及結果封套。其 `add` 工具接受整數參數 `a` 及 `b`; `a=2, b=4` 會傳回 `Sum 6`.

這個 [基本用戶端](../dotnet/README.md) 會自動啟動已建置的伺服器。請勿為此用戶端另外執行伺服器程序。

## 測試

在存放庫根目錄中，按照 [.NET 測試指示](../../../tests/dotnet/README.md)進行。測試套件會使用嚴格的 `2026-07-28` 用戶端來探索伺服器、列出並呼叫 `add`，並在沒有初始化交握的情況下驗證不支援版本的錯誤。

## 疑難排解

如果用戶端無法啟動伺服器，請在此目錄中執行 `dotnet build` ，並確認選用的是 .NET 10 SDK。
並確認已選取 .NET 10 SDK。

## 檢查你是否理解

.NET 用戶端是否需要另外執行伺服器程序？不需要。用戶端
會自動啟動已編譯的伺服器。

## 摘要

配套用戶端會將這個已編譯的伺服器作為子程序啟動。

## 下一步

執行 [基本 .NET 用戶端](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
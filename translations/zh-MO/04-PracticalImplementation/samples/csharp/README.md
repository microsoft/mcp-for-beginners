# C 語言# 透過 HTTP 的計算機

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C 語言# SDK 2.4.1 為目標。

請使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(執行階段 10.0.15) 以及完整的儲存庫複本。SDK 是一套用來建構軟件的工具及
程式庫。自動化測試會與
模組 03 共用一個輔助程式，因此單靠複製此目錄並不足夠。

這是 [實作練習](../../README.md),
中的其中一個選項，預計需時 60–120 分鐘，不包括設定及下載時間。請先完成
[第一個伺服器](../../../03-GettingStarted/01-first-server/README.md) 課程
並了解如何執行 .NET 專案。
你將透過 HTTP 執行計算機、呼叫其工具，並找出遠端存取所需的
其他控制措施。

與透過標準輸入/輸出 (`stdio`)啟動的伺服器不同，此範例
會在本機透過 HTTP 接收連線。網絡傳輸本身並不會令伺服器
適合向遠端公開。

此 `src/Calculator` 專案會重用先前範例中的算術工具
並新增 `next_five_prime_numbers`。它使用 `ModelContextProtocol.AspNetCore`
處理 HTTP 請求。其質數檢查輔助程式是私有的，而非
公開為工具。質數工具接受最高 1,000,000 的起始數字；
較大的數值會傳回工具錯誤。負數輸入會從 2 開始搜尋。
每個請求最多檢查 1,000 個候選數字，並支援取消，因此
極端輸入不會導致無限搜尋。

這些 [Aspire](https://aspire.dev/get-started/what-is-aspire/) 專案
會協調本機伺服器並提供儀表板。執行計算機本身並不需要
Aspire。

探索功能讓用戶端了解伺服器支援哪些功能。SDK 會處理
探索及互相獨立的請求：每個請求都會包含協定詳細資料及
所需的 HTTP `Mcp-Method`/`Mcp-Name` 標頭。標頭是附加在 HTTP 請求上的
資訊。目前的協定不會建立
連線層級的工作階段。

## 在沒有 Azure 的情況下建置及測試

在儲存庫根目錄執行：

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

測試會檢查算術運算，並使用官方 SDK 用戶端透過迴路網絡 HTTP 進行測試，
所有操作都會留在你的電腦上。測試會探索伺服器、列出並呼叫每個
工具，並檢查錯誤及 HTTP 標頭。測試亦會檢查快取欄位，這些欄位
說明用戶端能否重用結果。伺服器不會公開
資源或提示。

測試套件會直接啟動 `Calculator` ，然後啟動 Aspire AppHost，並
透過其指派的 HTTP 位址重複進行檢查。

如果你使用可攜式 SDK，請將 `DOTNET_HOST_PATH` 設為其可執行檔， `DOTNET_ROOT` 將 `PATH`設為其安裝目錄，並將該目錄加到目前程序的 `dotnet`; `DOTNET_ROOT` 。Aspire 的子程序會呼叫 `PATH`.

；單靠此設定並不會選擇 SDK 可執行檔。請勿變更全機的

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

預期摘要：

```shell
dotnet run --project src/Calculator --launch-profile http
```

若要在不使用 Aspire 的情況下只執行計算機，請在此目錄執行以下命令： `http://127.0.0.1:5058/mcp`預設位址為
。伺服器只接受 `Origin` 已設定的本機 Host 名稱及位址。
標頭會識別
發起瀏覽器請求的頁面所用的配置、主機及連接埠。請求 `Origin`可省略
；如有提供，則必須與請求的配置及
位址相符。這是一個未經驗證的本機示範。在部署至遠端之前，請加入
授權及 `AllowedHosts` 適當的來源政策。將
設為你的部署主機名稱， `*`.

而非
。測試期間請保持終端機開啟，並按 Ctrl+C 停止伺服器。如
連接埠已被佔用，請停止另一個程序或設定其他
迴路網絡連接埠，然後在用戶端使用相同的連接埠。如建置時出現 `dotnet --list-sdks` SDK 錯誤，請檢查

## 是否為所需的 SDK。

1. 在本機啟動伺服器 `04-PracticalImplementation/samples/csharp` 在終端機中，前往
1. 目錄。

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   執行以下命令以啟動伺服器： `http` 此 `https` 設定檔不需要 HTTPS 憑證。如要改用預設的 `dotnet dev-certs https --trust`.

1. 設定檔，請先使用以下命令信任 .NET 開發憑證：
   使用終端機中列印的登入連結開啟 Aspire 儀表板。 <strong>在</strong> 資源 `calc-mcp`清單中，記下
   的端點 URL。其連接埠

   ![可能與獨立伺服器的連接埠不同。](../../../../../translated_images/zh-MO/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## 顯示正在執行的計算機及其端點的 Aspire 儀表板螢幕截圖。

使用 MCP Inspector 測試 Streamable HTTP [請使用](https://nodejs.org/) Node.js 26.14.0
[及](../../README.md#inspector-cli-setup)以原始碼建置的 Inspector CLI
。在
`INSPECTOR_CLI` 獨立計算機執行時，開啟另一個 PowerShell 終端機，按該設定中的說明設定

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

，然後執行： `[11,13,17,19,23]`.
清單包含五個工具；質數呼叫會傳回 `/mcp` 。請使用實際的儀表板端點，並在結尾加上
以測試 Aspire。如連線失敗，請確認伺服器正在執行，而且
連接埠相符。

## 在 VS Code 中使用 GitHub Copilot Chat 測試

在獨立伺服器執行時，於 VS Code 中選取 Copilot harness。
執行 **Chat: Open Customizations**, ，選取 **MCP Servers**, ，然後選取 **Add Server**.
。選擇 HTTP 伺服器並輸入 `http://127.0.0.1:5058/mcp`。出現選項時，選擇
工作區根目錄 `.mcp.json` 作為儲存位置，或選擇 **Global** >
**Copilot 全域** 以用於你的個人設定。

另外，你也可以將以下項目加入工作區根目錄的 `mcpServers` 物件，或加入你的 Copilot 使用者設定。請保留任何現有項目；
`.mcp.json` 有關檔案位置及設定方式，請參閱
設定參考 [：](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
較舊的

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

格式使用由編輯器管理的 `.vscode/mcp.json` 。符合條件的定義可能會轉送至 Copilot，但 `servers` Copilot harness 不會直接讀取該檔案。
在聊天中要求「3 prime numbers after 6780」，如有提示，請核准工具呼叫。
檢查傳回的數值：工具會傳回五個質數，因此

助理必須選取首三個。如無法使用該工具，請確認
伺服器正在執行，並在
中檢查伺服器的狀態。
僅加入設定並不能確認工具呼叫正常運作。 **你也可以要求列出 111 之後的七個質數，或詢問如何將 24 粒糖平均**.
分給三名小朋友，並檢視助理使用了哪些工具。
考慮部署至 Azure
本機測試不會部署至 Azure，也不會測試實際的雲端呼叫。部署

## 可能會產生費用。在公開存取此示範之前，請設定授權，

並另行驗證雲端行為。
隨附的
說明 Azure Container Apps 部署方式，但

本機範例並未提供遠端驗證或授權。 `azure.yaml` 請勿原樣發佈，亦不要將範例部署 URL 當作自己的 URL。請按照
遠端部署檢查清單
設定並驗證存取控制，並在佈建之前安排資源清理。
下一步？ [檢查](../../README.md#secure-a-remote-deployment),
HTTP 位址會授權呼叫者使用這些工具嗎？不會。
HTTP 會承載請求；可供遠端存取的伺服器亦需要

## 驗證呼叫者身份，並授權其操作。

**HTTP 伺服器會在本機公開算術工具；單靠 HTTP 並不能保障:** 遠端用戶能安全使用這些工具。請返回
課程練習
或繼續閱讀

最佳做法
。」 [參閱](../../README.md#exercise)
或繼續前往 [最佳做法。](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
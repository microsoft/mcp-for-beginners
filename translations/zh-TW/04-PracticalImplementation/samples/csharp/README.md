# C# 透過 HTTP 的計算機

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 搭配官方 C# SDK 2.4.1。

請使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(執行階段 10.0.15) 和完整的儲存庫複本。SDK 是一組用於建置軟體的工具與
程式庫。自動化測試會與
Module 03 共用一個 helper，因此只複製此目錄並不足夠。

這是 [實作教學課程](../../README.md),
預估需時 60–120 分鐘，不含設定和下載時間。請先完成
[第一個伺服器](../../../03-GettingStarted/01-first-server/README.md) 課程
並學會如何執行 .NET 專案。
你將透過 HTTP 執行計算機、呼叫其工具，並找出
遠端存取所需的其他控制措施。

不同於透過標準輸入/輸出 (`stdio`)，此範例會
在本機透過 HTTP 接聽。網路傳輸本身並不會讓伺服器
適合公開供遠端存取。

此 `src/Calculator` 專案沿用先前範例的算術工具
並新增 `next_five_prime_numbers`。它使用 `ModelContextProtocol.AspNetCore`
來處理 HTTP 要求。其質數檢查 helper 為 private，而非
公開為工具。質數工具接受最大 1,000,000 的起始數字；
較大的值會傳回工具錯誤。負數輸入會從 2 開始搜尋。
每個要求最多檢查 1,000 個候選數，並支援取消，因此
極端輸入不會造成無限搜尋。

這些 [Aspire](https://aspire.dev/get-started/what-is-aspire/) 專案
會協調本機伺服器並提供儀表板。若要直接執行計算機，並不需要
Aspire。

探索功能可讓用戶端了解伺服器支援哪些功能。SDK 會處理
探索和獨立要求：每個要求都會包含通訊協定詳細資料及必要的 HTTP
標頭 `Mcp-Method`/`Mcp-Name` 。標頭是
附加至 HTTP 要求的資訊。目前的通訊協定不會建立
連線層級的工作階段。

## 在不使用 Azure 的情況下建置及測試

從儲存庫根目錄執行：

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

測試會檢查算術運算，並透過迴送 HTTP 使用官方 SDK 用戶端，
連線僅會留在你的電腦上。測試會探索伺服器、列出並呼叫每個
工具，也會檢查錯誤和 HTTP 標頭。測試還會檢查快取欄位，用來
說明用戶端是否可以重複使用結果。伺服器不會公開
資源或提示。

測試套件會直接啟動 `Calculator` ，接著啟動 Aspire AppHost，並
透過其指定的 HTTP 位址重複執行檢查。

如果你使用可攜式 SDK，請將 `DOTNET_HOST_PATH` 設為其可執行檔， `DOTNET_ROOT` 設為其安裝目錄，並將該目錄新增至目前處理序的 `PATH`。Aspire 的子處理序會呼叫 `dotnet`; `DOTNET_ROOT` 單獨並不會選取 SDK 可執行檔。請勿變更全電腦層級的 `PATH`.

預期摘要：

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

若要不透過 Aspire 單獨執行計算機，請在此目錄中使用以下命令：

```shell
dotnet run --project src/Calculator --launch-profile http
```

預設位址為 `http://127.0.0.1:5058/mcp`。伺服器只接受
設定的本機 Host 名稱和位址。 `Origin` 標頭會識別發起瀏覽器要求之頁面的
通訊協定、主機和連接埠。要求
可以省略 `Origin`；若有提供，則必須符合要求的通訊協定和
位址。這是未經驗證的本機示範。在部署至遠端之前，請新增
授權和
適當的來源政策。將 `AllowedHosts` 設為你的部署主機名稱
，而非 `*`.

測試期間請讓終端機保持開啟，並按 Ctrl+C 停止伺服器。如果
連接埠已被佔用，請停止其他處理序或設定不同的
迴送連接埠，然後在用戶端使用相同的連接埠。如果建置回報
SDK 錯誤，請檢查 `dotnet --list-sdks` 是否為必要的 SDK。

## 在本機啟動伺服器

1. 在終端機中，切換至 `04-PracticalImplementation/samples/csharp` 目錄。
1. 執行以下命令以啟動伺服器：

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   此 `http` 設定檔不需要 HTTPS 憑證。若要改用預設的 `https` 設定檔，請先使用以下指令信任 .NET 開發憑證： `dotnet dev-certs https --trust`.

1. 使用終端機中印出的登入連結開啟 Aspire 儀表板。
   在 <strong>資源</strong> 清單中，記下 `calc-mcp`的端點 URL。連接埠
   可能與獨立伺服器的連接埠不同。

   ![Aspire 儀表板的螢幕擷取畫面，顯示正在執行的計算機及其端點。](../../../../../translated_images/zh-TW/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## 使用 MCP Inspector 測試 Streamable HTTP

使用 [Node.js 26.14.0](https://nodejs.org/) 以及
[從原始碼建置的 Inspector CLI](../../README.md#inspector-cli-setup)。在
獨立計算機執行時，開啟第二個 PowerShell 終端機，依照該設定說明設定
`INSPECTOR_CLI` ，然後執行：

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

清單包含五個工具；質數呼叫會傳回 `[11,13,17,19,23]`.
請使用實際的儀表板端點，並附加 `/mcp` （若要測試 Aspire）
如果連線失敗，請確認伺服器正在執行，且
連接埠相符。

## 在 VS Code 中使用 GitHub Copilot Chat 測試

在獨立伺服器執行時，於 VS Code 中選取 Copilot harness。
執行 **Chat: Open Customizations**, 選取 **MCP Servers**, 然後選取 **Add Server**.
選擇 HTTP 伺服器並輸入 `http://127.0.0.1:5058/mcp`。如果出現選項，請選擇
工作區根目錄 `.mcp.json` 目的地，或 **Global** >
**Copilot Global** 以供你的個人設定使用。

或者，將此項目新增至 `mcpServers` 工作區根目錄的
`.mcp.json` 物件，或你的 Copilot 使用者設定。保留任何現有項目；
請參閱 [設定參考資料](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
以取得檔案位置和設定方式：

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

較舊的 `.vscode/mcp.json` 會使用由編輯器管理的 `servers` 格式作為
本機相容性；符合資格的定義可能會轉送至 Copilot，但
Copilot harness 不會直接讀取該檔案。

在聊天中要求「6780 之後的 3 個質數」，若出現提示，請核准工具呼叫。
檢查傳回的值：工具會傳回五個質數，因此
助理必須選取前三個。如果無法使用該工具，請確認
伺服器正在執行，並檢查伺服器在 **MCP Servers**.
中的狀態。僅新增設定並不能確認工具呼叫可正常運作。
你也可以要求提供 111 之後的七個質數，或詢問如何將 24 顆糖果
平均分給三個孩子，並檢查助理使用了哪些工具。

## 考慮部署至 Azure

本機測試不會部署至 Azure，也不會執行即時雲端呼叫。部署
可能會產生費用。在讓此示範可從公開網路存取之前，請設定
授權，並另外驗證雲端行為。

隨附的 `azure.yaml` 說明 Azure Container Apps 部署方式，但
本機範例未提供遠端驗證或授權。
請勿原樣發布，也不要將範例部署 URL 當成自己的 URL。請遵循
這份 [遠端部署檢查清單](../../README.md#secure-a-remote-deployment),
設定並驗證存取控制，並安排在資源
佈建前進行清理。

## 接下來呢？

**請確認：:** HTTP 位址是否授權呼叫者使用這些工具？否。
HTTP 負責傳送要求；可從遠端存取的伺服器也需要
驗證呼叫者身分，並授權其執行操作。

HTTP 伺服器會在本機公開算術工具；僅有 HTTP 並不能保護
遠端使用者免於風險。返回 [課程練習](../../README.md#exercise)
或繼續閱讀 [最佳做法](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
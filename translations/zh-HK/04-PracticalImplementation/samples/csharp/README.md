# C# 透過 HTTP 執行計算機

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 及官方 C# SDK 2.4.1 為目標。

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(執行階段 10.0.15) 以及完整的儲存庫複本。SDK 是一套用來
建置軟件的工具和程式庫。自動化測試會與
Module 03 共用一個 helper，因此單獨複製此目錄並不足夠。

這是 [實作課程](../../README.md),
中的其中一個選項，預計需時 60–120 分鐘，不包括設定和下載時間。請先完成
[第一個伺服器](../../../03-GettingStarted/01-first-server/README.md) 課程
並學習如何執行 .NET 專案。
你會透過 HTTP 執行計算機、呼叫其工具，並找出
遠端存取所需的額外控制措施。

與透過標準輸入/輸出 (`stdio`)啟動的伺服器不同，這個範例
會透過 HTTP 在本機接收連線。網絡傳輸本身並不代表伺服器
可以安全地公開供遠端存取。

此 `src/Calculator` 專案重用先前範例的算術工具
並新增 `next_five_prime_numbers`。它使用 `ModelContextProtocol.AspNetCore`
處理 HTTP 要求。其質數檢查 helper 是私有的，不會
公開為工具。質數工具接受最大為 1,000,000 的起始數字；
較大的數值會傳回工具錯誤。負數輸入會從 2 開始搜尋。
每個要求最多檢查 1,000 個候選數字，並支援取消，因此
極端輸入不會導致無止境的搜尋。

這些 [Aspire](https://aspire.dev/get-started/what-is-aspire/) 專案
會協調本機伺服器並提供儀表板。執行計算機本身並不需要
Aspire。

探索功能讓用戶端得知伺服器支援哪些功能。SDK 會處理
探索和各自獨立的要求：每個要求都會帶有協定詳細資料及
所需的 HTTP `Mcp-Method`/`Mcp-Name` 標頭。標頭是
附加在 HTTP 要求上的資訊。現行協定不會建立
連線層級的工作階段。

## 無須 Azure 即可建置及測試

在儲存庫根目錄執行：

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

測試會檢查算術運算，並透過迴路位址 HTTP 使用官方 SDK 用戶端，
連線只會留在你的電腦上。測試會探索伺服器、列出並呼叫每個
工具，以及檢查錯誤和 HTTP 標頭。測試亦會檢查快取欄位，這些欄位
說明用戶端是否可以重用結果。伺服器不會公開
資源或提示。

測試套件會直接啟動 `Calculator` ，然後啟動 Aspire AppHost，並
透過其獲指派的 HTTP 位址重複進行檢查。

如果你使用可攜式 SDK，請將 `DOTNET_HOST_PATH` 設為其執行檔， `DOTNET_ROOT` 設為其安裝目錄，並將該目錄放在目前程序的 `PATH`之前。Aspire 的子程序會呼叫 `dotnet`; `DOTNET_ROOT` 本身不會選取 SDK 執行檔。請勿變更全機範圍的 `PATH`.

預期摘要：

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

若要不使用 Aspire、只執行計算機，請在此目錄執行以下命令：

```shell
dotnet run --project src/Calculator --launch-profile http
```

預設位址為 `http://127.0.0.1:5058/mcp`。伺服器只接受已
設定的本機 Host 名稱和位址。 `Origin` 標頭會識別
發起瀏覽器要求之頁面的配置、主機和連接埠。要求
可以省略 `Origin`；如有提供，則必須符合要求的配置和
位址。這是未經驗證的本機示範。部署至遠端之前，請加入
授權以及
適當的來源政策。將 `AllowedHosts` 設為你的部署主機名稱，
而不是 `*`.

測試期間請保持終端機開啟，並按 Ctrl+C 停止伺服器。如果
連接埠已被佔用，請停止另一個程序或設定其他
迴路位址連接埠，然後在用戶端使用相同的連接埠。如果建置時出現
SDK 錯誤，請檢查 `dotnet --list-sdks` 是否為所需的 SDK。

## 在本機啟動伺服器

1. 在終端機中，切換至 `04-PracticalImplementation/samples/csharp` 目錄。
1. 執行以下命令以啟動伺服器：

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   此 `http` 設定檔不需要 HTTPS 憑證。如要改用預設的 `https` 設定檔，請先使用以下命令信任 .NET 開發憑證 `dotnet dev-certs https --trust`.

1. 使用終端機中顯示的登入連結開啟 Aspire 儀表板。
   在 <strong>資源</strong> 清單中，記下 `calc-mcp`的端點 URL。其連接埠
   可能與獨立伺服器的連接埠不同。

   ![Aspire 儀表板螢幕截圖，顯示正在執行的計算機及其端點。](../../../../../translated_images/zh-HK/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## 使用 MCP Inspector 測試 Streamable HTTP

使用 [Node.js 26.14.0](https://nodejs.org/) 及
[從原始碼建置的 Inspector CLI](../../README.md#inspector-cli-setup)。在
獨立計算機執行期間，開啟第二個 PowerShell 終端機，按照該設定的說明設定
`INSPECTOR_CLI` ，然後執行：

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

列出的內容包含五個工具；質數呼叫會傳回 `[11,13,17,19,23]`.
請使用實際的儀表板端點，並在後面加上 `/mcp` 以測試 Aspire
。如果連線失敗，請確認伺服器正在執行，而且
連接埠相符。

## 在 VS Code 中使用 GitHub Copilot Chat 測試

在獨立伺服器執行期間，於 VS Code 中選取 Copilot harness。
執行 **Chat: Open Customizations**, 選取 **MCP Servers**, 然後選取 **Add Server**.
選擇 HTTP 伺服器並輸入 `http://127.0.0.1:5058/mcp`。選擇
工作區根目錄 `.mcp.json` 作為提供的目的地，或選擇 **Global** >
**Copilot 全域** 作為你的個人設定。

或者，將以下項目加入工作區根目錄的 `mcpServers` 物件，
`.mcp.json` 或你的 Copilot 使用者設定。保留任何現有項目；
請參閱 [設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
以了解檔案位置和設定方式：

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

較舊的 `.vscode/mcp.json` 會使用由編輯器管理的 `servers` 格式進行
本機相容性；符合資格的定義可能會轉送至 Copilot，但
Copilot harness 不會直接讀取該檔案。

在聊天中要求「6780 之後的 3 個質數」，並在出現
提示時批准工具呼叫。檢查傳回的數值：工具會傳回五個質數，因此
助理必須選取首三個。如果無法使用該工具，請確認
伺服器正在執行，並檢查伺服器在 **MCP Servers**.
中的狀態。
僅加入設定並不能確認工具呼叫能正常運作。
你也可以要求提供 111 之後的七個質數，或詢問如何將 24 粒糖果

## 平均分給三個小朋友，然後查看助理使用了哪些工具。

考慮部署至 Azure
本機測試不會部署至 Azure，亦不會進行即時雲端呼叫。部署可能會產生費用。
公開此示範供他人存取前，請先設定授權，並另外驗證雲端行為。

隨附的 `azure.yaml` 說明 Azure Container Apps 部署方式，但
本機範例不提供遠端驗證或授權。
請勿原樣發布，也不要將範例部署 URL 當作自己的 URL。請按照
以下 [遠端部署檢查清單](../../README.md#secure-a-remote-deployment),
設定並驗證存取控制，並在佈建資源前安排清理資源。
然後才進行佈建。

## 下一步？

**請檢查：:** HTTP 位址是否授權呼叫者使用這些工具？否。
HTTP 負責傳送要求；可從遠端存取的伺服器亦需要
驗證呼叫者身分，並授權其執行操作。

HTTP 伺服器會在本機公開算術工具；單靠 HTTP 並不能保障
遠端使用者的安全。返回 [課程練習](../../README.md#exercise)
或繼續閱讀 [最佳做法](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
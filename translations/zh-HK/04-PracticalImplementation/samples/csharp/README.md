# C# HTTP 計算機

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 為目標，並使用官方 C# SDK 2.4.1。

使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(執行階段 10.0.15) 及完整複製的儲存庫。SDK 是一組用於建構軟件的工具及
程式庫。自動化測試與 Module 03 共用一個輔助程式，因此單獨複製此目錄並不足夠。
因此單獨複製此目錄並不足夠。

這是 [實作課程中的其中一個選項](../../README.md),
，預計需時 60 至 120 分鐘，不包括設定及下載時間。請先完成
[第一個伺服器](../../../03-GettingStarted/01-first-server/README.md) 課程
並學習如何執行 .NET 專案。
你將透過 HTTP 執行計算機、呼叫其工具，並找出
遠端存取所需的額外控制措施。

與透過標準輸入/輸出 (`stdio`)啟動的伺服器不同，此範例
會在本機透過 HTTP 監聽。網絡傳輸本身並不會令伺服器
適合公開供遠端存取。

此 `src/Calculator` 專案重用先前範例的算術工具
並加入 `next_five_prime_numbers`。它使用 `ModelContextProtocol.AspNetCore`
處理 HTTP 請求。其質數檢查輔助程式是私有的，而非
公開為工具。

這些 [Aspire](https://aspire.dev/get-started/what-is-aspire/) 專案
會協調本機伺服器並提供儀表板。直接執行計算機
並不需要 Aspire。

探索功能讓用戶端了解伺服器支援哪些功能。SDK 會處理
探索及獨立請求：每個請求都會帶有通訊協定詳細資料，以及所需的 HTTP
標頭。標頭是附加於 HTTP 請求的資料。 `Mcp-Method`/`Mcp-Name` 附加於 HTTP 請求的資料。
目前的通訊協定不會建立連線層級的工作階段。
目前的通訊協定不會建立連線層級的工作階段。

## 無需 Azure 的建置及測試

在儲存庫根目錄執行：

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

測試會檢查算術運算，並使用官方 SDK 用戶端透過迴送 HTTP 連線，
連線只會留在你的電腦上。測試會探索伺服器、列出並呼叫每個
工具，以及檢查錯誤和 HTTP 標頭。測試亦會檢查快取欄位，這些欄位
會說明用戶端能否重用結果。伺服器不會公開資源
或提示。

測試套件會直接啟動 `Calculator` ，然後啟動 Aspire AppHost，並
透過其指派的 HTTP 地址重複進行檢查。

如果你使用可攜式 SDK，請將 `DOTNET_HOST_PATH` 設為其可執行檔， `DOTNET_ROOT` 設為其安裝目錄，並將該目錄加到目前處理程序的 `PATH`。Aspire 的子處理程序會單獨呼叫 `dotnet`; `DOTNET_ROOT` ，本身不會選取 SDK 可執行檔。請勿變更整部電腦的 `PATH`.

預期摘要：

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

若要不透過 Aspire 單獨執行計算機，請在此目錄中使用以下命令：

```shell
dotnet run --project src/Calculator --launch-profile http
```

預設地址為 `http://127.0.0.1:5058/mcp`。伺服器只接受已
設定的本機 Host 名稱及地址。 `Origin` 標頭會識別頁面的
通訊協定、主機及連接埠；這些資料來自發起瀏覽器請求的頁面。請求
可以省略 `Origin`；若有提供，則必須與請求的通訊協定及地址相符。
這是一個未經驗證的本機示範。部署至遠端之前，請加入授權及
合適的來源政策。將
設為你的部署主機名稱， `AllowedHosts` 而非
。 `*`.

測試期間請保持終端機開啟，並按 Ctrl+C 停止伺服器。如果
連接埠已被佔用，請停止另一個程序或設定不同的
迴送連接埠，並在用戶端使用相同連接埠。如果建置時出現
SDK 錯誤，請檢查 `dotnet --list-sdks` 是否為所需的 SDK。

## 在本機啟動伺服器

1. 在終端機中，前往 `04-PracticalImplementation/samples/csharp` 目錄。
1. 執行以下命令以啟動伺服器：

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   此 `http` 設定檔不需要 HTTPS 憑證。若要改用預設的 `https` 設定檔，請先使用以下命令信任 .NET 開發憑證： `dotnet dev-certs https --trust`.

1. 使用終端機中列出的登入連結開啟 Aspire 儀表板。
   在 **Resources** 清單中，記下 `calc-mcp`的端點 URL。其連接埠
   可能與獨立伺服器所用的連接埠不同。

   ![Aspire 儀表板的螢幕截圖，顯示正在執行的計算機及其端點。](../../../../../translated_images/zh-HK/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## 使用 MCP Inspector 測試 Streamable HTTP

使用 [Node.js 26.14.0](https://nodejs.org/) 及
[從原始碼建置的 Inspector CLI](../../README.md#inspector-cli-setup)。在
獨立計算機執行期間，開啟第二個 PowerShell 終端機，按該設定說明設定
`INSPECTOR_CLI` ，然後執行：

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

清單包含五個工具；質數呼叫會傳回 `[11,13,17,19,23]`.
使用實際的儀表板端點，並附加 `/mcp` （若要測試 Aspire）
。如果連線失敗，請確認伺服器正在執行，而且
連接埠相符。

## 在 VS Code 中使用 GitHub Copilot Chat 測試

在獨立伺服器執行期間，於 VS Code 中選取 Copilot harness。
執行 **Chat: Open Customizations**, ，選取 **MCP Servers**, ，然後選取 **Add Server**.
。選擇 HTTP 伺服器並輸入 `http://127.0.0.1:5058/mcp`。選擇
workspace-root `.mcp.json` 作為目的地（如有此選項），或選擇 **Global** >
**Copilot Global** 以套用至你的個人設定。

另外，你亦可將此項目加入工作區根目錄的 `mcpServers` 物件，
`.mcp.json` 或加入 Copilot 使用者設定。請保留任何現有項目；
檔案位置及設定方法請參閱 [設定參考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
：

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

較舊的 `.vscode/mcp.json` 會使用由編輯器管理的 `servers` 格式來支援
本機相容性；符合條件的定義可能會轉送至 Copilot，但
Copilot harness 不會直接讀取該檔案。

在聊天中要求「6780 之後的 3 個質數」，並在系統提示時批准工具呼叫。
檢查傳回的數值：工具會傳回五個質數，因此
助理必須選取首三個。如果無法使用該工具，請確認伺服器正在執行，並檢查伺服器在
中的狀態 **MCP Servers**.
單是新增設定，並不能確認工具呼叫能正常運作。
你亦可要求列出 111 之後的七個質數，或詢問如何把 24 粒糖平均分給三名小朋友，然後檢查助理使用了哪些工具。
然後檢查助理使用了哪些工具。

## 考慮部署至 Azure

本機測試不會部署至 Azure，也不會進行即時雲端呼叫。部署
可能會產生費用。讓此示範可從公開網絡存取之前，請先設定授權，
並另外驗證雲端行為。

隨附的 `azure.yaml` 說明 Azure Container Apps 部署方式，但
本機範例沒有提供遠端驗證或授權。
請勿原樣發布，亦不要把範例部署 URL 當作自己的 URL。請依照
這份 [遠端部署檢查清單](../../README.md#secure-a-remote-deployment),
設定並驗證存取控制，並在佈建資源之前安排好資源清理。
佈建資源。

## 下一步

**請查看:** HTTP 地址是否會授權呼叫者使用這些工具？不會。
HTTP 負責傳送請求；可從遠端存取的伺服器亦需要
驗證呼叫者的身份，並授權其操作。

HTTP 伺服器會在本機公開算術工具；單靠 HTTP 並不能保障
這些工具可供遠端用戶安全使用。請返回 [課程練習](../../README.md#exercise)
，或繼續閱讀 [最佳做法](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
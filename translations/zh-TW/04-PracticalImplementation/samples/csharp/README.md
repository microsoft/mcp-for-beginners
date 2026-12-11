# C# 透過 HTTP 使用的計算機

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 以及官方 C# SDK 2.4.1 為目標。

請使用 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(執行階段 10.0.15) 以及完整的儲存庫複本。SDK 是一組用來建置軟體的工具和
程式庫。自動化測試會與
Module 03 共用輔助程式，因此只複製此目錄並不足夠。

這是 [實作實務課程](../../README.md),
中的一個選項，預估需要 60–120 分鐘，不含設定和下載時間。請先完成
[第一個伺服器](../../../03-GettingStarted/01-first-server/README.md) 課程
並了解如何執行 .NET 專案。
你將透過 HTTP 執行計算機、呼叫其工具，並辨識遠端存取所需的
額外控制措施。

不同於透過標準輸入/輸出啟動的伺服器 (`stdio`)，此範例
會在本機透過 HTTP 接聽。網路傳輸本身不會讓伺服器
適合公開供遠端存取。

此 `src/Calculator` 專案重複使用先前範例中的算術工具
並新增 `next_five_prime_numbers`。它使用 `ModelContextProtocol.AspNetCore`
來處理 HTTP 要求。其質數檢查輔助程式是私有的，而非
公開為工具。

這些 [Aspire](https://aspire.dev/get-started/what-is-aspire/) 專案
會協調本機伺服器並提供儀表板。直接執行計算機並不
需要 Aspire。

探索功能可讓用戶端了解伺服器支援哪些功能。SDK 會處理
探索和獨立要求：每個要求都會攜帶通訊協定詳細資料及
必要的 HTTP `Mcp-Method`/`Mcp-Name` 標頭。標頭是
附加在 HTTP 要求上的資訊。目前的通訊協定不會建立
連線層級的工作階段。

## 不使用 Azure 進行建置與測試

在儲存庫根目錄執行：

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

測試會檢查算術功能，並透過迴環 HTTP 使用官方 SDK 用戶端，
連線僅限於你的電腦。測試會探索伺服器、列出並呼叫每個
工具，也會檢查錯誤和 HTTP 標頭。它們還會檢查快取欄位，這些欄位
描述用戶端是否可以重複使用結果。伺服器不會公開
資源或提示。

測試套件會直接啟動 `Calculator` ，接著啟動 Aspire AppHost，並
透過指派給它的 HTTP 位址重複執行檢查。

如果你使用的是可攜式 SDK，請將 `DOTNET_HOST_PATH` 設為其可執行檔， `DOTNET_ROOT` 設為其安裝目錄，並將該目錄加到目前程序的 `PATH`前面。Aspire 的子程序會呼叫 `dotnet`; `DOTNET_ROOT` 本身不會選取 SDK 可執行檔。請勿變更整台電腦的 `PATH`.

預期摘要：

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

若要不使用 Aspire，單獨執行計算機，請在此目錄中使用以下命令：

```shell
dotnet run --project src/Calculator --launch-profile http
```

預設位址為 `http://127.0.0.1:5058/mcp`。伺服器只接受
已設定的本機 Host 名稱和位址。 `Origin` 標頭會識別
發起瀏覽器要求之頁面的配置、主機和連接埠。要求
可以省略 `Origin`；若有提供，則必須符合要求的配置和
位址。這是一個未經驗證的本機示範。部署至遠端之前，請新增
授權和
適當的來源政策。將 `AllowedHosts` 設為你的部署主機名稱，
而不是 `*`.

測試期間請保持終端機開啟，並按 Ctrl+C 停止伺服器。如果
連接埠已被占用，請停止其他程序或設定不同的
迴環連接埠，然後在用戶端使用相同的連接埠。如果建置時回報
SDK 錯誤，請確認 `dotnet --list-sdks` 是否為必要的 SDK。

## 在本機啟動伺服器

1. 在終端機中，切換至 `04-PracticalImplementation/samples/csharp` 目錄。
1. 執行以下命令以啟動伺服器：

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   此 `http` 設定檔不需要 HTTPS 憑證。若要改用預設的 `https` 設定檔，請先使用以下命令信任 .NET 開發憑證 `dotnet dev-certs https --trust`.

1. 使用終端機中列印的登入連結開啟 Aspire 儀表板。
   在 <strong>資源</strong> 清單中，記下 `calc-mcp`的端點 URL。連接埠
   可能與獨立伺服器的連接埠不同。

   ![Aspire 儀表板的螢幕擷圖，顯示正在執行的計算機及其端點。](../../../../../translated_images/zh-TW/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## 使用 MCP Inspector 測試 Streamable HTTP

請使用 [Node.js 26.14.0](https://nodejs.org/) 和
[從原始碼建置的 Inspector CLI](../../README.md#inspector-cli-setup)。在
獨立計算機執行時，開啟第二個 PowerShell 終端機，依照該設定說明將
`INSPECTOR_CLI` 設為相應值，然後執行：

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

列出的工具共有五個；質數呼叫會傳回 `[11,13,17,19,23]`.
請使用實際的儀表板端點，並在其後附加 `/mcp` 以測試 Aspire
。如果連線失敗，請確認伺服器正在執行，且
連接埠相符。

## 在 VS Code 中使用 GitHub Copilot Chat 測試

在獨立伺服器執行時，於 VS Code 中選取 Copilot 執行環境。
執行 **Chat: 開啟自訂項目**, 選取 **MCP 伺服器**, 接著選取 <strong>新增伺服器</strong>.
選擇 HTTP 伺服器並輸入 `http://127.0.0.1:5058/mcp`。選擇
工作區根目錄 `.mcp.json` 目的地（如有提供），或選擇 <strong>全域</strong> >
**Copilot 全域** 作為你的個人設定。

或者，將此項目新增至工作區根目錄的 `mcpServers` 物件
`.mcp.json` 或 Copilot 使用者設定中。保留任何現有項目；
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

較舊的 `.vscode/mcp.json` 會使用編輯器管理的 `servers` 格式，用於
本機相容性；符合資格的定義可能會轉送至 Copilot，但
Copilot 執行環境不會直接讀取該檔案。

在聊天中，要求「6780 之後的 3 個質數」，並在出現提示時核准工具呼叫。
檢查傳回的值：工具會傳回五個質數，因此
助理必須選取前三個。如果無法使用該工具，請確認
伺服器正在執行，並檢查 **MCP 伺服器**.
中的伺服器狀態。
僅新增設定並不能確認工具呼叫能正常運作。
你也可以要求列出 111 之後的七個質數，或詢問如何將 24 顆糖果

## 平均分給三個小孩，並檢視助理使用了哪些工具。

考慮部署至 Azure
本機測試不會部署至 Azure，也不會執行即時雲端呼叫。部署
可能會產生費用。請在讓此示範可從公開網路存取之前設定授權，

並另外驗證雲端行為。 `azure.yaml` 隨附的
說明 Azure Container Apps 部署方式，但
本機範例不提供遠端驗證或授權。
請勿原樣發布，也不要將範例部署 URL 當成自己的網址。請依照 [遠端部署檢查清單](../../README.md#secure-a-remote-deployment),
設定並驗證存取控制，並在
佈建資源之前安排清理作業。

## 接下來呢？

**請確認：:** HTTP 位址是否代表呼叫者獲准使用這些工具？不是。
HTTP 負責傳送要求；可從遠端存取的伺服器也需要
驗證呼叫者並授權其操作。

HTTP 伺服器會在本機公開算術工具；單靠 HTTP 並不能保護
這些工具免於遭遠端使用者存取。請返回 [課程練習](../../README.md#exercise)
或繼續閱讀 [最佳實務](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 在本機測試 .NET 範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用官方 C# SDK 2.4.1。

## 你將學到什麼

將這份選讀的進階參考資料搭配
[測試與偵錯](../../08-testing/README.md).
這是該課程 45–90 分鐘預估時間的一部分，不含設定時間。
你將建置範例、對五個伺服器執行一次本機檢查，並辨別
工具結果與對即時模型的測試結果。

## 必要條件

完成 [.NET 第一個伺服器](../../01-first-server/solution/dotnet/README.md).
如需複習用戶端、工具和傳輸方式，請參閱
[核心概念](../../../01-CoreConcepts/README.md).
使用完整的儲存庫複本、PowerShell 7，以及
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(執行階段 10.0.15)。只有執行階段無法建置範例。

如果 SDK 不在 `PATH`，請將 `DOTNET_HOST_PATH` 設為其 `dotnet`
可執行檔，並將 `DOTNET_ROOT` 設為其安裝目錄。

## 檢查的運作方式

「 <em>冒煙測試</em> 」會端對端檢查幾項基本操作。這項測試會啟動
已編譯的 Debug 組件 (DLL)，探索各伺服器的功能，並
呼叫其工具。本機替身會回應模型要求；不需要雲端
認證。

## 建置與執行

### 步驟 1：建置範例

在儲存庫根目錄執行此 PowerShell 區塊：

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### 步驟 2：執行冒煙測試

在同一個終端機中執行：

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

成功執行時，最後兩行會是：

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

如果 PowerShell 找不到 SDK，請執行 `& $dotnet --list-sdks` 並尋找
`10.0.404`。如果找不到 DLL，請在儲存庫根目錄重新執行步驟 1：
執行器會尋找 `bin/Debug/net10.0`，而不是 Release 組建。

## 測試涵蓋的內容

用戶端要求 `2026-07-28` ，不會退回使用較舊版本。
它會使用 `server/discover` 了解各伺服器支援的功能， `tools/list`
列出其工具，並使用 `tools/call` 呼叫各工具。測試也會檢查
結果類型、快取資訊、可重複的排序，以及不支援的
版本錯誤 (`-32022`)。HTTP 要求會攜帶自己的路由資訊；
不需要舊式初始化交握或工作階段標頭。

算術單元測試會直接檢查計算器，包括質數
和除以零的情況。基本用戶端必須輸出 `Result: Sum 4`。至於
模型用戶端，替身會要求呼叫 `add`；若未經互動式核准，
用戶端會在將呼叫傳送至 MCP 伺服器前予以拒絕。

執行器也會在暫存專案中編譯實際的 `02-client/client_example_csharp.cs`
，並使用真正的 stdio 伺服器執行。

三項合約檢查會固定 SDK 行為，避免版本升級造成變更。
每項檢查都會執行程序內伺服器和用戶端，並讀取線路上的 JSON：

- **協定固定檢查.** 將 `McpClientOptions.ProtocolVersion` 設為
  `2026-07-28` 的用戶端會在每個要求的 `_meta`中傳送該版本。若伺服器
  僅支援 `2025-11-25`，用戶端會失敗，而不會退回使用
  `initialize`.
- **可為 null 的結構化輸出.** 工具輸出 `null` 結構描述要求的
  成員會以 `null`寫入，而純量 `null` 結果會被
  接受。不允許 `null` 的結構描述會拒絕該結果。
- **帶註解的內容.** 內容 `annotations` (的對象和優先順序) 以及
  資源連結 `icons` 都會往返傳遞。未知的對象角色會遭到拒絕。

可為 null 和帶註解的檢查在 C# SDK 2.4.0 中會失敗，該版本會捨棄
必要的 `null` 成員，並針對帶註解的內容傳回 `-32603` 。版本
2.4.1 修正了這兩個問題。

這些伺服器會公布工具，而非資源或提示。測試套件不會
檢查即時雲端呼叫、Docker、部署、互動式編輯器或原生
預先編譯發佈 (建置獨立可執行檔).
不需要認證或會產生費用的服務。

## Inspector CLI 檢查

若要自行檢查個別結果，請使用 Node.js 26.14.0 LTS 和
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
此選用步驟與 SDK 測試分開。

傳入 `--protocol-era modern` 以測試本課程的協定。請啟動
已編譯的 DLL，而非 `dotnet run` ，避免建置輸出出現在連線
上。如果你的套件登錄檔沒有指定版本的 Inspector，請使用相符的原始碼發行版本，而非較舊版本。
。

請依照 [Inspector 原始碼建置指南](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
完成版本檢查。在該 PowerShell 工作階段中， `$inspector` 會保存
已建置 CLI 檔案的絕對路徑。返回此儲存庫的根目錄，
接著列出第一個伺服器的工具，並呼叫 `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

清單會包含 `add`；呼叫會傳回文字 `Sum 6`。若要使用 HTTP，請先啟動
HTTP 範例，並將可執行檔和 DLL 引數替換為
`http://127.0.0.1:3001/mcp --transport http`。使用工具名稱 `add_numbers`;
其結果文字為 `6`。CLI 的 JSON 輸出會將工具資料包裝在 `result`.
這些命令不會檢查互動式 Inspector UI。

## 原生相依性掃描

若要檢查專案及其相依套件，請使用與步驟 1 相同的
PowerShell 工作階段：

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

除了檢查器的結束代碼，也要閱讀其輸出。即使命令成功，仍可能
回報有漏洞的套件；若無法連線至公告來源，也不代表掃描結果
沒有問題。

## 確認你是否理解

為什麼模擬的模型呼叫不會執行工具？測試未經
互動式核准，因此用戶端會拒絕提議的呼叫。

## 摘要與下一步

本機檢查會將真正的用戶端連接至範例，而不會呼叫即時
模型。返回 [測試與偵錯](../../08-testing/README.md) ，以
為自己的伺服器選擇一項檢查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
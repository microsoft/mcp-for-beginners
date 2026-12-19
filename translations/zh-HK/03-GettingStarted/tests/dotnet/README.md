# 在本機測試 .NET 範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用官方 C## SDK 2.4.1。

## 你會學到甚麼

將這份可選的進階參考資料與
[測試與偵錯](../../08-testing/README.md).
一同使用。這部分計入該課程預計的 45–90 分鐘，設置時間除外。
你會建置範例，在五個伺服器上執行一次本機檢查，並分辨
工具結果與對即時模型進行的測試。

## 先決條件

請先完成 [.NET 第一個伺服器](../../01-first-server/solution/dotnet/README.md).
如要重溫用戶端、工具和傳輸方式，請參閱
[核心概念](../../../01-CoreConcepts/README.md).
請使用完整的儲存庫複本、PowerShell 7，以及
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(執行階段 10.0.15)。單靠執行階段無法建置範例。

如果 SDK 不在 `PATH`，請將 `DOTNET_HOST_PATH` 設為其 `dotnet`
可執行檔，並將 `DOTNET_ROOT` 設為其安裝目錄。

## 檢查的運作方式

「 <em>基本測試</em> 」會端對端檢查幾項必要操作。這項測試會啟動
已編譯的 Debug 組件 (DLL)，探索每個伺服器的功能，並
呼叫其工具。本機替代程式會回應模型請求；毋須雲端
憑證。

## 建置及執行

### 步驟 1：建置範例

在儲存庫根目錄執行以下 PowerShell 區塊：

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

### 步驟 2：執行基本測試

在同一個終端機執行：

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

成功執行時，最後兩行會是：

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

如果 PowerShell 找不到 SDK，請執行 `& $dotnet --list-sdks` 並查看
`10.0.404`。如果缺少 DLL，請在儲存庫根目錄重新執行步驟 1：
執行程式會尋找 `bin/Debug/net10.0`，而不是 Release 建置。

## 測試涵蓋範圍

用戶端會要求 `2026-07-28` 而不會退回使用較舊版本。
它會使用 `server/discover` 了解每個伺服器支援的功能， `tools/list`
列出其工具，並 `tools/call` 呼叫每個工具。測試亦會檢查
結果類型、快取資訊、可重複的排序，以及不支援
版本時的錯誤 (`-32022`)。HTTP 請求會包含各自的路由資訊；
毋須使用舊式初始化交握或工作階段標頭。

算術單元測試會直接檢查計算器，包括質數
和除以零的情況。基本用戶端必須輸出 `Result: Sum 4`。至於
模型用戶端，替代程式會要求呼叫 `add`；在沒有互動式核准的情況下，
用戶端會在將呼叫傳送至 MCP 伺服器之前拒絕該呼叫。

執行程式亦會在暫存專案中編譯實際的 `02-client/client_example_csharp.cs`
，並使用真正的 stdio 伺服器執行。

三項合約檢查會固定 SDK 的行為，以防升級版本時出現變化。
每項檢查都會執行同一程序內的伺服器和用戶端，並讀取網絡上的 JSON：

- **固定協定版本.** 將 `McpClientOptions.ProtocolVersion` 設為
  `2026-07-28` 的用戶端會在每個請求的 `_meta`中傳送該版本。面對只支援
  的伺服器時， `2025-11-25`用戶端會失敗，而不會退回使用
  `initialize`.
- **可為空的結構化輸出.** 工具輸出的 `null` 成員若是
  結構描述所要求，會以 `null`形式寫入；純量 `null` 結果則會被
  接受。不允許 `null` 的結構描述會拒絕該結果。
- **帶註釋的內容.** 內容的 `annotations` (audience and priority) 及
  resource-link `icons` 會往返傳遞。未知的 audience 角色會被拒絕。

可為空和帶註釋的檢查在 C# SDK 2.4.0 上會失敗；該版本捨棄了
必要的 `null` 成員，並為帶註釋的內容傳回 `-32603` 。版本
2.4.1 修正了這兩個問題。

這些伺服器會宣告工具，而不會宣告資源或提示。測試套件不會
檢查即時雲端呼叫、Docker、部署、互動式編輯器或原生
預先編譯發佈 (建置獨立可執行檔).
毋須憑證或收費服務。

## Inspector CLI 檢查

如要自行檢查個別結果，請使用 Node.js 26.14.0 LTS 和
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
這個可選步驟與 SDK 測試分開進行。

傳入 `--protocol-era modern` 以測試本課程所用的協定。請啟動
已編譯的 DLL，而不是 `dotnet run` ，以免建置輸出出現在連線
中。如果你的登錄檔沒有指定版本的 Inspector，請使用相符的原始碼版本，而非較舊版本。
。

請按照 [Inspector 原始碼建置指南](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
完成版本檢查。在該 PowerShell 工作階段中， `$inspector` 會儲存
已建置 CLI 檔案的絕對路徑。返回此儲存庫的根目錄，
然後列出第一個伺服器的工具並呼叫 `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

清單會包含 `add`；呼叫會傳回文字 `Sum 6`。如要使用 HTTP，請先啟動
HTTP 範例，並將可執行檔及 DLL 引數替換為
`http://127.0.0.1:3001/mcp --transport http`。請使用工具名稱 `add_numbers`;
；其結果文字為 `6`。CLI 的 JSON 輸出會將工具資料包裝在 `result`.
這些指令不會檢查互動式 Inspector 介面。

## 原生相依項目掃描

如要檢查專案及其相依套件，請使用與步驟 1 相同的
PowerShell 工作階段：

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

除了結束代碼，也請查看掃描器輸出。即使指令成功，仍可能
回報有漏洞的套件；無法取得安全公告來源不代表掃描結果
沒有問題。

## 檢查你是否理解

為甚麼模擬的模型呼叫不會執行工具？測試在沒有互動式核准的情況下執行，
因此用戶端會拒絕所建議的呼叫。

## 摘要及下一步

本機檢查會將真正的用戶端連接至範例，而不會呼叫即時
模型。請返回 [測試與偵錯](../../08-testing/README.md) ，以
選擇一項適用於你自己的伺服器的檢查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
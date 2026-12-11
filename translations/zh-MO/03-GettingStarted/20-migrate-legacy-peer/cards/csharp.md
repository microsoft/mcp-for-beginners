# C# 遷移指南

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南將 C# MCP 對等端從 2025-11-25 修訂版遷移至
2026-07-28，並使用官方 C# SDK 2.4.1。內容涵蓋 2.4.0 至 2.4.1 的
修補版本、無狀態 HTTP、以探索為先的用戶端、已棄用 API，以及
Tasks 擴充功能的位置。

## 選擇程式庫

- **官方 SDK.** 使用 C# SDK 2.4.1、.NET SDK 10.0.404 (執行階段 10.0.15),
  為目標版本 `net10.0`。C# 在
  [SDK 清單](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 中屬於第 1 級：主機、依賴項注入及 stdio。
  - `ModelContextProtocol.AspNetCore` 2.4.1：Streamable HTTP 伺服器
    (`WithHttpTransport` 及 `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 會透過這兩個套件引入。
- **一個套件，支援兩個修訂版本.** 與 Java 不同，這裡沒有獨立的「modern」
  套件。你可以透過伺服器上的 `ProtocolVersion` 和
  用戶端選項來選擇修訂版本。

## 從 2.4.0 升級至 2.4.1

[2.4.1 版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
於 2026-12-04 發佈。這是序列化修補，而非協定變更。
[比較檢視](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
不會涉及用戶端的探索或協商程式碼。共有三項變更：

- **註解內容
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  在 2.4.0 中，包含 `annotations` 以及帶有資源連結的內容 `icons`
  無法序列化。用戶端收到 `-32603` 「發生錯誤。」2.4.1
  已修正此問題。
- **空值屬性
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  預設序列化器選項現在會寫入 `null` 使用者定義的屬性，
  在 `structuredContent` 以及用戶端傳送的工具引數中。協定
  類型仍會省略空值成員。Tasks 伺服器現在一律會寫入 `ttlMs`
  (`null` 表示不設上限)，而 2.4.0 Tasks 用戶端無法讀取
  `"ttlMs": null`。請先升級 Tasks 用戶端，或為儲存庫設定有限的
  `DefaultTimeToLive`.
- **Sampling 媒體
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling 的影像和音訊資料不再重複進行 base64 編碼。

這些變更都不會影響本課程範例所呼叫的內容。每個 C# 範例
均以 `0 Warning(s)` 和 `0 Error(s)` 建置，並在這兩個
版本上通過測試套件。
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) 中的合約檢查
證明了這兩項修正。在 2.4.0 上，這些檢查會因正確原因而失敗：

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## 伺服器：無狀態 HTTP 為預設設定

`HttpServerTransportOptions.SessionMode` 預設為
`HttpServerSessionMode.Stateless` （截至 2026-07-28） (SEP-2567). `Stateless` 是
基於 `SessionMode`: `Stateless = true` 而提供的便利屬性。
`HttpServerSessionMode.Stateless`。本課程範例會明確設定此屬性，讓
意圖一目了然：

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 請求 | `initialize` 用戶端 |
| --- | --- | --- |
| `Stateless` (預設值) | 每個請求都會獨立處理。不會 `Mcp-Session-Id`；GET、DELETE 及 `/sse` 均已停用。 | 沒有工作階段；每個請求各自獨立。 |
| `Stateful` | 會以 `-32022`拒絕，因此支援雙路徑的用戶端會降級。 | 取得工作階段。 |
| `StatefulForInitializeClients` | 在同一端點上逐個請求處理。 | 取得工作階段。使用此方式逐步遷移用戶端。 |

無狀態模式無法傳送伺服器至用戶端的請求。請改用多輪往返
請求 (`input_required`) ；詳情請參閱
[第 18 課](../../18-multi-round-trip/README.md)。只有在工作階段中才有
意義的選項，例如 `IdleTimeout`, `MaxIdleSessionCount`和
`EventStreamStore`，在 `MCP9006`.

`McpServerOptions.ProtocolVersion` 下已過時。此設定會決定伺服器接受的版本：

- `null`：全部五個修訂版本。 `initialize` 用戶端會取得所要求的版本
  ，否則會取得 `2025-11-25`。探索用戶端會取得 `2026-07-28`.
- `"2026-07-28"`：伺服器會拒絕 `initialize`.
- 較早的版本：伺服器會拒絕 2026-07-28 的逐請求中繼資料。

## 用戶端：先探索，再回退

`McpClientOptions.ProtocolVersion` 會控制協商：

- **`null` (預設).** 用戶端會優先使用 2026-07-28，並以
  `server/discover`進行探測。如果探測出錯或逾時，便會回退至
  `initialize` 交握，並降級至伺服器提供的版本。
- **`"2026-07-28"`.** 這同時是要求的版本和最低版本。
  用戶端絕不會回退，而是會直接擲出 `McpException` 。每個
  請求都會帶上 `io.modelcontextprotocol/protocolVersion` 於 `_meta`.
- **較早的版本，例如 `"2025-11-25"`.** 用戶端會略過探測，
  並使用 `initialize`.

探測會等待 `DiscoverProbeTimeout`；預設為 5 秒。冷啟動的
stdio 子程序，例如 `dotnet` 在繁忙的建置代理程式上載入 DLL，可能會超時。已固定版本的用戶端隨後會擲出「伺服器不支援所要求的
通訊協定版本 '2026-07-28'」，而未固定版本的用戶端則會靜默回退至
。對於冷啟動的對等端，請延長逾時時間：
`initialize`。

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

這是在驗證 2.4.1 時發生的。多個測試套件同時執行時，
第 17 和第 18 課的 stdio SDK 用戶端測試出現此錯誤。單獨執行時，
兩個測試套件都連續通過了兩次。

## 已棄用的 API 會在編譯時發出警告

Roots、sampling 和 logging 共用診斷 `MCP9005`。每則訊息都會顯示
「 <em>功能</em> 功能已於規格版本 2026-07-28 起棄用，
並可能在未來版本中移除。詳情請參閱 SEP-2577。」
受影響的成員：

- Roots： `McpClientHandlers.RootsHandler` 和 `McpServer.RequestRootsAsync`.
- Sampling： `McpClientHandlers.SamplingHandler`，兩個 `McpServer.SampleAsync`
  多載、 `McpServer.AsSamplingChatClient`以及
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging： `McpServer.AsClientLoggerProvider`.

請將每項警告視為遷移工作。請將伺服器至用戶端的請求改為使用
多輪往返請求，而非隱藏警告。如果必須
為較舊的對等端保留呼叫，只在該呼叫周圍使用 `MCP9005` 抑制警告。其他
需要留意的過時 API： `MCP9004` (舊版 SSE), `MCP9006` (僅限工作階段的
HTTP 選項)，以及 `MCP9007` (`AuthorizationRedirectDelegate`；請改用
`AuthorizationCallbackHandler`)。請參閱
[診斷清單](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
本儲存庫中的 C# 範例建置時不會產生任何警告，因此沒有
呼叫這些 API。

## Tasks 使用獨立套件

Tasks 擴充功能以
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
的形式發佈。其套件剛好依賴 `ModelContextProtocol [2.4.1]`，因此兩者
必須一併升級。此功能並未標記為實驗性。

- 伺服器： `WithTasks(store)` 會公告 `io.modelcontextprotocol/tasks` 並
  提供 `tasks/get`, `tasks/update`，以及 `tasks/cancel`.
- 用戶端： `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`以及
  `CallToolWithPollingAsync`.

有兩項缺口需要自行補足：

- `InMemoryMcpTaskStore` 不會將工作與其呼叫者綁定。
- 該 `tasks/cancel` 處理常式即使在儲存庫
  拒絕請求時，仍會確認收到請求。若要拒絕取消操作，儲存庫必須擲出例外。

「 [C# Tasks 範例](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
」示範如何選擇啟用、輪詢、取消，以及將每項工作與其呼叫者綁定的儲存庫。

## 執行方式

請使用 .NET SDK 10.0.404 和 Python 3.13.17。Python 測試只使用
標準程式庫。每個程式碼區塊均從儲存庫根目錄開始執行。

無狀態核心
([第 17 課](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

多輪往返
([第 18 課](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

模組 03 冒煙測試和 SDK 合約檢查：建置
列於 [.NET 測試指南](../../tests/dotnet/README.md)中的七個專案，然後執行：

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks：

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

在 2.4.1 上預期會得到以下結果：

- **建置:** `0 Warning(s)` 以及 `0 Error(s)` 每個專案的建置。
- **第 17 課協定測試:** `Ran 5 tests` 和 `OK`.
- **第 17 課逐字稿測試:** `Ran 1 test` 均會 `OK`通過。測試會重播共用線上逐字稿的全部
  九個步驟，從
  `first-request-without-discovery` 到 `missing-envelope`.
- **第 18 課協定測試:** `Ran 5 tests` 和 `OK`.
- **冒煙測試:** 會檢查三 `PASS contract` 行 (協定版本固定、可為空值的
  結構化輸出，以及註解內容)，接著
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** 會執行五項 `PASS` 檢查。
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

這些檢查涵蓋探索、逐請求封套和版本錯誤、
快取提示、與呼叫者綁定的控制代碼、多輪往返請求，以及 Tasks
擴充功能。它們不涵蓋 `subscriptions/listen` 或授權。

## 執行舊版對等端測試

此 [C# 遷移自我測試](../solution/csharp/README.md) 會驅動已凍結的
Python 對等端，這些對等端位於 [`solution/python`](../solution/python/README.md) ，並搭配 SDK
2.4.1 使用。測試會記錄線上資料，並證明實際使用了哪個修訂版本。你的 Python 版本須為
3.10 或更新版本，而且須安裝在 `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

預期有七項 `PASS` 檢查，接著
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

測試會確認上述用戶端行為，並展示本指南未提及的細節：
：

- **探測期間發生的任何 JSON-RPC 錯誤都會觸發回退，,** 包括 `-32601`,
  `-32602`, `-32000`以及權限錯誤 `-32010`。透過 stdio 傳輸時，
  未固定版本的用戶端會在 `initialize` 之後傳送 `-32010`。測試環境的
  `ConnectAsync` 包裝程式會在該請求 `initialize` 抵達線上之前將其攔截。
- **HTTP 401 和 403 不會觸發回退.** 它們會以
  `HttpRequestException`的形式傳回，而且只會送出 `server/discover` 。空的
  HTTP 400 會觸發回退。
- **探測逾時會先傳送 `notifications/cancelled`,** ，然後 `initialize`.
- **固定版本的用戶端仍會進行探測，,** 接著擲出例外 `McpException` ，在
  `initialize`之前。發生 `-32010`後，訊息仍會顯示伺服器「似乎需要
  initialize 交握」，因此請查看追蹤記錄以找出真正原因。
- **空的 `{}` 探索結果會擲出例外， `JsonException`** 而不會
  回退。
- **用戶端不會驗證 `structuredContent` 是否符合 `outputSchema`.**
  請自行驗證。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
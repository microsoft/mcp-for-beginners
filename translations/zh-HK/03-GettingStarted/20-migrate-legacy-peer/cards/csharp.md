# C# 遷移指南

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南將 C# MCP 對等端由 2025-11-25 修訂版遷移至
2026-07-28，並使用官方 C# SDK 2.4.1。本指南涵蓋 2.4.0 至 2.4.1 的
修補程式、無狀態 HTTP、以探索為先的用戶端、已棄用的 API，以及
Tasks 擴充功能所在位置。

## 選擇程式庫

- **官方 SDK.** 使用 C# SDK 2.4.1，搭配 .NET SDK 10.0.404 (執行階段 10.0.15),
  以 `net10.0`為目標。C# 在
  [SDK 清單](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1：託管、相依性注入及 stdio。
  - `ModelContextProtocol.AspNetCore` 2.4.1：Streamable HTTP 伺服器
    (`WithHttpTransport` 及 `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 會透過兩個套件一併提供。
- **一個套件，支援兩個修訂版.** 與 Java 不同，這裏沒有獨立的「現代」
  套件。你可以在伺服器上透過 `ProtocolVersion` 以及在
  用戶端選項中選擇修訂版。

## 由 2.4.0 升級至 2.4.1

[2.4.1 版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
於 2026-12-04 發佈。這是序列化修補程式，並非通訊協定變更。
[比較檢視](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
不會影響用戶端的探索或協商程式碼。三項變更如下：

- **已註解內容
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  在 2.4.0 中，包含 `annotations` 的內容，以及包含 `icons`
  的資源連結 `-32603` 無法序列化。用戶端收到「發生錯誤。」2.4.1
  已修正此問題。
- **Null 屬性
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  預設序列化器選項現在會寫入 `null` 使用者定義的屬性，
  在 `structuredContent` 以及用戶端傳送的工具引數中。通訊協定
  類型仍會省略 null 成員。Tasks 伺服器現在一律會寫入 `ttlMs`
  (`null` 表示無限)，而 2.4.0 的 Tasks 用戶端無法讀取
  `"ttlMs": null`。請先升級 Tasks 用戶端，或為儲存區設定有限的
  `DefaultTimeToLive`.
- **Sampling 媒體
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling 圖像和音訊資料不再重複以 base64 編碼。

這些變更都不會影響本課程範例所使用的呼叫。每個 C# 範例
以 `0 Warning(s)` 及 `0 Error(s)` 建置，並在兩個
版本上都通過了測試套件。
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) 中的合約檢查
證明了這兩項修正。在 2.4.0 上，檢查會因正確原因而失敗：

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## 伺服器：無狀態 HTTP 為預設模式

`HttpServerTransportOptions.SessionMode` 預設為
`HttpServerSessionMode.Stateless` （截至 2026-07-28） (SEP-2567). `Stateless` 是
上方便使用的屬性 `SessionMode`: `Stateless = true` 會選取
`HttpServerSessionMode.Stateless`。本課程範例會明確設定此項，讓
意圖一目了然：

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 要求 | `initialize` 用戶端 |
| --- | --- | --- |
| `Stateless` (預設) | 每個要求各自處理。不使用 `Mcp-Session-Id`；GET、DELETE 和 `/sse` 則會停用。 | 沒有工作階段；每個要求各自獨立。 |
| `Stateful` | 會以 `-32022`拒絕，因此支援雙路徑的用戶端會降級。 | 建立工作階段。 |
| `StatefulForInitializeClients` | 在相同端點上逐個要求處理。 | 建立工作階段。使用此方式逐步遷移用戶端。 |

無狀態模式無法傳送伺服器至用戶端的要求。請改用多輪往返
要求 (`input_required`) ；詳情請參閱
[第 18 課](../../18-multi-round-trip/README.md)。只有在工作階段中才有意義的選項，例如
、以及 `IdleTimeout`, `MaxIdleSessionCount`，在
`EventStreamStore`下已過時。 `MCP9006`.

`McpServerOptions.ProtocolVersion` 會決定伺服器接受哪些內容：

- `null`：全部五個修訂版。 `initialize` 用戶端會取得所要求的版本
  ，否則會取得 `2025-11-25`。探索用戶端會取得 `2026-07-28`.
- `"2026-07-28"`：伺服器會拒絕 `initialize`.
- 較早的值：伺服器會拒絕 2026-07-28 的逐要求中繼資料。

## 用戶端：先探索，再回退

`McpClientOptions.ProtocolVersion` 會控制協商：

- **`null` (預設).** 用戶端偏好使用 2026-07-28，並以
  `server/discover`進行探測。如果探測出錯或逾時，就會回退至
  `initialize` 交握，並降級至伺服器提供的版本。
- **`"2026-07-28"`.** 這是所要求的版本，也是最低版本。
  用戶端不會回退；而是會擲出 `McpException` 。每個
  要求都會帶有 `io.modelcontextprotocol/protocolVersion` （位於） `_meta`.
- **較早的版本，例如 `"2025-11-25"`.** 用戶端會略過探測
  並使用 `initialize`.

探測等待 `DiscoverProbeTimeout`，預設為 5 秒。冷啟動的
stdio 子程序，例如 `dotnet` 在繁忙的建置代理上載入 DLL 時，可能會錯過
探測。已固定版本的用戶端接着會擲出「伺服器不支援所要求的
通訊協定版本 '2026-07-28'」，而未固定版本的用戶端則會靜默回退至
`initialize`。請為冷啟動的對等端延長逾時時間：

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

這是在驗證 2.4.1 時遇到的情況。多個測試套件同時執行時，
第 17 和 18 課中的 stdio SDK 用戶端測試會因這個錯誤而失敗。單獨
執行時，兩個測試套件都連續通過兩次。

## 已棄用的 API 會在編譯時發出警告

Roots、Sampling 和 Logging 共用診斷 `MCP9005`訊息。每則訊息都會顯示
「此 <em>功能</em> 功能已於 specification version 2026-07-28 起棄用
，並可能在日後版本中移除。詳情請參閱 SEP-2577。」
受影響的成員：

- Roots： `McpClientHandlers.RootsHandler` 和 `McpServer.RequestRootsAsync`.
- Sampling： `McpClientHandlers.SamplingHandler`，兩個 `McpServer.SampleAsync`
  多載、 `McpServer.AsSamplingChatClient`以及
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging： `McpServer.AsClientLoggerProvider`.

請將每項警告視為遷移工作。請改用多輪往返要求處理
伺服器至用戶端的要求，不要只是隱藏警告。如果你必須
為較舊的對等端保留呼叫，請只在該呼叫周圍抑制 `MCP9005` 警告。其他
需要留意的已過時 API： `MCP9004` (舊版 SSE), `MCP9006` (僅限工作階段的
HTTP 選項)，以及 `MCP9007` (`AuthorizationRedirectDelegate`；請改用
`AuthorizationCallbackHandler`)。請參閱
[診斷清單](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
此儲存庫中的 C# 範例建置時沒有任何警告，因此沒有一個會
呼叫這些 API。

## Tasks 是獨立套件

Tasks 擴充功能以
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
形式提供。其套件的相依項目剛好是 `ModelContextProtocol [2.4.1]`，因此請一併升級。它並未標記為實驗性。
伺服器：

- 會宣告 `WithTasks(store)` 並 `io.modelcontextprotocol/tasks` 提供
  ，以及 `tasks/get`, `tasks/update`。 `tasks/cancel`.
- 用戶端： `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`、以及
  `CallToolWithPollingAsync`.

有兩項不足之處需要你自行處理：

- `InMemoryMcpTaskStore` 不會將工作繫結至其呼叫者。
- 此 `tasks/cancel` 處理常式即使在儲存區
  拒絕要求時仍會確認該要求。若要拒絕取消操作，儲存區必須擲出例外。

此 [C# Tasks 範例](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
展示如何選擇啟用、輪詢、取消，以及使用會將每項工作繫結至其呼叫者的儲存區。

## 執行範例

請使用 .NET SDK 10.0.404 和 Python 3.13.17。Python 測試只會使用
標準程式庫。每個程式碼區塊都從儲存庫根目錄開始執行。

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

模組 03 冒煙測試和 SDK 合約檢查：建置以下列出的七個專案
於 [.NET 測試指南](../../tests/dotnet/README.md)中，然後執行：

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks：

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

在 2.4.1 上預期會有以下結果：

- **每個專案都會建置:** `0 Warning(s)` 和 `0 Error(s)` 。
- **第 17 課通訊協定測試:** `Ran 5 tests` 和 `OK`.
- **第 17 課逐字稿測試:** `Ran 1 test` 均會 `OK`。測試會重播共用線上逐字稿的全部
  九個步驟，從
  `first-request-without-discovery` 至 `missing-envelope`.
- **第 18 課通訊協定測試:** `Ran 5 tests` 和 `OK`.
- **冒煙測試:** 三個 `PASS contract` 項目 (：通訊協定固定版本、可為 null 的
  結構化輸出，以及已註解內容)，然後
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** 五項 `PASS` 檢查，然後
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

這些檢查涵蓋探索、逐要求信封和版本錯誤、
快取提示、繫結至呼叫者的控制代碼、多輪往返要求，以及 Tasks
擴充功能。它們不涵蓋 `subscriptions/listen` 或授權。

## 執行舊版對等端測試

這項 [C# 遷移自我測試](../solution/csharp/README.md) 會透過凍結的
Python 對等端（位於 [`solution/python`](../solution/python/README.md) ），搭配 SDK
2.4.1 運作。它會記錄線上通訊內容，並證明實際執行的修訂版。你的 Python
版本必須為 3.10 或更新版本，安裝於 `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

預期有七項 `PASS` 檢查，然後
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

測試結果確認了上述用戶端行為，亦展示本指南未有提及的細節：
：

- **探測期間發生的所有 JSON-RPC 錯誤都會觸發回退,** 包括 `-32601`,
  `-32602`, `-32000`，以及權限錯誤 `-32010`。使用 stdio 時，
  未固定版本的用戶端會在 `initialize` 後傳送 `-32010`。實驗室的
  `ConnectAsync` 包裝程式會在抵達線上通訊前攔截該 `initialize` 內容。
- **HTTP 401 和 403 不會觸發回退.** 它們會以
  `HttpRequestException`方式顯示，而且只會發出 `server/discover` 要求。空白的
  HTTP 400 會觸發回退。
- **探測逾時時會傳送 `notifications/cancelled`,** 然後 `initialize`.
- **已固定版本的用戶端仍會進行探測,** 然後擲出 `McpException` ，先於
  `initialize`發生。在 `-32010`之後，訊息仍會表示伺服器「似乎
  需要 initialize 交握」，因此請查閱追蹤記錄以了解真正原因。
- **空白的 `{}` 探索結果會擲出 `JsonException`** ，而非回退
  。
- **用戶端不會驗證 `structuredContent` 是否符合 `outputSchema`.**
  請自行驗證。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# C# 遷移速查卡

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用此速查卡，將 C# MCP 對等端由 2025-11-25 修訂版遷移至
2026-07-28，並使用官方 C# SDK 2.4.1。本卡涵蓋 2.4.0 至 2.4.1 的
修補版本、無狀態 HTTP、以探索為先的用戶端、已棄用的 API，以及
Tasks 擴充功能的位置。

## 選擇程式庫

- **官方 SDK.** 使用 C# SDK 2.4.1，搭配 .NET SDK 10.0.404 (執行階段 10.0.15),
  為目標 `net10.0`。C# 在
  [SDK 清單](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1：託管、相依性注入及 stdio。
  - `ModelContextProtocol.AspNetCore` 2.4.1：Streamable HTTP 伺服器
    (`WithHttpTransport` 及 `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 由兩個套件一同引入。
- **一個套件，兩個修訂版本.** 與 Java 不同，這裏沒有獨立的「現代」
  套件。你可以透過以下選項選擇修訂版本： `ProtocolVersion` 伺服器端和
  用戶端選項。

## 由 2.4.0 升級至 2.4.1

[2.4.1 版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
於 2026-12-04 發佈。這是序列化修補，而非協定變更。
[比較檢視](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
不涉及用戶端的探索或協商程式碼。三項變更如下：

- **帶註解的內容
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  在 2.4.0 中，包含 `annotations` 的內容，以及包含 `icons`
  的資源連結無法序列化。用戶端收到 `-32603` 「發生錯誤。」2.4.1
  修正了此問題。
- **空值屬性
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  預設序列化器選項現在會寫入 `null` 使用者定義的屬性，
  包括 `structuredContent` 以及用戶端傳送的工具引數。協定
  類型仍會省略空值成員。Tasks 伺服器現在一律會寫入 `ttlMs`
  (`null` 代表無上限)，而 2.4.0 Tasks 用戶端無法讀取
  `"ttlMs": null`。請先升級 Tasks 用戶端，或為儲存區設定有限的
  `DefaultTimeToLive`.
- **Sampling 媒體
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling 圖像和音訊資料不再重複進行 base64 編碼。

這些變更都不會影響本課程範例所呼叫的內容。所有以# C 編寫的範例
均使用 `0 Warning(s)` 及 `0 Error(s)` 建置，並在兩個
版本上通過測試套件。中的合約檢查
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) 證明這兩項
修正有效。在 2.4.0 上，檢查會因正確原因而失敗：

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## 伺服器：無狀態 HTTP 為預設設定

`HttpServerTransportOptions.SessionMode` 預設為
`HttpServerSessionMode.Stateless` （自 2026-07-28 起） (SEP-2567). `Stateless` 是
之上的便捷屬性 `SessionMode`: `Stateless = true` 會選擇
`HttpServerSessionMode.Stateless`。本課程範例會明確設定此值，讓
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
| `Stateless` (預設) | 每個請求都會獨立處理。不支援 `Mcp-Session-Id`；GET、DELETE 和 `/sse` 均已停用。 | 沒有工作階段；每個請求各自獨立。 |
| `Stateful` | 會以 `-32022`拒絕，因此支援兩種路徑的用戶端會降級處理。 | 取得工作階段。 |
| `StatefulForInitializeClients` | 在同一端點上逐個請求處理。 | 取得工作階段。使用此選項逐步遷移用戶端。 |

無狀態模式無法傳送伺服器至用戶端的請求。請改用多輪往返
請求 (`input_required`) ；詳情請參閱
[第 18 課](../../18-multi-round-trip/README.md)。只有在工作階段中才有意義的選項，例如
和 `IdleTimeout`, `MaxIdleSessionCount`，在
`EventStreamStore`下已過時。 `MCP9006`.

`McpServerOptions.ProtocolVersion` 會決定伺服器接受哪些內容：

- `null`：全部五個修訂版本。 `initialize` 用戶端會取得所要求的版本
  ，否則會取得 `2025-11-25`。探索用戶端會取得 `2026-07-28`.
- `"2026-07-28"`：伺服器會拒絕 `initialize`.
- 較早的值：伺服器會拒絕 2026-07-28 的逐請求中繼資料。

## 用戶端：先探索，再後備

`McpClientOptions.ProtocolVersion` 控制協商：

- **`null` (預設).** 用戶端優先使用 2026-07-28，並以
  `server/discover`進行探測。如果探測發生錯誤或逾時，便會後備至
  `initialize` 握手，並降級至伺服器提供的版本。
- **`"2026-07-28"`.** 這同時是所要求的版本和最低版本。
  用戶端絕不會後備；它會改為擲出 `McpException` 。每個
  請求都會帶上 `io.modelcontextprotocol/protocolVersion` ，即 `_meta`.
- **較早的版本，例如 `"2025-11-25"`.** 用戶端會略過探測
  並使用 `initialize`.

探測會等待 `DiscoverProbeTimeout`，預設為 5 秒。冷啟動的
stdio 子程序，例如 `dotnet` 在繁忙的建置代理程式上載入 DLL，可能會錯過
它。固定版本的用戶端隨即擲出「伺服器不支援所要求的
協定版本 '2026-07-28'」，而未固定版本的用戶端則會靜默降級至
`initialize`。請為冷啟動的對等端提高逾時時間：

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

我們在驗證 2.4.1 時遇到此問題。多個測試套件同時執行時，
第 17 和 18 課的 stdio SDK 用戶端測試因該錯誤而失敗。單獨執行時，
兩個測試套件都連續兩次通過。

## 已棄用的 API 會在編譯時發出警告

Roots、sampling 和 logging 共用診斷 `MCP9005`。每則訊息都會顯示
「 <em>功能</em> 功能已於規格版本 2026-07-28 起棄用
，並可能在未來版本中移除。詳情請參閱 SEP-2577。」
受影響的成員：

- Roots： `McpClientHandlers.RootsHandler` 及 `McpServer.RequestRootsAsync`.
- Sampling： `McpClientHandlers.SamplingHandler`，兩個 `McpServer.SampleAsync`
  多載、 `McpServer.AsSamplingChatClient`及
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging： `McpServer.AsClientLoggerProvider`.

請將每項警告視為一項遷移工作。將伺服器至用戶端的請求改為
多輪往返請求，而非隱藏警告。如果你必須
為較舊的對等端保留呼叫，請只在該呼叫周圍抑制 `MCP9005` 。其他
應留意的已過時 API： `MCP9004` (舊版 SSE), `MCP9006` (僅限工作階段的
HTTP 選項)，以及 `MCP9007` (`AuthorizationRedirectDelegate`；請改用
`AuthorizationCallbackHandler`)。請參閱
[診斷清單](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
本存放庫中的 C# 範例建置時沒有任何警告，因此沒有一個
會呼叫這些 API。

## Tasks 是獨立套件

Tasks 擴充功能以
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
形式發佈。其套件只依賴 `ModelContextProtocol [2.4.1]`，因此兩者
必須一併升級。此功能並未標示為實驗性。

- 伺服器： `WithTasks(store)` 會宣告 `io.modelcontextprotocol/tasks` 並
  提供 `tasks/get`, `tasks/update`及 `tasks/cancel`.
- 用戶端： `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`、以及
  `CallToolWithPollingAsync`.

有兩個問題需要你自行處理：

- `InMemoryMcpTaskStore` 不會將工作繫結至其呼叫端。
- 該 `tasks/cancel` 處理常式即使在儲存區
  拒絕時，仍會確認此請求。若要拒絕取消請求，儲存區必須擲出例外。

此 [C# Tasks 範例](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
示範如何啟用功能、輪詢、取消，以及使用會將每項工作繫結至其呼叫端的儲存區。

## 執行範例

請使用 .NET SDK 10.0.404 和 Python 3.13.17。Python 測試只使用
標準程式庫。每個程式碼區塊都從存放庫根目錄開始。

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

模組 03 冒煙測試和 SDK 合約檢查：建置中
列出的七個專案，請參閱 [.NET 測試指南](../../tests/dotnet/README.md)，然後執行：

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks：

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

在 2.4.1 上應會得到以下結果：

- **每個專案均可建置:** `0 Warning(s)` 及 `0 Error(s)` 。
- **第 17 課協定測試:** `Ran 5 tests` 和 `OK`.
- **第 17 課逐字稿測試:** `Ran 1 test` 均會 `OK`。測試會重播共用線路逐字稿的全部
  九個步驟，由
  `first-request-without-discovery` 至 `missing-envelope`.
- **第 18 課協定測試:** `Ran 5 tests` 及 `OK`.
- **冒煙測試:** 三條 `PASS contract` 項目 (協定固定版本、可空值
  結構化輸出，以及帶註解的內容)，然後
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** 五項 `PASS` 檢查，然後
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

這些檢查涵蓋探索、逐請求封套和版本錯誤、
快取提示、繫結至呼叫端的控制代碼、多輪往返請求，以及 Tasks
擴充功能。它們不涵蓋 `subscriptions/listen` 或授權。

## 執行舊版對等端測試

此 [C# 遷移自我測試](../solution/csharp/README.md) 會驅動凍結的
Python 對等端（位於 [`solution/python`](../solution/python/README.md) ），並使用 SDK
2.4.1。它會記錄線路資料，並證明實際執行的修訂版本。你的 Python
版本必須為 3.10 或更新，並安裝於 `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

預期會有七項 `PASS` 檢查，然後
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

這次執行確認了上述用戶端行為，並顯示本速查卡未有提及的詳細資料：
包括以下內容：

- **探測期間遇到任何 JSON-RPC 錯誤都會觸發後備,** 包括 `-32601`,
  `-32602`, `-32000`，以及權限錯誤 `-32010`。透過 stdio 時，
  未固定版本的用戶端會在 `initialize` 之後傳送 `-32010`。實驗室的
  `ConnectAsync` 包裝程式會在 `initialize` 到達線路前將其攔截。
- **HTTP 401 和 403 不會觸發後備.** 這些錯誤會以
  `HttpRequestException`方式呈現，而且只會送出 `server/discover` 。空的
  HTTP 400 會觸發後備。
- **探測逾時會傳送 `notifications/cancelled`,** ，然後 `initialize`.
- **固定版本的用戶端仍會進行探測,** ，然後在 `McpException` 之前擲出錯誤
  `initialize`。在 `-32010`之後，訊息仍會表示伺服器「似乎
  要求 initialize 握手」，因此請查看追蹤記錄以找出真正原因。
- **空的 `{}` 探索結果會擲出錯誤 `JsonException`** ，而不會後備
  。
- **用戶端不會驗證 `structuredContent` 是否符合 `outputSchema`.**
  請自行驗證。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
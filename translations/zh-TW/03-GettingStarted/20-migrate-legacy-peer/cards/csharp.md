# C# 遷移指南卡

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用這張指南卡，將 C# MCP 對等端從 2025-11-25 修訂版升級至
2026-07-28，並使用官方 C# SDK 2.4.1。內容涵蓋 2.4.0 到 2.4.1 的
修補程式、無狀態 HTTP、探索優先的用戶端、已棄用的 API，以及
Tasks 擴充功能的位置。

## 選擇程式庫

- **官方 SDK.** 使用 C# SDK 2.4.1，並搭配 .NET SDK 10.0.404 (執行階段 10.0.15),
  為目標 `net10.0`。C# 在
  [SDK 清單](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1：主控、相依性插入及 stdio。
  - `ModelContextProtocol.AspNetCore` 2.4.1：Streamable HTTP 伺服器
    (`WithHttpTransport` 以及 `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 會透過兩個套件安裝。
- **一個套件，支援兩個修訂版.** 與 Java 不同，這裡沒有獨立的「現代版」
  套件。您可以透過伺服器上的 `ProtocolVersion` 以及
  用戶端選項來選擇修訂版。

## 從 2.4.0 升級至 2.4.1

[版本 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
於 2026-12-04 發佈。這是序列化修補程式，而非通訊協定變更。
[比較檢視](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
不會影響用戶端的探索或交涉程式碼。三項變更如下：

- **已註解的內容
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  在 2.4.0 中，含有 `annotations` 以及含有資源連結的內容（使用 `icons`
  ）序列化失敗。用戶端收到 `-32603` 「發生錯誤。」2.4.1
  已修正此問題。
- **Null 屬性
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  現在，預設序列化工具選項會寫入 `null` 使用者定義的屬性，
  包括 `structuredContent` 以及用戶端傳送的工具引數。通訊協定
  型別仍會省略 Null 成員。Tasks 伺服器現在一律會寫入 `ttlMs`
  (`null` 表示不受限制)，而 2.4.0 的 Tasks 用戶端無法讀取
  `"ttlMs": null`。請先升級 Tasks 用戶端，或為存放區設定有限的
  `DefaultTimeToLive`.
- **Sampling 媒體
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling 的影像和音訊資料不再重複進行 Base64 編碼。

這些變更都不會影響本課程範例所使用的呼叫。每個 C# 範例
皆以 `0 Warning(s)` 和 `0 Error(s)` 建置，並且在兩個
版本上都通過測試套件。
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) 中的合約檢查
證明了這兩項修正。在 2.4.0 上，檢查會因正確的原因而失敗：

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## 伺服器：無狀態 HTTP 為預設值

`HttpServerTransportOptions.SessionMode` 預設為
`HttpServerSessionMode.Stateless` （自 2026-07-28 起） (SEP-2567). `Stateless` 是
在 `SessionMode`: `Stateless = true` 上提供的便利屬性。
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
| `Stateless` (預設) | 每個請求都會提供服務。不會 `Mcp-Session-Id`；GET、DELETE 和 `/sse` 都會停用。 | 沒有工作階段；每個請求都獨立運作。 |
| `Stateful` | 遭拒並傳回 `-32022`，因此支援雙路徑的用戶端會降級。 | 取得工作階段。 |
| `StatefulForInitializeClients` | 在相同端點上逐一處理請求。 | 取得工作階段。使用此方式逐步遷移用戶端。 |

無狀態模式無法傳送伺服器至用戶端的請求。請改用多次往返
請求 (`input_required`) ；請參閱
[第 18 課](../../18-multi-round-trip/README.md)。只有在工作階段中才有意義的選項，例如
和 `IdleTimeout`, `MaxIdleSessionCount`，在
`EventStreamStore`下皆已過時。 `MCP9006`.

`McpServerOptions.ProtocolVersion` 會決定伺服器接受哪些內容：

- `null`：全部五個修訂版。 `initialize` 用戶端會取得所要求的版本
  ，或 `2025-11-25`。探索用戶端會取得 `2026-07-28`.
- `"2026-07-28"`：伺服器會拒絕 `initialize`.
- 較早的值：伺服器會拒絕 2026-07-28 的逐請求中繼資料。

## 用戶端：先探索，再回退

`McpClientOptions.ProtocolVersion` 會控制交涉：

- **`null` (預設).** 用戶端偏好 2026-07-28，並透過
  `server/discover`進行探測。如果探測發生錯誤或逾時，就會回退至
  `initialize` 交握，並降級至伺服器提供的版本。
- **`"2026-07-28"`.** 這同時是要求的版本和最低版本。
  用戶端絕不回退；而是擲回 `McpException` 。每個
  請求都會帶有 `io.modelcontextprotocol/protocolVersion` ，並使用 `_meta`.
- **較早的版本，例如 `"2025-11-25"`.** 用戶端會略過探測
  並使用 `initialize`.

探測會等待 `DiscoverProbeTimeout`，預設為 5 秒。冷啟動的
stdio 子行程，例如 `dotnet` 在繁忙的建置代理程式上載入 DLL，可能會錯過
探測。固定版本的用戶端接著會擲回「伺服器不支援所要求的
通訊協定版本 '2026-07-28'」，未固定版本的用戶端則會悄悄回退至
`initialize`。請為冷啟動的對等端調高逾時時間：

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

這個情況發生在驗證 2.4.1 時。多個測試套件同時執行時，
第 17 和 18 課的 stdio SDK 用戶端測試都因該錯誤而失敗。單獨執行時，
兩個測試套件都連續通過兩次。

## 已棄用的 API 會在編譯時發出警告

Roots、sampling 和 logging 共用診斷 `MCP9005`。每則訊息都會顯示
「此 <em>功能</em> 功能自規格版本 2026-07-28 起已棄用
，且未來版本可能會移除。如需更多資訊，請參閱 SEP-2577。」
受影響的成員如下：

- Roots： `McpClientHandlers.RootsHandler` 和 `McpServer.RequestRootsAsync`.
- Sampling： `McpClientHandlers.SamplingHandler`，兩個 `McpServer.SampleAsync`
  多載、 `McpServer.AsSamplingChatClient`以及
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging： `McpServer.AsClientLoggerProvider`.

請將每則警告視為一項遷移工作。請改用多次往返請求
處理伺服器至用戶端的請求，而非隱藏警告。如果必須
為較舊的對等端保留呼叫，請只在該呼叫周圍抑制 `MCP9005` 。其他
可留意的過時 API： `MCP9004` (舊版 SSE), `MCP9006` (僅限工作階段的
HTTP 選項)，以及 `MCP9007` (`AuthorizationRedirectDelegate`；請改用
`AuthorizationCallbackHandler`)。請參閱
[診斷清單](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
此存放庫中的 C# 範例建置時沒有任何警告，因此都沒有
呼叫這些 API。

## Tasks 是獨立套件

Tasks 擴充功能以
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
提供。其套件的相依性只有 `ModelContextProtocol [2.4.1]`，因此請一併升級
。它未標示為實驗性功能。

- 伺服器： `WithTasks(store)` 會宣告支援 `io.modelcontextprotocol/tasks` 並
  提供 `tasks/get`, `tasks/update`，以及 `tasks/cancel`.
- 用戶端： `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`，以及
  `CallToolWithPollingAsync`.

有兩項不足之處需要您自行補足：

- `InMemoryMcpTaskStore` 不會將工作繫結至呼叫者。
- 此 `tasks/cancel` 處理常式即使在存放區
  拒絕時，仍會確認收到請求。若要拒絕取消請求，存放區必須擲回例外狀況。

此 [C# Tasks 範例](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
示範如何選擇啟用、輪詢、取消，以及使用會將每項工作繫結至呼叫者的存放區。

## 執行方式

使用 .NET SDK 10.0.404 和 Python 3.13.17。Python 測試只使用
標準程式庫。每個區塊都從存放庫根目錄開始執行。

無狀態核心
([第 17 課](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

多次往返
([第 18 課](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

模組 03 冒煙測試和 SDK 合約檢查：建置
中列出的七個專案， [.NET 測試指南](../../tests/dotnet/README.md)，然後執行：

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks：

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

在 2.4.1 上預期會得到以下結果：

- **建置:** `0 Warning(s)` 每個專案的 `0 Error(s)` 和
- **第 17 課通訊協定測試:** `Ran 5 tests` 以及 `OK`.
- **第 17 課逐字稿測試:** `Ran 1 test` 以及 `OK`。測試會重播共用線上逐字稿的全部
  九個步驟，從
  `first-request-without-discovery` 到 `missing-envelope`.
- **第 18 課通訊協定測試:** `Ran 5 tests` 以及 `OK`.
- **冒煙測試:** 三 `PASS contract` 行 (通訊協定固定版本、可為 Null 的
  結構化輸出，以及已註解的內容)，接著
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** 五 `PASS` 項檢查，然後
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

這些檢查涵蓋探索、逐請求信封和版本錯誤、
快取提示、繫結至呼叫者的控制代碼、多次往返請求，以及 Tasks
擴充功能，但不涵蓋 `subscriptions/listen` 或授權。

## 執行舊版對等端測試

這項 [C# 遷移自我測試](../solution/csharp/README.md) 會驅動凍結的
Python 對等端（位於 [`solution/python`](../solution/python/README.md) ），並搭配 SDK
2.4.1。它會記錄線上資料，並證明實際執行的是哪個修訂版。您的 Python
環境需為 3.10 或更新版本，且須安裝在您的 `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

預期會有七項 `PASS` 檢查，接著
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

執行結果確認了上述用戶端行為，並顯示這張指南卡未提及的細節：
：

- **探測時遇到的所有 JSON-RPC 錯誤都會觸發回退，,** 包括 `-32601`,
  `-32602`, `-32000`，以及權限錯誤 `-32010`。透過 stdio 傳輸時，
  未固定版本的用戶端會在 `initialize` 之後傳送 `-32010`。實驗室的
  `ConnectAsync` 包裝程式會在 `initialize` 抵達線上之前將其攔截。
- **HTTP 401 和 403 不會觸發回退.** 這些錯誤會以
  `HttpRequestException`呈現，而且只會送出 `server/discover` 。空的
  HTTP 400 會觸發回退。
- **探測逾時時會先送出 `notifications/cancelled`,** ，然後 `initialize`.
- **固定版本的用戶端仍會進行探測,** ，接著擲回 `McpException` ，而不會先送出
  `initialize`。發生 `-32010`後，訊息仍會顯示伺服器「似乎要求 initialize 交握」，
  因此請查看追蹤記錄，找出真正原因。
- **空的 `{}` 探索結果會擲回 `JsonException`** ，而不是回退
  。
- **用戶端不會驗證 `structuredContent` 是否符合 `outputSchema`.**
  請自行驗證。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
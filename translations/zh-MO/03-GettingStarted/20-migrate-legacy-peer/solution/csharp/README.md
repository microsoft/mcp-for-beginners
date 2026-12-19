# 使用 C# SDK 遷移 11 月對等端

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用與
[Python 解決方案](../python/README.md) 相同的凍結舊版及新版 MCP 對等端，並以官方 C# SDK、
`ModelContextProtocol` 2.4.1，從線路資料證明實際執行的是哪個版本。請先閱讀
課程 [概覽](../../README.md) 及 [C# 簡介](../../cards/csharp.md)
。

C 的自我測試會回答與# Python 測試相同的問題
：

- 用戶端能否在沒有 `initialize` 交握的情況下連線至 2026-07-28？
- 只有在允許的情況下，才會否退回至 2025-11-25？
- 靜默降級是否會明確報錯？
- 是否有區分「不支援」和「失敗」？

## 先決條件

- **.NET SDK 10.0.404.** 專案的目標版本為 `net10.0`.
- **Python 3.10 或更新版本** ，在 `PATH` 上 `python`。CI 使用 3.13.17。對等端只使用 Python 標準程式庫，因此無須透過 pip 安裝任何內容。若要使用其他直譯器，請設定
  對等端只使用 Python 標準程式庫，因此無須安裝任何項目
  環境變數 `PYTHON` ，
  例如 `$env:PYTHON = "py"`.

唯一的 NuGet 套件是 `ModelContextProtocol` 2.4.1。完成 `dotnet restore`,
自我測試後便無須連線：每個對等端都在你的電腦上執行，而 HTTP
對等端會在 `127.0.0.1`.

## 此資料夾的內容

| 檔案 | 用途 |
| --- | --- |
| `MigrationLab.csproj` | 主控台應用程式。將警告視為錯誤。 |
| `Program.cs` | 進入點。執行自我測試。 `--trace-dir <folder>` 亦會為每個情境寫入一份 JSON Lines 追蹤記錄。 |
| `SelfTest.cs` | 七項檢查。每項會輸出 `PASS` 或 `FAIL` ，若任何檢查失敗，便以代碼 1 結束。 |
| `LabPolicy.cs` | 實驗室在 SDK 之上制定的規則： `ProveRevision`、 `RequireModern` 追蹤記錄檢查器 `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`，以及一個簡單的 `outputSchema` 檢查器。 |
| `Wire.cs` | 記錄器及對等端啟動程式。 |

對等端不會被複製。自我測試會在
[`../python`](../python/README.md) 中啟動凍結的對等端，並使用 `python`，因此每種語言都會與
相同的位元組通訊：

| 對等端 | 用途 |
| --- | --- |
| `auth_error_peer.py` | 現代對等端：嚴格遵循 2026-07-28 的伺服器。使用 `WEATHER_TOKEN=let-me-in`, `get_forecast` 時可正常運作。不使用時，呼叫會以 `-32010`. `--guard-discover` 拒絕探測。 |
| `legacy_peer.py` | 凍結的 2025-11-25 伺服器。 `--discover-error` 會決定它如何回應 `server/discover`. |
| `broken_peer.py` | 不會回應的已停止對等端 (`--mode silent`) 或寫入非 JSON 內容 (`--mode garbage`). |
| `http_peer.py` | 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 400、401 或 403 回應。 `server/discover` 會回應 400、401 或 403。 |

## 執行

在儲存庫根目錄執行：

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

預期輸出。第一行會顯示你電腦上的完整路徑，而
時間則可能有所不同：

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

整個執行約需 10 秒，主要用於啟動 Python 程序。所有等待時間
均設有上限：靜默對等端的探測逾時為 0.5 秒，已停止的對等端會在
6 秒內失敗，而每個情境的期限為 30 秒。

如要保留線路追蹤記錄，請傳入資料夾：

```powershell
dotnet run --no-build -- --trace-dir traces
```

每個檔案都會為每則訊息儲存一個 JSON 物件，其中包含 `seq`, `dir`
(`client->server` 或 `server->client`)，即 HTTP 情境中的 HTTP 狀態碼，
以及 JSON-RPC `message`。C 的# 追蹤記錄不會提交，因為每次執行都會
檢查相同的事實。完成後可刪除該資料夾。

## 如何記錄線路資料

SDK 不會替你記錄線路資料，因此實驗室會在用戶端下方進行記錄：

- **stdio.** `RecordingClientTransport` 會包裝 `StdioClientTransport`。它會
  記錄每個 `JsonRpcMessage` 由用戶端傳送，以及 SDK
  讀取的訊息。
- **HTTP.** `RecordingHandler`會包裝 `DelegatingHandler` 在 `HttpClient` 中使用的
  `HttpClientTransport` ，並記錄每個請求主體及回應
  狀態和主體。

`ProveRevision` 接著只根據這些訊息判斷所屬時代。成功的
`initialize` 可證明是舊版。成功的 `server/discover`，後續只有
帶有 `io.modelcontextprotocol/protocolVersion` 的請求， `_meta`,
才可證明是現代版。其他情況均無法證實。

現代版追蹤記錄的精簡內容。沒有 `initialize` 送出，而每個請求
都帶有版本：

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

針對 `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## 的退回追蹤記錄

各項檢查的證明內容 <strong>粗體</strong> 中的規則引用規格內容。標示為 <em>實務做法</em> 的列則是本
實驗室的工程選擇，並非規格要求。

| 檢查項目 | 證明內容 | 規則 |
| --- | --- | --- |
| 1. 現代對等端，不使用 `initialize` | 在 `ProtocolVersion` 保留原樣時，用戶端會透過 `null`與 2026-07-28 協商。線路資料完全符合 `auth_error_peer.py`。每個請求都會在 `server/discover`, `tools/list`, `tools/call`中帶上版本。 `_meta`. `structuredContent` 符合 `outputSchema`，而 `RequireModern` 檢查通過。 | 支援兩個時代的用戶端 <strong>應</strong> 先使用 `server/discover` 進行探測，再傳送任何其他請求 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 舊版對等端會退回 | `-32601`, `-32602`，而探測時的 `-32000` 及 `initialize`. `NegotiatedProtocolVersion` 都會導致 `2025-11-25`, `get_forecast` 仍可正常運作， `ProveRevision` 會指出使用舊版，而 `RequireModern` 會擲出例外。空的 `SilentDowngradeException`探索結果會擲出例外，且不會傳送 `{}` 。 `JsonException` 退回機制 `initialize`. | 不得 <strong>依賴某個特定錯誤代碼</strong> stdio ([3. 固定版本的用戶端會拒絕降級](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 在 | 下，用戶端會擲出 `ProtocolVersion = "2026-07-28"`「does not support the requested protocol version '2026-07-28'」 `McpException` (；此情況發生在探測之後、) 之前。線路資料只有 `initialize`，因此無法證實。 `server/discover`只支援現代版的用戶端 | 應 **先進行探測，令失敗情況可確定，並「向用戶提供可採取行動的錯誤訊息」** 版本控制 ([4. 靜默及已停止的對等端均設有等待上限](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 忽略探測的對等端會在 0.5 秒 | 逾時後收到 `notifications/cancelled` ，接著 `DiscoverProbeTimeout`，最後使用 2025-11-25。若固定版本，同一對等端會以 `initialize`失敗。已停止的對等端無論靜默或寫入垃圾內容，均會在 `McpException`6 秒內失敗，其追蹤記錄亦無法證實。 `TimeoutException` 舊版伺服器會回覆「由實作定義的錯誤，常見情況為 | 、 (或完全沒有回應」 `-32601` stdio `-32602`) 。6 秒的上限屬於 ([實務做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))5. 驗證不會決定所屬時代 *透過 HTTP 時，探測收到 401 和 403 會擲出*. |
| ，而只會送出 | 。空的 400 會退回至 2025-11-25，而固定版本的用戶端會拒絕。透過 stdio 時，SDK 回應 `HttpRequestException`探測時會傳送 `server/discover` ，並在送達線路前阻止 `-32010` ，但仍允許 `initialize`. `LabPolicy.ConnectAsync` 對等端退回。 `initialize` 支援兩個時代的用戶端 `-32601` 可以 | 先嘗試現代版請求；若收到 **，則** 應 `400 Bad Request` 檢查主體 **Streamable HTTP** 。401 和 403 來自 ([授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))，而非版本控制。收到 [後拒絕退回，是](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)實務做法 `-32010` ，亦是本實驗室刻意採取、偏離規格字面要求的做法。 *6. 不支援不等於失敗*: 面對舊版對等端時， |
| 會被視為不支援，因為 | 是 `resources` ，而且不會送出 `ServerCapabilities.Resources` 。 `null`會被視為不支援，因為 `resources/list` 未包含它，而且不會送出 `get_alerts` 。不帶該權杖的 `tools/list` 呼叫會以 `tools/call` 失敗，而用戶端仍會使用 2026-07-28，且不會 `get_forecast` 。 `-32010`實務做法 `initialize`. | *不支援表示改用其他途徑；失敗則表示需要調查。.* 7. 輸出結構描述的反面案例 |
| 在 | 下，兩個對等端都會回傳 `--bad-output`，而且不會 `"temperature_c": "warm"` 。 `conditions`. `CallToolAsync` 在兩個時代中，均會不帶錯誤地回傳該結果。 `TryToolAsync` 會根據 `outputSchema` 檢查結果，並報告 `failed`. | 伺服器 <strong>必須</strong> 回傳符合輸出結構描述的結構化結果，而用戶端 <strong>應</strong> 驗證這些結果 ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

每項檢查都會因正確原因而失敗。在停用
`RefusePermissionDowngrade` 中的權限檢查和結構描述檢查時，第 5 及第 7 項檢查
會失敗，且執行結果會以代碼 1 結束：

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 的行為

以上行為來自上述執行結果，以及
[`McpClientImpl.cs` v2.4.1 中的](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
自我測試會逐項驗證，因此任何會改變這些行為的 SDK 變更都會令
執行失敗。

- **探測遇到任何 JSON-RPC 錯誤都會退回,** 除了 `-32020`, `-32021`,
  及 `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  其中包括 `-32010`。SDK 不會特別處理權限錯誤，
  這就是實驗室會包裝 `ConnectAsync`.
- **的原因。**
  ([HTTP 400 和 404 會退回，其他狀態碼則不會](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  L393-L408 `HttpRequestException`401 或 403 會顯示為
  ，因此透過 HTTP 時，SDK 已會拒絕將權限錯誤視為時代訊號。
- <strong>探測逾時會退回</strong>
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  用戶端亦會在探測時傳送 `notifications/cancelled` 。
- **固定版本的用戶端仍會進行探測，,** 接著在 `McpException` 之前擲出例外
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  訊息指出伺服器「似乎要求 initialize 交握」，
  即使探測因 `-32010`而被拒絕。請查看追蹤記錄以找出
  真正原因。
- **空的探索結果並非退回訊號.** `{}` 會擲出例外，
  `JsonException` 因為缺少必要的 `DiscoverResult` 成員。課程中的
  stdio 表格將「不是 `DiscoverResult`的結果」視為
  舊版，而 Python 實驗室會退回。C# 用戶端則會明確報錯。
- **客戶端不會驗證 `structuredContent`.** `CallToolAsync`
  傳回的內容可能會違反 `outputSchema` 而不會報錯。請自行驗證，正如
  自行驗證，正如 `TryToolAsync` 所做的一樣。
- **stdio 讀取器會捨棄不是 JSON 的行**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  傳送亂碼的對等端看起來與保持沉默的對等端無異，而記錄器
  因為位於剖析器之上，所以看不到那些行。

`SchemaCheck` 在 `LabPolicy.cs` 只涵蓋實驗室結構描述所使用的關鍵字：
`type`, `enum`, `required`, `properties`, `items`，以及該 `false` 結構描述
在正式環境中，請使用完整的 JSON Schema 2020-12 驗證器。

## 未經驗證

這些情況並未經過測試，因此本 README 除了以下 SDK 原始碼所述的內容外，並不對它們作出任何聲明：
SDK 原始碼所述的內容：

- **`-32022` 有共同版本，或沒有共同版本.** 凍結的
  對等端只支援一個現代版本，因此無法觸發 SDK 的
  重試路徑
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` 以及 `-32021` 在探測中.** 沒有凍結的對等端會傳送這些內容。
  原始碼會重新拋出兩者的錯誤，而不提供後備方案
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404、405、5xx、重新導向及 HTTP 逾時.** `http_peer.py` 僅
  會回應 400、401 及 403。
- **Linux 和 macOS.** 自我測試只在 Windows 上通過。CI 會在
  `ubuntu-24.04`上執行這項測試，而目前尚未在這個專案中觀察到這種情況。
- **冷啟動.** 回應中的對等端會獲分配 10 秒的
  `DiscoverProbeTimeout`，正如 [C# 卡片](../../cards/csharp.md) 所建議。
  尚未在負載較高的建置代理程式上測量自我測試。
- **OAuth 和 `subscriptions/listen`.** 實驗室測試兩者均未涵蓋。

返回 [課程概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
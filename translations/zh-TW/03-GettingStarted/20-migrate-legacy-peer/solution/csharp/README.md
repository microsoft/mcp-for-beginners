# 使用 C# SDK 遷移 November 對等端

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用與
[Python 解決方案](../python/README.md) 官方 C# SDK
`ModelContextProtocol` 2.4.1，驅動相同、凍結版本的新舊 MCP 對等端，並從線路資料證明實際執行的是哪個版本。請先閱讀
課程 [總覽](../../README.md) 和 [C# 說明卡](../../cards/csharp.md)
。

C 的自我測試會回答與# Python 測試相同的問題
：

- 用戶端能否在沒有 `initialize` 交握的情況下連上 2026-07-28？
- 只有在允許的情況下，才會回退至 2025-11-25 嗎？
- 無聲降級是否會明確失敗？
- 是否會區分「不支援」和「失敗」？

## 必要條件

- **..NET SDK 10.0.404.** 專案的目標版本為 `net10.0`.
- **Python 3.10 或更新版本** 在你的 `PATH` 環境中，例如 `python`。CI 使用 3.13.17。
  對等端只使用 Python 標準函式庫，因此不需要透過 pip 安裝任何項目。若要使用其他直譯器，請設定
  環境變數， `PYTHON` 例如
  。 `$env:PYTHON = "py"`.

唯一的 NuGet 套件是 `ModelContextProtocol` 2.4.1。執行 `dotnet restore`,
自我測試時不需要網路：所有對等端都在你的電腦上執行，而 HTTP
對等端會在 `127.0.0.1`.

## 資料夾內容

| 檔案 | 用途 |
| --- | --- |
| `MigrationLab.csproj` | 主控台應用程式。將警告視為錯誤。 |
| `Program.cs` | 進入點。執行自我測試。 `--trace-dir <folder>` 也會為每個情境寫入一份 JSON Lines 追蹤記錄。 |
| `SelfTest.cs` | 七項檢查。每項會輸出 `PASS` 或 `FAIL` ，若有任何檢查失敗，則以代碼 1 結束。 |
| `LabPolicy.cs` | 本實驗室在 SDK 之上訂定的規則： `ProveRevision`、 `RequireModern` 追蹤記錄防護機制， `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`，以及小型 `outputSchema` 檢查器。 |
| `Wire.cs` | 記錄器和對等端啟動器。 |

對等端不會複製到其他位置。自我測試會在
[`../python`](../python/README.md) 中啟動凍結版本的對等端，並搭配 `python`，讓所有語言都使用
相同的位元組：

| 對等端 | 用途 |
| --- | --- |
| `auth_error_peer.py` | 現代對等端：嚴格遵循 2026-07-28 的伺服器。若有 `WEATHER_TOKEN=let-me-in`, `get_forecast` 便可正常運作。若沒有，呼叫會以 `-32010`. `--guard-discover` 拒絕探測。 |
| `legacy_peer.py` | 凍結版本的 2025-11-25 伺服器。 `--discover-error` 決定它如何回應 `server/discover`. |
| `broken_peer.py` | 永遠不會回應的失效對等端 (`--mode silent`) 或寫入非 JSON 資料 (`--mode garbage`). |
| `http_peer.py` | 凍結版本的 2025-11-25 Streamable HTTP 伺服器，會以 400、401 或 403 回應。 `server/discover` 。 |

## 執行

在存放庫根目錄執行：

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

預期輸出。第一行會顯示你電腦上的完整路徑，而
時間則會有所不同：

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

執行約需 10 秒，大多花在啟動 Python 程序。所有等待
都有時間限制：無回應的對等端會在 0.5 秒後逾時，失效對等端會在
6 秒內失敗，而每個情境的期限為 30 秒。

若要保留線路追蹤記錄，請傳入資料夾：

```powershell
dotnet run --no-build -- --trace-dir traces
```

每個檔案會為每則訊息儲存一個 JSON 物件，其中包含 `seq`, `dir`
(`client->server` 或 `server->client`)，HTTP 情境則包含 HTTP 狀態碼，
以及 JSON-RPC `message`。C# 追蹤記錄不會提交，因為每次執行
都會檢查相同的事實。完成後請刪除資料夾。

## 線路記錄方式

SDK 不會替你記錄線路資料，因此實驗室會在用戶端下方記錄：

- **stdio.** `RecordingClientTransport` 會包裝 `StdioClientTransport`。它
  會記錄用戶端傳送的每一則 `JsonRpcMessage` 訊息，以及 SDK
  讀取的每一則訊息。
- **HTTP.** `RecordingHandler`則會 `DelegatingHandler` 在 `HttpClient` 使用的
  `HttpClientTransport` 下方記錄每個請求本文及回應
  狀態碼和本文。

`ProveRevision` 接著只根據這些訊息判定所屬時代。成功的
`initialize` 可證明是舊版。成功的 `server/discover`之後若只有
帶有 `io.modelcontextprotocol/protocolVersion` 的請求， `_meta`,
則可證明是新版。其他情況都無法證明。

現代追蹤記錄的精簡版。沒有 `initialize` 送出，而每個請求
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

## 各項檢查的證明內容

中以 <strong>粗體</strong> 標示的規則摘錄自規格。標示為 <em>實務</em> 的列則是本
實驗室的工程選擇，而非規格要求。

| 檢查項目 | 證明內容 | 規則 |
| --- | --- | --- |
| 1. 現代對等端，不含 `initialize` | 若保留 `ProtocolVersion` ，用戶端會透過 `null`協商 2026-07-28。線路資料中只有 `auth_error_peer.py`。每個請求都會在 `server/discover`, `tools/list`, `tools/call`中帶有版本。 `_meta`. `structuredContent` 符合 `outputSchema`，且 `RequireModern` 通過。 | 同時支援兩個時代的用戶端 **SHOULD** 使用 `server/discover` 進行探測，再傳送其他請求 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 舊對等端會回退 | `-32601`, `-32602`，而探測時的 `-32000` 都會導致 `initialize`. `NegotiatedProtocolVersion` 仍可正常運作， `2025-11-25`, `get_forecast` 會指出使用舊版，並且 `ProveRevision` 會擲回 `RequireModern` 。空的 `SilentDowngradeException`探索結果會擲回 `{}` ，且不會傳送 `JsonException` 。 `initialize`. | 回退 **MUST NOT** 依據某個特定錯誤碼判定 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. 固定版本的用戶端會拒絕降級 | 若設定 `ProtocolVersion = "2026-07-28"`，用戶端會擲回 `McpException` (「不支援要求的通訊協定版本 '2026-07-28'」) ，且發生於探測之後、 `initialize`之前。線路資料中只有 `server/discover`，因此無法證明。 | 僅支援現代版本的用戶端 **SHOULD** 先進行探測，讓它以可預期的方式失敗，並「向使用者顯示可採取行動的錯誤」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. 無回應與失效對等端都有等待上限 | 忽略探測的對等端會在 `notifications/cancelled` 0.5 秒 `DiscoverProbeTimeout`逾時後， `initialize`接著改用 2025-11-25。若固定使用新版，同一對等端會以 `McpException`失敗。無論是無回應或寫入雜訊的失效對等端，都會在 6 秒內失敗，且其追蹤記錄無法證明所用版本。 `TimeoutException` 舊版伺服器會傳回「由實作定義的錯誤， | 通常 (或 `-32601` ，也可能完全沒有回應」 `-32602`) 。 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。6 秒的限制屬於 <em>實務做法</em>. |
| 5. 驗證不會決定所用時代 | 透過 HTTP 時，探測收到 401 和 403 會擲回 `HttpRequestException`，而且只會送出 `server/discover` 。空的 400 會回退至 2025-11-25，固定版本的用戶端則會拒絕。在 stdio 情境中，SDK 回應 `-32010` 探測時會傳送 `initialize`. `LabPolicy.ConnectAsync` ，它會在 `initialize` 抵達線路前就封鎖請求，但仍允許 `-32601` 對等端回退。 | 雙時代用戶端 **MAY** 先嘗試現代請求，若遇到 `400 Bad Request` ，則 **SHOULD** 檢查本文 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))。401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)而非版本控制。在遇到 `-32010` 後拒絕回退，屬於 <em>實務做法</em>: ，也是本實驗室刻意不完全依照規格字面要求之處。 |
| 6. 不支援不等於失敗 | 針對舊版對等端時， `resources` 屬於不支援，因為 `ServerCapabilities.Resources` 是 `null`，且不會送出 `resources/list` 。 `get_alerts` 屬於不支援，因為 `tools/list` 不包含該項目，且不會送出 `tools/call` 。若 `get_forecast` 呼叫未帶有權杖，則會以 `-32010`失敗，而且用戶端會繼續使用 2026-07-28，且不會傳送 `initialize`. | *實務做法.* 不支援代表選擇其他途徑；失敗則代表需要調查。 |
| 7. 輸出結構描述負向案例 | 若設定 `--bad-output`，兩個對等端都會傳回 `"temperature_c": "warm"` 且不會傳送 `conditions`. `CallToolAsync` ，兩個時代的呼叫都會無錯誤地傳回該結果。 `TryToolAsync` 會依據 `outputSchema` 檢查該結果，並回報 `failed`. | 伺服器 **MUST** 傳回符合輸出結構描述的結構化結果，而用戶端 **SHOULD** 加以驗證 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

每項檢查都會因正確的原因失敗。在
`RefusePermissionDowngrade` 中的權限檢查和結構描述檢查停用時，第 5 和第 7 項檢查
皆會失敗，且執行結果以代碼 1 結束：

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 的行為

這些行為來自上述執行結果，以及
[`McpClientImpl.cs` v2.4.1 的](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
。自我測試會逐一驗證，因此 SDK 若有變更而導致這些行為改變，
執行就會失敗。

- **探測期間發生任何 JSON-RPC 錯誤都會回退，,** 但 `-32020`, `-32021`,
  和 `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  除外。這也包含 `-32010`。SDK 不會將權限錯誤視為特殊情況，
  所以實驗室會包裝 `ConnectAsync`.
- **HTTP 400 和 404 會回退，其他狀態碼則不會**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 或 403 會顯示為 `HttpRequestException`，因此透過 HTTP 時，SDK
  本身就會拒絕將權限錯誤解讀為所屬時代。
- <strong>探測逾時會回退</strong>
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  用戶端也會為探測傳送 `notifications/cancelled` 。
- **固定版本的用戶端仍會進行探測，,** 接著擲回 `McpException` ，且發生於
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  訊息指出伺服器「似乎需要 initialize 交握」，
  即使探測是以 `-32010`拒絕。請查看追蹤記錄以找出
  真正原因。
- **空的探索結果不代表應該回退.** `{}` 會擲回錯誤
  `JsonException` ，因為缺少必要的 `DiscoverResult` 成員。課程中的
  stdio 表格將「不是 `DiscoverResult`的結果」視為
  舊版，而 Python 實驗室會回退。C# 用戶端則會明確失敗。
- **用戶端不會驗證 `structuredContent`.** `CallToolAsync`
  傳回不符合 `outputSchema` 而不會回報錯誤。請自行驗證
  ，正如 `TryToolAsync` 所做的。
- **stdio 讀取器會捨棄不是 JSON 的行**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  寫入亂碼的對等端看起來和沉默的對等端一樣，而記錄器
  無法看到這些行，因為它位於剖析器之上。

`SchemaCheck` 在 `LabPolicy.cs` 只涵蓋實驗室結構描述所使用的關鍵字：
`type`, `enum`, `required`, `properties`, `items`，以及 `false` 結構描述。
在正式環境中，請使用完整的 JSON Schema 2020-12 驗證器。

## 未驗證

這些情況未經測試，因此本 README 除了
SDK 原始碼所述的內容之外，不對這些情況做出任何聲明：

- **`-32022` 有共同支援的版本，或沒有共同支援的版本.** 凍結的
  對等端只支援一個較新的版本，因此無法觸發 SDK 的
  重試路徑
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` 以及 `-32021` 在探測器上.** 沒有任何凍結的對等端會傳送這些內容。
  原始碼會重新拋出這兩種錯誤，不提供後備方案
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404、405、5xx、重新導向和 HTTP 逾時.** `http_peer.py` 只會
  回應 400、401 和 403。
- **Linux 和 macOS.** 自我測試僅在 Windows 上通過。CI 會在
  `ubuntu-24.04`上執行，但目前尚未在這個專案中觀察到此情況。
- **冷啟動.** 回應的對等端會有 10 秒的
  `DiscoverProbeTimeout`，正如 [C# 卡片](../../cards/csharp.md) 所建議的那樣。
  尚未在負載較高的建置代理程式上測量自我測試的結果。
- **OAuth 與 `subscriptions/listen`.** 實驗室未涵蓋這兩者。

返回 [課程總覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
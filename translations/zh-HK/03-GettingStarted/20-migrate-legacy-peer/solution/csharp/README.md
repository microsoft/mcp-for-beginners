# 使用 C# SDK 遷移十一月版對等端

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用與
[Python 方案](../python/README.md) 相同的凍結舊版和新版 MCP 對等端，並# 官方 C SDK
`ModelContextProtocol` 2.4.1，並從線路記錄證明執行的是哪個修訂版本。請先閱讀
課程 [課程概覽](../../README.md) 和 [C# 簡介](../../cards/csharp.md)
。

自我測試會為 C 解答與# Python 測試相同的問題
：

- 客戶端能否在沒有 `initialize` 交握的情況下連接至 2026-07-28？
- 只有在允許的情況下，它才會否退回 2025-11-25？
- 靜默降級會否明確報錯？
- 「不支援」和「失敗」有否區分？

## 先決條件

- **..NET SDK 10.0.404.** 專案目標為 `net10.0`.
- **Python 3.10 或更新版本** 安裝在你的 `PATH` 並以 `python`。CI 使用 3.13.17。對等端只使用 Python 標準程式庫，因此無須安裝任何套件
  。如要使用其他直譯器，請設定
  環境變數， `PYTHON` 例如
  。 `$env:PYTHON = "py"`.

唯一的 NuGet 套件是 `ModelContextProtocol` 2.4.1。完成後， `dotnet restore`,
自我測試不需要網絡：每個對等端都會在你的電腦上執行，而 HTTP
對等端會在 `127.0.0.1`.

## 這個資料夾包含甚麼

| 檔案 | 用途 |
| --- | --- |
| `MigrationLab.csproj` | 主控台應用程式。將警告視為錯誤。 |
| `Program.cs` | 進入點。執行自我測試。 `--trace-dir <folder>` 亦會為每個情境寫入一個 JSON Lines 記錄檔。 |
| `SelfTest.cs` | 七項檢查。每項會輸出 `PASS` 或 `FAIL` ，如有任何檢查失敗，便會以代碼 1 結束。 |
| `LabPolicy.cs` | 實驗室在 SDK 規則之上加設的規則： `ProveRevision`、 `RequireModern` 記錄檢查器 `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`，以及一個小型 `outputSchema` 檢查器。 |
| `Wire.cs` | 記錄器和對等端啟動程式。 |

對等端不會複製到專案中。自我測試會在
[`../python`](../python/README.md) 內啟動凍結的對等端，並使用 `python`，因此每種語言都會傳送
相同的位元組：

| 對等端 | 用途 |
| --- | --- |
| `auth_error_peer.py` | 新式對等端：嚴格遵循 2026-07-28 的伺服器。有 `WEATHER_TOKEN=let-me-in`, `get_forecast` 時可正常運作；沒有的話，呼叫會以 `-32010`. `--guard-discover` 拒絕探測。 |
| `legacy_peer.py` | 凍結的 2025-11-25 伺服器。 `--discover-error` 會決定它如何回應 `server/discover`. |
| `broken_peer.py` | 不會回應的已停止對等端 (`--mode silent`) 或寫入非 JSON 內容 (`--mode garbage`). |
| `http_peer.py` | 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 400、401 或 403 回應。 `server/discover` 並以 400、401 或 403 回應。 |

## 執行

在儲存庫根目錄執行：

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

預期輸出。第一行會顯示你電腦上的完整路徑，而
所需時間則各有不同：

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

整個執行過程約需 10 秒，主要用於啟動 Python 程序。每次等待
都有時限：靜默對等端的探測逾時為 0.5 秒，已停止的對等端會在
6 秒內失敗，而每個情境的期限為 30 秒。

如要保留線路記錄，請傳入資料夾：

```powershell
dotnet run --no-build -- --trace-dir traces
```

每個檔案都會為每則訊息儲存一個 JSON 物件，包括 `seq`, `dir`
(`client->server` 或 `server->client`)，以及 HTTP 情境的 HTTP 狀態，
和 JSON-RPC `message`。C# 記錄不會提交，因為每次執行
都會檢查相同的事實。完成後請刪除該資料夾。

## 如何記錄線路

SDK 不會替你記錄線路，因此實驗室會在客戶端下方記錄：

- **stdio.** `RecordingClientTransport` 會包裝 `StdioClientTransport`。它
  會記錄客戶端傳送的每個 `JsonRpcMessage` 以及 SDK
  讀回的每則訊息。
- **HTTP.** `RecordingHandler`則會在 `DelegatingHandler` 上使用 `HttpClient` ，
  `HttpClientTransport` 記錄每個請求本文和回應
  狀態及本文。

`ProveRevision` 然後只根據這些訊息判斷所屬時代。成功的
`initialize` 可證明是舊版。成功的 `server/discover`，其後只有
請求帶有 `io.modelcontextprotocol/protocolVersion` 的話， `_meta`,
便可證明是新版。其他情況均無法證明。

新式記錄的簡化版本。不會傳送 `initialize` ，而每個請求都
會帶有版本：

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

## 的回退記錄

規則中以 <strong>粗體</strong> 標示的內容是規格引文。標示為 <em>實務做法</em> 的列則屬於本
實驗室的工程選擇，並非規格要求。

| 檢查項目 | 證明內容 | 規則 |
| --- | --- | --- |
| 1. 新式對等端，沒有 `initialize` | 保留 `ProtocolVersion` 後，客戶端會以 `null`協商 2026-07-28，並使用 `auth_error_peer.py`。線路上的內容完全是 `server/discover`, `tools/list`, `tools/call`。每個請求都會在 `_meta`. `structuredContent` 中帶有版本，並且 `outputSchema`符合 `RequireModern` ，檢查亦會通過。 | 同時支援兩個時代的客戶端 <strong>應該</strong> 先以 `server/discover` 進行探測，之後才傳送其他請求 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 舊版對等端會退回舊版 | `-32601`, `-32602`和 `-32000` 在探測時都會導致 `initialize`. `NegotiatedProtocolVersion` 仍可運作， `2025-11-25`, `get_forecast` 會指出使用舊版，而且 `ProveRevision` 會擲出 `RequireModern` 。空的 `SilentDowngradeException`探測結果會擲出 `{}` ，而且不會傳送任何 `JsonException` 。 `initialize`. | 不得 <strong>只根據某一個特定錯誤代碼</strong> 來決定是否回退 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. 固定版本的客戶端會拒絕降級 | 保留 `ProtocolVersion = "2026-07-28"`後，客戶端會擲出 `McpException` (「does not support the requested protocol version '2026-07-28'」) ，且發生於探測之後、 `initialize`之前。線路記錄中只有 `server/discover`，無法證明。 | 只支援新版本的客戶端 <strong>應該</strong> 先進行探測，讓錯誤確定地出現，並「向使用者顯示可採取行動的錯誤訊息」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. 靜默及已停止的對等端都設有時限 | 忽略探測的對等端會在 0.5 秒 `notifications/cancelled` 逾時後收到 `DiscoverProbeTimeout`，接着 `initialize`，並以 2025-11-25 結束。固定版本時，同一對等端會以 `McpException`失敗。靜默或寫入亂碼的已停止對等端會在 6 秒內 `TimeoutException` 失敗，其記錄亦無法證明。 | 舊版伺服器會傳回「由實作定義的錯誤， (通常是 `-32601` 或 `-32602`) ，亦可能完全沒有回應」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。6 秒的時限屬於 <em>實務做法</em>. |
| 5. 驗證不會決定所屬時代 | 使用 HTTP 時，探測收到 401 和 403 會擲出 `HttpRequestException`，而只會傳送 `server/discover` 。空的 400 會退回 2025-11-25，而固定版本的客戶端會拒絕。使用 stdio 時，SDK 會以傳送 `-32010` 來回應探測； `initialize`. `LabPolicy.ConnectAsync` 會阻止請求 `initialize` 到達線路，但仍會讓 `-32601` 對等端退回舊版。 | 支援兩個時代的客戶端 <strong>可以</strong> 先嘗試新式請求；遇到 `400 Bad Request` 時， <strong>應該</strong> 檢查本文 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))。401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本控制。收到 `-32010` 後拒絕回退，是 <em>實務做法</em>: ，也是實驗室刻意偏離規格字面要求之處。 |
| 6. 不支援不等於失敗 | 面對舊版對等端時， `resources` 屬於不支援，因為 `ServerCapabilities.Resources` 是 `null`，而且不會傳送任何 `resources/list` 。 `get_alerts` 屬於不支援，因為 `tools/list` 不包含它，而且不會傳送任何 `tools/call` 。不帶該 token 的 `get_forecast` 呼叫會以 `-32010`失敗，而客戶端會維持在 2026-07-28，且不會傳送任何 `initialize`. | *實務做法.* 不支援代表選擇另一條路徑；失敗則代表需要調查。 |
| 7. 輸出結構描述的負面測試案例 | 保留 `--bad-output`後，兩個對等端都會傳回 `"temperature_c": "warm"` ，而且不會傳送任何 `conditions`. `CallToolAsync` ；在兩個時代中，呼叫都會在沒有錯誤的情況下傳回該結果。 `TryToolAsync` 會根據 `outputSchema` 檢查該結果，並回報 `failed`. | 伺服器 <strong>必須</strong> 傳回符合輸出結構描述的結構化結果，而客戶端 <strong>應該</strong> 驗證這些結果 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

每項檢查都會因正確的原因而失敗。在
`RefusePermissionDowngrade` 中停用權限檢查和結構描述檢查後，第 5 和第 7 項檢查
均告失敗，而執行結果以代碼 1 結束：

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 的行為

以上行為來自上述執行結果，以及
[`McpClientImpl.cs` v2.4.1 的](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
。自我測試會逐一驗證，因此若 SDK 變更導致這些行為改變，
執行便會失敗。

- **探測遇到任何 JSON-RPC 錯誤都會觸發回退，,** 但 `-32020`, `-32021`,
  和 `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  則不包括在內 `-32010`。其中亦包括
  。SDK 不會特別處理權限錯誤，這就是實驗室會包裝 `ConnectAsync`.
- **的原因。HTTP 400 和 404 會觸發回退，其他狀態則不會。**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 或 403 會以 `HttpRequestException`呈現，因此使用 HTTP 時，SDK
  本身已會拒絕將權限錯誤視為時代訊號。
- <strong>探測逾時會觸發回退</strong>
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  客戶端亦會為探測傳送 `notifications/cancelled` 。
- **固定版本的客戶端仍會進行探測，,** 然後擲出 `McpException` ，發生於
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  訊息指出伺服器「似乎需要 initialize 交握」，
  即使探測遭 `-32010`拒絕亦然。請查看記錄以找出
  真正原因。
- **空的探測結果不會觸發回退.** `{}` 會擲出錯誤，
  `JsonException` 因為缺少必要的 `DiscoverResult` 成員。本課程的 stdio 表格會把「並非
  的結果」視為 `DiscoverResult`舊版訊號，而 Python 實驗室會執行回退。C
  客戶端則會明確報錯。# 」的結果」作為
- **客戶端不會驗證 `structuredContent`.** `CallToolAsync`
  會傳回不符合 `outputSchema` 的內容而不會報錯。請驗證它
  自行驗證，正如 `TryToolAsync` 所做的一樣。
- **stdio 讀取器會丟棄非 JSON 的行**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  會寫入垃圾資料的對等端看起來跟沉默的對等端一樣，而記錄器
  無法看到那些行，因為它位於解析器之上。

`SchemaCheck` 中的 `LabPolicy.cs` 只涵蓋實驗室結構描述所用的關鍵字：
`type`, `enum`, `required`, `properties`, `items`，以及 `false` 結構描述。在
正式環境中，請使用完整的 JSON Schema 2020-12 驗證器。

## 未經驗證

這些情況未有經過測試，因此本 README 對它們不作任何聲稱，以下內容除外：
SDK 原始碼所述的內容：

- **`-32022` 有共同版本，或沒有共同版本.** 固定的
  對等端只支援一個較新的版本，因此無法觸發 SDK 的
  重試路徑
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` 以及 `-32021` 在探測中.** 沒有固定的對等端會傳送這些內容。原始碼
  會在沒有後備方案的情況下重新拋出兩者
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404、405、5xx、重新導向及 HTTP 逾時.** `http_peer.py` 只
  會回應 400、401 及 403。
- **Linux 和 macOS.** 自我測試只在 Windows 上通過。CI 會在
  `ubuntu-24.04`上執行，但目前尚未在這個專案中觀察到這種情況。
- **冷啟動.** 作出回應的對等端會取得 10 秒的
  `DiscoverProbeTimeout`，正如 [C# 卡片](../../cards/csharp.md) 所示。
  尚未在負載較高的建置代理程式上測量自我測試。
- **OAuth 和 `subscriptions/listen`.** 實驗室沒有涵蓋兩者。

返回 [課程概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
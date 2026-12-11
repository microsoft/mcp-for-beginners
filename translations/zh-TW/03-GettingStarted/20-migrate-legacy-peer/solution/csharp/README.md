# 使用 C# SDK 遷移 November 對等端

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用與
[Python 解決方案](../python/README.md) 相同的凍結版新舊 MCP 對等端，並搭配官方 C# SDK，
`ModelContextProtocol` 2.4.1，從線路紀錄證明實際執行的是哪個版本。請先閱讀
課程 [概覽](../../README.md) 和 [C# 概覽](../../cards/csharp.md)
。

自我測試會針對 C 回答與# Python 測試相同的問題
：

- 用戶端能否在沒有 `initialize` 交握的情況下連上 2026-07-28？
- 只有在允許時，才會回退至 2025-11-25 嗎？
- 無聲降級會明確報錯嗎？
- 「不支援」和「失敗」有區別嗎？

## 先決條件

- **..NET SDK 10.0.404.** 專案的目標版本為 `net10.0`.
- **Python 3.10 或更新版本** 在你的 `PATH` PATH `python`中。CI 使用 3.13.17。這些
  對等端只使用 Python 標準函式庫，因此不必用 pip 安裝任何項目。
  環境變數 `PYTHON` 例如
  。 `$env:PYTHON = "py"`.

唯一的 NuGet 套件是 `ModelContextProtocol` 2.4.1。完成後， `dotnet restore`,
自我測試不需要網路：所有對等端都在你的電腦上執行，而 HTTP
對等端會在 `127.0.0.1`.

## 資料夾內容

| 檔案 | 用途 |
| --- | --- |
| `MigrationLab.csproj` | 主控台應用程式。將警告視為錯誤。 |
| `Program.cs` | 進入點。執行自我測試。 `--trace-dir <folder>` 也會為每個情境寫入一份 JSON Lines 紀錄。 |
| `SelfTest.cs` | 七項檢查。每項會印出 `PASS` 或 `FAIL` ，若任何檢查失敗，則以代碼 1 結束。 |
| `LabPolicy.cs` | 實驗室在 SDK 之上制定的規則： `ProveRevision`、 `RequireModern` 紀錄防護機制、 `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`以及一個小型 `outputSchema` 檢查器。 |
| `Wire.cs` | 紀錄器和對等端啟動器。 |

這些對等端不會複製到專案中。自我測試會在
[`../python`](../python/README.md) 中 `python`啟動凍結版對等端，因此所有語言都會使用
相同的位元組：

| 對等端 | 用途 |
| --- | --- |
| `auth_error_peer.py` | 現代版對等端：嚴格遵循 2026-07-28 的伺服器。搭配 `WEATHER_TOKEN=let-me-in`, `get_forecast` 即可運作。若沒有它，呼叫會以 `-32010`. `--guard-discover` 失敗。 |
| `legacy_peer.py` | 凍結版 2025-11-25 伺服器。 `--discover-error` 會決定它如何回應 `server/discover`. |
| `broken_peer.py` | 永遠不回應的無效對等端 (`--mode silent`) 或寫入非 JSON 內容 (`--mode garbage`). |
| `http_peer.py` | 凍結版 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 400、401 或 403 回應。 |

## 執行

在儲存庫根目錄執行：

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

預期輸出。第一行會顯示你電腦上的完整路徑，而
時間可能有所不同：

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

執行約需 10 秒，大多花在啟動 Python 程序。所有等待時間
都有上限：無回應的對等端會在 0.5 秒後逾時，無效對等端會在
6 秒內失敗，而每個情境的期限為 30 秒。

若要保留線路紀錄，請傳入資料夾：

```powershell
dotnet run --no-build -- --trace-dir traces
```

每個檔案都會為每則訊息保存一個 JSON 物件，其中包含 `seq`, `dir`
(`client->server` 或 `server->client`)，以及 HTTP 情境的 HTTP 狀態碼，
和 JSON-RPC `message`。C# 的紀錄不會提交到版本控制，因為每次執行都
會檢查相同的事實。完成後請刪除該資料夾。

## 線路紀錄的方式

SDK 不會替你記錄線路，因此實驗室會在用戶端下方記錄：

- **stdio.** `RecordingClientTransport` 會包裝 `StdioClientTransport`。它會
  記錄用戶端送出的每個 `JsonRpcMessage` 以及 SDK
  讀取的每則訊息。
- **HTTP.** `RecordingHandler`則會使用 `DelegatingHandler` 來記錄 `HttpClient` 所
  `HttpClientTransport` 使用的每個要求本文，以及回應
  狀態碼和本文。

`ProveRevision` 接著只根據這些訊息判定所用的版本。成功的
`initialize` 可證明是舊版。成功的 `server/discover`後面若只有
帶有 `io.modelcontextprotocol/protocolVersion` 的要求， `_meta`,
則可證明是新版。其他情況都無法證明。

現代版紀錄的精簡內容。不會送出 `initialize` ，而且每個要求
都會帶有版本：

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

對 `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## 的回退紀錄

每項檢查的證明內容 <strong>粗體</strong> 中的規則引述規格。標示為 <em>實務作法</em> 的列則是本
實驗室的工程選擇，而非規格要求。

| 檢查項目 | 證明內容 | 規則 |
| --- | --- | --- |
| 1. 現代版對等端，不使用 `initialize` | 設定 `ProtocolVersion` 為啟用時，用戶端會透過 `null`協商出 2026-07-28。線路內容完全符合 `auth_error_peer.py`。每個要求都會在 `server/discover`, `tools/list`, `tools/call`中帶有版本。 `_meta`. `structuredContent` 符合 `outputSchema`，而且 `RequireModern` 通過。 | 支援新舊兩種版本的用戶端 **SHOULD** 先以 `server/discover` 進行探測，再發出其他要求 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 舊版對等端會回退 | `-32601`, `-32602`以及 `-32000` 在探測時都會導致 `initialize`. `NegotiatedProtocolVersion` 依然可運作， `2025-11-25`, `get_forecast` 會標示為舊版，並且 `ProveRevision` 會擲回 `RequireModern` 。空的 `SilentDowngradeException`探索結果會擲回 `{}` ，且不會送出任何 `JsonException` 。 `initialize`. | 回退 **MUST NOT** 取決於某個特定錯誤代碼 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. 固定版本的用戶端拒絕降級 | 設定為 `ProtocolVersion = "2026-07-28"`時，用戶端會擲回 `McpException` (「不支援要求的通訊協定版本 '2026-07-28'」) ，時間點是在探測之後、 `initialize`之前。線路上只有 `server/discover`，因此無法證明。 | 僅支援新版的用戶端 **SHOULD** 先進行探測，以便確定性地失敗，並「向使用者顯示可採取行動的錯誤」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. 無回應和無效的對等端都會受到時間限制 | 忽略探測的對等端會在 0.5 秒 `notifications/cancelled` 後收到 `DiscoverProbeTimeout`，接著 `initialize`回到 2025-11-25。若固定使用新版，相同的對等端會以 `McpException`失敗。無效的對等端無論無回應或寫入亂碼，都會在 6 秒內失敗，而且其紀錄仍無法證明。 `TimeoutException` 舊版伺服器會回覆「由實作定義的錯誤， | 常見情況是 (或 `-32601` ，也可能完全沒有回應」 `-32602`) stdio ([。6 秒的上限屬於](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))實務作法 *。*. |
| 5. 驗證永遠不會決定使用哪個版本 | 透過 HTTP 時，探測收到 401 或 403 會擲回 `HttpRequestException`，而且只會送出 `server/discover` 。空的 400 會回退至 2025-11-25，固定使用新版的用戶端則會拒絕。透過 stdio 時，SDK 會以 `-32010` 回應探測，方法是送出 `initialize`. `LabPolicy.ConnectAsync` ，在送到線路之前便會攔截該回應， `initialize` 而且仍允許 `-32601` 對等端回退。 | 支援新舊兩種版本的用戶端 **MAY** 先嘗試現代版要求，若遇到 `400 Bad Request` ，則 **SHOULD** 檢查本文 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))。401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本控制。遇到 `-32010` 時拒絕回退，屬於 *實務作法，*: 也是本實驗室刻意偏離規格字面要求之處。 |
| 6. 不支援不等於失敗 | 面對舊版對等端時， `resources` 屬於不支援，因為 `ServerCapabilities.Resources` 是 `null`，而且不會送出任何 `resources/list` 。 `get_alerts` 屬於不支援，因為 `tools/list` 不包含它，而且不會送出任何 `tools/call` 。不帶該權杖的 `get_forecast` 呼叫會以 `-32010`失敗，而用戶端仍維持 2026-07-28，不會送出任何 `initialize`. | *實務作法.* 不支援代表改用其他途徑。失敗代表需要調查。 |
| 7. 輸出結構描述的負面案例 | 設定為 `--bad-output`時，兩個對等端都會回傳 `"temperature_c": "warm"` ，且不會有任何 `conditions`. `CallToolAsync` ；在新舊兩種版本中，該呼叫都會原樣回傳結果，不產生錯誤。 `TryToolAsync` 會根據 `outputSchema` 檢查結果，並回報 `failed`. | 伺服器 **MUST** 回傳符合輸出結構描述的結構化結果，而用戶端 **SHOULD** 驗證這些結果 ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

每項檢查都會因正確的原因失敗。在停用
`RefusePermissionDowngrade` 中的權限檢查和結構描述檢查後，第 5 和第 7 項檢查
便會失敗，且執行結果以代碼 1 結束：

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 的行為

這些行為來自上述執行結果，以及
[`McpClientImpl.cs` v2.4.1 的](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
自我測試會逐項斷言這些行為，因此若 SDK 變更導致行為不同，
執行就會失敗。

- **探測遇到任何 JSON-RPC 錯誤都會回退，,** 但 `-32020`, `-32021`,
  和 `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  除外。這也包括 `-32010`。SDK 不會特別處理權限錯誤，
  因此實驗室會包裝 `ConnectAsync`.
- **HTTP 400 和 404 會回退，其他狀態碼則不會**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 或 403 會顯示為 `HttpRequestException`，因此透過 HTTP 時，SDK
  本來就會拒絕將權限錯誤視為版本差異。
- <strong>探測逾時會回退</strong>
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  用戶端在探測時也會送出 `notifications/cancelled` 。
- **固定版本的用戶端仍會進行探測,** ，接著擲回 `McpException` ，時間點是在
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  訊息指出伺服器「似乎要求 initialize 交握」，
  即使探測因 `-32010`而遭拒也一樣。請查看紀錄以找出
  真正原因。
- **空的探索結果不代表應該回退.** `{}` 會擲回
  `JsonException` ，因為缺少必要的 `DiscoverResult` 成員。本課程的 stdio 表格將「非
  的結果」視為 `DiscoverResult`舊版，而 Python 實驗室會回退。C
  用戶端則會明確失敗。# 客戶端會明確失敗。
- **用戶端不會驗證 `structuredContent`.** `CallToolAsync`
  會回傳破壞 `outputSchema` 而不會顯示錯誤。請自行驗證
  自行驗證，正如 `TryToolAsync` 所做的一樣。
- **stdio 讀取器會捨棄不是 JSON 的行**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  傳送無意義內容的對端看起來和沉默的對端一樣，而記錄器
  看不到那些行，因為它位於剖析器上層。

`SchemaCheck` 在 `LabPolicy.cs` 僅涵蓋實驗室結構描述所使用的關鍵字：
`type`, `enum`, `required`, `properties`, `items`，以及 `false` 結構描述。在
正式環境中，請使用完整的 JSON Schema 2020-12 驗證器。

## 未驗證

這些案例未經測試，因此本 README 對它們不做任何超出
SDK 原始碼所述內容的聲明：

- **`-32022` 具有共同版本時，或沒有共同版本時.** 凍結的
  對端只支援一個較新的版本，因此無法觸發 SDK 的
  重試路徑
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` 以及 `-32021` 在探測時.** 沒有任何凍結的對端會傳送這些內容。
  原始碼會直接重新拋出這兩種錯誤，不提供備援處理
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404、405、5xx、重新導向和 HTTP 逾時.** `http_peer.py` 只
  會回應 400、401 和 403。
- **Linux 和 macOS.** 自我測試僅在 Windows 上通過。CI 會在
  `ubuntu-24.04`上執行，但目前尚未在此專案中觀察到這種情況。
- **冷啟動.** 負責回應的對端會取得 10 秒的
  `DiscoverProbeTimeout`，如同 [C# 卡片](../../cards/csharp.md) 所建議的那樣。
  尚未在負載較高的建置代理程式上測量自我測試。
- **OAuth 和 `subscriptions/listen`.** 實驗室未涵蓋這兩者。

返回 [課程總覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
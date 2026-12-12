# 使用 C# SDK

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用與
[Python 解決方案](../python/README.md) 相同的凍結舊版和新版 MCP 對等端# 官方 C
`ModelContextProtocol` 2.4.1，並從網絡通訊內容證明實際執行的是哪個版本。請先閱讀
課程 [課程概覽](../../README.md) 和 [C# 介紹卡](../../cards/csharp.md)
。

自我測試會針對 C 回答與# Python 測試相同的問題
：

- 用戶端能否在沒有 `initialize` 握手的情況下連接至 2026-07-28？
- 只有在允許的情況下，它才會回退至 2025-11-25 嗎？
- 無聲降級會否明確報錯？
- 「不支援」和「失敗」有否區分？

## 先決條件

- **..NET SDK 10.0.404.** 此專案的目標版本為 `net10.0`.
- **Python 3.10 或更新版本** 在你的 `PATH` 作為 `python`。CI 使用 3.13.17。對等端只使用 Python 標準函式庫，因此無需安裝任何套件
  ，亦無需使用 pip 安裝。若要使用其他直譯器，請設定
  環境變數， `PYTHON` ，例如
  例子 `$env:PYTHON = "py"`.

唯一的 NuGet 套件是 `ModelContextProtocol` 2.4.1。完成後 `dotnet restore`,
自我測試無需網絡連線：每個對等端都在你的電腦上執行，而 HTTP
對等端會在 `127.0.0.1`.

## 此資料夾內有甚麼

| 檔案 | 用途 |
| --- | --- |
| `MigrationLab.csproj` | 主控台應用程式。將警告視為錯誤。 |
| `Program.cs` | 進入點。執行自我測試。 `--trace-dir <folder>` 亦會為每個情境寫入一份 JSON Lines 追蹤記錄。 |
| `SelfTest.cs` | 七項檢查。每項會輸出 `PASS` 或 `FAIL` ，若任何檢查失敗，則以代碼 1 結束。 |
| `LabPolicy.cs` | 實驗室在 SDK 之上訂定的規則： `ProveRevision`， `RequireModern` 追蹤記錄防護， `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`，以及一個小型 `outputSchema` 檢查器。 |
| `Wire.cs` | 記錄器和對等端啟動器。 |

對等端不會複製。自我測試會在
[`../python`](../python/README.md) 中啟動凍結的對等端， `python`讓每種語言都使用
相同的位元組：

| 對等端 | 用途 |
| --- | --- |
| `auth_error_peer.py` | 現代對等端：嚴格遵循 2026-07-28 規格的伺服器。使用 `WEATHER_TOKEN=let-me-in`, `get_forecast` 時可正常運作。若沒有它，呼叫會以 `-32010`. `--guard-discover` 拒絕探測。 |
| `legacy_peer.py` | 凍結的 2025-11-25 伺服器。 `--discover-error` 會決定它如何回應 `server/discover`. |
| `broken_peer.py` | 不會作出回應的失效對等端 (`--mode silent`) ，或輸出非 JSON 內容 (`--mode garbage`). |
| `http_peer.py` | 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 400、401 或 403 回應。 |

## 執行

在儲存庫根目錄中執行：

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

預期輸出。第一行會顯示你電腦上的完整路徑，而所需
時間亦會有所不同：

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

執行約需 10 秒，主要用於啟動 Python 程序。每次等待
均有時限：無聲對等端的探測逾時時間為 0.5 秒，失效對等端會在
6 秒內失敗，而每個情境的時限為 30 秒。

若要保留網絡追蹤記錄，請傳入資料夾：

```powershell
dotnet run --no-build -- --trace-dir traces
```

每個檔案都會為每則訊息儲存一個 JSON 物件，當中包括 `seq`, `dir`
(`client->server` 或 `server->client`)，以及 HTTP 情境的 HTTP 狀態碼
和 JSON-RPC `message`。C# 追蹤記錄不會提交，因為每次執行都會
檢查相同的事實。完成後請刪除資料夾。

## 如何記錄網絡通訊

SDK 不會替你記錄網絡通訊，因此實驗室會在用戶端下方記錄：

- **stdio.** `RecordingClientTransport` 會包裝 `StdioClientTransport`。它會
  記錄每一則由用戶端傳送的 `JsonRpcMessage` 訊息，以及 SDK
  讀取的每一則訊息。
- **HTTP.** `RecordingHandler`則會包裝一個 `DelegatingHandler` ，並在 `HttpClient` 上記錄每個
  `HttpClientTransport` 請求內文，以及回應的
  狀態碼和內文。

`ProveRevision` 之後只根據這些訊息判定所屬時期。成功的
`initialize` 可證明是舊版。成功的 `server/discover`之後若只出現
帶有 `io.modelcontextprotocol/protocolVersion` 的請求，則 `_meta`,
可證明是現代版。其他情況一概無法證明。

現代版追蹤記錄的精簡內容。沒有 `initialize` 發出，而每個請求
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

## 每項檢查的證明內容

以 <strong>粗體</strong> 標示的規則引述規格。標示為 <em>實務做法</em> 的項目則是本
實驗室的工程選擇，並非規格要求。

| 檢查 | 證明內容 | 規則 |
| --- | --- | --- |
| 1. 現代對等端，不帶 `initialize` | 在 `ProtocolVersion` 保留的情況下，用戶端會透過 `null`協商 2026-07-28。網絡通訊內容完全符合 `auth_error_peer.py`。每個請求都會在 `server/discover`, `tools/list`, `tools/call`中帶有版本。 `_meta`. `structuredContent` 符合 `outputSchema`，而 `RequireModern` 亦會通過。 | 同時支援兩個時期的用戶端 <strong>應該</strong> 先以 `server/discover` 進行探測，再發出其他請求 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 舊版對等端會回退 | `-32601`, `-32602`，而探測時的 `-32000` 都會使 `initialize`. `NegotiatedProtocolVersion` 仍可正常運作， `2025-11-25`, `get_forecast` 會指明為舊版，而 `ProveRevision` 會擲出 `RequireModern` 。空的 `SilentDowngradeException`探索結果會擲出 `{}` ，且不會傳送 `JsonException` 。 `initialize`. | 回退 <strong>不得</strong> 依據某一個特定錯誤代碼 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. 固定版本的用戶端拒絕降級 | 使用 `ProtocolVersion = "2026-07-28"`時，用戶端會擲出 `McpException` (「不支援所要求的通訊協定版本 '2026-07-28'」) ，時間在探測之後、 `initialize`之前。網絡通訊內容只有 `server/discover`，因此無法證明結果。 | 只支援現代版本的用戶端 <strong>應該</strong> 先進行探測，以確保能以確定的方式失敗，並「向用戶顯示可採取行動的錯誤」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. 無聲及失效對等端均受時限約束 | 忽略探測的對等端會在 0.5 秒的 `notifications/cancelled` 逾時後收到 `DiscoverProbeTimeout`，然後 `initialize`，並以 2025-11-25 結束。若固定版本，該對等端會以 `McpException`失敗。無論是保持沉默還是輸出亂碼，失效對等端都會在 6 秒內失敗，而且其追蹤記錄仍無法證明結果。 `TimeoutException` 舊版伺服器會以「由實作定義的錯誤回應 | 通常 (或 `-32601` ，亦可能完全沒有回應」 `-32602`) 。 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。6 秒的時限屬於 <em>實務做法</em>. |
| 5. 驗證永不決定所屬時期 | 使用 HTTP 時，探測收到 401 或 403 會擲出 `HttpRequestException`，而只會發出 `server/discover` 。空的 400 回應會回退至 2025-11-25，而固定版本的用戶端會拒絕回退。使用 stdio 時，SDK 會透過傳送 `-32010` 來回應探測， `initialize`. `LabPolicy.ConnectAsync` 會阻止請求 `initialize` 傳送至網絡，並仍會讓 `-32601` 對等端回退。 | 支援兩個時期的用戶端 <strong>可以</strong> 先嘗試現代版本的請求；若出現 `400 Bad Request` ，則 <strong>應該</strong> 檢查內文 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))。401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本控制。在 `-32010` 之後拒絕回退，屬於 <em>實務做法</em>: ，是實驗室刻意偏離規格字面要求之處。 |
| 6. 不支援不等於失敗 | 對舊版對等端而言， `resources` 屬於不支援，因為 `ServerCapabilities.Resources` 是 `null`，而且不會發出 `resources/list` 。 `get_alerts` 屬於不支援，因為 `tools/list` 不包含它，而且不會發出 `tools/call` 。未帶權杖的呼叫會以 `get_forecast` 失敗，而用戶端仍停留在 2026-07-28，且沒有 `-32010`。 `initialize`. | *實務做法.* 不支援表示要選擇其他途徑。失敗則表示要調查原因。 |
| 7. 輸出結構描述負面測試 | 使用 `--bad-output`時，兩個對等端都會傳回 `"temperature_c": "warm"` ，而且不會有 `conditions`. `CallToolAsync` ；在兩個時期中，呼叫都會無錯誤地傳回該結果。 `TryToolAsync` 會根據 `outputSchema` 檢查結果，並報告 `failed`. | 伺服器 <strong>必須</strong> 傳回符合輸出結構描述的結構化結果，而用戶端 <strong>應該</strong> 驗證結果 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

每項檢查都會因正確原因而失敗。在停用
`RefusePermissionDowngrade` 中的權限檢查和結構描述檢查後，第 5 和第 7 項檢查
均告失敗，而執行結果以代碼 1 結束：

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 的行為

這些行為是根據以上執行結果，以及
[`McpClientImpl.cs` v2.4.1 版本的](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
得出的。自我測試會逐項驗證，因此若 SDK 變更導致這些行為改變，
執行就會失敗。

- **探測收到任何 JSON-RPC 錯誤都會觸發回退,** 但 `-32020`, `-32021`,
  和 `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  除 `-32010`外亦包括
  。SDK 不會將權限錯誤視為特殊情況，這就是為甚麼實驗室會包裝 `ConnectAsync`.
- **。HTTP 400 和 404 會觸發回退，其他狀態碼則不會**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 或 403 會顯示為 `HttpRequestException`，因此使用 HTTP 時，SDK
  已會拒絕將權限錯誤視為時期訊號。
- <strong>探測逾時會觸發回退</strong>
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  用戶端也會在探測時傳送 `notifications/cancelled` 。
- **固定版本的用戶端仍會進行探測,** 然後擲出 `McpException` ，時機在
  `initialize`
  ([之前](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  L437-L449
  。訊息指出伺服器「似乎要求進行 initialize 握手」， `-32010`即使探測因
  而被拒絕。請查看追蹤記錄以找出
- **真正原因。.** `{}` 空的探索結果並非回退訊號
  `JsonException` 會擲出錯誤， `DiscoverResult` 因為缺少必要的
  成員。本課程的 stdio 表格會將「結果並非 `DiscoverResult`」視為
  舊版，而 Python 實驗室會回退。C# 用戶端則會明確報錯。
- **用戶端不會驗證 `structuredContent`.** `CallToolAsync`
  會傳回破壞 `outputSchema` 的內容，且不會報錯。請自行驗證
  ，正如 `TryToolAsync` 所做的一樣。
- **stdio 讀取器會捨棄非 JSON 的行**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  會寫入亂碼的對端看起來與靜默無聲的對端一樣，而記錄器
  無法看到那些行，因為它位於解析器之上。

`SchemaCheck` 在 `LabPolicy.cs` 僅涵蓋實驗室結構描述所使用的關鍵字：
`type`, `enum`, `required`, `properties`, `items`，以及該 `false` 結構描述。
在正式環境中，請使用完整的 JSON Schema 2020-12 驗證器。

## 未經驗證

這些情況未有測試，因此本 README 除了
SDK 原始碼所述的內容外，並不對它們作出任何聲明：

- **`-32022` 有共同支援版本時，或沒有共同支援版本時.** 固定版本的
  對端只支援一個較新的版本，因此無法觸發 SDK 的
  重試路徑
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` 以及 `-32021` 在探測過程中.** 沒有固定版本的對端會傳送這些內容。原始碼
  會在沒有備援處理的情況下重新拋出兩者
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404、405、5xx、重新導向及 HTTP 逾時.** `http_peer.py` 僅
  會回應 400、401 及 403。
- **Linux 和 macOS.** 自我測試只在 Windows 上通過。CI 會在
  `ubuntu-24.04`上執行測試，而這個平台尚未在此專案中經過測試。
- **冷啟動.** 會作答的對端會獲分配 10 秒的
  `DiscoverProbeTimeout`逾時時間，正如 [C# 卡片](../../cards/csharp.md) 所示。
  尚未在負載較高的建置代理程式上測量自我測試的表現。
- **OAuth 及 `subscriptions/listen`.** 實驗室沒有涵蓋這兩者。

返回 [課程概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
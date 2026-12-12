# 使用 C 遷移 November 對等端# SDK

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用同一組已凍結的新舊 MCP 對等端，執行
[Python 方案](../python/README.md) 配合官方 C# SDK，
`ModelContextProtocol` 2.4.1，並從線上通訊證明執行的是哪個版本。先閱讀
這份 [課程概覽](../../README.md) 和 [C# 介紹](../../cards/csharp.md)
。

自我測試會為 C 解答相同問題，# 就如 Python 測試為
Python 解答一樣：

- 用戶端能否在沒有 `initialize` 握手的情況下到達 2026-07-28？
- 只有在你允許時，它才會回退至 2025-11-25 嗎？
- 靜默降級會否明確報錯？
- 「不支援」和「失敗」有否區分？

## 先決條件

- **..NET SDK 10.0.404.** 專案的目標版本是 `net10.0`.
- **Python 3.10 或更新版本** 在你的 `PATH` 作為 `python`。CI 使用 3.13.17。對等端只使用 Python 標準程式庫，因此無須安裝任何套件
  。如要使用 pip 安裝。若要使用其他直譯器，請設定
  環境變數， `PYTHON` 例如
  唯一的 NuGet 套件是 `$env:PYTHON = "py"`.

2.4.1。完成後， `ModelContextProtocol` 自我測試無須網絡：每個對等端都在你的電腦上執行，而 HTTP `dotnet restore`,
對等端會監聽
此資料夾內有甚麼 `127.0.0.1`.

## 檔案

| 用途 | 主控台應用程式。將警告視為錯誤。 |
| --- | --- |
| `MigrationLab.csproj` | 進入點。執行自我測試。 |
| `Program.cs` | 亦會為每個情境寫入一個 JSON Lines 追蹤記錄。 `--trace-dir <folder>` 七項檢查。每項會輸出 |
| `SelfTest.cs` | 或 `PASS` ，如有任何檢查失敗，便會以代碼 1 結束。 `FAIL` 實驗室在 SDK 之上訂立的規則： |
| `LabPolicy.cs` | 、 `ProveRevision`追蹤記錄防護， `RequireModern` 以及一個小型 `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`檢查器。 `outputSchema` 記錄器和對等端啟動程式。 |
| `Wire.cs` | 對等端不會複製。自我測試會在 |

中啟動已凍結的對等端，並透過
[`../python`](../python/README.md) 讓每種語言都使用 `python`相同的資料：
對等端

| 用途 | 現代對等端：嚴格遵循 2026-07-28 的伺服器。有 |
| --- | --- |
| `auth_error_peer.py` | 時可正常運作；沒有時，呼叫會以 `WEATHER_TOKEN=let-me-in`, `get_forecast` 失敗。 `-32010`. `--guard-discover` 亦會拒絕該探測。 |
| `legacy_peer.py` | 已凍結的 2025-11-25 伺服器。 `--discover-error` 會決定它如何回應 `server/discover`. |
| `broken_peer.py` | 不會回應的失效對等端 (`--mode silent`) 或寫入非 JSON 內容 (`--mode garbage`). |
| `http_peer.py` | 已凍結的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 400、401 或 403 回應。 |

## 執行

在儲存庫根目錄執行：

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

預期輸出。第一行會顯示你電腦上的完整路徑，而
時間會有所不同：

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

執行約需 10 秒，大部分時間用於啟動 Python 程序。所有等待時間
都有上限：靜默對等端的探測逾時為 0.5 秒，失效對等端會在
6 秒內失敗，而每個情境的時限為 30 秒。

如要保留線上追蹤記錄，請傳入資料夾：

```powershell
dotnet run --no-build -- --trace-dir traces
```

每個檔案都會為每則訊息保存一個 JSON 物件，並包含 `seq`, `dir`
(`client->server` 或 `server->client`)（HTTP 情境的 HTTP 狀態碼）、
以及 JSON-RPC `message`。C# 追蹤記錄不會提交，因為每次執行都會
檢查相同事實。完成後請刪除該資料夾。

## 如何記錄線上通訊

SDK 不會替你記錄線上通訊，因此實驗室會在用戶端下方記錄：

- **stdio.** `RecordingClientTransport` 會包裝 `StdioClientTransport`。它會
  記錄用戶端傳送的每個 `JsonRpcMessage` ，以及 SDK
  讀取的每則訊息。
- **HTTP.** `RecordingHandler`則會在 `DelegatingHandler` 上使用 `HttpClient` ，記錄每個請求本文和回應
  `HttpClientTransport` 狀態及本文。
  然後只根據這些訊息判斷所屬時期。成功的

`ProveRevision` 證明是舊版。成功的
`initialize` ，後面只有 `server/discover`帶有
的請求， `io.modelcontextprotocol/protocolVersion` 便證明是新版。其他情況均未能證明。 `_meta`,
現代追蹤記錄的節錄。沒有

發出，而每個請求 `initialize` 都帶有版本：
對

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

進行回退時的追蹤記錄 `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## 每項檢查的證明內容

中以 <strong>粗體</strong> 標示的是規格原文。標為 <em>實務做法</em> 的項目則是本
實驗室的工程選擇，而非規格要求。

| 檢查 | 證明內容 | 規則 |
| --- | --- | --- |
| 1. 現代對等端，不使用 `initialize` | 在保留 `ProtocolVersion` 的情況下，用戶端會以 `null`與 2026-07-28 協商。線上通訊完全符合 `auth_error_peer.py`。每個請求都會在 `server/discover`, `tools/list`, `tools/call`中帶有版本，並且 `_meta`. `structuredContent` 符合 `outputSchema`，而且 `RequireModern` 成功。 | 支援兩個時期的用戶端 **SHOULD** 先以 `server/discover` 探測，再發出任何其他請求 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 舊版對等端會回退 | `-32601`, `-32602`，而探測時的 `-32000` 都會導致 `initialize`. `NegotiatedProtocolVersion` 仍可運作， `2025-11-25`, `get_forecast` 會標示為舊版，並且 `ProveRevision` 會擲出 `RequireModern` 。空白的 `SilentDowngradeException`探索結果會擲出 `{}` ，而且不會傳送任何 `JsonException` 。回退 `initialize`. | MUST NOT <strong>只由某個特定錯誤代碼觸發</strong> stdio ([3. 固定版本的用戶端會拒絕降級](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 使用 | 時，用戶端會擲出 `ProtocolVersion = "2026-07-28"`「不支援要求的通訊協定版本 '2026-07-28'」 `McpException` (探測後、) 之前。線上通訊只包含 `initialize`，而且未能證明。 `server/discover`僅支援現代版本的用戶端 | SHOULD **先進行探測，以便確定性地失敗，並「向用戶顯示可採取行動的錯誤」** 版本控制 ([4. 靜默及失效對等端的等待時間有上限](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 忽略探測的對等端會在 0.5 秒 | 後收到 `notifications/cancelled` ，然後 `DiscoverProbeTimeout`，並以 2025-11-25 結束。固定版本時，同一對等端會以 `initialize`失敗。靜默或寫入垃圾內容的失效對等端會在 6 秒內 `McpException`失敗，而其追蹤記錄仍未能證明。 `TimeoutException` 舊版伺服器會回應「由實作定義的錯誤， | 通常是 (或 `-32601` ，也可能完全沒有回應」 `-32602`) stdio ([。6 秒的上限屬於](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))實務做法 *5. 驗證不會決定所屬時期*. |
| 使用 HTTP 時，探測收到 401 和 403 會擲出 | ，而且只會發出 `HttpRequestException`。空白的 400 會回退至 2025-11-25，而固定版本的用戶端會拒絕回退。使用 stdio 時，SDK 會回應 `server/discover` 探測並傳送 `-32010` 封鎖該探測， `initialize`. `LabPolicy.ConnectAsync` 令它無法送上線路，但仍會讓 `initialize` 對等端回退。 `-32601` 支援兩個時期的用戶端 | MAY **先嘗試現代請求；如遇到** ， `400 Bad Request` SHOULD <strong>檢查本文</strong> Streamable HTTP ([。401 和 403 代表](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))授權 [問題，而非版本控制。遇到](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)時拒絕回退，屬於 `-32010` 實務做法 *，是實驗室刻意偏離規格字面要求的做法。*: 6. 不支援不等於失敗 |
| 面對舊版對等端時， | 屬於不支援，因為 `resources` 是 `ServerCapabilities.Resources` ，而且不會發出任何 `null`。 `resources/list` 屬於不支援，因為 `get_alerts` 不包含它，而且不會發出任何 `tools/list` 。不帶該 token 的 `tools/call` 呼叫會以 `get_forecast` 失敗，而用戶端會留在 2026-07-28，且不會發出 `-32010`。 `initialize`. | *實務做法.* 不支援代表選擇其他途徑；失敗代表需要調查。 |
| 7. 輸出結構描述的負面案例 | 使用 `--bad-output`時，兩個對等端都會傳回 `"temperature_c": "warm"` 而且不會傳回 `conditions`. `CallToolAsync` ；兩個時期的呼叫都會在沒有錯誤的情況下傳回該結果。 `TryToolAsync` 會根據 `outputSchema` 檢查結果，並報告 `failed`. | 伺服器 **MUST** 傳回符合輸出結構描述的結構化結果，而用戶端 **SHOULD** 驗證結果 ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

每項檢查都會因正確原因而失敗。在停用
`RefusePermissionDowngrade` 中的權限檢查和結構描述檢查後，第 5 和第 7 項檢查
失敗，執行亦以代碼 1 結束：

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 的行為

以下行為來自上述執行結果，以及
[`McpClientImpl.cs` 的 v2.4.1 版本](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
自我測試會逐項斷言，因此若 SDK 變更導致行為改變，
執行便會失敗。

- **探測遇到任何 JSON-RPC 錯誤都會回退，,** 除了 `-32020`, `-32021`,
  和 `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  其中包括 `-32010`。SDK 不會特別處理權限錯誤，
  因此實驗室會包裝 `ConnectAsync`.
- **HTTP 400 和 404 會回退，其他狀態則不會**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 或 403 會以 `HttpRequestException`呈現，因此使用 HTTP 時，SDK
  已會拒絕將權限錯誤視為所屬時期。
- <strong>探測逾時會回退</strong>
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  用戶端亦會為探測傳送 `notifications/cancelled` 。
- **固定版本的用戶端仍會進行探測，,** 然後擲出 `McpException` ，早於
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  訊息指出伺服器「似乎要求 initialize 握手」，
  即使探測因 `-32010`而遭拒絕也一樣。請查看追蹤記錄以找出
  真正原因。
- **空白的探索結果不會觸發回退.** `{}` 會擲出錯誤
  `JsonException` ，因為缺少必要的 `DiscoverResult` 成員。課程中的 stdio 表格將「不是
  的結果」視為 `DiscoverResult`舊版，而 Python 實驗室會回退。C
  用戶端則會明確失敗。# 用戶端會明確失敗。
- **客戶端不會驗證 `structuredContent`.** `CallToolAsync`
  會傳回破壞 `outputSchema` 而不會報錯。請自行驗證
  正如 `TryToolAsync` 所做的一樣。
- **stdio 讀取器會丟棄非 JSON 行**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  寫出亂碼的對等端看起來與沒有回應的對等端一樣，而記錄器
  位於剖析器之上，因此看不到這些行。

`SchemaCheck` 在 `LabPolicy.cs` 只涵蓋實驗室結構描述所用的關鍵字：
`type`, `enum`, `required`, `properties`, `items`，以及 `false` 結構描述
在正式環境中，請使用完整的 JSON Schema 2020-12 驗證器。

## 未經驗證

這些情況未有測試，因此除以下內容外，本 README 不會對它們作出任何聲稱：
SDK 原始碼所述內容：

- **`-32022` 有共同版本，或沒有共同版本.** 這些固定的
  對等端只支援一個現代版本，因此無法觸發 SDK 的
  重試路徑
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` 以及 `-32021` 在探測中.** 沒有固定的對等端會傳送這些內容。
  原始碼會重新拋出這兩種錯誤，不會使用後備方案
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404、405、5xx、重新導向及 HTTP 逾時.** `http_peer.py` 只
  會回應 400、401 及 403。
- **Linux 和 macOS.** 自我測試只在 Windows 上通過。CI 會在
  `ubuntu-24.04`上執行，但目前尚未在此專案中觀察到這種情況。
- **冷啟動.** 回應的對等端會獲分配 10 秒
  `DiscoverProbeTimeout`，正如 [C# 卡片](../../cards/csharp.md) 所示。
  尚未在負載中的建置代理程式上測量自我測試。
- **OAuth 和 `subscriptions/listen`.** 實驗室不涵蓋這兩者。

返回 [課程總覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
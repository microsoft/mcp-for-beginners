# 遷移一個 11 月版的同儕端，並證明實際使用的協定

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

升級 SDK 並不能告訴你連線使用的是哪個協定。以 2026-07-28 建置的
用戶端仍可能和舊伺服器使用 2025-11-25 通訊，而且不會發生任何錯誤。這個實驗室會探測新舊同儕端，只有在你允許時才
退回 11 月版，並記錄線路追蹤
以證明實際使用的版本。
為你開啟的線路追蹤

可以把它想成打電話時，開頭先問：「你會說新版
方言嗎？」如果對方用新版回答，你就繼續聊。如果對方說：「會，但只支援
這些版本」，你就選其中一個，並繼續使用新版方言。如果對方
一頭霧水或沒有回應，你就切換成舊版方言，但前提是你
有權這麼做。如果對方說：「你無權撥打這個號碼」，你
就不會切換方言，而是去取得許可。

## 學習目標

- 比較 2025-11-25 與 2026-07-28 連線在線路上的差異。
- 使用 `server/discover` 進行探測，並處理規格定義的所有結果。
- 製作一個要求使用 2026-07-28 的用戶端，遇到不相容時明確報錯，而不是降級。
- 不要讓權限錯誤進入你的回退邏輯。
- 對不支援的功能和執行失敗採取不同處理方式。
- 找出 Python、TypeScript、C#、Java 和 Rust 的遷移差異，並
  逐一對照同一份共用的線路逐字稿。

## 先備條件

請先完成 [無狀態請求與明確控制代碼](../17-stateless-core/README.md)
。這會介紹 `server/discover`、每個請求的 `_meta`，以及本實驗室重複使用的共用
線路逐字稿。

| 語言 | 執行環境 | 固定版本的 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解答](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# 解答](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust 解答](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java 解答](solution/java/README.md) |

本實驗室可離線執行。所有同儕端都是本機程序，不需要雲端資源或
憑證。主要流程使用 Python，凍結版的 Python 同儕端
位於 [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) ，可供所有語言使用。TypeScript、
C#、Rust 和 Java 解答會使用各自的 SDK 驅動相同的同儕端，並
記錄各自的追蹤。Java SDK 2.2.0 沒有自動回退功能，因此 Java
解答會將降級設為明確的選擇。每種語言也都有一張
[遷移卡](#language-deltas)。Go 僅提供參考說明。

## 兩個版本之間的變更

以下是 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
移除的 `initialize` 交握與工作階段 (SEP-2575、SEP-2567)。這些
是在線路上看得到的變更：

| | 2025-11-25 (之前) | 2026-07-28 (之後) |
| --- | --- | --- |
| 開啟 | `initialize`，接著 `notifications/initialized` | 選用 `server/discover` 探測 |
| 版本資訊的位置 | 在交握中，每個連線一次 | 在 `_meta` 每個請求中 |
| 伺服器識別資訊 | `serverInfo` 位於 `initialize` 結果 | `io.modelcontextprotocol/serverInfo` 結果中 `_meta` |
| 狀態 | 每個連線一個工作階段 (`Mcp-Session-Id` 在 HTTP 上) | 無；每個請求各自獨立 ([生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| 結果 | 純結果物件 | 包含 `resultType`，例如 `"complete"` (SEP-2322)；清單結果也包含 `ttlMs` 和 `cacheScope` (SEP-2549) |
| 版本不符 | 伺服器在回覆中選擇版本 | `-32022` `UnsupportedProtocolVersionError` 與 `data.supported` ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

在 Python 中，伺服器端的變更很小。 `MCPServer` 會取代 `FastMCP`，而且
相同的程序仍會接受舊用戶端的交握。這就是為什麼同一台伺服器會
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)產生下方的前後
追蹤：

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

用戶端的變更才是降級可能藏身之處。手工建置的各層仍使用 SDK 2.3.0
說 2025-11-25。 `Client` 預設會進行探測：

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

完整內容見 [Python 遷移卡](cards/python.md) ，其中包含完整的前後版本比較、模式表格和擷取的
追蹤記錄。

## 讀取線路：舊版、新版與回退

這是本實驗室加註說明的逐字稿，取自已提交的三份
追蹤記錄 [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)。每一個 `→` 或 `←`
行都是一則 JSON-RPC 訊息，已壓縮，並在欄位遭到刪減時以 `…` 標示。
`→` 表示用戶端傳送至伺服器， `←` 表示伺服器傳送至用戶端。

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

追蹤檔案也包含 `event` 之類的記錄，例如 `probe` 和 `negotiated`.
這些是用戶端的備註，不是線路訊息。 `prove_revision()` 會忽略
這些記錄，只根據訊息判斷所處的版本時期。

> [!TIP]
> 這份逐字稿供閱讀使用。機器驗證使用的版本則是
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 無狀態核心課程中的
> 版本。 [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> 會將它與任何語言的伺服器進行比對重播，如
> [檢查所有語言是否符合同一份逐字稿](#check-every-language-against-one-transcript).

## 決定何時回退

stdio [向後相容規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
指出，支援兩個時期的用戶端 <strong>應該</strong> 先使用 `server/discover`
進行探測，再傳送任何其他請求。結果會決定使用哪個時期：

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

回退 <strong>不得</strong> 只依據某個特定錯誤碼判斷，因為舊版
伺服器收到未知的前置`initialize` 請求時，可能會回覆「由實作定義的
錯誤」， (常見情況是 `-32601` 或 `-32602`) 完全沒有回覆」
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### 結果

| 探測結果 | 規格裁定 | 本實驗室的 `negotiate()` | SDK 2.3.0 `mode="auto"` | 測試 |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | 新版。從 `supportedVersions`. | 中選取一個版本 | 新版 | `test_discover_success_runs_modern` |
| (b) `-32022` 採用雙方共同支援的版本 | 新版。使用列出的版本；不要回退。 | 會使用該版本重試一次 | 重試一次 | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`，沒有雙方共同支援的版本 | 新版。不要回退。 | `NoMutualVersionError` | 如果 `supported` 只列出新版，則會引發錯誤；否則就回退 | `test_no_mutual_version_never_falls_back` |
| `-32020` 或 `-32021` | 可辨識的新版本錯誤表示伺服器使用新版 | `ModernPeerError` | 回退 | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`、其他錯誤，或非 `DiscoverResult` | 舊版。回退。 | 僅在允許時回退 | 回退 | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) 逾時前沒有收到回覆 | 舊版。回退。 | 僅在允許時回退；逾時時間可注入 | 10 秒後回退 | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| 權限錯誤 (`-32010`，本實驗室使用的由實作定義錯誤碼) | 按字面解讀就是「任何其他錯誤」，因此視為舊版 | `PermissionDeniedError`；絕不回退 | 回退 | `test_permission_error_on_the_probe_never_falls_back` |

SDK 欄位的內容取自 `negotiate_auto` 中的
`mcp/client/_probe.py` (L52-114)。SDK 遇到雙方共同支援的版本時，會重試 `-32022` (L72-77)
，並對其他所有 JSON-RPC 錯誤傳送 `initialize` 內容 (L80-81)。其探測
逾時設定為 `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

權限這一列是本實驗室刻意偏離規格字面解讀之處。
版本控制頁面
[指出](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
「除可辨識的新版本錯誤外，任何情況都表示伺服器是舊版」。
本實驗室將權限錯誤視為無法判定版本的證據，並會停止。
用戶端始終可以採取這種做法：僅支援新版的用戶端在此處無論如何都會失敗，而
未經許可傳送的 `initialize` 也無法解決
權限問題。

### Streamable HTTP 結果

在 HTTP 上，支援兩個時期的用戶端 <strong>可以</strong> 先嘗試新版請求。在
`400 Bad Request`上， <strong>應該</strong> 檢查內文：可辨識的新版本錯誤表示應重試或更正請求；若內文為空或無法辨識，則應
回退
。
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| 回應 | 本實驗室 | 測試 |
| --- | --- | --- |
| 400，且內文為空 | 可能是舊版。僅在允許時回退。 | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 或 403 | `PermissionDeniedError`，即使允許使用舊版也一樣 | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx、405、3xx 或逾時 | `PeerUnavailableError`。服務中斷不能作為判斷版本時期的依據。 | 由原則程式碼涵蓋；沒有凍結版同儕端 |

HTTP 規則關注的是 `400` 內文。 `401` 或 `403` 是由
[授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
而非版本控制所導致，因此本實驗室絕不會將它視為版本時期的證據。TypeScript SDK 的
探測原則也會採取相同判斷。SDK 2.3.0 的 `mode="auto"` 則不會：在 HTTP 上，
單獨出現的 401 會變成 JSON-RPC 錯誤，導致用戶端降級。
`test_sdk_auto_mode_downgrades_on_a_bare_401` 會記錄這種行為，讓你
了解本實驗室為何要加以包裝。

> [!IMPORTANT]
> 因為缺少權杖而降級，會掩蓋真正的問題。用戶端
> 會以 2025-11-25 連線，之後才失敗，或是以較少功能正常運作，而
> 沒有人檢查憑證。在考慮版本時期之前，請先引發權限錯誤。
> 。

## 讓靜默降級直接失敗

規格的相容性矩陣指出，僅支援新版的用戶端連線至舊版
伺服器時會失敗；用戶端 <strong>應該</strong> 先進行探測，以便明確失敗，
並「向使用者提供可採取行動的錯誤訊息」
([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
本實驗室會以兩種方式強制執行：

1. **連線時.** `negotiate(allow_legacy=False)` 會在
   `DowngradeRefusedError` 探測結果顯示為舊版時引發錯誤。
2. **從追蹤記錄判斷.** `require_modern(records)` 會引發錯誤， `SilentDowngradeError`
   除非線路上顯示 `server/discover` 成功，而且後續每個
   請求都帶有 `2026-07-28` 在 `_meta`中。可將它用作 CI 防護措施。

`test_client_requiring_modern_fails_loudly_on_old_peer` 涵蓋這兩種情況。
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 則會顯示
第二道防護為何重要： `Client(mode="2026-07-28")` 不會傳送探測，因此
舊版同儕端會先執行 `tools/call` ，之後 SDK 才拒絕回覆。追蹤記錄
會顯示呼叫已執行，而 `require_modern` 則會標記此情況。

## 不支援不等於失敗

當同儕端未宣告某項功能，或未列出某個工具時，本實驗室
回報 `unsupported` 且不傳送任何內容。若 `failed` 失敗」結果表示請求
已送出，但發生問題：JSON-RPC 錯誤、 `isError`，或結果
違反工具的 `outputSchema`規範。這兩者需要不同的修正方式。不支援
表示你要選擇其他途徑。失敗則表示你需要調查原因。

《 [工具規範](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
指出伺服器 **MUST** 傳回符合輸出
結構化結果，而用戶端 **SHOULD** 驗證這些結果。SDK 2.3.0 會在
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) 時進行驗證，並引發「工具傳回無效的結構化內容」錯誤 (L1154)。
實驗室將其回報為 `failed`不支援」，在兩個時期皆如此。

| 案例 | 結果 | 測試 |
| --- | --- | --- |
| `structuredContent` 符合 `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` 不符合 `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| 缺少 resources capability 的舊版對端 | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## 語言差異

每個 SDK 都在某處保留 2025-11-25 作為預設值，因此單靠升級可能會
讓你繼續使用舊版修訂。本表說明要變更哪些內容。每張卡片都有
詳細資訊與原始碼行。

| 語言 | 之前 (2025-11-25 風格) | 之後 (2026-07-28) | 降級陷阱 | 來源 | 卡片 |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` 搭配 `mode="auto"` 或 `mode="2026-07-28"` | 透過 HTTP 時， `mode="auto"` 遇到單純的 401 就會降級；指定版本則不會傳送探測請求 | [遷移至 v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x； `server.connect(new StdioServerTransport())`; `client.connect(transport)` | 用戶端、伺服器與核心皆為 2.4.0，並搭配 `@modelcontextprotocol/node` 2.1.2; `serveStdio()` 或 `createMcpHandler()` 搭配 `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | 預設值 `connect()` 仍是 2025 年的交握版本 | [支援 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | 具狀態的 HTTP； `ProtocolVersion` 停留在較早的修訂版本 | `ProtocolVersion = "2026-07-28"` 適用於伺服器與用戶端選項； `WithHttpTransport(o => o.Stateless = true)` | 未指定版本的用戶端會在 5 秒 `DiscoverProbeTimeout`後回退，冷啟動時可能會錯過這段時間 | [v2.0.0 版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` 以及 `.client`，包括舊版無狀態伺服器 | `io.modelcontextprotocol.modern.server.McpServer` 以及 `.modern.client.McpClient`；Spring AI `protocol=MODERN` | 舊版無狀態模式不是 2026-07-28；未設定時，Spring AI 仍維持舊版 | [v2.2.0 版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` 搭配 `ClientLifecycleMode::Discover` 或 `Auto`; `with_legacy_session_mode(false)` | `serve()` 仍會執行 `initialize` | [rmcp-v3.0.0 版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go 和 Ruby 並非本課程涵蓋的項目。
[Go 和 Ruby 參考說明](cards/reference-go-ruby.md) 涵蓋 Go 1.9.0 的
`StreamableHTTPOptions.Stateless` 以及 Ruby 1.13.0 的訂閱匯流排。

> [!NOTE]
> 差異列取自各 SDK 的標記版本發布說明與原始碼。以下
> 共用逐字稿已於 2026-12-04 在每種語言中執行。每張卡片
> 也會指出作者執行了哪些其他程式碼片段。

### 使用同一份逐字稿檢查每種語言

每種語言的無狀態核心伺服器都會重播相同的九個步驟，
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 搭配
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)。請分別執行：
`03-GettingStarted/17-stateless-core/solution/<language>`:

| 語言 | 資料夾 | 建置 | 逐字稿測試 | 在此執行 |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | 是： `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` 接著 `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | 是，需使用 stdio 權宜方案 (見下文) |
| C# | `dotnet` | `dotnet restore` 接著 `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | 是： `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | 是： `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | 是： `Ran 1 test`, `OK` |

命令使用 Windows 路徑。在 macOS 或 Linux 上，請使用正斜線。
範例 CI 會為全部五種語言執行相同的逐字稿。

逐字稿發現一項 SDK 差異。TypeScript SDK 2.4.0 的 `serveStdio`
在第一個新式請求後就停止檢查通訊協定版本，因此
不支援的版本會傳送到伺服器，而不是傳回 `-32022`。TypeScript 的解決方案會加入有標籤的逐請求檢查。
TypeScript
[卡片](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
會說明這件事。

此 [功能支援矩陣](capability-matrix.md) 會針對每項功能和
語言，列出可證明其功能的測試、預期會
不支援的案例，以及標示為 UNVERIFIED 的原因。

選用的 [帶日期的遠端觀察結果](remote-observations/README.md) 顯示
為何這項區別很重要：12 月 5 日，Microsoft Learn 拒絕了新式
探索，而另外選取的舊版連線則協商使用 2025-06-18。
這些擷取結果不會改變課程設定的 7 月目標。一般實驗室仍可離線執行。

## 層級與工具回答的是不同問題

- **SDK 層級.** 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk),
  中，Rust 和 Ruby 為 Tier 1，Java 為 Tier 2。層級不保證
  擴充功能支援： [SDK 層級頁面](https://modelcontextprotocol.io/community/sdk-tiers)
  指出，Tasks 等擴充功能「並非任何層級的必要要求」。
- **三項檢查，三個問題.** 還原套件可回答「指定的
  版本是否可解析？」 [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  成功則可回答「這部伺服器是否回應了這個用戶端？」通過
  [上游一致性](https://github.com/modelcontextprotocol/conformance)
  情境測試則可回答「伺服器的行為是否符合該情境的預期？」
  一致性 v0.1.16 發布於 2026-03-27，早於 2026-07-28
  修訂版本，因此請確認情境測試涵蓋你要使用的修訂版本。以上三項
  都無法告訴你特定連線使用了哪個修訂版本；追蹤記錄可以。
  。

## 執行實驗室

從 [`solution/python`](solution/python/README.md)開始，安裝指定版本的 SDK
，然後依序測試新式對端和舊版對端：

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

預期輸出：

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

第二個命令會刻意以代碼 1 結束。
[Python 解決方案](solution/python/README.md) 列出其他對端：不回應的
對端、傳回垃圾資料的對端，以及以權限錯誤拒絕連線的對端。

## 驗證

從 `solution/python`開始，執行：

```powershell
python -W error -m unittest -v test_migration
```

預期 `Ran 25 tests` 和 `OK`。測試套件不需要網路；等待無回應對端的測試會在 0.5 秒逾時，而非持續等待。它
也會檢查：
。

- 已提交的變更前、變更後與回退追蹤記錄，證明了 2025-11-25、
  2026-07-28 及刻意回退的情況；新的擷取結果也與它們相符
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 會拒絕將 `x-mcp-header` 註解加在 `float` 參數上，若在
  註冊工具時這麼做 (`test_x_mcp_header_is_validated_at_registration`).
  《 [工具規範](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  僅允許將該註解用於整數、字串和布林值參數。

《 [Python 解決方案 README](solution/python/README.md#verify) 會說明全部 25 項
測試各自證明的內容。

## 來源出處

- 規範 2026-07-28：
  [stdio 回溯相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP 回溯相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  以及 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`，以及
  `src/mcp/server/mcpserver/tools/base.py`。
  [v2.3.0 版本說明](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  說明了註冊時的 `x-mcp-header` 驗證 (#3620).
- TypeScript、C#、Java、Rust、Go 和 Ruby 的原始碼都列在各自的
  [卡片](#language-deltas).
- 中的凍結對端 `solution/python` 只使用標準程式庫產生
  通訊線路上的位元組，因此升級 SDK 不會改變它們傳送的內容。

返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
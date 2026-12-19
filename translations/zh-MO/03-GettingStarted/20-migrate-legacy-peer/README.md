# 遷移 November 對等端，並證明使用了哪個通訊協定

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

升級 SDK 並不能告訴你連線使用哪個通訊協定。以
2026-07-28 建置的客戶端，仍可能與舊
伺服器使用 2025-11-25 通訊，而且不會出現任何錯誤。在這個實驗中，你會探測新舊對等端，只有在獲准時才回退
至 November 修訂版，並記錄通訊線路追蹤
以證明實際使用了哪個修訂版。

可以把它想像成打電話時，先問：「你會說新
方言嗎？」如果對方用新方言回答，你便繼續交談。如果對方說：「會，但只會說
這些版本」，你便選其中一個版本，並繼續使用新方言。如果對方
不明所以或沒有回答，你便改用舊方言，但前提是你
獲准這樣做。如果對方說：「你無權致電這個號碼」，你
就不會改用另一種方言，而是先去取得許可。

## 學習目標

- 比較 2025-11-25 與 2026-07-28 連線的通訊線路差異。
- 使用 `server/discover` 進行探測，並處理規格定義的所有結果。
- 建立一個要求使用 2026-07-28 的客戶端，讓它明確失敗，而不是降級。
- 不要讓權限錯誤進入回退邏輯。
- 以不同方式回報不受支援的功能和失敗的功能。
- 找出 Python、TypeScript、C#、Java 和 Rust 的
  遷移差異，並逐一對照同一份通訊線路記錄。

## 先決條件

請先完成 [無狀態請求與明確控制代碼](../17-stateless-core/README.md)
。該課程介紹了 `server/discover`、每個請求的 `_meta`以及本實驗重用的共用
通訊線路記錄。

| 語言 | 執行環境 | 固定版本的 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解答](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# 解答](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust 解答](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2，Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java 解答](solution/java/README.md) |

本實驗離線進行。所有對等端都是本機程序，不需要雲端資源或
憑證。主要教學使用 Python，而凍結的 Python 對等端
位於 [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) ，可供所有語言使用。TypeScript、
C#、Rust 和 Java 解答會使用各自的 SDK 操作相同的對等端，並
記錄各自的追蹤。Java SDK 2.2.0 沒有自動回退功能，因此 Java
解答會明確選擇是否降級。每種語言也會附有一份
[遷移卡](#language-deltas)。Go 僅提供參考說明。

## 兩個修訂版之間的變更

在 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
中，已移除 `initialize` 握手與工作階段 (SEP-2575、SEP-2567)。以下
是你可以在通訊線路上觀察到的變更：

| | 2025-11-25 (之前) | 2026-07-28 (之後) |
| --- | --- | --- |
| 開啟連線 | `initialize`，然後 `notifications/initialized` | 可選的 `server/discover` 探測 |
| 版本所在位置 | 在握手中，每個連線一次 | 在 `_meta` 中，每個請求都會帶上 |
| 伺服器識別資料 | `serverInfo` 在 `initialize` 結果中 | `io.modelcontextprotocol/serverInfo` 在結果中 `_meta` |
| 狀態 | 每個連線一個工作階段 (`Mcp-Session-Id` 透過 HTTP) | 沒有；每個請求獨立處理 ([生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| 結果 | 純結果物件 | 包含 `resultType`，例如 `"complete"` (SEP-2322)；清單結果也包含 `ttlMs` 和 `cacheScope` (SEP-2549) |
| 版本不相符 | 伺服器在回覆中選取版本 | `-32022` `UnsupportedProtocolVersionError` 搭配 `data.supported` ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

在 Python 中，伺服器的變更很小。 `MCPServer` 會取代 `FastMCP`，而
同一個程序仍會接受舊客戶端的握手。這就是為甚麼同一個伺服器會產生以下的
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)，包括變更前
和變更後的追蹤記錄：

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

客戶端的變更才是降級可能發生之處。自行建構的通訊層仍使用
SDK 2.3.0 的 2025-11-25。 `Client` 預設會進行探測：

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

這份 [Python 遷移卡](cards/python.md) 包含完整的變更前後內容，以及
模式表和擷取到的追蹤記錄。

## 讀取通訊線路：變更前、變更後與回退

這是本實驗附註解的逐字稿，內容取自已提交的三份
追蹤記錄，位於 [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)。每個 `→` 或 `←`
行都是一則 JSON-RPC 訊息，已壓縮格式，並在 `…` 欄位處省略了內容。
`→` 代表客戶端傳送至伺服器， `←` 代表伺服器傳送至客戶端。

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

追蹤檔案也包含 `event` 等記錄，例如 `probe` 以及 `negotiated`.
這些是客戶端的備註，並非通訊線路訊息。 `prove_revision()` 會忽略
這些內容，並只根據訊息判斷所屬時代。

> [!TIP]
> 這份逐字稿供閱讀之用。機器驗證用的版本
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 位於
> 無狀態核心課程中。 [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> 會使用任何語言的伺服器重播這份逐字稿，如
> [以同一份逐字稿檢查各種語言](#check-every-language-against-one-transcript).

## 決定何時回退

中的 [stdio 向後相容規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
指出，支援兩個時代的客戶端 <strong>應</strong> 使用 `server/discover`
在任何其他請求之前進行探測。結果會決定所屬時代：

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

回退 <strong>不得</strong> 以某個特定錯誤代碼作為條件，因為舊版
伺服器對未知的探測前`initialize` 請求會回覆「由實作定義的
錯誤」， (常見情況是 `-32601` 或 `-32602`) 完全沒有回覆」
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio 結果

| 探測結果 | 規格裁定 | 本實驗的 `negotiate()` | SDK 2.3.0 `mode="auto"` | 測試 |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | 新式伺服器。從 `supportedVersions`. | 中選取一個版本 | 新式 | `test_discover_success_runs_modern` |
| (b) `-32022` 且雙方支援的版本 | 新式伺服器。使用列出的版本；不要回退。 | 會以該版本重試一次 | 重試一次 | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`，沒有雙方支援的版本 | 新式伺服器。不要回退。 | `NoMutualVersionError` | 若 `supported` 只列出新式版本便會引發錯誤；否則會回退 | `test_no_mutual_version_never_falls_back` |
| `-32020` 或 `-32021` | 可識別的新式錯誤表示伺服器是新式伺服器 | `ModernPeerError` | 回退 | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`、其他錯誤，或結果不是 `DiscoverResult` | 舊式伺服器。回退。 | 只有在獲准時才回退 | 回退 | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) 在逾時前沒有回覆 | 舊式伺服器。回退。 | 只有在獲准時才回退；逾時可注入設定 | 10 秒後回退 | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| 權限錯誤 (`-32010`，本實驗使用的實作定義代碼) | 按字面解讀即為「任何其他錯誤」，因此視為舊式 | `PermissionDeniedError`；絕不回退 | 回退 | `test_permission_error_on_the_probe_never_falls_back` |

SDK 欄的資料取自 `negotiate_auto` 中的
`mcp/client/_probe.py` (L52-114)。SDK 遇到雙方支援的版本時會重試，見 `-32022` (L72-77)
，並會對所有其他 JSON-RPC 錯誤傳送 `initialize` ，見 (L80-81)。其探測
逾時設定為 `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

權限錯誤這一列，是本實驗刻意偏離規格字面規定的地方。
該
[版本控制頁面](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
指出，除了可識別的新式錯誤以外，任何情況都「表示伺服器是舊式伺服器」
。本實驗將權限錯誤視為無法證明任何一方，並
停止操作。客戶端始終可以這樣處理：僅支援新式版本的客戶端在此處會失敗，
而且未經授權傳送的 `initialize` 也無法解決
權限問題。

### Streamable HTTP 結果

在 HTTP 上，支援兩個時代的客戶端 <strong>可以</strong> 先嘗試新式請求。在
`400 Bad Request`中，客戶端 <strong>應</strong> 檢查本文：可識別的新式錯誤
表示應重試或修正請求；空白或無法識別的本文則表示
回退
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| 回應 | 本實驗 | 測試 |
| --- | --- | --- |
| 本文為空的 400 回應 | 可能是舊式伺服器。只有在獲准時才回退。 | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 或 403 | `PermissionDeniedError`，即使允許使用舊式版本也一樣 | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx、405、3xx 或逾時 | `PeerUnavailableError`。服務中斷並不能證明所屬時代。 | 由政策程式碼涵蓋；沒有凍結的對等端 |

HTTP 規則關注的是 `400` 本文。 `401` 或 `403` 來自
[授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
而非版本控制，因此本實驗不會將其視為時代資訊。TypeScript SDK 的
探測政策也採取相同判斷。SDK 2.3.0 的 `mode="auto"` 則沒有：透過 HTTP 時，
單獨的 401 會變成 JSON-RPC 錯誤，導致客戶端降級。
`test_sdk_auto_mode_downgrades_on_a_bare_401` 會記錄這種行為，讓你
了解本實驗為甚麼要包裝處理。

> [!IMPORTANT]
> 因缺少權杖而降級會掩蓋真正的問題。客戶端
> 會以 2025-11-25 連線，之後才失敗；或者雖然可以運作，功能卻較少，而
> 沒有人會檢查憑證。在考慮所屬時代之前，先引發
> 權限錯誤。

## 讓靜默降級直接失敗

規格的相容性矩陣指出，僅支援新式版本的客戶端連線至舊式
伺服器時會失敗，而且客戶端 <strong>應</strong> 先進行探測，以確保失敗
的結果可預期，並「向使用者顯示可採取行動的錯誤」
([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
本實驗透過兩種方式強制執行：

1. **連線時.** `negotiate(allow_legacy=False)` 會在
   `DowngradeRefusedError` 探測結果顯示伺服器為舊式時引發錯誤。
2. **從追蹤記錄中.** `require_modern(records)` 會引發錯誤， `SilentDowngradeError`
   除非通訊線路顯示成功的 `server/discover` ，而且其後的每個
   請求都帶有 `2026-07-28` ，位於 `_meta`。可將其用作 CI 防護檢查。

`test_client_requiring_modern_fails_loudly_on_old_peer` 兩者都涵蓋在內。
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 會顯示
為何第二道防護很重要： `Client(mode="2026-07-28")` 不會傳送探測，因此
舊對等端會先執行請求，然後 SDK 才拒絕回覆。追蹤記錄 `tools/call` 會顯示呼叫已執行，而
會將其標示出來。 `require_modern` 不受支援不等於失敗

## 不受支援不等於失敗

當對等端沒有宣告某項功能，或沒有列出某個工具時，本實驗
回報 `unsupported` 並且不會傳送任何內容。若 `failed` 結果表示請求
已送出，但發生錯誤：JSON-RPC 錯誤、 `isError`，或結果
違反工具的 `outputSchema`。兩者需要不同的修正方法。不支援
表示要選擇另一種做法。失敗則表示要調查原因。

《 [工具規範](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
》指出，伺服器 **MUST** 傳回符合輸出
結構描述的結構化結果，而用戶端 **SHOULD** 驗證這些結果。SDK 2.3.0 會在
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) 驗證，並引發「工具傳回無效的結構化內容」 (L1154)。
實驗室將此回報為 `failed`，兩個時期皆如此。

| 情況 | 結果 | 測試 |
| --- | --- | --- |
| `structuredContent` 符合 `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` 違反 `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| 不具備 resources 能力的舊版對等端 | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## 語言差異

每個 SDK 都會在某處保留 2025-11-25 作為預設值，因此單純升級可能會
讓你仍使用舊版修訂版。本表列出需要變更的項目。每張卡片均列有
詳細資料及原始碼行。

| 語言 | 之前 (2025-11-25 樣式) | 之後 (2026-07-28) | 降級陷阱 | 來源 | 卡片 |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` 搭配 `mode="auto"` 或 `mode="2026-07-28"` | 透過 HTTP 時， `mode="auto"` 遇到單純的 401 回應便會降級；指定版本則不會傳送探測請求 | [遷移至 v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x； `server.connect(new StdioServerTransport())`; `client.connect(transport)` | 用戶端、伺服器及核心均為 2.4.0，並搭配 `@modelcontextprotocol/node` 2.1.2; `serveStdio()` 或 `createMcpHandler()` 搭配 `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | 預設值 `connect()` 仍是 2025 年的握手方式 | [支援 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | 有狀態 HTTP； `ProtocolVersion` 仍停留在較早的修訂版 | `ProtocolVersion = "2026-07-28"` 套用於伺服器及用戶端選項； `WithHttpTransport(o => o.Stateless = true)` | 未指定版本的用戶端會在 5 秒後回退 `DiscoverProbeTimeout`，冷啟動可能會錯過這個時限 | [v2.0.0 版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` 以及 `.client`，包括舊版無狀態伺服器 | `io.modelcontextprotocol.modern.server.McpServer` 以及 `.modern.client.McpClient`；Spring AI `protocol=MODERN` | 舊版無狀態模式並非 2026-07-28；若未設定，Spring AI 仍會使用舊版 | [v2.2.0 版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` 搭配 `ClientLifecycleMode::Discover` 或 `Auto`; `with_legacy_session_mode(false)` | `serve()` 仍會執行 `initialize` | [rmcp-v3.0.0 版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

本課程不涵蓋 Go 和 Ruby。
[Go 和 Ruby 參考說明](cards/reference-go-ruby.md) 介紹 Go 1.9.0 的
`StreamableHTTPOptions.Stateless` 以及 Ruby 1.13.0 的訂閱匯流排。

> [!NOTE]
> 差異列取自各 SDK 標記版本的發行說明及原始碼。下方的
> 共用逐字稿已於 2026-12-04 在每種語言中執行。每張卡片
> 會說明作者執行了其他哪些程式碼片段。

### 使用同一份逐字稿檢查每種語言

每種語言的無狀態核心伺服器都會重播相同的九個步驟
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 搭配
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)。請分別執行各項測試
`03-GettingStarted/17-stateless-core/solution/<language>`:

| 語言 | 資料夾 | 建置 | 逐字稿測試 | 在此執行 |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | 是： `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` 然後 `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | 是，需採用 stdio 變通方法 (請參閱下文) |
| C# | `dotnet` | `dotnet restore` 然後 `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | 是： `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | 是： `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | 是： `Ran 1 test`, `OK` |

指令使用 Windows 路徑。在 macOS 或 Linux 上，請使用正斜線。
範例 CI 會對所有五種語言執行相同的逐字稿。

逐字稿發現一項 SDK 差異。TypeScript SDK 2.4.0 的 `serveStdio`
在第一個現代請求之後便停止檢查通訊協定版本，因此
不支援的版本會傳送至伺服器，而非傳回 `-32022`。
TypeScript 解決方案會為每個請求加入具標籤的檢查。
[TypeScript 卡片](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
會作出說明。

《 [功能矩陣](capability-matrix.md) 》會列出各項功能及
語言對應的驗證測試、預期不支援的情況，以及儲存格標示為 UNVERIFIED 的
原因。

可選的 [指定日期的遠端觀察結果](remote-observations/README.md) 顯示
為何這項區分很重要：12 月 5 日，Microsoft Learn 拒絕了現代
探索；而另一個另行選取的舊版連線則協商使用 2025-06-18。
這些擷取資料不會改變課程設定的 7 月目標。一般實驗室仍會離線執行。

## 層級和工具回答的是不同問題

- **SDK 層級.** 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk),
  中，Rust 和 Ruby 屬於 Tier 1，而 Java 屬於 Tier 2。層級並不保證
  擴充功能支援： [SDK 層級頁面](https://modelcontextprotocol.io/community/sdk-tiers)
  指出 Tasks 等擴充功能「並非任何層級的必要項目」。
- **三項檢查，三個問題.** 還原套件會回答：「指定的
  版本能否解析？」 [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  成功則會回答：「這部伺服器有否回應這個用戶端？」通過的
  [上游一致性](https://github.com/modelcontextprotocol/conformance)
  情境會回答：「伺服器的行為是否符合該情境的預期？」
  Conformance v0.1.16 於 2026-03-27 發佈，早於 2026-07-28
  修訂版，因此請檢查情境是否涵蓋你所針對的修訂版。這三項檢查都
  無法告訴你特定連線使用了哪個修訂版，只有追蹤記錄
  可以。

## 執行實驗室

在 [`solution/python`](solution/python/README.md)中，安裝指定版本的 SDK
並先試用現代對等端，再試用舊版對等端：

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

第二個指令會刻意以代碼 1 結束。
[Python 解決方案](solution/python/README.md) 列出其他對等端：靜默
對等端、無效資料對等端，以及因權限錯誤而拒絕的對等端。

## 驗證

在 `solution/python`中執行：

```powershell
python -W error -m unittest -v test_migration
```

預期 `Ran 25 tests` 及 `OK`。測試套件不需要網絡，而且對靜默對等端進行等待的測試會在 0.5 秒逾時後通過，而非一直休眠。測試
亦會檢查以下項目：
另外也會檢查：

- 已提交的 before、after 及 fallback 追蹤記錄，分別證明 2025-11-25、
  2026-07-28 及刻意回退的情況；新擷取的資料亦符合這些記錄
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 會拒絕在 `x-mcp-header` 參數上使用 `float` 註釋，當該參數是
  註冊工具時 (`test_x_mcp_header_is_validated_at_registration`).
  《 [工具規範](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  只允許在整數、字串及布林值參數上使用該註釋。

《 [Python 解決方案 README](solution/python/README.md#verify) 會說明全部 25 項
測試所驗證的內容。

## 來源出處

- 規範 2026-07-28：
  [stdio 向後相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP 向後相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  以及 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`，以及
  `src/mcp/server/mcpserver/tools/base.py`。
  [v2.3.0 版本說明](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  說明註冊時的 `x-mcp-header` 驗證 (#3620).
- TypeScript、C#、Java、Rust、Go 及 Ruby 的原始碼均列於各自的
  [卡片](#language-deltas).
- 在 `solution/python` 中的凍結對等端僅使用標準程式庫來產生
  線路位元組，因此升級 SDK 不會改變它們傳送的內容。

返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
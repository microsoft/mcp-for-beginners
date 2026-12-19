# 遷移一個 11 月版本的對等端，並證明使用了哪個協定

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

升級 SDK 並不能告訴你連線使用哪個協定。以
2026-07-28 建置的用戶端，仍可能與舊
伺服器使用 2025-11-25 通訊，而且不會發生任何錯誤。在這個實驗中，你會探測新舊對等端，只在獲准時才回退
至 11 月版本，並記錄線路追蹤
以證明實際使用了哪個版本。

可以把它想像成打電話時先問：「你會說新的
方言嗎？」如果對方用新方言回答，你就繼續。如果對方說：「會，但只限
這些版本」，你就選其中一個，並繼續使用新方言。如果對方
聽不明白或沒有回答，你就改用舊方言，但前提是你
獲准這樣做。如果對方說：「你不准打這個電話號碼」，你就
不會改用另一種方言，而是去取得許可。

## 學習目標

- 比較 2025-11-25 連線與 2026-07-28 連線在線路上的差異。
- 使用 `server/discover` 進行探測，並處理規格定義的所有結果。
- 建立一個要求使用 2026-07-28 的用戶端，讓它大聲報錯，而不是降級。
- 不要讓權限錯誤進入你的回退邏輯。
- 以不同方式回報不支援的功能和失敗的功能。
- 找出 Python、TypeScript、C#、Java 和 Rust 的遷移差異，並
  逐一對照同一份線路記錄。

## 先決條件

先完成 [無狀態要求和明確控制代碼](../17-stateless-core/README.md)
。該課程會介紹 `server/discover`、每個要求的 `_meta`，以及本實驗會重用的共用
線路記錄。

| 語言 | 執行環境 | 固定版本 SDK | 操作指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解答](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# 解答](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust 解答](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java 解答](solution/java/README.md) |

本實驗可離線進行。每個對等端都是本機程序，不需要雲端資源或
憑證。主要部分使用 Python，而凍結的 Python 對等端
位於 [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) ，供所有語言使用。TypeScript、
C#、Rust 和 Java 解答會使用各自的 SDK 操作相同的對等端，並
記錄各自的追蹤。Java SDK 2.2.0 沒有自動回退功能，因此 Java
解答會把降級設為明確選項。每種語言也都有一張
[遷移卡](#language-deltas)。Go 只提供參考說明。

## 兩個版本之間的變更

在 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
中，移除了 `initialize` 交握和工作階段 (SEP-2575、SEP-2567)。以下
是你在線路上可以看到的變更：

| | 2025-11-25 (之前) | 2026-07-28 (之後) |
| --- | --- | --- |
| 開啟連線 | `initialize`，然後 `notifications/initialized` | 選擇性 `server/discover` 探測 |
| 版本的位置 | 在交握中，每條連線一次 | 在 `_meta` 每個要求中 |
| 伺服器識別資料 | `serverInfo` 位於 `initialize` 結果中 | `io.modelcontextprotocol/serverInfo` 結果中 `_meta` |
| 狀態 | 每條連線一個工作階段 (`Mcp-Session-Id` 在 HTTP) | 沒有；每個要求各自獨立 ([生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| 結果 | 純結果物件 | 附帶 `resultType`，例如 `"complete"` (SEP-2322)；清單結果亦會附帶 `ttlMs` 和 `cacheScope` (SEP-2549) |
| 版本不符 | 伺服器在回覆中選擇版本 | `-32022` `UnsupportedProtocolVersionError` 以及 `data.supported` ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

在 Python 中，伺服器的變更很小。 `MCPServer` 會取代 `FastMCP`，而
同一個程序仍會接受舊用戶端的交握。這就是為甚麼同一個伺服器會產生以下
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)，以及之後的追蹤：
用戶端的變更才是降級容易藏身之處。自行建構的層仍會使用

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

用戶端變更才是降級容易藏身之處。自行建構的層仍會使用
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

這張 [Python 遷移卡](cards/python.md) 提供完整的之前和之後內容，包括
模式表和擷取的追蹤。

## 閱讀線路：之前、之後和回退

這是本實驗附有註解的記錄，根據已提交的三份
追蹤 [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)製作而成。每個 `→` 或 `←`
行都是一則 JSON-RPC 訊息，已壓縮，並在 `…` 中標示已刪減的欄位。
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

追蹤檔案亦包含 `event` 等記錄 `probe` 和 `negotiated`.
這些是用戶端的備註，並非線路訊息。 `prove_revision()` 會忽略
這些備註，只根據訊息判斷所屬版本。

> [!TIP]
> 這份記錄供閱讀。經機器檢查的版本位於
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 無狀態核心課程
> 中。 [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> 會使用任何語言的伺服器重播記錄，如
> [在同一份記錄中檢查每種語言](#check-every-language-against-one-transcript).

## 決定何時回退

中的 [stdio 向後相容規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
指出，同時支援兩個版本時，用戶端 <strong>應該</strong> 使用 `server/discover`
在任何其他要求之前進行探測。結果會決定使用哪個版本：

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

回退 <strong>不得</strong> 以某一個特定錯誤碼作為條件，因為舊版
伺服器對未知的探測前`initialize` 要求會回覆「由實作定義的
錯誤」， (通常是 `-32601` 或 `-32602`) 完全沒有回覆。」
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio 結果

| 探測結果 | 規格裁定 | 本實驗的 `negotiate()` | SDK 2.3.0 `mode="auto"` | 測試 |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | 新版。從 `supportedVersions`. | 選取一個版本 | 新版 | `test_discover_success_runs_modern` |
| (b) `-32022` 有共同支援的版本 | 新版。使用列出的版本；不要回退。 | 以該版本重試一次 | 重試一次 | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`，沒有共同版本 | 新版。不要回退。 | `NoMutualVersionError` | 如果 `supported` 只列出新版，便會擲出錯誤；否則會回退 | `test_no_mutual_version_never_falls_back` |
| `-32020` 或 `-32021` | 可識別的新式錯誤表示伺服器是新版 | `ModernPeerError` | 會回退 | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`、其他錯誤，或並非 `DiscoverResult` | 舊版。回退。 | 只會在獲准時回退 | 會回退 | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) 在逾時前沒有回覆 | 舊版。回退。 | 只會在獲准時回退；逾時時間可注入 | 10 秒後回退 | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| 權限錯誤 (`-32010`，本實驗使用的由實作定義代碼) | 按字面解讀屬於「任何其他錯誤」，因此視為舊版 | `PermissionDeniedError`；絕不回退 | 會回退 | `test_permission_error_on_the_probe_never_falls_back` |

SDK 欄的資料來自 `negotiate_auto` 中的
`mcp/client/_probe.py` (L52-114)。SDK 會在有共同支援的 `-32022` (L72-77)
時重試，並在其他所有 JSON-RPC 錯誤時傳送 `initialize` ，位置為 (L80-81)。其探測
逾時設定為 `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

權限這一列是本實驗唯一刻意偏離規格字面意思之處。
中的
[版本控制頁面](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
指出，任何非可識別的新式錯誤都「表示伺服器是舊版」。
本實驗將權限錯誤視為沒有任何一方的證據，並
就此停止。用戶端完全可以這樣做：只支援新版的用戶端無論如何都會在此失敗，而
未經授權就傳送的 `initialize` 也不能解決
權限問題。

### Streamable HTTP 結果

在 HTTP 上，同時支援兩個版本的用戶端 <strong>可以</strong> 先嘗試新式要求。在
`400 Bad Request`上， <strong>應該</strong> 檢查內文：可識別的新式錯誤
表示應重試或修正要求；空白或無法識別的內文則表示
應回退
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| 回應 | 本實驗 | 測試 |
| --- | --- | --- |
| 400，內文為空 | 可能是舊版。只會在獲准時回退。 | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 或 403 | `PermissionDeniedError`，即使已獲准使用舊版也一樣 | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx、405、3xx 或逾時 | `PeerUnavailableError`。服務中斷不代表版本的證據。 | 政策程式碼已涵蓋；沒有凍結的對等端 |

HTTP 規則針對的是 `400` 內文。 `401` 或 `403` 來自
[授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
而非版本控制，因此本實驗絕不會把它視為版本證據。TypeScript SDK 的
探測政策也會作出相同判斷。SDK 2.3.0 的 `mode="auto"` 則不會：在 HTTP 上，
單獨的 401 會變成 JSON-RPC 錯誤，令用戶端降級。
`test_sdk_auto_mode_downgrades_on_a_bare_401` 會記錄這種行為，讓你
了解實驗為何要為它加上包裝。

> [!IMPORTANT]
> 因缺少權杖而降級，會掩蓋真正的問題。用戶端
> 會以 2025-11-25 連線，之後才失敗，或以較少功能正常運作，
> 但沒有人檢查憑證。在考慮使用哪個版本之前，先對權限錯誤
> 擲出例外。

## 讓靜默降級失敗

規格的相容性矩陣指出，只支援新版的用戶端連接舊版
伺服器時會失敗，而用戶端 <strong>應該</strong> 先進行探測，讓它以
確定的方式失敗，並「向使用者顯示可採取行動的錯誤」
([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
本實驗會在兩個地方強制執行這項要求：

1. **在連線時.** `negotiate(allow_legacy=False)` 會在探測判定為舊版時擲出
   `DowngradeRefusedError` 錯誤。
2. **根據追蹤.** `require_modern(records)` 會擲出 `SilentDowngradeError`
   錯誤，除非線路上顯示成功的 `server/discover` ，而且之後每個
   要求都帶有 `2026-07-28` ，位置在 `_meta`中。可將此用作 CI 防護。

`test_client_requiring_modern_fails_loudly_on_old_peer` 會涵蓋兩者。
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 顯示
第二道防護為何重要： `Client(mode="2026-07-28")` 不會傳送探測，因此
舊對等端會執行 `tools/call` ，之後 SDK 才拒絕回覆。追蹤
顯示呼叫確實已執行，而 `require_modern` 則會標示此情況。

## 不支援不等於失敗

當對等端沒有宣告某項功能，或沒有列出某個工具時，本實驗
報告 `unsupported` 並且不會傳送任何內容。一個 `failed` 失敗結果表示請求
已送出，但有錯誤：JSON-RPC 錯誤、 `isError`，或結果
違反工具的 `outputSchema`結構描述。兩者需要不同的修正。不支援
表示你要選擇另一條路徑。失敗則表示你要調查原因。

《 [工具規格](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
指出伺服器 <strong>必須</strong> 傳回符合輸出
結構描述的結構化結果，而用戶端 <strong>應該</strong> 驗證結果。SDK 2.3.0 會在
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) 時驗證，並引發「工具傳回無效的結構化內容」錯誤 (L1154)。這份
實驗室報告會在兩個世代中都將此情況記錄為 `failed`。

| 案例 | 結果 | 測試 |
| --- | --- | --- |
| `structuredContent` 符合 `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` 違反 `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| 不具備 resources 功能的舊版對等端 | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## 語言差異

每個 SDK 都會在某處保留 2025-11-25 作為預設值，因此單靠升級可能會
讓你繼續使用舊版修訂版。本表列出需要作出的變更。每張卡片都包含
詳細資料及原始碼行。

| 語言 | 之前 (2025-11-25 風格) | 之後 (2026-07-28) | 降級陷阱 | 來源 | 卡片 |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` 搭配 `mode="auto"` 或 `mode="2026-07-28"` | 透過 HTTP 時， `mode="auto"` 遇到單純的 401 會降級；固定指定版本則不會傳送探測請求 | [遷移至 v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x； `server.connect(new StdioServerTransport())`; `client.connect(transport)` | 用戶端、伺服器及核心均為 2.4.0，並且 `@modelcontextprotocol/node` 2.1.2; `serveStdio()` 或 `createMcpHandler()` 搭配 `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | 預設值 `connect()` 仍然是 2025 握手 | [支援 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | 具狀態的 HTTP； `ProtocolVersion` 仍停留在較早的修訂版 | `ProtocolVersion = "2026-07-28"` 適用於伺服器和用戶端選項； `WithHttpTransport(o => o.Stateless = true)` | 未固定指定版本的用戶端會在 5 秒後回退 `DiscoverProbeTimeout`，冷啟動時可能會錯過這段時間 | [v2.0.0 版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` 及 `.client`，包括舊版無狀態伺服器 | `io.modelcontextprotocol.modern.server.McpServer` 及 `.modern.client.McpClient`；Spring AI `protocol=MODERN` | 舊版無狀態模式不是 2026-07-28；Spring AI 未設定選項時仍會使用舊版 | [v2.2.0 版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` 搭配 `ClientLifecycleMode::Discover` 或 `Auto`; `with_legacy_session_mode(false)` | `serve()` 仍會執行 `initialize` | [rmcp-v3.0.0 版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go 和 Ruby 並非本課程涵蓋的語言。
[Go 和 Ruby 參考說明](cards/reference-go-ruby.md) 涵蓋 Go 1.9.0 的
`StreamableHTTPOptions.Stateless` 及 Ruby 1.13.0 的訂閱匯流排。

> [!NOTE]
> 差異資料列取自各 SDK 的標記版本發行說明及原始碼。以下
> 共用逐字稿已於 2026-12-04 在每種語言中執行。每張卡片都會
> 說明其作者執行了哪些其他程式碼片段。

### 使用同一份逐字稿檢查每種語言

每種語言的無狀態核心伺服器都會重播相同的九個步驟
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 搭配
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)。請分別從
`03-GettingStarted/17-stateless-core/solution/<language>`:

| 語言 | 資料夾 | 建置 | 逐字稿測試 | 在此執行 |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | 是： `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` 然後 `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | 是，使用 stdio 替代方案 (詳見下文) |
| C# | `dotnet` | `dotnet restore` 然後 `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | 是： `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | 是： `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | 是： `Ran 1 test`, `OK` |

指令使用 Windows 路徑。在 macOS 或 Linux 上，請使用正斜線。
範例 CI 會對全部五種語言執行相同的逐字稿。

逐字稿發現一項 SDK 差異。TypeScript SDK 2.4.0 的 `serveStdio`
會在第一個現代請求後停止檢查協定版本，因此一個
不支援的版本會送達伺服器，而不是傳回 `-32022`。
TypeScript 的解決方案會加入一項具標籤的逐請求檢查。
[TypeScript 卡片](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
會作出說明。

這份 [功能支援矩陣](capability-matrix.md) 會列出各項功能及
語言所對應的驗證測試、預期不支援的情況，以及某個儲存格標示為 UNVERIFIED 的
原因。

這項選用的 [具日期的遠端觀察結果](remote-observations/README.md) 展示了
為何這個區分很重要：12 月 5 日，Microsoft Learn 拒絕了現代探索；而另行選取的舊版連線則協商使用 2025-06-18。
這些擷取資料不會改變本課程以 7 月版本為目標的設定。一般實驗室仍會離線執行。
一般實驗室仍會離線執行。

## 分級和工具解答不同問題

- **SDK 級別.** 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk),
  中，Rust 和 Ruby 屬於第 1 級，而 Java 屬於第 2 級。級別並不保證
  擴充功能支援： [SDK 級別頁面](https://modelcontextprotocol.io/community/sdk-tiers)
  指出 Tasks 等擴充功能「並非任何級別的必要要求」。
- **三項檢查，三個問題.** 還原套件可回答「固定的
  版本是否能解析？」Inspector 的 [2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  成功可回答「這部伺服器是否回應了這個用戶端？」通過的
  [上游一致性](https://github.com/modelcontextprotocol/conformance)
  情境可回答「伺服器的行為是否符合該情境的預期？」
  Conformance v0.1.16 於 2026-03-27 發佈，早於 2026-07-28
  修訂版，因此請確認情境涵蓋了你指定的修訂版。這三項檢查都不會
  告訴你某個連線實際使用了哪個修訂版。追蹤記錄
  可以。

## 執行實驗室

在 [`solution/python`](solution/python/README.md)中，安裝固定版本的 SDK
並試用現代對等端，再試用舊版對等端：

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

第二個指令會以代碼 1 結束，這是預期之內。
[Python 解決方案](solution/python/README.md) 會列出其他對等端：一個靜默的
對等端、一個垃圾資料對等端，以及一個以權限錯誤拒絕連線的對等端。

## 驗證

在 `solution/python`中執行：

```powershell
python -W error -m unittest -v test_migration
```

預期 `Ran 25 tests` 和 `OK`。測試套件不需要網絡；等待靜默對等端的測試會在 0.5 秒逾時後通過，而不會一直等待。它
亦會檢查以下項目：
：

- 已提交的前置、後置及回退追蹤記錄可證明 2025-11-25、
  2026-07-28 及刻意觸發的回退，而且新擷取的記錄與它們相符
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 會拒絕在 `x-mcp-header` 參數上使用 `float` 註解（當
  你註冊工具時） (`test_x_mcp_header_is_validated_at_registration`).
  《 [工具規格](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  只允許在整數、字串和布林值參數上使用該註解。

《 [Python 解決方案 README](solution/python/README.md#verify) 會說明全部 25 項
測試各自驗證的內容。

## 來源出處

- 規格 2026-07-28：
  [stdio 向後兼容](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP 向後兼容](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  及 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`，以及
  `src/mcp/server/mcpserver/tools/base.py`。《
  [v2.3.0 版本說明](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  說明註冊時的 `x-mcp-header` 驗證 (#3620).
- TypeScript、C#、Java、Rust、Go 和 Ruby 的原始碼列於各自的
  [卡片中](#language-deltas).
- 中的凍結對等端 `solution/python` 只使用標準程式庫來產生
  線路資料位元組，因此升級 SDK 不會改變它們傳送的內容。

返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
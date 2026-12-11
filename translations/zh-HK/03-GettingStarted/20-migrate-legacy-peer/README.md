# 遷移 November 同儕端點，並驗證實際使用的協定

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

升級 SDK 並不能告訴你連線使用哪個協定。以
2026-07-28 為目標建置的用戶端，仍可能與舊
伺服器使用 2025-11-25 通訊，而且不會出現任何錯誤。在這個實驗中，你會探測新舊同儕端點，只有在你允許時才
回退至 November 版本，並記錄線路追蹤
以驗證實際使用的版本。

你可以把它想像成打電話：先問「你會說新的
方言嗎？」如果對方用新方言回答，你就繼續。如果對方說「會，但只會這些
版本」，你就選其中一個，並繼續使用新方言。如果對方
感到困惑或沒有回答，你就切換至舊方言，但前提是你
獲准這樣做。如果對方說「你不獲准致電這個號碼」，你
就不會切換方言，而是去取得許可。

## 學習目標

- 比較使用 2025-11-25 與 2026-07-28 的連線在網絡線路上的差異。
- 使用 `server/discover` 進行探測，並處理規格所定義的所有結果。
- 建立一個要求使用 2026-07-28 的用戶端，讓它明確報錯，而不是降級。
- 不要讓權限錯誤進入你的回退邏輯。
- 以不同方式回報不支援的功能與失敗的功能。
- 找出 Python、TypeScript、C#、Java 和 Rust 的遷移差異，並
  逐一對照同一份共用線路對話記錄。

## 先決條件

請先完成 [無狀態請求與明確控制代碼](../17-stateless-core/README.md)
。該課程會介紹 `server/discover`、每個請求各自的 `_meta`，以及本實驗重用的共用
線路對話記錄。

| 語言 | 執行環境 | 固定版本的 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解答](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# 解答](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust 解答](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java 解答](solution/java/README.md) |

本實驗無需連線。所有同儕端點都是本機程序，而且不需要雲端資源或
認證資料。主要教學使用 Python，而凍結的 Python 同儕端點
位於 [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) ，供所有語言使用。TypeScript、
C#、Rust 和 Java 的解答會使用各自的 SDK 操控同一批同儕端點，並
記錄各自的追蹤資料。Java SDK 2.2.0 不會自動回退，因此 Java
解答會將降級設為明確選項。每種語言亦附有一張
[遷移指南](#language-deltas)。Go 僅提供參考說明。

## 兩個版本之間的變更

2026-07-28 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
移除了 `initialize` 握手與工作階段 (SEP-2575、SEP-2567)。以下
各列是你可在線路上觀察到的變更：

| | 2025-11-25 (之前) | 2026-07-28 (之後) |
| --- | --- | --- |
| 開啟連線 | `initialize`，然後 `notifications/initialized` | 可選的 `server/discover` 探測 |
| 版本所在位置 | 在握手中，每條連線一次 | 在 `_meta` 中，每個請求都會帶上 |
| 伺服器身分 | `serverInfo` 位於 `initialize` 結果中 | `io.modelcontextprotocol/serverInfo` 結果中 `_meta` |
| 狀態 | 每條連線一個工作階段 (`Mcp-Session-Id` 在 HTTP 上) | 沒有；每個請求各自獨立 ([生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| 結果 | 純結果物件 | 包含 `resultType`，例如 `"complete"` (SEP-2322)；列表結果亦包含 `ttlMs` 及 `cacheScope` (SEP-2549) |
| 版本不符 | 伺服器在回覆中選擇版本 | `-32022` `UnsupportedProtocolVersionError` 使用 `data.supported` ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

在 Python 中，伺服器的變更很小。 `MCPServer` 取代 `FastMCP`，而
同一個程序仍會接受舊用戶端的握手。這就是為甚麼同一部伺服器會
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)產生以下變更前
與變更後的追蹤資料：

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

用戶端的變更才是降級可能隱藏之處。手動建置的層仍使用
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

完整的變更前後內容，以及 [Python 指南](cards/python.md) 內有完整的變更前後內容，連同
模式表和擷取到的追蹤資料。

## 閱讀線路：變更前、變更後與回退

這是本實驗附有註解的對話記錄，內容取自已提交的三份
追蹤資料，位於 [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)。每個 `→` 或 `←`
行都是一則精簡後的 JSON-RPC 訊息，並以 `…` 標示已刪減欄位的位置。
`→` 代表由用戶端傳送至伺服器， `←` 則代表由伺服器傳送至用戶端。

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

追蹤檔案亦包含 `event` 等記錄，例如 `probe` 和 `negotiated`.
這些是用戶端的註記，不是線路訊息。 `prove_revision()` 會忽略
這些註記，並只根據訊息判斷所用版本。

> [!TIP]
> 這份對話記錄供閱讀。經機器檢查的版本位於
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 無狀態核心課程
> 中。 [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> 會將它與任何語言的伺服器進行比對重播，如
> [在所有語言中對照同一份對話記錄](#check-every-language-against-one-transcript).

## 判斷何時回退

stdio [向後相容規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
指出，支援兩個版本的用戶端 <strong>應</strong> 先使用 `server/discover`
進行探測，再傳送任何其他請求。探測結果會決定所用版本：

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

回退 <strong>不得</strong> 以某個特定錯誤代碼為判斷依據，因為舊版
伺服器對未知的前置`initialize` 請求會回覆「由實作自行定義的
錯誤」， (通常是 `-32601` 或 `-32602`) 完全沒有回覆」
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### 結果

| 探測結果 | 規格裁定 | 本實驗的 `negotiate()` | SDK 2.3.0 `mode="auto"` | 測試 |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | 現代版。從 `supportedVersions`. | 現代版 | 現代版 | `test_discover_success_runs_modern` |
| (b) `-32022` 中選擇一個雙方支援的版本 | 現代版。使用列出的版本；不要回退。 | 會以該版本重試一次 | 重試一次 | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`，沒有雙方支援的版本 | 現代版。不要回退。 | `NoMutualVersionError` | 若 `supported` 只列出現代版本，便會引發錯誤；否則會回退 | `test_no_mutual_version_never_falls_back` |
| `-32020` 或 `-32021` | 可識別的現代版錯誤表示伺服器使用現代版本 | `ModernPeerError` | 回退 | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`、其他錯誤，或結果並非 `DiscoverResult` | 舊版。回退。 | 只會在獲准時回退 | 回退 | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) 在逾時前沒有回覆 | 舊版。回退。 | 只會在獲准時回退；逾時時間可注入 | 10 秒後回退 | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| 權限錯誤 (`-32010`，本實驗使用的由實作自行定義代碼) | 按字面而言屬於「任何其他錯誤」，因此視為舊版 | `PermissionDeniedError`；絕不回退 | 回退 | `test_permission_error_on_the_probe_never_falls_back` |

SDK 欄的資料來自 `negotiate_auto` 中的
`mcp/client/_probe.py` (L52-114)。SDK 遇到雙方支援的 `-32022` (L72-77)
時會重試，而對其他所有 JSON-RPC 錯誤則會傳送 `initialize` L80-81 (。其探測)逾時值為
L68 `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` 。).

權限錯誤這一列，是本實驗刻意偏離
規格字面要求之處。
[版本管理頁面](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
指出，除了可識別的現代版錯誤之外，任何情況都「表示舊版
伺服器」。本實驗將權限錯誤視為沒有任何判斷依據，並
停止處理。用戶端始終可以這樣做：僅支援現代版的用戶端反正會在此處失敗，而
未經許可傳送的 `initialize` 也無法解決
權限問題。

### Streamable HTTP 結果

在 HTTP 上，同時支援兩個版本的用戶端 <strong>可以</strong> 先嘗試現代版請求。在
`400 Bad Request`上， <strong>應</strong> 檢查內文：可識別的現代版錯誤
代表應重試或修正請求；內文為空或無法識別則代表
應回退
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| 回應 | 本實驗 | 測試 |
| --- | --- | --- |
| 400 且內文為空 | 可能是舊版。只會在獲准時回退。 | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 或 403 | `PermissionDeniedError`，即使已允許回退亦然 | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx、405、3xx 或逾時 | `PeerUnavailableError`。服務中斷不能作為判斷版本的依據。 | 由政策程式碼涵蓋；沒有凍結的同儕端點 |

HTTP 規則針對的是 `400` 內文。 `401` 或 `403` 來自
[授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
而非版本管理，因此本實驗不會將其視為版本資訊。TypeScript SDK 的
探測政策亦作出相同判斷。SDK 2.3.0 的 `mode="auto"` 則不然：使用 HTTP 時，
單獨的 401 會變成 JSON-RPC 錯誤，然後用戶端便會降級。
`test_sdk_auto_mode_downgrades_on_a_bare_401` 會記錄這種行為，讓你
明白本實驗為何要在外層加以處理。

> [!IMPORTANT]
> 因缺少 token 而降級，會掩蓋真正的問題。用戶端
> 會以 2025-11-25 連線，之後才失敗；又或者雖然能運作，但功能較少，卻
> 沒有人去檢查認證資料。考慮所用版本之前，先回報權限錯誤。
> 。

## 讓靜默降級直接報錯

規格的相容性矩陣指出，僅支援現代版的用戶端連接舊版
伺服器時會失敗，而用戶端 <strong>應</strong> 先進行探測，確保失敗
結果可預期，並「向使用者顯示可採取行動的錯誤」
([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
本實驗會以兩種方式強制執行：

1. **連線時.** `negotiate(allow_legacy=False)` 會在探測結果顯示舊版時引發錯誤
   `DowngradeRefusedError` 。
2. **根據追蹤資料.** `require_modern(records)` 會引發錯誤， `SilentDowngradeError`
   除非線路顯示成功的 `server/discover` ，而且之後每個
   請求都帶有 `2026-07-28` ，位於 `_meta`中。可將其用作 CI 防護。

`test_client_requiring_modern_fails_loudly_on_old_peer` 涵蓋兩者。
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 顯示
為甚麼第二項檢查很重要： `Client(mode="2026-07-28")` 不會傳送探測，因此
舊版同儕端點會先執行 `tools/call` ，之後 SDK 才拒絕回覆。追蹤資料
顯示呼叫已執行，而 `require_modern` 則會標示此情況。

## 不支援不等於失敗

當同儕端點沒有宣告某項功能，或沒有列出某個工具時，本實驗
會回報 `unsupported` 並且不會傳送任何內容。一個 `failed` 結果表示要求
已送出，但發生問題：JSON-RPC 錯誤、 `isError`，或結果
不符合工具的 `outputSchema`結構描述。Unsupported
表示你要選擇另一條路徑。Failed 表示你要調查原因。

《 [工具規格](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
》指出伺服器 <strong>必須</strong> 傳回符合輸出
結構描述的結構化結果，而用戶端 <strong>應該</strong> 驗證這些結果。SDK 2.3.0 會在
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) 時進行驗證，並引發「工具傳回無效的結構化內容」 (L1154)。
實驗室在兩個時期都會將此回報為 `failed`。

| 個案 | 結果 | 測試 |
| --- | --- | --- |
| `structuredContent` 符合 `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` 不符合 `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| 不具備 resources 功能的舊版對等端 | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## 語言差異

每個 SDK 都在某處保留 2025-11-25 作為預設值，因此單靠升級可能會
令你仍使用舊版修訂。此表列出要作出的變更。每張卡片都附有
詳細資料和來源行。

| 語言 | 之前 (2025-11-25 風格) | 之後 (2026-07-28) | 降級陷阱 | 來源 | 卡片 |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` 搭配 `mode="auto"` 或 `mode="2026-07-28"` | 透過 HTTP 時， `mode="auto"` 遇到沒有內容的 401 會降級；固定指定版本則不會傳送探測要求 | [遷移至 v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x； `server.connect(new StdioServerTransport())`; `client.connect(transport)` | 用戶端、伺服器和核心均為 2.4.0，並且 `@modelcontextprotocol/node` 2.1.2; `serveStdio()` 或 `createMcpHandler()` 搭配 `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | 預設值 `connect()` 仍是 2025 握手 | [支援 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | 有狀態 HTTP； `ProtocolVersion` 仍使用較早的修訂版本 | `ProtocolVersion = "2026-07-28"` 適用於伺服器和用戶端選項； `WithHttpTransport(o => o.Stateless = true)` | 未固定版本的用戶端會在 5 秒後回退 `DiscoverProbeTimeout`，冷啟動時可能會錯過這個時限 | [v2.0.0 版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` 以及 `.client`包括舊版無狀態伺服器 | `io.modelcontextprotocol.modern.server.McpServer` 以及 `.modern.client.McpClient`；Spring AI `protocol=MODERN` | 舊版無狀態模式並非 2026-07-28；未設定選項時，Spring AI 會維持舊版 | [v2.2.0 版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` 搭配 `ClientLifecycleMode::Discover` 或 `Auto`; `with_legacy_session_mode(false)` | `serve()` 仍會執行 `initialize` | [rmcp-v3.0.0 版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go 和 Ruby 並非本課程涵蓋的路線。
[Go 和 Ruby 參考備註](cards/reference-go-ruby.md) 涵蓋 Go 1.9.0 的
`StreamableHTTPOptions.Stateless` 以及 Ruby 1.13.0 的訂閱匯流排。

> [!NOTE]
> 差異資料列取自各 SDK 的標記版本發行說明和原始碼。以下
> 共用逐字稿於 2026-12-04 在每種語言中執行。每張卡片
> 均會說明作者執行了哪些其他程式碼片段。

### 使用同一份逐字稿檢查每種語言

每種語言的無狀態核心伺服器都會重播相同的九步
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 流程
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)。從
`03-GettingStarted/17-stateless-core/solution/<language>`:

| 語言 | 資料夾 | 建置 | 逐字稿測試 | 在此執行 |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | 是： `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` 然後 `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | 是，需使用 stdio 權宜做法 (見下文) |
| C# | `dotnet` | `dotnet restore` 然後 `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | 是： `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | 是： `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | 是： `Ran 1 test`, `OK` |

指令使用 Windows 路徑。在 macOS 或 Linux 上，請使用正斜線。
範例 CI 會對全部五種語言執行相同的逐字稿。

逐字稿發現一項 SDK 差異。TypeScript SDK 2.4.0 的 `serveStdio`
會在第一個現代要求後停止檢查通訊協定版本，因此
不支援的版本會送達伺服器，而不是傳回 `-32022`。
TypeScript 的解決方案會加入逐項要求的標示檢查。
[TypeScript 卡片](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
會詳細說明。

《 [功能矩陣](capability-matrix.md) 》會列出每項功能和
語言所對應的驗證測試、預期不支援的情況，以及儲存格標示為 UNVERIFIED 的
原因。

選用的 [具日期的遠端觀察結果](remote-observations/README.md) 顯示
這種區別為何重要：12 月 5 日，Microsoft Learn 拒絕了現代
探索，而另外選取的舊版連線則協商使用 2025-06-18。
這些擷取資料不會改變課程的 7 月目標。一般實驗室仍維持離線。

## 分級和工具回答的是不同問題

- **SDK 分級.** 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk),
  中，Rust 和 Ruby 屬於 Tier 1，而 Java 屬於 Tier 2。分級並不保證
  擴充功能支援： [SDK 分級頁面](https://modelcontextprotocol.io/community/sdk-tiers)
  指出，Tasks 等擴充功能「並非任何分級的必要項目」。
- **三項檢查，三個問題.** 還原套件可回答「固定的
  版本是否能解析？」Inspector 的 [2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  成功可回答「此伺服器是否回應了這個用戶端？」通過
  [上游一致性](https://github.com/modelcontextprotocol/conformance)
  情境可回答「伺服器的行為是否符合該情境的預期？」
  Conformance v0.1.16 於 2026-03-27 發佈，早於 2026-07-28
  修訂版本，因此請確認情境涵蓋你所鎖定的修訂版本。三者都無法
  告訴你特定連線使用了哪個修訂版本，只有追蹤記錄
  可以。

## 執行實驗室

在 [`solution/python`](solution/python/README.md)中，安裝固定版本的 SDK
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
[Python 解決方案](solution/python/README.md) 列出其他對等端：靜默端、
無效資料端，以及以權限錯誤拒絕的對等端。

## 驗證

在 `solution/python`中執行：

```powershell
python -W error -m unittest -v test_migration
```

預期會有 `Ran 25 tests` 和 `OK`。測試套件不需要網絡，而等待靜默對等端的測試會在 0.5 秒逾時後通過，不會持續休眠。它
亦會檢查以下項目：
：

- 已提交的變更前、變更後和回退追蹤記錄，證明了 2025-11-25、
  2026-07-28 和刻意回退的情況；新擷取的記錄亦與它們相符
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 會拒絕在 `x-mcp-header` 參數上使用 `float` 註解，當
  你註冊工具時 (`test_x_mcp_header_is_validated_at_registration`).
  《 [工具規格](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  》只允許在整數、字串和布林值參數上使用註解。

《 [Python 解決方案 README](solution/python/README.md#verify) 》會說明全部 25 項
測試各自證明的內容。

## 來源出處

- 規格 2026-07-28：
  [stdio 向後相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP 向後相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  以及 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`，以及
  `src/mcp/server/mcpserver/tools/base.py`。《
  [v2.3.0 版本說明](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  》說明了註冊時的 `x-mcp-header` 驗證 (#3620).
- TypeScript、C#、Java、Rust、Go 和 Ruby 的來源列於各自的
  [卡片](#language-deltas).
- 《 `solution/python` 》中的固定對等端只使用標準程式庫來處理
  其通訊線路資料，因此升級 SDK 不會改變它們傳送的內容。

返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
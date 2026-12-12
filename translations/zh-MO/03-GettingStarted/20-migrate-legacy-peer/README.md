# 遷移 November 對等端，並證明實際執行的協定

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

升級 SDK 並不能告訴你連線使用哪個協定。為
2026-07-28 建置的用戶端，仍可能與舊
伺服器使用 2025-11-25 通訊，而且不會出現任何錯誤。在本實驗中，你會探測新舊對等端，只有在獲准的情況下才退回
November 修訂版，並記錄線路追蹤
以證明實際執行的修訂版。

可以把它想像成打電話時，你先問：「你會說新的
方言嗎？」如果對方會，你們就繼續用新方言交談。如果對方回答：「會，但只會這些版本」，你就從中選一個，繼續使用新方言。如果對方
一頭霧水或沒有回應，你就改用舊方言，但前提是
你獲准這樣做。如果對方說：「你無權致電這個號碼」，你
就不能改用另一種方言。你要先取得許可。
並

## 學習目標

- 比較 2025-11-25 與 2026-07-28 連線在線路上的差異。
- 使用 `server/discover` 進行探測，並處理規格定義的所有結果。
- 建立一個要求使用 2026-07-28 的用戶端，讓它大聲報錯，而不是降級。
- 不要讓權限錯誤進入回退邏輯。
- 以不同方式回報不受支援的功能與失敗的功能。
- 找出 Python、TypeScript、C#、Java 和 Rust 的遷移差異，並
  逐一對照同一份共用線路記錄。

## 先決條件

請先完成 [無狀態請求與明確控制代碼](../17-stateless-core/README.md)
。該課程會介紹 `server/discover`、每個請求的 `_meta`，以及本實驗重用的共用
線路記錄。

| 語言 | 執行環境 | 固定版本 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解答](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# 解答](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust 解答](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java 解答](solution/java/README.md) |

本實驗可離線進行。所有對等端都是本機程序，無需雲端資源或
憑證。主要學習路徑使用 Python，凍結的 Python 對等端會透過
其中的 [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 為所有語言提供服務。TypeScript、
C#、Rust 和 Java 解答會使用各自的 SDK 驅動相同的對等端，並
記錄各自的追蹤。Java SDK 2.2.0 不支援自動回退，因此 Java
解答會明確選擇降級。每種語言也會附有一張
[遷移卡](#language-deltas)。Go 僅有參考說明。

## 兩個修訂版之間的變更

2026-07-28 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
移除了 `initialize` 握手與工作階段 (SEP-2575、SEP-2567)。以下
是在線路上可見的變更：

| | 2025-11-25 (之前) | 2026-07-28 (之後) |
| --- | --- | --- |
| 開啟連線 | `initialize`，然後 `notifications/initialized` | 可選 `server/discover` 探測 |
| 版本所在位置 | 在握手中，每條連線一次 | 每個請求都在 `_meta` 中 |
| 伺服器身分 | `serverInfo` 在 `initialize` 結果中 | `io.modelcontextprotocol/serverInfo` 在結果中 `_meta` |
| 狀態 | 每條連線一個工作階段 (`Mcp-Session-Id` 在 HTTP 上) | 沒有；每個請求各自獨立 ([生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| 結果 | 純結果物件 | 包含 `resultType`，例如 `"complete"` (SEP-2322)；清單結果亦包含 `ttlMs` 及 `cacheScope` (SEP-2549) |
| 版本不符 | 伺服器在回覆中選擇版本 | `-32022` `UnsupportedProtocolVersionError` 搭配 `data.supported` ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

在 Python 中，伺服器端的變更很小。 `MCPServer` 會取代 `FastMCP`，而
同一個程序仍會接受舊用戶端的握手。因此，以下「之前」與「之後」的追蹤都由同一部伺服器產生：
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)，產生了以下的「之前」
及「之後」追蹤：

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

用戶端的變更才是降級可能藏身之處。自行組建的層仍使用
SDK 2.3.0 的 2025-11-25 通訊方式。 `Client` 預設會進行探測：

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

「 [Python 遷移卡](cards/python.md) 」包含完整的變更前後內容，以及
模式表和擷取的追蹤。

## 解讀線路：之前、之後與回退

這是本實驗附有註解的記錄，內容取自已提交的三份
追蹤，位於 [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)。每一條 `→` 或 `←`
行都是一則 JSON-RPC 訊息，已壓縮格式，並在 `…` 欄位被刪減的位置作出標示。
`→` 表示由用戶端傳送至伺服器， `←` 表示由伺服器傳送至用戶端。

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

追蹤檔亦包含 `event` 例如 `probe` 和 `negotiated`.
之類的記錄。這些是用戶端的註記，不是線路訊息。 `prove_revision()` 會忽略
這些註記，並只根據訊息判斷所屬年代。

> [!TIP]
> 這份記錄供閱讀之用。經機器驗證的版本位於
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 無狀態核心課程
> 中。 [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> 會針對任何語言的伺服器重播這份記錄，如
> [以同一份記錄核對每種語言](#check-every-language-against-one-transcript).

## 中所示。

判斷何時回退 [stdio 向後相容規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
規定，支援兩個年代的用戶端 <strong>應</strong> 先使用 `server/discover`
進行探測，再傳送任何其他請求。結果會決定所屬年代：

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

回退 <strong>絕不可</strong> 根據某個特定錯誤代碼決定，因為舊版
伺服器對未知的前置`initialize` 請求會回覆「由實作自行定義的
錯誤 (，常見的是 `-32601` 或 `-32602`) 完全沒有回覆」
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio 結果

| 探測結果 | 規格裁定 | 本實驗的 `negotiate()` | SDK 2.3.0 `mode="auto"` | 測試 |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | 現代版。從 `supportedVersions`. | 現代版 | 現代版 | `test_discover_success_runs_modern` |
| (b) `-32022` 選取雙方支援的版本 | 現代版。使用列出的版本；不要回退。 | 會以該版本重試一次 | 重試一次 | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`，沒有共同版本 | 現代版。不要回退。 | `NoMutualVersionError` | 若 `supported` 只列出現代版本，便會擲出錯誤；否則會回退 | `test_no_mutual_version_never_falls_back` |
| `-32020` 或 `-32021` | 可識別的現代錯誤表示對方是現代伺服器 | `ModernPeerError` | 回退 | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`、其他錯誤，或結果不是 `DiscoverResult` | 舊版。回退。 | 只有在獲准時才回退 | 回退 | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) 逾時期間內沒有回覆 | 舊版。回退。 | 只有在獲准時才回退；逾時可注入 | 10 秒後回退 | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| 權限錯誤 (`-32010`，即本實驗使用的實作自訂代碼) | 按字面而言屬於「任何其他錯誤」，因此是舊版 | `PermissionDeniedError`；絕不回退 | 回退 | `test_permission_error_on_the_probe_never_falls_back` |

SDK 欄的資料取自 `negotiate_auto` 中的
`mcp/client/_probe.py` (L52-114)。SDK 在有共同 `-32022` (L72-77)
時會重試，並在其他所有 JSON-RPC 錯誤時傳送 `initialize` ，參見 (L80-81)。其探測
逾時為 `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

權限這一列是本實驗刻意偏離規格字面要求的唯一之處。
版本控制
[頁面](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
指出，除了可識別的現代錯誤以外，任何情況都「表示對方是舊版
伺服器」。本實驗將權限錯誤視為無法判定版本的證據，並
停止操作。用戶端始終可以這樣做：僅支援現代版的用戶端在此處本來就會失敗，
而未經許可便傳送的 `initialize` 也無法解決
權限問題。

### Streamable HTTP 結果

在 HTTP 上，支援兩個年代的用戶端 <strong>可以</strong> 先嘗試現代請求。在
`400 Bad Request`時， <strong>應</strong> 檢查本文：可識別的現代錯誤
表示應重試或修正請求；本文為空或無法識別則表示
回退
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| 回應 | 本實驗 | 測試 |
| --- | --- | --- |
| 400 且本文為空 | 可能是舊版。只有在獲准時才回退。 | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 或 403 | `PermissionDeniedError`，即使已允許使用舊版也一樣 | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx、405、3xx 或逾時 | `PeerUnavailableError`。服務中斷並不能作為判斷年代的證據。 | 政策程式碼已涵蓋；沒有凍結的對等端 |

HTTP 規則針對的是 `400` 本文。 `401` 或 `403` 屬於
[授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
問題，而非版本控制，因此本實驗不會將其視為年代證據。TypeScript SDK 的
探測政策也作出相同判斷。SDK 2.3.0 的 `mode="auto"` 則不然：在 HTTP 上，
單獨的 401 會變成 JSON-RPC 錯誤，令用戶端降級。
`test_sdk_auto_mode_downgrades_on_a_bare_401` 會記錄這種行為，讓你
看出本實驗為何要加上包裝層。

> [!IMPORTANT]
> 因缺少 token 而降級，會掩蓋真正的問題。用戶端
> 會以 2025-11-25 連線，之後才失敗，或者只能以較少功能正常運作，但
> 沒有人會檢查憑證。在考慮版本年代之前，先回報權限錯誤。
> 。

## 讓靜默降級直接失敗

規格的相容性矩陣指出，僅支援現代版的用戶端連線至舊版
伺服器時會失敗，而用戶端 <strong>應</strong> 先進行探測，確保失敗
可預期，並「向用戶提供可採取行動的錯誤訊息」
([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
頁。本實驗會從兩方面強制執行這項要求：

1. **連線時.** `negotiate(allow_legacy=False)` 會在
   `DowngradeRefusedError` 探測結果顯示為舊版時擲出錯誤。
2. **根據追蹤.** `require_modern(records)` 會擲出錯誤， `SilentDowngradeError`
   除非線路記錄顯示成功的 `server/discover` ，而且之後每個
   請求都帶有 `2026-07-28` 於 `_meta`。可將其用作 CI 防護檢查。

`test_client_requiring_modern_fails_loudly_on_old_peer` 涵蓋這兩項。
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 則會顯示
第二項防護為何重要： `Client(mode="2026-07-28")` 不會傳送探測，因此
舊版對等端會先執行 `tools/call` ，SDK 才拒絕回覆。追蹤
會顯示呼叫已執行，而 `require_modern` 則會標示這一點。

## 不受支援不等於失敗

當對等端沒有公布某項功能，或沒有列出某項工具時，本實驗
回報 `unsupported` 而且不會傳送任何內容。 `failed` 結果表示請求
已送出，但發生錯誤：JSON-RPC 錯誤、 `isError`，或是結果
不符合工具的 `outputSchema`。兩者需要不同的修正方式。不支援
表示要選擇另一條路徑。失敗則表示要進行調查。

《 [工具規格](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
》規定伺服器 <strong>必須</strong> 傳回符合輸出
結構描述的結構化結果，而用戶端 <strong>應</strong> 驗證這些結果。SDK 2.3.0 會在
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) 時進行驗證，並引發「工具傳回了無效的結構化內容」 (L1154)。《
實驗室將其報告為 `failed`，無論新舊版本皆然。

| 案例 | 結果 | 測試 |
| --- | --- | --- |
| `structuredContent` 符合 `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` 不符合 `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| 不具備 resources 功能的舊版對等端 | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## 各語言的差異

每個 SDK 都會在某處將 2025-11-25 保留為預設值，因此單靠升級可能會
讓你繼續使用舊版修訂版本。此表列出需要更改的內容。每張卡片均包含
詳細資料及原始碼行。

| 語言 | 之前 (2025-11-25 風格) | 之後 (2026-07-28) | 降級陷阱 | 來源 | 卡片 |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` 搭配 `mode="auto"` 或 `mode="2026-07-28"` | 透過 HTTP 時， `mode="auto"` 遇到單純的 401 時會降級；固定指定版本則不會傳送探測請求 | [遷移至 v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x； `server.connect(new StdioServerTransport())`; `client.connect(transport)` | 用戶端、伺服器及核心版本 2.4.0，加上 `@modelcontextprotocol/node` 2.1.2; `serveStdio()` 或 `createMcpHandler()` 搭配 `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | 預設值 `connect()` 仍採用 2025 握手 | [支援 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | 有狀態 HTTP； `ProtocolVersion` 仍停留在較早的修訂版本 | `ProtocolVersion = "2026-07-28"` 適用於伺服器和用戶端選項； `WithHttpTransport(o => o.Stateless = true)` | 未固定指定版本的用戶端會在 5 秒後回退 `DiscoverProbeTimeout`，冷啟動時可能來不及觸發 | [v2.0.0 發佈版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` 及 `.client`包括舊版無狀態伺服器 | `io.modelcontextprotocol.modern.server.McpServer` 及 `.modern.client.McpClient`；Spring AI `protocol=MODERN` | 舊版無狀態模式並非 2026-07-28；若未設定，Spring AI 仍會使用舊版 | [v2.2.0 發佈版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` 搭配 `ClientLifecycleMode::Discover` 或 `Auto`; `with_legacy_session_mode(false)` | `serve()` 仍會執行 `initialize` | [rmcp-v3.0.0 發佈版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

本課程不涵蓋 Go 和 Ruby。
[Go 和 Ruby 參考筆記](cards/reference-go-ruby.md) 介紹 Go 1.9.0 的
`StreamableHTTPOptions.Stateless` 以及 Ruby 1.13.0 的訂閱匯流排。

> [!NOTE]
> 差異各列取自每個 SDK 的標記版本發佈說明及原始碼。以下
> 共用對話記錄已於 2026-12-04 在每種語言中執行。每張卡片
> 均會指出作者執行了哪些其他程式碼片段。

### 使用同一份對話記錄檢查每種語言

每種語言的無狀態核心伺服器都會重播相同的九個步驟
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 搭配
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)。請分別執行每個項目，從
`03-GettingStarted/17-stateless-core/solution/<language>`:

| 語言 | 資料夾 | 建置 | 對話記錄測試 | 在此執行 |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | 是： `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` 然後 `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | 是，但需要使用 stdio 替代方案 (見下文) |
| C# | `dotnet` | `dotnet restore` 然後 `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | 是： `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | 是： `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | 是： `Ran 1 test`, `OK` |

指令使用 Windows 路徑。在 macOS 或 Linux 上，請使用正斜線。
範例 CI 會對全部五種語言執行相同的對話記錄。

對話記錄發現一項 SDK 差異。TypeScript SDK 2.4.0 的 `serveStdio`
在第一個現代請求後便停止檢查通訊協定版本，因此
不支援的版本會送達伺服器，而不是傳回 `-32022`。
TypeScript 解決方案會新增每個請求的標記檢查。
[TypeScript 卡片](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
會作出說明。

此 [功能矩陣](capability-matrix.md) 會按功能及
語言列出可證明該功能的測試、預期為
不支援的案例，以及某個儲存格標示為 UNVERIFIED 的原因。

可選的 [附日期遠端觀察結果](remote-observations/README.md) 顯示
此區別為何重要：12 月 5 日，Microsoft Learn 拒絕現代探索，而另行選取的舊版連線則協商使用 2025-06-18。
此觀察結果
並不會改變課程的 7 月目標。一般實驗室仍會離線進行。

## 層級和工具回答的是不同問題

- **SDK 層級.** 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk),
  中，Rust 和 Ruby 屬於 Tier 1，Java 則屬於 Tier 2。層級並不保證
  擴充功能支援： [SDK 層級頁面](https://modelcontextprotocol.io/community/sdk-tiers)
  指出 Tasks 等擴充功能「並非任何層級的必要要求」。
- **三項檢查，三個問題.** 套件還原會回答「固定指定的
  版本能否解析？」 [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  成功則會回答「此伺服器有否回應此用戶端？」通過的
  [上游一致性](https://github.com/modelcontextprotocol/conformance)
  情境會回答「伺服器的行為是否符合該情境的預期？」
  Conformance v0.1.16 於 2026-03-27 發佈，早於 2026-07-28
  修訂版本，因此請確認情境涵蓋了你要使用的修訂版本。這三項檢查均無法告訴你
  特定連線使用了哪個修訂版本，只有追蹤記錄
  可以。

## 執行實驗室

在 [`solution/python`](solution/python/README.md)中，安裝固定指定版本的 SDK
並依次試用現代對等端和舊版對等端：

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
[Python 解決方案](solution/python/README.md) 亦列出其他對等端：一個不作回應的
對等端、一個傳回垃圾內容的對等端，以及一個以權限錯誤拒絕連線的對等端。

## 驗證

在 `solution/python`中，執行：

```powershell
python -W error -m unittest -v test_migration
```

預期 `Ran 25 tests` 和 `OK`。此測試套件不需要網絡，而且測試
會等待不回應對等端的項目會在 0.5 秒逾時後通過，而非持續等待。它
亦會檢查以下項目：

- 已提交的前置、後置及回退追蹤記錄，證明了 2025-11-25、
  2026-07-28 及刻意回退的情況；新的擷取結果亦與它們相符
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 會拒絕在 `x-mcp-header` 參數上使用 `float` 註解
  來註冊工具 (`test_x_mcp_header_is_validated_at_registration`).
  《 [工具規格](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  》只允許在整數、字串和布林值參數上使用該註解。

《 [Python 解決方案 README](solution/python/README.md#verify) 會說明全部 25 項
測試各自能證明甚麼。

## 來源出處

- 規格 2026-07-28：
  [stdio 向後相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP 向後相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  以及 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`，以及
  `src/mcp/server/mcpserver/tools/base.py`。《
  [v2.3.0 發佈說明](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  說明了註冊時的 `x-mcp-header` 驗證 (#3620).
- TypeScript、C#、Java、Rust、Go 和 Ruby 的原始碼均列於各自的
  [卡片](#language-deltas).
- 中的固定對等端 `solution/python` 只使用標準程式庫來產生
  通訊內容位元組，因此升級 SDK 不會改變它們傳送的內容。

返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
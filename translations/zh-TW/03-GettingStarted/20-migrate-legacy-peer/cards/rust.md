# Rust 遷移指南

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本指南說明如何使用官方 SDK，將 Rust MCP 對等端從 2025-11-25 版遷移至
2026-07-28， `rmcp` 3.12.1。內容涵蓋用戶端如何
選擇版本、可識別 MRTR 的回應型別，以及伺服器狀態
的存放位置。本指南不包含擴充功能練習。

來源連結指向
[`rmcp-v3.12.1` 標籤](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
路徑以 `crates/rmcp/src`.

## 選擇進入點

- **用戶端.** `ServiceExt::serve` 仍會執行舊版 `initialize`
  交握 (`service/client.rs`，第 746 行)。若要使用 2026-07-28，請呼叫
  `ClientServiceExt::serve_with_lifecycle` (第 768 行) ，並搭配
  `ClientLifecycleMode` (第 749–762 行)。
  [rmcp-v3.0.0 發行說明](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  指出，用戶端可「透過 `serve_with_lifecycle` 和
  `ClientLifecycleMode::Discover` 選擇加入此生命週期」。 `Auto`".
- **伺服器.** 請從
  `ServerHandler::supported_protocol_versions`傳回您支援的版本。如果清單中沒有版本
  ，rmcp 會拒絕 `initialize` 交握 `-32022`
  (`service/server.rs`, `negotiate_protocol_version`，第 478–505 行)。對於
  HTTP，請使用 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (已從 `with_stateful_mode` 重新命名的名稱
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover 與 Auto 如何選擇版本

兩種模式都會先傳送 `server/discover` ，透過 `discover_startup`
(`service/client.rs`第 1070–1190 行):

- 要求中的 `_meta` 會依序命名 `preferred_versions` 中的每個項目。
  中的版本 `ClientConfig::with_protocol_version` 在這裡不會使用。
- 遇到 `DiscoverResult`時，rmcp 會選擇
  伺服器列出的第一個偏好版本 (`select_protocol_version`，第 326 行)。如果沒有相符項目，則會
  傳回 `NoCompatibleProtocolVersion` (第 1126 行)空的
  `preferred_versions` 會傳回 `NoPreferredProtocolVersion` (第 1083 行).
- 遇到 `-32022`時，rmcp 會重試錯誤中
  `data.supported` 列出的下一個偏好版本，或傳回 `NoCompatibleProtocolVersion`
  (第 1169 行).
- 若成功回應不是 `DiscoverResult`，例如 `{}`，則會傳回
  `ExpectedInitResult` (第 1143 行)。兩種模式都不會降級。
- 任何其他具關聯性的 JSON-RPC 錯誤，都會將對等端標記為舊版 (第 1187 行),
  但 `-32021` 和 `-32020`除外，這兩者是新版拒絕錯誤
  (`is_modern_rejection_code`，第 973 行)。傳輸錯誤會直接傳回，不會
  視為舊版。
- 使用 Streamable HTTP 時，對 `server/discover` 的 4xx 回覆會變成具關聯性的
  JSON-RPC 錯誤。rmcp 會保留伺服器本身的錯誤；若回應本文為空或純文字，則會合成 `-32600`
  錯誤。401 和 403 仍屬於傳輸錯誤
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  第 412–454 行).

兩種模式的差異只在於接下來的處理方式 (`service/client.rs`,
第 886–964 行):

- **`Initialize`** 永遠不會傳送 `server/discover`。它會使用 `initialize`
  版本執行 `ClientConfig` 交握。
- **`Discover { preferred_versions }`** 會傳回舊版對等端的錯誤：
  「Discover 模式不會降級」 (第 902 行)。它沒有內建逾時，
  因此若對等端沒有回應，就會一直等待。
- **`Auto { preferred_versions, legacy_version }`** 會在收到 `initialize` 舊版回覆後執行
  。若失敗，則會一併傳回 `LegacyFallbackFailed` 兩個
  錯誤 (第 924–937 行)。若對等端在
  10 秒 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`，第 764 行)內沒有回應，也會降級；之後會忽略
  較晚才收到的 Discover 回覆 (第 939–951 行)。降級時 `initialize` 會使用
  `legacy_version` （若有設定） `Some`，否則使用 `ClientConfig` 版本
  (第 926–928 行和第 941–943 行).

的 `ClientConfig` 版本預設為 `ProtocolVersion::LATEST`，即
2026-07-28 (`model.rs`，第 156–159 行和第 176 行)。該版本沒有
交握，因此未固定版本的 `Auto` 降級請求會傳送 `initialize` ，並搭配
`"protocolVersion": "2026-07-28"`。請使用
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`固定版本，第 201 行)。10 秒逾時無法透過
`serve_with_lifecycle` (第 862 行).

### 設定。

測得的版本選擇結果 `lifecycle`
我們使用本課程凍結的對等端，搭配
[Rust 無狀態核心解答](../../17-stateless-core/solution/rust/README.md).
範例，測試了每種模式。前五列使用 `legacy_peer.py --discover-error <reply>`。HTTP
列使用 `http_peer.py --discover-status <status>`。日期表示
回報的版本；其他內容則是啟動 `peer_info().protocol_version` 錯誤。
有無固定版本時，結果都相同。 `Auto` 回覆
`legacy_version`.

| 20 秒後沒有結果 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 10 秒後回覆 2025-11-25 | HTTP 400，空白本文 |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust 17 伺服器 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| 固定版本只影響線路上的傳輸，不影響此表格。在降級時，未固定版本的 | `-32022` | 2026-07-28 | 2026-07-28 |

會傳送 `Auto`
，並搭配 `initialize` ；固定版本則 `"protocolVersion": "2026-07-28"`會傳送 2025-11-25。 `Auto`
這對您的用戶端代表：

遇到任何看似舊版的錯誤時都會降級，包括

- `Auto` 和 `-32602` ，對回應較慢的對等端也一樣。啟動後，請檢查
  `-32000`，並記錄降級情況或拒絕降級。
  `peer_info().protocol_version` 遇到 HTTP 401 或 403 時不會降級，因此驗證前端無法迫使用戶端
- `Auto` 改用舊版交握。
  永遠不會降級，但遇到沒有回應的對等端時不會逾時。
- `Discover` 請將
  包裝在 `serve_with_lifecycle` 中。 `tokio::time::timeout`.
- 未設定 `Initialize` 版本的用戶端無法連線至僅支援 2026-07-28 的伺服器。

## 現有的 Rust HTTP 用戶端使用 Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
課程 06 中的 `serve_with_lifecycle` 呼叫
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
，透過 `StreamableHttpClientTransport` (第 20–27 行)。它會列印選用的
版本，來自 `peer_info()` (第 32 行和第 40 行)。它的
`with_protocol_version(V_2026_07_28)` 呼叫 (第 14–18 行) 不會影響
Discover 的選擇。

由於沒有降級機制，因此遇到所有舊版對等端都會失敗。遇到
`http_peer.py`時，若回覆為空的 400，程式會以 `-32600` 結束；遇到 `AuthRequired` 401 時以
結束；遇到 403 時則以 `InsufficientScope` 結束。其冒煙測試會檢查
要求是否為 `server/discover`, `tools/list`，接著是否為 `tools/call`，並確認每個要求都有
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`，且沒有 `_meta`。
`Mcp-Session-Id`.

## 可識別 MRTR 的回應型別

- **伺服器會.** `ServerHandler::call_tool` 傳回 `CallToolResponse`，而非
  `CallToolResult` (`handler/server.rs`，第 639 行). `get_prompt` 和
  `read_resource` 會傳回 `GetPromptResponse` 以及 `ReadResourceResponse`
  (，第 511 行和第 553 行). `CallToolResponse` 是 `Complete`, `InputRequired`或
  `Task` (`model/mrtr.rs`，第 105–113 行)，並使用 `CallToolResult` 轉換為
  `.into()` (第 115 行)。rmcp 只會將 `input_required` 傳送給 2026-07-28 對等端
  (`handler/server.rs`，第 86–113 行).
- **用戶端會.** `RunningService::call_tool` 回應 `input_required` 輪
  ，透過您的 `ClientHandler`，最多 `DEFAULT_MRTR_MAX_ROUNDS` (10)輪，然後
  傳回最終的 `CallToolResult` (`service/client.rs`，第 2417 行；
  `model/mrtr.rs`，第 53 行). `Peer::call_tool` 只會傳送一輪，並將
  MRTR 或工作回覆視為非預期回覆 (第 1832 行)。若要檢視原始回覆，請使用
  `call_tool_once` (第 1583 行).

課程 17 的伺服器只會傳回 `Complete` 結果，不會測試
`InputRequired` 或 `Task`.

## 將狀態存放在每個要求處理常式之外

rmcp-v3.0.0 發行說明指出：「RMCP 會為每個要求建立新的處理常式，
因此持續性狀態必須存放在處理常式之外。」文件
`StreamableHttpServerConfig` 也補充，無論舊版工作階段設定為何，2026-07-28 的要求「一律以無狀態方式
處理」
(`transport/streamable_http_server/tower.rs`，第 227–230 行).

課程 17 的伺服器會將購物籃存放在 `Store` (一個
`Arc<Mutex<HashMap>>`) 中，並在服務工廠中將其複製到每個處理常式
(`replica_app` 。
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

每個控制代碼都會繫結至建立它的呼叫端，因此用戶端即使在不同副本之間切換，仍能保留購物籃，而其他呼叫端也無法使用它。
層級與擴充功能

## Rust 在

SDK 清單 [中列為 Tier 1。](https://modelcontextprotocol.io/docs/sdk).
「 [SDK 層級」頁面](https://modelcontextprotocol.io/community/sdk-tiers)
指出，Tier 1 SDK「實作所有非實驗性功能」，而
「通訊協定擴充功能 (（例如 Tasks 和 MCP Apps）) 並非任何
層級的必要條件」。rmcp 3.12.1 提供 `io.modelcontextprotocol/tasks`
該擴充功能的型別，但本課程不會測試這些功能。請勿根據本指南宣稱 Rust 支援擴充功能。
執行舊版對等端練習

## 「

Rust 舊版對等端練習 [」會使用凍結的 Python 對等端，執行本課程的](../solution/rust/README.md) 舊版對等端
／新版對等端測試。請從/執行
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`，執行
`cargo test --locked` ，預期四個二進位檔中的 13 項測試全部通過。

測試會確認測得的版本選擇表格，並補充：

- **`Discover`** 只會傳送
  `server/discover`，然後傳回舊版對等端的錯誤，因此絕不會在不知情的情況下降級。
- **`Auto`** 傳送 `initialize` 並為其選取 2025-11-25 `-32601`,
  `-32602`, `-32000`、空的 HTTP 400，以及沉默 10 秒。它也
  會退回使用 `-32010` 來自探測的內容。面對嚴格的現代對端，這
  最終會以 `LegacyFallbackFailed` 兩個錯誤告終。
- 在 `Auto` 退回使用後， `initialize` 沒有逾時設定，因此請將啟動包在
  `tokio::time::timeout` 中，兩種模式皆然。
- rmcp 不會驗證 `structuredContent` 是否符合 `outputSchema` 上的
  用戶端，因此練習中的 `try_tool` 會驗證。

## 執行一致性檢查

使用 Rust 1.100.1 和 Python 3.13.17，並搭配 `mcp==2.3.0`。從
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

預期結果：

- **Cargo:** `4 passed` (單元測試) 與 `2 passed` (`tests/wire.rs`).
- **協定測試:** `Ran 5 tests` 與 `OK`.
- **逐字稿測試:** `Ran 1 test` 與 `OK`。此測試會重播共用線路逐字稿中的全部九個步驟
  。

若要重現選擇表中的一列，請執行 `lifecycle` 範例，並指定
模式 (`initialize`, `discover`, `auto`，或 `auto-pinned`) 以及對端：

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

預期 `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`。使用
`discover`，預期會得到 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` 和結束代碼 1。所需時間可能不同。

若要使用 HTTP 對端，請在 `http_peer.py` 一個終端機中啟動。它會輸出
`Serving http://127.0.0.1:<port>/mcp`。在第二個終端機中，傳入該 URL：

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

若要執行 lesson 06 用戶端的冒煙測試，請從
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

預期 `1 passed` 來自 `tests/smoke.rs`.

這些檢查涵蓋探索、每個請求的封套與版本錯誤、
固定工具順序的快取提示、在兩個複本間繫結至呼叫端的控制代碼，
以及針對凍結對端的生命週期選取。它們不涵蓋
MRTR `input_required` 輪次、 `subscriptions/listen`、資源或任何
擴充功能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
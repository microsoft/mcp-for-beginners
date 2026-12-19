# Rust 遷移指南

> 本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南，透過官方 SDK 將 Rust MCP 對等端從 2025-11-25 修訂版遷移至
2026-07-28， `rmcp` 3.12.1。本指南說明用戶端如何
選擇修訂版、了解 MRTR 感知的回應型別，以及伺服器狀態應存放的位置。
本指南沒有擴充功能練習。

來源連結指向
[`rmcp-v3.12.1` 標籤](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
路徑皆以 `crates/rmcp/src`.

## 選擇進入點

- **用戶端.** `ServiceExt::serve` 仍會執行舊版 `initialize`
  交握 (`service/client.rs`，第 746 行)。若要使用 2026-07-28，請呼叫
  `ClientServiceExt::serve_with_lifecycle` (第 768 行) 並傳入
  `ClientLifecycleMode` (第 749–762 行)。
  [rmcp-v3.0.0 版本資訊](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  指出，用戶端「可透過 `serve_with_lifecycle` 和
  `ClientLifecycleMode::Discover` 選擇加入此生命週期」。 `Auto`".
- **伺服器.** 請從
  `ServerHandler::supported_protocol_versions`傳回支援的版本。如果清單中沒有版本
  ，rmcp 會拒絕 `initialize` 交握，並回傳 `-32022`
  (`service/server.rs`, `negotiate_protocol_version`第 478–505 行)。透過
  HTTP 時，請使用 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (（在 `with_stateful_mode` 中重新命名）。
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover 和 Auto 如何選擇修訂版

兩種模式都會先傳送 `server/discover` ，經由 `discover_startup`
(`service/client.rs`第 1070–1190 行):

- 請求中的 `_meta` 會依序指定 `preferred_versions` 中的每個項目。
  中的版本 `ClientConfig::with_protocol_version` 在此不會使用。
- 使用 `DiscoverResult`時，rmcp 會選取伺服器列出的首個優先版本
  。 (`select_protocol_version`第 326 行)若沒有相符版本，則會
  回傳 `NoCompatibleProtocolVersion` (第 1126 行)空的
  `preferred_versions` 會回傳 `NoPreferredProtocolVersion` (第 1083 行).
- 使用 `-32022`時，rmcp 會重試錯誤中
  `data.supported` 列出的下一個優先版本，或回傳 `NoCompatibleProtocolVersion`
  (第 1169 行).
- 非 `DiscoverResult`的成功回應（例如 `{}`）會回傳
  `ExpectedInitResult` (第 1143 行)。兩種模式都不會回退。
- 任何其他相關聯的 JSON-RPC 錯誤都會將對等端標記為舊版 (第 1187 行),
  但 `-32021` 和 `-32020`除外，這兩者是新版拒絕回應
  (`is_modern_rejection_code`第 973 行)。傳輸錯誤會直接回傳，不會
  視為舊版。
- 使用 Streamable HTTP 時，對 `server/discover` 的 4xx 回覆會成為相關聯的
  JSON-RPC 錯誤。rmcp 會保留伺服器本身的錯誤，或在回應主體為空或純文字時合成 `-32600`
  。401 和 403 仍是傳輸錯誤
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  第 412–454 行).

兩種模式的差異只在於接下來的處理方式 (`service/client.rs`,
第 886–964 行):

- **`Initialize`** 不會傳送 `server/discover`。它會使用 `initialize`
  執行交握，並採用 `ClientConfig` 版本。
- **`Discover { preferred_versions }`** 會回傳舊版對等端的錯誤：
  「Discover 模式不會回退」 (第 902 行)。它沒有內建逾時，
  因此對方端無回應時會持續等待。
- **`Auto { preferred_versions, legacy_version }`** 會在舊版回覆後 `initialize` 執行
  。如果失敗，則會連同兩個 `LegacyFallbackFailed` 錯誤
  一起回傳 (第 924–937 行)。若對等端在
  10 秒 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`內沒有回覆，也會回退)第 764 行
  ，之後忽略 (延遲抵達的 Discover 回覆)第 939–951 行 `initialize` 。回退時
  `legacy_version` 會使用 `Some`；若該值為 `ClientConfig` ，則改用版本
  (第 926–928 行及第 941–943 行).

此 `ClientConfig` 版本預設為 `ProtocolVersion::LATEST`，也就是
2026-07-28 (`model.rs`第 156–159 行及第 176 行)。該修訂版沒有
交握，因此未固定版本的 `Auto` 回退會傳送 `initialize` ，並使用
`"protocolVersion": "2026-07-28"`。請透過
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`固定版本)第 201 行
`serve_with_lifecycle` (。無法透過).

### 第 862 行

設定 10 秒逾時。 `lifecycle`
實測選擇結果
[我們使用課程中的凍結對等端，搭配](../../17-stateless-core/solution/rust/README.md).
範例，測試了每種模式 `legacy_peer.py --discover-error <reply>`Rust 無狀態核心解答
前五列使用 `http_peer.py --discover-status <status>`。HTTP
列使用 `peer_info().protocol_version` 。日期代表
回報的修訂版；其他內容則是啟動 `Auto` 錯誤。
`legacy_version`.

| 無論是否固定 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 對等端回覆 | 20 秒後仍無結果 |
| 10 秒後回覆 2025-11-25 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 400，空白主體 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 401 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| HTTP 403 | `-32022` | 2026-07-28 | 2026-07-28 |

Rust 17 伺服器 `Auto`
固定版本影響的是線上傳輸，而非此表格。在回退時，未固定版本的 `initialize` 會傳送 `"protocolVersion": "2026-07-28"`並使用 `Auto`
；固定版本的則傳送 2025-11-25。

這對用戶端的意義：

- `Auto` 遇到任何看似舊版的錯誤（包括 `-32602` 和
  `-32000`）或對等端回應緩慢時，都會降級。啟動後請檢查
  `peer_info().protocol_version` ，並記錄或拒絕降級。
- `Auto` 遇到 HTTP 401 或 403 時不會降級，因此驗證前端無法將它
  導向舊版交握。
- `Discover` 永不降級，但對無回應的對等端不會逾時。
  請將 `serve_with_lifecycle` 包裝在 `tokio::time::timeout`.
- 中。 `Initialize` 用戶端無法連線至僅支援 2026-07-28 的伺服器。

## 既有的 Rust HTTP 用戶端使用 Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
課程 06 中的 `serve_with_lifecycle` 呼叫
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
時，會透過 `StreamableHttpClientTransport` (第 20–27 行)。它會印出所選的
修訂版，取自 `peer_info()` (第 32 行及第 40 行)。其
`with_protocol_version(V_2026_07_28)` 呼叫 (第 14–18 行) 不會影響
Discover 的選擇。

由於沒有回退機制，因此遇到所有舊版對等端都會失敗。遇到
`http_peer.py`時，空白 400 回應會導致程式以 `-32600` 結束； `AuthRequired` 401 會以
結束，而 403 會以 `InsufficientScope` 結束。其冒煙測試會確認
請求皆為 `server/discover`, `tools/list`，接著依序 `tools/call`，並採用
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`，每個請求各自使用 `_meta`，且沒有
`Mcp-Session-Id`.

## MRTR 感知的回應型別

- **伺服器.** `ServerHandler::call_tool` 會回傳 `CallToolResponse`，而非
  `CallToolResult` (`handler/server.rs`第 639 行). `get_prompt` ；
  `read_resource` 則會回傳 `GetPromptResponse` 和 `ReadResourceResponse`
  (第 511 行及第 553 行). `CallToolResponse` 為 `Complete`, `InputRequired`或
  `Task` (`model/mrtr.rs`第 105–113 行)，並且 `CallToolResult` 會以
  `.into()` (轉換)第 115 行 `input_required` 。rmcp 只會對 2026-07-28 對等端傳送
  (`handler/server.rs`第 86–113 行).
- **用戶端.** `RunningService::call_tool` 會回應 `input_required` 輪
  ，透過你的 `ClientHandler`，最多 `DEFAULT_MRTR_MAX_ROUNDS` (10)輪，並且
  會回傳最終的 `CallToolResult` (`service/client.rs`第 2417 行；
  `model/mrtr.rs`第 53 行). `Peer::call_tool` 會傳送一輪，並將
  MRTR 或工作回覆視為非預期回覆 (第 1832 行)。若要檢視原始回覆，請使用
  `call_tool_once` (第 1583 行).

課程 17 的伺服器只會回傳 `Complete` 結果。它不會測試
`InputRequired` 或 `Task`.

## 工作。

將狀態存放在每次請求的處理常式之外
rmcp-v3.0.0 版本資訊指出：「RMCP 每個請求都會建立新的處理常式，因此持續性狀態必須存放在處理常式之外。」
`StreamableHttpServerConfig` 文件還補充說明，無論舊版工作階段設定為何，2026-07-28 請求「一律以無狀態方式
處理」
(`transport/streamable_http_server/tower.rs`第 227–230 行).

。課程 17 的伺服器會將購物籃存放在 `Store` (中，這是一個
`Arc<Mutex<HashMap>>`) ，並在服務工廠中將其複製到每個處理常式。
(`replica_app` 每個控制代碼都會綁定建立它的呼叫端，因此用戶端在複本間移動時仍能保留購物籃，其他呼叫端也無法使用它。
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

每個控制代碼都會綁定建立它的呼叫端，因此用戶端在複本間移動時仍能保留購物籃，其他呼叫端也無法使用它。
每個控制代碼都會綁定建立它的呼叫端，因此用戶端在複本間移動時仍能保留購物籃，其他呼叫端也無法使用它。

## 層級與擴充功能

Rust 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk).
中列為 Tier 1。 [SDK 層級頁面](https://modelcontextprotocol.io/community/sdk-tiers)
指出，Tier 1 SDK「實作所有非實驗性功能」，並且
「通訊協定擴充功能 (（例如 Tasks 和 MCP Apps）) 並非任何
層級的必要條件」。rmcp 3.12.1 提供了 `io.modelcontextprotocol/tasks`
擴充功能的型別，但本課程不會測試這些功能。請勿根據本指南宣稱 Rust 支援擴充功能。
擴充功能的支援。

## 執行舊版對等端練習

「 [Rust 舊版對等端練習](../solution/rust/README.md) 」會使用課程中的
舊版對等端/，對凍結的 Python 對等端執行新版對等端測試。請從
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`執行
`cargo test --locked` ，並預期四個二進位檔共通過 13 項測試。

這些測試確認了實測選擇表中的結果，並補充：

- **`Discover`** 會在只傳送
  `server/discover`後回傳舊版對等端的錯誤，因此絕不會在未提示的情況下降級。
- **`Auto`** 傳送 `initialize` 並將 2025-11-25 指定給 `-32601`,
  `-32602`, `-32000`，一個空的 HTTP 400 回應，以及 10 秒的靜默。它也
  會退回使用 `-32010` （由探測取得）。面對嚴格的現代對等端，這
  最終會以 `LegacyFallbackFailed` 結束，並帶有這兩個錯誤。
- 在 `Auto` 退回使用後， `initialize` 沒有逾時設定，因此請將啟動包在
  `tokio::time::timeout` 在兩種模式下都如此。
- rmcp 不會驗證 `structuredContent` 是否符合 `outputSchema` 用戶端上的
  ，因此本練習的 `try_tool` 會進行驗證。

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

- **Cargo:** `4 passed` (單元測試) 和 `2 passed` (`tests/wire.rs`).
- **協定測試:** `Ran 5 tests` 和 `OK`.
- **逐字稿測試:** `Ran 1 test` 和 `OK`。此測試會重播共用線上傳輸紀錄中的全部九個步驟
  。

若要重現選擇表中的一列，請執行這個 `lifecycle` 範例，並使用
模式 (`initialize`, `discover`, `auto`，或 `auto-pinned`) 以及一個對等端：

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

預期結果 `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`。使用
`discover`時，預期結果為 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ，且結束代碼為 1。執行時間可能不同。

若要使用 HTTP 對等端，請在一個終端機中啟動 `http_peer.py` 。它會輸出
`Serving http://127.0.0.1:<port>/mcp`。在第二個終端機中，傳入該 URL：

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

若要執行第 06 課用戶端的冒煙測試，請從
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

預期結果 `1 passed` 來自 `tests/smoke.rs`.

這些檢查涵蓋探索、每個請求的封套與版本錯誤、
固定工具順序的快取提示，以及跨兩個副本綁定至呼叫端的
handle，以及針對凍結對等端的生命週期選擇。它們不涵蓋
MRTR `input_required` 回合、 `subscriptions/listen`、資源或任何
擴充功能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
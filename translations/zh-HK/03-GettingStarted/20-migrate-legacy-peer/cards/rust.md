# Rust 遷移指南

> 本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南，將 Rust MCP 對等端由 2025-11-25 修訂版遷移至
2026-07-28，並使用官方 SDK， `rmcp` 3.12.1。本指南涵蓋用戶端如何
選擇修訂版、支援 MRTR 的回應類型，以及伺服器狀態
的存放位置。本指南沒有延伸練習。

來源連結指向
[`rmcp-v3.12.1` 標籤](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
路徑以 `crates/rmcp/src`.

## 選擇進入點

- **用戶端.** `ServiceExt::serve` 仍會執行舊版 `initialize`
  交握 (`service/client.rs`，第 746 行)。如要使用 2026-07-28，請呼叫
  `ClientServiceExt::serve_with_lifecycle` (第 768 行) 並傳入
  `ClientLifecycleMode` (第 749–762 行)。
  [rmcp-v3.0.0 版本說明](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  指出，用戶端「選擇加入此生命週期時須使用 `serve_with_lifecycle` 和
  `ClientLifecycleMode::Discover` 或 `Auto`".
- **伺服器.** 請從
  `ServerHandler::supported_protocol_versions`傳回你支援的版本。如果清單中沒有版本
  進行交握，rmcp 會拒絕 `initialize` 並傳回 `-32022`
  (`service/server.rs`, `negotiate_protocol_version`第 478–505 行)。使用
  HTTP 時，請使用 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (由 `with_stateful_mode` 重新命名的名稱
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover 和 Auto 如何選擇修訂版

兩種模式都會先傳送 `server/discover` ，透過 `discover_startup`
(`service/client.rs`第 1070–1190 行):

- 要求中的 `_meta` 會依次指定 `preferred_versions` 中的每個項目。
  中的版本 `ClientConfig::with_protocol_version` 在此不會使用。
- 使用 `DiscoverResult`時，rmcp 會選擇伺服器
  清單中第一個優先版本 (`select_protocol_version`第 326 行)。如果沒有相符項目，便會
  傳回 `NoCompatibleProtocolVersion` (第 1126 行)。空的
  `preferred_versions` 會傳回 `NoPreferredProtocolVersion` (第 1083 行).
- 使用 `-32022`時，rmcp 會重試錯誤的
  `data.supported` 清單中的下一個優先版本，否則傳回 `NoCompatibleProtocolVersion`
  (第 1169 行).
- 成功回應若不是 `DiscoverResult`，例如 `{}`，便會傳回
  `ExpectedInitResult` (第 1143 行)。兩種模式都不會回退。
- 任何其他關聯的 JSON-RPC 錯誤都會將對等端標記為舊版 (第 1187 行),
  但 `-32021` 和 `-32020`屬於新版拒絕回應
  (`is_modern_rejection_code`第 973 行)。傳輸錯誤會直接傳回，不會
  視為舊版。
- 使用 Streamable HTTP 時，對 `server/discover` 的 4xx 回應會轉換為關聯的
  JSON-RPC 錯誤。rmcp 會保留伺服器本身的錯誤；若回應本文為空或純文字，則會合成 `-32600`
  。401 和 403 仍屬於傳輸錯誤
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  第 412–454 行).

兩種模式只在接下來的處理方式上有所不同 (`service/client.rs`,
第 886–964 行):

- **`Initialize`** 不會傳送 `server/discover`。它會使用 `initialize`
  版本執行 `ClientConfig` 交握。
- **`Discover { preferred_versions }`** 會傳回舊版對等端的錯誤：
  「Discover 模式不會回退」 (第 902 行)。它沒有內置逾時，
  因此會一直等待沒有回應的對等端。
- **`Auto { preferred_versions, legacy_version }`** 會在收到 `initialize` 舊版回應後執行
  。如果執行失敗，便會連同 `LegacyFallbackFailed` 兩個
  錯誤一併傳回 (第 924–937 行)。如果對等端在
  10 秒 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`內沒有回應，它也會回退)第 764 行
  ，之後忽略 (遲到的 discover 回應)第 939–951 行 `initialize` 。回退時會
  `legacy_version` 使用 `Some`；若 `ClientConfig` 版本
  (第 926–928 行及 941–943 行).

預設的 `ClientConfig` 版本是 `ProtocolVersion::LATEST`，即
2026-07-28 (`model.rs`第 156–159 行及第 176 行)。該修訂版沒有
交握，因此未固定版本的 `Auto` 回退會傳送 `initialize` 以及
`"protocolVersion": "2026-07-28"`。如要固定版本，請使用
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`第 201 行)。無法透過
`serve_with_lifecycle` (第 862 行).

### 測試選擇結果

我們使用本課程中凍結的對等端，測試每種模式，並採用 `lifecycle`
中的範例
[Rust 無狀態核心解答](../../17-stateless-core/solution/rust/README.md).
首五列使用 `legacy_peer.py --discover-error <reply>`。HTTP
列使用 `http_peer.py --discover-status <status>`。日期表示
所回報的修訂版；其他內容則是啟動 `peer_info().protocol_version` 錯誤
。 `Auto` 無論有沒有固定版本，結果都相同
`legacy_version`.

| 對等端回應 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 秒後仍沒有結果 | 10 秒後回應 2025-11-25 |
| HTTP 400，空本文 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 伺服器 | `-32022` | 2026-07-28 | 2026-07-28 |

固定版本只會影響線路上的傳輸，不會影響此表格。回退時，未固定版本的 `Auto`
會傳送 `initialize` 以及 `"protocolVersion": "2026-07-28"`；固定版本則 `Auto`
會傳送 2025-11-25。

這對你的用戶端有以下影響：

- `Auto` 遇到任何看似舊版的錯誤都會降級，包括 `-32602` 以及
  `-32000`，以及對等端回應緩慢的情況。啟動後，請檢查
  `peer_info().protocol_version` 並記錄或拒絕降級。
- `Auto` 遇到 HTTP 401 或 403 時不會降級，因此驗證前置伺服器無法迫使它
  使用舊版交握。
- `Discover` 永遠不會降級，但對沒有回應的對等端不會逾時。
  請將 `serve_with_lifecycle` 包裝在 `tokio::time::timeout`.
- 中。僅支援 2026-07-28 的伺服器無法由 `Initialize` 未支援該版本的用戶端連線。

## 現有的 Rust HTTP 用戶端使用 Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
課程 06 中的 `serve_with_lifecycle` 呼叫
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
使用 `StreamableHttpClientTransport` (第 20–27 行)。它會列印選定的
修訂版，取自 `peer_info()` (第 32 行及第 40 行)。它的
`with_protocol_version(V_2026_07_28)` 呼叫 (第 14–18 行) 不會影響
Discover 的選擇。

由於沒有回退，它無法連線至任何舊版對等端。連線至
`http_peer.py`時，遇到空的 400 回應便會以 `-32600` 結束；遇到 `AuthRequired` 則會以
結束；遇到 403 則會以 `InsufficientScope` 結束。其冒煙測試會檢查
請求是否為 `server/discover`, `tools/list`，然後 `tools/call`，並確認
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`、每個請求都有 `_meta`，且沒有
`Mcp-Session-Id`.

## 支援 MRTR 的回應類型

- **伺服器.** `ServerHandler::call_tool` 會傳回 `CallToolResponse`而非
  `CallToolResult` (`handler/server.rs`第 639 行). `get_prompt` ，並
  `read_resource` 會傳回 `GetPromptResponse` 和 `ReadResourceResponse`
  (第 511 行及第 553 行). `CallToolResponse` 是 `Complete`, `InputRequired`或
  `Task` (`model/mrtr.rs`第 105–113 行)，而且 `CallToolResult` 會轉換為
  `.into()` (第 115 行)。rmcp 只會向 2026-07-28 對等端傳送 `input_required` 第 86–113 行
  (`handler/server.rs`。).
- **用戶端.** `RunningService::call_tool` 會回覆 `input_required` 輪
  並經過你的 `ClientHandler`，最多 `DEFAULT_MRTR_MAX_ROUNDS` (10)輪，然後
  會傳回最終的 `CallToolResult` (`service/client.rs`第 2417 行；
  `model/mrtr.rs`第 53 行). `Peer::call_tool` 只會傳送一輪，並將
  MRTR 或 task 回應視為非預期回應 (第 1832 行)。如要檢視原始回應，請使用
  `call_tool_once` (第 1583 行).

課程 17 的伺服器只會傳回 `Complete` 結果，不會測試
`InputRequired` 或 `Task`.

## 將狀態存放在每個請求的處理常式之外

rmcp-v3.0.0 版本說明指出：「RMCP 會為每個
請求建立新的處理常式，因此持續狀態必須存放在處理常式之外。」
`StreamableHttpServerConfig` 文件亦補充，2026-07-28 的請求「一律會以
無狀態方式處理」，不受舊版工作階段設定影響
(`transport/streamable_http_server/tower.rs`第 227–230 行).

課程 17 的伺服器會將購物籃存放在 `Store` (之中，並以
`Arc<Mutex<HashMap>>`) 在服務工廠中將它複製到每個處理常式
(`replica_app` 中
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

每個控制代碼都會綁定至建立它的呼叫端，因此用戶端即使在複本之間切換
也能保留其購物籃，而其他呼叫端無法使用該購物籃。

## 層級與延伸功能

Rust 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk).
中屬於 Tier 1。 [SDK 層級頁面](https://modelcontextprotocol.io/community/sdk-tiers)
指出 Tier 1 SDK「實作所有非實驗性功能」，而
「協定延伸功能 (例如 Tasks 和 MCP Apps，) 並非任何
層級的必要條件」。rmcp 3.12.1 具備 `io.modelcontextprotocol/tasks`
延伸功能的類型，但本課程不會測試這些功能。請勿根據本指南宣稱 Rust 支援延伸功能。
。

## 執行舊版對等端練習

請參閱 [Rust 舊版對等端練習](../solution/rust/README.md) ，它會使用凍結的 Python 對等端執行本課程的
舊版對等端/和新版對等端測試。請從
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`執行
`cargo test --locked` ，預期四個二進位檔共會有 13 項測試通過。

測試會確認選擇結果表中的測量結果，並額外驗證：

- **`Discover`** 只會傳送
  `server/discover`，然後傳回舊版對等端的錯誤，因此絕不會在沒有提示的情況下降級。
- **`Auto`** 會傳送 `initialize` 並為……選取 2025-11-25 `-32601`,
  `-32602`, `-32000`、空白的 HTTP 400，以及 10 秒的沉默。它亦
  會退回使用 `-32010` 從探測取得的內容。面對嚴格的現代對等端時，這會
  以 `LegacyFallbackFailed` 結束，並同時出現兩個錯誤。
- 在 `Auto` 退回使用後， `initialize` 沒有逾時設定，因此請將啟動程序包在
  `tokio::time::timeout` 兩種模式下都適用的
- rmcp 不會驗證 `structuredContent` 是否符合 `outputSchema` 在
  客戶端上，因此練習中的 `try_tool` 則會驗證。

## 執行一致性檢查

使用 Rust 1.100.1 和 Python 3.13.17，並配合 `mcp==2.3.0`。從
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

預期結果：

- **Cargo:** `4 passed` (單元測試) 及 `2 passed` (`tests/wire.rs`).
- **協定測試:** `Ran 5 tests` 及 `OK`.
- **逐字稿測試:** `Ran 1 test` 及 `OK`。此測試會重播共用線路逐字稿中的全部九個步驟
  。

若要重現選擇表中的一列，請執行 `lifecycle` 範例並使用
模式 (`initialize`, `discover`, `auto`，或 `auto-pinned`) 並指定對等端：

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

預期結果 `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`。使用
`discover`時，預期會 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` 並以結束代碼 1 退出。所需時間會有所不同。

若要使用 HTTP 對等端，請在一個終端機中啟動 `http_peer.py` 。它會顯示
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

這些檢查涵蓋探索、每個請求的封套和版本錯誤、
固定工具順序的快取提示、在兩個副本之間繫結至呼叫者的控制代碼，
以及針對凍結對等端的生命週期選擇。這些檢查不涵蓋
MRTR `input_required` 輪次、 `subscriptions/listen`、資源或任何
擴充功能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
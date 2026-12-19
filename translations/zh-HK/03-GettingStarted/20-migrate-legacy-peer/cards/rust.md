# Rust 遷移指南

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本指南協助你使用官方 SDK，將 Rust MCP 對等端從 2025-11-25 版本遷移至
2026-07-28， `rmcp` 3.12.1。內容涵蓋用戶端如何
選擇版本、具備 MRTR 意識的回應類型，以及伺服器狀態的
存放位置。本指南沒有擴充功能練習。

來源連結指向
[`rmcp-v3.12.1` 標籤](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
路徑相對於 `crates/rmcp/src`.

## 選擇進入點

- **用戶端.** `ServiceExt::serve` 仍會執行舊版 `initialize`
  交握 (`service/client.rs`，第 746 行)。若要使用 2026-07-28，請呼叫
  `ClientServiceExt::serve_with_lifecycle` (第 768 行) ，並搭配
  `ClientLifecycleMode` (第 749–762 行)。
  [rmcp-v3.0.0 版本說明](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  指出，用戶端「透過 `serve_with_lifecycle` 和
  `ClientLifecycleMode::Discover` 或 `Auto`".
- **伺服器.** 請從
  `ServerHandler::supported_protocol_versions`傳回你支援的版本。如果清單中沒有版本
  可在交握時使用，rmcp 會拒絕 `initialize` ，並提供 `-32022`
  (`service/server.rs`, `negotiate_protocol_version`第 478–505 行)。在
  HTTP 上，使用 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (由 `with_stateful_mode` 重新命名而來
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover 和 Auto 如何選擇版本

兩種模式都會先傳送 `server/discover` ，透過 `discover_startup`
(`service/client.rs`第 1070–1190 行):

- 要求中的 `_meta` 會依次列出 `preferred_versions` 的每個項目。
  此處不會使用 `ClientConfig::with_protocol_version` 中的版本。
- 在 `DiscoverResult`時，rmcp 會選取伺服器所列出、優先順序最高且相符的版本
  清單 (`select_protocol_version`，第 326 行)。如果沒有相符項目，會
  傳回 `NoCompatibleProtocolVersion` (第 1126 行)。空的
  `preferred_versions` 會傳回 `NoPreferredProtocolVersion` (第 1083 行).
- 在 `-32022`時，rmcp 會重試錯誤的
  `data.supported` 清單中下一個優先版本，否則傳回 `NoCompatibleProtocolVersion`
  (第 1169 行).
- 不是 `DiscoverResult`的成功回應，例如 `{}`，會傳回
  `ExpectedInitResult` (第 1143 行)。兩種模式都不會回退。
- 任何其他關聯的 JSON-RPC 錯誤都會將對等端標記為舊版 (第 1187 行),
  ，但 `-32021` 和 `-32020`屬於新版拒絕錯誤
  (`is_modern_rejection_code`，第 973 行)。傳輸錯誤會直接傳回，不會
  視為舊版。
- 使用 Streamable HTTP 時，對 `server/discover` 的 4xx 回覆會轉換為關聯的
  JSON-RPC 錯誤。rmcp 會保留伺服器本身的錯誤；若回應本文為空或純文字，則會產生 `-32600`
  錯誤。401 和 403 仍屬於傳輸錯誤
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  第 412–454 行).

兩種模式只在接下來的處理方式上有所不同 (`service/client.rs`,
第 886–964 行):

- **`Initialize`** 不會傳送 `server/discover`。它會以 `initialize`
  版本執行 `ClientConfig` 交握。
- **`Discover { preferred_versions }`** 會傳回舊版對等端的錯誤：
  「Discover 模式不會回退」 (第 902 行)。它沒有內建逾時，
  因此會一直等待沒有回應的對等端。
- **`Auto { preferred_versions, legacy_version }`** 會在收到舊版回覆後 `initialize` 執行
  。若失敗，會連同兩個 `LegacyFallbackFailed` 錯誤
  一併傳回 (第 924–937 行)。如果對等端在
  10 秒 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`內沒有回覆，也會回退)，然後忽略
  遲來的 Discover 回覆 (第 939–951 行)。回退時 `initialize` 會使用
  `legacy_version` （若為 `Some`，否則使用 `ClientConfig` 版本）
  (第 926–928 和 941–943 行).

此 `ClientConfig` 版本預設為 `ProtocolVersion::LATEST`，也就是
2026-07-28 (`model.rs`，第 156–159 和 176 行)。該版本沒有
交握，因此未指定版本的 `Auto` 回退會傳送 `initialize` 及
`"protocolVersion": "2026-07-28"`。使用
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`固定版本，第 201 行)。無法透過
`serve_with_lifecycle` (第 862 行).

### 測試選擇結果

我們使用本課程凍結的對等端，測試每種模式，並採用 `lifecycle`
中的範例
[Rust 無狀態核心解決方案](../../17-stateless-core/solution/rust/README.md).
前五列使用 `legacy_peer.py --discover-error <reply>`。HTTP
列使用 `http_peer.py --discover-status <status>`日期代表
所回報的版本；其他結果則是啟動 `peer_info().protocol_version` 錯誤。
使用有固定版本和未固定版本的設定，結果相同。 `Auto` 對等端回覆
`legacy_version`.

| 20 秒內沒有結果 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 10 秒後為 2025-11-25 | HTTP 400，空白本文 |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust 17 伺服器 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| 固定版本只影響線路傳輸，不影響此表格。在回退時，未固定版本的 | `-32022` | 2026-07-28 | 2026-07-28 |

會傳送 `Auto`
及 `initialize` ，而固定版本的 `"protocolVersion": "2026-07-28"`會傳送 2025-11-25。 `Auto`
這對你的用戶端代表：

遇到任何看似舊版的錯誤時都會降級，包括

- `Auto` 和 `-32602` ，以及對等端回應緩慢的情況。啟動後，請檢查
  `-32000`並記錄降級情況，或拒絕降級。
  `peer_info().protocol_version` 遇到 HTTP 401 或 403 時不會降級，因此驗證前端無法迫使它
- `Auto` 使用舊版交握。
  永不降級，但對沒有回應的對等端不會逾時。
- `Discover` 請在
  外層包裝 `serve_with_lifecycle` 於 `tokio::time::timeout`.
- 未固定版本的 `Initialize` 用戶端無法連線至僅支援 2026-07-28 的伺服器。

## 現有的 Rust HTTP 用戶端使用 Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
課程 06 中的 `serve_with_lifecycle` 呼叫會使用
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
透過 `StreamableHttpClientTransport` (第 20–27 行)。它會從
輸出選取的版本 `peer_info()` (第 32 和 40 行)。它的
`with_protocol_version(V_2026_07_28)` 呼叫 (第 14–18 行) 不會影響
Discover 的選擇。

由於沒有回退機制，它在遇到任何舊版對等端時都會失敗。遇到
`http_peer.py`時，空白的 400 回應會令它以 `-32600` 結束， `AuthRequired` 401 會令它以
結束，而 403 則會令它以相應錯誤結束。它的冒煙測試會檢查 `InsufficientScope` 要求是否為
，然後 `server/discover`, `tools/list`，並帶有 `tools/call`，且每個要求都使用各自的
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`，不含 `_meta`具備 MRTR 意識的回應類型
`Mcp-Session-Id`.

## 伺服器

- **會傳回.** `ServerHandler::call_tool` ，而不是 `CallToolResponse`，第 639 行
  `CallToolResult` (`handler/server.rs`以及). `get_prompt` 會傳回
  `read_resource` 和 `GetPromptResponse` ，第 511 和 553 行 `ReadResourceResponse`
  (是). `CallToolResponse` ，或 `Complete`, `InputRequired`，第 105–113 行
  `Task` (`model/mrtr.rs`，並以)轉換 `CallToolResult` ，第 115 行
  `.into()` (。rmcp 只會向 2026-07-28 對等端傳送)，第 86–113 行 `input_required` 用戶端
  (`handler/server.rs`會透過你的).
- **進行回應，最多.** `RunningService::call_tool` 輪 `input_required` ，然後
  傳回最終的 `ClientHandler`，第 2417 行； `DEFAULT_MRTR_MAX_ROUNDS` (10)，第 53 行
  只會傳送一輪，並會將 `CallToolResult` (`service/client.rs`MRTR 或工作回覆視為非預期回覆
  `model/mrtr.rs`第 1832 行). `Peer::call_tool` 。若要檢視原始回覆，請使用
  第 1583 行 (課程 17 的伺服器只會傳回)結果，不會測試
  `call_tool_once` (或).

將狀態存放在每個要求的處理常式之外 `Complete` rmcp-v3.0.0 版本說明指出：「RMCP 會為每個要求建立新的處理常式，因此持久狀態必須存放在處理常式之外。」
`InputRequired` 文件亦補充，無論舊版工作階段設定為何，2026-07-28 要求「一律以無狀態方式 `Task`.

## 處理」，第 227–230 行

課程 17 的伺服器會將購物籃保存在
，然後在服務工廠中複製該項目，並放入每個處理常式
`StreamableHttpServerConfig` 之中
。每個控制代碼都綁定建立它的呼叫端，因此即使用戶端在不同複本之間切換，仍可保留購物籃；其他呼叫端亦無法使用該購物籃。
(`transport/streamable_http_server/tower.rs`級別與擴充功能).

Rust 在 `Store` (SDK 清單中屬於 Tier 1。
`Arc<Mutex<HashMap>>`) SDK 級別頁面
(`replica_app` 指出，Tier 1 SDK「實作所有非實驗性功能」，而「
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Tasks 和 MCP Apps 等協定擴充功能
並非任何級別的必要要求」。rmcp 3.12.1 提供此擴充功能的類型，但本課程不會測試。請勿根據本指南聲稱 Rust 支援擴充功能。

## 執行舊版對等端練習

Rust [舊版對等端練習](https://modelcontextprotocol.io/docs/sdk).
會使用凍結的 Python 對等端，執行本課程的 [舊版對等端](https://modelcontextprotocol.io/community/sdk-tiers)
和新版對等端測試。從
執行 (，預期四個二進位檔中共有 13 項測試通過。) 測試確認了測試選擇結果表，並補充：
只會傳送 `io.modelcontextprotocol/tasks`
，然後傳回舊版對等端的錯誤，因此絕不會在無提示下降級。
降級功能並非靜默執行。

## 執行舊版對等端練習

請參閱 [Rust 舊版對等端練習](../solution/rust/README.md) 會使用本課程的
舊版對等端/和新版對等端測試，並以凍結的 Python 對等端進行測試。從
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`執行
`cargo test --locked` ，預期四個二進位檔中共有 13 項測試通過。

測試確認了測試選擇結果表，並補充：

- **`Discover`** 只會傳送
  `server/discover`，然後傳回舊版對等端的錯誤，因此絕不會在無提示下降級。
- **`Auto`** 會傳送 `initialize` 並選取 2025-11-25 作為 `-32601`,
  `-32602`, `-32000`，一個空的 HTTP 400 回應，以及 10 秒的沉默。它亦
  會改用 `-32010` 從探測取得的結果。對於嚴格的現代對等端，這
  最終會以 `LegacyFallbackFailed` 並同時出現兩個錯誤。
- 在 `Auto` 回退後， `initialize` 沒有逾時設定，因此請將啟動程序包在
  `tokio::time::timeout` 中，兩種模式皆如此。
- rmcp 不會驗證 `structuredContent` 是否符合 `outputSchema` ；在
  端上，練習中的 `try_tool` 則會

## 執行一致性檢查

使用 Rust 1.100.1 和 Python 3.13.17，並搭配 `mcp==2.3.0`。從
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

預期：

- **Cargo:** `4 passed` (單元測試) 和 `2 passed` (`tests/wire.rs`).
- **通訊協定測試:** `Ran 5 tests` 和 `OK`.
- **逐字稿測試:** `Ran 1 test` 和 `OK`。測試會重播共用線上通訊記錄中的全部九個步驟
  。

若要重現選擇表中的某一列，請執行 `lifecycle` 範例，並使用
模式 (`initialize`, `discover`, `auto`，或 `auto-pinned`) 以及一個對等端：

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

預期 `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`。使用
`discover`，預期 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ，並以結束代碼 1 結束。所需時間或會有所不同。

如要使用 HTTP 對等端，請在 `http_peer.py` 一個終端機中啟動。它會輸出
`Serving http://127.0.0.1:<port>/mcp`。在第二個終端機中，傳入該 URL：

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

要執行 lesson 06 客戶端的冒煙測試，請在
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

預期 `1 passed` 來自 `tests/smoke.rs`.

這些檢查涵蓋服務探索、每個請求的封套與版本錯誤，
使用固定工具順序的快取提示、在兩個
副本之間繫結至呼叫者的控制代碼，以及針對凍結對等端的生命週期選擇。它們不涵蓋
MRTR `input_required` 輪次 `subscriptions/listen`、資源或任何
擴充功能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
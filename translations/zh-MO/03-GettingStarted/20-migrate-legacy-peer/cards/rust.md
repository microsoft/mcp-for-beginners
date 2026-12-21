# Rust 遷移指南

> 本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南，透過官方 SDK，將 Rust MCP 對等端從 2025-11-25 修訂版遷移至
2026-07-28， `rmcp` 3.12.1。內容涵蓋客戶端如何
選擇修訂版、識別 MRTR 的回應類型，以及伺服器狀態
的存放位置。本課程沒有擴充功能練習。

來源連結指向
[`rmcp-v3.12.1` 標籤](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
路徑相對於 `crates/rmcp/src`.

## 選擇進入點

- **客戶端.** `ServiceExt::serve` 仍會執行舊版 `initialize`
  握手 (`service/client.rs`，第 746 行)。若要使用 2026-07-28，請呼叫
  `ClientServiceExt::serve_with_lifecycle` (第 768 行) ，並使用
  `ClientLifecycleMode` (第 749–762 行)。
  [rmcp-v3.0.0 版本資訊](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  指出，客戶端「透過 `serve_with_lifecycle` 及
  `ClientLifecycleMode::Discover` 或加入此生命週期」 `Auto`".
- **伺服器端.** 請從
  `ServerHandler::supported_protocol_versions`傳回你支援的版本。如果清單中沒有版本
  ，rmcp 會在握手時拒絕 `initialize` ，並傳回 `-32022`
  (`service/server.rs`, `negotiate_protocol_version`第 478–505 行)。透過
  HTTP，請使用 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (由 `with_stateful_mode` 重新命名的項目
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover 和 Auto 如何選擇修訂版

兩種模式都會先傳送 `server/discover` ，透過 `discover_startup`
(`service/client.rs`第 1070–1190 行):

- 要求中的 `_meta` 會依次指定 `preferred_versions` 中的每個項目。
  中的版本 `ClientConfig::with_protocol_version` 在此不會使用。
- 在 `DiscoverResult`情況下，rmcp 會選取伺服器
  所列出的第一個偏好版本 (`select_protocol_version`，第 326 行)。如果沒有相符項目，便會
  傳回 `NoCompatibleProtocolVersion` (第 1126 行)。空的
  `preferred_versions` 會傳回 `NoPreferredProtocolVersion` (第 1083 行).
- 在 `-32022`情況下，rmcp 會重試錯誤中
  `data.supported` 所列出的下一個偏好版本，或傳回 `NoCompatibleProtocolVersion`
  (第 1169 行).
- 若成功回應不是 `DiscoverResult`，例如 `{}`，便會傳回
  `ExpectedInitResult` (第 1143 行)。兩種模式都不會回退。
- 任何其他具關聯性的 JSON-RPC 錯誤，都會將對等端標記為舊版 (，第 1187 行),
  但 `-32021` 及 `-32020`除外，這兩者屬於新版拒絕回應
  (`is_modern_rejection_code`，第 973 行)。傳輸錯誤會直接傳回，不會
  視為舊版。
- 使用 Streamable HTTP 時，對 `server/discover` 的 4xx 回應會轉為具關聯性的
  JSON-RPC 錯誤。rmcp 會保留伺服器本身的錯誤；若回應本文為空或純文字，則會合成 `-32600`
  。401 和 403 仍屬傳輸錯誤
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  ，第 412–454 行).

兩種模式的差異只在於接下來的處理方式 (`service/client.rs`,
，第 886–964 行):

- **`Initialize`** 不會傳送 `server/discover`。它會以 `initialize`
  執行握手，並使用 `ClientConfig` 版本。
- **`Discover { preferred_versions }`** 會傳回舊版對等端的錯誤：
  「Discover 模式不會回退」 (，第 902 行)。它沒有內置逾時機制，
  因此會繼續等待沒有回應的對等端。
- **`Auto { preferred_versions, legacy_version }`** 會在收到 `initialize` 舊版回應後執行
  。若失敗，便會連同兩個 `LegacyFallbackFailed` 錯誤一併
  傳回 (第 924–937 行)。若對等端在
  10 秒 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`內沒有回應，它也會回退；第 764 行)，之後忽略
  遲到的 Discover 回應 (第 939–951 行)。回退時 `initialize` 會使用
  `legacy_version` ，如果是 `Some`，則使用 `ClientConfig` 版本
  (第 926–928 行及第 941–943 行).

此處的 `ClientConfig` 版本預設為 `ProtocolVersion::LATEST`，即
2026-07-28 (`model.rs`，第 156–159 行及第 176 行)。該修訂版沒有
握手，因此未固定版本的 `Auto` 回退會傳送 `initialize` 及
`"protocolVersion": "2026-07-28"`。使用
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`固定版本；第 201 行)。無法透過
`serve_with_lifecycle` (第 862 行).

### 設定 10 秒逾時

實測版本選擇 `lifecycle`
我們使用本課程凍結的對等端，配合
[Rust 無狀態核心解答](../../17-stateless-core/solution/rust/README.md).
中的範例，測試了每種模式。前五列使用 `legacy_peer.py --discover-error <reply>`。HTTP
列使用 `http_peer.py --discover-status <status>`。日期表示
所回報的修訂版；其他值表示啟動 `peer_info().protocol_version` 錯誤。
固定版本與否，結果都相同 `Auto` 。
`legacy_version`.

| 對等端回應 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 秒後沒有結果 | 10 秒後為 2025-11-25 |
| HTTP 400，空白本文 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 伺服器 | `-32022` | 2026-07-28 | 2026-07-28 |

固定版本只會影響線路上的內容，不影響此表格。回退時，未固定版本會 `Auto`
傳送 `initialize` 及 `"protocolVersion": "2026-07-28"`；固定版本則 `Auto`
傳送 2025-11-25。

對你的客戶端而言，這代表：

- `Auto` 遇到任何看似舊版的錯誤都會降級，包括 `-32602` 及
  `-32000`，也包括對等端回應緩慢的情況。啟動後，請檢查
  `peer_info().protocol_version` ，並記錄降級情況或拒絕降級。
- `Auto` 遇到 HTTP 401 或 403 時不會降級，因此驗證前端無法迫使它
  改用舊版握手。
- `Discover` 永不降級，但對沒有回應的對等端不會逾時。
  請將 `serve_with_lifecycle` 包裝在 `tokio::time::timeout`.
- 中。 `Initialize` 客戶端無法連線至只支援 2026-07-28 的伺服器。

## 現有的 Rust HTTP 客戶端使用 Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
。課程 06 中的程式會呼叫 `serve_with_lifecycle` 及
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
，透過 `StreamableHttpClientTransport` (第 20–27 行)。它會列印所選的
修訂版，取自 `peer_info()` (第 32 行及第 40 行)。它的
`with_protocol_version(V_2026_07_28)` 呼叫 (第 14–18 行) 不會影響
Discover 的選擇。

由於沒有回退機制，它在所有舊版對等端上都會失敗。對於
`http_peer.py`，若收到空白的 400 回應，它會以 `-32600` 結束；若收到 `AuthRequired` 401，則以
結束；若收到 403，則以 `InsufficientScope` 結束。其冒煙測試會檢查
要求是否為 `server/discover`, `tools/list`，接著是否為 `tools/call`，並使用
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`，每個要求各自使用 `_meta`，且沒有
`Mcp-Session-Id`.

## 識別 MRTR 的回應類型

- **伺服器端.** `ServerHandler::call_tool` 會傳回 `CallToolResponse`，而非
  `CallToolResult` (`handler/server.rs`，第 639 行). `get_prompt` 及
  `read_resource` 會傳回 `GetPromptResponse` 及 `ReadResourceResponse`
  (第 511 行及第 553 行). `CallToolResponse` 屬於 `Complete`, `InputRequired`，或
  `Task` (`model/mrtr.rs`，第 105–113 行)，並會以 `CallToolResult` 轉換
  `.into()` (第 115 行)。rmcp 只會向 2026-07-28 對等端傳送 `input_required` ，第 86–113 行
  (`handler/server.rs`。).
- **客戶端.** `RunningService::call_tool` 會回應 `input_required` 輪
  ，最多經過你的 `ClientHandler`，上限為 `DEFAULT_MRTR_MAX_ROUNDS` (10)，然後
  傳回最後一個 `CallToolResult` (`service/client.rs`，第 2417 行；
  `model/mrtr.rs`，第 53 行). `Peer::call_tool` 只會傳送一輪，並將
  MRTR 或 task 回應視為非預期回應 (，第 1832 行)。若要檢視原始回應，請使用
  `call_tool_once` (第 1583 行).

課程 17 的伺服器只會傳回 `Complete` 結果，不會測試
`InputRequired` 或 `Task`.

## 將狀態存放在每次要求處理器之外

rmcp-v3.0.0 版本資訊指出：「RMCP 會為每個要求建立全新的處理器，
因此持續狀態必須存放在處理器之外。」文件
`StreamableHttpServerConfig` 還補充說明，無論舊版工作階段設定為何，2026-07-28 的要求「一律以
無狀態方式處理」
(`transport/streamable_http_server/tower.rs`，第 227–230 行).

課程 17 的伺服器會將購物籃存放在 `Store` (中，並以
`Arc<Mutex<HashMap>>`) 在服務工廠中複製該物件，放入每個處理器
(`replica_app` 內。
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

每個控制代碼都綁定建立它的呼叫者，因此，客戶端即使在不同複本之間切換，仍能保留其購物籃；其他呼叫者也無法使用它。
其他呼叫者也無法使用它。

## 支援級別與擴充功能

Rust 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk).
中屬於 Tier 1。 [SDK 支援級別頁面](https://modelcontextprotocol.io/community/sdk-tiers)
指出，Tier 1 SDK「實作所有非實驗性功能」，而
「通訊協定擴充功能， (例如 Tasks 和 MCP Apps，) 並非任何支援級別的必要條件」。rmcp 3.12.1 提供了
擴充功能的類型，但本課程不會測試它們。請勿根據本指南宣稱 Rust 支援擴充功能。 `io.modelcontextprotocol/tasks`
請勿根據本指南宣稱 Rust 支援擴充功能。
請勿根據本指南宣稱 Rust 支援擴充功能。

## 執行舊版對等端練習

此 [Rust 舊版對等端練習](../solution/rust/README.md) 會使用凍結的 Python 對等端，執行本課程的
舊版對等端/及新版對等端測試。請從
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`執行
`cargo test --locked` ，預期四個二進位檔中共有 13 個測試通過。

測試會確認實測版本選擇表，並額外驗證：

- **`Discover`** 傳送的內容僅有
  `server/discover`，之後便會傳回舊版對等端的錯誤，因此絕不會在未提示的情況下降級。
- **`Auto`** 會發送 `initialize` 並選取 2025-11-25 作為 `-32601`,
  `-32602`, `-32000`、空的 HTTP 400 回應，以及 10 秒的沉默。它亦
  會回退至 `-32010` （來自探測）。面對嚴格的現代對等端，該
  最終以 `LegacyFallbackFailed` 結束，並同時出現兩項錯誤。
- 在 `Auto` 回退之後， `initialize` 沒有逾時設定，因此請將啟動程序包在
  `tokio::time::timeout` 兩種模式下。
- rmcp 不會驗證 `structuredContent` 是否符合 `outputSchema` 在
  用戶端上，因此本練習的 `try_tool` 則會。

## 執行一致性檢查

使用 Rust 1.100.1 和 Python 3.13.17，並配合 `mcp==2.3.0`。從
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

預期：

- **Cargo:** `4 passed` (單元測試) 及 `2 passed` (`tests/wire.rs`).
- **協定測試:** `Ran 5 tests` 及 `OK`.
- **逐字稿測試:** `Ran 1 test` 及 `OK`。測試會重播全部九個步驟
  ，這些步驟來自共用線路逐字稿

若要重現選擇表中的一列，請執行 `lifecycle` 範例，並使用一個
模式 (`initialize`, `discover`, `auto`，或使用 `auto-pinned`) 並指定一個對等端：

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

預期 `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`。使用
`discover`，預期 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` 並以結束代碼 1 結束。所需時間會有所不同。

若要使用 HTTP 對等端，請在 `http_peer.py` 一個終端機中啟動。它會顯示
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

這些檢查涵蓋探索、每個請求的封套和版本錯誤、
帶有固定工具次序的快取提示、在兩個複本之間繫結至呼叫者的處理代號，
以及針對凍結對等端的生命週期選取。它們不涵蓋
MRTR `input_required` 輪次、 `subscriptions/listen`、資源或任何
擴充功能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
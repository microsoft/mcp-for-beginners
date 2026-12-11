# Rust 遷移速查卡

> 本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本速查卡，透過官方 SDK，將 Rust MCP 對等端由 2025-11-25 修訂版遷移至
2026-07-28， `rmcp` 3.12.1。內容涵蓋用戶端如何
選擇修訂版本、具 MRTR 感知能力的回應類型，以及伺服器狀態
所在位置。本課程沒有擴充練習。

來源連結指向
[`rmcp-v3.12.1` 標籤](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
路徑相對於 `crates/rmcp/src`.

## 選擇進入點

- **用戶端.** `ServiceExt::serve` 仍會執行舊版 `initialize`
  交握 (`service/client.rs`，第 746 行)。如要使用 2026-07-28，請呼叫
  `ClientServiceExt::serve_with_lifecycle` (第 768 行) 並使用
  `ClientLifecycleMode` (第 749–762 行)。
  [rmcp-v3.0.0 版本說明](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  指出，用戶端可「選擇加入此生命週期，方法是使用 `serve_with_lifecycle` 和
  `ClientLifecycleMode::Discover` 或 `Auto`".
- **伺服器.** 請從
  `ServerHandler::supported_protocol_versions`傳回支援的版本。如果清單中沒有版本
  可與交握搭配，rmcp 會拒絕 `initialize` ，並傳回 `-32022`
  (`service/server.rs`, `negotiate_protocol_version`第 478–505 行)。使用
  HTTP 時，請使用 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (由 `with_stateful_mode` 重新命名而來的項目
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover 和 Auto 如何選擇修訂版本

兩種模式都會先傳送 `server/discover` ，透過 `discover_startup`
(`service/client.rs`第 1070–1190 行):

- 請求的 `_meta` 會依次為 `preferred_versions` 中的每個項目命名。
  中的版本 `ClientConfig::with_protocol_version` 在此處不會使用。
- 對於 `DiscoverResult`，rmcp 會選取伺服器
  列出的首個偏好版本 (`select_protocol_version`第 326 行)。如果沒有相符項目，則會
  傳回 `NoCompatibleProtocolVersion` (第 1126 行)空的
  `preferred_versions` 會傳回 `NoPreferredProtocolVersion` (第 1083 行).
- 對於 `-32022`，rmcp 會重試錯誤的
  `data.supported` 清單中下一個偏好版本，或傳回 `NoCompatibleProtocolVersion`
  (第 1169 行).
- 如果成功回應不是 `DiscoverResult`，例如 `{}`，則會傳回
  `ExpectedInitResult` (第 1143 行)。兩種模式都不會回退。
- 任何其他相關聯的 JSON-RPC 錯誤都會將對等端標記為舊版 (第 1187 行),
  但 `-32021` 和 `-32020`除外，它們屬於新式拒絕
  (`is_modern_rejection_code`第 973 行)。傳輸錯誤會直接傳回，不會
  視為舊版。
- 使用 Streamable HTTP 時，對 `server/discover` 的 4xx 回應會轉換成相關聯的
  JSON-RPC 錯誤。rmcp 會保留伺服器本身的錯誤，或在本文為空或純文字時合成 `-32600`
  。401 和 403 仍屬於傳輸錯誤
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  第 412–454 行).

兩種模式的差異只在於接下來的處理方式 (`service/client.rs`,
第 886–964 行):

- **`Initialize`** 不會傳送 `server/discover`。它會使用 `initialize`
  版本執行 `ClientConfig` 交握。
- **`Discover { preferred_versions }`** 會傳回舊版對等端的錯誤：
  「Discover 模式不會回退」 (第 902 行)。它沒有內建逾時，
  因此會一直等待沒有回應的對等端。
- **`Auto { preferred_versions, legacy_version }`** 會在收到 `initialize` 舊版回覆後執行
  。如果執行失敗，會連同兩個 `LegacyFallbackFailed` 錯誤一起
  傳回 (第 924–937 行)。如果對等端在
  10 秒 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`第 764 行)內沒有回覆，它也會回退，並忽略
  較遲收到的 Discover 回覆 (第 939–951 行)。回退 `initialize` 會使用
  `legacy_version` （若為 `Some`則使用該版本），否則使用 `ClientConfig` 版本
  (第 926–928 和 941–943 行).

預設 `ClientConfig` 版本為 `ProtocolVersion::LATEST`，即
2026-07-28 (`model.rs`，第 156–159 和 176 行)。該修訂版沒有
交握，因此未固定版本的 `Auto` 回退會傳送 `initialize` 及
`"protocolVersion": "2026-07-28"`。可透過
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`第 201 行)固定版本。此 10 秒逾時不能透過
`serve_with_lifecycle` (第 862 行).

### 量度選擇結果

我們使用課程中凍結的對等端，測試每種模式並配合 `lifecycle`
範例，該範例位於
[Rust 無狀態核心解決方案](../../17-stateless-core/solution/rust/README.md).
。首五列使用 `legacy_peer.py --discover-error <reply>`。HTTP
列使用 `http_peer.py --discover-status <status>`。日期代表
所回報的修訂版本；其他內容則是啟動 `peer_info().protocol_version` 錯誤。
在固定版本和未固定版本的情況下，結果都相同 `Auto` 對等端回覆
`legacy_version`.

| 20 秒後仍無結果 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 10 秒後為 2025-11-25 | HTTP 400，本文為空 |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust 17 伺服器 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| 固定版本會影響網路傳輸，但不影響此表格。回退時，未固定版本的 | `-32022` | 2026-07-28 | 2026-07-28 |

會傳送 `Auto`
及 `initialize` ；固定版本的 `"protocolVersion": "2026-07-28"`則會傳送 2025-11-25。 `Auto`
這對用戶端的意義：

遇到任何看似舊版的錯誤時都會降級，包括

- `Auto` 和 `-32602` ，以及對等端回應緩慢的情況。啟動後，請檢查
  `-32000`並記錄或拒絕降級。
  `peer_info().protocol_version` 遇到 HTTP 401 或 403 時不會降級，因此驗證前端無法迫使它
- `Auto` 使用舊版交握。
  絕不會降級，但對沒有回應的對等端不會逾時。
- `Discover` 請將
  包裝在 `serve_with_lifecycle` 中 `tokio::time::timeout`.
- 無法連接只支援 2026-07-28 的伺服器。 `Initialize` 現有的 Rust HTTP 用戶端使用 Discover

## 課程 06 中的

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
呼叫 `serve_with_lifecycle` 並使用
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
，位於 `StreamableHttpClientTransport` (第 20–27 行)。它會輸出所選的
修訂版本，取自 `peer_info()` (第 32 和 40 行)。它的
`with_protocol_version(V_2026_07_28)` 呼叫 (第 14–18 行) 不會影響
Discover 選擇結果。

由於它沒有回退，因此無法與任何舊版對等端配合。對於
`http_peer.py`，遇到本文為空的 400 回應時，它會以 `-32600` 結束；遇到 `AuthRequired` 401 時會以
結束，遇到 403 時則會以 `InsufficientScope` 結束。其冒煙測試會檢查
請求是否為 `server/discover`, `tools/list`，接著是否為 `tools/call`，並確認
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`是每個請求各自處理，而且沒有 `_meta`具 MRTR 感知能力的回應類型
`Mcp-Session-Id`.

## 伺服器

- **會傳回.** `ServerHandler::call_tool` ，而非 `CallToolResponse`，第 639 行
  `CallToolResult` (`handler/server.rs`和). `get_prompt` 會傳回
  `read_resource` 及 `GetPromptResponse` ，第 511 和 553 行 `ReadResourceResponse`
  (為). `CallToolResponse` ，或 `Complete`, `InputRequired`，第 105–113 行
  `Task` (`model/mrtr.rs`。rmcp 會將其轉換成)，並透過 `CallToolResult` 轉換
  `.into()` (第 115 行)。rmcp 只會向 2026-07-28 對等端傳送 `input_required` ，第 86–113 行
  (`handler/server.rs`用戶端).
- **會經過你的.** `RunningService::call_tool` 回應 `input_required` 輪，最多
  輪，並傳回最終的 `ClientHandler`，第 2417 行； `DEFAULT_MRTR_MAX_ROUNDS` (10)第 53 行
  會傳送一輪，並將 `CallToolResult` (`service/client.rs`MRTR 或 task 回覆視為非預期內容
  `model/mrtr.rs`第 1832 行). `Peer::call_tool` 。如要檢視原始回覆，請使用
  第 1583 行 (課程 17 的伺服器只會傳回)結果，不會測試
  `call_tool_once` (或).

請將狀態存放在每個請求的處理常式之外 `Complete` rmcp-v3.0.0 版本說明指出：「RMCP 會為每個
`InputRequired` 請求建立新的處理常式，因此持久狀態必須存放在處理常式之外。」 `Task`.

## 文件另補充，無論舊版工作階段設定為何，2026-07-28 的請求「一律以無狀態方式

處理」，第 227–230 行
課程 17 的伺服器會將購物籃存放在
`StreamableHttpServerConfig` 中，並在服務工廠中複製該項目至每個處理常式
，位置在
(`transport/streamable_http_server/tower.rs`每個控制代碼都會綁定建立它的呼叫者，因此用戶端在副本之間切換時，購物籃仍會保留，而其他呼叫者則無法使用。).

層級與擴充功能 `Store` (Rust 在
`Arc<Mutex<HashMap>>`) SDK 清單
(`replica_app` 中屬於 Tier 1。
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

SDK 層級頁面
指出，Tier 1 SDK「會實作所有非實驗性功能」，並且

## 「協定擴充功能

（例如 Tasks 和 MCP Apps） [並非任何](https://modelcontextprotocol.io/docs/sdk).
層級的必要要求」。rmcp 3.12.1 有此 [擴充功能的類型，但本課程不會測試它們。請勿根據此速查卡宣稱 Rust 支援擴充功能。](https://modelcontextprotocol.io/community/sdk-tiers)
執行舊版對等端練習
舊版對等端練習 (Rust) 會使用凍結的 Python 對等端，執行課程中的
舊版對等端 `io.modelcontextprotocol/tasks`
和新式對等端測試。請在
中執行

## ，預期四個二進位檔中共有 13 項測試通過。

測試會確認量度選擇結果表，並補充： [傳送的內容只有](../solution/rust/README.md) 時，會傳回舊版對等端的錯誤
，因此絕不會在未提示的情況下降級。/（保留）
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`（保留）
`cargo test --locked` （保留）

（保留）

- **`Discover`** （保留）
  `server/discover`（保留）
- **`Auto`** 會傳送 `initialize` 並選取 2025-11-25 作為 `-32601`,
  `-32602`, `-32000`、空白的 HTTP 400，以及 10 秒的沉默。它亦
  會改用 `-32010` （從探測取得）。面對嚴格的現代對端，這
  最終以 `LegacyFallbackFailed` 結束，並同時出現兩個錯誤。
- 在 `Auto` 改用後， `initialize` 沒有逾時設定，因此請將啟動程序包在
  `tokio::time::timeout` 在兩種模式下皆如此。
- rmcp 不會驗證 `structuredContent` 是否符合 `outputSchema` 在
  上進行，因此本練習的 `try_tool` 則會。

## 執行一致性檢查

使用 Rust 1.100.1 及 Python 3.13.17，並配合 `mcp==2.3.0`。從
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
  共用線路逐字稿中的。

若要重現選擇表中的一列，請執行 `lifecycle` 範例，並使用
模式 (`initialize`, `discover`, `auto`，或 `auto-pinned`) 以及一個對端：

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

預期會看到 `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`。使用
`discover`，預期會得到 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` 並以結束代碼 1 結束。所需時間可能有所不同。

對於 HTTP 對端，請在 `http_peer.py` 一個終端機中啟動。它會輸出
`Serving http://127.0.0.1:<port>/mcp`。請在第二個終端機中傳入該 URL：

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

預期會看到 `1 passed` 來自 `tests/smoke.rs`.

這些檢查涵蓋服務探索、每個請求的封套及版本錯誤、
採用固定工具順序的快取提示、繫結至呼叫方並跨越兩個
複本的控制代碼，以及針對凍結對端的生命週期選擇。它們不涵蓋
MRTR `input_required` 輪次、 `subscriptions/listen`、資源或任何
擴充功能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Rust 中的舊版 peer 練習

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個 Cargo 專案會執行本課程的舊版 peer/與
官方 Rust SDK， `rmcp` 3.12.1。測試會啟動凍結的 Python peer，並在
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)中連線，並記錄
每則 JSON-RPC 訊息。測試會證明使用了哪個版本、在靜默
降級時失敗，並會區分不支援的功能與失敗的功能。
請先閱讀 [課程](../../README.md) 和
[Rust 遷移指南](../../cards/rust.md) 。

## 先決條件

- Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。crate 固定使用
  `rmcp = "=3.12.1"`，而且 `Cargo.lock` 已提交至版本控制，因此一律要傳入
  `--locked`.
- Python 3.13，位於 `PATH` 作為 `python`。peer 只使用標準程式庫，
  因此毋須安裝任何項目。如要使用其他直譯器，請將 `PYTHON`
  環境變數設為其路徑。

HTTP 測試使用 rmcp 的 reqwest 傳輸，不使用 TLS，因此建置不
需要 C 編譯器。使用 Windows GNU 工具鏈時，請參閱第 17 課的
[Windows GNU 工具鏈備註](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
。

## 執行測試

在此資料夾中執行：

```powershell
cargo test --locked
```

預期會有四行結果，每個測試二進位檔各一行：

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` 大約需時 13 秒，因為 `Auto` 會等待 10 秒
以等候靜默的 peer 才會回退。每次啟動都設有時限，
因此 peer 出現故障時會令測試失敗，而不是一直卡住。

## 專案內容

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) 包含輔助工具。這些工具仿照
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` 會包裝任何 rmcp client 傳輸，並將每則訊息寫入
    `Trace`，格式與 Python 記錄 `{"dir", "message"}` 相同。
  - `connect` 會呼叫 `serve_with_lifecycle` 內的 `tokio::time::timeout`.
  - `refuse_downgrade` 除非 rmcp 選取 2026-07-28，否則便會失敗。
  - `prove_revision` 和 `require_modern` 只根據記錄判斷使用了哪個
    版本。
  - `try_tool` 和 `try_resources` 會回傳 `ok`, `unsupported`，或 `failed`.
  - `check_output` 會檢查 `structuredContent` 是否符合工具的
    `outputSchema`。它涵蓋 `type`, `properties`, `required`，以及 `items`,
    足以應付本課程中的工具。正式環境請使用完整的 JSON Schema 驗證器
    。
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) 涵蓋如何 `Discover` 和 `Auto`
  選取版本。
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) 涵蓋 Streamable HTTP 回覆。
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) 涵蓋不支援和失敗的
  結果及輸出結構描述。

使用的 peer 如下：

| Peer | 行為 |
| --- | --- |
| `auth_error_peer.py` 以 `WEATHER_TOKEN=let-me-in` | 嚴格的 2026-07-28 伺服器。若沒有 `initialize` ，便會拒絕 `-32022`。如果沒有該 token， `get_forecast` 會回傳 `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 凍結的 2025-11-25 伺服器，只有 `tools` 能力。 `<reply>` 會決定其回覆方式 `server/discover`. |
| `broken_peer.py --mode silent` | 讀取請求但從不回覆。 |
| `http_peer.py --discover-status <status>` | 凍結的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 回覆 `<status>`. |

## 各項測試的證明內容

| 測試 | 證明內容 | 規格規則 |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 會選取 2026-07-28。線路上的內容 `server/discover`, `tools/list`, `tools/call`，沒有 `initialize`. `get_forecast` 會回傳 `structuredContent` 符合其 `outputSchema`的內容，而 `require_modern` 會接受該記錄。 | 支援兩個時代的 client "<strong>應該</strong> 先以 `server/discover` 進行探測，然後才傳送任何其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | 對 `-32601`, `-32602`，並且 `-32000`, `Discover` 在只傳送 `server/discover`. `Auto` 後，會傳回 peer 的錯誤。 `initialize` 會以 2025-11-25 探測並選取 2025-11-25，而 `refuse_downgrade` 會捕捉該情況。若 `{}` 結果會以 `ExpectedInitResult`停止兩種模式。對現代 peer 而言， `Auto` 亦會選取 2026-07-28。 | 「回退 <strong>不得</strong> 取決於某個特定錯誤代碼」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。只支援現代版本的 client 遇上舊版伺服器時會失敗：「在 stdio 上，client <strong>應該</strong> 先傳送 `server/discover` 以確定地失敗；然後 client 會向使用者顯示可採取行動的錯誤」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | 若沒有 `legacy_version`，回退時 `initialize` 會要求 2026-07-28，即 `ClientConfig` 版本。舊版 peer 仍會回覆 2025-11-25。 | SDK 行為。請參閱 [指南](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | 記錄防護檢查會拒絕 2025-11-25 記錄，即使工具呼叫成功亦然。失敗的 `Discover` 會留下未經證明的記錄，防護檢查同樣會拒絕。 | 同一項版本控制規則：顯示可採取行動的錯誤，不要在靜默中繼續執行。 |
| `silent_peers_are_bounded` | `Auto` 會在靜默 10 秒後回退。 `Discover` 本身不會回傳，因此呼叫端的時限 (此處為 3 秒) 會中止它。回退後， `Auto` 會在 `initialize` 上等待，而它本身沒有時限，因此只有呼叫端的時限才能中止無回應的 peer (此處為 13 秒). | 未能「在合理的逾時時間內回覆」的 peer 屬於舊版 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 對 `server/discover` 上的 401 或 403 會停止兩種模式，並帶有 `WWW-Authenticate` 挑戰，來源為 `auth_challenge()`。兩者都不會傳送 `initialize`. | 401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本控制，因此不能作為時代的證據 (課程政策). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp 會將空白的 400 轉為 `-32600`. `Discover` 會回傳該錯誤； `Auto` 會回退至 2025-11-25。 | 支援兩個時代的 client "<strong>可以</strong> 先嘗試現代請求，以判斷伺服器實作哪個時代。在 `400 Bad Request`上，client <strong>應該</strong> 先檢查回應本文，再決定是否回退」 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 舊版 peer 沒有 `resources` 能力，也沒有 `get_alerts` 工具。兩者都 `unsupported`，而線路上沒有 `resources/list` ，並且只有一個 `tools/call`，供 `get_forecast`. | 雙方 <strong>必須</strong> 「只使用已成功協商的能力」 ([2025-11-25 生命週期](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | 如果沒有該 token， `get_forecast` 會回傳 `-32010`。結果是 `failed`，client 會維持在 2026-07-28，而且兩種模式都不會傳送 `initialize`。 | 只有探測結果能決定所屬時代。呼叫失敗代表未能查明 (課程政策). |
| `a_guarded_discover_fails_both_modes` | 當 peer 拒絕 `server/discover` 時， `-32010`, `Discover` 會回傳 `-32010`. `Auto` 會將其視為舊版，並傳送 `initialize`，然後回傳 `LegacyFallbackFailed` 以及 `-32010` 和嚴格 peer 的 `-32022`. | 任何非已識別的現代錯誤都會「識別出舊版伺服器」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))。課程政策不會在權限錯誤時回退；在 Rust 中，請使用 `Discover` 處理該情況。 |
| `output_that_breaks_the_schema_is_a_failure` | 使用 `--bad-output`時，rmcp 的 `call_tool` 會將錯誤的 `structuredContent` 當作成功。 `try_tool` 會回報 `failed`，在兩個時代都一樣。 | 「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果。Client <strong>應該</strong> 根據此結構描述驗證結構化結果」 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

中的兩個單元測試會 `src/lib.rs` 檢查 `check_output` ，以及
`prove_revision` 會標示缺少 2026-07-28 `_meta` 版本的請求。

## rmcp 的功能與限制

我們在 rmcp 3.12.1 中觀察到以下行為。來源程式碼行位於
[Rust 遷移指南](../../cards/rust.md).

- `Discover` 絕不會回退。它會傳回 peer 的錯誤，而且本身沒有
  逾時機制。
- `Auto` 會在探測時遇上任何 JSON-RPC 錯誤都回退，現代
  錯誤 `-32022`, `-32021`和 `-32020`除外。測試會在 `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)和 `-32010`中展示此行為。它也會在
  靜默 10 秒後回退。此逾時無法設定。
- 在 `Auto` 回退後， `initialize` 請求沒有逾時設定。請在兩種模式中，將
  啟動流程包在 `tokio::time::timeout` 內。
- 非 `DiscoverResult`的成功回覆，例如 `{}`，會以
  停止兩種模式 `ExpectedInitResult`。課程的 stdio 表將該回覆視為舊版，因此
  不會在課程允許回退的情況下 `Auto` 進行回退。
- 透過 HTTP 時，401 或 403 會維持為傳輸錯誤，因此 `Auto` 不會
  降級。 `auth_challenge()` 會為兩者回傳 `WWW-Authenticate` 值，
  但 `is_authorization_required()` 只適用於 401。 `true` 。
- rmcp 不會在 `structuredContent` 上檢查 `outputSchema` client
  。請自行驗證，就像 `try_tool` 所做的一樣。

## 未經驗證

- **其他平台.** 我們只在 Windows 上使用
  `x86_64-pc-windows-gnu` 工具鏈執行測試。Linux、macOS 和 MSVC 建置均未
  執行。
- **格式檢查與 lint.** `rustfmt` 和 `clippy` 並未安裝在
  驗證工具鏈中，因此 `cargo fmt --check` 和 `cargo clippy` 均未
  執行。
- **未涵蓋的項目.** 測試沒有測試 `-32022` 重試、
  `-32020` 或 `-32021` 探測時的 MRTR `input_required` 輪次，亦沒有測試
  Tasks 擴充功能。本課程中沒有凍結的 peer 會產生這些回覆。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Rust 中的舊版對等端演練

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此 Cargo 專案會執行本課程的舊版對等端/與新版對等端
使用官方 Rust SDK， `rmcp` 3.12.1。測試會啟動凍結版本的 Python 對等端，並
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)使用每種 rmcp 生命週期模式連線，並記錄
每一則 JSON-RPC 訊息。測試會證明執行的是哪個版本、在靜默
降級時失敗，並將不支援的功能與呼叫失敗分別回報。
請先閱讀 [課程](../../README.md) 以及
[Rust 遷移指南卡](../../cards/rust.md) 。

## 先決條件

- Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。此 crate 固定使用
  `rmcp = "=3.12.1"`，且 `Cargo.lock` 已提交至版本控制，因此請務必傳入
  `--locked`.
- Python 3.13，位於 `PATH` 作為 `python`。對等端只使用標準函式庫，
  因此不需要安裝任何東西。若要使用其他直譯器，請將 `PYTHON`
  環境變數設為該直譯器的路徑。

HTTP 測試使用 rmcp 的 reqwest 傳輸，且不使用 TLS，因此建置時不
需要 C 編譯器。若使用 Windows GNU 工具鏈，請參閱第 17 課的
[Windows GNU 工具鏈注意事項](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
。

## 執行測試

在此資料夾中執行：

```powershell
cargo test --locked
```

預期會看到四行結果，每個測試二進位檔各一行：

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` 大約需要 13 秒，因為 `Auto` 會等待 10 秒
等待無回應的對等端後才進行後援。每次啟動都有時間限制，
因此對等端故障時測試會失敗，不會一直卡住。

## 專案內容

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) 包含輔助程式。它們會模仿
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` 會包裝任何 rmcp 用戶端傳輸，並將每則訊息寫入
    `Trace`，格式與 `{"dir", "message"}` Python 追蹤記錄相同。
  - `connect` 會在 `serve_with_lifecycle` 中呼叫 `tokio::time::timeout`.
  - `refuse_downgrade` 除非 rmcp 選用 2026-07-28，否則就會失敗。
  - `prove_revision` 和 `require_modern` 只根據追蹤記錄判斷執行的是哪個
    版本。
  - `try_tool` 與 `try_resources` 會回傳 `ok`, `unsupported`，或 `failed`.
  - `check_output` 會檢查 `structuredContent` 是否符合工具的
    `outputSchema`。涵蓋 `type`, `properties`, `required`，以及 `items`,
    這已足以應付本課程的工具。正式環境請使用完整的 JSON Schema 驗證器
    。
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) 涵蓋如何 `Discover` 以及 `Auto`
  選擇版本。
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) 涵蓋 Streamable HTTP 回覆。
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) 涵蓋不支援與失敗的
  結果及輸出結構描述。

對等端如下：

| 對等端 | 行為 |
| --- | --- |
| `auth_error_peer.py` 搭配 `WEATHER_TOKEN=let-me-in` | 嚴格遵循 2026-07-28 規格的伺服器。它會拒絕 `initialize` 搭配 `-32022`。若沒有權杖， `get_forecast` 會回傳 `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 凍結版本的 2025-11-25 伺服器，僅具備 `tools` 功能。 `<reply>` 設定其回覆方式 `server/discover`. |
| `broken_peer.py --mode silent` | 讀取要求但不回覆。 |
| `http_peer.py --discover-status <status>` | 凍結版本的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 回覆 `<status>`. |

## 各項測試的驗證內容

| 測試 | 驗證內容 | 規格規則 |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 會選用 2026-07-28。線上傳輸內容為 `server/discover`, `tools/list`, `tools/call`，且沒有 `initialize`. `get_forecast` 會回傳 `structuredContent` 符合其 `outputSchema`的內容，且 `require_modern` 接受該追蹤記錄。 | 支援兩種規格時代的用戶端 "<strong>應</strong> 使用 `server/discover` 探測，之後才傳送其他要求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | 對於 `-32601`, `-32602`，且 `-32000`, `Discover` 只傳送 `server/discover`. `Auto` 後，會傳回對等端的錯誤。 `initialize` 會以 2025-11-25 進行探測並選用 2025-11-25，且 `refuse_downgrade` 會捕捉該錯誤。若 `{}` 傳回結果，兩種模式都會停止，並顯示 `ExpectedInitResult`。對於新版對等端， `Auto` 也會選用 2026-07-28。 | 「後援 <strong>不得</strong> 根據某個特定錯誤碼判斷」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。新版限定用戶端連線至舊版伺服器時會失敗：「在 stdio 上，用戶端 <strong>應</strong> 先傳送 `server/discover` ，以確保確定性地失敗；接著用戶端會向使用者顯示可採取行動的錯誤」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | 若沒有 `legacy_version`，後援會 `initialize` 要求 2026-07-28，也就是 `ClientConfig` 版本。舊版對等端仍會回覆 2025-11-25。 | SDK 行為。請參閱 [指南卡](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | 追蹤記錄防護機制會拒絕 2025-11-25 的追蹤記錄，即使工具呼叫成功也一樣。失敗的 `Discover` 會留下未經證明的追蹤記錄，防護機制也會拒絕。 | 同一項版本控制規則：顯示可採取行動的錯誤，不要默默繼續執行。 |
| `silent_peers_are_bounded` | `Auto` 會在靜默 10 秒後進行後援。 `Discover` 本身不會回傳，因此呼叫端的限制 (此處為 3 秒) 會停止它。後援後， `Auto` 會等待 `initialize` ，而本身沒有時間限制，因此只有呼叫端的限制才能停止無回應的對等端 (此處為 13 秒). | 「在合理的逾時時間內沒有回應」的對等端屬於舊版 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 在 `server/discover` 發生 401 或 403 時會停止兩種模式，並帶有 `WWW-Authenticate` 來自 `auth_challenge()`的挑戰。兩者都不會傳送 `initialize`. | 401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本控制，因此不能作為規格時代的證據 (課程政策). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp 會將空白的 400 轉為 `-32600`. `Discover` 會回傳該錯誤； `Auto` 會改用 2025-11-25 進行後援。 | 支援兩種規格時代的用戶端 "<strong>可以</strong> 先嘗試新版要求，以判斷伺服器實作的是哪個規格時代。在 `400 Bad Request`上，用戶端 <strong>應</strong> 先檢查回應本文，再進行後援」 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 舊版對等端沒有 `resources` 功能，也沒有 `get_alerts` 工具。兩者都 `unsupported`，而線上傳輸內容沒有 `resources/list` ，且只有一個 `tools/call`，適用於 `get_forecast`. | 雙方 <strong>必須</strong> 「只能使用已成功協商的功能」 ([2025-11-25 生命週期](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | 若沒有權杖， `get_forecast` 會回傳 `-32010`。結果為 `failed`，用戶端會維持在 2026-07-28，而且兩種模式都不會傳送 `initialize`。 | 只有探測結果能決定規格時代。呼叫失敗不代表已查明情況 (課程政策). |
| `a_guarded_discover_fails_both_modes` | 當對等端拒絕 `server/discover` 時， `-32010`, `Discover` 會回傳 `-32010`. `Auto` 會將其視為舊版，傳送 `initialize`，並回傳 `LegacyFallbackFailed` 以及 `-32010` 和嚴格對等端的 `-32022`. | 任何不屬於可辨識新版錯誤的回應，都「表示伺服器是舊版」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))。本課程的政策不會因權限錯誤而進行後援；在 Rust 中請使用 `Discover` 來處理。 |
| `output_that_breaks_the_schema_is_a_failure` | 使用 `--bad-output`時，rmcp 的 `call_tool` 會將錯誤的 `structuredContent` 視為成功。 `try_tool` 會回報 `failed`，不論是哪個規格時代。 | 「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果。用戶端 <strong>應</strong> 根據此結構描述驗證結構化結果」 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

中的兩項單元測試 `src/lib.rs` 會檢查 `check_output` ，並確認
`prove_revision` 會標示未使用 2026-07-28 `_meta` 版本的要求。

## rmcp 的功能與限制

我們在 rmcp 3.12.1 中觀察到以下行為。原始碼行號列於
[Rust 遷移指南卡](../../cards/rust.md).

- `Discover` 絕不進行後援。它會傳回對等端的錯誤，而且本身沒有
  逾時限制。
- `Auto` 遇到探測要求的任何 JSON-RPC 錯誤時都會進行後援，除了新版的
  錯誤 `-32022`, `-32021`以及 `-32020`。測試在 `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)和 `-32010`中都驗證了此行為。它也會在靜默 10 秒後進行後援。
  此逾時無法設定。
- 後援後， `Auto` 該 `initialize` 要求沒有逾時限制。在兩種模式中，
  都應以 `tokio::time::timeout` 包裝啟動程序。
- 若成功回覆不是 `DiscoverResult`，例如 `{}`，兩種模式都會停止
  並回傳 `ExpectedInitResult`。本課程的 stdio 表格將該回覆視為舊版，因此
  不會在本課程所述可進行後援的情況下進行後援。 `Auto` Over HTTP 遇到 401 或 403 時會維持為傳輸錯誤，因此
- 不會 `Auto` 降級。
  兩者都會回傳 `auth_challenge()` 值， `WWW-Authenticate` 但
  只適用於 401。 `is_authorization_required()` rmcp 不會在用戶端檢查 `true` 是否符合
- 。請自行驗證，如同 `structuredContent` 所做的一樣。 `outputSchema` 尚未驗證
  其他平台 `try_tool` 我們只在 Windows 上使用

## 工具鏈

- **執行測試。Linux、macOS 和 MSVC 建置均未.** 執行。
  `x86_64-pc-windows-gnu` 格式化與 lints
  和
- **未安裝於.** `rustfmt` 驗證工具鏈中，因此 `clippy` 和
  均未 `cargo fmt --check` 執行。 `cargo clippy` 未涵蓋
  測試未涵蓋
- **重試、.** 或 `-32022` 探測時的
  `-32020` MRTR `-32021` 輪次，或 `input_required` Tasks 擴充功能。
  本課程中沒有凍結版本的對等端會產生這些回覆。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
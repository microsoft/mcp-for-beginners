# Rust 中的舊版對等端測試

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個 Cargo 專案會執行本課程的舊版對等端/與新版對等端的測試，並使用
官方 Rust SDK， `rmcp` 3.12.1。測試會啟動凍結版本的 Python 對等端，使用
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)，以每種 rmcp 生命週期模式連線，並記錄
每一則 JSON-RPC 訊息。測試會證明執行的是哪個規格版本、在無聲
降級時失敗，並以不同方式回報不支援的功能與失敗的功能。
請先閱讀 [課程](../../README.md) 和
[Rust 遷移指南卡](../../cards/rust.md) 。

## 先決條件

- Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。此 crate 固定使用
  `rmcp = "=3.12.1"`，而且 `Cargo.lock` 已提交至版本控制，因此務必傳入
  `--locked`.
- Python 3.13，位於 `PATH` 做為 `python`。對等端只使用標準函式庫，
  因此不需要安裝任何項目。若要使用其他直譯器，請將 `PYTHON`
  環境變數設為其路徑。

HTTP 測試使用 rmcp 的 reqwest 傳輸，但不使用 TLS，因此建置
不需要 C 編譯器。在 Windows GNU 工具鏈上，請遵循
[Windows GNU 工具鏈注意事項](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
（出自第 17 課）。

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
讓無聲的對等端回應，然後才進行回退。每次啟動都會設有時間限制，
因此對等端故障時，測試會失敗而不是一直卡住。

## 專案內容

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) 包含輔助程式。它們與
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` 會包裝任何 rmcp 用戶端傳輸，並將每則訊息寫入
    `Trace`，格式與 `{"dir", "message"}` Python 追蹤記錄相同。
  - `connect` 會在 `serve_with_lifecycle` 內呼叫 `tokio::time::timeout`.
  - `refuse_downgrade` 除非 rmcp 選擇 2026-07-28，否則就會失敗。
  - `prove_revision` 和 `require_modern` 只根據追蹤記錄判斷執行的是哪個
    規格版本。
  - `try_tool` 和 `try_resources` 會回傳 `ok`, `unsupported`，或 `failed`.
  - `check_output` 會檢查 `structuredContent` 是否符合工具的
    `outputSchema`。它涵蓋 `type`, `properties`, `required`，以及 `items`,
    這對本課程的工具已足夠。正式環境請使用完整的 JSON Schema 驗證器
    。
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) 說明 `Discover` 和 `Auto`
  如何選擇規格版本。
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) 涵蓋 Streamable HTTP 回覆。
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) 涵蓋不支援與失敗的
  結果，以及輸出結構描述。

對等端如下：

| 對等端 | 行為 |
| --- | --- |
| `auth_error_peer.py` 的 `WEATHER_TOKEN=let-me-in` | 嚴格的 2026-07-28 伺服器。若未提供 `initialize` ，便會拒絕要求 `-32022`。若沒有權杖， `get_forecast` 會回傳 `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 凍結版本的 2025-11-25 伺服器，僅具備 `tools` 功能。 `<reply>` 會決定其如何回應 `server/discover`. |
| `broken_peer.py --mode silent` | 讀取要求，但永不回覆。 |
| `http_peer.py --discover-status <status>` | 凍結版本的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 回覆 `<status>`. |

## 各項測試的驗證內容

| 測試 | 驗證內容 | 規格規則 |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 會選擇 2026-07-28。線路上的內容是 `server/discover`, `tools/list`, `tools/call`，不含 `initialize`. `get_forecast` 會回傳 `structuredContent` 符合其 `outputSchema`的內容，而且 `require_modern` 會接受此追蹤記錄。 | 支援兩個版本時代的用戶端 "<strong>應</strong> 先以 `server/discover` 進行探測，再傳送任何其他要求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | 使用 `-32601`, `-32602`，並且 `-32000`, `Discover` 只傳送 `server/discover`. `Auto` 後，會傳回對等端的錯誤。 `initialize` 會以 2025-11-25 傳送 `refuse_downgrade` 並偵測到該錯誤。若 `{}` 結果，兩種模式都會停止。使用新版對等端時， `ExpectedInitResult`也會選擇 2026-07-28。 `Auto` 也會選擇 2026-07-28。 | 「回退 <strong>不得</strong> 只依據某個特定錯誤碼」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。僅支援新版的用戶端連線至舊版伺服器時會失敗：「使用 stdio 時，用戶端 <strong>應</strong> 先傳送 `server/discover` ，以確保失敗結果明確；接著用戶端會向使用者顯示可採取行動的錯誤」 ([版本協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | 若沒有 `legacy_version`，回退時會 `initialize` 要求 2026-07-28，也就是 `ClientConfig` 版本。舊版對等端仍會以 2025-11-25 回覆。 | SDK 行為。請參閱 [指南卡](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | 即使工具呼叫成功，追蹤記錄防護機制仍會拒絕 2025-11-25 的追蹤記錄。失敗的 `Discover` 會留下未經證明的追蹤記錄，防護機制也會拒絕這種記錄。 | 相同的版本協商規則：顯示可採取行動的錯誤，不要在無聲無息中繼續執行。 |
| `silent_peers_are_bounded` | `Auto` 會在無聲等待 10 秒後進行回退。 `Discover` 不會自行傳回，因此呼叫端的限制 (此處為 3 秒) 會將其停止。回退後， `Auto` 會等待 `initialize` 而此操作本身沒有時間限制，因此只有呼叫端的限制 (此處為 13 秒). | 會停止沒有回應的對等端。若對等端「未在合理的逾時時間內回應」，則視為舊版 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 在 `server/discover` 收到 401 或 403 時，兩種模式都會停止，並附上 `WWW-Authenticate` 來自 `auth_challenge()`的挑戰。兩種模式都不會傳送 `initialize`. | 401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本協商，因此不能做為判斷規格版本的證據 (本課程的政策). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp 會將空的 400 回應轉換為 `-32600`. `Discover` 會傳回該回應； `Auto` 會回退至 2025-11-25。 | 支援兩個版本時代的用戶端 "<strong>可以</strong> 先嘗試新版要求，以判斷伺服器實作的是哪個版本時代。使用 `400 Bad Request`時，用戶端 <strong>應</strong> 先檢查回應本文，再進行回退」 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 舊版對等端不具備 `resources` 功能，也沒有 `get_alerts` 工具。兩者都會 `unsupported`，而線路上不會有 `resources/list` ，且只有一個 `tools/call`，用於 `get_forecast`. | 雙方 <strong>必須</strong> 「只能使用已成功協商的功能」 ([2025-11-25 生命週期](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | 若沒有權杖， `get_forecast` 會回傳 `-32010`。結果是 `failed`，用戶端會維持在 2026-07-28，而且兩種模式都不會傳送 `initialize`。 | 只有探測結果能決定版本時代。呼叫失敗代表未能查明狀況 (本課程的政策). |
| `a_guarded_discover_fails_both_modes` | 對等端拒絕 `server/discover` 時， `-32010`, `Discover` 會回傳 `-32010`. `Auto` 會將其視為舊版、傳送 `initialize`，並回傳 `LegacyFallbackFailed` 與 `-32010` ，以及嚴格對等端的 `-32022`. | 除已辨識的新版本錯誤外，任何其他錯誤都「表示伺服器是舊版」 ([版本協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))。本課程的政策不會因權限錯誤而回退；在 Rust 中，請使用 `Discover` 處理。 |
| `output_that_breaks_the_schema_is_a_failure` | 使用 `--bad-output`時，rmcp 的 `call_tool` 會將錯誤的 `structuredContent` 當成成功。 `try_tool` 會回報 `failed`，且兩個版本時代都一樣。 | 「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果。用戶端 <strong>應</strong> 依據此結構描述驗證結構化結果」 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

中的兩個單元測試 `src/lib.rs` 會檢查 `check_output` ，並確認
`prove_revision` 會標示缺少 2026-07-28 `_meta` 版本的要求。

## rmcp 的功能與限制

我們在 rmcp 3.12.1 中觀察到以下行為。原始碼行號請見
[Rust 遷移指南卡](../../cards/rust.md).

- `Discover` 絕不會回退。它會傳回對等端的錯誤，而且本身沒有
  逾時機制。
- `Auto` 遇到探測錯誤時，會在任何 JSON-RPC 錯誤下回退，但新版的
  錯誤 `-32022`, `-32021`和 `-32020`除外。測試展示了這種情況，適用於 `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)，以及 `-32010`。它也會在無聲等待 10 秒後回退。這項逾時無法設定。
  這項逾時無法設定。
- 回退後， `Auto` 要求 `initialize` 沒有逾時機制。請將
  兩種模式中的啟動流程包在 `tokio::time::timeout` 內。
- 若成功回應不是 `DiscoverResult`，例如 `{}`，兩種模式都會停止
  並回傳 `ExpectedInitResult`。本課程的 stdio 表格將該回覆視為舊版，因此
  不會在本課程允許的情況下回退。 `Auto` 不會在本課程允許的情況下回退。
- 使用 HTTP 時，401 或 403 會維持為傳輸錯誤，因此 `Auto` 不會
  降級。 `auth_challenge()` 會為兩種情況回傳 `WWW-Authenticate` 值，但
  僅適用於 `is_authorization_required()` 401 `true` 。
- rmcp 不會在用戶端檢查 `structuredContent` 是否符合 `outputSchema` 。請自行驗證，如同
  所做的一樣。 `try_tool` 也會這麼做。

## 未驗證

- **其他平台.** 我們只在 Windows 上使用
  `x86_64-pc-windows-gnu` 工具鏈執行測試。Linux、macOS 和 MSVC 建置均未
  執行。
- **格式化與程式碼檢查.** `rustfmt` 和 `clippy` 未安裝於
  驗證工具鏈中，因此 `cargo fmt --check` 和 `cargo clippy` 未
  執行。
- **未涵蓋的項目.** 測試未涵蓋 `-32022` 重試、
  `-32020` 或 `-32021` 探測時的 MRTR `input_required` 輪次，或
  Tasks 擴充功能。本課程中的凍結版本對等端不會產生這些回覆。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
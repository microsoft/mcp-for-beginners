# Rust 中的舊版對等端測試

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個 Cargo 專案會執行本課程的舊版對等端/與新版對等端
使用官方 Rust SDK， `rmcp` 3.12.1。測試會啟動凍結的 Python 對等端，並在
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)，使用每種 rmcp lifecycle mode 連線，並記錄
每則 JSON-RPC 訊息。它們會證明執行的是哪個 revision、在靜默
降級時失敗，並以不同方式回報不支援的功能和失敗的功能。
先閱讀 [課程](../../README.md) 及
[Rust 移植卡](../../cards/rust.md) 。

## 先決條件

- Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。crate 固定使用
  `rmcp = "=3.12.1"`，而且 `Cargo.lock` 已提交至版本控制，因此一律傳入
  `--locked`.
- Python 3.13，位於 `PATH` 作為 `python`。對等端只使用標準程式庫，
  所以無須安裝任何東西。如要使用其他直譯器，請將 `PYTHON`
  環境變數設為其路徑。

HTTP 測試使用 rmcp 的 reqwest transport，而且不使用 TLS，因此建置時
不需要 C 編譯器。使用 Windows GNU 工具鏈時，請參閱第 17 課的
[Windows GNU 工具鏈注意事項](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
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

`tests\selection.rs` 大約需要 13 秒，因為 `Auto` 會等待 10 秒
，等候靜默的對等端後才會回退。每次啟動都會設有時間限制，
因此對等端故障時，測試會失敗，而不會一直掛起。

## 專案內容

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) 包含各種輔助程式。它們模仿
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` 會包裝任何 rmcp client transport，並將每則訊息寫入
    `Trace`，格式與 Python 記錄 `{"dir", "message"}` 相同。
  - `connect` 會在 `serve_with_lifecycle` 內呼叫 `tokio::time::timeout`.
  - `refuse_downgrade` 除非 rmcp 選擇了 2026-07-28，否則測試會失敗。
  - `prove_revision` 和 `require_modern` 只根據記錄判斷執行的是哪個
    revision。
  - `try_tool` 和 `try_resources` 會回傳 `ok`, `unsupported`，或 `failed`.
  - `check_output` 會檢查 `structuredContent` 是否符合工具的
    `outputSchema`。它涵蓋 `type`, `properties`, `required`，以及 `items`,
    ，這足以應付本課程的工具。正式環境中請使用完整的 JSON Schema 驗證器
    。
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) 涵蓋如何 `Discover` 及 `Auto`
  選擇 revision。
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) 涵蓋 Streamable HTTP 回覆。
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) 涵蓋不支援及失敗的
  結果和輸出結構描述。

使用的對等端如下：

| 對等端 | 行為 |
| --- | --- |
| `auth_error_peer.py` 與 `WEATHER_TOKEN=let-me-in` | 嚴格的 2026-07-28 伺服器。它會拒絕 `initialize` ，並要求提供 `-32022`。如沒有該 token， `get_forecast` 會回傳 `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 只有 `tools` 功能的凍結版 2025-11-25 伺服器。 `<reply>` 會設定它的回覆方式 `server/discover`. |
| `broken_peer.py --mode silent` | 讀取請求，但不會回覆。 |
| `http_peer.py --discover-status <status>` | 會回覆 `server/discover` 的凍結版 2025-11-25 Streamable HTTP 伺服器 `<status>`. |

## 各項測試能證明甚麼

| 測試 | 能證明甚麼 | 規格規則 |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 會選擇 2026-07-28。線路上的內容是 `server/discover`, `tools/list`, `tools/call`，不含 `initialize`. `get_forecast` 會回傳 `structuredContent` ，符合其 `outputSchema`，而且 `require_modern` 會接受該記錄。 | 雙年代用戶端 "<strong>應該</strong> 先以 `server/discover` 進行探測，再傳送任何其他請求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | 面對 `-32601`, `-32602`，並且 `-32000`, `Discover` 只傳送 `server/discover`. `Auto` 後，會回傳對等端的錯誤。 `initialize` 會以 2025-11-25 進行探測並選擇 2025-11-25，而且 `refuse_downgrade` 會捕捉到此情況。若 `{}` 結果會令兩種模式都停止，並回傳 `ExpectedInitResult`。面對新版對等端時， `Auto` 亦會選擇 2026-07-28。 | 「回退 <strong>不得</strong> 取決於某個特定錯誤代碼」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。新版專用用戶端連接舊版伺服器時會失敗：「使用 stdio 時，用戶端 <strong>應該</strong> 先傳送 `server/discover` ，以確保確定地失敗；然後用戶端會向使用者顯示可採取行動的錯誤」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | 若沒有 `legacy_version`，回退時會 `initialize` 要求使用 2026-07-28 這個 `ClientConfig` 版本。舊版對等端仍會以 2025-11-25 回覆。 | SDK 行為。請參閱 [移植卡](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | 記錄防護會拒絕 2025-11-25 記錄，即使工具呼叫成功亦然。失敗的 `Discover` 會留下未經證明的記錄，防護同樣會拒絕。 | 同一版本控制規則：顯示可採取行動的錯誤，不要靜默地繼續執行。 |
| `silent_peers_are_bounded` | `Auto` 會在靜默 10 秒後回退。 `Discover` 永遠不會自行回傳，因此呼叫端的限制 (此處為 3 秒) 會停止它。回退後， `Auto` 會等候 `initialize` ，它本身沒有時間限制，因此只有呼叫端的限制 (此處為 13 秒). | 才會停止沒有回應的對等端。若對等端「未能在合理的逾時時間內回應」，便屬舊版 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 上的 401 或 403 `server/discover` 會令兩種模式都停止，並回傳 `WWW-Authenticate` 來自 `auth_challenge()`的挑戰。兩者都不會傳送 `initialize`. | 401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本控制，因此不能作為年代的證據 (課程政策). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp 會將空的 400 轉成 `-32600`. `Discover` 會回傳該錯誤； `Auto` 會回退至 2025-11-25。 | 雙年代用戶端 "<strong>可以</strong> 先嘗試新版請求，以判斷伺服器實作哪個年代。在 `400 Bad Request`時，用戶端 <strong>應該</strong> 在回退前檢查回應本文」 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 舊版對等端沒有 `resources` 功能，也沒有 `get_alerts` 工具。兩者都 `unsupported`，而線路上沒有 `resources/list` ，且只有一個 `tools/call`，因為 `get_forecast`. | 雙方 <strong>必須</strong> 「只使用已成功協商的功能」 ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | 如沒有該 token， `get_forecast` 會回傳 `-32010`。結果是 `failed`，用戶端會繼續使用 2026-07-28，而且兩種模式都不會傳送 `initialize`。 | 只有探測結果能判定所屬年代。呼叫失敗代表未能查明 (課程政策). |
| `a_guarded_discover_fails_both_modes` | 當對等端拒絕 `server/discover` 並回傳 `-32010`, `Discover` 時， `-32010`. `Auto` 會將其視為舊版，並傳送 `initialize`，然後回傳 `LegacyFallbackFailed` 以及 `-32010` 和嚴格對等端的 `-32022`. | 。任何未被識別為新版錯誤的回覆，都「代表伺服器屬於舊版」 ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))。本課程的政策不會因權限錯誤而回退；在 Rust 中，請使用 `Discover` 處理。 |
| `output_that_breaks_the_schema_is_a_failure` | 使用 `--bad-output`時，rmcp 的 `call_tool` 會將錯誤的 `structuredContent` 視為成功。 `try_tool` 會回報 `failed`，兩個年代皆如此。 | 「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果。用戶端 <strong>應該</strong> 根據此結構描述驗證結構化結果」 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

中的兩個單元測試 `src/lib.rs` 會檢查 `check_output` ，以及
`prove_revision` 會標示缺少 2026-07-28 `_meta` 版本的請求。

## rmcp 的功能與限制

我們在 rmcp 3.12.1 中觀察到以下行為。來源程式碼行號列於
[Rust 移植卡](../../cards/rust.md).

- `Discover` 永遠不會回退。它會回傳對等端的錯誤，而且本身沒有
  逾時限制。
- `Auto` 遇到任何 JSON-RPC 錯誤都會回退至探測請求，唯獨新版的
  錯誤除外 `-32022`, `-32021`，以及 `-32020`。測試展示了 HTTP 情況下的行為 `-32601`,
  `-32602`, `-32000`, `-32600` (，以及)。它亦會在靜默 `-32010`10 秒後回退。此逾時不可設定。
  。
- 回退後， `Auto` 該 `initialize` 請求沒有逾時限制。在
  中包裝啟動程序 `tokio::time::timeout` ，適用於兩種模式。
- 若成功回覆不是 `DiscoverResult`，例如 `{}`，兩種模式都會停止
  並回傳 `ExpectedInitResult`。課程中的 stdio 表格將該回覆列為
  舊版，因此 `Auto` 在課程指出可以回退的情況下，並不會回退。
- 透過 HTTP 時，401 或 403 會維持為 transport error，因此 `Auto` 不會
  降級。 `auth_challenge()` 會為兩者回傳 `WWW-Authenticate` 值，但
  只會 `is_authorization_required()` 用於 401。 `true` rmcp 不會在用戶端檢查
- 是否符合 `structuredContent` ，因此 `outputSchema` 用戶端不會自動驗證。請自行驗證，正如
  所做的一樣。 `try_tool` 未經驗證

## 未經驗證

- **其他平台.** 我們只在 Windows 上使用
  `x86_64-pc-windows-gnu` 工具鏈執行測試。Linux、macOS 和 MSVC 建置並未
  執行。
- **格式化與 lint.** `rustfmt` 和 `clippy` 並未安裝在
  驗證工具鏈中，因此 `cargo fmt --check` 和 `cargo clippy` 並未
  執行。
- **未涵蓋的項目.** 測試沒有涵蓋 `-32022` 重試、
  `-32020` 或 `-32021` 在探測時的 MRTR `input_required` 輪次，亦沒有
  Tasks 擴充功能。本課程沒有任何凍結的對等端會產生這些回覆。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
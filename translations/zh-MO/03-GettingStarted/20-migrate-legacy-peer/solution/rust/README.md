# Rust 舊版對端測試

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此 Cargo 專案會執行本課程的舊版對端/新版對端測試，使用
官方 Rust SDK， `rmcp` 3.12.1。測試會啟動凍結的 Python 對端，並在
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)中連線，使用各種 rmcp 生命週期模式，並記錄
每一則 JSON-RPC 訊息。測試會證明執行的是哪個修訂版、在未有提示的情況下
降級時失敗，並會以不同方式回報不支援的功能與失敗的功能。
請先閱讀 [課程](../../README.md) 以及
[Rust 遷移卡](../../cards/rust.md) 。

## 先決條件

- Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。crate 固定使用
  `rmcp = "=3.12.1"`，而且 `Cargo.lock` 已提交至版本控制，因此務必傳入
  `--locked`.
- Python 3.13（位於 `PATH` ）作為 `python`。對端只使用標準程式庫，
  因此毋須安裝任何項目。如要使用其他直譯器，請將 `PYTHON`
  環境變數設為其路徑。

HTTP 測試使用 rmcp 的 reqwest 傳輸，但不使用 TLS，因此建置時
毋須 C 編譯器。在 Windows GNU 工具鏈上，請遵循第 17 課的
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

`tests\selection.rs` 大約需要 13 秒，因為 `Auto` 會等待 10 秒
以確認對端沒有回應，然後才進行回退。每次啟動都設有時間限制，
因此對端故障會令測試失敗，而不會使測試一直掛起。

## 專案內容

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) 包含輔助程式。它們會模仿
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` 會包裝任何 rmcp 用戶端傳輸，並將每則訊息寫入
    `Trace`，格式與 Python 追蹤記錄 `{"dir", "message"}` 相同。
  - `connect` 會在 `serve_with_lifecycle` 內呼叫 `tokio::time::timeout`.
  - `refuse_downgrade` 除非 rmcp 選擇 2026-07-28，否則測試會失敗。
  - `prove_revision` 和 `require_modern` 只根據追蹤記錄判斷執行的是哪個
    修訂版。
  - `try_tool` 和 `try_resources` 會傳回 `ok`, `unsupported`，或 `failed`.
  - `check_output` 會根據工具的 `structuredContent` 檢查
    `outputSchema`。它涵蓋 `type`, `properties`, `required`，以及 `items`,
    這足以應付本課程的工具。正式環境中請使用完整的 JSON Schema 驗證器
    。
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) 涵蓋如何 `Discover` 選擇修訂版。 `Auto`
  涵蓋 Streamable HTTP 回覆。
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) 涵蓋不支援及失敗的
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) 結果，以及輸出結構描述。
  對端如下：

對端

| 行為 | 具備 |
| --- | --- |
| `auth_error_peer.py` 的嚴格 2026-07-28 伺服器。它會拒絕 `WEATHER_TOKEN=let-me-in` | （如果沒有該權杖， `initialize` 則會傳回 `-32022`）。 `get_forecast` 僅具備 `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 能力的凍結版 2025-11-25 伺服器。 `tools` 會設定其回覆方式 `<reply>` 讀取請求但不作回覆。 `server/discover`. |
| `broken_peer.py --mode silent` | 凍結版 2025-11-25 Streamable HTTP 伺服器，會以 |
| `http_peer.py --discover-status <status>` | 作出回覆 `server/discover` 每項測試的驗證內容 `<status>`. |

## 測試

| 驗證內容 | 規格規則 | 會選擇 2026-07-28。線上傳輸格式為 |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` ，不含 `server/discover`, `tools/list`, `tools/call`會傳回 `initialize`. `get_forecast` 符合其 `structuredContent` 的內容，並且 `outputSchema`會接受此追蹤記錄。 `require_modern` 雙版本用戶端 | SHOULD "**在傳送任何其他請求前，先使用** 進行探測" `server/discover` stdio ([對](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | ，並且 `-32601`, `-32602`只傳送 `-32000`, `Discover` 後，會傳回對端的錯誤。 `server/discover`. `Auto` 會在 2025-11-25 下進行探測並選擇 2025-11-25，而 `initialize` 會捕捉該錯誤。若結果為 `refuse_downgrade` ，兩種模式都會停止並傳回 `{}` 。對新版對端而言， `ExpectedInitResult`亦會選擇 2026-07-28。 `Auto` 「回退 | MUST NOT **以某一個特定錯誤代碼為條件」** stdio ([。新版專用用戶端連線至舊版伺服器時會失敗：「在 stdio 上，用戶端](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))SHOULD <strong>先傳送</strong> 以確保失敗結果明確；然後用戶端會向用戶顯示可採取行動的錯誤」 `server/discover` 版本控制 ([若沒有](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | ，回退 `legacy_version`會要求使用 2026-07-28，即 `initialize` 版本。舊版對端仍會回覆 2025-11-25。 `ClientConfig` SDK 行為。請參閱 | 遷移卡 [即使工具呼叫成功，追蹤記錄防護仍會拒絕 2025-11-25 的追蹤記錄。失敗的](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | 會留下未經證實的追蹤記錄，防護同樣會拒絕。 `Discover` 相同的版本控制規則：顯示可採取行動的錯誤，不要在未提示的情況下執行。 | 在靜默 10 秒後回退。 |
| `silent_peers_are_bounded` | `Auto` 不會自行傳回，因此呼叫端的限制（ `Discover` 此處為 3 秒 (）會使其停止。回退後，) 會等待 `Auto` ，本身沒有時限，因此只有呼叫端的限制（ `initialize` 此處為 13 秒 (）會令無回應的對端停止。). | 未能「在合理時限內回應」的對端屬於舊版 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 在 `server/discover` 上收到 401 或 403 時，會停止兩種模式，並傳回 `WWW-Authenticate` 的挑戰。兩種模式都不會傳送 `auth_challenge()`。401 和 403 來自 `initialize`. | 授權 [，而非版本控制，因此不能作為版本判斷依據](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)課程政策 (rmcp 會將空白的 400 轉換為). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | 會傳回該錯誤； `-32600`. `Discover` 會回退至 2025-11-25。 `Auto` 雙版本用戶端 | MAY "**先嘗試新版請求，以判斷伺服器實作哪個版本。在** 上，用戶端 `400 Bad Request`SHOULD **回退前先檢查回應本文」** Streamable HTTP ([舊版對端不具備](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 能力，也沒有 `resources` 工具。兩者都屬於 `get_alerts` ，而線上傳輸格式不含 `unsupported`，且只有一個 `resources/list` ，因此 `tools/call`雙方 `get_forecast`. | MUST **「只使用已成功協商的能力」** 2025-11-25 生命週期 ([若沒有該權杖，](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | 會傳回 `get_forecast` 。結果為 `-32010`，用戶端仍使用 2026-07-28，而且在兩種模式下都不會傳送 `failed`。 `initialize`只有探測結果能決定版本。呼叫失敗並不代表已查明版本 | 課程政策 (當對端拒絕). |
| `a_guarded_discover_fails_both_modes` | 並傳回 `server/discover` 時， `-32010`, `Discover` 會將其視為舊版，傳送 `-32010`. `Auto` ，並傳回 `initialize`及 `LegacyFallbackFailed` 嚴格對端的 `-32010` 。除已識別的新版本錯誤外，任何結果都「表示伺服器屬於舊版」 `-32022`. | 版本控制 ([。課程政策不會因權限錯誤而回退；在 Rust 中，請使用](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))處理。 `Discover` 使用 |
| `output_that_breaks_the_schema_is_a_failure` | 時，rmcp 的 `--bad-output`會將錯誤的 `call_tool` 當作成功傳回。 `structuredContent` 會回報 `try_tool` ，適用於兩個版本。 `failed`「伺服器 | MUST **提供符合此結構描述的結構化結果。用戶端** SHOULD **根據此結構描述驗證結構化結果」** 工具 ([在](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

中的兩個單元測試會檢查 `src/lib.rs` ，並確認 `check_output` 會標示缺少 2026-07-28
`prove_revision` 版本的請求。 `_meta` rmcp 的功能與限制

## 我們在 rmcp 3.12.1 中觀察到以下行為。原始碼行位於

Rust 遷移卡
[。](../../cards/rust.md).

- `Discover` 永不回退。它會傳回對端的錯誤，而且本身沒有
  時限。
- `Auto` 會在探測時，對任何 JSON-RPC 錯誤進行回退，但新版的
  錯誤 `-32022`, `-32021`和 `-32020`除外。測試顯示，HTTP 上的 `-32601`,
  `-32602`, `-32000`, `-32600` (和)皆會觸發回退。它也會在靜默 `-32010`10 秒後回退。此時限無法設定。
  回退後，
- 請求沒有時限。請在 `Auto` 兩種模式下，以 `initialize` 包裝啟動程序。
  不是 `tokio::time::timeout` 的成功回覆（例如
- ）會使兩種模式都以 `DiscoverResult`停止。課程中的 stdio 表格將該回覆判定為 `{}`舊版，因此
  不會在課程指出可回退的情況下進行回退。 `ExpectedInitResult`透過 HTTP 傳輸時，401 或 403 仍是傳輸錯誤，因此
  不會 `Auto` 降級。
- 會為兩者傳回 `Auto` 值，但
  只適用於 401。 `auth_challenge()` rmcp 不會在用戶端檢查 `WWW-Authenticate` 是否符合
  。請自行驗證，正如 `is_authorization_required()` 所做的那樣。 `true` 未經驗證
- 其他平台 `structuredContent` 我們只在使用 `outputSchema` 工具鏈的 Windows 上執行了測試。Linux、macOS 和 MSVC 建置均未
  執行。 `try_tool` 格式化與程式碼檢查

## 及

- **未安裝於.** 驗證工具鏈中，因此
  `x86_64-pc-windows-gnu` 和
  均未
- **執行。.** `rustfmt` 未涵蓋的內容 `clippy` 測試沒有涵蓋
  重試、 `cargo fmt --check` 探測期間的 `cargo clippy` ，MRTR
  輪次，或
- **Tasks 擴充功能。此課程中沒有凍結版對端會產生這些回覆。.** 其他平台 `-32022` 我們只在使用
  `-32020` 工具鏈的 Windows 上執行了測試。Linux、macOS 和 MSVC 建置均未 `-32021` 執行。 `input_required` 格式化與程式碼檢查
  及

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
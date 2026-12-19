# Rust 中的舊版對等端測試

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此 Cargo 專案執行本課程的舊版對等端/與新版對等端的測試，使用
官方 Rust SDK， `rmcp` 3.12.1。測試會啟動凍結版本的 Python 對等端，位於
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)，使用各種 rmcp lifecycle mode 連線，並記錄
每一則 JSON-RPC 訊息。這些測試會證明實際執行的是哪個修訂版本，在無提示的情況下發生降級時會失敗，並以不同方式回報不支援的功能與失敗。
讀取
本課程 [，以及](../../README.md) 先閱讀
[Rust 遷移指南](../../cards/rust.md) 。

## 先決條件

- Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。此 crate 固定使用
  `rmcp = "=3.12.1"`，並已提交到版本控制，因此務必傳入 `Cargo.lock` 。
  `--locked`.
- Python 3.13，位於 `PATH` ，作為 `python`。對等端只使用標準程式庫，
  因此無需安裝任何項目。若要使用其他直譯器，請將 `PYTHON`
  環境變數設為其路徑。

HTTP 測試使用 rmcp 的 reqwest 傳輸，且不使用 TLS，因此建置時
不需要 C 編譯器。若使用 Windows GNU 工具鏈，請參閱第 17 課的
[Windows GNU 工具鏈說明](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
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

`tests\selection.rs` 約需 13 秒，因為 `Auto` 會等待 10 秒
讓無回應的對等端回應，然後才回退。每次啟動都設有時間限制，
因此對等端故障時測試會失敗，不會一直卡住。

## 專案內容

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) 包含各種輔助程式。它們會模擬
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` 會包裝任何 rmcp 用戶端傳輸，並將每則訊息寫入
    `Trace`，格式與 Python 記錄 `{"dir", "message"}` 相同。
  - `connect` 會在 `serve_with_lifecycle` 內呼叫 `tokio::time::timeout`.
  - `refuse_downgrade` 除非 rmcp 選取了 2026-07-28，否則測試會失敗。
  - `prove_revision` 和 `require_modern` 僅根據記錄判斷實際執行的是哪個
    修訂版本。
  - `try_tool` 與 `try_resources` 會回傳 `ok`, `unsupported`，或 `failed`.
  - `check_output` 會檢查 `structuredContent` 是否符合工具的
    `outputSchema`。這涵蓋 `type`, `properties`, `required`，以及 `items`,
    足以應付本課程的工具。正式環境中請使用完整的 JSON Schema 驗證器
    。
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) 涵蓋如何 `Discover` 以及 `Auto`
  選取修訂版本。
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) 涵蓋 Streamable HTTP 回覆。
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) 涵蓋不支援及失敗
  的結果與輸出結構描述。

對等端如下：

| 對等端 | 行為 |
| --- | --- |
| `auth_error_peer.py` 搭配 `WEATHER_TOKEN=let-me-in` | 嚴格遵循 2026-07-28 的伺服器。若沒有 `initialize` ，便會拒絕 `-32022`。若沒有該權杖， `get_forecast` 會回傳 `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 凍結版本的 2025-11-25 伺服器，僅具備 `tools` 能力。 `<reply>` 會設定其回覆方式 `server/discover`. |
| `broken_peer.py --mode silent` | 讀取要求，但從不回覆。 |
| `http_peer.py --discover-status <status>` | 凍結版本的 2025-11-25 Streamable HTTP 伺服器，會以 `server/discover` 回覆 `<status>`. |

## 各項測試的證明內容

| 測試 | 證明內容 | 規格規則 |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 會選取 2026-07-28。線路上的內容 `server/discover`, `tools/list`, `tools/call`，且不包含 `initialize`. `get_forecast` 會回傳 `structuredContent` 符合其 `outputSchema`的內容，並且 `require_modern` 接受該記錄。 | 雙時代用戶端 "<strong>應</strong> 使用 `server/discover` 進行探測，然後才傳送任何其他要求」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | 對於 `-32601`, `-32602`，並且 `-32000`, `Discover` 僅傳送 `server/discover`. `Auto` 後，會回傳對等端的錯誤。 `initialize` 會以 2025-11-25 進行探測並選取 2025-11-25，而 `refuse_downgrade` 會捕捉到該錯誤。若 `{}` 結果，兩種模式都會停止。對於新版對等端， `ExpectedInitResult`也會選取 2026-07-28。 `Auto` 也會選取 2026-07-28。 | 「回退 <strong>不得</strong> 以某一個特定錯誤代碼為判斷依據」 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。新版專用用戶端連線至舊版伺服器時會失敗：「在 stdio 上，用戶端 <strong>應</strong> 先傳送 `server/discover` ，以確保確定性地失敗；接著用戶端會向使用者顯示具體可行的錯誤」 ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | 若沒有 `legacy_version`，回退時會 `initialize` 要求 2026-07-28，即 `ClientConfig` 版本。舊版對等端仍會以 2025-11-25 回覆。 | SDK 行為。請參閱 [指南](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | 記錄檢查器會拒絕 2025-11-25 記錄，即使工具呼叫成功亦然。失敗的 `Discover` 會留下未經證實的記錄，檢查器同樣會拒絕。 | 相同的版本管理規則：顯示具體可行的錯誤，不要在無提示的情況下執行。 |
| `silent_peers_are_bounded` | `Auto` 在靜默 10 秒後回退。 `Discover` 本身不會回傳，因此呼叫端設定的限制 (此處為 3 秒) 會將其停止。回退後， `Auto` 會等待 `initialize` ，而其本身沒有限制，因此只有呼叫端設定的限制 (此處為 13 秒). | 才會停止無回應的對等端。「在合理的逾時時間內沒有回應」表示它是舊版 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 上的 401 或 403 `server/discover` 會停止兩種模式，並顯示來自 `WWW-Authenticate` 的挑戰。 `auth_challenge()`兩者都不會傳送 `initialize`. | 401 和 403 來自 [授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本管理，因此不能作為時代判斷的依據 (課程政策). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp 會將空白的 400 轉換為 `-32600`. `Discover` 會回傳該錯誤； `Auto` 會回退至 2025-11-25。 | 雙時代用戶端 "<strong>可以</strong> 先嘗試新版要求，以判斷伺服器實作哪個時代。在 `400 Bad Request`上，用戶端 <strong>應</strong> 先檢查回應本文，再進行回退」 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 舊版對等端沒有 `resources` 能力，也沒有 `get_alerts` 工具。兩者都是 `unsupported`，而線路上沒有 `resources/list` ，且只有一個 `tools/call`，用於 `get_forecast`. | 雙方 <strong>必須</strong> 「只使用已成功協商的能力」 ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | 若沒有該權杖， `get_forecast` 會回傳 `-32010`。結果是 `failed`，用戶端會維持在 2026-07-28，而且兩種模式都不會傳送 `initialize`。 | 只有探測結果能判定所屬時代。呼叫失敗並不代表調查已完成 (課程政策). |
| `a_guarded_discover_fails_both_modes` | 對等端拒絕 `server/discover` 時， `-32010`, `Discover` 會回傳 `-32010`. `Auto` 會將其視為舊版，傳送 `initialize`，並回傳 `LegacyFallbackFailed` 及 `-32010` ，以及嚴格對等端的 `-32022`. | 除了已識別的新版本錯誤以外，任何其他回應都「表示這是舊版伺服器」 ([版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))。本課程的政策不會因權限錯誤而回退；在 Rust 中，請使用 `Discover` 處理此情況。 |
| `output_that_breaks_the_schema_is_a_failure` | 使用 `--bad-output`時，rmcp 的 `call_tool` 會將錯誤的 `structuredContent` 視為成功。 `try_tool` 會回報 `failed`，兩個時代皆如此。 | 「伺服器 <strong>必須</strong> 提供符合此結構描述的結構化結果。用戶端 <strong>應</strong> 根據此結構描述驗證結構化結果」 ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

中的兩個單元測試 `src/lib.rs` 會檢查 `check_output` ，以及
`prove_revision` 會標記未使用 2026-07-28 `_meta` 版本的要求。

## rmcp 的功能與限制

我們在 rmcp 3.12.1 中觀察到以下行為。原始碼行號載於
[Rust 遷移指南](../../cards/rust.md).

- `Discover` 絕不會回退。它會回傳對等端的錯誤，而且本身沒有
  逾時設定。
- `Auto` 遇到任何 JSON-RPC 錯誤時，都會回退並重新探測，但新版本的
  錯誤 `-32022`, `-32021`除外，而且 `-32020`也除外。測試以 `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)證明此行為，並且 `-32010`也會在
  靜默 10 秒後回退。此逾時時間無法設定。
- 回退後， `Auto` 該 `initialize` 要求沒有逾時設定。在兩種模式下，都要使用
  包裝啟動流程 `tokio::time::timeout` 。
- 若成功回應不是 `DiscoverResult`，例如 `{}`，兩種模式都會停止
  ，並顯示 `ExpectedInitResult`。本課程的 stdio 表格將該回覆歸類為
  舊版，因此 `Auto` 不會在課程指出可以回退的情況下進行回退。
- 透過 HTTP 傳輸時，401 或 403 仍會是傳輸錯誤，因此 `Auto` 不會
  降級。 `auth_challenge()` 兩者都會回傳 `WWW-Authenticate` 值，但
  則 `is_authorization_required()` 只適用於 401。 `true` 而且
- rmcp 不會在用戶端上檢查 `structuredContent` 是否符合 `outputSchema` 。請自行驗證，正如
  所做的那樣。 `try_tool` 未驗證

## 其他平台

- **我們只在 Windows 上使用.** 工具鏈執行測試。Linux、macOS 和 MSVC 建置均未
  `x86_64-pc-windows-gnu` 執行。
  格式整理與程式碼檢查
- **以及.** `rustfmt` 在 `clippy` 驗證工具鏈中未安裝，因此
  和 `cargo fmt --check` 均未 `cargo clippy` 執行。
  未涵蓋的項目
- **測試沒有涵蓋.** 重試、 `-32022` 或
  `-32020` 探測時的 `-32021` MRTR 輪次，或 `input_required` Tasks 擴充功能。此課程中的凍結版本對等端不會產生這些回覆。
  .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
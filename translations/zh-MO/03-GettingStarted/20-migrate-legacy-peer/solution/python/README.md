# 在 Python 中遷移 November 對等端

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探測凍結的舊版及新版 MCP 對等端，僅在你允許時才回退至 2025-11-25
，並從線路上的資料證明實際運行的是哪個版本。請先閱讀
[課程概覽](../../README.md) 。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請改為使用以下指令啟用 `source .venv/bin/activate` 。唯一的
固定版本是 MCP SDK 2.3.0。測試亦會使用 `jsonschema`，SDK 已經
依賴此套件。若要使用 pytest 執行測試，亦請安裝 `"pytest>=9.2.0,<10"` 。

## 此資料夾包含的內容

| 檔案 | 用途 |
| --- | --- |
| `modern_peer.py` | 已遷移的伺服器。 `MCPServer` 由 SDK 2.3.0 提供，支援 2026-07-28，並仍接受一個 `initialize` 握手。 |
| `legacy_peer.py` | 凍結的 2025-11-25 伺服器。 `--discover-error` 會決定其如何回應 `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`，或 `silent`. |
| `broken_peer.py` | 永不回應 (`--mode silent`) 或寫入非 JSON 內容的對等端 (`--mode garbage`). |
| `auth_error_peer.py` | 嚴格的 2026-07-28 對等端；除非設定了 `WEATHER_TOKEN=let-me-in` ，否則會以 -32010 拒絕呼叫。 `--guard-discover` 亦會拒絕探測。 |
| `http_peer.py` | 本機 Streamable HTTP 對等端，探測時會回覆 401、403 或空白的 400。僅供測試。 |
| `frozen_wire.py` | 供凍結對等端使用的標準程式庫 JSON-RPC 輔助工具。它們不會匯入 SDK，因此升級 SDK 不會改變它們傳送的位元組。 |
| `probe_client.py` | 用戶端：記錄傳輸、回退政策，以及 `prove_revision`. |
| `observe_learn.py` | 可選的明確 `--live` 對公開 Learn 端點的觀察：探索，或自行選取的舊式目錄清單；絕不呼叫工具。 |
| `traces/*.jsonl` | 已提交的回退前、回退後及回退追蹤記錄。 |
| `test_migration.py` | 25 項離線測試，包括對有日期的遠端證據的詮釋。 |

## 執行

逐一試用各個對等端。預設探測逾時為 10 秒，因為冷啟動的
`MCPServer` 可能需要幾秒鐘。

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

預期輸出依序如下：

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

第二及第四個指令會以代碼 1 結束。將 `--trace my-run.jsonl` 加到
任何指令，便可保留其 JSON Lines 追蹤記錄。

若要重新產生已提交的追蹤記錄，請執行 `python -W error probe_client.py --record-traces`.
輸出內容的位元組保持穩定，因此 `git diff traces` 會維持空白，除非 SDK 或某個
對等端改變在線路上傳送的內容。

可選的 [遠端觀察](../../remote-observations/README.md) 會將
凍結的對等端與有日期的公開端點作比較。其網絡指令需要
`--live`；以下測試都不會連線至該服務。

## 驗證

```powershell
python -W error -m unittest -v test_migration
```

或者，若已安裝 pytest， `python -m pytest -q`。預期會有
`Ran 25 tests` 及 `OK`。整個
測試套件需時約 20–60 秒，主要用於啟動對等端程序。每個對等端
都在本機執行，因此不需要網絡連線。等待無回應對等端的測試會使用
由測試傳入的 0.5 秒逾時，且不會執行任何 sleep。

| 測試 | 證明內容 |
| --- | --- |
| `test_discover_success_runs_modern` | (a) 一個 `DiscoverResult` 會選用 2026-07-28，而使用工具前唯一的請求是 `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) 遇到已識別的 `-32022` 時，會以 `data.supported` 在雙方支援的版本上重試一次，而且不會傳送 `initialize`。測試會對 SDK 對等端及嚴格對等端執行。 |
| `test_no_mutual_version_never_falls_back` | (b) 在 `-32022` 沒有共同版本時，會引發 `NoMutualVersionError`，而不會回退。 |
| `test_other_modern_errors_never_fall_back` | `-32020` 及 `-32021` 足以證明對等端屬於新版，因此絕不會觸發回退。 |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601、-32602、-32000 及非 discover 結果都會回退，因此回退並非由單一錯誤代碼觸發。 |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) 在注入的逾時時間內沒有收到回覆時，若允許回退便會回退，否則會拒絕。 |
| `test_dead_peer_fails_within_the_bound` | 既沒有回應探測，也沒有回應 `initialize` 的對等端會在時限內失敗，而追蹤記錄仍未獲證明。 |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | 無聲降級會失敗：要求使用 2026-07-28 的用戶端會引發 `DowngradeRefusedError`，而 `require_modern` 會引發 `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` 不會傳送探測。舊版對等端會運行 `tools/call`，SDK 隨後會拒絕該回覆，而追蹤記錄防護機制會標記此情況。 |
| `test_permission_error_on_the_probe_never_falls_back` | 探測時出現 -32010 權限錯誤絕不會觸發 `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | 在新版時代，呼叫遭拒即代表失敗，而非降級的理由。使用權杖時，同一呼叫便會成功。 |
| `test_http_401_and_403_never_trigger_downgrade` | 探測時收到 HTTP 401 及 403 會引發 `PermissionDeniedError` 即使允許使用舊版亦一樣。 |
| `test_http_empty_400_falls_back_only_when_allowed` | 空白的 HTTP 400 是舊版證據，因此只會在允許時回退。 |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | 說明實驗室政策為何更嚴格：SDK 2.3.0 `mode="auto"` 遇到單獨的 401 時會降級。 |
| `test_structured_content_matches_the_output_schema` | `structuredContent` 會根據所宣告的 `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | 負面案例。會破壞結構描述的內容，在兩個版本時代都會被拒絕。 |
| `test_unsupported_feature_is_reported_not_failed` | 若缺少能力或工具，系統會回報為 `unsupported` 並且不會傳送任何內容。 |
| `test_committed_traces_prove_old_and_new` | 已提交的追蹤記錄證明 2025-11-25 (之前), 2026-07-28 (之後)以及刻意執行的回退。 |
| `test_fresh_captures_match_the_committed_traces` | 新擷取的記錄與已提交的追蹤記錄一致，因此線路資料若有無聲變更，CI 便會失敗。 |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` 在 `float` 上註冊工具時，參數會引發 `InvalidSignature` 。 |
| `test_observer_refuses_legacy_without_sending_initialize` | 新版觀察失敗時，絕不會在無提示下開始舊式握手。 |
| `test_explicit_legacy_observer_lists_without_calling_tools` | 獨立的舊版選項會記錄協商後的版本，並列出目錄頁面，而不執行工具。 |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 及 403 仍屬錯誤，不會被視為成功的相容性觀察。 |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | 省略 `--live` 會在建立任何網絡連線或輸出檔案之前失敗。 |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | 有日期的 Learn 擷取記錄無法通過 7 月的線路證據檢查。 |

若要執行資料夾的編譯檢查，請執行 `python -m compileall -q .`.

返回 [課程概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
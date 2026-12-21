# 在 Python 中遷移 November 版對等端

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探測凍結的舊版與新版 MCP 對等端，只有在你允許時才回退至 2025-11-25
，並從網路傳輸內容證明實際執行的是哪個版本。請先閱讀
[課程概覽](../../README.md) 。

## 先備條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/Linux，請改用以下指令啟用 `source .venv/bin/activate` 。唯一的
固定版本是 MCP SDK 2.3.0。測試也會使用 `jsonschema`，SDK 已經
相依於此套件。若要使用 pytest 執行測試，也請安裝 `"pytest>=9.2.0,<10"` 。

## 此資料夾的內容

| 檔案 | 用途 |
| --- | --- |
| `modern_peer.py` | 已遷移的伺服器。 `MCPServer` SDK 2.3.0 的伺服器會提供 2026-07-28，並且仍接受 `initialize` 握手。 |
| `legacy_peer.py` | 凍結的 2025-11-25 伺服器。 `--discover-error` 會決定其回應方式 `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`，或 `silent`. |
| `broken_peer.py` | 從不回應的對等端 (`--mode silent`) 或寫入非 JSON 內容 (`--mode garbage`). |
| `auth_error_peer.py` | 嚴格的 2026-07-28 對等端，除非設定了 `WEATHER_TOKEN=let-me-in` ，否則會以 -32010 拒絕呼叫。 `--guard-discover` 也會拒絕探測。 |
| `http_peer.py` | 本機 Streamable HTTP 對等端，對探測回應 401、403 或空白的 400。僅供測試。 |
| `frozen_wire.py` | 供凍結對等端使用的標準函式庫 JSON-RPC 輔助工具。它們不會匯入 SDK，因此升級不會改變其傳輸內容。 |
| `probe_client.py` | 用戶端：記錄傳輸、回退政策，以及 `prove_revision`. |
| `observe_learn.py` | 選用的、明確的 `--live` 對公開 Learn 端點進行觀測：探索，或獨立選取的舊版目錄清單；絕不呼叫工具。 |
| `traces/*.jsonl` | 已提交的前、中後及回退追蹤記錄。 |
| `test_migration.py` | 25 項離線測試，包括對有日期的遠端證據進行解讀。 |

## 執行

逐一試用各個對等端。預設探測逾時為 10 秒，因為冷啟動的
`MCPServer` 可能需要幾秒鐘才會啟動。

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

預期輸出順序如下：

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

第二和第四個指令會以代碼 1 結束。加入 `--trace my-run.jsonl` 至
任何指令，即可保留其 JSON Lines 追蹤記錄。

若要重寫已提交的追蹤記錄，請執行 `python -W error probe_client.py --record-traces`.
輸出在位元組層級上穩定，因此 `git diff traces` 會保持空白，除非 SDK 或
對等端改變網路傳輸內容。

選用的 [遠端觀測](../../remote-observations/README.md) 會將
凍結的對等端與有日期的公開端點進行比較。其網路指令需要
`--live`；以下測試都不會連線至該服務。

## 驗證

```powershell
python -W error -m unittest -v test_migration
```

或者，若已安裝 pytest， `python -m pytest -q`。預期會看到
`Ran 25 tests` 和 `OK`。此
測試套件約需 20–60 秒，主要用於啟動對等端處理程序。所有對等端
都在本機執行，因此不需要網路。等待靜默對等端的測試會使用
由測試傳入的 0.5 秒逾時，而且不會有任何休眠。

| 測試 | 驗證內容 |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` 會選取 2026-07-28，而使用工具之前唯一的要求是 `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) 已識別的 `-32022` 搭配 `data.supported` 會在互通版本上重試一次，且絕不傳送 `initialize`。此測試會對 SDK 對等端和嚴格對等端執行。 |
| `test_no_mutual_version_never_falls_back` | (b) A `-32022` 若沒有互通版本， `NoMutualVersionError`會引發錯誤，而不會回退。 |
| `test_other_modern_errors_never_fall_back` | `-32020` 和 `-32021` 可證明對等端是新版，因此永遠不會觸發回退。 |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601、-32602、-32000，以及非 discover 結果都會觸發回退，因此回退並非只依據單一錯誤代碼。 |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) 在注入的逾時時間內沒有回覆時，若允許就會回退，否則會拒絕。 |
| `test_dead_peer_fails_within_the_bound` | 既不回應探測，也不回應 `initialize` 的對等端會在時限內失敗，且追蹤記錄仍無法證明版本。 |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | 靜默降級會失敗：要求使用 2026-07-28 的用戶端會引發 `DowngradeRefusedError`，而 `require_modern` 會引發錯誤 `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` 不會傳送探測。舊版對等端會執行 `tools/call`，接著 SDK 會拒絕回覆，而追蹤記錄防護機制會將其標示出來。 |
| `test_permission_error_on_the_probe_never_falls_back` | 探測時發生 -32010 權限錯誤，絕不會觸發 `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | 在新版時代，被拒絕的呼叫代表失敗，而不是降級的理由。使用權杖時，相同的呼叫會成功。 |
| `test_http_401_and_403_never_trigger_downgrade` | 探測時遇到 HTTP 401 和 403，會引發 `PermissionDeniedError` 即使允許使用舊版也是如此。 |
| `test_http_empty_400_falls_back_only_when_allowed` | 空白的 HTTP 400 是舊版證據，因此只有在允許時才會回退。 |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | 說明此實驗室的政策為何更嚴格：SDK 2.3.0 `mode="auto"` 遇到單獨的 401 時會降級。 |
| `test_structured_content_matches_the_output_schema` | `structuredContent` 會依照宣告的 `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | 進行驗證。負面案例。破壞結構描述的內容在兩個版本時期都會遭到拒絕。 |
| `test_unsupported_feature_is_reported_not_failed` | 缺少能力或工具時會回報 `unsupported` 且不會傳送任何內容。 |
| `test_committed_traces_prove_old_and_new` | 已提交的追蹤記錄可證明 2025-11-25 (之前), 2026-07-28 (之後)，以及刻意觸發的回退。 |
| `test_fresh_captures_match_the_committed_traces` | 新擷取的內容與已提交的追蹤記錄相同，因此靜默的網路傳輸內容變更會導致 CI 失敗。 |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` 在 `float` 參數上會於註冊工具時引發 `InvalidSignature` 。 |
| `test_observer_refuses_legacy_without_sending_initialize` | 新版觀測失敗時，不會靜默地開始舊版握手。 |
| `test_explicit_legacy_observer_lists_without_calling_tools` | 獨立的舊版選擇會記錄協商出的版本，並列出目錄頁面，而不執行工具。 |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 和 403 仍是錯誤，不會被視為成功的相容性觀測。 |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | 若省略 `--live` ，會在建立任何網路連線或輸出檔案之前失敗。 |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | 有日期的 Learn 擷取內容無法通過 7 月的網路證據檢查關卡。 |

若要對此資料夾進行編譯檢查，請執行 `python -m compileall -q .`.

返回 [課程概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
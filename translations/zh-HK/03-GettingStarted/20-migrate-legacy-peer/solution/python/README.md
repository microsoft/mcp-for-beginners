# 在 Python 中遷移 November peer

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探測凍結的舊版及新版 MCP peer，只有在你允許時才回退至 2025-11-25
，並從線路記錄證明實際使用了哪個修訂版本。請先閱讀
[課程概覽](../../README.md) 。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請使用 `source .venv/bin/activate` 代替。唯一的
固定版本為 MCP SDK 2.3.0。測試亦會使用 `jsonschema`，而 SDK 已經
依賴。若要用 pytest 執行測試，亦要安裝 `"pytest>=9.2.0,<10"` 。

## 此資料夾的內容

| 檔案 | 用途 |
| --- | --- |
| `modern_peer.py` | 已遷移的伺服器。 `MCPServer` 來自 SDK 2.3.0，提供 2026-07-28，並仍接受一個 `initialize` 交握。 |
| `legacy_peer.py` | 凍結的 2025-11-25 伺服器。 `--discover-error` 決定它如何回覆 `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`，或 `silent`. |
| `broken_peer.py` | 從不回覆的 peer (`--mode silent`) 或寫入非 JSON 內容的 peer (`--mode garbage`). |
| `auth_error_peer.py` | 嚴格的 2026-07-28 peer，除非設定了 `WEATHER_TOKEN=let-me-in` ，否則會以 -32010 拒絕呼叫。 `--guard-discover` 亦會拒絕探測。 |
| `http_peer.py` | 本機 Streamable HTTP peer，會以 401、403 或空白的 400 回覆探測。僅供測試。 |
| `frozen_wire.py` | 供凍結 peer 使用的標準程式庫 JSON-RPC 輔助工具。它們不會匯入 SDK，因此升級不會改變其傳輸位元組。 |
| `probe_client.py` | 用戶端：記錄傳輸、回退政策，以及 `prove_revision`. |
| `observe_learn.py` | 可選的明確 `--live` Learn 公開端點觀察：探索或獨立選取的舊版目錄清單，絕不呼叫工具。 |
| `traces/*.jsonl` | 已提交的前置、後置及回退追蹤記錄。 |
| `test_migration.py` | 25 個離線測試，包括對有日期的遠端證據的解讀。 |

## 執行

逐一試用各個 peer。預設探測逾時為 10 秒，因為冷啟動的
`MCPServer` 可能需要幾秒鐘才能啟動。

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

預期輸出，依序如下：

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

第二和第四個指令會以代碼 1 結束。將 `--trace my-run.jsonl` 加入
任何指令，即可保留其 JSON Lines 追蹤記錄。

若要重新產生已提交的追蹤記錄，請執行 `python -W error probe_client.py --record-traces`.
輸出內容的位元組保持穩定，因此 `git diff traces` 會維持空白，除非 SDK 或某個
peer 改變傳輸的內容。

可選的 [遠端觀察](../../remote-observations/README.md) 會將
凍結的 peer 與有日期的公開端點作比較。其網絡指令需要
`--live`；以下測試均不會連線至該服務。

## 驗證

```powershell
python -W error -m unittest -v test_migration
```

或者，安裝 pytest 後， `python -m pytest -q`。預期會有
`Ran 25 tests` 及 `OK`。測試
套件約需 20–60 秒，主要用於啟動 peer 程序。每個 peer
都在本機執行，因此不需要網絡連線。等待靜默 peer 的測試會使用
0.5 秒逾時，並由測試傳入，過程中不會有任何睡眠等待。

| 測試 | 驗證內容 |
| --- | --- |
| `test_discover_success_runs_modern` | (一個) 會選取 2026-07-28，而工具使用前唯一的請求是 `DiscoverResult` 。 `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (一個) 獲識別的 `-32022` 若出現 `data.supported` ，會在互通版本上重試一次，而且不會傳送 `initialize`。此測試會針對 SDK peer 及嚴格 peer 執行。 |
| `test_no_mutual_version_never_falls_back` | (一個) 沒有互通版本的 `-32022` 會引發 `NoMutualVersionError`，而不會回退。 |
| `test_other_modern_errors_never_fall_back` | `-32020` 和 `-32021` 可證明 peer 是新版，因此絕不會觸發回退。 |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (一個) -32601、-32602、-32000，以及非 discover 結果都會回退，因此回退並非由單一錯誤代碼觸發。 |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (一個) 在注入的逾時內沒有回覆時，若允許便會回退；否則會拒絕回退。 |
| `test_dead_peer_fails_within_the_bound` | 既不回覆探測，也不回覆 `initialize` 的 peer 會在時限內失敗，而追蹤記錄會保持未獲證明。 |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | 靜默降級會失敗：要求使用 2026-07-28 的用戶端會引發 `DowngradeRefusedError`，而 `require_modern` 會引發 `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` 不會傳送探測。舊版 peer 會執行 `tools/call`，然後 SDK 會拒絕該回覆，而追蹤記錄檢查會將其標示出來。 |
| `test_permission_error_on_the_probe_never_falls_back` | 探測時出現 -32010 權限錯誤，絕不會觸發 `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | 在新版情境中，呼叫遭拒即代表失敗，而非降級的理由。使用權杖後，同一個呼叫便會成功。 |
| `test_http_401_and_403_never_trigger_downgrade` | 探測時出現 HTTP 401 及 403，會引發 `PermissionDeniedError` 即使允許使用舊版亦然。 |
| `test_http_empty_400_falls_back_only_when_allowed` | 空白的 HTTP 400 屬於舊版證據，因此只會在允許時回退。 |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | 說明實驗室的政策為何更嚴格：SDK 2.3.0 `mode="auto"` 遇到單獨的 401 時會降級。 |
| `test_structured_content_matches_the_output_schema` | `structuredContent` 會按照所宣告的 `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | 負面案例。破壞結構描述的內容在兩個時代都會被拒絕。 |
| `test_unsupported_feature_is_reported_not_failed` | 缺少功能或工具時會回報為 `unsupported` ，而且不會傳送任何內容。 |
| `test_committed_traces_prove_old_and_new` | 已提交的追蹤記錄證明 2025-11-25 (之前), 2026-07-28 (之後)，以及一次刻意觸發的回退。 |
| `test_fresh_captures_match_the_committed_traces` | 新擷取的記錄與已提交的追蹤記錄相同，因此傳輸內容的靜默變更會令 CI 失敗。 |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` 在 `float` 參數上會於註冊工具時引發 `InvalidSignature` 。 |
| `test_observer_refuses_legacy_without_sending_initialize` | 新版觀察失敗時，絕不會靜默開始舊版交握。 |
| `test_explicit_legacy_observer_lists_without_calling_tools` | 獨立的舊版選項會記錄協商後的修訂版本，並列出一頁目錄，而不執行工具。 |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 及 403 仍然是錯誤，不會視為成功的相容性觀察。 |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | 省略 `--live` 會在建立任何網絡連線或輸出檔案之前失敗。 |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | 有日期的 Learn 擷取記錄無法通過 7 月的線路證據檢查。 |

若要檢查此資料夾能否編譯，請執行 `python -m compileall -q .`.

返回 [課程概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
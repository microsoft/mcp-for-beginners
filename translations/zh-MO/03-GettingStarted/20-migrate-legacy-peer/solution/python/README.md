# 在 Python 中遷移 November 版本的 peer

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探測凍結的舊版及新版 MCP peer，只有在你允許時才回退至 2025-11-25
這樣做，並從傳輸內容證明實際執行的版本。先閱讀
[課程概覽](../../README.md) 。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請使用 `source .venv/bin/activate` 代替。唯一的
固定版本是 MCP SDK 2.3.0。測試亦會使用 `jsonschema`，而 SDK 已經
依賴它。若要使用 pytest 執行，亦請安裝 `"pytest>=9.2.0,<10"` 。

## 此資料夾包含的內容

| 檔案 | 用途 |
| --- | --- |
| `modern_peer.py` | 已遷移的伺服器。 `MCPServer` 由 SDK 2.3.0 提供，支援 2026-07-28，並仍接受 `initialize` 握手。 |
| `legacy_peer.py` | 凍結的 2025-11-25 伺服器。 `--discover-error` 決定其回應方式 `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`，或 `silent`. |
| `broken_peer.py` | 從不回覆 (`--mode silent`) 或寫入非 JSON (`--mode garbage`). |
| `auth_error_peer.py` | 嚴格的 2026-07-28 peer，除非已設定 `WEATHER_TOKEN=let-me-in` ，否則會以 -32010 拒絕呼叫。 `--guard-discover` 亦會拒絕探測。 |
| `http_peer.py` | 本機 Streamable HTTP peer，會以 401、403 或空白的 400 回應探測。僅供測試。 |
| `frozen_wire.py` | 供凍結的 peer 使用的標準程式庫 JSON-RPC 輔助工具。它們不會匯入 SDK，因此升級不會改變其傳輸內容。 |
| `probe_client.py` | 用戶端：錄製傳輸、回退政策，以及 `prove_revision`. |
| `observe_learn.py` | 可選且明確的 `--live` 對公開 Learn 端點的觀察：探索，或獨立選取的舊版目錄列表，絕不會呼叫工具。 |
| `traces/*.jsonl` | 已提交的前後版本及回退 trace。 |
| `test_migration.py` | 25 個離線測試，包括對有日期標記的遠端證據的解讀。 |

## 執行

逐一試用各個 peer。預設探測逾時為 10 秒，因為冷啟動的
`MCPServer` 可能需要幾秒才會啟動。

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

預期輸出，依次為：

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

第二及第四個指令會以代碼 1 結束。加入 `--trace my-run.jsonl` 至
任何指令，即可保留其 JSON Lines trace。

若要重寫已提交的 trace，請執行 `python -W error probe_client.py --record-traces`.
輸出保持位元組穩定，因此 `git diff traces` 會維持空白，除非 SDK 或某個
peer 改變傳輸內容。

可選的 [遠端觀察](../../remote-observations/README.md) 會比較
凍結的 peer 與有日期標記的公開端點。其網絡指令需要
`--live`；以下測試均不會連接該服務。

## 驗證

```powershell
python -W error -m unittest -v test_migration
```

或者，若已安裝 pytest， `python -m pytest -q`。預期
`Ran 25 tests` 及 `OK`。此
測試套件需時約 20–60 秒，主要用於啟動 peer 程序。每個 peer
均在本機執行，因此毋須網絡。等待無聲 peer 的測試會使用
由測試傳入的 0.5 秒逾時，而且不會執行任何 sleep。

| 測試 | 證明內容 |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` 會選取 2026-07-28，而使用工具前唯一的請求是 `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) 已識別的 `-32022` 配合 `data.supported` 會在共同版本上重試一次，而且絕不傳送 `initialize`。此測試會對 SDK peer 及嚴格 peer 執行。 |
| `test_no_mutual_version_never_falls_back` | (b) A `-32022` 在沒有共同版本時會引發 `NoMutualVersionError`，而不會回退。 |
| `test_other_modern_errors_never_fall_back` | `-32020` 和 `-32021` 可證明 peer 是新版，因此絕不會觸發回退。 |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601、-32602、-32000，以及非 discover 結果都會回退，因此回退機制並非只針對某一個錯誤代碼。 |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) 在注入的逾時內沒有回覆時，若允許便會回退，否則會拒絕。 |
| `test_dead_peer_fails_within_the_bound` | 既不回應探測，也不回應 `initialize` 的 peer 會在時限內失敗，而且 trace 仍未獲證明。 |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | 無聲降級會失敗：要求 2026-07-28 的用戶端會引發 `DowngradeRefusedError`，而 `require_modern` 會引發 `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` 不會傳送探測。舊版 peer 會執行 `tools/call`，SDK 隨後會拒絕該回覆，而 trace 防護機制會將其標記出來。 |
| `test_permission_error_on_the_probe_never_falls_back` | 探測時出現 -32010 權限錯誤絕不會觸發 `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | 在新版時代，被拒絕的呼叫代表失敗，而非降級的理由。使用 token 時，同一呼叫便會成功。 |
| `test_http_401_and_403_never_trigger_downgrade` | 探測時出現 HTTP 401 和 403 會引發 `PermissionDeniedError` 即使已允許使用舊版也一樣。 |
| `test_http_empty_400_falls_back_only_when_allowed` | 空白的 HTTP 400 屬於舊版證據，因此只有在允許時才會回退。 |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | 說明實驗室政策為何更嚴格：SDK 2.3.0 `mode="auto"` 遇到單獨的 401 時會降級。 |
| `test_structured_content_matches_the_output_schema` | `structuredContent` 會根據所宣告的 `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | 反面案例。破壞結構描述的內容在新舊兩個版本中都會被拒絕。 |
| `test_unsupported_feature_is_reported_not_failed` | 缺少能力或工具時會回報 `unsupported` ，並且不會傳送任何內容。 |
| `test_committed_traces_prove_old_and_new` | 已提交的 trace 證明 2025-11-25 (之前), 2026-07-28 (之後)，以及一次刻意觸發的回退。 |
| `test_fresh_captures_match_the_committed_traces` | 新擷取的內容與已提交的 trace 一致，因此傳輸內容的任何無聲變更都會令 CI 失敗。 |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` 在 `float` 註冊工具時，參數會引發 `InvalidSignature` 。 |
| `test_observer_refuses_legacy_without_sending_initialize` | 新版觀察失敗時，絕不會在無提示下開始舊版握手。 |
| `test_explicit_legacy_observer_lists_without_calling_tools` | 獨立的舊版選項會記錄協商後的版本，並列出目錄頁面，但不會執行工具。 |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 和 403 仍屬錯誤，不會被視為成功的相容性觀察。 |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | 省略 `--live` 會在建立任何網絡連線或輸出檔案之前失敗。 |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | 有日期標記的 Learn 擷取內容無法通過七月的傳輸證據門檻。 |

若要對資料夾進行編譯檢查，請執行 `python -m compileall -q .`.

返回 [課程概覽](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
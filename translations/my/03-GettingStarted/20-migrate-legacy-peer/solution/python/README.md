# Python တွင် November peer တစ်ခုကို ပြောင်းရွှေ့ခြင်း

> ဤသင်ခန်းစာသည် ပစ်မှတ်ထားသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

မပြောင်းလဲထားသော အဟောင်းနှင့် အသစ် MCP peer များကို စမ်းသပ်စုံစမ်းပြီး၊ သင်ခွင့်ပြုသည့်အခါမှသာ 2025-11-25 သို့
ပြန်လည်သုံးစွဲကာ မည်သည့် revision ကို အသုံးပြုခဲ့ကြောင်း wire ပေါ်မှ သက်သေပြပါ။
[သင်ခန်းစာအကျဉ်းချုပ်ကို](../../README.md) ဦးစွာ ဖတ်ပါ။

## ကြိုတင်လိုအပ်ချက်များနှင့် စနစ်ပြင်ဆင်ခြင်း

Python 3.13.17 ကို အသုံးပြုပါ။ ဤလမ်းညွှန်တွင်—

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS တွင်/Linux တွင်၊ activate လုပ်ရန် `source .venv/bin/activate` ကို အသုံးပြုပါ။ တစ်ခုတည်းသော
သတ်မှတ်ထားသည့်ဗားရှင်းမှာ MCP SDK 2.3.0 ဖြစ်သည်။ စမ်းသပ်မှုများတွင် `jsonschema`ကိုလည်း အသုံးပြုထားပြီး SDK တွင် ၎င်းကို
မှီခိုပြီးသားဖြစ်သည်။ pytest ဖြင့် စမ်းသပ်မှုများကို လုပ်ဆောင်ရန် `"pytest>=9.2.0,<10"` ကိုလည်း ထည့်သွင်းပါ။

## ဤဖိုဒါတွင် ပါဝင်သည်များ

| ဖိုင် | အခန်းကဏ္ဍ |
| --- | --- |
| `modern_peer.py` | ပြောင်းရွှေ့ထားသော ဆာဗာ။ `MCPServer` SDK 2.3.0 မှ ဆောင်ရွက်ပေးပြီး 2026-07-28 ကို အသုံးပြုကာ `initialize` handshake ကိုလည်း လက်ခံသည်။ |
| `legacy_peer.py` | မပြောင်းလဲထားသော 2025-11-25 ဆာဗာ။ `--discover-error` မည်သို့ဖြေဆိုမည်ကို ရွေးချယ်သည် `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`သို့မဟုတ် `silent`. |
| `broken_peer.py` | တစ်ခါမျှ အဖြေမပေးသော peer (`--mode silent`) သို့မဟုတ် JSON မဟုတ်သောအရာကို ရေးသားသော peer (`--mode garbage`). |
| `auth_error_peer.py` | တင်းကျပ်သော 2026-07-28 peer ဖြစ်ပြီး၊ `WEATHER_TOKEN=let-me-in` သတ်မှတ်ထားခြင်းမရှိလျှင် -32010 ဖြင့် ခေါ်ဆိုမှုများကို ငြင်းပယ်သည်။ `--guard-discover` စမ်းသပ်စုံစမ်းမှုကိုလည်း ငြင်းပယ်သည်။ |
| `http_peer.py` | 401၊ 403 သို့မဟုတ် ဗလာ 400 ဖြင့် စမ်းသပ်စုံစမ်းမှုကို ဖြေကြားသော ဒေသတွင်း Streamable HTTP peer။ စမ်းသပ်မှုများအတွက်သာ။ |
| `frozen_wire.py` | မပြောင်းလဲထားသော peer များအတွက် standard-library JSON-RPC အကူအညီပေးကိရိယာများ။ ၎င်းတို့သည် SDK ကို import မလုပ်သောကြောင့် အဆင့်မြှင့်ခြင်းက ၎င်းတို့၏ bytes များကို ပြောင်းလဲနိုင်မည်မဟုတ်ပါ။ |
| `probe_client.py` | မှတ်တမ်းတင်သည့် transport၊ fallback မူဝါဒနှင့် `prove_revision`. |
| `observe_learn.py` | ရွေးချယ်နိုင်ပြီး အတိအလင်းပြုလုပ်သည့် `--live` အများပြည်သူသုံး Learn endpoint ကို လေ့လာစောင့်ကြည့်ခြင်း—ရှာဖွေတွေ့ရှိမှု သို့မဟုတ် သီးခြားရွေးချယ်ထားသော legacy catalog စာရင်းကို ကြည့်ခြင်းသာဖြစ်ပြီး tool ခေါ်ဆိုမှု မဟုတ်ပါ။ |
| `traces/*.jsonl` | သတ်မှတ်ထားသည့် before၊ after နှင့် fallback မှတ်တမ်းများ။ |
| `test_migration.py` | ရက်စွဲပါ remote အထောက်အထားကို အဓိပ္ပာယ်ဖော်ခြင်း အပါအဝင် offline စမ်းသပ်မှု 25 ခု။ |

## လုပ်ဆောင်ရန်

peer တစ်ခုစီကို စမ်းကြည့်ပါ။ ပုံမှန် probe timeout သည် 10 စက္ကန့်ဖြစ်သည်၊ အအေးစတင်သည့်
`MCPServer` စတင်ရန် စက္ကန့်အနည်းငယ် ကြာနိုင်သောကြောင့် ဖြစ်သည်။

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

မျှော်မှန်းထားသော output များကို အစဉ်လိုက်ဖော်ပြထားသည်—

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

ဒုတိယနှင့် စတုတ္ထ command များသည် exit code 1 ဖြင့် ပြီးဆုံးသည်။ `--trace my-run.jsonl` သို့
JSON Lines မှတ်တမ်းကို ဆက်လက်ထိန်းသိမ်းရန် မည်သည့် command မဆို ထည့်ပါ။

သတ်မှတ်ထားသော မှတ်တမ်းများကို ပြန်လည်ရေးသားရန် `python -W error probe_client.py --record-traces`.
output သည် byte အဆင့်တွင် တည်ငြိမ်သောကြောင့် `git diff traces` SDK သို့မဟုတ်
peer က wire ပေါ်တွင် ပေးပို့သည့်အရာကို ပြောင်းလဲမှသာ ဗလာမဟုတ်တော့ပါ။

ရွေးချယ်နိုင်သော [remote လေ့လာစောင့်ကြည့်မှုသည်](../../remote-observations/README.md) မပြောင်းလဲထားသော peer များကို
ရက်စွဲပါ အများပြည်သူသုံး endpoint နှင့် နှိုင်းယှဉ်ပြသည်။ ၎င်း၏ network command များတွင်
`--live`လိုအပ်သည်။ အောက်ပါစမ်းသပ်မှုများထဲမှ မည်သည့်စမ်းသပ်မှုမျှ ထိုဝန်ဆောင်မှုကို မဆက်သွယ်ပါ။

## အတည်ပြုရန်

```powershell
python -W error -m unittest -v test_migration
```

သို့မဟုတ် pytest ထည့်သွင်းထားလျှင်၊ `python -m pytest -q`။
`Ran 25 tests` နှင့် `OK`ကို မျှော်လင့်ပါ။
စမ်းသပ်မှုအစုံသည် 20–60 စက္ကန့်ခန့် ကြာပြီး အများစုမှာ peer process များ စတင်ချိန်ဖြစ်သည်။ peer တစ်ခုစီသည်
ဒေသတွင်းတွင် လုပ်ဆောင်သောကြောင့် network မလိုအပ်ပါ။ အသံတိတ်နေသော peer ကို စောင့်သည့် စမ်းသပ်မှုများတွင်
စမ်းသပ်မှုက သတ်မှတ်ပေးထားသော 0.5 စက္ကန့် timeout ကို အသုံးပြုသည်၊ sleep လုပ်ခြင်း မရှိပါ။

| စမ်းသပ်မှု | သက်သေပြသည့်အချက် |
| --- | --- |
| `test_discover_success_runs_modern` | (a) တစ်ခု `DiscoverResult` သည် 2026-07-28 ကို ရွေးချယ်ပြီး tool အသုံးမပြုမီ ပေးပို့သည့် တစ်ခုတည်းသော request မှာ `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) အသိအမှတ်ပြုထားသော `-32022` နှင့်အတူ `data.supported` အပြန်အလှန်သဘောတူထားသော ဗားရှင်းဖြင့် တစ်ကြိမ်ပြန်ကြိုးစားပြီး `initialize`ကို မည်သည့်အခါမျှ မပို့ပါ။ ၎င်းကို SDK peer နှင့် တင်းကျပ်သော peer တို့တွင် စမ်းသပ်ထားသည်။ |
| `test_no_mutual_version_never_falls_back` | (b) တစ်ခု `-32022` အပြန်အလှန်သဘောတူထားသော ဗားရှင်းမရှိလျှင် `NoMutualVersionError`ကို ဖြစ်စေပြီး fallback မလုပ်ပါ။ |
| `test_other_modern_errors_never_fall_back` | `-32020` နှင့် `-32021` တို့က peer သည် ခေတ်မီကြောင်း သက်သေပြသဖြင့် fallback ကို ဘယ်တော့မျှ မဖြစ်စေပါ။ |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601၊ -32602၊ -32000 နှင့် ရှာဖွေတွေ့ရှိမှုမဟုတ်သော ရလဒ်တို့အားလုံးတွင် fallback လုပ်သည်၊ ထို့ကြောင့် fallback ကို error code တစ်ခုတည်းအပေါ် မူတည်ထားခြင်း မဟုတ်ပါ။ |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) ထည့်သွင်းပေးထားသော timeout အတွင်း အဖြေမရလျှင် ခွင့်ပြုထားသည့်အခါ fallback လုပ်ပြီး၊ မဟုတ်လျှင် ငြင်းပယ်သည်။ |
| `test_dead_peer_fails_within_the_bound` | စမ်းသပ်စုံစမ်းမှုကိုလည်း မဖြေဘဲ၊ `initialize` ဖြစ်သော peer သည် သတ်မှတ်ထားသော အချိန်အတွင်း မပြီးဆုံးဘဲ၊ မှတ်တမ်းတွင် အတည်ပြုနိုင်သည့် သက်သေ မရှိပါ။ |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | တိတ်တဆိတ် ဗားရှင်းလျှော့ချခြင်းကို စမ်းသပ်မှုက မအောင်မြင်စေပါ။ 2026-07-28 ကို လိုအပ်သော client သည် `DowngradeRefusedError`ကို ဖြစ်စေပြီး `require_modern` ကို ဖြစ်စေသည်။ `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` probe မပို့ပါ။ အဟောင်း peer သည် `tools/call`ကို လုပ်ဆောင်ပြီး SDK က အဖြေကို ငြင်းပယ်ကာ မှတ်တမ်းစစ်ဆေးမှုက ၎င်းကို ဖော်ထုတ်သည်။ |
| `test_permission_error_on_the_probe_never_falls_back` | စမ်းသပ်စုံစမ်းမှုတွင် -32010 ခွင့်ပြုချက်အမှား ရှိခြင်းသည် ဘယ်တော့မျှ `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | ကို မဖြစ်စေပါ။ ခေတ်မီစနစ်တွင် ငြင်းပယ်ခံရသော ခေါ်ဆိုမှုသည် မအောင်မြင်ခြင်းဖြစ်ပြီး ဗားရှင်းလျှော့ချရန် အကြောင်းပြချက် မဟုတ်ပါ။ token ဖြင့် ထိုခေါ်ဆိုမှုကို အောင်မြင်စွာ လုပ်ဆောင်နိုင်သည်။ |
| `test_http_401_and_403_never_trigger_downgrade` | စမ်းသပ်စုံစမ်းမှုတွင် HTTP 401 နှင့် 403 ရပါက `PermissionDeniedError` legacy ကို ခွင့်ပြုထားသည့်အခါတွင်ပင် အမှားအဖြစ် ပြသည်။ |
| `test_http_empty_400_falls_back_only_when_allowed` | ဗလာ HTTP 400 သည် legacy အထောက်အထားဖြစ်သောကြောင့် ခွင့်ပြုထားသည့်အခါမှသာ fallback လုပ်သည်။ |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | ဤ lab ၏ မူဝါဒသည် အဘယ်ကြောင့် ပိုမိုတင်းကျပ်ကြောင်း မှတ်တမ်းတင်ထားသည်။ SDK 2.3.0 သည် `mode="auto"` ရိုးရိုး 401 တစ်ခုတည်းဖြင့် ဗားရှင်းလျှော့ချသည်။ |
| `test_structured_content_matches_the_output_schema` | `structuredContent` ကြော်ငြာထားသော `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | နှင့် ကိုက်ညီမှုကို အတည်ပြုသည်။ အနုတ်လက္ခဏာဖြစ်ရပ်။ schema ကို ချိုးဖောက်သော အကြောင်းအရာကို ခေတ်နှစ်ခုစလုံးတွင် ငြင်းပယ်သည်။ |
| `test_unsupported_feature_is_reported_not_failed` | လိုအပ်သော စွမ်းရည် သို့မဟုတ် tool မရှိလျှင် `unsupported` အဖြစ် အစီရင်ခံပြီး ဘာမျှ မပို့ပါ။ |
| `test_committed_traces_prove_old_and_new` | သတ်မှတ်ထားသော မှတ်တမ်းများက 2025-11-25 ကို (မတိုင်မီ), 2026-07-28 (ပြီးနောက်)နှင့် ရည်ရွယ်ချက်ရှိရှိ fallback လုပ်ထားခြင်းကို သက်သေပြသည်။ |
| `test_fresh_captures_match_the_committed_traces` | အသစ်ရိုက်ကူးထားသော မှတ်တမ်းသည် သတ်မှတ်ထားသော မှတ်တမ်းနှင့် တူညီသဖြင့် wire ပေါ်မှ အပြောင်းအလဲကို တိတ်တဆိတ် ဖြစ်စေပါက CI မအောင်မြင်ပါ။ |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` တွင် `float` ပါရာမီတာကို မှတ်ပုံတင်သည့်အခါ `InvalidSignature` ကို ဖြစ်စေသည်။ |
| `test_observer_refuses_legacy_without_sending_initialize` | ခေတ်မီစနစ်ကို လေ့လာစောင့်ကြည့်မှု မအောင်မြင်ပါက legacy handshake ကို တိတ်တဆိတ် စတင်ခြင်း မရှိပါ။ |
| `test_explicit_legacy_observer_lists_without_calling_tools` | သီးခြား legacy ကို ရွေးချယ်အသုံးပြုခြင်းသည် ညှိနှိုင်းထားသော revision ကို မှတ်တမ်းတင်ပြီး tool ကို မလုပ်ဆောင်ဘဲ catalog စာမျက်နှာတစ်ခုကို စာရင်းပြုစုသည်။ |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 နှင့် 403 တို့သည် အောင်မြင်သော compatibility လေ့လာမှု မဟုတ်ဘဲ အမှားများအဖြစ် ဆက်ရှိသည်။ |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | ကို ချန်လှပ်ထားပါက `--live` network ချိတ်ဆက်မှု သို့မဟုတ် output ဖိုင်တစ်ခုမျှ မဖြစ်ပေါ်မီ မအောင်မြင်ပါ။ |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | ရက်စွဲပါ Learn မှတ်တမ်းများသည် ဇူလိုင်လ wire အထောက်အထားစစ်ဆေးမှုကို အောင်မြင်နိုင်မည်မဟုတ်ပါ။ |

ဤဖိုဒါကို compile-check လုပ်ရန် `python -m compileall -q .`.

သို့ ပြန်သွားပါ၊ [သင်ခန်းစာအကျဉ်းချုပ်](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
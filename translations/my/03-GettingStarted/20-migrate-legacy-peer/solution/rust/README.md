# Rust တွင် ရွယ်တူဟောင်းကို စမ်းသပ်ခြင်း

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤ Cargo ပရောဂျက်သည် သင်ခန်းစာ၏ ရွယ်တူဟောင်း/နှင့် ရွယ်တူအသစ် စမ်းသပ်မှုကို
တရားဝင် Rust SDK၊ `rmcp` 3.12.1 ဖြင့် လုပ်ဆောင်သည်။ စမ်းသပ်မှုများသည် အေးခဲထားသော Python ရွယ်တူများကို
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)တွင် စတင်ကာ rmcp lifecycle မုဒ်တစ်ခုစီဖြင့် ချိတ်ဆက်ပြီး မှတ်တမ်းတင်သည်
JSON-RPC မက်ဆေ့ချ်တိုင်းကို။ မည်သည့် revision အလုပ်လုပ်ခဲ့သည်ကို သက်သေပြပြီး၊ တိတ်တဆိတ်
အဆင့်လျှော့ချမှုဖြစ်ပါက စမ်းသပ်မှုကို မအောင်မြင်စေကာ၊ မပံ့ပိုးသော feature ကို မအောင်မြင်မှုနှင့် ခွဲခြားဖော်ပြသည်။
ကို ဖတ်ပါ [သင်ခန်းစာ](../../README.md) နှင့်
[Rust ပြောင်းရွှေ့မှုကတ်](../../cards/rust.md) ကို ဦးစွာဖတ်ပါ။

## လိုအပ်ချက်များ

- Rust 1.100.1 (edition 2024၊ `rust-version = "1.100"`)။ crate သည်
  `rmcp = "=3.12.1"`ကို သတ်မှတ်ထားပြီး `Cargo.lock` ကို commit လုပ်ထားသဖြင့် အမြဲတမ်း
  `--locked`.
- Python 3.13 ကို `PATH` အဖြစ် `python`အသုံးပြုပါ။ ရွယ်တူများသည် standard library ကိုသာ အသုံးပြုသောကြောင့်
  ထည့်သွင်းစရာ မလိုပါ။ အခြား interpreter ကို အသုံးပြုရန် `PYTHON`
  environment variable ကို ၎င်း၏လမ်းကြောင်းအဖြစ် သတ်မှတ်ပါ။

HTTP စမ်းသပ်မှုများသည် TLS မပါသော rmcp ၏ reqwest transport ကို အသုံးပြုသဖြင့် build အတွက်
C compiler မလိုအပ်ပါ။ Windows GNU toolchain တွင်
[Windows GNU toolchain မှတ်စုများ](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
သင်ခန်းစာ 17 မှ လိုက်နာပါ။

## စမ်းသပ်မှုများကို လုပ်ဆောင်ပါ

ဤဖိုလ်ဒါမှ

```powershell
cargo test --locked
```

စမ်းသပ်မှု binary တစ်ခုစီအတွက် ရလဒ်စာကြောင်း လေးကြောင်းကို မျှော်လင့်ပါ။

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` သည် ၁၃ စက္ကန့်ခန့် ကြာသည်၊ အကြောင်းမှာ `Auto` သည် ၁၀ စက္ကန့် စောင့်သောကြောင့်ဖြစ်သည်
တိတ်ဆိတ်နေသော ရွယ်တူကို fallback မလုပ်မီ။ စတင်လုပ်ဆောင်မှုတိုင်းတွင် အချိန်ကန့်သတ်ချက်ရှိသည်၊
ထို့ကြောင့် ပျက်နေသော ရွယ်တူသည် စမ်းသပ်မှုကို ချိတ်မိစေမည့်အစား မအောင်မြင်စေသည်။

## ပရောဂျက်တွင် ပါဝင်သောအရာများ

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) တွင် အကူအညီပေးသည့် လုပ်ဆောင်ချက်များ ပါဝင်သည်။ ၎င်းတို့သည်
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` သည် rmcp client transport မည်သည့်အမျိုးအစားကိုမဆို ထုပ်ပိုးကာ မက်ဆေ့ချ်တစ်ခုစီကို
    `Trace`ထဲသို့ မှတ်တမ်းရေးသည်၊ Python trace များနှင့် `{"dir", "message"}` ပုံစံတူဖြင့်။
  - `connect` သည် `serve_with_lifecycle` အတွင်းရှိ `tokio::time::timeout`.
  - `refuse_downgrade` rmcp က 2026-07-28 ကို ရွေးချယ်ထားခြင်းမရှိပါက မအောင်မြင်ပါ။
  - `prove_revision` နှင့် `require_modern` trace တစ်ခုတည်းကိုကြည့်၍ မည်သည့်
    revision အလုပ်လုပ်ခဲ့သည်ကို ဆုံးဖြတ်သည်။
  - `try_tool` နှင့် `try_resources` သည် `ok`, `unsupported`ကို ပြန်ပေးသည်၊ သို့မဟုတ် `failed`.
  - `check_output` သည် `structuredContent` tool ၏
    `outputSchema`နှင့် နှိုင်းယှဉ်စစ်ဆေးသည်။ ၎င်းတွင် `type`, `properties`, `required`နှင့် `items`,
    ပါဝင်ပြီး၊ ဤသင်ခန်းစာ၏ tool အတွက် လုံလောက်သည်။ ထုတ်လုပ်မှုတွင် JSON Schema validator အပြည့်အစုံကို
    အသုံးပြုပါ။
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) သည် `Discover` နှင့် `Auto`
  တို့က revision တစ်ခုကို ရွေးချယ်ပုံကို ဖော်ပြသည်။
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) သည် Streamable HTTP အဖြေများကို ဖော်ပြသည်။
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) သည် မပံ့ပိုးသော နှင့် မအောင်မြင်သော
  ရလဒ်များနှင့် output schema ကို ဖော်ပြသည်။

ရွယ်တူများမှာ

| ရွယ်တူ | အပြုအမူ |
| --- | --- |
| `auth_error_peer.py` ပါဝင်သော `WEATHER_TOKEN=let-me-in` | တင်းကျပ်သော 2026-07-28 server ဖြစ်သည်။ ၎င်းသည် `initialize` မပါလျှင် `-32022`ကို ငြင်းပယ်သည်။ token မရှိပါက `get_forecast` ကို ပြန်ပေးသည် `-32010`. |
| `legacy_peer.py --discover-error <reply>` | သာရှိသော အေးခဲထားသည့် 2025-11-25 server `tools` စွမ်းဆောင်ရည်။ `<reply>` ၎င်းက မည်သို့ဖြေကြားမည်ကို သတ်မှတ်ပေးသည် `server/discover`. |
| `broken_peer.py --mode silent` | တောင်းဆိုမှုများကို ဖတ်ပြီး မည်သည့်အခါမျှ အဖြေမပေးပါ။ |
| `http_peer.py --discover-status <status>` | ကို ဖြေကြားသော အေးခဲထားသည့် 2025-11-25 Streamable HTTP server `server/discover` ဖြင့် `<status>`. |

## စမ်းသပ်မှုတစ်ခုစီက သက်သေပြသည့်အရာ

| စမ်းသပ်မှု | သက်သေပြသည့်အရာ | သတ်မှတ်ချက်စည်းမျဉ်း |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` က 2026-07-28 ကို ရွေးချယ်သည်။ wire ပေါ်တွင် `server/discover`, `tools/list`, `tools/call`ပါဝင်ပြီး `initialize`. `get_forecast` သည် `structuredContent` နှင့် ကိုက်ညီသော `outputSchema`ပါဝင်ကာ `require_modern` trace ကို လက်ခံသည်။ | ခေတ်နှစ်မျိုးစလုံးကို ကိုင်တွယ်နိုင်သော client တစ်ခုသည် "**သင့်သည်** ဖြင့် စမ်းသပ် `server/discover` အခြား request တစ်ခုခု မပို့မီ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | နှင့် ယှဉ်လျှင် `-32601`, `-32602`ပါဝင်ကာ `-32000`, `Discover` သာ ပို့ပြီးနောက် peer ၏ error ကို ပြန်ပေးသည် `server/discover`. `Auto` သည် `initialize` ကို 2025-11-25 အဖြစ် စမ်းသပ်ပြီး 2025-11-25 ကို ရွေးချယ်ကာ `refuse_downgrade` ကို ဖမ်းယူသည်။ `{}` ရလဒ်တစ်ခုက မုဒ်နှစ်ခုလုံးကို `ExpectedInitResult`ဖြင့် ရပ်တန့်စေသည်။ ခေတ်သစ် peer နှင့်ယှဉ်လျှင် `Auto` သည်လည်း 2026-07-28 ကို ရွေးချယ်သည်။ | "Fallback ကို **မ** error code တစ်ခုတည်းအပေါ် မူတည်စေရ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))။ ခေတ်သစ်သာအသုံးပြုသော client သည် အဟောင်း server နှင့်ချိတ်ဆက်ပါက မအောင်မြင်ပါ။ "stdio တွင် client များသည် **သင့်** ကို ဦးစွာပို့ပြီး တိကျစွာ မအောင်မြင်စေရန်၊ ထို့နောက် client က အသုံးပြုသူထံ လုပ်ဆောင်နိုင်သော error ကို ဖော်ပြရမည်" `server/discover` ဦးစွာ ပို့သင့်သည် ([ဗားရှင်းသတ်မှတ်ခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | မရှိပါက `legacy_version`၏ fallback သည် `initialize` ကို တောင်းဆိုသည်၊ ၎င်းသည် `ClientConfig` ဗားရှင်းဖြစ်သည်။ အဟောင်း peer သည် 2025-11-25 ကို ဆက်လက်ဖြေကြားသည်။ | SDK အပြုအမူ။ ကြည့်ရန် [ကတ်](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | trace guard သည် tool ခေါ်ဆိုမှု အောင်မြင်ခဲ့သော်လည်း 2025-11-25 trace ကို ပယ်ချသည်။ မအောင်မြင်သော `Discover` တစ်ခုက သက်သေမပြနိုင်သေးသော trace ကို ချန်ထားပြီး guard က ၎င်းကိုလည်း ပယ်ချသည်။ | တူညီသော versioning စည်းမျဉ်းဖြစ်သည်။ လုပ်ဆောင်နိုင်သော error ကို ဖော်ပြပါ၊ တိတ်တဆိတ် ဆက်လက်မလုပ်ဆောင်ပါနှင့်။ |
| `silent_peers_are_bounded` | `Auto` သည် ၁၀ စက္ကန့်ကြာ တိတ်ဆိတ်နေပြီးနောက် fallback လုပ်သည်။ `Discover` သည် သူ့အလိုလို ဘယ်တော့မျှ ပြန်မလာသဖြင့် ခေါ်ဆိုသူ၏ ကန့်သတ်ချက်က (ဤနေရာတွင် ၃ စက္ကန့်) ၎င်းကို ရပ်တန့်စေသည်။ `Auto` fallback လုပ်ပြီးနောက် ၎င်းသည် `initialize` တွင် ၎င်း၏ကိုယ်ပိုင်ကန့်သတ်ချက်မရှိဘဲ စောင့်နေသဖြင့် သေဆုံးနေသော peer ကို ခေါ်ဆိုသူ၏ ကန့်သတ်ချက်ကသာ ရပ်တန့်စေသည် (ဤနေရာတွင် ၁၃ စက္ကန့်). | "သင့်လျော်သော timeout အတွင်း မတုံ့ပြန်သော" peer သည် အဟောင်းဖြစ်သည် ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | ရှိ 401 သို့မဟုတ် 403 သည် `server/discover` မုဒ်နှစ်ခုလုံးကို ရပ်တန့်စေပြီး `WWW-Authenticate` challenge ကို `auth_challenge()`မှ ရရှိသည်။ မည်သည့်အရာမျှ မပို့ပါ `initialize`. | 401 နှင့် 403 သည် [အခွင့်အာဏာစစ်ဆေးခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)မှ ဖြစ်ပြီး versioning ကြောင့်မဟုတ်သဖြင့် ခေတ်သတ်မှတ်သည့် သက်သေမဟုတ်ပါ (သင်ခန်းစာ၏ မူဝါဒအရ). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp သည် ဗလာ 400 ကို `-32600`. `Discover` အဖြစ် ပြောင်းလဲပေးသည်။ `Auto` သည် 2025-11-25 သို့ fallback လုပ်သည်။ | ခေတ်နှစ်မျိုးလုံးကို ကိုင်တွယ်နိုင်သော client တစ်ခုသည် "**လုပ်နိုင်သည်** ခေတ်သစ် request ကို ဦးစွာစမ်းသပ်ခြင်းဖြင့် server သည် မည်သည့်ခေတ်ကို အသုံးပြုကြောင်း သိရှိနိုင်သည်။ `400 Bad Request`တွင် client သည် **သင့်သည်** fallback မလုပ်မီ response body ကို စစ်ဆေးရန်" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | အဟောင်း peer တွင် `resources` စွမ်းဆောင်ရည် မရှိသကဲ့သို့ `get_alerts` tool လည်း မရှိပါ။ နှစ်ခုစလုံးသည် `unsupported`ဖြစ်ပြီး wire တွင် `resources/list` တစ်ခုတည်းသာ ပါဝင်သည် `tools/call`အတွက် `get_forecast`. | နှစ်ဖက်စလုံးသည် **မဖြစ်မနေ** "အောင်မြင်စွာ ညှိနှိုင်းသဘောတူထားသော စွမ်းဆောင်ရည်များကိုသာ အသုံးပြုပါ" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token မရှိပါက `get_forecast` သည် `-32010`ကို ပြန်ပေးသည်။ ရလဒ်မှာ `failed`ဖြစ်ပြီး client သည် 2026-07-28 တွင် ဆက်လက်ရှိနေကာ မည်သည့်အရာမျှ မပို့ပါ `initialize`မုဒ်နှစ်ခုစလုံးတွင်။ | probe တစ်ခုတည်းကသာ ခေတ်ကို ဆုံးဖြတ်သည်။ ခေါ်ဆိုမှု မအောင်မြင်ခြင်းသည် စုံစမ်းစစ်ဆေးရန် ပျက်ကွက်ခြင်းဖြစ်သည် (သင်ခန်းစာ၏ မူဝါဒအရ). |
| `a_guarded_discover_fails_both_modes` | peer က `server/discover` ကို ငြင်းပယ်သောအခါ `-32010`, `Discover` သည် `-32010`. `Auto` ကို အဟောင်းအဖြစ် သတ်မှတ်ကာ `initialize`ကို ပို့ပြီး `LegacyFallbackFailed` ကို ပြန်ပေးသည် `-32010` နှင့် တင်းကျပ်သော peer ၏ `-32022`. | အသိအမှတ်ပြုထားသော ခေတ်သစ် error မဟုတ်သည့် မည်သည့်အရာမဆို "အဟောင်း server ကို သတ်မှတ်ဖော်ထုတ်သည်" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))။ သင်ခန်းစာ၏ မူဝါဒအရ ခွင့်ပြုချက်ဆိုင်ရာ error ဖြစ်လျှင် fallback မလုပ်ပါ။ Rust တွင် ၎င်းအတွက် `Discover` ကို အသုံးပြုပါ။ |
| `output_that_breaks_the_schema_is_a_failure` | ရှိသောအခါ `--bad-output`၏ `call_tool` သည် မမှန်ကန်သော `structuredContent` ကို အောင်မြင်မှုအဖြစ် ပြန်ပေးသည်။ `try_tool` သည် `failed`ကို ခေတ်နှစ်မျိုးစလုံးတွင် အစီရင်ခံသည်။ | "Server များသည် **မဖြစ်မနေ** ဤ schema နှင့် ကိုက်ညီသော ဖွဲ့စည်းပုံပါ ရလဒ်များကို ပေးရမည်။ Client များသည် **သင့်** ဖွဲ့စည်းပုံပါ ရလဒ်များကို ဤ schema နှင့် နှိုင်းယှဉ်စစ်ဆေးရန်" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ထဲရှိ unit test နှစ်ခုသည် `src/lib.rs` ကို စစ်ဆေးသည် `check_output` နှင့်
`prove_revision` 2026-07-28 `_meta` ဗားရှင်းမပါသော request ကို သတ်မှတ်ဖော်ပြသည်

## rmcp က ဘာလုပ်ပေးပြီး ဘာမလုပ်ပေးသလဲ

ဤအပြုအမူများကို rmcp 3.12.1 တွင် ကျွန်ုပ်တို့ တွေ့ရှိခဲ့သည်။ source လိုင်းများကို
[Rust ပြောင်းရွှေ့မှုကတ်](../../cards/rust.md).

- `Discover` သည် fallback လုံးဝမလုပ်ပါ။ peer ၏ error ကို ပြန်ပေးပြီး ၎င်းတွင် ကိုယ်ပိုင်
  timeout မရှိပါ။
- `Auto` သည် ခေတ်သစ်
  error များ `-32022`, `-32021`နှင့် `-32020`တို့မှအပ probe အတွက် မည်သည့် JSON-RPC error မဆို ဖြစ်သည့်အခါ fallback လုပ်သည်။ စမ်းသပ်မှုများက ၎င်းကို `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)တွင်လည်းကောင်း `-32010`တွင်လည်းကောင်း ပြသသည်။ ထို့အပြင်
  စက္ကန့် ၁၀ ကြာ တိတ်ဆိတ်နေပြီးနောက်လည်း fallback လုပ်သည်။ ထို timeout ကို ပြင်ဆင်၍မရပါ။
- ပြီးနောက် `Auto` သည် fallback လုပ်သည့်အခါ `initialize` request တွင် timeout မရှိပါ။
  ဖြင့် `tokio::time::timeout` မုဒ်နှစ်ခုစလုံးတွင် startup ကို ထုပ်ပိုးကန့်သတ်ပါ။
- သည် `DiscoverResult`ကဲ့သို့သော `{}`မဟုတ်သည့် အောင်မြင်မှုတစ်ခုက မုဒ်နှစ်ခုစလုံးကို ရပ်တန့်စေသည်
  ဖြင့် `ExpectedInitResult`။ သင်ခန်းစာ၏ stdio ဇယားအရ ထိုအဖြေကို အဟောင်းအဖြစ် သတ်မှတ်သည်၊ ထို့ကြောင့်
  သည် `Auto` သင်ခန်းစာအရ fallback လုပ်ခွင့်ရှိသော်လည်း ထိုအခါတွင် fallback မလုပ်ပါ။
- HTTP ဖြင့်ဆိုလျှင် 401 သို့မဟုတ် 403 သည် transport error အဖြစ် ဆက်ရှိနေသဖြင့် `Auto` သည်
  အဆင့်မလျှော့ချပါ။ `auth_challenge()` သည် `WWW-Authenticate` နှစ်ခုစလုံးအတွက် တန်ဖိုးကို ပြန်ပေးသော်လည်း
  က `is_authorization_required()` သည် `true` 401 အတွက်သာ ဖြစ်သည်။
- rmcp သည် `structuredContent` နှင့် နှိုင်းယှဉ်စစ်ဆေးခြင်းကို `outputSchema` ရှိ
  client တွင် မလုပ်ပါ။ `try_tool` လုပ်သကဲ့သို့ သင်ကိုယ်တိုင် စစ်ဆေးပါ။

## အတည်မပြုရသေး

- **အခြား platform များ.** ကျွန်ုပ်တို့သည် စမ်းသပ်မှုများကို
  `x86_64-pc-windows-gnu` toolchain ပါသော Windows တွင်သာ လုပ်ဆောင်ခဲ့သည်။ Linux၊ macOS နှင့် MSVC build များကို
  မလုပ်ဆောင်ခဲ့ပါ။
- **ဖော်မတ်ပြင်ဆင်ခြင်းနှင့် lint များ.** `rustfmt` နှင့် `clippy` ကို
  စမ်းသပ်အတည်ပြုရေး toolchain တွင် ထည့်သွင်းထားခြင်းမရှိသဖြင့် `cargo fmt --check` နှင့် `cargo clippy` ကို
  မလုပ်ဆောင်ခဲ့ပါ။
- **မပါဝင်သည့်အရာများ.** စမ်းသပ်မှုများသည် `-32022` ပြန်လည်ကြိုးစားမှု၊
  `-32020` သို့မဟုတ် `-32021` probe အတွက် MRTR `input_required` အလှည့်များ၊ သို့မဟုတ်
  Tasks extension ကို မစမ်းသပ်ထားပါ။ ဤသင်ခန်းစာတွင် အေးခဲထားသော peer မည်သည့်ခုကမျှ ထိုအဖြေများကို မထုတ်ပေးပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
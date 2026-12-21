# စွမ်းဆောင်ရည်ဇယား - ဘာသာစကားတစ်ခုချင်းစီက သက်သေပြထားသည့်အရာများ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤစာမျက်နှာတွင် MCP `2026-07-28` အပြုအမူများအနက် မည်သည့်အရာများကို ဤသင်တန်းက ဘာသာစကားတစ်ခုချင်းစီတွင်
မည်သို့ သက်သေပြထားသည်ကို ဖော်ပြထားသည်။ အကွက်တစ်ခုစီသည် အောက်ပါတို့အနက် တစ်ခုဖြစ်သည်-

- **စမ်းသပ်ထားသည်**: နမူနာ CI တွင် စမ်းသပ်မှုတစ်ခုက ဤအပြုအမူကို လုပ်ဆောင်ပြီး မျှော်မှန်းထားသည့်
  အကြောင်းရင်းကြောင့် မအောင်မြင်သည်။ အကွက်တွင် စမ်းသပ်မှုအမည်ကို ဖော်ပြထားသည်။
- **မပံ့ပိုးနိုင်ဟု မျှော်မှန်းထားသည်**: ပုံသေသတ်မှတ်ထားသော SDK တွင် ဤအင်္ဂါရပ် မပါဝင်ပါ။ ၎င်းသည်
  သိရှိထားသော ကန့်သတ်ချက်ဖြစ်ပြီး ချို့ယွင်းချက် မဟုတ်ပါ။
- **မတည်ဆောက်ရသေး**: ဤတွဲစပ်မှုအတွက် သင်တန်းတွင် နမူနာမရှိပါ။ အကွက်တွင်
  အကြောင်းရင်းကို ဖော်ပြထားသည်။
- **အတည်မပြုရသေး**: နမူနာ သို့မဟုတ် ကုဒ်အပိုင်းရှိသော်လည်း ဤ repository တွင် မည်သည့်စမ်းသပ်မှုကမျှ
  ဤအပြုအမူကို မလုပ်ဆောင်ပါ။ အကွက်တွင် အကြောင်းရင်းကို ဖော်ပြထားသည်။

Go သည် ကိုးကားရန်အတွက်သာ ကော်လံဖြစ်သည်။ သင်တန်းတွင် Go လမ်းကြောင်းမရှိသောကြောင့် Go အကွက်များကို
အကဲဖြတ်မထားပါ။ ကြည့်ပါ- [Go နှင့် Ruby ဆိုင်ရာ ကိုးကားမှတ်စုများ](cards/reference-go-ruby.md).

2026-12-05 တွင် အောက်ပါတို့ရှိ သတ်မှတ်ဗားရှင်းများကို အခြေခံ၍ နောက်ဆုံးစစ်ဆေးခဲ့သည်- [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0၊ Node adapter 2.1.2 ပါသော TypeScript 2.4.0၊ C# 2.4.1၊ Java
2.2.0 နှင့် Rust `rmcp` 3.12.1။ “စမ်းသပ်ထားသည်” အကွက်အားလုံးသည် 2026-12-04
နှင့် 2026-12-05 တို့တွင် စက်တွင်းနမူနာ CI လုပ်ဆောင်မှု၌ အောင်မြင်ခဲ့သည်။

> [!IMPORTANT]
> ဤဇယားသည် အကွက်တိုင်းအတွက် အာမခံချက်မပေးပါ။ Java 2.2.0 ၏ ခေတ်မီ API တွင် Tasks
> ပံ့ပိုးမှုမရှိပါ။ hosted Foundry endpoint နှစ်ခုကလည်း wire revision ကို အတည်ပြုမပေးပါ။ ထို့ပြင်
> သင်တန်းတွင် Go module မရှိပါ။ ဤစာမျက်နှာကို အမည်တပ်ထားသော တည်ငြိမ်သည့်
> MCP revision တစ်ခုအပေါ်တွင်သာ အခြေခံ၍ ပြန်လည်သတ်မှတ်ပါ။

## အဓိက ပရိုတိုကော

| အပြုအမူ | Python | TypeScript | C# | Java | Rust | Go (ကိုးကားရန်) |
| --- | --- | --- | --- | --- | --- | --- |
| အဆင့်ကိုးဆင့်ပါ wire transcript ကို မျှဝေထားသည်- ရှာဖွေမှု၊ `_meta`, `-32022`, `tools/list` ပထမဆုံး ခေတ်မီ request အဖြစ်၊ identity ကို ရွေးချယ်နိုင်သည် | စမ်းသပ်ထားသည်- [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) နှင့် `solution/python` | စမ်းသပ်ထားသည်- `npm test` လုပ်ဆောင်သည် `test_transcript.py` နှင့် `solution/typescript` | စမ်းသပ်ထားသည်- `test_transcript.py` နှင့် `solution/dotnet` | စမ်းသပ်ထားသည်- `test_transcript.py` နှင့် `solution/java` | စမ်းသပ်ထားသည်- `test_transcript.py` နှင့် `solution/rust` | ကိုးကားရန်သာ |
| ပုံတူစနစ်များတစ်လျှောက် ခေါ်ဆိုသူနှင့် ချိတ်ဆက်ထားသည့် stateless handle များ (M1) | စမ်းသပ်ထားသည်- [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | တူညီသော script ကို အသုံးပြု၍ စမ်းသပ်ထားသည်- `npm test` | တူညီသော script ကို အသုံးပြု၍ စမ်းသပ်ထားသည်- `solution/dotnet` | စမ်းသပ်ထားသည်- `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | စမ်းသပ်ထားသည်- `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | ကိုးကားရန်သာ |
| stdio တွင် request တစ်ခုချင်းစီအလိုက် ဗားရှင်းစစ်ဆေးခြင်း (M2) | စမ်းသပ်ထားသည်- `17 test_protocol.py` | အညွှန်းတပ်ထားသော ယာယီဖြေရှင်းနည်းဖြင့် စမ်းသပ်ထားသည်- SDK 2.4.0 သည် `serveStdio` ပထမဆုံး request ကိုသာ စစ်ဆေးသည်။ ကြည့်ပါ- [TypeScript ကတ်](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | စမ်းသပ်ထားသည်- `17 test_protocol.py` | စမ်းသပ်ထားသည်- `17 test_protocol.py` | စမ်းသပ်ထားသည်- `17 test_protocol.py` | ကိုးကားရန်သာ |
| SDK client က revision ကို ပုံသေသတ်မှတ်ထားသည် (`ProtocolVersion`, null ဖြစ်နိုင်သော ဖွဲ့စည်းပုံကျ output၊ မှတ်ချက်ပါသော အကြောင်းအရာ) | စမ်းသပ်ထားသည်- [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | စမ်းသပ်ထားသည်- [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | စမ်းသပ်ထားသည်- [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | အတည်မပြုရသေး- Java ကတ်တွင် ခေတ်မီ client ကို ပြထားသော်လည်း server နှင့် URL client တို့ကိုသာ စမ်းသပ်ထားသည် | စမ်းသပ်ထားသည်- `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | ကိုးကားရန်သာ |
| peer အဟောင်းသို့ ပြန်လည်အသုံးပြုခြင်း၊ တိတ်တဆိတ် အဆင့်လျှော့ချမှုကို တားဆီးခြင်း၊ မပံ့ပိုးခြင်းနှင့် မအောင်မြင်ခြင်းတို့ကို ခွဲခြားခြင်း (သင်ခန်းစာ 3.20) | စမ်းသပ်ထားသည်- [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), ရက်စွဲပါ အဝေးမှအထောက်အထား စစ်ဆေးမှုများအပါအဝင် စမ်းသပ်မှု 25 ခု | စမ်းသပ်ထားသည်- [`solution/typescript`](solution/typescript/README.md), 30 `node --test` ဖြစ်ရပ်များ၊ အဆင့်မလျှော့ဘဲ ပြီးဆုံးသည့် ခွင့်ပြုချက်အမှားနှင့် မှားယွင်းသော `structuredContent` | စမ်းသပ်ထားသည်- [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, စစ်ဆေးချက် 7 ခု။ SDK သည် stdio `-32010` စမ်းသပ်အမှားဖြစ်သည့်အခါ ပြန်လည်အသုံးပြုသောကြောင့် lab wrapper က ငြင်းပယ်သည် | စမ်းသပ်ထားသည်- [`solution/java`](solution/java/README.md), SDK 2.2.0 ၏ ခေတ်မီ API တွင် JUnit စမ်းသပ်မှု 19 ခု၊ အလိုအလျောက် ပြန်လည်အသုံးပြုမှုမရှိသဖြင့် အဆင့်လျှော့ချခြင်းကို တိတိကျကျ ရွေးချယ်ရပြီး တင်းကျပ်သော client က ထင်ရှားစွာ မအောင်မြင်ပါ | စမ်းသပ်ထားသည်- [`solution/rust`](solution/rust/README.md), 13 `cargo test` ဖြစ်ရပ်များ; `Discover` ငြင်းပယ်သည် `-32010`, `Auto` ပြန်လည်အသုံးပြုသည် | ကိုးကားရန်သာ |
| အထက်ပိုင်းစံနှုန်းနှင့် ကိုက်ညီမှု၊ `0.2.0-alpha.12` တွင် `c37eec8` | အခန်းကဏ္ဍနှစ်ခုစလုံးအတွက် လိုအပ်သော SDK client အခြေအနေ 32 ခုနှင့် အနုတ်လက္ခဏာ ထိန်းချုပ်မှုများကို [`conformance.yml`](../../../../.github/workflows/conformance.yml)တွင် စမ်းသပ်ထားသည်။ ကိုးကား fixture သည် 37 ခု အောင်မြင်သည်/အခြေခံသတ်မှတ်ချက်မပါဘဲ လိုအပ်သော server အခြေအနေ 37 ခု။ ဤအရာသည် canonical basket server ကို အတည်ပြုခြင်းမဟုတ်ပါ၊ ၎င်းတွင် အညွှန်းတပ်ထားသော စစ်ဆေးချက် 29 ခု ရှိနေဆဲဖြစ်သည် `not implemented in lesson scope`. [Client harness mock တစ်ခုကို legacy ဖြစ်ကြောင်း တိတိကျကျ ဖော်ပြထားသည်](../../.github/conformance/README.md#sdk-client-and-negative-client) | မတည်ဆောက်ရသေး- ဒီဇိုင်းအရ canonical ဘာသာစကားတစ်မျိုးသာ | မတည်ဆောက်ရသေး- ဒီဇိုင်းအရ canonical ဘာသာစကားတစ်မျိုးသာ | မတည်ဆောက်ရသေး- ဒီဇိုင်းအရ canonical ဘာသာစကားတစ်မျိုးသာ | မတည်ဆောက်ရသေး- ဒီဇိုင်းအရ canonical ဘာသာစကားတစ်မျိုးသာ | ကိုးကားရန်သာ |

## အပြန်အလှန်လုပ်ဆောင်မှုပုံစံများ

| အပြုအမူ | Python | TypeScript | C# | Java | Rust | Go (ကိုးကားရန်) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, request ID အသစ်၊ ဖုံးကွယ်ထားသော ချိတ်ဆက်အခြေအနေ (M7) | စမ်းသပ်ထားသည်- [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | စမ်းသပ်ထားသည်- `npm test` လုပ်ဆောင်သည် `18 test_protocol.py` | စမ်းသပ်ထားသည်- `18 test_protocol.py` နှင့် `solution/dotnet` | မတည်ဆောက်ရသေး- Java 3.18 နမူနာသည် URL-mode client သာဖြစ်သည် | မတည်ဆောက်ရသေး- Rust 3.18 နမူနာမရှိပါ။ [Rust ကတ်](cards/rust.md) MRTR ကို သိရှိသော response အမျိုးအစားများကို ဖော်ပြထားသည် | ကိုးကားရန်သာ |
| မသိရသော `resultType` ပယ်ချသည်; မပါရှိခြင်းသည် ယခင် peer များအတွက်သာ ပြီးဆုံးသည်ဟု ဆိုလိုသည် (M8) | စမ်းသပ်ထားသည်- [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | စမ်းသပ်ထားသည်- [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) တစ်ခုကို ပြန်လည်ရေးသားသည် `resultType` | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| URL-mode elicitation- တိကျသော ဦးတည်ရာ၊ သဘောတူညီချက်၊ ကြိုတင်ရယူခြင်းမရှိ၊ ရလဒ်အတွက် ပြန်စမ်းခြင်း (m11) | စမ်းသပ်ထားသည်- [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | စမ်းသပ်ထားသည် (client တူညီမှု): `UrlClientTest` နှင့် `parity_check.py` | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| `subscriptions/listen`: အတည်ပြုခြင်း၊ စစ်ထုတ်ခြင်း၊ ပြန်လည်နားထောင်ခြင်း၊ ပြန်ဖွင့်ခြင်းမရှိခြင်း၊ ခေါ်ဆိုမှု stream တွင် တိုးတက်မှု (M4, M9) | စမ်းသပ်ထားသည်- [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | မတည်ဆောက်ရသေး- တောင်းဆိုချက်အရ TS သို့မဟုတ် Python ဖြစ်ရမည် | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| ခွင့်ပြုချက်ဆိုင်ရာ context များအကြား သီးသန့် cache; `listChanged` တစ်ကြိမ်သာ invalidation လုပ်သည် (m5) | စမ်းသပ်ထားသည်- [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | စမ်းသပ်ထားသည်- [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |

## တိုးချဲ့မှုများ

| အပြုအမူ | Python | TypeScript | C# | Java | Rust | Go (ကိုးကားရန်) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (တည်ငြိမ်) စာသားဖြင့် အစားထိုးဖော်ပြချက်ပါရှိသည် | မတည်ဆောက်ရသေး | စမ်းသပ်ထားသည်- [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| Tasks (Beta): ရွေးချယ်ဖွင့်သုံးခြင်း၊ poll လုပ်ခြင်း၊ `tasks/update`, ပယ်ဖျက်ခြင်း၊ ခေါ်ဆိုသူနှင့် ချိတ်ဆက်ခြင်း၊ ပြန်လည်စတင်ခြင်း (M6) | စမ်းသပ်ထားသည်- [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | မတည်ဆောက်ရသေး | စမ်းသပ်ထားသည်- [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) နှင့် `ModelContextProtocol.Extensions.Tasks` | မပံ့ပိုးနိုင်ဟု မျှော်မှန်းထားသည်- Java SDK 2.2.0 ၏ ခေတ်မီ API တွင် Tasks မပါဝင်ပါ | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| တိုးချဲ့မှုပါရှိခြင်း၊ မပါရှိခြင်းတို့ဖြင့် extension negotiation လုပ်ခြင်း (m1) | စမ်းသပ်ထားသည်- `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | မတည်ဆောက်ရသေး | စမ်းသပ်ထားသည်- `SelfTest.cs` | မပံ့ပိုးနိုင်ဟု မျှော်မှန်းထားသည်- Java extension ကို စမ်းသပ်အသုံးပြုသည့်အရာ မရှိပါ | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| ဖြစ်ရပ်များ (Beta) ရွေးချယ်နိုင် | စမ်းသပ်ထားသည်- `test_events.py` | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| လုပ်ငန်းသုံးအဖွဲ့အစည်းက စီမံသည့် ခွင့်ပြုချက်နှင့် client credentials (တည်ငြိမ်) | စမ်းသပ်ထားသည်- [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | စမ်းသပ်ထားသည်- [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), core contract သာ | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |

## ပို့ဆောင်မှု၊ gateway နှင့် ခွင့်ပြုချက်

| အပြုအမူ | Python | TypeScript | C# | Java | Rust | Go (ကိုးကားရန်) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` body နှင့် ကိုက်ညီရန်; `400` နှင့် `-32020` (m4) | စမ်းသပ်ထားသည်- [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | စမ်းသပ်ထားသည်- [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| Projected header များက ခွင့်ပြုချက်မပေးပါ; scope ငြင်းပယ်မှုနှင့် အဆင့်မြှင့်တင်ခွင့်တောင်းဆိုမှု | စမ်းသပ်ထားသည်- `test_gateway.py` | စမ်းသပ်ထားသည်- `gateway.test.ts` | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| ချိတ်ဆက်မှုအဆင့်တစ်လျှောက် W3C trace context (m2) | စမ်းသပ်ထားသည်- `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | စမ်းသပ်ထားသည်- `gateway.test.ts` | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| RFC 9207 `iss` token request မပြုမီ စစ်ဆေးခြင်း (m7) | စမ်းသပ်ထားသည်- `test_gateway.py` အဆင့်မြှင့်တင်ခွင့် စမ်းသပ်မှုများ; `test_enterprise_auth.py` | စမ်းသပ်ထားသည်- [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |
| CIMD ကို ဦးစားပေးပြီး DCR ကို လိုက်ဖက်ညီမှုအတွက် အစားထိုးအသုံးပြုသည် (D4, m8) | စမ်းသပ်ထားသည်- `test_enterprise_auth.py` မှတ်ပုံတင်ခြင်း စမ်းသပ်မှုများ | စမ်းသပ်ထားသည်- [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | မတည်ဆောက်ရသေး | ကိုးကားရန်သာ |

## အဝေးမှ လေ့လာတွေ့ရှိချက်များ

တွင် **2026-12-05 01:47 UTC**, Python `mcp==2.3.0` အများပြည်သူသုံး Microsoft
Learn endpoint ကို လေ့လာတွေ့ရှိခဲ့သည်။ [ရက်စွဲပါ ဖမ်းယူထားချက်များနှင့် ပြန်လည်စမ်းသပ်နိုင်သည့် နည်းလမ်း](remote-observations/README.md)
တို့က ခေတ်မီ probe မအောင်မြင်ခြင်းကို ရွေးချယ်အသုံးပြုထားသည့် legacy ချိတ်ဆက်မှုနှင့် ခွဲခြားပြသသည်။

| အဝေးမှ အပြုအမူ | အထောက်အထားနှင့် အခြေအနေ |
| --- | --- |
| ဇူလိုင် `server/discover` | မပံ့ပိုးကြောင်း လေ့လာတွေ့ရှိသည်- HTTP 200 တွင် `-32601`ပါရှိသည်။ တင်းကျပ်သော client က အဆင့်လျှော့ချမှုကို ငြင်းပယ်ခဲ့သည်; ဇူလိုင်တွင် ပံ့ပိုးမှုရှိကြောင်း မသက်သေပြနိုင်ပါ။ |
| Legacy စတင်ခြင်းနှင့် catalog စာရင်းပြုစုခြင်း | လေ့လာတွေ့ရှိသည်- သီးခြားချိတ်ဆက်မှုတစ်ခုက **2025-06-18** ကို ညှိနှိုင်းသတ်မှတ်ပြီး အများပြည်သူသုံး tool သုံးခုကို စာရင်းပြုစုခဲ့သည်။ မည်သည့် tool ကိုမျှ မခေါ်ခဲ့ပါ။ |
| ခွင့်ပြုချက်၊ subscriptions၊ တိုးချဲ့မှုများနှင့် tool လုပ်ဆောင်ခြင်း | အတည်မပြုရသေး- metadata သာဖြစ်ပြီး ကြော်ငြာထားသော စွမ်းဆောင်ရည်များကို လက်တွေ့မစမ်းသပ်ခဲ့ပါ။ |
| Foundry Toolbox hosted endpoint များ | အတည်မပြုရသေး- project endpoint သို့မဟုတ် အထောက်အထားများကို အသုံးမပြုခဲ့ပါ။ [3.16](../16-foundry-toolbox/README.md) နှင့် [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) တို့တွင် သတိပြုရန်အချက်များ ရှိနေဆဲဖြစ်သည်; ၎င်းတို့၏ client များသည် CI တွင် စက်တွင်း fixture များကို အသုံးပြုသည်။ |
| Inspector၊ VS Code နှင့် အခြား အပြန်အလှန်အသုံးပြုသည့် host များ | ဤလေ့လာတွေ့ရှိချက်အရ အတည်မပြုရသေးပါ- ၎င်းသည် အဆိုပါ host များမဟုတ်ဘဲ Python SDK client ကို အသုံးပြုထားသည်။ |

စက်တွင်း `RemoteObservationTests` သည် ဤဖမ်းယူထားချက်များကို ဆက်သွယ်မေးမြန်းခြင်းမပြုဘဲ စစ်ဆေးသည်
Microsoft Learn အပါအဝင်၊ ဇူလိုင်လ
ပံ့ပိုးမှုကို သက်သေမပြနိုင်သည့် အနုတ်သဘော အဆိုတစ်ခုလည်း ပါဝင်သည်။ လက်ခံဆောင်ရွက်ထားသော endpoint တစ်ခုသည် ၎င်း၏ SDK သို့မဟုတ် ဤ
snapshot များနှင့် သီးခြားစီ ပြောင်းလဲနိုင်သည်။ တွေ့ရှိချက်တစ်ခုကို ပရိုတိုကော အာမခံချက်အဖြစ် မမြှင့်တင်ပါနှင့်။

## ဤစာမျက်နှာကို အပ်ဒိတ်လုပ်နည်း

1. နမူနာ CI က လုပ်ဆောင်သည့် စမ်းသပ်မှုတစ်ခုရှိမှသာ ဆဲလ်တစ်ခုကို ထည့်ပါ သို့မဟုတ် ပြောင်းလဲပါ၊ သို့မဟုတ် ဖော်ပြထားသော
   UNVERIFIED အကြောင်းပြချက်တစ်ခုဖြင့်သာ ပြောင်းလဲပါ။
2. စစ်ဆေးခဲ့သည့် ရက်စွဲနှင့် SDK ဗားရှင်းအတိအကျများကို မှတ်တမ်းတင်ပါ။
3. SDK တစ်ခုက ယခင်က **ပံ့ပိုးမှုမရှိဟု မျှော်မှန်းထားသော**, အင်္ဂါရပ်တစ်ခုကို ထည့်သွင်းလာပါက၊ စမ်းသပ်မှုအောင်မြင်ပြီးမှသာ ဆဲလ်ကို
   ပြောင်းလဲပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# MCP 2026-07-28 ပြောင်းရွှေ့မှု စာရင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**စာရင်းပြုစုသည့်ရက်:** 2026-12-04.
**အခြေခံသတ်မှတ်ချက်:** `752147d06c4577ba597d187625e29159ffa7b783`.
**အခြေအနေ:** အလွှာ ၁ ပြောင်းရွှေ့မှု၊ အလွှာ ၂ ဖယ်ရှားမှုနှင့် အလွှာ ၃ နမူနာရလဒ်များပါဝင်သော စာရင်းဖြစ်ပြီး၊
repository တစ်ခုလုံး ပြီးစီးကြောင်း အသိအမှတ်ပြုလက်မှတ် မဟုတ်ပါ။
အလွှာ ၁ (ပြောင်းရွှေ့မှု) ရလဒ်များကို
[အလွှာ ၁ ရလဒ်များ](#layer-1-outcomes-migration-pr)တွင် မှတ်တမ်းတင်ထားသည်။ အမှန်တကယ် ဖျက်ထားမှုများကို
ရှိ [ဖယ်ရှားမှုစာရင်း](#removal-ledger) နှင့်
[အလွှာ ၂ ရလဒ်များ](#layer-2-outcomes-removal-pr)တွင် မှတ်တမ်းတင်ထားသည်။ လုပ်ဆောင်နိုင်သော နမူနာအသစ်များနှင့်
ကျန်ရှိနေသော ကွာဟချက်များကို [အလွှာ ၃ ရလဒ်များ](#layer-3-outcomes-feature-pr).

## အကျယ်အဝန်းနှင့် နည်းလမ်း

repository ဖိုင်တစ်ခုကိုမျှ မပြင်ဆင်မီ ခြေရာခံထားသော လမ်းကြောင်း 13,887 ခုလုံးကို စာရင်းကောက်ယူခဲ့သည်။
ခြေရာခံထားသော ဘာသာပြန်ဖိုင်အားလုံးအပါအဝင် စာသားဖိုင်များတွင် တောင်းဆိုထားသော
ဗားရှင်း၊ lifecycle၊ Roots၊ Sampling၊ Logging၊ သယ်ယူပို့ဆောင်ရေး၊ Tasks နှင့် တိုးတက်မှု
ဆိုင်ရာ ပုံစံများကို ရှာဖွေခဲ့သည်။ မှီခိုမှုစာရင်းများကို သော့ချက်စာလုံးနှင့် ကိုက်ညီမှုများမှ သီးခြားစာရင်းကောက်ယူခဲ့သည်။
စာရင်းကောက်ယူမှုတွင် manifest 77 ခု၊ အင်္ဂလိပ်သင်ခန်းစာ/နမူနာ README သို့မဟုတ် မော်ဂျူး
Markdown ထည့်သွင်းချက် 160 ခု၊ protocol အဟောင်း သို့မဟုတ် အသစ် ဝေါဟာရများနှင့် ကိုက်ညီသော အင်္ဂလိပ်ဖိုင် 156 ခုနှင့်
ဘာသာစကားလမ်းညွှန် 55 ခုအတွင်း ကိုက်ညီသော ဘာသာပြန်ဖိုင် 2,896 ခုကို တွေ့ရှိခဲ့သည်။
ဤကိန်းဂဏန်းများသည် ဖိုင်အရေအတွက်များသာဖြစ်ပြီး၊ ချို့ယွင်းနေသော နမူနာအရေအတွက် မဟုတ်ပါ။

ရှာဖွေမှုများတွင် `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`၊ session store များ၊
sticky routing၊ `roots/list`, `list_roots`, `listRoots`၊ roots callback များ/ပြောင်းလဲမှု
အသိပေးချက်များ၊ `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`၊ resource subscription များ၊ `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`နှင့် client မှ server သို့ တိုးတက်မှုသတင်းပို့ခြင်းတို့ ပါဝင်သည်။
တိုးချဲ့ဖိုင်အမျိုးအစားများတွင် notebook များ၊ script များ၊ manifest များနှင့် lockfile များလည်း ပါဝင်သည်။

နမူနာအများစုကို ယခင်ပြင်ဆင်မှုများတွင် port လုပ်ပြီးဖြစ်သည်။ ကိုက်ညီသော စကားလုံးတစ်လုံးရှိခြင်းသည်
အမွေဆက်ခံ protocol လုပ်ဆောင်ပုံ၏ သက်သေမဟုတ်ပါ။ ဥပမာ၊ အနုတ်လက္ခဏာစမ်းသပ်မှုများတွင် ဖယ်ရှားထားသော
header မရှိကြောင်း အတည်ပြုထားသည်။ Apps သင်ခန်းစာတွင် သာမန် tool တစ်ခုဖြစ်သော `ping`ပါရှိပြီး Java
တွင် `initialize` ကို key generator အဖြစ် အသုံးပြုထားသည်။ ယင်းတို့အနက် မည်သည့်အရာမျှ protocol keep-alive မဟုတ်ပါ။

## တရားဝင်ရင်းမြစ်များနှင့် တောင်းဆိုချက်မှ ကွာခြားချက်များ

နမူနာများကို အမျိုးအစားခွဲခြားမီ ဖတ်ရန်-

- [နောက်ဆုံးပြောင်းလဲမှုမှတ်တမ်း](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [အသုံးမပြုရန် သတ်မှတ်ထားသော လုပ်ဆောင်ချက်များစာရင်း](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [ဖြန့်ချိမှုအကြို ဘလော့ဂ်](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK တွင် အသုံးမပြုရန် သတ်မှတ်ထားမှုများ](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [ရှိပြီးသား ပြောင်းရွှေ့မှုသင်ခန်းစာ](../01-CoreConcepts/mcp-2026-07-28.md)
- [နောက်ဆုံးဗားရှင်းသတ်မှတ်ရေး စည်းမျဉ်းများ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [နောက်ဆုံး MRTR စည်းမျဉ်းများ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks တိုးချဲ့မှု](https://modelcontextprotocol.io/extensions/tasks)

| တောင်းဆိုထားသော လုပ်ဆောင်ချက်အုပ်စု | အတည်ပြုထားသော အခြေအနေနှင့် အကောင်အထည်ဖော်မှုဆိုင်ရာ အကျိုးဆက် |
| --- | --- |
| Handshake၊ protocol session header၊ protocol keep-alive | ခေတ်သစ် core မှ ဖယ်ရှားထားသည်။ အနုတ်လက္ခဏာစမ်းသပ်မှုများနှင့် ရည်ရွယ်ချက်ရှိရှိ ထည့်သွင်းထားသော ကိုက်ညီမှုဆိုင်ရာ မှတ်တမ်းများကို ထိန်းသိမ်းပါ၊ လက်ရှိအကြံပြုထားသော အသုံးပြုမှုအဖြစ် မထားပါနှင့်။ |
| Roots၊ Sampling၊ Logging စွမ်းရည်များ | အသုံးမပြုရန် သတ်မှတ်ထားသော်လည်း ဖယ်ရှားထားခြင်း မရှိပါ။ အစောဆုံးဖယ်ရှားနိုင်ချိန်မှာ 2027-07-28 သို့မဟုတ် ထိုနောက်ပိုင်းရှိ revision ဖြစ်သည်။ နမူနာအသစ်များတွင် ၎င်းတို့ကို မထည့်သွင်းပါနှင့်။ |
| Sampling အစားထိုးနည်း | တရားဝင် registry တွင် provider API များကို တိုက်ရိုက်အသုံးပြုရန် အကြံပြုထားသည်။ MRTR သည် အသုံးမပြုရန် သတ်မှတ်ထားဆဲဖြစ်သော Sampling payload ပေးပို့ပုံကို ပြောင်းလဲပေးခြင်းသာဖြစ်ပြီး Sampling ကို လက်ရှိအသုံးပြုနိုင်သော၊ အသုံးမပြုရန် မသတ်မှတ်ထားသော လုပ်ဆောင်ချက်အဖြစ် ပြောင်းလဲပေးခြင်း မဟုတ်ပါ။ ရှိပြီးသား direct-provider နမူနာများကို ဦးစားပေးပါ။ |
| Elicitation | MRTR ကို အသုံးပြုပါ။ နောက်ဆုံး `inputRequests` တန်ဖိုးများတွင် `method` နှင့် `params`ပါဝင်သည်။ RC ဘလော့ဂ်ရှိ ခေတ်မမီတော့သော `type`/`schema` ပုံစံကို ကူးမသုံးပါနှင့်။ |
| Roots အစားထိုးနည်း | ရှင်းလင်းပြတ်သားသော tool argument များ၊ resource URI များ သို့မဟုတ် server configuration ကို အသုံးပြုပါ။ Embedded Roots တောင်းဆိုမှုသည် ကိုက်ညီမှုအတွက် ပံ့ပိုးပေးထားခြင်းဖြစ်ပြီး ဒီဇိုင်းအသစ်များအတွက် ဦးစားပေးနည်း မဟုတ်ပါ။ |
| တောင်းဆိုမှု metadata | Protocol version နှင့် client capability များ လိုအပ်သည်။ Client identity ကို SHOULD ဟု သတ်မှတ်ထားပြီး MUST မဟုတ်ပါ။ ဤနမူနာများတွင် identity ကို ပေးပို့ပါ။ ၎င်းသည် authentication မဟုတ်ပါ။ |
| ရှာဖွေတွေ့ရှိမှုနှင့် HTTP လမ်းကြောင်းသတ်မှတ်မှု | ရှာဖွေတွေ့ရှိမှုကို အကောင်အထည်ဖော်ပါ။ HTTP header များတွင် method နှင့် protocol version ကို တူညီအောင် ထည့်ပါ။ `Mcp-Name` သတ်မှတ်ထားသော operation များနှင့် သက်ဆိုင်ပြီး RPC အားလုံးကို ခွဲခြားမှုမရှိဘဲ သက်ဆိုင်ခြင်း မရှိပါ။ |
| ရလဒ်များနှင့် cache အရိပ်အမြွက်များ | သာမန် core ရလဒ်များတွင် `complete`ကို အသုံးပြုသည်။ MRTR တွင် `input_required`ကို အသုံးပြုသည်။ Cache လုပ်နိုင်သော ရှာဖွေတွေ့ရှိမှု/list/read ရလဒ်များတွင် `ttlMs` နှင့် `cacheScope`ပါဝင်ရမည်။ ရလဒ်တိုင်းကို cache လုပ်နိုင်သည် မဟုတ်ပါ။ |
| Tasks | တိုးချဲ့မှုတွင် `resultType: "task"`ကို ထည့်သွင်းထားသည်။ ၎င်းကို ထိန်းသိမ်းထားပြီး တုံ့ပြန်မှုတိုင်းကို `complete`အဖြစ် အတင်းပြောင်းမထားပါနှင့်။ get/update/cancel ကို အသုံးပြုပါ။ ဖယ်ရှားထားသော list/ရလဒ် operation များသည် အစားထိုးနည်းများ မဟုတ်ပါ။ |
| အသိပေးချက်များနှင့် streaming | ပြောင်းလဲမှုများအတွက် ခွင့်ပြုချက်ပေးထားသော POST-response subscription များကို အသုံးပြုပါ။ တိုးတက်မှုသတင်းပို့မှုသည် server မှ client သို့ဖြစ်ပြီး တောင်းဆိုမှုတစ်ခုနှင့်သာ သက်ဆိုင်သည်။ သီးခြား GET သို့မဟုတ် event ပြန်လည်ဖွင့်ခြင်း/ပြန်လည်စတင်ခြင်း မရှိပါ။ |
| မှတ်တမ်းများ | ဘာသာစကား၏ logging ကို stderr သို့ ပို့ခြင်းနှင့် OpenTelemetry ကို ဦးစားပေးပါ။ တောင်းဆိုမှုတစ်ခုချင်းစီအတွက် protocol logging သည် အသုံးမပြုရန် သတ်မှတ်ထားသော ကိုက်ညီမှုအပြုအမူသာဖြစ်ပြီး observability နမူနာအသစ် မဟုတ်ပါ။ |
| ခွင့်ပြုချက်နှင့် schema များ | code redemption မလုပ်မီ issuer ရှိပါက အတည်ပြုပါ။ credential များကို issuer နှင့် ချိတ်ဆက်ပါ။ DCR ထက် CIMD/pre-registration ကို ဦးစားပေးပါ။ local reference များနှင့် သတ်မှတ်ဘောင်အတွင်း validation အပါအဝင် JSON Schema 2020-12 ကို အမှန်တကယ် ပံ့ပိုးနိုင်မှုကို အသုံးပြုပါ။ |
| သုညကိုက်ညီမှု အတိအကျစစ်ဆေးမှု | ထိန်းသိမ်းထားသော ဘာသာပြန်များ၊ လိုအပ်သော ယခင်က ပြောင်းရွှေ့မှုအစီရင်ခံစာ/ရှင်းလင်းချက်များ၊ အနုတ်လက္ခဏာစမ်းသပ်မှုများနှင့် မှန်ကန်သော embedded ကိုက်ညီမှု payload များနှင့် မကိုက်ညီပါ။ မူရင်းကိုက်ညီမှုအရေအတွက်များကို ဖော်ပြပြီး ခြွင်းချက်တစ်ခုစီကို အမျိုးအစားခွဲပါ။ အသုံးဝင်သော စမ်းသပ်မှုများကို မဖျက်ပါနှင့်၊ သုညဖြစ်အောင် သမိုင်းကို ပြန်မရေးပါနှင့်။ |

အသုံးမပြုရန်သတ်မှတ်ထားသော registry တွင် လုပ်ဆောင်ချက်တစ်ခုမျှ မဖယ်ရှားရသေးကြောင်း ဖော်ပြထားခြင်း *အောက်ရှိ
lifecycle မူဝါဒ* သည် ပြောင်းလဲမှုမှတ်တမ်းတွင်ပါသော breaking removal များကို ပယ်ဖျက်ခြင်း မဟုတ်ပါ။
သမိုင်းဝင် release-candidate ဘလော့ဂ်မဟုတ်ဘဲ နောက်ဆုံး specification ကိုသာ အာဏာတည်သောအရာအဖြစ် လိုက်နာရမည်။

## SDK ပံ့ပိုးမှု

protocol ပံ့ပိုးမှုကို major
ဗားရှင်းမှ ခန့်မှန်းမည့်အစား release note များကို စစ်ဆေးခဲ့သည်။ ပံ့ပိုးမှုအနည်းဆုံးဗားရှင်းနှင့် repository တွင် စမ်းသပ်ထားသော/သတ်မှတ်ထားသည့် target တို့သည် သီးခြားစီဖြစ်သည်။
လိုအပ်သော လက်ရှိ target များကို [AGENTS.md](../AGENTS.md)တွင် သတ်မှတ်ထားသည့်အတိုင်း ဆက်လက်ထိန်းသိမ်းပါ၊
ရွှေ့ပြောင်းပြီးသား နမူနာများကို ပထမဆုံး ပံ့ပိုးပေးသော release သို့ အဆင့်လျှော့မချပါနှင့်။
စက်တွင်း compiler သို့မဟုတ် package mirror မရှိခြင်းတစ်ခုတည်းကြောင့် မည်သည့်နမူနာကိုမျှ LEGACY ဟု မသတ်မှတ်ပါ။

| SDK | release အထောက်အထားဖြင့် အတည်ပြုထားသော ပထမဆုံး stable ပံ့ပိုးမှု | ရှိပြီးသား repository target | သတိပြုရန် |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | အသုံးပြုပါ `MCPServer` နှင့် ခေတ်မီသော `Client`ကို အသုံးပြုပါ။ ရှာဖွေတွေ့ရှိမှု traffic အမှန်ကို စစ်ဆေးပါ။ |
| TypeScript/JavaScript modular SDK | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) နှင့် ကိုက်ညီသော modular package များ | 2.4.0; Node adapter 2.1.2 | ဟောင်းသော monolithic/legacy adapter သည် ရည်ရွယ်ထားသော target မဟုတ်ပါ။ Package များ၏ adapter ဗားရှင်းများသည် သီးခြားဖြစ်သည်။ |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0၊ net10.0 | စစ်ဆေးပါ/package reference များသာမက တောင်းဆိုမှုတစ်ခုချင်း ညှိနှိုင်းမှုကိုပါ ရှာဖွေပါ။ |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | အသုံးပြုပါ `io.modelcontextprotocol.modern`။ Release note များတွင် ခေတ်မီ client extension များကို မပံ့ပိုးရသေးကြောင်း အတိအလင်း ဖော်ပြထားသည်။ |
| Spring AI | [ပံ့ပိုးမှုရှိကြောင်း အတည်ပြုထားသော 2.1.0 release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | အတိအလင်း `MODERN` ကို server configuration များတွင် ထည့်သွင်းထားသည်။ အစောဆုံး ပံ့ပိုးသော release ကို သီးခြားအတည်မပြုထားပါ။ |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` တစ်ခုတည်းဖြင့် အသုံးပြုပါက lifecycle အဟောင်းကို ဆက်လက်ရွေးချယ်နေဆဲဖြစ်သည်။ ရှာဖွေတွေ့ရှိမှု lifecycle ကို အတိအလင်း အသုံးပြုပါ။ |
| Inspector | [လက်ရှိ stable 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | ဤ release တွင် လုံခြုံရေးပြင်ဆင်မှုများ ပါဝင်သည်။ mirror ၏ မူလသတ်မှတ်ထားသော ဗားရှင်းအဟောင်းကို အစားမထိုးပါနှင့်။ |

## နမူနာစာရင်းနှင့် ဆုံးဖြတ်ချက်များ

ကွင်းစကွင်းပိတ်ပါ လမ်းကြောင်းများသည် မစစ်ဆေးရသေးသော project အသစ်များကို မဆိုလိုဘဲ တစ်စုတစ်စည်းတည်းရှိသော sibling folder များကို ဖော်ပြသည်။
`ok` ဆိုသည်မှာ static စာရင်းစစ်ဆေးမှုတွင် တားမြစ်ထားသော အသုံးပြုမှု လက်ရှိမတွေ့ရှိကြောင်းဖြစ်သည်။ လက်တွေ့လုပ်ဆောင်မှု
ကို **အောက်တွင် မှတ်တမ်းမတင်မချင်း** ဖြစ်နေမည်။ ပံ့ပိုးသော SDK ဗားရှင်းရှိခြင်းသည် optional extension အားလုံးကို အကောင်အထည်ဖော်ထားကြောင်း
ဆိုလိုခြင်း မဟုတ်ပါ။ မျှဝေသုံးစွဲသော စမ်းသပ်မှု manifest များသည် ၎င်းတို့ပိုင်ဆိုင်သော နမူနာ၏ SDK ကို အမွေဆက်ခံသည်။ cloud SDK သာပါသော နမူနာများသည် MCP server SDK များ မဟုတ်ပါ။
အဖြစ် ဆက်လက်တည်ရှိသည်။

| ဖိုင်/ဖိုလ်ဒါ | သင်ခန်းစာ | ဘာသာစကား/SDK | အသုံးပြုထားသော လုပ်ဆောင်ချက်များ | အခြေအနေ (ဖယ်ရှားထား/အသုံးမပြုရန် သတ်မှတ်ထား/အဆင်ပြေ) | SDK သည် 2026-07-28 ကို ပံ့ပိုးပါသလား။ (ဟုတ်ကဲ့/မဟုတ် + ဗားရှင်း) | ဆုံးဖြတ်ချက် (ပြောင်းရွှေ့ရန် / ဖယ်ရှားရန် / အမွေဆက်ခံ / ထိန်းသိမ်းရန်) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | လုံခြုံရေး | TypeScript modular SDK | ခေတ်မီ HTTP၊ CIMD၊ issuer စစ်ဆေးမှုများ၊ အတိအလင်း DCR ကိုက်ညီမှု | အဆင်ပြေ | ဟုတ်ကဲ့၊ 2.4.0 | ထိန်းသိမ်းရန် |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | ပထမဆုံး server | C#, Spring AI၊ Python၊ Rust၊ TypeScript | ရှာဖွေတွေ့ရှိမှု၊ tools၊ stdio/HTTP၊ metadata | အဆင်ပြေ | ဟုတ်ကဲ့၊ 2.4.0 / Java 2.2.0 နှင့် 2.1.0 / 2.3.0 / 3.12.1 / 2.4.0 | ထိန်းသိမ်းရန် |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Client | C#, Java၊ Python၊ Rust၊ TypeScript | ခေတ်မီ ရှာဖွေတွေ့ရှိမှုနှင့် calculator ခေါ်ဆိုမှုများ | အဆင်ပြေ | ဟုတ်ကဲ့၊ 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | ထိန်းသိမ်းရန် |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Client စာရင်းများ | C#, Java၊ Python၊ TypeScript | စမ်းသပ်မှုအစုများက လွှမ်းခြုံထားသော ခေတ်မီ client နမူနာများ | အဆင်ပြေ | ဟုတ်ကဲ့၊ ပိုင်ဆိုင်သည့် စမ်းသပ်မှုအစုက ဗားရှင်းကို သတ်မှတ်ထားသည် | ထိန်းသိမ်းရန် |
| `03-GettingStarted/02-client/client_example_rust.rs` | မည်သည့်အရာနှင့်မျှ မချိတ်ဆက်ထားသော client စာရင်း | Rust | အမွေဆက်ခံ `serve()` နှင့် မရှိတော့သော sibling calculator လမ်းကြောင်း | ဖယ်ရှားပြီး | ဟုတ်ကဲ့၊ rmcp 3.12.1 သည် အစားထိုးနည်းကို ပံ့ပိုးသည် | ဖယ်ရှားရန်- အလွှာ ၂ တွင် ပြီးစီးပြီး။ လုပ်ဆောင်နိုင်သော Rust ဖြေရှင်းနည်းနှင့် ထပ်နေသည် |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Model client | C#, Java၊ Python၊ Rust၊ TypeScript | Provider ကို တိုက်ရိုက်ချိတ်ဆက်ခြင်းနှင့် tool dispatch | အဆင်ပြေ | ဟုတ်ကဲ့၊ ပိုင်ဆိုင်သော manifest များတွင် လက်ရှိ target များကို အသုံးပြုထားသည် | ထိန်းသိမ်းရန် |
| `03-GettingStarted/04-vscode/solution` | VS Code | Host configuration | ဒေသတွင်း calculator ကို စတင်ဖွင့်ပါ | အဆင်ပြေ | ဟုတ်ကဲ့၊ ခေတ်မီ server များကို ကိုးကားထားသည်။ host ပံ့ပိုးမှုမှာ သီးခြားဖြစ်သည် | ထိန်းသိမ်းရန် |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | ခေတ်မီ ဒေသတွင်း သယ်ယူပို့ဆောင်ရေး | အဆင်ပြေ | ဟုတ်ကဲ့၊ 2.4.0 / 2.3.0 | ထိန်းသိမ်းရန် |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | လက်ရှိ modular server ဖြစ်သော်လည်း package ဖော်ပြချက်မှာ ခေတ်မမီတော့ပါ | အဆင်ပြေ | ဟုတ်ကဲ့၊ 2.4.0 | ပြောင်းရွှေ့ရန်- specification အညွှန်းကို ပြင်ဆင်ပြီး executable ကို အတည်ပြုပါ။ **အလွှာ ၁ တွင် ပြီးစီးသည်:** `package.json` ဖော်ပြချက်တွင် ယခု 2026-07-28 ဟု ဖော်ပြထားသည်။ build၊ raw stdio wire နှင့် Inspector 2.17.0 ကို အတည်ပြုပြီး (ရလဒ်များကို ကြည့်ပါ) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | တောင်းဆိုမှုတစ်ခုနှင့်သက်ဆိုင်သော တိုးတက်မှုသတင်းပို့ခြင်းနှင့် stateless ခေါ်ဆိုမှုများ | အဆင်ပြေ | ဟုတ်ကဲ့၊ 2.4.0 / 2.3.0 | ထိန်းသိမ်းရန် |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | ခေတ်မီ client၊ MODERN server၊ တိုးတက်မှုသတင်းပို့ခြင်း | အဆင်ပြေ | ဟုတ်ကဲ့၊ 2.2.0 / Spring AI 2.1.0 | ထိန်းသိမ်းရန် |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | အတိအလင်း ရှာဖွေတွေ့ရှိမှု၊ stateless HTTP | အဆင်ပြေ | ဟုတ်ကဲ့၊ 3.12.1 | ထိန်းသိမ်းရန် |
| `03-GettingStarted/07-aitk/solution` | Toolkit တာဝန် | Python စာရင်း | Calculator ၏ square-root tool | အဆင်ပြေ | ဟုတ်ကဲ့၊ ကိုးကားထားသော Python 2.3.0 ဖြေရှင်းနည်း | ထိန်းသိမ်းရန် |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | အဆင့်မြင့် server | Python/TypeScript | Schema များနှင့် low-level tool handler များ | အဆင်ပြေ | ဟုတ်ကဲ့၊ 2.3.0 / 2.4.0 | ထိန်းသိမ်းရန် |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | ဒေသတွင်း bearer authentication | Python/TypeScript | ကာကွယ်ထားသော ခေတ်မီ endpoint | အဆင်ပြေ | ဟုတ်ကဲ့၊ 2.3.0 / 2.4.0 | ထိန်းသိမ်းရန် |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT လက်တွေ့ခန်း | JWT စာကြည့်တိုက်များ၊ MCP SDK မပါ | Token အတည်ပြုခြင်း လေ့ကျင့်ခန်းများ | အဆင်ပြေ | တွဲဖက်ပါရှိသော ခေတ်မီ auth နမူနာများမှတစ်ဆင့် ဟုတ်ကဲ့၊ သီးခြား MCP dependency မရှိ | ထိန်းသိမ်းရန် |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Scope သတ်မှတ်ထားသော authentication | Python/TypeScript | JWT access token များနှင့် ခေတ်မီ tools | အဆင်ပြေ | ဟုတ်ကဲ့၊ 2.3.0 / 2.4.0 | ထိန်းသိမ်းရန် |
| `03-GettingStarted/14-sampling/code/python` | Client ပိုင် model တောင်းဆိုမှုများ | Python | အသုံးမပြုရန် သတ်မှတ်ထားသော Sampling ကို ထည့်သွင်းထားသည့် MRTR၊ provider callback၊ တိုက်ရိုက် LLM နှိုင်းယှဉ်မှု | အသုံးမပြုရန် သတ်မှတ်ထား | ဟုတ်ကဲ့၊ 2.3.0။ SDK မပံ့ပိုးမှု ခြွင်းချက် မဟုတ်ပါ | ဖယ်ရှားရန်- အလွှာ ၂ တွင် ပြီးစီးပြီး။ provider တိုက်ရိုက်အသုံးပြုမှုနှင့် elicitation အစားထိုးနည်းများကို လင့်ခ်ချိတ်ထားသည် |
| `03-GettingStarted/14-sampling/solution/python` | ထုတ်ကုန်ဖော်ပြချက် assignment | Python | MRTR မှတစ်ဆင့် တူညီသော ဖယ်ရှားရန်သတ်မှတ်ထားသည့် Sampling payload | ဖယ်ရှားရန်သတ်မှတ်ထားသည် | Y၊ 2.3.0 | ဖယ်ရှားရန်: layer 2 တွင် လုပ်ဆောင်ပြီးဖြစ်သည်။ အသုံးဝင်သော သင်ခန်းစာအချက်များကို အစားထိုးမှတ်စုတွင် ထိန်းသိမ်းထားသည် |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI အရင်းအမြစ်များ၊ sandbox ဖြင့်ကန့်သတ်ထားသော host၊ app tool ခေါ်ဆိုမှုများ | အဆင်ပြေသည် | Y၊ core 2.4.0; ext-apps 2.0.4 | ထိန်းသိမ်းရန်; application tool အမည်ကို ဖယ်ရှားပြီးသော core RPC နှင့် ခွဲခြားပါ |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps launcher | npm wrapper | ကလေးပရောဂျက်ကို ဖွင့်ပါ | အဆင်ပြေသည် | ကလေး manifest မှတစ်ဆင့် Y | ထိန်းသိမ်းရန် |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | ပြင်ပဝန်ဆောင်မှုနှင့် Toolbox ရှာဖွေတွေ့ရှိခြင်း | အဆင်ပြေသည် | Y၊ MCP 2.3.0; တိုက်ရိုက်ဝန်ဆောင်မှုကို အတည်မပြုရသေး | ထိန်းသိမ်းရန် |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | ဂဏန်းတွက်စက်များ | အဓိကဘာသာစကား ခြောက်မျိုးလုံး | Tools၊ ရှာဖွေတွေ့ရှိခြင်း၊ ခေတ်မီ transport များ | အဆင်ပြေသည် | Y၊ လက်ရှိ target သတ်မှတ်ချက်များ | ထိန်းသိမ်းရန် |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | မျှဝေသုံး စစ်ဆေးမှုများ | C#, Node, Python | ခေတ်မီအပြုအမူ မှန်ကန်ကြောင်းနှင့် ဖယ်ရှားထားသည့် method များကို ခေါ်ဆိုမှုမပြုကြောင်း အတည်ပြုခြင်း | အဆင်ပြေသည် | Y၊ သက်ဆိုင်ရာ sample ၏ သတ်မှတ်ချက်များ | ပြောင်းလဲထားသော/ဖယ်ရှားထားသော sample များနှင့် ချိတ်ဆက်နေသည့် စမ်းသပ်မှုများကိုသာ MIGRATE လုပ်ပါ; အနုတ်လက္ခဏာ assertion များကို ထိန်းသိမ်းပါ |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | လက်တွေ့အသုံးချ deployment | C#/Aspire | ခေတ်မီ HTTP နှင့် service မူလသတ်မှတ်ချက်များ | အဆင်ပြေသည် | Y၊ MCP 2.4.0; infrastructure project များတွင် MCP dependency မရှိပါ | ထိန်းသိမ်းရန် |
| `04-PracticalImplementation/samples/java/containerapp` | အကြောင်းအရာဘေးကင်းလုံခြုံမှု | Java/LangChain4j | ခေတ်မီ tool ခေါ်ဆိုမှုများနှင့် ပြင်ပဘေးကင်းလုံခြုံရေး provider | အဆင်ပြေသည် | Y၊ ခေတ်မီ client ကို ပြင်ဆင်သတ်မှတ်ထားသည်; provider အတွက် အထောက်အထားများလိုအပ်သည် | ထိန်းသိမ်းရန် |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | လက်တွေ့သုံး server များ | JavaScript, TypeScript, Python | ခေတ်မီ tools/အရင်းအမြစ်များ/prompts | အဆင်ပြေသည် | Y၊ 2.4.0 / 2.3.0 | ထိန်းသိမ်းရန် |
| `04-PracticalImplementation/pagination` | စာမျက်နှာခွဲဖော်ပြခြင်း | Python | ကန့်သတ်ထားသောစာရင်းပြခြင်းနှင့် cursor များ | အဆင်ပြေသည် | Y၊ မျှဝေသုံး Python 2.3.0 စမ်းသပ်မှုအစု | ထိန်းသိမ်းရန် |
| `05-AdvancedTopics/samples` နှင့် root requirements | မျှဝေသုံး အဆင့်မြင့်စမ်းသပ်မှုအစု | Python | တိကျစွာသတ်မှတ်ထားသော handle များ၊ MRTR elicitation၊ တိုးတက်မှုအခြေအနေ၊ တိုက်ရိုက် provider၊ queue transport | အဆင်ပြေသည် | Y၊ 2.3.0 | ထိန်းသိမ်းရန်; ဘာသာစကားလွှမ်းခြုံမှုကို သီးခြားတိုးချဲ့ပါ |
| `05-AdvancedTopics/mcp-root-contexts` | တိကျစွာသတ်မှတ်ထားသော context | Python မျှဝေသုံး စမ်းသပ်မှုအစု | တိကျစွာသတ်မှတ်ထားသော argument များ/Roots capability မဟုတ်ဘဲ resources နှင့် ခွင့်ပြုချက်ရထားသော handle များ | အဆင်ပြေသည် | Y၊ 2.3.0 | ထိန်းသိမ်းရန်: အသုံးဝင်သော အစားထိုးမှုအဖြစ် ရှိနှင့်ပြီးဖြစ်သည် |
| `05-AdvancedTopics/mcp-sampling` | တိုက်ရိုက် provider ဖြင့် generation | Python မျှဝေသုံး စမ်းသပ်မှုအစု | Provider Responses API ဖြစ်ပြီး protocol Sampling မဟုတ်ပါ | အဆင်ပြေသည် | Y၊ 2.3.0 | ထိန်းသိမ်းရန်: registry က အကြံပြုထားသော အစားထိုးမှု |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | ခေတ်မီပြီး ကာကွယ်ထားသော server | အဆင်ပြေသည် | Y၊ 2.2.0 / 2.1.0 | ထိန်းသိမ်းရန် |
| `05-AdvancedTopics/web-search-mcp` | ဝဘ်ရှာဖွေမှု | Python မျှဝေသုံး စမ်းသပ်မှုအစု | ရှာဖွေရေး tools နှင့် တိုက်ရိုက် provider ခေါ်ဆိုမှုများ | အဆင်ပြေသည် | Y၊ 2.3.0 | ထိန်းသိမ်းရန် |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agent ပေါင်းစည်းမှု | Python/notebook | ဒေသတွင်း MCP bridge နှင့် cloud နယ်နိမိတ် | အဆင်ပြေသည် | Y၊ မျှဝေသုံး 2.3.0 သတ်မှတ်ချက်; တိုက်ရိုက်ဝန်ဆောင်မှုကို အတည်မပြုရသေး | ထိန်းသိမ်းရန် |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Hosted agent | Provider/agent SDK များ | ပြင်ပ toolbox ခွင့်ပြုချက်နှင့် tool ရှာဖွေမှု | အဆင်ပြေသည် | တိုက်ရိုက် MCP server SDK မရှိပါ; ပြင်ပ protocol ကို အတည်မပြုရသေး | ထိန်းသိမ်းရန်၊ ဝန်ဆောင်မှုဗားရှင်းဆိုင်ရာ သတိပြုချက်များကို အတိအလင်း ဆက်လက်ဖော်ပြပါ |
| `06-CommunityContributions/samples/python` | CSV ပံ့ပိုးမှု | Python | ခေတ်မီ tools နှင့် ကန့်သတ်ထားသော CSV ထည့်သွင်းမှု | အဆင်ပြေသည် | Y၊ 2.3.0 | ထိန်းသိမ်းရန် |
| `07-LessonsfromEarlyAdoption/samples/python` | အစောပိုင်းအသုံးချမှု အခြေအနေများ | Python | ခေတ်မီ tools နှင့် provider သီးခြားခွဲထားသော စမ်းသပ်မှုများ | အဆင်ပြေသည် | Y၊ 2.3.0 | ထိန်းသိမ်းရန် |
| `08-BestPractices/samples/python` | အကောင်းဆုံးအလေ့အကျင့်များ | Python | Tool အတည်ပြုခြင်း၊ ကန့်သတ်ထားသောအပြုအမူ၊ ခေတ်မီ metadata | အဆင်ပြေသည် | Y၊ 2.3.0 | ထိန်းသိမ်းရန် |
| `08-BestPractices/reliability-sidecars/python` | ယုံကြည်စိတ်ချရမှု sidecar | Python၊ MCP dependency မရှိပါ | Application အဆင့် retries နှင့် idempotency | အဆင်ပြေသည် | Wire SDK မရှိပါ; ခေတ်မီ server များနှင့်အတူ အသုံးပြုနိုင်သည် | ထိန်းသိမ်းရန် |
| `09-CaseStudy/docs-mcp/solution/python` | စာရွက်စာတမ်း ရယူခြင်း | Python | ခေတ်မီ documentation tools နှင့် လေ့လာရေးအစီအစဉ်များ | အဆင်ပြေသည် | Y၊ 2.3.0 | ထိန်းသိမ်းရန် |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Editor စာရွက်စာတမ်းများ | Host ပြင်ဆင်သတ်မှတ်မှု | VS Code ရှိ ပြင်ပ server | အဆင်ပြေသည် | ပြင်ပ host/server အပြုအမူကို အတည်မပြုရသေး | ထိန်းသိမ်းရန် |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` နှင့် root pyproject | လုပ်ငန်းစဉ် လေ့ကျင့်ခန်းများ | Python | Browser/ရာသီဥတု/GitHub tools၊ ရှာဖွေတွေ့ရှိခြင်း၊ အတိအလင်းခွင့်ပြုချက်ပေးခြင်း | အဆင်ပြေသည် | Y၊ 2.3.0 | ထိန်းသိမ်းရန် |
| `11-MCPServerHandsOnLabs/solution` နှင့် requirements-test | ဒေတာဘေ့စ်/RAG လေ့ကျင့်ခန်းများ | Python | ခေတ်မီ tools၊ MRTR၊ ဖယ်ရှားရန်သတ်မှတ်ထားသော protocol logging ခေါ်ဆိုမှု | ဖယ်ရှားရန်သတ်မှတ်ထားသည် | Y၊ 2.3.0 | မှတ်တမ်းထုတ်ခြင်းကို stderr သို့ MIGRATE လုပ်ပြီး ၎င်းအပေါ်မူတည်သော စစ်ဆေးမှုများကို အပ်ဒိတ်လုပ်ပါ/docs. **layer 1 တွင် ပြီးစီးသည်:** `sales_summary` မှတ်တမ်းများကို stderr သို့ ထုတ်ပေးသည်၊ `logging`; wire test၊ lab README ငါးခုနှင့် `VALIDATION.md` အပ်ဒိတ်လုပ်ထားသည် (ရလဒ်များကို ကြည့်ပါ) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` အင်္ဂလိပ် သင်ခန်းစာစာသား | သင်ရိုးညွှန်းတမ်း | စာရွက်စာတမ်းနှင့် စာသားအတွင်းပါ snippet များ | လက်ရှိရှင်းလင်းချက်များနှင့် သမိုင်းဝင်/ဖယ်ရှားရန်သတ်မှတ်ချက် ရည်ညွှန်းချက်များ | အဆင်ပြေသည် | snippet များအတွက် သက်ဆိုင်ရာ SDK ဇယားကို အသုံးပြုပါ | ကျန်ရှိနေသော အကြံပြုချက်များကို MIGRATE လုပ်ပါ/လမ်းညွှန်မှုအပိုင်းသာဖြစ်သည်; မှန်ကန်သော သတိပေးချက်များကို ထိန်းသိမ်းပါ |
| `01-CoreConcepts/mcp-2026-07-28.md` | ပြောင်းလဲသွားသောအရာများ | သမိုင်းဝင် နှိုင်းယှဉ်ချက် | ရည်ရွယ်ချက်ရှိရှိ ပြသထားသော ယခင်/နောက် wire ဥပမာများ | အဆင်ပြေသည် | လုပ်ဆောင်နိုင်သော ရှေးဟောင်း sample မဟုတ်ပါ | ထိန်းသိမ်းရန်; ဘယ်တော့မှ မဖျက်ပါနှင့် |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | သမိုင်းအထောက်အထား | စာရွက်စာတမ်းများ | အစောပိုင်းပြင်ဆင်မှုများနှင့် မှတ်တမ်းတင်ထားသော ကန့်သတ်ချက်များ | အဆင်ပြေသည် | လုပ်ဆောင်၍မရသော sample များ | သမိုင်းမှတ်တမ်းကို ထိန်းသိမ်းပြီး လက်ရှိရလဒ်များကို ထပ်ဖြည့်ပါ |
| `translations/**`, `translated_images/**` | ထုတ်လုပ်ထားသော သင်ရိုးညွှန်းတမ်း | ထုတ်လုပ်ထားသော မိတ္တူများ | ဖယ်ရှားပြီးသား အင်္ဂလိပ်သင်ခန်းစာများပါဝင်သည့် ရှေးဟောင်း protocol ရည်ညွှန်းချက်များ | ဖယ်ရှားရန်သတ်မှတ်ထားသည်/ဖယ်ရှားထားသော ရည်ညွှန်းချက်များ | ဘာသာပြန်ထားသော စာသားမှ SDK ပံ့ပိုးမှုကို မကောက်ချက်ချပါနှင့် | မပြင်ဆင်ဘဲ ထိန်းသိမ်းပါ; သက်ဆိုင်သော အင်္ဂလိပ်ရင်းမြစ်များမှ ပြန်လည်ထုတ်လုပ်ပါ |

ဤကနဦးစာရင်းတွင် ပံ့ပိုးမှုမရှိသော SDK ကိုအသုံးပြုထားသည့် LEGACY sample များဟု အတည်ပြုနိုင်သည့်အရာ မရှိပါ။
လုပ်ဆောင်မှု မအောင်မြင်သောကြောင့် ခေတ်မီ SDK အတွက် မမှန်ကန်သော legacy banner မတပ်ပါနှင့်
ဤစက်တွင်ဖြစ်သည်။ ပျောက်နေသော feature ပံ့ပိုးမှုကို ကွာဟချက်ဇယားတွင် ဖော်ပြရမည်။

## ဖယ်ရှားမှုစာရင်း

Layer 2 သည် layer 1 အခြေခံမှ အောက်ပါဖိုင်များကို ဖျက်သည်။ အောက်ပါလမ်းကြောင်းများသည်
သမိုင်းမှတ်တမ်းများသာဖြစ်ပြီး မရှိတော့သောဖိုင်များသို့ လင့်ခ်များမဟုတ်ပါ။ ကာကွယ်ထားသော
ပြောင်းလဲသွားသောအရာများ သင်ခန်းစာနှင့် ထုတ်လုပ်ထားသော ဘာသာပြန်များမှာ မပြောင်းလဲပါ။

| အမှန်တကယ်ဖယ်ရှားခြင်း သို့မဟုတ် ထိန်းသိမ်းထားသော အပိုင်း | အကြောင်းရင်း | အစားထိုးပေးသည့်အရာ |
| --- | --- | --- |
| ဖျက်ရန် `03-GettingStarted/02-client/client_example_rust.rs` | လုပ်ဆောင်နိုင်သော ခေတ်မီ Rust client ကို ထပ်နေသည်; သီးခြား manifest မရှိပါ/စမ်းသပ်မှု ဝင်ပေါက်; မရှိတော့သော ဘေးချင်းကပ် server ကို ရည်ညွှန်းထားသည် | [ခေတ်မီ Rust ဖြေရှင်းချက်](../03-GettingStarted/02-client/solution/rust/README.md); client သင်ခန်းစာတွင် ထိုလင့်ခ်ကို ထိန်းသိမ်းထားပြီး အစားထိုးမှတ်စု ထပ်ဖြည့်ထားသည် |
| ဖျက်ရန် `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR transport သည် ခေတ်မီသော်လည်း Sampling ကို ဖယ်ရှားရန် သတ်မှတ်ထားဆဲဖြစ်သည်; တိုက်ရိုက် provider နှိုင်းယှဉ်ချက်သည် ရှိပြီးသား generation သင်ကြားမှုကို ထပ်နေသည် | [တိုက်ရိုက် provider model client များ](../03-GettingStarted/03-llm-client/README.md), [တိုက်ရိုက် generation](../05-AdvancedTopics/mcp-sampling/README.md)နှင့် [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| ဖျက်ရန် `03-GettingStarted/14-sampling/solution/README.md` နှင့် `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | ထုတ်ကုန် assignment သည် တူညီသော ဖယ်ရှားရန်သတ်မှတ်ထားသည့် capability ကို ထပ်မံဖော်ပြထားပြီး ဖျက်လိုက်သော provider helper အပေါ် မူတည်နေသည် | [သင်ခန်းစာ အစားထိုးမှတ်စု](../03-GettingStarted/14-sampling/README.md); ထပ်နေသော assignment သို့မဟုတ် နောင်တွင် ပျက်သွားမည့် sample လင့်ခ် မရှိပါ |
| သင်ခန်းစာအပိုင်းများနှင့် snippet များကို ဖယ်ရှားပါ `03-GettingStarted/14-sampling/README.md` | ယခင်စာသားက MRTR ကြောင့် Sampling သည် လက်ရှိအသုံးပြုနိုင်သကဲ့သို့ မှားယွင်းစွာ ဖော်ပြထားသည် | ရှိပြီးသားလမ်းကြောင်းတွင် အစားထိုးမှတ်စုတိုတစ်ခု၊ တိုက်ရိုက် provider/လက်ရှိ elicitation နှင့် တရားဝင် ဖယ်ရှားကြောင်း/ပြောင်းလဲမှုမှတ်တမ်းလင့်ခ်များ |
| ဖျက်ရန် `03-GettingStarted/tests/python/test_sampling.py`; capability နှင့်မသက်ဆိုင်သော ကာကွယ်ရေးစစ်ဆေးမှုများကိုသာ အစားထိုးပါ | Sample သီးသန့် catalog/မူလ sample မရှိတော့သဖြင့် provider စစ်ဆေးမှုများလည်း မသက်ဆိုင်တော့ပါ; မသက်ဆိုင်သော continuation protection ကို ဖျက်ခြင်းသည် coverage ကို လျော့နည်းစေမည် | [စမ်းသပ်မှုအတွက်သာ အသုံးပြုသော elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR regression များ](../../../03-GettingStarted/tests/python/test_mrtr.py), နှင့် ရှိပြီးသား [တိုက်ရိုက် provider စမ်းသပ်မှုများ](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` အတည်ပြုထားသော subject နှင့် ဆက်စပ်မှုကို ဆက်လက်ထိန်းသိမ်းထားသည် |
| သီးခြား Roots/Module 05 ရှိ Sampling သင်ခန်းစာ ဖိုင်တွဲအမည်များ | ဖယ်ရှားရန် မလိုအပ်သော အရာများ: အကြောင်းအရာတွင် တိကျစွာဖော်ပြထားသော context ကို သင်ကြားပြီးဖြစ်သည်/တိုက်ရိုက် API များ | လက်ရှိအစားထိုးမှုများကို ထိန်းသိမ်းပြီး ဖယ်ရှားမှုမှတ်စုများကို ရှင်းလင်းပါ |
| Apps application tool ကို အမည်ပေးထားသည် `ping` | ဖယ်ရှားထားသော core RPC မဟုတ်ပါ; သာမန် `tools/call` အမည်များကို application က သတ်မှတ်သည် | Apps လုပ်ဆောင်ချက်ကို ထိန်းသိမ်းပါ; ရှုပ်ထွေးနိုင်သည့်အခါမှသာ ရှင်းလင်းရန် သို့မဟုတ် အမည်ပြောင်းရန် စဉ်းစားပါ |

စုစုပေါင်း ဖိုင် 15 ခုကို ဖယ်ရှားခဲ့သည်: Rust listing၊ lesson 14 ၏ code/စာရွက်စာတမ်းဖိုင် 13 ခု
နှင့် Sampling test ဖိုင်။ သင်ခန်းစာလမ်းကြောင်းကို မှတ်စုတိုအဖြစ် ဆက်လက်ထားရှိသည်။
SDK ဗားရှင်းများ မပြောင်းလဲပါ; အသုံးမဝင်တော့သော manifest နှစ်ခုကို ဖယ်ရှားခြင်းသည် ဗားရှင်းတိုးခြင်း မဟုတ်ပါ။

ဝင်လာသော လမ်းညွှန်မှုများကို ပြုပြင်ရာတွင် root `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, client နှင့် အဆင့်မြင့် server သင်ခန်းစာများ၊ Apps
လမ်းညွှန်မှု၊ မျှဝေသုံး Python စမ်းသပ်မှု စာရွက်စာတမ်းနှင့် လက်ရှိ `changelog.md`
ဝင်ပေါက်တို့ ပါဝင်သည်။ သမိုင်းဝင် changelog/စစ်ဆေးရေးလမ်းကြောင်းတွင် ဖော်ပြချက်များသည် သမိုင်းမှတ်တမ်းသာဖြစ်ပြီး လက်ရှိ
လင့်ခ် သို့မဟုတ် ညွှန်ကြားချက်များ မဟုတ်ပါ။ `.github/samples.json` နှစ်ခုစလုံးကို စာရင်းသွင်းတော့မည်မဟုတ်ပါ
ဖျက်လိုက်သော sample များ၊ စာရွက်စာတမ်း snippet စစ်ဆေးမှုများသည် အစားထိုးမှတ်စုထဲရှိ Python fence များကို မမျှော်လင့်တော့ပါ
နှင့် CI ရွေးချယ်မှု regression များက အနားပေးထားသော root များကို ပယ်ချသည်။

Continuation ၏ တည်ငြိမ်မှု၊ သက်တမ်းကုန်ဆုံးမှု၊ request/ခေါ်ဆိုသူနှင့် ချိတ်ဆက်မှု၊ တူညီသော replay
တို့ကို တကယ့် SDK elicitation မှတစ်ဆင့် ဆက်လက်စစ်ဆေးထားသည်။ စမ်းသပ်မှုအတွက်သာရှိသော fixture သည်
ကွာဟချက် sample အသစ်၊ ထုတ်လုပ်ရေးခွင့်ပြုချက်စနစ် သို့မဟုတ် layer 3 အစားထိုးမှု မဟုတ်ပါ။

## သင်ရိုးညွှန်းတမ်း မြေပုံ

ဘာသာစကားများသည် ဘာသာပြန်ချက်များမဟုတ်ဘဲ လုပ်ဆောင်နိုင်သော source သို့မဟုတ် သရုပ်ပြထားသော snippet များကို ဆိုလိုသည်။
Module 03 တွင် ပုံမှန်အားဖြင့် Python, TypeScript, C#, Java နှင့် Rust ကို ပံ့ပိုးထားသည်; ၎င်း၏ JavaScript
calculator ကိုလည်း အဓိကဥပမာတစ်ခုအဖြစ် ထည့်သွင်းထားသည်။ Module 05 သည် အများအားဖြင့် Python နှင့် Java
OAuth၊ ထို့ပြင် Python/C# hosted agent များဖြစ်သည်။ အောက်ပါ ဘာသာစကားမပါဝင်မှုများသည် SDK ချို့ယွင်းချက်များ မဟုတ်ပါ။

| Module/သင်ခန်းစာ | သဘောတရားများ | ဘာသာစကားများ သို့မဟုတ် ပုံစံ |
| --- | --- | --- |
| 00 မိတ်ဆက်; ဝေါဟာရစာရင်း | Host များ၊ client များ၊ server များ၊ ဝေါဟာရများ | သဘောတရားပိုင်း |
| 01 အဓိကသဘောတရားများ; ပြောင်းလဲသွားသောအရာများ | Tools/အရင်းအမြစ်များ/prompts၊ metadata၊ ရှာဖွေတွေ့ရှိမှု၊ သမိုင်းဝင်ကွာခြားချက် | Python, JavaScript, C#, Java snippet များ; ပြောင်းရွှေ့ပုံပြဇယားများ |
| 02 လုံခြုံရေး; လုံခြုံရေးထိန်းချုပ်မှုများ; အကောင်းဆုံးအလေ့အကျင့်နှင့် အမြန်ကိုးကားစာမျက်နှာများ | ခွင့်ပြုချက်နယ်နိမိတ်များ၊ prompt injection၊ ယုံကြည်မှု၊ scope များ | သဘောတရားများ၊ TypeScript CIMD sample |
| 02 Azure Content Safety နှင့် အကောင်အထည်ဖော်ရေးလမ်းညွှန် | Provider ဘေးကင်းလုံခြုံရေးနယ်နိမိတ် | လက်တွေ့ sample များနှင့် ချိတ်ဆက်ထားသော သဘောတရားများ |
| 03.01 ပထမဆုံး server | Tools နှင့် transport များ | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | ရှာဖွေတွေ့ရှိမှု၊ tool စာရင်းဖော်ပြခြင်း/ခေါ်ဆိုခြင်း | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM client | Client က ပိုင်ဆိုင်သော တိုက်ရိုက် provider ပေါင်းစည်းမှု | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Host ပြင်ဆင်သတ်မှတ်မှု | JSON နှင့် လုပ်ဆောင်နိုင်သော server လင့်ခ်များ |
| 03.05 Stdio | ဒေသတွင်း process transport၊ stderr စည်းကမ်း | Python, TypeScript, C# |
| 03.06 HTTP streaming | Stateless HTTP၊ request အလိုက်သတ်မှတ်ထားသော တိုးတက်မှုအခြေအနေ | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/model စမ်းသပ်မှုများ | Python assignment နှင့် host လမ်းညွှန်ချက် |
| 03.08 စမ်းသပ်ခြင်း | Wire assertion များနှင့် provider mock များ | မျှဝေသုံး Python, Node, C#, Java, Rust စမ်းသပ်မှုအစုများ |
| 03.09 Deployment | Stateless deployment နှင့် ခွင့်ပြုချက် | သဘောတရားပိုင်း |
| 03.10 အဆင့်မြင့် | အဆင့်နိမ့် tools နှင့် အတည်ပြုခြင်း | Python, TypeScript |
| 03.11 ရိုးရှင်းသော auth | Bearer/JWT access token များ၊ scope များ | Python, TypeScript |
| 03.12 Host များ | Host အလိုက် ပြင်ဆင်သတ်မှတ်မှု | JSON နှင့် လမ်းညွှန်ချက် |
| 03.13 Inspector | Tool ရှာဖွေတွေ့ရှိမှု၊ လုပ်ဆောင်ခြင်း၊ အမှားရှာဖွေခြင်း | Inspector command များ |
| 03.14 Sampling အစားထိုးမှတ်စု | တိုက်ရိုက် provider နှင့် elicitation ရည်ညွှန်းချက်များ; ဖယ်ရှားရန်သတ်မှတ်ထားသော သင်ခန်းစာကို layer 2 တွင် ဖယ်ရှားပြီး | ကိုးကားရန်သာ; လုပ်ဆောင်နိုင်သော Sampling သရုပ်ပြမှု မရှိပါ |
| 03.15 Apps | UI resource၊ tools၊ sandbox ဖြင့်ကန့်သတ်ထားသော host | TypeScript သာ |
| 03.16 Foundry Toolbox | ပြင်ပ toolbox tools | Python; cloud လိုအပ်သည် |
| 03.17 Stateless core | ရှာဖွေတွေ့ရှိမှု၊ metadata၊ တိကျစွာသတ်မှတ်ထားသော handle များ၊ round-robin listener များ၊ သီးသန့် cache hint များ | Python, TypeScript, C# |
| 03.18 အကြိမ်များစွာ အသွားအပြန် input | Elicitation၊ အသုံးပြုသူဆုံးဖြတ်ချက်များ၊ ကာကွယ်ထားသောအခြေအနေ၊ retry ID များ၊ replay ကန့်သတ်ချက်များ | Python, TypeScript, C# |
| 03 ဂဏန်းတွက်စက်များ | Tool အကောင်အထည်ဖော်မှုများ၊ အမှားများ၊ ခေတ်မီ wire စစ်ဆေးမှုများ | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 လက်တွေ့အကောင်အထည်ဖော်မှု; စာမျက်နှာခွဲဖော်ပြခြင်း | Tools/အရင်းအမြစ်များ/prompts၊ အကြောင်းအရာဘေးကင်းလုံခြုံမှု၊ deployment၊ စာမျက်နှာခွဲဖော်ပြခြင်း | Python, TypeScript, JavaScript, C#, Java; Python တွင် စာမျက်နှာခွဲဖော်ပြခြင်း |
| 05.01 ပေါင်းစည်းမှု | Provider နယ်နိမိတ်များ | မျှဝေသုံး Python |
| 05.02 မီဒီယာစုံ | သတ်မှတ်အမျိုးအစားပါ image/audio/text အကြောင်းအရာ | မျှဝေသုံး Python |
| 05.03 OAuth | OAuth ဖြင့် ကာကွယ်ထားသော ခေတ်မီ MCP | Java/Spring AI |
| 05.04 တိကျစွာသတ်မှတ်ထားသော context | ခွင့်ပြုစာရင်းပါ argument များ၊ resource URI များ၊ သက်တမ်းကုန် handle များ | မျှဝေသုံး Python |
| 05.05 လမ်းကြောင်းသတ်မှတ်ခြင်း | Application လမ်းကြောင်းသတ်မှတ်ခြင်း; header လမ်းညွှန်ချက် | မျှဝေသုံး Python; လုပ်ဆောင်နိုင်သော header gateway မရှိပါ |
| 05.06 တိုက်ရိုက် generation | တိုက်ရိုက် provider API၊ ဘတ်ဂျက်များ၊ အမှားကိုင်တွယ်မှု | မျှဝေသုံး Python |
| 05.07 အတိုင်းအတာချဲ့ထွင်ခြင်း | Replica များနှင့် အပလီကေးရှင်းအခြေအနေ | သဘောတရားပိုင်း၊ လက်တွေ့လုပ်ဆောင်နိုင်သော round-robin ဥပမာမရှိ |
| 05.08 လုံခြုံရေး | လုပ်ဆောင်ချက်တစ်ခုချင်းစီအလိုက် ခွင့်ပြုချက်စစ်ဆေးခြင်း | Python လင့်ခ်များနှင့် လမ်းညွှန်ချက် |
| 05.09 ဝဘ်ရှာဖွေမှု | ပံ့ပိုးသူက ပံ့ပိုးပေးသော ကိရိယာများ | Python |
| 05.10 အချိန်နှင့်တစ်ပြေးညီ တိုက်ရိုက်ထုတ်လွှင့်မှု | ကန့်သတ်ထားသော တိုးတက်မှု/ပယ်ဖျက်ခြင်း | မျှဝေသုံးစွဲသော Python၊ လက်တွေ့လုပ်ဆောင်နိုင်သော စာရင်းသွင်းမှု ဥပမာမရှိ |
| 05.11 အချိန်နှင့်တစ်ပြေးညီ ရှာဖွေမှု | အခြေအနေကို ထည့်သွင်းစဉ်းစားသော မေးမြန်းချက်များ | မျှဝေသုံးစွဲသော Python |
| 05.12 Entra | အထောက်အထားနှင့် ခွင့်ပြုချက် | လမ်းညွှန်ချက်၊ cloud နယ်နိမိတ် |
| 05.13 Foundry agent ပေါင်းစည်းမှု | MCP တံတားနှင့် ပံ့ပိုးသူ သီးခြားခွဲထားမှု | Python/notebook |
| 05.14 အခြေအနေအင်ဂျင်နီယာ | အခြေအနေဘတ်ဂျက်များနှင့် ပြန်လည်ရယူခြင်း | မျှဝေသုံးစွဲသော Python |
| 05.15 စိတ်ကြိုက် သယ်ယူပို့ဆောင်ရေး | အမှန်တကယ် MCP မက်ဆေ့ချ်များကို သယ်ဆောင်သော လုပ်ငန်းစဉ်အတွင်း queue | Python |
| 05.16 ပရိုတိုကော လုပ်ဆောင်ချက်များ | ရှာဖွေတွေ့ရှိခြင်း၊ MRTR elicitation၊ တိုးတက်မှု၊ cache အရိပ်အမြွက်များ | မျှဝေသုံးစွဲသော Python |
| 05.17 ဆန့်ကျင်ဘက် agent များ | မျှဝေသုံးစွဲသော ကိရိယာများ၊ ဆန့်ကျင်ဘက် ဆင်ခြင်သုံးသပ်မှု အခန်းကဏ္ဍများ | မျှဝေသုံးစွဲသော Python |
| 05.18 Hosted agent | ကိရိယာရှာဖွေတွေ့ရှိမှု၊ အတည်ပြုချက်များ၊ ကိရိယာရှာဖွေမှု | Python၊ C#၊ cloud လိုအပ်သည် |
| 06 အသိုင်းအဝိုင်း | ပံ့ပိုးကူညီမှု ဒီဇိုင်းနှင့် ကန့်သတ်ထားသော CSV ကိရိယာများ | Python |
| 07 စောစီးစွာ လက်ခံအသုံးပြုမှု၊ Microsoft ဆာဗာများ | အခြေအနေအလိုက် အလဲအလှယ်များနှင့် host/ဝန်ဆောင်မှု နယ်နိမိတ်များ | Python အခြေအနေများနှင့် သဘောတရားပိုင်း လမ်းညွှန်ချက် |
| 08 အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ၊ ယုံကြည်စိတ်ချရမှု sidecar များ | အတည်ပြုခြင်း၊ ထပ်မံကြိုးစားခြင်း၊ idempotency၊ ပယ်ဖျက်ခြင်း | Python |
| 09 ဖြစ်ရပ်လေ့လာမှု အညွှန်း | ထုတ်လုပ်မှုပတ်ဝန်းကျင် ပုံစံများနှင့် သတိပြုရန်အချက်များ | သဘောတရားပိုင်း |
| 09 Azure DevOps/YouTube | ပြင်ပအလိုအလျောက်လုပ်ဆောင်မှုနှင့် ရေးသားမှုအတည်ပြုချက် | သဘောတရားပိုင်း/ပြင်ပ |
| 09 API Management | API မှ tool သို့ ဂိတ်ဝေး | ပြင်ပ/cloud လမ်းညွှန်ချက် |
| 09 Docs MCP၊ အခြေအနေ ၁-၃ | ပြန်လည်ရယူခြင်း၊ လေ့လာရေးအစီအစဉ်များ၊ editor ပေါင်းစည်းမှု | Python နှင့် host ဖွဲ့စည်းပုံ |
| 09 Publora | အဝေးမှ ထုတ်ဝေခြင်းနှင့် ခွင့်ပြုချက် | ပြင်ပဝန်ဆောင်မှု လမ်းညွှန်ချက် |
| 09 ခရီးသွား agent များ | Agent စီမံညှိနှိုင်းမှု | ပြင်ပနမူနာ လမ်းညွှန်ချက် |
| 10 လက်တွေ့ခန်း ၁ | မော်ဒယ်များနှင့် host များ | Toolkit ဖွဲ့စည်းပုံ |
| 10 လက်တွေ့ခန်း ၂ | Browser ကိရိယာများနှင့် မော်ဒယ် client | Python |
| 10 လက်တွေ့ခန်း ၃ | ရာသီဥတုဆာဗာနှင့် Inspector | Python |
| 10 လက်တွေ့ခန်း ၄ | ခွင့်ပြုချက်ရထားသော GitHub/VS Code အလိုအလျောက်လုပ်ဆောင်မှု | Python |
| 11.00 နိဒါန်း | ဒေတာဘေ့စ် ပေါင်းစည်းမှု | မျှဝေသုံးစွဲသော Python လက်လီရောင်းချမှု ဖြေရှင်းချက် |
| 11.01 ဗိသုကာ | Repository/ပံ့ပိုးသူ နယ်နိမိတ်များ | မျှဝေသုံးစွဲသော Python လက်လီရောင်းချမှု ဖြေရှင်းချက် |
| 11.02 လုံခြုံရေး | ဆိုင်ခွင့်ပြုချက်နှင့် tenant ခွဲခြားမှု | မျှဝေသုံးစွဲသော Python လက်လီရောင်းချမှု ဖြေရှင်းချက် |
| 11.03 စတင်ပြင်ဆင်ခြင်း | မှီခိုမှုများနှင့် ဒေသတွင်းဝန်ဆောင်မှုများ | Python၊ SQL၊ container များ |
| 11.04 ဒေတာဘေ့စ် | Schema၊ row လုံခြုံရေး၊ vector များ | SQL |
| 11.05 MCP ဆာဗာ | ခေတ်မီ lifecycle နှင့် MRTR | Python |
| 11.06 ကိရိယာများ | ကန့်သတ်ထားသော လက်လီရောင်းချမှု မေးမြန်းချက်များ | Python |
| 11.07 အဓိပ္ပာယ်အခြေပြု ရှာဖွေမှု | Embedding နယ်နိမိတ်နှင့် ပြန်လည်ရယူခြင်း | Python၊ PostgreSQL/pgvector |
| 11.08 စမ်းသပ်ခြင်း | ပရိုတိုကောနှင့် ဒေတာဘေ့စ် ပေါင်းစည်းမှု | Python |
| 11.09 VS Code | ဒေသတွင်း host ဖွဲ့စည်းပုံ | JSON |
| 11.10 ဖြန့်ချိအသုံးပြုခြင်း | ကာကွယ်ထားသော အဝေးရှိ နယ်နိမိတ် | လမ်းညွှန်ချက်၊ ဒေသတွင်းနမူနာသည် stdio ဖြစ်သည် |
| 11.11 စောင့်ကြည့်ခြင်း | အပလီကေးရှင်းမှတ်တမ်းများနှင့် မက်ထရစ်များ | Python၊ ပရိုတိုကော မှတ်တမ်းတင်မှုကို ပြောင်းရွှေ့ရန် လိုအပ်သည် |
| 11.12 အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ | ခွင့်ပြုချက်၊ ချို့ယွင်းမှု ကိုင်တွယ်ခြင်း၊ လုပ်ငန်းဆောင်ရွက်မှုများ | မျှဝေသုံးစွဲသော Python ဖြေရှင်းချက် |
| 12 ကိရိယာများ၊ 12.01 Copilot အက်ပ် | Host စတင်ပြင်ဆင်ခြင်းနှင့် ကိရိယာအတည်ပြုချက် | ဖွဲ့စည်းပုံနှင့် လမ်းညွှန်ချက် |

## ကွာဟချက် ဆန်းစစ်ချက်

P1 သည် အဓိကဆာဗာ/client မှန်ကန်မှုနှင့် ဖယ်ရှားပြီးသော သင်ကြားရေးအကြောင်းအရာကို အစားထိုးခြင်းဖြစ်သည်။
P2 သည် ရွေးချယ်နိုင်သော တိုးချဲ့မှုများ၊ လုပ်ငန်းဆောင်ရွက်မှုဆိုင်ရာ အသေးစိတ်များနှင့် အခြားဘာသာစကားများအတွက် တူညီမှုတို့ဖြစ်သည်။
P3 သည် ဖြည့်စွက်သင်ကြားရေးဖြစ်သည်။ အဆိုပြုထားသော လမ်းကြောင်းများသည် တကယ်မရှိသေးသရွေ့ လင့်ခ်များ မဟုတ်ပါ။
Repository တစ်ခုလုံးရှိ source ကို ရှာဖွေစစ်ဆေးရာတွင် လက်တွေ့လုပ်ဆောင်နိုင်သော အောက်ပါတို့ကို အတိအလင်း မတွေ့ရှိခဲ့ပါ - `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`၊ သို့မဟုတ် JSON Schema `2020-12` လက်တွေ့ခန်း။
SDK တွင် သွယ်ဝိုက်ပံ့ပိုးထားခြင်းသည် သင်ခန်းစာတွင် ထိုလုပ်ဆောင်ချက်ကို လေ့ကျင့်အသုံးပြုထားခြင်းနှင့် မတူပါ။

| သဘောတရား | လက်ရှိ ဖုံးလွှမ်းထားသလား။ (နေရာ) | ကွာဟချက် | အဆိုပြုထားသော နမူနာ | ရည်မှန်းထားသော မော်ဂျူး | ဘာသာစကားများ | ဦးစားပေး (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| အခြေအနေမသိ တောင်းဆိုချက်များနှင့် အတိအလင်း သတ်မှတ်ထားသော handle များ | [03.17](../03-GettingStarted/17-stateless-core/README.md)၊ layer 3 တွင် ထည့်သွင်းထားသည် | ဘာသာစကားသုံးမျိုးလုံးအတွက် ပြည့်စုံပြီ၊ ဖြန့်ဝေထားသော persistence သည် scope အပြင်တွင်ရှိနေဆဲ | မျှဝေသုံးစွဲသော အပလီကေးရှင်း store၊ အတိအလင်း သတ်မှတ်ထားသော basket handle၊ listener နှစ်ခု၊ affinity မရှိ | 03 | Python၊ TypeScript၊ C# | P1 |
| ရှာဖွေတွေ့ရှိခြင်းနှင့် ဗားရှင်းရွေးချယ်ခြင်း | [03.17](../03-GettingStarted/17-stateless-core/README.md)၊ layer 3 တွင် ထည့်သွင်းထားသည် | ဘာသာစကားသုံးမျိုးလုံးအတွက် ပြည့်စုံပြီ၊ Python ဗားရှင်းအတိအကျကို CI တွင် စစ်ဆေးအတည်ပြုထားသည် | STDIO အစစ်အမှန် ရှာဖွေတွေ့ရှိမှု၊ ပံ့ပိုးမထားသော အဖွင့်ဗားရှင်းအတွက် အမှားများ၊ HTTP ပြန်လည်ရယူမှု၊ ခေတ်မီ SDK client များသာ | 03 | Python၊ TypeScript၊ C# | P1 |
| MRTR elicitation | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)၊ layer 3 တွင် ထည့်သွင်းထားသည် | ဘာသာစကားသုံးမျိုးလုံးအတွက် ပြည့်စုံပြီ၊ Python ဗားရှင်းအတိအကျကို CI တွင် စစ်ဆေးအတည်ပြုထားသည် | အရေးမကြီးသော အသုံးပြုသူထည့်သွင်းချက်၊ လက်ခံရန်/ငြင်းပယ်ရန်/ပယ်ဖျက်ရန်၊ ကာကွယ်ထားသော အခြေအနေ၊ တိကျသော echo နှင့် ID အသစ်များ | 03 | Python၊ TypeScript၊ C# | P1 |
| Roots အစားထိုးခြင်း | [03.17](../03-GettingStarted/17-stateless-core/README.md)၊ layer 3 တွင် ထည့်သွင်းထားသည် | ဘာသာစကားသုံးမျိုးလုံးအတွက် ပြည့်စုံပြီ | သာမန် argument အဖြစ် ခွင့်ပြုစာရင်းထည့်ထားသော စာရွက်စာတမ်း key များ၊ မတရားသော path များ သို့မဟုတ် Roots စွမ်းရည် မရှိ | 03 | Python၊ TypeScript၊ C# | P1 |
| Sampling အစားထိုးခြင်း | 03.03 တွင် တိုက်ရိုက် provider client များ၊ 05.06 တွင် generation၊ [အစားထိုးမှု မှတ်ချက်](../03-GettingStarted/14-sampling/README.md) | ပြန်လည်အသုံးပြုခြင်းနှင့် ဘာသာစကားအမျိုးမျိုးရှိ အသုံးပြုသူထည့်သွင်းချက်အသစ်ကြောင့် ပြည့်စုံပြီ/အခြေအနေ လင့်ခ်များ | ထပ်နေသော Sampling payload နမူနာ မရှိ၊ MRTR ကြောင့် Sampling ၏ အသုံးမပြုရန် သတ်မှတ်ချက် မပျောက်သွား | 03 နှင့် 05 | ရှိပြီးသား Python၊ TypeScript၊ C#၊ Java၊ Rust client များ | P1 |
| ပြောင်းလဲမှု စာရင်းသွင်းမှုများ | ပရိုတိုကော/တိုက်ရိုက်ထုတ်လွှင့်မှု သင်ခန်းစာများတွင် စာသားဖော်ပြချက် | လက်တွေ့လုပ်ဆောင်နိုင်သော opt-in stream၊ acknowledgement၊ notification tagging၊ ချိတ်ဆက်မှုပြတ်တောက်ချိန် ရှင်းလင်းမှု မရှိ | `mcp-subscriptions` | 05 | Python၊ TypeScript၊ C# source စစ်ဆေးအတည်ပြုပြီးနောက် | P2 |
| Tasks တိုးချဲ့မှု | အဓိကသဘောတရားများနှင့် ပြောင်းရွှေ့သင်ခန်းစာတွင် စာသားဖော်ပြချက် | လက်တွေ့လုပ်ဆောင်နိုင်သော တာရှည်ခံ task/ရယူရန်/အပ်ဒိတ်လုပ်ရန်/lifecycle ပယ်ဖျက်ရန် မရှိ | `mcp-tasks` အတိအလင်း တိုးချဲ့မှုညှိနှိုင်းခြင်းနှင့် အဆုံးသတ်အမှားများပါရှိသည် | 05 | Python၊ TypeScript၊ C# source စစ်ဆေးအတည်ပြုပြီးနောက်၊ Java 2.2 တွင် ခေတ်မီ client တိုးချဲ့မှု ကွာဟချက်ရှိကြောင်း အတည်ပြုထားသည် | P2 |
| MCP Apps | လက်တွေ့လုပ်ဆောင်နိုင်သော TypeScript ဆာဗာ/03.15 တွင် host | Python/C# တူညီမှုနှင့် host matrix | TypeScript မိတ္တူအသစ်ထပ်မလုပ်ဘဲ ရှိပြီးသားသင်ခန်းစာကို တိုးချဲ့ရန် | 03.15 | Python၊ C# တိုးချဲ့မှု SDK API များကို စစ်ဆေးအတည်ပြုနိုင်မှသာ | P2 |
| Cache အကျယ်အဝန်းနှင့် routing header များ | [03.17](../03-GettingStarted/17-stateless-core/README.md) ဂိတ်ဝေးနှင့် wire စစ်ဆေးမှုများ | Header တစ်သမတ်တည်းဖြစ်မှု/private zero-TTL အရိပ်အမြွက်များ ပါဝင်ပြီးဖြစ်သည်၊ cache-hit ခွဲခြားမှုကိုမူ ရွှေ့ဆိုင်းထားဆဲ | Cache အကောင်အထည်ဖော်မှု သို့မဟုတ် စမ်းသပ်ပြီး cache ပြန်အသုံးပြုနိုင်သည်ဟူသော အဆို မရှိ | 03/05 | Python၊ TypeScript၊ C# | P2 |
| OpenTelemetry နှင့် stderr | Stderr logger များနှင့် စောင့်ကြည့်မှုဆိုင်ရာ စာသားဖော်ပြချက် | trace-context ပျံ့နှံ့မှု လေ့ကျင့်ခန်း မရှိ၊ retail က ပယ်ဖျက်သတ်မှတ်ထားသော ပရိုတိုကောမှတ်တမ်းများကို ထုတ်ပေးနေဆဲ | `mcp-observability`၊ အတိအလင်း `_meta` context နှင့် stderr ဖမ်းယူမှု | 05 | Python၊ TypeScript၊ C# source စစ်ဆေးအတည်ပြုပြီးနောက် | P2 |
| ခွင့်ပြုချက် လုံခြုံရေးတင်းကျပ်ခြင်း | TypeScript CIMD နမူနာနှင့် issuer စမ်းသပ်မှုများ | အခြားဘာသာစကားများအတွက် တူညီမှု၊ ပြင်ပ auth ဝန်ဆောင်မှုကို စမ်းသပ်ပြီးဖြစ်သည်ဟု မယူဆနိုင် | ထပ်နေသောသင်ခန်းစာမလုပ်ဘဲ ရှိပြီးသား auth သင်ခန်းစာကို တိုးချဲ့ရန် | 02 | Python၊ C# စစ်ဆေးအတည်ပြုပြီးသော auth SDK ပံ့ပိုးမှုရှိမှသာ | P2 |
| JSON Schema 2020-12 အပြည့်အစုံ | ပုံမှန်ထုတ်ပေးထားသော schema များ | အာရုံစိုက်ထားသော `$defs`/`$ref`/ဖွဲ့စည်းပေါင်းစပ်မှုနှင့် object မဟုတ်သော output သရုပ်ပြမှု မရှိ | `mcp-json-schema` ဒေသတွင်းသာ အသုံးပြုသော reference ဖြေရှင်းမှုနှင့် အတည်ပြုခြင်း ကန့်သတ်ချက်များဖြင့် | 05 | Python၊ TypeScript၊ C# source စစ်ဆေးအတည်ပြုပြီးနောက် | P2 |
| မပြောင်းမီ/ပြောင်းရွှေ့ပြီးနောက် | ကာကွယ်ထားသော 01 ပြောင်းလဲမှုများအကြောင်း သင်ခန်းစာ | လက်တွေ့လုပ်ဆောင်နိုင်သော ဘေးချင်းယှဉ် ပြောင်းရွှေ့မှု diff မရှိ | အစားထိုးနမူနာများကို သက်သေပြပြီးနောက် ရှိပြီးသားသင်ခန်းစာတွင် မှတ်ချက်ပါ diff ထည့်ရန် | 01 | Python ကို ဦးစွာလုပ်ဆောင်ရန်၊ ဟောင်းနွမ်းသော အကြံပြုချက်များကို ပြန်မသုံးရန် | P3 |

## စစ်ဆေးအတည်ပြုမှု အစီအစဉ်နှင့် အထောက်အထား

**စာရင်းပြုစုခြင်း ပြီးစီးပြီ:** ခြေရာခံထားသော ဖိုင်များအားလုံးကို စကင်ဖတ်စစ်ဆေးမှု၊ SDK manifest များ၊ အင်္ဂလိပ်ဘာသာ ခေါင်းစဉ်မြေပုံ၊
တရားဝင်သတ်မှတ်ချက်များနှင့် နှိုင်းယှဉ်မှု၊ release note ပံ့ပိုးမှု စစ်ဆေးမှုများ။
**Layer 1 လုပ်ဆောင်မှုဆိုင်ရာ အထောက်အထား:** တွင် မှတ်တမ်းတင်ထားသည်
[Layer 1 ရလဒ်များ](#layer-1-outcomes-migration-pr). Layer 1 တွင် မပြောင်းလဲခဲ့သော နမူနာများကို
ပြန်လည်မလုပ်ဆောင်ခဲ့သလို၊ repository ၏ ယခင်စမ်းသပ်မှုဆိုင်ရာ အဆိုများသည် လတ်တလော
အထောက်အထား မဟုတ်ပါ။

ကနဦးပတ်ဝန်းကျင် ရှာဖွေစစ်ဆေးမှုတွင် Windows Store Python launcher တစ်ခုသာ တွေ့ရှိခဲ့ပြီး၊
Node/npm/Java/Maven/Rust command များကို PATH တွင် မတွေ့ရှိခဲ့ပါ။ ထို့အပြင် .NET launcher က ထည့်သွင်းထားသော
SDK မရှိကြောင်း ပြသခဲ့သည်။ Python စာရင်းစစ်ရန် ကြိုးပမ်းမှုတွင် Python process မစတင်ခဲ့ тул
зогсоосон; дууссан бүртгэлд PowerShell/ашиглав.
Бодит дутуу хэрэгслийн алдааны дараа тусгаарласан хэрэгсэл суулгахыг туршиж үзэх боловч
нийтлэг машины тохиргоог өөрчилж болохгүй။ Байхгүй runtime-ийг
sandbox-д буруутгаж болохгүй, мөн нүдээ sample-г LEGACY гэж буруу тэмдэглэж болохгүй.

Өөрчилсөн/эсвэл шинээр нэмсэн sample бүрд дараахыг тэмдэглэнэ үү: SDK-ийн яг таг/runtime, build/test команд,
гарах код, протоколын/хувилбарын алдаа, хүсэлтийн метаөгөгдөл, `resultType`, cache-ийн сануулга,
ил гаргасан боломжууд болон Inspector 2.17.0-ийн үр дүн. Deprecated анхааруулга гарвал бүтэлгүйдсэнд тооцно.
Raw HTTP-ийн хувьд шаардлагатай header-ууд болон протоколын session state байхгүйг баталгаажуулна.
Зөвхөн тестэд provider-ийн хилийг mock хийнэ; live-provider шалгалтыг тусад нь тайлагнана.
Баталгаажуулалтад эхлүүлсэн process бүрийг цэвэрлэж ပိတ်ပါ။

အင်္ဂလိပ်နှင့် ဘာသာပြန်ဗားရှင်းများတွင် ဒေသတွင်း link target နှင့် fragment များကို စစ်ဆေးအတည်ပြုပါ၊
ဘာသာပြန်ပြီးသားရှိနေသည့် ချို့ယွင်းမှုများကို အသစ်ဖြစ်ပေါ်သော ချို့ယွင်းမှုများမှ ခွဲခြားပါ။ ဘာသာပြန်ဖိုင်များကို
ကိုယ်တိုင် ပြုပြင်၍မရပါ။ ပြင်ပလင့်ခ် ရရှိနိုင်မှုသည် သီးခြားကွန်ရက်
စစ်ဆေးမှုဖြစ်သည်။ syntax သာစစ်သည့် Markdown grep သည် link checker မဟုတ်ပါ။
မည်သည့်အမျိုးအစားမဆို မစစ်ဆေးရသေးခြင်း သို့မဟုတ် မအောင်မြင်ခြင်းရှိနေပါက ပျက်နေသောလင့်ခ် သုညဟု မဆိုပါနှင့်။

## Layer 1 ရလဒ်များ (ပြောင်းရွှေ့ရေး PR)

ရက်စွဲ: 2026-12-04။ Branch `leestott-migrate-samples-mcp-2026-07-28`.

### ပြုလုပ်ထားသော ပြောင်းလဲမှုများ

| လမ်းကြောင်း | ပြောင်းလဲမှု | အကြောင်းရင်း |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` log များကို `sales_summary row_count=<n>` Python မှတစ်ဆင့် `logging` (stderr သို့) အစား ပြောင်းပေးသည် `ctx.session.send_log_message` | ပရိုတိုကော Logging စွမ်းရည်ကို 2026-07-28 တွင် deprecated သတ်မှတ်ထားသည်။ SDK helper သည် baseline run တွင် `MCPDeprecationWarning` (သတိပေးချက် 4 ခု ထုတ်ပေးခဲ့သည်) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | စမ်းသပ်ဆာဗာ entry point ရှိ `logging.basicConfig(level=logging.INFO)` ခေါ်ဆိုမှုများကို | wire စမ်းသပ်မှုတွင် stderr စာကြောင်းကို မြင်နိုင်အောင်လုပ်သည် |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture က stderr ကို ဖမ်းယူသည်၊ `test_wire_mrtr_and_stderr_logging` မရှိကြောင်း အတည်ပြုသည် `notifications/message` ရှိနေသည့်တိုင် `io.modelcontextprotocol/logLevel: info`stderr စာကြောင်းကို အတည်ပြုပြီး retry က log notification မပို့ကြောင်း စစ်ဆေးသည် | ပရိုတိုကော log notification ရောက်လာသည်ဟူသော အတည်ပြုချက်ကို အစားထိုးသည် |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | အော်ပရေတာ log များကို stderr သို့ ပို့ကြောင်းနှင့် ပရိုတိုကော log notification များကို မထုတ်ကြောင်း သင်ခန်းစာစာသားတွင် ယခုဖော်ပြထားသည်၊ `08-Testing` ပြထားသည် `-W error` pytest command တစ်ခု | အင်္ဂလိပ်သင်ခန်းစာများကို ကုဒ်နှင့် ကိုက်ညီစေရန် |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | အပ်ဒိတ်လုပ်ထားသော အတန်းများနှင့် "2026-12-04 ပြန်လည်အတည်ပြုခြင်း" အပိုင်းခွဲ | ကွဲလွဲချက်နှင့် အထောက်အထားကို မှတ်တမ်းတင်ရန် |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 2026-07-28 ဟု ဖော်ပြထားသည် (2025-11-25 ဖြစ်ခဲ့သည်) | ခေတ်မမီတော့သော အညွှန်း၊ ကုဒ်တွင် ရှိပြီးသားအသုံးပြုမှုမှာ `serveStdio` နှင့် `legacy: "reject"` |
| `changelog.md` | "2026 ခုနှစ် ဒီဇင်ဘာ 4 ရက်" အကြောင်းအရာအသစ် | အရေးပါသောပြောင်းလဲမှုများအတွက် repository သတ်မှတ်ချက် |

### SDK ဗားရှင်း မြှင့်တင်မှုများ

မရှိပါ။ manifest တိုင်းသည် AGENTS.md ၏ ရည်မှန်းထားသော pin များနှင့် ကိုက်ညီပြီးဖြစ်သည် (Python `mcp`
2.3.0၊ Node adapter 2.1.2 ပါဝင်သော TypeScript 2.4.0၊ C# net10.0 ပေါ်ရှိ 2.4.0၊ Java SDK
Spring AI 2.1.0 ပါဝင်သော 2.2.0၊ `rmcp` 3.12.1၊ Inspector 2.17.0). အထက်ပါ SDK ဇယားရှိ ပံ့ပိုးမှုအနိမ့်ဆုံးဗားရှင်းများကို သီးခြားဖော်ပြထားပြီး မည်သည့်အရာကိုမျှ downgrade မလုပ်ခဲ့ပါ။
အထက်ပါ SDK ဇယားတွင် ပံ့ပိုးမှုအနိမ့်ဆုံးများကို သီးခြားဖော်ပြထားပြီး မည်သည့်အရာကိုမျှ downgrade မလုပ်ခဲ့ပါ။

### အတည်ပြုထားသော entry point များ (ပြောင်းလဲရန်မလိုသော static review)

| ဧရိယာ | အထောက်အထား | ရလဒ် |
| --- | --- | --- |
| TypeScript/JavaScript client များ | `versionNegotiation` 2026-07-28 အထိ pin လုပ်ထားသည် | ခေတ်မီသည်၊ ပြောင်းလဲမှုမရှိ |
| TypeScript/JavaScript stdio ဆာဗာများ | `serveStdio(..., { legacy: "reject" })` | ခေတ်မီသည်၊ ပြောင်းလဲမှုမရှိ |
| TypeScript/JavaScript HTTP ဆာဗာများ | `createMcpHandler` တောင်းဆိုမှုတစ်ခုချင်း transport | ခေတ်မီသည်၊ ပြောင်းလဲမှုမရှိ |
| C# | client တိုင်းသည် `McpClientOptions { ProtocolVersion = "2026-07-28" }`ကို သတ်မှတ်ထားသည်၊ HTTP ဆာဗာများက `WithHttpTransport(o => o.Stateless = true)` | ခေတ်မီသည်၊ ပြောင်းလဲမှုမရှိ |
| Java | import တိုင်းသည် `io.modelcontextprotocol.modern.*`ဖြစ်သည်၊ Spring AI ဆာဗာများက `MODERN` | ခေတ်မီသည်၊ ပြောင်းလဲမှုမရှိ |
| Rust stdio ဆာဗာများ (`01-first-server/solution/rust`, `samples/rust`) | ၎င်းတို့က `.serve(stdio())` ကို ခေါ်ပြီး `supported_protocol_versions()` အဖြစ် အစားထိုးသတ်မှတ်သည် `[V_2026_07_28]` သာဖြစ်သည်။ rmcp 3.12.1 တွင် `serve_server_with_ct_inner` ဖြေကြားသည် `server/discover`, ပြည့်စုံသော inline `_meta`ပါသည့် ပထမဆုံးတောင်းဆိုချက်ကို လက်ခံပြီး `initialize` ကို ငြင်းပယ်သည် `negotiate_protocol_version` အကြောင်းမှာ `serve()` လက်ဆွဲနှုတ်ဆက်မှုပါသော ဗားရှင်းကို မတွေ့ရှိသောကြောင့်ဖြစ်သည်။ client ဘက်တွင် | နှင့်ပတ်သက်သော စာရင်းစစ် သတိပြုချက်သည် သက်ဆိုင်သည်။ **Source ဖတ်ရှုမှုအရ ခေတ်မီသည်၊ လုပ်ဆောင်၍** (အတည်မပြုရသေး၊ Rust toolchain မတပ်ဆင်ထား၊ Rust ဖိုင် မပြောင်းလဲခဲ့) |
| Python `docs_client.py` | မူရင်းတန်ဖိုးမှာ `PROTOCOL_VERSION` အမှန်တကယ် `send_discover`; `--legacy-server` ပြင်ပ endpoint ကို တိတိကျကျ သတ်မှတ်ထားမှသာ ရွေးချယ်အသုံးပြုနိုင်ပြီး၊ stderr တွင် အသိပေးချက်ကို ထုတ်ပြကာ ထည့်သွင်းထားသော demo အတွက် ပယ်ချသည် | ရည်ရွယ်ချက်ရှိရှိ ထည့်သွင်းထားသော လိုက်ဖက်ညီမှုဆိုင်ရာ ရွေးချယ်စရာဖြစ်ပြီး ပြောင်းလဲမှုမရှိ |
| Python `ClientSession(*streams)` တွင် `05-AdvancedTopics/samples/queue_transport.py` | ဖြင့် လုပ်ဆောင်ခဲ့သည် `python -W error`: discovery တွင် 2026-07-28 ကို ဖော်ပြသည်၊ `tools/list` နှင့် `tools/call` အောင်မြင်ပြီး exit 0 | ခေတ်မီ၊ ပြောင်းလဲမှုမရှိ |
| သီးကျန်နေသော `client_example_rust.rs`, lesson-14 Sampling ဖိုင်တွဲများ | မထိခဲ့ပါ | ဖယ်ရှားရေးအလွှာတွင် ပါဝင်သည် |

### အတည်ပြုစစ်ဆေးမှု အထောက်အထား

Host runtime များကို သီးခြား session ဖိုင်တွဲတစ်ခုတွင် ပြင်ဆင်ပေးခဲ့ပြီး မျှဝေသုံးစွဲသော
ပတ်ဝန်းကျင်ကို မပြောင်းလဲခဲ့ပါ။ Python 3.13.17 (တရားဝင် NuGet ပက်ကေ့ချ်), Node 26.14.0
(ကို တရားဝင် `SHASUMS256.txt`) နှင့် npm 11.21.3 တို့နှင့် SHA-256 ဖြင့် တိုက်စစ်အတည်ပြုခဲ့သည်။

| စစ်ဆေးမှု | သတ်မှတ်ထားသော လမ်းညွှန်မှ (မှ) | ရလဒ် |
| --- | --- | --- |
| ပြင်ဆင်ချက်မလုပ်မီ Labs အခြေခံအခြေအနေ | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` တွင် `11-MCPServerHandsOnLabs/solution` | အောင်မြင်မှု 39 ခု၊ ကျော်သွားမှု 1 ခု၊ `MCPDeprecationWarning` မှ `server.py:99` |
| Filter က ကုဒ်ဟောင်းကို ဖမ်းမိသည် | မူလ `server.py` ကို ပြန်ထား၍ အလားတူ command ကို အသုံးပြုသည် | မအောင်မြင်မှု 4 ခု |
| ပြင်ဆင်ပြီးနောက် Labs | အလားတူ command | အောင်မြင်မှု 39 ခု၊ ကျော်သွားမှု 1 ခု၊ သတိပေးချက်မရှိ (နောက်ဆုံးအကြိမ် လုပ်ဆောင်ချိန် 2026-12-04 16:42 UTC) |
| Labs ကို ထည့်သွင်းခြင်းနှင့် compile လုပ်ခြင်း (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | requirements ပျက်နေခြင်းမရှိ၊ exit 0 |
| TypeScript stdio build | `npm ci` ထို့နောက် `npm run build` တွင် `03-GettingStarted/05-stdio-server/solution/typescript` | Exit 0 |
| TypeScript stdio wire | stdio ဖြင့် raw JSON-RPC | `server/discover` ပြန်ပေးသည် `resultType: "complete"` နှင့် `supportedVersions: ["2026-07-28"]`; `tools/list` နှင့် `tools/call` အောင်မြင်သည်၊ `ping` နှင့် `initialize` -32601 ကို ပြန်ပေးသည်၊ stdout တွင် JSON-RPC သာ ပါဝင်သည် |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI၊ `--protocol-era modern`, `tools/list` နှင့် `tools/call` | အောင်မြင်သည် |
| Queue သယ်ယူပို့ဆောင်ရေး နမူနာ | `python -W error queue_transport.py` တွင် `05-AdvancedTopics/samples` | Exit 0 |
| Markdown lint | `markdownlint-cli2` ပြောင်းလဲထားသော Markdown ဖိုင် 7 ခုတွင်၊ base နှင့် နှိုင်းယှဉ်ထားသည် | စစ်ဆေးတွေ့ရှိချက် 351 ခုမှာ မပြောင်းလဲ၊ အသစ်တွေ့ရှိချက်မရှိ (အားလုံးသည် ယခင်ကတည်းက ရှိနေပြီး အများစုမှာ MD013/MD022/နှင့် MD032 တို့သည် အဟောင်းထဲတွင် `changelog.md` entry များ) |
| ဒေသတွင်း link များနှင့် fragment များ | ပြောင်းလဲထားသော Markdown ဖိုင် 7 ခုအပေါ် script | ဒေသတွင်း link 80 ခုကို စစ်ဆေးခဲ့ပြီး၊ ပျောက်နေသော link 0 ခု၊ မှားယွင်းသော fragment 0 ခု |

### အတည်မပြုရသေးသော အရာများနှင့် ပိတ်ဆို့မှုများ

- **Labs database စမ်းသပ်မှုများ.** စမ်းသပ်မှုတစ်ခုကို ကျော်သွားသည်၊ အကြောင်းမှာ `TEST_DATABASE_URL` ကို မသတ်မှတ်ထားသောကြောင့်ဖြစ်သည်။ အမှန်တကယ် PostgreSQL/pgvector ကို မရရှိနိုင်ခဲ့ပါ။
- **ဒေသတွင်း `httpx2` pin.** `requirements-test.txt` သည် 2.17.0 ကို pin လုပ်ထားသည်၊ ချိတ်ဆက်နိုင်သော တစ်ခုတည်းသော index မှာ (ခေတ်နောက်ကျနေသော Microsoft ပက်ကေ့ချ် proxy ဖြစ်ပြီး) 2.16.2 အထိသာ ရရှိနိုင်ကာ `files.pythonhosted.org` ဤ host မှ TLS handshake မအောင်မြင်ပါ။ ဒေသတွင်း Labs suite ကို 2.16.2 ဖြင့် လုပ်ဆောင်ခဲ့သည်။ TLS ကို ကျော်လွှားသည့် flag များနှင့် global install များကို အသုံးမပြုခဲ့ပါ။ **ညှိနှိုင်းရေးမှူးက တင်ပြထားသော Upstream CI အပ်ဒိတ်:** [layer 1 Linux labs job](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) အတိအကျ ထည့်သွင်းခဲ့သည် `mcp==2.3.0` နှင့် `httpx2==2.17.0`; `python -m pytest -q` ပြန်ပေးခဲ့သည် `39 passed, 1 skipped in 3.00s` တွင် `2026-12-04T16:51:34.6614726Z`။ ယင်းက CI တွင် exact-pin ဖြင့် offline Labs လုပ်ဆောင်နိုင်မှုကို ဖြေရှင်းပေးသော်လည်း ဒေသတွင်း mirror ကန့်သတ်ချက်ကို မဖြေရှင်းပေးပါ။
- **Labs server အတွက် Inspector.** ဤပြောင်းလဲမှုအတွက် ပြန်လည်မလုပ်ဆောင်ခဲ့ပါ၊ အစောပိုင်းမှတ်တမ်းတင်ထားသော run သည် `VALIDATION.md`တွင်ရှိသည်။ stdio wire စမ်းသပ်မှုက အလားတူလုပ်ဆောင်မှုကို စမ်းသပ်သည်။
- **Inspector web mode.** Inspector 2.17.0 သည် မူလအားဖြင့် legacy protocol ကာလကို အသုံးပြုသဖြင့် modern-only server များနှင့် CLI ကို သီးခြားစမ်းသပ်လုပ်ဆောင်ပါက `--protocol-era modern` ကို ထည့်မပေးလျှင် ပယ်ချသည်။ ရှိပြီးသား `npm run inspector` script များနှင့် README များကို မပြောင်းလဲခဲ့ပါ၊ အသုံးပြုသူများက UI တွင် modern ကာလကို ရွေးချယ်နိုင်သည်။ လေ့လာတွေ့ရှိချက်အဖြစ်သာ မှတ်တမ်းတင်ထားသည်။
- **TypeScript stdio version pinning.** `serveStdio` သည် connection ကို ပထမ request ၏ version အတိုင်း pin လုပ်ထားသည်။ ပထမ request အဖြစ် မမှန်ကန်သော `protocolVersion` ကို ပို့ပါက -32022 ကို ပြန်ပေးသည်၊ သို့သော် ပထမ request အောင်မြင်ပြီးနောက် အခြား version တစ်ခုကို ပယ်ချခြင်းမရှိပါ။ ယင်းသည် TypeScript SDK 2.4.0 migration note နှင့် ကိုက်ညီပြီး နမူနာ၏ ချို့ယွင်းချက်မဟုတ်ပါ။
- **layer 1 တွင် မလုပ်ဆောင်ခဲ့ပါ:** Java၊ C# နှင့် Rust နမူနာများ (JDK/Maven၊ .NET SDK သို့မဟုတ် Rust toolchain တို့ကို ပြင်ဆင်မထားခဲ့သလို ထိုကုဒ်များကိုလည်း မပြောင်းလဲခဲ့ပါ), ထို့အပြင် layer 1 က မထိခဲ့သော နမူနာ suite များလည်း ပါဝင်သည်။ ယင်းတို့ကို ပံ့ပိုးမှုမရှိခြင်း သို့မဟုတ် LEGACY အခြေအနေဟု မယူဆပါနှင့်။
- **Repository link အခြေခံအခြေအနေ (ညှိနှိုင်းရေးမှူးက တင်ပြထားသော).** ခြေရာခံထားသော Markdown ဖိုင် 8,375 ခုနှင့် ဒေသတွင်းရည်မှန်းချက်ဖြစ်နိုင်သော link 36,470 ခုကို စစ်ဆေးခဲ့ပြီး inline-code false positive 56 ခုကို ဖယ်ထုတ်ခဲ့သည်။ ပျောက်နေသော ဒေသတွင်းရည်မှန်းချက်များ - အင်္ဂလိပ် 0 ခု၊ ထုတ်လုပ်ထားသော ဘာသာပြန်များ 2,413 ခု (ဥပမာ `translations/ar/01-CoreConcepts/README.md:71` သို့ `./mcp-2026-07-28-release-candidate.md`, နှင့် `translations/ar/02-Security/README.md:492` သို့ `./mcp-security-best-practices-2025.md`)။ ယင်းတို့သည် ဤလုပ်ငန်းမတိုင်မီကတည်းက ရှိနေပြီး လက်ဖြင့်ပြင်ဆင်၍ မရပါ။ ပြင်ပ HTTP link များ (တွေ့ရှိမှု 54,630 ခု) နှင့် fragment ပါဝင်သော link 973 ခုကို မစစ်ဆေးခဲ့သဖြင့် repository တစ်ခုလုံးတွင် “ပျက်နေသော link လုံးဝမရှိ” ဟု မဆိုထားပါ။

### အမျိုးအစားခွဲထားသော grep ခြွင်းချက်များ

သုညကိုက်ညီမှုသာရသည့် grep ကို ရည်ရွယ်ချက်ရှိရှိ မပြုလုပ်ခဲ့ပါ။
ကာကွယ်ထားသော migration သင်ခန်းစာ၏ အပြင်ဘက်တွင် ကျန်ရှိသောတွေ့ရှိချက်များမှာ -

- မရှိကြောင်း အတည်ပြုသည့် အနုတ်လက္ခဏာ assertion များ၊ `Mcp-Session-Id` မရှိကြောင်း စစ်ဆေးခြင်း - `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, Java နှင့် Rust စမ်းသပ်မှုများ။
- `05-AdvancedTopics/tests/test_advanced.py:195`, `ping` နှင့် `logging/setLevel` တို့ကို ပယ်ချကြောင်း အတည်ပြုသည့်အရာ။
- သမိုင်းဆိုင်ရာ သို့မဟုတ် ရှင်းလင်းချက်ဆိုင်ရာ `2025-11-25` အတွင်းရှိ စာသား `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` နှင့် `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` နှင့် `03-GettingStarted/tests/python/test_sampling.py` တို့သည် layer 1 တွင် ရှိခဲ့ပြီး နှစ်ခုစလုံးကို layer 2 တွင် ဖယ်ရှားခဲ့သည်။
- အားလုံးသော `translations/` အကြောင်းအရာများကို ပြင်ဆင်မည့်အစား ပြန်လည်ထုတ်လုပ်သည်။

### ဘာသာပြန်ကို ပြန်လည်ထုတ်လုပ်ရန်လိုသော အင်္ဂလိပ်ဖိုင်များ

Markdown ကိုသာ ဘာသာပြန်ထားသည်။ `translations/` ကို မပြုပြင်ခဲ့ပါ။

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Markdown မဟုတ်သော ပြောင်းလဲမှုများ (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) နှင့် ဤလုပ်ငန်းအစီရင်ခံစာကို ပြန်လည်ထုတ်လုပ်ရန် မလိုပါ။

## Layer 2 ရလဒ်များ (ဖယ်ရှားရေး PR)

ရက်စွဲ: 2026-12-04။ Branch `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` တွင်
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

သည် [ဖယ်ရှားမှုမှတ်တမ်း](#removal-ledger) အမှန်တကယ် ဖျက်ခဲ့သည့်အရာတစ်ခုစီနှင့် ၎င်း၏
အစားထိုးမှုကို မှတ်တမ်းတင်ထားသည်။ SDK တိုးမြှင့်မှု၊ သင်ရိုးသစ်နမူနာ သို့မဟုတ် ဘာသာပြန်ကို လက်ဖြင့်ပြင်ဆင်ခြင်း မရှိပါ။

### ဖယ်ရှားမှုများအတွက် အတည်ပြုစစ်ဆေးမှု အထောက်အထား

ဒေသတွင်း runtime: သီးခြား CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, နှင့် httpx2 **2.16.2**.
Provider version သည် စစ်ဆေးရေးအစားထိုးတန်ဖိုးသာဖြစ်ပြီး repository ၏
OpenAI 3.61.0 pin မဟုတ်ပါ၊ အောက်ပါကန့်သတ်ချက်ကို ကြည့်ပါ။ manifest ကို မည်သည့်အရာမှ လျှော့ချပြင်ဆင်ခြင်းမရှိပါ။
Node 26.14.0 သည် သိမ်းဆည်းထားသော Inspector 2.17.0 launcher ကို တိုက်ရိုက်လုပ်ဆောင်ပြီး၊
`MCP_CATALOG_PATH` ကို အသုံးပြုသူ၏ home အစား session artifact များအတွက်သာ သတ်မှတ်ထားသည်။
အောက်ပါ command များကို အခြားနေရာဟု မဖော်ပြထားပါက repository root မှ လုပ်ဆောင်သည်။

| စစ်ဆေးမှု | Command သို့မဟုတ် အထောက်အထား | ရလဒ် |
| --- | --- | --- |
| ပစ်မှတ်ထားသော ဆက်လက်စမ်းသပ်မှု/auth regression များ | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 4.20 စက္ကန့်အတွင်း အောင်မြင်မှု 11 ခု၊ သတိပေးချက်မရှိ |
| ကျန်ရှိသော Module 03 Python suite | တူညီသော warning flag များဖြင့် `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 39.72 စက္ကန့်အတွင်း အောင်မြင်မှု 47 ခု၊ အမှန်တကယ် SDK stdio/HTTP၊ provider တိုက်ရိုက်ဆက်သွယ်သည့် နယ်နိမိတ်ကို mock လုပ်ထားပြီး သတိပေးချက်မရှိ |
| စုဆောင်းမှု၊ dependencies၊ syntax | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | စုဆောင်းထားမှု 47 ခု၊ requirements ပျက်နေခြင်းမရှိ၊ exit 0 |
| Suite ရွေးချယ်မှုနှင့် registry | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | အောင်မြင်မှု 51 ခု၊ လုပ်ဆောင်နိုင်သော suite root 30 ခု ရွေးချယ်ထားပြီး၊ အနားပေးထားသော sample root မရှိ |
| လက်ရှိအသုံးပြုနေသော MRTR အစားထိုးမှု | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Exit 0; `Protocol: 2026-07-28 complete`, tool 7 ခု၊ resource/prompt ရလဒ်များ၊ `beginner brief about weather`, လေ့လာတွေ့ရှိချက် 3 ခု |
| Inspector၊ စမ်းသပ်မှုအတွက်သာ fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; ဖြင့် ထပ်လုပ်ပါ `--method tools/call --tool-name list_records` | စာရင်းပြုစုသည် `record` နှင့် `list_records`; စာရင်းအလွတ်ကို ပြန်ပေးသည်၊ `isError: false`; exit 0 |
| Inspector၊ ကျန်ရှိသော MRTR server | အလားတူ `tools/list` နှင့် command `05-AdvancedTopics/samples/advanced_server.py` | လက်ရှိအသုံးပြုနေသော tool 7 ခု၊ exit 0။ အပြန်အလှန်လုပ်ဆောင်သည့် elicitation ကို ဤ CLI ခေါ်ဆိုမှုမဟုတ်ဘဲ SDK client/စမ်းသပ်မှုများက စမ်းသပ်ခဲ့သည် |
| အင်္ဂလိပ် ဒေသတွင်း link နှင့် anchor အားလုံး | ဖတ်ရန်သာ `md_link_audit.py --english` layer 1 session မှ၊ ဤ session တွင် JSON အစီရင်ခံစာဖြင့် | အင်္ဂလိပ် Markdown ဖိုင် 177 ခု၊ ဒေသတွင်း link 1,696 ခု၊ ပျောက်နေသောရည်မှန်းချက် 0 ခု၊ မှားယွင်းသော fragment 0 ခု၊ မရယူစစ်ဆေးထားသော ပြင်ပ link 1,061 ခု |
| Repository တစ်ခုလုံးရှိ ဒေသတွင်းရည်မှန်းချက်များ | ညှိနှိုင်းရေးမှူး၏ inline/ဖျက်မှုများကို staging လုပ်ပြီးနောက် ကိုးကားထားသော PowerShell စစ်ဆေးမှု | Markdown ဖိုင် 8,372 ခု၊ ဒေသတွင်းရည်မှန်းချက် ဖြစ်နိုင်သောနေရာ 36,370 ခု၊ အင်္ဂလိပ်တွင် ပျောက်ဆုံးမှု 0 ခု၊ ထုတ်လုပ်ထားသော ဘာသာပြန်များတွင် ပျောက်ဆုံးမှု 2,468 ခု |
| ကာကွယ်ထားသောဖိုင်များနှင့် ဖျက်မှုများ | `git diff --cached --exit-code` ဘာသာပြန်များ၊ ဘာသာပြန်ထားသောပုံများ၊ what's-changed သင်ခန်းစာနှင့် Module 05 အစားထိုးသင်ခန်းစာ နှစ်ခုအတွက်၊ ဖျက်ထားသော လမ်းကြောင်းအားလုံး၏ ဖိုင်စနစ်တည်ရှိမှုကို စစ်ဆေးခဲ့သည် | ကာကွယ်ထားသောအကြောင်းအရာများ မပြောင်းလဲ၊ ဖျက်ထားသောရည်မှန်းချက်များ မရှိတော့ |

ဆက်လက်ထိန်းသိမ်းထားသော လွှမ်းခြုံမှု: ကြားဖြတ် `input_required` နှင့် ပြီးပြည့်စုံသောရလဒ်များ၊ discovery၊
cache hint များ၊ မပံ့ပိုးသော version အမှားများ၊ elicitation စွမ်းရည်မရှိခြင်း၊
ပြုပြင်ထားသော/သက်တမ်းကုန် state၊ ပြောင်းလဲထားသော argument များ၊ မှားယွင်းသော tool ကို ပြန်သုံးခြင်း၊ အထောက်အထားစိစစ်ထားသော
subject ချိတ်ဆက်မှု၊ လက်ခံထားသော/ငြင်းပယ်ထားသော/ပယ်ဖျက်ထားသော input နှင့် ထပ်တူညီသော replay။
raw authorization retry များသည် ယခုအခါ JSON-RPC ID အသစ်များကို အသုံးပြုသည်။ ရှိပြီးသား အနုတ်လက္ခဏာ
ဖယ်ရှားထားသော header များအတွက် wire assertion/method များကို ဆက်လက်ထိန်းသိမ်းထားသည်။

### ဖယ်ရှားမှုများအတွက် ကျန်ရှိသော ကန့်သတ်ချက်များ

- **Markdown lint သန့်ရှင်းမှုမရှိပါ.** မူလ `markdownlint-cli2` Markdown ဖိုင် 10 ခုတွင်
  လုပ်ဆောင်ပါက layer 1
  အခြေခံအခြေအနေရှိ 747 ခုနှင့် နှိုင်းယှဉ်လျှင် တွေ့ရှိချက် 757 ခုရှိသည်။ MD013 သာ (ကော်လံ 80 အကျယ်ရှိ စာကြောင်းအရှည်) အသစ်ထည့်ထားသောစာကြောင်းများတွင် တွေ့ရပြီး၊ အဓိကအားဖြင့်
  လိုအပ်သော inventory/အထောက်အထားဇယားများဖြစ်သည်။ အရှည်နှင့်မသက်ဆိုင်သော စည်းမျဉ်းသစ် ချိုးဖောက်မှုမရှိပါ။
  Repository က သင့်လျော်သော စာကြောင်းအရှည်ကို တောင်းဆိုထားပြီး တင်းကျပ်သော ကန့်သတ်ချက်မဟုတ်ပါ။ ရှိပြီးသား
  ပုံစံချထားမှုကို ဤဖယ်ရှားရေးအလွှာ၏ တစ်စိတ်တစ်ပိုင်းအဖြစ် ပြန်လည်မပြင်ဆင်ခဲ့ပါ။
- **ဒေသတွင်း dependency အစုအတိအကျ: အတည်မပြုရသေး.** သတ်မှတ်ထားသော ပက်ကေ့ချ် proxy
  တွင် OpenAI ကို 3.60.0 အထိသာ ရရှိနိုင်သောကြောင့် မပြောင်းလဲထားသော
  `openai==3.61.0` လိုအပ်ချက်ကို ထည့်သွင်း၍မရပါ။ တိုက်ရိုက် PyPI သို့ ချိတ်ဆက်ရာတွင် TLS handshake မအောင်မြင်ပါ၊
  `files.pythonhosted.org`။ စမ်းသပ်မှု 47 ခုကို စစ်ဆေးရေး OpenAI 3.60.0 ဖြင့် လုပ်ဆောင်ထားသည်။
  ထို့ကြောင့် provider pin အတိအကျဖြစ်ကြောင်း မသက်သေပြနိုင်ပါ။ လုံခြုံမှုမရှိသော TLS ကျော်လွှားမှု၊
  မျှဝေသုံးစက်ဆက်တင် ပြောင်းလဲမှု သို့မဟုတ် repository pin ပြောင်းလဲမှုတို့ကို မပြုလုပ်ခဲ့ပါ။
- **ထုတ်လုပ်ထားသော ဘာသာပြန်များကို ပြန်လည်ထုတ်လုပ်ရန်လိုသည်.** ပျောက်နေသော ဒေသတွင်း
  ရည်မှန်းချက်များထဲတွင် အခြေခံအခြေအနေမှ 2,413 ခုအပြင် **အသစ်ဖြစ်သော ခေတ်နောက်ကျ link 55 ခု**:
  `translations/<language>/03-GettingStarted/02-client/README.md` သည် ဆက်လက်ညွှန်းဆိုနေသည်
  သို့ `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  အင်္ဂလိပ် client source သည် ယခုအခါ အလုပ်လုပ်နိုင်သော ဖြေရှင်းချက်ကို ညွှန်းဆိုထားသည်။ ပြန်လည်ထုတ်လုပ်ပါ
  လက်ဖြင့်ပြင်ဆင်ခြင်း သို့မဟုတ် မှားယွင်းသော code shim ကို ဆက်လက်ထားရှိခြင်းအစား counterpart 55 ခုလုံးကို။
- **Link အကျယ်အဝန်း.** Repository တစ်ခုလုံး၏ regex စစ်ဆေးမှုသည် ပြင်ပ
  link ဖြစ်နိုင်ခြေ 54,491 ခုကို မရယူစစ်ဆေးသကဲ့သို့ fragment ပါဝင်သော ဖြစ်နိုင်ခြေ 981 ခုကိုလည်း အတည်မပြုပါ။
  သီးခြား အင်္ဂလိပ်စစ်ဆေးမှုသည် ဒေသတွင်း Markdown fragment များကို အတည်ပြုသော်လည်း ဘာသာပြန်ထားသော
  anchor အားလုံး သို့မဟုတ် render လုပ်ထားသော site တစ်ခုလုံးကို မစစ်ဆေးပါ။ ဖြစ်နိုင်ခြေရှိသည့် အရေအတွက်များသည်
  အစောပိုင်းစစ်ဆေးမှုနှင့် ကွဲပြားသည်၊ အကြောင်းမှာ inline-code false positive များကို ပိုစောစီးစွာ ဖယ်ထုတ်သောကြောင့်ဖြစ်သည်။
  ဤအချက်သည် အင်္ဂလိပ်ဒေသတွင်းညွှန်းဆိုချက်များတွင် ပျက်နေမှု သုညဖြစ်ကြောင်းသာ ဆိုလိုပြီး repository တစ်ခုလုံးတွင် သုညဟု မဆိုလိုပါ။
- **မပြောင်းလဲသော နမူနာ runtime များ.** Rust၊ Java နှင့် C# တို့ကို ဒေသတွင်းတွင် မလုပ်ဆောင်ခဲ့ပါ၊
  သက်ဆိုင်ရာ SDK တစ်ခုမျှ ထည့်သွင်းထားခြင်းမရှိသလို ၎င်းတို့၏ source ကိုလည်း မပြောင်းလဲခဲ့ပါ။
  အမှန်တကယ် provider ခေါ်ဆိုမှုများနှင့် cloud authorization တို့သည် **အတည်မပြုရသေးပါ** မရှိဘဲ
  အထောက်အထား။ fixture အသစ်သည် စမ်းသပ်မှုအတွက်သာဖြစ်ပြီး အသုံးပြုနိုင်သော သင်ခန်းစာအသစ်မဟုတ်ပါ။
- **Literal zero-grep ရရှိထားသည်ဟု ရည်ရွယ်ချက်ရှိရှိ မဆိုထားပါ.** ဖယ်ရှားထားသော feature များ၏ စကားလုံးများ
  အနုတ်လက္ခဏာစမ်းသပ်မှုများ၊ သမိုင်းမှတ်တမ်းများ၊ deprecation ရှင်းလင်းချက်များ၊
  ကာကွယ်ထားသော what's-changed သင်ခန်းစာ၊ မပြောင်းလဲနိုင်သော ဘာသာပြန်များနှင့် Apps
  ကိရိယာအမည်တို့တွင် ဆက်လက်ပါရှိသည်။ အသုံးပြုနေသော lesson-14 Sampling implementation များကို ဖျက်ထားသည်။ အမည်များကို
  သုညရလဒ် အတင်းရရှိအောင် မဖုံးကွယ်ထားပါ။

### layer 2 ပြန်လည်ထုတ်လုပ်ရန်အတွက် အင်္ဂလိပ်ရင်းမြစ်များ

ပြောင်းလဲထားသော ဤအင်္ဂလိပ်ရင်းမြစ်များကို အောက်တွင်ဖော်ပြထားသော ထုတ်လုပ်ထားသည့်ဘာသာစကားများအတွက် ပြန်လည်ထုတ်လုပ်ပါ။
ဘာသာပြန်ထားသောဖိုင်များကို ကိုယ်တိုင်မပြင်ဆင်ပါနှင့်။

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

ဖျက်ထားသော ဤရင်းမြစ်များနှင့် သက်ဆိုင်သည့် ခေတ်မမီတော့သော ထုတ်လုပ်ပြီးဖိုင်များကို
ဘာသာပြန်လုပ်ငန်းစဉ်မှတစ်ဆင့် ပြန်လည်ညှိနှိုင်းပါ သို့မဟုတ် ဖယ်ရှားပါ။

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

ဤလုပ်ငန်းအစီရင်ခံစာနှင့် Markdown မဟုတ်သော fixture/ဖွဲ့စည်းပုံ/စမ်းသပ်ဖိုင်များကို
ဘာသာပြန်ပြန်လည်ထုတ်လုပ်ရန် မလိုအပ်ပါ။ ရှိပြီးသား ထုတ်လုပ်ထားသောလင့်ခ်များသည်
ထိုလုပ်ငန်းစဉ် မလုပ်ဆောင်မချင်း ခေတ်မမီဘဲ ရှိနေနိုင်သည်။ ဤ PR တွင် ပြင်ဆင်ပြီးဟန်ဆောင်ထားခြင်း မရှိပါ။

### ဘာသာပြန်ရှင်းလင်းရေးတောင်းဆိုမှု៖ ပိတ်ဆို့နေသည်

နောက်ဆက်တွဲတောင်းဆိုမှုတွင် ခေတ်မမီတော့သော ဘာသာပြန်များကို ဖျက်ရန် တောင်းဆိုခဲ့သည်။ ခြေရာခံထားသောလမ်းကြောင်းများကို စစ်ဆေးရာတွင်
တွေ့ရှိခဲ့သည်မှာ **အမှန်တကယ် orphan ဖြစ်နေသော ဘာသာပြန်ဖိုင် 165 ဖိုင်**: အထက်တွင်ဖော်ပြထားသော ဖျက်ထားသည့် အင်္ဂလိပ် README လမ်းကြောင်း သုံးခုစလုံးတွင်
ထုတ်လုပ်ထားသော ဘာသာစကား 55 မျိုးလုံး၌ သက်ဆိုင်ရာဖိုင်များ ရှိသည်။
ဘာသာပြန်ထားသော lesson-14 အမြစ် README 55 ခုတွင် အင်္ဂလိပ်ရင်းမြစ်တစ်ခု (ယခု
အစားထိုးမှတ်စု)ရှိပြီး၊ Rust လင့်ခ်ဟောင်းများပါရှိသည့် client သင်ခန်းစာ 55 ခုတွင်လည်း အလားတူဖြစ်သည်။
ဤဖိုင် 110 ဖိုင်ကို အစားထိုးထုတ်လုပ်ရန် လိုအပ်ပြီး ဖိုင်တစ်ခုလုံး ဖျက်ရန် မဟုတ်ပါ။

မှတ်တမ်းတင်ထားသော Co-op Translator လုပ်ငန်းစဉ်သည် ဤ branch တွင် မရှိပါ။
`.github/workflows/` ပါဝင်သည်မှာ `samples-ci.yml`သာဖြစ်သည်။ Repository ၏ လက်ရှိ
လုပ်ငန်းစဉ်စာရင်းတွင်လည်း ဘာသာပြန်/ရှင်းလင်းရေးလုပ်ငန်းစဉ် မရှိပါ။ ထို့ကြောင့်
အလိုအလျောက်ရှင်းလင်းမှုကို လုပ်ဆောင်၍မရခဲ့ပါ။ ကိုယ်တိုင်ထုတ်လုပ်ထားသောဖိုင်များကို ပြင်ဆင်ခြင်း သို့မဟုတ်
ဖျက်ရေး script ဖြင့် အစားထိုးဖြေရှင်းခြင်း မလုပ်ခဲ့ပါ။ Repository ထိန်းသိမ်းသူများသည်
orphan ဖြစ်နေသောဖိုင် 165 ဖိုင်ကို ပြန်လည်ညှိနှိုင်းရန်နှင့် သက်ရောက်မှုရှိသောရင်းမြစ်များကို
ပြန်လည်ထုတ်လုပ်ရန် အတည်ပြုထားသည့် ဘာသာပြန်လုပ်ငန်းစဉ်ကို ပြန်လည်ရယူရန် လိုအပ်သည်။ ဤ PR က လုပ်ဆောင်ပြီးဟု မဆိုထားပါ။

## Layer 3 ရလဒ်များ (feature PR)

ရက်စွဲ: 2026-12-04။ နမူနာအသစ်များသည် ပထမဆုံးထောက်ပံ့သည့် အနိမ့်ဆုံးဗားရှင်းသို့ ပြန်လျှော့မည့်အစား repository တွင် ရှိပြီးသား target pin များကို အသုံးပြုသည်။ ထုတ်လုပ်ထားသော ဘာသာပြန်များကို မပြင်ဆင်ထားပါ။
ထုတ်လုပ်ထားသော ဘာသာပြန်များကို မပြင်ဆင်ထားပါ။

### Stateless core နမူနာ

ထည့်သွင်းထားသည် [03.17](../03-GettingStarted/17-stateless-core/README.md) Python၊
TypeScript နှင့် C# server များနှင့် SDK client များဖြင့်။ သီးခြား HTTP listener နှစ်ခုသည် ကန့်သတ်ထားသော in-process store တစ်ခုကို မျှဝေပြီး၊ တတိယ listener သည် round-robin ဖြင့် ပို့ဆောင်ပေးသည်။
သီးခြား HTTP listener နှစ်ခုသည် ကန့်သတ်ထားသော in-process store တစ်ခုကို မျှဝေပြီး၊ တတိယ listener သည် round-robin ဖြင့် ပို့ဆောင်ပေးသည်။
ဤစမ်းသပ်မှုသည် listener အချင်းချင်း handle များကို အတည်ပြုခြင်းဖြစ်ပြီး သီးခြား process များအကြား တာရှည်ခံသိမ်းဆည်းမှုကို မဟုတ်ပါ။
listener အားလုံးသည် loopback သာ အသုံးပြုသည်။ သင်ကြားရေးအတွက် အများမြင်နိုင်သော အထောက်အထားများသည် အမှန်တကယ်
authentication မဟုတ်သကဲ့သို့၊ `clientInfo` owner ကို မည်သည့်အခါမျှ မသတ်မှတ်ပေးပါ။

| အကောင်အထည်ဖော်မှု | Pin အသစ်များ | Build/လုပ်ဆောင်မှုအထောက်အထား | Inspector 2.17.0၊ modern STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Python 3.13.17 တွင် စမ်းသပ်မှုငါးခု အောင်မြင်ခဲ့သည်၊ `-W error`; local httpx2 သည် 2.16.2 ဖြစ်သောကြောင့် pin အတိအကျဖြင့် HTTP စစ်ဆေးမှုသည် **အတည်မပြုရသေးပါ** | `tools/list` နှင့် `tools/call create_basket` တူညီသော စစ်ဆေးမှုအခြေအနေတွင် အောင်မြင်ခဲ့သည် |
| TypeScript | modular client/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`Node 26.14.0 တွင် စမ်းသပ်မှုငါးခု အောင်မြင်ခဲ့သည် | `tools/list` နှင့် `tools/call create_basket` အောင်မြင်ခဲ့သည် |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 build: သတိပေးချက် သုညခု/အမှားများ; စမ်းသပ်မှုငါးခု အောင်မြင်ခဲ့သည် | `tools/list` နှင့် `tools/call create_basket` အောင်မြင်ခဲ့သည် |

အမိန့်များကို ဘာသာစကားတစ်ခုစီ၏ README တွင် ဖော်ပြထားသည်။ ပုံမှန် library များကိုသာ အသုံးပြုသည့် ဘုံစမ်းသပ်မောင်းနှင်မှုသည်
SDK implementation အစစ်များကို လုပ်ဆောင်ပြီး SDK client မှတစ်ဆင့် ဖြတ်သန်းသည့် HTTP
အသွားအလာအစစ်ကို မှတ်တမ်းတင်သည်။ ၎င်းသည် ရှာဖွေတွေ့ရှိမှု၊ တောင်းဆိုချက်တိုင်းရှိ metadata၊ ကိုက်ညီသော routing
header များ၊ `complete`၊ private/TTL သုညရှိသည့် tool-list hint များ၊ တည်ငြိမ်သော tool စီစဉ်မှုကို စစ်ဆေးသည်။
မထောက်ပံ့သောဗားရှင်း (`-32022`)၊ metadata မရှိခြင်း (`-32602`)၊ သတ်မှတ်ထားသော header
မကိုက်ညီခြင်း (`-32020`)၊ replica များအကြား ဆက်လက်လုပ်ဆောင်ခြင်း၊ owner မှားနေသည့်အခါ ငြင်းပယ်ခြင်း၊ ခွင့်မပြုထားသော
document key များ၊ ထပ်မံထည့်သွင်းခြင်းကို တစ်ကြိမ်သာ သက်ရောက်စေခြင်းနှင့် local HTTP နယ်နိမိတ်တွင် ပယ်ချခြင်းတို့ကို စစ်ဆေးသည်။
STDIO process အသစ်များဖြင့် ဖွင့်သည့်ဗားရှင်းကို သီးခြားစီ ငြင်းပယ်ကြောင်း စမ်းသပ်သည်။

စမ်းသပ်မှုမှတ်တမ်းတင်ကိရိယာ၏ header ပုံမှန်ပြုလုပ်မှုကြောင့် ဖုံးကွယ်နေသည့် TypeScript gateway ချို့ယွင်းချက်ကို
စစ်ဆေးမှုတွင် ဖော်ထုတ်ခဲ့သည်။ တိုက်ရိုက် chunked request များဖြင့် ပြုပြင်မှုမတိုင်မီ HTTP 500 ပြန်ဖြစ်ကြောင်း တွေ့ရှိခဲ့သည်။
Gateway သည် ယခုအခါ ဝင်လာသော `Transfer-Encoding` header ကို
နှင့်အတူ `Content-Length` ဖယ်ရှားပြီးနောက် buffered body ကို ပို့ဆောင်ပေးသည်။ `fetch`.
မျှဝေသည့် replica အချင်းချင်း စမ်းသပ်မှုသည် chunked creation နှင့် continuation request အစစ်များကို recorder မပါဘဲ gateway သုံးခုလုံးမှ တိုက်ရိုက်ပို့သည်။
မျှဝေသည့် replica အချင်းချင်း စမ်းသပ်မှုသည် chunked creation နှင့် continuation request အစစ်များကို recorder မပါဘဲ gateway သုံးခုလုံးမှ တိုက်ရိုက်ပို့သည်။

ပြင်ဆင်ထားသော proxy က httpx2 2.16.2 တွင် ရပ်တန့်သွားသောကြောင့် Python pin အတိအကျဖြင့် restore လုပ်ရန် မအောင်မြင်ခဲ့ပါ။
PyPI သို့ လုံခြုံစွာ ထပ်မံကြိုးစားရာ 2.17.0 ကို တွေ့ရှိခဲ့သော်လည်း files.pythonhosted.org သို့ TLS handshake မအောင်မြင်ခဲ့ပါ။
Pin များကို လျှော့ချခြင်း မပြုခဲ့သကဲ့သို့ TLS စစ်ဆေးမှုကိုလည်း ပိတ်ထားခြင်း မရှိပါ။ အောက်တွင် ဖော်ပြထားသည့်အတိုင်း pin အတိအကျဖြင့် CI သည် နောက်ပိုင်းတွင် အောင်မြင်ခဲ့သည်။ Inspector ၏ C
Inspector ၏ C# ပိတ်သိမ်းမှုမှတ်တမ်းများတွင်
အလိုအလျောက် subscription ပယ်ဖျက်မှု ပါဝင်သည်။ အမိန့်များသည် exit code သုညဖြင့် ပြီးဆုံးသည်။
ဤသည်မှာ deprecation သတိပေးချက် မဟုတ်သကဲ့သို့ subscription သင်ခန်းစာကို စမ်းသပ်ထားခြင်းလည်း မဟုတ်ပါ။

### အကြိမ်များစွာ အပြန်အလှန်ဆက်သွယ်သည့် နမူနာ

ထည့်သွင်းထားသည် [03.18](../03-GettingStarted/18-multi-round-trip/README.md) အလားတူ SDK
runtime pin များဖြင့် တူညီသော ဘာသာစကားသုံးမျိုးအတွင်း။ ဖတ်ရန်သာဖြစ်သော/tool သည် `preview_note` tool သည်
အရေးမကြီးသော ပုံစံရွေးချယ်မှုတစ်ခုကို တောင်းဆိုသည်။ Python/နှင့် TypeScript တွင် retry ကို အတိအလင်း ပြသထားပြီး၊
C# သည် SDK ၏ input handler ကို အသုံးပြုသည်။ Client အားလုံးသည် ဆုံးဖြတ်ချက်တစ်ခုကို စောင့်ဆိုင်းကြသည်။

| အကောင်အထည်ဖော်မှု | အခြေအနေကာကွယ်မှုနှင့် capability ကိုင်တွယ်မှု | Build/လုပ်ဆောင်မှုအထောက်အထား | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`၊ ကျပန်း key၊ caller/request binding၊ ဆယ်မိနစ် TTL၊ အတိအလင်း form-capability စစ်ဆေးမှု | စမ်းသပ်မှုငါးခု အောင်မြင်ခဲ့သည်၊ `-W error`; local httpx2 2.16.2 ဖြစ်သောကြောင့် 2.17.0 အတိအကျဖြင့် စစ်ဆေးမှုသည် **အတည်မပြုရသေးပါ** | Modern STDIO ရှာဖွေတွေ့ရှိမှုနှင့် `tools/list` အောင်မြင်ခဲ့သည် |
| TypeScript | SDK signed codec၊ ကျပန်း key၊ caller/method binding၊ စစ်ဆေးထားသော tool/topic၊ TTL၊ SDK သည် input request အသစ်တိုင်းကို စစ်ဆေးသည် | Build အောင်မြင်ခဲ့သည်။ စမ်းသပ်မှုငါးခု အောင်မြင်ခဲ့သည်။ | Modern STDIO ရှာဖွေတွေ့ရှိမှုနှင့် `tools/list` အောင်မြင်ခဲ့သည် |
| C# | သက်တမ်းကန့်သတ်ထားသော ယာယီဒေတာကာကွယ်မှု၊ caller/method/tool/topic binding၊ capability ခြွင်းချက်ကို အတိအလင်း သတ်မှတ်ထားသည် | Build: သတိပေးချက် သုညခု/အမှားများ; စမ်းသပ်မှုငါးခု အောင်မြင်ခဲ့သည် | Modern STDIO ရှာဖွေတွေ့ရှိမှုနှင့် `tools/list` အောင်မြင်ခဲ့သည် |

စမ်းသပ်မှုတွင် raw `input_required` နှင့် `complete` ရလဒ်များ၊/URL သာပါဝင်သော form capability၊ ထပ်မံမေးမြန်းမှုအတွင်း capability စစ်ဆေးခြင်း၊ လက်ခံခြင်း
လက်ခံခြင်း/ငြင်းပယ်ခြင်း/ပယ်ဖျက်ခြင်း၊ မမှန်ကန်သော
ပုံစံ၊ အဖြေမရှိခြင်း၊ ပြုပြင်ထားသောအခြေအနေ၊ သက်တမ်းကုန်ခြင်း၊ မတူညီသော caller/topic နှင့်
ဖတ်ရန်သာ preview ကို ဘေးကင်းစွာ ပြန်လည်ဖွင့်ခြင်းတို့ ပါဝင်သည်။ အမှန်တကယ် SDK client များကို
STDIO နှင့် HTTP မှတစ်ဆင့် စမ်းသပ်ထားပြီး ငြင်းပယ်ခြင်း/ပယ်ဖျက်ခြင်း/နှင့် အသိအမှတ်မပြုသော input တို့ ပါဝင်သည်။ မှတ်တမ်းတင်ထားသော HTTP
အသွားအလာက retry ID အသစ်များ၊ အခြေအနေကို အတိအကျ ပြန်ပေးခြင်း၊ မပြောင်းလဲသော argument များ၊
`inputResponses`form capability များ၊ metadata နှင့် routing header များကို သက်သေပြသည်။
Inspector လုပ်ဆောင်မှုများသည် ရှာဖွေတွေ့ရှိမှုကိုသာ ပြသပြီး၊ **အပြန်အလှန်** လုပ်ဆောင်မှုကို အဆုံးထိ ပြီးစီးခြင်း မဟုတ်ပါ။

Python နှင့် C# သည် tool ခေါ်ဆိုမှုတိုင်းတွင် form capability မရှိပါက ပယ်ချသည်။ TypeScript
သည် input request အသစ်ကို စစ်ဆေးသည်။ ရှိပြီးသားအဖြေပြီးနောက် ပြည့်စုံသော result အတွက်
နောက်ထပ် input capability စစ်ဆေးရန် မလိုပါ။ မည်သည့်ဘာသာစကားကမျှ အခြေအနေ၏ ခိုင်မာမှုကို
တစ်ကြိမ်သာ အသုံးပြုနိုင်သည်ဟု အာမခံခြင်းအဖြစ် မယူဆပါ။ TypeScript token များသည် လက်မှတ်ထိုးထားခြင်းသာဖြစ်ပြီး ကုဒ်ဝှက်ထားခြင်း မဟုတ်ပါ။ Key အားလုံးသည်
process အတွင်းသာ ရှိသည်။ ထုတ်လုပ်ရေးအဆင့် identity၊ တာရှည်ခံ nonce store၊ ဖြန့်ဝေထားသော
key service သို့မဟုတ် ပြင်ပ provider တစ်ခုခုကို စမ်းသပ်ထားသည်ဟု မဆိုထားပါ။

### ကျန်ရှိနေသော ကွာဟချက်များနှင့် စစ်ဆေးမှုနယ်နိမိတ်များ

- P1 အကောင်အထည်ဖော်မှုနှင့် အဓိကဘာသာစကားများအကြား တူညီမှုကို ရရှိထားသည်။ Python ၏ pin အတိအကျဖြင့်
  dependency များကို လုပ်ဆောင်ရာတွင် ကြုံတွေ့ရသည့် အခက်အခဲသည် local environment ပြဿနာသာဖြစ်ပြီး SDK ကွာဟချက် မဟုတ်ပါ။
  နမူနာ Python နှစ်ခုလုံးအတွက် pin အတိအကျဖြင့် Linux CI သည် နောက်ပိုင်းတွင် အောင်မြင်ခဲ့သည်။
  Layer 2 ၏ Linux CI တွင် mcp 2.3.0 ကို သီးခြားထည့်သွင်းပြီး မျှဝေသည့် စမ်းသပ်မှု 47 ခု အောင်မြင်ခဲ့သည်၊
  ([run 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  သို့သော် ၎င်းသည် ဤနမူနာအသစ်များ သို့မဟုတ် httpx2 2.17.0 အတွက် အထောက်အထား မဟုတ်ပါ။
- P2 subscription များ၊ Task များ၊ OpenTelemetry propagation၊ အဆင့်မြင့် JSON Schema
  စမ်းသပ်မှုများ၊ cache-hit isolation နှင့် Apps/authentication ဘာသာစကားများအကြား တူညီမှုတို့ကို နောက်မှ ဆောင်ရွက်မည်။
  ရှိပြီးသား TypeScript Apps/CIMD နမူနာများကို ထပ်မံမဖန်တီးထားပါ။
  Java 2.2 ၏ modern-client extension ကန့်သတ်ချက်သည် သီးခြား
  သတ်မှတ်ထားပြီးသား release-note ကွာဟချက်အဖြစ် ဆက်လက်ရှိနေသည်။ SDK မထောက်ပံ့မှုဆိုင်ရာ အဆိုအသစ်များကို ကောက်ချက်ချမထားပါ။
- မိသားစုနှစ်မျိုးလုံးကို ရှိပြီးသား sample CI ယန္တရားတွင် မှတ်ပုံတင်ထားသည်။ မျှဝေသည့်
  driver ပြောင်းလဲမှုများသည် နမူနာခြောက်ခုလုံးကို ရွေးချယ်ပြီး၊ သင်ခန်းစာအလိုက် စမ်းသပ်မှုများသည်
  သက်ဆိုင်ရာ ဘာသာစကားသုံးမျိုးစီကို ရွေးချယ်သည်။ ရွေးချယ်မှုစမ်းသပ်မှုအစုံတွင် စမ်းသပ်မှု 53 ခု အောင်မြင်သည်။
- အသစ်ထည့်ထားသော README ရှစ်ခုလုံးသည် MD013 ကို ပိတ်ထားသည့် markdownlint-cli2 0.24.2 ဖြင့် အောင်မြင်သည်
  ဤ repository တွင် စာကြောင်းအရှည်ကို တင်းကျပ်စွာ ကန့်သတ်မထားသောကြောင့် ဖြစ်သည်။ Dependency များ၏
  `node_modules` စာရွက်စာတမ်းများကို မစစ်ဆေးပါ။
- အင်္ဂလိပ် local target များနှင့် heading fragment များကို ပြင်ပ URL များနှင့် ထုတ်လုပ်ထားသော ဘာသာပြန်များမှ သီးခြားစစ်ဆေးသည်။
  staged-source စစ်ဆေးမှုတွင် အင်္ဂလိပ်ဖိုင် 185 ဖိုင်နှင့် local link 1,748 ခုကို စစ်ဆေးခဲ့ပြီး၊
  မရှိသော target သုညခုနှင့် မှားယွင်းသော fragment သုညခု တွေ့ရှိခဲ့သည်။ ပြင်ပ link 1,087 ခုကို
  မဖွင့်စစ်ဆေးခဲ့ပါ။ ပြင်ပ HTTP အသုံးပြုနိုင်မှုနှင့်
  ထုတ်လုပ်ထားသောဘာသာပြန်များ ပြုပြင်မှုတို့သည် ဤနေရာတွင် **အတည်မပြုရသေးပါ** ; layer-2 ရှင်းလင်းရေး
  ပိတ်ဆို့မှုသည် ဆက်လက်သက်ရောက်သည်။ Repository တစ်ခုလုံးတွင် broken link သုညခုရှိသည်ဟု မဆိုထားပါ။
- ခြေရာခံထားသောဖိုင်များတွင် ပုံစံတူရှာဖွေမှုက သမိုင်းဆိုင်ရာရှင်းလင်းချက်များ၊
  အနုတ်လက္ခဏာစမ်းသပ်မှုများ၊ ရှိပြီးသားလိုက်ဖက်ညီမှုအကြောင်းအရာများနှင့် ထုတ်လုပ်ထားသောဘာသာပြန်များကို ဆက်လက်တွေ့ရှိသည်။
  Server အသစ်များသည် ဖယ်ရှားထားသော operation များကို အကောင်အထည်မဖော်ပါ။ မျှဝေသည့် driver ရှိ absence assertion များသည်
  ရည်ရွယ်ချက်ရှိရှိ ထည့်သွင်းထားခြင်းဖြစ်သည်။ သမိုင်းမှတ်တမ်းများကို
  ကိုက်ညီမှု သုညဟု အတင်းဖော်ပြရန် ဖျက်ပစ်ထားခြင်း မရှိပါ။

### လုံခြုံရေးဆိုင်ရာ နောက်ဆက်တွဲ

ဆက်လက်ဖွင့်ထားသော issue များကို စစ်ဆေးရာတွင် လုံခြုံရေးချို့ယွင်းချက်ကို ဖော်ပြသည့် သာမန်ဖွင့်ထားသော issue မတွေ့ရှိခဲ့ပါ။
Dependabot သတိပေးချက် 1599/1601 တွင် `python-dotenv==1.2.1` Python
model-client နှင့် scoped-auth ဖြေရှင်းချက်များတွင် ရှိကြောင်း ဖော်ပြသည်။ သီးခြား commit တစ်ခုတွင် နှစ်ခုလုံးကို
1.2.2 သို့ pin လုပ်ထားပြီး၊ ၎င်းသည်
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684 အတွက် ပြင်ဆင်ပြီး ပထမဆုံးထုတ်ဝေသော ဗားရှင်းဖြစ်သည်။](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
model-client/နှင့် auth စမ်းသပ်မှုအာရုံစိုက်ခြောက်ခုသည် warning များကို error အဖြစ် သတ်မှတ်ကာ အောင်မြင်ခဲ့သည်။
ဤနမူနာများသည် dotenv ဖိုင်များကို ဖတ်ရှုသည်။ အကြံပေးချက်တွင် သက်ရောက်မှုရှိသည်ဟု ဖော်ပြထားသော rewrite API များကို
အသုံးပြုထားကြောင်း မတွေ့ရှိသဖြင့် နမူနာများတွင် exploit လုပ်နိုင်သည်ဟု မဆိုထားပါ။

တိုက်ရိုက် GitHub စစ်ဆေးမှုများအရ 1599/1601 သည် ဤပြင်ဆင်မှုကို default
branch သို့ ရောက်ရှိပြီး ပြန်လည်စစ်ဆေးမခံရမချင်း ဖွင့်ထားဆဲဖြစ်သည်။ သတိပေးချက် 1602/1603 သည် lesson-14 ဖယ်ရှားမှု main သို့ ရောက်ရှိပြီးနောက် ယခု ပြင်ဆင်ပြီးဖြစ်သည်။
1310 သည်လည်း ပြင်ဆင်ပြီးသားဖြစ်သည်။ သတိပေးချက်များကို ကိုယ်တိုင်ပိတ်ခဲ့ခြင်း မရှိပါ။

နောက်ဆုံး npm restore တွင် transitive `cross-spawn` advisory နှစ်ခုကိုလည်း ဖော်ထုတ်ခဲ့သည်၊
TypeScript lockfile အသစ်နှစ်ခုလုံးတွင်။ အရေးကြီးအဆင့်
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
နှင့် မြင့်မားအဆင့် [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
နှစ်ခုစလုံးသည် ရရှိထားသော 7.0.6 ကို သက်ရောက်ပြီး 7.1.0 တွင် ပြင်ဆင်ထားသည်။ နမူနာ client များသည်
မည်သည့် command မဆို လက်ခံခြင်းမပြုဘဲ ပြင်ဆင်ပြီးသား executable များကို ဖွင့်သည်။ ထို့ကြောင့်
dependency တွေ့ရှိချက်သည် နမူနာတွင် exploit ဖြစ်ကြောင်း သက်သေပြခြင်း မဟုတ်ပါ။

ပြင်ဆင်ထားသော npm mirror တွင် 7.1.0 မရှိသကဲ့သို့ တိုက်ရိုက် npm registry TLS ချိတ်ဆက်မှုလည်း မအောင်မြင်ခဲ့ပါ။
ရှိပြီးသား lesson-3.05 ပုံစံအတိုင်း နမူနာအသစ်နှစ်ခုလုံး၏ manifest များတွင်
`cross-spawn` မပြောင်းလဲနိုင်သော commit ရှိ upstream 7.1.0 release archive ဖြင့် override လုပ်ထားသည်
`515dc55a97592a3d96745b8ed47d084baff00f1f`။ မှတ်ချက်ပါသော release tag ကို
GitHub မှတစ်ဆင့် စစ်ဆေးခဲ့ပြီး၊ ၎င်း၏ tag ကို GPG ဖြင့် အတည်ပြုထားခြင်း မရှိပါ။ npm က lock entry များနှင့်
SHA-512 integrity တန်ဖိုးများကို ထုတ်ပေးခဲ့ပြီး၊ `npm ci` archive ကို စစ်ဆေးအတည်ပြုခဲ့သည်။ `npm ls cross-spawn`
sample တစ်ခုစီတွင် 7.1.0 သာ ရှိကြောင်း ဖော်ပြသည်။ Build နှစ်ခုလုံးနှင့် TypeScript စမ်းသပ်မှု ဆယ်ခုလုံး
ထပ်မံအောင်မြင်ခဲ့သည်။ MCP SDK pin များမှာ မပြောင်းလဲပါ။

နောက်ပိုင်းတွင် `npm audit --json` ပြင်ဆင်ထားသော audit proxy တွင် HTTP 429 ဖြင့် မအောင်မြင်ခဲ့ပါ။
နှုန်းကန့်သတ်ချက်ကြောင့် ဒုတိယနမူနာအတွက် ထပ်တူ audit ကို မကြိုးစားခဲ့ပါ။
ထို့ကြောင့် npm audit အပြည့်အစုံကို အသစ်ပြန်လုပ်ထားမှုသည် **အတည်မပြုရသေးပါ**, အားနည်းချက် လုံးဝမရှိဟု
ဆိုလိုခြင်း မဟုတ်ပါ။ သက်ဆိုင်ရာ advisory range နှစ်ခုနှင့် ပြင်ဆင်ထားသော upstream ဗားရှင်းကို
GitHub မှ သီးခြားစစ်ဆေးအတည်ပြုခဲ့သည်။

### feature PR ဖွင့်ပြီးနောက် CI အထောက်အထား

[Run 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
သီးခြား cross-spawn နောက်ဆက်တွဲမတိုင်မီ revision တွင် အောင်မြင်စွာ ပြီးဆုံးခဲ့သည်။ `271314b463f09e460101b68ab10130c1373491f5`,
နမူနာအသစ် ခြောက်ခုလုံး၏ job များ အောင်မြင်ခဲ့သည်။
Python stateless job သည် `145239511138` ထည့်သွင်းခဲ့ပြီး `httpx2==2.17.0` အောင်မြင်ခဲ့သည်
စမ်းသပ်မှုငါးခုကို 5.978s အတွင်း။ MRTR job `145239511018` တူညီသော pin အတိအကျကို ထည့်သွင်းပြီး
စမ်းသပ်မှုငါးခုကို 9.536s အတွင်း အောင်မြင်ခဲ့သည်။ ဤအရာက မပြောင်းလဲထားသော Python ရင်းမြစ်များအတွက် pin အတိအကျဖြင့် လုပ်ဆောင်မှုကို အတည်ပြုသည်။
local mirror ကန့်သတ်ချက်ကို ဖုံးကွယ်ခြင်း မရှိပါ။
မျှဝေသည့် Python job သည် `145239515462` dotenv 1.2.2 ကို ထည့်သွင်းပြီး စမ်းသပ်မှု 47 ခု အောင်မြင်ခဲ့သည်။
နောက်ပိုင်း dependency သာပြောင်းလဲထားသော TypeScript အပြောင်းအလဲများကို local တွင် ပြန်လည် build လုပ်ပြီး စမ်းသပ်ခဲ့သည်။
ဤအစောပိုင်း CI run သည် နောက်ဆုံး lockfile များအတွက် အထောက်အထား မဟုတ်ပါ။

### layer 3 ပြန်လည်ထုတ်လုပ်ရန်အတွက် အင်္ဂလိပ်ရင်းမြစ်များ

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

လုပ်ဆောင်နေဆဲ အစီရင်ခံစာနှင့် ကုဒ်/ဖွဲ့စည်းမှု/စမ်းသပ်ဖိုင်များကို ဘာသာပြန်ရန် မလိုအပ်ပါ။
ဖယ်ရှားရေးအလွှာကို PR 1353 မှတစ်ဆင့် ပေါင်းစည်းပြီးဖြစ်သည်။ အင်္ဂါရပ် PR သည် main ကို ရည်ရွယ်ထားသည်
rebase လုပ်ခြင်း သို့မဟုတ် ထိုဖျက်မှုများကို ထပ်မံထည့်သွင်းခြင်း မပြုဘဲ။

## PR များကို အလွှာအလိုက် ခွဲခြားခြင်းနှင့် ဘာသာပြန်မှုများ ပြန်လည်ထုတ်လုပ်ခြင်း

1. `chore(samples): migrate to MCP spec 2026-07-28`: ဤစာရင်း၊ ကျန်ရှိနေသော
   migrations၊ သက်ဆိုင်ရာ စမ်းသပ်မှုများ/စာရွက်စာတမ်းများနှင့် အမှန်တကယ် အတည်ပြုစစ်ဆေးမှု အထောက်အထားများ။
2. `chore(content): remove samples invalid under MCP 2026-07-28`: အတည်ပြုထားသော ဘောင်အတွင်းရှိ
   ဖယ်ရှားမှုများ၊ အစားထိုးမှု မှတ်စုများ၊ လင့်ခ်များနှင့် suite မှတ်ပုံတင်မှုများ၊ အကြောင်းရင်းများကို စာရင်းပြုစုပါ။
3. `feat(samples): add MCP 2026-07-28 samples`: P1 နမူနာများကို ဦးစွာ၊
   နမူနာအသစ်တစ်ခုလျှင် commit တစ်ခု၊ လုပ်ဆောင်နိုင်သော ဘာသာစကားတူညီမှု၊ ထို့နောက် ပံ့ပိုးပြီး အတည်ပြုထားသည့်နေရာများတွင်သာ P2 ကို ဆောင်ရွက်ပါ။

PR တစ်ခုစီတွင် သက်ဆိုင်ရာဇယားများ၊ အမှန်တကယ် ဗားရှင်းပြောင်းလဲမှုများ ပါဝင်ရမည် (“
မရှိ” (pin များ ကိုက်ညီပြီးသားဖြစ်ပါက))”၊ လုပ်ဆောင်မှု အထောက်အထားများ၊ မဖြေရှင်းရသေးသော ကွာဟချက်များနှင့်
ဘာသာပြန်မှုများ ပြန်လည်ထုတ်လုပ်ရန် လိုအပ်သည့် အင်္ဂလိပ်ဖိုင်များကို အတိအကျ ဖော်ပြရမည်။
နောက်ပိုင်း PR များသည် ရှေ့အလွှာကို မှီခိုသည်။
ဖယ်ရှားရေးအလွှာကို ပြန်လည်သုံးသပ်ခြင်း မပြီးမချင်း အကြောင်းအရာအသစ်များကို မထည့်သွင်းပါနှင့်။ PR မည်သည့်ခုကိုမျှ အလိုအလျောက် ပေါင်းစည်းခြင်း မပြုပါနှင့်။

Layer 1 ၏ အမှန်တကယ် အင်္ဂလိပ်ရင်းမြစ်စာရင်းကို ဤနေရာတွင် ကြည့်နိုင်သည်
[Layer 1 ရလဒ်များ](#english-files-needing-translation-regeneration); Layer 2 ၏
စာရင်းကို ဤနေရာတွင် ကြည့်နိုင်သည် [Layer 2 ရလဒ်များ](#english-sources-for-layer-2-regeneration).
Layer 3 တွင် ကိုယ်ပိုင် `git diff --name-only` စာရင်းကို ထည့်သွင်းရမည်။ ကိုက်ညီသည့် ထုတ်လုပ်ထားသော
ဘာသာစကားများမှာ ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

ဤ snapshot မတိုင်မီက အင်္ဂလိပ် migrations များအတွက်လည်း ပြန်လည်ထုတ်လုပ်ရန် လိုအပ်နိုင်သည်။
ကိုက်ညီသည့် ဘာသာပြန်ချက် 2,896 ခုတွင် ပရိုတိုကောဆိုင်ရာ ဝေါဟာရများ ပါဝင်နေဆဲဖြစ်သည်။ ထိုအရေအတွက်သည်
စာရင်းစစ်ရန် သတိပေးချက်သာဖြစ်ပြီး ထိုဘာသာပြန်ချက်အားလုံး မမှန်ကန်ကြောင်း သက်သေမဟုတ်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
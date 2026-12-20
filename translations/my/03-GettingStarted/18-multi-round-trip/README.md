# အကြိမ်များစွာ အသွားအပြန်ပြုလုပ်ရသော အသုံးပြုသူထည့်သွင်းချက်

ဤသင်ခန်းစာတွင် ရည်ရွယ်ထားသည်မှာ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

မူလ tool တောင်းဆိုချက်ကို မဖွင့်ထားဘဲ မှတ်စုစတိုင်တစ်ခု ရွေးချယ်ရန် အသုံးပြုသူကို မေးမြန်းပါ
ဖွင့်ထားသည်။ ဆာဗာက `input_required`ကို ပြန်ပေးသည်။ ထို့နောက် client သည် ရွေးချယ်ချက်ကို ရယူပြီး
တောင်းဆိုချက် ID အသစ်ဖြင့် ထပ်မံကြိုးစားသည်။ ဤ tool သည် စာသားကို အကြိုကြည့်ရှုရုံသာဖြစ်ပြီး၊
model ကို ခေါ်ခြင်း၊ ဖိုင်သိမ်းခြင်း သို့မဟုတ် လက်တွေ့ကမ္ဘာတွင် လုပ်ဆောင်မှုတစ်ခု ပြုလုပ်ခြင်း မရှိပါ။

## သင်ယူရမည့် ရည်မှန်းချက်များ

- တောင်းဆိုချက်တစ်ခုချင်းစီ၏ client စွမ်းဆောင်ရည်များတွင် form elicitation ကို ကြေညာပါ။
- ကို သိရှိပြီး `input_required`, `inputRequests`နှင့် ကာကွယ်ထားသော `requestState`.
- အခြေအနေကို မပြောင်းလဲဘဲ ပြန်ပေးပြီး `inputResponses` JSON-RPC ID အသစ်တစ်ခု သတ်မှတ်ပါ။
- လက်ခံခြင်း၊ ငြင်းပယ်ခြင်း၊ ပယ်ဖျက်ခြင်း၊ မှားယွင်းသောအဖြေများနှင့် သက်တမ်းကုန်သွားသော အခြေအနေတို့ကို ကိုင်တွယ်ပါ။
- ပြန်လည်ဖွင့်ခြင်းကို ကာကွယ်သည်ဟု မဆိုဘဲ ဆက်လက်လုပ်ဆောင်မှုကို ခေါ်ဆိုသူနှင့် အငြင်းအခုံများနှင့် ချိတ်ဆက်ပါ
  သို့မဟုတ် အသုံးပြုသူထည့်သွင်းချက်ကို ခွင့်ပြုချက်ဟု မယူဆပါနှင့်။
- သင့် client က မသိသော `resultType` တန်ဖိုးကို
  ပြီးဆုံးပြီဟု မယူဆဘဲ ပယ်ချပါ။
- URL-mode elicitation ဖြင့် လျှို့ဝှက်ချက်တစ်ခုကို ရယူပါ- တိကျသောဦးတည်ရာကို ပြသပြီး၊ သဘောတူညီချက်တောင်းခံပါ၊ ကြိုတင်မရယူပါနှင့်၊ ရလဒ်ရရန် မူလတောင်းဆိုချက်ကို ထပ်မံကြိုးစားပါ။
  သဘောတူညီချက်တောင်းခံပါ၊ ကြိုတင်မရယူပါနှင့်၊ ရလဒ်ရရန် မူလတောင်းဆိုချက်ကို ထပ်မံကြိုးစားပါ။

## ကြိုတင်လိုအပ်ချက်များ

ပြီးမြောက်အောင်လုပ်ပါ [client သင်ခန်းစာ](../02-client/README.md) နှင့်
[အခြေအနေမသိမ်းသော တောင်းဆိုချက်များ](../17-stateless-core/README.md)ကို ရွေးပါ။ အောက်ပါအကောင်အထည်ဖော်မှုတစ်ခုကို ရွေးချယ်ပါ-

| ဘာသာစကား | လုပ်ဆောင်မှုပတ်ဝန်းကျင် | သတ်မှတ်ထားသော SDK | ညွှန်ကြားချက်များ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ဖြေရှင်းချက်](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0; Node adapter 2.1.2 | [TypeScript ဖြေရှင်းချက်](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404၊ `net10.0` | `ModelContextProtocol` နှင့် ASP.NET Core integration 2.4.1 | [C# ဖြေရှင်းချက်](solution/dotnet/README.md) |

cloud ရင်းမြစ်များ သို့မဟုတ် model အထောက်အထားများ မလိုအပ်ပါ။ ဤအရာများသည် repository
အတွက် သတ်မှတ်ထားသော ဗားရှင်းများဖြစ်ပြီး၊ ပံ့ပိုးမှုစတင်သည့် အစောဆုံးဗားရှင်းများ မဟုတ်ပါ။ ကြည့်ရန်
[ပံ့ပိုးမှုအနည်းဆုံးဗားရှင်းဇယား](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java တွင် URL-mode client သာ ရှိသည်။ ကြည့်ရန်
[ညီမျှမှုလေ့ကျင့်ခန်း (Java)](#parity-exercise-java)။ Rust ကို ဤနေရာတွင် အကောင်အထည်မဖော်ထားပါ။
၎င်းမပါဝင်ခြင်းသည် SDK ၏ လုပ်ဆောင်ချက်ကန့်သတ်ချက်ရှိသည်ဟု သက်သေမပြပါ။

## ဖလှယ်မှုကို လုပ်ဆောင်ပြီး စောင့်ကြည့်ပါ

သင့်ဘာသာစကား၏ README ကို လိုက်နာပါ။ ပုံမှန်အားဖြင့် client သည် တကယ့် STDIO ဆာဗာကို စတင်သည်။
HTTP အတွက် ဆာဗာကို `--http`ဖြင့် စတင်ပြီးနောက်၊ client သို့
`--url http://127.0.0.1:8018/mcp` ကို ပေးပို့ပါ။

| အဆင့် | အမှန်တကယ် လုပ်ဆောင်ပုံ |
| --- | --- |
| ထည့်သွင်းမှုမတိုင်မီ | Client က `preview_note` ကို `topic: "MCP"` နှင့် form-elicitation စွမ်းဆောင်ရည်ဆိုင်ရာ metadata များဖြင့် ခေါ်သည်။ |
| ထည့်သွင်းမှုလိုအပ်သည် | ဆာဗာသည် ထိုတောင်းဆိုချက်ကို `resultType: "input_required"`ဖြင့် ပြီးဆုံးစေပြီး၊ `style` method သည် `elicitation/create`ဖြစ်သော input တောင်းဆိုချက်နှင့် ကာကွယ်ထားသော ဆက်လက်လုပ်ဆောင်မှုအခြေအနေကို ပြန်ပေးသည်။ |
| အသုံးပြုသူ၏ ဆုံးဖြတ်ချက် | Client က `brief`, `detailed`, `decline`သို့မဟုတ် `cancel`ကို မေးမြန်းသည်။ မသိသောထည့်သွင်းချက်ကို ခွင့်ပြုချက်ဟု မယူဆပါ။ ဆာဗာမှ client သို့ တောင်းဆိုချက်ကို push လုပ်ခြင်း မရှိပါ။ |
| ထပ်မံကြိုးစားခြင်း | Client သည် အငြင်းအခုံများတူညီသော tool တစ်ခုတည်းကို JSON-RPC ID အသစ်၊ တိကျသည့် `requestState`နှင့် `inputResponses.style`တို့ဖြင့် ခေါ်သည်။ လိုအပ်သော metadata အားလုံးကို ထပ်မံပေးပို့သည်။ |
| ပြီးဆုံးခြင်း | ဆာဗာသည် အခြေအနေနှင့် အဖြေကို အတည်ပြုပြီးနောက် `resultType: "complete"`ကို ပြန်ပေးသည်။ လက်ခံပါက `brief` ဖြင့် `brief note about MCP`ကို ရရှိသည်။ ငြင်းပယ်ခြင်း သို့မဟုတ်/ပယ်ဖျက်ခြင်းသည် မှတ်စုမပါသော error ရလဒ်ကို ပြန်ပေးသည်။ |

Python နှင့် TypeScript တို့တွင် ခေါ်ဆိုမှုနှစ်ခုကို ရှင်းလင်းစွာ ပြသထားသည်။ C# သည် ၎င်း၏ SDK ၏
elicitation handler နှင့် အလိုအလျောက် ထပ်ကြိုးစားမှုကို အသုံးပြုသည်။ wire စမ်းသပ်မှုများက ID အသစ်၊
မပြောင်းလဲသော အခြေအနေ၊ အငြင်းအခုံများနှင့် input တုံ့ပြန်ချက်တို့ကို ယူဆထားခြင်းမဟုတ်ဘဲ အတည်ပြုစစ်ဆေးသည်။

ထိုစွမ်းဆောင်ရည်မပါဘဲ form input တောင်းခံပါက `-32021`ကို ပြန်ပေးသည်။ Python နှင့် C#
တို့သည် tool ခေါ်ဆိုမှုတိုင်းတွင် ၎င်းကို အတိအလင်း စစ်ဆေးသည်။ TypeScript ၏ elicitation helper သည်
input တောင်းဆိုချက် ပြန်ပေးသည့်အခါတိုင်း၊ အဖြေမရ၍ ထပ်မေးသည့်အခါတွင်ပါ စစ်ဆေးသည်။
ပြီးစီးပြီးသား အကြိုကြည့်ရှုမှုကို ပြန်ပေးရာတွင် elicitation ကို မလိုအပ်စေပါ။ သုံးခုစလုံး၏
SDK client များသည် ထပ်မံကြိုးစားရာတွင်လည်း form စွမ်းဆောင်ရည်ကို ကြေညာထားဆဲဖြစ်သည်။

### စစ်ဆေးပါ `resultType` မလုပ်ဆောင်မီ

အခြေခံ [ပရိုတိုကော](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
သည် ရလဒ်များအတွက် စည်းမျဉ်းသုံးခု သတ်မှတ်ထားသည်-

- ရလဒ်တစ်ခုတွင် **MUST** ပါဝင်ရမည် `resultType`။ 2026-07-28 revision ကို အသုံးပြုသော ဆာဗာတစ်ခုက
  ၎င်းကို မထည့်ထားပါက မမှန်ကန်သော ရလဒ်တစ်ခု ပေးပို့ထားခြင်းဖြစ်သည်။
- Client က မသိသော `resultType` တန်ဖိုးကို **MUST** မမှန်ကန်ဟု သတ်မှတ်ရမည်။ ပံ့ပိုးထားသောအစုတွင် အဓိကတန်ဖိုးများ၊
  နှင့် `complete` တို့အပြင်
  `input_required`စွမ်းဆောင်ရည်များမှတစ်ဆင့် ကြေညာထားသော extension များ၏ တန်ဖိုးများလည်း ပါဝင်သည်။ ဤ client သည် မည်သည့်အရာမျှ ကြေညာမထားပါ။
  စွမ်းဆောင်ရည်များမှတစ်ဆင့် ကြေညာထားသော extension များ၏ တန်ဖိုးများလည်း ပါဝင်သည်။ ဤ client သည် မည်သည့်အရာမျှ ကြေညာမထားပါ။
- Client များသည် **MUST** မရှိသော `resultType` ကို `complete` အောက်ပါအခြေအနေတွင်သာ
  အစောပိုင်း ပရိုတိုကော revision များကို အသုံးပြုသော ဆာဗာများနှင့် နောက်ပြန်လိုက်ဖက်မှုအတွက်သာ သတ်မှတ်ရမည်။ ထိုဆာဗာများသည်
  ဤအကွက်ကို မပို့ကြပါ။

Python SDK သည် 2026-07-28 `resultType` ချိတ်ဆက်မှုတစ်ခုတွင်
မပါသော tool ရလဒ်ကို ပယ်ချသော်လည်း `"mystery"`ကဲ့သို့ မသိသော string တစ်ခုကို လက်ခံသည်။ Python
client များသည် ဤကွာဟချက်ကို ဖြည့်ရန် အမှားတစ်ခုဖြစ်စေသော `known()` စစ်ဆေးမှုငယ်တစ်ခုကို အသုံးပြုပြီး
ရလဒ်ကို ပုံနှိပ်ခြင်းအစား `test_result_type.py` ဖြစ်ရပ်နှစ်ခုစလုံးကို တကယ့်ဆာဗာဖြင့် အတည်ပြုသည်။
ဖြစ်ရပ်နှစ်ခုစလုံးကို တကယ့်ဆာဗာဖြင့် အတည်ပြုသည်။

## ဆက်လက်လုပ်ဆောင်မှုအခြေအနေကို ကာကွယ်ပါ

> [!WARNING]
> HTTP mode သည် သင်ကြားရေးအတွက်သာ အသုံးပြုသော အများသုံး identity များနှင့် `Bearer local-alice` ကို အသုံးပြုသည်
> `Bearer local-bob`။ ၎င်းတို့သည် ထုတ်လုပ်ရေးအဆင့် အထောက်အထားများ မဟုတ်ပါ။ အခြားဒေသတွင်း
> အသုံးပြုသူက မည်သူမဆိုအဖြစ် ဟန်ဆောင်နိုင်သည်။ listener များသည် loopback တွင်သာ bind လုပ်ပြီး Host ကို ကန့်သတ်ကာ
> browser Origin header များကို ပယ်ချသည်။ ၎င်းတို့ကို အပြင်သို့ မဖွင့်ပါနှင့်၊ tunnel မလုပ်ပါနှင့်။

ဆာဗာသည် ဤဒေသတွင်းနယ်နိမိတ်တွင် identity ကို ဆုံးဖြတ်ပြီး၊ `clientInfo`
သို့မဟုတ် tool အငြင်းအခုံမှ မည်သည့်အခါမျှ မယူပါ။ STDIO သည် လုပ်ငန်းစဉ်နယ်နိမိတ်ကို အသုံးပြုပြီး `local-process`.
ထုတ်လုပ်ရေးစနစ်များတွင် သီးခြားစီ အတည်ပြုထားသော အထောက်အထားများနှင့် ခေါ်ဆိုမှုတစ်ခုချင်းစီအလိုက်
ခွင့်ပြုချက်ပေးခြင်း လိုအပ်သည်။

| အကောင်အထည်ဖော်မှု | အခြေအနေကာကွယ်မှု |
| --- | --- |
| Python | `RequestStateSecurity` ကျပန်းထုတ်ထားသော လုပ်ငန်းစဉ်အတွင်းသုံးသော သော့၊ သက်တမ်းကုန်ဆုံးချိန်၊ SDK တောင်းဆိုချက်ချိတ်ဆက်မှုနှင့် ခေါ်ဆိုသူချိတ်ဆက်မှု callback ကို အသုံးပြုသည်။ |
| TypeScript | `createRequestStateCodec` ကျပန်းသော့နှင့် သက်တမ်းကုန်ဆုံးချိန်ကို အသုံးပြုသည်။ လက်မှတ်ထိုးထားသော method/ခေါ်ဆိုသူချိတ်ဆက်မှုနှင့် ကာကွယ်ထားသော tool/topic တန်ဖိုးများကို ထပ်မံကြိုးစားရာတွင် စစ်ဆေးသည်။ token ကို လက်မှတ်ထိုးထားခြင်းသာဖြစ်ပြီး၊ **စာဝှက်ထားခြင်း မဟုတ်ပါ**. |
| C# | ASP.NET Core ၏ ယာယီ၊ သက်တမ်းကန့်သတ်ထားသော data protection ကို အသုံးပြုသည်။ ကာကွယ်ထားသော ခေါ်ဆိုသူ၊ method၊ tool နှင့် topic တို့ကို ထပ်မံကြိုးစားရာတွင် စစ်ဆေးသည်။ သော့များကို အသုံးပြုသူ၏ profile တွင် မရေးသားပါ။ |

အခြေအနေသည် ဆယ်မိနစ်အကြာတွင် သက်တမ်းကုန်သည်။ စမ်းသပ်မှုများတွင် `SAMPLE_STATE_TTL_SECONDS=1` ကို သတ်မှတ်၍
ကြာရှည်မစောင့်ဘဲ သက်တမ်းကုန်ခြင်းကို စမ်းသပ်သည်။ ပြန်လည်စတင်ပါက အကောင်အထည်ဖော်မှုအားလုံးသည် ၎င်းတို့၏သော့များကို ဆုံးရှုံးသည်။
တကယ့် instance အများအပြားပါဝင်သော ဖြန့်ချိမှုတစ်ခုတွင် လုံခြုံစွာမျှဝေထားသော သော့များနှင့်
တစ်သမတ်တည်းရှိသော identity နယ်နိမိတ် လိုအပ်သည်။

Token များကို client များအတွက် မဖော်ပြဘဲ ၎င်းတို့အတွင်း လျှို့ဝှက်ချက်များ မထည့်ပါနှင့်။ ခိုင်မာမှုနှင့်
သက်တမ်းကုန်ဆုံးမှုတို့ကြောင့် token သည် တစ်ကြိမ်သာသုံးနိုင်သည် မဟုတ်ပါ။ စမ်းသပ်မှုတွင် မှန်ကန်သော
ဆက်လက်လုပ်ဆောင်မှုကို တမင်ပြန်လည်အသုံးပြုပြီး အန္တရာယ်မရှိသော အကြိုကြည့်ရှုမှုတူညီသော ရလဒ်ကို ရရှိသည်။ ပြောင်းလဲမှုဖြစ်စေသော tool တစ်ခုအတွက်
ခေါ်ဆိုသူနှင့် ချိတ်ဆက်ထားသော တာရှည်ခံ idempotency သို့မဟုတ် transaction အတွင်း nonce ကို သုံးစွဲပြီး ဖယ်ရှားခြင်း လိုအပ်မည်။
ထည့်သွင်းမှုကို အတည်ပြုခြင်းနှင့် အသုံးပြုသူ၏ သဘောတူညီချက်တို့သည် ခွင့်ပြုချက်ပေးခြင်းကို အစားမထိုးနိုင်ပါ။

## လုပ်ဆောင်ပုံကို အတည်ပြုပါ

ဘာသာစကားတစ်ခုချင်းစီသည် ၎င်း၏ တကယ့် SDK ဆာဗာကို အသုံးပြု၍ တူညီသော စမ်းသပ်မှုငါးခုကို လုပ်ဆောင်သည်။ ၎င်းတို့တွင်
transport နှစ်မျိုးလုံး၊ တကယ့် SDK client များ၊ ကြေညာထားသော စွမ်းဆောင်ရည်များ၊ လက်ခံခြင်း၊/ငြင်းပယ်ခြင်း၊/
ပယ်ဖျက်ခြင်း၊ မမှန်ကန်သော စတိုင်များ၊ အဖြေမရှိခြင်း၊ အချက်အလက်ပြုပြင်မွမ်းမံမှု၊ ခေါ်ဆိုသူ/topic ပြောင်းလဲမှုများ၊
သက်တမ်းကုန်ဆုံးခြင်းနှင့် ဘေးကင်းသော ပြန်လည်အသုံးပြုမှုတို့ကို စမ်းသပ်သည်။ HTTP ကို ဖြတ်သန်းပို့သော recorder သည် SDK client ၏
ထပ်ကြိုးစားမှု ID အသစ်နှင့် အခြေအနေကို တိတိကျကျ ပြန်ပေးမှုကို စစ်ဆေးသည်။ စမ်းသပ်မှုများသည် သတ်မှတ်ထားသော အဖြေများကို
စမ်းသပ်မှုက စတင်ထားသော client ကိုသာ ပေးသည်။ ပုံမှန် client သည် အသုံးပြုသူ၏ ရွေးချယ်မှုကို စောင့်သည်။

ခေတ်မီ mode တွင် Inspector 2.18.0 ကိုသုံး၍ ဆာဗာတစ်ခုချင်းစီကို ရှာဖွေပြီး `preview_note`.
မှတ်တမ်းတင်ထားသော Inspector 2.17.0 စစ်ဆေးမှုတွင် **tool ရှာဖွေခြင်း**, သာ ပါဝင်ပြီး အပြန်အလှန်လုပ်ဆောင်သော MRTR
ပြီးဆုံးခြင်း မပါဝင်ပါ။ input ဖလှယ်မှုအပြည့်အစုံအတွက် SDK client သို့မဟုတ် စမ်းသပ်မှုများကို အသုံးပြုပါ။

HTTP စမ်းသပ်မှုများသည် ဆာဗာက တကယ့် `server/discover`
တောင်းဆိုချက်ကို ဖြေကြားပြီးမှသာ စတင်သည်။ မျှဝေသုံးသော `readiness.py` helper သည် အများဆုံး ၂၀
စက္ကန့်အထိ backoff ဖြင့် ထပ်ကြိုးစားပြီး နောက်ဆုံး error ကို ပြသကာ ပျက်ကွက်သည်။ ထို့ကြောင့် စက်နှေးခြင်းကြောင့်
မှားယွင်းသော ပျက်ကွက်မှု မဖြစ်စေပါ။ ဆာဗာများသည် URL ကို မပုံနှိပ်မီ နားထောင်ရန် စတင်ထားပြီးဖြစ်သည်။

## အထောက်အထားများကို မဖော်ပြဘဲ browser တွင် မေးမြန်းပါ

Form ဖြင့်ဖြေဆိုခြင်းသည် ဧည့်ကြိုဝန်ထမ်း၏ မေးခွန်းကို အသံထွက်ဖြေသလိုပင်ဖြစ်သည်။ ဧည့်ကြိုဝန်ထမ်းက
သင့်အဖြေကို ကြားပြီး အခြားသူထံ ပေးပို့သည်။ URL mode သည် ဧည့်ကြိုဝန်ထမ်းက
ဘဏ်ပိုင် သီးသန့်ခန်းငယ်တစ်ခုသို့ ညွှန်ပြသလိုဖြစ်သည်။ ထိုခန်းထဲတွင် သင့် PIN ကို
ရိုက်ထည့်ပြီး ဧည့်ကြိုဝန်ထမ်းက ၎င်းကို မကြားရပါ။ သင်ပြန်လာသောအခါ
ဧည့်ကြိုဝန်ထမ်းက ဘဏ်ကို ထပ်မေးပြီး သင်ပြီးစီးခဲ့ခြင်း ရှိမရှိကို ဘဏ်က ပြောပြသည်။

ဤလေ့ကျင့်ခန်းတွင် ဧည့်ကြိုဝန်ထမ်းသည် MCP client၊ သီးသန့်ခန်းသည် ဆာဗာက
တွင် လက်ခံထားသော စာမျက်နှာငယ်တစ်ခုဖြစ်ပြီး၊ `127.0.0.1`ထပ်မေးခြင်းသည် မူလ tool ခေါ်ဆိုမှုကို ထပ်မံကြိုးစားခြင်းဖြစ်သည်။
tool သည် `demo_forecast` တုလုပ်ထားသော ခန့်မှန်းချက်ကို ပြန်မပေးမီ တုလုပ်ထားသော API key တစ်ခုကို လိုအပ်သည်။
ထို key သည် client၊ ၎င်း၏ log များ သို့မဟုတ် model ထံ မရောက်ပါ။
ဤအပိုင်းကို Python ဖြင့်သာ အကောင်အထည်ဖော်ထားသည်။

### form mode သို့မဟုတ် URL mode ကို ရွေးပါ

| | Form mode (`preview_note`) | URL mode (`demo_forecast`) |
| --- | --- | --- |
| ဆာဗာက ပေးပို့သည် | `mode: "form"`, `message`နှင့် `requestedSchema` | `mode: "url"`, `message`နှင့် `url`; အကွက်များမရှိပါ |
| လူက ဖြေသည် | Client ၏ ကိုယ်ပိုင် UI တွင် | Browser ရှိ ဆာဗာ၏ စာမျက်နှာတွင် |
| Client က ပြန်ပေးသည် | `accept` ကို `content`, `decline`နှင့် `cancel` | `accept` (သဘောတူညီချက်သာ), `decline`သို့မဟုတ် `cancel`; အကြောင်းအရာမပါပါ |
| အဖြေကို မည်သူမြင်သနည်း | Client၊ ထို့နောက် ဆာဗာ | ဆာဗာသာ |
| အသုံးပြုရန် | မှတ်စုစတိုင်ကဲ့သို့ အရေးမကြီးသော ရွေးချယ်မှုများ | စကားဝှက်များ၊ API key များ၊ access token များ၊ ငွေပေးချေမှု အထောက်အထားများ |
| Client က ကြိုတင်သဘောတူထားခြင်း | `elicitation.form` (အလွတ် `elicitation` object သည်လည်း form mode ကို ဆိုလိုသည်) | `elicitation.url` |

> [!IMPORTANT]
> ဆာဗာများသည် **MUST NOT** စကားဝှက်များ၊ API key များ၊ access
> token များ သို့မဟုတ် ငွေပေးချေမှု အထောက်အထားများကို တောင်းရန် form mode ကို အသုံးမပြုရ၊ ထို့ပြင် **MUST** ၎င်းတို့အတွက် URL mode ကို အသုံးပြုရမည်
> ([Elicitation: အသုံးပြုသူ အပြန်အလှန်လုပ်ဆောင်မှုပုံစံ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> သရုပ်ပြမှုအတွက်ပင် form တွင် စကားဝှက်အကွက်ကို ဘယ်တော့မှ မထည့်ပါနှင့်။

### ဖလှယ်မှုအဆင့်များကို လိုက်နာပါ

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **ကြိုတင်သဘောတူပါ.** Client သည်
   `{"elicitation": {"form": {}, "url": {}}}` တောင်းဆိုချက်တစ်ခုချင်းစီ၏
   `_meta["io.modelcontextprotocol/clientCapabilities"]`တွင် ကြေညာသည်။ ဆာဗာများသည် **MUST NOT**
   client မပံ့ပိုးသော mode ကို မပို့ရ
   ([စွမ်းဆောင်ရည်များ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   မပါလျှင် `url`ဆာဗာသည် error `-32021` ကို
   `data.requiredCapabilities` ဖြင့် ပြန်ပေးပြီး link မဖန်တီးပါ။ form အစားထိုးနည်း မရှိပါ၊
   လျှို့ဝှက်ချက်တစ်ခုကို form mode ဖြင့် မသုံးနိုင်သောကြောင့်ဖြစ်သည်။ Python SDK သည် mode နှစ်မျိုးလုံးကို ကြေညာသည်
   မည်သည့် `elicitation_callback`ကိုမဆို ပေးပို့သည့်အခါတိုင်း၊ ထို့ကြောင့် `url_client.py` ပယ်ဖျက်သည်
   မပြသနိုင်သော form တောင်းဆိုချက်များကို။
2. **အချက်အလက်ကို လျှို့ဝှက်စွာ ချိတ်ဆက်ပါ.** Link သည် ကျပန်းထုတ်ထားသော အက္ခရာ ၃၂ လုံးပါ ID ဖြင့် အဆုံးသတ်သည်။ ၎င်းတွင်
   အသုံးပြုသူအမည်၊ မြို့ သို့မဟုတ် key မပါပါ။ ဆာဗာသည် ပိုင်ရှင်နှင့် သက်တမ်းကုန်ချိန်ကို ၎င်း၏ကိုယ်ပိုင်
   မှတ်ဉာဏ်တွင် သိမ်းထားပြီး ထို ID တူညီသောအရာကို `requestState`တွင် ထည့်သည်။ ၎င်းက `MCPServer` ကို တံဆိပ်ခတ်ထားသဖြင့်
   client က ဖတ်ခြင်း သို့မဟုတ် ပြောင်းလဲခြင်း မပြုနိုင်ပါ။
3. **သဘောတူညီချက်တောင်းပါ.** Client သည် မည်သည့်ဆာဗာက မေးမြန်းနေသည်၊ အကြောင်းရင်း၊
   URL အပြည့်အစုံနှင့် မီးမောင်းထိုးပြထားသော host ကို ပြသပြီး Punycode၊ စာသားများ
   မတိုင်မီ `@`နှင့် HTTPS မဟုတ်သော စာမျက်နှာများအတွက် သတိပေးချက်များကို ပြသသည်။ `open` သာ browser ကို ဖွင့်ပေးသည်။ အခြား
   အဖြေတစ်ခုခုသည် ပယ်ဖျက်ခြင်းဖြစ်သည်။ Client သည် URL သို့မဟုတ် ၎င်း၏ metadata ကို ဘယ်တော့မှ မရယူပါ။
4. **သီးခြားလမ်းကြောင်းဖြင့် အပြီးသတ်ပါ.** စာမျက်နှာသည် တောင်းဆိုမှုကို စတင်သူတစ်ဦးတည်းထံမှသာ key ကို လက်ခံသည်၊
   ၎င်း၏ မူလ origin မှသာ လက်ခံပြီး တစ်ကြိမ်သာ လက်ခံသည်။
5. **ရလဒ်သိရှိရန် ထပ်မံကြိုးစားပါ.** `accept` ဆိုသည်မှာ “သဘောတူခဲ့သည်” ဟုသာ ဆိုလိုပြီး၊ “ပြီးဆုံးခဲ့သည်” ဟု မဆိုလိုပါ။
   Client သည် မူလ `tools/call` ကို JSON-RPC ID အသစ်၊
   အငြင်းအခုံများတူညီစွာ၊ တိကျသည့် `requestState`နှင့် `inputResponses.connect`.
   ဖြင့် ထပ်မံခေါ်သည်။ ဆာဗာသည် ၎င်း၏ကိုယ်ပိုင် store ကို စစ်ဆေးသည်။ စာမျက်နှာ မပြီးသေးပါက ဆာဗာသည်
   ကို ထပ်မံပြန်ပေးပြီး၊ `input_required` link တူညီစွာ ပြန်ပေးသည်။ Client သည်
   သဘောတူညီချက်ကို ထပ်မမေးပါ
   ([URL mode တောင်းဆိုမှုများ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revision 2026-07-28 တွင် `notifications/elicitation/complete` နှင့်
`elicitationId` အကွက်ကို ဖယ်ရှားခဲ့သည်။ Client သည် မူလ
တောင်းဆိုချက်ကို ထပ်မံကြိုးစားခြင်းဖြင့် ရလဒ်ကို သိရှိသည်။ ထပ်ကြိုးစားမှုများကို ချိတ်ဆက်ရန်လိုသော ဆာဗာများသည် ၎င်းတို့၏ ကိုယ်ပိုင်သတ်မှတ်ချက်ကို
`requestState` ([changelog item 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
ပြီးဆုံးကြောင်း အကြောင်းကြားချက်ကို မစောင့်ပါနှင့်။

### URL-mode ဓာတ်ခွဲခန်းကို လုပ်ဆောင်ပါ

ထဲတွင် `solution/python`၊
[Python ဖြေရှင်းချက်](solution/python/README.md) အသုံးပြုနေစဉ်-

```powershell
python -W error url_client.py
```

ရိုက်ထည့်ပါ `open`။ သင့်မူလဘရောက်ဆာတွင် စာမျက်နှာ ပွင့်လာပါမည်။ အောက်ပါအတိုင်း အကောင့်ဝင်ပါ- `local-process`,
ဥပမာ `demo-key-12345` (စာလုံး၊ ဂဏန်း၊ တုံးတို သို့မဟုတ်
အောက်မျဉ်း)များပါဝင်သည့် ၈ မှ ၆၄ လုံးအထိ စိတ်ကူးယဉ်သော သော့တစ်ခုကို ထည့်ပြီး **ချိတ်ဆက်ရန်**. ကို ရွေးပါ။ ထို့နောက် terminal သို့ ပြန်သွားပြီး Enter ကို နှိပ်ပါ။
လုပ်ဆောင်မှုတစ်ကြိမ်စီတွင် port နှင့် link ID ကွဲပြားပါမည်-

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

မပြီးမီ Enter ကို နှိပ်ပါက ဒုတိယ
`input_required` လိုင်းကို တွေ့ရမည်ဖြစ်ပြီး `The server says the browser step isn't finished yet.`
ထပ်မံလုပ်ဆောင်ပြီး `decline` ကို ရိုက်ထည့်ပါက အောင်မြင်မှုမရှိကြောင်း ရှင်းလင်းစွာ တွေ့ရပါမည်-

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

ဘရောက်ဆာကို ဖွင့်မည့်အစား URL ကို ထုတ်ပြရန် `--no-browser` ကို အသုံးပြုပါ။ HTTP အတွက်
ကို terminal တစ်ခုတွင် လုပ်ဆောင်ပြီး `python -W error url_server.py --http` ကို
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` အခြား terminal တစ်ခုတွင် လုပ်ဆောင်ပါ။
client သည် `Bearer local-alice`ကို ပို့ပေးသောကြောင့် စာမျက်နှာတွင် အကောင့်ဝင်ရာ၌ `local-alice`.
အဆိုပါ သင်ကြားရေးအတွက် အသုံးပြုသော အကောင့်ဝင်မှုများကို အများပြည်သူ အသုံးပြုနိုင်သည်။ တကယ့်စာမျက်နှာတွင်
OpenID Connect session ကဲ့သို့ ကိုယ်ပိုင် အကောင့်ဝင်နည်း ရှိပါမည်။

### ဓာတ်ခွဲခန်းသည် လုံခြုံရေးစည်းမျဉ်းများနှင့် မည်သို့ကိုက်ညီသနည်း

စည်းမျဉ်းအားလုံးသည် အောက်တွင်ဖော်ပြထားခြင်း မရှိပါက
[elicitation စာမျက်နှာ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
မှ ရရှိသည်။

| စည်းမျဉ်း | အဆင့် | ဤဓာတ်ခွဲခန်းတွင် |
| --- | --- | --- |
| အချက်အလက်တောင်းခံနေသော ဆာဗာကို ဖော်ပြရန် | Client **မဖြစ်မနေ လုပ်ရမည်** | အချက်ပြစာတွင် ဆာဗာအမည်နှင့် ၎င်း၏ သယ်ယူပို့ဆောင်ရေးနည်းလမ်းကို ဖော်ပြထားသည်။ |
| ငြင်းပယ်ရန်နှင့် ပယ်ဖျက်ရန် ရှင်းလင်းသော ရွေးချယ်စရာများ ပေးရန် | Client **မဖြစ်မနေ လုပ်ရမည်** | `decline` နှင့် `cancel` ကို အချက်ပြစာတွင် ပေးထားပြီး၊ `cancel` စောင့်ဆိုင်းနေစဉ် ပြသထားသည်။ |
| URL သို့မဟုတ် ၎င်း၏ မီတာဒေတာကို ကြိုတင်ရယူခြင်း မပြုရန် | Client **လုံးဝ မလုပ်ရ** | client သည် စာမျက်နှာသို့ ဘယ်တော့မှ မချိတ်ဆက်ပါ။ စမ်းသပ်မှုများက စာမျက်နှာသို့ တောင်းဆိုမှုအားလုံးကို ရေတွက်သည်။ |
| အသုံးပြုသူ၏ အတိအလင်း သဘောတူညီချက်မရှိဘဲ URL ကို မဖွင့်ရန် | Client **လုံးဝ မလုပ်ရ** | တစ်ခုတည်းကသာ `open` ဘရောက်ဆာကို ဖွင့်ပေးသည်။ |
| သဘောတူညီချက်မရမီ URL အပြည့်အစုံကို ပြသရန် | Client **မဖြစ်မနေ လုပ်ရမည်** | `Full URL:` လိုင်းတွင် ASCII မဟုတ်သော အက္ခရာများကို escape လုပ်၍ ဖော်ပြထားသည်။ |
| ဒိုမိန်းကို ထင်ရှားစွာ ပြသပြီး Punycode အကြောင်း သတိပေးရန် | Client **လုပ်သင့်သည်** | `Destination: >>> host <<<` နှင့် သတိပေးချက်များ။ |
| client နှင့် model တို့က အကြောင်းအရာ သို့မဟုတ် ထည့်သွင်းချက်ကို မမြင်နိုင်စေရန် URL ကို ဖွင့်ရန် | Client **မဖြစ်မနေ လုပ်ရမည်** | စနစ်ဘရောက်ဆာက ၎င်းကို ဖွင့်ပေးပြီး client သည် စာမျက်နှာကို ဘယ်တော့မှ မဖတ်ပါ။ |
| URL တွင် အသုံးပြုသူ၏ ကိုယ်ရေးအချက်အလက် သို့မဟုတ် ကြိုတင်အတည်ပြုထားသော ဝင်ရောက်ခွင့် မပါစေရန် | Server **လုံးဝ မလုပ်ရ** | လင့်ခ်တွင် ကျပန်း ID တစ်ခုသာ ပါဝင်ပြီး စာမျက်နှာတွင် အကောင့်ဝင်ရန် လိုအပ်နေဆဲဖြစ်သည်။ |
| အဆင့်ကို ပြီးမြောက်စေသူသည် စတင်ခဲ့သူနှင့် တစ်ဦးတည်းဖြစ်ရမည် | Server **မဖြစ်မနေ လုပ်ရမည်** | စာမျက်နှာ၏ အကောင့်ဝင်မှုသည် လင့်ခ်ဖန်တီးခဲ့သော ခေါ်ဆိုသူနှင့် ကိုက်ညီရမည်။ |
| elicitation ကို client နှင့် အသုံးပြုသူ၏ အထောက်အထားနှင့် ချိတ်ဆက်ထားရန် | Server **မဖြစ်မနေ လုပ်ရမည်** | လင့်ခ်နှင့် အလုံပိတ်ထားသော `requestState` တို့ကို ခေါ်ဆိုသူနှင့် ချိတ်ဆက်ထားသည်။ |
| အထောက်အထားများသည် client ကို ဖြတ်သန်းမသွားရ၊ ဆာဗာကလည်း ၎င်းတို့ကို client သို့ မပို့ရ | **မဖြစ်မနေ လုပ်ရမည်** ([OAuth စီးဆင်းမှုများ အပိုင်း](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | ကီးသည် ဆာဗာတွင်ပဲ ရှိနေကြောင်းကိုသာ tool ရလဒ်က ဖော်ပြသည်။ |
| ငြင်းပယ်ခြင်းနှင့် ပယ်ဖျက်ခြင်းကို ကိုင်တွယ်ရန် | Server **မဖြစ်မနေ လုပ်ရမည်** | ဆာဗာသည် လင့်ခ်ကို ဖျက်ပစ်ပြီး အမှားရလဒ်ကို ပြန်ပေးသည်။ |
| ဖွံ့ဖြိုးတိုးတက်ရေးပတ်ဝန်းကျင်ပြင်ပတွင် HTTPS ကို အသုံးပြုရန် | Server **လုပ်သင့်သည်** | ဤဓာတ်ခွဲခန်းအတွက်သာ loopback HTTP ကို အသုံးပြုသည်။ |

ဤရွေးချယ်မှုများသည် လေ့ကျင့်မှုအတွက်သာဖြစ်ပြီး protocol စည်းမျဉ်းများ မဟုတ်ပါ။ လင့်ခ်တစ်ခုစီကို တစ်ကြိမ်သာ အသုံးပြုနိုင်ပြီး
ဆယ်မိနစ်အကြာတွင် တောင်းဆိုမှုအခြေအနေနှင့်အတူ သက်တမ်းကုန်ဆုံးသည်။ ထို့အပြင် စာမျက်နှာက `Host`
နှင့် `Origin` တို့ကို စစ်ဆေးပြီး `no-store` တင်းကျပ်သော Content Security Policy ကို ပို့ပေးသည်။
URL mode သည် ပြင်ပဝန်ဆောင်မှုတစ်ခုသို့ ချိတ်ဆက်ခြင်းဖြစ်ပြီး MCP ဆာဗာသို့ အကောင့်ဝင်ခြင်း မဟုတ်ပါ။
ဆာဗာများသည် **လုံးဝ မလုပ်ရ** အသုံးပြုသူများကို မိမိတို့အတွက် ခွင့်ပြုချက်ပေးရန် URL mode ကို အားကိုးခြင်း။

### URL mode ကို စစ်ဆေးအတည်ပြုခြင်း

တွင် `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

အောက်ပါတို့ကို မျှော်လင့်ပါ- `Ran 27 tests` နှင့် `OK`။ စမ်းသပ်မှုများသည် ထည့်သွင်းပေးထားသော callback များမှတစ်ဆင့် အသုံးပြုသူကိုယ်စား ဖြေဆိုပြီး
local HTTP client ဖြင့် ဘရောက်ဆာအဖြစ် လုပ်ဆောင်သောကြောင့် တကယ့်ဘရောက်ဆာတစ်ခုမျှ
မဖွင့်ပါ။

| သက်သေပြထားသည့်အရာ | ရှိ စမ်းသပ်မှုများသည် `test_url_mode.py` မှတ်ချက်မရှိပါက |
| --- | --- |
| ဒေသတွင်း ရွေးချယ်အသုံးပြုမှု | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| တိကျသော ဦးတည်ရာနှင့် သဘောတူညီချက် | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| ကြိုတင်ရယူမှု မရှိခြင်း | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| ဖော်ထုတ်မရသော ဆက်စပ်အမှတ်အသား | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| လျှို့ဝှက်ချက်သည် client ထံ မရောက်ခြင်း | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| ရလဒ်အတွက် ပြန်ကြိုးစားခြင်း၊ `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| ဖောင်နှင့် URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| ငြင်းပယ်ခြင်းသည် အောင်မြင်မှုမရှိကြောင်း ရှင်းလင်းစွာ ပြသခြင်း | `test_decline_discards_the_link_and_a_replay_starts_over` |
| အသုံးပြုသူတစ်ဦးတည်းက စတင်ပြီး ပြီးမြောက်စေခြင်း | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| မသိသော `resultType` သည် မမှန်ကန်ပါ | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### ကိုက်ညီမှု လေ့ကျင့်ခန်း (Java)

URL-mode client ကို Java SDK ၏ ခေတ်မီ API သို့ ပြောင်းရွှေ့ရေးသားပါ
(`io.modelcontextprotocol.modern`)။ နမူနာအဖြေကို
[Java URL-mode client](solution/java/README.md)တွင် တွေ့နိုင်သည်။ ၎င်းသည် client သာဖြစ်ပြီး
Python `url_server.py`.

1. ကို ကြော်ငြာပါ `elicitation.url` တောင်းဆိုမှုတစ်ခုစီ၏ client စွမ်းရည်များတွင်။
2. tool တစ်ခုက `input_required` URL-mode တောင်းဆိုချက်ဖြင့် ပြန်လာသောအခါ
   ဆာဗာအမည်၊ URL အပြည့်အစုံနှင့် host ကို ရိုက်ပြပြီးနောက် `open`, `decline`ကိုဖြစ်စေ၊
   `cancel`.
3. URL ကို ဖွင့်ပါ၊ သို့သော် `open`ပြီးမှသာ၊ `java.awt.Desktop.browse` သို့မဟုတ်
   ၎င်းကို ရိုက်ပြခြင်းဖြင့်။ ၎င်းထံသို့ client မှ HTTP တောင်းဆိုမှု တစ်စုံတစ်ရာ မပို့ပါနှင့်။
4. မူလ `tools/call` ကို အသစ်သော တောင်းဆိုမှု ID၊ တူညီသော
   အငြင်းအခုံများ၊ တိကျသော `requestState`နှင့် `inputResponses.connect`.
5. တစ်ခုခုကို ပယ်ချပါ `resultType` မှလွဲ၍ `complete` သို့မဟုတ် `input_required`.
6. ၎င်းကို `url_server.py --http` သို့ ညွှန်ပြပြီး Python client နှင့် တူညီသော
   `complete:` နှင့် `error: decline:` လိုင်းများကို ထုတ်ပြကြောင်း စစ်ဆေးပါ။

နမူနာအဖြေတွင် JUnit စမ်းသပ်မှု ၄ ခု ပါဝင်ပြီး `parity_check.py` အခြေအနေ ၆ ခုကို လုပ်ဆောင်သည်
Java နှင့် Python မှတ်တမ်းများကို တစ်ကြောင်းချင်း နှိုင်းယှဉ်သည့်။ ကျန်ရှိနေသော ကွာဟချက်တစ်ခုမှာ-
Java SDK 2.2.0 သည် `resultType` မပါသော ရလဒ်ကို `complete`အဖြစ် လက်ခံပြီး၊
2026-07-28 ဆာဗာတစ်ခုမှပင် လက်ခံသည်။ ကိုက်ညီမှုစမ်းသပ်မှုတစ်ခုတွင် ယင်းကို မှတ်တမ်းတင်ထားသည်။ တကယ့်ဘရောက်ဆာကို ဖွင့်ခြင်းကို
**အတည်မပြုရသေး**; အလိုအလျောက် စစ်ဆေးမှုများတွင် `--no-browser`.

## ဤအရာက အစားထိုးသည့်အရာများ

Elicitation သည် လက်ရှိအသုံးပြုနေသော
[MRTR ပုံစံကို အသုံးပြုသည်](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
၎င်းသည် အသုံးမပြုရန် သတ်မှတ်ထားသော Sampling သို့မဟုတ် Roots payload များကို အကြံပြုထားသော API များအဖြစ် ပြောင်းလဲပေးခြင်း မဟုတ်ပါ။
မော်ဒယ်ဖန်တီးမှုအတွက် ရှိပြီးသား
[တိုက်ရိုက် provider client များ](../03-llm-client/README.md) သို့မဟုတ်
[မော်ဒယ်တစ်ခုကို တိုက်ရိုက်ခေါ်ဆိုပါ (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
အကြောင်းအရာအတွက် [ခွင့်ပြုစာရင်းတွင် ပါဝင်သော စာရွက်စာတမ်းအငြင်းအခုံများကို အသုံးပြုပါ](../17-stateless-core/README.md).
ကြည့်ရန် [သင်ခန်းစာ 3.14 ကို မည်သည့်နေရာသို့ ရွှေ့ထားကြောင်း](../14-sampling/README.md) နှင့်
[အသုံးမပြုရန် သတ်မှတ်ထားသော registry ကို](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## ရင်းမြစ်၏ မူလဇစ်မြစ်

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  နှင့် `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR လမ်းညွှန်](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  နှင့် `packages/server/src/server/requestStateCodec.ts`
  ([ရင်းမြစ်](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  နှင့် `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([ရင်းမြစ်](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL mode သည် ထည့်သွင်းထားသော `mcp==2.3.0` အမျိုးအစားများ `ElicitRequestURLParams` ကို အသုံးပြုပြီး
  `InputRequiredResult` (`mcp_types/_types.py`)။ client စွမ်းရည်သည်
  မှ ဆင်းသက်လာပြီး `ClientSession` (`mcp/client/session.py`)ဖြစ်ကာ form နှင့် URL
  မုဒ်များကို အတူတကွ ကြေညာသည်၊ မည်သည့်အခါတွင်မဆို `elicitation_callback` တစ်ခုကို သတ်မှတ်ထားလျှင်။
- သတ်မှတ်ချက်- [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [အကြိမ်များစွာ အသွားအပြန် တောင်းဆိုမှုများ (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` စည်းမျဉ်းများ](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  နှင့် [ပြောင်းလဲမှုမှတ်တမ်း](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

မှတ်တမ်းတင်ထားသော လုပ်ဆောင်မှုများနှင့် ကန့်သတ်ချက်များကို [ရွှေ့ပြောင်းမှုအစီရင်ခံစာ](../../working/mcp-2026-07-28-migration.md).
သို့ ပြန်သွားရန် [မော်ဂျူး သင်ယူမှုလမ်းကြောင်း](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Go နှင့် Ruby ရည်ညွှန်းမှတ်စုများ

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤအရာများသည် ရည်ညွှန်းမှတ်စုများဖြစ်ပြီး သင်တန်းလမ်းကြောင်းမဟုတ်ပါ။ သင်တန်းတွင် Go သို့မဟုတ် Ruby
ဖြေရှင်းချက်မရှိသောကြောင့် မျှဝေထားသော မှတ်တမ်းနှင့် တိုက်ဆိုင်စမ်းသပ်ရန် ဤနေရာတွင် ဘာမျှမရှိပါ။ မှတ်စုတစ်ခုစီသည်
ပြောင်းရွှေ့ရေးအဖွဲ့များ မေးလေ့ရှိသော မေးခွန်းတစ်ခုစီကို ဖြေဆိုထားပြီး ၎င်းအဖြေပါဝင်သည့်
ထုတ်ဝေမှုသို့ လင့်ခ်ချိတ်ထားသည်။

> [!NOTE]
> **အတည်မပြုရသေး:** ဤလက်တွေ့ခန်းအတွက် Go သို့မဟုတ် Ruby ကို ထည့်သွင်းထားခြင်း၊ သို့မဟုတ် အသုံးပြုစမ်းသပ်ထားခြင်း မရှိပါ။ အောက်ပါ
> ဖော်ပြချက်အားလုံးသည် tag တပ်ထားသော source နှင့် ၎င်းတို့သို့ လင့်ခ်ချိတ်ထားသည့် ထုတ်ဝေမှု
> မှတ်စုများမှ တိုက်ရိုက်ကောက်နုတ်ထားခြင်း သို့မဟုတ် ပြန်လည်ဖော်ပြထားခြင်း ဖြစ်သည်။

## Go 1.9.0: stateful HTTP သည် ညှိနှိုင်းမှုကို တိတ်တဆိတ် အဆင့်လျှော့ချသည်

Go SDK 1.9.0 သည် ပြင်ဆင်ချက်များနှင့် အားကောင်းအောင်ပြုလုပ်မှုများပါဝင်သည့် ထုတ်ဝေမှုဖြစ်သည်။ ၎င်း၏
[ထုတ်ဝေမှုမှတ်စုများ](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
တွင် “protocol revision အသစ်မထည့်သွင်းပါဟု ဖော်ပြထားသည်- `2026-07-28` သည် နောက်ဆုံးထွက်ဗားရှင်းအဖြစ် ဆက်လက်ရှိနေသည်
SDK သည် ညှိနှိုင်းအသုံးပြုသည်” ဟု ဆိုထားသည်။ 2026-07-28 အတွက် ပံ့ပိုးမှုကို
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
တွင် ထည့်သွင်းခဲ့ပြီး၊ ထိုထုတ်ဝေမှုတွင် စစ်ဆေးရမည့် setting ကို ဖော်ပြထားသည်-

> Streamable HTTP သယ်ယူပို့ဆောင်ရေးသည် protocol version
> `2026-07-28` ဖြစ်မှသာ တောင်းဆိုမှုများကို လက်ခံသည်။ `StreamableHTTPOptions.Stateless = true`။ သင်သည်
> HTTP မှတစ်ဆင့် protocol အသစ်ကို ဖော်ထုတ်အသုံးပြုလိုပါက `Stateless = true`ကို သတ်မှတ်ပါ။ သင်သည်
> stateful session များကို ဆက်လက်အသုံးပြုလိုပါက သင့် client များသည် `2025-11-25`.

field သည် `Stateless bool` တွင် `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 ရှိ L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
၎င်း၏ မှတ်ချက်တွင် ၎င်းကို sessionless MCP နှင့် ဆက်စပ်ဖော်ပြထားသည်
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))ဖြစ်သည်။
stateless mode တွင် handler သည် `POST`ကိုသာ လက်ခံပြီး၊ `GET` နှင့် `DELETE` တို့ကို ရရှိသည်
`405 Method Not Allowed` (L157, L414-423).

**ဤလက်တွေ့ခန်းအတွက် အရေးကြီးသည့်အကြောင်းရင်း.** stateful Go server သည် ခေတ်မီ
client ကို မပျက်စီးစေပါ။ ၎င်းက ပြန်လည်တုံ့ပြန်ပြီး client သည် 2025-11-25 ကို အသုံးပြုရသည်။ Python SDK 2.3.0 တွင်လည်း ဤအခြေအနေအတွက် မှတ်ချက်တစ်ခု ပါရှိသည်-
ဖြေကြားပေးသော်လည်း `server/discover` ခေတ်မီဗားရှင်းကို
ကြေညာမထားသည့် server တစ်ခုသည် (“go-sdk ၏ stateful streamable မူလသတ်မှတ်ချက်က
ဤသို့ လုပ်ဆောင်သည်”) ကို fallback `initialize` အဖြစ် သတ်မှတ်ရရှိသည် (`mcp/client/_probe.py` L104-111)ဖြစ်သည်။ ဒါက
ဤလက်တွေ့ခန်း၏ guard က ဖမ်းယူသည့် `require_modern()` တိတ်တဆိတ် အဆင့်လျှော့ချမှုဖြစ်သည်။ သင်သည်
Go HTTP server ကို ပြောင်းရွှေ့အသုံးပြုပါက `Stateless = true` ကို သတ်မှတ်ပြီး၊ build ကိုသာ စစ်ဆေးမည့်အစား trace ကိုပါ
စစ်ဆေးပါ။

## Ruby 1.13.0: လုပ်ငန်းစဉ်တစ်ခုထက်ပိုသောအတွက် subscription bus

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
တွင် ချိတ်ဆက်အသုံးပြုနိုင်သော subscription bus တစ်ခု ထည့်သွင်းထားသည်
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))ဖြစ်သည်။
ဖြေရှင်းပေးသည့် ပြဿနာမှာ အတိုင်းအတာချဲ့ထွင်မှုဆိုင်ရာ ပြဿနာဖြစ်သည်- `subscriptions/listen` stream သည်
၎င်းကို လက်ခံခဲ့သည့် လုပ်ငန်းစဉ်အတွင်းတွင်သာ ရှိနေသောကြောင့် အခြား worker သို့မဟုတ် replica က ထုတ်ဝေသည့် ပြောင်းလဲမှုတစ်ခုသည် ၎င်းထံသို့
မရောက်နိုင်ပါ။ PR တွင် ၎င်းကို “ခေတ်မီ lifecycle အတွင်း လုပ်ငန်းစဉ်များအကြား မျှဝေရန် ကျန်ရှိနေသည့်
state တစ်ခုတည်းသော အစိတ်အပိုင်း” ဟု ခေါ်ဆိုထားသည်။

- Streamable HTTP သယ်ယူပို့ဆောင်ရေးသို့ bus တစ်ခုကို `subscription_bus:`
  keyword
  ([`streamable_http_transport.rb` v1.13.0 ရှိ L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  ကို လက်ခံနိုင်ရမည် `publish` နှင့် `subscribe`တို့ မဟုတ်ပါက သယ်ယူပို့ဆောင်ရေးက
  `ArgumentError` (L380-382).
- မူလသတ်မှတ်ထားသည့် `MCP::Server::SubscriptionBus` တန်ဖိုးမှာ လုပ်ငန်းစဉ်အတွင်း အသုံးပြုမှုဖြစ်သည်
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- သည် [subscriptions လမ်းညွှန်](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  တွင် Redis ကို အခြေခံသည့် bus တစ်ခုကို ဥပမာပြထားသည်။ SDK တွင် broker adapter မပါဝင်ပါ။

**Python နှင့် နှိုင်းယှဉ်ကြည့်ပါ.** သည်
[subscriptions သင်ခန်းစာ](../../19-subscriptions/README.md) တွင် Python ၏
`InMemorySubscriptionBus` ကို အသုံးပြုထားပြီး load balancer နောက်ကွယ်ရှိ replica များအတွက်
မျှဝေသုံးစွဲသည့် publish-subscribe ဝန်ဆောင်မှုကို အခြေခံထားသော `SubscriptionBus` တစ်ခု လိုအပ်ကြောင်း မှတ်သားထားသည်။ Ruby PR
က Python ၏ `SubscriptionBus` နှင့် TypeScript ၏
`ServerEventBus`တို့နှင့် တူညီသော ချိတ်ဆက်အစားထိုးနိုင်သည့် အပိုင်းကို ထည့်သွင်းထားကြောင်း ဆိုထားသည်။ သုံးမျိုးစလုံးတွင် ဒီဇိုင်းဆိုင်ရာ မေးခွန်းမှာ တူညီသည်-
stream ကို မည်သည့်လုပ်ငန်းစဉ်က ထိန်းထားသနည်း၊ အခြားနေရာတွင် ပြုလုပ်သော ပြောင်းလဲမှုတစ်ခုက ၎င်းထံ မည်သို့ရောက်ရှိသနည်း။

## Tier များသည် feature များအတွက် ကတိပြုချက်မဟုတ်ပါ

ပေါ်ရှိ [SDK စာရင်း](https://modelcontextprotocol.io/docs/sdk)တွင် Go နှင့် Ruby သည်
နှစ်ခုစလုံး Tier 1 ဖြစ်သည်။ [SDK Tier စာမျက်နှာ](https://modelcontextprotocol.io/community/sdk-tiers)
တွင် Tasks ကဲ့သို့သော protocol extension များသည် “မည်သည့် Tier အတွက်မျှ မဖြစ်မနေလိုအပ်သည်မဟုတ်” ဟု ဖော်ပြထားသည်။
သင်လိုအပ်သော feature ပါဝင်ကြောင်း အတည်ပြုရန် ထုတ်ဝေမှုတစ်ခုစီ၏ မှတ်စုများကို စစ်ဆေးပါ။

သို့ ပြန်သွားရန် [သင်ခန်းစာ၏ ခြုံငုံသုံးသပ်ချက်](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
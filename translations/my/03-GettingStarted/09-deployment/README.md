# MCP ဆာဗာများကို ဖြန့်ချိခြင်း

ဤသင်ခန်းစာတွင် ရည်ညွှန်းထားသည်မှာ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အလယ်အလတ်။ **ခန့်မှန်းကြာချိန်:** တပ်ဆင်ပြင်ဆင်မှု မပါဝင်ဘဲ ၆၀–၁၂၀ မိနစ်
နှင့် အရင်းအမြစ်များ စီစဉ်ပေးခြင်း။ **ကြိုတင်လိုအပ်ချက်:** [စမ်းသပ်ခြင်း](../08-testing/README.md) နှင့်
သင်ယူမှုလမ်းကြောင်းတွင် ဖော်ပြထားသော [သင်ယူမှုလမ်းကြောင်း](../README.md#your-learning-path).

**သင်ယူမှုအစီအစဉ်:** [ယခင်: စမ်းသပ်ခြင်း](../08-testing/README.md) |
[နောက်တစ်ခု: လက်တွေ့အကောင်အထည်ဖော်ခြင်း](../../04-PracticalImplementation/README.md).

Hosting platform ကို မရွေးချယ်မီ လက်ရှိ MCP ဆာဗာကို package ပြုလုပ်ပါ။ Package ပြုလုပ်ရုံ
အဆင့်မြှင့်တင်ခြင်းတစ်ခုတည်းဖြင့် မလုံလောက်ပါ။ ဖြန့်ချိထားသော client များသည် ခေတ်မီ discovery ကို အသုံးပြုပြီး
တောင်းဆိုမှုတိုင်းတွင် request metadata နှင့် HTTP routing header များကို ပေးပို့ရမည်။

## သင်ယူမှုရည်မှန်းချက်များ

- Local subprocess နှင့် network service တို့အကြား ရွေးချယ်ပါ။
- repository ထဲတွင်ရှိသော လက်ရှိဆာဗာကို container အဖြစ် package ပြုလုပ်ပါ။
- Cloud သို့ မဖြန့်ချိမီ လိုအပ်သော authorization နှင့် network ထိန်းချုပ်မှုများကို ခွဲခြားသိရှိပါ။

## Local subprocess များ

stdio host သည် ဆာဗာကို ကိုယ်တိုင်စတင်သည်။ တည်ဆောက်ပါ
[TypeScript ဖြင့် ပထမဆုံးဆာဗာ](../01-first-server/solution/typescript/README.md)
Node.js 26.14.0 LTS ဖြင့်-
ဤ command များကို အောက်ပါနေရာမှ လုပ်ဆောင်ပါ `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Host ကို အောက်ပါအရာကို စတင်ရန် သတ်မှတ်ပါ `node` ၏ absolute path ကို အသုံးပြု၍ `build/index.js`.
အောက်ပါတို့ကို ပံ့ပိုးသော host ကို အသုံးပြုပါ `2026-07-28`; ကိုယ်ပိုင် client များသည် ထို revision ကို သတ်မှတ်အသုံးပြုရမည်။
စတင်ချိန် diagnostic များကို stdout ပေါ်သို့ မထုတ်ပါနှင့်။

## Local HTTP container များ

repository ထဲတွင်ရှိသော [Java ဂဏန်းတွက်စက်](../samples/java/calculator/README.md),
ကို အသုံးပြုပါ။ ၎င်းသည် မသက်ဆိုင်သော legacy weather server တစ်ခုမဟုတ်ဘဲ ခေတ်မီ MCP ကို အကောင်အထည်ဖော်ထားသည်။
၎င်း၏ Dockerfile သည် Java 25 နှင့် Maven 3.9.16 ကို အခြေခံ၍ build လုပ်သည်။

မှ `03-GettingStarted/samples/java/calculator`အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

လိပ်စာကို override လုပ်ခြင်းဖြင့် ဝန်ဆောင်မှုသည် traffic ကို လက်ခံနိုင်သည် **container အတွင်း၌**.
Host port သည် loopback သို့သာ ချိတ်ဆက်ထားသည်။ Host port ချိတ်ဆက်မှုကို
`0.0.0.0` သို့ မပြောင်းပါနှင့်၊ သို့မဟုတ် အင်တာနက်ပေါ်တွင် မထုတ်လွှင့်ပါနှင့်။ ဤ local ဂဏန်းတွက်စက်သည်
အထောက်အထားစစ်ဆေးမှုပါသော အဝေးမှဝန်ဆောင်မှု မဟုတ်ပါ။

Inspector 2.18.0 ကို ချိတ်ဆက်ပါ-

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

ခေတ်မီ Streamable HTTP သည် ကိုယ်တိုင်ပြည့်စုံသော POST request များကို အသုံးပြုပြီး၊ အောက်ပါတို့ကို မသုံးပါ `/sse`,
`initialize`session ID များ သို့မဟုတ် သီးခြား GET notification stream ကို။ SDK
သတ်မှတ်ပေးသည် `MCP-Protocol-Version`, `Mcp-Method`နှင့် အမည်ပေးထားသော operation များအတွက်
`Mcp-Name`JSON-RPC body နှင့် ကိုက်ညီစွာ။

## Cloud သို့ ဖြန့်ချိခြင်း

Container service များ၊ Kubernetes နှင့် သင့်လျော်သော serverless platform များတွင်
တူညီသော protocol ကို host လုပ်နိုင်သည်။ ဤ local ဥပမာကို အပြင်သို့ ဖွင့်မပြမီ အောက်ပါတို့ကို အကောင်အထည်ဖော်ပြီး အတည်ပြုပါ-

1. အောက်ပါအချက်များနှင့်အညီ HTTPS နှင့် authorization ကို သတ်မှတ်ပါ-
   [လက်ရှိ authorization လိုအပ်ချက်များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. ဖြန့်ချိထားသော endpoint အတွက် တိကျသော ယုံကြည်စိတ်ချရသည့် Host နှင့် Origin မူဝါဒများ။
1. Secret များသိမ်းဆည်းခြင်း၊ token audience ကို အတည်ပြုခြင်းနှင့် operation တိုင်းအတွက် authorization သတ်မှတ်ခြင်း။
1. Request ကန့်သတ်ချက်များ၊ cancellation၊ timeout၊ health probe များနှင့် stderr သို့မဟုတ် telemetry မှတ်တမ်းတင်ခြင်း။
1. လိုအပ်ပါက သတ်မှတ်ထားသော application handle များအတွက် မျှဝေသုံးစွဲနိုင်သော အမြဲတမ်းသိမ်းဆည်းမှုကို အသုံးပြုပြီး၊
   ခေါ်ဆိုသူနှင့် ချိတ်ဆက်သတ်မှတ်ခြင်း၊ သက်တမ်းကုန်ဆုံးချိန်နှင့် operation တစ်ခုချင်းစီအလိုက် authorization ပါဝင်စေရမည်။

Protocol session များကို identity သို့မဟုတ် authorization အဖြစ် မသုံးပါနှင့်။ သတ်မှတ်ပါ
ဖြန့်ချိထားသော endpoint အတွက် client ကို `/mcp` endpoint နှင့် discovery၊ ဖော်ထုတ်ထားသော
tool တိုင်း၊ routing-header ကို ငြင်းပယ်ခြင်းနှင့် မပံ့ပိုးသော version အတွက် error တို့ကို အတည်ပြုပါ `-32022`.

**စစ်ဆေးမှု၏ ကန့်သတ်ချက်များ:** Local Java protocol စမ်းသပ်မှုများကို cloud အရင်းအမြစ်များ မလိုဘဲ လုပ်ဆောင်နိုင်သည်။
Docker image တည်ဆောက်ခြင်း၊ platform စီစဉ်ပေးခြင်း၊ အများသုံး ingress နှင့် cloud ပေါ်တွင်
လုပ်ဆောင်သော authorization တို့ကို သင့်ပတ်ဝန်းကျင်တွင် စစ်ဆေးရန် လိုအပ်နေဆဲဖြစ်သည်။
ဤလေ့ကျင့်ခန်းတွင် cloud သို့ ဖြန့်ချိခြင်း သို့မဟုတ် ငွေကျသင့်နိုင်သော အရင်းအမြစ်များ ဖန်တီးခြင်း မပါဝင်ပါ။

## ပြဿနာဖြေရှင်းခြင်း

Local container မစတင်နိုင်ပါက Docker ၏ output ကို စစ်ဆေးပြီး port
8080 ကို အခြားလုပ်ငန်းစဉ်တစ်ခုက အသုံးပြုနေခြင်း ရှိမရှိ ကြည့်ပါ။ Inspector ချိတ်ဆက်မရပါက container
လည်ပတ်နေခြင်းနှင့် host port ကို loopback သို့ ချိတ်ဆက်ထားခြင်း ရှိမရှိ စစ်ဆေးပါ။

## နားလည်မှုကို စစ်ဆေးပါ

1. Container ဥပမာတွင် host port ကို အဘယ်ကြောင့် အောက်ပါသို့ ချိတ်ဆက်ထားသနည်း `127.0.0.1`?
2. MCP protocol session သည် authentication နည်းလမ်းတစ်ခုလား။

Loopback ချိတ်ဆက်မှုသည် အခြား host များမှ ဝင်ရောက်ခွင့်ကို ကန့်သတ်ထားသည်။ Protocol session များသည်
authentication နည်းလမ်း မဟုတ်ပါ။ ၎င်းအစား operation တိုင်းအတွက် authorization ကို သတ်မှတ်ပါ။

## အနှစ်ချုပ်

Local ဆာဗာများကို ထိတွေ့နိုင်မှု ကန့်သတ်၍ လည်ပတ်ပါ။ အဝေးမှဝင်ရောက်အသုံးပြုရန် ဆာဗာကို
မဖြန့်ချိမီ transport နှင့် authorization ထိန်းချုပ်မှုများကို အတည်ပြုပါ။

## ထပ်မံလေ့လာရန် အရင်းအမြစ်များ

- [Azure Container Apps ခြုံငုံသုံးသပ်ချက်](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP transport လိုအပ်ချက်များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP လုံခြုံရေးအတွက် အကောင်းဆုံးကျင့်ထုံးများ](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## နောက်တစ်ဆင့်

ဆက်လက်လေ့လာရန် [လက်တွေ့အကောင်အထည်ဖော်ခြင်း](../../04-PracticalImplementation/README.md).
ဆန္ဒရှိပါက ပိုမိုနက်ရှိုင်းစွာ လေ့လာရန် [အဆင့်မြင့် ဆာဗာအကြောင်းအရာများ](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
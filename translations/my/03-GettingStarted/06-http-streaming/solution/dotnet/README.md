# .NET Streamable HTTP ဆာဗာ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) နှင့် တရားဝင် C# SDK 2.4.1။

Streamable HTTP မှတစ်ဆင့် ဒေသတွင်း calculator ဆာဗာတစ်ခုကို လုပ်ဆောင်ပါ။

## သင်လေ့လာရမည့်အရာများ

HTTP ဆာဗာ၏ ပေါင်းခြင်းကိရိယာကို ရှာဖွေပြီး ခေါ်သုံးပါ။

## လိုအပ်ချက်များ

အသုံးပြုရန် [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) နှင့် [Node.js 26.14.0 LTS](https://nodejs.org/) (Inspector 2.18.0 အတွက်).
အောက်ပါ command များကို ဤ directory မှ လုပ်ဆောင်ပါ။
ပြန်လည်လေ့လာရန် [Streamable HTTP သင်ခန်းစာ](../../README.md).

SDK သည် state မသိမ်းဆည်းသော request များကို `server/discover`၊ request တစ်ခုစီအတွက် version နှင့် capability metadata များ၊ ထို့ပြင် `resultType` fields များဖြင့် ဆောင်ရွက်သည်။ လက်ရှိ HTTP client များသည် `Mcp-Method` ကို ပေးပို့ပြီး၊ tool call များအတွက် `Mcp-Name`ကို ပေးပို့သည်။ initialization handshake သို့မဟုတ် protocol session မရှိပါ။

## -၁- မှီခိုမှုများကို ထည့်သွင်းပါ

```bash
dotnet restore
```

## -၂- နမူနာကို လုပ်ဆောင်ပါ

```bash
dotnet run
```

ဆာဗာသည် ပုံမှန်အားဖြင့် `127.0.0.1:3001` တွင် ချိတ်ဆက်ပြီး Streamable မှတစ်ဆင့် MCP ကို ဝန်ဆောင်မှုပေးသည်
HTTP ကို `/mcp`တွင် ဝန်ဆောင်မှုပေးသည်။ ပုံမှန် Host allowlist သည် loopback အမည်များနှင့်
လိပ်စာများကိုသာ ခွင့်ပြုသည်။ `Origin` header မပါသော request များကို လက်ခံသည်။ ပေးပို့ထားသော
`Origin` သည် request ၏ scheme နှင့် authority တို့နှင့် အတိအကျ ကိုက်ညီရမည်။ ဤဒေသတွင်း
သရုပ်ပြတွင် authentication မပါပါ။ ၎င်းကို အဝေးမှ အသုံးပြုနိုင်အောင် မဖော်ပြမီ HTTPS နှင့် authorization ကို ထည့်သွင်းပြီး
`AllowedHosts` သင်၏ deployment hostname အတွက် ပြင်ဆင်သတ်မှတ်ပါ။

## -၃- နမူနာကို စမ်းသပ်ပါ

အောက်ပါတို့ကို မလုပ်ဆောင်မီ သီးခြား terminal တစ်ခုကို ဖွင့်ပါ၊ (ဆာဗာ ဆက်လက်လည်ပတ်နေကြောင်း သေချာပါစေ).

ဆာဗာကို terminal တစ်ခုတွင် လည်ပတ်နေစဉ် အခြား terminal တစ်ခုကို ဖွင့်ပြီး အောက်ပါ command ကို လုပ်ဆောင်ပါ။

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

ဤအရာသည် နမူနာကို စမ်းသပ်နိုင်သည့် မြင်သာသော interface ပါဝင်သော web server တစ်ခုကို စတင်ပေးသင့်သည်။

> ရွေးချယ်ပါ **Streamable HTTP** ကို transport အမျိုးအစားအဖြစ် သတ်မှတ်ပြီး URL ကို `http://127.0.0.1:3001/mcp`.

ဆာဗာနှင့် ချိတ်ဆက်ပြီးသည်နှင့် 

- tools များကို စာရင်းပြုစုကြည့်ပြီး `add_numbers`ကို args 2 နှင့် 4 ဖြင့် လုပ်ဆောင်ပါ။ ရလဒ်တွင် 6 ကို တွေ့ရပါမည်။

> [!NOTE]
> C# method ကို ခေါ်ယူသည် `AddNumbers`; MCP C# SDK သည် ၎င်းကို snake_case တွင် `add_numbers`.

### CLI mode ဖြင့် စမ်းသပ်ခြင်း

အောက်ပါ command ကို လုပ်ဆောင်ခြင်းဖြင့် CLI mode တွင် တိုက်ရိုက် စတင်နိုင်သည်။

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

စာရင်းတွင် `add_numbers` integer input များဖြင့် `a` နှင့် `b`တို့ ပါဝင်သင့်သည်။ အပြည့်အစုံသော
response များတွင်လည်း `resultType`, `ttlMs`နှင့် `cacheScope`.

tool တစ်ခုကို ခေါ်ရန် ရိုက်ထည့်ပါ။

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

tool ရလဒ်တွင် ပါဝင်သင့်သည် `3`.

> [!TIP]
> အကြောင်း ပိုမိုဖတ်ရှုရန် [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### အလိုအလျောက် protocol စမ်းသပ်မှု

repository အပြည့်အစုံကို clone လုပ်ထားပါက [.NET စမ်းသပ်မှု လမ်းညွှန်ချက်များ](../../../tests/dotnet/README.md)ကို လိုက်နာပါ။ စမ်းသပ်မှုစုတွင် ရှာဖွေတွေ့ရှိမှု၊ စာရင်းပြုစုမှု၊ `add_numbers`၊ မပံ့ပိုးသော version အမှားများ၊ HTTP metadata header များ၊ protocol session မရှိမှုနှင့် ယုံကြည်စိတ်ချရခြင်းမရှိသော origin များ၊ စာရင်းမသွင်းထားသော host များ၊ သီးခြား GET stream များကို ငြင်းပယ်မှုတို့ကို စစ်ဆေးသည်။

သင်၏ npm registry တွင် သတ်မှတ်ထားသော Inspector release မပါဝင်ပါက ချိတ်ဆက်ထားသော
စမ်းသပ်မှု လမ်းညွှန်ချက်များတွင် source မှ build လုပ်နည်းကို ရှင်းပြထားသည်။
`--protocol-era modern` CLI ၏ ယခင် default ကို ရှောင်ရန်

## ပြဿနာဖြေရှင်းခြင်း

Inspector ချိတ်ဆက်မရပါက ဆာဗာသည် port 3001 တွင် လည်ပတ်နေခြင်း ရှိမရှိ စစ်ဆေးပြီး
အထက်တွင် ဖော်ပြထားသော endpoint နှင့်အတူ Streamable HTTP ကို ရွေးထားခြင်း ရှိမရှိ စစ်ဆေးပါ။

## နားလည်မှုကို စစ်ဆေးပါ

ဤ loopback သရုပ်ပြတွင် ခေါ်ဆိုသူများကို authentication လုပ်ထားပါသလား။ မလုပ်ထားပါ။ သင့်လျော်သော authorization ကို ထည့်သွင်းပြီး
အဝေးမှ အသုံးပြုနိုင်အောင် မပြုလုပ်မီ deployment ထိန်းချုပ်မှုများကိုလည်း ထည့်သွင်းပါ။

## အကျဉ်းချုပ်

ဒေသတွင်းဆာဗာသည် Streamable HTTP မှတစ်ဆင့် calculator tool ခေါ်ဆိုမှုများကို ကိုင်တွယ်သည်။

## နောက်တစ်ဆင့်

ဆက်လက်လေ့လာရန် [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
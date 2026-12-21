# TypeScript တွင် state မသိမ်းသော core

ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ခေတ်မီ negotiation၊ ခေါ်ဆိုမှုတစ်ကြိမ်ချင်းစီအတွက် metadata၊ explicit handle များနှင့် အလှည့်ကျ
routing ကို လေ့လာပါ။ [သင်ခန်းစာနှင့် local-only identity ဆိုင်ရာ သတိပေးချက်ကို](../../README.md)
HTTP mode ကို မလုပ်ဆောင်မီ ဖတ်ပါ။

## ကြိုတင်လိုအပ်ချက်များနှင့် စတင်ပြင်ဆင်ခြင်း

standard-library test runner အတွက် Node.js 26.14.0 နှင့် Python 3.13.17 ကို အသုံးပြုပါ။
ဤ directory ထဲတွင်៖

```powershell
npm ci
npm run build
```

မော်ဂျူလာ client/ဆာဗာ/နှင့် core package များကို 2.4.0 သို့၊ Node adapter ကို
2.1.2 သို့၊ Zod ကို 4.6.7 သို့၊ TypeScript ကို 6.0.3 သို့ pin လုပ်ထားသည်။ မော်ဂျူလာ SDK ၏ ပံ့ပိုးမှုအနိမ့်ဆုံးဗားရှင်း
သည် 2.0.0 ဖြစ်ပြီး၊ ဤနမူနာတွင် ပိုသစ်သော repository target ကို အသုံးပြုထားသည်။

အဆိုပါ `cross-spawn` သည် upstream 7.1.1 release commit ကို သတ်မှတ်ထားပြီး
`f408280b07671b1c24d22c7282259016da80403a`, repository သဘောတူညီချက်အတိုင်း လိုက်နာထားသည်
patch လုပ်ထားသော Windows process-spawning dependency အတွက် ဖြစ်သည်။ npm သည်
lockfile ၏ archive integrity ကို အတည်ပြုသည်။ TLS ကို ကျော်လွှားရန် မလိုအပ်ပါ။

## လုပ်ဆောင်ရန်

```powershell
npm run client
```

client သည် ခေတ်မီစနစ်များသာ အသုံးပြုသည့် auto-negotiation ဖြင့် အမှန်တကယ် STDIO ဆာဗာကို စမ်းသပ်စစ်ဆေးသည်။
ရှာဖွေတွေ့ရှိမှု၊ tool အမည်နှစ်ခုနှင့် အောက်ပါတို့ပါဝင်သော ရလဒ်ကို မျှော်လင့်ပါ `guide`.

HTTP အတွက် ဤဆာဗာကို ဆက်လက်လည်ပတ်ထားပါ။

```powershell
npm start -- --http
```

အခြား terminal တစ်ခုတွင်-

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

မျှော်လင့်ပါ `guide` ရလဒ်ထဲတွင်။
ရလဒ်ထဲမှ ပြန်ရလာသော replica သည် ဖန်တီးစဉ်က replica နှင့် မတူကြောင်း စမ်းသပ်မှုများက အတည်ပြုသည်။ Ctrl+C ဖြင့် ဆာဗာကို ရပ်ပါ။

## အတည်ပြုရန်

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

မှ အောင်မြင်သော စမ်းသပ်မှုငါးခုကို မျှော်လင့်ပါ `test_protocol.py`၊ ထို့နောက် မှ အောင်မြင်သော စမ်းသပ်မှုတစ်ခုကို မျှော်လင့်ပါ
မျှဝေထားသော `test_transcript.py`နှင့် စာရင်းတွင် ဖော်ပြထားသော tool နှစ်ခု။ စမ်းသပ်မှုများသည်
မိမိတို့၏ ဆာဗာများကို ကိုယ်တိုင် စတင်ပြီး ရပ်တန့်သည်။ API ၏ မူလရင်းမြစ်နှင့် အထောက်အထားဆိုင်ရာ ကန့်သတ်ချက်များကို [သင်ခန်းစာတွင် ဖော်ပြထားသည်](../../README.md#inspector-and-source-provenance).

## ဆာဗာက stdio transport ကို အဘယ်ကြောင့် ထုပ်ပိုးထားသနည်း

သတ်မှတ်ချက်တွင် ဆာဗာတစ်ခုသည် **MUST** ၎င်းက အသုံးမပြုနိုင်သော protocol version ပါသည့် request ကို
ဖြင့် ပြန်ကြားရမည်ဟု `UnsupportedProtocolVersionError` (`-32022`)နှင့်
request တစ်ခုချင်းစီကို သီးခြားစီ လက်ခံခြင်း သို့မဟုတ် ငြင်းပယ်ခြင်း ပြုလုပ်ရမည်ဟု ဆိုထားသည်
([Protocol version negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0 ၏ `serveStdio` သည် connection စတင်ဖွင့်သည့်အချိန်တွင်သာ version ကို စစ်ဆေးသည်။
ပထမဆုံး modern request ပြီးနောက်တွင် နောက်ဆက်တွဲ request များကို စစ်ဆေးခြင်းမရှိဘဲ ဖြတ်သန်းစေသည်။

`server.ts` ထို့ကြောင့် သေးငယ်သော `VersionCheckedStdio` transport ကို
`serveStdio`သို့ ပေးပို့သည်။ ၎င်းသည် `-32022` unsupported ဖြစ်သော
version ကို တောင်းဆိုသည့် မည်သည့် request အတွက်မဆို ပြန်ပေးပြီး ကျန်အရာအားလုံးကို ဆက်လက်ပို့ဆောင်သည်။ မျှဝေထားသော transcript ၏
`unsupported-version` အဆင့်သည် ၎င်းမပါဘဲ မအောင်မြင်ပါ။ HTTP handler သည်
request တိုင်းကို စစ်ဆေးပြီးသားဖြစ်သောကြောင့် wrapper မလိုအပ်ပါ။
[TypeScript migration card](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
တွင် အသေးစိတ်ကို ဖော်ပြထားသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
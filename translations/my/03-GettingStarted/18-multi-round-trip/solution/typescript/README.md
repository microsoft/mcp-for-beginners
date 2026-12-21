# TypeScript တွင် အသွားအပြန် အကြိမ်များစွာရှိသော input

ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

အမျိုးအစားသတ်မှတ်ထားသော elicitation အကူအညီလုပ်ဆောင်ချက်များ၊ လက်မှတ်ရေးထိုးထားသော state၊ ရှင်းလင်းပြတ်သားသော အသုံးပြုသူထည့်သွင်းချက်နှင့် retry တစ်ခုကို လေ့လာပါ
ID အသစ်တစ်ခုဖြင့်။ ဖတ်ရှုပါ [identity နှင့် replay နယ်နိမိတ်များ](../../README.md#protect-continuation-state).

## ကြိုတင်လိုအပ်ချက်များနှင့် စတင်ပြင်ဆင်ခြင်း

ပုံမှန် library test runner အတွက် Node.js 26.14.0 နှင့် Python 3.13.17 ကို အသုံးပြုပါ။
ဤလမ်းညွှန်ထဲတွင်-

```powershell
npm ci
npm run build
```

မော်ဂျူးခွဲ client/server/core ပက်ကေ့ချ်များကို 2.4.0၊ Node adapter ကို
2.1.2၊ Zod ကို 4.6.7၊ TypeScript ကို 6.0.3 ဖြင့် သတ်မှတ်ထားသည်။ မော်ဂျူးခွဲ SDK အတွက် အနည်းဆုံးထောက်ပံ့သည့်ဗားရှင်း
မှာ 2.0.0 ဖြစ်ပြီး၊ ဤနမူနာတွင် ပိုသစ်သော repository target ကို အသုံးပြုထားသည်။

အဆိုပါ `cross-spawn` override သည် upstream 7.1.1 release commit ကို သတ်မှတ်ပေးထားသည်
`f408280b07671b1c24d22c7282259016da80403a`repository ၏ သတ်မှတ်ချက်အတိုင်း လိုက်နာပြီး
patch ပြင်ဆင်ထားသော Windows process-spawning dependency အတွက် ဖြစ်သည်။ npm သည်
lockfile ၏ archive integrity ကို စစ်ဆေးပေးသည်။ TLS ကို ကျော်လွှားရန် မလိုအပ်ပါ။

## လုပ်ဆောင်ပါ

```powershell
npm run client
```

မျှော်လင့်ပါ `input_required: original request has ended`။ ရိုက်ထည့်ပါ `brief` သည့်အခါ
အချက်ပြတောင်းဆိုခံရလျှင်။ အဆိုပါ `complete:` content array တွင် ပါဝင်သည် `brief note about MCP`.
ဖြင့် ထပ်လုပ်ပါ `decline` သို့မဟုတ် `cancel`၊ မှတ်ချက်မပါသော error ရလဒ်တစ်ခုကို မျှော်လင့်ပါ။

HTTP အတွက် ဤ server ကို ဆက်လက်လည်ပတ်နေစေပါ-

```powershell
npm start -- --http
```

အခြား terminal တစ်ခုတွင်-

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

လုပ်ဆောင်ပုံမှာ အတူတူပင်ဖြစ်သည်။ Ctrl+C ဖြင့် server ကို ရပ်ပါ။

## စစ်ဆေးပါ

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

စမ်းသပ်မှုငါးခု အောင်မြင်ကြောင်းနှင့် `preview_note` tool ကို မျှော်လင့်ပါ။ စမ်းသပ်မှုများက ၎င်းတို့၏ ကိုယ်ပိုင် server များကို စတင်ပြီး ရပ်တန့်စေသည်။
Inspector က ရှာဖွေတွေ့ရှိမှုကို စစ်ဆေးပြီး SDK client စမ်းသပ်မှုများက
အသွားအပြန်လုပ်ငန်းစဉ်တစ်ခုလုံးကို စမ်းသပ်သည်။ ကြည့်ပါ [API အရင်းအမြစ်များနှင့် အထောက်အထားများ](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
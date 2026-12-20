# လုပ်ငန်းသုံး အထောက်အထားစိစစ်ခြင်း လက်တွေ့ခန်း- TypeScript ဖြေရှင်းချက်

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤ port သည် လက်တွေ့ခန်း၏ အဓိက contract ကို process အတွင်းတွင် လုပ်ဆောင်ပြီး၊ တူညီသော local issuer များ၊
audience များနှင့် client ID များကို [Python ဖြေရှင်းချက်](../python/README.md)နှင့်အတူ အသုံးပြုသည်။ ၎င်း
သည် token ထုတ်ပေးခြင်းနှင့် စစ်ဆေးခြင်းကိုသာ လွှမ်းခြုံထားပြီး
MCP transport ကို မလွှမ်းခြုံသောကြောင့် MCP SDK မလိုအပ်ပါ။ လုပ်ဆောင်မှုတိုင်းတွင် signing key များကို အသစ်ထုတ်ပေးသဖြင့် repository တွင်
key များ မရှိပါ။

## ကြိုတင်လိုအပ်ချက်များ

- Node.js 26.14.0
- cloud resource၊ account သို့မဟုတ် network access မလိုအပ်ပါ

## လုပ်ဆောင်ရန်

ဤဖိုလ်ဒါမှ အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```powershell
npm ci
npm run build
npm test
```

အောက်ပါတို့ကို မျှော်လင့်ပါ `tests 13`, `pass 13`နှင့် `fail 0`တို့ ဖြစ်သည်။ scenario တစ်ခုစီ၏
token မပါသော အနှစ်ချုပ်ကို ပရင့်ထုတ်ရန် `npm start`.

## စမ်းသပ်မှုများက သက်သေပြသည့်အရာများ

စမ်းသပ်မှုတိုင်းသည် audit ဖြင့် အဆုံးသတ်ပြီး၊ `src/audit.ts`တွင် token တစ်ခုစီကို
ထုတ်ပေးခဲ့သည် သို့မဟုတ် လက်ခံခဲ့သည်ကို အတည်ပြုကာ၊ မည်သည့် flow ကမဆို access ကို ချဲ့ထွင်ခဲ့လျှင် error ပေးသည်။ ရပ်တန့်ရမည့် flow တစ်ခုတွင်
token တုံ့ပြန်ချက်နှင့် tool ရလဒ်လည်း မရှိပါ။

| သတ်မှတ်ချက် | စမ်းသပ်မှု |
| --- | --- |
| ID-JAG အပြန်အလှန်ဖလှယ်မှုတွင် မတူညီသော audience သုံးခုရှိပြီး MCP server က ID-JAG ကို ပယ်ချသည် | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| client credentials token တွင် user subject မပါဝင်သဖြင့် user မှလွှဲအပ်ထားသော tool ကို ခေါ်၍မရပါ | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| audience မှားနေသော token ကို ပယ်ချပြီး၊ မှန်ကန်သော audience ပါသည့် control token ကို လက်ခံသည် | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA ကို ကြေညာမထားသည့်အခါ user delegation သို့ အစားထိုးအသုံးပြုသည် | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA လိုအပ်နေသည့်အခါ သို့မဟုတ် အစားထိုးနည်းမရှိသည့်အခါ မှန်ကန်စွာ မအောင်မြင်ပါ | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` မကိုက်ညီမှုသည် token တောင်းဆိုမှုတစ်ခုမျှ မပြုလုပ်မီ client ကို ရပ်တန့်စေသည် | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| ငြင်းပယ်ခံရသော refresh token ကြောင့် scope တူညီစွာဖြင့် ပြန်လည်ခွင့်ပြုချက်တောင်းခံရသည် | `handles a declined refresh token by re-authorizing with the same scopes` |
| မရှိသော `offline_access` တောင်းဆိုမှုကို AS က စာရင်းမပြုစုထားပါက မပြုလုပ်ပါ | `doesn't ask for offline_access when the AS doesn't list it` |
| refresh လုပ်ရာတွင် scope များ ဘယ်တော့မှ မတိုးပါ | `never lets a refresh add scopes` |
| SEP-2351 အစီအစဉ်အတိုင်း path ပါသော metadata URL များ | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| အထောက်အထားများကို issuer အလိုက် သတ်မှတ်ထားသည် | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE ဖြင့် user delegation၊ `resource`နှင့် step-up | `user delegation steps up to notes:write and acts for Alice` |

သင် `iss` နှိုင်းယှဉ်မှုကို `checkAuthorizationResponse` မှ ဖယ်ရှားလိုက်လျှင်
`src/client.ts`RFC 9207 စမ်းသပ်မှုနှစ်ခု မအောင်မြင်ပါ။

## ဤ port တွင် ထပ်မံမပါဝင်သည့်အရာများ

Python လက်တွေ့ခန်းတွင် အောက်ပါတို့လည်း ပါဝင်သော်လည်း ဤ port တွင် မပါဝင်ပါ-

- fixture များနှင့် MCP Python SDK auth provider များ
- server ရွှေ့ပြီးနောက် CIMD နှင့် DCR မှတ်ပုံတင်ခြင်း၊ နှင့် DCR `application_type`
- ID-JAG claim ချိုးဖောက်မှုများနှင့် IdP group policy တို့၏ ဇယားများ
- မကိုက်ညီသော `Mcp-Method` သို့မဟုတ် `Mcp-Name` header များကို ပေးပို့သည့် စမ်းသပ်မှု။
  resource server က ၎င်းတို့ကို စစ်ဆေးသော်လည်း ဤ port ရှိ မည်သည့်စမ်းသပ်မှုကမျှ မကိုက်ညီမှုကို ပေးပို့ခြင်းမရှိပါ။
- transcript နှင့် README တို့ ကိုက်ညီမှုရှိမရှိ စစ်ဆေးခြင်းများ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
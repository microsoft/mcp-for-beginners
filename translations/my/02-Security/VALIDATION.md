# Module 02 ရွှေ့ပြောင်းမှု အထောက်အထား

တွေ့ရှိခဲ့သည့်ရက် **၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၃ ရက် (UTC)**. ဤအစီရင်ခံစာတွင် အင်္ဂလိပ်ဘာသာ
Module 02 သင်ခန်းစာများနှင့် `samples/cimd-dcr-auth`တို့ကိုသာ ဖော်ပြထားပြီး သင်ရိုးတစ်ခုလုံးကို မဖော်ပြပါ။
ဤရွှေ့ပြောင်းမှုသည် သီးခြား dependency အပ်ဒိတ်ကို အခြေခံထားသည်
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
၎င်းသည် ထို pull request ကို ပေါင်းစည်းခြင်း၊ ပြင်ဆင်ခြင်း သို့မဟုတ် အစားထိုးခြင်း မပြုပါ။

## ပစ်မှတ်နှင့် မူလရင်းမြစ်

- ပရိုတိုကော៖ [MCP `2026-07-28`][spec]အတည်ပြုသည့်နေ့တွင် တွေ့ရှိခဲ့သော နောက်ဆုံးတရားဝင် တည်ငြိမ်ဗားရှင်း
  အတည်ပြုသည့်နေ့တွင် တွေ့ရှိခဲ့သည်။
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- တရားဝင် TypeScript SDK: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, တရားဝင်ထုတ်ဝေမှု၏ source ကို commit တွင် တည်ဆောက်ထားသည်
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  တည်ဆောက်ထားသော CLI ၏ `--version` သည် ပြန်ပေးသည် `2.17.0`.

နမူနာသည် အတည်ပြုထားသော SDK ကြေညာချက်များနှင့် အောက်ပါ upstream ရင်းမြစ်များကို လိုက်နာထားသည်-

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([ခေတ်မီ serving factory][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([primitive မှတ်ပုံတင်ခြင်းနှင့် scope challenge များ][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth စီမံညှိနှိုင်းခြင်းနှင့် issuer ချိတ်ဆက်သတ်မှတ်ခြင်း][oauth]).

ဤအရာများသည် source ကိုးကားချက်များသာဖြစ်ပြီး သင်ခန်းစာနမူနာကို ကူးယူထားသည်ဟု ဆိုလိုခြင်းမဟုတ်ပါ
upstream နမူနာမှ ဖြစ်သည်ဟု မဆိုလိုပါ။ သင်ခန်းစာစမ်းသပ်မှုများသည် မူရင်း integration code ဖြစ်သည်။

## Native command ရလဒ်များ

အောက်ပါနေရာမှ လုပ်ဆောင်ပါ `02-Security/samples/cimd-dcr-auth` အထက်ဖော်ပြပါ runtime ဖြင့်-

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| စစ်ဆေးချက် | တွေ့ရှိရလဒ် |
| --- | --- |
| lockfile မှ သန့်ရှင်းစွာ install လုပ်ခြင်း | အောင်မြင် |
| TypeScript strict build | အောင်မြင် |
| Native စမ်းသပ်မှုများ | မူရင်းစမ်းသပ်မှု 12 ခုအပါအဝင် 21 ခု အောင်မြင် |
| တကယ့် Inspector CLI ပေါင်းစည်းစမ်းသပ်မှု | 1 ခု အောင်မြင်သည်- tool များစာရင်းပြုစုခြင်း၊ tool နှစ်ခုလုံးကို ခေါ်ယူခြင်း |
| ယခင် native npm audit | Exit 0; တွေ့ရှိချက် မရှိကြောင်း ပြန်ပေးခဲ့သည် |
| နောက်ဆုံး audit အပ်ဒိတ် | အတည်မပြုနိုင်ပါ- HTTP 429; registry သို့တိုက်ရိုက်ချိတ်ဆက်ရာတွင် TLS မအောင်မြင် |

`test:inspector` သည် လိုအပ်သည် `INSPECTOR_CLI` ထည့်သွင်းထားသော သို့မဟုတ်
source မှ တည်ဆောက်ထားသော 2.17.0 CLI entry point ကို သတ်မှတ်ရန်။ ၎င်းသည် စမ်းသပ်မှု runner နှင့် တူညီသော Node
executable ဖြင့် ထိုဖိုင်ကို လုပ်ဆောင်သည်။ Inspector ကို global အနေဖြင့် install မလုပ်သလို
လူတစ်ဦး၏ သိမ်းဆည်းထားသော OAuth credentials ကိုလည်း အသုံးမပြုပါ။

Inspector ၏ npm artifact ကို အတည်ပြုမထားပါ- သတ်မှတ်ထားသော registry သည်
audit ပြင်ဆင်ချိန်တွင် 2.17.0 artifact ကို မပေးခဲ့ပါ။ ဤနေရာတွင် အောင်မြင်စွာ
လုပ်ဆောင်နိုင်ခြင်းသည် တရားဝင် **source build**, ကို အထောက်အထားပြခြင်းသာဖြစ်ပြီး
ဆိုသည့်အချက်ကို `npx` registry တိုင်းတွင် ထို release ကို ရယူနိုင်ကြောင်း သက်သေမပြပါ။

သတ်မှတ်ထားသော registry ကို အသုံးပြု၍ နောက်ဆုံး advisory အပ်ဒိတ်လုပ်ရာတွင် HTTP
`429 Too Many Requests`ကို ပြန်ပေးခဲ့သည်။ သီးခြားတောင်းဆိုမှုတစ်ခုသည် `registry.npmjs.org` မအောင်မြင်ခဲ့ပါ
၎င်း၏ TLS handshake; TLS အတည်ပြုခြင်းကို ပိတ်ထားခြင်း မရှိပါ။ ယခင်က အောင်မြင်ခဲ့သော
audit တွင် တွေ့ရှိချက် သုညခု ပြန်ပေးခဲ့သော်လည်း မအောင်မြင်သော အပ်ဒိတ်နှစ်ခုစလုံးသည် သန့်ရှင်းသော audit မဟုတ်ပါ။

## စမ်းသပ်မှုများတွင် ပါဝင်သည့်အရာများ

resource server သည် စမ်းသပ်မှုများနှင့် ပုံမှန်စတင်မှုတို့တွင် တူညီသော application factory နှင့် JWT verifier ကို အသုံးပြုသည်။
ထုတ်လုပ်ရေးတွင် authentication ကို ကျော်လွှားနိုင်သည့် နည်းလမ်း မရှိပါ။
သီးခြားခွဲထားသော issuer သည် `test/` အောက်တွင်သာ ရှိပြီး fixture တစ်ခုစီအတွက် signing
key အသစ်များကို ထုတ်ပေးသည်။

- တကယ့် HTTP `server/discover`, `tools/list`နှင့် နှစ်ခုစလုံး `tools/call`
  လုပ်ဆောင်ချက်များ၊ ခေတ်မီ request metadata နှင့် ထပ်တူပြထားသော header များ။
- `resultType: "complete"`၊ သီးသန့် discovery/စာရင်း cache hint များ၊ မပံ့ပိုးသော
  version `-32022`၊ legacy initialization ကို ငြင်းပယ်ခြင်းနှင့် `405` အတွက်
  session ပုံစံ GET/DELETE လုပ်ဆောင်ချက်များ။
- JWT အတည်ပြုခြင်း၊ authorization မရှိခြင်းနှင့် ပုံစံမမှန်ခြင်း၊ သက်တမ်းကုန်ဆုံးခြင်း၊ issuer၊
  audience၊ client identity၊ scope၊ Host နှင့် Origin အပြုအမူများ။
- `403 insufficient_scope` ဖော်ထုတ်ရှာဖွေနိုင်သော scope challenge ဖြင့်
  `greet` လုပ်ဆောင်သည်; `registration-info` အတည်ပြုပြီးသော ခေါ်ဆိုသူများအတွက် ဆက်လက်ရရှိနိုင်သည်။
- resource indicator များပါဝင်သည့် တရားဝင် SDK S256 authorization-code လဲလှယ်မှု။
  စမ်းသပ် issuer သည် code ကို ၎င်း၏ challenge၊ client၊ redirect URI
  နှင့် resource တို့နှင့် ချိတ်ဆက်ပြီး resource server က လက်ခံသည့် တကယ့် JWT ကို ထုတ်ပေးသည်။
- လဲလှယ်မှုမပြုမီ RFC 9207 issuer စစ်ဆေးခြင်း၊ issuer ကို တိတိကျကျ နှိုင်းယှဉ်ခြင်းနှင့်
  အခြား authorization server ကို ရွေးချယ်ရာတွင် issuer key အလိုက် မှတ်ပုံတင်ထားခြင်း။
- DCR တောင်းဆိုမှု/တုံ့ပြန်မှု လိုက်ဖက်ညီမှု၊ CIMD identifier/document ပုံစံနှင့်
  ဝန်ဆောင်မှုချို့ယွင်းမှုများကို authentication
  အောင်မြင်မှု သို့မဟုတ် မမှန်ကန်သော user token သို့ ပြောင်းမည့်အစား error များအဖြစ် ထိန်းသိမ်းခြင်း။

ဤနမူနာတွင် resources၊ prompts၊ subscriptions၊ application state handles သို့မဟုတ် MRTR
အပြန်အလှန်လုပ်ဆောင်မှုများကို ကြော်ငြာထားခြင်း မရှိပါ။ ၎င်းတို့၏ လုံခြုံရေးလိုအပ်ချက်များကို
သင်ခန်းစာများတွင် ရှင်းပြထားပြီး စမ်းသပ်မှုဖြင့် အကောင်အထည်ဖော်ပြီးဖြစ်သည်ဟု မဖော်ပြပါ။

## စာရွက်စာတမ်းနှင့် လွှမ်းခြုံမှုကန့်သတ်ချက်များ

အင်္ဂလိပ်ဘာသာ လုံခြုံရေးသင်ခန်းစာ ခြောက်ခုစလုံးနှင့် နမူနာ README တွင် ပစ်မှတ်
revision နှင့် လက်ရှိ authorization/လုံခြုံရေးရင်းမြစ်များကို ဖော်ပြထားသည်။ ပေးထားသော reference
လင့်ခ်ပြင်ဆင်ချက်များလည်း ပါဝင်သည်။ ဘာသာပြန်ချက်များနှင့် ဘာသာပြန်ထားသော ပုံများကို မပြောင်းလဲထားပါ;
ဘာသာပြန်လုပ်ငန်းစဉ်သည် ၎င်းတို့ကို ဤအင်္ဂလိပ်ရင်းမြစ်များမှ ပြန်လည်ထုတ်လုပ်ရမည်။

နှိုင်းယှဉ်သည့်နေရာနှင့် ဆက်စပ်သော ဘာသာပြန်ရင်းမြစ်များ `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

သတ်မှတ်ထားသော Markdown lint စစ်ဆေးမှုသည် ပုံမှန်အတိုင်း **မအောင်မြင်သေးပါ** ရှိပြီးသား format ပြဿနာများကြောင့်-
မူလစာရွက်စာတမ်း ခုနစ်ခုတွင် တွေ့ရှိချက် 659 ခုရှိပြီး မပြောင်းလဲထားသော security baseline တွင် 666 ခုရှိသည်။
line length ကို ဖယ်ထုတ်ပြီး သီးခြားနှိုင်းယှဉ်ရာတွင်
တွေ့ရှိချက် 272 ခုနှင့် 278 ခု အသီးသီးရှိသည်။ ရွှေ့ပြောင်းမှုက lint
ရလဒ်သန့်ရှင်းသည်ဟု မဆိုထားသလို repository တစ်ခုလုံး၏ lint စည်းမျဉ်းများကိုလည်း ပိတ်ထားခြင်း မရှိပါ။

သတ်မှတ်ထားသော Markdown link စစ်ဆေးမှုတွင် local file link 37 ခုစလုံးကို ဖြေရှင်းနိုင်ခဲ့ပြီး
request-model anchor အသစ်များကိုလည်း စစ်ဆေးခဲ့သည်။ ထူးခြားသော ပြင်ပ URL 77 ခုအနက် 75 ခုက
အောင်မြင်စွာ တုံ့ပြန်ခဲ့သည်။ ISO 27001 စာမျက်နှာက HTTP 403 ပြန်ပေးခဲ့ပြီး Microsoft
Tech Community API Management ဆောင်းပါးက HTTP 400 ပြန်ပေးခဲ့သည်; နှစ်ခုစလုံးကို
**အတည်မပြုနိုင်ပါ**, ပျက်နေသည်ဟု အတည်မပြုထားသလို အောင်မြင်သည်ဟုလည်း တိတ်တဆိတ် ရေတွက်မထားပါ။
Raw HTML link များ၊ code block အတွင်းရှိ URL များနှင့် မသက်ဆိုင်သော anchor များကို
ဤစစ်ဆေးမှုတွင် မထည့်သွင်းခဲ့ပါ။

OAuth စမ်းသပ်မှုများတွင် loopback issuer ကို အသုံးပြု၍ သဘောတူခွင့်ပြုမှုနှင့် redirect များကို အတုယူထားသည်။
၎င်းတို့သည် တကယ့် identity-provider/browser စမ်းသပ်မှု မဟုတ်ပါ။ အများမြင်နိုင်သော HTTPS CIMD
hosting နှင့် fetching၊ အသုံးပြုသူ၏ တကယ့်သဘောတူခွင့်ပြုမှု၊ provider dashboard ဆက်တင်များ၊
refresh-token မူဝါဒ၊ cloud deployment နှင့် production SSRF/egress
ထိန်းချုပ်မှုတို့ကို **အတည်မပြုနိုင်သေးပါ**. ထိန်းသိမ်းအဆင့်မြှင့်တင်နေသော authorization provider ကို အသုံးပြုပြီး
အသုံးချပါ [လက်ရှိ authorization][auth] နှင့် [လုံခြုံရေးလမ်းညွှန်ချက်များကို][security]
ဖြန့်ချိအသုံးမပြုမီ။

dependency audit သည် အချိန်တစ်ခုတွင် package manager က ထုတ်ပေးသောရလဒ်သာဖြစ်ပြီး
လုံခြုံရေးရှင်းလင်းချက်၊ GitHub alert များကို ဖြေရှင်းပြီးကြောင်း သို့မဟုတ် tool
တိုင်း၏ အပြုအမူကို audit လုပ်ပြီးကြောင်း မဟုတ်ပါ။ မူရင်း alert မှတ်တမ်းများနှင့် သီးသန့် audit ဒေတာများကို
ဤအများပြည်သူဖတ်ရှုနိုင်သော အစီရင်ခံစာတွင် မထည့်သွင်းထားပါ။

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# MCP သင်ရိုးညွှန်းတမ်း အတည်ပြုစစ်ဆေးမှု

> **သမိုင်းဝင် အခြေခံအခြေအနေ၊ ၂၀၂၆ ဒီဇင်ဘာ ၂:** ဤတစ်စိတ်တစ်ပိုင်း အစီရင်ခံစာတွင်
> မူရင်း စစ်ဆေးမှုမှတ်တမ်းများနှင့် နမူနာရလဒ်များကို ထိန်းသိမ်းထားသည်။ ၎င်းသည် လက်ရှိ migration
> အခြေအနေအစီရင်ခံစာ သို့မဟုတ် လုံခြုံရေးအတည်ပြုချက် မဟုတ်ပါ။ ကြည့်ရန်
> [ပြင်ဆင်မှုအစီရင်ခံစာ](./REMEDIATION_REPORT.md) နောက်ဆက်တွဲ ပြောင်းလဲမှုများ၊ လက်ရှိ
> အတည်ပြုစစ်ဆေးမှု လွှမ်းခြုံမှုနှင့် ကျန်ရှိနေသော အတားအဆီးများအတွက်။ ထိုတွဲဖက်အစီရင်ခံစာကို
> သီးခြားပေးပို့ထားပြီး [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> ၎င်း၏ ဆက်စပ်လင့်ခ်ကို အသုံးပြုရန် ထို PR ကို ပေါင်းစည်းထားရမည်။
>
> **ပြင်ဆင်ချက်၊ ဒီဇင်ဘာ ၃၊ ၂၀၂၆:** ပူးပေါင်းစစ်ဆေးမှုတွင်
> မှတ်တမ်းတစ်ခုချင်းစီ၏ အမှန်တကယ်အခြေအနေကို စစ်ဆေးရာ ၁၈၅-မှတ်တမ်း export နှစ်ခုစလုံးတွင်
> **ဖွင့်ထားသော သတိပေးချက် ၁၈၄ ခု** (အရေးကြီးအဆင့် ၂၁ ခု၊ မြင့်အဆင့် ၄၅ ခု၊ အလတ်စားအဆင့် ၉၆ ခု၊ နိမ့်အဆင့် ၂၂ ခု) နှင့် အလတ်စားအဆင့်
> သတိပေးချက်တစ်ခုကို ဤစစ်ဆေးမှုမတိုင်မီ အောက်တိုဘာ ၂၃ ရက်တွင် ပြင်ဆင်ပြီးသားဖြစ်ကြောင်း တွေ့ရှိခဲ့သည်။ သီးခြား
> စာမျက်နှာခွဲထားသည့် query က ဤအခြေအနေများကို အတည်ပြုခဲ့သည်။ ၁၈၄ ခုဟူသော push banner သည်
> မှန်ကန်သည်။ ပြန်ရရှိသော မှတ်တမ်း ၁၈၅ ခုသည် ဖွင့်ထားသော သတိပေးချက် ၁၈၅ ခုဟု မဆိုလိုပါ။ အသက်ဝင်စွာ ပိတ်သိမ်းမှုကို
> အဆိုပြုထားသော patch များအတွက် ထည့်တွက်ထားခြင်းမရှိပါ။ မူရင်းအရေအတွက်များကို အောက်တွင်
> သမိုင်းဝင်အစီရင်ခံချက်အဖြစ်သာ ထိန်းသိမ်းထားပြီး လက်ရှိအခြေအနေ စုစုပေါင်းအဖြစ် ပြင်ဆင်မထားပါ။ ကြည့်ရန်
> [ပြင်ဆင်မှုအစီရင်ခံစာ](./REMEDIATION_REPORT.md) နောက်ဆုံးစာရင်းညှိမှုအတွက်။
> ပယ်ချထားသော Dependabot
> သတိပေးချက်များ၊ ဖွင့်ထားသော code-scanning သတိပေးချက်များနှင့် repository အကြံပြုချက်များအားလုံးတွင်
> သုညခု ပြန်ရရှိခဲ့သည်။ ဤအရေအတွက်များက scanner လွှမ်းခြုံမှုရှိကြောင်း မသက်သေပြပါ။ Secret scanning က
> HTTP 404 ပြန်ပေးပြီး လုံခြုံရေးဆက်တင်များက HTTP 403/404 ပြန်ပေးခဲ့သဖြင့် ၎င်းတို့
> သည် **အတည်မပြုရသေး**. ဖွင့်ထားသော PR များရှိ patch များသည် အသက်ဝင်သော သတိပေးချက်ပိတ်သိမ်းမှု မဟုတ်ပါ။

## အနှစ်ချုပ်

**အခြေအနေ- တစ်စိတ်တစ်ပိုင်းသာ၊ လုံခြုံရေးအတည်ပြုချက် မဟုတ်ပါ.** ဤစစ်ဆေးမှုကို စတင်ခဲ့သည့်အချိန်မှာ
`main` တွင် `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` ဒီဇင်ဘာ ၂ ရက်က၊
2026. ထုတ်လုပ်ထားသော ဘာသာပြန်များနှင့် ဘာသာပြန်ထားသော ပုံများကို ဖယ်ထုတ်ထားသည်။
ပြင်ဆင်မှုဖော်ပြချက်များသည် ပြင်ဆင်ထားသော pull request များကို ရည်ညွှန်းပြီး၊ ပြီးသား
ပေါင်းစည်းထားသော ပြောင်းလဲမှုများကို မရည်ညွှန်းပါ။ `main`.

လက်ရှိ သတ်မှတ်ချက်မှာ **2026-07-28**. စမ်းသပ်ထားသော ဥပမာအချို့
သည် ထို revision ကို အသုံးပြုထားသည်။ စမ်းသပ်ထားသော JavaScript/TypeScript server ရှစ်ခုသည် ယခုတိုင်
2025-11-25 ကို ညှိနှိုင်းအသုံးပြုနေဆဲဖြစ်သည်။ ၎င်းတို့သည် ယခင်ဗားရှင်းနှင့် ကိုက်ညီမှုရှိစေရန် ဥပမာများဖြစ်ပြီး လက်ရှိ protocol
အကောင်အထည်ဖော်မှုများ မဟုတ်ပါ။

GitHub စာမျက်နှာခွဲထားသော snapshot နှစ်ခုစလုံးတွင် **ဖွင့်ထားသော Dependabot သတိပေးချက် ၁၈၅ ခု**.
မည်သည့်သတိပေးချက်ကိုမျှ ပယ်ချခြင်းမရှိ၊ pull request များကို ပေါင်းစည်းခြင်းမရှိ၊ လျှို့ဝှက်ကုဒ်ကိုလည်း
ပြောင်းလဲခြင်းမရှိပါ။ Secret scanning ကို ဝင်ရောက်မရခဲ့ပါ။ code-scanning သတိပေးချက်အလွတ်
တုံ့ပြန်မှုက CodeQL သည် repository ကို လွှမ်းခြုံစစ်ဆေးကြောင်း မသက်သေပြပါ။

| ပြင်းထန်မှု | မပြင်ဆင်မီ အသက်ဝင် | ပြင်ဆင်ပြီးနောက် အသက်ဝင် | မူလအကွာအဝေးအပြင်ဘက်သို့ ဒေသတွင်းတွင် အသစ်ရောက်ရှိ | စစ်ဆေးထားသော main တွင် ယခင်ကတည်းက ရှင်းလင်းပြီး | ဒေသတွင်းတွင် သက်ရောက်မှုရှိနေဆဲ သို့မဟုတ် အဆင့်မြှင့်မထား |
|---|---:|---:|---:|---:|---:|
| အရေးကြီး | 21 | 21 | 4 | 2 | 15 |
| မြင့် | 45 | 45 | 36 | 0 | 9 |
| အလတ်စား | 97 | 97 | 89 | 1 | 7 |
| နိမ့် | 22 | 22 | 20 | 0 | 2 |
| စုစုပေါင်း | 185 | 185 | 149 | 3 | 33 |

ဤအရာများသည် **သတိပေးချက်ဖြစ်ရပ် အရေအတွက်များ**, ဖြစ်ပြီး ထူးခြားသည့် အားနည်းချက်အရေအတွက် မဟုတ်ပါ။ ဒေသတွင်း
အကွာအဝေးနှိုင်းယှဉ်မှုများသည် GitHub ပေါ်တွင် ဖြေရှင်းပြီးကြောင်း၊ အကြံပြုချက်အားလုံးကို အသစ်ပြန်လည်
စစ်ဆေးကြောင်း သို့မဟုတ် အမြတ်ထုတ်နိုင်ကြောင်း သက်သေမပြပါ။ ထိန်းသိမ်းသူများက သက်ဆိုင်ရာ ပြောင်းလဲမှုများကို ပေါင်းစည်းပြီး GitHub က
သတိပေးချက်များကို ပြန်လည်တွက်ချက်သည့်အချိန်အထိ GitHub အရေအတွက်များ မပြောင်းလဲပါ။

ကန့်သတ်ဝင်ရောက်ခွင့်ရှိသော တွဲဖက်အစီရင်ခံစာတွင် ၁၈၅-တန်းပါ သတိပေးချက်စာရင်း၊ မူရင်း
နှင့် နောက်ဆုံးဗားရှင်းနှိုင်းယှဉ်ချက်များ၊ အကြံပြုချက်အမှတ်အသားများ၊ ပြင်ဆင်မှုအုပ်စုများ၊ တစ်ခုချင်းစီ၏
အတားအဆီးများနှင့် စာရင်းအပြည့်အစုံ ပါဝင်သည်။ စစ်မှန်ကြောင်းအထောက်အထားပါသော မူရင်းသတိပေးချက် export များနှင့်
လျှို့ဝှက်ကုဒ်စစ်ဆေးမှုမှ အနီရောင်ဖျောက်ထားသော ကိုက်ညီမှုများကို ရည်ရွယ်ချက်ရှိရှိ **ဤ
အများပြည်သူကြည့်ရှုနိုင်သော repository**, တွင် [SECURITY.md](./SECURITY.md).
နှင့်အညီ commit မလုပ်ထားပါ။ တွဲဖက်အစီရင်ခံစာနှင့် command အထောက်အထားများကို စစ်ဆေးမှု session နှင့်အတူ သိမ်းဆည်းထားသည်။

## အခြေခံအချက်အလက်

တရားဝင်ရင်းမြစ်များကို စစ်ဆေးခဲ့သည့်နေ့မှာ **2026-12-02 UTC**. Package ဗားရှင်းသည်
protocol ဗားရှင်းမဟုတ်သကဲ့သို့၊ release ကြေညာချက်တစ်ခုက နမူနာတစ်ခု build အောင်မြင်ကြောင်း သက်သေမပြပါ။

| အစိတ်အပိုင်း | နောက်ဆုံး တွေ့ရှိထားသော တည်ငြိမ်ဗားရှင်း | ရင်းမြစ်နှင့် အရည်အချင်းသတ်မှတ်ချက် |
|---|---|---|
| MCP သတ်မှတ်ချက် | 2026-07-28 | [သတ်မှတ်ချက်](https://modelcontextprotocol.io/specification), [ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [ပြောင်းလဲမှုမှတ်တမ်း](https://modelcontextprotocol.io/specification/2026-07-28/changelog). စာမျက်နှာခွဲထားသော release မှတ်တမ်းအပြည့်အစုံတွင် ပိုမိုသစ်သော release သို့မဟုတ် RC မရှိပါ။ 2026-07-28-RC သည် နောက်ဆုံး release မတိုင်မီဖြစ်သည်။ |
| Python `mcp` | 2.3.0 | [တရားဝင်ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 သို့မဟုတ် နောက်ပိုင်း။ |
| TypeScript ခွဲထုတ်ထားသော SDK | 2.4.0 | [တရားဝင်ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client၊ server၊ core နှင့် server-legacy တို့သည် သီးခြား package များဖြစ်သည်။ Node adapter ထုတ်ဝေမှုမှာ 2.1.2 ဖြစ်သည်။ |
| TypeScript တစ်စုတစ်စည်းတည်း SDK `@modelcontextprotocol/sdk` | 1.32.2 | [တရားဝင်ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). မရှိသော monolithic SDK 2.4.0 ကို မတပ်ဆင်ပါနှင့်။ |
| C# `ModelContextProtocol` | 2.4.0 | [တရားဝင်ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). ဤနေရာတွင် runtime လုပ်ဆောင်မှုကို အတည်မပြုရသေးပါ။ |
| Java SDK | 2.2.0 | [တရားဝင်ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [တရားဝင်ထုတ်ဝေမှု](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI နှင့် အောက်ခံ Java SDK တို့၏ ဗားရှင်းနံပါတ်များ မတူညီပါ။ |
| Rust `rmcp` | 3.12.1 | [တရားဝင်ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | မတွေ့ရှိ | စစ်ဆေးထားသော အင်္ဂလိပ်ဘာသာ module များတွင် ခြေရာခံထားသည့် Go dependency manifest မတွေ့ရှိပါ။ |
| MCP Inspector | 2.17.0 ထုတ်ဝေမှု | [တရားဝင်ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). စီစဉ်သတ်မှတ်ထားသော npm mirror က 2.16.0 ဟု ပြသခဲ့သည်။ ထုတ်ဝေမှုတူညီမှုနှင့် Inspector 2.17.0 လုပ်ဆောင်မှုကို **အတည်မပြုရသေး**. |
| ခွင့်ပြုချက် | 2026-07-28 | [တရားဝင်ခွင့်ပြုချက်ဆိုင်ရာ လိုအပ်ချက်များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| လုံခြုံရေး အကောင်းဆုံးကျင့်ထုံးများ | 2026-07-28 | [တရားဝင်လုံခြုံရေး လမ်းညွှန်ချက်](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## သတိပေးချက်စာရင်း

ကန့်သတ်ဝင်ရောက်ခွင့်ရှိသော စာရင်းတွင် အသက်ဝင်သော သတိပေးချက်တစ်ခုစီအတွက် တစ်တန်းစီပါဝင်ပြီး ရင်းမြစ်၊
နံပါတ်၊ GHSA/CVE၊ ပြင်းထန်မှုနှင့် ပေးထားသော CVSS အမှတ်၊ package၊ ecosystem၊ manifest၊
module၊ သက်ရောက်သည့် အကွာအဝေး၊ patch ထည့်ထားသော ဗားရှင်း၊ dependency ဆက်နွယ်မှုနှင့် အကျုံးဝင်မှု၊
Dependabot PR၊ UTC ရက်ဖြင့် သက်တမ်း၊ အခြေခံဗားရှင်းများ၊ နောက်ဆုံးဗားရှင်းများနှင့် ဆုံးဖြတ်ချက်တို့ ပါဝင်သည်။
ပျောက်ဆုံးနေသော အကွက်များကို **အတည်မပြုရသေး**, ဟု သတ်မှတ်ထားပြီး ခန့်မှန်းဖြည့်သွင်းမထားပါ။

Export တွင် ဖွင့်ထားသောနှင့် ပယ်ချထားသော Dependabot သတိပေးချက်များ၏ စာမျက်နှာအားလုံး၊ ဖွင့်ထားသော
code-scanning သတိပေးချက်များနှင့် repository အကြံပြုချက်များ ပါဝင်သည်။ Snapshot နှစ်ခုစလုံးမှ ရလဒ်မှာ-

| ရင်းမြစ် | တွေ့ရှိသောရလဒ် |
|---|---|
| ဖွင့်ထားသော Dependabot သတိပေးချက်များ | ၁၈၅ ခု- npm ၁၇၉ ခု၊ pip ၂ ခု၊ Rust ၄ ခု |
| ပယ်ချထားသော Dependabot သတိပေးချက်များ | 0 |
| ဖွင့်ထားသော code-scanning သတိပေးချက်များ | ၀ ခု၊ scanner ဖွင့်ထားမှုနှင့် ဘာသာစကားလွှမ်းခြုံမှုကို အတည်မပြုရသေး |
| ဖွင့်ထားသော secret-scanning သတိပေးချက်များ | **အတည်မပြုရသေး- HTTP 404**, ပိတ်ထားခြင်း သို့မဟုတ် ဝင်ရောက်မရခြင်း |
| Repository လုံခြုံရေးအကြံပြုချက်များ | 0 |
| ဖွင့်ထားသော Dependabot PR များ | ၀ ခု၊ ပြန်လည်သုံးသပ်ရန် သို့မဟုတ် ပေါင်းစည်းရန် Dependabot PR မရှိပါ |

အသက်ဝင်သော သတိပေးချက် သုံးခုသည် စစ်ဆေးထားသော `main` lockfile များနှင့် နှိုင်းယှဉ်လျှင် ခေတ်နောက်ကျနေသည်။
ကန့်သတ်ဝင်ရောက်ခွင့်ရှိသော နောက်ဆက်တွဲတွင် တိကျသောအထောက်အထားများကို မှတ်တမ်းတင်ထားပြီး၊
ပယ်ချရန် `inaccurate` မစဉ်းစားမီ ပြန်လည်တွက်ချက်ရန် အကြံပြုထားသည်။ ၎င်းတို့ကို ဤပြင်ဆင်မှုများအတွက် အကျိုးရလဒ်အဖြစ် မထည့်တွက်ပါ။
မဖြေရှင်းရသေးသော အခြားအုပ်စုများတွင် တာဝန်ခံရာထူး၊ တိကျသောအတားအဆီးနှင့်
ယာယီလျှော့ချရေးနည်းလမ်း သတ်မှတ်ထားသည်။ repository က တစ်ဦးချင်းတာဝန်ခံကို သတ်မှတ်ထားခြင်းမရှိပါ။

### ပြင်ဆင်ရန် အသင့်ပြုလုပ်ထားသော pull request များ

| အကျုံးဝင်မှု | Pull request | မူလသတိပေးချက်ဖြစ်ရပ်များအနက် အသစ်ဖြေရှင်းပေးထားသည့် အရေအတွက် | ကန့်သတ်ချက်များ |
|---|---|---:|---|
| Module 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | auth စမ်းသပ်မှု ၁၂ ခုစလုံး အောင်မြင်သည်။ ၎င်းသည် npm-audit အားလုံးရှင်းလင်းသည်ဟူသော အဆိုမဟုတ်ပါ။ |
| Module 03 npm နှင့် calculator များ | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | နေရာဖြည့်စမ်းသပ်မှု command နှစ်ခု မအောင်မြင်ပါ။ basic-host ကို သန့်ရှင်းစွာ တပ်ဆင်ခြင်းမှာ ပိတ်ဆို့နေပြီး၊ legacy SDK migration မပြီးသေးပါ။ |
| Module 10 lab lock များ | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | ပြင်ဆင်ပြီးသားဖြစ်သော်လည်း မူမဲ့ကျန်နေသော lock entry နှစ်ခုကိုလည်း ဖယ်ရှားခဲ့သည်။ ပြင်ပ Git/desktop လုပ်ဆောင်ချက်များကို မလုပ်ဆောင်ခဲ့ပါ။ |

Native package-manager resolution ကို အသုံးပြုခဲ့သည်။ မပြောင်းလဲသော npm artifact များ၏ ရှိပြီးသား SHA512 integrity တန်ဖိုးများကို
ထိန်းသိမ်းထားသည်။ Python lock များတွင် မူလ
အများပြည်သူသုံး artifact URL များနှင့် hash များကို ထိန်းသိမ်းထားပြီး၊ ၎င်းတို့၏ dependency graph များသည် native `uv`
ပြန်လည်ထုတ်လုပ်မှုနှင့် ကိုက်ညီသည်။ mirror သီးသန့် registry URL များကို ရည်ရွယ်ချက်ရှိရှိ ထည့်သွင်းမထားပါ။
Module 04 တွင် dependency အရေအတွက် အသားတင်ပြောင်းလဲမှုမရှိပါ။ ကြိုးစားခဲ့သော update သည်
ကျန်ရှိနေသော သတိပေးချက်များကို မဖြေရှင်းနိုင်ခဲ့ပါ။

## စာရင်းအင်း

တည်ငြိမ်စာရင်းတွင် **နမူနာဖြစ်နိုင်ခြေရှိသော root ၇၇ ခု/lab** နှင့် **46
dependency manifest များ** ကို module 00 မှ 12 အထိ စုစည်းထားသည်။ အချို့ root များသည် စုစည်းသင်ခန်းစာများ သို့မဟုတ် ထည့်သွင်းကုဒ်
lab များဖြစ်သည်။ ၎င်းသည် သီးခြားလုပ်ဆောင်နိုင်သော အပလီကေးရှင်း ၇၇ ခုရှိကြောင်း
သို့မဟုတ် code fence အတွင်းရှိ snippet အားလုံးကို အပြည့်အစုံစာရင်းပြုစုထားကြောင်း ဆိုလိုခြင်းမဟုတ်ပါ။

<!-- audit:inventory-summary -->

| တွေ့ရှိသောအမျိုးအစား | ဖြစ်နိုင်သော root များ |
|---|---|
| C# | 10 |
| C#, Java၊ Python၊ Rust၊ TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/ထည့်သွင်းထားသော snippet များ | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

ကန့်သတ်ဝင်ရောက်ခွင့်ရှိသော စာရင်းတွင် တောင်းဆိုထားသော root တစ်ခုချင်းစီအလိုက် အကွက်များ ပါဝင်သည်- module၊ လမ်းကြောင်း၊
ဘာသာစကား၊ သတ်မှတ်ထားသော runtime၊ MCP SDK ကြေညာချက်နှင့် ရရှိနိုင်ပါက ဖြေရှင်းထားသောဗားရှင်း၊
ဖော်ပြထားသည့်နှင့် တွေ့ရှိထားသည့် protocol ဗားရှင်းများ၊ transport လက္ခဏာများ၊ auth
ပြန်လည်စစ်ဆေးမှုအခြေအနေ၊ စမ်းသပ်မှုတွေ့ရှိမှု၊ README/လုပ်ဆောင်ရန်အဆင့် ပြန်လည်သုံးသပ်မှုအခြေအနေနှင့် ပြင်းထန်မှုအလိုက် သတိပေးချက်အရေအတွက်တို့ ဖြစ်သည်။
သော့ချက်စာလုံး ကိုက်ညီမှုများသည် ခွင့်ပြုချက်
သို့မဟုတ် transport အပြုအမူ မှန်ကန်ကြောင်း သက်သေမဟုတ်ကြောင်း အတိအလင်းဖော်ပြထားသည်။

### ဗားရှင်းသတ်မှတ်ချက်များနှင့် ကိုက်ညီမှုဆိုင်ရာ ဆုံးဖြတ်ချက်များ

- auth နမူနာရှိ လက်ရှိ modular TypeScript package များသည် SDK 2.4.0 သို့ ဖြေရှင်းရောက်ရှိပြီး၊
  ၎င်း၏ manifest အကွာအဝေးများသည် ထိုတည်ငြိမ်ဗားရှင်းလိုင်းနှင့် ကိုက်ညီသည်။
- စမ်းသပ်ထားသော monolithic SDK 1.x ဥပမာများသည် legacy ဖြစ်နေဆဲဖြစ်သည်။
  import၊ API၊ manifest၊ client နှင့် protocol စစ်ဆေးမှုများကို တစ်ပြိုင်နက်တည်း မပြောင်းလဲမချင်း ၎င်းတို့၏
  အညွှန်းများကို ထိန်းသိမ်းပါ။ TypeScript build အောင်မြင်ရုံဖြင့် မလုံလောက်ပါ။
- case-study Python `<2` အမြင့်ဆုံးကန့်သတ်ချက်သည် Chainlit/Semantic Kernel
  ကိုက်ညီမှုကို ကာကွယ်ပေးသည်။ ကန့်သတ်ချက်အသစ်ဖြင့် dependency resolution ကို စမ်းသပ်ရာ အောင်မြင်ခဲ့သည် `pip-audit`.
  ပေါင်းစည်းမှုကို စမ်းသပ်ခြင်းမရှိဘဲ ကန့်သတ်ချက်ကို ဖယ်ရှားခြင်းသည် **အတည်မပြုရသေး**.
- Rust `rmcp` 2.1.0 ကြေညာချက်များသည် တည်ငြိမ်သော 3.12.1 ထက် နောက်ကျနေသည်။ Spring
  AI 2.0.2 ကို အသုံးပြုသော Java ဥပမာများသည် 2.1.0 ထက် နောက်ကျနေသည်။ ထိုကန့်သတ်ချက်များအောက်ရှိ ကိုက်ညီမှုနှင့် ပြင်ဆင်မှုတို့သည်
  မရှိသော toolchain များ လိုအပ်သည်။ မစမ်းသပ်ရသေးသော major အဆင့်မြှင့်တင်မှုကို မလုပ်ဆောင်ခဲ့ပါ။
- C# 2.4.0 ရှိ ကြေညာချက်များသည် တွေ့ရှိထားသော SDK အခြေခံဗားရှင်းနှင့် ကိုက်ညီသော်လည်း package restore၊
  build၊ စမ်းသပ်မှုနှင့် protocol လုပ်ဆောင်မှုတို့ကို **အတည်မပြုရသေး**.
- Inspector dependency များတွင် ဗားရှင်းဟောင်းနှင့် prerelease SDK အစိတ်အပိုင်းများ ပါဝင်သည်။
  mirror ကွာခြားချက်ကြောင့် နောက်ဆုံး Inspector ကို တပ်ဆင်ထားကြောင်း အတည်မပြုနိုင်ပါ။

ကန့်သတ်ဝင်ရောက်ခွင့်ရှိသော နောက်ဆက်တွဲတွင် ရင်းမြစ်လိုင်း ဗားရှင်းသတ်မှတ်ချက်ညွှန်းကိန်းနှင့် ဆုံးဖြတ်ချက်များ ပါဝင်သည်။
စာသားအတွင်း ဖော်ပြချက်များကို dependency ကန့်သတ်ချက်အဖြစ် အလိုအလျောက် မသတ်မှတ်ပါ။

## သတ်မှတ်ချက်နှင့် ကိုက်ညီမှု

အောက်ပါအခြေအနေများသည် **ကိုးကားထားသော အထောက်အထား**, နှင့်သာ သက်ဆိုင်ပြီး
repository ရှိ နေရာတိုင်းနှင့် မသက်ဆိုင်ပါ။ မှန်ကန်သော documentation ရှိခြင်းသည် runtime ကိုက်ညီမှုနှင့် မတူပါ။

<!-- audit:conformance -->

| လိုအပ်ချက် | အကဲဖြတ်ချက် | ဖိုင်/လိုင်းအထောက်အထား | အရည်အချင်းသတ်မှတ်ချက် |
|---|---|---|---|
| Stateless core နှင့် request metadata | လမ်းညွှန်တွင် မှန်ကန်သည်။ legacy code ကျန်ရှိနေသေးသည် | `01-CoreConcepts/mcp-2026-07-28.md:73` | ခေတ်မီ Python discovery စစ်ဆေးမှု ၇ ခု အောင်မြင်ခဲ့သည်။ စမ်းသပ်ထားသော JS/TS target ၈ ခုသည် legacy handshake ကို အသုံးပြုနေဆဲဖြစ်သည်။ |
| Discovery နှင့် ဗားရှင်းအမှားများ | လမ်းညွှန်နှင့် စမ်းသပ်ထားသော ခေတ်မီ subset တွင် မှန်ကန်သည် | `01-CoreConcepts/mcp-2026-07-28.md:73` | Target ၇ ခုက ပံ့ပိုးမထားသော ဗားရှင်းအတွက် -32022 ဖြင့် ပယ်ချခဲ့သည်။ |
| Routing header များနှင့် ဖယ်ရှားထားသော GET/ပြန်လည်စတင်နိုင်မှု | လမ်းညွှန်တွင် မှန်ကန်သည်။ အခြား HTTP နမူနာများကို အတည်မပြုရသေး | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Auth HTTP စမ်းသပ်မှုများ အောင်မြင်သည်။ repository တစ်ခုလုံးအတွက် HTTP ကိုက်ညီမှု အတည်ပြုချက် မရှိပါ။ |
| MRTR input တောင်းဆိုမှုများနှင့် တုံ့ပြန်မှုများ | မှားယွင်းသော ဥပမာကို ပြင်ဆင်ခဲ့သည် | `01-CoreConcepts/mcp-2026-07-28.md:106` | ဥပမာတွင် ယခု method/params နှင့် object schema ကို အသုံးပြုထားသည်။ InputRequiredResult ကို MCP 2.3.0 type များနှင့် စစ်ဆေးအတည်ပြုခဲ့သည်။ |
| မဖြစ်မနေလိုအပ်သော resultType | ရှင်းလင်းချက် ပျောက်ဆုံးနေမှုကို ဖြည့်စွက်ခဲ့ပြီး၊ စမ်းသပ်ထားသော subset မှန်ကန်သည် | `01-CoreConcepts/mcp-2026-07-28.md:135` | တွေ့ရှိခဲ့သော ခေတ်မီ smoke response အားလုံးတွင် complete ပါဝင်သည်။ |
| ဖယ်ရှားထားသော ping နှင့် logging/setLevel | ရှင်းလင်းချက် ပျောက်ဆုံးနေမှုကို ဖြည့်စွက်ခဲ့သည် | `01-CoreConcepts/mcp-2026-07-28.md:151` | တောင်းဆိုမှုတစ်ခုချင်းစီ၏ log level ကို မှတ်တမ်းတင်ထားသည်။ ဤ method များ မရှိကြောင်းကို အပြည့်အစုံ မစမ်းသပ်ခဲ့ပါ။ |
| Tasks နှင့် extension များ | လမ်းညွှန်တွင် မှန်ကန်သည်။ လေ့လာရေးလမ်းညွှန် အညွှန်းများကို ပြင်ဆင်ခဲ့သည် | `01-CoreConcepts/mcp-2026-07-28.md:170` | စမ်းသပ်ဆဲ Tasks ပေါင်းစည်းမှုများကို အပြည့်အဝ မလုပ်ဆောင်ခဲ့ပါ။ |
| Cache အကွက်များနှင့် အစဉ်အတိုင်းဖြစ်သော စာရင်းများ | မပြည့်စုံသော ရှင်းလင်းချက်ကို ပြင်ဆင်ခဲ့သည်။ စမ်းသပ်ထားသော subset တွင် တွေ့ရှိခဲ့သည် | `01-CoreConcepts/mcp-2026-07-28.md:144` | Cache လုပ်နိုင်သော ခေတ်မီ smoke response များကို စစ်ဆေးခဲ့သည်။ ထပ်ခါတလဲလဲရရှိသော tool စာရင်းများသည် process တစ်ခုအတွင်း အစဉ်တူနေခဲ့သည်။ |
| ပျောက်ဆုံးနေသော resource အမှား -32602 | လမ်းညွှန်တွင် မှန်ကန်သည်။ runtime အမှားလွှမ်းခြုံမှုကို အတည်မပြုရသေး | `01-CoreConcepts/mcp-2026-07-28.md:225` | server တစ်ခုစီ၏ ပျောက်ဆုံးနေသော resource အခြေအနေခွဲကို စမ်းသပ်ခဲ့သည်ဟု မဆိုလိုပါ။ |
| 3.14 နမူနာယူခြင်း | မှန်ကန်သော deprecation အသိပေးချက်နှင့် အစားထိုးနည်း | `03-GettingStarted/14-sampling/README.md:4` | Provider ကို အခြေခံထားသော အစားထိုးခေါ်ဆိုမှုများကို credentials မရှိဘဲ UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်။ |
| 5.4 Roots | မှန်ကန်သော deprecation အသိပေးချက်နှင့် အစားထိုးနည်း | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Roots များသည် access-control ယန္တရားမဟုတ်ကြောင်း အတိအလင်းဖော်ပြထားသည်။ |
| 5.6 နမူနာယူခြင်း | မှန်ကန်သော deprecation အသိပေးချက်နှင့် အစားထိုးနည်း | `05-AdvancedTopics/mcp-sampling/README.md:4` | ချိန်ညှိခြင်း/provider နမူနာများကို အပြည့်အစုံ စမ်းသပ်ထားခြင်းမရှိပါ။ |
| ခေါ်ဆိုမှုများအကြား အတိအလင်းသတ်မှတ်ထားသော handles | လမ်းညွှန်တွင် မှန်ကန်စွာဖော်ပြထားပြီး authorization ဆိုင်ရာ ရှင်းလင်းချက် ထည့်သွင်းထားသည် | `01-CoreConcepts/mcp-2026-07-28.md:93` | Caller binding၊ လုပ်ဆောင်ချက်တစ်ခုချင်းစီအတွက် authorization၊ သက်တမ်းကုန်ဆုံးမှုနှင့် ရုပ်သိမ်းမှုတို့ကို မှတ်တမ်းတင်ထားသည်။ |
| Host/client/server/model ဝေါဟာရအသုံးအနှုန်းများ | နမူနာယူထားသော အဓိကအဓိပ္ပာယ်ဖွင့်ဆိုချက်များတွင် မှန်ကန်သော်လည်း၊ တစ်ကမ္ဘာလုံးဆိုင်ရာ ပြန်လည်သုံးသပ်မှုကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်။ | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Host တစ်ခုသည် client အစိတ်အပိုင်းများကို ဖန်တီးသည်။ model ၏ ရည်ရွယ်ချက်သည် MCP transport implementation တစ်ခုဖြစ်သည်ဟု သူ့ဘာသာသူ မဆိုလိုပါ။ |

<!-- /audit:conformance -->

Python target ခုနစ်ခုသည် 2026-07-28 discovery ကို လက်ခံခဲ့ပြီး မထောက်ပံ့သော
version ကို `-32022`ဖြင့် ပယ်ချခဲ့သည်။ JavaScript/TypeScript target ရှစ်ခုသည် legacy
တူညီသောနည်းလမ်းကို ညှိနှိုင်းအသုံးပြုခဲ့သည်။ ထပ်ခါတလဲလဲ `tools/list` တောင်းဆိုမှုများသည် စမ်းသပ်ထားသော process
တစ်ခုစီအတွင်း တည်ငြိမ်သော အစီအစဉ်ရှိခဲ့သည်။ ယင်းက instance များအကြား အစီအစဉ်တူညီမှု သို့မဟုတ်
conformance-suite အခြေအနေအားလုံးကို သက်သေမပြပါ။

## နမူနာရလဒ်များ

**PASS** အောက်တွင် ဖော်ပြထားသည်မှာ အမည်ပေးထားသော စစ်ဆေးမှု အောင်မြင်ခဲ့သည်ဟု ဆိုလိုပြီး၊ တောင်းဆိုထားသော
end-to-end အခြေအနေအားလုံး အောင်မြင်ခဲ့သည်ဟု မဆိုလိုပါ။ **FIXED** ပြန်လည်ဖြစ်ပွားစေစမ်းသပ်ပြီး ပြုပြင်ထားသော
ချို့ယွင်းချက်ကို ဖော်ပြသည်။ **FAIL** လုပ်ဆောင်ခဲ့သော စစ်ဆေးမှု မအောင်မြင်ကြောင်း **BLOCKED** ဆိုလိုသည်။ လိုအပ်သော
စမ်းသပ်လွှမ်းခြုံမှု မပြည့်စုံပါ။ Root တစ်ခုစီအတွက် matrix အပြည့်အစုံကို အောက်တွင် ဖော်ပြထားသည်။

<!-- audit:sample-results -->

| Root | လုပ်ဆောင်ခဲ့သော စစ်ဆေးမှုများ | အခြေအနေ | အရည်အချင်းသတ်မှတ်ချက် |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm bundle PASS | BLOCKED | Build/install စစ်ဆေးမှုများ အောင်မြင်ခဲ့သော်လည်း၊ နမူနာတစ်ခုလုံး၏/integration စမ်းသပ်လွှမ်းခြုံမှု မပြည့်စုံသေးပါ |
| `03-GettingStarted/01-first-server/solution/dotnet` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/01-first-server/solution/java` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `03-GettingStarted/01-first-server/solution/rust` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/01-first-server/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `03-GettingStarted/02-client` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/02-client/solution/dotnet` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/02-client/solution/java` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/02-client/solution/python` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/02-client/solution/rust` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/02-client/solution/server` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/02-client/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `03-GettingStarted/03-llm-client/solution/dotnet` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/03-llm-client/solution/java` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/03-llm-client/solution/python` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/03-llm-client/solution/rust` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/06-http-streaming/solution/python` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `03-GettingStarted/10-advanced/code/typescript` | npm bundle FAIL | FAIL | Build အောင်မြင်ခဲ့သော်လည်း ကြေညာထားသော test သည် မအောင်မြင်သော placeholder ဖြစ်သည် |
| `03-GettingStarted/11-simple-auth/code/basic/python` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm bundle PASS | BLOCKED | Build/install စစ်ဆေးမှုများ အောင်မြင်ခဲ့သော်လည်း၊ နမူနာတစ်ခုလုံး၏/integration စမ်းသပ်လွှမ်းခြုံမှု မပြည့်စုံသေးပါ |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm bundle PASS | BLOCKED | Build/install စစ်ဆေးမှုများ အောင်မြင်ခဲ့သော်လည်း၊ နမူနာတစ်ခုလုံး၏/integration စမ်းသပ်လွှမ်းခြုံမှု မပြည့်စုံသေးပါ |
| `03-GettingStarted/11-simple-auth/solution/python` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm bundle PASS | BLOCKED | Build/install စစ်ဆေးမှုများ အောင်မြင်ခဲ့သော်လည်း၊ နမူနာတစ်ခုလုံး၏/integration စမ်းသပ်လွှမ်းခြုံမှု မပြည့်စုံသေးပါ |
| `03-GettingStarted/14-sampling/code/python` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/14-sampling/solution/python` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm bundle FAIL | FAIL | Build အောင်မြင်ခဲ့သော်လည်း ကြေညာထားသော test သည် မအောင်မြင်သော placeholder ဖြစ်သည် |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm bundle FAIL | BLOCKED | လိုအပ်သော mirror artifact မရရှိနိုင်သဖြင့် clean install ကို ပိတ်ဆို့ထားသည် |
| `03-GettingStarted/samples/csharp/src` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/samples/java/calculator` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/samples/javascript` | npm bundle PASS; stdio PASS (2025-11-25) | FIXED | ပြန်လည်ဖြစ်ပွားစေစမ်းသပ်ထားသော stdout protocol ချို့ယွင်းမှုကို ပြုပြင်ပြီးဖြစ်သည်။ arithmetic နှင့် သုညဖြင့်စားခြင်း regression စမ်းသပ်မှု အောင်မြင်သည် |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28); pytest test ၂ ခုနှင့် တိုက်ရိုက် protocol/function စစ်ဆေးမှုများ PASS | PASS | Calculator stdio စစ်ဆေးမှုများ အောင်မြင်ခဲ့သည်၊ ယေဘုယျ conformance အသိအမှတ်ပြုလက်မှတ် မဟုတ်ပါ |
| `03-GettingStarted/samples/rust` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `03-GettingStarted/samples/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | FIXED | ပြန်လည်ဖြစ်ပွားစေစမ်းသပ်ထားသော stdout protocol ချို့ယွင်းမှုကို ပြုပြင်ပြီးဖြစ်သည်။ arithmetic နှင့် သုညဖြင့်စားခြင်း regression စမ်းသပ်မှု အောင်မြင်သည် |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `04-PracticalImplementation/samples/java/containerapp` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `04-PracticalImplementation/samples/javascript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `04-PracticalImplementation/samples/typescript` | npm bundle PASS; stdio PASS (2025-11-25) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `05-AdvancedTopics` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `05-AdvancedTopics/mcp-oauth2-demo` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `05-AdvancedTopics/web-search-mcp` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `08-BestPractices/reliability-sidecars/python` | unittest case ၆ ခု PASS | PASS | မှတ်တမ်းတင်ထားသော local reliability လေ့ကျင့်ခန်းကို စမ်းသပ်ခဲ့သည်။ hosted-service integration ရှိသည်ဟု မဆိုထားပါ |
| `09-CaseStudy/docs-mcp/solution/python` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | stdio smoke စမ်းသပ်မှု အောင်မြင်ခဲ့သော်လည်း README အပြည့်အစုံ၏/cloud/HTTP အတည်ပြုစမ်းသပ်မှု မဟုတ်ပါ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm bundle PASS | BLOCKED | Build/install စစ်ဆေးမှုများ အောင်မြင်ခဲ့သော်လည်း၊ နမူနာတစ်ခုလုံး၏/integration စမ်းသပ်လွှမ်းခြုံမှု မပြည့်စုံသေးပါ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | Discovery/mock weather စမ်းသပ်မှု အောင်မြင်ခဲ့သည်။ ပြင်ပ Git နှင့် VS Code tools များကို ရည်ရွယ်ချက်ရှိရှိ မခေါ်ယူခဲ့ပါ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm bundle PASS | BLOCKED | Build/install စစ်ဆေးမှုများ အောင်မြင်ခဲ့သော်လည်း၊ နမူနာတစ်ခုလုံး၏/integration စမ်းသပ်လွှမ်းခြုံမှု မပြည့်စုံသေးပါ |
| `11-MCPServerHandsOnLabs/00-Introduction` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/01-Architecture` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/02-Security` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/03-Setup` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/04-Database` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | runtime ကို UNVERIFIED အဖြစ် သတ်မှတ်ထားသည်၊ static inventory သာရှိသည် | BLOCKED | လိုအပ်သော README သာပါဝင်သည့် clean setup၊ runtime/tool calls သို့မဟုတ် integration များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/06-Tools` | အတည်မပြုရသေးသော runtime၊ static inventory သာ | ပိတ်ဆို့ထားသည် | လိုအပ်သော README သာပါဝင်သည့် သန့်ရှင်းသော setup၊ runtime/tool ခေါ်ဆိုမှုများ သို့မဟုတ် integrations များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | အတည်မပြုရသေးသော runtime၊ static inventory သာ | ပိတ်ဆို့ထားသည် | လိုအပ်သော README သာပါဝင်သည့် သန့်ရှင်းသော setup၊ runtime/tool ခေါ်ဆိုမှုများ သို့မဟုတ် integrations များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/08-Testing` | အတည်မပြုရသေးသော runtime၊ static inventory သာ | ပိတ်ဆို့ထားသည် | လိုအပ်သော README သာပါဝင်သည့် သန့်ရှင်းသော setup၊ runtime/tool ခေါ်ဆိုမှုများ သို့မဟုတ် integrations များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/09-VS-Code` | အတည်မပြုရသေးသော runtime၊ static inventory သာ | ပိတ်ဆို့ထားသည် | လိုအပ်သော README သာပါဝင်သည့် သန့်ရှင်းသော setup၊ runtime/tool ခေါ်ဆိုမှုများ သို့မဟုတ် integrations များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/10-Deployment` | အတည်မပြုရသေးသော runtime၊ static inventory သာ | ပိတ်ဆို့ထားသည် | လိုအပ်သော README သာပါဝင်သည့် သန့်ရှင်းသော setup၊ runtime/tool ခေါ်ဆိုမှုများ သို့မဟုတ် integrations များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/11-Monitoring` | အတည်မပြုရသေးသော runtime၊ static inventory သာ | ပိတ်ဆို့ထားသည် | လိုအပ်သော README သာပါဝင်သည့် သန့်ရှင်းသော setup၊ runtime/tool ခေါ်ဆိုမှုများ သို့မဟုတ် integrations များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | အတည်မပြုရသေးသော runtime၊ static inventory သာ | ပိတ်ဆို့ထားသည် | လိုအပ်သော README သာပါဝင်သည့် သန့်ရှင်းသော setup၊ runtime/tool ခေါ်ဆိုမှုများ သို့မဟုတ် integrations များကို အပြည့်အဝ မစမ်းသပ်ရသေးပါ |

<!-- /audit:sample-results -->

### လုပ်ဆောင်ခဲ့သော command များနှင့် တွေ့ရှိရလဒ်

| စစ်ဆေးချက် | Commands | တွေ့ရှိချက်အထောက်အထား |
|---|---|---|
| npm ပရောဂျက် စစ်ဆေးမှုများ | ပရောဂျက် ၁၇ ခုစီတွင်: `npm ci --ignore-scripts --no-audit --no-fund`၊ သတ်မှတ်ထားသော build နှင့် ရှိသည့်နေရာတွင် သတ်မှတ်ထားသော tests | command အစု ၁၄ ခု အောင်မြင်ပြီး ၃ ခု မအောင်မြင်ပါ။ ပရောဂျက်အများစုတွင် tests မရှိပါ။ lifecycle scripts များကို ရည်ရွယ်ချက်ရှိရှိ ပိတ်ထားသဖြင့် README setup လုပ်ထုံးလုပ်နည်းတိုင်းကို တကယ်လုပ်ဆောင်ခဲ့ခြင်း မဟုတ်ပါ။ |
| Calculator regression | JavaScript `npm test`; TypeScript `npm test` build လုပ်ပြီးနောက် မျှဝေသုံး test ကို လုပ်ဆောင်သည် | နှစ်ခုစလုံး အောင်မြင်သည်။ ပြင်ဆင်ချက်မတိုင်မီ stdout စတင်မှုစာသားကြောင့် JSON parsing မအောင်မြင်ခဲ့ပါ။ ဂဏန်းသင်္ချာ tool လေးခုလုံးနှင့် သုညဖြင့်စားခြင်းကို စစ်ဆေးထားသည်။ |
| TypeScript auth | `npm run build` နှင့် `npm test` | Build နှင့် tests ၁၂ ခု အောင်မြင်သည်။ ပြင်ပ authorization-provider ဖြင့် sign-in ကို မစမ်းသပ်ခဲ့ပါ။ |
| Python calculator | `python -m pytest -q`; ရှိပြီးသား `test_calculator.py` | pytest tests နှစ်ခုနှင့် protocol လုပ်ဆောင်ချက်/ကို တိုက်ရိုက်စစ်ဆေးမှုများ အောင်မြင်သည်။ |
| ယုံကြည်စိတ်ချရမှု sidecar | `python -m unittest discover` ၎င်း၏ ဥပမာ directory အတွင်း | failure/ပြန်လည်စတင်မှု/နှင့် concurrency ဖြစ်ရပ်များအပါအဝင် tests ခြောက်ခု အောင်မြင်သည်။ |
| Stdio protocol အမြန်စမ်းသပ်မှု | Session တစ်ခုစီတွင် သီးသန့် `smoke-stdio.py` server တစ်ခုစီကို စတင်ပြီး JSON-RPC ပို့သည် | PASS ၁၄ ခု၊ BLOCKED ၁ ခု။ Discovery သို့မဟုတ် legacy initialization၊ tool စာရင်းကို ထပ်ခါတလဲလဲ ရယူခြင်း၊ ပြန်လည်သုံးသပ်ပြီးဖြစ်သော ဘေးကင်းသည့် tool ခေါ်ဆိုမှုများ၊ ဖော်ပြထားသော resources/templates နှင့် prompts များကို စမ်းသပ်ခဲ့သည်။ လိုအပ်သော ခေတ်မီ `resultType` နှင့် cache fields များကို စစ်ဆေးခဲ့သည်။ |
| Python syntax | ခြေရာခံထားသော အင်္ဂလိပ် Python ဖိုင်အားလုံးကို parse လုပ်ရန် `ast.parse` | ဖိုင် ၃၉ ခု parse လုပ်နိုင်ခဲ့သည်။ ၎င်းက runtime မှန်ကန်ကြောင်း အတည်ပြုခြင်း မဟုတ်ပါ။ |
| Lab lock ပြန်လည်ရယူခြင်း | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | နောက်ဆုံး canonical lock နှစ်ခုစလုံးကို ပြန်လည်ရယူခဲ့ပြီး တစ်ခုစီတွင် packages ၃၈ ခုရှိသည်။ အမြန်စစ်ဆေးမှုများကို ဤတိကျသော lab ပတ်ဝန်းကျင်များတွင် ပြုလုပ်ခဲ့သည်။ |

အဆင့်မြင့် TypeScript နှင့် MCP Apps my-app ပရောဂျက်များသည် build အောင်မြင်သော်လည်း ၎င်းတို့၏ သတ်မှတ်ထားသော
test scripts များသည် အလုပ်မလုပ်သော placeholder များဖြစ်သည်။ basic-host သည် သတ်မှတ်ထားသော mirror က လိုအပ်သည့် artifact အတွက် 404 ပြန်ပေးသောကြောင့် သန့်ရှင်းသော
install ပြီးမြောက်အောင် မလုပ်နိုင်ပါ။
ဤမအောင်မြင်မှုများကို တိတ်တဆိတ် ဖယ်ရှားခြင်း သို့မဟုတ် နမူနာများကို အပြည့်အဝ စမ်းသပ်ပြီးဟု မဆိုပါနှင့်။

သီးခြား audit tooling တွင် Node 24.23.0 နှင့် Python 3.13.14 ကို အသုံးပြုခဲ့သည်။ host တွင် .NET runtime ရှိသော်လည်း .NET SDK မရှိပါ။ Java
Maven သို့မဟုတ် Rust/Cargo toolchain လည်း မရှိပါ။/။
ထို build များ၊ tests များ၊ native scanner များနှင့် တိုက်ရိုက် protocol စစ်ဆေးမှုများသည် **အတည်မပြုရသေးပါ**.
မျှဝေသုံးစက်တွင် global runtime ပြောင်းလဲမှု မပြုလုပ်ခဲ့ပါ။

Cloud ပေါ်မှ လုပ်ဆောင်သော code၊ model အနားပေးခြင်း/deployment ရရှိနိုင်မှု၊ Azure
configuration၊ တိုက်ရိုက် OAuth-provider လုပ်ဆောင်မှုများ၊ database RLS ခွဲခြားမှု၊ VS Code
အပြန်အလှန်လုပ်ဆောင်မှုနှင့် auth tests အပြင်ဘက်ရှိ HTTP အပြုအမူတို့သည် **အတည်မပြုရသေးပါ**.
အထောက်အထားများ ပေးထားခြင်းမရှိပါ။ Deployment alias များကို
canonical model ID များဟု မယူဆရပါ။ README code နမူနာတိုင်းကို compile လုပ်ခြင်း သို့မဟုတ် ၎င်း၏ implementation နှင့် နှိုင်းယှဉ်ခြင်း မပြုခဲ့ပါ။ ထို့ပြင် lab အားလုံးတွင် ပျောက်နေသော smoke tests များကို ထည့်သွင်းခြင်း မပြုခဲ့ပါ။
။

## လုံခြုံရေး တွေ့ရှိချက်များ

### အကြောင်းအရာ သုံးသပ်ချက်

အဆိုပါ [source လုံခြုံရေးလမ်းညွှန်](./02-Security/mcp-security-best-practices.md)
တွင် token audience အတည်ပြုခြင်း၊ passthrough မလုပ်ခြင်း၊ caller နှင့် ချိတ်ဆက်ထားသော handles၊
အနည်းဆုံးလိုအပ်သော အခွင့်အရေး၊ input နယ်နိမိတ်များ၊ tool-definition ပြောင်းလဲမှုများနှင့် proxy သဘောတူညီချက်တို့ ပါဝင်ပြီးဖြစ်သည်။
အဆိုပါ [auth နမူနာ](./02-Security/samples/cimd-dcr-auth/README.md) သည်
resource-server အတည်ပြုခြင်းနှင့် client/authorization-server တာဝန်များကို ခွဲခြားထားပြီး၊
CIMD ကို ဦးစားပေးကာ PKCE နှင့် SSRF ထိန်းချုပ်မှုများကို မှတ်တမ်းတင်ထားပြီး JWT နှင့်
scope tests များကို စမ်းသပ်ပြီးဖြစ်သည်။ ဤတွေ့ရှိချက်များသည် လုံခြုံရေး code နမူနာတိုင်းကို အပြည့်အဝ သုံးသပ်ထားခြင်း မဟုတ်ပါ။

<!-- audit:security-coverage -->

| အကြောင်းအရာ | သုံးသပ်ချက် | ဖိုင်/လိုင်းအထောက်အထား |
|---|---|---|
| OAuth 2.1 / PKCE | auth setup တွင် ပါရှိသည်၊ တိုက်ရိုက် provider flow ကို အတည်မပြုရသေးပါ | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| ကာကွယ်ထားသော resource metadata နှင့် resource indicators | auth လမ်းညွှန်တွင် ပါရှိသည်၊ provider အချင်းချင်း အပြန်အလှန်လုပ်ဆောင်နိုင်မှုကို အတည်မပြုရသေးပါ | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Audience အတည်ပြုခြင်း / passthrough မလုပ်ခြင်း | ပါရှိသည်၊ JWT/scope tests များသည် auth နမူနာတွင် အောင်မြင်သည် | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 issuer အတည်ပြုခြင်း | issuer မရှိသည့်အခါ အခြေအနေအလိုက် သက်ဆိုင်သည့် စည်းမျဉ်းကို ပြင်ဆင်ပြီးဖြစ်သည်၊ client browser flow ကို အတည်မပြုရသေးပါ | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD ကို ဦးစားပေးသည် / DCR ကို အသုံးပြုရန် မသင့်တော့ပါ | ပါရှိသည်၊ ယန္တရား အမျိုးအစားခွဲခြားမှုကို စမ်းသပ်ထားသည် | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused deputy | ပါရှိသည်၊ proxy implementation အပြည့်အစုံကို အတည်မပြုရသေးပါ | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | authorization-server တာဝန်အဖြစ် မှတ်တမ်းတင်ထားသည်၊ implementation အကျယ်အဝန်းကို အတည်မပြုရသေးပါ | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Session နှင့် handle ခိုးယူခြင်း | handles အတွက် ပါရှိသည်၊ ထိန်းသိမ်းထားသော legacy sessions အားလုံးကို အတည်မပြုရသေးပါ | `02-Security/mcp-security-best-practices.md:56` |
| Prompt injection၊ poisoning နှင့် rug pulls | နယ်နိမိတ်များ/metadata ပြောင်းလဲမှု ထိန်းချုပ်မှုများ ပါရှိသည်၊ ထိရောက်မှုကို အတည်မပြုရသေးပါ | `02-Security/mcp-security-best-practices.md:76` |
| အနည်းဆုံးလိုအပ်သော အခွင့်အရေးနှင့် input အတည်ပြုခြင်း | ပါရှိသည်၊ ထည့်သွင်းထားသော ဥပမာအားလုံးက ယင်းတို့ကို လိုက်နာကြောင်း သက်သေမဟုတ်ပါ | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS rebinding | HTTP နမူနာအားလုံးတွင် အတည်မပြုရသေးပါ | `03-GettingStarted/11-simple-auth/README.md:235` |
| လျှို့ဝှက်ချက်ကို ကိုင်တွယ်ခြင်းနှင့် token/PII မှတ်တမ်းတင်ခြင်း | scanner coverage တစ်စိတ်တစ်ပိုင်းသာ ရှိသည်၊ history နှင့် logging လမ်းကြောင်းအားလုံးကို အတည်မပြုရသေးပါ | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID နှင့် database RLS | ရွေးချယ်ထားသော စာသားကို စစ်ဆေးထားသည်၊ tenant ခွဲခြားမှုနှင့် တိုက်ရိုက် identity flow ကို အတည်မပြုရသေးပါ | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

ပြင်ဆင်ထားသော သင်ကြားရေးစာသားတွင် conditional missing-`iss` rejection,
integrity ဖြင့် ကာကွယ်ထားသော MRTR state နှင့် handle လုပ်ဆောင်မှုတိုင်းတွင် authorization ပြုလုပ်ခြင်းတို့ကို ရှင်းပြထားသည်။
Database၊ အဆင့်မြင့် OAuth၊ Entra ID နှင့် အခြားကြီးမားသော ထည့်သွင်းထားသည့် ဥပမာများ
သည် runtime စမ်းသပ်မှုနှင့် စာကြောင်းချင်း semantic သုံးသပ်မှုများ လိုအပ်နေဆဲဖြစ်သည်။
authorization၊ shell၊ SQL၊ file-path၊ Origin၊ token မှတ်တမ်းတင်ခြင်း သို့မဟုတ် PII ကို ကိုင်တွယ်ခြင်းတို့အားလုံးသည်
လုံခြုံသည်ဟု အခိုင်အမာ မဆိုပါ။

### Code review လုပ်ထားသည့် အကျယ်အဝန်း

ဤပတ်ဝန်းကျင်တွင် ရရှိနိုင်သော security-review helper သည် ပြောင်းလဲထားသော
ဖိုင်များကိုသာ လက်ခံပြီး ကနဦး diff ဗလာဖြစ်သည့်အခါ baseline review ကို ငြင်းဆိုခဲ့သည်။ ထို့ကြောင့်
၎င်း၏ empty-diff တုံ့ပြန်ချက်သည် **မဟုတ်ပါ** baseline အားနည်းချက်အကဲဖြတ်မှုတစ်ခု။
အတည်ပြုထားသော baseline source အားနည်းချက်အသစ်တစ်ခုမျှကို ဤနေရာတွင် မဆိုထားပါ။

| # | ပြင်းထန်မှု | ဖိုင် | လိုင်းများ | အားနည်းချက် | ယုံကြည်စိတ်ချရမှု |
|---|----------|------|-------|---------------|------------|

ဗလာဇယားသည် **baseline review မပြီးပြည့်စုံခြင်း**, ကို မှတ်တမ်းတင်ခြင်းဖြစ်ပြီး repository အန္တရာယ် သုညဖြစ်ကြောင်း မဆိုလိုပါ။
သိရှိထားသော dependency သတိပေးချက်များကို ကန့်သတ်ထားသည့် Alert Register တွင် အပြည့်အစုံ ဖော်ပြထားသည်။
ဖြစ်နိုင်ချေရှိသော အထိခိုက်မခံသည့် source တွေ့ရှိချက်များကို public issues များမဟုတ်ဘဲ MSRC လုပ်ထုံးလုပ်နည်းအတိုင်း ကိုင်တွယ်ရမည်။

### Dependency နှင့် secret scanner များ

| Scanner | ရလဒ် | Coverage ကန့်သတ်ချက်များ |
|---|---|---|
| `npm audit --package-lock-only --json` | npm manifest ၁၇ ခုလုံးအတွက် ကြိုးစားခဲ့သော်လည်း သတ်မှတ်ထားသော audit service တွင် HTTP 429 ကြောင့် အများအားဖြင့် ပိတ်ဆို့ခံရသည် | နောက်ပိုင်းတွင် အောင်မြင်ခဲ့သော auth-project audit က မဖြေရှင်းရသေးသည့် သိရှိပြီးသား advisory တစ်ခုကို ပြသနေဆဲဖြစ်သည်။ Registry သို့ တိုက်ရိုက်ဝင်ရောက်မှုသည် TLS မအောင်မြင်ခဲ့ပါ။ မအောင်မြင်ခြင်းသည် အားနည်းချက် သုညဖြစ်ကြောင်း မဆိုလိုပါ၊ advisory အသစ်များကို စစ်ဆေးနိုင်မှုလည်း အတည်မပြုရသေးပါ။ |
| `pip-audit` | Python manifest ငါးခုလုံးတွင် သိရှိထားသော အားနည်းချက်မရှိပါ/သုံးသပ်ထားသော resolution target များ | Calculator ပတ်ဝန်းကျင်၊ advanced requirements၊ ကန့်သတ်ထားသော case-study requirements နှင့် အတိအကျ freeze လုပ်ထားသော lab ပတ်ဝန်းကျင်နှစ်ခုလုံး။ tooling ၏ ကနဦး pip ဗားရှင်းဟောင်းကို သီးခြားပတ်ဝန်းကျင်အတွင်း အဆင့်မြှင့်ပြီး ပြန်လည်စစ်ဆေးခဲ့သည်။ ဤအရာများသည် သတ်မှတ်ထားသည့်အတိုင်း fresh resolution သို့မဟုတ် ပတ်ဝန်းကျင်အတိအကျ စစ်ဆေးမှုများဖြစ်ပြီး သမိုင်းဝင် lock ဖိုင်အားလုံးကို scan လုပ်ခြင်း မဟုတ်ပါ။ |
| NuGet native scan | **အတည်မပြုရသေးပါ** | `dotnet list package --vulnerable --include-transitive` မရှိသော SDK လိုအပ်သည်။ |
| OWASP dependency-check | **အတည်မပြုရသေးပါ** | Java/Maven tooling မရှိပါ။ |
| `cargo audit` | **အတည်မပြုရသေးပါ** | Rust/Cargo tooling မရှိပါ။ Rust alert လေးခုကို မှတ်တမ်းတင်ထားဆဲဖြစ်သည်။ |
| `govulncheck` | သက်ဆိုင်မှုမရှိပါ | Go manifest မတွေ့ရှိပါ။ |
| Gitleaks 8.30.1 | အလုပ်လုပ်နေသော tree မှ redacted candidate သုံးခု | သီးသန့် triage တွင် secret မဟုတ်သော shell substitution တစ်ခုနှင့် သက်တမ်းကုန် documentation JWT နှစ်ခုကို တွေ့ရှိခဲ့သည်။ လက်မှတ်၏ မှန်ကန်မှုနှင့် ထို token များကို လက်ရှိ လက်ခံနေခြင်း ရှိမရှိကို အတည်မပြုရသေးပါ၊ လက်ရှိအသုံးပြုနေသော credential ဖြစ်ကြောင်းလည်း အတည်ပြုမထားပါ။ ထုတ်လုပ်ထားသော ဘာသာပြန်များ၊ dependencies နှင့် build များကို ဖယ်ထုတ်ထားသည်။ Git history ကို scan မလုပ်ခဲ့ပါ။ |

ပြီးစီးခဲ့သော ဖြည့်စွက် scan များအရ အသက်ဝင်နေသော register အပြင် application advisory အသစ်ကို အတည်မပြုနိုင်ခဲ့ပါ
။ Native scan မပြည့်စုံခြင်းကြောင့် GitHub က ပြဿနာအားလုံးကို တွေ့ရှိခဲ့သည်ဟု
သက်သေပြခြင်း မဟုတ်ပါ။ candidate တစ်ခုသည် တကယ့် credential ဖြစ်ပါက ပေါက်ကြားသွားသည်ဟု သတ်မှတ်ပါ-
ပိုင်ရှင်သည် ချက်ချင်း အစားထိုးပြီး history ပြန်ရေးရန် ဆုံးဖြတ်ရမည်။
token တန်ဖိုးများကို issues၊ PRs သို့မဟုတ် ဤအစီရင်ခံစာတွင် မကူးထည့်ပါနှင့်။

### Repository လုံခြုံရေးဆက်တင်များ

ဆက်တင်များကိုသာ စစ်ဆေးခဲ့ပြီး မည်သည့်အရာမျှ မပြောင်းလဲခဲ့ပါ။

| ဆက်တင် | လေ့လာတွေ့ရှိချက် | အကြံပြုလုပ်ဆောင်ချက် |
|---|---|---|
| Dependabot alerts | အသက်ဝင်နေသော alert ၁၈၅ ခုကို ဖတ်ရှုခွင့်ရှိသည်၊ settings endpoint HTTP 404 | စီမံခန့်ခွဲသူတစ်ဦးသည် ဆက်တင်များကို အတည်ပြုပြီး merge များပြီးနောက် ပြန်လည်တွက်ချက်ခွင့်ပြုသင့်သည်။ |
| Security updates | **အတည်မပြုရသေးပါ: HTTP 404** | စီမံခန့်ခွဲသူ အတည်ပြုရန် လိုအပ်သည်၊ ဖွင့်ထားသော Dependabot PR မရှိခြင်းသည် update များ ပိတ်ထားကြောင်း သက်သေမဟုတ်ပါ။ |
| Version updates | ခြေရာခံထားသော `.github/dependabot.yml` သို့မဟုတ် `.yaml` မတွေ့ရှိပါ | ထိန်းသိမ်းသူများ သုံးသပ်ပြီးနောက် manifest directory နှင့် ecosystem အားလုံးအတွက် coverage ထည့်ပါ။ |
| CodeQL default setup/ဘာသာစကားများ | **အတည်မပြုရသေးပါ: HTTP 403**, admin ခွင့်ပြုချက်လိုအပ်သည်၊ ခြေရာခံထားသော CodeQL workflow မတွေ့ရှိပါ | ရှိနေသော ဘာသာစကားများအတွက် အမှန်တကယ် configuration နှင့် coverage ကို အတည်ပြုပါ။ |
| Secret scanning/push protection | **အတည်မပြုရသေးပါ**: alert endpoint 404၊ repository security settings များသည် response တွင် မပါရှိပါ | စီမံခန့်ခွဲသူသည် feature များ ပိတ်ထားခြင်းနှင့် ခွင့်ပြုချက်မလုံလောက်ခြင်းတို့ကို ခွဲခြားရမည်။ |
| Private vulnerability reporting | API က ပြတ်သားစွာ ပြန်ပေးခဲ့သည် `enabled: false` | ထိန်းသိမ်းသူများနှင့် မူဝါဒကို အတည်ပြုပါ၊ MSRC သည် မှတ်တမ်းတင်ထားသော တင်ပြရမည့်လမ်းကြောင်းဖြစ်သည်။ ခွင့်ပြုချက်မရှိဘဲ ယှဉ်ပြိုင်သည့် တင်ပြလမ်းကြောင်းတစ်ခုကို မဖွင့်ပါနှင့်။ |

## စာရွက်စာတမ်းဆိုင်ရာ ပြဿနာများ

လင့်ခ်စစ်ဆေးကိရိယာက parse လုပ်ခဲ့သည် **အင်္ဂလိပ် Markdown ဖိုင် ၁၅၈ ခု**, တွေ့ရှိခဲ့သည် **local
လင့်ခ်ဖြစ်ပွားမှု ၅၉၉ ခု** နှင့် **ထူးခြားသော ပြင်ပ target ၆၀၁ ခု** အစီရင်ခံစာအသစ်မတိုင်မီ။
ရှိပြီးသား local path ၅၈၃ ခုနှင့် ပျောက်နေသော path ဖြစ်ပွားမှု ၁၆ ခုကို တွေ့ရှိခဲ့သည်။ ပြင်ပ
ရလဒ်များတွင် ဝင်ရောက်နိုင်သော ၅၃၀ ခု၊ HTTP 404/GET ဖြင့် အတည်ပြုထားသော 410 ဖြစ်နိုင်ခြေရှိသည့် ၃၄ ခု၊
အတည်မပြုရသေးသော HTTP တုံ့ပြန်မှု ၂၇ ခု၊ network မအောင်မြင်မှု ၉ ခုနှင့် ကျော်သွားသော ဥပမာ local/URL တစ်ခု ပါဝင်သည်။
အထောက်အထားလိုအပ်သော သို့မဟုတ် context ပေါ်မူတည်သည့် 404 သည် resource အနားပေးပြီးဖြစ်ကြောင်း မဆိုလိုနိုင်ပါ။

<!-- audit:links -->

| ရင်းမြစ် | Target | တွေ့ရှိချက် |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Path ပျောက်နေသည် (ဖြစ်ပွားမှု ၄ ခု) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Path ပျောက်နေသည် (ဖြစ်ပွားမှု ၂ ခု) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Path ပျောက်နေသည် (ဖြစ်ပွားမှု ၂ ခု) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Path ပျောက်နေသည် (ဖြစ်ပွားမှု ၄ ခု) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Path ပျောက်နေသည် (ဖြစ်ပွားမှု ၂ ခု) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Path ပျောက်နေသည် (ဖြစ်ပွားမှု ၂ ခု) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404၊ အစားထိုးလင့်ခ်ကို အတည်မပြုရသေးပါ |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; အစားထိုးမှုကို အတည်မပြုရသေး |

<!-- /audit:links -->

Raw HTML လင့်ခ်များ၊ ခေါင်းစဉ် anchor များ၊ အလိုအလျောက်ထုတ်လုပ်ထားသော URL များနှင့်
fenced ဥပမာများအတွင်းရှိ URL များကို အပြည့်အစုံစစ်ဆေးထားခြင်း မရှိပါ။ ကန့်သတ်ထားသော အထောက်အထားမှတ်တမ်းတွင်
URL အားလုံး၏/မူရင်း mapping များကို ထိန်းသိမ်းထားသည်။ စစ်ဆေးမှုတစ်ခုကိုသာ ဖြေရှင်းရန် အစားထိုး URL တစ်ခုမျှ ခန့်မှန်းမထား
ပါ။

root README နှင့် လေ့လာရေးလမ်းညွှန်တွင် ယခု ဤစစ်ဆေးချက်ကို လင့်ခ်ချိတ်ထားပြီး legacy
နမူနာများနှင့် လက်ရှိ SDK ရရှိနိုင်မှုကို ခွဲခြားဖော်ပြထားသည်။ changelog တွင် ဤပြင်ဆင်ချက်များကို မှတ်တမ်းတင်ထားသည်။
calculator README နှစ်ခုတွင် ၎င်းတို့၏ အမှန်တကယ် legacy protocol၊ စမ်းသပ်မှုနှင့်
stderr လိုအပ်ချက်များကို မှတ်တမ်းတင်ထားသည်။ အခြား snippet များနှင့် သင်ရိုးညွှန်းတမ်းဇယားတစ်ခုလုံးကို
ပြောင်းလဲသွားသော dependency တစ်ခုချင်းစီနှင့် အပြည့်အစုံတိုက်ဆိုင်စစ်ဆေးထားခြင်း မရှိပါ။

PR #1279 သည် ပထမဆုံး server၊ client နှင့် LLM-client TypeScript README များအတွက်
အနည်းဆုံးလိုအပ်သော Node.js ဗားရှင်းကို Node.js 20 သို့ မြှင့်တင်ထားပြီး၊ Node.js 18 နှင့် ကိုက်ညီမည်ဟု ကတိပေးမည့်အစား
lock လုပ်ထားသော Hono adapter နှင့် ကိုက်ညီစေသည်။ ထို project များရှိ lock လုပ်ထားသော Node engine range အားလုံး
သည် 20.0.0 ကို လက်ခံသည်။ ဤသည် metadata ကို စစ်ဆေးခြင်းသာဖြစ်ပြီး Node.js 20 ပေါ်တွင် လုပ်ဆောင်စမ်းသပ်ခြင်း မဟုတ်ပါ။

## ဦးစားပေးအလိုက် ပြင်ဆင်ဆောင်ရွက်ရန်

| ဦးစားပေး | ဆောင်ရွက်ရန်အချက် | တာဝန်ခံ module/အခန်းကဏ္ဍ | အားထုတ်မှု |
|---|---|---|---|
| အရေးကြီးဆုံး | သတ်မှတ်ထားသော PR သုံးခုကို ပြန်လည်သုံးသပ်ပြီး merge လုပ်ပါ၊ ထို့နောက် alert များကို ထပ်မံစစ်ဆေးပါ။ အလိုအလျောက်ပိတ်သွားမည်ဟု မယူဆပါနှင့် | Module 02၊ 03၊ 10 ထိန်းသိမ်းသူများ | M |
| အရေးကြီးဆုံး | ကျန်ရှိနေသော advisory အုပ်စုများကို ဖြေရှင်းပြီး သက်ရောက်မှုရှိသော လမ်းကြောင်းအားလုံးကို အတည်ပြုပါ။ အတားအဆီးများကို ကန့်သတ်ထားသော မှတ်တမ်းတွင် ဖော်ပြထားသည် | Module 03၊ 04၊ 10 နှင့် Rust နမူနာ ထိန်းသိမ်းသူများ | L |
| မြင့် | လျှို့ဝှက်အချက်အလက်ဖြစ်နိုင်ခြေရှိသော အရာများနှင့် ဝင်ရောက်ကြည့်ရှုမရသော secret-scanning alert များကို သီးသန့်စိစစ်ပါ။ အမှန်တကယ် credential ဖြစ်ကြောင်း အတည်ပြုမှသာ လဲလှယ်ပါ | Repository လုံခြုံရေးတာဝန်ခံ၊ credential ပိုင်ရှင်များ | M |
| မြင့် | အခြေခံ source-security သုံးသပ်ချက်၊ မူရင်း ecosystem scan များ၊ HTTP စစ်ဆေးမှုများ၊ cloud/database စစ်ဆေးမှုများနှင့် README သာပါဝင်သည့် clean install များကို ပြီးစီးပါ | နမူနာအားလုံး၏ တာဝန်ခံများ | L |
| မြင့် | legacy SDK နမူနာများကို protocol အဆင့် regression test များဖြင့် ပြောင်းရွှေ့ပါ။ အတည်ပြုနိုင်သည်အထိ legacy ဟု ရှင်းလင်းစွာ တံဆိပ်တပ်ထားမှုကို ထိန်းသိမ်းပါ | Module 03၊ 04၊ 09၊ 10 | L |
| အလယ်အလတ် | မအောင်မြင်သော placeholder test များကို အစားထိုးပြီး ပျောက်နေသော smoke test များကို ထည့်ပါ။ နမူနာတစ်ခုချင်းစီအလိုက် လုပ်ဆောင်ခဲ့ကြောင်း အထောက်အထားကို ပြည့်စုံစေပါ | Module 03 နှင့် ကျန်ရှိသော lab များ | L |
| အလယ်အလတ် | မည်သည့် dismissal ကိုမျှ သင့်လျော်ကြောင်း မဆုံးဖြတ်မီ ခေတ်နောက်ကျနေသော alert သုံးခုကို default branch dependency graph များနှင့် တိုက်ဆိုင်စစ်ဆေးပါ | Repository လုံခြုံရေးစီမံခန့်ခွဲသူ | S |
| အလယ်အလတ် | လုံခြုံရေးဆက်တင်များကို အတည်ပြုပြီး ထိန်းသိမ်းသူများ၏ သုံးသပ်မှုအောက်တွင် ဗားရှင်းအပ်ဒိတ်များကို စမ်းသပ်စစ်ဆေးနိုင်မှု ထည့်သွင်းပါ | Repository စီမံခန့်ခွဲသူများ | M |
| နိမ့် | အတည်ပြုထားသော local link များကို ပြုပြင်ပြီး ပြင်ပ 404 ဖြစ်နိုင်ခြေရှိသော လင့်ခ်များအတွက် အစားထိုးလင့်ခ်များကို အတည်ပြုပါ | Module 02 မှ 12 အထိနှင့် root navigation | M |
| နိမ့် | အတည်ပြုထားသော အင်္ဂလိပ်မူရင်းပြောင်းလဲမှုများကို merge လုပ်ပြီးနောက် ဘာသာပြန်များကို ပြန်လည်ထုတ်လုပ်ပါ | ဘာသာပြန်အလိုအလျောက်လုပ်ဆောင်မှု တာဝန်ခံများ | S |

## လူသားက ဆုံးဖြတ်ရန်လိုသောအချက်များ

- မဖြေရှင်းရသေးသော alert အုပ်စုများနှင့် မပြီးစီးသေးသော နမူနာများကို တာဝန်ယူမည့်သူများ
  ၏ လုပ်ဆောင်မှုအတွက် တာဝန်ခံများကို သတ်မှတ်ပါ။ ဤအစီရင်ခံစာပါ တာဝန်ခံအခန်းကဏ္ဍများသည် အမည်ပေးထားသော ပုဂ္ဂိုလ်များကို တိုက်ရိုက်တာဝန်ပေးထားခြင်း မဟုတ်ပါ။
- legacy သင်ခန်းစာများကို ဆက်လက်ထားရှိမည်လား၊ သို့မဟုတ် အပြည့်အဝအတည်ပြုထားသော SDK ပြောင်းရွှေ့မှုများအတွက် ရန်ပုံငွေသုံးစွဲမည်လား ဆုံးဖြတ်ပါ။
- ရရှိမရနိုင်သော ပြင်ဆင်ပြီးသား artifact များကို ပြန်လည်ရယူပါ၊ သို့မဟုတ် ကိုက်ညီမှုကို သုံးသပ်ပြီးနောက် ပံ့ပိုးပေးထားသော
  အစားထိုးမှုများကို ရွေးချယ်ပါ။ certificate စစ်ဆေးမှုများကို ကျော်မလုပ်ပါနှင့်။
- ကန့်သတ်ထားသော သက်ဆိုင်မှု
  အထောက်အထားများကို စစ်ဆေးပြီးမှသာ alert များကို ပယ်ချရန် ဆုံးဖြတ်ပါ။ ဤနေရာတွင် မည်သည့်အရာကိုမျှ ပယ်ချခဲ့ခြင်း မရှိပါ။
- လျှို့ဝှက်အချက်အလက်ဖြစ်နိုင်သောအရာတစ်ခုခုသည် အမှန်ဖြစ်ပါက ၎င်းကို လဲလှယ်ပြီး history ကို
  ပြန်ရေးရန် လိုမလို ဆုံးဖြတ်ပါ။ credential လဲလှယ်ခြင်း သို့မဟုတ် history ကို ဖျက်ဆီးပြောင်းလဲခြင်း မကြိုးစားခဲ့ပါ။
- ဝင်ရောက်ကြည့်ရှုမရသော scanner ဆက်တင်များကို စီမံခန့်ခွဲသူတစ်ဦးအား အတည်ပြုစေပြီး
  ပိတ်ထားသော private reporting သည် MSRC policy အရ ရည်ရွယ်ချက်ရှိရှိ လုပ်ဆောင်ထားခြင်း ဟုတ်မဟုတ် ဆုံးဖြတ်ပါ။
- အတည်ပြုထားသော cloud/database စမ်းသပ်ရေးပတ်ဝန်းကျင်များနှင့် credential များကို
  ကျန်ရှိသော live validation များအတွက် လုံခြုံသော ချန်နယ်များမှတစ်ဆင့် ပံ့ပိုးပါ။

## အထောက်အထားနှင့် အဆုံးအဖြတ်

စစ်ဆေးမှုမှတ်တမ်းတွင် အချိန်တံဆိပ်ပါသော alert များ၏ မတိုင်မီ/နှင့် နောက်ပိုင်း export များ၊ API အမှားများ၊
တရားဝင် release metadata၊ inventory နှင့် pin JSON၊ npm command မှတ်တမ်းများ၊
`pip-audit` output များ၊ တိကျသော stdio request-check ရလဒ်များ၊ link ရလဒ်များနှင့်
ဖုံးကွယ်ထားသော Gitleaks အစီရင်ခံစာတို့ကို ထိန်းသိမ်းထားသည်။ ကန့်သတ်ထားသော တွဲဖက်စာတမ်းတွင် ဤ artifact များကို ကိုးကားထားပြီး
credential များ သို့မဟုတ် authentication ပြုလုပ်ထားသော လုံခြုံရေးမှတ်တမ်းအကြမ်းများကို commit မလုပ်ထားပါ။

**နောက်ဆုံး MCP သတ်မှတ်ချက်နှင့် ကိုက်ညီနေသလား။ တစ်စိတ်တစ်ပိုင်းသာ။ နမူနာအားလုံး အလုပ်လုပ်သလား။
အတည်မပြုနိုင်သေးပါ။ လုံခြုံသလား။ အတည်မပြုနိုင်သေးပါ.** အခြေခံစစ်ဆေးမှုသည် လက်ရှိအခြေအနေနှင့် ကိုက်ညီပြီး
သင်ကြားရေးနှင့် calculator ဆိုင်ရာ ချို့ယွင်းချက်အချို့ကို ပြင်ဆင်ထားသော်လည်း တွေ့ရှိထားသော server ရှစ်ခုသည်
legacy protocol ကို ဆက်လက်အသုံးပြုနေပြီး လုပ်ဆောင်မှုနှင့်ဆိုင်သော/လုံခြုံရေးစစ်ဆေးမှု အကျယ်အဝန်းများစွာကို
အတည်မပြုရသေးပါ။ နောက်ဆုံး live query တွင်လည်း **Dependabot alert 185 ခု ပွင့်နေဆဲဖြစ်သည်-
အရေးကြီးဆုံး 21 ခု၊ မြင့် 45 ခု၊ အလယ်အလတ် 97 ခုနှင့် နိမ့် 22 ခု**. PR သုံးခုကြောင့် မူလ alert ဖြစ်ရပ် 149 ခုသည် ၎င်းတို့ဖော်ပြထားသော range များအပြင်သို့
ဒေသတွင်းတွင် အသစ်ရွှေ့သွားသည်။ အခြား live alert သုံးခုမှာ စစ်ဆေးထားသော main တွင် ယခင်ကတည်းက ရှင်းလင်းပြီးဖြစ်ကာ
33 ခုမှာ ဒေသတွင်း၌ သက်ရောက်မှုရှိနေဆဲ သို့မဟုတ် မပြင်ဆင်ရသေးပါ
Secret-scanning အရေအတွက်ကို မသိရသေးပါ၊ သုညဟု မဆိုလိုပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
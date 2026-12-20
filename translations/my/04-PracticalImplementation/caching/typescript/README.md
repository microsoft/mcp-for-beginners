# TypeScript တွင် ကတ်တလောက်ကို ကက်ရှ်လုပ်ခြင်း

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤ port သည် [ကက်ရှ်လုပ်ခြင်းသင်ခန်းစာ](../README.md) ကတ်တလောက်တစ်ခုတည်းကိုပင် ပေးဆောင်ပြီး
TypeScript SDK ကို အသုံးပြုသည်။ ၎င်း၏ စမ်းသပ်မှုများသည် အခြေအနေတစ်ခုစီတွင် ဆာဗာထံ ရောက်ရှိသော တောင်းဆိုမှုအရေအတွက်ကို ရေတွက်သည်
အခြေအနေများကို
[fetch-count table](../README.md#count-the-requests-that-reach-the-server),
ထို့ကြောင့် Python သင်ခန်းစာကို ဦးစွာပြီးအောင် လုပ်ပါ။

## ကြိုတင်လိုအပ်ချက်များနှင့် စတင်ပြင်ဆင်ခြင်း

Node.js 26.14.0 ကို အသုံးပြုပါ။ ဤလမ်းညွှန်ထဲတွင်-

```powershell
npm ci
npm run build
```

Modular client၊ server နှင့် core package များကို 2.4.0 တွင် သတ်မှတ်ထားပြီး၊ Zod ကို
4.6.7, `@types/node` 26.0.0 နှင့် TypeScript ကို 6.0.3 တွင် သတ်မှတ်ထားသည်။

ဤ `cross-spawn` သည် upstream 7.1.1 release commit ကို သတ်မှတ်ပေးသည်
`f408280b07671b1c24d22c7282259016da80403a`repository ၏ သတ်မှတ်ချက်အတိုင်း
ပြင်ဆင်ထားသော Windows လုပ်ငန်းစဉ်စတင်ပေးသည့် dependency အတွက် ဖြစ်သည်။ npm သည်
lockfile ၏ archive integrity ကို စစ်ဆေးသည်၊ TLS ကို ကျော်လွှားရန် မလိုပါ။

## လုပ်ဆောင်ရန်

```powershell
npm run client
```

Client သည် server ကို stdio ဖြင့် စတင်ပြီး ဖတ်ရှုမှုတစ်ခုစီမှ ပြန်ပေးသောအရာကို ပုံနှိပ်ပြသည်။
Python သင်ခန်းစာကဲ့သို့ပင် တုံ့ပြန်မှုနံပါတ် ထပ်နေပါက client သည် ထိုဖတ်ရှုမှုကို
၎င်း၏ ကက်ရှ်မှ ပေးခဲ့သည်ဟု ဆိုလိုသည်-

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

အမှန်တကယ် ရလဒ်ကို စာကြောင်းများစွာခွဲ၍ ပိုမိုအတွင်းသို့ ရွှေ့ထားသည်။ အစီရင်ခံစာတစ်ခုစီကို ဖတ်ရှုရာတွင်
တောင်းဆိုမှု နှစ်ခု လိုအပ်သည်- `input_required` တစ်ကြိမ်ကြိုးစားပြီးနောက် အဖြေပါဝင်သော ပြန်ကြိုးစားမှုတစ်ကြိမ်။
နှစ်ခုစလုံးကို ကက်ရှ်မလုပ်ထားသဖြင့် နံပါတ်များ ခုန်သွားသည်။

`npm start` MCP client မည်သည့်အရာမဆို အသုံးပြုနိုင်ရန် တူညီသော ကတ်တလောက်ကို stdio ဖြင့် ပေးဆောင်သည်။

## ဖိုင်များကို နားလည်ခြင်း

| ဖိုင် | လုပ်ဆောင်ချက် |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | ကတ်တလောက်ဆာဗာ၊ ၎င်းထံရောက်ရှိသော တောင်းဆိုမှုတိုင်းကို `RequestLog` ရေတွက်သည့်အရာနှင့် fixture bearer token များနောက်ကွယ်ရှိ in-process Streamable HTTP endpoint။ |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` authorization context အတွက် `createCatalogClient()`နှင့် `readWithInput()` MRTR အကြိမ်များအတွက် ဖြစ်သည်။ |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) နှင့် [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | အထက်တွင်ပြထားသော stdio demo ဖြစ်သည်။ |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | fetch-count အခြေအနေတစ်ခုစီအတွက် စမ်းသပ်မှုတစ်ခုစီ။ |

ဆာဗာသည် အဆင့်နိမ့် `Server` ကို အသုံးပြုသည်၊ အကြောင်းမှာ ကတ်တလောက်က ၎င်း၏
စာမျက်နှာများကို ကိုယ်တိုင်ထိန်းချုပ်သောကြောင့် ဖြစ်သည်။ စာရင်းအရိပ်အမြွက်ကို ဆာဗာတစ်ခုလုံးအတွက် သတ်မှတ်ရန် `cacheHints` ကို အသုံးပြုပြီး
`ttlMs` နှင့် `cacheScope` ကို Python ဆာဗာကဲ့သို့ ဖတ်ရှုမှုတစ်ခုစီတွင် ပြန်ပေးသည်။

`createCatalogClient()` သတ်မှတ်ပေးသည် `2026-07-28`၊ ပေးပို့သည် `cachePartition` နှင့်
မျှဝေအသုံးပြုနိုင်သော ရွေးချယ်နိုင်သည့် `responseCacheStore`ကို ထည့်သွင်းပေးပြီး MRTR အလိုအလျောက်ဖြည့်ဆည်းမှုကို ပိတ်ထားသည်။
နောက်အပိုင်းတွင် အကြောင်းရင်းကို ရှင်းပြထားသည်။

## TypeScript client က ကက်ရှ်လုပ်ပုံ

TypeScript client သည် မူလအတိုင်း ကက်ရှ်လုပ်ပြီး client တစ်ခုစီအတွက် သီးသန့် memory အတွင်း သိုလှောင်မှုတစ်ခု ရှိသည်။
စမ်းသပ်မှုများတွင် ထင်ရှားသည့်အတိုင်း Python client နှင့် ကွဲပြားသည်-

| အပြုအမူ | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| Cursor မပါသော စာရင်း | ပထမစာမျက်နှာကိုသာ ကက်ရှ်လုပ်သည်။ | စာမျက်နှာအားလုံးကို လိုက်ဖတ်ပြီး ပထမစာမျက်နှာ၏ အရိပ်အမြွက်များအောက်တွင် ပေါင်းစည်းထားသော ရလဒ်တစ်ခုတည်းကို ကက်ရှ်လုပ်သည်။ ဤနေရာတွင် အေးနေသောစာရင်းတစ်ခုအတွက် တောင်းဆိုမှုနှစ်ခု ပို့သည်။ |
| အပါအဝင် Cursor ပါသော စာရင်း `""` | ဆာဗာထံ အမြဲရောက်ရှိသည်။ `-32602` အမှားဖြစ်ပါက ကက်ရှ်လုပ်ထားသော ပထမစာမျက်နှာကို ဖယ်ရှားသည်။ | ဆာဗာထံ အမြဲရောက်ရှိသည်။ `-32602` အမှားဖြစ်သော်လည်း မည်သည့်အရာကိုမျှ ဖယ်ရှားခြင်းမရှိသဖြင့် စမ်းသပ်ခန်းက `cacheMode: 'refresh'` ပြန်စရန် အောင်မြင်သွားသည်။ |
| သီးသန့်ခွဲထားမှု | `CacheConfig(partition=...)` | ဤ `cachePartition` ရွေးချယ်မှု။ |
| နာရီ | `CacheConfig(clock=...)` | `Date.now`၊ client ကို တည်ဆောက်ချိန်တွင် ဖတ်ရှုသည်။ စမ်းသပ်မှုများက `Date` ကို အရင် mock လုပ်သည်။ |
| စာရင်းပြောင်းလဲမှု သို့မဟုတ် resource အပ်ဒိတ်ကို `subscriptions/listen` stream | SDK က ထည့်သွင်းမှုကို အလိုအလျောက် ဖယ်ရှားသည်။ | SDK က ထည့်သွင်းမှုကို အလိုအလျောက် ဖယ်ရှားသည်။ |
| မှတစ်ဆင့် ရောက်ရှိလာသော ရလဒ်တစ်ခု `input_required`သို့မဟုတ် ကြိုတင်ထည့်သွင်းထားသော ပြန်ကြိုးစားမှုတစ်ခု | ကက်ရှ်လုပ်ခြင်း မရှိပါ။ | `readResource()` အလိုအလျောက်ဖြည့်ဆည်းထားသော ဖလှယ်မှု၏ နောက်ဆုံးရလဒ်ကို URI တစ်ခုတည်းဖြင့် သော့ချိတ်ကက်ရှ်လုပ်ပြီး နောက်ပိုင်း ကြိုတင်ထည့်သွင်းထားသော ပြန်ကြိုးစားမှုထံ ထိုထည့်သွင်းမှုကို ပေးသည်။ |

သတ်မှတ်ချက်တွင် အဖြေပါဝင်သော ပြန်ကြိုးစားမှုမှ ရလဒ်များကို `inputResponses` သို့မဟုတ်
`requestState` **လုံးဝမပြုရ** ကက်ရှ်လုပ်ရဟု ဖော်ပြထားသည်။ ထို့အပြင် client များသည် **လုံးဝမပြုရ** ပေးဆောင်ရန်ဟုလည်း ဖော်ပြထားသည်
ရလဒ်ကို ထုတ်ပေးခဲ့သော တောင်းဆိုမှုနှင့် method သို့မဟုတ် parameter မတူညီသည့် တောင်းဆိုမှုအတွက် ကက်ရှ်တုံ့ပြန်မှုတစ်ခု
ဖြစ်သည်။ နောက်ဆုံးတန်းက စည်းမျဉ်းနှစ်ခုစလုံးကို ချိုးဖောက်သည်။ canary စမ်းသပ်မှုက
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` ကြိုတင်ထည့်သွင်းထားသော `json` ပြန်ကြိုးစားမှုသည် ကက်ရှ်ထားသော `csv` အစီရင်ခံစာကို ရရှိကြောင်း သက်သေပြသည်။

ထို့ကြောင့် စမ်းသပ်ခန်း client က `inputRequired: { autoFulfill: false }`ကို သတ်မှတ်သည်။ ထို့နောက်
`readResource()` သည် `input_required` ရလဒ်တစ်ခုကို
`UNSUPPORTED_RESULT_TYPE`ဖြင့် ပယ်ချပြီး `readWithInput()` အကြိမ်တိုင်းကို
`client.request()`မှတစ်ဆင့် လုပ်ဆောင်စေသည်။ ၎င်းသည် တုံ့ပြန်မှုကက်ရှ်ကို ဖတ်ရှုခြင်း၊ ရေးသားခြင်း မပြုပါ။
SDK ကို အဆင့်မြှင့်ပြီးနောက် canary စမ်းသပ်မှု မအောင်မြင်တော့ပါက
ဤကာကွယ်မှုကို မဖယ်ရှားမီ release note များကို စစ်ဆေးပါ။

သတ်မှတ်ချက်တွင် စာမျက်နှာတစ်ခုစီကို သီးခြားကက်ရှ်လုပ်နိုင်သော တုံ့ပြန်မှုတစ်ခုအဖြစ် ဖော်ပြထားသည်။
ပေါင်းစည်းထားသော ရလဒ်သည် SDK ၏ ဒီဇိုင်းရွေးချယ်မှုဖြစ်သည်။ ဤနေရာတွင် အန္တရာယ်ကင်းနေသည်မှာ
ဆာဗာက စာမျက်နှာတိုင်းတွင် တူညီသော `cacheScope` တစ်ခုကို အသုံးချသောကြောင့်ဖြစ်ပြီး၊ သတ်မှတ်ချက်ကလည်း
ထိုသို့ လိုအပ်သည်။

## အတည်ပြုခြင်း

```powershell
npm test
```

မျှော်မှန်းထားသည်မှာ `pass 8` နှင့် `fail 0`ဖြစ်သည်။ စမ်းသပ်မှုများတွင် ဆာဗာကို in-process အနေဖြင့်
စိတ်ကြိုက် `fetch`ပါဝင်သော Streamable HTTP ဖြင့် လုပ်ဆောင်သဖြင့် port တစ်ခုတွင် မည်သည့်အရာမျှ listen လုပ်မည်မဟုတ်ပါ။
fixture token များ `Bearer local-alice` နှင့် `Bearer local-bob` တို့သည်
အတည်ပြုပြီးသော အထောက်အထားများကို ကိုယ်စားပြုသည်။ ၎င်းတို့သည် တကယ့် authentication မဟုတ်ပါ။

လက်တွေ့စမ်းသပ်မှုအနေဖြင့် `cachePartition()` ကို ကိန်းသေတန်ဖိုးတစ်ခု ပြန်ပေးအောင်လုပ်ပြီး
စမ်းသပ်မှုများကို ထပ်မံလုပ်ဆောင်ပါ။ Bob ထံ Alice ၏ ကက်ရှ်လုပ်ထားသော ပရိုဖိုင်ကို ပေးလိုက်သောကြောင့် ခေါ်ဆိုသူပြောင်းလဲမှုစမ်းသပ်မှု မအောင်မြင်ပါ-
Restore the hash before you continue.

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

ဆက်မလုပ်မီ hash ကို မူလအတိုင်း ပြန်ထားပါ။

## ရင်းမြစ်မူလအချက်အလက်

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` နှင့်
  `ClientResponseCache` ထုတ်ဝေထားသော `dist` bundle တွင်။
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` နှင့် `acceptedContent()`.
- [ကက်ရှ်လုပ်ခြင်းဆိုင်ရာ သတ်မှတ်ချက်](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  နှင့် [စာမျက်နှာခွဲခြင်းဆိုင်ရာ သတ်မှတ်ချက်](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
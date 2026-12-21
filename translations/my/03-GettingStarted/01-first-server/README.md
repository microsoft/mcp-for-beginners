# MCP ဖြင့် စတင်လေ့လာခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** စတင်လေ့လာသူ။ **ကြာချိန်ခန့်မှန်းချက်:** ပြင်ဆင်ချိန်မပါဘဲ ၄၅–၉၀ မိနစ်။
**ကြိုတင်လိုအပ်ချက်:** [အခြေခံသဘောတရားများ](../../01-CoreConcepts/README.md) နှင့် အခြေခံ
သင်ရွေးချယ်ထားသော ပရိုဂရမ်ဘာသာစကားဖြင့် ရေးသားနိုင်ခြင်း။

**လေ့လာမှုအစီအစဉ်:** [ယခင်: အခြေခံသဘောတရားများ](../../01-CoreConcepts/README.md) |
[နောက်တစ်ခု: client တစ်ခု ဖန်တီးခြင်း](../02-client/README.md).

Model Context Protocol ကို ပထမဆုံး စတင်လေ့လာရာမှ ကြိုဆိုပါသည် (MCP)! MCP ကို ယခုမှ စတင်လေ့လာသူဖြစ်စေ၊ ပိုမိုနက်ရှိုင်းစွာ နားလည်လိုသူဖြစ်စေ၊ ဤလမ်းညွှန်တွင် မရှိမဖြစ်လိုအပ်သော ပြင်ဆင်မှုနှင့် တည်ဆောက်မှုလုပ်ငန်းစဉ်ကို လမ်းညွှန်ပေးပါမည်။ MCP သည် AI မော်ဒယ်များနှင့် အက်ပ်များအကြား ချောမွေ့စွာ ပေါင်းစည်းနိုင်စေပုံကို သိရှိပြီး MCP အခြေပြု ဖြေရှင်းချက်များကို တည်ဆောက်စမ်းသပ်ရန် သင့်ပတ်ဝန်းကျင်ကို အမြန်ပြင်ဆင်နည်းကို လေ့လာနိုင်ပါမည်။

> အကျဉ်းချုပ်; AI အက်ပ်များ တည်ဆောက်သူဖြစ်ပါက LLM တွင် ကိရိယာများနှင့် အခြားရင်းမြစ်များ ထည့်သွင်းနိုင်ကြောင်း သိထားပြီးဖြစ်သည် (ကြီးမားသော ဘာသာစကားမော်ဒယ်)ဖြင့် LLM ကို ပိုမိုဗဟုသုတပြည့်စုံစေနိုင်သည်။ သို့သော် ထိုကိရိယာများနှင့် ရင်းမြစ်များကို ဆာဗာတစ်ခုတွင် ထားရှိပါက အက်ပ်နှင့် ဆာဗာ၏ လုပ်ဆောင်နိုင်စွမ်းများကို မည်သည့် client ကမဆို အသုံးပြုနိုင်သည်/LLM မပါဝင်ဘဲ။

## ခြုံငုံသုံးသပ်ချက်

ဤသင်ခန်းစာတွင် အခြေခံ MCP ဆာဗာတစ်ခု တည်ဆောက်ခြင်းနှင့် စမ်းသပ်ခြင်းကို လမ်းညွှန်ပေးပါမည်။
နောက်သင်ခန်းစာတွင် ၎င်းနှင့် ချိတ်ဆက်မည့် client တစ်ခုကို မိတ်ဆက်ပါမည်။

Model Context Protocol (MCP) သည် အက်ပ်များက LLM များထံ အကြောင်းအရာများ ပေးပို့ပုံကို စံသတ်မှတ်ပေးသော ပွင့်လင်းပရိုတိုကောတစ်ခုဖြစ်သည်။ MCP ကို AI အက်ပ်များအတွက် USB-C ပေါက်တစ်ခုကဲ့သို့ စဉ်းစားနိုင်သည်။ ၎င်းသည် AI မော်ဒယ်များကို မတူညီသော ဒေတာရင်းမြစ်များနှင့် ကိရိယာများသို့ ချိတ်ဆက်ရန် စံပြုနည်းလမ်းတစ်ခု ပေးသည်။

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာပြီးဆုံးချိန်တွင် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်ပါမည်-

- C တွင် MCP အတွက် ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်များ ပြင်ဆင်ခြင်း#, Java, Python, TypeScript နှင့် Rust
- ဘာသာစကားအလိုက် ကိရိယာများနှင့် ရင်းမြစ်များပါဝင်သည့် ဒေသတွင်း MCP ဆာဗာတစ်ခု တည်ဆောက်ခြင်း
- ဆာဗာကို စမ်းသပ်ပြီး ပုံမှန်ပြင်ဆင်မှုဆိုင်ရာ ပြဿနာများကို ဖြေရှင်းခြင်း

## သင်၏ MCP ပတ်ဝန်းကျင်ကို ပြင်ဆင်ခြင်း

MCP ကို စတင်အသုံးမပြုမီ သင်၏ ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်ကို ပြင်ဆင်ပြီး အခြေခံလုပ်ငန်းစဉ်ကို နားလည်ထားရန် အရေးကြီးပါသည်။ ဤအပိုင်းတွင် MCP ကို အဆင်ပြေချောမွေ့စွာ စတင်နိုင်ရန် ကနဦးပြင်ဆင်မှုအဆင့်များကို လမ်းညွှန်ပေးပါမည်။

### ကြိုတင်လိုအပ်ချက်များ

MCP ဖွံ့ဖြိုးရေးကို မစတင်မီ အောက်ပါတို့ ရှိထားကြောင်း သေချာပါစေ-

- **ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်**: သင်ရွေးချယ်ထားသော ဘာသာစကားအတွက် (C#, Java, Python, TypeScript သို့မဟုတ် Rust)
- **IDE/ကုဒ်ရေးသားသည့် တည်းဖြတ်ကိရိယာ**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm သို့မဟုတ် ခေတ်မီကုဒ်တည်းဖြတ်ကိရိယာတစ်ခုခု
- **Package စီမံခန့်ခွဲကိရိယာများ**: NuGet, Maven/Gradle, pip, npm/yarn သို့မဟုတ် Cargo
- **API သော့များ**: ဒေသတွင်းဆာဗာအတွက် မလိုအပ်ပါ။ AI
  ဝန်ဆောင်မှုကို ခေါ်ယူသည့် ဥပမာများတွင် သော့လိုအပ်နိုင်သည်။ ၎င်းကို source control ထဲသို့ ဘယ်တော့မှ မတင်ပါနှင့်။

## အခြေခံ MCP ဆာဗာဖွဲ့စည်းပုံ

MCP ဆာဗာတစ်ခုတွင် ပုံမှန်အားဖြင့် အောက်ပါတို့ ပါဝင်သည်-

- **ဆာဗာဖွဲ့စည်းမှု**: ပေါ့တ်၊ အထောက်အထားစိစစ်မှုနှင့် အခြားဆက်တင်များကို သတ်မှတ်ခြင်း
- **ရင်းမြစ်များ**: LLM များအတွက် ရရှိနိုင်သော ဒေတာနှင့် အကြောင်းအရာများ
- **ကိရိယာများ**: မော်ဒယ်များက ခေါ်ယူအသုံးပြုနိုင်သော လုပ်ဆောင်ချက်များ
- **Prompt များ**: စာသားဖန်တီးရန် သို့မဟုတ် ဖွဲ့စည်းရန် ပုံစံများ

လေ့ကျင့်ခန်းတွင် ဆာဗာတစ်ခု ဖန်တီးပြီး ကိရိယာတစ်ခု မှတ်ပုံတင်ကာ ၎င်းကို စတင်၍
တောင်းဆိုချက်များကို ကိုင်တွယ်ပါမည်။ TypeScript ဥပမာတွင် နှုတ်ဆက်ခြင်းရင်းမြစ်တစ်ခုကိုလည်း မှတ်ပုံတင်ပြီး
ကုဒ်သုံးသပ်ရေး prompt တစ်ခုကို ထည့်သွင်းထားသည်။

### တောင်းဆိုချက်နှင့် တုံ့ပြန်ချက်တစ်ခု၏ ပုံစံ

SDK က JSON-RPC စာအိတ်ပုံစံကို သင့်အတွက် တည်ဆောက်ပေးသော်လည်း မှတ်တမ်းများ သို့မဟုတ် Inspector ခြေရာခံမှတ်တမ်းများကို ဖတ်သည့်အခါ ၎င်းကို
မြင်နိုင်ဖို့ အထောက်အကူဖြစ်သည်။ ဤသည်မှာ သင်တည်ဆောက်မည့် ကိရိယာအတွက် `tools/call` တောင်းဆိုချက်ဖြစ်ပြီး၊ နောက်တွင် ၎င်း၏ရလဒ်ကို ဖော်ပြထားသည်။ ပုံစံသည် သင်တန်း၏
`add` ရလဒ်ဖြင့် လိုက်ဖက်သည်။
သင်တန်း၏ [မျှဝေထားသော wire transcript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| အကွက် | အဓိပ္ပာယ် |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 ဘောင်သတ်မှတ်မှု။ တုံ့ပြန်ချက်တွင် တောင်းဆိုချက်၏ `id` ကို ပြန်လည်ပါဝင်စေသဖြင့် client က ၎င်းတို့ကို ကိုက်ညီစေနိုင်သည်။ ထပ်မံကြိုးစားသည့်အခါ အသစ်တစ်ခုကို အသုံးပြုသည် `id`. |
| `method`, `params.name`, `params.arguments` | လုပ်ဆောင်ရမည့်အရာ: `add` ကိရိယာကို ဤအငြင်းအခုံများဖြင့် ခေါ်ပါ။ |
| `_meta` › `protocolVersion` | တောင်းဆိုချက်တိုင်းတွင် မဖြစ်မနေလိုအပ်သည်။ ဗားရှင်းကို မပံ့ပိုးပါက ဆာဗာက `-32022` ဖြင့် ပြန်ဖြေသည်။ |
| `_meta` › `clientCapabilities` | ဗလာဖြစ်နေသည့်အခါတွင်ပင် တောင်းဆိုချက်တိုင်းတွင် မဖြစ်မနေလိုအပ်သည်။ ယခင်တောင်းဆိုချက်များမှ လုပ်ဆောင်နိုင်စွမ်းများကို ဆာဗာများက ခန့်မှန်းယူခြင်း မပြုရ။ |
| `_meta` › `clientInfo` | ရွေးချယ်နိုင်သည်။ Client များက ပေးပို့သင့်သည်။ ၎င်းသည် ကိုယ်တိုင်ဖော်ပြထားပြီး အတည်မပြုရသေးသောကြောင့် ဆာဗာများသည် လုံခြုံရေးဆုံးဖြတ်ချက်များအတွက် ၎င်းကို အသုံးမပြုသင့်ပါ။ အထောက်အထားအချက်အလက်များကို ဤနေရာတွင်မဟုတ်ဘဲ HTTP ကဲ့သို့ သယ်ယူပို့ဆောင်ရေးယန္တရားရှိ `Authorization` ခေါင်းစီးတွင် ထည့်သွင်းပေးပို့ရသည်။ |
| `result.resultType` | 2026-07-28 ရလဒ်များတွင် မဖြစ်မနေလိုအပ်သည်။ `complete` သည် ဤအရာက နောက်ဆုံးအဖြေဖြစ်ကြောင်း ဖော်ပြသည်။ |
| `result.content` | ကိရိယာထွက်ရလဒ်။ ကိရိယာခေါ်ဆိုမှု မအောင်မြင်သော်လည်း `isError: true`. |
| `result._meta` › `serverInfo` | ပါဝင်သည့် ရလဒ်တစ်ခုအဖြစ် ရှိနေဆဲဖြစ်သည်။ ရွေးချယ်နိုင်သည်။ ဆာဗာများက ပေးပို့သင့်သည်။ ၎င်းသည် `clientInfo`. |

ကဲ့သို့ ကိုယ်တိုင်ဖော်ပြထားသော အချက်အလက်ဖြစ်သည်။ `initialize` ဤတောင်းဆိုချက်မတိုင်မီ handshake မရှိသလို session ID လည်းမရှိပါ။ တစ်ခုချင်းစီသော
တောင်းဆိုချက်တွင် ၎င်း၏ကိုယ်ပိုင် ဗားရှင်းနှင့် လုပ်ဆောင်နိုင်စွမ်းများ ပါဝင်သည်။ HTTP အသုံးပြုသည့်အခါ တူညီသောတန်ဖိုးများကို
တွင်လည်း ထင်ဟပ်ဖော်ပြထားသည် `Mcp-Method`, `Mcp-Name`နှင့် `MCP-Protocol-Version`
ခေါင်းစီးများအကြောင်းကို [HTTP streaming](../06-http-streaming/README.md).
တောင်းဆိုချက်တစ်ခုချင်းစီအတွက် အကွက်များစာရင်းအပြည့်အစုံကို ကြည့်ရန်
[အထွေထွေအကွက်များ: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## စမ်းသပ်ခြင်းနှင့် အမှားရှာဖွေခြင်း

MCP ဆာဗာကို စမ်းသပ်ခြင်းမစတင်မီ ရရှိနိုင်သော ကိရိယာများနှင့် အမှားရှာဖွေရာတွင် လိုက်နာသင့်သော အကောင်းဆုံးနည်းလမ်းများကို နားလည်ထားရန် အရေးကြီးပါသည်။ ထိရောက်သောစမ်းသပ်မှုက ဆာဗာသည် မျှော်မှန်းထားသည့်အတိုင်း အလုပ်လုပ်ကြောင်း သေချာစေပြီး ပြဿနာများကို အမြန်ဖော်ထုတ်ဖြေရှင်းနိုင်စေသည်။ အောက်ပါအပိုင်းတွင် သင်၏ MCP အကောင်အထည်ဖော်မှုကို အတည်ပြုရန် အကြံပြုထားသော နည်းလမ်းများကို ဖော်ပြထားသည်။

MCP တွင် ဆာဗာများကို စမ်းသပ်ပြီး အမှားရှာဖွေရန် ကူညီပေးသည့် ကိရိယာများ ပါရှိသည်-

- **Inspector ကိရိယာ**, ဤဂရပ်ဖစ်မျက်နှာပြင်မှတစ်ဆင့် ဆာဗာသို့ ချိတ်ဆက်ကာ ကိရိယာများ၊ prompt များနှင့် ရင်းမြစ်များကို စမ်းသပ်နိုင်သည်။
- **curl**, curl သို့မဟုတ် HTTP command များ ဖန်တီးလုပ်ဆောင်နိုင်သည့် အခြား client များကဲ့သို့ command-line ကိရိယာများကို အသုံးပြုပြီးလည်း ဆာဗာသို့ ချိတ်ဆက်နိုင်သည်။

### MCP Inspector ကို အသုံးပြုခြင်း

အဆိုပါ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်စေသည့် မြင်ကွင်းဖြင့် စမ်းသပ်ကိရိယာတစ်ခုဖြစ်သည်-

1. **ဆာဗာလုပ်ဆောင်နိုင်စွမ်းများကို ရှာဖွေခြင်း**: ရရှိနိုင်သော ရင်းမြစ်များ၊ ကိရိယာများနှင့် prompt များကို အလိုအလျောက် ရှာဖွေသိရှိခြင်း
2. **ကိရိယာလုပ်ဆောင်မှုကို စမ်းသပ်ခြင်း**: မတူညီသော ပါရာမီတာများကို စမ်းသုံးပြီး တုံ့ပြန်ချက်များကို အချိန်နှင့်တပြေးညီ ကြည့်ရှုခြင်း
3. **ဆာဗာမီတာဒေတာကို ကြည့်ရှုခြင်း**: ဆာဗာအချက်အလက်၊ schema များနှင့် ဖွဲ့စည်းပုံများကို စစ်ဆေးခြင်း

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

တည်ဆောက်ပြီးသား [TypeScript ဖြေရှင်းချက်မှ ဤအမိန့်ကို လုပ်ဆောင်ပါ](./solution/typescript/README.md).
Inspector တွင် ခေတ်မီပရိုတိုကောကာလကို ရွေးပြီး ဆာဗာသို့ ချိတ်ဆက်ကာ
၎င်း၏ကိရိယာများကို စာရင်းပြုစုပါ။ npm registry မှ ဗားရှင်း 2.18.0 ကို မရရှိနိုင်ပါက
ကို ကြည့်ပါ [Inspector သင်ခန်းစာ](../13-mcp-inspector/README.md#installation) တွင် ဖော်ပြထားသော
တရားဝင်ထုတ်ဝေမှုဆိုင်ရာ အခြားနည်းလမ်းကို အသုံးပြုပါ။

ဤ Inspector 0.8.0 ဗားရှင်းအဟောင်း၏ ဖန်သားပြင်ဓာတ်ပုံတွင် ချိတ်ဆက်ထားသော stdio ဆာဗာကို ပြထားသည်-
အစိမ်းရောင် **ချိတ်ဆက်ထားသည်** ညွှန်ပြချက်ကို မြင်နိုင်သည်။ ၎င်း၏ အပြင်အဆင်နှင့် တက်ဘ်များကို Inspector 2.18.0 အတွက်
ကိုးကားစရာအဖြစ် မယူသင့်ပါ။

![Inspector 0.8.0 တွင် ချိတ်ဆက်ထားသော stdio ဆာဗာနှင့် အစိမ်းရောင် ချိတ်ဆက်ထားသည် ညွှန်ပြချက်ကို ပြထားသည်။](../../../../translated_images/my/connected.73d1e042c24075d3.webp)

## ပုံမှန်တပ်ဆင်မှု ပြဿနာများနှင့် ဖြေရှင်းနည်းများ

| ပြဿနာ | ဖြစ်နိုင်သော ဖြေရှင်းနည်း |
|-------|-------------------|
| ချိတ်ဆက်မှုကို ငြင်းပယ်ခံရသည် | ဆာဗာလည်ပတ်နေခြင်းနှင့် ပေါ့တ်မှန်ကန်ခြင်း ရှိ၊မရှိ စစ်ဆေးပါ |
| ကိရိယာလုပ်ဆောင်ရာတွင် အမှားများ | ပါရာမီတာစစ်ဆေးခြင်းနှင့် အမှားကိုင်တွယ်မှုကို ပြန်လည်သုံးသပ်ပါ |
| အထောက်အထားစိစစ်မှု မအောင်မြင်ခြင်း | API သော့များနှင့် ခွင့်ပြုချက်များကို စစ်ဆေးပါ |
| Schema အတည်ပြုခြင်းဆိုင်ရာ အမှားများ | ပါရာမီတာများသည် သတ်မှတ်ထားသော schema နှင့် ကိုက်ညီကြောင်း သေချာပါစေ |
| ဆာဗာ စတင်မရခြင်း | ပေါ့တ်ချင်းတိုက်ဆိုင်မှု သို့မဟုတ် လိုအပ်သော dependency များ မရှိခြင်းကို စစ်ဆေးပါ |
| CORS အမှားများ | မူလရင်းမြစ်ကွဲပြားသည့် တောင်းဆိုမှုများအတွက် သင့်လျော်သော CORS ခေါင်းစီးများကို ပြင်ဆင်ပါ |
| အထောက်အထားစိစစ်မှု ပြဿနာများ | token မှန်ကန်မှုနှင့် ခွင့်ပြုချက်များကို စစ်ဆေးပါ |

## ဒေသတွင်းဖွံ့ဖြိုးရေး

ဒေသတွင်းဖွံ့ဖြိုးရေးအတွက် client တစ်ခုသည် ဆာဗာကို subprocess အဖြစ် စတင်ပြီး
စံထည့်သွင်းမှုနှင့် စံထုတ်ပေးမှုမှတစ်ဆင့် မက်ဆေ့ချ်များ ဖလှယ်နိုင်သည် (stdio)။
[TypeScript ဖြေရှင်းချက်](./solution/typescript/README.md) တွင် ၎င်းကို တည်ဆောက်ပုံကို ရှင်းပြထားသည်
နှင့် လည်ပတ်ပုံကို ဖော်ပြထားသည်။ ၎င်းသည် stdin တွင် MCP မက်ဆေ့ချ်များကို စောင့်ဆိုင်းပြီး HTTP ပေါ့တ်ကို ဖွင့်မည်မဟုတ်ပါ။
browser URL ဖြင့် ၎င်းထံ ချိတ်ဆက်ရန် မကြိုးစားပါနှင့်။

## သင်၏ ပထမဆုံး MCP ဆာဗာကို တည်ဆောက်ခြင်း

ယခင်သင်ခန်းစာတွင် [အခြေခံသဘောတရားများကို](../../01-CoreConcepts/README.md) လေ့လာခဲ့ပြီးဖြစ်သည်။ ယခုအခါ ထိုအသိပညာကို လက်တွေ့အသုံးချရမည့်အချိန်ဖြစ်သည်။

### ဆာဗာတစ်ခု လုပ်ဆောင်နိုင်သည့်အရာများ

ကုဒ်မရေးမီ ဆာဗာတစ်ခု လုပ်ဆောင်နိုင်သည့်အရာများကို ပြန်လည်သတိရကြပါစို့-

ဥပမာအားဖြင့် MCP ဆာဗာတစ်ခုသည်-

- ဒေသတွင်းဖိုင်များနှင့် ဒေတာဘေ့စ်များကို ဝင်ရောက်အသုံးပြုနိုင်သည်
- အဝေးရှိ API များသို့ ချိတ်ဆက်နိုင်သည်
- တွက်ချက်မှုများ ပြုလုပ်နိုင်သည်
- အခြားကိရိယာများနှင့် ဝန်ဆောင်မှုများနှင့် ပေါင်းစည်းနိုင်သည်
- အပြန်အလှန်အသုံးပြုရန် user interface တစ်ခု ပေးနိုင်သည်

ကောင်းပါပြီ၊ ဆာဗာကို ဘာလုပ်စေနိုင်သည်ကို သိပြီဖြစ်၍ ကုဒ်စရေးကြပါစို့။

## လေ့ကျင့်ခန်း: ဆာဗာတစ်ခု ဖန်တီးခြင်း

ဘာသာစကားတစ်ခုကို ရွေးချယ်ပြီး အဆင့်တစ်ခုစီရှိ ၎င်း၏အပိုင်းကို လိုက်နာပါ။ ဆာဗာဖန်တီးရန်-

- MCP SDK ကို ထည့်သွင်းပါ။
- ပရောဂျက်တစ်ခု ဖန်တီးပြီး ၎င်း၏ဖွဲ့စည်းပုံကို ပြင်ဆင်ပါ။
- ဆာဗာကုဒ်ကို ရေးသားပါ။
- ဆာဗာကို စမ်းသပ်ပါ။

### -၁- ပရောဂျက်ဖန်တီးခြင်း

#### TypeScript

ထည့်သွင်းထားပြီးသား [TypeScript ဖြေရှင်းချက်ကို](solution/typescript/README.md)အသုံးပြုပါ၊ သို့မဟုတ် ES module ပရောဂျက်အသစ်တစ်ခု ဖန်တီးပါ-

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Java အတွက် Spring Boot ပရောဂျက်တစ်ခု ဖန်တီးပါ-

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

zip ဖိုင်ကို ဖြည်ပါ-

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

အောက်ပါ ပြည့်စုံသောဖွဲ့စည်းမှုကို သင့် *pom.xml* ဖိုင်ထဲသို့ ထည့်ပါ-

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>2.1.0</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

ထည့်သွင်းထားပြီးသား နမူနာတွင် Spring Boot 4.1.2၊ Spring AI 2.1.0၊ MCP Java SDK
2.2.0 နှင့် Java 25 ကို အသုံးပြုထားသည်။ snapshot သို့မဟုတ် milestone repository များ မလိုအပ်ပါ။

ကိုယ်တိုင်ပါဝင်သော ခေတ်မီပရိုတိုကောကို ရွေးချယ်ပြီး ဤနေရာတွင် ဝန်ဆောင်မှုပေးပါ `/mcp`ကို
*src/main/resources/application.properties*. သယ်ယူပို့ဆောင်ရေး၏
မူလဆက်တင်ကို အားမကိုးပါနှင့်၊ အဟောင်း session အခြေပြု Streamable HTTP ပုံစံကိုလည်း အစားထိုးအသုံးမပြုပါနှင့်-

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

ဒေသတွင်း HTTP ဆာဗာအတွက် ထည့်သွင်းထားပြီးသား
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
ကို သင့်ပရောဂျက်ရှိ တူညီသော package လမ်းကြောင်းသို့ ကူးယူပါ။ ၎င်းသည် loopback ဝင်ရောက်မှုအတွက် Host နှင့် Origin ခေါင်းစီးများကို အတည်ပြုသည်။
ဤဆာဗာသည် ဒေသတွင်းနမူနာတစ်ခုသာဖြစ်ပြီး လုံခြုံရေးကာကွယ်ထားသော အဝေးဖြန့်ချိမှု
မဟုတ်ပါ။

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -၂- မှီခိုမှုများ ထည့်သွင်းခြင်း

ပရောဂျက်ကို ဖန်တီးပြီးပြီဖြစ်သဖြင့် ယခု မှီခိုမှုများ ထည့်သွင်းကြပါစို့-

#### TypeScript

Node.js 26.14.0 LTS ကို အသုံးပြုပါ။ အပိုင်းခွဲ SDK ကို ထည့်သွင်းပါ၊ အဟောင်း monolithic package ကို မသုံးပါနှင့်-

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

macOS သို့မဟုတ် Linux တွင် ပတ်ဝန်းကျင်ကို ဖွင့်ရန် `source venv/bin/activate`
အစား ထိုအမိန့်ကို အသုံးပြုပါ။

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -၃- ပရောဂျက်ဖိုင်များ ဖန်တီးခြင်း

#### TypeScript

အဆိုပါ [ဖြေရှင်းချက်ပက်ကေ့ချ်တွင်](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) ပြန်လည်ထုတ်လုပ်နိုင်သော lockfile နှင့် build script များ ပါဝင်သည်။ ၎င်း၏ `tsconfig.json`ကို အသုံးပြုပြီး `src/index.ts`ဖြင့် တည်ဆောက်ပါ `npm run build`.

#### Python

အမည်ရှိသော ဖိုင်တစ်ခုကို ဖန်တီးပါ *server.py* သင်၏ တည်းဖြတ်ကိရိယာတွင်။

#### .NET

လိုအပ်သော NuGet ပက်ကေ့ချ်များကို ထည့်သွင်းပါ (ဤသင်ခန်းစာတွင် .NET 10 SDK ကို အသုံးပြုသည်):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot ပရောဂျက်များအတွက် ပရောဂျက်ဖွဲ့စည်းပုံကို အလိုအလျောက် ဖန်တီးပေးသည်။

#### Rust

Rust တွင် *src/main.rs* ဖိုင်ကို သင်အမိန့်ကို လုပ်ဆောင်သည့်အခါ မူလအတိုင်း ဖန်တီးပေးသည် `cargo init`။ ဖိုင်ကိုဖွင့်ပြီး မူလကုဒ်ကို ဖျက်ပါ။

### -၄- ဆာဗာကုဒ် ဖန်တီးခြင်း

#### TypeScript

ခေတ်မီဆာဗာနှင့် ဝန်ဆောင်မှုပေးသည့် entry ကို import လုပ်ပါ။ မှတ်ပုံတင်မှုများကို factory တစ်ခုတွင် ထည့်ပါ။ ဝန်ဆောင်မှုပေးသည့် entry က ရှာဖွေမှု၊ တောင်းဆိုချက်တစ်ခုချင်းစီဆိုင်ရာ မီတာဒေတာနှင့် wire ရလဒ်အကွက်များကို ထည့်ပေးသည်။

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Java အတွက် အဓိကဆာဗာအစိတ်အပိုင်းများကို ဖန်တီးပါ။ ပထမဦးစွာ main application class ကို ပြင်ဆင်ပါ-

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

calculator ဝန်ဆောင်မှုကို ဖန်တီးပါ *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>ရွေးချယ်နိုင်သော Java ရောဂါရှာဖွေရေးအစိတ်အပိုင်းများ</summary>

ဤထပ်တိုးမှုများသည် ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် ဆာဗာကို လုံခြုံစေမည်
မဟုတ်ပါ။ အဝေးတွင် ဖြန့်ချိရန် ထပ်မံထိန်းချုပ်မှုများ လိုအပ်သည်။

စတင်ချိန်ဖွဲ့စည်းမှုတစ်ခု ဖန်တီးပါ *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

ကျန်းမာရေးစစ်ဆေးရေး controller တစ်ခု ဖန်တီးပါ *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

exception handler တစ်ခု ဖန်တီးပါ *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

စိတ်ကြိုက် banner တစ်ခု ဖန်တီးပါ *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

အောက်ပါကုဒ်ကို *src/main.rs* ဖိုင်၏ အပေါ်ဆုံးတွင် ထည့်ပါ။ ၎င်းသည် သင့် MCP server အတွက် လိုအပ်သော စာကြည့်တိုက်များနှင့် မော်ဂျူးများကို တင်သွင်းပေးသည်။

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

ဂဏန်းနှစ်လုံးကို ပေါင်းနိုင်သော ရိုးရှင်းသည့် calculator server တစ်ခုကို ဖန်တီးပါမည်။ Calculator request ကို ကိုယ်စားပြုရန် struct တစ်ခု ဖန်တီးကြပါစို့။

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

ထို့နောက် calculator server ကို ကိုယ်စားပြုရန် struct တစ်ခု ဖန်တီးပါ။ ဤ struct တွင် tool များကို မှတ်ပုံတင်ရန် အသုံးပြုသည့် tool router ပါဝင်မည်ဖြစ်သည်။

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

ယခု ကျွန်ုပ်တို့သည် `Calculator` struct ကို အကောင်အထည်ဖော်၍ server instance အသစ်တစ်ခု ဖန်တီးနိုင်ပြီး၊ server အချက်အလက်များ ပေးရန် server handler ကိုလည်း အကောင်အထည်ဖော်နိုင်သည်။

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

နောက်ဆုံးတွင် server ကို စတင်ရန် main function ကို အကောင်အထည်ဖော်ရမည်။ ဤ function သည် `Calculator` struct ၏ instance တစ်ခုကို ဖန်တီးပြီး standard input/output မှတစ်ဆင့် ၎င်းကို ဆောင်ရွက်ပေးမည်။

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

ယခု server သည် မိမိအကြောင်း အခြေခံအချက်အလက်များ ပေးရန် အသင့်ဖြစ်နေပါပြီ။ ထို့နောက် ပေါင်းခြင်းလုပ်ဆောင်ရန် tool တစ်ခု ထည့်ပါမည်။

### -၅- Tool နှင့် resource တစ်ခု ထည့်ခြင်း

အောက်ပါကုဒ်ကို ထည့်၍ tool နှင့် resource တစ်ခု ထည့်ပါ။

#### TypeScript

Factory အတွင်း schema အပြည့်အစုံပါသော tool တစ်ခုနှင့် resource template တစ်ခုကို မှတ်ပုံတင်ပါ။

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

Tool ရလဒ်များတွင် `content`ပါဝင်ပြီး၊ resource ရလဒ်များတွင် `contents`ပါဝင်သည်။ SDK သည် `resultType: "complete"` ကို wire boundary တွင် ထည့်ပေးသည်။

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

အထက်ပါကုဒ်တွင် ကျွန်ုပ်တို့သည်-

- ပါရာမီတာများကို လက်ခံသည့် `add` tool တစ်ခုကို သတ်မှတ်ခဲ့ပြီး `a` နှင့် `b`နှစ်ခုစလုံးသည် ကိန်းပြည့်များဖြစ်သည်။
- ပါရာမီတာတစ်ခုကို လက်ခံသည့် `greeting` အမည်ရှိ resource တစ်ခုကို ဖန်တီးခဲ့ပြီး `name`.

#### .NET

ဤကုဒ်ကို သင့် Program.cs ဖိုင်တွင် ထည့်ပါ။

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

ယခင်အဆင့်တွင် tool များကို ဖန်တီးပြီးဖြစ်သည်။

#### Rust

အတွင်း tool အသစ်တစ်ခု ထည့်ပါ `impl Calculator` block:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -၆- နောက်ဆုံးကုဒ်

Server စတင်နိုင်ရန် လိုအပ်သည့် နောက်ဆုံးကုဒ်ကို ထည့်ကြပါစို့။

#### TypeScript

Legacy connection ကို လက်ဖြင့် ချိတ်ဆက်မည့်အစား factory ကို ဆောင်ရွက်ပေးပါ။ ပြီးပြည့်စုံသော `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

အောက်ပါအကြောင်းအရာပါသော Program.cs ဖိုင်တစ်ခု ဖန်တီးပါ။

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

သင့်အပလီကေးရှင်း၏ main class အပြည့်အစုံသည် အောက်ပါအတိုင်း ဖြစ်သင့်သည်။

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Rust server အတွက် နောက်ဆုံးကုဒ်သည် အောက်ပါအတိုင်း ဖြစ်သင့်သည်။

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -၇- Server ကို စမ်းသပ်ခြင်း

အောက်ပါ command ဖြင့် server ကို စတင်ပါ။

#### TypeScript

Client နှင့် မချိတ်ဆက်မီ build လုပ်ပါ။

```sh
npm run build
```

`npm start` သည် stdin မှ JSON-RPC ကို စောင့်ဆိုင်းသည်။ ပုံမှန်အားဖြင့် client သို့မဟုတ် Inspector က ဤ process ကို ကိုယ်တိုင် စတင်ပေးသည်။

#### Python

```sh
mcp run server.py
```

Server သည် stdio မှတစ်ဆင့် client ကို စောင့်ဆိုင်းသည်။
ကို မစတင်မီ Ctrl+C ဖြင့် ၎င်းကို ရပ်ပါ။ Inspector သည် ၎င်း၏ကိုယ်ပိုင် server process ကို စတင်ပေးသည်။

#### .NET

Project လမ်းညွှန်မှ-

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Server ကို format လုပ်ပြီး run ရန် အောက်ပါ command များကို အသုံးပြုပါ။

```sh
cargo fmt
cargo run
```

### -၈- Inspector ကို အသုံးပြု၍ လုပ်ဆောင်ခြင်း

Inspector သည် သင့် server ကို စတင်ပေးနိုင်ပြီး အလုပ်လုပ်ပုံကို စမ်းသပ်ရန် ၎င်းနှင့် အပြန်အလှန် လုပ်ဆောင်နိုင်စေသည့် အသုံးဝင်သော tool တစ်ခုဖြစ်သည်။ စတင်ကြပါစို့။

> [!NOTE]
> သင့် runtime အတွက် server ကို run ရန် command ပါဝင်သောကြောင့် "command" အကွက်တွင် ပြထားသည့်အရာသည် ကွဲပြားနိုင်သည်/

#### TypeScript

ခေတ်မီ discovery ဖွင့်ထားသော Inspector 2.18.0 ကို run ပါ။

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Protocol ခေတ်ကို **modern** ကိုလည်း Inspector UI တွင် ရွေးပါ။ Client တစ်ခုသည် `2026-07-28`ကို သတ်မှတ်ထားရမည်။ SDK client ၏ မူလတန်ဖိုးမှာ legacy ဖြစ်သည်။

#### Python

ပါဝင်သည့် လမ်းညွှန်မှ `server.py`၊ သတ်မှတ်ထားသော Inspector ကို စတင်ပါ။

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Script များကို run ရန် command နှင့် argument များ သတ်မှတ်နိုင်သည့် tool သို့မဟုတ် IDE ကို အသုံးပြုပါက၊ 
သတ်မှတ်ရန် `python` အကွက်တွင် `Command` နှင့် `server.py` အဖြစ် `Arguments`သတ်မှတ်ပါ။ ၎င်းက script ကို မှန်ကန်စွာ run စေသည်။

#### .NET

Project လမ်းညွှန်မှ-

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

သင့် calculator server အလုပ်လုပ်နေကြောင်း သေချာစေပြီးနောက် Inspector ကို စတင်ပါ။

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector ဝဘ်အင်တာဖေ့စ်တွင်-

1. သယ်ယူပို့ဆောင်မှုအမျိုးအစားအဖြစ် "Streamable HTTP" ကို ရွေးပါ
2. URL ကို အောက်ပါအတိုင်း သတ်မှတ်ပါ- `http://127.0.0.1:8080/mcp`
3. "Connect" ကို နှိပ်ပါ

အောက်ပါ Inspector 0.10.2 အဟောင်း၏ screenshot တွင် tool ရလဒ်တစ်ခုကို ပြထားသည်။ ၎င်း
သည် ယခုအသုံးပြုနေသော Java စနစ်ထည့်သွင်းမှု မဟုတ်ဘဲ ဖယ်ရှားသတ်မှတ်ထားသော HTTP+SSE သယ်ယူပို့ဆောင်မှုကို ပြထားသည်။

![Legacy HTTP+SSE မှတစ်ဆင့် divide ရလဒ်ကို ပြသထားသော Inspector 0.10.2။](../../../../translated_images/my/tool.163d33e3ee307e20.webp)

ထို့နောက် server နှင့် အပြန်အလှန် လုပ်ဆောင်ပါ။

နောက် screenshot နှစ်ခုတွင် မတူညီသော stdio server ဖြင့် Inspector 0.8.0 ကို ပြထားသည်။
၎င်းတို့သည် ချိတ်ဆက်မှုအခြေအနေကိုသာ ဖော်ပြပြီး Java စနစ်ထည့်သွင်းမှု သို့မဟုတ်
လက်ရှိ Inspector အပြင်အဆင်ကို မဖော်ပြပါ။

![ချိတ်ဆက်မှုဖြတ်ထားသော stdio server နှင့် Connect ခလုတ်ကို ပြထားသော Inspector 0.8.0။](../../../../translated_images/my/connect.141db0b2bd05f096.webp)

1. Server သို့ ချိတ်ဆက်ပါ။ အောက်ပါ screenshot အဟောင်းတွင် အစိမ်းရောင်
   **ချိတ်ဆက်ထားသည်** အညွှန်းကို ပြထားသည်။

   ![ချိတ်ဆက်ထားသော stdio server နှင့် အစိမ်းရောင် Connected အညွှန်းကို ပြထားသော Inspector 0.8.0။](../../../../translated_images/my/connected.73d1e042c24075d3.webp)

1. ကို ရွေးပြီး **Tools**, ကို ရွေးချယ်ရန် tool စာရင်းကို ပြသကာ `add`ပါရာမီတာတန်ဖိုးများကို ဖြည့်ပါ။

   အောက်ပါ stdio screenshot အဟောင်းတွင် `add` ရလဒ်ကို ပြထားသည်-

   ![ပေါင်းရန် ထည့်သွင်းတန်ဖိုး 7 နှင့် 9၊ ရလဒ် 16 ကို ပြထားသော Inspector 0.8.0။](../../../../translated_images/my/ran-tool.a5a6ee878c1369ec.webp)

ဂုဏ်ယူပါတယ်၊ သင်၏ ပထမဆုံး server ကို ဖန်တီးပြီး run နိုင်ခဲ့ပါပြီ!

#### Rust

MCP Inspector CLI ဖြင့် Rust server ကို run ရန် အောက်ပါ command ကို အသုံးပြုပါ။

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### တရားဝင် SDK များ

MCP တွင် ဘာသာစကားအမျိုးမျိုးအတွက် တရားဝင် SDK များ ရှိသည်-

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft နှင့် ပူးပေါင်း၍ ထိန်းသိမ်းထားသည်
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI နှင့် ပူးပေါင်း၍ ထိန်းသိမ်းထားသည်
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - တရားဝင် TypeScript အကောင်အထည်ဖော်မှု
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - တရားဝင် Python အကောင်အထည်ဖော်မှု
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - တရားဝင် Kotlin အကောင်အထည်ဖော်မှု
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI နှင့် ပူးပေါင်း၍ ထိန်းသိမ်းထားသည်
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - တရားဝင် Rust အကောင်အထည်ဖော်မှု

## အဓိက မှတ်သားရန်အချက်များ

- ဘာသာစကားအလိုက် SDK များဖြင့် MCP ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်ကို အလွယ်တကူ စနစ်ထည့်သွင်းနိုင်သည်
- MCP server များ တည်ဆောက်ရာတွင် ရှင်းလင်းသော schema များဖြင့် tool များကို ဖန်တီး၍ မှတ်ပုံတင်ရသည်
- ယုံကြည်စိတ်ချရသော MCP အကောင်အထည်ဖော်မှုများအတွက် စမ်းသပ်ခြင်းနှင့် အမှားရှာခြင်းသည် မရှိမဖြစ်လိုအပ်သည်

## နားလည်မှုကို စစ်ဆေးပါ

Client တစ်ခုက server tool ကို ခေါ်သည့်အခါ ဘာဖြစ်သနည်း။ Server သည် tool
handler ကို လုပ်ဆောင်ပြီး ရလဒ်ကို client သို့ ပြန်ပေးသည်။ ဘေးကင်းသော handler တစ်ခုသည်
၎င်း၏ ထည့်သွင်းတန်ဖိုးများကို စစ်ဆေးအတည်ပြုရမည်။

## နမူနာများ

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## လေ့ကျင့်ခန်း

သင်နှစ်သက်ရာ tool ပါဝင်သည့် ရိုးရှင်းသော MCP server တစ်ခု ဖန်တီးပါ-

1. သင်နှစ်သက်ရာ ဘာသာစကားဖြင့် tool ကို အကောင်အထည်ဖော်ပါ (.NET၊ Java၊ Python၊ TypeScript သို့မဟုတ် Rust).
2. ထည့်သွင်းပါရာမီတာများနှင့် ပြန်ပေးမည့်တန်ဖိုးများကို သတ်မှတ်ပါ။
3. Server သည် ရည်ရွယ်ထားသည့်အတိုင်း အလုပ်လုပ်ကြောင်း သေချာစေရန် inspector tool ကို run ပါ။
4. အမျိုးမျိုးသော ထည့်သွင်းတန်ဖိုးများဖြင့် အကောင်အထည်ဖော်မှုကို စမ်းသပ်ပါ။

## အဖြေ

[အဖြေ](./solution/README.md)

## ထပ်ဆောင်းရင်းမြစ်များ

- [Azure တွင် Model Context Protocol ကို အသုံးပြု၍ Agent များ တည်ဆောက်ခြင်း](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## နောက်တစ်ဆင့်

နောက်တစ်ခု- [MCP Client များနှင့် စတင်အသုံးပြုခြင်း](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
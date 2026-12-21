# Skills၊ Server Cards နှင့် Events ကို နှိုင်းယှဉ်ခြင်း

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills၊ Server Cards နှင့် Events တို့သည် တရားဝင် MCP တိုးချဲ့မှုများဖြစ်သည်။ ၎င်းတို့သုံးခုစလုံးသည်
တွင် **Beta**: "အမှန်တကယ်အသုံးပြုမှုကို ကြိုဆိုပါသည်။ အပြောင်းအလဲကြီးများကို မှတ်တမ်းတင်ထားသည်။" တစ်ခုစီသည်
မဟုတ်သည့်အရာတစ်ခုခုဟု မှားယွင်းထင်မြင်ရန် လွယ်ကူပြီး၊ ၎င်းတို့ထဲမှ မည်သည့်အရာကမျှ တစ်စုံတစ်ရာလုပ်ဆောင်ရန် ခွင့်ပြုချက်မဟုတ်ပါ။
ဤစာမျက်နှာတွင် တစ်ခုစီက မည်သည့်အရာကို စံသတ်မှတ်ပေးသည်၊ ၎င်း၏လုပ်ဆောင်ပုံ
မည်သို့ရှိသည်၊ မည်သည့်အရာကို သက်သေမပြနိုင်သည်တို့ကို ရှင်းပြထားသည်။

ဟိုတယ်တစ်ခုကို စဉ်းစားကြည့်ပါ။ Skill ဆိုသည်မှာ ဧည့်ကြိုက သင့်အား ပေးသည့်၊
ထိုဧည့်ကြိုက ပေးထားကြောင်း တံဆိပ်တုံးထုထားသည့် လုပ်ထုံးလုပ်နည်းစာရွက်ဖြစ်သည်။ Server Card ဆိုသည်မှာ အပြင်ဘက်ရှိ ဆိုင်းဘုတ်ဖြစ်သည်။
Event ဆိုသည်မှာ ပါဆယ်ရောက်လာသည့်အခါ ဧည့်ကြိုက သင့်အခန်းသို့ ဖုန်းဆက်အကြောင်းကြားခြင်းဖြစ်သည်။ သင်သည်
လုပ်ထုံးလုပ်နည်းကို လိုက်နာမီ ဖတ်ရှုမည်၊ ဆိုင်းဘုတ်နှင့် ဧည့်ကြိုရှိသူကို တိုက်စစ်မည်၊
ပြီးလျှင် ပါဆယ်ယူရန် အောက်ဆင်းမည်၊ မဆင်းမည်ကို ကိုယ်တိုင်ဆုံးဖြတ်မည်။

တိုးချဲ့မှုများကို မူလအနေအထားတွင် ပိတ်ထားသည်။ ဆာဗာတစ်ခုက တိုးချဲ့မှုတစ်ခုကို ကြော်ငြာရာတွင်
`server/discover`၌ ကြေညာပြီး၊ ကြေညာချက်ကို မြင်ကာ ရွေးချယ်အသုံးပြုရန် သဘောတူမှသာ ကလိုင်းယင့်က ၎င်းကို အသုံးပြုသည်။
ဤလက်တွေ့သင်ခန်းစာတွင် သတ်မှတ်ထားသည့် Python SDK `mcp==2.3.0`တွင် မူလတပ်ဆင်ထားသော
သုံးခုအနက် မည်သည့်တစ်ခုကိုမျှ ပံ့ပိုးမှုမရှိပါ။ ၎င်း၏ source ကို ရှာဖွေကြည့်ရာတွင် `skills/list`,
`skills/get`, `events/list`, `events/poll`သို့မဟုတ် `server-card`ကို မတွေ့ရပါ။ ထို့ကြောင့်
ဤစာမျက်နှာတွင် လက်တွေ့လုပ်ဆောင်နိုင်သည့် တစ်ခုတည်းသောအပိုင်းမှာ Server Card ရွေးချယ်စရာဖြစ်ပြီး၊ ၎င်းကို လက်တွေ့သင်ခန်းစာက
ကိုယ်တိုင် အကောင်အထည်ဖော်ထားသည်။

## အကျဉ်းချုပ်

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **တိုးချဲ့မှု** | `io.modelcontextprotocol/skills` | MCP Server Card၊ မီဒီယာအမျိုးအစား `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **အဆင့်** | Beta၊ ရည်ရွယ်ထားသည့်အရာကို မဖော်ပြရသေး | Beta၊ ရည်ရွယ်ထားသည့်အရာကို မဖော်ပြရသေး | Beta၊ ရည်ရွယ်ထားသည့်အရာကို မဖော်ပြရသေး |
| **တိုးချဲ့မှုများအနှစ်ချုပ်တွင် Beta ဟု ဖော်ပြထားသည့်နေ့သည်** | 2026-10-29 (spec ကိုလည်း `specification/beta/` ထိုနေ့တွင် ပြောင်းလဲခဲ့သည်) | 2026-10-29 | 2026-11-20 (spec ကို 2026-11-19 တွင် Beta အဖြစ် ထည့်သွင်းခဲ့သည်) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), အတည်ပြုပြီး။ 2026-04-23 တွင် ဖွင့်ခဲ့ပြီး 2026-09-13 တွင် ပေါင်းစည်းခဲ့သည်။ | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), အတည်ပြုပြီး။ 2026-01-21 တွင် ဖွင့်ခဲ့ပြီး 2026-10-06 တွင် ပေါင်းစည်းခဲ့သည်။ | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), အတည်ပြုပြီး။ 2026-10-05 တွင် ဖွင့်ခဲ့ပြီး 2026-11-19 တွင် ပေါင်းစည်းခဲ့သည်။ |
| **စံသတ်မှတ်ပေးသည့်အရာ** | MCP မှတစ်ဆင့် Agent Skills များကို ပေးဆောင်ခြင်း- `skills/list`, `skills/get`၊ ရွေးချယ်နိုင်သော `resources/directory/read`၊ ထို့အပြင် frontmatter နှင့် ဖိုင် digest များစာရင်းပါသော skill entry တစ်ခု။ ဖိုင်များကို `resources/read`. | မချိတ်ဆက်မီ ဆာဗာတစ်ခု၏ အထောက်အထားနှင့် ချိတ်ဆက်မှုအသေးစိတ်များကို ဖော်ပြသည့် JSON စာရွက်စာတမ်းတစ်ခုဖြစ်ပြီး၊ AI Catalog တွင် ရှာတွေ့နိုင်သည် `/.well-known/ai-catalog.json` | upstream event များကို argument များဖြင့် စာရင်းသွင်းခြင်း- `events/list`၊ ထို့နောက် (`events/poll`)၊ push (`events/stream`)သို့မဟုတ် webhook (`events/subscribe`) ပြန်လည်ဆက်လက်နိုင်သော cursor ဖြင့် ပေးပို့ခြင်း |
| **မည်သူက ပေးဆောင်သနည်း** | သင်၏ MCP ချိတ်ဆက်မှုမှတစ်ဆင့် ချိတ်ဆက်ထားသော MCP ဆာဗာ | HTTP origin တစ်ခုပေါ်ရှိ ဆာဗာအော်ပရေတာ။ Catalog တစ်ခုက အခြား domain များရှိ card များကို ညွှန်ပြနိုင်သည်။ | မေးလ် သို့မဟုတ် ဖြစ်ရပ်များကဲ့သို့ upstream စနစ်တစ်ခုကို ချိတ်ဆက်ပေးသည့် MCP ဆာဗာ |
| **မည်သည့်အချိန်တွင် ဖတ်ရှုသနည်း** | ပြီးနောက် `server/discover` တိုးချဲ့မှုကို ကြော်ငြာသည့်အခါ၊ host က ၎င်း၏ skill စာရင်းကို ပြုလုပ်သည့်အခါ သို့မဟုတ် model သို့မဟုတ် အသုံးပြုသူက skill တစ်ခုကို ရွေးချယ်သည့်အခါ | ဥပမာ ချိတ်ဆက်မှုကို သတ်မှတ်ရန် အဝေးရှိ HTTP ဆာဗာသို့ မချိတ်ဆက်မီ | ပြီးနောက် `server/discover` တိုးချဲ့မှုကို ကြော်ငြာသည့်အခါ၊ စာရင်းသွင်းချိန်နှင့် event တစ်ခုရောက်လာတိုင်း |
| **မည်သည့်အရာကို သက်သေမပြနိုင်သနည်း** | ထို skill သည် ဘေးကင်းကြောင်း သို့မဟုတ် သင်ထင်ထားသည့်သူက ရေးသားထားကြောင်းကို မသက်သေပြပါ။ Digest များက ဖိုင်သည် entry နှင့် ကိုက်ညီကြောင်းသာ သက်သေပြပြီး၊ ၎င်းတို့အနက် မည်သည့်အရာကိုမျှ ယုံကြည်စိတ်ချရကြောင်း မသက်သေပြပါ။ Skill အမည်က ရေးသားသူ သို့မဟုတ် ထောက်ခံချက်ကို မဖော်ပြပါ။ | တရားဝင်အာဏာရှိသည့် မည်သည့်အရာကိုမျှ မဆိုလိုပါ။ လုံခြုံရေး သို့မဟုတ် ဝင်ရောက်ခွင့်ထိန်းချုပ်မှုဆိုင်ရာ ဆုံးဖြတ်ချက်များအတွက် card ပါ အကြောင်းအရာကို တရားဝင်အာဏာရှိသည်ဟု ကလိုင်းယင့်များက မယူဆရပါ။ တိုးချဲ့မှု ပံ့ပိုးမှုသည် အသုံးပြုသူတစ်ဦးချင်းအလိုက် ကွဲပြားနိုင်သည်။ Card တွင် tool များကို စာရင်းမပြုထားပါ။ | payload သည် မှန်ကန်ကြောင်း သို့မဟုတ် ဘေးကင်းကြောင်းကို မသက်သေပြပါ။ Payload များသည် tool ရလဒ်များကဲ့သို့ ယုံကြည်စိတ်ချ၍မရပါ။ Event တစ်ခုကို လက်ခံရရှိခြင်းက agent ကို လုပ်ဆောင်ရန် ခွင့်မပြုပါ။ |
| **အောက်ပါတို့နှင့် မတူပါ** | ဥပမာ [Microsoft Foundry agent များရှိ skills (အစမ်းသုံးအဆင့်)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)၊ ထိုထုတ်ကုန်အတွင်း သင်ရေးသားပြီး ဗားရှင်းသတ်မှတ်သည့်အရာ။ Host များက MCP မှပေးသော skill တစ်ခုကို အယောင်ဆောင်ခွင့်မပေးရသည့် ဒေသတွင်းဖိုင်စနစ်ရှိ skills များ။ Model ကို ညွှန်ကြားခြင်းမဟုတ်ဘဲ ဆာဗာပေါ်တွင် အလုပ်လုပ်သည့် tool တစ်ခု။ | registry တစ်ခု `server.json`၊ publisher က စစ်မှန်ကြောင်း အတည်ပြုပြီးသော namespace အောက်မှ MCP Registry သို့ တင်သွင်းသည့်အရာ။ `server/discover`၊ ချိတ်ဆက်မှုတစ်ခုချင်းစီအလိုက် ပြောင်းလဲနေသည့် တိုက်ရိုက်အခြေအနေ။ သင်ခေါ်ဆိုခွင့်ရှိသော tool များကို အသုံးပြုသူတစ်ဦးချင်းအလိုက် စာရင်းပြုစုသည့် catalog တစ်ခု။ | `notifications/tools/list_changed` နှင့် ကျန် `list_changed` မိသားစု၊ စာရင်းတစ်ခု ပြောင်းလဲသွားကြောင်းသာ ပြသပြီး argument၊ payload သို့မဟုတ် cursor မပါဝင်သည့်အရာများ။ `notifications/resources/updated`. ကလိုင်းယင့်က ကိုယ်တိုင်စတင်ခဲ့သည့် လုပ်ဆောင်မှုကို ခြေရာခံသည့် Tasks များ။ |
| **ဤလက်တွေ့သင်ခန်းစာတွင် ပံ့ပိုးမှု `mcp==2.3.0`** | မရှိ | မရှိပါ။ ဤလက်တွေ့သင်ခန်းစာသည် ကိုယ်ပိုင်ကုဒ်ဖြင့် card များကို ရယူပြီး အတည်ပြုသည်။ | မရှိ |
| **ဤလက်တွေ့သင်ခန်းစာတွင်** | ဤနေရာတွင် နှိုင်းယှဉ်ထားပြီး လက်တွေ့မလုပ်ဆောင်ထားပါ | အောက်ပါ [Beta ရွေးချယ်စရာ](README.md#elective-check-a-server-card-against-serverdiscover) | ဤနေရာတွင် နှိုင်းယှဉ်ထားပြီး လက်တွေ့မလုပ်ဆောင်ထားပါ |

Registry စာရင်း၊ Server Card၊ `server/discover`နှင့် `tools/list`
ကို ဘေးချင်းယှဉ်ကြည့်ရန်
[ဆာဗာတစ်ခုအကြောင်း သိရှိရန် နည်းလမ်းလေးမျိုး](README.md#four-ways-to-learn-about-a-server).

## မူလနေရာနှင့် ချိတ်ဆက်ထားသော Skills ရှာဖွေမှု

Skill တစ်ခု၏ အထောက်အထားမှာ ၎င်းကို ပေးဆောင်သည့် ဆာဗာအတွက် host က သတ်မှတ်ထားသော အမည်နှင့် ၎င်း၏ URI
တို့အတွဲဖြစ်သည်။ ဆာဗာနှစ်ခုစလုံးက
`skill://refunds/SKILL.md`ကို ပေးဆောင်နိုင်သော်လည်း ၎င်းတို့သည် ဆက်စပ်မှုမရှိသော skill နှစ်ခုဖြစ်သည်။

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. ဆာဗာက ကြေညာသည် `resources` နှင့် `io.modelcontextprotocol/skills` တွင်
   `server/discover`ကို ကလိုင်းယင့်များက ခေါ်ဆိုပြီး `skills/list` နှင့် `skills/get` ကို ကြေညာချက်ကို မြင်ပြီးမှသာ
   ခေါ်ဆိုသည်။
2. `skills/list` သည် skill တစ်ခုစီ၏ frontmatter နှင့်
   ၎င်း၏ ဖိုင်အားလုံး၏ ပြည့်စုံသော manifest ကို SHA-256 digest နှင့် အရွယ်အစားများအပါအဝင် ပြန်ပေးသည်။ Host တွင် URI တစ်ခုသာရှိပါက
   `skills/get` ထို entry တစ်ခုတည်းကို ပြန်ပေးသည်။ မသိရှိသော URI ဖြစ်ပါက `-32602`.
3. Host က စာရင်းပါဖိုင်တစ်ခုကို ဖတ်သည့်အခါ အရွယ်အစားနှင့် digest ကို အတည်ပြုရမည်ဖြစ်ပြီး၊
   ကိုက်ညီမှုမရှိသော အကြောင်းအရာကို အသုံးမပြုရပါ။ ထို့အပြင်
   `SKILL.md` frontmatter ကို entry နှင့် တိုက်စစ်ရမည်။
4. Skill အကြောင်းအရာသည် model context ထဲသို့ ဝင်ရောက်သည့်နေရာ၌ ၎င်း၏ မူလဆာဗာကို Host များက အမှတ်အသားပြုရမည်ဖြစ်ပြီး၊ ဆာဗာများကို
   host က သတ်မှတ်ပေးထားသော အမည်ဖြင့် ဖော်ပြရမည်၊
   ဖြင့် မဖော်ပြရပါ `serverInfo.name`.
5. Host တစ်ခုက ခွင့်ပြုချက်ကို သိမ်းဆည်းထားပါက ၎င်းကို entry ထဲရှိ `uri` နှင့်
   `digest` တစ်ခုစီနှင့် ချိတ်ဆက်ထားရမည်။ အစုအဝေး ကွဲပြားသွားပါက ခွင့်ပြုချက်ကို ရုပ်သိမ်းပြီး
   ပြန်လည်ဖွင့်ခြင်း သို့မဟုတ် လုပ်ဆောင်ခြင်းမပြုမီ host က ထပ်မံမေးမြန်းရမည်။

ရှာဖွေတွေ့ရှိခြင်းသည် ခွင့်ပြုချက်မဟုတ်ပါ။ Skill အကြောင်းအရာကို ယုံကြည်စိတ်ချ၍မရသော input အဖြစ် Host များက သဘောထားရမည်
ဖြစ်ပြီး အခြား context များထက် ပိုမိုမြင့်မားသော အာဏာရှိသည်ဟု မယူဆရပါ။ Host ဘက်ရှိ ကုဒ်
လုပ်ဆောင်ခြင်းနှင့် `allowed-tools` အကွက်တို့အတွက် skill တစ်ခုချင်းစီအလိုက် အတိအလင်း ခွင့်ပြုချက်လိုအပ်သည်။
spec အရ host များသည် ခွင့်ပြုချက်ရသည်အထိ တင်သွင်းခြင်းကိုပါ တားဆီးနိုင်သည်။ ဤလက်တွေ့သင်ခန်းစာ၏ လုပ်ထုံးလုပ်နည်းမှာ
ထိုသို့လုပ်ဆောင်ရန်နှင့် manifest ပြောင်းလဲသည့်အခါတိုင်း ထပ်မံမေးမြန်းရန်ဖြစ်သည်။

ဤ [Skills ရွေးချယ်စရာသည်](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
နံပါတ်စဉ်ပါ အဆင့်တစ်ခုစီကို မှတ်တမ်းတင်ထားသည့် snapshot များနှင့် တိုက်စစ်သည်
`SkillsElectiveTests` အတွင်းရှိ
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
တိုက်ရိုက် `skills/list` ဆာဗာ ဤလက်တွေ့သင်ခန်းစာတွင် မရှိပါ။

## အများပြည်သူရရှိနိုင်သော Server Card ရယူခြင်း

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. ဒိုမိန်းအဆင့် ရှာဖွေမှုလုပ်သည့် ကလိုင်းယင့်များသည်
   `/.well-known/ai-catalog.json`.
2. Server Card entry တစ်ခုတွင် `identifier`တစ်ခု၊ `type` တစ်ခု
   `application/mcp-server-card+json`နှင့် အောက်ပါတို့အနက် တစ်ခုတည်းသာ ပါဝင်ရမည် `url` သို့မဟုတ် `data`.
3. ကလိုင်းယင့်တစ်ခုသည် `Accept: application/mcp-server-card+json` အခါ
   ပေးပို့သင့်သည်။ ဆာဗာတစ်ခုသည် ၎င်း၏ card ကို
   `<streamable-http-url>/server-card`.
4. တွင် ထားရှိနိုင်သည်။ Hosted card များကို ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် HTTPS သုံးရမည်။ HTTP ကို ဒေသတွင်းဖွံ့ဖြိုးရေးအတွက်သာ သုံးရမည်
   ထို့ကြောင့် ရွေးချယ်စရာကို `127.0.0.1`.
5. သာ အသုံးပြုထားသည်။ ကလိုင်းယင့်များသည် card ၏ အဆိုများကို တိုက်ရိုက်ချိတ်ဆက်မှုနှင့် တိုက်စစ်သင့်ပြီး၊
   ကွဲလွဲသည့်အခါ လက်ရှိ runtime တန်ဖိုးများကို ဦးစားပေးသင့်သည်။ လုံခြုံရေး သို့မဟုတ် ဝင်ရောက်ခွင့်ထိန်းချုပ်မှုဆိုင်ရာ ဆုံးဖြတ်ချက်များအတွက် card ပါ
   အကြောင်းအရာကို တရားဝင်အာဏာရှိသည်ဟု ကလိုင်းယင့်များက မယူဆရပါ။

ရှာဖွေတွေ့ရှိခြင်းသည် ခွင့်ပြုချက်မဟုတ်ပါ။ Card သည် အများပြည်သူကြည့်ရှုနိုင်သော ကြိုတင်ဖော်ပြချက်တစ်ခုဖြစ်သည်။ ၎င်းတွင်
tool များစာရင်း မပါဝင်၊ အသုံးပြုသူတစ်ဦးချင်းအလိုက် သီးခြားမဟုတ်သကဲ့သို့ တိုးချဲ့မှု ပံ့ပိုးမှုကိုလည်း
ညှိနှိုင်းသတ်မှတ်ရသည် `server/discover`.

## Upstream Events ပေးပို့ခြင်း

ဤအစဉ်လိုက်တွင် poll ဖြင့် ပေးပို့ခြင်းကို ပြထားသည်။ Push နှင့် webhook တို့သည် အလားတူ
ဖြစ်ပေါ်မှုဖွဲ့စည်းပုံကို ပေးပို့သည်။

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. ကလိုင်းယင့်တစ်ခုသည် `events/*` တိုးချဲ့မှုကို မ
   ကြော်ငြာထားသော ဆာဗာသို့ request များ မပေးပို့ရပါ။
2. `events/list` သည် event အမျိုးအစားတစ်ခုစီကို ဖော်ပြသည်။ ကလိုင်းယင့်သည် အမည်တစ်ခု
   နှင့် argument များဖြင့် စာရင်းသွင်းပြီး၊ `null` cursor ဆိုသည်မှာ “ယခုအချိန်မှ စတင်ပါ” ဟု ဆိုလိုသည်။
3. ဖြစ်ပေါ်မှုတစ်ခုစီသည် `{eventId, name, timestamp, data, cursor}`ဖြစ်သည်။ ကလိုင်းယင့်သည်
   cursor ကို သိမ်းဆည်းပြီး ၎င်းမှ ပြန်လည်ဆက်လက်သည်။
4. `truncated: true` ဆိုသည်မှာ event အချို့ ကျော်သွားနိုင်ကြောင်း ဖြစ်သည်။ ကလိုင်းယင့်များသည်
   ၎င်းကို ကွက်လပ်တစ်ခုအဖြစ် သဘောထားပြီး cursor အသစ်ကို သိမ်းဆည်းသင့်သည်။
5. Payload များကို tool ရလဒ်များကဲ့သို့ သတိထားကိုင်တွယ်ရမည်ဖြစ်ပြီး၊
   model ထံမရောက်မီ ကလိုင်းယင့်များက ၎င်းတို့ကို စစ်ထုတ်သင့်သည် သို့မဟုတ် sandbox ထဲတွင် ထားသင့်သည်။

ရှာဖွေတွေ့ရှိခြင်းသည် ခွင့်ပြုချက်မဟုတ်ပါ။ Event တစ်ခုကို လက်ခံရရှိခြင်းက agent ကို
လုပ်ဆောင်ရန် ခွင့်မပြုပါ။ ၎င်း၏ နောက်ဆက်တွဲ tool ခေါ်ဆိုမှုများသည် ပုံမှန် MCP ခွင့်ပြုချက်စနစ်ကို ဖြတ်သန်းရပြီး၊
ဤလက်တွေ့သင်ခန်းစာကဲ့သို့သော host တစ်ခုတွင် တူညီသော tool ခွင့်ပြုချက်အဆင့်ကိုလည်း ဖြတ်သန်းရသည်။

> [!NOTE]
> ဤလုပ်ဆောင်မှုသုံးမျိုးသည် Beta အဆင့်ဖြစ်ပြီး ရွေးချယ်အသုံးပြုနိုင်သည်။ လက်တွေ့သင်ခန်းစာပြီးဆုံးရန် ၎င်းတို့ကို မလိုအပ်ပါ။
> မည်သည့်အရာကိုမျှ အခြေခံတည်ဆောက်မှုမလုပ်မီ [တိုးချဲ့မှုများအနှစ်ချုပ်](https://modelcontextprotocol.io/extensions/overview)
> တွင် လက်ရှိအဆင့်ကို စစ်ဆေးပါ။

## ရင်းမြစ်မူလအထောက်အထား

အဆင့်များနှင့် အဆင့်သတ်မှတ်သည့်နေ့များ-

- [တိုးချဲ့မှုများအနှစ်ချုပ်](https://modelcontextprotocol.io/extensions/overview),
  အဆင့်တစ်ခုစီ၏ အရင်းအမြစ်နှင့် Beta ဖော်ပြချက်ဖြစ်သည်။ ၎င်း၏ မှတ်တမ်းတွင်
  `modelcontextprotocol/modelcontextprotocol` အဆင့်များကို သတ်မှတ်ထားသည်-
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29၊ Skills နှင့် Server
  Cards) နှင့် `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20၊ Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Skills specification ကို specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Events extension specification ကို Beta အဖြစ် ထည့်သွင်းခြင်း"၊ 2026-11-19။
- SEP pull request ရက်စွဲများကို GitHub မှ ရယူထားသည်-
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  နှင့် [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

လုပ်ဆောင်ပုံနှင့် စည်းမျဉ်းများ-

- Skills-
  [အနှစ်ချုပ်](https://modelcontextprotocol.io/extensions/skills/overview) နှင့်
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (စွမ်းဆောင်ရည်ညှိနှိုင်းမှု L35-67၊ skill URI များ L196-205၊ ခိုင်မာမှု L476-512၊
  လုံခြုံရေးဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ L921-958).
- Server Cards-
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) နှင့်
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31၊ catalog entry များ L33-43၊ ကလိုင်းယင့်လုပ်ငန်းစဉ် L102-126၊
  ကိုက်ညီညီညွတ်မှု L146-179၊ hosted တည်နေရာ L181-200၊ သယ်ယူပို့ဆောင်ရေးလုံခြုံရေး
  L287-290).
- Events-
  [အနှစ်ချုပ်](https://modelcontextprotocol.io/extensions/events/overview) နှင့်
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (မိတ်ဆက် L11-17၊ အစားထိုးနည်း L78၊ poll cursor L281၊ ကွက်လပ်များ L689၊
  ယုံကြည်စိတ်ချ၍မရသော payload များ L823-831၊ ခွင့်ပြုချက် L837-843).
- Vendor skills-
  [Microsoft Foundry agents နှင့် skills အသုံးပြုခြင်း (အစမ်းသုံးအဆင့်)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  ထိုအင်္ဂါရပ်က MCP မှပေးသော skills များကို အသုံးပြုနိုင်ခြင်း ရှိမရှိကို အတည်မပြုရသေးပါ။
- SDK ပံ့ပိုးမှု- ထည့်သွင်းထားသော `mcp==2.3.0` package ထဲတွင် အထက်ပါ method
  အမည်များနှင့် တိုးချဲ့မှု identifier များကို ရှာဖွေရာတွင် ကိုက်ညီမှုမရှိခဲ့ပါ။

ပြန်သွားရန် [လက်တွေ့သင်ခန်းစာ](README.md) သို့မဟုတ် [အသိုင်းအဝိုင်း၏ ပံ့ပိုးမှုများ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
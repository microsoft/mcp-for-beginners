# မော်ဒယ် Context Protocol (MCP) စတင်လေ့လာသူများအတွက်

![MCP စတင်လေ့လာသူများအတွက်](../../translated_images/my/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub ပံ့ပိုးကူညီသူများ](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub ပြဿနာများ](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub pull request များ](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PR များကို ကြိုဆိုပါသည်](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP ထိပ်တန်းစာရင်း](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub စောင့်ကြည့်သူများ](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub fork များ](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub ကြယ်ပွင့်များ](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

ဤ open-source သင်ရိုးသည် မော်ဒယ် Context Protocol ၏ အခြေခံများကို မိတ်ဆက်ပေးသည် (MCP) .NET တွင် လက်တွေ့ကမ္ဘာနှင့် သက်ဆိုင်ပြီး ဘာသာစကားအမျိုးမျိုးဖြင့် ရေးသားထားသော ဥပမာများမှတစ်ဆင့် (C#), Java, TypeScript, JavaScript, Rust နှင့် Python တို့ကို လေ့လာနိုင်သည်။ ၎င်းကို ဆော့ဖ်ဝဲရေးသားသူများအတွက် ရည်ရွယ်ထားပြီး၊ တောင်းဆိုချက်အခြေပြု ပထမဆုံးဆာဗာမှ စတင်ကာ ရှာဖွေတွေ့ရှိခြင်း၊ ခွင့်ပြုချက်ပေးခြင်း၊ စမ်းသပ်ခြင်း၊ ဖြန့်ချိခြင်း၊ လမ်းကြောင်းသတ်မှတ်ခြင်းနှင့် ချဲ့ထွင်ခြင်းအထိ၊ မော်ဂျူလာဖြစ်ပြီး ချဲ့ထွင်နိုင်ကာ လုံခြုံသော AI လုပ်ငန်းစဉ်များ တည်ဆောက်ရန် လက်တွေ့နည်းလမ်းများကို အာရုံစိုက်ထားသည်။

## သင်လေ့လာရမည့်အရာများ

- MCP host များ၊ client များ၊ server များနှင့် ၎င်းတို့၏ လုပ်ဆောင်နိုင်စွမ်းများကို ရှင်းပြနိုင်မည်။
- MCP ၏ state မသိမ်းဆည်းသော တောင်းဆိုချက်အခြေပြု မော်ဒယ် အလုပ်လုပ်ပုံကို ရှင်းပြနိုင်မည်။ စက်ရှင်တစ်ခု တည်ဆောက်ရန် မလိုဘဲ၊ ဆာဗာများသည် မိမိတို့ကိုယ်ကို `server/discover`ဖြင့် ဖော်ပြပြီး တောင်းဆိုချက်တစ်ခုစီတွင် ကိုယ်ပိုင် metadata ပါဝင်သည်။
- MCP ဆာဗာတစ်ခု တည်ဆောက်ပြီး စမ်းသပ်ကာ client တစ်ခုနှင့် ချိတ်ဆက်နိုင်မည်။
- MCP အက်ပ်များတွင် လုံခြုံရေးဆိုင်ရာ လုပ်ထုံးလုပ်နည်းများကို အသုံးချနိုင်မည်။
- လက်တွေ့ပရောဂျက်များတွင် MCP ကို အသုံးပြုပြီး အဆင့်မြင့်ပုံစံများကို လေ့လာနိုင်မည်။

## အမြန်စတင်ရန်

အခြေခံပရိုဂရမ်ရေးသားမှု အသိပညာ၊ [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)နှင့် [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)လိုအပ်ပြီး ၎င်းတွင် npm ပါဝင်သည်။

1. repository ကို clone လုပ်ပြီး VS Code တွင် ဖွင့်ပါ။

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   ဘာသာပြန်များမပါဘဲ ဒေါင်းလုဒ်လုပ်ရန်၊ [ဘာသာစကားမျိုးစုံ ပံ့ပိုးမှု](#multi-language-support).
2. ကို ထည့်သွင်းပြီး တည်ဆောက်ပါ [TypeScript first-server နမူနာ](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. ကို လုပ်ဆောင်ပါ `npm run inspector` နမူနာတွင် ဖော်ပြထားသည့်အတိုင်း။ ပြင်ဆင်ထားသော Inspector 2.18.0 ဖြန့်ချိမှုကို အသုံးပြုပြီး၊ ခေတ်မီ protocol ကို ရွေးချယ်ကာ ချိတ်ဆက်ပြီး `add` ကို `1` နှင့် `2`ဖြင့် ခေါ်ယူပါ။ ရလဒ်မှာ `3`ဖြစ်သင့်သည်။ [Inspector လမ်းညွှန်](./03-GettingStarted/13-mcp-inspector/README.md) တွင် tool နှင့် 2.17.0 လုံခြုံရေးအကြံပြုချက်အကြောင်း ရှင်းပြထားသည်။

   သင့် registry မှ Inspector package ကို ရယူ၍မရပါက [source မှ build လုပ်ရန် လမ်းညွှန်ချက်များ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)ကို လိုက်နာပြီး နမူနာလမ်းညွှန်မှ ဤ command ကို လုပ်ဆောင်ပါ။ တည်ဆောက်ထားသော CLI လမ်းကြောင်းဖြင့် `<inspector-cli-path>` ကို အစားထိုးပါ။

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. ဆက်လက်၍ [first-server သင်ခန်းစာ](./03-GettingStarted/01-first-server/README.md) နှင့် [သင်ယူမှုခရီးစဉ်](#your-learning-journey)ကို လေ့လာပါ။ အခြားဘာသာစကားကို အသုံးပြုရန် [ဂဏန်းတွက်စက် နမူနာ](#basic-mcp-calculator-samples)တစ်ခုကို ရွေးချယ်ပါ၊ ဥပမာ [Python ဂဏန်းတွက်စက်](./03-GettingStarted/samples/python/README.md).

## MCP ဗားရှင်း

ဤသင်ရိုးသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)ကို ရည်ညွှန်းထားသည်။ MCP သည် ရက်စွဲအခြေပြု protocol ဗားရှင်းများကို အသုံးပြုသည်။ အသေးစိတ်ကို [သတ်မှတ်ချက် ဗားရှင်းသတ်မှတ်ခြင်း](https://modelcontextprotocol.io/specification/versioning) နှင့် [MCP တွင် ပြောင်းလဲထားသည်များ](./01-CoreConcepts/mcp-2026-07-28.md) တွင် ကြည့်ပါ။

ဗားရှင်း `2026-07-28` ကို ဖယ်ရှားပြီး `initialize` handshake နှင့် `Mcp-Session-Id` protocol session ကို ဖယ်ရှားထားသည်။ Tool တစ်ခုကို ခေါ်မီ session ဖွင့်ရန် မလိုပါ။ တောင်းဆိုချက်တစ်ခုစီတွင် protocol ဗားရှင်းနှင့် client လုပ်ဆောင်နိုင်စွမ်းများ ပါဝင်ပြီး၊ client သည် ဆာဗာက မည်သည့်အရာများကို ပံ့ပိုးကြောင်း သိရှိရန် `server/discover` ကို ဦးစွာခေါ်ယူနိုင်သည်။ အက်ပ်များတွင် ကိုယ်ပိုင် state ကို ဆက်လက်ထိန်းသိမ်းနိုင်သည်။ MCP သည် protocol ကို state သယ်ဆောင်ရန် မလိုအပ်စေခြင်းသာ ဖြစ်သည်။ ရည်ရွယ်ချက်ရှိရှိ ပိုဟောင်းသော အပြုအမူများကို ဆက်လက်သုံးထားသည့် သင်ခန်းစာများကို legacy ဟု အမှတ်အသားပြုထားသည်။

## လက်ရှိအခြေအနေ

2026 ခုနှစ် ဒီဇင်ဘာ 4 ရက်အထိ၊ module 00-12 ရှိ သင်ခန်းစာများနှင့် ပထမပါတီ နမူနာများသည် MCP `2026-07-28`ကို ရည်ညွှန်းထားသည်။ သင်ခန်းစာများတွင် ဖော်ပြထားသော ပြင်ပဆာဗာများ၊ host များနှင့် provider များသည် အခြား revision များကို ပံ့ပိုးနိုင်သည်။

- **အလိုအလျောက် စစ်ဆေးမှုများ:** အဆိုပါ [နမူနာအတည်ပြုခြင်း လုပ်ငန်းစဉ်](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([အဓိပ္ပာယ်ဖွင့်ဆိုချက်](../../.github/workflows/samples-ci.yml)) သည် `main` commit တွင် job 60 ခု အောင်မြင်ခဲ့သည် `7977ad14`။ အခြေအနေပေါ်မူတည်သည့် job တစ်ခုကို ကျော်သွားခဲ့သည်။ ၎င်းတွင် Rust, Java, JavaScript နှင့် TypeScript, .NET နှင့် Python တို့ ပါဝင်သည်။ အချို့ job များသည် နမူနာအများအပြားကို စမ်းသပ်သော မျှဝေထားသည့် စမ်းသပ်မှုအစုံများ ဖြစ်သည်။ နောက်ပိုင်းပြောင်းလဲမှုများကို ၎င်းတို့၏ ကိုယ်ပိုင် pull request များတွင် အတည်ပြုစစ်ဆေးထားသည်။
- **စစ်ဆေးမှုများက သက်သေမပြနိုင်သည့်အရာများ:** ၎င်းတို့သည် အော့ဖ်လိုင်း build များနှင့် စမ်းသပ်မှုများကို လုပ်ဆောင်သည်။ သင်ခန်းစာများရှိ code နမူနာတိုင်းကို မလုပ်ဆောင်သကဲ့သို့၊ တိုက်ရိုက် model သို့မဟုတ် cloud provider များ၊ sign-in လုပ်ငန်းစဉ်များ၊ graphical tool များကိုလည်း မစမ်းသပ်ပါ။ ကိုယ်ပိုင်အကောင့် သို့မဟုတ် အရင်းအမြစ်များ လိုအပ်သော အဆင့်များအတွက် သင်ခန်းစာတစ်ခုစီ၏ ကြိုတင်လိုအပ်ချက်များကို စစ်ဆေးပါ။
- **အသေးစိတ်နှင့် မှတ်တမ်း:** အဆိုပါ [ပြောင်းလဲမှုမှတ်တမ်း](./changelog.md) တွင် သင်ရိုးပြောင်းလဲမှုများကို ရက်စွဲအလိုက် ဖော်ပြထားသည်။ [ပြုပြင်ဆောင်ရွက်မှု အစီရင်ခံစာ](./REMEDIATION_REPORT.md) တွင် အတည်ပြုစစ်ဆေးမှု အကျယ်အဝန်းနှင့် ကျန်ရှိနေသော လိုအပ်ချက်များကို မှတ်တမ်းတင်ထားပြီး၊ [စစ်ဆေးမှု အစီရင်ခံစာ](./AUDIT_REPORT.md) သည် 2026 ခုနှစ် ဒီဇင်ဘာ 2 ရက်၏ သမိုင်းဝင် အခြေခံအချက်အလက် ဖြစ်သည်။
- **ဘာသာပြန်များ:** အင်္ဂလိပ်ဖိုင်များကိုသာ လက်ဖြင့် အပ်ဒိတ်လုပ်သည်။ ဘာသာပြန်ထားသော မိတ္တူများကို အလိုအလျောက် ထုတ်လုပ်သဖြင့် အင်္ဂလိပ်ဗားရှင်း၏ နောက်ဆုံးပြောင်းလဲမှုများထက် နောက်ကျနေနိုင်သည်။

## သင်ယူမှုခရီးစဉ်

ဤအဆင့်များကို အစဉ်လိုက် လိုက်နာပါ၊ သို့မဟုတ် သင်ရိုးဇယားမှ ခေါင်းစဉ်တစ်ခုကို ရွေးချယ်ပါ။

1. **နားလည်ရန်:** စတင်ရန် [မိတ်ဆက်](./00-Introduction/README.md) နှင့် [အဓိကအယူအဆများ](./01-CoreConcepts/README.md).
2. **တည်ဆောက်ရန်:** တစ်ခု ဖန်တီးပါ [ပထမဆုံး server](./03-GettingStarted/01-first-server/README.md), [client](./03-GettingStarted/02-client/README.md)နှင့် [LLM client](./03-GettingStarted/03-llm-client/README.md)တို့ကို လေ့လာပါ။ ထို့နောက် [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)တို့ကို စူးစမ်းပြီး [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)ကိုလည်း ရွေးချယ်၍ စမ်းသပ်နိုင်သည်။ [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) နှင့် အခြား [MCP host များ](./03-GettingStarted/12-mcp-hosts/README.md).
3. **လုံခြုံစေရန်:** လေ့လာရန် [လုံခြုံရေး](./02-Security/README.md), [ရိုးရှင်းသော auth](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)တို့ကို လေ့လာပြီး [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **အသုံးချရန်:** စူးစမ်းလေ့လာရန် [စမ်းသပ်ခြင်း](./03-GettingStarted/08-testing/README.md), [ဖြန့်ချိခြင်း](./03-GettingStarted/09-deployment/README.md), [လက်တွေ့အကောင်အထည်ဖော်ခြင်း](./04-PracticalImplementation/README.md), [အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ](./08-BestPractices/README.md)နှင့် [ဖြစ်ရပ်လေ့လာမှုများ](./09-CaseStudy/README.md).
5. **ပိုမိုလေ့လာရန်:** ကျန်ရှိသော [အဆင့်မြင့်ခေါင်းစဉ်များ](./05-AdvancedTopics/README.md), [အသိုင်းအဝိုင်း၏ ပံ့ပိုးမှုများ](./06-CommunityContributions/README.md), [စောစီးစွာ လက်ခံအသုံးပြုမှုဆိုင်ရာ သင်ခန်းစာများ](./07-LessonsfromEarlyAdoption/README.md), [အလုပ်ရုံဆွေးနွေးပွဲ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [ဒေတာဘေ့စ် လက်တွေ့ခန်းများ](./11-MCPServerHandsOnLabs/README.md)နှင့် [ကိရိယာများ](./12-tooling/README.md)ကို ရွေးချယ်ပါ။ ထို့အပြင် [အဆင့်မြင့် ဆာဗာအသုံးပြုမှု](./03-GettingStarted/10-advanced/README.md), [MRTR elicitation](./05-AdvancedTopics/mcp-protocol-features/README.md)နှင့် [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## သင်ရိုးအပြည့်အစုံ

အချိန်များသည် အကြမ်းဖျင်း စီမံခန့်ခွဲမှု ခန့်မှန်းချက်များဖြစ်ပြီး တိုင်းတာထားသော ကြာချိန်များ မဟုတ်ပါ။ စနစ်ထည့်သွင်းခြင်း၊ ဒေါင်းလုဒ်များနှင့် cloud ပြင်ဆင်ပေးခြင်းအတွက် ကြာချိန်များ မပါဝင်ပါ။ အညွှန်းကိန်းများသည် လမ်းညွှန်ရန်သာဖြစ်ပြီး အချိန်သတ်မှတ်ထားသော အပိုသင်ခန်းစာများ မဟုတ်ပါ။ **အစပြုသူ** တွင် MCP အတွေ့အကြုံမရှိဟု ယူဆထားသည်။ **အလယ်အလတ်အဆင့်** တွင် စက်တွင်းသုံး tool တစ်ခု တည်ဆောက်နိုင်သည်ဟု ယူဆထားသည်။ **အဆင့်မြင့်** တွင် tool တစ်ခုကို လုံခြုံအောင်ပြုလုပ်ပြီး စမ်းသပ်နိုင်သည်ဟု ယူဆထားသည်။ လင့်ခ်ချိတ်ထားသော သင်ခန်းစာတစ်ခုစီတွင် ကိုယ်ပိုင် ကြိုတင်လိုအပ်ချက်များ ပါရှိသည်။

| မော်ဂျူး | ခေါင်းစဉ် | ဖော်ပြချက် | လင့်ခ် | အဆင့် | ခန့်မှန်းကြာချိန် |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP မိတ်ဆက် | မော်ဒယ် Context Protocol ၏ အကျဉ်းချုပ်နှင့် AI ပိုက်လိုင်းများတွင် ၎င်း၏ အရေးပါမှု | [ပိုမိုဖတ်ရှုရန်](./00-Introduction/README.md) | အစပြုသူ | 20–40 မိနစ် |
| 0.1 | MCP ဝေါဟာရစာရင်း | host များ၊ client များ၊ server များ၊ ရှာဖွေတွေ့ရှိခြင်း၊ ခွင့်ပြုချက်ပေးခြင်းနှင့် အခြားအဓိကဝေါဟာရများ၏ ရိုးရှင်းသော အဓိပ္ပာယ်ဖွင့်ဆိုချက်များ | [ဝေါဟာရစာရင်း](./00-Introduction/glossary.md) | အစပြုသူ | ကိုးကားရန် |
| 01 | အဓိကအယူအဆများကို ရှင်းလင်းဖော်ပြခြင်း | MCP ၏ အဓိကအယူအဆများကို အသေးစိတ်လေ့လာခြင်း | [ပိုမိုဖတ်ရှုရန်](./01-CoreConcepts/README.md) | အစပြုသူ | 20–40 မိနစ် |
| 1.1 | MCP တွင် ပြောင်းလဲထားသည်များ (2026-07-28) | လက်ရှိသတ်မှတ်ချက်တွင် state မသိမ်းဆည်းသော protocol၊ Extensions framework နှင့် အသုံးပြုမှုရပ်ဆိုင်းမည့် feature များ | [လမ်းညွှန်](./01-CoreConcepts/mcp-2026-07-28.md) | အစပြုသူ | 20–40 မိနစ် |
| 02 | MCP လုံခြုံရေး | လုံခြုံရေးခြိမ်းခြောက်မှုများနှင့် အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ။ လုပ်ငန်းသုံး checklist များမှာ ရွေးချယ်နိုင်သည်။ | [ပိုမိုဖတ်ရှုရန်](./02-Security/README.md) | အစပြုသူ | 20–40 မိနစ် |
| 2.1 | CIMD နှင့် DCR ခွင့်ပြုချက်ပေးခြင်း | ကာကွယ်ထားသော MCP ဆာဗာကို အသုံးပြု၍ ဦးစားပေး CIMD မှတ်ပုံတင်ခြင်းနှင့် အသုံးပြုမှုရပ်ဆိုင်းထားသော DCR အစားထိုးနည်းကို နှိုင်းယှဉ်ပါ | [နမူနာ](./02-Security/samples/cimd-dcr-auth/README.md) | အဆင့်မြင့် | 60–120 မိနစ် |
| 03 | MCP ဖြင့် စတင်ခြင်း | ပတ်ဝန်းကျင်ပြင်ဆင်ခြင်း၊ အခြေခံဆာဗာများ/client များ၊ ပေါင်းစည်းခြင်း | [ပိုမိုဖတ်ရှုရန်](./03-GettingStarted/README.md) | အစပြုသူ | လမ်းညွှန်မှု |
| 3.1 | ပထမဆုံး Server | သင်၏ ပထမဆုံး MCP ဆာဗာကို ဖန်တီးပါ | [လမ်းညွှန်](./03-GettingStarted/01-first-server/README.md) | အစပြုသူ | 45–90 မိနစ် |
| 3.2 | ပထမဆုံး Client | အခြေခံ MCP client တစ်ခုကို တည်ဆောက်ပါ | [လမ်းညွှန်](./03-GettingStarted/02-client/README.md) | အစပြုသူ | 45–90 မိနစ် |
| 3.3 | LLM ပါသော Client | ကြီးမားသော ဘာသာစကားမော်ဒယ်များကို ပေါင်းစည်းပါ | [လမ်းညွှန်](./03-GettingStarted/03-llm-client/README.md) | အစပြုသူ | 45–90 မိနစ် |
| 3.4 | VS Code ပေါင်းစည်းမှု | VS Code တွင် MCP ဆာဗာများကို အသုံးပြုပါ | [လမ်းညွှန်](./03-GettingStarted/04-vscode/README.md) | အစပြုသူ | 45–90 မိနစ် |
| 3.5 | stdio ဆာဗာ | stdio ပို့ဆောင်မှုကို အသုံးပြု၍ ဆာဗာများ ဖန်တီးပါ | [လမ်းညွှန်](./03-GettingStarted/05-stdio-server/README.md) | အစပြုသူ | 45–90 မိနစ် |
| 3.6 | HTTP streaming | MCP တွင် HTTP streaming ကို အကောင်အထည်ဖော်ပါ | [လမ်းညွှန်](./03-GettingStarted/06-http-streaming/README.md) | အစပြုသူ | 45–90 မိနစ် |
| 3.7 | Microsoft Foundry Toolkit | MCP နှင့်အတူ Microsoft Foundry Toolkit ကို အသုံးပြုပါ | [လမ်းညွှန်](./03-GettingStarted/07-aitk/README.md) | အစပြုသူ | 45–90 မိနစ် |
| 3.8 | စမ်းသပ်ခြင်း | သင်၏ MCP ဆာဗာ အကောင်အထည်ဖော်မှုကို စမ်းသပ်ပါ | [လမ်းညွှန်](./03-GettingStarted/08-testing/README.md) | အလယ်အလတ်အဆင့် | 45–90 မိနစ် |
| 3.9 | ဖြန့်ချိခြင်း | MCP ဆာဗာများကို ထုတ်လုပ်မှုပတ်ဝန်းကျင်သို့ ဖြန့်ချိပါ | [လမ်းညွှန်](./03-GettingStarted/09-deployment/README.md) | အလယ်အလတ်အဆင့် | 60–120 မိနစ် |
| 3.10 | အဆင့်မြင့် ဆာဗာအသုံးပြုမှု | အဆင့်မြင့် feature များကို အသုံးပြုရန်နှင့် ပိုမိုကောင်းမွန်သော ဗိသုကာပုံစံ ရရှိရန် အဆင့်မြင့်ဆာဗာများကို အသုံးပြုပါ | [လမ်းညွှန်](./03-GettingStarted/10-advanced/README.md) | အဆင့်မြင့် | 60–120 မိနစ် |
| 3.11 | ရိုးရှင်းသော auth | အစမှစ၍ auth နှင့် RBAC အကြောင်း သင်ကြားပေးသော အခန်း | [လမ်းညွှန်](./03-GettingStarted/11-simple-auth/README.md) | အလယ်အလတ်အဆင့် | 60–120 မိနစ် |
| 3.12 | MCP Host များ | Claude Desktop, Cursor, Cline နှင့် အခြား MCP host များကို ပြင်ဆင်သတ်မှတ်ပါ | [လမ်းညွှန်](./03-GettingStarted/12-mcp-hosts/README.md) | အစပြုသူ | 45–90 မိနစ် |
| 3.13 | MCP Inspector | Inspector tool ဖြင့် MCP ဆာဗာများကို အမှားရှာပြီး စမ်းသပ်ပါ | [လမ်းညွှန်](./03-GettingStarted/13-mcp-inspector/README.md) | အစပြုသူ | 30–45 မိနစ် |
| 3.14 | အသုံးပြုသူ သို့မဟုတ် မော်ဒယ်ကို မေးမြန်းပါ (ရွှေ့ထားသည်) | အဟောင်း bookmark များအတွက် ဆက်လက်ထားရှိသည်။ 3.18 တွင် အသုံးပြုသူကို မေးမြန်းရန်၊ 5.6 သို့မဟုတ် 3.3 တွင် မော်ဒယ်ကို မေးမြန်းရန် | [ယခု ဘယ်နေရာသို့ ဆက်သွားမည်နည်း](./03-GettingStarted/14-sampling/README.md) | ကိုးကားရန် | 5 မိနစ် |
| 3.15 | MCP Apps | MCP Apps များ တည်ဆောက်ပါ | [လမ်းညွှန်](./03-GettingStarted/15-mcp-apps/README.md) | အဆင့်မြင့် | 60–120 မိနစ် |
| 3.16 | Foundry Toolbox ဆိုတာ ဘာလဲ။ | **ရွေးချယ်နိုင်သည် – cloud လိုအပ်သည်.** MCP Inspector နှင့် Python ကို အသုံးပြု၍ Microsoft Foundry toolbox တစ်ခုရှိ tool များကို စာရင်းပြုစုပါ။ Azure လိုအပ်သည်။ (အခပေးအရင်းအမြစ်များ) | [လမ်းညွှန်](./03-GettingStarted/16-foundry-toolbox/README.md) | အလယ်အလတ်အဆင့် | 30–45 မိနစ် |
| 3.17 | အခြေအနေမထိန်းသိမ်းသော တောင်းဆိုမှုများနှင့် အတိအလင်းသတ်မှတ်ထားသော ကိုင်တွယ်ကိရိယာများ | ရှာဖွေတွေ့ရှိမှု၊ မီတာဒေတာ၊ ခေါ်ဆိုသူနှင့်ချိတ်ဆက်ထားသော ခြင်းတောင်းများနှင့် round-robin လမ်းကြောင်းသတ်မှတ်မှုနောက်ကွယ်ရှိ replica နှစ်ခု၊ Python၊ TypeScript၊ C#အပြင် အဓိက exchange အတွက် Java နှင့် Rust ပေါ်တင်မှုများ | [လမ်းညွှန်](./03-GettingStarted/17-stateless-core/README.md) | အလယ်အလတ် | ၄၅–၆၀ မိနစ် |
| 3.18 | အကြိမ်များစွာ အသွားအပြန်လိုအပ်သော အသုံးပြုသူထည့်သွင်းချက် | Elicitation၊ အတိအလင်းသဘောတူညီမှု၊ ကာကွယ်ထားသော ဆက်လက်လုပ်ဆောင်မှုအခြေအနေနှင့် လုံခြုံသော ပြန်လည်ကြိုးစားမှုများ၊ URL မုဒ်တွင် အထောက်အထားများကို မဖော်ပြဘဲ ဘရောက်ဇာမှ မေးမြန်းနိုင်သည်၊ Python၊ TypeScript၊ C#အပြင် Java URL မုဒ်နှင့်ကိုက်ညီသည့် client | [လမ်းညွှန်](./03-GettingStarted/18-multi-round-trip/README.md) | အလယ်အလတ် | ၄၅–၆၀ မိနစ် |
| 3.19 | စာရင်းသွင်းမှုများနှင့် ပြောင်းလဲမှုဖြစ်ရပ်များ | ပြောင်းလဲမှုများကို နားထောင်ခြင်း၊ အသိအမှတ်ပြုခြင်း၊ စစ်ထုတ်ခြင်း၊ stream ပြတ်တောက်ပြီးနောက် ပြန်နားထောင်ခြင်းနှင့် လုပ်ဆောင်မှုကီးဖြင့် ထပ်ကြိုးစားမှုများကို ထပ်နေခြင်းမရှိစေရန် စီမံခြင်း၊ Python | [လမ်းညွှန်](./03-GettingStarted/19-subscriptions/README.md) | အလယ်အလတ် | ၃၀–၄၅ မိနစ် |
| 3.20 | နိုဝင်ဘာလ peer ကို ပြောင်းရွှေ့ခြင်း | peer အဟောင်းနှင့် အသစ်များကို စမ်းသပ်စစ်ဆေးခြင်း၊ ခွင့်ပြုသည့်အခါမှသာ အစားထိုးအသုံးပြုခြင်း၊ ခွင့်ပြုချက်အမှားဖြစ်လျှင် ဘယ်တော့မှ အစားထိုးမသုံးခြင်း၊ wire trace ဖြင့် မည်သည့် revision အလုပ်လုပ်ခဲ့ကြောင်း သက်သေပြခြင်း၊ Python လက်တွေ့ခန်းနှင့် Python၊ TypeScript၊ C အတွက် ပြောင်းရွှေ့ကတ်များ#၊ Java နှင့် Rust | [လမ်းညွှန်](./03-GettingStarted/20-migrate-legacy-peer/README.md) | အဆင့်မြင့် | ၆၀–၇၅ မိနစ် |
| 04 | လက်တွေ့ အကောင်အထည်ဖော်ခြင်း | SDK များ၊ အမှားရှာဖွေခြင်း၊ စမ်းသပ်ခြင်း၊ ပြန်လည်အသုံးပြုနိုင်သော prompt ပုံစံများ | [ပိုမိုဖတ်ရှုရန်](./04-PracticalImplementation/README.md) | အလယ်အလတ် | ၆၀–၁၂၀ မိနစ် |
| 4.1 | စာမျက်နှာခွဲခြင်း | cursor ကိုအခြေခံသော စာမျက်နှာခွဲခြင်းဖြင့် ရလဒ်အစုအကြီးများကို ကိုင်တွယ်ခြင်း | [လမ်းညွှန်](./04-PracticalImplementation/pagination/README.md) | အလယ်အလတ် | ၄၅–၉၀ မိနစ် |
| 4.2 | ကက်ရှ်ပြုလုပ်ခြင်း | အိမ်ငှားတစ်ဦး၏ဒေတာကို မျှဝေခြင်းမရှိဘဲ catalog တစ်ခုကို ကက်ရှ်လုပ်ခြင်း `ttlMs`, `cacheScope`၊ ခွင့်ပြုချက်အခြေအနေတစ်ခုစီအတွက် သီးသန့်ကက်ရှ်များနှင့် ပြောင်းလဲမှုဖြစ်သည့်အခါ ကက်ရှ်ပယ်ဖျက်ခြင်း | [လမ်းညွှန်](./04-PracticalImplementation/caching/README.md) | အလယ်အလတ် | ၃၀–၄၅ မိနစ် |
| 05 | MCP ၏ အဆင့်မြင့်အကြောင်းအရာများ | မော်ဒယ်မျိုးစုံသုံး AI၊ အရွယ်အစားချဲ့ထွင်ခြင်း၊ လုပ်ငန်းသုံးအသုံးပြုမှု | [ပိုမိုဖတ်ရှုရန်](./05-AdvancedTopics/README.md) | အဆင့်မြင့် | လမ်းညွှန် |
| 5.1 | Azure ပေါင်းစည်းမှု | Azure နှင့် MCP ပေါင်းစည်းမှု | [လမ်းညွှန်](./05-AdvancedTopics/mcp-integration/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.2 | မီဒီယာအမျိုးအစားစုံ | မီဒီယာအမျိုးအစားများစွာနှင့် အလုပ်လုပ်ခြင်း | [လမ်းညွှန်](./05-AdvancedTopics/mcp-multi-modality/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.3 | OAuth2 သရုပ်ပြ | OAuth2 အထောက်အထားစိစစ်ခြင်းကို အကောင်အထည်ဖော်ခြင်း | [လမ်းညွှန်](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | အလယ်အလတ် | ၆၀–၁၂၀ မိနစ် |
| 5.4 | အတိအလင်းသတ်မှတ်ထားသော context | arguments၊ resource URI များနှင့် server ကထုတ်ပေးသော ကိုင်တွယ်ကိရိယာများကို အသုံးပြုပါ၊ MCP တွင် legacy Roots ကို ရပ်ဆိုင်းထားသည် `2026-07-28` | [လမ်းညွှန်](./05-AdvancedTopics/mcp-root-contexts/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.5 | လမ်းကြောင်းသတ်မှတ်ခြင်း | MCP လမ်းကြောင်းသတ်မှတ်မှု မဟာဗျူဟာများ | [လမ်းညွှန်](./05-AdvancedTopics/mcp-routing/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.6 | မော်ဒယ်တစ်ခုကို တိုက်ရိုက်ခေါ်ဆိုခြင်း | ကုန်ကျစရိတ်ကန့်သတ်ချက်များနှင့် သီးခြားသဘောတူညီမှုတို့ဖြင့် မော်ဒယ်ပံ့ပိုးသူထံမှ တိုက်ရိုက်ထုတ်လုပ်ပါ၊ MCP တွင် legacy Sampling ကို ရပ်ဆိုင်းထားသည် `2026-07-28` | [လမ်းညွှန်](./05-AdvancedTopics/mcp-sampling/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.7 | အရွယ်အစားချဲ့ထွင်ခြင်း | MCP အကောင်အထည်ဖော်မှုများကို အရွယ်အစားချဲ့ထွင်ခြင်း | [လမ်းညွှန်](./05-AdvancedTopics/mcp-scaling/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.8 | လုံခြုံရေး | အဆင့်မြင့် လုံခြုံရေးဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ | [လမ်းညွှန်](./05-AdvancedTopics/mcp-security/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.9 | ဝဘ်ရှာဖွေမှု | ဝဘ်ရှာဖွေနိုင်စွမ်းများကို အကောင်အထည်ဖော်ခြင်း | [လမ်းညွှန်](./05-AdvancedTopics/web-search-mcp/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.10 | အချိန်နှင့်တစ်ပြေးညီ ထုတ်လွှင့်မှု | အချိန်နှင့်တစ်ပြေးညီ ထုတ်လွှင့်မှုလုပ်ဆောင်ချက်ကို တည်ဆောက်ခြင်း | [လမ်းညွှန်](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.11 | အချိန်နှင့်တစ်ပြေးညီ ရှာဖွေမှု | အချိန်နှင့်တစ်ပြေးညီ ရှာဖွေမှုကို အကောင်အထည်ဖော်ခြင်း | [လမ်းညွှန်](./05-AdvancedTopics/mcp-realtimesearch/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.12 | Entra ID အထောက်အထားစိစစ်မှု | Microsoft Entra ID ဖြင့် အထောက်အထားစိစစ်ခြင်း | [လမ်းညွှန်](./05-AdvancedTopics/mcp-security-entra/README.md) | အလယ်အလတ် | ၆၀–၁၂၀ မိနစ် |
| 5.13 | Foundry ပေါင်းစည်းမှု | Microsoft Foundry နှင့် ပေါင်းစည်းခြင်း | [လမ်းညွှန်](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.14 | Context အင်ဂျင်နီယာပညာ | ထိရောက်သော context အင်ဂျင်နီယာပညာအတွက် နည်းစနစ်များ | [လမ်းညွှန်](./05-AdvancedTopics/mcp-contextengineering/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.15 | MCP စိတ်ကြိုက် သယ်ယူပို့ဆောင်ရေး | စိတ်ကြိုက် သယ်ယူပို့ဆောင်ရေး အကောင်အထည်ဖော်မှုများ | [လမ်းညွှန်](./05-AdvancedTopics/mcp-transport/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.16 | ပရိုတိုကော လုပ်ဆောင်ချက်များ | တိုးတက်မှု အသိပေးချက်များ၊ ပယ်ဖျက်ခြင်း၊ resource ပုံစံများ | [လမ်းညွှန်](./05-AdvancedTopics/mcp-protocol-features/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.17 | ဆန့်ကျင်ဘက်သဘောထားရှိ အေးဂျင့်များ၏ ဆင်ခြင်သုံးသပ်မှု | အေးဂျင့်နှစ်ခုသည် မျှဝေထားသော MCP ကိရိယာများကို အသုံးပြုပြီး ဆန့်ကျင်ဘက်ဘက်နှစ်ဖက်မှ ငြင်းခုံကာ အကဲဖြတ်သူအေးဂျင့်က ဆုံးဖြတ်သည် | [လမ်းညွှန်](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | အဆင့်မြင့် | ၆၀–၁၂၀ မိနစ် |
| 5.18 | Foundry Toolbox ပါသော hosted အေးဂျင့် | **ရွေးချယ်နိုင်သည် – cloud လိုအပ်သည်.** ခေါ်ဆိုသူဘက်မှ အတည်ပြုစစ်ဆေးမှု၊ ဗားရှင်းကို သတ်မှတ်ထားခြင်းနှင့် ကိရိယာရှာဖွေမှုပါဝင်သော Foundry toolbox ကို အသုံးပြုသည့် Python သို့မဟုတ် .NET hosted အေးဂျင့်၊ Azure လိုအပ်သည် (အခကြေးငွေပေးရသော ရင်းမြစ်များ) | [လမ်းညွှန်](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | အဆင့်မြင့် | ၆၀–၉၀ မိနစ် |
| 5.19 | Beta တိုးချဲ့မှုများ | **ရွေးချယ်ဘာသာရပ်.** Skills၊ Server Cards နှင့် Events တို့ကို lifecycle အဆင့်အလိုက် နှိုင်းယှဉ်ပါ၊ ဒေသတွင်း poll-mode Events fixture ကို လုပ်ဆောင်ပါ | [လမ်းညွှန်](./05-AdvancedTopics/mcp-beta-extensions/README.md) | အဆင့်မြင့် | ၄၅–၆၀ မိနစ် |
| 5.20 | Tasks တိုးချဲ့မှု | ကတိပေးချက်မဟုတ်ဘဲ task တစ်ခုကို ပြန်ပေးပါ၊ ရွေးချယ်ဝင်ရောက်ပါ၊ poll လုပ်ပါ၊ ထည့်သွင်းချက်ပေးပါ၊ ပယ်ဖျက်ပါ၊ ပြန်လည်စတင်ပြီးနောက် ဆက်လုပ်ပါ (Beta တိုးချဲ့မှု)၊ Python၊ C# | [လမ်းညွှန်](./05-AdvancedTopics/mcp-tasks/README.md) | အဆင့်မြင့် | ၆၀–၇၅ မိနစ် |
| 5.21 | Gateway မူဝါဒ | gateway က အမှန်တကယ်ပေးပို့မည့် တောင်းဆိုချက်ကို ခွင့်ပြုစစ်ဆေးပါ၊ လမ်းကြောင်းသတ်မှတ်မှုနှင့် `Mcp-Param-*` body နှင့်ကိုက်ညီသော headers များကို စစ်ဆေးပါ၊ token မှ ခွင့်ပြုချက်ပေးပါ၊ scope များကို တိုးမြှင့်သတ်မှတ်ပါ၊ W3C trace context ကို ဆက်လက်ပို့ဆောင်ပါ၊ ပျောက်ဆုံးသွားသော write များကို လုံခြုံစွာ ပြန်ကြိုးစားပါ၊ Python၊ TypeScript၊ ရွေးချယ်နိုင်သော APIM မူဝါဒ | [လမ်းညွှန်](./05-AdvancedTopics/mcp-gateway-policy/README.md) | အဆင့်မြင့် | ၇၅–၉၀ မိနစ် |
| 5.22 | လုပ်ငန်းသုံး အထောက်အထားစိစစ်မှု (ရွေးချယ်ဘာသာရပ်) | ဤ token ကို မည်သူထုတ်ပေးခဲ့သနည်း၊ မည်သူ့အတွက်နည်း။ အသုံးပြုသူကိုယ်စား ခွင့်ပြုခြင်း၊ client credentials (M2M) နှင့် Enterprise-Managed Authorization ID-JAG exchange တို့ကို issuer နှင့် audience အလိုက် နှိုင်းယှဉ်ပါ၊ ဒေသတွင်း issuer များကိုသာ အသုံးပြုပါ၊ Python၊ TypeScript | [လမ်းညွှန်](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | အဆင့်မြင့် | ၆၀–၉၀ မိနစ် |
| 06 | အသိုင်းအဝိုင်း၏ ပံ့ပိုးမှုများ | MCP ဂေဟစနစ်တွင် ပါဝင်ပံ့ပိုးနည်း | [လမ်းညွှန်](./06-CommunityContributions/README.md) | အလယ်အလတ် | ၂၀–၄၀ မိနစ် |
| 6.1 | ရှာဖွေတွေ့ရှိခြင်းသည် ယုံကြည်စိတ်ချရခြင်းနှင့် မတူပါ | registry စာရင်းတစ်ခုကို အတည်ပြုစစ်ဆေးပါ၊ ကိရိယာသတ်မှတ်ချက်များကို သတ်မှတ်ပိတ်ထားပါ၊ ရှာဖွေတွေ့ရှိခြင်းကို ခွင့်ပြုချက်နှင့် သီးခြားထားပါ | [လမ်းညွှန်](./06-CommunityContributions/discover-vs-trust/README.md) | အလယ်အလတ် | ၄၅–၆၀ မိနစ် |
| 07 | အစောပိုင်း လက်ခံအသုံးပြုမှုမှ ရရှိသော အမြင်များ | လက်တွေ့ကမ္ဘာမှ အကောင်အထည်ဖော်မှု ဇာတ်လမ်းများ | [လမ်းညွှန်](./07-LessonsfromEarlyAdoption/README.md) | အလယ်အလတ် | ၂၀–၄၀ မိနစ် |
| 7.1 | Microsoft MCP ဆာဗာများ | Microsoft MCP ဆာဗာ နမူနာများကို လေ့လာပါ | [လမ်းညွှန်](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | အလယ်အလတ် | ၂၀–၄၀ မိနစ် |
| 08 | MCP အတွက် အကောင်းဆုံး လက်တွေ့ကျင့်သုံးမှုများ | စွမ်းဆောင်ရည်၊ အမှားခံနိုင်ရည်၊ ပြန်လည်နာလန်ထူနိုင်စွမ်း | [လမ်းညွှန်](./08-BestPractices/README.md) | အလယ်အလတ် | ၂၀–၄၀ မိနစ် |
| 8.1 | ယုံကြည်စိတ်ချရမှု sidecar များ | ယုံကြည်စိတ်ချရမှု ပုံစံများကို လေ့လာပါ | [လမ်းညွှန်](./08-BestPractices/reliability-sidecars/README.md) | အလယ်အလတ် | ၆၀–၁၂၀ မိနစ် |
| 8.2 | ကိရိယာ ဒီဇိုင်း | မော်ဒယ်က ရွေးချယ်နိုင်ပြီး client က ယုံကြည်နိုင်မည့် ကိရိယာများကို ဒီဇိုင်းဆွဲပါ၊ ဖွဲ့စည်းပုံတကျရလဒ်များ၊ schema ကန့်သတ်ချက်များ၊ သတ်မှတ်ပိတ်ထားသော အဓိပ္ပာယ်ဖွင့်ဆိုချက်များ | [လမ်းညွှန်](./08-BestPractices/tool-design/README.md) | အလယ်အလတ် | ၆၀–၉၀ မိနစ် |
| 09 | MCP ဖြစ်ရပ်လေ့လာမှုများ | လက်တွေ့ အကောင်အထည်ဖော်မှု နမူနာများ | [လမ်းညွှန်](./09-CaseStudy/README.md) | အလယ်အလတ် | ၂၀–၄၀ မိနစ် |
| 9.1 | Documentation MCP ဖြစ်ရပ်လေ့လာမှု | စာရွက်စာတမ်းဆာဗာ အခြေအနေတစ်ခုကို လေ့လာပါ | [လမ်းညွှန်](./09-CaseStudy/docs-mcp/README.md) | အလယ်အလတ် | ၄၅–၉၀ မိနစ် |
| 10 | လက်တွေ့ အလုပ်ရုံဆွေးနွေးပွဲ | Microsoft Foundry Toolkit ဖြင့် MCP ဆာဗာတစ်ခု တည်ဆောက်ခြင်း | [အလုပ်ရုံဆွေးနွေးပွဲ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | အလယ်အလတ် | လမ်းညွှန် |
| 10.1 | မော်ဒယ်များနှင့် အေးဂျင့်များ | မော်ဒယ်များနှင့် အေးဂျင့်များကို လေ့လာပါ | [လက်တွေ့ခန်း ၁](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | အလယ်အလတ် | ၄၅–၉၀ မိနစ် |
| 10.2 | ဘရောက်ဇာ အေးဂျင့် | ဘရောက်ဇာ အေးဂျင့်တစ်ခုကို ချိတ်ဆက်ပါ | [လက်တွေ့ခန်း ၂](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | အလယ်အလတ် | ၄၅–၉၀ မိနစ် |
| 10.3 | မိုးလေဝသ ဆာဗာ | မိုးလေဝသ ဆာဗာတစ်ခု တည်ဆောက်ပါ | [လက်တွေ့ခန်း ၃](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | အလယ်အလတ် | ၄၅–၉၀ မိနစ် |
| 10.4 | ဖွံ့ဖြိုးရေး လုပ်ငန်းအသွားအလာ | Git နှင့် editor လုပ်ငန်းအသွားအလာကို အလိုအလျောက်လုပ်ဆောင်ပါ | [လက်တွေ့ခန်း ၄](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | အလယ်အလတ် | ၄၅–၉၀ မိနစ် |
| 11 | MCP ဆာဗာနှင့် ဒေတာဘေ့စ် ပေါင်းစည်းမှု | PostgreSQL ပေါင်းစည်းမှုအတွက် လက်တွေ့ခန်း ၁၃ ခုပါ ပြည့်စုံသော သင်ယူမှုလမ်းကြောင်း | [လက်တွေ့ခန်းများ](./11-MCPServerHandsOnLabs/README.md) | အဆင့်မြင့် | လမ်းညွှန် |
| 11.1 | မိတ်ဆက် | ဒေတာဘေ့စ်ပေါင်းစည်းမှုပါဝင်သော MCP နှင့် လက်လီရောင်းဝယ်ရေး ခွဲခြမ်းစိတ်ဖြာမှု အသုံးပြုမှုကိစ္စ၏ ခြုံငုံသုံးသပ်ချက် | [လက်တွေ့ခန်း ၀၀](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.2 | အဓိက ဗိသုကာဖွဲ့စည်းပုံ | MCP ဆာဗာဗိသုကာ၊ ဒေတာဘေ့စ်အလွှာများနှင့် လုံခြုံရေးပုံစံများကို နားလည်ခြင်း | [လက်တွေ့ခန်း ၀၁](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.3 | လုံခြုံရေးနှင့် အိမ်ငှားများစွာ | Row Level Security၊ အထောက်အထားစိစစ်ခြင်းနှင့် အိမ်ငှားအများအပြား၏ ဒေတာအသုံးပြုခွင့် | [လက်တွေ့ခန်း ၀၂](./11-MCPServerHandsOnLabs/02-Security/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.4 | ပတ်ဝန်းကျင် ပြင်ဆင်သတ်မှတ်ခြင်း | ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်၊ Docker နှင့် Azure ရင်းမြစ်များကို ပြင်ဆင်သတ်မှတ်ခြင်း | [လက်တွေ့ခန်း ၀၃](./11-MCPServerHandsOnLabs/03-Setup/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.5 | ဒေတာဘေ့စ် ဒီဇိုင်း | PostgreSQL တပ်ဆင်ပြင်ဆင်ခြင်း၊ လက်လီရောင်းဝယ်ရေး schema ဒီဇိုင်းနှင့် နမူနာဒေတာ | [လက်တွေ့ခန်း ၀၄](./11-MCPServerHandsOnLabs/04-Database/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.6 | MCP ဆာဗာ အကောင်အထည်ဖော်ခြင်း | ဒေတာဘေ့စ်ပေါင်းစည်းမှုပါသော ဆာဗာတစ်ခု တည်ဆောက်ခြင်း | [လက်တွေ့ခန်း ၀၅](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.7 | ကိရိယာ ဖွံ့ဖြိုးတည်ဆောက်ခြင်း | ဒေတာဘေ့စ် query ကိရိယာများနှင့် schema introspection ကို ဖန်တီးခြင်း | [လက်တွေ့ခန်း ၀၆](./11-MCPServerHandsOnLabs/06-Tools/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.8 | အဓိပ္ပာယ်ဆိုင်ရာ ရှာဖွေမှု | Azure OpenAI နှင့် pgvector ကိုအသုံးပြု၍ vector embeddings ကို အကောင်အထည်ဖော်ခြင်း | [လက်တွေ့ခန်း ၀၇](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.9 | စမ်းသပ်ခြင်းနှင့် အမှားရှာဖွေခြင်း | စမ်းသပ်မှု မဟာဗျူဟာများ၊ အမှားရှာဖွေရေးကိရိယာများနှင့် အတည်ပြုနည်းလမ်းများ | [လက်တွေ့ခန်း ၀၈](./11-MCPServerHandsOnLabs/08-Testing/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.10 | VS Code ပေါင်းစည်းမှု | VS Code MCP ပေါင်းစည်းမှုနှင့် AI Chat အသုံးပြုမှုကို ပြင်ဆင်သတ်မှတ်ခြင်း | [လက်တွေ့ခန်း ၀၉](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.11 | ဖြန့်ချိရေး မဟာဗျူဟာများ | Docker ဖြင့်ဖြန့်ချိခြင်း၊ Azure Container Apps နှင့် အရွယ်အစားချဲ့ထွင်မှုဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ | [လက်တွေ့ခန်း ၁၀](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.11a | လက်တွေ့ replica နှစ်ခု | **ရွေးချယ်ဘာသာရပ်.** မျှဝေထားသော store တစ်ခုသုံးသည့် replica process နှစ်ခုတွင် တူညီသော call ကို လုပ်ဆောင်ပါ၊ တစ်ခုကို ပြန်လည်စတင်ပါ၊ လုံခြုံစွာ ပြန်ကြိုးစားပါ၊ trace များကို ဆက်စပ်ချိတ်ဆက်ပါ၊ ရွေးချယ်နိုင်သော ဘတ်ဂျက်ကန့်သတ် Azure ပုံစံ | [လမ်းညွှန်](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | အဆင့်မြင့် | ၄၅–၆၀ မိနစ် |
| 11.12 | စောင့်ကြည့်လေ့လာခြင်း | Application Insights၊ မှတ်တမ်းတင်ခြင်း၊ စွမ်းဆောင်ရည် စောင့်ကြည့်လေ့လာခြင်း | [လက်တွေ့ခန်း ၁၁](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 11.13 | အကောင်းဆုံး လက်တွေ့ကျင့်သုံးမှုများ | စွမ်းဆောင်ရည် အကောင်းဆုံးဖြစ်အောင် ပြုပြင်ခြင်း၊ လုံခြုံရေးကို ပိုမိုခိုင်မာစေခြင်းနှင့် ထုတ်လုပ်ရေးဆိုင်ရာ အကြံပြုချက်များ | [လက်တွေ့ခန်း ၁၂](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | အဆင့်မြင့် | တစ်ခုလျှင် ၄၅–၉၀ မိနစ် |
| 12 | ကိရိယာများ | MCP ဆာဗာများကို host အက်ပ်များနှင့် ချိတ်ဆက်ပါ | [လမ်းညွှန်](./12-tooling/README.md) | အလယ်အလတ် | ၂၀–၄၀ မိနစ် |
| 12.1 | Copilot အက်ပ် | Copilot အက်ပ်တွင် MCP ဆာဗာများကို အသုံးပြုပါ | [လမ်းညွှန်](./12-tooling/01-copilot-app/README.md) | အလယ်အလတ် | ၄၅–၉၀ မိနစ် |

## နမူနာကုဒ် ပရောဂျက်များ

စတင်ရန် calculator နမူနာတစ်ခုကို ရွေးချယ်ပြီး လက်တွေ့အကောင်အထည်ဖော်မှုများကို ဆက်လက်လေ့လာပါ။

### အခြေခံ MCP calculator နမူနာများ

| ဘာသာစကား | ဖော်ပြချက် | လင့်ခ် |
|----------|-------------|------|
| C# | MCP ဆာဗာ နမူနာ | [ကုဒ်ကို ကြည့်ရန်](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP Calculator | [ကုဒ်ကို ကြည့်ရန်](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP သရုပ်ပြမှု | [ကုဒ်ကို ကြည့်ရန်](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP ဆာဗာ | [ကုဒ်ကို ကြည့်ရန်](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP ဥပမာ | [ကုဒ်ကို ကြည့်ရန်](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP ဥပမာ | [ကုဒ်ကို ကြည့်ရန်](./03-GettingStarted/samples/rust/README.md) |

### အဆင့်မြင့် MCP အကောင်အထည်ဖော်မှုများ

| ဘာသာစကား | ဖော်ပြချက် | လင့်ခ် |
|----------|-------------|------|
| C# | အဆင့်မြင့် နမူနာ | [ကုဒ်ကို ကြည့်ရန်](./04-PracticalImplementation/samples/csharp/README.md) |
| Spring ပါ Java | ကွန်တိန်နာအက်ပ် ဥပမာ | [ကုဒ်ကို ကြည့်ရန်](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | အဆင့်မြင့် နမူနာ | [ကုဒ်ကို ကြည့်ရန်](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | ရှုပ်ထွေးသော အကောင်အထည်ဖော်မှု | [ကုဒ်ကို ကြည့်ရန်](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | ကွန်တိန်နာ နမူနာ | [ကုဒ်ကို ကြည့်ရန်](./04-PracticalImplementation/samples/typescript/README.md) |

## မရှိမဖြစ် နောက်ခံအချက်အလက်

MCP သည် ပရိုတိုကောတစ်ခုဖြစ်ပြီး အချက်အလက်ဖလှယ်ရန် သဘောတူထားသော စည်းမျဉ်းများဖြစ်သည်။ MCP **ဟို့စ်** သည် မော်ဒယ်တစ်ခုနှင့် အပြန်အလှန်လုပ်ဆောင်မှုများကို စီမံခန့်ခွဲပြီး ချိတ်ဆက်သည့် MCP **ကလိုင်းယင့်** တစ်ခုစီကို MCP **ဆာဗာ** တစ်ခုစီအတွက် ဖန်တီးပေးသော အက်ပလီကေးရှင်းဖြစ်သည်။ ကလိုင်းယင့်တစ်ခုစီသည် ဆာဗာတစ်ခုတည်းနှင့်သာ ဆက်သွယ်သည်။ ဆာဗာများသည် ကိရိယာများ၊ အရင်းအမြစ်များနှင့် prompt များကဲ့သို့ လုပ်ဆောင်နိုင်စွမ်းများကို ပံ့ပိုးပေးသည်။ မော်ဒယ်ကိုယ်တိုင်သည် MCP ကလိုင်းယင့်မဟုတ်ပါ။

## အကူအညီနှင့် အရင်းအမြစ်များ

- မြင်သာသော လမ်းညွှန်မြေပုံနှင့် အကြံပြုထားသော သင်ယူမှုလမ်းကြောင်းများအတွက် [လေ့လာမှုလမ်းညွှန်](./study_guide.md) ၊ မရင်းနှီးသော ဝေါဟာရများအတွက် [ဝေါဟာရစာရင်း](./00-Introduction/glossary.md) နှင့် သင်ရိုးအပ်ဒိတ်များအတွက် [ပြောင်းလဲမှုမှတ်တမ်း](./changelog.md) ကို အသုံးပြုပါ။
- MCP အကြောင်း ဆွေးနွေးရန် [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) တွင် ပါဝင်ပါ၊ သို့မဟုတ် ထုတ်ကုန်အပေါ် တုံ့ပြန်ချက်နှင့် အမှားများကို တင်ပြရန် [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) သို့ သွားပါ။
- MCP စာရွက်စာတမ်းများ [ကို လေ့လာပြီး](https://modelcontextprotocol.io/) နှင့် [MCP အသိုင်းအဝိုင်း](https://modelcontextprotocol.io/community/communication).

### ဘာသာစကားမျိုးစုံ ပံ့ပိုးမှု

#### ဘာသာပြန်မှုများကို ထိန်းသိမ်းပေးထားသည် — [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[အာရဗီ](../ar/README.md) | [ဘင်္ဂါလီ](../bn/README.md) | [ဘူလ်ဂေးရီးယား](../bg/README.md) | [မြန်မာ (မြန်မာ)](./README.md) | [တရုတ် (ရိုးရှင်းတရုတ်)](../zh-CN/README.md) | [တရုတ် (ရိုးရာတရုတ်၊ ဟောင်ကောင်)](../zh-HK/README.md) | [တရုတ် (ရိုးရာတရုတ်၊ မကာအို)](../zh-MO/README.md) | [တရုတ် (ရိုးရာတရုတ်၊ ထိုင်ဝမ်)](../zh-TW/README.md) | [ခရိုအေးရှား](../hr/README.md) | [ချက်](../cs/README.md) | [ဒိန်းမတ်](../da/README.md) | [ဒတ်ချ်](../nl/README.md) | [အက်စ်တိုးနီးယား](../et/README.md) | [ဖင်လန်](../fi/README.md) | [ပြင်သစ်](../fr/README.md) | [ဂျာမန်](../de/README.md) | [ဂရိ](../el/README.md) | [ဟီဘရူး](../he/README.md) | [ဟိန္ဒီ](../hi/README.md) | [ဟန်ဂေရီ](../hu/README.md) | [အင်ဒိုနီးရှား](../id/README.md) | [အီတလီ](../it/README.md) | [ဂျပန်](../ja/README.md) | [ကန်နာဒါ](../kn/README.md) | [ခမာ](../km/README.md) | [ကိုရီးယား](../ko/README.md) | [လစ်သူယေးနီးယား](../lt/README.md) | [မလေး](../ms/README.md) | [မလေးလမ်](../ml/README.md) | [မာရသီ](../mr/README.md) | [နီပေါ](../ne/README.md) | [နိုင်ဂျီးရီးယား ပစ်ဂျင်](../pcm/README.md) | [နော်ဝေ](../no/README.md) | [ပါရှန် (ဖာစီ)](../fa/README.md) | [ပိုလန်](../pl/README.md) | [ပေါ်တူဂီ (ဘရာဇီး)](../pt-BR/README.md) | [ပေါ်တူဂီ (ပေါ်တူဂီ)](../pt-PT/README.md) | [ပန်ဂျာပီ (ဂူရ်မုခီ)](../pa/README.md) | [ရိုမေးနီးယား](../ro/README.md) | [ရုရှား](../ru/README.md) | [ဆားဘီးယား (စီရစ်လစ်)](../sr/README.md) | [စလိုဗက်](../sk/README.md) | [စလိုဗေးနီးယား](../sl/README.md) | [စပိန်](../es/README.md) | [ဆွာဟီလီ](../sw/README.md) | [ဆွီဒင်](../sv/README.md) | [တဂါလော့ (ဖိလစ်ပိုင်)](../tl/README.md) | [တမီလ်](../ta/README.md) | [တယ်လူဂူ](../te/README.md) | [ထိုင်း](../th/README.md) | [တူရကီ](../tr/README.md) | [ယူကရိန်း](../uk/README.md) | [အူရဒူ](../ur/README.md) | [ဗီယက်နမ်](../vi/README.md)

> **စက်တွင်းသို့ Clone လုပ်လိုပါသလား?**
>
> ဤ repository တွင် ဘာသာစကား ၅၀ ကျော်ဖြင့် ဘာသာပြန်ထားမှုများ ပါဝင်သောကြောင့် ဒေါင်းလုဒ်အရွယ်အစား သိသိသာသာ ကြီးမားသည်။ ဘာသာပြန်များမပါဘဲ clone လုပ်ရန် sparse checkout ကို အသုံးပြုပါ။
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> ဤနည်းဖြင့် ဒေါင်းလုဒ်ကို ပိုမိုမြန်ဆန်စေပြီး သင်တန်းပြီးဆုံးရန် လိုအပ်သမျှကို ရရှိမည်ဖြစ်သည်။
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 သင်ယူမှုအသိုင်းအဝိုင်းတွင် ပါဝင်ကူညီခြင်း

သင်ကဲ့သို့ သင်ယူသူများ၏ ပါဝင်ကူညီမှုကြောင့် ဤသင်ရိုးသည် ပိုမိုကောင်းမွန်လာပါသည်! စာလုံးပေါင်းအမှားပြင်ဆင်ခြင်း၊ ပိုမိုရှင်းလင်းသော ရှင်းပြချက်တစ်ခု အကြံပြုခြင်း သို့မဟုတ် ဥပမာအသစ်တစ်ခု ထည့်သွင်းခြင်းဖြစ်စေ၊ သင်၏ ပါဝင်ကူညီမှုများသည် အခြားအစပြုလေ့လာသူများ အောင်မြင်စေရန် အထောက်အကူပြုပါသည်။

Microsoft Valued Professional ဖြစ်သူ [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) သည် ကုဒ်နမူနာများ ပံ့ပိုးပေးခဲ့သည့်အတွက် ကျေးဇူးတင်ပါသည်။

ပါဝင်ကူညီမှုလုပ်ငန်းစဉ်ကို လူတိုင်းပါဝင်နိုင်ပြီး အားပေးကူညီမှုရရှိစေရန် ရည်ရွယ်ဖန်တီးထားသည်။ ပါဝင်ကူညီမှုအများစုတွင် Contributor License Agreement ကို လက်မှတ်ရေးထိုးရန် လိုအပ်သည် (CLA)၊ သို့သော် အလိုအလျောက်လုပ်ဆောင်သည့် ကိရိယာများက လုပ်ငန်းစဉ်တစ်လျှောက် အဆင်ပြေစွာ လမ်းညွှန်ပေးပါမည်။

## 📜 အခမဲ့ရင်းမြစ် သင်ယူမှု

ဤသင်ရိုးတစ်ခုလုံးကို MIT [လိုင်စင်](../../LICENSE)အောက်တွင် ရရှိနိုင်ပြီး လွတ်လပ်စွာ အသုံးပြု၊ ပြင်ဆင်၊ မျှဝေနိုင်ပါသည်။ ၎င်းသည် နေရာတိုင်းရှိ developer များအတွက် MCP အသိပညာကို ရယူအသုံးပြုနိုင်စေရန် ကျွန်ုပ်တို့၏ ရည်မှန်းချက်ကို အထောက်အကူပြုပါသည်။
## 🤝 ပါဝင်ကူညီမှု လမ်းညွှန်ချက်များ

ဤပရောဂျက်သည် ပါဝင်ကူညီမှုများနှင့် အကြံပြုချက်များကို ကြိုဆိုပါသည်။ ပါဝင်ကူညီမှုအများစုတွင် အောက်ပါတို့ကို သဘောတူရန် လိုအပ်သည် —
Contributor License Agreement (CLA) ဖြင့် သင်သည် ကျွန်ုပ်တို့အား ပေးအပ်ရန် အခွင့်အရေးရှိပြီး အမှန်တကယ် ပေးအပ်ကြောင်း ကြေညာခြင်းဖြစ်သည် —
သင်၏ ပါဝင်ကူညီမှုကို အသုံးပြုခွင့်များ။ အသေးစိတ်အတွက် သွားရောက်ကြည့်ရှုပါ — <https://cla.opensource.microsoft.com>.

Pull request တင်သွင်းသောအခါ CLA bot သည် သင် CLA တင်ပြရန် လိုအပ်ခြင်း ရှိ၊ မရှိကို အလိုအလျောက် ဆုံးဖြတ်ပေးမည်ဖြစ်သည် —
CLA တစ်ခုနှင့် PR ကို သင့်လျော်စွာ အမှတ်အသားပြုမည် (ဥပမာ၊ အခြေအနေစစ်ဆေးမှု၊ မှတ်ချက်)။ ပေးထားသော ညွှန်ကြားချက်များကိုသာ
bot က လိုက်နာပါ။ CLA ကို အသုံးပြုသည့် repository အားလုံးအတွက် ဤလုပ်ငန်းစဉ်ကို တစ်ကြိမ်သာ လုပ်ဆောင်ရန် လိုအပ်ပါမည်။

ဤပရောဂျက်သည် အောက်ပါစည်းမျဉ်းကို လက်ခံကျင့်သုံးထားသည် — [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
အသေးစိတ်အချက်အလက်များအတွက် ကြည့်ပါ — [ကျင့်ဝတ်စည်းမျဉ်း အမေးအဖြေများ](https://opensource.microsoft.com/codeofconduct/faq/) သို့မဟုတ်
ဆက်သွယ်ရန် [opencode@microsoft.com](mailto:opencode@microsoft.com) အခြားမေးခွန်းများ သို့မဟုတ် မှတ်ချက်များရှိပါက။

---

*သင်၏ MCP ခရီးစဉ်ကို စတင်ရန် အသင့်ဖြစ်ပြီလား။ စတင်ရန် — [Module 00 - Introduction to MCP](./00-Introduction/README.md) ဖြင့် စတင်ပြီး Model Context Protocol ဖွံ့ဖြိုးတိုးတက်ရေးလောကသို့ သင်၏ ပထမဆုံးခြေလှမ်းများကို လှမ်းလိုက်ပါ။!*



## 🎒 အခြားသင်တန်းများ
ကျွန်ုပ်တို့အဖွဲ့သည် အခြားသင်တန်းများကိုလည်း ပြုစုထားပါသည်! ကြည့်ရှုရန် —

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![စတင်လေ့လာသူများအတွက် LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![စတင်လေ့လာသူများအတွက် LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![စတင်လေ့လာသူများအတွက် LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / အေးဂျင့်များ
[![စတင်လေ့လာသူများအတွက် AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![စတင်လေ့လာသူများအတွက် Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![စတင်လေ့လာသူများအတွက် MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![စတင်လေ့လာသူများအတွက် AI အေးဂျင့်များ](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generative AI စီးရီး
[![စတင်လေ့လာသူများအတွက် Generative AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### အခြေခံသင်ယူမှု
[![စတင်လေ့လာသူများအတွက် ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![စတင်လေ့လာသူများအတွက် ဒေတာသိပ္ပံ](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![စတင်လေ့လာသူများအတွက် AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![စတင်လေ့လာသူများအတွက် ဆိုက်ဘာလုံခြုံရေး](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![စတင်လေ့လာသူများအတွက် ဝဘ်ဖွံ့ဖြိုးရေး](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![စတင်လေ့လာသူများအတွက် IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![စတင်လေ့လာသူများအတွက် XR ဖွံ့ဖြိုးရေး](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot စီးရီး
[![AI နှင့်တွဲဖက် ပရိုဂရမ်ရေးသားခြင်းအတွက် Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C အတွက် Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot စွန့်စားခန်း](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
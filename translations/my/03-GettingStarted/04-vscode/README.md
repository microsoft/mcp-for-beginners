# GitHub Copilot Agent mode မှ ဆာဗာတစ်ခုကို အသုံးပြုခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အစပြုသူ။ **ခန့်မှန်းကြာချိန်:** ပြင်ဆင်မှုအချိန်မပါဘဲ ၄၅–၉၀ မိနစ်။
**လိုအပ်ချက်များ:** [client တစ်ခုဖန်တီးခြင်း](../02-client/README.md), local MCP
ဆာဗာတစ်ခု၊ Visual Studio Code နှင့် GitHub Copilot extension။
ဤလေ့ကျင့်ခန်းတွင် Node.js 26.14.0 LTS နှင့် repository တစ်ခုလုံးကို clone လုပ်ထားရန် လိုအပ်သည်။

**သင်ယူမှုအစီအစဉ်:** [ယခင်သင်ခန်းစာ- LLM နှင့် client](../03-llm-client/README.md) |
[နောက်သင်ခန်းစာ- stdio transport](../05-stdio-server/README.md).

GitHub Copilot ပါသော Visual Studio Code သည် MCP host တစ်ခုဖြစ်သည်။ Host သည် ဆာဗာတစ်ခုစီအတွက်
MCP client တစ်ခုစီကို ဖန်တီးပေးပြီး ထိုဆာဗာ၏ tools များကို သင့်
editor ထဲတွင် အသုံးပြုနိုင်စေသည်။ ဥပမာ၊ GitHub MCP ဆာဗာတစ်ခုက သင့်အား terminal တွင် command တိုင်းရိုက်ထည့်မည့်အစား
prompts များမှတစ်ဆင့် GitHub နှင့် အလုပ်လုပ်နိုင်စေသည်။

## ခြုံငုံသုံးသပ်ချက်

ဤသင်ခန်းစာတွင် MCP ဆာဗာတစ်ခုကို Visual Studio Code ရှိ Copilot session နှင့်
ချိတ်ဆက်ပုံကို လေ့လာပါမည်။

## သင်ယူရမည့် ရည်မှန်းချက်များ

ဤသင်ခန်းစာအပြီးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်ပါမည်-

- Visual Studio Code မှတစ်ဆင့် MCP Server ကို အသုံးပြုခြင်း။
- GitHub Copilot မှတစ်ဆင့် tools ကဲ့သို့သော စွမ်းဆောင်ရည်များကို လုပ်ဆောင်ခြင်း။
- MCP Server ကို ရှာဖွေပြီး စီမံခန့်ခွဲနိုင်ရန် Visual Studio Code ကို ပြင်ဆင်သတ်မှတ်ခြင်း။

## အသုံးပြုပုံ

Copilot session တစ်ခုသို့ ဆာဗာကို ထည့်ရန် VS Code interface ကို အသုံးပြုပါ။ ဆာဗာကို မစတင်မီ
၎င်း၏ command နှင့် ခွင့်ပြုချက်များကို စစ်ဆေးပါ။

### ယခင် interface နမူနာများ

ဤ screenshots များသည် ယခင် interface ကို ပြသထားသည်။ Copilot sessions များအတွက်
အောက်ပါ လက်ရှိအဆင့်များကို လိုက်နာပါ။

![Agent ကို ရွေးထားသည့် ယခင် chat mode menu။](../../../../translated_images/my/chat-mode-agent.729a22473f822216.webp)
![fetch နှင့် memory server tools များကို စာရင်းပြထားသည့် ယခင် tool selector။](../../../../translated_images/my/agent-mode-select-tools.522c7ba5df0848f8.webp)
![ရပ်ထားသော fetch နှင့် memory servers များကို ပြသသည့် ယခင် server စာရင်း။](../../../../translated_images/my/mcp-list-servers.fce89eefe3f30032.webp)

နောက်အပိုင်းများတွင် မြင်ကွင်းပိုင်းဆိုင်ရာ interface ကို မည်သို့အသုံးပြုသည်ကို ပိုမိုဆွေးနွေးပါမည်။

## ချဉ်းကပ်ပုံ

အဆင့်မြင့်အနေဖြင့် အောက်ပါအတိုင်း ချဉ်းကပ်ရန် လိုအပ်ပါသည်-

- ကျွန်ုပ်တို့၏ MCP Server ကို ရှာဖွေနိုင်ရန် ဖိုင်တစ်ခုကို ပြင်ဆင်သတ်မှတ်ပါ။
- စတင်ပါ/၎င်း၏ စွမ်းဆောင်ရည်များကို စာရင်းပြုစုပေးရန် ထိုဆာဗာနှင့် ချိတ်ဆက်ပါ။
- GitHub Copilot Chat interface မှတစ်ဆင့် ထိုစွမ်းဆောင်ရည်များကို အသုံးပြုပါ။

ကောင်းပါပြီ၊ လုပ်ငန်းစဉ်ကို နားလည်ပြီဖြစ်သောကြောင့် လေ့ကျင့်ခန်းတစ်ခုမှတစ်ဆင့် Visual Studio Code တွင် MCP Server တစ်ခုကို အသုံးပြုကြည့်ရအောင်။

## လေ့ကျင့်ခန်း- ဆာဗာတစ်ခုကို အသုံးပြုခြင်း

ဤလေ့ကျင့်ခန်းတွင် သင့် MCP ဆာဗာကို ရှာဖွေနိုင်ရန် Visual Studio Code ကို ပြင်ဆင်သတ်မှတ်မည်ဖြစ်ပြီး၊ ထို့နောက် GitHub Copilot Chat interface မှ အသုံးပြုနိုင်ပါမည်။

### -၁- ဆာဗာကို တည်ဆောက်ပါ

ဤဥပမာတွင် သင်သည် ဤ repository ကို VS Code တွင် ဖွင့်ထားသည်ဟု ယူဆပြီး
[TypeScript ပထမဆာဗာ](../01-first-server/solution/typescript/README.md).
၎င်း၏ သီးခြား project folder ထဲတွင် ထိုဆာဗာကို ဦးစွာ တည်ဆောက်ပါ-

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -၂- ဆာဗာကို Copilot ထဲသို့ ထည့်ပါ

1. VS Code chat session တစ်ခုတွင် **Copilot** ကို session target အဖြစ် ရွေးပါ။
1. Command Palette ကိုဖွင့်ပြီး **MCP: Add Server**, ကို လုပ်ဆောင်ကာ **Command
   (stdio)**.
1. ကို ရွေးပါ။ `node` ထို့နောက် တည်ဆောက်ထားသော
   `01-first-server/solution/typescript/build/index.js` ဖိုင်၏ သင့် checkout ထဲရှိ absolute path ကို ထည့်ပါ။
   path တွင် space များပါလျှင် quotation marks ထဲတွင် ထည့်ပါ။
1. ဆာဗာကို အမည်ပေးပါ `hello-mcp`၊ ထို့နောက် **Global** > **Copilot Global**.
   လက်ခံမီ ဆာဗာအပေါ် ယုံကြည်မှုဆိုင်ရာ အတည်ပြုချက်ကို စစ်ဆေးပါ။

လမ်းညွှန်ထားသော စနစ်ထည့်သွင်းမှုသည် Copilot ၏ မူရင်း configuration ကို အသုံးပြုသည်။ ယခင်
`.vscode/mcp.json` `servers` format ကို editor မှ စီမံခန့်ခွဲပြီး
ရပ်ဆိုင်းထားသော Local harness နှင့် သက်ဆိုင်သည်။ သတ်မှတ်ချက်နှင့် ကိုက်ညီသော ရှိပြီးသား entry များကို လွှဲပို့နိုင်သော်လည်း
Copilot အသစ်တစ်ခု စနစ်ထည့်သွင်းရာတွင် မူလရွေးချယ်မှုအဖြစ် မသုံးသင့်ပါ။
[configuration ရည်ညွှန်းချက်](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
တွင် workspace များအကြား မျှဝေခြင်းနှင့် လိုက်ဖက်ညီမှုအကြောင်း ကြည့်ပါ။

### -၃- Tool တစ်ခုကို လုပ်ဆောင်ပါ

1. Copilot ကို `hello-mcp` ပေါင်းခြင်း tool ကိုသုံးပြီး 22 နှင့် 1 ကို ပေါင်းခိုင်းပါ။
1. အချက်ပြလာပါက tool ခေါ်ဆိုမှုကို စစ်ဆေးပြီး အတည်ပြုပါ။ tool-call အသေးစိတ်ကို ကြည့်၍
   ၎င်းက `add` tool ကို အသုံးပြုပြီး 23 ကို ပြန်ပေးကြောင်း အတည်ပြုပါ။

ဆာဗာ မစတင်ပါက absolute path ကို စစ်ဆေးပြီး `node` သင့် PATH ထဲတွင် ရှိကြောင်း အတည်ပြုကာ
ဆာဗာ output ကို **MCP: List Servers**. မှတစ်ဆင့် စစ်ဆေးပါ။
အကူအညီပိုမိုလိုပါက [MCP troubleshooting](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## တာဝန်

ဆာဗာကို Copilot ထဲသို့ ထည့်ပါ၊ ၎င်း၏ `add` tool ကို ခေါ်ဆိုပြီး ရလဒ်ကို စစ်ဆေးပါ။
ထို့နောက် မလိုအပ်တော့သည့်အခါ ဆာဗာကို ပိတ်ပါ။

## အဖြေ

[အဖြေ](./solution/README.md)

## အဓိက မှတ်သားစရာများ

ဤအခန်းမှ အဓိက မှတ်သားစရာများမှာ အောက်ပါအတိုင်းဖြစ်သည်-

- GitHub Copilot ပါသော Visual Studio Code သည် ချိတ်ဆက်သည့် MCP ဆာဗာ
  တစ်ခုစီအတွက် client တစ်ခု ဖန်တီးပေးသော host ဖြစ်သည်။
- ဆာဗာများနှင့် အပြန်အလှန်လုပ်ဆောင်ရန် GitHub Copilot Chat interface ကို အသုံးပြုသည်။
- မူရင်း Copilot configuration သည် ယခင် editor စီမံခန့်ခွဲသည့် format နှင့် ကွဲပြားသည်။
  မျှဝေထားသော configuration ဖိုင်များထဲတွင် API keys များ မထည့်ပါနှင့်။

## နားလည်မှုကို စစ်ဆေးပါ

chat တုံ့ပြန်ချက်အပြင် tool ခေါ်ဆိုမှုကိုပါ အဘယ်ကြောင့် စစ်ဆေးသင့်သနည်း။ tool-call အသေးစိတ်များက
မည်သည့် MCP tool ကို ခေါ်ခဲ့ကြောင်းနှင့် ၎င်းက မည်သည့်ရလဒ်ကို ပြန်ပေးခဲ့ကြောင်း ဖော်ပြသည်။

## နမူနာများ

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## ထပ်ဆောင်း အရင်းအမြစ်များ

- [Visual Studio စာရွက်စာတမ်းများ](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## နောက်တစ်ဆင့်

- နောက်သင်ခန်းစာ- [stdio Server တစ်ခု ဖန်တီးခြင်း](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
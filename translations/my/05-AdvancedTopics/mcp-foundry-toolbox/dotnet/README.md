# .NET နမူနာ: Foundry Toolbox ပါဝင်သည့် hosted agent

**ရွေးချယ်နိုင်သည် – cloud လိုအပ်သည်.** ဤနမူနာသည်
[သင်ခန်းစာ 5.18](../README.md)တွင် ပါဝင်ပြီး၊ ၎င်းသည် အခမဲ့ beginner သင်ခန်းစာလမ်းကြောင်းတွင် မပါဝင်ပါ။

> [!WARNING]
> **Azure လိုအပ်သည် (အခကြေးငွေပေးရသော အရင်းအမြစ်များ).** သင့်တွင် Azure subscription တစ်ခု၊
> toolbox ပါဝင်သည့် Microsoft Foundry project တစ်ခုနှင့် deploy လုပ်ထားသော model တစ်ခု လိုအပ်သည်။ ဤ
> အရင်းအမြစ်များ ရှိနေသရွေ့ ငွေကုန်ကျနိုင်သည်။ ပြီးသွားသည့်အခါ
> [ရှင်းလင်းဖျက်သိမ်းပါ](#clean-up) လုပ်ဆောင်ပါ။

<!-- Separate callouts. -->

> ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint ဆိုင်ရာ သတိပြုရန်:** ဤရည်မှန်းချက်သည် ဤသင်တန်း၏ local code
နှင့် tooling များအတွက်သာ သက်ဆိုင်ပြီး hosted Foundry Toolbox endpoint အတွက် မဟုတ်ပါ။ ဤနမူနာက ထို endpoint သည် မည်သည့်
MCP revision ကို အသုံးပြုသည်ဆိုသည်ကို အတည်ပြုမပေးပါ။ အားကိုးအသုံးမပြုမီ
[သင်ခန်းစာ 5.18](../README.md) မည်သည့် `2026-07-28` အပြုအမူကိုမဆို အားကိုးပြီး၊
တိုးတက်မှုကို [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ဤနေရာတွင် ပါဝင်သည်များ

| ပရောဂျက် | ရည်ရွယ်ချက် |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | တွင် hosted agent `http://localhost:8088`ဖြစ်သည်။ ၎င်းသည် ၎င်း၏ tools များကို `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | agent ထံ မေးခွန်းတစ်ခု ပေးပို့ပြီး အတည်ပြုချက်လိုအပ်သော tool တစ်ခု မလုပ်ဆောင်မီ သင့်ကို မေးမြန်းသည်။ |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | အတည်ပြုချက် စစ်ဆေးမှုဖြစ်သည်။ package dependency မရှိသဖြင့် စမ်းသပ်ရန် လွယ်ကူသည်။ |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | အတည်ပြုချက် စစ်ဆေးမှုကို offline တွင် အခြေခံစမ်းသပ်သည်။ Azure မလိုအပ်ပါ။ |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | သင့်ဆက်တင်များအတွက် နမူနာပုံစံဖြစ်သည်။ ၎င်းကို `.env`သို့ ကူးယူပါ။ ၎င်းကို commit လုပ်ခြင်းကို ဘယ်တော့မှ မလုပ်ပါနှင့်။ `.env`. |

`HostedAgent` အသုံးပြုသည် `Microsoft.Agents.AI.Foundry` နှင့်
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`တို့သည်
ကြိုတင်ထုတ်ဝေထားသော package များ ဖြစ်သည်။

## လိုအပ်ချက်များ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure subscription တစ်ခု၊ Foundry project တစ်ခု၊ deploy လုပ်ထားသော chat model တစ်ခုနှင့်
  toolbox တစ်ခု လိုအပ်သည်။ အတည်ပြုချက် demo အတွက် toolbox tool တစ်ခုကို
  `require_approval=always`အဖြစ် သတ်မှတ်ပါ။ ကြည့်ရန်
  [Toolbox endpoint ကို ရယူပါ](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- လိုအပ်သည်မှာ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ဖြင့် sign in ဝင်ထားပြီး `az login`ပရောဂျက်ကို ဝင်ရောက်အသုံးပြုခွင့် ရှိရမည်။

## စတင်ပြင်ဆင်ခြင်း

ဤ `dotnet` ဖိုလ်ဒါမှ ဤ command များကို လုပ်ဆောင်ပါ။

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ပြင်ဆင်ပါ `.env` ပြီး အောက်ပါတို့ကို သတ်မှတ်ပါ-

- `FOUNDRY_PROJECT_ENDPOINT`- သင့် project endpoint၊
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`- သင့် model deployment အမည်။
- `TOOLBOX_NAME`- သင့် toolbox အမည်။

ဤအရာများထဲမှ တစ်ခုခု မရှိပါက agent သည် error ဖြင့် ရပ်သွားမည်။ `AddFoundryToolboxes`
သည် toolbox ၏ consumer endpoint သို့ ချိတ်ဆက်သောကြောင့် ဤနမူနာသည်
toolbox ၏ မူလ version ကို အမြဲအသုံးပြုသည်။ version အသစ်တစ်ခုကို အသုံးပြုရန် ၎င်းကို promote လုပ်ပါ။ ကြည့်ရန်
[Toolbox version ကို သတ်မှတ်ပါ](../README.md#pin-a-toolbox-version).

## Offline စမ်းသပ်မှုများကို လုပ်ဆောင်ပါ

```bash
dotnet run --project tests
```

လုပ်ဆောင်မှုသည် စစ်ဆေးမှုတစ်ခုစီအတွက် `PASS` ကို ပြသပြီး
စစ်ဆေးမှု တစ်ခုခု မအောင်မြင်ပါက သုညမဟုတ်သော exit code ဖြင့် ထွက်သည်။

## Agent နှင့် caller ကို လုပ်ဆောင်ပါ

1. ပထမ terminal တစ်ခုတွင် hosted agent ကို စတင်ပါ-

   ```bash
   dotnet run --project HostedAgent
   ```

2. ဒုတိယ terminal တစ်ခုတွင် သင့်အတည်ပြုချက်လိုအပ်သော tool ကို အသုံးပြုသည့် မေးခွန်းတစ်ခု မေးပါ-

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. အတည်ပြုချက်လိုအပ်သော tool တစ်ခုကို agent က အသုံးပြုလိုသည့်အခါ caller သည် tool ၏
   အမည်နှင့် arguments များကို ပြသပြီး `Approve this MCP tool call? (y/N):`ဟု မေးသည်။ ရိုက်ထည့်ပါ `n`
   (သို့မဟုတ် Enter နှိပ်ပါ) ထို့နောက် tool မလုပ်ဆောင်ကြောင်း အတည်ပြုပါ။ Caller ကို
   ပြန်လည်လုပ်ဆောင်ပြီး `y` ဟု ရိုက်ထည့်ပါ

caller ထဲသို့ input ကို redirect လုပ်ပါက ၎င်းသည် အတည်ပြုချက်တောင်းဆိုမှုတိုင်းကို
မမေးဘဲ ငြင်းပယ်မည်။ caller သည် `"store": false`ကို ဘယ်တော့မှ မပို့ပါ၊ အကြောင်းမှာ host သည် သင့်အဖြေကို ၎င်း၏ တောင်းဆိုချက်နှင့် ကိုက်ညီစေရန်
သိမ်းထားသော state ကို လိုအပ်သောကြောင့်ဖြစ်သည်။ ကြည့်ရန်
[အတည်ပြုချက်သည် သင့် code ၏ တာဝန်ဖြစ်သည်](../README.md#approval-is-your-codes-job).

## ရှင်းလင်းဖျက်သိမ်းခြင်း

1. agent ကို Ctrl+C ဖြင့် ရပ်ပြီး `.env`.
2. toolbox နှင့် သင်ဖန်တီးထားသော အခြားအရင်းအမြစ်များကို ဖျက်ပါ။ ပြီးသည့်အခါ
   [ရှင်းလင်းဖျက်သိမ်းပါ](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
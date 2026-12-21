# Foundry Toolbox ဖြင့် hosted agent တစ်ခု တည်ဆောက်ခြင်း

**ရွေးချယ်နိုင်သည် – cloud လိုအပ်သည်.** ဤသင်ခန်းစာသည် အခမဲ့အစပြုသူလမ်းကြောင်း၏ အပြင်ဘက်တွင် ရှိသည်။

**အဆင့် ၅ · အဆင့်မြင့် · ရွေးချယ်နိုင်သည်.** **ခန့်မှန်းကြာချိန်:** မိနစ် ၆၀–၉၀၊
cloud ပြင်ဆင်သတ်မှတ်ချိန် မပါဝင်ပါ။ **ကြိုတင်လိုအပ်ချက်:**
[Foundry Toolbox ဆိုတာဘာလဲ။](../../03-GettingStarted/16-foundry-toolbox/README.md)
(သင်ခန်းစာ ၃.၁၆) နှင့်
[Foundry agent များနှင့် MCP ကို ပေါင်းစည်းခြင်း](../mcp-foundry-agent-integration/README.md)
(သင်ခန်းစာ ၅.၁၃).

> [!WARNING]
> **Azure လိုအပ်သည် (အခပေးရင်းမြစ်များ).** သင့်တွင် Azure စာရင်းသွင်းမှုတစ်ခု၊
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> toolbox ပါသော ပရောဂျက်တစ်ခုနှင့် အသုံးပြုရန် ဖြန့်ချထားသော မော်ဒယ်တစ်ခု လိုအပ်သည်။ ဤရင်းမြစ်များ ရှိနေသရွေ့ ငွေကုန်ကျနိုင်သည်
> အခမဲ့အစပြုသူလမ်းကြောင်းကို လိုက်နေပါက ဤသင်ခန်းစာကို ကျော်လိုက်ပါ။
> သင်တန်း၏ နောက်ပိုင်းအပိုင်းများတွင် ၎င်းအပေါ် မူတည်ထားခြင်း မရှိပါ။ ပြီးဆုံးသည့်အခါ
> [ပြီးဆုံးလျှင် ရှင်းလင်းပါ](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint အတွက် သတိပြုရန်:** ထိုပစ်မှတ်သည် ဤသင်တန်း၏ စက်တွင်းကုဒ်နှင့်
ကိရိယာများအတွက်သာ ဖြစ်ပြီး Microsoft ၏ hosted service အတွက် မဟုတ်ပါ။ ဤသင်ခန်းစာတွင် hosted Foundry Toolbox endpoint က မည်သည့် MCP
ဗားရှင်းကို အသုံးပြုသည်ဆိုသည်ကို အတည်ပြုမထားသကဲ့သို့ သင်တန်းတွင်လည်း ထို endpoint ကို
နှင့် စမ်းသပ်ထားခြင်း မရှိပါ။ ဤနေရာရှိ နမူနာများသည် toolbox ကို `2026-07-28`နှင့် စမ်းသပ်ထားခြင်း မရှိပါ။ ဤနေရာရှိ နမူနာများသည် toolbox ကို
Microsoft ၏ agent library များမှတစ်ဆင့် ခေါ်သုံးသဖြင့် ပရိုတိုကောဗားရှင်းကို မပြသပါ။
မည်သည့် `2026-07-28` အပြုအမူကိုမဆို အားကိုးမီ
[Foundry Toolbox စာရွက်စာတမ်းများ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ကို စစ်ဆေးပြီး
[သင်ခန်းစာ ၃.၁၆ ၏ list script](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
ကို လုပ်ဆောင်ပါ။ ၎င်းက သင့် toolbox ညှိနှိုင်းသတ်မှတ်ထားသော ဗားရှင်းကို ပြသပေးသည်။ တိုးတက်မှုကို မှတ်တမ်းတင်ရန်
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## သင်ယူရမည့်အရာများ

ဤသင်ခန်းစာအဆုံးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။

- Foundry
  toolbox မှ ကိရိယာများကို ရယူသည့် Python သို့မဟုတ် .NET hosted agent ကို လုပ်ဆောင်ပါ။
- ပြသပါ။ `require_approval=always` ကိရိယာခေါ်ဆိုမှုကို တစ်ခုတည်းဖြင့် မတားဆီးနိုင်ကြောင်း
  နှင့် အသုံးပြုသူကို ဦးစွာမေးမြန်းသည့် ခေါ်ဆိုသူဘက်မှ အတည်ပြုစစ်ဆေးမှုတစ်ခု ထည့်ပါ။
- agent တစ်ခုကို toolbox ဗားရှင်းတစ်ခုတည်းတွင် သတ်မှတ်ထားပြီး မြှင့်တင်အသုံးပြုမှု မည်သို့လုပ်ဆောင်သည်ကို ရှင်းပြပါ။
- ကြီးမားသော toolbox အတွက် ကိရိယာရှာဖွေမှုကို မည်သည့်အချိန်တွင် ဖွင့်သင့်ကြောင်း ရှင်းပြပါ။
- toolbox တစ်ခုက အသုံးပြုသူကိုယ်စား downstream tool တစ်ခုသို့ မည်သို့ အကောင့်ဝင်ကြောင်း ဖော်ပြပါ။

## Toolkit၊ Toolbox နှင့် bridge တို့သည် မတူညီသောအရာများဖြစ်သည်

**Foundry Toolkit** သည် VS Code တိုးချဲ့ကိရိယာတစ်ခုဖြစ်ပြီး
toolbox အတွက် အစပြုကုဒ်ကို ဖန်တီးပေးနိုင်သည်။ **Foundry Toolbox** သည် ဤသင်ခန်းစာတွင် အသုံးပြုသည့် စီမံခန့်ခွဲထားသော MCP endpoint ဖြစ်သည်။
**MCP bridge** ရှိ [သင်ခန်းစာ ၅.၁၃](../mcp-foundry-agent-integration/README.md) မှာ
သင့်ကိုယ်ပိုင်ကုဒ်က MCP ကိရိယာများကို agent တစ်ခုထံ ပေးပို့သည့် သင်တန်းပုံစံတစ်ခုဖြစ်သည်။ ကြည့်ရန်
[နှိုင်းယှဉ်ဇယား](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
နှင့် အဘိဓာန်ပါ အောက်ပါအကြောင်းအရာများ
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) နှင့်
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## နမူနာ၏ အလုပ်လုပ်ပုံ

နမူနာတစ်ခုစီတွင် ပရိုဂရမ်နှစ်ခု ပါဝင်သည်။

- တစ်ခုမှာ **hosted agent** ဖြစ်ပြီး Responses protocol ကို
  `http://localhost:8088`ပေါ်တွင် ဆောင်ရွက်ပေးသည်။ ၎င်းသည် MCP မှတစ်ဆင့် သင့် toolbox နှင့် ချိတ်ဆက်ကာ
  Microsoft Entra token ကို အသုံးပြုပြီး မော်ဒယ်အား ကိရိယာများ ရွေးချယ်ခွင့်ပေးသည်။
- နောက်တစ်ခုမှာ **ခေါ်ဆိုသူ** ငယ်တစ်ခုဖြစ်ပြီး agent ထံ မေးခွန်းပို့သည်။ agent က ခွင့်ပြုချက်လိုအပ်သော
  ကိရိယာတစ်ခုကို လုပ်ဆောင်လိုသည့်အခါ ခေါ်ဆိုသူက ကိရိယာအမည်နှင့်
  အကြောင်းပြချက်များကို ပြသပြီး မည်သည့်အရာမျှ မလုပ်ဆောင်မီ သင့်ကို မေးမြန်းသည်။ `y/N` လုပ်ဆောင်မှု မစတင်မီ။

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*စာသားဖြင့် ဖော်ပြချက်:* သင်သည် ခေါ်ဆိုသူထံ မေးခွန်းတစ်ခု မေးပြီး ခေါ်ဆိုသူက ၎င်းကို
hosted agent ထံ ပို့သည်။ agent က toolbox ၏ ကိရိယာများကို စာရင်းပြုစုသည်။ မော်ဒယ်က
ခွင့်ပြုချက်လိုအပ်သော ကိရိယာတစ်ခုကို ရွေးချယ်သည့်အခါ agent သည် ၎င်းကို ခေါ်မည့်အစား ခွင့်ပြုချက်တောင်းခံမှုကို ပြန်ပို့သည်။
ခေါ်ဆိုသူက ကိရိယာအမည်နှင့် အကြောင်းပြချက်များကို ပြသပြီး `y`.
သင့်အဖြေကို တူညီသောစကားဝိုင်းထဲသို့ ပြန်ပို့သည်။ သင်ခွင့်ပြုမှသာ agent က ကိရိယာကို ခေါ်သည်
မဟုတ်ပါက ကိရိယာမသုံးဘဲ အဖြေပေးသည်။

| ဘာသာစကား | Hosted agent | ခေါ်ဆိုသူ | ခွင့်ပြုချက်စစ်ဆေးမှု |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

တပ်ဆင်ခြင်းနှင့် လုပ်ဆောင်ခြင်းအဆင့်များကို [Python README](python/README.md) နှင့်
[.NET README](dotnet/README.md).

## တွင် ကြည့်ပါ။ ခွင့်ပြုချက်စစ်ဆေးခြင်းသည် သင့်ကုဒ်၏တာဝန်ဖြစ်သည်

toolbox တစ်ခုတွင် ကိရိယာတစ်ခုကို `require_approval=always`
([Configure require_approval on a tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
ဟု သတ်မှတ်နိုင်သည်။ ထိုဆက်တင်သည် **မီတာဒေတာ**. toolbox MCP endpoint သည် **မတားဆီးပါ**
`tools/call` ထို့ကြောင့် မည်သူ့ကိုမျှ မေးမြန်းခြင်းမရှိဘဲ agent က ထိုကိရိယာကို ခေါ်နိုင်သေးသည်။
"အမြဲတမ်း ဦးစွာမေးပါ" ကဲ့သို့သော system prompt ထဲရှိ စာကြောင်းတစ်ကြောင်းကလည်း
မည်သည့်အရာကိုမျှ အာမမခံပါ။ agent ကို လုပ်ဆောင်သည့်ကုဒ်သည် ရပ်နားပြီး အသုံးပြုသူကို မေးမြန်းကာ
ဟုတ်ကဲ့ဟု ဖြေမှသာ ပြန်လည်လုပ်ဆောင်ရမည်။ ကြည့်ရန်
[ကိရိယာခွင့်ပြုချက်ကို အာမခံပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Agent framework များက အကူအညီပေးသော်လည်း ၎င်းတို့ကိုယ်တိုင် စစ်ဆေးမှုမဟုတ်ပါ။

- Python တွင်၊ `FoundryToolbox` သင် မသတ်မှတ်ထားပါက `require_approval` မီတာဒေတာ
  ကို ဖတ်ယူပြီး `approval_mode`ထိုကိရိယာသို့ ခေါ်ဆိုမှုကို
  `mcp_approval_request`.
- အဖြစ် ပြောင်းပေးသည်။ .NET တွင်၊ `AddFoundryToolboxes` သည် `always` ကိရိယာများကို ထုပ်ပိုးပေးသဖြင့် ၎င်းတို့က
  လုပ်ဆောင်မည့်အစား ခွင့်ပြုချက်တောင်းခံမှုကို ထုတ်ပေးသည်။

နှစ်မျိုးစလုံးက **ဖန်တီးပေးရုံသာ** ဖြစ်သည်။ တစ်စုံတစ်ဦးထံ ပြသပေးပြီး
အဖြေကို ပြန်ပို့ပေးရမည်။ ဤနမူနာများတွင် ထိုသူမှာ ခေါ်ဆိုသူဖြစ်ပြီး ဆုံးဖြတ်ချက်ကို
စမ်းသပ်နိုင်သော function ငယ်တစ်ခုက ချမှတ်သည်။

- သင်သည် `y` ဟု ရိုက်ထည့်မှသာ ခွင့်ပြုသည် `yes`.
- သို့မဟုတ် **ငြင်းပယ်သည်** ဗလာလိုင်းအပါအဝင် အခြားအရာအားလုံးကို။
- ၎င်းသည် **ငြင်းပယ်သည်** မေးမြန်းစရာ လူမရှိသည့်အခါ (ဥပမာ၊ input ကို pipe လုပ်ထားခြင်း သို့မဟုတ်
  ပရိုဂရမ်ကို CI တွင် လုပ်ဆောင်နေခြင်း။).
- ၎င်းသည် **ငြင်းပယ်သည်** လက်ခံရရှိခြင်းမရှိသော တောင်းဆိုချက်တစ်ခု သို့မဟုတ် tool အမည်မပါဝင်သည့်
  သို့မဟုတ် JSON object မဟုတ်သော အကြောင်းပြချက်များပါသည့် တောင်းဆိုချက်တစ်ခုကို။
- အဖြေကို ကိုက်ညီသော `mcp_approval_response` နှင့်အတူ
  `approval_request_id`တူညီသောစကားဝိုင်းထဲသို့ ပို့သည်။ (`previous_response_id`).

Python (`approval.py`, အတိုချုံးထားသည်။ အပြည့်အစုံတွင် ငြင်းပယ်ရသည့်အကြောင်းရင်းကိုလည်း ပြသသည်):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) သည်လည်း အလားတူစည်းမျဉ်းများကို လိုက်နာသည်။ `ApprovalGate.Decide`.

> [!IMPORTANT]
> **တုံ့ပြန်မှုသိမ်းဆည်းခြင်းကို မပိတ်ပါနှင့်။.** hosted agent သည် ဆိုင်းငံ့ထားသော ခွင့်ပြုချက်
> တောင်းဆိုမှုတစ်ခုစီကို သိမ်းဆည်းထားပြီး သင့်အဖြေနှင့် တိုက်ဆိုင်စစ်ဆေးနိုင်သည်။ ခေါ်ဆိုသူက
> `"store": false`ကို ပို့လျှင် Python host သည် ထိုအခြေအနေကို မသိမ်းဆည်းဘဲ သင့်
> `mcp_approval_response` ကိုလည်း တိုက်ဆိုင်စစ်ဆေး၍ မရနိုင်ပါ။ နမူနာများတွင် `store`.

ကို သတ်မှတ်မထားပါ။ Learn က `require_approval: never` ကို အသုံးပြုရန် အကြံပြုထားသည်။ သင့် runtime က ရပ်နားနိုင်၊
အဖြေကို စုဆောင်းပြီး ပြန်လည်စတင်နိုင်ခြင်း မရှိလျှင်ဖြစ်သည်။ ဤနမူနာများတွင် ထိုသို့ လုပ်နိုင်သောကြောင့်
`always`ကို မပိတ်ဘဲ ထားသည်။ ၎င်းကို သင်တန်း၏ အခြားခွင့်ပြုချက်ဆိုင်ရာ အကြောင်းအရာများနှင့် နှိုင်းယှဉ်ကြည့်ပါ။

- အောက်ပါနေရာရှိ ခွင့်ပြုချက်ဆိုင်ရာ လမ်းညွှန်ချက် [သင့် client ထဲသို့ LLM ထည့်ပါ](../../03-GettingStarted/03-llm-client/README.md).
- အမျိုးအစားသတ်မှတ်ထားသော-`yes` ခွင့်ပြုချက်ကို [သင်ခန်းစာ ၅.၁၃](../mcp-foundry-agent-integration/README.md).
- [သင့် agent ၏တာဝန်မှာ ခွင့်ပြုချက်စစ်ဆေးခြင်းဖြစ်သည်](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  သင်ခန်းစာ ၃.၁၆ တွင်။
- အောက်ပါ [လုံခြုံရေးသင်ခန်းစာ](../../02-Security/README.md).

## toolbox ဗားရှင်းတစ်ခုတွင် သတ်မှတ်ပါ

toolbox တစ်ခုသို့ ပြောင်းလဲမှုတိုင်းသည် မပြောင်းလဲနိုင်သော ဗားရှင်းအသစ်တစ်ခုကို ဖန်တီးသည် **ဗားရှင်း**
([toolbox ဗားရှင်းများကို စီမံရန်](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
ပထမဗားရှင်းသည် toolbox ၏ `default_version`ဖြစ်လာသည်။ နောက်ပိုင်းဗားရှင်းများသည်
မမြှင့်တင်မချင်း agent များထံ
[မရောက်ရှိပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolbox တစ်ခုတွင် endpoint နှစ်ခုရှိသည်
([toolbox MCP endpoint ကို ရယူပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| အခန်းကဏ္ဍ | Endpoint | လုပ်ဆောင်ပုံ |
| --- | --- | --- |
| သုံးစွဲသူ | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | အမြဲတမ်း လက်ရှိ `default_version` |
| Developer | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ထိုဗားရှင်းကိုသာ အတိအကျ ဆောင်ရွက်ပေးသည် |

သင့်အတွက် သင့်လျော်သည့်အရာကို ရွေးချယ်ပါ
([toolbox endpoint ကို ရွေးချယ်ပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **မူလသတ်မှတ်ထားသောအတိုင်း လိုက်နာပါ** (သုံးစွဲသူ endpoint)။ ဗားရှင်းအသစ်တစ်ခုကို မြှင့်တင်လိုက်လျှင်
  ပြန်လည်ဖြန့်ချထားစရာမလိုဘဲ သင့် agent ၏ ကိရိယာများ ပြောင်းလဲသွားမည်။ နမူနာနှစ်ခုစလုံးသည် ပုံမှန်အားဖြင့် ဤနည်းကို အသုံးပြုသည်။
- **ဗားရှင်းတစ်ခုကို သတ်မှတ်ပါ** (developer endpoint)။ သင့် agent သည် ကိရိယာများကို မပြောင်းလဲဘဲ ဆက်လက်အသုံးပြုမည်
  ၎င်း၏ဖွဲ့စည်းပုံကို သင်မပြောင်းမချင်း။ ဗားရှင်းတစ်ခုကို
  မမြှင့်တင်မီ စမ်းသပ်ရန် သို့မဟုတ် agent တစ်ခုချင်းစီအလိုက် ပြောင်းလဲမှုများကို ဖြန့်ဝေရန် ၎င်းကို အသုံးပြုပါ။

Python နမူနာတွင် ဗားရှင်းတစ်ခုကို သတ်မှတ်ရန် `TOOLBOX_ENDPOINT` ကို
developer endpoint အဖြစ် သတ်မှတ်ပါ။ ၎င်းသည် `TOOLBOX_NAME`ထက် ဦးစားပေးသည်။ .NET နမူနာတွင်
ကို အသုံးပြုသည် `AddFoundryToolboxes` toolbox အမည်တစ်ခုနှင့်အတူ၊ ၎င်းသည် consumer
endpoint သို့ ချိတ်ဆက်ကာ မူလဗားရှင်းအတိုင်း လိုက်နာသည်။

## ကြီးမားသော toolbox အတွင်းရှိ ကိရိယာများကို ရှာဖွေပါ

toolbox တစ်ခုတွင် ကိရိယာများစွာ ရှိသောအခါ ၎င်းတို့၏ ဖော်ပြချက်အားလုံးကို မော်ဒယ်ထံ ပို့ခြင်းသည်
context ကို ဖြုန်းတီးပြီး မှားယွင်းသော ရွေးချယ်မှုများ ပိုများစေသည်။
[ကိရိယာရှာဖွေမှု](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
က ၎င်းကို ဖြေရှင်းပေးသည်။ toolbox တွင် `{"type": "toolbox_search"}` ကို ထည့်ပါ သို့မဟုတ် **ကိရိယာ
ရှာဖွေမှု** ကို Foundry Toolkit တွင် ရွေးချယ်ပါ။ ထို့နောက် `tools/list` သည် toolbox ၏ ကိရိယာများကို ဝှက်ထားပြီး
အစား အကူကိရိယာနှစ်ခုကို ပြန်ပေးသည်။
([ကိရိယာရှာဖွေမှု လုပ်ဆောင်ပုံ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` သည် သဘာဝဘာသာစကားဖြင့် ရေးထားသော `query` နှင့် ရွေးချယ်နိုင်သော `limit`
  (တန်ဖိုးတစ်ခုကို လက်ခံသည် (မူရင်း ၅၊ အများဆုံး ၁၀)) ပြီး ကိုက်ညီမှုအကောင်းဆုံး ကိရိယာသတ်မှတ်ချက်များကို ပြန်ပေးသည်။
  ၎င်းတို့ကို BM25 ဖြင့် အဆင့်စီထားသည်။
- `call_tool` သည် ရှာဖွေတွေ့ရှိထားသော ကိရိယာကို အမည်ဖြင့် လုပ်ဆောင်သည်။

toolbox တစ်ခုတွင် ကိရိယာ ၁၀–၁၅ ခုထက်ပိုပါက ကိရိယာရှာဖွေမှုကို အသုံးပြုရန် Learn က အကြံပြုသည်။ ရှာရလွယ်စေရန် အရေးကြီးသော ကိရိယာများကို
သတ်မှတ်ပါ `pin` သို့မဟုတ် `additional_search_text` ကိရိယာတစ်ခုပေါ်တွင်
([ကိရိယာရှာဖွေမှုကို အသေးစိတ်ညှိပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

ခွင့်ပြုချက်စစ်ဆေးခြင်းကို ဆက်လက်အသုံးပြုနိုင်သည်။ ခေါ်ဆိုသူ၏ စစ်ဆေးမှုတွင် **တကယ့်** ကိရိယာအမည်နှင့်
ခွင့်ပြုချက်တောင်းခံမှုထဲရှိ အကြောင်းပြချက်များကို မြင်ရမည်ဖြစ်၍ ခွင့်မပြုမီ သေချာဖတ်ပါ။
`call_tool` ကိရိယာရှာဖွေမှုကို အသုံးပြုရန် နမူနာများတွင် ကုဒ်ပြောင်းလဲရန် မလိုပါ။

## အသုံးပြုသူကိုယ်စား အကောင့်ဝင်ပါ

သင့် agent သည် toolbox သို့ ၎င်း၏ကိုယ်ပိုင် Entra အထောက်အထားဖြင့် အမြဲအကောင့်ဝင်သည် (သင့်
ဒေသတွင်းတွင် လုပ်ဆောင်သည့်အခါ developer အထောက်အထား)။ အချို့ downstream tool များသည်
သိရှိရန်လည်း လိုအပ်သည် **မည်သည့်အသုံးပြုသူ** က တောင်းဆိုနေကြောင်း၊ ဥပမာ ထိုအသုံးပြုသူ၏ မေးလ် သို့မဟုတ်
ဖိုင်များကိုသာ ဖတ်ရန်ဖြစ်သည်။ ၎င်းကို ကိရိယာ၏ **ပရောဂျက်ချိတ်ဆက်မှု**, တွင် သတ်မှတ်ရပြီး agent
ကုဒ်တွင် မဟုတ်ပါ ([Microsoft Entra အသုံးပြုသူကိုယ်စား လုပ်ဆောင်ခွင့်ကို ပြင်ဆင်သတ်မှတ်ပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

ချိတ်ဆက်မှုအတွက် အထောက်အထားစိစစ်ခြင်း အမျိုးအစားတစ်ခုကို ရွေးပါ
([အထောက်အထားစိစစ်ခြင်း အမျိုးအစားကို ရွေးချယ်ပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| အထောက်အထားစိစစ်ခြင်း အမျိုးအစား | မည်သူက လုပ်ဆောင်သနည်း | မှတ်ချက်များ |
| --- | --- | --- |
| `UserEntraToken` | အသုံးပြုသူကိုယ်စား Foundry သို့မဟုတ် agent ၏အထောက်အထား | ဝင်လာသော agent တောင်းဆိုမှုမှ အသုံးပြုသူ၏ context ကို အသုံးပြုသည် |
| `AgentOnBehalfOfUser` (**အစမ်းကြည့်ရှုမှု**) | အသုံးပြုသူကိုယ်စား agent ၏အထောက်အထား | လိုအပ်သည် `AgentBlueprint` endpoint scheme |
| `OAuth2` | စကားဝိုင်းအတွင်း အသုံးပြုသူက tool သို့ အကောင့်ဝင်သည် | အသုံးပြုသူသည် သီးခြား OAuth သဘောတူညီချက်ကို အတည်ပြုသည် |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*စာသားဖြင့် ဖော်ပြချက်:* အသုံးပြုသူသည် client app သို့ အကောင့်ဝင်ပြီး ၎င်းက
တောင်းဆိုမှုကို hosted agent ထံ ပို့သည်။ agent သည် ၎င်း၏ကိုယ်ပိုင် token နှင့်
တောင်းဆိုမှု၏ call ID ကို အသုံးပြုပြီး toolbox ကို ခေါ်သည်။ toolbox သည် tool ၏ ချိတ်ဆက်မှုကို ရှာဖွေကာ
ထိုအသုံးပြုသူအတွက် delegated token ကို ရယူပြီး downstream tool ကို ခေါ်သည်။ tool သည်
ထိုအသုံးပြုသူ ကြည့်ရှုခွင့်ရှိသော ဒေတာကိုသာ ပြန်ပေးသည်။

ဤစည်းမျဉ်းများကို သတိပြုပါ။

- hosted-agent ပေါင်းစည်းမှုများသည် တောင်းဆိုမှု၏ call ID ကို toolbox ထံ ပေးပို့ပေးသည်
  သင့်အတွက် (ထို `x-agent-foundry-call-id` header)ကို။ ၎င်းကို hard-code မလုပ်ပါနှင့်၊ အခြားတောင်းဆိုမှုမှ တစ်ခုကိုလည်း ပြန်မသုံးပါနှင့်
  ။
- [OpenAPI ကိရိယာများသည် OAuth အထောက်အထား လွှဲပြောင်းအသုံးပြုမှုကို မပံ့ပိုးပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolbox ထဲတွင်ပင် မရပါ။ ၎င်းတို့အတွက် အမည်မသိ၊ key အခြေပြု သို့မဟုတ် managed identity
  အထောက်အထားစိစစ်ခြင်းကို အသုံးပြုပါ။
- မတူညီသော အသုံးပြုသူနှစ်ဦးဖြင့် စမ်းသပ်ပြီး တစ်ဦးစီသည် မိမိတို့၏ဒေတာကိုသာ မြင်ကြောင်း အတည်ပြုပါ။
  token များ သို့မဟုတ် သဘောတူညီချက်လင့်ခ်များကို မှတ်တမ်းမတင်ပါနှင့်။

အယူအဆများအတွက် ကြည့်ရန်
[အသုံးပြုသူကိုယ်စား လုပ်ဆောင်ခွင့်ဆိုင်ရာ ရွေးချယ်စရာများ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
နှင့်
[agent ကို toolbox နှင့် ချိတ်ဆက်ပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## အစမ်းသုံး အင်္ဂါရပ်များ

ဤ toolbox အင်္ဂါရပ်များသည် **အစမ်းသုံးအဆင့်တွင် ရှိသည်**. ၎င်းတို့သည် ပြောင်းလဲနိုင်ပြီး ဒေသတိုင်းတွင်
ရရှိနိုင်မည်မဟုတ်ပါ။

- **ကျွမ်းကျင်မှုများ** (**အကြိုကြည့်ရှုမှု**):
  [ကျွမ်းကျင်မှုများ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **စီမံခန့်ခွဲထားသော ချိတ်ဆက်ကိရိယာများ** (**အကြိုကြည့်ရှုမှု**)၊ အောက်ပါတို့မှ ပံ့ပိုးပေးထားသော စီမံခန့်ခွဲ MCP ဆာဗာများ
  [ချိတ်ဆက်ကိရိယာ namespace များ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **ကြာရှည်လုပ်ဆောင်ရသော အလုပ်များ** (**အကြိုကြည့်ရှုမှု**):
  [ကြာရှည်လုပ်ဆောင်ရသော လုပ်ဆောင်မှုများ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn သည် ဤအင်္ဂါရပ်ကို MCP သတ်မှတ်ချက်နှင့် ချိတ်ဆက်ထားသည် `2025-11-25`။ ဤသင်ခန်းစာ
  နှင့် စမ်းသပ်ထားခြင်းမရှိသေးပါ `2026-07-28`၊ ကြည့်ပါ
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** အထောက်အထားစိစစ်ခြင်း (**အကြိုကြည့်ရှုမှု**)၊ ကြည့်ပါ
  [အသုံးပြုသူကိုယ်စား အကောင့်ဝင်ရန်](#sign-in-on-the-users-behalf).

နမူနာများသည် အကြိုကြည့်ရှုမှုအင်္ဂါရပ်များပေါ်တွင် မမူတည်ပါ။

## နမူနာများကို လုပ်ဆောင်ခြင်း

1. ကိရိယာ အနည်းဆုံးတစ်ခုပါသော toolbox တစ်ခုကို ဖန်တီးပါ သို့မဟုတ် ပြန်သုံးပါ။ အတည်ပြုချက်စစ်ဆေးမှုကို မြင်တွေ့ရန်
   အလုပ်လုပ်ပုံ၊ ကိရိယာတစ်ခုကို အမှတ်အသားပြုပါ `require_approval=always`။ လိုက်နာပါ
   [toolbox endpoint ကို ရယူပါ](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   သင်ခန်းစာ 3.16 တွင်။
2. အောက်ပါတို့ကို လိုက်နာပါ [Python README](python/README.md) သို့မဟုတ်
   [.NET README](dotnet/README.md) တပ်ဆင်ရန် `.env`၊ agent ကို စတင်ပြီး လုပ်ဆောင်ပါ
   ခေါ်ဆိုသူ။
3. အတည်ပြုချက်ကိရိယာ လိုအပ်သော မေးခွန်းတစ်ခု မေးပါ။ ဖြေပါ `n` အရင်ဆုံး၊ ထို့နောက်
   ကိရိယာ မလုပ်ဆောင်ကြောင်း အတည်ပြုပါ။ ထို့နောက် ထပ်မံမေးပြီး ဖြေပါ `y`.
4. အော့ဖ်လိုင်းစမ်းသပ်မှုများကို လုပ်ဆောင်ပါ။ ၎င်းတို့သည် Azure မပါဘဲ အတည်ပြုချက်စည်းမျဉ်းများကို စစ်ဆေးသည်။

## အခြားဘာသာစကားများ

Microsoft သည် toolbox ပေါင်းစည်းမှုများကို ထိန်းသိမ်းထားသည် **Python နှင့် .NET** သာဖြစ်သောကြောင့် ဤ
သင်ခန်းစာတွင် TypeScript၊ Java သို့မဟုတ် Rust နမူနာများ မပါဝင်ပါ။ အခြားဘာသာစကားတစ်ခု
အတွက် ရိုးရိုး MCP Streamable HTTP client တစ်ခု၊ ၎င်း၏ကိုယ်ပိုင် Entra ဝင်ရောက်မှု
`https://ai.azure.com/.default`အတွက်နှင့် hosted-agent
runtime သဘောတူညီချက်ကို
([hosted agent ပါသော toolbox ကို အသုံးပြုပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
အခြားဘာသာစကားများအတွက် နမူနာများကို စီစဉ်ထားသည်။ ၎င်းတို့သည် စမ်းသပ်မှုကို စောင့်ဆိုင်းနေသည်
MCP သတ်မှတ်ချက်နှင့် `2026-07-28`၊ တိုးတက်မှုကို ဤနေရာတွင် လိုက်လံကြည့်ရှုပါ
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ပြီးဆုံးသောအခါ ရှင်းလင်းပါ

သင်ဖန်တီးထားသည့်အရာများကို ဖျက်ပြီး ကုန်ကျစရိတ်ကို ရပ်တန့်ပါ။ အောက်ပါတို့ကို အသုံးပြုပါ
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 သို့မဟုတ် နောက်ပိုင်းဗားရှင်း၊ `microsoft.foundry` extension နှင့်အတူ):

1. စက်တွင်း agent ကို ရပ်ပါ (Ctrl+C) ပြီး သင့် `.env`
   ဖိုင်ကို ဖျက်ပါ။ Python host ကို လုပ်ဆောင်ခဲ့ပါက ၎င်း၏ စက်တွင်းအခြေအနေဖိုင်တွဲကိုလည်း ဖျက်နိုင်သည်
   (`~/.agentserver/state_stores`၊ သို့မဟုတ် `AGENTSERVER_STATE_ROOT`).
2. toolbox ကို ဖျက်ပါ။ ထို့နောက် ၎င်း၏ endpoint အလုပ်လုပ်တော့မည်မဟုတ်ပါ။

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   toolbox ကို သင့် `azure.yaml`, `azd deploy --all`
   တွင် ကြေညာထားပါက ၎င်းကို ထပ်မံဖန်တီးမည်ဖြစ်သည်။ ၎င်းကို `azure.yaml` မှလည်း ဖယ်ရှားပါ။
3. ဤသင်ခန်းစာအတွက်သာ ဖန်တီးထားသော ချိတ်ဆက်မှုများကို ဖျက်ပါ။

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. အကယ်၍ `azd` ဤသင်ခန်းစာအတွက် Foundry project ကို ဖန်တီးခဲ့ပါက၊ အောက်ပါတို့ကို လုပ်ဆောင်ပါ `azd down` မှ
   ထိုဖိုင်တွဲမှ။ ၎င်းသည် project ၏ resource group နှင့်
   အတွင်းရှိ အရာအားလုံးကို အပြီးတိုင်ဖျက်မည်ဖြစ်သောကြောင့် မျှဝေသုံးစွဲနေသော project တွင် မလုပ်ဆောင်ပါနှင့်။ အကယ်၍
   တစ်ခု **ရှိပြီးသား** project ကို ရွေးခဲ့ပါက၊ `azd down` project နှင့် ၎င်း၏ resource group ကို ချန်ထားမည်ဖြစ်ပြီး
   သင် deploy လုပ်ထားသော hosted agent ကိုလည်း ဆက်လက်ထားရှိမည်ဖြစ်သည်။ မလိုအပ်တော့သော အရာများကို
   သီးခြားစီ (ဥပမာ Foundry portal တွင်).
5. ဤသင်ခန်းစာအတွက်သာ resource group တစ်ခု ဖန်တီးခဲ့ပါက ၎င်းကို ဖျက်နိုင်သည်
   Azure portal တွင်။

ကြည့်ပါ [ရင်းမြစ်များကို ရှင်းလင်းခြင်း](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## ပြဿနာဖြေရှင်းခြင်း

| လက္ခဏာ | စစ်ဆေးရန် |
| --- | --- |
| setting မရှိကြောင်း အမှားပြပြီး agent ပိတ်သွားသည် | ကူးယူပါ `.env.example` သို့ `.env` ပြီး တန်ဖိုးတိုင်းကို ဖြည့်ပါ။ |
| toolbox မှ HTTP 401 သို့မဟုတ် 403 ရရှိသည် | အောက်ပါတို့ဖြင့် ထပ်မံဝင်ရောက်ပါ `az login`၊ ထို့နောက် project တွင် သင့်အခန်းကဏ္ဍကို စစ်ဆေးပါ။ ကြည့်ပါ [agent ကို toolbox သို့ အထောက်အထားစိစစ်ခြင်း](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| agent စတင်သော်လည်း ကိရိယာမရှိပါ | စစ်ဆေးပါ `TOOLBOX_NAME` နှင့် မူရင်းဗားရှင်းတွင် ကိရိယာများ ရှိကြောင်း စစ်ဆေးပါ။ ကြည့်ပါ [ချိတ်ဆက်မှု ပြဿနာဖြေရှင်းခြင်း](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| အတည်ပြုချက်တောင်းခံမှု မပေါ်လာပါ | ကိရိယာကို အမှတ်အသားမပြုထားပါ `require_approval=always` agent အသုံးပြုနေသော ဗားရှင်းတွင်။ ဗားရှင်းကို စစ်ဆေးပါ သို့မဟုတ် သတ်မှတ်ထားပါ။ |
| အတည်ပြုချက်အဖြေကို ငြင်းပယ်သည် | ခေါ်ဆိုသူက အဖြေကို စကားဝိုင်းအသစ်တွင် ပို့ခဲ့သည်၊ သို့မဟုတ် သိုလှောင်မှုကို ပိတ်ထားသည်။ ၎င်းကို အောက်ပါတို့ဖြင့် ပို့ပါ `previous_response_id` နှင့် `store` ကို မသတ်မှတ်ပါနှင့် `false`. |
| မေးမြန်းခြင်းမရှိဘဲ ခေါ်ဆိုသူက ငြင်းပယ်သည် | ထည့်သွင်းချက်သည် အပြန်အလှန်လုပ်ဆောင်၍မရပါ (ပိုက်လိုင်းမှ ပေးပို့ထားခြင်း သို့မဟုတ် CI)ဖြစ်သည်။ ခေါ်ဆိုသူကို terminal တွင် လုပ်ဆောင်ပါ။ |
| အခြားအရာများ | ကြည့်ပါ [သင်ခန်းစာ 3.16 ပြဿနာဖြေရှင်းခြင်း](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) နှင့် [ပြဿနာဖြေရှင်းခြင်း](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)။ အကူအညီတောင်းခံမှုများတွင် token များကို ဘယ်တော့မှ မထည့်ပါနှင့်။ |

## နားလည်မှုကို စစ်ဆေးပါ

1. ကိရိယာတစ်ခုကို အမှတ်အသားပြုထားသည် `require_approval=always`။ ခွင့်မပြုထားသော ခေါ်ဆိုမှုကို ဘာက တားဆီးသနည်း။
   *သင့်ကုဒ်က လုပ်ဆောင်ရမည်။ ခေါ်ဆိုသူက အသုံးပြုသူကို မေးပြီး ရှင်းလင်းသော သဘောတူညီချက်ရမှသာ ခွင့်ပြုသည်။
   toolbox endpoint သည် ခေါ်ဆိုမှုကို မတားဆီးပါ.*
2. သင့်ခေါ်ဆိုသူသည် terminal မရှိသော CI တွင် လုပ်ဆောင်နေသည်။ အတည်ပြုချက်စစ်ဆေးမှုက ဘာလုပ်သင့်သနည်း။
   *ခေါ်ဆိုမှုကို ငြင်းပယ်ရန်.*
3. toolbox ဗားရှင်း 3 ကို ဖန်တီးခဲ့သော်လည်း agent များက ဗားရှင်း 2 ကို ဆက်လက်အသုံးပြုနေသည်။ ဘာကြောင့်နည်း။
   *ဗားရှင်း 3 ကို မူရင်းအဖြစ် သတ်မှတ်မထားပါ။ ၎င်းကို မူရင်းအဖြစ် သတ်မှတ်ပါ၊ သို့မဟုတ် agent များကို
   ဗားရှင်း 3 developer endpoint သို့ ချိတ်ဆက်သတ်မှတ်ပါ.*
4. ကိရိယာရှာဖွေမှုကို ဘယ်အချိန်တွင် ဖွင့်သင့်သနည်း။ *toolbox တစ်ခုတွင် ကိရိယာများစွာရှိသည့်အခါ (လေ့လာရန်အချက်များအရ
   ကိရိယာ ၁၀–၁၅ ခုထက်ပိုပါက အကြံပြုထားသည်).*

## အနှစ်ချုပ်နှင့် နောက်တစ်ဆင့်

သင်သည် Foundry toolbox မှ ကိရိယာများရယူသော hosted agent တစ်ခုကို လုပ်ဆောင်ခဲ့ပြီး
toolbox က အတည်ပြုချက်ကို မပြဋ္ဌာန်းသောကြောင့် သင့်ကိုယ်ပိုင်ကုဒ်တွင် အတည်ပြုချက်စစ်ဆေးမှုကို ထည့်သွင်းခဲ့သည်
`require_approval`။ ဗားရှင်းများကို သတ်မှတ်ထားပုံ၊ toolbox ကြီးများတွင် ရှာဖွေပုံကိုလည်း လေ့လာခဲ့ပြီး
အသုံးပြုသူကိုယ်စား အကောင့်ဝင်ပုံကိုပါ လေ့လာခဲ့သည်။ မမေ့ပါနှင့် [ရှင်းလင်းရန်](#clean-up-when-you-finish),
ထို့နောက် ပြန်သွားပါ [အဆင့်မြင့်အကြောင်းအရာများ ခြုံငုံသုံးသပ်ချက်](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
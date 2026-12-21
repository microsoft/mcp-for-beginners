# Foundry Toolbox ဆိုတာ ဘာလဲ။

**ရွေးချယ်နိုင်သည် – cloud လိုအပ်သည်.** ဤသင်ခန်းစာသည် အခမဲ့အစပြုသူလမ်းကြောင်းတွင် မပါဝင်ပါ။

**အဆင့်:** အလယ်အလတ်၊ ရွေးချယ်နိုင်သည်။ **ခန့်မှန်းအချိန်:** အတွက် ၁၅ မိနစ်
toolbox ရှိပြီးသားဆိုလျှင် လက်တွေ့လုပ်ဆောင်ရန် အဆင့်များ၊
ဖတ်ရှုချိန်အပါအဝင် မိနစ် ၃၀–၄၅။ **ကြိုတင်လိုအပ်ချက်:** [client တစ်ခု ဖန်တီးရန်](../02-client/README.md),
[server တစ်ခုကို စစ်ဆေးပြီး အမှားရှာရန်](../13-mcp-inspector/README.md)နှင့်
[Toolkit၊ Toolbox နှင့် bridge တို့၏ ကွာခြားချက်](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ရွေးချယ်နိုင်သော လမ်းကြောင်း:** ပြီးနောက် [server တစ်ခုကို စစ်ဆေးပြီး အမှားရှာရန်](../13-mcp-inspector/README.md);
သို့ ပြန်သွားပါ [သင်ယူမှုလမ်းကြောင်း](../README.md#your-learning-path).

> [!WARNING]
> **Azure လိုအပ်သည် (အခကြေးငွေပေးရသော အရင်းအမြစ်များ).** Azure စာရင်းသွင်းမှုတစ်ခု၊
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> toolbox ပါသော project တစ်ခုနှင့် အသုံးပြုရန်တင်ထားသော model တစ်ခု လိုအပ်သည်။ ဤအရင်းအမြစ်များ ရှိနေစဉ်တွင် ငွေကုန်ကျနိုင်သည်။
> အခမဲ့အစပြုသူလမ်းကြောင်းကို လိုက်နေပါက ဤသင်ခန်းစာကို ကျော်ပါ။
> သင်တန်း၏ နောက်ပိုင်းအပိုင်းများတွင်လည်း ၎င်းအပေါ် မူတည်မှုမရှိပါ။

<!-- Separate callouts. -->

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint နှင့်ပတ်သက်သည့် သတိပြုရန်အချက်:** ဤပစ်မှတ်သည် ဤသင်တန်း၏ local code နှင့်
tooling တို့အတွက်သာ ဖြစ်ပြီး Microsoft ၏ hosted service အတွက် မဟုတ်ပါ။ ဤသင်ခန်းစာက hosted Foundry Toolbox endpoint အသုံးပြုသည့် MCP revision ကို အတည်ပြုပေးခြင်းမရှိသလို၊ သင်တန်းကလည်း ထို endpoint ကို
နှင့် နှိုင်းယှဉ်စမ်းသပ်ထားခြင်း မရှိပါ။
ဤ endpoint ကို `2026-07-28`နှင့် စမ်းသပ်ထားခြင်း မရှိပါ။ မည်သည့် `2026-07-28`
အပြုအမူကိုမဆို အားကိုးခြင်းမပြုမီ
[Foundry Toolbox documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
နှင့် သင့် client အမှန်တကယ် ညှိနှိုင်းသတ်မှတ်သည့် protocol version ကို စစ်ဆေးပါ။
[အဆင့် ၃ script](#step-3-list-tools-with-python) က ၎င်းကို ဖော်ပြပေးသည်။ တိုးတက်မှုကို
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ပြီးသောအခါ ရှင်းလင်းပါ

ဤသင်ခန်းစာတွင် toolbox မှသာ ဖတ်ရှုသောကြောင့် အရင်းအမြစ်များ ဖန်တီးမည်မဟုတ်ပါ။
ဤသင်ခန်းစာအတွက်သာ toolbox သို့မဟုတ် project တစ်ခု ဖန်တီးခဲ့ပါက နောက်ပိုင်းတွင် ဖျက်ပစ်ပါ။
သို့မှသာ ၎င်းအတွက် ဆက်လက်ငွေပေးချေစရာ မလိုတော့ပါ။

1. သင့် shell မှ access token ကို ရှင်းလင်းပါ (ကြည့်ရန် [အဆင့် ၁](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell တွင်ဖြစ်စေ၊ `unset TOKEN` bash တွင်ဖြစ်စေ။
2. toolbox ကို
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 သို့မဟုတ် နောက်ပိုင်းဗားရှင်းနှင့် `microsoft.foundry` extension ကို အသုံးပြု၍ ဖျက်ပါ)သို့မဟုတ် ၎င်းကို ဖျက်ပါ
   Foundry Toolkit ရှိ Toolboxes တက်ဘ်မှ။

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   toolbox ကို ဖျက်လိုက်သည်နှင့် ၎င်း၏ endpoint အလုပ်မလုပ်တော့ပါ။
3. ဤသင်ခန်းစာအတွက်သာ resource group တစ်ခု ဖန်တီးခဲ့ပါက Azure portal မှ
   resource group ကို ဖျက်ပါ၊ သို့မဟုတ် `azd down` project folder မှ
   ကို လုပ်ဆောင်ပါ။ `azd down` ၎င်းသည် ထို resource group ထဲရှိ အရာအားလုံးကို အပြီးတိုင် ဖျက်ပစ်သည်၊
   ထို့ကြောင့် မျှဝေသုံးစွဲသော သို့မဟုတ် ရှိပြီးသား project တွင် ၎င်းကို မလုပ်ဆောင်ပါနှင့်။ ကြည့်ရန်
   [အရင်းအမြစ်များကို ရှင်းလင်းခြင်း](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## သင်သင်ယူရမည့်အရာများ

ဤသင်ခန်းစာပြီးဆုံးချိန်တွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်ပါမည်။

- Foundry toolbox ဆိုသည်မှာ ဘာလဲ၊ မည်သည့် tool အမျိုးအစားများကို အုပ်စုဖွဲ့နိုင်သလဲဆိုသည်ကို ရှင်းပြနိုင်မည်။
- agent များသည် toolbox တစ်ခုသို့ မည်သို့ချိတ်ဆက်သည်ကို ဖော်ပြနိုင်မည်။
- Microsoft Entra ID ဖြင့် အကောင့်ဝင်ပြီး MCP Inspector နှင့် Python MCP client ကို အသုံးပြု၍ toolbox တစ်ခု၏ tool များကို စာရင်းပြုစုနိုင်မည်။
  MCP Inspector နှင့် Python MCP client ကို အသုံးပြု၍ toolbox တစ်ခု၏ tool များကို စာရင်းပြုစုနိုင်မည်။
- ဘာကြောင့် `require_approval=always` တစ်ခုတည်းဖြင့် tool ခေါ်ဆိုမှုကို မရပ်တန့်နိုင်ကြောင်း ရှင်းပြနိုင်မည်။

## Toolkit၊ Toolbox နှင့် bridge တို့သည် မတူညီသောအရာများဖြစ်သည်

**Foundry Toolkit** သည် VS Code extension တစ်ခုဖြစ်သည်။ **Foundry Toolbox** သည် စီမံခန့်ခွဲထားသော
Foundry project တစ်ခုရှိ MCP endpoint ဖြစ်ပြီး ဤသင်ခန်းစာတွင် ဖော်ပြထားသည်။
**MCP bridge** သည် [သင်ခန်းစာ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
တွင် ပါဝင်သော သင်တန်းပုံစံတစ်ခုဖြစ်ပြီး သင့်ကိုယ်ပိုင် code က MCP tool များကို agent တစ်ခုထံ ပေးပို့သည်။ ကြည့်ရန်
နှင့် [နှိုင်းယှဉ်ဇယား](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) နှင့်
ဝေါဟာရစာရင်း [ဝေါဟာရစာရင်း](../../00-Introduction/glossary.md#foundry-toolbox).

## toolbox ဆိုတာ ဘာလဲ။

တစ်ခု [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
သည် Foundry က **MCP နှင့် ကိုက်ညီသော endpoint တစ်ခုတည်းမှတစ်ဆင့်
ဖော်ပြပေးသည့် ရွေးချယ်စုစည်းထားသော tool အစုတစ်ခုဖြစ်သည်။**. ၎င်းကို Foundry project တစ်ခုတွင် တစ်ကြိမ်တည်ဆောက်ပြီးနောက်၊ ဝင်ရောက်ခွင့်ရှိသော agent သို့မဟုတ် MCP client မည်သူမဆို ၎င်း၏ tool များကို ရှာဖွေပြီး အသုံးပြုနိုင်သည်။
tool တစ်ခုစီအတွက် အထောက်အထားများကို သင့် agent ၏ code ထဲတွင်မဟုတ်ဘဲ project connections တွင် သိမ်းဆည်းထားသည်။
tool တစ်ခုစီအတွက် အထောက်အထားများကို project connections တွင် သိမ်းဆည်းထားသည်။

toolbox တစ်ခုကို ပြောင်းလဲမှုတိုင်းသည် မပြောင်းလဲနိုင်သော **ဗားရှင်းတစ်ခုကို ဖန်တီးပေးသည်။**. ပထမဗားရှင်းသည်
ဖြစ်လာပြီး၊ `default_version`နောက်ပိုင်းဗားရှင်းများကို agent များ
မမြင်မီ မြှင့်တင်အသုံးပြုရမည်။

### toolbox တစ်ခုတွင် အုပ်စုဖွဲ့နိုင်သော tool အမျိုးအစားများ

အဆိုအရ [ပံ့ပိုးထားသော tool များစာရင်း](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
toolbox တစ်ခုတွင် အောက်ပါတို့ကို ပေါင်းစပ်နိုင်သည်။

- [MCP server များ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  အပါအဝင် [connector namespace များကို အသုံးပြုထားသော စီမံခန့်ခွဲထားသည့် MCP server များ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**အစမ်းကြည့်ရှုမှု**)
- [OpenAPI tool များ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [agent အချင်းချင်း (A2A) tool များ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [ဝဘ်ရှာဖွေမှု](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)၊ code interpreter၊ file search၊ browser
  အလိုအလျောက်လုပ်ဆောင်မှု၊ Fabric IQ၊ Work IQ နှင့် reminder tool
- [Tool search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ထည့်သွင်းပေးသည့် `tool_search` နှင့် `call_tool` toolbox ကြီးများအတွက် အထောက်အကူပြု tool များ
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**အစမ်းကြည့်ရှုမှု**)

agent tool အချို့ကို toolbox ထဲသို့ ထည့်၍မရပါ။ ဥပမာ
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
tool အမျိုးအစားတိုင်းကို region တိုင်း သို့မဟုတ် model တိုင်းတွင် ရရှိနိုင်မည်မဟုတ်ပါ။

## toolbox သည် agent များနှင့် မည်သို့ချိတ်ဆက်သနည်း

toolbox သည် Streamable HTTP မှတစ်ဆင့် ဝင်ရောက်သည့် MCP server တစ်ခုဖြစ်သည်။ ခေါ်ဆိုသူများက
scope အတွက် Microsoft Entra bearer token ကို ပေးပို့သည် `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*စာသားဖြင့် ဖော်ပြချက်:* agent သို့မဟုတ် MCP client တစ်ခုက Entra token ပါသော MCP request များကို toolbox endpoint တစ်ခုထံ ပေးပို့သည်။
toolbox သည် project ၏ connection များတွင် သိမ်းထားသော အထောက်အထားများကို အသုံးပြုပြီး ခေါ်ဆိုမှုတစ်ခုစီကို သက်ဆိုင်ရာ
MCP server၊ OpenAPI tool၊ A2A agent သို့မဟုတ် built-in tool ထံ ပို့ပေးသည်။
သက်ဆိုင်ရာ အထောက်အထားများကို project ၏ connection များတွင် သိမ်းထားသည်။

ချိတ်ဆက်ရန် အသုံးများသောနည်းလမ်းများ။

- **Hosted agent များ** Microsoft က ထိန်းသိမ်းပေးသော
  [Python နှင့် .NET ပေါင်းစည်းမှုများကို အသုံးပြုသည်။](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (ကြည့်ရန် [hosted agent များ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** နှင့် [Foundry Toolbox ကို LangChain နှင့် အသုံးပြုခြင်း](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **မည်သည့် MCP client မဆို**, ဥပမာ MCP Inspector သို့မဟုတ် ဤသင်ခန်းစာပါ Python client၊
  toolbox တစ်ခုက မည်သည့် tool များကို ဖော်ပြပေးသည်ကို စစ်ဆေးရန်။

toolbox တစ်ခုတွင် [endpoint ပုံစံနှစ်မျိုး ရှိသည်](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| အခန်းကဏ္ဍ | Endpoint | အသုံးပြုပုံ |
| --- | --- | --- |
| အသုံးပြုသူ | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | agent များကို ချိတ်ဆက်သည်။ အမြဲတမ်း `default_version` |
| တီထွင်သူ | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | မြှင့်တင်အသုံးမပြုမီ သတ်မှတ်ထားသော ဗားရှင်းတစ်ခုကို စမ်းသပ်ရန် |

`{project_endpoint}` ပုံစံမှာ
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### ခွင့်ပြုချက်ပေးရန်မှာ သင့် agent ၏ တာဝန်ဖြစ်သည်

toolbox တစ်ခုက tool တစ်ခုကို `require_approval=always`အဖြစ် သတ်မှတ်နိုင်သည်။ endpoint သည် **မ
တားဆီး** `tools/call` ထို tool အတွက် လုပ်ဆောင်မှုကို မပြုပါ။ မည်သူ့ထံမှမျှ မေးမြန်းခွင့်တောင်းခံခြင်းမရှိဘဲ agent က ၎င်းကို ခေါ်ဆိုနိုင်သေးသည်။
သင့် agent ၏ ကိုယ်ပိုင် code သည် tool အမည်နှင့် အကြောင်းပြချက်များကို အသုံးပြုသူအား ပြသရမည်၊
သဘောတူညီချက်ရရန် စောင့်ပြီးမှသာ ခေါ်ဆိုမှုကို ပြုလုပ်ရမည်။ system prompt တစ်ခုတည်းဖြင့်
ဤစည်းမျဉ်းကို အတည်ပြုမထားနိုင်ပါ။ ကြည့်ရန်
[tool ခွင့်ပြုချက်ကို အတည်ပြုခြင်း](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
ခွင့်ပြုချက်ဆိုင်ရာ လမ်းညွှန်ချက်ကို [သင့် client တွင် LLM ထည့်ခြင်း](../03-llm-client/README.md),
နှင့် အမျိုးအစားသတ်မှတ်ထားသော`yes` ခွင့်ပြုချက်ကို
[သင်ခန်းစာ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

တွင် ကြည့်ပါ။ tool များကို စာရင်းပြုစုရုံဖြင့် ၎င်းတို့ကို မလုပ်ဆောင်ပါ။ ဤသင်ခန်းစာရှိ နမူနာများသည် tool များကို စာရင်းပြုစုရုံသာ ပြုလုပ်သည်။

## မစတင်မီ

သင့်တွင် အောက်ပါတို့ လိုအပ်သည်။

- toolbox ရှိပြီးသား Foundry project တစ်ခု။ တစ်ခုဖန်တီးရန်
  [toolbox တစ်ခု ဖန်တီးပြီး စီမံခန့်ခွဲခြင်း](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  သို့မဟုတ် [toolbox အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- ကို လိုက်နာပါ။ **Foundry User** project အတွက် role
  ([ကြိုတင်လိုအပ်ချက်များ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- နှင့် [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ဖြင့် အကောင့်ဝင်ထားပြီး `az login` project ပိုင်ဆိုင်သည့် tenant သို့ ဝင်ထားရမည်။
- MCP Inspector အတွက် Node.js 26.14.0 LTS နှင့် Python client အတွက် Python 3.13။

### toolbox endpoint ကို ရယူပါ

ကို အသုံးပြုပါ **consumer** endpoint။ အောက်ပါတို့ထဲမှ တစ်ခုကို ရွေးပါ။

- VS Code တွင် **Foundry Toolkit** ကို Activity Bar မှ ရွေးပါ။ အောက်ရှိ
  **My Resources**, တွင် သင့် project ကို ချဲ့ဖွင့်ပြီး **Tools**. ကို ရွေးပါ။ **Toolboxes**
  တက်ဘ်တွင် **Endpoint URL** ကော်လံရှိ တန်ဖိုးကို ကူးယူပါ။
- သို့မဟုတ် `azd ai toolbox show <toolbox-name>` ကို လုပ်ဆောင်ပြီး အထက်ပါ
  consumer ပုံစံမှ URL ကို တည်ဆောက်ပါ။

၎င်းကို environment variable တစ်ခုတွင် သိမ်းဆည်းပါ။ PowerShell တွင်။

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash တွင်။

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## အဆင့် ၁: အကောင့်ဝင်ပြီး token ရယူပါ

Inspector အတွက် bearer token လိုအပ်သည်။ Foundry အတွက် သက်တမ်းတို Entra token တစ်ခုရယူပြီး
၎င်းကို environment variable တစ်ခုတွင် သိမ်းပါ။ token ကို URL ထဲတွင် ဘယ်တော့မှ မထည့်ပါနှင့်။

PowerShell။

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash။

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> token ကို စကားဝှက်ကဲ့သို့ သဘောထားပါ။ ၎င်းကို မဖော်ပြပါနှင့်၊ မမျှဝေပါနှင့်၊ commit မလုပ်ပါနှင့်။
> command line တွင် ရိုက်ထည့်သော token များသည် shell history သို့မဟုတ် process
> စာရင်းများတွင် ပါသွားနိုင်သောကြောင့် ပြီးသည့်အခါ variable ကို ရှင်းလင်းပါ။ (ကြည့်ရန်
> [ရှင်းလင်းခြင်း](#clean-up-when-you-finish)).

## အဆင့် ၂: MCP Inspector ဖြင့် tool များကို စာရင်းပြုစုပါ

သတ်မှတ်ထားသော Inspector CLI ကို toolbox နှင့် တွဲ၍ လုပ်ဆောင်ပါ။ ၎င်းသည် `tools/list` ကို ပေးပို့ပြီး
ရလဒ်ကို ဖော်ပြသည်။

PowerShell။

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash။

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

ရလဒ်ရှိ tool တစ်ခုစီတွင် `name`တစ်ခု၊ `description`တစ်ခု၊ `inputSchema`တစ်ခုနှင့်၊
toolbox tool များအတွက် `_meta.tool_configuration.require_approval` တန်ဖိုးတစ်ခု ပါရှိသည်။
Inspector သည် ဖော်ပြသည့်အခါ အရေးကြီးသော header များကို ဖုံးကွယ်ပေးသည်။ Inspector
ရွေးချယ်စရာများအကြောင်း ပိုမိုသိရှိရန် ကြည့်ရန် [server တစ်ခုကို စစ်ဆေးပြီး အမှားရှာရန်](../13-mcp-inspector/README.md).

## အဆင့် ၃: Python ဖြင့် tool များကို စာရင်းပြုစုပါ

ဤ [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script သည်
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ဖြင့် အကောင့်ဝင်ပြီး သင့် `az login` session ကို ပြန်လည်အသုံးပြုသည်။ ၎င်းသည် toolbox သို့ ချိတ်ဆက်ကာ tool အားလုံးကို စာရင်းပြုစုသည်
ပြီး tool တစ်ခုစီ၏ အမည်၊ ခွင့်ပြုချက်သတ်မှတ်ချက်နှင့် ဖော်ပြချက်ကို ပြသသည်။ ၎င်းသည် tool တစ်ခုကို ဘယ်တော့မှ
မခေါ်ဆိုသလို token ကိုလည်း ဘယ်တော့မှ မဖော်ပြပါ။

အောက်ပါ `16-foundry-toolbox/python` folder မှ။

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

script သည် `TOOLBOX_ENDPOINT` ကို environment မှ ဖတ်ယူသည်။ အစားထိုး၍
`.env.example` သို့ ကူးယူပြီး `.env` ထိုနေရာတွင် endpoint ကို ကူးထည့်နိုင်သည်။ `.env` ကို
Git က လျစ်လျူရှုသည်။ variable မရှိပါက အကောင့်မဝင်မီ script ရပ်တန့်သွားမည်။

script ၏ အဓိကအပိုင်းသည် token ကို header အဖြစ် ပေးပို့ပြီး tool များကို တောင်းဆိုသည်။

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` server တစ်ခုက လိုအပ်သည့်အခါ client သည် ပိုဟောင်းသော ချိတ်ဆက်မှု handshake ကို အစားထိုးအသုံးပြုနိုင်စေသည်။
script သည် client က အမှန်တကယ် ညှိနှိုင်းသတ်မှတ်ခဲ့သော protocol version ကို ဖော်ပြပေးသည်၊
ထို့ကြောင့် သင့် toolbox က မည်သည့် version ကို အသုံးပြုခဲ့သည်ကို သိနိုင်သည်။

ရလဒ်နမူနာ (သရုပ်ပြရန်သာဖြစ်သည်။ သင့် tool အမည်များ၊ version နှင့် ဖော်ပြချက်များ
ကွဲပြားနေမည်။):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

အကယ်၍ `send_email` ကို agent တစ်ခုက အသုံးပြုပါက tool ကို မခေါ်ဆိုမီ agent ၏ code က
အသုံးပြုသူကို မေးမြန်းရမည်။

## အခြားဘာသာစကားများ

Microsoft သည် toolbox ပေါင်းစည်းမှုများကို **Python နှင့် .NET** အတွက်သာ ထိန်းသိမ်းပေးသောကြောင့် ဤ
သင်ခန်းစာတွင် TypeScript၊ Java သို့မဟုတ် Rust နမူနာများ မပါဝင်ပါ။ အခြားဘာသာစကားတစ်ခုမှ toolbox ကို ခေါ်ဆိုရန်
ရိုးရိုး MCP Streamable HTTP client ကို အသုံးပြုပြီး ကိုယ်ပိုင်
Entra token ကို `https://ai.azure.com/.default`အတွက် ရယူကာ hosted-agent
runtime စာချုပ်ကို ကိုယ်တိုင် အကောင်အထည်ဖော်ရမည်။
([hosted agent တစ်ခုနှင့် toolbox ကို အသုံးပြုပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
စိတ်ကြိုက်အကောင့်ဝင်ကုဒ် မလိုဘဲ ပြသနိုင်သည့်အခါမှသာ အခြားဘာသာစကားများအတွက် နမူနာများကို စီစဉ်ထားသည်။
အကောင့်ဝင်ရန် စိတ်ကြိုက်ကုဒ် မလိုဘဲ ပြသနိုင်သည့်အခါတွင်။

## ပြဿနာဖြေရှင်းခြင်း

| လက္ခဏာ | စစ်ဆေးရန် |
| --- | --- |
| HTTP 401 | token သက်တမ်းကုန်သွားခြင်း သို့မဟုတ် scope မှားယွင်းစွာ အသုံးပြုထားခြင်း ဖြစ်နိုင်သည်။ `https://ai.azure.com/.default`. |
| HTTP 403 | ဝင်ရောက်ခွင့်စစ်ဆေးမှု နှစ်ခုရှိသည်။ toolbox ကို ခေါ်ဆိုသည့် သင့်အထောက်အထားနှင့် toolbox က downstream tool တစ်ခုစီကို ခေါ်ဆိုသည့်အခါ စစ်ဆေးမှုတို့ဖြစ်သည်။ project၊ version နှင့် သင့် role ကို ဦးစွာစစ်ဆေးပါ။ ကြည့်ရန် [Toolbox အထောက်အထားစစ်ဆေးခြင်း](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| tool မရှိခြင်း သို့မဟုတ် မျှော်လင့်ထားသည်ထက် နည်းခြင်း | toolbox အမည်နှင့် default version တွင် လိုအပ်သော tool များရှိမရှိ စစ်ဆေးပါ။ MCP၊ A2A သို့မဟုတ် OpenAPI tool များအတွက် ၎င်းတို့၏ connection များနှင့် ခွင့်ပြုချက်များကို စစ်ဆေးပါ။ Built-in tool များကို စတင်ပြင်ဆင်နေဆဲ ဖြစ်နိုင်သည်။ စက္ကန့်အနည်းငယ်စောင့်ပြီး ထပ်ကြိုးစားပါ။ |
| ဗားရှင်းအသစ်၏ ကိရိယာများ မပေါ်လာပါ | အသုံးပြုသူ endpoint သည် မူလဗားရှင်းကိုသာ ပေးဆောင်သည်။ [ဗားရှင်းကို မြှင့်တင်ပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)သို့မဟုတ် developer endpoint ဖြင့် စမ်းသပ်ပါ။ |
| အခြားအရာများ | လိုက်နာရန် [ပြဿနာဖြေရှင်းရန်](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) နှင့် [ရှာဖွေတွေ့ရှိမှု မအောင်မြင်ခြင်းများကို စစ်ဆေးရန်](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)။ ပံ့ပိုးမှုတောင်းဆိုချက်များတွင် တိုကင်များကို မည်သည့်အခါမျှ မထည့်ပါနှင့်။ |

## နားလည်မှုကို စစ်ဆေးပါ

1. စီမံခန့်ခွဲထားသော MCP endpoint သည် Foundry Toolkit လား၊ Foundry Toolbox လား။
   *Foundry Toolbox ဖြစ်သည်။ Foundry Toolkit သည် VS Code extension ဖြစ်သည်.*
2. ကိရိယာတစ်ခုကို `require_approval=always`ဟု အမှတ်အသားပြုထားသည်။ toolbox က
   `tools/call` ကို မည်သူမျှ အတည်မပြုထားပါက ငြင်းပယ်မလား။ *မဟုတ်ပါ။ သင့် agent ၏ ကုဒ်က အသုံးပြုသူကို မေးမြန်းရမည်
   အရင်ဆုံး.*
3. agent များတွင် အသုံးပြုသူ endpoint ကို အဘယ်ကြောင့် အသုံးပြုသနည်း။ *၎င်းသည် အမြဲတမ်း မူလ
   ဗားရှင်းကို ပေးဆောင်သောကြောင့် agent ကုဒ်ကို မပြောင်းလဲဘဲ ဗားရှင်းအသစ်ကို မြှင့်တင်နိုင်သည်.*

## အနှစ်ချုပ်နှင့် နောက်တစ်ဆင့်

Foundry toolbox သည် Microsoft Entra ID ဖြင့် ဝင်ရောက်ထားသော MCP endpoint တစ်ခုတည်းနောက်ကွယ်တွင် ကိရိယာအမျိုးအစားများစွာကို စုစည်းပေးသည်
။ ၎င်း၏ကိရိယာများကို Inspector နှင့် Python ဖြင့် စာရင်းပြုစုခဲ့သည်
၎င်းတို့ကို မည်သည့်အရာကိုမျှ မလုပ်ဆောင်ဘဲ။ အောက်ပါတို့ကို သတိရပါ [ရှင်းလင်းရန်](#clean-up-when-you-finish),
ထို့နောက် ပြန်သွားရန် [သင်ယူမှုလမ်းကြောင်းသို့](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
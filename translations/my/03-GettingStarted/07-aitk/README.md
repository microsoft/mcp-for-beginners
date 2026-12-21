# Visual Studio Code အတွက် Microsoft Foundry Toolkit ဖြင့် server တစ်ခုကို အသုံးပြုခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အစပြုသူ၊ ရွေးချယ်နိုင်သည်။ **ခန့်မှန်းကြာချိန်:** ၄၅–၉၀ မိနစ်၊
တပ်ဆင်ပြင်ဆင်ချိန် မပါဝင်ပါ။ **လိုအပ်ချက်:** [သင်၏ ပထမဆုံး server](../01-first-server/README.md).

**ရွေးချယ်နိုင်သော လမ်းကြောင်း:** မှ [သင်၏ ပထမဆုံး server](../01-first-server/README.md);
ထို့နောက် [သင်ယူမှုလမ်းကြောင်းသို့ ပြန်သွားပါ](../README.md#your-learning-path).

AI agent တစ်ခု တည်ဆောက်ရာတွင် ဉာဏ်ရည်ထက်မြက်သော တုံ့ပြန်မှုများ ဖန်တီးပေးရုံသာမက၊ agent ကို လုပ်ဆောင်ချက်များ လုပ်ဆောင်နိုင်စွမ်း ပေးအပ်ဖို့လည်း လိုအပ်သည်။ ထိုနေရာတွင် Model Context Protocol (MCP) က ပါဝင်လာသည်။ MCP သည် agent များအတွက် ပြင်ပကိရိယာများနှင့် ဝန်ဆောင်မှုများကို တစ်သမတ်တည်းသော နည်းလမ်းဖြင့် အသုံးပြုနိုင်စေသည်။ ၎င်းကို သင့် agent ကို အသုံးပြုနိုင်သော ကိရိယာပုံးတစ်ခုထဲသို့ ချိတ်ဆက်ပေးသကဲ့သို့ *အမှန်တကယ်* စဉ်းစားကြည့်ပါ။
ဤသည် ဥပမာပြုနှိုင်းယှဉ်ချက်သာဖြစ်ပြီး Microsoft Foundry Toolbox ထုတ်ကုန်ကို ဆိုလိုခြင်းမဟုတ်ပါ။ ကြည့်ရန်
[Toolkit နှင့် Toolbox နှင့် bridge တို့၏ ကွာခြားချက်](#toolkit-vs-toolbox-vs-bridge).

သင့် agent ကို calculator MCP server နှင့် ချိတ်ဆက်လိုက်သည်ဟု ယူဆကြည့်ပါ။ ထိုအခါ “47 ကို 89 နဲ့ မြှောက်ရင် ဘယ်လောက်လဲ” ဟူသော prompt ကို လက်ခံရုံဖြင့် သင့် agent က သင်္ချာလုပ်ဆောင်ချက်များကို လုပ်ဆောင်နိုင်ပြီဖြစ်သည်—logic ကို ကြိုတင် hardcode လုပ်ရန်၊ သို့မဟုတ် စိတ်ကြိုက် API များ တည်ဆောက်ရန် မလိုတော့ပါ။

## ခြုံငုံသုံးသပ်ချက်

ဤသင်ခန်းစာတွင် calculator MCP server ကို
[Visual Studio Code အတွက် Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
ဖြင့် agent တစ်ခုနှင့် ချိတ်ဆက်ကာ သဘာဝဘာသာစကားဖြင့် သင်္ချာလုပ်ဆောင်ချက်များ လုပ်ဆောင်နိုင်စေရန် ဖော်ပြထားသည်။

Microsoft Foundry Toolkit သည် generative
AI အက်ပ်များကို local နှင့် cloud-hosted မော်ဒယ်များဖြင့် ဖန်တီးခြင်းနှင့် စမ်းသပ်ခြင်းကို ပိုမိုလွယ်ကူစေသည်။

*မှတ်ချက်*: လက်ရှိတွင် Toolkit သည် Python နှင့် TypeScript MCP template များကို ပံ့ပိုးထားသည်။

## Toolkit နှင့် Toolbox နှင့် bridge တို့၏ ကွာခြားချက်

အမည်ဆင်တူသည့် သုံးခုသည် အဓိပ္ပာယ်မတူပါ
([ဝေါဟာရရှင်းလင်းချက်](../../00-Introduction/glossary.md#foundry-toolkit)).

| အမည် | အမျိုးအစား | အသုံးပြုရမည့်အချိန် | ပိုမိုလေ့လာရန် |
| --- | --- | --- | --- |
| **Foundry Toolkit** | ဤသင်ခန်းစာတွင် အသုံးပြုသော VS Code extension | သင်သည် editor ထဲတွင် agent များနှင့် MCP server များကို ဖန်တီးသည် | [Toolkit အကြောင်းအကျဉ်း](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | MCP server များ၊ OpenAPI၊ A2A၊ ဝဘ်ရှာဖွေမှုနှင့် အခြားအရာများကဲ့သို့သော ကိရိယာများစွာအတွက် Foundry project အတွင်းရှိ စီမံခန့်ခွဲထားသော MCP endpoint | agent အများအပြားအတွက် စီမံအုပ်ချုပ်ထားသော endpoint တစ်ခု လိုအပ်သည့်အခါ၊ Azure လိုအပ်သည် (အခပေးရင်းမြစ်များ) | [Toolbox အကြောင်းအကျဉ်း](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | သင်ခန်းစာတွင် အသုံးပြုသော နည်းလမ်းတစ်ခုဖြစ်သည်။ သင့် host code က Foundry agent အတွက် MCP ကိရိယာများကို function tool များအဖြစ် ပေးသည် | သင့် code က ခေါ်ဆိုမှုတစ်ခုချင်းစီကို အတည်ပြုပြီး လုပ်ဆောင်စေလိုသည့်အခါ | [သင်ခန်းစာ 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) နှင့် [function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit သည် toolbox အတွက် အစပြု code ကို အလိုအလျောက် ဖန်တီးပေးနိုင်သည်။ Toolbox ကိရိယာတစ်ခုတွင်
`require_approval=always` မတားဆီးပါ `tools/call`ဟု သတ်မှတ်ထားပါက agent ၏ code သည်
[အသုံးပြုသူကို ဦးစွာမေးမြန်းရမည်](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **ပရိုတိုကောဆိုင်ရာ မှတ်ချက်:** MCP 2026-07-28 နှင့် Toolbox ကိုက်ညီမှုရှိမရှိ
> မစမ်းသပ်ရသေးပါ။ ဤသင်တန်းသည် ကိုက်ညီမှုရှိကြောင်း အာမခံခြင်းမပြုပါ။ စောင့်ကြည့်ရန်
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာပြီးဆုံးချိန်တွင် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။

- Microsoft Foundry Toolkit ဖြင့် MCP server တစ်ခုကို အသုံးပြုနိုင်သည်။
- MCP server က ပံ့ပိုးသည့် ကိရိယာများကို ရှာဖွေပြီး အသုံးပြုနိုင်ရန် agent configuration ကို စီစဉ်သတ်မှတ်နိုင်သည်။
- သဘာဝဘာသာစကားဖြင့် MCP ကိရိယာများကို အသုံးပြုနိုင်သည်။

## လုပ်ဆောင်ပုံ

အဆင့်မြင့်သဘောတရားအရ ဤသို့ လုပ်ဆောင်ရမည်။

- agent တစ်ခု ဖန်တီးပြီး ၎င်း၏ system prompt ကို သတ်မှတ်ပါ။
- calculator ကိရိယာများပါဝင်သော MCP server တစ်ခု ဖန်တီးပါ။
- Agent Builder ကို MCP server နှင့် ချိတ်ဆက်ပါ။
- သဘာဝဘာသာစကားဖြင့် agent ၏ tool ခေါ်ယူမှုကို စမ်းသပ်ပါ။

ကောင်းပါပြီ၊ လုပ်ဆောင်ပုံကို နားလည်ပြီဖြစ်သောကြောင့် MCP မှတစ်ဆင့် ပြင်ပကိရိယာများကို အသုံးချကာ AI agent တစ်ခု၏ စွမ်းဆောင်ရည်များကို မြှင့်တင်ရန် စီစဉ်ကြပါစို့!

## လိုအပ်ချက်များ

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code အတွက် Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 နှင့် model deployment တစ်ခုပါဝင်သော Microsoft Foundry project။
  မော်ဒယ်ထံ တောင်းဆိုမှုများအတွက် ကုန်ကျစရိတ် ကျသင့်နိုင်သည်။

## လက်တွေ့လုပ်ဆောင်ချက် - server တစ်ခုကို အသုံးပြုခြင်း

ဤလက်တွေ့လုပ်ဆောင်ချက်တွင်
Visual Studio Code အတွင်းရှိ MCP server တစ်ခုမှ ကိရိယာများကို အသုံးပြုပြီး Microsoft Foundry Toolkit ဖြင့် AI agent တစ်ခုကို တည်ဆောက်၊ လုပ်ဆောင်ကာ တိုးချဲ့သွားမည်။

### -0- ကြိုတင်အဆင့်၊ Microsoft Foundry GPT-5.1 deployment တစ်ခု ထည့်ပါ

Microsoft Foundry ရင်းမြစ်တစ်ခု ဖန်တီးပြီး **GPT-5.1**, ကို deploy လုပ်ကာ deployment ကို ထည့်ပါ
သို့ **My Models**. deployment တစ်ခု ရွေးချယ်ရာတွင်
[မော်ဒယ် အနားယူမည့်အစီအစဉ်](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ကို ပြန်လည်ကြည့်ရှုပါ။

1. ဖွင့်ပါ **Microsoft Foundry Toolkit** ကို **Activity Bar**.
1. ရှိ **Catalog** အပိုင်းတွင် **Models** ကိုရွေးပြီး **Model Catalog**. Models **ကို ရွေးချယ်ခြင်းဖြင့်** Model Catalog **ကို** editor tab အသစ်တစ်ခုတွင် ဖွင့်ပေးသည်။
1. သင်၏ Microsoft Foundry project ကို ချိတ်ဆက်ပြီး **GPT-5.1** deployment ကို ရွေးပါ။
1. ကိုနှိပ်ပါ **+ Add** deployment ကို သင့် **My Models** စာရင်းထဲသို့ ထည့်ရန်။
1. ရှိ **Activity Bar**, စာရင်းထဲတွင် deployment ပေါ်လာကြောင်း အတည်ပြုပါ။

### -1- agent တစ်ခု ဖန်တီးပါ

သည် **Agent (Prompt) Builder** က သင့်ကိုယ်ပိုင် AI စွမ်းအားသုံး agent များကို ဖန်တီးပြီး စိတ်ကြိုက်ပြင်ဆင်နိုင်စေသည်။ ဤအပိုင်းတွင် agent အသစ်တစ်ခု ဖန်တီးပြီး စကားပြောမှုကို လုပ်ဆောင်မည့် မော်ဒယ်တစ်ခု သတ်မှတ်ပေးမည်။

1. ဖွင့်ပါ **Microsoft Foundry Toolkit** ကို **Activity Bar**.
1. ရှိ **Tools** အပိုင်းတွင် **Agent (Prompt) Builder**. ကို ရွေးချယ်ခြင်းဖြင့် **Agent (Prompt) Builder** ကို **Agent (Prompt) Builder** editor tab အသစ်တစ်ခုတွင် ဖွင့်ပေးသည်။
1. ကိုနှိပ်ပါ **+ New Agent** ခလုတ်ကိုနှိပ်ပါ။ Extension သည် **Command Palette**.
1. မှတစ်ဆင့် setup wizard ကို စတင်ပါလိမ့်မည်။ အမည် **Calculator Agent** ကို ရိုက်ထည့်ပြီး **Enter**.
1. ကိုနှိပ်ပါ။ **ရှိ (Agent) Prompt**, Builder **GPT-5.1** Foundry deployment ကို ရွေးပါ။

### -2- agent အတွက် system prompt တစ်ခု ဖန်တီးပါ

agent အတွက် အခြေခံပုံစံ ဖန်တီးပြီးပါက ၎င်း၏ ပင်ကိုယ်စရိုက်နှင့် ရည်ရွယ်ချက်ကို သတ်မှတ်ရမည့်အချိန်ဖြစ်သည်။ ဤအပိုင်းတွင် **Generate system prompt** လုပ်ဆောင်ချက်ကို အသုံးပြု၍ agent ၏ ရည်ရွယ်ထားသော အပြုအမူ—ဤနေရာတွင် calculator agent—ကို ဖော်ပြပြီး မော်ဒယ်အား system prompt ရေးသားခိုင်းမည်။

1. ရှိ **Prompts** အပိုင်းတွင် **Generate system prompt** ခလုတ်ကိုနှိပ်ပါ။ ဤခလုတ်သည် AI ကိုအသုံးပြုပြီး agent အတွက် system prompt ထုတ်ပေးသည့် prompt builder ကို ဖွင့်ပေးသည်။
1. ရှိ **Generate a prompt** ဝင်းဒိုးတွင် အောက်ပါတို့ကို ရိုက်ထည့်ပါ။ `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. ကိုနှိပ်ပါ **Generate** ခလုတ်ကိုနှိပ်ပါ။ system prompt ကို ထုတ်ပေးနေကြောင်း အတည်ပြုသည့် အသိပေးချက်သည် ညာဘက်အောက်ထောင့်တွင် ပေါ်လာမည်။ prompt ထုတ်ပေးပြီးသည်နှင့် prompt သည် **System prompt** အကွက်တွင်၊ **Agent (Prompt) Builder**.
1. ၏ **System prompt** ကို ပြန်လည်စစ်ဆေးပြီး လိုအပ်ပါက ပြင်ဆင်ပါ။

### -3- MCP server တစ်ခု ဖန်တီးပါ

agent ၏ အပြုအမူနှင့် တုံ့ပြန်မှုများကို လမ်းညွှန်ပေးမည့် system prompt ကို သတ်မှတ်ပြီးပြီဖြစ်သောကြောင့် ယခုအခါ agent ကို လက်တွေ့အသုံးဝင်သည့် စွမ်းရည်များ ပေးအပ်ရမည်။ ဤအပိုင်းတွင် ပေါင်းခြင်း၊ နုတ်ခြင်း၊ မြှောက်ခြင်းနှင့် စားခြင်းတို့ကို လုပ်ဆောင်နိုင်သည့် ကိရိယာများပါသော calculator MCP server တစ်ခု ဖန်တီးမည်။ ဤ server သည် သဘာဝဘာသာစကားဖြင့် ပေးသော prompt များကို တုံ့ပြန်ကာ agent အား အချိန်နှင့်တစ်ပြေးညီ သင်္ချာလုပ်ဆောင်ချက်များ လုပ်ဆောင်နိုင်စေမည်။

![Visual Studio Code အတွက် Microsoft Foundry Toolkit ရှိ Calculator Agent interface ၏ အောက်ပိုင်းအပိုင်းကို ပြသထားသော screenshot။](../../../../translated_images/my/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit တွင် MCP server များ ဖန်တီးရန် template များ ပါဝင်သည်။ ကျွန်ုပ်တို့သည်
calculator MCP server အတွက် Python template ကို အသုံးပြုမည်။

ဤ local လက်တွေ့လုပ်ဆောင်ချက်အတွက် server ကို loopback တွင်သာ ချိတ်ဆက်ထားပါ။ အရေးကြီးသော
ဒေတာများကို prompt များတွင် မထည့်ပါနှင့်၊ အထောက်အထားအချက်အလက်များကိုလည်း မမျှဝေပါနှင့်။ မော်ဒယ်ပံ့ပိုးသူသည် prompt များကို လက်ခံရရှိသည်။

*မှတ်ချက်*: လက်ရှိတွင် Toolkit သည် Python နှင့် TypeScript MCP template များကို ပံ့ပိုးထားသည်။

1. ရှိ **Tools** အပိုင်း၊ **Agent (Prompt) Builder**, တွင် **+ MCP Server** ခလုတ်ကိုနှိပ်ပါ။ Extension သည် **Command Palette**.
1. မှတစ်ဆင့် setup wizard ကို စတင်ပါလိမ့်မည်။ **+ Add Server**.
1. ကိုရွေးပါ။ **Create a New MCP Server**.
1. ကိုရွေးပါ။ **python-weather** ကို template အဖြစ် ရွေးပါ။
1. ကိုရွေးပါ **Default folder** MCP server template ကို သိမ်းရန်။
1. server အတွက် အောက်ပါအမည်ကို ရိုက်ထည့်ပါ။ **Calculator**
1. Visual Studio Code ဝင်းဒိုးအသစ်တစ်ခု ပွင့်လာမည်။ **Yes, I trust the authors**.
1. ကိုရွေးပါ။ Terminal ကို အသုံးပြုပြီး (**Terminal** > **New Terminal**)ကိုဖွင့်ကာ virtual environment တစ်ခု ဖန်တီးပါ။ `python -m venv .venv`
1. Terminal ကို အသုံးပြုပြီး virtual environment ကို အသက်သွင်းပါ။
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. ဖွင့်ပါ **pyproject.toml** ကိုဖွင့်ပြီး `mcp` ဤသင်ခန်းစာတွင် အသုံးပြုသည့် 2.x Python SDK ဗားရှင်းကို dependency တွင် သတ်မှတ်ထားကြောင်း သေချာပါစေ။ `"mcp[cli]>=2.3.0,<3"`.
1. Terminal ကို အသုံးပြုပြီး dependency များကို install လုပ်ပါ။ `pip install -e .[dev]`
1. ရှိ **Explorer** မြင်ကွင်း၊ **Activity Bar**, ရှိ **src** ဖိုလ်ဒါကို ချဲ့ပြီး **server.py** ကိုရွေး၍ ဖိုင်ကို editor တွင် ဖွင့်ပါ။
1. ရှိ code ကို **server.py** ဖိုင်ထဲရှိ code အား အောက်ပါ code ဖြင့် အစားထိုးပြီး သိမ်းပါ။

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. ဖွင့်ပါ **src/\_\_init\_\_.py**. mcp 2.x တွင်၊ `host` နှင့် `port` တို့ကို `server.run()` ပေါ်တွင် သတ်မှတ်ထားခြင်းအစား ၎င်းထံသို့ ပေးပို့သည် `server.settings`။ Template တွင် `server.settings.port = port` နှင့် `server.settings.host = "127.0.0.1"`ပါဝင်နေပါက ထိုနှစ်ကြောင်းကို ဖယ်ရှားပြီး `server.run(...)` ခေါ်ဆိုမှုကို အလားတူ branch အတွင်း ပြောင်းလဲ၍ server သည် Streamable HTTP transport (endpoint `/mcp`) ကို အသုံးပြုစေပါ။ ၎င်းသည် အစားထိုးသုံးတော့မည့် SSE transport ဖြစ်သည်။

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. ဖွင့်ပါ **.aitk/mcp.json**. server entry တွင် `"type": "sse"` ဖြင့် အဆုံးသတ်သော URL တစ်ခုကို အသုံးပြုထားပါက `/sse`ပြောင်းလဲပြီး Agent Builder သည် Streamable HTTP endpoint သို့ ချိတ်ဆက်စေပါ။ (template က ဖန်တီးပေးထားသော server အမည်နှင့် port ကို မပြောင်းပါနှင့်):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- calculator MCP server ဖြင့် agent ကို လုပ်ဆောင်ပါ

ယခုအခါ သင့် agent တွင် ကိရိယာများ ရှိပြီဖြစ်သောကြောင့် ၎င်းတို့ကို အသုံးပြုရမည့်အချိန်ဖြစ်သည်! ဤအပိုင်းတွင် calculator MCP server မှ သင့်လျော်သော ကိရိယာကို agent က အသုံးချခြင်း ရှိမရှိ စမ်းသပ်အတည်ပြုရန် agent ထံ prompt များ ပေးပို့မည်။

![Microsoft Foundry Toolkit တွင် Calculator Agent က MCP calculator ကိရိယာများကို ခေါ်ယူနေသည့် screenshot။](../../../../translated_images/my/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

calculator MCP server ကို သင့်စက်တွင်းတွင် လုပ်ဆောင်မည်ဖြစ်သည်။ **Agent
Builder** တွင် ၎င်းထံ ချိတ်ဆက်သည့် MCP client ပါဝင်သည်။

1. နှိပ်ပါ `F5` MCP server ကို debugging စတင်ရန်။ **Agent (Prompt) Builder** သည် editor tab အသစ်တစ်ခုတွင် ပွင့်လာမည်။ server ၏ အခြေအနေကို terminal တွင် ကြည့်နိုင်သည်။
1. ရှိ **User prompt** အကွက်၊ **Agent (Prompt) Builder**, တွင် အောက်ပါ prompt ကို ရိုက်ထည့်ပါ။ `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. ကိုနှိပ်ပါ **Run** ခလုတ်ကိုနှိပ်ပြီး agent ၏ တုံ့ပြန်မှုကို ထုတ်ပေးပါ။
1. agent ၏ ထွက်လာသောရလဒ်ကို ပြန်လည်စစ်ဆေးပါ။ မှန်ကန်သော သင်္ချာရလဒ်မှာ **$55**.
1. ဖြစ်သည်။ tool ခေါ်ယူမှုအသေးစိတ်ကို စစ်ဆေးပါ။ မော်ဒယ်သည် အခြားကိရိယာများကို ရွေးချယ်ခြင်း သို့မဟုတ် ကိရိယာမသုံးဘဲ ဖြေကြားခြင်းလည်း
   ဖြစ်နိုင်သည်။ ကိရိယာအသုံးပြုထားသော လုပ်ဆောင်မှုတစ်ခုတွင် အောက်ပါအဆင့်များ ပါဝင်နိုင်သည်။
    - agent သည် **multiply** နှင့် **subtract** ကိရိယာများကို ရွေးချယ်သည်။
    - သက်ဆိုင်ရာ `a` နှင့် `b` တန်ဖိုးများကို **multiply** ကိရိယာအတွက် သတ်မှတ်ပေးသည်။
    - သက်ဆိုင်ရာ `a` နှင့် `b` တန်ဖိုးများကို **subtract** ကိရိယာအတွက် သတ်မှတ်ပေးသည်။
    - ကိရိယာတစ်ခုစီမှ တုံ့ပြန်မှုကို သက်ဆိုင်ရာ **Tool Response**.
    - မော်ဒယ်၏ နောက်ဆုံးရလဒ်ကို နောက်ဆုံး **Model Response**.
1. agent ကို ထပ်မံစမ်းသပ်ရန် prompt များ ထပ်မံပေးပို့ပါ။ ရှိပြီးသား prompt ကို ပြင်ဆင်လိုပါက **User prompt** အကွက်ကိုနှိပ်ပြီး ရှိပြီးသား prompt ကို အစားထိုးရိုက်ထည့်နိုင်သည်။
1. agent ကို စမ်းသပ်ပြီးပါက **terminal** တွင် **CTRL/CMD+C** ကို ရိုက်ထည့်၍ server ကို ရပ်နိုင်သည်။

## ပြဿနာဖြေရှင်းခြင်း

dependency များ install လုပ်ရာတွင် မအောင်မြင်ပါက Python ဗားရှင်းနှင့် terminal
ထွက်လာသောရလဒ်ကို စစ်ဆေးပြီး virtual environment ကို အသက်သွင်းပြီးနောက် ထပ်မံကြိုးစားပါ။ agent
ချိတ်ဆက်၍ မရပါက ဖန်တီးထားသော port နှင့် server ၏ terminal ရလဒ်ကို စစ်ဆေးပါ။

## တာဝန်

သင့် **server.py** ဖိုင်တွင် (ဥပမာ၊ ကိန်းတစ်ခု၏ နှစ်ထပ်ကိန်းရင်းကို ပြန်ပေးရန်)နောက်ထပ် tool entry တစ်ခု ထည့်သွင်းကြည့်ပါ။ ထို့နောက် agent သည် သင်ထည့်သွင်းထားသော tool အသစ်ကို အသုံးချရန် လိုအပ်မည့် prompt များ (သို့မဟုတ် ရှိပြီးသား tool များကို အသုံးချမည့် prompt များ)ကို ထပ်မံပေးပို့ပါ။ အသစ်ထည့်ထားသော tool များကို ဖတ်ယူနိုင်ရန် server ကို ပြန်စတင်ရန် မမေ့ပါနှင့်။

## ဖြေရှင်းချက်

[ဖြေရှင်းချက်](./solution/README.md)

## အဓိကမှတ်သားစရာများ

ဤအခန်းမှ အဓိကမှတ်သားစရာများမှာ အောက်ပါအတိုင်းဖြစ်သည်။

- Microsoft Foundry Toolkit သည် MCP server များနှင့် ၎င်းတို့၏ ကိရိယာများကို အသုံးပြုနိုင်သည်။
- ပြောင်းလဲနေသော လိုအပ်ချက်များနှင့် ကိုက်ညီစေရန် MCP server များတွင် ကိရိယာအသစ်များ ထည့်သွင်းပြီး agent ၏ စွမ်းဆောင်ရည်များကို တိုးချဲ့နိုင်သည်။
- Microsoft Foundry Toolkit တွင် စိတ်ကြိုက်ကိရိယာများ ဖန်တီးရန် MCP server template များ ပါဝင်သည်။

## သင်နားလည်မှုကို စစ်ဆေးပါ

လုပ်ဆောင်နေသော server တစ်ခုတွင် tool တစ်ခု ထည့်ပြီးနောက် ဘာလုပ်သင့်သနည်း။
server ကို ပြန်စတင်ပြီး host က tool အသစ်ကို ရှာဖွေတွေ့ရှိကာ ခေါ်ယူအသုံးပြုကြောင်း စစ်ဆေးပါ။

## ထပ်ဆောင်းရင်းမြစ်များ

- [Microsoft Foundry Toolkit စာရွက်စာတမ်းများ](https://aka.ms/AIToolkit/doc)

## နောက်တစ်ဆင့်

ပြန်သွားပါ [သင်ယူမှုလမ်းကြောင်းသို့](../README.md#your-learning-path) ဆက်လက်လုပ်ဆောင်ရန်
အဓိကသင်ခန်းစာများနှင့် လုံခြုံရေးအဆင့်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
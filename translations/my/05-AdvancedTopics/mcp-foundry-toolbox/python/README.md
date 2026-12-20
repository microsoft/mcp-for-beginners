# Python နမူနာ: Foundry Toolbox ပါဝင်သော hosted agent

**ရွေးချယ်နိုင်သည် – cloud လိုအပ်သည်.** ဤနမူနာသည်
[သင်ခန်းစာ 5.18](../README.md)တွင် ပါဝင်ပြီး၊ အခမဲ့အစပြုသူလမ်းကြောင်းတွင် မပါဝင်ပါ။

> [!WARNING]
> **Azure လိုအပ်သည် (အခပေးရင်းမြစ်များ).** Azure subscription တစ်ခု၊
> toolbox ပါသော Microsoft Foundry project တစ်ခုနှင့် အသုံးချထားသော model တစ်ခု လိုအပ်သည်။ ဤ
> ရင်းမြစ်များ ရှိနေသရွေ့ ကုန်ကျစရိတ်ကျနိုင်သည်။ ပြီးဆုံးသည့်အခါ
> [ရှင်းလင်းပါ](#clean-up) ။

<!-- Separate callouts. -->

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hosted endpoint အကြောင်း သတိပြုရန်:** ဤသတ်မှတ်ချက်သည် သင်တန်း၏ local code
နှင့် tooling အတွက်သာဖြစ်ပြီး hosted Foundry Toolbox endpoint အတွက် မဟုတ်ပါ။ ဤနမူနာက
ထို endpoint အသုံးပြုသည့် MCP revision ကို အတည်ပြုပေးခြင်း မရှိပါ။ မည်သည့်အရာကိုမျှ အားမကိုးမီ
[သင်ခန်းစာ 5.18](../README.md) မည်သည့် `2026-07-28` အပြုအမူကိုမဆို၊ ထို့အပြင်
တွင် တိုးတက်မှုကို မှတ်သားပါ [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ဤနေရာတွင် ပါဝင်သည်များ

| ဖိုင် | ရည်ရွယ်ချက် |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | တွင် လုပ်ဆောင်သော hosted agent `http://localhost:8088`. ၎င်း၏ tools များကို ဤ `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | agent ထံ မေးခွန်းပို့ပြီး ခွင့်ပြုချက်လိုအပ်သော tool မည်သည့်တစ်ခုမဆို မလုပ်ဆောင်မီ သင့်ကို မေးမြန်းသည်။ |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | ခွင့်ပြုချက်စစ်ဆေးမှု- standard library သာ အသုံးပြုထားသဖြင့် စမ်းသပ်ရန် လွယ်ကူသည်။ |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | ခွင့်ပြုချက်စစ်ဆေးမှုကို offline စမ်းသပ်ခြင်း။ Azure မလိုအပ်ပါ။ |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | သင့်ဆက်တင်များအတွက် နမူနာပုံစံ။ ၎င်းကို `.env`သို့ ကူးယူပါ။ ဘယ်တော့မှ commit မလုပ်ပါနှင့် `.env`. |

## လိုအပ်ချက်များ

- Python 3.13 နှင့်အထက်။
- Azure subscription တစ်ခု၊ Foundry project တစ်ခု၊ အသုံးချထားသော chat model တစ်ခုနှင့်
  toolbox တစ်ခု။ ခွင့်ပြုချက်သရုပ်ပြမှုအတွက် toolbox tool တစ်ခုကို
  `require_approval=always`အဖြစ် သတ်မှတ်ပါ။ ကြည့်ရန်
  [toolbox endpoint ကို ရယူရန်](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- သင့်ထံတွင် [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ဖြင့် ဝင်ရောက်ထားပြီး `az login`project ကို အသုံးပြုခွင့်ရှိရမည်။

## စတင်ပြင်ဆင်ခြင်း

ဤ `python` ဖိုင်တွဲမှ အောက်ပါ command များကို လုပ်ဆောင်ပါ-

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ပြင်ဆင်ပါ `.env` နှင့် အောက်ပါတို့ကို သတ်မှတ်ပါ-

- `FOUNDRY_PROJECT_ENDPOINT`- သင့် project endpoint၊
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`- သင့် model deployment အမည်။
- `TOOLBOX_NAME`- သင့် toolbox အမည်။ agent သည် toolbox ၏ မူလ
  ဗားရှင်းကို အသုံးပြုသည်။
- ရွေးချယ်နိုင်သည် `TOOLBOX_ENDPOINT`- ဗားရှင်းသတ်မှတ်ထားသော endpoint
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) တစ်ခုကို သတ်မှတ်ရန်
  ဗားရှင်း။ ၎င်းသည် `TOOLBOX_NAME`.

## offline စမ်းသပ်မှုများကို လုပ်ဆောင်ပါ

ဤစမ်းသပ်မှုများသည် Azure မပါဘဲ ခွင့်ပြုချက်ဆိုင်ရာ စည်းမျဉ်းများကို စစ်ဆေးသည်-

```bash
python -m pytest -q
```

## agent နှင့် caller ကို လုပ်ဆောင်ပါ

1. terminal တစ်ခုတွင် hosted agent ကို စတင်ပါ-

   ```bash
   python main.py
   ```

2. ဒုတိယ terminal တစ်ခုတွင် (တူညီသော virtual environment ကို အသက်ဝင်စေထားပြီး)သင့်ခွင့်ပြုချက် tool လိုအပ်သော
   မေးခွန်းတစ်ခု မေးပါ-

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. agent က ခွင့်ပြုချက်လိုအပ်သော tool တစ်ခုကို အသုံးပြုလိုသည့်အခါ caller သည် tool
   အမည်နှင့် arguments များကို ပြပြီး `Approve this MCP tool call? (y/N):`ကို မေးမြန်းသည်။ `n`
   (ဟု ရိုက်ပါ) သို့မဟုတ် Enter နှိပ်ပြီး tool မလုပ်ဆောင်ကြောင်း အတည်ပြုပါ။ caller ကို
   ထပ်မံလုပ်ဆောင်ပြီး `y` ဟု ရိုက်ပါက tool ကို လုပ်ဆောင်ခွင့်ပြုမည်။

caller ထဲသို့ input ကို pipe လုပ်ပို့ပါက သို့မဟုတ် terminal မရှိဘဲ လုပ်ဆောင်ပါက၊ ၎င်းသည်
မေးမြန်းခြင်းမရှိဘဲ ခွင့်ပြုချက်တောင်းဆိုမှုတိုင်းကို ငြင်းပယ်သည်။ caller သည် `"store": false`,
ကို ဘယ်တော့မှ မပို့ပါ၊ အကြောင်းမှာ host သည် သင့်အဖြေကို ၎င်း၏တောင်းဆိုမှုနှင့် ကိုက်ညီစေရန် သိမ်းဆည်းထားသော state လိုအပ်သောကြောင့်ဖြစ်သည်။ ကြည့်ရန်
[ခွင့်ပြုချက်သည် သင့် code ၏တာဝန်ဖြစ်သည်](../README.md#approval-is-your-codes-job).

## ရှင်းလင်းခြင်း

1. Ctrl+C ဖြင့် agent ကို ရပ်ပါ၊ `.env`ကို ဖျက်ပါ၊ ထို့နောက်
   မလိုအပ်တော့ပါက deactivate လုပ်ပြီး ဖျက်ပါ `.venv` ။
2. toolbox နှင့် သင်ဖန်တီးထားသော အခြားရင်းမြစ်များကို ဖျက်ပါ။
   [ပြီးဆုံးသည့်အခါ ရှင်းလင်းပါ](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Python calculator MCP နမူနာ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython ကို အသုံးပြုပါ **3.13.17** နှင့် **mcp==2.3.0**.

ဤရွေးချယ်နိုင်သော နမူနာသည် [သင်၏ ပထမဆုံး server](../../01-first-server/README.md).
နှင့်အတူ လုပ်ဆောင်ပြီး ဒေသတွင်း stdio ချိတ်ဆက်မှုမှတစ်ဆင့် ဂဏန်းသင်္ချာကိရိယာ လေးခုကို ပံ့ပိုးပေးသည်။ ၎င်းသည်
AI ဝန်ဆောင်မှု သို့မဟုတ် API key မလိုအပ်ပါ။

## သင်လေ့လာရမည့်အရာများ

ဒေသတွင်း calculator ကို လုပ်ဆောင်ပြီး မမှန်ကန်သော division ကို မည်သို့ သတင်းပို့သည်ကို သိရှိပါ။

## လိုအပ်ချက်များ

အထက်ပါ ပထမဆုံး server သင်ခန်းစာကို ပြန်လည်လေ့လာပြီး MCP
Python SDK နှင့်အတူ CPython 3.13.17 ကို အသုံးပြုပါ။

## ပြင်ဆင်သတ်မှတ်ခြင်းနှင့် လုပ်ဆောင်ခြင်း

ဤ directory မှ—

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

macOS သို့မဟုတ် Linux တွင်၊ အောက်ပါ command ဖြင့် activate လုပ်ပါ `source .venv/bin/activate`.
server သည် stdin ပေါ်တွင် JSON-RPC ကို စောင့်နေပါမည်။ ခေတ်မီ MCP host ကို
ဤပတ်ဝန်းကျင်၏ Python executable နှင့် script ၏ absolute path ကို အသုံးပြုရန် ပြင်ဆင်သတ်မှတ်ပါ။
ဝဘ်စာမျက်နှာတစ်ခု ပြသမည့်အစား client ကို စောင့်နေခြင်းသည် ပုံမှန်ဖြစ်သည်။
ရပ်တန့်ရန် Ctrl+C ကို နှိပ်ပါ။

## သင်လေ့လာပြီး အတည်ပြုရမည့်အရာများ

SDK သည် `add`, `subtract`, `multiply`နှင့် `divide`.
တို့အတွက် schema များကို ဖန်တီးပေးသည်။ Schema တစ်ခုစီသည် ကိရိယာက မျှော်လင့်ထားသော input များကို ဖော်ပြသည်။ Stdio ဆိုသည်မှာ client နှင့်
server တို့သည် standard input နှင့် output မှတစ်ဆင့် ဆက်သွယ်ခြင်းဖြစ်သည်။
သုညဖြင့်စားလျှင် `isError: true`ကို ဖြစ်ပေါ်စေသည်။ ၎င်းသည် အောင်မြင်မှုအဖြစ် ထင်ရသော string မဟုတ်ပါ။
ဤနမူနာသည် ဗားရှင်းများ ထည့်သွင်းခြင်း သို့မဟုတ် error တုံ့ပြန်ချက်များကို ပြန်လည်ပြင်ဆင်ခြင်းပြုသည့် ကိုယ်ပိုင် stream
wrapper များအစား SDK ၏ မူရင်း discovery နှင့် metadata ကို အသုံးပြုသည်။

repository ၏ root မှ—

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

wire စမ်းသပ်မှုအကျုံးဝင်မှုနှင့် [မျှဝေသုံးစွဲသော စမ်းသပ်မှုဇယား](../../tests/python/README.md) အတွက်
ကန့်သတ်ချက်များကို ကြည့်ပါ။ `test_calculator.py` ထို့အပြင် pytest ဖြင့် သီးခြားလုပ်ဆောင်နိုင်သည်။

## ပြဿနာဖြေရှင်းခြင်း

Python က `mcp`ကို import မလုပ်နိုင်ပါက၊ virtual environment ကို activate လုပ်ပြီး
`requirements.txt` ကို ဤနမူနာ directory မှ install လုပ်ပါ။ `pytest` မရှိပါက
အထက်တွင် ဖော်ပြထားသော စမ်းသပ်မှုလိုအပ်ချက်များကို install လုပ်ပါ။ Host သည် server ကို HTTP port သို့ ချိတ်ဆက်မည့်အစား stdio
subprocess အဖြစ် စတင်သင့်သည်။

အရင်းအမြစ်ပုံစံ— [တရားဝင် SDK ကိရိယာများ](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## သင်နားလည်မှုကို စစ်ဆေးပါ

စားကိန်းသည် သုညဖြစ်လျှင် ဘာဖြစ်မည်နည်း။ ကိရိယာသည် error result တစ်ခုကို ပြန်ပေးသည်။

## အနှစ်ချုပ်

ဒေသတွင်း server သည် ဂဏန်းသင်္ချာကိရိယာ လေးခုကို ပံ့ပိုးပေးပြီး သုညဖြင့်စားခြင်းကို ပယ်ချသည်။

## နောက်တစ်ဆင့်

ဆက်လက်လေ့လာရန် [သင်၏ ပထမဆုံး client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
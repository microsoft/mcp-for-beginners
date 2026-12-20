# ဘရောက်ဆာ agent နမူနာ

CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, နှင့် ရွေးချယ်နိုင်သော debugpy ကို အသုံးပြုပါ။ **1.8.22**.
ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
ပင်မတွင် မသတ်မှတ်ထားသော ပြင်ပ
MCP server ကို စတင်မည့်အစား Playwright ကို တိုက်ရိုက် ထုပ်ပိုးအသုံးပြုထားသည်။

ဤသည် [Lab 2](../README.md)၏ အတူတွဲဖက်အသုံးပြုနိုင်သော လက်တွေ့နမူနာဖြစ်သည်။ ၎င်းသည် MCP
ပါဝင်ပြီးသား စာမျက်နှာတစ်ခုအတွက် server နှင့် ၎င်း၏ ဖတ်ရှုရန်သာဖြစ်သော tool တစ်ခုတည်းကို ခေါ်သုံးသည့် client ကို စတင်ပေးသည်။
အောက်ပါ command များကို မလုပ်ဆောင်မီ Python 3.13.17 ကို ထည့်သွင်းပါ။

## ထည့်သွင်းပြီး လုပ်ဆောင်ရန်

PowerShell တွင် ဤ directory မှ စတင်ပါ။

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

အထောက်အထားစိစစ်မှု မလိုအပ်သော ပုံမှန်ဆက်တင်သည် stdio ကို အသုံးပြုသည်။ ၎င်းသည် server ကို အတိအလင်း ရှာဖွေတွေ့ရှိပြီး
ပရိုတိုကော `2026-07-28`ကို ဖော်ပြကာ ခေါင်းစဉ်
`MCP browser lesson` နှင့် ခေါင်းစဉ်ခွဲ သုံးခုပါဝင်သော စာမျက်နှာအကျဉ်းချုပ်ကို ပြန်ပေးသည်။ Chromium သည် သွားရောက်ဖွင့်သော်လည်း Playwright က ထိုတောင်းဆိုမှုကို
`https://lesson.invalid/`မှ ဖြည့်ဆည်းပေးပြီး
`lesson.html`အခြား network တောင်းဆိုမှုအားလုံးကို ပယ်ဖျက်သည်။

uv အတွက် `UV_PROJECT_ENVIRONMENT` တိုတောင်းပြီး သီးသန့်ထားသော လမ်းကြောင်းအဖြစ် သတ်မှတ်ပြီး
`$env:TEMP\mcp10-browser-uv` sync မလုပ်မီ ပြင်ဆင်ပါ။ ဤ command များကို လုပ်ဆောင်ပါ။

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

ထည့်သွင်းသတ်မှတ်မှုနှင့် platform ဆိုင်ရာ မှတ်ချက်များကို
[module တွင် ကြည့်ပါ](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP ကို အသုံးပြုရန်

Terminal တစ်ခုတွင် ဤနမူနာ directory သို့ ပြန်သွားပြီး `$python` သင်ဖန်တီးထားသော
environment အတွက် interpreter အဖြစ် သတ်မှတ်ပါ။ pip အတွက်-

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv အတွက် project environment ကို `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

အသုံးပြုခဲ့သည့် တူညီသော လမ်းကြောင်းအဖြစ် သတ်မှတ်ပါ။

```powershell
& $python .\browser_server.py http
```

ဒုတိယ terminal တစ်ခုတွင် ဤနမူနာ directory သို့ ပြန်သွားပြီး `$python` သင်ဖန်တီးထားသော
environment အတွက် interpreter အဖြစ် သတ်မှတ်ပါ။ pip အတွက်-

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv အတွက် project environment ကို `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

အသုံးပြုခဲ့သည့် တူညီသော လမ်းကြောင်းအဖြစ် သတ်မှတ်ပါ။

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` ထို့နောက် မည်သည့် environment ကိုမဆို အသုံးပြုပြီး client ကို စတင်ပါ။/သည် listener နှင့် Host
Origin ခွင့်ပြုစာရင်းတို့ကို တစ်ပြိုင်နက် ပြောင်းလဲပေးသည်။
client URL ကိုလည်း ပြင်ဆင်ပါ။ Server သည် loopback သို့သာ bind လုပ်ထားသည်။ ဤအထောက်အထားစိစစ်မှုမရှိသော သင်ကြားရေး server ကို အများပြည်သူသို့ မဖွင့်ပါနှင့်။ ပြီးဆုံးသည့်အခါ Ctrl+C ဖြင့် ရပ်ပါ။

## ရွေးချယ်နိုင်သော Microsoft Foundry inference

tool အသုံးပြုနိုင်သော ရှိပြီးသား deployment တစ်ခုကို အသုံးပြုပါ။ Endpoint သည် HTTPS
resource အခြေခံ URL ဖြစ်ရမည်၊ project URL သို့မဟုတ် အဆုံးတွင် `/openai/v1/`.
ပါပြီးသား URL မဖြစ်ရပါ။ အထောက်အထားများကို source
ထဲတွင် မထည့်ဘဲ terminal သို့မဟုတ် အတည်ပြုထားသော secret manager တွင် သတ်မှတ်ပါ။ ဥပမာ-

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

ဤနည်းဖြင့် အခကြေးငွေပေးရသော inference ကို ဖွင့်ပေးသည်။ Client သည်
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
ကို deployment အမည်၊ asynchronous ခေါ်ဆိုမှုများ၊ inference ကို အလိုအလျောက် ပြန်လည်ကြိုးစားမှုမရှိခြင်း၊ နှင့် ကန့်သတ်ထားသော tool loop တို့ဖြင့် ခေါ်သုံးသည်။
၎င်းသည် MCP Sampling သို့မဟုတ် အသုံးမပြုတော့သော GitHub Models
endpoint ကို အသုံးမပြုပါ။ အထောက်အထားများ ပျောက်နေခြင်း သို့မဟုတ် deployment မရရှိခြင်းကို hardcoded model ဖြင့် အစားထိုးမည့်အစား provider အမှားများကို ဖော်ပြပါ။
အစားထိုးမည့်အစား provider အမှားများကို ဖော်ပြပါ။

## စစ်ဆေးခြင်း၊ အမှားရှာခြင်းနှင့် စမ်းသပ်ခြင်း

အသုံးပြုရန် [မျှဝေထားသော Inspector ညွှန်ကြားချက်များ](../../inspector/README.md) ကို
`browser_server.py stdio` သို့မဟုတ် HTTP endpoint ဖြင့် အသုံးပြုပါ။ `inspect_lesson_page`
ကို `{}`ဖြင့် ခေါ်ပါ။ Chromium မရှိပါက tool error ဖြစ်ပေါ်မည်။ system browser နှင့် ကိုက်ညီသည်ဟု ယူဆမည့်အစား browser-install
command ကို လုပ်ဆောင်ပါ။

Python breakpoint များအတွက် VS Code တွင် ဤ virtual environment ကို ရွေးချယ်ပြီး
Python Debugger မှတစ်ဆင့် script ကို စတင်ပါ၊ သို့မဟုတ် အောက်ပါအတိုင်း လုပ်ဆောင်ပါ။

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

debugger ကို port 5678 သို့ ချိတ်ပြီး client ကို သီးခြားချိတ်ဆက်ပါ။
ကြိုတင်ပြင်ဆင်ထားသော Toolkit debug profile မပါဝင်ပါ။

စမ်းသပ်မှုအားလုံးအတွက် [module-root validation environment](../../README.md#install-and-test-the-complete-module),
ကို ဖန်တီးပြီးနောက် module directory မှ အောက်ပါအတိုင်း လုပ်ဆောင်ပါ။

```powershell
& $python -m pytest -q tests
```

ဤစမ်းသပ်မှုတွင် တကယ့် browser လုပ်ဆောင်မှု၊ ခေတ်မီ stdio/HTTP ရှာဖွေတွေ့ရှိမှုနှင့် wire
metadata၊ အမျိုးအစားသတ်မှတ်ထားသော provider tool message များနှင့် မမှန်ကန်သော provider ခေါ်ဆိုမှုများ ပါဝင်သည်။ တိုက်ရိုက်
Foundry inference နှင့် မြင်ကွင်းဆိုင်ရာ host များကို သီးခြား အပြန်အလှန်စမ်းသပ်ရန် လိုအပ်သည်။

## ပြဿနာဖြေရှင်းခြင်း

- browser tool က Chromium မရှိကြောင်း ပြပါက
  `& $python -m playwright install chromium` တူညီသော environment တွင် လုပ်ဆောင်ပါ။
- HTTP ချိတ်ဆက်မှု မအောင်မြင်ပါက server ကို ဦးစွာ စတင်ပါ၊ URL နှင့် port ကို စစ်ဆေးပါ၊
  ထို port ကို အသုံးပြုနေသည့် အခြား server များကို ရပ်ပါ။
- အကယ်၍ `server/discover` အချိန်ကုန်ဆုံးပါက ရွေးချယ်ထားသော Python version နှင့်
  environment ကို စစ်ဆေးပြီး server အမှားများကို ရှာဖွေပါ။ အချိန်ကုန်ဆုံးခြင်းသည် ရှာဖွေတွေ့ရှိမှု မပြီးဆုံးကြောင်း ဆိုလိုသည်။
  ၎င်းကို အောင်မြင်စွာ လုပ်ဆောင်ပြီးပြီဟု မယူဆပါနှင့်၊ အဟောင်း
  ပရိုတိုကောကိုလည်း တိတ်တဆိတ် အသုံးမပြုပါနှင့်။ stdio ကို ဆက်လက်အသုံးမပြုနိုင်ပါက ဒေသတွင်း
  [Streamable HTTP အဆင့်များ](#use-streamable-http) ကို အစားထိုးအသုံးပြုပါ။
- အကယ်၍ `--model` ပတ်ဝန်းကျင် variable များ ပျောက်နေကြောင်း ဖော်ပြပါက အထက်တွင် ဖော်ပြထားသော
  `AZURE_OPENAI_...` တန်ဖိုးသုံးခုကို သတ်မှတ်ပါ။ deployment အသုံးပြုခွင့်နှင့်
  အထောက်အထားများကို source ဖိုင်များထဲသို့ မထည့်ဘဲ provider အမှားအသေးစိတ်ကို စစ်ဆေးပါ။

ပြန်သွားရန် [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
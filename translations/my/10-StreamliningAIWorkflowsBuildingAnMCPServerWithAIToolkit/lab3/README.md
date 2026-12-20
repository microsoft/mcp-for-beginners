# Lab 3: ရာသီဥတု server တည်ဆောက်ပြီး debug လုပ်ရန်

MCP SDK ဖြင့် အမျိုးအစားသတ်မှတ်ထားသော ရာသီဥတု tool၊ resource နှင့် prompt ကို ထုတ်ပြန်ပါ **2.3.0**,
ထို့နောက် stdio နှင့် Streamable HTTP မှတစ်ဆင့် ၎င်းတို့၏ လုပ်ဆောင်ပုံကို စစ်ဆေးပါ။
ဤသင်ခန်းစာသည် ရည်ရွယ်ထားသည့် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**အဆင့်:** အလယ်အလတ်။ **အချိန်:** setup နှင့် download များမပါဝင်ဘဲ ၄၅–၉၀ မိနစ်၊
နှင့် cloud provisioning။

## သင်ယူမှုရည်မှန်းချက်များ

- ထည့်သွင်းမှု ကန့်သတ်ချက်များနှင့် ဖွဲ့စည်းပုံပါသော tool ရလဒ်များကို သတ်မှတ်ပါ။
- tool လုပ်ဆောင်မှုအမှားများနှင့် JSON-RPC protocol အမှားများကို ခွဲခြားပါ။
- tool တစ်ခုနှင့်အတူ resource နှင့် prompt တစ်ခုကိုလည်း ဖော်ပြပါ။
- ယခင်က အသုံးပြုခဲ့သော handshake မလိုဘဲ လက်ရှိ protocol သုံး server ကို debug လုပ်ပါ။
- Toolkit ဖိုင်များ အလိုအလျောက်ထုတ်ပေးထားသည်ဟု မယူဆဘဲ ကိုက်ညီသော desktop host တစ်ခုသို့ ချိတ်ဆက်ပါ။

## လိုအပ်ချက်များ

ပြီးမြောက်အောင် လုပ်ဆောင်ပါ [Lab 2](../lab2/README.md). CPython ကို အသုံးပြုပါ **3.13.17**, ရွေးချယ်နိုင်သော
debugpy **1.8.22**, နှင့် ရွေးချယ်နိုင်သော Inspector ကို **2.18.0** Node.js ဖြင့် **26.14.0 LTS**.
တပ်ဆင်ခြင်းနှင့်/run လုပ်ရန် command အားလုံးကို [ရာသီဥတု sample README](code/weather_mcp/README.md).

## server ကို လေ့လာပါ

MCP **tool** လုပ်ဆောင်ချက်တစ်ခုကို လုပ်ဆောင်ပြီး၊ **resource** က ဖော်ပြပေးသော
URI တစ်ခုဖြင့် သတ်မှတ်ထားသည့် ဒေတာကို ပေးဆောင်ပြီး၊ **prompt** သည် ပြန်လည်အသုံးပြုနိုင်သော message template ဖြစ်သည်။ Schema တစ်ခုက ဖော်ပြပေးသည်
tool တစ်ခုကို မခေါ်မီ client က စစ်ဆေးနိုင်သည့် အကွက်များနှင့် ကန့်သတ်ချက်များကို။

ဖွင့်ပါ [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` သည် SDK 2.x ရှိ အဆင့်မြင့် server class ဖြစ်ပြီး၊ 1.x ၏
`FastMCP` အမည်ကို အစားထိုးထားသည်။ `get_weather` function သည် ကန့်သတ်ချက်အတွင်းရှိပြီး ဗလာမဟုတ်သော
location ကို လက်ခံကာ Pydantic `Weather` model တစ်ခုကို ပြန်ပေးသည်။ SDK သည် input
နှင့် output schema နှစ်မျိုးလုံးကို အလိုအလျောက်ထုတ်ပေးပြီး `structuredContent`.

tool သည် ကျပန်းခန့်မှန်းချက်အစား သင်ကြားရေးအတွက် တိကျသေချာသော ဒေတာကို ပြန်ပေးသည်။
၎င်း၏ `source` field တွင် ရလဒ်သည် လက်ရှိရာသီဥတုအချက်အလက် မဟုတ်ကြောင်း ဖော်ပြထားသည်။ ဗလာဖြစ်သော သို့မဟုတ် space များသာပါသော
location များသည် အမှားဖြစ်စေသည်။ အမှားတစ်ခုကို အောင်မြင်သော string တစ်ခုအဖြစ် ပြန်ပေးမည်မဟုတ်ပါ။

ဤ `weather://guide` resource တွင် ဤကန့်သတ်ချက်ကို ရှင်းပြထားသည်။ `weather_report`
prompt က ၎င်းကို ဖော်ပြရန် model ကို တောင်းဆိုသည်။ capability အမျိုးအစား သုံးမျိုးလုံးကို စာရင်းပြုစုပြီး ခေါ်သုံးပါ
Inspector ဖြင့်။ prompt template တစ်ခုကို tool အလိုအလျောက်လုပ်ဆောင်ရန် ညွှန်ကြားချက်တစ်ခုနှင့်
မရောထွေးပါနှင့်။

## လုပ်ဆောင်ပြီး ချိတ်ဆက်ပါ

လိုက်နာပါ [sample တပ်ဆင်မှုအဆင့်များကို](code/weather_mcp/README.md#install-and-run).
Entry point သည် အောက်ပါတို့ကို ပံ့ပိုးပေးသည် `stdio`, `http`နှင့် `streamable-http` alias ကို။
HTTP သည် ဤနေရာတွင် နားထောင်လက်ခံသည် `http://127.0.0.1:3001/mcp`ဖြစ်ပြီး၊ Host/နှင့် Origin ကို အတိအလင်း စစ်ဆေးခြင်း၊
JSON တုံ့ပြန်ချက်များနှင့် stateless request များကို အသုံးပြုသည်။

လက်ရှိ protocol ကို အသုံးပြုသည့် Toolkit Agent Builder တွင် ဤ endpoint ကို custom
Streamable HTTP MCP server အဖြစ် ထည့်ပြီး ရရှိနိုင်သော model deployment တစ်ခုကို ရွေးပါ။ အောက်ပါအတိုင်း မေးပါ-
`What does the Seattle weather fixture say, and is it a live forecast?`
အဖြေတွင် ဒေတာကို ဖန်တီးထားခြင်းဖြစ်ကြောင်း ဖော်ပြထားမှု ရှိမရှိ စစ်ဆေးပါ။

ခွင့်ပြုထားသော deployment တစ်ခု မရှိပါက Agent Builder ကို ကျော်ပြီး
အောက်ပါ Inspector သို့မဟုတ် အလိုအလျောက်စမ်းသပ်မှုများကို အသုံးပြုပါ။ ဤ sample တွင် အလိုအလျောက် Agent Builder စတင်အသုံးပြုရန်
launch profile မပါဝင်ပါ။

## Debug လုပ်ပြီး အတည်ပြုပါ

အသုံးပြုပါ [Inspector အတွက် source တပ်ဆင်မှုနှင့် CLI command များ](../inspector/README.md).
server ကို ရှာဖွေပြီး tool များကို စာရင်းပြုစုပါ၊/resource များနှင့်/prompt များကို ခေါ်သုံးပါ၊ `get_weather`ဖတ်ပါ၊
`weather://guide`နှင့် ရယူပါ `weather_report` location argument တစ်ခုဖြင့်။
ဖွဲ့စည်းပုံပါသော tool အကြောင်းအရာနှင့် ရရှိနိုင်သော cache အရိပ်အမြွက်များကို စစ်ဆေးပါ။ Inspector ၏
CLI သည် wire envelope ၏ `resultType: "complete"`.
Seattle အတွက် အောက်ပါတို့ကို မျှော်လင့်ပါ `temperature_c` 21, `condition` `Sunny`နှင့် `source`
ရလဒ်သည် သင်ကြားရေးအတွက် အသုံးပြုသော နမူနာဒေတာဖြစ်ကြောင်း ဖော်ပြပေးသည့်အရာ။ တူညီသောတန်ဖိုးများသည် မည်သည့်မြို့အတွက်မျှ
ရာသီဥတုခန့်မှန်းချက် မဟုတ်ပါ။

ဤ [sample ၏ debug လုပ်နည်းညွှန်ကြားချက်များအတိုင်း](code/weather_mcp/README.md#debug-and-test)
debugpy ကို loopback တွင်သာ စတင်ပါ။ အောက်ပါနေရာတွင် breakpoint တစ်ခု သတ်မှတ်ပြီး `get_weather`ချိတ်ဆက်ပါ
VS Code ကို အသုံးပြုကာ client မှ ခေါ်သုံးပါ။ debugger process တစ်ခု စတင်လာခြင်းသည်
visual host တစ်ခု ချိတ်ဆက်ခဲ့ကြောင်း သက်သေမဟုတ်ပါ။

module root ရှိ validation environment မှ အောက်ပါ command ကို run ပါ-

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

ဤအရာများသည် Python function ကိုသာ ခေါ်ခြင်းမဟုတ်ဘဲ SDK ၏ တကယ့် route များဖြစ်သည်။ စမ်းသပ်မှုများတွင် အောက်ပါတို့ကို စစ်ဆေးသည်
လက်ရှိ metadata နှင့် routing header များ၊ resource များ၊/prompt များ၊ မမှန်ကန်သော input များ၊
မရှိသော resource အတွက် အမှား `-32602`နှင့် initialization သို့မဟုတ်
session ID မပါဘဲ သီးခြား HTTP request များ။

## စစ်ဆေးပြီး ပြဿနာဖြေရှင်းပါ

tool နှင့် resource နှစ်မျိုးလုံးကို ဘာကြောင့် ဖော်ပြရသနည်း။ tool သည် ဖွဲ့စည်းပုံပါသော
location တစ်ခုအတွက် ရလဒ်ကို ပြန်ပေးပြီး၊ resource က ၎င်းကို မည်သို့အဓိပ္ပာယ်ဖွင့်ရမည်ကို ရှင်းပြသည်။
prompt သည် template တစ်ခုဖြစ်ပြီး ၎င်းကိုယ်တိုင် tool ကို ခေါ်သုံးခြင်းမရှိပါ။ ဗလာဖြစ်သော location သည်
ရာသီဥတုခန့်မှန်းချက်မဟုတ်ဘဲ အမှားဖြစ်သည်။

HTTP port ကို အခြားသူက အသုံးပြုနေခြင်း သို့မဟုတ် Inspector ချိတ်ဆက်မရခြင်းဖြစ်ပါက အခြား listener ကို ရပ်ပြီး
URL နှင့် transport ကို စစ်ဆေးပါ
[sample ၏ ပြဿနာဖြေရှင်းနည်းများတွင်။](code/weather_mcp/README.md#troubleshooting).

သင်သည် capability အမျိုးအစား သုံးမျိုးလုံးနှင့် ၎င်းတို့၏ ကန့်သတ်ချက်များကို လေ့လာခဲ့ပြီးဖြစ်သည်။ ပြန်သွားရန်
[ယခင်သင်ခန်းစာဖြစ်သော Lab 2 သို့](../lab2/README.md)သို့မဟုတ် ဆက်သွားရန်
[Lab 4: ဖွံ့ဖြိုးရေးလုပ်ငန်းစဉ်ကို အလိုအလျောက်လုပ်ဆောင်ခြင်း](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
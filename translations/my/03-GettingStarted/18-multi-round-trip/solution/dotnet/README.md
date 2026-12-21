# .NET ဖြင့် အကြိမ်များစွာ အသွားအပြန်ပြုလုပ်သော input

ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

လေ့လာပါ `InputRequiredException`, အချိန်ကန့်သတ်ထားသော ကာကွယ်ထားသည့် state နှင့် SDK
အသုံးပြုသူ၏ အမှန်တကယ်ဆုံးဖြတ်ချက်ကို မေးမြန်းသည့် elicitation handler။
[အထောက်အထားဆိုင်ရာနှင့် ပြန်လည်လုပ်ဆောင်မှုဆိုင်ရာ နယ်နိမိတ်များ](../../README.md#protect-continuation-state).

## ကြိုတင်လိုအပ်ချက်များနှင့် စတင်တပ်ဆင်ခြင်း

ပုံမှန် standard-library test runner အတွက် .NET SDK 10.0.404 နှင့် Python 3.13.17 ကို အသုံးပြုပါ။
ဤလမ်းညွှန်ထဲတွင်-

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` နှင့် `ModelContextProtocol.AspNetCore` ကို
2.4.1၊ ပစ်မှတ်ထားသည်မှာ `net10.0`ဖြစ်သည်။ SDK အတွက် အနည်းဆုံး ပံ့ပိုးသည့်ဗားရှင်းမှာ 2.0.0 ဖြစ်ပြီး၊ ဤနမူနာတွင် ပိုသစ်သော repository target ကို အသုံးပြုထားသည်။ Compile လုပ်ရာတွင် သတိပေးချက်များကို အမှားများအဖြစ် သတ်မှတ်သည်။
ပိုသစ်သော repository target ဖြစ်သည်။ Compile လုပ်ရာတွင် သတိပေးချက်များကို အမှားများအဖြစ် သတ်မှတ်သည်။

## လုပ်ဆောင်ရန်

```powershell
dotnet run --no-build -- --client
```

မျှော်လင့်ရမည့်ရလဒ် `input_required: original request has ended`ရိုက်ထည့်ပါ `brief` အခါ
မေးမြန်းလာပါက၊ ထို့နောက် မျှော်လင့်ရမည့်ရလဒ်မှာ `complete: brief note about MCP`ဖြင့် ထပ်လုပ်ပါ `decline`
သို့မဟုတ် `cancel`; မှတ်ချက်တစ်ခုမျှ မရှိကြောင်း မျှော်လင့်ပါ။ SDK သည် state ကို ပြန်ဖော်ပြပြီး၊
handler က အသုံးပြုသူ၏ဆုံးဖြတ်ချက်ကို ပြန်ပေးပြီးနောက်မှသာ ထပ်ကြိုးစားသည်။

HTTP အတွက် ဤဆာဗာကို ဆက်လက်လည်ပတ်ထားပါ-

```powershell
dotnet run --no-build -- --http
```

အခြား terminal တစ်ခုတွင်-

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

လုပ်ဆောင်ပုံမှာ အတူတူပင်ဖြစ်သည်။ Ctrl+C ဖြင့် ဆာဗာကို ရပ်ပါ။

## အတည်ပြုပါ

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

စမ်းသပ်မှုငါးခု အောင်မြင်ပြီး tool `preview_note` ကို မျှော်လင့်ပါ။ စမ်းသပ်မှုများသည် ၎င်းတို့ကိုယ်ပိုင်ဆာဗာများကို စတင်ပြီး ရပ်တန့်သည်။
များကို စစ်ဆေးပါ။ Inspector သည် ရှာဖွေတွေ့ရှိမှုကို စစ်ဆေးပြီး၊ SDK client စမ်းသပ်မှုများက
အသွားအပြန်လုပ်ဆောင်မှုတစ်ခုလုံးကို စမ်းသပ်သည်။ ကြည့်ရန် [API အရင်းအမြစ်များနှင့် အထောက်အထားများ](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
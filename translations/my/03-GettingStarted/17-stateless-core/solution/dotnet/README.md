# .NET ဖြင့် state မသိမ်းဆည်းသော core

ဤသင်ခန်းစာ၏ ပစ်မှတ်မှာ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

တကယ့် discovery၊ request တစ်ခုချင်းစီအတွက် metadata၊ သတ်မှတ်ဖော်ပြထားသော handle များနှင့် replica များအကြား
ခွင့်ပြုချက်အကြောင်း လေ့လာပါ။ [သင်ခန်းစာနှင့် local-only identity သတိပေးချက်ကို](../../README.md)
HTTP mode ကို မလုပ်ဆောင်မီ ဖတ်ပါ။

## လိုအပ်ချက်များနှင့် စတင်သတ်မှတ်ခြင်း

ပုံမှန် library များသာ အသုံးပြုထားသော test runner အတွက် .NET SDK 10.0.404 နှင့် Python 3.13.17 ကို အသုံးပြုပါ။
ဤ directory အတွင်းတွင်:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` နှင့် `ModelContextProtocol.AspNetCore` ကို သတ်မှတ်ထားသည်
2.4.1 ဖြစ်ပြီး target ထားသည် `net10.0`. SDK ကို ပံ့ပိုးသည့် အနိမ့်ဆုံးဗားရှင်းမှာ 2.0.0 ဖြစ်ပြီး၊ ဤနမူနာတွင် အသုံးပြုသည်
repository ၏ ပိုသစ်သော target ကို။ Compilation ပြုလုပ်ရာတွင် warning များကို error အဖြစ် သတ်မှတ်သည်။

## လုပ်ဆောင်ပါ

```powershell
dotnet run --no-build -- --client
```

ရလဒ်အဖြစ် မျှော်လင့်ပါ `Discovered 2026-07-28`၊ tool အမည်နှစ်ခုလုံးနှင့် ပါဝင်သည့် ရလဒ်တစ်ခု `guide`.
Client သည် revision ကို သတ်မှတ်ထားပြီး legacy fallback မပါဘဲ တကယ့် discovery ကို လုပ်ဆောင်သည်။

HTTP အတွက် ဤ server ကို ဆက်လက်လည်ပတ်နေစေပါ:

```powershell
dotnet run --no-build -- --http
```

အခြား terminal တစ်ခုတွင်:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

ပါဝင်သည့် JSON ရလဒ်တစ်ခုကို မျှော်လင့်ပါ `guide`. ဖန်တီးခြင်းနှင့်
ဆက်လက်လုပ်ဆောင်ခြင်းတို့တွင် မတူညီသော replica များကို အသုံးပြုကြောင်း စမ်းသပ်မှုများက စစ်ဆေးသည်။ Ctrl+C ဖြင့် server ကို ရပ်ပါ။

## စစ်ဆေးပါ

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

အောင်မြင်သည့် test ငါးခုနှင့် စာရင်းပြထားသော tool နှစ်ခုကို မျှော်လင့်ပါ။ စမ်းသပ်မှုများသည် ၎င်းတို့၏
ကိုယ်ပိုင် server များကို စတင်ပြီး ရပ်တန့်သည်။ API ၏ မူလရင်းမြစ်နှင့် သက်သေအထောက်အထား ကန့်သတ်ချက်များကို [သင်ခန်းစာတွင် ဖော်ပြထားသည်](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
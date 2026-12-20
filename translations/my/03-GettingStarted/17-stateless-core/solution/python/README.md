# Python ရှိ Stateless core

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ရှာဖွေတွေ့ရှိခြင်း၊ ခေါ်ဆိုမှုတစ်ခုချင်းစီအတွက် metadata၊ explicit handle များနှင့် replica များအကြား
ခွင့်ပြုချက်ပေးခြင်းကို လေ့လာပါ။ [သင်ခန်းစာနှင့် local-only identity သတိပေးချက်ကို](../../README.md)
HTTP mode မလုပ်ဆောင်မီ ဖတ်ပါ။

## လိုအပ်ချက်များနှင့် စနစ်ပြင်ဆင်ခြင်း

Python 3.13.17 ကို အသုံးပြုပါ။ ဤ directory ထဲတွင် virtual environment တစ်ခု ဖန်တီးပြီး အသက်သွင်းပါ၊
ထို့နောက် သတ်မှတ်ထားသော version များကို အတိအကျ ထည့်သွင်းပါ။

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS တွင်/Linux တွင်၊ အသက်သွင်းရန် `source .venv/bin/activate` အစား အသုံးပြုပါ။
သတ်မှတ်ထားသော version များမှာ MCP SDK 2.3.0၊ Uvicorn 0.54.0 နှင့် httpx2 2.17.0 ဖြစ်သည်။
SDK အတွက် အနည်းဆုံး ပံ့ပိုးသည့် version သည် 2.0.0 ဖြစ်ပြီး၊ repository တွင် ရည်မှန်းထားသော version မှာ 2.3.0 ဖြစ်သည်။

## လုပ်ဆောင်ပါ

```powershell
python -W error client.py
```

ရှာဖွေတွေ့ရှိမှုတွင် `2026-07-28`ကို တွေ့ရမည်ဖြစ်ပြီး၊ ရည်ရွယ်ချက်ရှိရှိ ပံ့ပိုးမှုမရှိသော
version ကို (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`ပယ်ချမည်ဖြစ်ကာ
`Documents: guide`ဖြစ်မည်။ STDIO ခေါ်ဆိုမှုနှစ်ခုစလုံးတွင် replica ကို ဖော်ပြသည် `stdio`.

HTTP အတွက် ဤ server ကို ဆက်လက်လည်ပတ်နေစေပါ။

```powershell
python -W error server.py --http
```

တူညီသော environment ကို အသုံးပြုထားသည့် အခြား terminal တစ်ခုတွင်-

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

ဖန်တီးခြင်းနှင့် ဆက်လက်လုပ်ဆောင်ခြင်းအတွက် မတူညီသော replica များကို တွေ့ရမည်ဖြစ်ပြီး၊ ထို့အပြင် `Documents: guide`.
Ctrl+C ကိုနှိပ်၍ server ကို ရပ်ပါ။

gateway သည် subscription
အသိအမှတ်ပြုတုံ့ပြန်ချက်များ အပါအဝင် response အပိုင်းများကို ချက်ချင်းပို့ပေးသည်။ `subscriptions/listen` တွင်သာ read timeout မရှိပါ။ ပုံမှန်
ခေါ်ဆိုမှုများတွင် upstream timeout ကို ငါးစက္ကန့်အဖြစ် ဆက်လက်သတ်မှတ်ထားသည်။ downstream stream ပြီးဆုံးသည့်အခါ ၎င်းသည် upstream response ကို ပိတ်သည်။
ကြည့်ရှုရန် [သင်ခန်းစာ 3.19](../../../19-subscriptions/README.md)
change event များနှင့် ပြန်လည်နားထောင်ခြင်းအကြောင်း၊ ဤ basket ၏ catalog သည် မပြောင်းလဲပါ။
explicit server version သည် အကြံပြုထားသော response identity
metadata ကို ပေးသည်။ ထို identity သည် သင်ကြားရေးအတွက် အသုံးပြုသော credential ကို မည်သည့်အခါမျှ အစားမထိုးပါ။

## အတည်ပြုပါ

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

စမ်းသပ်မှုငါးခု အောင်မြင်ပြီး စာရင်းတွင် tool နှစ်ခု ဖော်ပြမည်ဟု မျှော်လင့်ပါ။ စမ်းသပ်မှုများသည် ၎င်းတို့၏
ကိုယ်ပိုင် server များကို စတင်ပြီး ရပ်တန့်သည်။ API ၏ မူလရင်းမြစ်နှင့် သက်သေအထောက်အထားဆိုင်ရာ ကန့်သတ်ချက်များကို [သင်ခန်းစာတွင် ဖော်ပြထားသည်။](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
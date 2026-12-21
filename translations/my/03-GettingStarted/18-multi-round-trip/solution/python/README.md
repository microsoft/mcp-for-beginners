# Python တွင် အကြိမ်ကြိမ် အပြန်အလှန်လုပ်ဆောင်သည့် ထည့်သွင်းမှု

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ပြန်လည်ပေးပို့နည်းကို လေ့လာပါ `input_required`, အခြေအနေကို ထိန်းသိမ်းပါ၊ အသုံးပြုသူ၏ ဆုံးဖြတ်ချက်ကို ရယူပါ၊ ပြီးလျှင်
အခြေအနေကို အတိအကျ ပြန်ထင်ဟပ်ပေးပြီး ပြန်ကြိုးစားပါ။
[သင်ခန်းစာ၏ အထောက်အထားနှင့် ပြန်လည်လုပ်ဆောင်မှု နယ်နိမိတ်များ](../../README.md#protect-continuation-state).

## လိုအပ်ချက်များနှင့် စတင်ပြင်ဆင်ခြင်း

Python 3.13.17 ကို အသုံးပြုပါ။ ဤလမ်းညွှန်ထဲတွင်-

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS တွင်/Linux တွင်၊ `source .venv/bin/activate` အစား အသုံးပြုပါ။
သတ်မှတ်ထားသော ဗားရှင်းများမှာ MCP SDK 2.3.0၊ Uvicorn 0.54.0 နှင့် httpx2 2.17.0 တို့ဖြစ်သည်။
SDK အတွက် အနည်းဆုံး ပံ့ပိုးထားသော ဗားရှင်းမှာ 2.0.0 ဖြစ်ပြီး၊ ဤနမူနာတွင် repository ၏ ပိုမိုသစ်လွင်သော သတ်မှတ်ချက်ကို အသုံးပြုထားသည်။

## လုပ်ဆောင်ပါ

```powershell
python -W error client.py
```

မျှော်လင့်ရမည့်ရလဒ်မှာ `input_required: original request has ended`. ရိုက်ထည့်ပါ `brief` တွင်
ဟု အချက်ပြလာပါက၊ ထို့နောက် `complete: brief note about MCP`ကို မျှော်လင့်ပါ။ `decline`
သို့မဟုတ် `cancel`ကို အသုံးပြုပါ၊ မှတ်စု မပေါ်လာသင့်ပါ။ client သည် သဘောတူညီချက်ကို အလိုအလျောက် မပေးပါ။

HTTP အတွက် ဤ server ကို ဆက်လက်လည်ပတ်နေစေပါ-

```powershell
python -W error server.py --http
```

တူညီသော ပတ်ဝန်းကျင်ရှိ အခြား terminal တစ်ခုတွင်-

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

အပြန်အလှန်လုပ်ဆောင်ပုံမှာ အတူတူပင်ဖြစ်သည်။ server ကို ရပ်ရန် Ctrl+C ကိုနှိပ်ပါ။

## URL-mode လက်တွေ့ခန်းကို လုပ်ဆောင်ပါ

`url_server.py` သည် ဖော်ထုတ်ပေးသည် `demo_forecast`ဖြစ်ပြီး၊ ၎င်းသည် စိတ်ကူးယဉ် API key တစ်ခုကို စုဆောင်းပေးသည်
၎င်း၏ ကိုယ်ပိုင် loopback စာမျက်နှာတွင်။ `url_client.py` သည် URL အတိအကျကို ပြသပြီး၊ ၎င်းကို မဖွင့်မီ မေးမြန်းသည်
browser ကို ဖွင့်ပေးသော်လည်း URL ကို ကိုယ်တိုင် မတောင်းယူပါ၊ ထို့နောက် မူလခေါ်ဆိုမှုကို ပြန်ကြိုးစားသည်
ရလဒ်အတွက်။ ဦးစွာ
[သင်ခန်းစာ လမ်းညွှန်](../../README.md#ask-in-the-browser-without-exposing-credentials)
ကို ဖတ်ပါ။

```powershell
python -W error url_client.py
```

ရိုက်ထည့်ပါ `open`စာမျက်နှာတွင် အကောင့်ဝင်ပါ `local-process`ပြီးနောက်
`demo-key-12345`ကဲ့သို့သော key တစ်ခုကို ထည့်ပါ၊ ထို့နောက် terminal တွင် Enter ကိုနှိပ်ပါ။ မျှော်လင့်ရမည့်ရလဒ်မှာ
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
ရိုက်ထည့်ပါ `decline` အစား၊ ... ကို တွေ့ရန်
`error: decline: the demo service isn't connected, so no forecast was fetched`.
ထည့်ပါ `--no-browser` browser ကို ဖွင့်မည့်အစား URL ကို ပုံနှိပ်ဖော်ပြရန်။

HTTP အတွက်၊ `python -W error url_server.py --http` ကို ဆက်လက်လည်ပတ်နေစေပြီးနောက် အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

စာမျက်နှာတွင် အကောင့်ဝင်ပါ `local-alice`ဤ client က ပေးပို့သည့် အထောက်အထားဖြစ်သည်။

client နှစ်ခုလုံးသည် `resultType` ကို မသိသည့်အတွက် ပြီးဆုံးသွားပြီဟု ယူဆမည့်အစား ပယ်ချသည်။
အဖြစ် သတ်မှတ်ခြင်းအစား ပယ်ချသည်။ ... ကို ကြည့်ပါ
[မလုပ်ဆောင်မီ resultType ကို စစ်ဆေးပါ](../../README.md#check-resulttype-before-you-act).

## အတည်ပြုပါ

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

protocol စမ်းသပ်မှု ငါးခု အောင်မြင်ကြောင်း မျှော်လင့်ပါ၊ `Ran 27 tests` ဖြင့် `OK` URL-mode အတွက်
နှင့် `resultType` စမ်းသပ်မှုများ၊ ထို့အပြင် `preview_note` tool။ စမ်းသပ်မှုများသည် ၎င်းတို့၏ ကိုယ်ပိုင် server များကို စတင်ပြီး ရပ်တန့်ပေးသည်
ထို့အပြင် စတင်မလုပ်ဆောင်မီ HTTP server တစ်ခုစီ၏ တုံ့ပြန်မှုကို စောင့်ဆိုင်းသည်။
Inspector သည် ရှာဖွေတွေ့ရှိမှုကို စစ်ဆေးပြီး၊ SDK client စမ်းသပ်မှုများက အပြန်အလှန်လုပ်ဆောင်မှု အပြည့်အစုံကို စမ်းသပ်သည်။
ကြည့်ပါ [API ရင်းမြစ်များနှင့် အထောက်အထားများ](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Python ရှိ Tasks များ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဖွင့်အသုံးပြုရန် `io.modelcontextprotocol/tasks` extension ကို ရွေးချယ်ပြီး task handle တစ်ခုကို သိမ်းဆည်းကာ၊
ပြန်လည်စတင်ပြီး အဆိုပါ handle ကို ရလဒ်ရသည်အထိ စစ်ဆေးပါ။ ... ကို ဖတ်ရှုပါ
[သင်ခန်းစာအကျဉ်းချုပ်](../../README.md) ကို ဦးစွာ။

## ကြိုတင်လိုအပ်ချက်များနှင့် စတင်ပြင်ဆင်ခြင်း

Python 3.13.17 ကို အသုံးပြုပါ။ ဤ directory ထဲတွင်-

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS တွင်/Linux တွင်၊ ... ဖြင့် စတင်အသက်သွင်းပါ `source .venv/bin/activate` အစား။
သတ်မှတ်ထားသော version တစ်ခုတည်းမှာ MCP SDK 2.3.0 ဖြစ်သည်။ SQLite သည် Python နှင့်အတူ ပါဝင်သည်။

## ဖိုင်များ

| ဖိုင် | လုပ်ဆောင်ချက် |
| --- | --- |
| `server.py` | အစီရင်ခံစာ server ဖြစ်သည်။ `TasksExtension` Tasks wire contract ကို ပေးဆောင်ပြီး task များကို SQLite တွင် သိမ်းဆည်းသည်။ |
| `client.py` | Tasks မော်ဒယ်များ၊ `TaskClient`, `TasksClientExtension`၊ task လုပ်ဆောင်နေစဉ် ပြန်လည်စတင်နိုင်သည့် stdio demo တစ်ခု။ |
| `wire_trace.py` | မှတ်ဉာဏ်အတွင်းရှိ Streamable HTTP ကို အသုံးပြု၍ demo caller နှစ်ခုဖြင့် server ကို လုပ်ဆောင်ပြီး wire ကို မှတ်တမ်းတင်သည်။ |
| `fixtures/wire-trace-2026-07-28.json` | commit လုပ်ထားသော wire trace ဖြစ်သည်။ |
| `test_tasks.py` | ... ထဲရှိ အပြုအမူတစ်ခုစီအတွက် စမ်းသပ်မှုတစ်ခုစီပါဝင်သော စမ်းသပ်မှု ၂၁ ခု [သင်ခန်းစာ](../../README.md#verify-the-behavior). |

## လုပ်ဆောင်ရန်

```powershell
python -W error client.py
```

client သည် ... ကို စတင်သည် `server.py` stdio မှတစ်ဆင့် သုံးကြိမ်။ server process တစ်ခုစီသည်
SQLite ဖိုင်တစ်ခုတည်းကို မျှဝေသုံးစွဲသောကြောင့် တတိယ process သည် ဒုတိယ process ဖန်တီးခဲ့သော task ကို ပြန်လည်ဆက်လုပ်နိုင်သည်။
client သည် JSON အစီရင်ခံစာတစ်ခုကို ပြသသည်။ ၎င်းကို ... နှင့် နှိုင်းယှဉ်ပါ
[မျှော်မှန်းထားသော output](../../README.md#run-the-lab).

client သည် ထွက်သည့်အခါ ၎င်း၏ state directory ကို ဖျက်ပစ်သည်။ ၎င်းတို့ကို သိမ်းထားရန် (`.task-state`) နှင့်
`tasks.db` ကို `handle.json` စစ်ဆေးနိုင်ရန်၊ ... ကို လုပ်ဆောင်ပါ
`python -W error client.py --keep-state`.

## wire trace ကို စစ်ဆေးပါ

```powershell
python -W error wire_trace.py --check
```

... ဖြင့် စတင်ပြီး `Checked 8 exchanges` ... ဖြင့် အဆုံးသတ်သော စာကြောင်းတစ်ကြောင်းကို မျှော်လင့်ပါ
`every request sent 2026-07-28.` စစ်ဆေးမှုသည် ... တိုင်း
`tasks/*` request တွင် ၎င်း၏ task ID ကို ... ထဲ၌ ထည့်ပို့ခဲ့ကြောင်းကိုလည်း အတည်ပြုသည် `Mcp-Name` header။

fixture တွင် SDK ၏ ကိုယ်ပိုင် client အမည်နှင့် version ကို မှတ်တမ်းတင်ထားသည်။ SDK ကို အဆင့်မြှင့်ပြီးနောက်
... ဖြင့် ၎င်းကို ပြန်လည်ထုတ်လုပ်ပြီး `python -W error wire_trace.py` ... ကို စစ်ဆေးပါ
commit မလုပ်မီ ကွာခြားချက်ကို စစ်ဆေးပါ။

## အတည်ပြုပါ

```powershell
python -W error -m unittest -v test_tasks
```

စမ်းသပ်မှု ၂၁ ခု အောင်မြင်ကြောင်း မျှော်လင့်ပါ။ အများစုသည် မှတ်ဉာဏ်အတွင်းရှိ Streamable HTTP server ပေါ်တွင် fake clock ကို အသုံးပြု၍ လုပ်ဆောင်သောကြောင့်
စောင့်ဆိုင်းရခြင်း မရှိသလို port တစ်ခုတွင်လည်း နားထောင်နေခြင်း မရှိပါ။
ပြန်လည်စတင်မှု စမ်းသပ်မှုသည် server နှင့် client တစ်စုံကို ပိတ်ပြီးနောက် SQLite ဖိုင်တစ်ခုတည်းပေါ်တွင် server နှင့် client အသစ်တစ်စုံကို ဖွင့်သည်။
မှတ်တမ်းတင်ထားသော client ကို စမ်းသပ်သည့်စမ်းသပ်မှုသည် ... ကို လုပ်ဆောင်သည် `client.py` subprocess အဖြစ်
။

တူညီသော စမ်းသပ်မှုများကို pytest ဖြင့်လည်း လုပ်ဆောင်နိုင်သည်-

```powershell
python -m pytest -q -p no:cacheprovider
```

မျှော်လင့်ပါ `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
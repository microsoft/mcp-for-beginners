# Python တွင် Gateway Policy

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

loopback ပေါ်တွင် policy gateway၊ MCP server နှင့် provider stub တို့ကို လုပ်ဆောင်စေပြီး၊ ထို့နောက်
host client တစ်ခုက header များကို တူညီစွာ ပို့ပေးခြင်း၊ scope များကို တိုးမြှင့်တောင်းခံခြင်း၊ trace တစ်ခုကို သယ်ဆောင်ခြင်းနှင့်
ပျောက်ဆုံးသွားသော write ကို ဘေးကင်းစွာ ပြန်လည်ကြိုးစားခြင်းတို့ကို လေ့လာပါ။ [သင်ခန်းစာအကျဉ်းချုပ်](../../README.md) ကို အရင်ဖတ်ပါ။

## လိုအပ်ချက်များနှင့် စနစ်ထည့်သွင်းခြင်း

Python 3.13.17 ကို အသုံးပြုပါ။ ဤ directory ထဲတွင်—

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS တွင်/Linux တွင် `source .venv/bin/activate` အစား အသုံးပြုပြီး activate လုပ်ပါ။
သတ်မှတ်ထားသော တစ်ခုတည်းသော version မှာ MCP SDK 2.3.0 ဖြစ်သည်။ ဤ lab သည် `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`နှင့် `opentelemetry-api`တို့ကိုလည်း import လုပ်ပြီး
၎င်းတို့ကို ထို SDK release က ထည့်သွင်းပေးသည်။

## လုပ်ဆောင်ခြင်း

```powershell
python -W error client.py
```

client သည် provider၊ MCP server နှင့် gateway တို့ကို အားလပ်နေသော
loopback port များတွင် စတင်ပေးပြီး walkthrough တစ်ခုကို လုပ်ဆောင်ကာ JSON စာကြောင်းငါးကြောင်းကို ထုတ်ပြသည်။ ၎င်းတို့ကို
နှင့် [မျှော်မှန်းထားသော output](../../README.md#run-the-lab).

တို့ဖြင့် နှိုင်းယှဉ်ပါ။ ကိုယ်တိုင် request များပို့နိုင်ရန် stack ကို ဆက်လက်လည်ပတ်စေလိုပါက
`python gateway.py --port 8765`ကို လုပ်ဆောင်ပါ။ ၎င်းသည် gateway URL နှင့် lab issuer ကို ထုတ်ပြပြီး
Ctrl+C ကို မနှိပ်မချင်း လုပ်ဆောင်နေမည်။ ဤ directory ထဲရှိ အခြား terminal တစ်ခုတွင်၊ ထို gateway အတွက်
lab token တစ်ခု ထုတ်ယူပါ—

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

၎င်းကို `Authorization: Bearer <token>` အဖြစ် ပေးပို့ပြီး သင်ခန်းစာတွင် ဖော်ပြထားသော routing header များကို ထည့်ပါ။
gateway သည် `Origin` header ပါဝင်သော မည်သည့် request ကိုမဆို ပယ်ချသည်၊
ထို့ကြောင့် `curl`.

## ဖိုင်များ

| ဖိုင် | ပါဝင်သည့်အရာ |
| --- | --- |
| `gateway.py` | policy gateway၊ `running_stack()` helper နှင့် response ပျောက်ဆုံးစေသော fault တို့။ |
| `server.py` | `MCPServer` နှင့် `get_forecast` တို့ပါဝင်သော `book_slot`၊ idempotent `BookingStore`နှင့် `ProviderStub`. |
| `client.py` | `HostClient`တို့—header များကို တူညီစွာပို့ခြင်း၊ ကန့်သတ်ထားသော step-up၊ trace context နှင့် ဘေးကင်းသော retry များ။ |
| `tokens.py` | lab issuer—HS256 token များ၊ scope အဆင့်ဆင့်ဖွဲ့စည်းမှု၊ consent နှင့် `iss`. |
| `tracing.py` | W3C `traceparent` parsing၊ baggage စစ်ထုတ်ခြင်းနှင့် memory ထဲရှိ span log တစ်ခုတို့ပါဝင်သည်။ |
| `test_gateway.py` | စံနှုန်းအလိုက် အုပ်စုဖွဲ့ထားသော test ၄၄ ခု။ |

## အတည်ပြုခြင်း

```powershell
python -W error -m unittest -v test_gateway
```

အောင်မြင်သော test ၄၄ ခုကို မျှော်လင့်ပါ။ ၎င်းတို့သည် offline ဖြစ်ပြီး `127.0.0.1` ရှိ
သာ ယာယီ port များကို bind လုပ်သည်။ `python -m pytest -q` သည် တူညီသော test များကို လုပ်ဆောင်ပေးသည်။

| Test class | စံနှုန်း |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`နှင့် protocol version တို့သည် body နှင့် ကိုက်ညီသည်။ `tools/list` မပါဘဲ `Mcp-Name` အောင်မြင်သည်။ |
| `McpParamTests` | မှန်ကန်သော `Region` annotation၊ မမှန်ကန်သော annotation များနှင့် header/body မကိုက်ညီမှုများ။ |
| `AuthorizationTests` | Issuer၊ audience၊ သက်တမ်းကုန်ဆုံးချိန်နှင့် signature ဆိုင်ရာ အမှားများ (401) သည် scope ဆိုင်ရာ အမှားများနှင့် သီးခြားစီဖြစ်သည်။ (403); header များသည် ခွင့်ပြုချက်ကို မပေးပါ။ |
| `StepUpTests` | Challenge၊ consent၊ scope များပေါင်းစည်းခြင်း၊ တစ်ကြိမ်ပြန်ကြိုးစားခြင်း၊ ငြင်းဆိုခြင်း၊ ကန့်သတ်ထားသော retry များနှင့် RFC 9207 `iss`. |
| `TraceTests` | provider တစ်လျှောက် တူညီသော trace ID နှင့် parent link များကို ထိန်းသိမ်းပြီး `tracestate`၊ အရေးကြီးသော baggage များကို ဖယ်ရှားထားသည်။ |
| `DroppedResponseTests` | တူညီသော operation key ကို အသုံးပြုသည့် request ID အသစ်တစ်ခုက booking တစ်ခုတည်းကိုသာ ဖန်တီးသည်။ |
| `DemoTests` | `client.py` သည် သင်ခန်းစာတွင် မှတ်တမ်းတင်ထားသော output ကို ထုတ်ပြသည်။ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
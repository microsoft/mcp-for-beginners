# Python တွင် Enterprise အထောက်အထားစိစစ်ခြင်း

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

အသုံးပြုသူကိုယ်စား လုပ်ဆောင်ခြင်း၊ client credentials extension နှင့် Enterprise-Managed
Authorization တို့ကို local IdP တစ်ခု၊ local MCP authorization server တစ်ခုနှင့်
local MCP server နှစ်ခုဖြင့် လုပ်ဆောင်ပြထားသည်။ [သင်ခန်းစာအကျဉ်းချုပ်](../../README.md) ကို အရင်ဖတ်ပါ။

> [!CAUTION]
> ဤအရာများသည် သင်ကြားရေးအတွက် ပြင်ဆင်ထားသော နမူနာများသာဖြစ်ပြီး ထုတ်လုပ်မှုစနစ်အတွက် ကုဒ်မဟုတ်ပါ။ ၎င်းတို့သည်
> မှတ်ဉာဏ်အတွင်း ဖန်တီးထားသော ယာယီ ES256 သော့များဖြင့် token များကို လက်မှတ်ထိုးကာ၊ သတ်မှတ်ထားသည့် နာရီကို အသုံးပြုပြီး
> "HTTP" တောင်းဆိုချက်များကို function ခေါ်ဆိုမှုများမှတစ်ဆင့် လမ်းကြောင်းပို့သည်။ ၎င်းတို့သည် JWKS ကို ထုတ်ပြန်ခြင်း၊ သော့များကို လဲလှယ်ခြင်း၊
> လျှို့ဝှက်ချက်များကို လုံခြုံစွာသိမ်းဆည်းခြင်း သို့မဟုတ် socket ဖွင့်ခြင်းတို့ မပြုလုပ်ပါ။ အမှန်တကယ်အသုံးပြုရာတွင် သင့် identity provider နှင့်
> MCP SDK ၏ OAuth အထောက်အပံ့ကို အသုံးပြုပါ။

## လိုအပ်ချက်များနှင့် စတင်ပြင်ဆင်ခြင်း

Python 3.13.17 ကို အသုံးပြုပါ။ ဤ directory အတွင်းတွင်—

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux တွင် `source .venv/bin/activate` အစား အသုံးပြုပါ။
သတ်မှတ်ထားသော dependency တစ်ခုတည်းမှာ MCP SDK 2.3.0 ဖြစ်သည်။ ၎င်းနှင့်အတူ PyJWT နှင့် `cryptography`တို့ကိုလည်း ထည့်သွင်းပေးပြီး ၎င်းတို့ကို
နမူနာများက token များ လက်မှတ်ထိုးရန် အသုံးပြုသည်။ pytest ဖြင့် စမ်းသပ်မှုများကို လုပ်ဆောင်ရန်
`"pytest>=9.2.0,<10"`ကိုလည်း ထည့်သွင်းပါ။ ပုံမှန်ပါဝင်သော `unittest` runner ကိုလည်း အသုံးပြုနိုင်သည်။

## လုပ်ဆောင်ရန်

```powershell
python -W error demo.py
```

ဒီမိုသည် အခြေအနေရှစ်ခုကို လုပ်ဆောင်ပြီး JSON အစီရင်ခံစာတစ်ခုကို ထုတ်ပေးသည်။ အစီရင်ခံစာတွင် token
မပါဝင်ပါ။ ၎င်းကို
[မျှော်မှန်းထားသော ရလဒ်](../../README.md#expected-output).

နှင့် နှိုင်းယှဉ်ကြည့်ပါ။ `../../transcripts`အတွင်းရှိ HTTP transcript များကို ပြန်လည်ထုတ်လုပ်ရန်—

```powershell
python -W error demo.py --write-transcripts
```

စမ်းသပ်မှုတစ်ခုသည် commit လုပ်ထားသော transcript များကို အသစ်ထုတ်လုပ်ထားသည့် ရလဒ်နှင့် နှိုင်းယှဉ်သည်။ ထို့ကြောင့် နမူနာတစ်ခုကို
ပြောင်းလဲသည့်အခါတိုင်း ၎င်းတို့ကို ပြန်လည်ထုတ်လုပ်ပါ။

## အတည်ပြုရန်

```powershell
python -W error -m pytest -q
```

သို့မဟုတ် pytest မသုံးဘဲ—

```powershell
python -W error -m unittest -v test_enterprise_auth
```

စမ်းသပ်မှု ၃၃ ခု အောင်မြင်မည်ဟု မျှော်လင့်ပါ။ ၎င်းတို့အတွက် network မလိုအပ်ပါ။ စမ်းသပ်မှုတစ်ခုက socket များကို ပိတ်ပြီး
အခြေအနေအားလုံးကို လုပ်ဆောင်သည်။ စမ်းသပ်မှုတိုင်း၏အဆုံးတွင် ထုတ်ပေးထားသော သို့မဟုတ်
လက်ခံထားသော token တစ်ခုစီကို configuration မှ ရယူထားသည့် ကန့်သတ်ချက်များနှင့် ကိုက်ညီမှု ရှိမရှိ စစ်ဆေးသည့် audit ကို လုပ်ဆောင်သည်။ ထို့ကြောင့်
အသုံးပြုခွင့်ကို တိုးချဲ့သည့် flow တစ်ခုရှိပါက ၎င်းကို လုပ်ဆောင်သည့် စမ်းသပ်မှု မအောင်မြင်ပါ။
[အပြုအမူကို အတည်ပြုရန်](../../README.md#verify-the-behavior) စမ်းသပ်မှုများကို သတ်မှတ်ချက်တစ်ခုစီနှင့် မည်သို့ချိတ်ဆက်ထားသည်ကို
ကြည့်ပါ။

## ဤ directory ထဲတွင် ပါဝင်သည်များ

| ဖိုင် | လုပ်ဆောင်ချက် |
| --- | --- |
| `idp.py` | Enterprise IdP ဖြစ်သည်။ အသုံးပြုသူများကို ဝင်ရောက်စေပြီးနောက် ID token တစ်ခုကို ID-JAG (RFC 8693) အဖြစ် group policy အောက်တွင် လဲလှယ်ပေးသည်။ |
| `authorization_server.py` | path ပါဝင်သော issuer ရှိသည့် MCP authorization server ဖြစ်သည်။ `authorization_code` PKCE ဖြင့် `refresh_token`, `client_credentials`ကို ပံ့ပိုးပြီး၊ ID-JAG များအတွက် JWT bearer grant ကိုလည်း ပံ့ပိုးသည်။ ပြင်ဆင်သတ်မှတ်မထားပါက refresh token များကို မပေးပါ။ |
| `resource_server.py` | MCP server ၏ HTTP layer ဖြစ်သည်။ `typ`, `iss`, `aud`၊ scope နှင့် `Mcp-Method` နှင့် `Mcp-Name` header များကို စစ်ဆေးပြီး ကာကွယ်ထားသော resource metadata ကို ပေးဆောင်သည်။ |
| `discovery.py` | SEP-2351 တွင် သတ်မှတ်ထားသော အစီအစဉ်အတိုင်း metadata URL များကို တည်ဆောက်ပြီး metadata ကို စစ်ဆေးသည်။ `issuer`. |
| `client.py` | client သုံးခု—အသုံးပြုသူကိုယ်စားလုပ်ဆောင်သည့် client၊ service client နှင့် EMA agent တို့ဖြစ်သည်။ RFC 9207 စစ်ဆေးမှု၊ extension ညှိနှိုင်းမှု၊ fallback နှင့် issuer အလိုက် သတ်မှတ်ထားသော credentials များလည်း ပါဝင်သည်။ |
| `world.py` | အဖွဲ့အစည်းများကို မှတ်ဉာဏ်အတွင်းရှိ ကမ္ဘာတစ်ခုထဲသို့ ချိတ်ဆက်ကာ၊ host နှင့် path အလိုက် တောင်းဆိုချက်များကို လမ်းကြောင်းပို့ပြီး ကိုယ်ပိုင်မဟုတ်သော host များကို လက်မခံပါ။ |
| `tokens.py` | သင်ကြားရေးအတွက်သာ သုံးသော JWT လက်မှတ်ထိုးခြင်းနှင့် အတည်ပြုခြင်းဆိုင်ရာ အထောက်အကူများ။ |
| `wire.py` | HTTP ပုံစံတူ တောင်းဆိုချက်နှင့် တုံ့ပြန်ချက် အမျိုးအစားငယ်များ။ |
| `asgi.py` | MCP SDK ၏ OAuth provider များက နမူနာများကို process အတွင်းမှ ခေါ်နိုင်စေသည့် ASGI adapter ဖြစ်သည်။ |
| `demo.py` | အခြေအနေများကို လုပ်ဆောင်ကာ အစီရင်ခံစာကို ထုတ်ပြပြီး transcript များကို ဖော်ပြသည်။ |
| `test_enterprise_auth.py` | စမ်းသပ်မှုများ။ |

## အခြားနမူနာဆက်တင်တစ်ခုကို စမ်းကြည့်ရန်

`world.build_world()` သည် တစ်ကြိမ်လျှင် အချက်တစ်ခုစီ ပြောင်းလဲစေသည့် keyword argument များကို လက်ခံသည်။
ဥပမာ၊ authorization server metadata ထဲရှိ ID-JAG profile ကို ပိတ်ပြီး
EMA agent အတွက် fallback client တစ်ခု သတ်မှတ်ပါ။ ဤ directory အတွင်းမှ—

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

မျှော်မှန်းထားသော ရလဒ်—

```text
200 ['fallback:authorization_code']
```

မရှိပါက `fallback=`၊ agent သည် `ExtensionUnavailable` မပို့မီ
ကို ထုတ်ပေးသည်။ `build_world` အတွင်းရှိ `world.py` အခြားဆက်တင်များကို ဖတ်ကြည့်ပါ။ ဥပမာ
ကဲ့သို့ `metadata_location`, `issue_refresh_tokens`, `include_iss`တို့ဖြစ်သည်။
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
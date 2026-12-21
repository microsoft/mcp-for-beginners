# ကန့်သတ်ထားသော OAuth access token များကို အတည်ပြုပါ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ယုံကြည်ရသော issuer ထံမှ ကန့်သတ်ထားသော token များကို လက်ခံသည့် ဒေသတွင်း MCP server တစ်ခုကို run ပါ။

## သင်သင်ယူမည့်အရာများ

token ၏ signature နှင့် claims များကို အတည်ပြုပြီး သတ်မှတ်ထားသော scope တစ်ခုကို မဖြစ်မနေလိုအပ်စေပါ။

## လိုအပ်ချက်များ

CPython ကို အသုံးပြုပါ **3.13.17**, **mcp==2.3.0**, နှင့် **PyJWT==2.15.1**.
ဤဒေသတွင်း resource အတွက် access token ထုတ်ပေးနိုင်သည့် ယုံကြည်ရသော issuer တစ်ခု လိုအပ်သည်။
JWT, RS256 နှင့် JWKS ဝေါဟာရများအကြောင်း သိရှိရန်
[JWT lab](../../code/jwt-lab/python/README.md).

## စနစ်ထည့်သွင်းပြီး run ပါ

ဤ directory မှ စတင်ပါ-

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS သို့မဟုတ် Linux တွင် `source .venv/bin/activate` နှင့်
`[ -e .env ] || cp .env.example .env`ကို အသုံးပြုပါ။ ကူးယူသည့်အဆင့်သည် ရှိပြီးသား
`.env` ဖိုင်ကို မပြောင်းလဲဘဲ ထိန်းသိမ်းထားသည်။
သတ်မှတ်ပါ `OAUTH_ISSUER`, `OAUTH_JWKS_URL`၊ နှင့် `MCP_RESOURCE` သင့်ယုံကြည်ရသော
authorization server နှင့် ဒေသတွင်း endpoint အတွက်။ ဤ launch command အတွက် resource ကို
`http://127.0.0.1:8000/mcp` အဖြစ် သတ်မှတ်ထားရမည်။
ထို resource ကို/audience အဖြစ်နှင့် အတိအကျ scope ကို သတ်မှတ်ထားသော access token တစ်ခုကို ရယူပါ
`Admin.Write`။ သတ်မှတ်ပါ `MCP_ACCESS_TOKEN`။ verifier သည် `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`ကို လိုအပ်ပြီး၊ space ခြားထားသော `scope` string ကို လိုအပ်သည်။
issuer configuration ကို token ထဲရှိ အတိအကျ issuer URL နှင့် ကိုက်ညီအောင်ထားပါ။
ဒေသတွင်း development ပြင်ပတွင် issuer နှင့် JWKS အတွက် HTTPS ကို အသုံးပြုပါ။

```powershell
python server.py
```

တူညီသော environment ရှိ အခြား terminal တစ်ခုတွင် run ပါ `python client.py`.
ရလဒ်တွင် လက်ရှိအချိန်နှင့် `+00:00` UTC offset ပါဝင်သည်။
ဘယ်တော့မှ commit မလုပ်ပါနှင့် `.env`. `util.py` token များကို အတည်ပြုသည်၊ ယခုအခါ ၎င်းသည်
token များကို ထုတ်ပေးတော့မည်မဟုတ်သလို credential များကိုလည်း `.env`.

## ထဲသို့ ရေးသားတော့မည်မဟုတ်ပါ။

သင်လေ့လာပြီး အတည်ပြုနိုင်မည့်အရာများ
server သည် သတ်မှတ်ထားသော JWKS URL မှတစ်ဆင့် RS256 signature များ၊ issuer၊ audience၊ expiry၊ identity claim များနှင့် scope ကို အတိအကျ ပါဝင်မှုရှိမရှိ စစ်ဆေးသည်။
SDK `AuthSettings(validate_token_resource=True)` သည် resource binding ကို ထပ်မံထည့်ပေးသည်။
SDK သည် RFC 9728 protected-resource metadata နှင့် 401 challenge များကို ပံ့ပိုးပေးသည်။
RFC 8707 သည် ထုတ်ပေးသော token များကို ဤ resource နှင့် ချိတ်ဆက်ပေးသည်။
server သည် access token များကို အခြား service တစ်ခုထံ ပို့ဆောင်မပေးပါ။

ဤ [အခြေခံအဆင့်](../../code/basic/python/README.md) တွင်လည်း ဤ verifier ကို အသုံးပြုထားသော်လည်း
လိုအပ်သည် `mcp:read`၊ ဤအဆင့်တွင် မတူညီသော authorization policy တစ်ခုကို ပြသထားသည်။
ဤ [JWT lab](../../code/jwt-lab/python/README.md) တွင် signature များကို ရှင်းပြထားပြီး
OAuth token ထုတ်ပေးမှုကို မရှင်းပြပါ။ အဆင့်နှစ်ခုစလုံးသည် အမှန်တကယ် authorization server ကို အစားထိုးမရပါ။

ဤ [မျှဝေသုံးထားသော Python tests](../../../tests/python/README.md) များကို
repository root မှ run ပါ။ ၎င်းတို့သည် HTTP listener အစစ်တစ်ခုနှင့် စမ်းသပ်မှုအတွက်သာ အသုံးပြုသော JWKS issuer၊ ပုံစံမမှန်သော bearer header များ၊ invalid signature များ၊ issuer
၊ audience/၊ expiry/မအောင်မြင်မှုများ၊ scope ကို အတိအကျစစ်ဆေးမှုများ၊ metadata၊ UTC timestamp များနှင့် Host
၊ Origin စစ်ဆေးမှုများကို/စမ်းသပ်သည်။
ဤ offline test များသည် ပြင်ပ issuer နှင့် ပေါင်းစည်းအသုံးပြုနိုင်မှု သို့မဟုတ် အပြန်အလှန်
ဝင်ရောက်မှု/နှင့် PKCE ကို အတည်မပြုနိုင်ပါ။ ၎င်းတို့အတွက် သီးခြားစီ စနစ်ထည့်သွင်းထားသော authorization server လိုအပ်သည်။

ရင်းမြစ်ပုံစံ- [တရားဝင် SDK authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## သင်နားလည်မှုကို စစ်ဆေးပါ

ဤ server က token များကို ထုတ်ပေးသလား။ မထုတ်ပေးပါ။ စနစ်ထည့်သွင်းထားသော
authorization server မှ ထုတ်ပေးသော access token များကို အတည်ပြုသည်။

## ပြဿနာဖြေရှင်းခြင်း

client ချိတ်ဆက်မရပါက server သည် port 8000 တွင် run နေကြောင်း စစ်ဆေးပါ။
401 သို့မဟုတ် 403 ဖြစ်ပါက token ၏ issuer၊ audience၊ expiry နှင့်
`Admin.Write` scope တို့သည် setting များနှင့် ကိုက်ညီကြောင်း အတည်ပြုပါ။ token သို့မဟုတ် ၎င်းပါဝင်သော log များကို မျှဝေပါနှင့်
။

## အကျဉ်းချုပ်

server သည် issuer က ထုတ်ပေးသော token များကို အတည်ပြုပြီး လိုအပ်သော scope ကို မဖြစ်မနေလိုအပ်စေသည်။

## နောက်တစ်ဆင့်

ဆက်လက်သွားရန် [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
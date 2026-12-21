# Java ရှိ URL-mode elicitation client

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤသည်မှာ `url_client.py`ကို Java သို့ ပြောင်းထားသော ဗားရှင်းဖြစ်ပြီး၊ သင်ခန်းစာ၏
[URL-mode lab](../../README.md#run-the-url-mode-lab)မှ client ဖြစ်သည်။ ၎င်းသည် တရားဝင်
API (`io.modelcontextprotocol.modern`) ကိုသာ အသုံးပြုကာ တရားဝင်
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
နှင့် Python `url_server.py`ကို ဆက်သွယ်သည်။ ဤ lab အတွက် Java server မရှိပါ။

client သည် server အမည်၊ URL အပြည့်အစုံနှင့် destination host ကို ပြသပြီး၊
တစ်ခုခုကို မဖွင့်မီ မေးမြန်းသည်။ ၎င်းသည် URL သို့ ကိုယ်တိုင် request တစ်ခုမျှ မပို့ဘဲ၊
မူလ `tools/call`.

## ကြိုတင်လိုအပ်ချက်များ

- Temurin JDK 25 (25.0.5.1+2 ဖြင့် စမ်းသပ်ထားသည်) နှင့် Maven 3.9.x။
- ဖြေရှင်းချက်၏ [Python solution](../python/README.md) ပတ်ဝန်းကျင်ကို အသုံးပြု၍
  `url_server.py` နှင့် parity စစ်ဆေးမှုကို လုပ်ဆောင်သည်။

## တည်ဆောက်ခြင်းနှင့် စမ်းသပ်ခြင်း

တွင် `solution/java`:

```powershell
mvn -B -ntp verify
```

ဤအရာများကို မျှော်လင့်ပါ `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` နှင့်
`BUILD SUCCESS`။ Build လုပ်ရာတွင် `target/url-client.jar`.

## လုပ်ဆောင်ရန်

STDIO မှတစ်ဆင့် client သည် စတင်သည် `../python/url_server.py` ဖြင့် `python` ထံမှ
သင်၏ `PATH`။ Python ပတ်ဝန်းကျင်ကို အသက်သွင်းပြီးနောက်၊ `solution/java`:

```powershell
java -jar target/url-client.jar
```

ထည့်ပါ `--python <path>` အခြား interpreter တစ်ခုကို အသုံးပြုရန်၊ `--no-browser` ကို ပြသရန်
ဘရောက်ဇာမဖွင့်ဘဲ URL ကို ပြရန်၊ သို့မဟုတ် `--city` မြို့ကို ပြောင်းရန်။

ရိုက်ထည့်ပါ `open`။ သင်၏ မူလဘရောက်ဇာတွင် စာမျက်နှာပွင့်လာမည်။ အကောင့်ဝင်ရာတွင် `local-process`,
လို စိတ်ကူးယဉ် key တစ်ခု ထည့်ပါ `demo-key-12345`ပြီးလျှင် **ချိတ်ဆက်ရန်**. သို့ ပြန်သွားပြီး
terminal တွင် Enter နှိပ်ပါ။

HTTP အတွက် server ကို `solution/python` တွင် ၎င်း၏ပတ်ဝန်းကျင်ကို အသက်သွင်းထားပြီး စတင်ပါ-

```powershell
python -W error url_server.py --http
```

ထို့နောက် `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

အခြား terminal တစ်ခုတွင် client သည် `Bearer local-alice`ကို ပို့သောကြောင့် စာမျက်နှာတွင် အကောင့်ဝင်ရာ၌ `local-alice`.
ဤလုပ်ဆောင်မှုတွင် `--no-browser`ကို အသုံးပြုခဲ့ပြီး browser
အဆင့် မပြီးမီ Enter ကို တစ်ကြိမ်နှိပ်ခဲ့သည်။ Port နှင့် link ID တို့သည် လုပ်ဆောင်မှုတိုင်းတွင် ကွဲပြားသည်-

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

server ကို ပြန်စတင်ပြီး client ကို ထပ်မံလုပ်ဆောင်ကာ `decline` ကို ရိုက်ထည့်၍ ထင်ရှားသော
မအောင်မြင်မှုကို ကြည့်ပါ-

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python client နှင့် တူညီမှုကို စစ်ဆေးပါ

Python ပတ်ဝန်းကျင်ကို အသက်သွင်းထားပြီးနောက် `solution/java`တွင် build လုပ်ပြီးပါက-

```powershell
python -W error parity_check.py
```

ဤအရာများကို မျှော်လင့်ပါ `Ran 6 tests` နှင့် `OK`။ အခြေအနေတစ်ခုစီသည် အသစ်တစ်ခုကို စတင်သည် `url_server.py`,
အကြောင်းမှာ server သည် ချိတ်ဆက်ထားသော key တစ်ခုကို မှတ်ထားသောကြောင့်ဖြစ်သည်။ Script သည် လူတစ်ဦး၏
အဖြေများကို ရိုက်ထည့်ပြီး browser အဖြစ် လုပ်ဆောင်သည်- စာမျက်နှာကို ဖွင့်ပြီးနောက်၊ form ကို စာမျက်နှာ၏ ကိုယ်ပိုင်
ကို အသုံးပြု၍ ပို့သည် `Origin`။ တကယ့် browser ကို မဖွင့်ပါ။ စမ်းသပ်မှုများက အောက်ပါတို့ကို သက်သေပြသည်-

- `test_http_open_connect_and_retry`: port များနှင့် link ID များကို ဖုံးကွယ်ပြီးသည်နှင့်
  Java နှင့် Python မှတ်တမ်းများသည် တူညီသည်။ နှစ်ခုစလုံးတွင် သဘောတူညီမှု၊ စောစီးစွာ ပြန်လည်ကြိုးစားမှု၊
  browser အဆင့်၊ ထို့နောက် `complete:`.
- `test_http_decline`: မှတ်တမ်းများသည် တူညီပြီး အဆုံးတွင် `error: decline:`.
- `test_http_unrecognized_answer_cancels`ရှိသည်- မှတ်တမ်းများ တူညီသည်။
  အသိအမှတ်မပြုသော အဖြေတစ်ခုကို ထည့်ပါက လုပ်ငန်းစဉ်ကို ပယ်ဖျက်ပြီး browser ကို ဘယ်တော့မျှ မဖွင့်ပါ။
- `test_stdio_open_connect_and_retry`: STDIO မှတစ်ဆင့် မှတ်တမ်းများ တူညီပြီး
  တွင် `local-process` အကောင့်ဝင်ခြင်း ပါဝင်သည်။
- `test_unknown_result_type_is_invalid_not_complete`: proxy တစ်ခုက
  နောက်ဆုံး `resultType` ကို `mystery`အဖြစ် ပြောင်းလဲစေပြီး Java client သည် ရလဒ်ကို
  ပြသမည့်အစား ပျက်ကွက်သည်။
- `test_known_gap_absent_result_type_is_accepted_as_complete`: proxy တစ်ခုက
  နောက်ဆုံး `resultType`ကို ဖယ်ရှားပြီး Java client သည် ရလဒ်ကို ပြည့်စုံသည်ဟု လက်ခံသည်။
  ကြည့်ရန် [ဤနေရာတွင် Java SDK က လုပ်ပေးနိုင်သည့်အရာနှင့် မလုပ်ပေးနိုင်သည့်အရာ](#what-the-java-sdk-does-and-doesnt-do-here).

ရှိ JUnit စမ်းသပ်မှုများသည် URL စစ်ဆေးခြင်း၊ ထိန်းချုပ်မှု `UrlClientTest` နှင့် ဆင်တူသည့် စာလုံးများကို escape လုပ်ခြင်း၊ သဘောတူညီမှု၊ link ကို နှစ်ကြိမ်မဖွင့်ခြင်းတို့ကို
စစ်ဆေးသည်။

## လေ့ကျင့်ခန်းအဆင့်များနှင့် အထောက်အထားများ

ဤအရာများသည် သင်ခန်းစာရှိ Java parity လေ့ကျင့်ခန်း၏ အဆင့်ခြောက်ဆင့်ဖြစ်သည်။

1. **ကြေညာရန် `elicitation.url` request တစ်ခုစီတွင်.** client သည်
   နှင့်အတူ URL handler တစ်ခုကိုသာ မှတ်ပုံတင်ပြီး `ToolSpec.urlElicitation`SDK သည် မှတ်ပုံတင်ထားသော handler များမှ request
   တစ်ခုစီ၏ client စွမ်းရည်များကို တည်ဆောက်သည်။ `url_server.py`
   မပါသော request တစ်ခုကို ငြင်းပယ်သည် `elicitation.url` နှင့်အတူ `-32021` မဖန်တီးမီ
   link တစ်ခုကို၊ ထို့ကြောင့် ပထမအကြိမ်ခေါ်ဆိုမှုနှင့် စောစီးစွာ ပြန်လည်ကြိုးစားမှုနှစ်ခုစလုံးက ၎င်းကို သက်သေပြသည်။
2. **server၊ URL အပြည့်အစုံနှင့် host ကို ပြသပြီးနောက် မေးမြန်းရန်.** ကြည့်ရန်
   `UrlModeUser.consent`; မှတ်တမ်းများသည် Python client ၏ မှတ်တမ်းများနှင့် တူညီသည်။
3. **ပြီးမှသာ ဖွင့်ရန် `open`.** သာလျှင် `open` ကို ခေါ်ဆိုသည် `java.awt.Desktop.browse` (သို့မဟုတ်
   ကို အသုံးပြု၍ URL ကို ပြသသည် `--no-browser`)။ Client တွင်
   URL သို့ request ပို့သည့် code လမ်းကြောင်း မရှိပါ။ `onlyOpenStartsTheBrowser` သဘောတူညီမှုဆိုင်ရာ စည်းမျဉ်းကို စစ်ဆေးသည်။
4. **မူလခေါ်ဆိုမှုကို ထပ်မံကြိုးစားရန်.** တစ်ခုစီသည် `callOnce()` ID အသစ်တစ်ခုပါသော JSON-RPC request အသစ်တစ်ခုကို ပို့သည်
   ။ ပြန်လည်ကြိုးစားမှုတွင် argument များ၊ အတိအကျတူသော `requestState`,
   နှင့် `inputResponses.connect`တို့ကို ထိန်းထားသည်။ Server သည် အလုံပိတ်ထားသော အခြေအနေကို လက်ခံပြီး ၎င်းကို
   ခေါ်ဆိုသူနှင့် argument များနှင့် ချိတ်ဆက်ကာ လုပ်ငန်းစဉ်ကို ပြီးဆုံးစေသည်။
5. **မသိသော `resultType`.** ကို ပယ်ချရန်။ SDK က ဤသို့လုပ်ဆောင်ကြောင်း
   `test_unknown_result_type_is_invalid_not_complete` က ပြသသည်။ မပါဝင်သော
   `resultType` သည် နောက်တွင် ဖော်ပြထားသော သိရှိပြီးသား ကွက်လပ်တစ်ခုဖြစ်သည်။
6. **Python client နှင့် တူညီသော စာကြောင်းများကို ပြသရန်.** မှတ်တမ်းစမ်းသပ်မှု လေးခုသည်
   နှင့် `complete:` စာကြောင်းများအပါအဝင် အထွက်တစ်ခုလုံးကို နှိုင်းယှဉ်သည် `error: decline:` ။

## ဤနေရာတွင် Java SDK က လုပ်ပေးနိုင်သည့်အရာနှင့် မလုပ်ပေးနိုင်သည့်အရာ

- **လုပ်ပေးသည်:** `ToolSpec.callOnce()` သည် `CallToolResult` တစ်ခု သို့မဟုတ်
  `InputRequiredResult`တစ်ခုကို ပြန်ပေးသောကြောင့် client သည် round များကို ကိုယ်တိုင်လုပ်ဆောင်ပြီး
  `input_required` တစ်ကြောင်းစီကို Python client ကဲ့သို့ ပြသသည်။ `call()` သည် round များကို လုပ်ဆောင်ပေးမည်
  မှတ်ပုံတင်ထားသော handler မှတစ်ဆင့် သင့်အတွက်၊ ကြည့်ရန်
  [Round များကို ကိုယ်တိုင်လုပ်ဆောင်ခြင်း](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **လုပ်ပေးသည်:** request တစ်ခုစီတွင် handler
  ရှိသည့် elicitation mode များကိုသာ သတ်မှတ်သည်။ ဤ client သည် URL mode တစ်ခုတည်းကို သတ်မှတ်သည်။ Python client သည် form
  နှင့် URL နှစ်မျိုးစလုံးကို သတ်မှတ်သည်၊ အကြောင်းမှာ ၎င်း၏ SDK က callback တစ်ခုအတွက် နှစ်မျိုးလုံးကို ကြေညာသောကြောင့်ဖြစ်သည်။
- **မလုပ်ပေးပါ:** မပါသော `resultType`ကို ပယ်ချခြင်း။ 2026-07-28 မှစ၍ result
  တွင် `resultType`ပါဝင်ပြီး client သည် မပါဝင်သောတန်ဖိုးကို `complete` အဖြစ်သာ သတ်မှတ်သည်
  အစောပိုင်း revision များကို အသုံးပြုသော server များအတွက်။ Java SDK 2.2.0 သည် မပါဝင်သောတန်ဖိုးကို server အားလုံးအတွက်
  `complete` အဖြစ် decode လုပ်ပြီး decode လုပ်ထားသော record များတွင် ၎င်း
  မပါဝင်ခဲ့ကြောင်း ဖော်ပြထားခြင်းမရှိသောကြောင့် ဤ client သည် ထိုစစ်ဆေးမှုကို ထည့်သွင်း၍မရပါ။ `url_client.py` ၎င်းကို ပယ်ချသည်။
- **ဒီဇိုင်းအရ ကွဲပြားသည်:** terminal တွင် input ပြီးဆုံးခြင်းကို `cancel`.
  အဖြစ် သတ်မှတ်သည်။ Python client သည် `EOFError`.
- **ဒီဇိုင်းအရ ကွဲပြားသည်:** Client သည် URL များကို `java.net.URI`ဖြင့် parse လုပ်ပြီး ၎င်းသည်
  Python ၏ `urlsplit`ထက် ပိုမိုတင်းကျပ်သည်။ parse `URI` လုပ်၍မရသော URL တစ်ခုကို ပယ်ဖျက်သည်။
  Host ကို raw authority မှ ဖတ်ယူသောကြောင့် ASCII မဟုတ်သော host များအတွက်လည်း
  Punycode သတိပေးချက်ကို ပြသည်။
- **အတည်မပြုရသေး:** ဖြင့် browser အစစ်တစ်ခုကို ဖွင့်ခြင်း။ အလိုအလျောက် `Desktop.browse`စမ်းသပ်မှုများတွင်
  ကို အသုံးပြုသောကြောင့် browser မစတင်ပါ။ `--no-browser`သည်
- **အကျုံးမဝင်သောအရာများ:** Java URL-mode server၊ form mode၊ Tasks နှင့် အခြား
  extension များ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
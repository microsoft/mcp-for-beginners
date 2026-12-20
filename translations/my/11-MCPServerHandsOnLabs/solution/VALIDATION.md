# အတည်ပြုမှုဆိုင်ရာ အထောက်အထား

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

အတည်ပြုသည့်ရက်စွဲ: **2026-12-03 UTC**. ပတ်ဝန်းကျင်: Windows x64၊ သီးခြားခွဲထားသော
**CPython 3.13.17** virtual environment၊ တရားဝင် **mcp 2.3.0**.

## စစ်ဆေးမှုများကို ပြန်လည်လုပ်ဆောင်ရန်

မှ `11-MCPServerHandsOnLabs/solution`ကို အသုံးပြုပါ:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

virtual environment ကို ရွေးချယ်ထားသော CPython 3.13.17
interpreter ဖြင့် ဖန်တီးခဲ့သည်။ uv ၏ package ဒေါင်းလုဒ် TLS handshake မအောင်မြင်ပြီးနောက်
ပုံမှန် pip နှင့် certificate verification ကို အသုံးပြု၍ dependency များကို အောင်မြင်စွာ ထည့်သွင်းခဲ့သည်။
global package များ သို့မဟုတ် TLS ကို ရှောင်ကွင်းသည့် flag များကို အသုံးမပြုခဲ့ပါ။

## တွေ့ရှိထားသော အထောက်အထား

| စစ်ဆေးမှု | ရလဒ်နှင့် ကန့်သတ်ချက် |
| --- | --- |
| Dependency များ ပြန်လည်တပ်ဆင်ခြင်း | pin လုပ်ထားသော requirements များကို အသုံးပြု၍ အသစ်ဖန်တီးထားသည့် သီးခြားပတ်ဝန်းကျင်တွင် PASS |
| ပုံမှန် pytest စမ်းသပ်မှုအစု | PASS: **39 ခု အောင်မြင်၊ 1 ခု ကျော်ထားသည်**, warning များကို error အဖြစ် သတ်မှတ်ထားစဉ် (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); SDK deprecation warning များ မကျန်တော့ပါ |
| Dependency ကိုက်ညီမှု | PASS: `python -m pip check` ပျက်နေသော requirement များ မရှိကြောင်း အစီရင်ခံသည် |
| Python compilation | PASS: runtime source နှင့် စမ်းသပ်မှုများကို compile လုပ်နိုင်သည် |
| Markdown lint | PASS: markdownlint-cli2 0.24.2၊ Markdown ဖိုင် 17 ခု၊ ပြဿနာ သုည၊ ရှည်လျားသော table/code လိုင်းများကို module ၏ သက်ဆိုင်ရာ configuration ဖြင့် ကင်းလွတ်ခွင့်ပေးထားသည် |
| PowerShell နမူနာများ | PASS: PowerShell fence အားလုံးကို native PowerShell parser ဖြင့် parse လုပ်နိုင်သည်။ parse လုပ်နိုင်သည်ဆိုရုံမျှဖြင့် ပြင်ပ command များကို မလုပ်ဆောင်ခဲ့ပါ |
| တရားဝင် SDK tool လမ်းကြောင်းသတ်မှတ်ခြင်း | tool ငါးခုလုံး၊ ရှာဖွေမှုမုဒ်နှစ်မျိုး၊ validation၊ ပိတ်ပင်ထားသော store များ၊ cancellation နှင့် dependency-error အခြေအနေများအတွက် PASS; explicit wire discovery က အတည်ပြုသည်/server တုံ့ပြန်ချက်ကို လက်ခံအသုံးပြုပြီး ရွေးချယ်ထားသော version ကို စစ်ဆေးသည် |
| Stdio JSON-RPC | PASS: discovery၊ လိုအပ်သော result type များ၊ unsupported-version error `-32022`, resource မတွေ့သော error `-32602`, MRTR၊ stderr တွင် operator log လုပ်ခြင်း၊ protocol log notification မရှိခြင်း— `logLevel` ကို ထည့်ပေးထားသည့်အခါတွင်ပင် |
| Database နယ်နိမိတ် | ထည့်သွင်းပေးထားသော pool ဖြင့် PASS: transaction အတွင်းသာ သက်ရောက်သော tenant context၊ bind လုပ်ထားသော SQL value များ၊ rollback/error နှင့် cancellation ဖြစ်သည့်အခါ release လုပ်ခြင်း |
| Provider နယ်နိမိတ် | တကယ့် HTTP client နှင့် ထည့်သွင်းပေးထားသော transport ဖြင့် PASS: deployment၊ scope၊ request body၊ vector validation နှင့် ဖုံးကွယ်ပြထားသော failure များ |
| စာရွက်စာတမ်းနမူနာများ | Python source ကောက်နုတ်ချက်များနှင့် SQL/configuration syntax/ပုံမှန် pytest စမ်းသပ်မှုအစုတွင် shape စစ်ဆေးမှုများ လုပ်ဆောင်သည်။ ၎င်းတို့သည် ပြင်ပဝန်ဆောင်မှုများကို လုပ်ဆောင်ခြင်း မဟုတ်ပါ |
| Inspector 2.17.0 | PASS: ခေတ်မီသော `tools/list` နှင့် `tools/call` တကယ့် stdio app router ကို အသုံးပြုပြီး tool ငါးခုလုံးအတွက်/စမ်းသပ်မှုအတွက်သာ ထည့်သွင်းထားသော ပြင်ပ dependency များနှင့် |

Inspector ကို တရားဝင် 2.17.0 release source မှ
`2069a1a4d8c777360621f4c90c04017012bd5fae`ဖြင့် တည်ဆောက်ထားပြီး Node.js **26.14.0**.
ဤသည်မှာ **source မှ တည်ဆောက်ထားသော interoperability အထောက်အထားဖြစ်ပြီး**, ထုတ်ဝေထားသော npm artifact ကို
ထည့်သွင်းခဲ့သည်ဟု ဆိုခြင်း မဟုတ်ပါ။ CLI ကို app ၏ Python
interpreter နှင့်
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, နှင့်
`--connect-timeout 15000`တို့ကို အသုံးပြု၍ ခေါ်ဆိုခဲ့သည်။ ထို့နောက် tool တစ်ခုစီကို `--method tools/call`,
၎င်း၏ `--tool-name`နှင့် explicit `--tool-args-json`.

SDK သည် ၎င်း၏ log-notification helper ကို deprecated ဟု သတ်မှတ်ထားသည် (SEP-2577).
အက်ပ်သည် ယခုအခါ ၎င်းကို မခေါ်တော့ပါ: report tool သည် သန့်စင်ထားသော row အရေအတွက်ကို log လုပ်သည်
Python ၏ `logging` module မှတစ်ဆင့် stderr သို့ မှတ်တမ်းတင်သည်။ ဤပြောင်းလဲမှုမပြုမီ စမ်းသပ်မှုအစုသည်
helper ခေါ်ဆိုမှုကြောင့် message လေးခု `MCPDeprecationWarning` ကို ထုတ်ပေးခဲ့သည်။
warning များကို error အဖြစ် သတ်မှတ်ထားသည့်အခါ ယခုအခါ ပြဿနာမရှိဘဲ အောင်မြင်သည်။ stdio wire test က
request တစ်ခုတွင် `notifications/message` ပါလာသည့်အခါတွင်ပင် မပို့ကြောင်း၊
`io.modelcontextprotocol/logLevel`ပါလာကြောင်း၊ stderr လိုင်း ပေါ်လာကြောင်း၊
အဆင့်ကို အမြဲတမ်းပြောင်းလဲခြင်း မရှိကြောင်းတို့ကို စစ်ဆေးသည်။

### 2026-12-04 ရက်နေ့ logging ပြောင်းလဲမှုကို ပြန်လည်အတည်ပြုခြင်း

စမ်းသပ်မှုအစုကို pin လုပ်ထားသော CPython 3.13.17 နှင့်အတူ 2026-12-04 UTC တွင် ပြန်လည်လုပ်ဆောင်ခဲ့သည်။
`mcp 2.3.0`. `httpx2` ဖြေရှင်းပြီး ရရှိလာသော version သည် **2.16.2** pin လုပ်ထားသော version အစား ဖြစ်သည်
**2.17.0**: ရောက်ရှိနိုင်သော package index သည် 2.16.2 တွင်သာ ရပ်သွားပြီး PyPI ဖိုင်
ထိုစက်မှ TLS handshake မအောင်မြင်ခဲ့ပါ။ `mcp 2.3.0` တွင် လိုအပ်သည်မှာ
`httpx2>=2.10.0`သာဖြစ်သော်လည်း အတိအကျ **2.17.0 ကို pin လုပ်ထားမှုကို ဤနေရာတွင် အတည်မပြုနိုင်ပါ** မည်သည့်
TLS ကို ရှောင်ကွင်းသည့် flag သို့မဟုတ် global install ကိုမျှ မသုံးခဲ့ပါ။ Inspector ကို **ပြန်လည်** မလုပ်ဆောင်ခဲ့ပါ
ဤ logging ပြောင်းလဲမှုအတွက်; အထက်ပါ Inspector အထောက်အထားသည် ၎င်းမတိုင်မီက ဖြစ်သည်။

## သတ်မှတ်မုဒ် discovery ဆိုင်ရာ regression

SDK 2.3.0 သည် `Client(mode="2026-07-28")`;
`session.discover()` အတွက် synthetic discovery ကို ကြိုတင်တင်ထားပြီး request မပို့ဘဲ ပြန်ပေးနိုင်သည်။ နမူနာနှင့်
protocol စမ်းသပ်မှုများသည် ယခုအခါ `send_discover("2026-07-28")`ကို ခေါ်ဆိုကာ raw response ကို
အဖြစ် `DiscoverResult`စစ်ဆေးပြီး၊ လက်ခံအသုံးပြုကာ၊ စစ်ဆေးသည် `session.protocol_version`.

နမူနာ entry point ဆိုင်ရာ regression အသစ်သည် မူလ client ဖြင့် မအောင်မြင်ခဲ့ပါ:
၎င်းက discovery request မရှိကြောင်း တွေ့ရှိခဲ့သည်။ ပြင်ဆင်ထားသော client ဖြင့်
တကယ့် SDK လမ်းကြောင်းသတ်မှတ်မှုမှတစ်ဆင့် အောင်မြင်သည်။ သီးသန့် protocol၊ stdio နှင့် စာရွက်စာတမ်း စစ်ဆေးမှုများတွင်
**24 ခု အောင်မြင်ခဲ့သည်** (ထိုအချိန်က SDK log-helper warning လေးခု ရှိခဲ့ပြီး၊ ယခုအခါ ၎င်းတို့ကို ဖယ်ရှားပြီးဖြစ်သည်):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

အထက်ပါရလဒ်ဖြင့် စမ်းသပ်မှုအစုတစ်ခုလုံးကို ပြန်လည်လုပ်ဆောင်ခဲ့သည်။ ယခင် Inspector အထောက်အထား
သည် သီးခြားဖြစ်နေဆဲဖြစ်သည်။ ဤ Python-client ပြင်ဆင်မှုအတွက် Inspector ကို ပြန်လည်လုပ်ဆောင်ခြင်း မရှိခဲ့ပါ။

## အတိအလင်း အတည်မပြုရသေးသော အရာများ

- **Live PostgreSQL/pgvector/RLS:** စမ်းသပ်ရန် ကြိုတင်ဖြည့်သွင်းပြင်ဆင်ထားသော database မရှိပါ။
  `test_live_database.py` မရှိပါက အတိအလင်း ကျော်သွားသည်။ `TEST_DATABASE_URL`.
  Mock များနှင့် SQL parser ကို RLS အထောက်အထားအဖြစ် မယူဆပါ။
- **Foundry:** live endpoint၊ deployment သို့မဟုတ် Azure credential မရှိပါ; အမှန်တကယ် ingestion၊
  provider authorization၊ similarity အရည်အသွေး၊ latency နှင့် quota အပြုအမူတို့ကို အတည်မပြုရသေးပါ။
- **VS Code:** desktop interaction သို့မဟုတ် host build အတိအကျနှင့် interoperability စမ်းသပ်မှု မရှိပါ။
- **Container များ:** Docker build/run သို့မဟုတ် base-image/platform validation မရှိပါ။
- **Cloud:** Azure deployment၊ HTTP authorization-server/gateway စမ်းသပ်မှု၊
  PostgreSQL HA/failover၊ Application Insights လက်ခံရရှိမှု သို့မဟုတ် cloud ကုန်ကျစရိတ် တိုင်းတာမှု မရှိပါ။
- **Load/backup:** ထုတ်လုပ်မှုပမာဏအတိုင်း benchmark သို့မဟုတ် live backup/restore စမ်းသပ်မှု မရှိပါ။

ဤအရာများသည် လိုအပ်ချက်များ ရှင်းလင်းစွာ သတ်မှတ်ထားသော ပြင်ပလက်ခံစစ်ဆေးမှုများဖြစ်ပြီး၊ အကြောင်းပြချက်အဖြစ်
လုပ်ဆောင်နိုင်သော MCP အက်ပ်ကို protocol အဟောင်းတွင် ဆက်ထားရန် မဟုတ်ပါ။
[သင်ခန်းစာ/source map](../README.md) သည် အကောင်အထည်ဖော်ထားသည့်အရာနှင့် လမ်းညွှန်ပေးထားသော
operator ၏ လုပ်ဆောင်မှုကို ခွဲခြားပြထားသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
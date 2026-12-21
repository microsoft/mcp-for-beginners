# ထုတ်လုပ်ရေးကွာဟချက် အကျဉ်းချုပ်: အကောင်အထည်ဖော်မှုအစီရင်ခံစာ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အစီရင်ခံစာရက်စွဲ:** 2026-12-05.
**အကျဉ်းချုပ်:** "MCP for Beginners: where the current course stops short of production",
ကို `063e064` တည်ငြိမ်သော ပြင်ဆင်မူ 2026-07-28 နှင့် တိုက်ဆိုင်စစ်ဆေးခဲ့သည်။
**Branch အခြေခံ:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**အကျယ်အဝန်း:** မော်ဂျူး 00–12၊ root စာရွက်စာတမ်းများနှင့် CI ရှိ အင်္ဂလိပ်ဘာသာရင်းမြစ်များ။ အောက်ရှိ ဖိုင်များကို
`translations/` သို့မဟုတ် `translated_images/` တစ်ခုမျှ မပြင်ဆင်ခဲ့ပါ။

> [!NOTE]
> ဤအစီရင်ခံစာသည် သဘောမတူညီသည့်နေရာများတွင်
> [2026-07-28 ရွှေ့ပြောင်းမှုစာရင်း](mcp-2026-07-28-migration.md) နှင့်
> မတူညီပါက ထိုစာရင်းရှိ ကွာဟချက်ဖော်ပြချက်များကို အစားထိုးသည်။ ထိုစာရင်းကို ရက်စွဲပါ စစ်ဆေးမှုမှတ်တမ်းအဖြစ် မပြောင်းလဲဘဲ ထားရှိထားသည်။

## ရလဒ်များကို ဖတ်ရှုပုံ

**ပျောက်ဆုံးနေသော client/server gate ကို ယခု အကောင်အထည်ဖော်ပြီးဖြစ်သည်.** အစီအစဉ်နှင့် ပြန်လည်တိုက်ဆိုင်စစ်ဆေးမှု
ဒီဇင်ဘာ 5 ရက်တွင် စစ်ဆေးရာ မူလ gate သည် server များကိုသာ စမ်းသပ်ကြောင်း တွေ့ရှိခဲ့သည်။ နောက်ဆက်တွဲလုပ်ဆောင်မှုတွင်
လိုအပ်သော upstream client အခြေအနေ 32 ခုလုံးနှင့် negative client တစ်ခုကို ထည့်သွင်းထားပြီး
သက်သေအထောက်အထားများကိုလည်း ထိန်းသိမ်းထားသည်။ matrix အတန်း 36 ခုသည် အောက်ပါ သင်ကြားရေး/fixture
စံနှုန်းများအရ OK ဖြစ်သည်။ ၎င်းသည် ထုတ်လုပ်ရေးအဆင်သင့်ဖြစ်ကြောင်း အတည်ပြုချက် မဟုတ်ပါ။ အခြေခံ
server ပျက်ကွက်မှု ငါးခုကို ပြုပြင်ခဲ့ပြီး၊ **ကျန် 29 ခုကို သင်ခန်းစာ၏ အကျယ်အဝန်းတွင်
အကောင်အထည်မဖော်ရသေးသည့်အဖြစ် အတိအလင်း မှတ်တမ်းတင်ထားသည်**.

- **စမ်းသပ်ပြီး** ဆိုသည်မှာ စစ်ဆေးထားသော test တစ်ခုက အပြုအမူကို စမ်းသပ်ပြီး အောက်ပါ
  ပတ်ဝန်းကျင်တွင် အောင်မြင်ခဲ့ခြင်းကို ဆိုလိုသည်။
- **သင်ကြားထားပြီး** ဆိုသည်မှာ သင်ခန်းစာတွင် စည်းမျဉ်းကို ရှင်းပြထားသော်လည်း သင်ရိုးနမူနာတွင် ၎င်းကို
  လုပ်ဆောင်စမ်းသပ်နိုင်သည့် မျက်နှာပြင် မရှိခြင်းကို ဆိုလိုသည်။ အကြောင်းရင်းကို ဖော်ပြထားသည်။
- **အတည်မပြုရသေး** ဆိုသည်မှာ အကြောင်းရင်းကို ဖော်ပြထားပြီး မလုပ်ဆောင်ခဲ့သည့် စစ်ဆေးမှုကို ဆိုလိုသည်။
- ကွာဟချက် matrix ရှိ OK အခြေအနေသည် အကျဉ်းချုပ်က အကြံပြုထားသော လုပ်ဆောင်ချက်ကို
  ဆောင်ရွက်ပြီး ၎င်း၏ fixture သို့မဟုတ် test အောင်မြင်ကြောင်းကို ဆိုလိုသည်။ သင်ရိုးရှိ
  အကောင်အထည်ဖော်မှုအားလုံးကို အတည်ပြုခြင်း မဟုတ်ပါ။

## ပတ်ဝန်းကျင်

| ကိရိယာ | အသုံးပြုထားသော ဗားရှင်း | Repository ရည်မှန်းချက် |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (build စက်တွင် မရရှိနိုင်ပါ; တိကျသော patch ကို အတည်မပြုရသေး) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream လိုက်နာမှုစမ်းသပ်မှု | `@modelcontextprotocol/conformance@0.2.0-alpha.12` တွင် `c37eec8` | ကြည့်ရန် [လိုက်နာမှု pin](#open-decisions-and-defaults) |

ဒေသတွင်း စမ်းသပ်မှုအားလုံးကို Windows 11 တွင် လုပ်ဆောင်ခဲ့သည်။ Package restore များတွင် အတွင်းပိုင်း mirror ကို သုံးခဲ့သဖြင့်
အများသုံး npm သို့မဟုတ် PyPI မှ restore လုပ်ခြင်းကို အတည်မပြုရသေးပါ။

အထက်ပါ ဒေသတွင်းပတ်ဝန်းကျင်သည်
[တွေ့ရှိထားသော GitHub Actions လုပ်ဆောင်မှုများ](#observed-github-actions)နှင့် ကွဲပြားသည်။
[ရက်စွဲပါ အဝေးမှတွေ့ရှိချက်များ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
တွင် credentials သို့မဟုတ် tool ခေါ်ဆိုမှုများမပါဘဲ တူညီသော Python client ကို အသုံးပြုခဲ့သည်။

## အပိုင်း 10 ပြန်လည်လုပ်ဆောင်ခြင်း

| အမိန့် | ရလဒ် |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | test 5 ခု OK၊ localhost/127.0.0.1 Origin လက်ခံခြင်းနှင့် ပြင်ပ Origin ပယ်ချခြင်း ပါဝင်သည် |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | test 5 ခု OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 ခု အောင်မြင်ခဲ့သည် |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 ခု အောင်မြင်ခဲ့သည် |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 ခု အောင်မြင်ခဲ့သည် |

အဝေးမှတွေ့ရှိချက်များ ပြောင်းလဲပြီးနောက် အမိန့်ငါးခုလုံးကို ဒီဇင်ဘာ 5 ရက်တွင် ပြန်လည်လုပ်ဆောင်ခဲ့သည်။
loopback-Origin ပြောင်းလဲမှုနောက်တွင် 3.17 protocol test များနှင့် upstream
server လုပ်ဆောင်မှုနှစ်ခုလုံးကို ပြန်လည်လုပ်ဆောင်ခဲ့သည်။ သင်ခန်းစာ server တွင် သိရှိထားသော baseline စစ်ဆေးမှု 29 ခု၊ မမျှော်လင့်ထားသော 0 ခုနှင့် ဟောင်းနွမ်းနေသော 0 ခုရှိပြီး
reference fixture သည် baseline မပါဘဲ လိုအပ်သော scenario 37 ခုလုံးကို အောင်မြင်ခဲ့သည်။ တိုးချဲ့ထားသော ရွှေ့ပြောင်းမှု suite သည် သီးခြားစီ
အောင်မြင်ခဲ့သည်။ **test 25 ခု၊
subtest 21 ခု**; ပါဝင်ပြီး ၎င်း၏ observation test ငါးခုတွင် loopback သို့မဟုတ် ကြိုတင်သိမ်းဆည်းထားသော frame များကိုသာ အသုံးပြုသည်။

3.18 HTTP readiness probe သည် ပထမအကြိမ် အေးစက်နေသော run တွင် အချိန်ကုန်ဆုံးခြင်း မရှိတော့ပါ။ ပြင်ဆင်မှု
တွင် ရှိပြီး [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
မည်သည့် assertion ကိုမျှ ပျော့ပြောင်းမထားပါ။

### နမူနာ CI နှင့် ဘာသာစကား suite များ

နမူနာ runner သည် [`samples_ci.py`](../../../.github/scripts/samples_ci.py)ဖြစ်ပြီး၊ ၎င်းကို
က မောင်းနှင်သည်။ [`samples.json`](../../../.github/samples.json)၎င်း၏ unit test များ အောင်မြင်သည် (55 ခု OK၊
အဝေးမှ capture ပြောင်းလဲသည့်အခါ offline migration suite ကို ရွေးချယ်ခြင်း ပါဝင်သည်).
ဤရလဒ်များသည် suite တစ်ခုချင်းစီအတွက်ဖြစ်ပြီး သင်ရိုးတစ်ခုလုံး၏ အောင်မြင်မှုနှုန်း မဟုတ်ပါ။

| ဂေဟစနစ် | ရလဒ် | မလုပ်ဆောင်ရသေးသည့်အကြောင်းရင်း |
| --- | --- | --- |
| npm (TypeScript) | အောင်မြင် | မရှိ |
| pip (Python) | အောင်မြင် | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` အတည်မပြုရသေး (AI Toolkit host လိုအပ်သည်)။ မော်ဂျူး 05 ၏ suite အမိန့် အောင်မြင်သည် (33 ခု အောင်မြင်ခဲ့သည်)သို့သော် mirror သည် နောက်ကျနေသောကြောင့် ၎င်း၏ CI install ကို အတည်မပြုရသေးပါ `openai==3.61.0`, upstream Dependabot pin တစ်ခု |
| NuGet (.NET) | အောင်မြင် | မရှိ |
| Maven (Java) | အောင်မြင် | မရှိ |
| Cargo (Rust) | အောင်မြင် | `03-llm-client` နှင့် `06-http-streaming` HTTP server အတွက် C compiler လိုအပ်သည် `ring`/`aws-lc-sys`; ဤစက်တွင် အတည်မပြုရသေး |
| Upstream လိုက်နာမှုစမ်းသပ်မှု | နောက်ဆက်တွဲ ဒေသတွင်းလုပ်ဆောင်မှုများ: လိုအပ်သော client scenario 32 ခု အောင်မြင် (စစ်ဆေးချက် 402 ခု); လိုအပ်သော fixture-server scenario 37 ခု အောင်မြင်; negative control နှစ်ခုလုံး မျှော်လင့်ထားသည့်အတိုင်း အတိအကျ မအောင်မြင်; canonical server တွင် သိရှိထားသော 29 ခု၊ မမျှော်လင့်ထားသော 0 ခု၊ ဟောင်းနွမ်းနေသော 0 ခု ပျက်ကွက်မှုများ | အစောပိုင်း GitHub Actions တွင် `def2bac38` server များကိုသာ စမ်းသပ်ခဲ့ပြီး canonical ပျက်ကွက်မှု 34 ခုရှိခဲ့သည်; ၎င်းသည် နောက်ဆက်တွဲလုပ်ဆောင်မှုကို သက်သေမပြုပါ |

သီးသန့် `pytest` ကို `05-AdvancedTopics` ဓာတ်ခွဲခန်းဖိုင်တွဲများ စုဆောင်းရန် အသုံးပြုခဲ့ရာ
သည် အောက်ဆင်းပြီး ရှာဖွေသဖြင့် `client.py` နှင့် `server.py` အမည်များ ထပ်တူကျသည်။
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ယခု ၎င်းကို ကန့်သတ်ထားသည်
module suite အထိဖြစ်ပြီး CI အမိန့်နှင့် ကိုက်ညီသည်။ ဓာတ်ခွဲခန်းများတွင် ကိုယ်ပိုင်
`unittest` အမိန့်များ ရှိသည်။

### တွေ့ရှိထားသော GitHub Actions

အဆိုပါ [လိုက်နာမှု run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
သည် အောင်မြင်စွာ ပြီးဆုံးခဲ့သည် **2026-12-05 01:58:02 UTC** အတွက်
`def2bac38bfe60a1c4e59e6d28f708eaef134846`။ ၎င်း၏ log များတွင် အောက်ပါတို့ကို တွေ့ရသည်။

- Canonical server: baseline ထားသော သိရှိပြီးသား ပျက်ကွက်မှု 34 ခု၊ မမျှော်လင့်ထားသော 0 ခု၊ ဟောင်းနွမ်းနေသော 0 ခု။
- Fixture server: လိုအပ်သော စစ်ဆေးချက်များ မအောင်မြင်မှု မရှိပါ။
- Negative fixture: မျှော်လင့်ထားသော ဗားရှင်းစစ်ဆေးမှု သုံးခုတိတိတွင် exit 1။

အဆိုပါ [နမူနာ CI run](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
သည် တူညီသော revision အတွက် အောင်မြင်စွာ ပြီးဆုံးခဲ့သည် **2026-12-05 02:08:12 UTC**:
အလုပ် **58 ခုလုံး** အောင်မြင်ခဲ့သည် (ရွေးချယ်မှုအလုပ်နှင့် နမူနာအလုပ် 57 ခု)ပါဝင်သည်။ ၎င်းတွင်
TypeScript auth test များ၊ wire driver များ၊ Python/.NET contract များနှင့် Java/Rust suite များ ပါဝင်သည်။
workflow ကို `ubuntu-24.04`တွင် လုပ်ဆောင်ခဲ့သည်; သင်ခန်းစာ 3.20 ၏ ဘာသာစကားအလုပ် ငါးခု၊
offline remote-observation test အသစ်များ အပါအဝင်၊ အောင်မြင်ခဲ့သည်။ ဤအရာများသည် workflow-job
ရလဒ်များဖြစ်ပြီး သင်ရိုးတစ်ခုလုံး၏ test-case အောင်မြင်မှုနှုန်း မဟုတ်ပါ။

ဤလုပ်ဆောင်မှုများသည် `da9ffd081`ရှိ အစောပိုင်းအထောက်အထားများကို အစားထိုးသည်။ အစီရင်ခံစာ၏
Linux verification ဆိုင်းငံ့ထားကြောင်း ယခင်သတိပေးချက်လည်း ပါဝင်သည်။ ၎င်းတို့သည် ဖော်ပြထားသော revision ကိုသာ သက်သေပြသည်။
စောင့်ဆိုင်းနေသော job တစ်ခုဖြစ်စေ၊ ယခင် revision အောင်မြင်မှုဖြစ်စေ၊ ပိုသစ်သော commit ကို အတည်မပြုနိုင်ပါ။

### လိုက်နာမှုနောက်ဆက်တွဲ၊ ဒီဇင်ဘာ 5

အသစ်ထည့်သွင်းသော [client gate](../.github/conformance/README.md#sdk-client-and-negative-client)
တွင် ပျက်ကွက်မှု baseline မရှိပါ။ လိုအပ်သော scenario 32 ခုလုံး အောင်မြင်ပြီး
issuer-negative အခြေအနေများ၊ scope အဆင့်မြှင့်မှု၊ metadata၊ header mirroring နှင့် MRTR တို့ ပါဝင်သည်။
နောက်ထပ် အချက်အလက်ပေးသော scenario ခုနစ်ခုကို ဤ driver က မပံ့ပိုးကြောင်း အတိအလင်း ဖော်ပြထားပြီး
၎င်းတို့၏ upstream ပျက်ကွက်မှုများကို သီးခြားစီ ထိန်းသိမ်းထားသည်။

metadata ပျောက်နေသော client သည်
`request-metadata:sep-2575-client-populates-meta`တွင်သာ မအောင်မြင်ပါ။ Runner test ခုနစ်ခုက
ရလဒ်ပျောက်ဆုံးခြင်း၊ မမျှော်လင့်ထားသော အောင်မြင်မှုနှင့် မှားယွင်းသော ပျက်ကွက်မှုတို့ကို စစ်ဆေးသည်။ တကယ့် gateway test နှစ်ခုက
ပြုပြင်ထားသော subscription stream နှင့် identity metadata ကို စစ်ဆေးသည်။ §10 အမိန့်ငါးခုလုံး၏
မှတ်တမ်းတင်ထားသော အောင်မြင်မှုအရေအတွက်များသည် ပြောင်းလဲမှုများပြီးနောက်လည်း မပြောင်းလဲဘဲ ရှိသည်။

buffered listen response များကို ပြုပြင်ခြင်း၊ replica version metadata ထည့်သွင်းခြင်းနှင့်
3.17 HTTP ဘာသာစကား port များတွင် loopback သီးသန့် Origin များကို ခွင့်ပြုခြင်းတို့ကြောင့် canonical baseline သည် 34 မှ 29 သို့ လျော့ကျခဲ့သည်။
။
ကျန်ရှိသည့်အရာတိုင်းကို `not implemented in lesson scope`ဟု အညွှန်းတပ်ထားသည်;
tool နှစ်ခုပါ basket နမူနာတွင် ထို upstream fixture စွမ်းရည်များ မပါဝင်ပါ။
သီးခြားစီအနေဖြင့် reference fixture အပြည့်အစုံသည် server scenario လိုအပ်ချက် 37 ခုလုံးကို baseline မပါဘဲ အောင်မြင်သည်။
ထို fixture ရလဒ်သည် သင်ခန်းစာနမူနာကို အတည်ပြုခြင်း မဟုတ်ပါ။

Pin လုပ်ထားသော `json-schema-ref-no-deref` client mock သည် ရွေးချယ်ထားကြောင်း အတိအလင်း သတ်မှတ်ရသော
အသက်သွင်းမှုစက်ဝန်း အဟောင်းကို လိုအပ်သည်။ ၎င်း၏အောင်မြင်မှုက ဘေးကင်းစွာ `$ref` ကိုင်တွယ်နိုင်ကြောင်းသာ သက်သေပြပြီး July wire
ပံ့ပိုးမှုကို မသက်သေပြပါ။ Driver သည် ထိုခြွင်းချက်ကို အခြား wire အထောက်အထားများနှင့်အတူ မှတ်တမ်းတင်သည်။

## အသစ်ပြင်ဆင်ထားသော ကွာဟချက် matrix

အတန်းတစ်ခုစီတွင် အကျဉ်းချုပ်ပါ နယ်ပယ်ဖော်ပြချက်ကို မပြောင်းလဲဘဲ ထားရှိသည်။ အကျဉ်းချုပ်ရှိ လိုင်းနံပါတ်များသည်
စစ်ဆေးထားသော commit ကို ရည်ညွှန်းသည်။

| Spec နယ်ပယ် | ယခင် | ယခု | အထောက်အထား | ကျန်ရှိသည့်အရာ သို့မဟုတ် ပိတ်ဆို့ချက် |
| --- | --- | --- | --- | --- |
| ခေတ်မီ request envelope နှင့် version အမှားများ | OK | OK | မှတ်ချက်ထည့်ထားသော envelope သည် [ပထမ server](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) စစ်ဆေးမှုများနှင့်အတူ `-32022` ပါဝင်သည် `supported`/`requested` | မရှိ |
| Client သည် အရင်ဆုံး ရှာဖွေသင့်သလား။ | မမှန်ကန် | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) ယခု "ဤ client သည် အရင်ဆုံး ရှာဖွေသည်" ဟု ဖော်ပြပြီး မှန်ကန်သော ပထမ request နှစ်ခုကို ပြသသည်; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) ပို့သည် `tools/list` ဘာသာစကားငါးမျိုးတွင် ပထမဆုံး ခေတ်မီ request အဖြစ် | မရှိ |
| Identity field များနှင့် authentication ကွာခြားချက် | မကိုက်ညီ | OK | [Security](../02-Security/README.md) နှင့် [Core Concepts](../01-CoreConcepts/README.md) တို့က သဘောတူညီသည်: identity သည် SHOULD ဖြစ်ပြီး နမူနာတွင် လိုက်နာသည့် စည်းမျဉ်းဖြစ်သည်။ [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | မရှိ |
| Stdio ကိုက်ညီမှုနှင့် fallback | အပေါ်ယံ | OK | ကြိုတင်သတ်မှတ်ထားသော peer များသည် [သင်ခန်းစာ 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (အဝေးမှ observation ကာကွယ်မှုများပါဝင်သည့် test 25 ခု) နှင့် TypeScript၊ C#, Rust နှင့် Java port များ။ ခွင့်ပြုချက်အမှားများကို fallback နှင့် သီးခြားထားသည် | အဝေးမှ observation များသည် hosted July ပံ့ပိုးမှုကို အတည်မပြုပါ |
| Session မရှိ; server က ထုတ်ပေးသော handle များ | OK | OK | "Claim ticket" ဟူသော အသုံးအနှုန်းကို [3.17](../03-GettingStarted/17-stateless-core/README.md)တွင် အသုံးပြုထားသည်; caller A ၏ handle ကို caller B အတွက် ငြင်းပယ်သည် [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | မရှိ |
| လိုအပ်သော HTTP header များနှင့် အသုံးမပြုတော့သော GET | OK | OK | အနုတ်လက္ခဏာ header အခြေအနေများကို [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)တွင် ပြန်လည်အသုံးပြုထားသည် `test_tools_list_without_mcp_name_passes` | မရှိ |
| စိတ်ကြိုက် parameter mirroring နှင့် gateway မူဝါဒ | အပေါ်ယံ | OK | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md): လျှို့ဝှက်ချက်မပါသော မှတ်ချက်ထည့်ထားသည့် `region`, မှန်ကန်သော/မမှန်ကန်သော မှတ်ချက်များ၊ body မကိုက်ညီမှု; Python (test 44 ခု) နှင့် [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | ရွေးချယ်နိုင်သော APIM မူဝါဒကို တိုက်ရိုက် gateway တွင် အသုံးမချထားပါ (အတည်မပြုရသေး; အခပေးရင်းမြစ်များ မရှိပါ) |
| ပျောက်သွားသော SSE response၊ ပြန်လည်ကြိုးစားမှုများ | အပေါ်ယံ | OK | Gateway ပျောက်သွားသော response test များက (request ID အသစ်တစ်ခုဖြင့် write ကို ထပ်မလုပ်ကြောင်း စစ်ဆေးသည်); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [realtime trace များ](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Realtime trace များတွင် memory အတွင်းရှိ transport များကို အသုံးပြုသည် |
| Subscription များနှင့် request notification များ | အပေါ်ယံ | OK | [သင်ခန်းစာ 3.19](../03-GettingStarted/19-subscriptions/README.md): ack၊ filter၊ subscription ID၊ ချိတ်ဆက်မှုဖြတ်ပြီး ပြန်လည်နားထောင်ခြင်း၊ `test_graceful_close_then_relisten_and_refetch`; [wire recorder](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python သာ |
| Cache field များနှင့် တည်ငြိမ်သော tools အစီအစဉ် | OK | OK | 3.17 စစ်ဆေးမှုများ; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | မရှိ |
| သီးသန့် cache၊ pagination၊ prompt-cache စီးပွားရေးတွက်ချက်မှု | အပေါ်ယံ | OK | [Caching lab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: cold/warm/သက်တမ်းကုန် အရေအတွက်များ၊ သီးခြား cursor များ၊ caller ပြောင်းခြင်း၊ တစ်ကြိမ် `listChanged` invalidation၊ MRTR ကို ဘယ်တော့မှ cache မလုပ်ခြင်း၊ prompt-prefix တည်ငြိမ်မှုကို သီးခြားတိုင်းတာခြင်း); [TypeScript port](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Prompt-prefix တည်ငြိမ်မှုကို provider cache hit များဖြင့်မဟုတ်ဘဲ byte အရေအတွက်ဖြင့် တိုင်းတာသည် |
| အရင်းအမြစ်နှင့် သီးသန့်သတ်မှတ်ထားသော အမှားများ | အဆင်ပြေသည် | အဆင်ပြေသည် | အမှားများအတွက် အမြန်ကိုးကားရန် [2026-07-28 လမ်းညွှန်](../01-CoreConcepts/mcp-2026-07-28.md) တွင် ဖော်ပြထားသည် `-32021`၊ ဆာဗာအဟောင်း `-32002` နှင့် သီးသန့်သတ်မှတ်ထားသော အပိုင်းအခြားကို | မရှိပါ |
| ဖယ်ရှားထားသော နည်းလမ်းများနှင့် အသုံးပြုရန်မသင့်တော့သော Logging | အဆင်ပြေသည် | အဆင်ပြေသည် | ကိုးကားကတ်ရှိ မှတ်တမ်းအဆင့်ဆိုင်ရာ မှတ်ချက်၊ `ping` နှင့် `logging/setLevel` ပြန်ပို့ရန် `404` နှင့် `-32601` တွင် [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | မရှိပါ |
| MCP ချိတ်ဆက်မှုတစ်ဆင့်တွင် trace များ ဆက်လက်ပို့ဆောင်ခြင်း | တစ်ဆင့်သာ | အဆင်ပြေသည် | W3C `traceparent`/`tracestate`/`baggage` gateway စမ်းသပ်မှုများတွင် အတည်ပြုချက်များ၊ လုပ်ငန်းစဉ်နှစ်ခုကို ဖြတ်ကျော်သည့် ဆက်စပ် trace များ [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Exporter backend တစ်ခုမျှ မလုပ်ဆောင်ပါ |
| MRTR နှင့် `resultType` | အဆင်ပြေသည် | အဆင်ပြေသည် | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) မသိသောတန်ဖိုးကို ပယ်ချပြီး “မပါရှိလျှင် အပြည့်အစုံဟု ယူဆသည်” ဆိုသည့် စည်းမျဉ်းကို အရင်ကတည်းက ရှိနေသော peer များအတွက်သာ ကန့်သတ်ထားသည် | မရှိပါ |
| URL မုဒ်ဖြင့် elicitation | တစ်ဆင့်သာ | အဆင်ပြေသည် | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): သတ်မှတ်ထားသော destination အတိအကျ၊ သဘောတူညီချက်၊ ကြိုတင်ရယူခြင်းမရှိ၊ frame များတွင် လျှို့ဝှက်ချက်မပါ၊ ရလဒ်အတွက် ပြန်လည်ကြိုးစားမှု၊ `elicitation/complete`၊ Java နှင့် ကိုက်ညီမှု [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Browser မဖွင့်ပါ၊ destination သည် loopback fixture ဖြစ်သည် |
| Roots/Sampling ကို လိုက်လျောညီထွေမှုဆိုင်ရာ အယူအဆများအဖြစ် | အဆင်ပြေသည် | အဆင်ပြေသည် | [3.14](../03-GettingStarted/14-sampling/README.md) ၎င်း၏ URL နှင့် redirect ကို ဆက်လက်ထားရှိသည်၊ [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) တိကျပြတ်သားသော arguments များကို ဦးစားပေးဖော်ပြသည်၊ [5.6](../05-AdvancedTopics/mcp-sampling/README.md) မှာ “မော်ဒယ်ကို တိုက်ရိုက်ခေါ်ပါ” ဖြစ်သည် | မရှိပါ |
| အထွေထွေ extension ညှိနှိုင်းမှု | တစ်ဆင့်သာ | အဆင်ပြေသည် | extension ပါသောနှင့် မပါသော တူညီသည့် တောင်းဆိုမှု [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) နှင့် [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)၊ EMA က မပံ့ပိုးသည့်အခါ အသုံးပြုမည့် အစားထိုးနည်း | မရှိပါ |
| Extension ထုတ်ပြန်ရေးမူဝါဒ | ခေတ်နောက်ကျနေသည် | အဆင်ပြေသည် | Experimental၊ Beta နှင့် Stable အဆင့်များ၊ package၊ wire နှင့် host အလိုက် ပံ့ပိုးမှု [2026-07-28 လမ်းညွှန်](../01-CoreConcepts/mcp-2026-07-28.md) | မရှိပါ |
| Async Tasks | တစ်ဆင့်သာ | အဆင်ပြေသည် | [Tasks လက်တွေ့ခန်း](../05-AdvancedTopics/mcp-tasks/README.md): ရွေးချယ်ဖွင့်နိုင်ခြင်း၊ ချက်ချင်းလုပ်ဆောင်ခြင်းနှင့် task လုပ်ဆောင်ခြင်း၊ ပြန်လည်စတင်ခြင်း၊ အချိန်ကွာဟမှုကို မမှန်မကန်ထား၍ polling လုပ်ခြင်း၊ `tasks/update`၊ နောက်ဆုံးရလဒ်၊ ပယ်ဖျက်ရန်ရည်ရွယ်ချက်၊ ခေါ်ဆိုသူမှားနေခြင်း၊ Python (စမ်းသပ်မှု 21 ခု) နှင့် C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks သတ်မှတ်ချက်ကို သတ်မှတ်ထားသည့် `ext-tasks@cc9aaac`၊ TypeScript သို့မဟုတ် Rust Tasks လက်တွေ့ခန်းမရှိပါ |
| MCP Apps | အဆင်ပြေသည် | အဆင်ပြေသည် | UI မပါသော host နှင့် နှိုင်းယှဉ်ချက် [3.15](../03-GettingStarted/15-mcp-apps/README.md) | မရှိပါ |
| လုပ်ငန်းသုံး စီမံခန့်ခွဲထားသော auth နှင့် M2M extension | မရှိသေးပါ | အဆင်ပြေသည် | [လုပ်ငန်းသုံး ရွေးချယ်သင်ခန်းစာ](../05-AdvancedTopics/mcp-enterprise-auth/README.md): HTTP transcript ခုနစ်ခု၊ Python (စမ်းသပ်မှု 33 ခု) နှင့် TypeScript (13)၊ သီးခြားပရိသတ်သုံးမျိုး၊ ပရိသတ်မှားနေမှုကို ပယ်ချခြင်းနှင့် မပံ့ပိုးပါက အသုံးပြုမည့် အစားထိုးနည်း | Local issuer များသာဖြစ်သည်- အမှန်တကယ် Entra နှင့် Okta၊ SAML assertion များနှင့် fixture ၏ `server/discover` ကို အတည်မပြုရသေးပါ |
| Skills၊ Server Cards၊ Events | မရှိသေးပါ | အဆင်ပြေသည် | [နှိုင်းယှဉ်မှုစာမျက်နှာ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) အဆင့်နှင့် ရက်စွဲပါရှိပြီး၊ ရွေးချယ်သင်ခန်းစာတစ်ခုကို ကန့်သတ်ထားသည် [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (စမ်းသပ်မှု 17 ခု)၊ ကတ်နှင့် skill စစ်ဆေးမှုများကို [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills များကို host ဘက်တွင်သာ စမ်းသပ်ထားသည် |
| OAuth၊ resource metadata၊ CIMD/DCR | အဆင်ပြေသည် | အဆင်ပြေသည် | မှတ်ပုံတင်မှုအစီအစဉ်ကို ဖော်ပြထားသည် [လုံခြုံရေး](../02-Security/README.md)၊ DCR အစားထိုးနည်း စမ်းသပ်မှုကို ဆက်လက်ထားရှိသည် | မရှိပါ |
| RFC 9207 ရောထွေးမှု စစ်ဆေးချက်များ | အဆင်ပြေသည် | အဆင်ပြေသည် | သင်ခန်းစာတွင် `flow.test.ts` ဖြစ်ရပ်ကို လင့်ခ်ချိတ်ထားပြီး issuer သုံးခုကို အမည်ဖော်ပြထားသည် | မရှိပါ |
| Scopes နှင့် step-up | တစ်ဆင့်သာ | အဆင်ပြေသည် | Scopes များကို ပေါင်းစည်းခြင်း၊ ကန့်သတ်ထားသော ပြန်လည်ကြိုးစားမှုများ၊ ငြင်းဆိုသည့်အခါ ရှိပြီးသားဝင်ရောက်ခွင့်ကို ထိန်းသိမ်းခြင်း- gateway step-up စမ်းသပ်မှုများ | PKCE browser လုပ်ငန်းစဉ်မရှိပါ (အတည်မပြုရသေးပါ) |
| Refresh token များနှင့် path အခြေပြု issuer ရှာဖွေမှု | တစ်ဆင့်သာ | အဆင်ပြေသည် | လုပ်ငန်းသုံး စမ်းသပ်မှုများတွင် path ပါသော issuer ရှာဖွေမှု အစီအစဉ်နှင့် ငြင်းဆိုထားသော refresh token ပါဝင်သည်၊ နှစ်ခုစလုံးက ဝင်ရောက်ခွင့်ကို ပိုမိုကျယ်ပြန့်စေခြင်းမရှိပါ | မရှိပါ |
| Token passthrough၊ deputy၊ SSRF၊ handle ခိုးယူမှု | အဆင်ပြေသည် | အဆင်ပြေသည် | ခေတ်သစ် endpoint များအတွက် “State-handle ခိုးယူအသုံးပြုခြင်း” [လုံခြုံရေး](../02-Security/README.md) | မရှိပါ |
| Tool အဆိပ်သင့်စေမှု၊ ထည့်သွင်းတိုက်ခိုက်ထားသော tool output၊ supply chain | တစ်ဆင့်သာ | အဆင်ပြေသည် | အော့ဖ်လိုင်းစစ်ဆေးမှု [ရှာဖွေတွေ့ရှိမှုနှင့် ယုံကြည်မှုကို ခွဲခြားခြင်း](../06-CommunityContributions/discover-vs-trust/README.md): ဖော်ပြချက်ပြောင်းလဲပါက အသစ်ပြန်လည်အတည်ပြုရန်လိုသည်၊ output ကို ဒေတာအဖြစ်သာ ထားရှိသည်၊ tool ဒီဇိုင်းစစ်ဆေးမှုများ | မရှိပါ |
| Registry/ရှာဖွေတွေ့ရှိမှု/ထုတ်ဝေခြင်း | တစ်ဆင့်သာ | အဆင်ပြေသည် | Local `server.json` ကို သတ်မှတ်ထားသော schema နှင့် တိုက်စစ်အတည်ပြုထားသည်၊ package identity နှင့် namespace ကို ညှိနှိုင်းထားသည်၊ အများပြည်သူသို့ တင်သွင်းခြင်းမရှိပါ | မရှိပါ |
| Inspector၊ contracts နှင့် regression | တစ်ဆင့်သာ | အဆင်ပြေသည် | [`conformance.yml`](../../../.github/workflows/conformance.yml) ယခုအခါ လိုအပ်သော SDK client အခြေအနေ 32 ခုနှင့် fixture-server အခြေအနေ 37 ခု၊ သိမ်းဆည်းထားသော wire မှတ်တမ်းများ၊ အခန်းကဏ္ဍနှစ်ခုလုံးအတွက် မအောင်မြင်မှုအတိအကျဖြစ်စေသော negative control များ ပါဝင်သည်၊ [နောက်ဆက်တွဲရလဒ်များ](#conformance-follow-up-december-5) | စံသတ်မှတ်ထားသော server တွင် စစ်ဆေးချက် 29 ခုကို အမည်တပ်ထားပြီး ဆက်လက်ထိန်းသိမ်းထားသည် `not implemented in lesson scope`၊ fixture ၏ အောင်မြင်သန့်ရှင်းသောရလဒ်က ၎င်းကို အသိအမှတ်ပြုကြောင်း မဆိုလိုပါ။ အထက်ပိုင်းရှိ client mock တစ်ခုကို legacy ဟု အတိအလင်းဖော်ပြထားသည်၊ အချက်အလက်ပေးရန်သာ ရည်ရွယ်သော အခြေအနေခုနစ်ခုကို ဤ driver က မပံ့ပိုးပါ။ Inspector 2.17.0 ကို အတည်မပြုရသေးပါ |
| အရွယ်အစားတိုးချဲ့ခြင်း၊ serverless နှင့် ကုန်ကျစရိတ်/တုံ့ပြန်ချိန် | တစ်ဆင့်သာ | အဆင်ပြေသည် | [Replica နှစ်ခုပါ လက်တွေ့ခန်း](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): သီးခြားလုပ်ငန်းစဉ်များ၊ မျှဝေထားသော store၊ ပြန်လည်အသုံးပြုထားသော replica၊ တုံ့ပြန်ချိန်နှင့် ဆက်စပ် trace များ (စမ်းသပ်မှု 7 ခု) | ACA deployment သည် ရွေးချယ်နိုင်သော သင်ခန်းစာဖြစ်ပြီး မလုပ်ဆောင်ထားပါ (အတည်မပြုရသေးပါ၊ အခကြေးငွေပေးရသည်) |
| Tool ဒီဇိုင်းနှင့် ဖွဲ့စည်းပုံကျသော ရလဒ်များ | တစ်ဆင့်သာ | အဆင်ပြေသည် | [Tool ဒီဇိုင်း](../08-BestPractices/tool-design/README.md) (စမ်းသပ်မှု 37 ခု): array နှင့် scalar output များ၊ schema မအောင်မြင်မှု၊ ကန့်သတ်ထားသော ပေါင်းစပ်လုပ်ဆောင်မှု၊ local သာ `$ref` | မော်ဒယ်၏ tool ရွေးချယ်မှုတွင် တိုက်ရိုက်အသုံးပြုသော မော်ဒယ်မဟုတ်ဘဲ သတ်မှတ်ရလဒ်ပေးသည့် stub ကို အသုံးပြုသည် |
| စာမျက်နှာခွဲခြင်း cursor ဗလာ | အဆင်ပြေသည် | အဆင်ပြေသည် | ဗလာဖြစ်နေသော cursor နှင့် မပါရှိသော cursor ကို သီးခြားစီ စမ်းသပ်ထားသည် [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | မရှိပါ |
| ဘာသာစကားများအကြား ပြောင်းရွှေ့ခြင်း | မကိုက်ညီပါ | အဆင်ပြေသည် | တစ်ခု [မျှဝေထားသော wire transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [ကတ်များ](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ဘာသာစကားတစ်ခုစီအလိုက်၊ [စွမ်းဆောင်ရည်ဇယား](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) နှင့် [ရက်စွဲပါ Learn မှတ်တမ်းများ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) နှင့် မပံ့ပိုးကြောင်း မျှော်မှန်းထားသည့် ခေတ်သစ် probe တစ်ခု | Go နှင့် Ruby သည် ကိုးကားမှတ်စုများသာဖြစ်သည်၊ Foundry တွင် host လုပ်ထားသော revision များကို အတည်မပြုရသေးပါ |
| ပံ့ပိုးသူများအတွက် လမ်းညွှန်ချက်နှင့် အထောက်အထားများ၏ လတ်ဆတ်မှု | ခေတ်နောက်ကျနေသည် | အဆင်ပြေသည် | [AGENTS.md](../AGENTS.md) တွင် 00–12၊ C# 2.4.1 အတန်းနှင့် အစားထိုးသတ်မှတ်မှုကို အတိအလင်းဖော်ပြသည့် စည်းမျဉ်းကို အသုံးပြုထားသည် | မရှိပါ |

## စံသတ်မှတ်ချက်စာရင်းနှင့် လွှမ်းခြုံမှု

| စစ်ဆေးရမည့်အချက် | သင်ခန်းစာ | စမ်းသပ်မှု | ရလဒ် |
| --- | --- | --- | --- |
| M1 Session မရှိပါ၊ handle များသည် ခွင့်ပြုချက်မဟုတ်ပါ | [3.17](../03-GettingStarted/17-stateless-core/README.md), [လုံခြုံရေး](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (ခေါ်ဆိုသူ B က ခေါ်ဆိုသူ A ၏ handle ကို အသုံးပြုခွင့်မရပါ); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | စမ်းသပ်ပြီး |
| M2 initialize မလုပ်ပါ၊ တောင်းဆိုမှုတစ်ခုစီအတွက် `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ပထမဆုံး server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | စမ်းသပ်ပြီး |
| M3 `server/discover`၊ stdio probe စည်းမျဉ်းများ | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) နှင့် port များ | စမ်းသပ်ပြီး |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | စမ်းသပ်ပြီး (Python) |
| M5 မရှိပါ `ping`/`logging/setLevel`၊ တောင်းဆိုမှုတစ်ခုစီအတွက် `logLevel` | [2026-07-28 လမ်းညွှန်](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | စမ်းသပ်ပြီး |
| M6 Tasks ကို ရွေးချယ်ဖွင့်နိုင်သည်၊ ရယူရန်/အပ်ဒိတ်လုပ်ရန်/ပယ်ဖျက်ရန် | [Tasks လက်တွေ့ခန်း](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | စမ်းသပ်ပြီး |
| M7 MRTR `input_required`၊ ID အသစ်၊ ဖုံးကွယ်ထားသော bound state | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | စမ်းသပ်ပြီး |
| M8 `resultType`၊ မသိသောတန်ဖိုးကို ပယ်ချသည်၊ မပါရှိခြင်းကို peer အဟောင်းများအတွက်သာ ခွင့်ပြုသည် | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | စမ်းသပ်ပြီး |
| M9 SSE ပြန်လည်စတင်ခြင်းမရှိပါ၊ ID အသစ်၊ app အဆင့် replay ဘေးကင်းမှု | [Gateway လက်တွေ့ခန်း](../05-AdvancedTopics/mcp-gateway-policy/README.md), [ဘေးတွဲလုပ်ငန်းစဉ်များ](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | စမ်းသပ်ပြီး |
| m1 Extension ညှိနှိုင်းမှု | [Tasks လက်တွေ့ခန်း](../05-AdvancedTopics/mcp-tasks/README.md), [Beta ရွေးချယ်သင်ခန်းစာ](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | စမ်းသပ်ပြီး |
| m2 W3C trace key များ `_meta` | [Gateway လက်တွေ့ခန်း](../05-AdvancedTopics/mcp-gateway-policy/README.md), [replica နှစ်ခု](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | စမ်းသပ်ပြီး |
| m3 အဆုံးအဖြတ်ပေးနိုင်သော `tools/list` အစီအစဉ် | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | စမ်းသပ်ပြီး |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`၊ အထောက်အထားအချက်အလက်များ မဟုတ်ပါ | [Gateway လက်တွေ့ခန်း](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | စမ်းသပ်ပြီး |
| m5 `ttlMs`/`cacheScope`၊ private cache များ၊ TTL သည် polling မဟုတ်ပါ | [Caching လက်တွေ့ခန်း](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | စမ်းသပ်ပြီး |
| m6 ပျောက်နေသော resource `-32602`၊ အဟောင်းကို လက်ခံရန် `-32002` | [2026-07-28 လမ်းညွှန်](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` ကို စမ်းသပ်ထားသည်၊ လက်ခံခြင်း `-32002` ကို သင်ကြားပေးထားသည် (အဟောင်း resource server fixture မရှိပါ) |
| m7 RFC 9207 `iss` | [လုံခြုံရေး](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`၊ လုပ်ငန်းသုံး စမ်းသပ်မှုများ | စမ်းသပ်ပြီး |
| m8 DCR `application_type` | [လုံခြုံရေး](../02-Security/README.md), [လုပ်ငန်းသုံး transcript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR စမ်းသပ်မှု၊ [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | စမ်းသပ်ပြီး |
| m9 Issuer အလိုက် သတ်မှတ်ထားသော အထောက်အထားများ | [လုံခြုံရေး](../02-Security/README.md) | `flow.test.ts`၊ လုပ်ငန်းသုံး Python နှင့် TypeScript စမ်းသပ်မှုများ | စမ်းသပ်ပြီး |
| m10 JSON Schema 2020-12၊ မည်သည့် JSON တန်ဖိုးမဆို၊ ကွန်ရက်မရှိ `$ref`; ကန့်သတ်ထားသော ပေါင်းစပ်ဖွဲ့စည်းမှု | [ကိရိယာဒီဇိုင်း](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 အထွက် schema စမ်းသပ်မှုများ | စမ်းသပ်ပြီး |
| m11 မရှိ `elicitation/complete`; အထိခိုက်မခံသော ထည့်သွင်းချက်အတွက် URL မုဒ် | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | စမ်းသပ်ပြီး |
| m12 အမှားခွဲဝေမှု | [2026-07-28 လမ်းညွှန်](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway၊ `-32021` Tasks၊ `-32022` 3.17 | စမ်းသပ်ပြီး၊ "ဘယ်တော့မှ မထုတ်ပေးရ" `-32002` သို့မဟုတ် `-32042`" ဟု သင်ကြားထားသည် |
| D1 Roots၊ Sampling၊ protocol မှတ်တမ်းတင်ခြင်း | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | အစားထိုးမှုများကို စမ်းသပ်ပြီး၊ `test_advanced.py`တွင် တောင်းဆိုချက်တစ်ခုချင်းစီအလိုက် `logLevel` တွင် [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | အစားထိုးမှုများကို စမ်းသပ်ပြီး၊ 2027-07-28 အရည်အချင်းပြည့်မီမည့်ရက်ကို သင်ကြားထားသော်လည်း ဖယ်ရှားမည်ဟု ကတိပြုထားခြင်းမဟုတ် |
| D2 ယခင် HTTP+SSE | [2026-07-28 လမ်းညွှန်](../01-CoreConcepts/mcp-2026-07-28.md) | Legacy အခြေခံ `404` တွင် `05-AdvancedTopics/tests/conftest.py` | စမ်းသပ်ပြီး |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | မရှိ | လက်ရှိနမူနာတွင် Sampling ပို့ခြင်းမရှိကြောင်း သင်ကြားထားသည် |
| D4 DCR သည် လိုက်ဖက်ညီမှုအတွက်သာ | [လုံခြုံရေး](../02-Security/README.md) | DCR fallback စမ်းသပ်မှုကို ထားရှိထားသည် | စမ်းသပ်ပြီး |
| PR 2710 ကိန်းဂဏန်းကန့်သတ်ချက်များ | [2026-07-28 လမ်းညွှန်](../01-CoreConcepts/mcp-2026-07-28.md) | မရှိ | runtime မျက်နှာပြင်မပါသော schema generator ပြင်ဆင်မှုအဖြစ် သင်ကြားထားသည် |
| SEP-2596 lifecycle၊ SEP-1850 လုပ်ငန်းစဉ် | [2026-07-28 လမ်းညွှန်](../01-CoreConcepts/mcp-2026-07-28.md) | မရှိ | RPC များအဖြစ်မဟုတ်ဘဲ လုပ်ငန်းစဉ်အဖြစ် သင်ကြားထားသည် |
| SEP-2207 refresh token များ | [လုပ်ငန်းသုံး ရွေးချယ်ဘာသာရပ်](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | refresh token စမ်းသပ်မှုကို ငြင်းပယ်ထားသည် | စမ်းသပ်ပြီး |
| SEP-2350 scope စုဆောင်းခြင်း | [Gateway လက်တွေ့လေ့ကျင့်ခန်း](../05-AdvancedTopics/mcp-gateway-policy/README.md) | အဆင့်မြှင့်စမ်းသပ်မှုများ | စမ်းသပ်ပြီး |
| SEP-2351 AS metadata အစီအစဉ် | [လုပ်ငန်းသုံး ရွေးချယ်ဘာသာရပ်](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | လမ်းကြောင်းပါသော issuer စမ်းသပ်မှု | စမ်းသပ်ပြီး |
| PR 2463 စာရင်း = ခွင့်ပြုထားသောအစု၊ ဗလာဖြစ်နိုင်သည် | [2026-07-28 လမ်းညွှန်](../01-CoreConcepts/mcp-2026-07-28.md), [caching လက်တွေ့လေ့ကျင့်ခန်း](../04-PracticalImplementation/caching/README.md) | ခေါ်ဆိုသူပြောင်းခြင်းကို `test_caching.py` | သင်ကြားထားသည်၊ ခေါ်ဆိုသူတစ်ဦးချင်းစီ၏စာရင်းများကို စမ်းသပ်ထားပြီး ခွင့်ပြုထားသောစာရင်း ဗလာဖြစ်ခြင်းကိုတော့ မစမ်းသပ်ထား |
| စာမျက်နှာခွဲခြင်း- ဗလာ cursor၊ scope တစ်ခု၊ jitter/နောက်ဆုတ်စောင့်ဆိုင်းခြင်း | [စာမျက်နှာခွဲခြင်း](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | စမ်းသပ်ပြီး |
| ပယ်ဖျက်ခြင်းနှင့် HTTP framing | [Protocol လုပ်ဆောင်ချက်များ](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` ဗလာ) | စမ်းသပ်ပြီး |
| SSE keep-alive များ၊ `X-Accel-Buffering: no` | [Protocol လုပ်ဆောင်ချက်များ](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | စမ်းသပ်ပြီး |
| stdio သက်တမ်း၊ ပိတ်သိမ်းခြင်း၊ တောင်းဆိုချက် ID များ ထူးခြားမှုရှိခြင်း | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [realtime](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin ပိတ်သည့် စမ်းသပ်မှုများ၊ တောင်းဆိုချက် ID စမ်းသပ်မှုကို [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | စမ်းသပ်ပြီး |
| ဖောင်များတွင် လျှို့ဝှက်ချက်မပါ၊ Roots က အတည်ပြုမထား၊ completion ကို 100 အထိသာ ကန့်သတ်ထားသည် | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | ဘောင်အတွင်း လျှို့ဝှက်ချက်ပါဝင်မှု စမ်းသပ်မှုများကို `test_url_mode.py` | ဖောင်များကို စမ်းသပ်ပြီး၊ 100 ကန့်သတ်ချက်ကို သင်ကြားထားသည် (သင်တန်းနမူနာတွင် completion ကို အကောင်အထည်ဖော်ထားခြင်းမရှိ) |
| SEP-2484 သည် SEP အတွက် သတ်မှတ်ချက်တစ်ခုဖြစ်သည် | [Conformance README](../.github/conformance/README.md) | မရှိ | သင်ကြားထားသည် |
| တိုးချဲ့မှု- Apps (တည်ငြိမ်) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ရှိပြီးသား Apps host ပရောဂျက် | UI မပါသော host နှင့် နှိုင်းယှဉ်၍ သင်ကြားထားသည် |
| တိုးချဲ့မှု- EMA၊ Client Credentials (တည်ငြိမ်) | [လုပ်ငန်းသုံး ရွေးချယ်ဘာသာရပ်](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | စမ်းသပ်ပြီး (ဒေသတွင်း issuer များ) |
| တိုးချဲ့မှု- Tasks (Beta) | [Tasks လက်တွေ့လေ့ကျင့်ခန်း](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` သည် task ID ဖြစ်ပြီး၊ ပယ်ဖျက်ခြင်းသည် ပြီးဆုံးခြင်းမဟုတ် | စမ်းသပ်ပြီး |
| တိုးချဲ့မှု- Skills၊ Server Cards၊ Events (Beta) | [နှိုင်းယှဉ်မှုစာမျက်နှာ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | စမ်းသပ်ပြီး (ရွေးချယ်ဘာသာရပ်) |
| တိုးချဲ့မှု- စမ်းသပ်ဆဲ | [နှိုင်းယှဉ်မှုစာမျက်နှာ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | မရှိ | revision များကို သတ်မှတ်ထားရန်၊ ရွေးချယ်ဘာသာရပ်များတွင်သာ ပါဝင်ရန် သင်ကြားထားသည် |

## ပြောင်းလဲမှုများ၏ အနှစ်ချုပ်

| အကျဉ်းချုပ် အပိုင်း | အကြောင်းအရာ | ပြောင်းလဲသွားသည့်အရာ | ဖိုင်များ | စမ်းသပ်မှုများ | ရလဒ် |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | ကွာဟချက် 1- သီးသန့် caching | အခွင့်ထူးခံနှစ်ဦးပါ cache client၊ တစ်ခု `listChanged` ပယ်ဖျက်မှု၊ MRTR ကို မည်သည့်အခါမျှ cache မလုပ် | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | အောင်မြင် |
| §1, §6.2 | ကွာဟချက် 2- နားထောင်ခြင်းနှင့် ပြန်လည်ရယူခြင်း | ဖမ်းယူထားသော stream နှစ်ခု၊ ပြန်နားထောင်ခြင်းနှင့် operation key ပါသော သင်ခန်းစာ 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | အောင်မြင် |
| §1, §6.3 | ကွာဟချက် 3- တာရှည်ခံသော Tasks | Python နှင့် C ဖြင့် Tasks လက်တွေ့လေ့ကျင့်ခန်း# (2.4.1 Tasks ပက်ကေ့ဂျ်) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | အောင်မြင် |
| §1, §6.5 | ကွာဟချက် 4- gateway | `x-mcp-header` mirroring၊ အထောက်အထားစိစစ်ထားသော policy၊ အဆင့်မြှင့်ခြင်းနှင့် W3C trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44၊ TypeScript 27 | အောင်မြင် |
| §1, §6.7 | ကွာဟချက် 5- migration gate | ဘာသာစကားငါးမျိုးမှ peer များကို မပြောင်းလဲထားသော သင်ခန်းစာ 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | အောင်မြင် |
| §2 | SDK migration ကတ်များ | TypeScript၊ Python၊ C#၊ Rust နှင့် Java ကတ်များ၊ Go/Ruby ရည်ညွှန်းမှတ်စု၊ အဆင့်နှင့် tooling မှတ်စုများ | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | သင်ခန်းစာ 3.20 စမ်းသပ်မှုအစုံ | အောင်မြင် |
| §2, §4 | C# 2.4.1 | regression စမ်းသပ်မှုများပြီးနောက် pin များကို 2.4.0 မှ ရွှေ့ထားပြီး၊ Tasks ပက်ကေ့ဂျ်ကို ထည့်သွင်းထားသည် | `.csproj` modules 03–05 အောက်ရှိ ဖိုင်များ | NuGet စမ်းသပ်မှုအစုံ | အောင်မြင် |
| §3 | ကွာဟချက်ဇယား အတန်းများ | အတန်း 36 ခုလုံးကို ကျန်ရှိမှတ်စုများဖြင့် ယခု OK ဖြစ်ထားသည် | ကြည့်ရန် [ကွာဟချက်ဇယား](#updated-gap-matrix) | ဖော်ပြထားသည့်အတိုင်း | အောင်မြင် |
| §4 | 3.18 အဆင်သင့်ဖြစ်မှု စစ်ဆေးချက် | စစ်ဆေးချက်သည် တကယ့်တုံ့ပြန်မှုကို စောင့်ဆိုင်းသည်၊ assertion များကို ပျော့လျော့မထား | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 လုပ်ဆောင်မှု | အောင်မြင် |
| §4 | Java နှင့် Rust တူညီမှု | Core-only Java 3.17/3.18 fixture များနှင့် Java 3.20 old-peer port၊ Discover ရွေးချယ်မှုပါသော Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven နှင့် Cargo စမ်းသပ်မှုအစုံ | အောင်မြင် |
| §4 | Hosted အသုံးပြုမှုဆိုင်ရာ သတိပြုရန်များ | hosted endpoint ၏ revision ကို အတည်ပြုထားခြင်းမရှိကြောင်း Foundry စာမျက်နှာများတွင် ဖော်ပြထားသည် | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | မရှိ (စာသား) | ပြီးစီး |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | ယခင် navigation အမည်များကို ဖယ်ရှားထားပြီး URL များကို ထိန်းသိမ်းထားသည်၊ lifecycle ဆိုင်ရာဝါကျများကို ပြန်လည်ရေးသားထားသည် | သင်ခန်းစာ README များ | မရှိ (စာသား) | ပြီးစီး |
| §5 | Realtime နှင့် sidecar များ | "နောက်မှ ထပ်မေးပါ"၊ "ပြောင်းလဲသည့်အခါ ပြောပြပါ"၊ "ဘယ်လိုဖြစ်နေကြောင်း ပြောပြပါ" တို့ကို တစ်ခုချင်းစီအတွက် failure trace တစ်ခုဖြင့် ယှဉ်တွဲပြထားသည် | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | အောင်မြင် |
| §6.4 | URL မုဒ် သဘောတူညီချက် | Form နှင့် URL မုဒ်၊ တိကျသော destination၊ သဘောတူညီချက်၊ ကြိုတင်ရယူခြင်းမရှိ၊ ရလဒ်မသိလျှင် ပြန်ကြိုးစားခြင်း | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | အောင်မြင် |
| §6.6 | Discover သည် ယုံကြည်မှု မဟုတ် | Registry၊ Server Cards၊ `server/discover` နှင့် `tools/list` နှိုင်းယှဉ်ထားသည်၊ ဒေသတွင်း `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | အောင်မြင် |
| §6.8 | လုပ်ငန်းသုံး ရွေးချယ်ဘာသာရပ် | အသုံးပြုသူကိုယ်စား လုပ်ဆောင်ခွင့်ပေးခြင်း၊ M2M၊ EMA ID-JAG၊ audience သုံးခု၊ fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33၊ TypeScript 13 | အောင်မြင် |
| §6.9 | Replica နှစ်ခု | သီးခြား process များ၊ မျှဝေထားသော store၊ ပြန်လည်အသုံးပြုထားသော replica၊ latency နှင့် trace များ | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | အောင်မြင်၊ ACA အတည်မပြုရသေး |
| §3 | ကိရိယာဒီဇိုင်း | ဖွဲ့စည်းပုံပါ ရလဒ်များနှင့် schema ဘေးကင်းရေး | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | အောင်မြင် |
| §3 | Beta တိုးချဲ့မှုများ | အဆင့်အလိုက် သတ်မှတ်ထားသော နှိုင်းယှဉ်မှုနှင့် Events ရွေးချယ်ဘာသာရပ်တစ်ခု | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | အောင်မြင် |
| §3, §7 | Conformance gate | Pin လုပ်ထားသော client နှင့် server စမ်းသပ်မှုအစုံ၊ အနုတ်လက္ခဏာထိန်းချုပ်မှုများ၊ streaming/အထောက်အထား/canonical server တွင် origin ပြင်ဆင်ခြင်း | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | client အခြေအနေ 32 ခု၊ fixture-server အခြေအနေ 37 ခု၊ အနုတ်လက္ခဏာထိန်းချုပ်မှုနှစ်ခုလုံးနှင့် gateway regression စမ်းသပ်မှုများ | Fixture များ အမှားမရှိဘဲ အောင်မြင်သည်၊ သင်ခန်းစာနမူနာတွင် သတ်မှတ်ချက်ရှင်းလင်းထားသော အခြေခံစစ်ဆေးချက် 29 ခုကို ဆက်လက်ထိန်းသိမ်းထားသည် |
| §7 နောက်ပိုင်း | ရက်စွဲပါ remote လေ့လာတွေ့ရှိချက်များ | ဇူလိုင်လ discovery probe ငြင်းပယ်ခံရမှုနှင့် သီးခြားရွေးချယ်ထားသော legacy ချိတ်ဆက်မှုက 2025-06-18 ကို ညှိနှိုင်းရရှိမှုကို မှတ်တမ်းတင်ထားသည်၊ အထောက်အထားအချက်အလက် သို့မဟုတ် tool ခေါ်ဆိုမှုများ မပါ | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | ငါးခု `RemoteObservationTests` migration စမ်းသပ်မှု 25 ခုတွင်၊ ဒေသတွင်း peer များနှင့် ထိန်းသိမ်းထားသော frame များသာ | အောင်မြင်၊ ဇူလိုင်လ remote ပံ့ပိုးမှုရှိသည်ဟု အခိုင်အမာမဆို |
| §8 | လွှမ်းခြုံမှု | စစ်ဆေးရန်စာရင်းပါ အချက်တိုင်းကို ချိတ်ဆက်ထားသည် | ကြည့်ရန် [လွှမ်းခြုံမှု](#coverage-of-the-normative-checklist) | ဖော်ပြထားသည့်အတိုင်း | ပြီးစီး |
| §0.7 | ပံ့ပိုးသူအတွက် လမ်းညွှန်ချက် | 00–12 အကျုံးဝင်မှု၊ ရက်စွဲပါ SDK ဇယား၊ အစားထိုးမှုစည်းမျဉ်း | [AGENTS.md](../AGENTS.md), [ပြောင်းလဲမှုမှတ်တမ်း](../changelog.md) | မရှိ (စာသား) | ပြီးစီး |
| §10 | Collection ပြင်ဆင်မှု | အခြေခံ `pytest` module 05 တွင် module စမ်းသပ်မှုအစုံကိုသာ လုပ်ဆောင်သည် | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 ခု အောင်မြင် | အောင်မြင် |

## ပြီးစီးရန် သတ်မှတ်ချက်များ၏ လမ်းပြမြေပုံ

| အဆင့် | ပြီးစီးရန် သတ်မှတ်ချက် | အခြေအနေ |
| --- | --- | --- |
| ယခု | သင်ယူသူ၏ လုပ်ဆောင်မှုလမ်းကြောင်းတွင် အထွေထွေ handshake သို့မဟုတ် ပထမခေါ်ဆိုမှုဆိုင်ရာ အခိုင်အမာဆိုချက် မရှိ | ပြည့်မီသည်- Inspector နှင့် client သင်ခန်းစာများကို ပြန်လည်ရေးသားထားသည်၊ မျှဝေသုံး transcript က ပို့သည် `tools/list` ပထမ |
| ယခု | key များသည် မတူညီသော အခွင့်ထူးခံအုပ်စုများအကြား ကူးလူးသွားပါက cache စမ်းသပ်မှု မအောင်မြင် | ပြည့်မီသည်- `test_caching.py` ခွဲခြားထားမှုနှင့် ခေါ်ဆိုသူပြောင်းလဲမှု စမ်းသပ်မှုများ |
| ယခု | CI တွင် upstream ဗားရှင်း၊ revision နှင့် scenario အတိအကျကို ဖော်ပြထားသည်၊ အနုတ်လက္ခဏာ fixture တစ်ခုကြောင့် job မအောင်မြင်စေသည် | ပြည့်မီသည်- `conformance.yml` ဗားရှင်း၊ revision နှင့် လိုအပ်ချက်အစုံကို pin လုပ်ထားသည်၊ `broken_server.py` မအောင်မြင် `sep-2575`. [GitHub Actions အထောက်အထား](#observed-github-actions) ဖော်ပြထားသော revision တွင် |
| ယခု | .NET patch ကို စစ်ဆေးအကဲဖြတ်ပြီး | ပြည့်မီသည်: 2.4.1 ကို စစ်ဆေးပြီး pin များကို အပ်ဒိတ်လုပ်ထားသည် |
| နောက်တစ်ခု | သီးခြား stream နှစ်ခုကို မှတ်တမ်းတင်ထားသည် | ပြည့်မီသည်: 3.19 wire recorder |
| နောက်တစ်ခု | client ကို ပြန်စတင်သော်လည်း task တစ်ခု ဆက်လက်ရှိနေသည်; opt-in မလုပ်လျှင် Tasks ကို အသုံးမပြုပါ | ပြည့်မီသည်: `test_tasks.py` |
| နောက်တစ်ခု | Header/body တစ်သမတ်တည်းရှိမှုနှင့် identity ကို အတည်ပြုထားသည် | ပြည့်မီသည်: gateway tests |
| နောက်တစ်ခု | မည်သည့် test မဆို production အထောက်အထားများ မလိုအပ်ပါ | local issuer များ၊ loopback peer များနှင့် အေးခဲထားသောဒေတာများကိုသာ အသုံးပြုထားသည် |
| နောက်မှ | cell တစ်ခုစီအတွက် သက်သေ သို့မဟုတ် UNVERIFIED ဖြစ်ရသည့်အကြောင်းပြချက်ပါဝင်သော capability matrix | ပြည့်မီသည်: [capability matrix](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| နောက်မှ | ရက်စွဲပါသော remote လေ့လာတွေ့ရှိချက်များ | အများပြည်သူသုံး Learn endpoint အတွက် ပြည့်မီသည်: [UTC ရက်စွဲပါ frame များနှင့် ပြန်လည်ပြုလုပ်နိုင်မှု](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) မျှော်လင့်ထားသည့် အထောက်အပံ့မရှိသော July probe ကို 2025-06-18 catalog နှင့် သီးခြားခွဲထားသည်။ Foundry နှင့် interactive host များမှာ UNVERIFIED အဖြစ် ရှိနေဆဲဖြစ်သည် |
| နောက်မှ | ထုတ်ဝေပြီးနောက် Beta extension များနှင့် March 2027 ရည်မှန်းချက်ကို ပြန်စစ်ပါ | brief တွင် သတ်မှတ်ထားသည့်အတိုင်း tag ပါသော stable revision ရှိလာသည်အထိ ရွှေ့ဆိုင်းထားသည် |

### အကောင်အထည်ဖော်မှု လက်ခံစစ်ဆေးချက်များကို ပြန်လည်ညှိနှိုင်းထားခြင်း

Now အဆင့် server smoke gate သည် §3 အကြံပြုချက်တစ်ခုလုံး မဟုတ်ပါ။
နောက်ဆက်တွဲတွင် scenario ကို ထည့်သွင်းစဉ်းစားသော SDK client၊ လိုအပ်သော client
scenario 32 ခုလုံး၊ သီးခြား client CI job တစ်ခုနှင့် ထိန်းသိမ်းထားသောရလဒ်များ ပါဝင်သည်။
[ကိုက်ညီမှုဆိုင်ရာ ကန့်သတ်ချက်များ](../.github/conformance/README.md#read-the-results-with-care)
သည် fixture အပြည့်အစုံကို လွှမ်းခြုံမှုနှင့် canonical basket server ကို သီးခြားခွဲထားဆဲဖြစ်ပြီး၊
အထောက်အပံ့မရှိသော အချက်အလက်ပေးရုံ scenario များကို လိုအပ်သည့် failure များမှ သီးခြားခွဲထားသည်။

ယခင်က ဖွင့်ထားဆဲဖြစ်သော အကောင်အထည်ဖော်မှုစာရင်းများကို ၎င်းတို့၏ commit များ
နှင့် လုပ်ဆောင်မှုသက်သေအထောက်အထားများနှင့် တိုက်ဆိုင်စစ်ဆေးထားသည်။ အသုံးပြုသူ၏ တောင်းဆိုချက်အရ
ဘာသာပြန်ခြင်းများကို အလိုအလျောက်ထုတ်လုပ်သောကြောင့် ဘာသာပြန်မှုကို ခြေရာခံခြင်းအား ချန်လှပ်ထားသည်။

## မဆုံးဖြတ်ရသေးသော ဆုံးဖြတ်ချက်များနှင့် မူလသတ်မှတ်ချက်များ

ဤမူလသတ်မှတ်ချက်များကို ထိန်းသိမ်းသူများက အတည်ပြုသင့်သည်။

1. **လိုအပ်သော အပြန်အလှန်လုပ်ဆောင်နိုင်မှု စစ်ဆေးချက်:** Python နှင့် TypeScript။ canonical
   ကိုက်ညီမှု စစ်ဆေးရမည့် ပစ်မှတ်မှာ lesson 3.17 Python server ဖြစ်သည်။
2. **အာမခံထားသော extension များ:** Apps (တည်ငြိမ်) နှင့် Tasks (Beta)။ ကျန်အရာအားလုံးမှာ
   ရွေးချယ်နိုင်သောအရာများဖြစ်သည်။
3. **အခပေး cloud ဖြန့်ချိမှု:** ရွေးချယ်နိုင်သောအရာသာဖြစ်ပြီး အကဲဖြတ်ရလဒ် မဟုတ်ပါ။
4. **cell တိုင်းအတွက် ကတိမပေးထားပါ:** Java ၏ extension ကန့်သတ်ချက်များ၊ host ပေါ်ရှိ
   သတိပြုရန်အချက်နှစ်ခုနှင့် မရှိသေးသော Go module ကို capability matrix တွင် ဖော်ပြထားသည်။
5. **ကိုက်ညီမှုစစ်ဆေးရာတွင် သတ်မှတ်ထားသော version:** brief တွင် v0.1.16 ဟု ဖော်ပြထားသော်လည်း ၎င်းသည် July
   လိုအပ်ချက်များထက် စောနေသည်။ gate တွင် `0.2.0-alpha.12` တွင် `c37eec8` နှင့်အတူ
   `--requirements 2026-07-28`။ ၎င်းကို
   July သတ်မှတ်ချက်များ ပါဝင်သော ပထမဆုံး stable release ဖြင့် အစားထိုးပါ။

### ထိန်းသိမ်းသူများအတွက် မှတ်စုများ

- TypeScript၊ C# နှင့် Rust `Auto` သို့ အစားထိုးကျသွားသည် `initialize` stdio
  `-32010`တစ်ခုပြီးနောက်။ lab များက ထိုအဆင့်လျှော့ချမှုကို ကာကွယ်ပေးသည်; ဤကာကွယ်မှုသည် လက်တွေ့လေ့ကျင့်မှုသာဖြစ်ပြီး
  spec စည်းမျဉ်း မဟုတ်ပါ။ upstream issue တစ်ခုမျှ မတင်ရသေးပါ။
- အတွင်းပိုင်း npm proxy ကို lockfile အချို့၏ `resolved` URL များတွင် တွေ့ရသည်။
- Aspire နှင့် Foundry နမူနာများသည် MCP package အဟောင်းများကို transitive အနေဖြင့် ဆွဲယူနေဆဲဖြစ်သည်။
- `openai==3.61.0` (upstream Dependabot pin တစ်ခု) build စက်၏
  mirror တွင် မရှိခဲ့ပါ; module 05 ၏ CI install ကို local တွင် ပြန်လည်လုပ်ဆောင်၍ မရခဲ့ပါ။
- markdownlint (မူလစည်းမျဉ်းများအရ) အခြေခံ
  commit နှင့် နှိုင်းယှဉ်လျှင် လိုင်းအရှည် (MD013 ဖြစ်ပြီး၊ ရှိပြီးသား အခြေခံအခြေအနေနှင့်) တစ်ခုသော MD034 မှလွဲ၍ စည်းမျဉ်းအသစ် ထိခိုက်မှု မရှိပါ;
  `08-BestPractices/tool-design/README.md`။ ထိုအီးမေးလ်လိပ်စာကို ရည်ရွယ်ချက်ရှိရှိ အလွတ်ထားသည်:
  `test_lesson_readme_lists_every_fixture_request` README တွင်
  fixture request တစ်ခုစီကို မူရင်းအတိုင်း ပါဝင်ကြောင်း စစ်ဆေးသည်။

## UNVERIFIED ဖြစ်သောအရာများ

| အကြောင်းအရာ | အကြောင်းရင်း |
| --- | --- |
| Python 3.13.17 ဖြင့် local Windows တွင် လုပ်ဆောင်မှုများ | local တွင် 3.13.14 ကိုသာ ရရှိနိုင်ခဲ့သည်; တွေ့ရှိထားသော Linux workflow ကို 3.13.17 အတွက် သတ်မှတ်ပြင်ဆင်ထားသည် |
| အများပြည်သူသုံး npm နှင့် PyPI restore များ | restore များတွင် အတွင်းပိုင်း mirror ကို အသုံးပြုခဲ့သည် |
| client gate ၏ အချက်အလက်ပေးရုံ scenario များ | အကောင်အထည်မဖော်ရသေးသော extension ခုနစ်ခု/release ပြီးနောက်ပိုင်း case များကို July အတွက် အမှတ်မတွက်ဘဲ အထောက်အပံ့မရှိဟု ထိန်းသိမ်းထားသည်။ လိုအပ်သော scenario များကို စမ်းသပ်ထားသည် |
| Inspector 2.17.0 | အသုံးပြုသူနှင့် အပြန်အလှန်လုပ်ဆောင်ရသော browser session လိုအပ်သည် |
| APIM policy | အသုံးမပြုထားပါ; အခပေး gateway လိုအပ်မည် |
| ACA replica နှစ်ခုပါသော deployment | အခပေးရွေးချယ်စရာဖြစ်သည် |
| တကယ့် Entra သို့မဟုတ် Okta၊ SAML၊ PKCE browser flow | ရည်ရွယ်ချက်အတိုင်း local issuer များကိုသာ အသုံးပြုထားသည် |
| C compiler လိုအပ်သော local Windows Rust နမူနာများ | local စက်တွင် compiler မရှိပါ; သတ်မှတ်ထားသော revision ရှိ ၎င်းတို့၏ နမူနာ CI job များကို Linux တွင် အောင်မြင်စွာ လုပ်ဆောင်ခဲ့သည် |
| Module 10 AI Toolkit host ပေါင်းစည်းမှု | ၎င်း၏ offline နမူနာ CI job အောင်မြင်ခဲ့သော်လည်း တကယ့် AI Toolkit host ကို စမ်းသပ်ခြင်း မဟုတ်ပါ |
| Foundry hosted revision များနှင့် interactive-host အပြန်အလှန်လုပ်ဆောင်နိုင်မှု | ရက်စွဲပါ remote လေ့လာတွေ့ရှိချက်သည် အများပြည်သူသုံး Learn endpoint နှင့် Python SDK client ကိုသာ လွှမ်းခြုံသည်; tenant endpoint၊ တကယ့်အထောက်အထား၊ Inspector သို့မဟုတ် VS Code ကို အသုံးမပြုခဲ့ပါ |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` တကယ့် peer ထံမှ | suite သည် SDK ကို တိုက်ရိုက်အသုံးပြုသည်; အေးခဲထားသော peer တစ်ခုမျှ ထို error များကို မပို့သောကြောင့် stub transport ဖြင့် ၎င်းတို့ကို လွှမ်းခြုံထားသည် |
| အောက်ပါ Tasks spec `ext-tasks@cc9aaac` | Beta extension ပြောင်းလဲနိုင်သည် |
| TypeScript သို့မဟုတ် Rust Tasks; Rust 3.18; Python မဟုတ်သော subscription များ | brief တွင် လိုအပ်သော ဘာသာစကားများထဲ မပါဝင်ပါ |

## ဘာသာပြန်ခြင်း နောက်ဆက်တွဲ

အသုံးပြုသူ၏ တောင်းဆိုချက်အရ ချန်လှပ်ထားသည်: ဘာသာပြန်ခြင်းများကို အလိုအလျောက်ထုတ်လုပ်သည်။
ဘာသာပြန်ထားသောဖိုင်များ သို့မဟုတ် ဘာသာပြန်ဖွဲ့စည်းမှုကို ပြောင်းလဲထားခြင်း မရှိပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
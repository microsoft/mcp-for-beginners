# پروڈکشن خلا کی رپورٹ: نفاذ کی رپورٹ

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**رپورٹ کی تاریخ:** 2026-12-05.
**مختصر رپورٹ:** "MCP for Beginners: where the current course stops short of production"،
کا آڈٹ کیا گیا `063e064` مستحکم نظرثانی 2026-07-28 کے مطابق۔
**برانچ کی بنیاد:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**دائرۂ کار:** ماڈیولز 00–12، بنیادی دستاویزات اور CI میں انگریزی ماخذ۔
`translations/` یا `translated_images/` کے تحت کوئی فائل تبدیل نہیں کی گئی۔

> [!NOTE]
> یہ رپورٹ ان کھلے خلا سے متعلق بیانات کی جگہ لیتی ہے جو
> [2026-07-28 کی مائیگریشن انوینٹری](mcp-2026-07-28-migration.md) میں موجود ہیں، جہاں دونوں
> میں اختلاف ہے۔ اس انوینٹری کو تاریخ وار آڈٹ ریکارڈ کے طور پر جوں کا توں رکھا گیا ہے۔

## نتائج کو کیسے پڑھیں

**غائب کلائنٹ/سرور گیٹ اب نافذ ہے.** منصوبے سے مطابقت
5 دسمبر کو کی گئی جانچ سے پتا چلا کہ اصل گیٹ صرف سرورز کو جانچتا تھا۔ بعد کی کارروائی میں
تمام 32 مطلوبہ upstream کلائنٹ منظرنامے اور ایک منفی کلائنٹ شامل کیے گئے، جبکہ
شواہد برقرار رکھے گئے۔ تدریسی/فکسچر
کے ذیل میں، میٹرکس کی تمام 36 قطاریں OK ہیں؛ یہ پروڈکشن کے لیے تیاری کی سند نہیں۔ پانچ معیاری
سرور کی ناکامیاں درست کر دی گئیں؛ **29 اب بھی واضح طور پر
سبق کے دائرۂ کار میں نافذ نہیں**.

- **جانچا گیا** کا مطلب ہے کہ چیک اِن شدہ ٹیسٹ اس رویے کو آزماتا ہے اور ذیل کے
  ماحول میں کامیاب رہا۔
- **سکھایا گیا** کا مطلب ہے کہ سبق اصول کی وضاحت کرتا ہے، لیکن کورس کے کسی نمونے میں اس کے لیے
  قابلِ اجرا سطح موجود نہیں۔ وجہ بیان کی گئی ہے۔
- **غیر تصدیق شدہ** کا مطلب ہے ایسا چیک جو نہیں چلایا گیا، اور اس کی وجہ بھی دی گئی ہے۔
- خلا میٹرکس میں OK اسٹیٹس کا مطلب ہے کہ مختصر رپورٹ کی تجویز کردہ کارروائی
  کی گئی اور اس کا فکسچر یا ٹیسٹ کامیاب ہوا۔ یہ کورس میں موجود ہر
  نفاذ کی تصدیق نہیں کرتا۔

## ماحول

| ٹول | استعمال شدہ ورژن | ریپوزٹری کا ہدف |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (بلڈ مشین پر دستیاب نہیں؛ عین پیچ کی تصدیق نہیں ہو سکی) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream مطابقت | `@modelcontextprotocol/conformance@0.2.0-alpha.12` پر `c37eec8` | دیکھیں [مطابقت کا پن](#open-decisions-and-defaults) |

تمام مقامی رنز Windows 11 پر کیے گئے۔ پیکیج بحالی کے لیے اندرونی مرر استعمال کیا گیا، اس لیے
عوامی npm یا PyPI سے بحالی کی تصدیق نہیں ہو سکی۔

اوپر بیان کردہ مقامی ماحول،
[مشاہدہ شدہ GitHub Actions رنز](#observed-github-actions)سے الگ ہے۔
[تاریخ وار دور دراز مشاہدات](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
میں وہی Python کلائنٹ استعمال ہوا، بغیر اسناد یا ٹول کالز کے۔

## دفعہ 10 کی بازتخلیق

| کمانڈ | نتیجہ |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 ٹیسٹ OK، بشمول localhost/127.0.0.1 Origin کی قبولیت اور بیرونی Origin کا رد ہونا |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 ٹیسٹ OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 کامیاب |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 کامیاب |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 کامیاب |

تمام پانچ کمانڈز دور دراز مشاہدے کی تبدیلیوں کے بعد 5 دسمبر کو دوبارہ چلائی گئیں۔
loopback-Origin تبدیلی کے بعد، 3.17 پروٹوکول ٹیسٹ اور دونوں upstream
سرور رنز دوبارہ چلائے گئے: سبق کے سرور میں 29 معلوم، 0 غیر متوقع اور 0 پرانے
بیس لائن چیکس ہیں، جبکہ حوالہ فکسچر تمام 37 مطلوبہ منظرناموں میں
بیس لائن کے بغیر کامیاب ہے۔ توسیعی مائیگریشن سوٹ الگ سے **25 ٹیسٹ،
21 ذیلی ٹیسٹ**; کامیابی سے مکمل ہوئے؛ اس کے پانچ مشاہداتی ٹیسٹ صرف loopback یا منجمد فریم استعمال کرتے ہیں۔

3.18 HTTP تیاری کی جانچ اب پہلی سرد رن پر ٹائم آؤٹ نہیں ہوتی۔ درستگی
میں ہے [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
کسی دعوے کو کمزور نہیں کیا گیا۔

### نمونہ CI اور زبان کے سوٹس

نمونہ رنر [`samples_ci.py`](../../../.github/scripts/samples_ci.py)ہے، جسے
کے ذریعے چلایا جاتا ہے [`samples.json`](../../../.github/samples.json)۔ اس کے اپنے یونٹ ٹیسٹ کامیاب ہیں (55 OK،
بشمول دور دراز کیپچر تبدیل ہونے پر آف لائن مائیگریشن سوٹ کے انتخاب کے).
یہ فی سوٹ نتائج ہیں، پورے کورس کی کامیابی کی شرح نہیں۔

| ایکوسسٹم | نتیجہ | نہیں چلایا گیا، اور وجہ |
| --- | --- | --- |
| npm (TypeScript) | کامیاب | کوئی نہیں |
| pip (Python) | کامیاب | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` غیر تصدیق شدہ (اس کے لیے AI Toolkit میزبان درکار ہے)۔ ماڈیول 05 کی سوٹ کمانڈ کامیاب ہوتی ہے (33 کامیاب)، لیکن اس کی CI تنصیب کی تصدیق نہیں ہو سکی کیونکہ مرر پیچھے ہے `openai==3.61.0`، ایک upstream Dependabot پن |
| NuGet (.NET) | کامیاب | کوئی نہیں |
| Maven (Java) | کامیاب | کوئی نہیں |
| Cargo (Rust) | کامیاب | `03-llm-client` اور `06-http-streaming` HTTP سرور کے لیے C کمپائلر درکار ہے `ring`/`aws-lc-sys`؛ اس مشین پر تصدیق نہیں ہو سکی |
| Upstream مطابقت | بعد کی مقامی رنز: کلائنٹ کے 32 مطلوبہ منظرنامے کامیاب (402 چیکس)؛ فکسچر سرور کے 37 مطلوبہ منظرنامے کامیاب؛ دونوں منفی کنٹرولز عین توقع کے مطابق ناکام؛ معیاری سرور میں 29 معلوم، 0 غیر متوقع، 0 پرانی ناکامیاں | اس سے پہلے کے GitHub Actions `def2bac38` میں صرف سرورز اور 34 معیاری ناکامیاں شامل تھیں؛ یہ بعد کی کارروائی کی توثیق نہیں کرتا |

ایک سادہ `pytest` میں `05-AdvancedTopics` لیب فولڈرز جمع کرنے کے لیے
کو `client.py` اور `server.py` نام ایک جیسے ہیں۔
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) اب اس کی حد مقرر کرتا ہے
ماڈیول سوٹ تک، جو CI کمانڈ سے مطابقت رکھتا ہے۔ لیبز اپنی
`unittest` کمانڈز برقرار رکھتی ہیں۔

### مشاہدہ شدہ GitHub Actions

مطابقت کا [رن](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
کامیابی سے مکمل ہوا **2026-12-05 کو 01:58:02 UTC پر** کے لیے
`def2bac38bfe60a1c4e59e6d28f708eaef134846`۔ اس کے لاگز میں یہ دکھائی دیتا ہے:

- معیاری سرور: بیس لائن میں 34 معلوم ناکامیاں، 0 غیر متوقع، 0 پرانی۔
- فکسچر سرور: کوئی مطلوبہ چیک ناکام نہیں ہوا۔
- منفی فکسچر: عین متوقع تین ورژن چیکس پر exit 1۔

اسی [نمونہ CI رن](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
نے اسی نظرثانی کے لیے کامیابی سے تکمیل کی **2026-12-05 کو 02:08:12 UTC پر**:
تمام **58 جابز** کامیاب ہوئیں (انتخاب کے علاوہ 57 نمونہ جابز)۔ اس میں شامل ہیں
TypeScript auth ٹیسٹ، wire ڈرائیورز، Python/.NET معاہدے اور Java/سوٹس۔
ورک فلو اس پر چلا `ubuntu-24.04`؛ سبق 3.20 کی پانچ لسانی جابز، جن میں
نئے آف لائن دور دراز مشاہداتی ٹیسٹ شامل ہیں، کامیاب ہوئیں۔ یہ ورک فلو جابز کے
نتائج ہیں، پورے کورس کے ٹیسٹ کیسز کی کامیابی کی شرح نہیں۔

یہ رنز سابقہ شواہد کی جگہ لیتے ہیں جو `da9ffd081`میں تھے، بشمول رپورٹ کی
پہلے کی زیرِ التوا Linux تصدیق سے متعلق وضاحت۔ یہ صرف بیان کردہ نظرثانی کی توثیق کرتے ہیں؛
نہ قطار میں موجود جاب، نہ ہی کسی پرانی نظرثانی کی کامیابی نئے commit کی تصدیق کرتی ہے۔

### مطابقت کی مزید جانچ، 5 دسمبر

نیا [کلائنٹ گیٹ](../.github/conformance/README.md#sdk-client-and-negative-client)
کی کوئی ناکامی بیس لائن نہیں۔ تمام 32 مطلوبہ منظرنامے کامیاب ہیں، بشمول
issuer-negative کیسز، scope step-up، میٹاڈیٹا، header mirroring اور MRTR۔
مزید سات معلوماتی منظرنامے واضح طور پر اس
ڈرائیور کے لیے غیر معاون ہیں، اور ان کی upstream ناکامیاں الگ سے محفوظ ہیں۔

غائب میٹاڈیٹا والا کلائنٹ صرف
`request-metadata:sep-2575-client-populates-meta`ناکام ہوتا ہے۔ رنر کے سات ٹیسٹ
غائب نتائج، غیر متوقع کامیابیوں اور غلط ناکامیوں کا احاطہ کرتے ہیں۔ حقیقی گیٹ وے کے دو ٹیسٹ
درست کیے گئے subscription stream اور identity metadata کا احاطہ کرتے ہیں۔ دفعہ 10 کی پانچوں
کمانڈز تبدیلیوں کے بعد اپنے درج شدہ کامیاب نتائج برقرار رکھتی ہیں۔

بفر شدہ listen جوابات درست کرنے، replica ورژن میٹاڈیٹا شامل کرنے، اور
3.17 کے HTTP زبانوں والے ports میں صرف loopback Origins کی اجازت دینے کے بعد معیاری بیس لائن 34 سے گھٹ کر 29 رہ گئی۔
۔
ہر باقی اندراج پر `not implemented in lesson scope`کا لیبل ہے؛
دو ٹول والی ٹوکری کا نمونہ ان upstream فکسچر صلاحیتوں کو ظاہر نہیں کرتا۔
الگ سے، مکمل حوالہ فکسچر بغیر بیس لائن کے سرور کے تمام 37 مطلوبہ منظرناموں میں کامیاب ہے۔
فکسچر کا یہ نتیجہ سبق کے نمونے کی تصدیق نہیں کرتا۔

پن کیا گیا `json-schema-ref-no-deref` کلائنٹ موک کے لیے واضح طور پر
منتخب کردہ پرانا lifecycle درکار ہے۔ اس کی کامیابی محفوظ `$ref` ہینڈلنگ ثابت کرتی ہے، جولائی کے wire
سپورٹ کو نہیں۔ ڈرائیور اس استثنا کو اپنے دوسرے wire شواہد کے ساتھ درج کرتا ہے۔

## تازہ کردہ خلا میٹرکس

ہر قطار میں متعلقہ شعبے کے لیے مختصر رپورٹ کی عبارت برقرار ہے۔ مختصر رپورٹ میں سطر نمبرز
آڈٹ شدہ commit کا حوالہ دیتے ہیں۔

| تفصیلی شعبہ | پہلے | اب | شواہد | باقی مسئلہ یا رکاوٹ |
| --- | --- | --- | --- | --- |
| جدید درخواست کا لفافہ اور ورژن کی خرابیاں | OK | OK | تشریح شدہ لفافہ [پہلے سرور میں](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) چیکس `-32022` کے ساتھ `supported`/`requested` | کوئی نہیں |
| کیا کلائنٹ کو پہلے دریافت کرنا چاہیے؟ | غلط | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) اب کہتا ہے "یہ کلائنٹ پہلے دریافت کرتا ہے" اور شروع کی دو درست درخواستیں دکھاتا ہے؛ [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) پانچ زبانوں میں پہلی جدید درخواست کے طور پر بھیجتا ہے `tools/list` ۔ | کوئی نہیں |
| شناختی فیلڈز اور توثیق کے درمیان فرق | غیر یکساں | OK | [Security](../02-Security/README.md) اور [Core Concepts](../01-CoreConcepts/README.md) متفق ہیں: شناخت SHOULD ہے اور نمونے میں ایک رواج ہے۔ [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | کوئی نہیں |
| Stdio مطابقت اور متبادل طریقۂ کار | سطحی | OK | منجمد peers [سبق 3.20 میں](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 ٹیسٹ، بشمول دور دراز مشاہدے کے حفاظتی اقدامات) اور TypeScript، C#، Rust اور Java ports۔ اجازت کی خرابیاں متبادل طریقۂ کار سے الگ رکھی گئی ہیں | دور دراز مشاہدات میزبان پر جولائی کی سپورٹ کی تصدیق نہیں کرتے |
| کوئی سیشن نہیں؛ سرور کے جاری کردہ ہینڈلز | OK | OK | "Claim ticket" کی عبارت [3.17](../03-GettingStarted/17-stateless-core/README.md)میں؛ caller A کا ہینڈل caller B کے لیے مسترد [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | کوئی نہیں |
| مطلوبہ HTTP ہیڈرز اور متروک GET | OK | OK | منفی header کیسز دوبارہ استعمال کیے گئے [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)میں، بشمول `test_tools_list_without_mcp_name_passes` | کوئی نہیں |
| حسبِ ضرورت پیرامیٹر mirroring اور gateway پالیسی | سطحی | OK | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md): غیر خفیہ تشریح شدہ `region`، درست/غلط annotations، body mismatch؛ Python (44 ٹیسٹ) اور [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | اختیاری APIM پالیسی کسی لائیو gateway پر لاگو نہیں کی گئی (تصدیق نہیں ہو سکی؛ کوئی بامعاوضہ وسائل نہیں) |
| SSE جواب ضائع ہونا، دوبارہ کوششیں | سطحی | OK | Gateway کے جواب ضائع کرنے کے ٹیسٹ (نئی درخواست ID لکھائی کو دوبارہ نہیں دہراتی); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [حقیقی وقت کے ٹریسز](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | حقیقی وقت کے ٹریسز اِن میموری ٹرانسپورٹس استعمال کرتے ہیں |
| Subscriptions اور درخواست کی notifications کا فرق | سطحی | OK | [سبق 3.19](../03-GettingStarted/19-subscriptions/README.md): تصدیق، فلٹر، subscription ID، منقطع کرنا اور دوبارہ سننا، `test_graceful_close_then_relisten_and_refetch`; [wire ریکارڈر](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | صرف Python |
| کیش فیلڈز اور ٹولز کی مستحکم ترتیب | OK | OK | 3.17 چیکس؛ [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | کوئی نہیں |
| نجی کیش، صفحہ بندی، prompt-cache کی لاگت | سطحی | OK | [Caching lab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: سرد/گرم/میعاد ختم ہونے کے شمار، الگ الگ cursors، caller کی تبدیلی، ایک `listChanged` invalidtion، MRTR کبھی کیش نہیں ہوتا، prompt-prefix کا استحکام الگ سے ناپا گیا); [TypeScript port](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Prompt-prefix کا استحکام bytes میں ناپا جاتا ہے، provider کے cache hits میں نہیں |
| وسائل اور محفوظ شدہ غلطیاں | درست | درست | میں غلطیوں کا فوری حوالہ [2026-07-28 کی گائیڈ](../01-CoreConcepts/mcp-2026-07-28.md) احاطہ کرتا ہے `-32021`, پرانے سرور `-32002` اور محفوظ شدہ حد | کوئی نہیں |
| ہٹائے گئے طریقے اور فرسودہ Logging | درست | درست | حوالہ کارڈ پر لاگ کی سطح کا نوٹ؛ `ping` اور `logging/setLevel` واپسی `404` کے ساتھ `-32601` میں [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | کوئی نہیں |
| MCP ہاپ پر ٹریس کی ترسیل | سطحی | درست | W3C `traceparent`/`tracestate`/`baggage` گیٹ وے ٹیسٹس میں assertions؛ دو عملوں کے درمیان باہم مربوط ٹریس [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | کوئی exporter بیک اینڈ نہیں چلایا جاتا |
| MRTR اور `resultType` | درست | درست | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) نامعلوم قدر کو مسترد کرتا ہے اور "غیر موجود کا مطلب مکمل ہے" کو پہلے کے peers تک محدود رکھتا ہے | کوئی نہیں |
| URL موڈ elicitation | سطحی | درست | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): عین منزل، رضامندی، پہلے سے کوئی fetch نہیں، frames میں کوئی راز نہیں، نتیجے کے لیے دوبارہ کوشش، کوئی `elicitation/complete`؛ Java کی برابری [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | کوئی براؤزر نہیں کھولا جاتا؛ منزل loopback fixture ہے |
| Roots/مطابقت کے تصورات کے طور پر Sampling | درست | درست | [3.14](../03-GettingStarted/14-sampling/README.md) اس کا URL اور redirect برقرار رکھتا ہے؛ [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) واضح دلائل کو مقدم رکھتا ہے؛ [5.6](../05-AdvancedTopics/mcp-sampling/README.md) "براہ راست ماڈل کو کال کریں" ہے | کوئی نہیں |
| عمومی توسیع کی گفت و شنید | سطحی | درست | اسی درخواست میں، توسیع کے ساتھ اور اس کے بغیر، [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) اور [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)؛ EMA کا عدم معاونت والا متبادل | کوئی نہیں |
| توسیع کے اجرا کی پالیسی | پرانا | درست | تجرباتی، Beta اور Stable، نیز پیکیج بمقابلہ wire بمقابلہ host کی معاونت، [2026-07-28 کی گائیڈ](../01-CoreConcepts/mcp-2026-07-28.md) | کوئی نہیں |
| Async Tasks | سطحی | درست | [Tasks لیب](../05-AdvancedTopics/mcp-tasks/README.md): رضاکارانہ شمولیت، فوری بمقابلہ task، دوبارہ آغاز، وقفے میں بے قاعدگی کے ساتھ polling، `tasks/update`, آخری نتیجہ، منسوخی کا ارادہ، غلط caller؛ Python (21 ٹیسٹس) اور C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks کی spec مقفل ہے `ext-tasks@cc9aaac`؛ کوئی TypeScript یا Rust Tasks لیب نہیں |
| MCP Apps | درست | درست | UI کے بغیر host کا موازنہ [3.15](../03-GettingStarted/15-mcp-apps/README.md) | کوئی نہیں |
| انٹرپرائز کے زیر انتظام auth اور M2M توسیع | غائب | درست | [انٹرپرائز اختیاری مشق](../05-AdvancedTopics/mcp-enterprise-auth/README.md): سات HTTP transcripts، Python (33 ٹیسٹس) اور TypeScript (13)؛ تین الگ سامعین، غلط سامعین کو مسترد کرنا، اور عدم معاونت کا متبادل | صرف مقامی issuers: حقیقی Entra اور Okta، SAML assertions اور fixture کے `server/discover` غیر تصدیق شدہ ہیں |
| Skills، Server Cards، Events | غائب | درست | [موازنہ صفحہ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) مرحلے اور تاریخ کے ساتھ؛ ایک محدود اختیاری مشق [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 ٹیسٹس)؛ کارڈ اور skill کی جانچ [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills کی جانچ صرف host پر ہوتی ہے |
| OAuth، resource metadata، CIMD/DCR | درست | درست | رجسٹریشن کی ترتیب بیان کی گئی ہے [سیکیورٹی](../02-Security/README.md)؛ DCR کا متبادل ٹیسٹ برقرار رکھا گیا ہے | کوئی نہیں |
| RFC 9207 کے mix-up چیکس | درست | درست | سبق اس `flow.test.ts` کیس کا لنک دیتا ہے اور تین issuers کے نام بتاتا ہے | کوئی نہیں |
| Scopes اور step-up | سطحی | درست | Scopes کا مجموعہ، محدود دوبارہ کوششیں، انکار پر موجودہ رسائی برقرار: گیٹ وے کے step-up ٹیسٹس | کوئی PKCE براؤزر فلو نہیں (غیر تصدیق شدہ) |
| Refresh tokens اور راستے پر مبنی issuer کی دریافت | سطحی | درست | انٹرپرائز ٹیسٹس میں راستے والے issuer کی دریافت کی ترتیب اور مسترد کردہ refresh token؛ ان میں سے کوئی بھی رسائی کو وسیع نہیں کرتا | کوئی نہیں |
| Token passthrough، deputy، SSRF، handle کی چوری | درست | درست | جدید endpoints کے لیے "State-handle hijacking" [سیکیورٹی](../02-Security/README.md) | کوئی نہیں |
| Tool poisoning، داخل کردہ tool output، سپلائی چین | سطحی | درست | آف لائن گیٹ [دریافت بمقابلہ اعتماد](../06-CommunityContributions/discover-vs-trust/README.md): تبدیل شدہ وضاحت کے لیے نئی منظوری درکار ہے، output ڈیٹا ہی رہتا ہے؛ tool-design چیکس | کوئی نہیں |
| رجسٹری/دریافت/اشاعت | سطحی | درست | مقامی `server.json` مقفل schema کے مطابق توثیق شدہ؛ پیکیج کی شناخت اور namespace میں مطابقت؛ کوئی عوامی جمع آوری نہیں | کوئی نہیں |
| Inspector، معاہدے اور رجعت | سطحی | درست | [`conformance.yml`](../../../.github/workflows/conformance.yml) اب اس میں SDK کلائنٹ کے 32 لازمی منظرنامے اور fixture-server کے 37 لازمی منظرنامے، محفوظ شدہ wire ریکارڈز، اور دونوں کرداروں کے لیے ناکامی کی عین صورت کے منفی کنٹرول شامل ہیں؛ [بعد کے نتائج](#conformance-follow-up-december-5) | مستند سرور پر 29 ایسے چیکس برقرار ہیں جن پر یہ لیبل لگا ہے `not implemented in lesson scope`؛ fixture کا صاف نتیجہ اس کی تصدیق نہیں کرتا۔ ایک upstream کلائنٹ mock کو واضح طور پر legacy قرار دیا گیا ہے؛ معلوماتی نوعیت کے سات منظرنامے اس driver سے معاونت یافتہ نہیں۔ Inspector 2.17.0 غیر تصدیق شدہ ہے |
| اسکیل آؤٹ، سرورلیس اور لاگت/تاخیر | سطحی | درست | [دو replica والی لیب](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): الگ عمل، مشترکہ store، دوبارہ استعمال کیا گیا replica، تاخیر اور باہم مربوط ٹریس (7 ٹیسٹس) | ACA تعیناتی اختیاری مشق ہے، چلائی نہیں گئی (غیر تصدیق شدہ؛ بامعاوضہ) |
| Tool ڈیزائن اور منظم نتائج | سطحی | درست | [Tool ڈیزائن](../08-BestPractices/tool-design/README.md) (37 ٹیسٹس): array اور scalar outputs، schema کی ناکامی، محدود ترکیب، صرف مقامی `$ref` | ماڈل کا tool انتخاب براہ راست ماڈل کے بجائے deterministic stub استعمال کرتا ہے |
| خالی pagination cursor | درست | درست | خالی اور غیر درج cursors کی الگ الگ جانچ کی گئی ہے [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | کوئی نہیں |
| زبانوں کے درمیان منتقلی | غیر مطابقت پذیر | درست | ایک [مشترکہ wire transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [کارڈز](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ہر زبان کے لیے؛ [صلاحیتوں کا میٹرکس](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) کے ساتھ [تاریخ والے Learn captures](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) اور جدید probe کا متوقع عدم تعاون | Go اور Ruby صرف حوالہ جاتی نوٹس ہیں؛ Foundry کے میزبانی شدہ revisions غیر تصدیق شدہ ہیں |
| معاونین کے لیے رہنمائی اور شواہد کی تازگی | پرانا | درست | [AGENTS.md](../AGENTS.md) میں 00–12، C کا# 2.4.1 قطار اور واضح supersession قاعدہ استعمال کرتا ہے | کوئی نہیں |

## معیاری چیک لسٹ کی کوریج

| چیک لسٹ کا آئٹم | سبق | ٹیسٹ | نتیجہ |
| --- | --- | --- | --- |
| M1 کوئی sessions نہیں؛ handles اجازت نہیں ہوتے | [3.17](../03-GettingStarted/17-stateless-core/README.md), [سیکیورٹی](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (caller B کو caller A کا handle استعمال کرنے سے روکا گیا); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | جانچا گیا |
| M2 کوئی initialize نہیں؛ فی درخواست `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [پہلا سرور](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | جانچا گیا |
| M3 `server/discover`؛ stdio probe کے قواعد | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) اور ports | جانچا گیا |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | جانچا گیا (Python) |
| M5 نہیں `ping`/`logging/setLevel`؛ فی درخواست `logLevel` | [2026-07-28 کی گائیڈ](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | جانچا گیا |
| M6 Tasks رضاکارانہ؛ حاصل کریں/اپ ڈیٹ/منسوخ کریں | [Tasks لیب](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | جانچا گیا |
| M7 MRTR `input_required`، نئی ID، مخفی محدود state | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | جانچا گیا |
| M8 `resultType`؛ نامعلوم کو مسترد کیا جاتا ہے؛ غیر موجود صرف پرانے peers کے لیے | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | جانچا گیا |
| M9 کوئی SSE resumption نہیں؛ نئی ID؛ ایپ کی سطح پر replay سے تحفظ | [گیٹ وے لیب](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | جانچا گیا |
| m1 توسیع کی گفت و شنید | [Tasks لیب](../05-AdvancedTopics/mcp-tasks/README.md), [Beta اختیاری مشق](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | جانچا گیا |
| m2 میں W3C trace keys `_meta` | [گیٹ وے لیب](../05-AdvancedTopics/mcp-gateway-policy/README.md), [دو replicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | جانچا گیا |
| m3 Deterministic `tools/list` ترتیب | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | جانچا گیا |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`؛ اسناد نہیں | [گیٹ وے لیب](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | جانچا گیا |
| m5 `ttlMs`/`cacheScope`؛ نجی caches؛ TTL کا مطلب polling نہیں | [Caching لیب](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | جانچا گیا |
| m6 غائب resource `-32602`؛ پرانا قبول کریں `-32002` | [2026-07-28 کی گائیڈ](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` جانچا گیا؛ قبول کرنا `-32002` سکھایا جاتا ہے (پرانے resource server کا کوئی fixture نہیں) |
| m7 RFC 9207 `iss` | [سیکیورٹی](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`؛ انٹرپرائز ٹیسٹس | جانچا گیا |
| m8 DCR `application_type` | [سیکیورٹی](../02-Security/README.md), [انٹرپرائز transcript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR ٹیسٹ؛ [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | جانچا گیا |
| m9 اسناد کی کلید issuer کے مطابق ہے | [سیکیورٹی](../02-Security/README.md) | `flow.test.ts`؛ انٹرپرائز Python اور TypeScript ٹیسٹس | جانچا گیا |
| m10 JSON Schema 2020-12؛ کوئی بھی JSON قدر؛ نیٹ ورک نہیں `$ref`؛ محدود ترکیب | [ٹول ڈیزائن](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)؛ 3.20 آؤٹ پٹ-اسکیما ٹیسٹ | آزمایا گیا |
| m11 نہیں `elicitation/complete`؛ حساس ان پٹ کے لیے URL موڈ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | آزمایا گیا |
| m12 خرابیوں کی تقسیم | [2026-07-28 رہنما](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` گیٹ وے، `-32021` کام، `-32022` 3.17 | آزمایا گیا؛ "کبھی خارج نہ کریں `-32002` یا `-32042`" سکھایا جاتا ہے |
| D1 جڑیں، سیمپلنگ، پروٹوکول لاگنگ | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | تبدیلیوں کی جانچ کی گئی: میں واضح ہینڈل سے انکار `test_advanced.py`؛ فی درخواست `logLevel` میں [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | متبادل آزمائے گئے؛ 2027-07-28 کی اہلیت کی تاریخ سکھائی جاتی ہے، اسے ہٹانے کا وعدہ نہیں کیا جاتا |
| D2 پرانا HTTP+SSE | [2026-07-28 رہنما](../01-CoreConcepts/mcp-2026-07-28.md) | پرانا سادہ `404` میں `05-AdvancedTopics/tests/conftest.py` | آزمایا گیا |
| D3 سیمپلنگ `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | کوئی نہیں | سکھایا جاتا ہے: موجودہ کوئی نمونہ Sampling نہیں بھیجتا |
| D4 صرف DCR مطابقت | [سیکیورٹی](../02-Security/README.md) | DCR فال بیک ٹیسٹ برقرار رکھا گیا | آزمایا گیا |
| PR 2710 عددی حدود | [2026-07-28 رہنما](../01-CoreConcepts/mcp-2026-07-28.md) | کوئی نہیں | سکھایا جاتا ہے: اسکیما جنریٹر کی ایسی اصلاح جس کا رن ٹائم پر کوئی اثر نہیں |
| SEP-2596 لائف سائیکل، SEP-1850 عمل | [2026-07-28 رہنما](../01-CoreConcepts/mcp-2026-07-28.md) | کوئی نہیں | RPCs کے بجائے عمل کے طور پر سکھایا جاتا ہے |
| SEP-2207 ریفریش ٹوکنز | [انٹرپرائز اختیاری مضمون](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | ریفریش ٹوکن کا ٹیسٹ مسترد کیا گیا | آزمایا گیا |
| SEP-2350 اسکوپ کا جمع ہونا | [گیٹ وے لیب](../05-AdvancedTopics/mcp-gateway-policy/README.md) | مرحلہ وار تصدیقی ٹیسٹ | آزمایا گیا |
| SEP-2351 AS میٹاڈیٹا کی ترتیب | [انٹرپرائز اختیاری مضمون](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | پاتھ والا جاری کنندہ ٹیسٹ | آزمایا گیا |
| PR 2463 فہرست = مجاز سیٹ، خالی بھی ہو سکتی ہے | [2026-07-28 رہنما](../01-CoreConcepts/mcp-2026-07-28.md), [کیشنگ لیب](../04-PracticalImplementation/caching/README.md) | کالر کی تبدیلی `test_caching.py` | سکھایا جاتا ہے؛ فی کالر فہرستوں کی مشق ہوتی ہے، خالی مجاز فہرست کی نہیں |
| صفحہ بندی: خالی کرسر، ایک اسکوپ، جیٹر/بیک آف | [صفحہ بندی](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | آزمایا گیا |
| منسوخی اور HTTP فریمنگ | [پروٹوکول خصوصیات](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` خالی) | آزمایا گیا |
| SSE کنکشن برقرار رکھنے کے پیغامات، `X-Accel-Buffering: no` | [پروٹوکول خصوصیات](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | آزمایا گیا |
| stdio لائف ٹائم، شٹ ڈاؤن، درخواست-ID کی انفرادیت | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [ریئل ٹائم](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin بند ہونے کے ٹیسٹ؛ درخواست-ID ٹیسٹ [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | آزمایا گیا |
| فارمز میں کوئی خفیہ معلومات نہیں؛ Roots نفاذ نہیں کرتے؛ completions کی حد 100 ہے | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | فریم کے اندر خفیہ معلومات کے ٹیسٹ `test_url_mode.py` | فارمز آزمائے گئے؛ 100 کی حد سکھائی جاتی ہے (کورس کا کوئی نمونہ completion نافذ نہیں کرتا) |
| SEP-2484 ایک SEP گیٹ ہے | [مطابقت README](../.github/conformance/README.md) | کوئی نہیں | سکھایا جاتا ہے |
| ایکسٹینشن: Apps (مستحکم) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | موجودہ Apps ہوسٹ پروجیکٹ | UI کے بغیر ہوسٹ سے موازنہ کرتے ہوئے سکھایا جاتا ہے |
| ایکسٹینشن: EMA، Client Credentials (مستحکم) | [انٹرپرائز اختیاری مضمون](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | آزمایا گیا (مقامی جاری کنندگان) |
| ایکسٹینشن: Tasks (بیٹا) | [Tasks لیب](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` ٹاسک ID ہے؛ منسوخی تکمیل نہیں | آزمایا گیا |
| ایکسٹینشن: Skills، Server Cards، Events (بیٹا) | [موازنہ صفحہ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | آزمایا گیا (اختیاری مضمون) |
| ایکسٹینشن: تجرباتی | [موازنہ صفحہ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | کوئی نہیں | سکھایا جاتا ہے: نظرثانیوں کو پن کریں، صرف اختیاری مضامین |

## تبدیلیوں کا خلاصہ

| مختصر سیکشن | آئٹم | کیا بدلا | فائلیں | ٹیسٹ | نتیجہ |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | خلا 1: نجی کیشنگ | دو پرنسپل والا کیش کلائنٹ؛ ایک `listChanged` باطل کاری؛ MRTR کبھی کیش نہیں ہوتا | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | کامیاب |
| §1, §6.2 | خلا 2: سننا اور بحال ہونا | سبق 3.19 میں دو ریکارڈ شدہ اسٹریمز، دوبارہ سننا اور ایک آپریشن کلید | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | کامیاب |
| §1, §6.3 | خلا 3: پائیدار Tasks | Python اور C میں Tasks لیب# (2.4.1 Tasks پیکیج) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | کامیاب |
| §1, §6.5 | خلا 4: گیٹ وے | `x-mcp-header` آئینہ کاری، توثیق شدہ پالیسی، مرحلہ وار تصدیق اور W3C ٹریس | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44، TypeScript 27 | کامیاب |
| §1, §6.7 | خلا 5: مائیگریشن گیٹ | پانچ زبانوں میں منجمد peers کے ساتھ سبق 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25؛ TypeScript 30؛ C# 7؛ Rust 13؛ Java 19 | کامیاب |
| §2 | SDK مائیگریشن کارڈز | TypeScript، Python، C#، Rust اور Java کے کارڈز؛ Go/Ruby حوالہ نوٹ؛ درجے اور ٹولنگ کے نوٹس | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | سبق 3.20 کے سوئٹس | کامیاب |
| §2, §4 | C# 2.4.1 | ریگریشن رنز کے بعد pins کو 2.4.0 سے منتقل کیا گیا؛ Tasks پیکیج شامل کیا گیا | `.csproj` ماڈیولز 03–05 کی فائلیں | NuGet سوئٹس | کامیاب |
| §3 | خلا میٹرکس کی قطاریں | باقی ماندہ نوٹس کے ساتھ اب تمام 36 قطاریں OK ہیں | دیکھیں [خلا میٹرکس](#updated-gap-matrix) | جیسا درج ہے | کامیاب |
| §4 | 3.18 تیاری کی جانچ | جانچ حقیقی جواب کا انتظار کرتی ہے؛ کوئی assertion نرم نہیں کیا گیا | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 رن | کامیاب |
| §4 | Java اور Rust کی برابری | صرف بنیادی Java 3.17/3.18 fixtures اور Java 3.20 کا پرانے peer والا پورٹ؛ Discover انتخاب کے ساتھ Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven اور Cargo سوئٹس | کامیاب |
| §4 | میزبانی سے متعلق احتیاطیں | Foundry صفحات بتاتے ہیں کہ میزبانی شدہ endpoint کی revision کی تصدیق نہیں ہوتی | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | کوئی نہیں (نثری متن) | مکمل |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | پرانے نیویگیشن لیبل ہٹا دیے گئے، URLs برقرار؛ لائف سائیکل کے جملے دوبارہ لکھے گئے | سبق کی READMEs | کوئی نہیں (نثری متن) | مکمل |
| §5 | ریئل ٹائم اور سائیڈ کارز | "بعد میں دوبارہ پوچھیں"، "بتائیں جب یہ بدلے"، "بتائیں کہ پیش رفت کیسی ہے" ساتھ ساتھ، ہر ایک کے لیے ناکامی کا ایک ٹریس | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | کامیاب |
| §6.4 | URL موڈ کی رضامندی | Form بمقابلہ URL موڈ، عین منزل، رضامندی، پیشگی fetch نہیں، نتیجے کے لیے دوبارہ کوشش | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | کامیاب |
| §6.6 | Discover اعتماد نہیں ہے | Registry، Server Cards، `server/discover` اور `tools/list` کا موازنہ کیا گیا؛ مقامی `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | کامیاب |
| §6.8 | انٹرپرائز اختیاری مضمون | صارف کی تفویض، M2M، EMA ID-JAG، تین سامعین، فال بیک | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33، TypeScript 13 | کامیاب |
| §6.9 | دو replicas | الگ عمل، مشترکہ اسٹور، دوبارہ استعمال شدہ replica، تاخیر اور ٹریسز | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | کامیاب؛ ACA غیر تصدیق شدہ |
| §3 | ٹول ڈیزائن | ساختہ نتائج اور اسکیما کی حفاظت | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | کامیاب |
| §3 | بیٹا ایکسٹینشنز | مرحلے کے لیبل والا موازنہ اور Events کا ایک اختیاری مضمون | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | کامیاب |
| §3, §7 | مطابقت کا گیٹ | پن کیے گئے کلائنٹ اور سرور سوئٹس؛ منفی کنٹرولز؛ اسٹریمز/شناخت/معیاری سرور میں origin کی اصلاح | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [گیٹ وے](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | کلائنٹ کے 32 منظرنامے، fixture-server کے 37 منظرنامے، دونوں منفی کنٹرولز اور گیٹ وے کے ریگریشن ٹیسٹ | Fixture کامیابی سے پاس ہوتا ہے؛ سبق کے نمونے میں واضح دائرۂ کار والی 29 بنیادی جانچیں برقرار ہیں |
| §7 بعد میں | تاریخ شدہ ریموٹ مشاہدات | جولائی کی دریافت کی ایک مسترد شدہ جانچ اور آزادانہ طور پر منتخب کردہ ایک پرانے کنکشن کو ریکارڈ کیا جو 2025-06-18 پر مذاکرات طے کرتا ہے؛ کوئی اسناد یا ٹول کالز نہیں | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | پانچ `RemoteObservationTests` مائیگریشن سوئٹ کے 25 ٹیسٹوں میں؛ صرف مقامی peers اور محفوظ رکھے گئے فریمز | کامیاب؛ جولائی میں ریموٹ معاونت کا کوئی دعویٰ نہیں |
| §8 | کوریج | چیک لسٹ کے ہر آئٹم کی نقشہ بندی کی گئی | دیکھیں [کوریج](#coverage-of-the-normative-checklist) | جیسا درج ہے | مکمل |
| §0.7 | معاونین کے لیے رہنمائی | 00–12 دائرۂ کار، تاریخ شدہ SDK جدول، بالادستی کا اصول | [AGENTS.md](../AGENTS.md), [تبدیلیوں کی فہرست](../changelog.md) | کوئی نہیں (نثری متن) | مکمل |
| §10 | کلیکشن کی اصلاح | سادہ `pytest` ماڈیول 05 میں صرف ماڈیول سوئٹ چلاتا ہے | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 کامیاب | کامیاب |

## روڈمیپ میں تکمیل کی تعریفیں

| مرحلہ | تکمیل کی تعریف | حیثیت |
| --- | --- | --- |
| اب | سیکھنے والے کے راستے میں کوئی عالمگیر handshake یا پہلی کال کا دعویٰ نہیں | پورا ہوا: Inspector اور کلائنٹ کے اسباق دوبارہ لکھے گئے؛ مشترکہ transcript بھیجتا ہے `tools/list` پہلے |
| اب | اگر کلیدیں مختلف پرنسپلز کے درمیان مشترک ہوں تو کیش ٹیسٹ ناکام ہو جاتا ہے | پورا ہوا: `test_caching.py` تقسیم اور کالر کی تبدیلی کے ٹیسٹ |
| اب | CI میں عین upstream ورژن، revision اور منظرنامے کا نام درج ہے؛ ایک منفی fixture سے job ناکام ہو جاتا ہے | پورا ہوا: `conformance.yml` ورژن، revision اور تقاضوں کے سیٹ کو پن کرتا ہے؛ `broken_server.py` ناکام ہوتا ہے `sep-2575`. [GitHub Actions کا ثبوت](#observed-github-actions) درج کردہ revision پر |
| ابھی | .NET پیچ کا جائزہ لیا گیا | پورا: 2.4.1 کا جائزہ لیا گیا اور پنز اپ ڈیٹ کیے گئے |
| اگلا | دو الگ الگ سلسلوں کو ریکارڈ کیا گیا | پورا: 3.19 وائر ریکارڈر |
| اگلا | کلائنٹ کے دوبارہ شروع ہونے کے بعد بھی ٹاسک برقرار رہتا ہے؛ آپٹ اِن کے بغیر Tasks استعمال نہیں ہوتے | پورا: `test_tasks.py` |
| اگلا | ہیڈر/باڈی کی مطابقت اور شناخت کی تصدیق کی گئی | پورا: گیٹ وے ٹیسٹ |
| اگلا | کسی ٹیسٹ کو پروڈکشن اسناد درکار نہیں | پورا: صرف مقامی جاری کنندگان، لوپ بیک پیئرز اور منجمد ڈیٹا |
| بعد میں | ہر خانے کے لیے ثبوت یا UNVERIFIED وجہ کے ساتھ صلاحیتوں کی میٹرکس | پورا: [صلاحیتوں کی میٹرکس](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| بعد میں | تاریخ درج شدہ ریموٹ مشاہدات | عوامی Learn اینڈپوائنٹ کے لیے پورا: [UTC تاریخ والے فریمز اور دوبارہ پیش کرنے کا طریقہ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) متوقع غیر معاون جولائی پروب کو 2025-06-18 کی کیٹلاگ سے الگ رکھیں۔ Foundry اور انٹرایکٹو ہوسٹس بدستور UNVERIFIED ہیں |
| بعد میں | اشاعت کے بعد Beta ایکسٹینشنز اور مارچ 2027 کے ہدف کا دوبارہ جائزہ لیں | بریف کی شرط کے مطابق، ٹیگ شدہ مستحکم ریویژن آنے تک مؤخر |

### عمل درآمد کی قبولیت کا مصالحتی جائزہ

Now مرحلے کا سرور اسموک گیٹ §3 کی پوری سفارش نہیں تھا۔
فالو اَپ میں منظرنامے سے باخبر SDK کلائنٹ، تمام 32 مطلوبہ کلائنٹ
منظرنامے، کلائنٹ کا الگ CI جاب اور محفوظ شدہ نتائج شامل ہیں۔
[مطابقت کی حدود](../.github/conformance/README.md#read-the-results-with-care)
اب بھی مکمل فکسچر کوریج کو کینونیکل باسکٹ سرور سے الگ رکھتی ہیں، اور
غیر معاون معلوماتی منظرناموں کو مطلوبہ ناکامیوں سے الگ کرتی ہیں۔

عمل درآمد کے پہلے سے کھلے اندراجات کو ان کے کمٹس
اور عمل درآمد کے شواہد کے ساتھ ملایا گیا۔ صارف کی درخواست پر ترجمے کی ٹریکنگ
شامل نہیں، کیونکہ تراجم خودکار طور پر تیار ہوتے ہیں۔

## زیرِ التوا فیصلے اور طے شدہ اقدار

برقرار رکھنے والوں کو ان طے شدہ اقدار کی توثیق کرنی چاہیے۔

1. **لازمی باہمی مطابقت کا گیٹ:** Python اور TypeScript۔ کینونیکل
   مطابقت کا ہدف سبق 3.17 کا Python سرور ہے۔
2. **یقینی ایکسٹینشنز:** Apps (مستحکم) اور Tasks (Beta)۔ باقی سب
   اختیاری ہے۔
3. **ادا شدہ کلاؤڈ تعیناتی:** اختیاری انتخاب ہے، جانچا جانے والا نتیجہ نہیں۔
4. **ہر خانے کی ضمانت نہیں:** Java کی ایکسٹینشن حدود، ہوسٹ کردہ دونوں
   تنبیہات اور Go ماڈیول کی عدم موجودگی صلاحیتوں کی میٹرکس میں درج ہیں۔
5. **مطابقت کا پن:** بریف میں v0.1.16 کا نام دیا گیا تھا، جو جولائی کے
   تقاضوں کے مجموعے سے پہلے کا ہے۔ گیٹ پن کرتا ہے `0.2.0-alpha.12` پر `c37eec8` کے ساتھ
   `--requirements 2026-07-28`۔ اسے پہلی مستحکم ریلیز سے بدلیں جو
   جولائی کا مجموعہ شامل کرتی ہو۔

### برقرار رکھنے والوں کے نوٹس

- TypeScript، C# اور Rust `Auto` پر واپس آتے ہیں `initialize` stdio کے بعد
  `-32010`۔ لیبز اس تنزلی سے بچاتی ہیں؛ یہ تحفظ مشق ہے،
  تفصیلات کا اصول نہیں۔ ابھی تک اپ اسٹریم ایشو درج نہیں کیا گیا۔
- اندرونی npm پراکسی کچھ لاک فائلوں کے `resolved` URLs میں ظاہر ہوتی ہے۔
- Aspire اور Foundry کے نمونے اب بھی بالواسطہ طور پر پرانے MCP پیکیجز حاصل کرتے ہیں۔
- `openai==3.61.0` (اپ اسٹریم Dependabot پن) بلڈ مشین کے
  مرر میں موجود نہیں تھا؛ ماڈیول 05 کی CI انسٹال مقامی طور پر دوبارہ نہیں چلائی جا سکی۔
- markdownlint (طے شدہ قواعد) بنیادی
  کمٹ کے مقابلے میں سطر کی لمبائی (MD013، جو پہلے سے بنیادی معیار ہے،) اور ایک MD034 کے سوا کوئی نیا قاعدہ خلاف ورزی نہیں دکھاتے، جو
  `08-BestPractices/tool-design/README.md`میں ہے۔ یہ سادہ ای میل جان بوجھ کر برقرار رکھی گئی ہے:
  `test_lesson_readme_lists_every_fixture_request` یہ جانچتا ہے کہ README
  میں ہر فکسچر کی درخواست بعینہٖ موجود ہے۔

## UNVERIFIED آئٹمز

| آئٹم | وجہ |
| --- | --- |
| Python 3.13.17 پر مقامی Windows رنز | مقامی طور پر صرف 3.13.14 دستیاب تھا؛ مشاہدہ شدہ Linux ورک فلو 3.13.17 کے لیے ترتیب دیا گیا ہے |
| عوامی npm اور PyPI ریسٹورز | ریسٹورز میں اندرونی مرر استعمال ہوئے |
| کلائنٹ گیٹ کے معلوماتی منظرنامے | سات غیر نافذ شدہ ایکسٹینشن/ریلیز کے بعد کے کیسز کو غیر معاون کے طور پر محفوظ رکھا گیا ہے، جولائی کے لیے ان کے اسکور نہیں دیے گئے۔ مطلوبہ منظرناموں کی جانچ کی جاتی ہے |
| Inspector 2.17.0 | اس کے لیے انٹرایکٹو براؤزر سیشن درکار ہے |
| APIM پالیسی | لاگو نہیں کی گئی؛ اس کے لیے ادا شدہ گیٹ وے درکار ہوگا |
| ACA کی دو ریپلیکا تعیناتی | اختیاری، ادا شدہ انتخاب |
| حقیقی Entra یا Okta، SAML، PKCE براؤزر فلو | ڈیزائن کے مطابق صرف مقامی جاری کنندگان |
| مقامی Windows Rust نمونے جن کے لیے C کمپائلر درکار ہے | مقامی مشین پر کوئی کمپائلر نہیں؛ ان کے نمونوں کے CI جابز مذکورہ ریویژن پر Linux میں کامیاب ہوئے |
| ماڈیول 10، AI Toolkit ہوسٹ انٹیگریشن | اس کا آف لائن نمونہ CI جاب کامیاب ہوا؛ اس سے حقیقی AI Toolkit ہوسٹ کی جانچ نہیں ہوتی |
| Foundry کے ہوسٹ کردہ ریویژنز اور انٹرایکٹو ہوسٹ کی باہمی مطابقت | تاریخ درج شدہ ریموٹ مشاہدہ صرف عوامی Learn اینڈپوائنٹ اور Python SDK کلائنٹ کا احاطہ کرتا ہے؛ کوئی ٹیننٹ اینڈپوائنٹ، حقیقی اسناد، Inspector یا VS Code استعمال نہیں ہوا |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` کسی حقیقی پیئر سے | سوئیٹ براہِ راست SDK استعمال کرتی ہے؛ کوئی منجمد پیئر یہ غلطیاں نہیں بھیجتا، اس لیے اسٹب ٹرانسپورٹ ان کا احاطہ کرتا ہے |
| Tasks کی تفصیلات اس سے آگے `ext-tasks@cc9aaac` | Beta ایکسٹینشن تبدیل ہو سکتی ہے |
| TypeScript یا Rust Tasks؛ Rust 3.18؛ غیر Python سبسکرپشنز | بریف کی مطلوبہ زبانوں سے باہر |

## ترجمے سے متعلق فالو اَپ

صارف کی درخواست پر خارج: تراجم خودکار طور پر تیار ہوتے ہیں۔
کسی ترجمہ شدہ فائل یا ترجمے کی کنفیگریشن میں تبدیلی نہیں کی گئی۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
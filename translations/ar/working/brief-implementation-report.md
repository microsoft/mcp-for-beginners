# موجز فجوة الإنتاج: تقرير التنفيذ

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**تاريخ التقرير:** 2026-12-05.
**الموجز:** "MCP للمبتدئين: أين تقصر الدورة الحالية عن متطلبات الإنتاج"،
دُقّق في `063e064` مقابل المراجعة المستقرة 2026-07-28.
**أساس الفرع:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**النطاق:** المصادر الإنجليزية في الوحدات 00–12، ووثائق الجذر وCI. لم يُعدّل أي ملف ضمن
`translations/` أو `translated_images/` .

> [!NOTE]
> يحل هذا التقرير محل عبارات الفجوات المفتوحة في
> [جرد الترحيل بتاريخ 2026-07-28](mcp-2026-07-28-migration.md) في المواضع التي
> تختلف فيها الوثيقتان. ويُحتفظ بذلك الجرد دون تغيير كسجل تدقيق مؤرخ.

## كيفية قراءة النتائج

**بوابة العميل/والخادم الناقصة مطبّقة الآن.** مطابقة الخطة
في 5 ديسمبر أن البوابة الأصلية كانت تختبر الخوادم فقط. وتضيف المتابعة
جميع سيناريوهات العميل الـ32 المطلوبة من المنبع وعميلًا سلبيًا، مع الاحتفاظ
بالأدلة. صفوف المصفوفة الـ36 سليمة وفق معايير/التركيبة الاختبارية
أدناه، وليست شهادة جاهزية للإنتاج. أُصلحت خمسة إخفاقات أساسية للخادم؛
ولا تزال **29 حالة مصنفة صراحةً على أنها غير
منفذة ضمن نطاق الدرس**.

- **مختبَر** يعني أن اختبارًا موجودًا في المستودع يمارس السلوك وقد اجتاز في
  البيئة أدناه.
- **مُعلَّم** يعني أن درسًا يشرح القاعدة، لكن لا توجد في أمثلة الدورة واجهة
  قابلة للتنفيذ لها. والسبب موضح.
- **غير متحقق منه** يعني فحصًا لم يُجرَ، مع ذكر السبب.
- تعني حالة «سليم» في مصفوفة الفجوات أن الإجراء الموصى به في الموجز
  نُفّذ واجتازت تركيبته الاختبارية أو اختباره. ولا يشهد ذلك على كل
  تنفيذ في الدورة.

## البيئة

| الأداة | الإصدار المستخدم | الهدف في المستودع |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (غير متاح على جهاز البناء؛ غير متحقق منه على التصحيح الدقيق) |
| `mcp` (حزمة Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| التوافق مع المنبع | `@modelcontextprotocol/conformance@0.2.0-alpha.12` في `c37eec8` | راجع [تثبيت إصدار التوافق](#open-decisions-and-defaults) |

أُجريت جميع عمليات التشغيل المحلية على Windows 11. واستخدمت عمليات استعادة الحزم مرآة داخلية، لذا لم يُتحقق من الاستعادة العامة عبر npm أو PyPI.
لم يُتحقق من الاستعادة العامة عبر npm أو PyPI.

تختلف البيئة المحلية أعلاه عن
[عمليات التشغيل المرصودة على GitHub Actions](#observed-github-actions). أما
[الملاحظات البعيدة المؤرخة](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
فاستخدمت عميل Python نفسه، دون بيانات اعتماد أو استدعاءات أدوات.

## إعادة إنتاج القسم 10

| الأمر | النتيجة |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 اختبارات سليمة، بما فيها/قبول Origin من localhost 127.0.0.1 ورفض Origin خارجي |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 اختبارات سليمة |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | اجتازت 8 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | اجتازت 18 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | اجتازت 6 |

أُعيد تشغيل الأوامر الخمسة كلها في 5 ديسمبر بعد تغييرات الملاحظة البعيدة.
بعد تغيير Origin لحصره في loopback، أُعيد تشغيل اختبارات البروتوكول 3.17 وتشغيلي
الخادم من المنبع: لدى خادم الدرس 29 فشلًا معروفًا، و0 غير متوقع، و0 فحص خط أساس قديم؛ واجتازت التركيبة المرجعية جميع السيناريوهات الـ37 المطلوبة
دون خط أساس. واجتازت مجموعة الترحيل الموسعة على نحو منفصل
25 اختبارًا، **21 اختبارًا فرعيًا
وتستخدم اختبارات الملاحظة الخمسة فيها loopback أو إطارات مجمدة فقط.**; لا يعود مسبار جاهزية HTTP في 3.18 إلى انتهاء المهلة عند أول تشغيل بارد. والإصلاح

موجود في
لم يُضعف أي تأكيد. [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
عينات CI ومجموعات اللغات

### مشغّل العينات هو

، ويُدار [`samples_ci.py`](../../../.github/scripts/samples_ci.py)بواسطة
. واجتازت اختباراته الوحدوية [`samples.json`](../../../.github/samples.json)55 اختبارًا سليمًا، (بما في ذلك اختيار مجموعة الترحيل غير المتصلة عند تغير التقاط بعيد
هذه نتائج كل مجموعة على حدة، وليست معدل اجتياز للدورة بأكملها.).
النظام البيئي

| النتيجة | لم يُشغّل، والسبب | npm |
| --- | --- | --- |
| TypeScript (اجتياز) | لا شيء | pip |
| Python (اجتياز) | غير متحقق منه | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` يتطلب مضيف AI Toolkit (. اجتاز أمر مجموعة الوحدة 05 عدد)33 اختبارًا (، لكن لم يُتحقق من تثبيت CI لأن المرآة متأخرة)، وهو تثبيت Dependabot من المنبع `openai==3.61.0`NuGet |
| .NET (اجتياز) | لا شيء | Maven |
| Java (اجتياز) | لا شيء | Cargo |
| Rust (اجتياز) | ويتطلب | `03-llm-client` خادم HTTP مترجم C من أجل `06-http-streaming` ؛ لم يُتحقق منه على هذا الجهاز `ring`/`aws-lc-sys`التوافق مع المنبع |
| عمليات المتابعة المحلية: اجتازت سيناريوهات العميل الـ32 المطلوبة | 402 فحصًا (؛ واجتازت سيناريوهات خادم التركيبة الاختبارية الـ37 المطلوبة؛ وأخفق ضابطا التحكم السلبيان تمامًا كما هو متوقع؛ ولدى الخادم الأساسي 29 فشلًا معروفًا، و0 غير متوقع، و0 قديم)غطّت عمليات GitHub Actions السابقة بتاريخ | الخوادم فقط و34 فشلًا أساسيًا؛ ولا تشهد على المتابعة `def2bac38` كان استخدام |

مجرد `pytest` في `05-AdvancedTopics` يجمع مجلدات المختبرات
تكراريًا، حيث تتصادم أسماء `client.py` و `server.py` .
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) يقصره الآن
على مجموعة الوحدة، بما يتوافق مع أمر CI. وتحتفظ المختبرات بأوامرها
`unittest` الخاصة.

### عمليات GitHub Actions المرصودة

اكتمل [تشغيل التوافق](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
بنجاح في **2026-12-05 الساعة 01:58:02 UTC** لـ
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. وتُظهر سجلاته ما يلي:

- الخادم الأساسي: 34 فشلًا معروفًا في خط الأساس، و0 غير متوقع، و0 قديم.
- خادم التركيبة الاختبارية: لا توجد فحوص مطلوبة فاشلة.
- التركيبة الاختبارية السلبية: رمز خروج 1 في فحوص الإصدارات الثلاثة المتوقعة بالضبط.

اكتمل [تشغيل CI للعينات](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
للمراجعة نفسها بنجاح في **2026-12-05 الساعة 02:08:12 UTC**:
وجميع **المهام الـ58** نجحت (الاختيار إضافة إلى 57 مهمة عينة). ويشمل ذلك
اختبارات مصادقة TypeScript، وبرامج تشغيل wire، ومواثيق Python/و.NET ومجموعات Java/وRust.
نُفّذ سير العمل على `ubuntu-24.04`؛ واجتازت مهام اللغات الخمس للدرس 3.20، بما فيها
اختبارات الملاحظة البعيدة الجديدة غير المتصلة. وهذه نتائج مهام سير العمل،
وليست معدل اجتياز لحالات الاختبار في الدورة بأكملها.

تحل هذه التشغيلات محل الأدلة السابقة في `da9ffd081`، بما في ذلك
تحفظ التقرير السابق بشأن التحقق المعلّق على Linux. وهي تشهد فقط على المراجعة المحددة؛
فلا مهمة في قائمة الانتظار ولا اجتياز مراجعة أقدم يشهد على التزام أحدث.

### متابعة التوافق، 5 ديسمبر

بوابة [العميل الجديدة](../.github/conformance/README.md#sdk-client-and-negative-client)
ليس لها خط أساس للإخفاقات. واجتازت السيناريوهات الـ32 المطلوبة كلها، بما فيها
حالات الرفض الخاصة بالجهة المُصدرة، والتصعيد التدريجي للنطاق، والبيانات الوصفية، ومحاكاة الترويسة وMRTR.
وهناك سبعة سيناريوهات معلوماتية إضافية غير مدعومة صراحةً من برنامج التشغيل هذا،
مع الاحتفاظ بإخفاقاتها في المنبع على نحو منفصل.

لا يُخفق العميل عند غياب البيانات الوصفية إلا
`request-metadata:sep-2575-client-populates-meta`. وتغطي سبعة اختبارات للمشغّل
النتائج المفقودة والاجتيازات غير المتوقعة والإخفاقات الخاطئة. ويغطي اختباران على بوابة فعلية
تدفق الاشتراك المُصلح وبيانات الهوية الوصفية. واحتفظت أوامر §10 الخمسة كلها
بأعداد اجتيازاتها المسجلة بعد التغييرات.

انخفض خط الأساس الأساسي من 34 إلى 29 بعد إصلاح استجابات listen المخزنة مؤقتًا،
وإضافة بيانات إصدار النسخة المتماثلة الوصفية، والسماح بعناوين Origin المحصورة في loopback
في منافذ لغات HTTP 3.17.
وُسم كل إدخال متبقٍ `not implemented in lesson scope`؛ ولا
تتيح عينة السلتين والأداتين إمكانات تركيبة المنبع هذه.
وبشكل منفصل، اجتازت تركيبة المرجع الكاملة سيناريوهات الخادم الـ37 المطلوبة
دون خط أساس. ولا تشهد نتيجة التركيبة تلك على عينة الدرس.

يتطلب محاكي العميل المثبت `json-schema-ref-no-deref` اختيار دورة حياة أقدم صراحةً. ويثبت اجتيازه سلامة
المعالجة، لا دعم بروتوكول wire لشهر يوليو `$ref` . ويسجل برنامج التشغيل هذا الاستثناء إلى جانب أدلة wire الأخرى.
مصفوفة الفجوات المحدّثة

## يحتفظ كل صف بصياغة الموجز للمجال. وتشير أرقام الأسطر في الموجز

إلى المراجعة الخاضعة للتدقيق.
مجال المواصفة

| السابق | الحالي | الأدلة | المتبقي أو العائق | غلاف الطلب الحديث وأخطاء الإصدار |
| --- | --- | --- | --- | --- |
| سليم | سليم | الغلاف المشروح في | الخادم الأول [فحوص](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) مع `-32022` لا شيء `supported`/`requested` | هل يجب أن يكتشف العميل أولًا؟ |
| غير صحيح | سليم | يذكر المفتش الآن «هذا العميل يكتشف أولًا» ويعرض أول طلبين صالحين؛ | [ويرسل](../03-GettingStarted/13-mcp-inspector/README.md) بوصفه أول طلب حديث بخمس لغات [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) لا شيء `tools/list` حقول الهوية مقابل المصادقة | غير متسق |
| سليم | يتفق كل من | الأمن | [و](../02-Security/README.md) المفاهيم الأساسية [على أن الهوية توصية SHOULD واصطلاح في العينة.](../01-CoreConcepts/README.md) لا شيء [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | التوافق مع stdio والرجوع الاحتياطي |
| سطحي | سليم | الأطراف المجمدة في | الدرس 3.20 [25 اختبارًا، بما فيها ضمانات الملاحظة البعيدة](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (إضافة إلى منافذ TypeScript وC) وRust وJava. وتُفصل أخطاء الصلاحيات عن الرجوع الاحتياطي#لا تشهد الملاحظات البعيدة على دعم الاستضافة لشهر يوليو | لا توجد جلسات؛ مقابض يصدرها الخادم |
| سليم | سليم | صياغة «تذكرة مطالبة» في | ؛ رُفض مقبض المتصل A عند استخدامه من المتصل B في [3.17](../03-GettingStarted/17-stateless-core/README.md)لا شيء [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ترويسات HTTP المطلوبة وGET المتقادمة |
| سليم | سليم | أُعيد استخدام حالات الترويسة السلبية في | ، بما فيها [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)لا شيء `test_tools_list_without_mcp_name_passes` | محاكاة المعلمات المخصصة وسياسة البوابة |
| سطحي | سليم | مختبر البوابة | [: تعليقات توضيحية غير سرية](../05-AdvancedTopics/mcp-gateway-policy/README.md)، و `region`تعليقات توضيحية صالحة/وأخرى غير صالحة، وعدم تطابق النص؛ Python (44 اختبارًا) و [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | لم تُطبّق سياسة APIM الاختيارية على بوابة مباشرة (غير متحقق منه؛ لا توجد موارد مدفوعة) |
| إسقاط استجابة SSE وإعادة المحاولة | سطحي | سليم | اختبارات إسقاط الاستجابة في البوابة (معرّف طلب جديد لا يكرر عملية الكتابة); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [آثار التتبع الآني](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | تستخدم آثار التتبع الآني وسائل نقل في الذاكرة |
| الاشتراكات مقابل إشعارات الطلب | سطحي | سليم | [الدرس 3.19](../03-GettingStarted/19-subscriptions/README.md): إقرار، ومرشح، ومعرّف اشتراك، وإنهاء وإعادة الاستماع، `test_graceful_close_then_relisten_and_refetch`; [مسجّل wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python فقط |
| حقول ذاكرة التخزين المؤقت والترتيب الثابت للأدوات | سليم | سليم | فحوص 3.17؛ [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | لا شيء |
| ذاكرة التخزين المؤقت الخاصة، وترقيم الصفحات، واقتصاديات ذاكرة prompt المؤقتة | سطحي | سليم | [مختبر التخزين المؤقت](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: عدد البارد/والدافئ/والمنتهي الصلاحية، ومؤشرات التصفح المميزة، وتبديل المتصل، وإبطال واحد `listChanged` ، لا تُخزّن MRTR مؤقتًا أبدًا، ويُقاس ثبات بادئة prompt على حدة); [منفذ TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | يُقاس ثبات بادئة prompt بالبايتات، لا بعدد مرات إصابة ذاكرة التخزين المؤقت لدى المزوّد |
| أخطاء الموارد والأخطاء المحجوزة | سليم | سليم | مرجع سريع للأخطاء في [دليل 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) يشمل `-32021`، والخادم القديم `-32002` والنطاق المحجوز | لا شيء |
| الأساليب المحذوفة والتسجيل المهمل | سليم | سليم | ملاحظة مستوى السجل على البطاقة المرجعية؛ `ping` و `logging/setLevel` الإرجاع `404` مع `-32601` في [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | لا شيء |
| نشر التتبّع عبر قفزة MCP | سطحي | سليم | W3C `traceparent`/`tracestate`/`baggage` تأكيدات في اختبارات البوابة؛ وآثار مترابطة عبر عمليتين في [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | لا تُشغَّل أي واجهة تصدير خلفية |
| MRTR و `resultType` | سليم | سليم | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) يرفض قيمة غير معروفة ويقصر معنى «الغياب يعني الاكتمال» على النظراء الأقدم | لا شيء |
| الاستحثاث بنمط URL | سطحي | سليم | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): الوجهة الدقيقة، والموافقة، وعدم الجلب المسبق، وعدم تضمين الأسرار في الإطارات، وإعادة المحاولة للحصول على النتيجة، وعدم `elicitation/complete`؛ تكافؤ Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | لا يُشغَّل أي متصفح؛ والوجهة عبارة عن تجهيز اختباري محلي |
| الجذور/أخذ العينات كمفاهيم للتوافق | سليم | سليم | [3.14](../03-GettingStarted/14-sampling/README.md) يحتفظ بعنوان URL وإعادة التوجيه؛ [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) يبدأ بالوسيطات الصريحة؛ [5.6](../05-AdvancedTopics/mcp-sampling/README.md) هي «استدعاء نموذج مباشرةً» | لا شيء |
| التفاوض العام على الإضافات | سطحي | سليم | الطلب نفسه مع الإضافة ومن دونها في [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) و [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)؛ وبديل عدم الدعم في EMA | لا شيء |
| سياسة إصدار الإضافات | قديم | سليم | تجريبية وبيتا ومستقرة، ودعم الحزمة مقابل دعم السلك مقابل دعم المضيف، في [دليل 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | لا شيء |
| المهام غير المتزامنة | سطحي | سليم | [مختبر المهام](../05-AdvancedTopics/mcp-tasks/README.md): الاشتراك الاختياري، والفصل بين المهمة والتنفيذ الفوري، وإعادة التشغيل، والاستقصاء بفاصل عشوائي، `tasks/update`، والنتيجة النهائية، وطلب الإلغاء، والمتصل الخاطئ؛ Python (21 اختبارًا) وC# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | مواصفة Tasks مثبتة عند `ext-tasks@cc9aaac`؛ لا يوجد مختبر Tasks لـ TypeScript أو Rust |
| تطبيقات MCP | سليم | سليم | مقارنة المضيف دون واجهة مستخدم في [3.15](../03-GettingStarted/15-mcp-apps/README.md) | لا شيء |
| المصادقة المُدارة للمؤسسات وإضافة M2M | مفقود | سليم | [اختياري للمؤسسات](../05-AdvancedTopics/mcp-enterprise-auth/README.md): سبعة نصوص HTTP، وPython (33 اختبارًا) وTypeScript (13)؛ ثلاث فئات متميزة من الجمهور، ورفض الجمهور الخاطئ، وبديل لعدم الدعم | المُصدِرات المحلية فقط: Entra وOkta الفعليان، وإقرارات SAML، و `server/discover` الخاصة بالتجهيز الاختباري غير متحققة |
| المهارات وبطاقات الخادم والأحداث | مفقود | سليم | [صفحة المقارنة](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) مع المرحلة والتاريخ؛ واختياري محدود واحد في [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 اختبارًا)؛ وفحوص البطاقات والمهارات في [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | تُختبر المهارات على جهة المضيف فقط |
| OAuth وبيانات تعريف الموارد وCIMD/DCR | سليم | سليم | ترتيب التسجيل مذكور في [الأمان](../02-Security/README.md)؛ مع الإبقاء على اختبار البديل لـ DCR | لا شيء |
| فحوص الالتباس في RFC 9207 | سليم | سليم | يربط الدرس بحالة `flow.test.ts` ويذكر المُصدِرات الثلاثة | لا شيء |
| النطاقات ورفع مستوى الصلاحيات | سطحي | سليم | اتحاد النطاقات، وإعادة المحاولة ضمن حدود، والرفض الذي يُبقي الوصول الحالي: اختبارات رفع مستوى الصلاحيات في البوابة | لا يوجد تدفق متصفح PKCE (غير متحقق) |
| رموز التحديث واكتشاف المُصدِر المستند إلى المسار | سطحي | سليم | ترتيب اكتشاف المُصدِر ذي المسار ورمز تحديث مرفوض في اختبارات المؤسسات؛ ولا يوسّع أيٌّ منهما نطاق الوصول | لا شيء |
| تمرير الرمز، والوكيل المفوّض، وSSRF، وسرقة المعرّف | سليم | سليم | «اختطاف مقبض الحالة» للنقاط الطرفية الحديثة في [الأمان](../02-Security/README.md) | لا شيء |
| تسميم الأدوات ومخرجات الأدوات المحقونة وسلسلة التوريد | سطحي | سليم | بوابة دون اتصال في [الاكتشاف مقابل الثقة](../06-CommunityContributions/discover-vs-trust/README.md): يتطلب الوصف المعدّل موافقة جديدة، وتظل المخرجات بيانات؛ وفحوص تصميم الأدوات | لا شيء |
| السجل/الاكتشاف/النشر | سطحي | سليم | محليًا `server.json` تم التحقق من صحته مقابل مخطط مثبت؛ ومطابقة هوية الحزمة ومساحة الأسماء؛ ولا يوجد إرسال عام | لا شيء |
| Inspector والعقود والانحدار | سطحي | سليم | [`conformance.yml`](../../../.github/workflows/conformance.yml) يتضمن الآن 32 سيناريو عميل SDK مطلوبًا و37 سيناريو خادم تجهيز اختباري مطلوبًا، وسجلات سلك محفوظة، وعناصر تحكم سلبية للإخفاق الدقيق لكلا الدورين؛ [نتائج المتابعة](#conformance-follow-up-december-5) | يحتفظ الخادم الأساسي بـ 29 فحصًا موسومًا `not implemented in lesson scope`؛ والنتيجة السليمة للتجهيز الاختباري لا تشهد بصحته. أحد نماذج المحاكاة للعميل في المنبع قديم صراحةً؛ وهذا المشغّل لا يدعم سبعة سيناريوهات معلوماتية. يظل Inspector 2.17.0 غير متحقق منه |
| التوسع الأفقي والحوسبة دون خادم والتكلفة/زمن الاستجابة | سطحي | سليم | [مختبر بنسختين متماثلتين](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): عمليات منفصلة، ومخزن مشترك، ونسخة متماثلة معاد تدويرها، وزمن استجابة وآثار مترابطة (7 اختبارات) | نشر ACA اختياري، ولم يُشغّل (غير متحقق منه؛ مدفوع) |
| تصميم الأدوات والنتائج المنظّمة | سطحي | سليم | [تصميم الأدوات](../08-BestPractices/tool-design/README.md) (37 اختبارًا): مخرجات المصفوفات والقيم المفردة، وإخفاق المخطط، والتركيب المحدود، والمحلي فقط `$ref` | يستخدم اختيار أداة النموذج بديلًا حتميًا، لا نموذجًا مباشرًا |
| مؤشر ترقيم الصفحات الفارغ | سليم | سليم | اختُبرت المؤشرات الفارغة والمحذوفة كلٌّ على حدة في [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | لا شيء |
| الترحيل بين اللغات | غير متسق | سليم | واحد [نص سلك مشترك](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [بطاقات](../../../03-GettingStarted/20-migrate-legacy-peer/cards) لكل لغة؛ [مصفوفة الإمكانات](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) مع [لقطات Learn مؤرخة](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ومسبار حديث متوقع غير مدعوم | Go وRuby ملاحظات مرجعية فقط؛ وتظل المراجعات المستضافة في Foundry غير متحقق منها |
| إرشادات المساهمين وحداثة الأدلة | قديم | سليم | [AGENTS.md](../AGENTS.md) يستخدم 00–12، وصف C# 2.4.1 وقاعدة إحلال صريحة | لا شيء |

## تغطية قائمة التحقق المعيارية

| عنصر قائمة التحقق | الدرس | الاختبار | النتيجة |
| --- | --- | --- | --- |
| M1 لا توجد جلسات؛ والمقابض ليست وسيلة تفويض | [3.17](../03-GettingStarted/17-stateless-core/README.md), [الأمان](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (رُفض المتصل B عند استخدام مقبض المتصل A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | مختبَر |
| M2 لا يوجد initialize؛ لكل طلب `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [الخادم الأول](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | مختبَر |
| M3 `server/discover`؛ قواعد فحص stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) والمنافذ | مختبَر |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | مختبَر (Python) |
| M5 لا يوجد `ping`/`logging/setLevel`؛ لكل طلب `logLevel` | [دليل 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | مختبَر |
| M6 الاشتراك الاختياري في Tasks؛ وجلب/التحديث/الإلغاء | [مختبر Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | مختبَر |
| M7 MRTR `input_required`، ومعرّف جديد، وحالة مبهمة ومقيّدة | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | مختبَر |
| M8 `resultType`؛ رُفض المجهول؛ والغياب مسموح للنظراء الأقدم فقط | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | مختبَر |
| M9 لا توجد استعادة لـ SSE؛ ومعرّف جديد؛ وأمان إعادة التشغيل على مستوى التطبيق | [مختبر البوابة](../05-AdvancedTopics/mcp-gateway-policy/README.md), [الخدمات المرافقة](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | مختبَر |
| m1 التفاوض على الإضافات | [مختبر Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [اختياري بيتا](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | مختبَر |
| m2 مفاتيح تتبّع W3C في `_meta` | [مختبر البوابة](../05-AdvancedTopics/mcp-gateway-policy/README.md), [نسختين متماثلتين](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | مختبَر |
| m3 حتمي `tools/list` الترتيب | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | مختبَر |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`؛ وليست بيانات اعتماد | [مختبر البوابة](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | مختبَر |
| m5 `ttlMs`/`cacheScope`؛ ذاكرات تخزين مؤقت خاصة؛ وTTL ليس استقصاءً | [مختبر التخزين المؤقت](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | مختبَر |
| m6 المورد المفقود `-32602`؛ قبول القديم `-32002` | [دليل 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` تم اختباره؛ وقبول `-32002` مُدرّس (لا يوجد تجهيز اختباري لخادم موارد قديم) |
| m7 RFC 9207 `iss` | [الأمان](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`؛ اختبارات المؤسسات | مختبَر |
| m8 DCR `application_type` | [الأمان](../02-Security/README.md), [نص المؤسسة 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` اختبار DCR؛ [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | مختبَر |
| m9 بيانات الاعتماد مرتبطة بالمُصدِر | [الأمان](../02-Security/README.md) | `flow.test.ts`؛ اختبارات المؤسسات باستخدام Python وTypeScript | مختبَر |
| m10‏ JSON Schema 2020-12؛ أي قيمة JSON؛ بلا شبكة `$ref`؛ تركيب محدود | [تصميم الأدوات](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)؛ اختبارات مخطط المخرجات 3.20 | تم الاختبار |
| m11 لا `elicitation/complete`؛ وضع URL للمدخلات الحساسة | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | تم الاختبار |
| تخصيص الأخطاء | [دليل 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` البوابة، `-32021` المهام، `-32022` 3.17 | تم الاختبار؛ يُعلَّم «لا تُصدر مطلقًا `-32002` أو `-32042`» |
| D1 الجذور وأخذ العينات وتسجيل البروتوكول | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | تم اختبار البدائل: رفض صريح للمقبض في `test_advanced.py`؛ لكل طلب `logLevel` في [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | تم اختبار البدائل؛ يُعلَّم تاريخ الأهلية 2027-07-28، لا وعد بالإزالة |
| D2‏ HTTP+SSE القديم | [دليل 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | القديم غير المغلف `404` في `05-AdvancedTopics/tests/conftest.py` | تم الاختبار |
| D3 أخذ العينات `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | لا شيء | يُعلَّم: لا ترسل أي عينة حالية Sampling |
| D4 توافق DCR فقط | [الأمان](../02-Security/README.md) | تم الإبقاء على اختبار الرجوع الاحتياطي لـ DCR | تم الاختبار |
| الحدود الرقمية PR 2710 | [دليل 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | لا شيء | يُعلَّم: إصلاح مولّد مخطط دون واجهة تشغيل |
| دورة حياة SEP-2596، وعملية SEP-1850 | [دليل 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | لا شيء | يُعلَّم باعتباره عملية، لا استدعاءات RPC |
| رموز التحديث SEP-2207 | [اختياري للمؤسسات](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | اختبار رمز التحديث المرفوض | تم الاختبار |
| تراكم النطاق SEP-2350 | [مختبر البوابة](../05-AdvancedTopics/mcp-gateway-policy/README.md) | اختبارات الارتقاء بالمصادقة | تم الاختبار |
| ترتيب البيانات الوصفية لـ AS في SEP-2351 | [اختياري للمؤسسات](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | اختبار جهة إصدار محددة المسار | تم الاختبار |
| القائمة في PR 2463 = المجموعة المصرح بها، وقد تكون فارغة | [دليل 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [مختبر التخزين المؤقت](../04-PracticalImplementation/caching/README.md) | تبديل المتصل في `test_caching.py` | يُعلَّم؛ تُختبر القوائم الخاصة بكل متصل، لا القائمة المصرح بها الفارغة |
| تقسيم الصفحات: مؤشر فارغ، ونطاق واحد، وتذبذب/التراجع | [تقسيم الصفحات](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | تم الاختبار |
| الإلغاء وتأطير HTTP | [ميزات البروتوكول](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` فارغ) | تم الاختبار |
| رسائل إبقاء الاتصال في SSE، `X-Accel-Buffering: no` | [ميزات البروتوكول](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | تم الاختبار |
| مدة حياة stdio، والإيقاف، وتفرّد معرّف الطلب | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [الآني](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | اختبارات إغلاق stdin؛ واختبار معرّف الطلب في [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | تم الاختبار |
| لا أسرار في النماذج؛ لا تفرض Roots قيودًا؛ الحد الأقصى للإكمالات 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | اختبارات الأسرار داخل الإطار في `test_url_mode.py` | اختُبرت النماذج؛ يُعلَّم الحد الأقصى 100 (لا ينفّذ أي مثال في الدورة التدريبية الإكمال) |
| بوابة SEP-2484 هي SEP | [ملف README الخاص بالتوافق](../.github/conformance/README.md) | لا شيء | يُعلَّم |
| الامتداد: Apps (مستقر) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | مشروع مضيف Apps قائم | يُعلَّم مع مقارنة بمضيف بلا واجهة مستخدم |
| الامتداد: EMA، بيانات اعتماد العميل (مستقر) | [اختياري للمؤسسات](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | تم الاختبار (جهات الإصدار المحلية) |
| الامتداد: Tasks (تجريبي) | [مختبر Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` هو معرّف المهمة؛ الإلغاء ليس إكمالًا | تم الاختبار |
| الامتداد: Skills وServer Cards وEvents (تجريبي) | [صفحة المقارنة](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | تم الاختبار (اختياري) |
| الامتداد: تجريبي | [صفحة المقارنة](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | لا شيء | يُعلَّم: تثبيت المراجعات؛ الاختيارات فقط |

## ملخص التغييرات

| القسم الموجز | العنصر | ما الذي تغيّر | الملفات | الاختبارات | النتيجة |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | الفجوة 1: التخزين المؤقت الخاص | عميل تخزين مؤقت بجهتي رئيسيتين؛ واحدة `listChanged` إبطال؛ لا يُخزَّن MRTR مؤقتًا مطلقًا | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | ناجح |
| §1, §6.2 | الفجوة 2: الاستماع والاسترداد | الدرس 3.19 مع تدفّقين ملتقطين، وإعادة الاستماع، ومفتاح عملية | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | ناجح |
| §1, §6.3 | الفجوة 3: Tasks دائمة | مختبر Tasks بلغة Python وC# (حزمة Tasks‏ 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | ناجح |
| §1, §6.5 | الفجوة 4: البوابة | `x-mcp-header` النسخ المتطابق، والسياسة الموثَّقة، والارتقاء بالمصادقة، وتتبع W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python‏ 44، وTypeScript‏ 27 | ناجح |
| §1, §6.7 | الفجوة 5: بوابة الترحيل | الدرس 3.20 مع نظراء مجمّدين بخمس لغات | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python‏ 25؛ وTypeScript‏ 30؛ وC# 7؛ وRust‏ 13؛ وJava‏ 19 | ناجح |
| §2 | بطاقات ترحيل SDK | بطاقات TypeScript وPython وC#، وRust وJava؛ وGo/ملاحظة مرجعية لـ Ruby؛ وملاحظات المستويات والأدوات | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | مجموعات اختبارات الدرس 3.20 | ناجح |
| §2, §4 | C# 2.4.1 | نُقلت الإصدارات المثبّتة من 2.4.0 بعد تشغيل اختبارات الانحدار؛ وأُضيفت حزمة Tasks | `.csproj` ملفات ضمن الوحدات 03–05 | مجموعات اختبارات NuGet | ناجح |
| §3 | صفوف مصفوفة الفجوات | أصبحت الصفوف الـ36 كلها الآن OK مع ملاحظات متبقية | راجع [مصفوفة الفجوات](#updated-gap-matrix) | كما هو مدرج | ناجح |
| §4 | مسبار الجاهزية 3.18 | ينتظر المسبار استجابة فعلية؛ ولم يُخفَّف أي تأكيد | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | تشغيل §10 | ناجح |
| §4 | التكافؤ بين Java وRust | Java‏ 3.17 للنواة فقط/بيانات اختبار 3.18 ومنفذ النظير القديم لـ Java‏ 3.20؛ وRust‏ 3.17 مع اختيار Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | مجموعتا اختبارات Maven وCargo | ناجح |
| §4 | محاذير الاستضافة | توضح صفحات Foundry أن مراجعة نقطة النهاية المستضافة غير موثَّقة | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | لا شيء (نص) | مكتمل |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | أُحيلت تسميات التنقل القديمة إلى التقاعد مع الإبقاء على عناوين URL؛ وأُعيدت صياغة جمل دورة الحياة | ملفات README للدروس | لا شيء (نص) | مكتمل |
| §5 | الآني والعمليات الجانبية | «اسأل مجددًا لاحقًا»، و«أخبرني عند تغيّره»، و«أخبرني بسير الأمور» جنبًا إلى جنب، مع أثر إخفاق واحد لكل منها | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | ناجح |
| §6.4 | الموافقة على وضع URL | وضع النموذج مقابل وضع URL، والوجهة الدقيقة، والموافقة، وعدم الجلب المسبق، وإعادة المحاولة لمعرفة النتيجة | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | ناجح |
| §6.6 | Discover لا يعني الثقة | السجل وServer Cards، `server/discover` و `tools/list` للمقارنة؛ محلي `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | ناجح |
| §6.8 | اختياري للمؤسسات | تفويض المستخدم، وM2M، وEMA ID-JAG، وثلاثة جماهير، والرجوع الاحتياطي | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python‏ 33، وTypeScript‏ 13 | ناجح |
| §6.9 | نسختان متماثلتان | عمليات منفصلة، ومخزن مشترك، ونسخة متماثلة أُعيد تدويرها، وزمن استجابة وآثار | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | ناجح؛ ACA غير متحقق منه |
| §3 | تصميم الأدوات | النتائج المنظَّمة وسلامة المخطط | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | ناجح |
| §3 | امتدادات تجريبية | مقارنة موسومة بالمراحل واختيارية واحدة لـ Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | ناجح |
| §3, §7 | بوابة التوافق | مجموعات اختبارات العميل والخادم المثبّتة؛ وضوابط سلبية؛ وبث/الهوية/إصلاح الأصل في الخادم المعتمد | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [البوابة](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 سيناريو للعميل، و37 سيناريو لخادم التركيبات، وكلا الضابطين السلبيين، واختبارات انحدار البوابة | اجتازت التركيبات الاختبارات دون مشاكل؛ ويحتفظ مثال الدرس بـ29 فحصًا أساسيًا محدد النطاق صراحةً |
| §7 لاحقًا | ملاحظات بعيدة مؤرخة | التُقط مسبار اكتشاف لشهر يوليو رُفض، واتصال قديم اختير على نحو مستقل وتفاوض على 2025-06-18؛ بلا بيانات اعتماد أو استدعاءات أدوات | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | خمسة `RemoteObservationTests` في مجموعة اختبارات الترحيل ذات الـ25 اختبارًا؛ نظراء محليون وإطارات محتفظ بها فقط | ناجح؛ لا تأكيد على دعم يوليو عن بُعد |
| §8 | التغطية | تم ربط كل عنصر من قائمة التحقق | راجع [التغطية](#coverage-of-the-normative-checklist) | كما هو مدرج | مكتمل |
| §0.7 | إرشادات المساهمين | نطاق 00–12، وجدول SDK مؤرخ، وقاعدة الحلول محلّ الإصدارات السابقة | [AGENTS.md](../AGENTS.md), [سجل التغييرات](../changelog.md) | لا شيء (نص) | مكتمل |
| §10 | إصلاح المجموعة | مجرد `pytest` في الوحدة 05 يشغّل مجموعة اختبارات الوحدة فقط | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 اختبارًا ناجحًا | ناجح |

## تعريفات الإنجاز في خارطة الطريق

| المرحلة | تعريف الإنجاز | الحالة |
| --- | --- | --- |
| الآن | لا ادعاء بوجود مصافحة عامة أو استدعاء أول في مسار المتعلّم | متحقق: أُعيدت صياغة دروس Inspector والعميل؛ ويرسل النص المشترك `tools/list` أول |
| الآن | يفشل اختبار التخزين المؤقت إذا تداخلت المفاتيح بين الجهات الرئيسية | متحقق: `test_caching.py` اختبارات التقسيم وتبديل المتصل |
| الآن | تحدد CI إصدار المنبع الدقيق ومراجعته والسيناريو؛ وتجعل تركيبة اختبار سلبية المهمة تفشل | متحقق: `conformance.yml` يثبّت الإصدار والمراجعة ومجموعة المتطلبات؛ `broken_server.py` يفشل `sep-2575`. [أدلة GitHub Actions](#observed-github-actions) عند المراجعة المحددة |
| الآن | تم تقييم تصحيح .NET | مُنجز: تمت مراجعة 2.4.1 وتحديث التثبيتات |
| التالي | تم التقاط مسارين منفصلين | مُنجز: مسجل الأسلاك 3.19 |
| التالي | تظل المهمة قائمة بعد إعادة تشغيل العميل؛ ولا تُستخدم المهام دون تفعيل صريح | مُنجز: `test_tasks.py` |
| التالي | الترويسة/تم التحقق من اتساق المتن والهوية | مُنجز: اختبارات البوابة |
| التالي | لا يتطلب أي اختبار بيانات اعتماد الإنتاج | المُصدِرات المحلية، والأطراف النظيرة عبر loopback، والبيانات المجمدة فقط |
| لاحقًا | مصفوفة الإمكانات مع أدلة أو سبب UNVERIFIED لكل خلية | مُنجز: [مصفوفة الإمكانات](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| لاحقًا | ملاحظات رصد عن بُعد مؤرخة | مُنجز لنقطة نهاية Learn العامة: [إطارات مؤرخة بالتوقيت العالمي المنسق (UTC) وإمكانية إعادة الإنتاج](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) تميّز بين اختبار يوليو المتوقع عدم دعمه وبين فهرس بتاريخ 2025-06-18. يظل كل من Foundry والمضيفين التفاعليين UNVERIFIED |
| لاحقًا | أعِد التحقق من إضافات Beta والهدف المحدد لمارس 2027 بعد النشر | مؤجل إلى حين توفر إصدار مستقر ذي وسم، وفقًا لما يقتضيه الموجز |

### مواءمة قبول التنفيذ

لم تكن بوابة اختبار الخادم في مرحلة الآن هي كامل التوصية الواردة في §3. وتوفر
المتابعة عميل SDK يراعي السيناريوهات، وجميع سيناريوهات العميل الـ32 المطلوبة،
ومهمة CI منفصلة للعميل ونتائج محفوظة. ولا تزال
[قيود المطابقة](../.github/conformance/README.md#read-the-results-with-care)
تفصل بين تغطية التجهيزات الكاملة وخادم السلة الأساسية، وبين
السيناريوهات المعلوماتية غير المدعومة والإخفاقات المطلوبة.

تمت مواءمة بنود التنفيذ التي كانت مفتوحة سابقًا مع عمليات الإيداع الخاصة بها
وأدلة التنفيذ. ويُستثنى تتبع الترجمة بناءً على طلب المستخدم
لأن الترجمات تُنشأ تلقائيًا.

## القرارات الافتراضية والقرارات التي لم تُحسم

ينبغي للمشرفين تأكيد هذه الخيارات الافتراضية.

1. **بوابة التشغيل التفاعلي المطلوبة:** Python وTypeScript. هدف
   المطابقة الأساسي هو خادم Python للدرس 3.17.
2. **الإضافات المضمونة:** Apps (مستقرة) وTasks (تجريبية). وكل ما عدا ذلك
   اختياري.
3. **النشر السحابي المدفوع:** خيار اختياري، وليس نتيجة خاضعة للتقييم.
4. **لا يوجد وعد بتغطية كل خلية:** حدود إضافات Java، والتحفظان المتعلقان بالخدمات المستضافة،
   ووحدة Go المفقودة موضحة في مصفوفة الإمكانات.
5. **تثبيت إصدار المطابقة:** حدد الموجز الإصدار v0.1.16، الذي يسبق متطلبات يوليو
   . تثبّت البوابة `0.2.0-alpha.12` عند `c37eec8` مع
   `--requirements 2026-07-28`. استبدله بأول إصدار مستقر
   يتضمن مجموعة يوليو.

### ملاحظات المشرف

- TypeScript وC# وRust `Auto` تعود إلى `initialize` بعد استخدام stdio
  `-32010`. تحمي المختبرات من هذا التراجع؛ وهذا الإجراء للتدريب وليس
  قاعدة في المواصفات. لم يُقدَّم أي بلاغ إلى المشروع الأصلي بعد.
- يظهر وكيل npm الداخلي في عناوين URL `resolved` لبعض ملفات القفل.
- ما زالت عينات Aspire وFoundry تجلب حزم MCP أقدم بشكل انتقالي.
- `openai==3.61.0` (تثبيت Dependabot من المشروع الأصلي) لم يكن موجودًا على مرآة
  آلة البناء؛ لذلك تعذّر إعادة إنتاج تثبيت CI للوحدة 05 محليًا.
- markdownlint (القواعد الافتراضية) لا يُظهر أي مخالفات جديدة للقواعد مقارنةً بالالتزام الأساسي، باستثناء طول السطر
  MD013، وهو خط الأساس الحالي (وخرق واحد لـMD034 في) . أُبقي عنوان البريد الإلكتروني المجرد هذا عن قصد:
  `08-BestPractices/tool-design/README.md`للتأكد من أن README
  `test_lesson_readme_lists_every_fixture_request` يتضمن كل طلب تجهيزات حرفيًا.
  يتضمن كل طلب تجهيزات حرفيًا.

## عناصر UNVERIFIED

| العنصر | السبب |
| --- | --- |
| عمليات التشغيل المحلية على Windows باستخدام Python 3.13.17 | لم يتوفر محليًا سوى 3.13.14؛ وقد ضُبط سير عمل Linux المرصود على 3.13.17 |
| الاستعادة من npm وPyPI العامين | أُجريت عمليات الاستعادة باستخدام مرآة داخلية |
| السيناريوهات المعلوماتية لبوابة العميل | تُحتفظ بسبع حالات امتداد/غير منفذة بعد الإصدار باعتبارها غير مدعومة، ولا تُحتسب ضمن تقييم يوليو. أما السيناريوهات المطلوبة فتُختبر |
| Inspector 2.17.0 | يتطلب جلسة متصفح تفاعلية |
| سياسة APIM | لم تُطبّق؛ إذ تتطلب بوابة مدفوعة |
| نشر ACA بنسختين متماثلتين | خيار اختياري مدفوع |
| Entra أو Okta حقيقيان، وتدفق متصفح SAML أو PKCE | المُصدِرات المحلية فقط، عن قصد |
| عينات Rust المحلية على Windows التي تحتاج إلى مترجم C | لا يوجد مترجم على الجهاز المحلي؛ وقد نجحت مهام CI الخاصة بعيناتها على Linux عند المراجعة المحددة |
| تكامل مضيف AI Toolkit في الوحدة 10 | نجحت مهمة CI لعينته دون اتصال؛ لكن ذلك لا يختبر مضيف AI Toolkit الحقيقي |
| مراجعات Foundry المستضافة والتشغيل البيني مع المضيف التفاعلي | لا تغطي الملاحظة عن بُعد المؤرخة سوى نقطة نهاية Learn العامة وعميل Python SDK؛ ولم يُستخدم أي عنوان مستأجر أو بيانات اعتماد حقيقية أو Inspector أو VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` من طرف نظير حقيقي | تستخدم المجموعة SDK مباشرةً؛ ولا يوجد طرف نظير مجمّد يرسل هذه الأخطاء، لذا تنقلها آلية نقل بديلة |
| مواصفات Tasks بعد `ext-tasks@cc9aaac` | قد يتغير امتداد Beta |
| Tasks في TypeScript أو Rust؛ وRust 3.18؛ والاشتراكات غير المكتوبة بـPython | خارج نطاق اللغات المطلوبة في الموجز |

## متابعة الترجمة

مستثناة بناءً على طلب المستخدم: تُنشأ الترجمات تلقائيًا.
لم تُغيّر أي ملفات مترجمة أو إعدادات للترجمة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# بطاقة ترحيل Java

> يستهدف هذا الدرس [مواصفة MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استخدم هذه البطاقة لنقل نظير MCP مكتوبًا بـJava من مراجعة 2025-11-25 إلى
2026-07-28. وهي تغطي التكافؤ في الميزات الأساسية فقط، ولا تتضمن تمارين على الإضافات.

## اختيار المكتبة

- **حزمة SDK الرسمية.** استخدم MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  توجد واجهة API الخاصة بـ2026-07-28 في `io.modelcontextprotocol.modern.server` (نقطة
  الدخول `McpServer`) و `io.modelcontextprotocol.modern.client` (نقطة الدخول
  `McpClient`). أما `io.modelcontextprotocol.server` و
  `io.modelcontextprotocol.client` فلم تتغير، ولا تزال تتحدث وفق
  المراجعات الأقدم. تختار البروتوكول باختيار الحزمة. راجع
  [ملاحظات إصدار 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  و
  [دليل الخادم الحديث](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** حدّد البروتوكول الحديث صراحةً. من دون إعداد
  يظل الخادم أو الاتصال على البروتوكول القديم:
  - الخادم: `spring.ai.mcp.server.protocol=MODERN`. راجع
    [MCP 2026-07-28 («الحديثة») الخوادم](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - العميل: اضبط `protocol: MODERN` على كل
    `spring.ai.mcp.client.streamable-http.connections.<name>` نقطة دخول. راجع
    [MCP 2026-07-28 («الحديثة») الاتصالات](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** ليست حزمة MCP SDK الرسمية. ولا تسرد قائمة
  [حزم SDK](https://modelcontextprotocol.io/docs/sdk) حزمة
  `modelcontextprotocol/java-sdk` Java. ولا يثبت نموذج LangChain4j
  التوافق مع 2026-07-28.

## عديم الحالة القديم ليس عديم الحالة لشهر يوليو

يتحدث الخادم القديم عديم الحالة في حزمة SDK (`McpStatelessSyncServer` باستخدام
`HttpServletStatelessServerTransport`) إصدار 2025-11-25 وما قبله
من المراجعات. وتشغيله من دون جلسات لا يجعله خادمًا متوافقًا مع 2026-07-28.
توضح ملاحظات إصدار 2.2.0 أن البروتوكول الجديد وضع في حزمة مستقلة «لتمييز
هذا البروتوكول
«الحديث عديم الحالة» عن «التنفيذ القديم عديم الحالة»».

## ما الذي تغيّر

- لا يوجد `initialize` مصافحة. يرفض الخادم الحديث `initialize`
  مع إصدار غير مدعوم. وتستدعي العملاء `server/discover`، أو يرسلون
  طلبًا مباشرةً.
- يحمل كل طلب إصدار البروتوكول وإمكانات العميل ومعلومات
  العميل في `_meta`. وتؤدي إزالة الغلاف إلى خطأ Invalid Params (`-32602`)، أما
  الإصدار غير المدعوم فيؤدي إلى `-32022`.
- لا يوجد `Mcp-Session-Id` ترويسة. وتُخزَّن الحالة في معرّفات يصدرها الخادم
  وترتبط بالمتصل.
- ترسل عملاء HTTP `Mcp-Method` و `Mcp-Name`، ويتحقق الخادم منهما
  مقارنةً بنص الطلب (`-32020` عند عدم التطابق).
- استُبدلت الطلبات التي يبدأها الخادم بطلبات متعددة الجولات: إذ
  يعيد الخادم نتيجة مع `resultType: "input_required"`. أما الجذور و
  أخذ العينات والتسجيل فهي
  [مهملة](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  راجع
  [سجل التغييرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## المستوى والإضافات

تُصنّف Java ضمن المستوى 2 في [قائمة حزم SDK](https://modelcontextprotocol.io/docs/sdk).
وتذكر [صفحة مستويات حزم SDK](https://modelcontextprotocol.io/community/sdk-tiers) أن
حزم SDK من المستوى 2 «تتم صيانتها بنشاط وتسعى إلى تحقيق دعم كامل للمواصفات». ولا يضمن أي مستوى دعم الإضافات؛ إذ تذكر الصفحة نفسها أن
«إضافات البروتوكول مثل Tasks ليست مطلوبة لأي مستوى». وتدرج Java SDK
2.2.0 ‏Tasks ضمن «غير مدعومة بعد» لخادم
الخادم
[وتدرج «الإضافات، بما فيها Tasks» لعميل](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
العميل
[لذا لا تدّعِ دعم Java للإضافات استنادًا إلى هذه البطاقة.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
لا تدّعِ دعم Java للإضافات استنادًا إلى هذه البطاقة.

## تشغيل فحص التكافؤ

ينفّذ منفذ Java لـ
[درس النواة عديمة الحالة](../../17-stateless-core/solution/java/README.md) الاختبارات نفسها غير المرتبطة بلغة بعينها التي تنفذها حلول Python وTypeScript وC
وحلول C.# الحلول.
استخدم Temurin JDK 25.0.5.1+2 وMaven 3.9.x وPython 3.13.17. من
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

توقّع ما يلي:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **اختبار البروتوكول:** `Ran 5 tests` و `OK`.
- **اختبار النص المتبادل:** `Ran 1 test` و `OK`. يعيد الاختبار تشغيل الخطوات التسع جميعها
  من النص المتبادل المشترك على مستوى الاتصال.

تغطي هذه الفحوصات الاكتشاف والغلاف المرفق بكل طلب وأخطاء الإصدارات،
وتلميحات التخزين المؤقت مع ترتيب ثابت للأدوات، ومقبضًا مرتبطًا بالمتصل عبر
نسختين متماثلتين. لكنها لا تغطي الطلبات متعددة الجولات،
`subscriptions/listen`أو الموارد أو أي إضافة.

## تشغيل تمرين النظير القديم

يربط تمرين النظير القديم لـ [Java](../solution/java/README.md) عملاء SDK 2.2.0 الحديثين والقدامى
بنظراء Python المجمّدين أنفسهم الذين يستخدمهم حل Python، ويتحقق من الاتصال. استخدم JDK وMaven نفسيهما، وPython 3.10 أو
إصدارًا أحدث باعتباره
المتطلب `python`. من
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

توقّع `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. وقد رصدت الاختبارات
ما يلي بشأن SDK 2.2.0:

- **لا يوجد تراجع تلقائي.** لا يرسل العميل الحديث مطلقًا
  `initialize`، بينما يرسل العميل القديم ذلك دائمًا. اختيار الحزمة يعني
  اختيار الحقبة، لذا لا يعود الحل إلى البديل إلا إذا اخترت ذلك.
- **لا يجري العميل الحديث استكشافًا تلقائيًا.** استدعِ `discover()` أولًا.
  ومن دونه، ينجح طلب `tools/call` إلى نظير يعمل بإصدار 2025-11-25 من دون خطأ،
  لأن العميل يتعامل مع غياب `resultType` على أنه مكتمل. ولا يكشف ذلك إلا
  فحص التتبّع.
- **لا يتحقق العميل الحديث من `structuredContent`** مقابل
  `outputSchema`. ويتحقق الحل باستخدام
  `JsonSchemaValidator`الخاص بحزمة SDK. ولا يتحقق العميل القديم إلا عند استدعاء
  `enableCallToolSchemaCaching(true)`.
- **تصل استجابات HTTP 401 و403 على هيئة `McpHttpStatusException`** مع الحالة،
  والترويسات ونص الاستجابة، لذلك يبقى التحدي محفوظًا. أما `WWW-Authenticate` الحل
  فلا يرسل مطلقًا `initialize` بعدها.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
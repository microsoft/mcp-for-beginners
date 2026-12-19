# نواة عديمة الحالة باستخدام Java

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تعلّم الاكتشاف والبيانات الوصفية لكل طلب والمقابض الصريحة والتفويض بين النسخ المتماثلة
باستخدام Java SDK الرسمي لـ MCP. اقرأ
[الدرس والتحذير بشأن الهوية المحلية فقط](../../README.md) قبل تشغيل وضع HTTP
.

يستخدم هذا المنفذ واجهة SDK الحديثة فقط، `io.modelcontextprotocol.modern`. وهو
لا يستخدم الحزم القديمة `io.modelcontextprotocol.server` و
`io.modelcontextprotocol.client` ولا حزم Spring. ويتصرف مثل حلول Python،
وTypeScript وC# ويجتاز الاختبارات نفسها المحايدة لغويًا.

## المتطلبات الأساسية والإعداد

استخدم Eclipse Temurin JDK 25.0.5.1+2 وApache Maven 3.9.x وPython 3.13.17 لتشغيل
مشغّلات الاختبار القياسية المضمّنة في المكتبة. في هذا الدليل:

```powershell
mvn -B -ntp clean verify
```

يُجمّع هذا باستخدام `--release 25`ويشغّل ثلاثة اختبارات JUnit، ويبني ملفي
jar قابلين للتشغيل: `target\server.jar` و `target\client.jar`. يعامل التجميع
التحذيرات على أنها أخطاء.

الإصدارات المثبّتة هي:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` بالإضافة إلى محوّل JSON من Jackson 3
  لتحويل البيانات).
- `tomcat-embed-core` 11.0.29، حاوية servlet التي تشغّلها SDK الخاصة بـ
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20، التي تسجّل إلى stderr كي يظل STDIO نظيفًا.
- JUnit 6.1.3.

تجلب SDK نفسها `reactor-core` 3.9.0-RC1، وهو الإصدار الذي
`mcp-core` تحدده 2.2.0. لا يتجاوز هذا النموذج هذا الإصدار.

توجد الملفات المصدرية في `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` ويضم الأداتين ومخزن السلال المشترك:
  مقابض تصدرها الخوادم وترتبط بالمتصل، وتنتهي صلاحيتها بعد 300 ثانية، وحدًا أقصى
  قدره 100 سلة.
- `StatelessServer.java` يشغّل خادمًا واحدًا من SDK `McpServer` على STDIO، أو باستخدام `--http`
  يشغّل نسختين متماثلتين من Tomcat خلف بوابة.
- `LocalBoundary.java` هو مرشح servlet يتحقق من Origin وHost و
  رمز التعليم. ويمرر المتصل إلى SDK عبر سياق
  النقل.
- `Gateway.java` هي بوابة HTTP تعمل بأسلوب التناوب وتضيف ترويسة `X-Replica` إلى
  كل استجابة.
- `StatelessClient.java` هو عميل SDK: اكتشاف، واختبار إصدار غير مدعوم، وتلميحات ذاكرة التخزين المؤقت، ومقبض يواصل العمل على نسخة متماثلة أخرى.
  هو عميل SDK: الاكتشاف، واختبار إصدار غير مدعوم، وتلميحات ذاكرة التخزين المؤقت، ومقبض يواصل العمل على نسخة متماثلة أخرى.

## التشغيل

```powershell
java -jar target\client.jar
```

يشغّل العميل `target\server.jar` عبر STDIO ويطبع:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

يثبّت العميل المراجعة وينفّذ اكتشافًا فعليًا، من دون
رجوع إلى الواجهة القديمة.

لتشغيل HTTP، اترك هذا الخادم قيد التشغيل:

```powershell
java -jar target\server.jar --http
```

يطبع `{"url":"http://127.0.0.1:8017/mcp"}`. استخدم `--port 0` لاختيار منفذ
متاح. في نافذة طرفية أخرى:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

توقّع `Created on A; continued on B` (أو `B` ثم `A`) و
`Documents: guide`. أوقف الخادم باستخدام Ctrl+C.

## التحقق

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

توقّع:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **اختبار البروتوكول:** خمسة اختبارات ناجحة.
- **اختبار سجل المحادثة:** اختبار ناجح واحد يعيد تشغيل الخطوات التسع كلها في
  سجل الاتصال المشترك.
- **المفتش:** أداتين مدرجتين بهذا الترتيب: `create_basket` ثم
  `add_document`.

تشغّل الاختبارات خوادمها الخاصة وتوقفها. توجد معلومات مصدر واجهات API وحدود الأدلة
في [الدرس](../../README.md#inspector-and-source-provenance).

## ما الذي تفعله Java SDK هنا وما الذي لا تفعله

تتولى SDK جوهر البروتوكول. ويعتمد هذا النموذج عليها في ما يلي:

- `server/discover` والغلاف الخاص بكل طلب. يؤدي الطلب الذي لا يتضمن `_meta` إلى استجابة Invalid Params
  `_meta` . أما الإصدار غير المدعوم فيؤدي إلى (`-32602`)مع إدراج الإصدارات المدعومة في
  `-32022`. `data.supported`.
- تلميحات ذاكرة التخزين المؤقت. `ToolsFeature.ofSync` تكون القيمة الافتراضية `tools/list` هي `ttlMs=0` و
  `cacheScope=private`. يعيد المستودع الأدوات بترتيب ثابت.
- التحقق من تطابق `Mcp-Method` والترويسات `Mcp-Name` مع متن الطلب، مع إصدار
  `-32020` عند عدم التطابق.
- التحقق من وسيطات الأدوات والنتائج المهيكلة مقابل مخططات الإدخال
  والإخراج الخاصة بكل أداة.
- عمليات التحقق من ترويسة Host عبر `DefaultServerTransportSecurityValidator`.
- لا توجد ترويسة جلسة عبر HTTP. يُعالَج كل طلب على حدة، ولذلك يمكن
  للبوابة إرساله إلى أي من النسختين المتماثلتين.

يضيف النموذج بعض الأمور بنفسه، وبعض الأجزاء غير مطبّقة:

- **التحقق من Origin.** لا يقبل الدرس إلا `http` Origins الخاصة بـ
  `localhost` أو `127.0.0.1`؛ وتؤدي Origins الفارغة وغير المحلية إلى استجابة 403.
- **هوية المتصل.** إن ربط رمز bearer بالمتصل هو شيفرة نموذجية، ولا
  يقبل سوى رمزي التعليم المحليين الموثقين. وتوفر SDK نقطة الربط التي تمرر المتصل إلى الأدوات. أما عبر STDIO، فلا توجد
  `contextExtractor` ترويسات، لذا يكون المتصل
  هو `local-process`.
- **اختبار إصدار غير مدعوم.** يرسل عميل SDK دائمًا إصدار البروتوكول الخاص به.
  ينشئ العميل غلاف الطلب `1900-01-01` يدويًا، ثم
  يرسله باستخدام طريقة النقل في SDK المسماة `exchange` .
- **النسخ المتماثلة والبوابة.** تعمل النسختان المتماثلتان داخل JVM واحدة وتتشاركان مخزن السلال
  والمفتاح الذي يحمي حالة الطلب متعددة جولات الذهاب والإياب. أما مجموعة من
  العمليات المنفصلة فتحتاج إلى قاعدة بيانات ومفتاح مشترك مُعدّ. والبوابة
  شيفرة نموذجية وليست جزءًا من SDK.
- **لم يُختبر.** الطلبات متعددة جولات الذهاب والإياب (`input_required`),
  `subscriptions/listen`، كما أن SDK تدعم الموارد، لكن الدرس لا يستخدمها
  لذلك لا تتحقق الاختبارات منها.
- **غير مدعوم.** امتداد Tasks غير مدعوم في Java SDK 2.2.0
  ([الخادم](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [العميل](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  لا يدّعي هذا النموذج دعم الامتداد.
- **استقرار واجهة API.** قد تتغير واجهة API الحديثة في الإصدارات الثانوية حتى الإصدار 3.0.
- **أدلة العمل المؤقتة.** ينشئ Tomcat أدلة عمل مؤقتة فارغة ضمن
  `%TEMP%\mcp-for-beginners-17-java`. يمكنك حذفها بعد التشغيل.

## الفروق في الترحيل

فيما يلي التغييرات مقارنة بخادم Java مكتوب للمراجعة 2025-11-25.
المصادر:
[ملاحظات إصدار Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[سجل التغييرات](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[خادم MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[عميل MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
و [سجل تغييرات المواصفة](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
للاطلاع على تغييرات واجهة API ضمن سلسلة 2.x، راجع
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **اختيار واجهة API.** يستخدم الخادم الذي يعود إلى حقبة 2025-11-25 الواجهة القديمة
  `io.modelcontextprotocol.server.McpServer`. أما هذا الخادم فيستخدم
  `io.modelcontextprotocol.modern.server.McpServer`. ويُختار البروتوكول
  باختيار الحزمة؛ فلا يحدث أي تبديل تلقائيًا.
- **المصافحة.** اختفى تبادل `initialize` و `notifications/initialized` . يرفض الخادم الحديث
  بخطأ إصدار غير مدعوم. تستدعي العملاء `initialize` ، أو ترسل طلبًا مباشرةً.
  الإمكانات والإصدار `server/discover`كانت هذه تُتفاوض مرة واحدة لكل اتصال. الآن
- **يحمل كل طلب هذه المعلومات ضمن.** ، و
  الجلسات `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`لا توجد ترويسة
  `clientInfo`).
- **ولا حالة لكل جلسة..** لا يرسل الخادم ترويسة جلسة. وتُخزّن الحالة في مقابض يصدرها الخادم `Mcp-Session-Id` وترتبط بالمتصل.
  ترويسات HTTP
  يرسل العملاء
- **و.** ، ويتحقق الخادم من `Mcp-Method` تطابقها `Mcp-Name`مع متن الطلب.
  الفهارس
- **استُبدلت المواصفات المسجلة على الخادم بـ.** مستودعات تنفذها، مثل
  مع تلميحات `McpSyncToolRepository`ذاكرة التخزين المؤقت.
  الطلبات من الخادم إلى العميل
- **استُبدلت وظائف أخذ العينات والاستثارة والجذور وping بـ.** النتائج. وقد أُهملت الجذور وأخذ العينات والتسجيل.
  الخيار القديم عديم الحالة `input_required` مع
  ليس بروتوكول 2026-07-28. فهو لا يزال

يتحدث بإصدارات 2025-11-25 وما قبلها. وتذكر ملاحظات إصدار 2.2.0 أن الحزمة الحديثة (`McpStatelessSyncServer` موجودة «لتمييز هذا البروتوكول "الحديث عديم الحالة" عن تطبيق
`HttpServletStatelessServerTransport`) "القديم عديم الحالة"». إذا كنت تستخدم Spring AI 2.1.0، فاختر الوضع
صراحةً؛ فالإعداد الافتراضي القديم لا يجعل الخادم متوافقًا مع
المواصفة.
إذا كنت تستخدم Spring AI 2.1.0، فاختر الوضع صراحةً؛ فالإعداد الافتراضي القديم لا يجعل الخادم متوافقًا مع
`MODERN` مواصفة 2026-07-28
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
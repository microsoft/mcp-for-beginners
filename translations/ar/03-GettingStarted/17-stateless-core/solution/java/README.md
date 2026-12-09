# نواة عديمة الحالة باستخدام Java

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تعرّف على الاكتشاف، والبيانات الوصفية لكل طلب، والمقابض الصريحة، والتفويض
عبر النسخ المتماثلة باستخدام حزمة SDK الرسمية لـ MCP بلغة Java. اقرأ
[الدرس والتحذير بشأن الهوية المحلية فقط](../../README.md) قبل تشغيل وضع
HTTP.

يستخدم هذا المنفذ واجهة SDK الحديثة فقط، `io.modelcontextprotocol.modern`. ولا
يستخدم الحزمتين القديمتين `io.modelcontextprotocol.server` و
`io.modelcontextprotocol.client`، ولا Spring. وهو يعمل مثل حلول Python و
TypeScript وC#، ويجتاز الاختبارات نفسها المحايدة لغويًا.

## المتطلبات الأساسية والإعداد

استخدم Eclipse Temurin JDK 25.0.5.1+2 وApache Maven 3.9.x وPython 3.13.17 لتشغيل
أدوات الاختبار المعتمدة على المكتبة القياسية. في هذا المجلد:

```powershell
mvn -B -ntp clean verify
```

يؤدي هذا إلى التجميع باستخدام `--release 25`، وتشغيل ثلاثة اختبارات JUnit، وإنشاء ملفي
jar قابلين للتشغيل: `target\server.jar` و`target\client.jar`. يعامل التجميع
التحذيرات على أنها أخطاء.

الإصدارات المثبتة هي:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` بالإضافة إلى مُعيّن JSON من
  Jackson 3).
- `tomcat-embed-core` 11.0.29، حاوية servlet التي تشغّل
  `HttpServletMcpTransport` الخاصة بحزمة SDK.
- `slf4j-simple` 2.0.20، الذي يسجّل إلى stderr ليظل STDIO نظيفًا.
- JUnit 6.1.3.

تتضمن حزمة SDK نفسها `reactor-core` 3.9.0-RC1، وهو الإصدار الذي
تعلنه `mcp-core` 2.2.0. لا يتجاوز هذا المثال هذا الإصدار.

توجد الملفات المصدرية في `src\main\java\com\microsoft\mcp\sample\stateless\`:

- يحتوي `BasketTools.java` على الأداتين ومخزن السلال المشترك:
  مقابض تصدرها الخوادم وترتبط بالمتصل، وانتهاء صلاحية بعد 300 ثانية، وحد أقصى
  يبلغ 100 سلة.
- يشغّل `StatelessServer.java` مثيلًا واحدًا من SDK `McpServer` عبر STDIO، أو باستخدام `--http`
  يشغّل نسختين متماثلتين من Tomcat خلف بوابة.
- `LocalBoundary.java` هو مرشح servlet يتحقق من Origin وHost
  ورمز تعليمي. ويمرر المتصل إلى SDK عبر سياق النقل.

- `Gateway.java` هو بوابة HTTP تعمل بنظام التناوب، وتضيف ترويسة `X-Replica`
  إلى كل استجابة.
- `StatelessClient.java` هو عميل SDK: الاكتشاف، واختبار إصدار غير مدعوم،
  وتلميحات التخزين المؤقت، ومقبض يواصل العمل على نسخة متماثلة أخرى.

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

يثبّت العميل المراجعة وينفّذ اكتشافًا فعليًا، من دون الرجوع إلى
أي آلية قديمة.

لتشغيل HTTP، اترك هذا الخادم قيد التشغيل:

```powershell
java -jar target\server.jar --http
```

يطبع `{"url":"http://127.0.0.1:8017/mcp"}`. استخدم `--port 0` لاختيار
منفذ متاح. في نافذة طرفية أخرى:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

توقّع ظهور `Created on A; continued on B` (أو `B` ثم `A`) و
`Documents: guide`. أوقف الخادم باستخدام Ctrl+C.

## التحقق

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.17.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

توقّع ما يلي:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **اختبار البروتوكول:** اجتياز خمسة اختبارات.
- **اختبار النص المسجل:** اجتياز اختبار واحد يعيد تشغيل الخطوات التسع كلها في
  سجل التبادل المشترك.
- **المفتش:** أداتان مدرجتان، بالترتيب: `create_basket` ثم
  `add_document`.

تشغّل الاختبارات خوادمها الخاصة وتوقفها. تجد مصدر واجهة API وحدود الأدلة
في [الدرس](../../README.md#inspector-and-source-provenance).

## ما تفعله حزمة SDK لـ Java وما لا تفعله هنا

تتولى حزمة SDK جوهر البروتوكول. يعتمد هذا المثال عليها في ما يلي:

- `server/discover` وغلاف `_meta` لكل طلب. الطلب الذي لا يحتوي على
  `_meta` يتلقى خطأ Invalid Params (`-32602`). أما الإصدار غير المدعوم فيتلقى
  `-32022`، مع إدراج الإصدارات المدعومة في `data.supported`.
- تلميحات التخزين المؤقت. تضبط `ToolsFeature.ofSync` القيمة الافتراضية لـ `tools/list` على `ttlMs=0` و
  `cacheScope=private`. ويعيد المستودع الأدوات بترتيب ثابت.
- التحقق من تطابق ترويستي `Mcp-Method` و`Mcp-Name` مع متن الطلب، وإرجاع
  `-32020` عند عدم التطابق.
- التحقق من صحة وسائط الأدوات والنتائج المنظّمة وفق مخططات الإدخال
  والإخراج لكل أداة.
- التحقق من ترويسة Host عبر `DefaultServerTransportSecurityValidator`.
- عبر HTTP، لا توجد ترويسة جلسة. يُعالج كل طلب على حدة، لذا يمكن
  للبوابة توجيهه إلى أي من النسختين المتماثلتين.

يضيف المثال بعض الأمور بنفسه، وبعض الأجزاء غير مطبّقة:

- **التحقق من Origin.** لا يقبل الدرس إلا Origins من `http` لـ
  `localhost` أو `127.0.0.1`؛ أما Origins الفارغة وغير المحلية فتتلقى 403.
- **هوية المتصل.** ربط الرمز الحامل بالمتصل هو شيفرة نموذجية،
  ولا يقبل إلا رمزي التعليم المحليين الموثقين. توفّر SDK
  نقطة الربط `contextExtractor` التي تمرّر المتصل إلى الأدوات. عبر STDIO لا توجد
  ترويسات، لذا تكون قيمة المتصل `local-process`.
- **اختبار إصدار غير مدعوم.** يرسل عميل SDK دائمًا إصدار البروتوكول الخاص به.
  ينشئ العميل غلاف الطلب `1900-01-01` يدويًا، ثم
  يرسله عبر طريقة `exchange` الخاصة بنقل SDK.
- **النسخ المتماثلة والبوابة.** تعمل النسختان المتماثلتان في JVM واحدة، وتتشاركان مخزن
  السلال والمفتاح الذي يحمي حالة الطلبات متعددة الجولات. أما مجموعة من
  العمليات المنفصلة فتحتاج إلى قاعدة بيانات ومفتاح مشترك مُهيأ. البوابة
  شيفرة نموذجية وليست جزءًا من SDK.
- **غير مختبَر.** تدعم SDK الطلبات متعددة الجولات (`input_required`)،
  و`subscriptions/listen`، والموارد، لكن الدرس لا يستخدمها
  لذا لا تتحقق الاختبارات منها.
- **غير مدعوم.** لا تدعم حزمة SDK Java 2.2.0 امتداد Tasks
  ([الخادم](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)،
  [العميل](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  ولا يدّعي هذا المثال دعم الامتدادات.
- **استقرار واجهة API.** قد تتغير الواجهة الحديثة في الإصدارات الفرعية حتى الإصدار 3.0.
- **مجلدات العمل المؤقتة.** ينشئ Tomcat مجلدات عمل مؤقتة فارغة ضمن
  `%TEMP%\mcp-for-beginners-17-java`. يمكنك حذفها بعد التشغيل.

## الفروقات في الترحيل

هذه هي التغييرات مقارنةً بخادم Java مكتوب لمراجعة 2025-11-25.
المصادر: ملاحظات إصدار
[حزمة SDK Java 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)،
[سجل التغييرات](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md)،
[خادم MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md)،
[عميل MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md)،
و[سجل تغييرات المواصفة](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
للاطلاع على تغييرات واجهة API ضمن سلسلة 2.x، راجع
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **اختيار واجهة API.** يستخدم الخادم من حقبة 2025-11-25 واجهة
  `io.modelcontextprotocol.server.McpServer` القديمة. أما هذا الخادم فيستخدم
  `io.modelcontextprotocol.modern.server.McpServer`. يُختار البروتوكول
  باختيار الحزمة؛ ولا يحدث أي تبديل تلقائي.
- **المصافحة.** انتهى تبادل `initialize` و`notifications/initialized`.
  يرفض الخادم الحديث `initialize` بخطأ إصدار غير مدعوم.
  تستدعي العملاء `server/discover` أو يرسلون طلبًا مباشرةً.
- **الإمكانات والإصدار.** كان التفاوض عليها يتم مرة واحدة لكل اتصال. أما الآن،
  فيحملها كل طلب ضمن `_meta`
  (`io.modelcontextprotocol/protocolVersion` و`clientCapabilities` و
  `clientInfo`).
- **الجلسات.** لا توجد ترويسة `Mcp-Session-Id` ولا حالة خاصة بكل جلسة.
  لا يرسل الخادم أي ترويسة جلسة. وتُخزّن الحالة في مقابض يصدرها الخادم
  وترتبط بالمتصل.
- **ترويسات HTTP.** يرسل العملاء `Mcp-Method` و`Mcp-Name`، ويتحقق الخادم
  من تطابقهما مع متن الطلب.
- **الفهارس.** تُستبدل المواصفات المسجّلة على الخادم
  بمستودعات تنفذها، مثل `McpSyncToolRepository`، مع تلميحات
  التخزين المؤقت.
- **الطلبات من الخادم إلى العميل.** يُستعاض عن أخذ العينات والاستنطاق والجذور واختبار الاتصال
  بنتائج `input_required`. وقد أُهملت الجذور وأخذ العينات والتسجيل.


الخيار القديم عديم الحالة (`McpStatelessSyncServer` مع
`HttpServletStatelessServerTransport`) ليس بروتوكول 2026-07-28. فهو لا يزال
يتحدث بإصداري 2025-11-25 والإصدارات الأقدم. وتقول ملاحظات إصدار 2.2.0 إن الحزمة الحديثة
موجودة «لتمييز هذا البروتوكول "الحديث عديم الحالة" عن
التطبيق "القديم عديم الحالة"». إذا كنت تستخدم Spring AI 2.1.0، فاختر وضع
`MODERN` صراحةً؛ فالإعداد الافتراضي القديم لا يجعل الخادم متوافقًا مع
2026-07-28.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
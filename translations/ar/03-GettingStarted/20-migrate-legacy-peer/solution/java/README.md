# تمرين النظير القديم في Java

> يستهدف هذا الدرس [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

هذه هي نسخة Java من تمرين النظير القديم والنظير الحديث في الدرس/الحديث. أنت
توصّل
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
بالنظراء المجمّدين أنفسهم الذين يستخدمهم [حل Python](../python/README.md) ،
ثم تثبت من حركة البيانات عبر الشبكة أي مراجعة للبروتوكول جرى تشغيلها. ويغطي الميزات الأساسية
فقط. لا توجد تمارين إضافية خاصة بـ Java.

لا يتضمن Java SDK 2.2.0 أي تراجع تلقائي. ولا يتحدث عميله الحديث
(`io.modelcontextprotocol.modern.client`) إلا بإصدار 2026-07-28، ولا يرسل مطلقًا
الطلب `initialize`. أما عميله القديم (`io.modelcontextprotocol.client`)
فيتحدث بإصدارات 2025، ويبدأ دائمًا بـ `initialize`. ولا ينتقل أيٌّ منهما
إلى الآخر. لذا يجعل هذا الحل خفض الإصدار خيارًا صريحًا
يجب اختياره، وتُظهر الاختبارات أن العميل الذي يتطلب 2026-07-28
يفشل بوضوح مع النظير القديم بدلًا من أن يعمل بصمت بإصدار 2025-11-25.

اقرأ [الدرس](../../README.md) و
[بطاقة الترحيل إلى Java](../../cards/java.md) أولًا. فهما يشرحان القواعد التي تتحقق منها
هذه المجموعة.

## المتطلبات الأساسية

- Temurin JDK 25 (تم التحقق باستخدام 25.0.5.1+2) وMaven 3.9.x (تم التحقق باستخدام
  3.9.11).
- Python 3.10 أو إصدار أحدث على `PATH` باسم `python`. لا تستخدم النظائر إلا
  مكتبة Python القياسية، لذا لن تحتاج إلى تثبيت أي شيء لها. وإذا كان اسم
  المفسّر لديك مختلفًا، فعيّن متغير البيئة `PYTHON` ، على سبيل
  المثال `$env:PYTHON = "python3"`.

يثبّت المشروع الإصدار `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 للسجلات، وJUnit 6.1.3.

## تشغيل الاختبارات

من هذا المجلد:

```powershell
mvn -B -ntp verify
```

توقّع ظهور `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` و
`BUILD SUCCESS` في غضون 20 ثانية تقريبًا. يبدأ كل اختبار عملية النظير الخاصة به
ويوقفها عند انتهاء الاختبار. لتشغيل فئة واحدة، أضف
`-Dtest=SilentDowngradeTest`.

تعرض عملية التشغيل أيضًا بعض أسطر سجل SDK عن قصد. وهذه الأسطر متوقعة:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: ردّ نظير قديم على الفحص باستخدام `{}`.
- `Ignoring a malformed message from the server` و
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  النظير المعطوب، كما رآه النقل الحديث ثم النقل القديم.
- `Tool call result validation failed`: رفض العميل القديم
  `--bad-output`.
- `MCP server process failed with code 1`: يعرض Windows رمز الخروج هذا
  عندما يوقف العميل القديم أحد النظراء.

## آلية عمل مجموعة الاختبارات

لا تتضمن المجموعة خادم MCP. تبدأ الاختبارات نظراء Python
من `../python` باستخدام `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| النظير | وصفه |
| --- | --- |
| `auth_error_peer.py` | خادم stdio صارم بإصدار 2026-07-28. `get_forecast` يتطلب `WEATHER_TOKEN=let-me-in`، وإلا يعيد `-32010`. وهو يجيب بـ `initialize` باستخدام `-32022`. ومع الرمز المميّز، يكون هذا هو النظير الحديث. |
| `legacy_peer.py` | خادم stdio مجمّد بإصدار 2025-11-25. `--discover-error` يختار كيفية الرد `server/discover`: `-32601`, `-32602`, `-32000`, `{}`، أو يلتزم الصمت. |
| `broken_peer.py` | نظير متوقف لا يرد أو يرسل بيانات تالفة. |
| `http_peer.py` | خادم Streamable HTTP مجمّد بإصدار 2025-11-25، يجيب `server/discover` برمز 400 أو 401 أو 403. |
<!-- markdownlint-enable MD013 -->

تتولى الفئات الموجودة في `src/main/java/com/microsoft/mcp/sample/migration` تنفيذ
عمل المختبر:

- `Negotiator` هي سياسة الاتصال. فهي تفحص باستخدام `server/discover`
  عبر العميل الحديث، وتحدد الحقبة من الرد. وتنتقل
  إلى العميل القديم فقط عندما تكون `Options.allowLegacy()` قيمتها true.
  `Options.strict()` لا تتراجع مطلقًا.
- `RecordingTransport` و `RecordingLegacyTransport` تغلّفان وسائل النقل الخاصة بـ SDK وتسجلان كل رسالة JSON-RPC في
  سجل واحد `WireTrace`.
- `RevisionProof.prove()` وتحدد المراجعة التي جرى تشغيلها اعتمادًا على التتبّع وحده.
  `requireModern()` ترمي استثناءً `SilentDowngrade` ما لم يُظهر التتبّع
  نجاح `server/discover` وأن كل طلب لاحق تضمن `2026-07-28`
  ضمن `_meta`. استخدمها كحاجز تحقق في CI.
- `Exercise.tryTool()` و `tryResources()` تعيدان `Outcome`:
  `unsupported` عندما لا يعلن النظير عن قدرة أو يسرد أداة
  (لا يُرسل أي شيء), `failed` عندما يُرسل طلب ويفشل، أو `ok`.
- `NegotiationException` لها فئة فرعية واحدة لكل نتيجة من نتائج السياسة:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`، و `SilentDowngrade`. تتحقق الاختبارات من نوع الاستثناء، وليس فقط من
  حدوث إخفاق ما.

### كيفية تسجيل ما يجري عبر الشبكة

يقبل عميلَا SDK وسيلة نقل تنشئها وتمريرها إليهما. وللعميل الحديث
`McpClientTransport` طريقة واحدة هي `exchange()`، لذا `RecordingTransport`
يسجل كل طلب قبل تمريره إلى وسيلة النقل الفعلية، و
يسجل كل رسالة واردة. `RecordingLegacyTransport` ويفعل
الأمر نفسه مع العميل القديم `sendMessage()` و `connect()` الطرائق.

تمر كل رسالة يرسلها العميل عبر الغلاف، لذا تكون قائمة الطرائق المرسلة
كاملة. وعندما يتحقق اختبار من أن العميل أرسل بالضبط
`server/discover`, `tools/list`و `tools/call`، فهذا يثبت أن أي
`initialize` لم يُرسل. ولا يلزم أن يتعاون النظير.

## ما الذي يثبته كل اختبار

تظهر أسماء الاختبارات بصيغة `Class.method`. وتعكس كل فئة فئة Python
في [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) التي ينتهي اسمها بـ
`Tests` بدلًا من `Test`. على سبيل المثال، `StdioCompatibilityTest` تعكس
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| الاختبار | ما الذي يثبته | القاعدة |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | مع النظير الحديث، يتفاوض العميل الصارم على الإصدار `2026-07-28`. ويرسل العميل بالضبط `server/discover`, `tools/list`, `tools/call`، لذا لا `initialize`. `structuredContent` يطابق `outputSchema`، و `requireModern()` ينجح. | عميل يدعم الحقبتين "**ينبغي** أن يفحص باستخدام `server/discover` قبل إرسال أي طلب آخر" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | استجابة `-32022` تسرد `2026-07-28` تجعل SDK تعيد المحاولة `server/discover` مرة واحدة. والنتيجة هي استخدام الإصدار الحديث، دون تراجع، حتى عندما يكون الإصدار القديم مسموحًا. ويستخدم الاختبار وسيلة نقل بديلة. | العميل **ينبغي** أن يختار إصدارًا مدعومًا من الطرفين من `supported` القائمة وأن يعيد محاولة الطلب" ([تحديد الإصدار](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | استجابة `-32022` لا تسرد سوى `2099-01-01` تؤدي إلى استثناء `NoMutualVersion`، حتى عندما يكون الإصدار القديم مسموحًا. ويستخدم الاختبار بديلًا. | تحديد الإصدار: «أو اعرض خطأً للمستخدم إذا لم يوجد إصدار متوافق»؛ وstdio: «لا **تتراجع** إلى `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` و `-32021` ترمي استثناءً `ModernPeer`. ويستخدم الاختبار بديلًا. | «يشير خطأ JSON-RPC حديث معروف ... إلى أن الخادم حديث» ([تحديد الإصدار](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`، و `{}` يتراجعان إلى `initialize` عند `2025-11-25` السماح بالإصدار القديم. ويكون التتبّع `server/discover`, `initialize`, `notifications/initialized`, `tools/list`، و `requireModern()` يرفضه باعتباره `legacy`. | التراجع **يجب ألا** يعتمد على رمز خطأ محدد بعينه» (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | عدم ورود رد خلال مهلة الفحص البالغة ثانية واحدة يؤدي إلى التراجع عند السماح به. أما العميل الصارم فيرمي استثناءً `DowngradeRefused` («لا يوجد رد على اكتشاف الخادم/خلال ثانية واحدة») بدلًا من ذلك. | «لا يستجيب خلال مهلة معقولة: الخادم قديم» (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | يؤدي النظير الصامت أو الذي يرسل بيانات تالفة إلى استثناء `PeerUnavailable` خلال 7 ثوانٍ، حتى بعد التراجع. ويظل التتبّع `unproven`. | ممارسة جيدة: ضع حدًا زمنيًا لكل انتظار |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | عميل صارم في مواجهة `legacy_peer` (`-32601` و `-32000`) يرمي استثناءً `DowngradeRefused` مع الرسالة «فشل اكتشاف الخادم/بالرمز ‎-32601 (الطريقة غير موجودة). قد يكون النظير خادمًا بإصدار 2025-11-25، لكن هذا العميل يتطلب 2026-07-28 ولن يتراجع إلى initialize.» ولم يُرسل سوى `server/discover` . | العميل الحديث في مواجهة خادم قديم: «على stdio، ينبغي للعملاء **أن** يرسلوا `server/discover` أولًا لإخفاق حتمي؛ ثم يعرض العميل للمستخدم رسالة خطأ توضّح الإجراء المناسب» ([تحديد الإصدار](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | يرسل عميل حديث أساسي، من دون فحص، `tools/call` إلى `legacy_peer`. وينفذه النظير وفق قواعد 2025، وتعيد SDK التوقعات دون أي خطأ. ولا يلاحظ ذلك سوى `requireModern()` الذي يشير إلى: «يُظهر التتبّع حالة غير مثبتة: استُجيب للطلبات، لكن لم ينجح أي اتصال تمهيدي أو اكتشاف». | «لا يزال الفحص **موصى به**: بعض الخوادم القديمة ... ستعالج طريقة ملتبسة من حيث الحقبة (مثل `tools/call`) وفق دلالات الإصدار القديم» (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | يرسل عميل SDK القديم `initialize` و `notifications/initialized` ويحصل على `2025-11-25`. لا تحصل على إصدار 2025 إلا باختيار تلك الحزمة. `requireModern()` ومع ذلك يرفض التتبّع باعتباره `legacy`. | ممارسة جيدة: اجعل خفض الإصدار خيارًا واضحًا |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | تتبّع نجح فيه كل من `server/discover` و `initialize` يثبت `conflict`، و `requireModern()` يرفضه. | ممارسة جيدة: أداة التحقق من التتبّع في المختبر |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` عند الفحص (`--guard-discover`) ترمي استثناءً `PermissionDenied`حتى عندما يكون الإصدار القديم مسموحًا. | هذا خروج متعمد من المختبر عن نص المواصفات؛ راجع [تحديد متى يتم التراجع](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | من دون الرمز المميّز، تظل الحقبة حديثة، و `get_forecast` تكون `failed` مع الرسالة «خطأ JSON-RPC ‏-32010: تم رفض الإذن: عيّن WEATHER_TOKEN". `requireModern()` ولا يزال الاختبار ناجحًا. | ممارسة جيدة: أصلح بيانات الاعتماد، ولا تخفض الإصدار أبدًا |
| `PermissionTest.http401And403NeverTriggerDowngrade` | يؤدي رد HTTP 401 و403 على الفحص إلى استثناء `PermissionDenied`، ولا يُرسل سوى `server/discover` . وتُبقي SDK `McpHttpStatusException` التحدّي `WWW-Authenticate` كما هو (`resource_metadata=` أو `insufficient_scope`). | ممارسة جيدة: مصدر 401 و403 هو [التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)، لا تحديد الإصدار |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | يؤدي رد 400 فارغ إلى إلقاء عميل صارم لاستثناء `DowngradeRefused`. عند السماح بالوضع القديم، يعود عميل HTTP القديم إلى استخدام المسار الاحتياطي على عنوان URL نفسه، و `get_forecast` يعمل من دون أي بيانات اعتماد. لذلك يكون الرجوع إلى المسار الاحتياطي اختياريًا. | «عند `400 Bad Request`، ينبغي للعميل **أن** يفحص متن الاستجابة قبل الرجوع إلى المسار الاحتياطي»؛ «إذا كان المتن فارغًا أو لم يكن خطأ JSON-RPC حديثًا معروفًا، فارجع إلى `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | الصحيح `structuredContent` هو `ok` في كلا العصرين. | «يجب على الخوادم **أن** توفّر نتائج منظّمة تتوافق مع هذا المخطط» ([الأدوات](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | مع `--bad-output`، يعيد العميل الحديث المحتوى غير الصحيح من دون فحص، لذا `Exercise` يتحقق منه ويبلّغ عن `failed` («محتوى منظّم غير صالح: ...»). أما العميل القديم فيرفضه بنفسه («فشل التحقق من صحة نتيجة استدعاء الأداة»). المحتوى غير الصحيح موجود على السلك، لذا فقد نُفّذ استدعاء الأداة. | «ينبغي للعملاء **أن** يتحققوا من صحة النتائج المنظّمة وفقًا لهذا المخطط» (الأدوات) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | في كلا العصرين، `resources` و `get_alerts` الأداة `unsupported`بعد الاتصال، لا يُرسل سوى الطلب `tools/list`؛ فلا يُرسل `resources/list` ولا `tools/call` . | تطبيق عملي: يحتاج كل من غير المدعوم والفاشل إلى إصلاح مختلف؛ راجع [غير المدعوم لا يعني الفشل](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | يتفق حارس التتبّع في Java مع نظيره في Python بشأن سجلات المحادثات في `../python/traces`: `before` هو `legacy` عند `2025-11-25`, `after` يجتاز `requireModern()` من دون `initialize`، و `fallback` هو `legacy` بعد رد `-32601` الفحص. | تطبيق عملي: اختبر كل لغة باستخدام سجل محادثة واحد |
<!-- markdownlint-enable MD013 -->

## السلوك المرصود لحزمة SDK

هذه النتائج مستمدة من عمليات تشغيل الاختبارات في 2026-12-05 باستخدام Java SDK 2.2.0 وJDK
25.0.5.1+2 وMaven 3.9.11 وPython 3.13.14 على Windows.

- **لا رجوع تلقائيًا إلى المسار الاحتياطي.** لا يرسل العميل الحديث مطلقًا `initialize`، و
  لا يمكنك تغيير قائمة إصداراته: فطريقة `protocolVersions()` المنشئ
  مرئية على مستوى الحزمة فقط (`McpClient.java` L165)، والقائمة افتراضيًا هي
  `[2026-07-28]` (L91). أما العميل القديم فيرسل دائمًا `initialize`. لدعم كلا العصرين، يختار الرمز البرمجي العميل، كما
  يفعل. `Negotiator` يفعل ذلك.
- **لا يوجد فحص استباقي تلقائي.** يستدعي العميل الحديث `server/discover` فقط عندما
  تستدعي `discover()`. من دون ذلك، قد ينجح استدعاء إلى طرف قديم
  بصمت، كما `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` يوضح.
- **غياب `resultType` يُعدّ بمثابة `complete`.** لا يتضمن رد 2025
  `resultType`، ويقبله العميل الحديث. أما
  [ملف README للدرس 18 في Java](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  فيصف الفجوة نفسها.
- **يُفك ترميز رد `{}` على أنه `DiscoverResult`.** وتملأ حزمة SDK القيم الافتراضية
  وتسجّل تحذيرًا. `Negotiator` يتحقق من الرد الخام بحثًا عن
  `supportedVersions`، لذا `{}` يُعدّ ذلك من البروتوكول القديم.
- **لا يتحقق العميل الحديث من `outputSchema`.** `Exercise` يتحقق
  `structuredContent` باستخدام ما توفره حزمة SDK نفسها من `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **يتحقق العميل القديم من `outputSchema`** عند تفعيل
  `enableCallToolSchemaCaching(true)`. ثم يُلقي استثناءً
  `IllegalArgumentException` («فشل التحقق من صحة نتيجة استدعاء الأداة»). عند
  تفعيل التخزين المؤقت، يرسل أيضًا `tools/list` داخل `initialize()`، ولهذا
  ينتهي تتبّع الرجوع إلى المسار الاحتياطي بـ `tools/list`.
- **`-32022` تُعاد المحاولة مرة واحدة** باستخدام أول إصدار لدى العميل
  تتضمنه قائمة `supported` . وإلا، يُلقي العميل استثناءً
  `McpException`. `-32021` يصل على هيئة `McpMissingClientCapabilityException`,
  فئة فرعية من `McpException`.
- **تحتفظ أخطاء HTTP بتفاصيلها.** `McpHttpStatusException` لديه
  `statusCode()`, `headers()`، و `body()`، لذا يمكنك قراءة
  `WWW-Authenticate` التحدي وبدء تدفق المصادقة.
- **يتجاهل نقل stdio الحديث الأسطر التي ليست JSON-RPC**, لذلك يبدو
  الطرف المعطوب صامتًا: ينتهي الفحص بـ
  `McpTimeoutException`.
- **يعيد الرجوع عبر stdio تشغيل الطرف.** لا يشترك العميلان في
  نقل، لذا يبدأ العميل القديم عملية جديدة. أما عبر HTTP، في
  يعيد استخدام عنوان URL.

## ما هو متوقع ألا يكون مدعومًا

هذه ميزات لا يوفرها Java SDK 2.2.0. وتتعامل الاختبارات معها على أنها
متوقعة، لا إخفاقات:

- **وضع تلقائي يدعم كلا العصرين.** لا يقابل كلًا من `mode="auto"` و
  `versionNegotiation: { mode: 'auto' }` في TypeScript نظير في Java؛ و
  الدليل موجود في [السلوك المرصود لحزمة SDK](#observed-sdk-behavior). لذا فإن
  لا يقابل `test_sdk_auto_mode_downgrades_on_a_bare_401` في Python نظير في Java
  : فلا يوجد وضع تلقائي للرجوع إلى إصدار أقدم.
- **اختيار إصدار البروتوكول في العميل الحديث.**
- **التحقق من مخطط الإخراج في العميل الحديث.** `Exercise` يقوم بذلك.
- **رفض غياب `resultType`.** لا توضح النتيجة التي فُك ترميزها
  ما إذا كان الحقل غائبًا، لذا فإن حارس التتبّع هو وسيلة التحقق الوحيدة.
- **الإضافات، بما فيها Tasks.** راجع
  [البطاقة](../../cards/java.md#tier-and-extensions).

## حزمة SDK الرسمية، لا LangChain4j

تستخدم هذه المجموعة `io.modelcontextprotocol.sdk:mcp`، وهي حزمة Java SDK الرسمية على
قائمة [حزم SDK](https://modelcontextprotocol.io/docs/sdk). أما LangChain4j فليست
حزمة MCP SDK الرسمية، كما أن عينة LangChain4j لا تثبت التوافق مع 2026-07-28
. تعتمد Spring AI 2.1.0 على حزمة SDK الرسمية، لكنها تظل على
البروتوكول القديم ما لم تضبط `protocol: MODERN`؛ راجع
[البطاقة](../../cards/java.md#choose-the-library).

## غير مُتحقَّق منه

- **التكامل المستمر للعينة.** المجلد مسجّل في `.github/samples.json`، و
  `python .github/scripts/samples_ci.py --run` اجتاز الاختبارات محليًا (19 اختبارًا).
  لكنه لم يُشغّل بعد في GitHub Actions. تحتاج مهمة Maven إلى Python على
  المشغّل لبدء تشغيل الأطراف.
- **macOS وLinux.** لم يُجرِ التشغيل إلا على Windows. لا تعتمد الأطراف والمهلات
  على نظام التشغيل، لكن أسطر السجل قد تختلف.
- **Spring AI `protocol: MODERN`.** تستخدم المجموعة حزمة SDK مباشرةً.
- **`-32022`, `-32020`، و `-32021` من طرف حقيقي.** لا يرسل أي طرف مُجمّد
  هذه البيانات، لذا تستخدم هذه الاختبارات نقلًا بديلًا.
- **أخطاء HTTP 5xx و405 و3xx ومهل HTTP.** `Negotiator` يتعامل معها على أنها
  انقطاع (`PeerUnavailable`)، لكن لا يرسلها أي طرف مُجمّد، لذا لا يوجد اختبار
  يغطيها.
- **السطر المعطوب في التتبّع.** يتجاهله نقل stdio الحديث
  قبل أن `RecordingTransport` يراه، لذا لا يمكن للتتبّع إظهاره.
- **`modern_peer.py`.** يتطلب حزمة Python SDK. تستخدم هذه المجموعة
  المكتبة القياسية `auth_error_peer.py` مع الرمز المميز بوصفها الطرف الحديث، لذا
  لا تحتاج إلى تثبيت أي شيء لـ Python.
- **الفحوص الأخرى في Python.** `RegistrationTests` تتحقق من تسجيل خادم Python، و
  `x-mcp-header` تُعيد تسجيل سجلات المحادثات
  `test_fresh_captures_match_the_committed_traces` باستخدام Python SDK. هذه المجموعة مخصصة للعميل فقط ولا تتضمن أيًا منهما.
  هذه المجموعة مخصصة للعميل فقط ولا تتضمن أيًا منهما.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
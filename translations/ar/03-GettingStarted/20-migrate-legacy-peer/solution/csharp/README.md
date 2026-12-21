# ترحيل نظير نوفمبر باستخدام# SDK

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

شغّل النظيرين القديم والجديد المجمّدين نفسيهما كما في
[حل Python](../python/README.md) باستخدام C الرسمي# SDK،
`ModelContextProtocol` الإصدار 2.4.1، وأثبت من حركة البيانات أي مراجعة نُفذت. اقرأ
نظرة عامة على [الدرس](../../README.md) و [بطاقة# C](../../cards/csharp.md)
أولاً.

يجيب الاختبار الذاتي عن الأسئلة نفسها في C# التي تجيب عنها اختبارات Python
بالنسبة إلى Python:

- هل يصل العميل إلى 2026-07-28 من دون `initialize` مصافحة؟
- هل يعود إلى 2025-11-25 فقط عندما تسمح له بذلك؟
- هل يؤدي خفض الإصدار الصامت إلى إخفاق واضح؟
- هل يُميَّز بين «غير مدعوم» و«فشل»؟

## المتطلبات الأساسية

- **.NET SDK 10.0.404.** يستهدف المشروع `net10.0`.
- **Python 3.10 أو أحدث** على `PATH` بمقدار `python`. تستخدم CI الإصدار 3.13.17. ولا تستخدم
  النظائر سوى المكتبة القياسية لـ Python، لذا لا تحتاج إلى تثبيت أي شيء
  باستخدام pip. لاستخدام مفسّر آخر، اضبط متغير `PYTHON` البيئة،
  على سبيل المثال `$env:PYTHON = "py"`.

حزمة NuGet الوحيدة هي `ModelContextProtocol` الإصدار 2.4.1. بعد ذلك، `dotnet restore`,
لا يحتاج الاختبار الذاتي إلى شبكة: تعمل جميع النظائر على جهازك، ويستمع نظير HTTP على
المنفذ `127.0.0.1`.

## محتويات هذا المجلد

| الملف | الدور |
| --- | --- |
| `MigrationLab.csproj` | تطبيق وحدة تحكم. يعامل التحذيرات على أنها أخطاء. |
| `Program.cs` | نقطة الدخول. تشغّل الاختبار الذاتي. `--trace-dir <folder>` وتكتب أيضًا تتبع JSON Lines واحدًا لكل سيناريو. |
| `SelfTest.cs` | الفحوص السبعة. تطبع `PASS` أو `FAIL` لكل فحص، وتخرج بالرمز 1 إذا أخفق أي فحص. |
| `LabPolicy.cs` | قواعد المختبر المضافة إلى SDK: `ProveRevision`, و `RequireModern` حارس التتبع، `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`، و `outputSchema` مدقق صغير. |
| `Wire.cs` | المسجلات ومشغّلات النظائر. |

لا تُنسخ النظائر. يبدأ الاختبار الذاتي النظائر المجمّدة في
[`../python`](../python/README.md) مع `python`، بحيث تتواصل جميع اللغات مع
البايتات نفسها:

| النظير | يُستخدم بوصفه |
| --- | --- |
| `auth_error_peer.py` | النظير الحديث: خادم صارم بمواصفة 2026-07-28. عند استخدام `WEATHER_TOKEN=let-me-in`, `get_forecast` يعمل. ومن دونه، يفشل الاستدعاء مع `-32010`. `--guard-discover` ويرفض المسبار أيضًا. |
| `legacy_peer.py` | خادم مجمّد بمواصفة 2025-11-25. `--discover-error` يحدد كيفية استجابته `server/discover`. |
| `broken_peer.py` | نظير متوقف لا يجيب مطلقًا (`--mode silent`) أو يكتب بيانات ليست بصيغة JSON (`--mode garbage`). |
| `http_peer.py` | خادم Streamable HTTP مجمّد بمواصفة 2025-11-25، يستجيب `server/discover` برمز 400 أو 401 أو 403. |

## التشغيل

من جذر المستودع:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

المخرجات المتوقعة. يعرض السطر الأول المسار الكامل على جهازك، وتختلف
الأوقات:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

يستغرق التشغيل نحو 10 ثوانٍ، ويعود ذلك غالبًا إلى بدء عمليات Python. جميع فترات الانتظار
محددة: تُمنح النظائر الصامتة مهلة مسبار قدرها 0.5 ثانية، وتُكتشف النظائر المتوقفة
خلال 6 ثوانٍ، ولكل سيناريو مهلة نهائية قدرها 30 ثانية.

للاحتفاظ بتتبعات حركة البيانات، مرّر مجلدًا:

```powershell
dotnet run --no-build -- --trace-dir traces
```

يحتوي كل ملف على كائن JSON واحد لكل رسالة، مع `seq`, `dir`
(`client->server` أو `server->client`)، ورمز حالة HTTP لسيناريوهات HTTP،
وJSON-RPC `message`. لا تُضمَّن تتبعات C# في المستودع، لأن كل تشغيل
يتحقق من الوقائع نفسها. احذف المجلد عند الانتهاء.

## كيفية تسجيل حركة البيانات

لا يسجّل SDK حركة البيانات لك، لذا يسجلها المختبر أسفل العميل:

- **stdio.** `RecordingClientTransport` يلتف حول `StdioClientTransport`. ويسجل
  كل `JsonRpcMessage` ما يرسله العميل وكل رسالة يعيدها SDK
  ويقرأها.
- **HTTP.** `RecordingHandler`، وهو `DelegatingHandler` على `HttpClient` الذي
  `HttpClientTransport` يستخدمه، يسجل نص كل طلب ونص الاستجابة
  وحالتها.

`ProveRevision` ثم يحدد الحقبة اعتمادًا على تلك الرسائل وحدها. ويثبت نجاح
`initialize` الحقبة القديمة. أما نجاح `server/discover`، متبوعًا بطلبات
تحمل `io.modelcontextprotocol/protocolVersion` في `_meta`,
فهو يثبت الحقبة الحديثة. وما عدا ذلك غير مثبت.

التتبع الحديث، مختصرًا. لا يُرسل `initialize` ، ويحمل كل طلب
الإصدار:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

تتبع الرجوع إلى الإصدار السابق مع `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ما يثبته كل فحص

القواعد الواردة في **الخط العريض** هي اقتباسات من المواصفة. أما الصفوف الموسومة *بالممارسة* فهي خيارات هندسية لهذا
المختبر، وليست متطلبات للمواصفة.

| الفحص | ما يثبته | القاعدة |
| --- | --- | --- |
| 1. النظير الحديث، من دون `initialize` | عند ترك `ProtocolVersion` مفعّلاً، يتفاوض العميل على 2026-07-28 باستخدام `null`. حركة البيانات مطابقة تمامًا لـ `auth_error_peer.py`. يحمل كل طلب الإصدار في `server/discover`, `tools/list`, `tools/call`يطابق `_meta`. `structuredContent` ، و `outputSchema`ينجح. `RequireModern` العميل الذي يدعم الحقبتين | ينبغي **أن يجس باستخدام** قبل أي طلب آخر `server/discover` stdio ([2. النظير القديم يعود إلى إصدار أقدم](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| ، و | `-32601`, `-32602`يؤدي كل منهما عند المسبار إلى `-32000` يظل `initialize`. `NegotiatedProtocolVersion` يعمل، `2025-11-25`, `get_forecast` ويشير إلى الحقبة القديمة، ويرمي `ProveRevision` . تؤدي نتيجة اكتشاف فارغة إلى رمي `RequireModern` ولا يُرسل أي `SilentDowngradeException`وتُطلق نتيجة اكتشاف فارغة استثناءً `{}` ولا ترسل أي `JsonException` والرجوع إلى الإصدار السابق `initialize`. | يجب ألا **يعتمد على رمز خطأ محدد واحد** stdio ([3. العميل المثبّت يرفض خفض الإصدار](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| عند استخدام | يرمي العميل `ProtocolVersion = "2026-07-28"`بعد المسبار وقبل `McpException` (. ولا تحتوي حركة البيانات إلا على) ، ويظل الإثبات غير مثبت. `initialize`ينبغي للعميل المقتصر على الإصدارات الحديثة `server/discover`أن يجس أولاً كي يخفق على نحو حتمي و«يعرض للمستخدم خطأً يمكن اتخاذ إجراء بشأنه» | الإصدارات **stdio** 4. تُقيَّد مدة انتظار النظائر الصامتة والمتوقفة ([النظير الذي يتجاهل المسبار يتلقى](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| بعد | مهلة قدرها 0.5 ثانية، ثم `notifications/cancelled` ، وينتهي على 2025-11-25. وعند تثبيت الإصدار، يخفق النظير نفسه مع `DiscoverProbeTimeout`. أما النظير المتوقف، سواء التزم الصمت أو كتب بيانات مشوشة، فيخفق مع `initialize`خلال 6 ثوانٍ، ويظل تتبعه غير مثبت. `McpException`تجيب الخوادم القديمة بـ«أخطاء يحددها التنفيذ `TimeoutException` وتكون عادةً | أو (أو لا تجيب مطلقًا» `-32601` stdio `-32602`) . وحدّ الثواني الست هو ([ممارسة](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))5. المصادقة لا تحدد الحقبة أبدًا *عبر HTTP، يؤدي ظهور 401 و403 عند المسبار إلى رمي*. |
| ولا يُرسل سوى | . تؤدي استجابة 400 فارغة إلى الرجوع إلى 2025-11-25، ويرفضها العميل المثبّت. وعبر stdio، يجيب SDK على مسبار `HttpRequestException`بإرسال `server/discover` ويمنع ذلك الوصول إلى حركة البيانات، مع الاستمرار في السماح لنظير `-32010` بالرجوع إلى إصدار أقدم. `initialize`. `LabPolicy.ConnectAsync` يجوز لعميل يدعم الحقبتين `initialize` أن يجرب طلبًا حديثًا أولاً، وعند `-32601` ينبغي له | فحص النص **Streamable HTTP** . يأتي 401 و403 من `400 Bad Request` التفويض **، لا من تحديد الإصدار. إن رفض الرجوع إلى إصدار أقدم بعد** هو ([ممارسة](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))يمثلها المختبر عمدًا، وهي خروج عن حرفية المواصفة. [6. غير مدعوم لا يعني فشلًا](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)مقابل النظير القديم، تُعد `-32010` غير مدعومة لأن *، ولا يُرسل أي*: . وتُعد |
| غير مدعومة لأن | لا يتضمنها، ولا يُرسل أي `resources` . أما `ServerCapabilities.Resources` استدعاء من دون الرمز فيفشل مع `null`، ويظل العميل على 2026-07-28 من دون `resources/list` ممارسة `get_alerts` تعني «غير مدعوم» اختيار مسار آخر. أما «فشل» فتعني ضرورة التحقيق. `tools/list` 7. حالة سلبية لمخطط المخرجات `tools/call` عند استخدام `get_forecast` يعيد كلا النظيرين `-32010`ولا يعيدان أي `initialize`. | *يعيد تلك النتيجة من دون خطأ في كلتا الحقبتين..* يتحقق منها وفق |
| ويبلغ عن | يجب على الخوادم `--bad-output`إرجاع نتائج منظّمة مطابقة لمخطط المخرجات، وينبغي للعملاء `"temperature_c": "warm"` التحقق من صحتها `conditions`. `CallToolAsync` tools `TryToolAsync` يخفق كل فحص للسبب الصحيح. عند تعطيل فحص الأذونات في `outputSchema` وفحص المخطط، `failed`. | أخفق الفحصان 5 و7 **وانتهى التشغيل برمز الخروج 1:** ما يفعله SDK 2.4.1 **تأتي هذه السلوكيات من عمليات التشغيل أعلاه ومن** في الإصدار v2.4.1 ([يؤكد الاختبار الذاتي كل سلوك منها، لذا فإن أي تغيير في SDK يغيّرها سيؤدي إلى إخفاق](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

التشغيل.
`RefusePermissionDowngrade` يؤدي أي خطأ JSON-RPC في المسبار إلى الرجوع إلى إصدار أقدم
باستثناء

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## و

L380-L392
[`McpClientImpl.cs` ويشمل ذلك](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
. لا يعامل SDK خطأ الأذونات على نحو خاص،
ولهذا يغلّف المختبر

- **يؤدي خطأ HTTP 400 و404 إلى الرجوع إلى إصدار أقدم. أما الحالات الأخرى فلا,** L393-L408 `-32020`, `-32021`,
  تظهر 401 أو 403 على أنها `-32022`
  ([، لذا يرفض SDK بالفعل عبر HTTP اعتبار خطأ الأذونات حقبةً.](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  تنتهي مهلة المسبار فيؤدي ذلك إلى الرجوع إلى إصدار أقدم `-32010`L409-L414
  يرسل العميل أيضًا `ConnectAsync`.
- **للمسبار.**
  ([يستمر العميل المثبّت في إجراء المسبار](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  ثم يرمي `HttpRequestException`قبل
  L437-L449
- **تقول الرسالة إن الخادم «يبدو أنه يتطلب مصافحة التهيئة»،**
  ([حتى عندما رُفض المسبار مع](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  . اقرأ التتبع للعثور على `notifications/cancelled` السبب الحقيقي.
- **لا تمثل نتيجة اكتشاف فارغة إشارةً للرجوع إلى إصدار أقدم,** يرمي `McpException` بسبب غياب
  `initialize`
  ([الأعضاء المطلوبة. ويعامل جدول stdio في](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  الدرس «النتيجة التي ليست
  » على أنها `-32010`حقبة قديمة، بينما يرجع مختبر Python إلى إصدار أقدم. أما عميل C
  فيفشل بوضوح بدلاً من ذلك.
- **يجب ألا.** `{}` يكون الرجوع إلى إصدار أقدم مشروطًا برمز خطأ محدد واحد
  `JsonException` stdio `DiscoverResult` 4. تُقيَّد مدة انتظار النظائر الصامتة والمتوقفة
  الاستجابة بخطأ `DiscoverResult`المسبار
  ينبغي للعميل المقتصر على الإصدارات الحديثة# أن يجس أولاً كي يخفق على نحو حتمي و«يعرض للمستخدم خطأً يمكن اتخاذ إجراء بشأنه»
- **لا يتحقق العميل من صحة `structuredContent`.** `CallToolAsync`
  يعيد محتوى يخالف `outputSchema` من دون إصدار خطأ. تحقّق منه
  بنفسك، كما `TryToolAsync` يفعل.
- **يتجاهل قارئ stdio الأسطر التي ليست بصيغة JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  يبدو النظير الذي يكتب بيانات عشوائية كالنظير الصامت، ولا يستطيع المسجّل
  رؤية تلك الأسطر لأنه يعمل فوق المحلّل.

`SchemaCheck` في `LabPolicy.cs` لا يشمل إلا الكلمات المفتاحية التي تستخدمها مخططات المختبر:
`type`, `enum`, `required`, `properties`, `items`، و `false` المخطط
في بيئة الإنتاج، استخدم أداة تحقق كاملة لـ JSON Schema 2020-12.

## غير مُتحقَّق منه

لم تُختبر هذه الحالات، لذا لا يدّعي ملف README هذا شيئًا بشأنها يتجاوز
ما يذكره مصدر SDK:

- **`-32022` مع إصدار مشترك، أو من دون إصدار مشترك.** المجمّدة
  لا تدعم النظائر إلا إصدارًا حديثًا واحدًا، لذا لا يمكنها تشغيل مسار إعادة المحاولة في SDK
  إعادة المحاولة
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` و `-32021` على المسبار.** لا يرسلها أي نظير مجمّد. ويقوم
  بإعادة طرح كليهما من دون بديل
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **استجابات HTTP 404 و405 و5xx، وعمليات إعادة التوجيه، وانتهاء مهلة HTTP.** `http_peer.py` فقط
  يستجيب برموز 400 و401 و403.
- **Linux وmacOS.** اجتاز الاختبار الذاتي على Windows فقط. ويشغّله CI على
  `ubuntu-24.04`، وهو ما لم يُرصد لهذا المشروع حتى الآن.
- **بدء التشغيل البارد.** تُمنح النظائر المستجيبة مهلةً مدتها 10 ثوانٍ
  `DiscoverProbeTimeout`، كما توضح [C# بطاقة](../../cards/csharp.md) ذلك.
  لم يُقَس أداء الاختبار الذاتي على وكيل بناء محمّل.
- **OAuth و `subscriptions/listen`.** لا يغطي المختبر أيًا منهما.

عُد إلى [نظرة عامة على الدرس](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
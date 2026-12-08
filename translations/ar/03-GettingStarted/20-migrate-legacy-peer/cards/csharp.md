# بطاقة# الترحيل

> يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استخدم هذه البطاقة لنقل نظير C# في MCP من مراجعة 2025-11-25 إلى
2026-07-28 باستخدام C# SDK الرسمي 2.4.1. وهي تغطي التحديث التصحيحي من 2.4.0 إلى 2.4.1
وHTTP عديم الحالة، والعملاء الذين يبدأون بالاكتشاف، وواجهات API المهملة، ومكان وجود
امتداد Tasks.

## اختر المكتبة

- **SDK الرسمي.** استخدم C# SDK 2.4.1 على .NET SDK 10.0.404 (وقت التشغيل 10.0.15),
  مع استهداف `net10.0`. C# ضمن المستوى الأول في
  [قائمة SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: الاستضافة وحقن التبعيات وstdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: خوادم Streamable HTTP
    (`WithHttpTransport` و `MapMcp`).
  - `ModelContextProtocol.Core` يأتي 2.4.1 عبر الحزمتين معًا.
- **حزمة واحدة، ومراجعتان.** على عكس Java، لا توجد حزمة «حديثة» منفصلة
  الحزمة. اختر المراجعة باستخدام `ProtocolVersion` على الخادم و
  خيارات العميل.

## من 2.4.0 إلى 2.4.1

[الإصدار 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
صدر في 2026-12-04. إنه تحديث تصحيحي للتسلسل، وليس تغييرًا في البروتوكول. عرض
[المقارنة](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
لا يمسّ شيفرة الاكتشاف أو التفاوض لدى العميل. إليك التغييرات الثلاثة:

- **المحتوى المُعنون
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  في 2.4.0، تعذّر تسلسل المحتوى الذي يتضمن `annotations` وروابط الموارد التي تتضمن `icons`
  وفشل العميل في التسلسل. وتلقى العميل الرسالة `-32603` «حدث خطأ.» يصلح الإصدار 2.4.1
  هذا الخلل.
- **الخصائص الخالية
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  تكتب خيارات التسلسل الافتراضية الآن `null` الخصائص التي يعرّفها المستخدم،
  في `structuredContent` وفي وسيطات الأدوات التي يرسلها العملاء. تظل
  أنواع البروتوكول تحذف الأعضاء الخالية. لذا يكتب خادم Tasks الآن دائمًا `ttlMs`
  (`null` تعني غير محدود)، ولا يستطيع عميل Tasks بإصدار 2.4.0 قراءة
  `"ttlMs": null`. حدّث عملاء Tasks أولًا، أو اضبط للمخزن قيمة محدودة
  `DefaultTimeToLive`.
- **وسائط أخذ العينات
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  لم تعد بيانات الصور والصوت في أخذ العينات تُشفّر بترميز base64 مرتين.

لا يؤثر أي من هذه التغييرات في الاستدعاءات التي تستخدمها أمثلة الدرس. وقد بُنيت جميع أمثلة C# النموذجية
باستخدام `0 Warning(s)` و `0 Error(s)` واجتازت مجموعة الاختبارات على كلا
الإصدارين. وتثبت فحوصات العقد في
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) الإصلاحين
. وهي تفشل في 2.4.0 للسبب المتوقع:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## الخادم: HTTP عديم الحالة هو الوضع الافتراضي

`HttpServerTransportOptions.SessionMode` يكون الوضع الافتراضي هو
`HttpServerSessionMode.Stateless` اعتبارًا من 2026-07-28 (SEP-2567). `Stateless` هي
خاصية ملائمة فوق `SessionMode`: `Stateless = true` تحدد
`HttpServerSessionMode.Stateless`. تضبطها أمثلة الدرس صراحةً لإظهار
المقصود:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | طلبات 2026-07-28 | `initialize` العملاء |
| --- | --- | --- |
| `Stateless` (افتراضيًا) | يُخدم كل طلب على حدة. لا `Mcp-Session-Id`؛ وGET وDELETE و `/sse` معطّلة. | لا توجد جلسة؛ كل طلب مستقل. |
| `Stateful` | يُرفض بـ `-32022`، ولذلك ينتقل العميل ذو المسارين إلى المسار البديل. | الحصول على جلسة. |
| `StatefulForInitializeClients` | يُخدم كل طلب على حدة عبر نقطة النهاية نفسها. | الحصول على جلسة. استخدم هذا لترحيل العملاء تدريجيًا. |

لا يستطيع الوضع عديم الحالة إرسال طلبات من الخادم إلى العميل. استخدم طلبات
متعددة الرحلات (`input_required`) بدلًا منها؛ راجع
[الدرس 18](../../18-multi-round-trip/README.md). أما الخيارات التي لا معنى لها إلا
مع الجلسات، مثل `IdleTimeout`, `MaxIdleSessionCount`و
`EventStreamStore`، فهي مهملة في ظل `MCP9006`.

`McpServerOptions.ProtocolVersion` يحدد ما يقبله الخادم:

- `null`: جميع المراجعات الخمس. `initialize` يحصل العملاء على الإصدار الذي يطلبونه
  ، أو `2025-11-25`. أما عملاء الاكتشاف فيحصلون على `2026-07-28`.
- `"2026-07-28"`: يرفض الخادم `initialize`.
- : قيمة أسبق؛ يرفض الخادم بيانات الطلب الواحد الوصفية للإصدار 2026-07-28.

## العميل: ابدأ بالاكتشاف، ثم انتقل إلى البديل

`McpClientOptions.ProtocolVersion` يتحكم في التفاوض:

- **`null` (افتراضيًا).** يفضّل العميل الإصدار 2026-07-28 ويجري اختبارًا باستخدام
  `server/discover`. إذا أخفق الاختبار أو انتهت مهلته، ينتقل إلى
  `initialize` المصافحة ويتراجع إلى إصدار يتيحه الخادم.
- **`"2026-07-28"`.** هذا هو الإصدار المطلوب والإصدار الأدنى معًا.
  لا ينتقل العميل أبدًا إلى إصدار بديل؛ بل يرمي `McpException` بدلًا من ذلك. يحمل كل
  طلب `io.modelcontextprotocol/protocolVersion` في `_meta`.
- **إصدارًا أسبق، مثل `"2025-11-25"`.** يتجاوز العميل الاختبار
  ويستخدم `initialize`.

ينتظر الاختبار `DiscoverProbeTimeout`، والمهلة الافتراضية 5 ثوانٍ. وقد لا يتمكن عنصر stdio فرعي بارد البدء
مثل `dotnet` تحميل DLL على وكيل بناء مشغول، من الاستجابة
له. عندئذٍ يرمي العميل المثبّت الإصدار الخطأ: «لا يدعم الخادم إصدار البروتوكول المطلوب
'2026-07-28'»، بينما يتراجع العميل غير المثبّت بهدوء إلى
`initialize`. زد المهلة للأطراف التي تبدأ ببطء:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

حدث هذا أثناء التحقق من 2.4.1. عند تشغيل عدة مجموعات اختبارات في الوقت نفسه،
فشلت اختبارات عميل SDK عبر stdio في الدرسين 17 و18 بهذا الخطأ. شغّل
كل مجموعة على حدة، وستجتاز المجموعتان الاختبار مرتين.

## تحذّر واجهات API المهملة عند الترجمة

تشترك Roots وsampling وlogging في `MCP9005`تشخيصي. وتكون صيغة كل رسالة
«إن الميزة *هذه* مهملة اعتبارًا من إصدار المواصفة 2026-07-28
وقد تُزال في إصدار مستقبلي. راجع SEP-2577 لمزيد من المعلومات.»
الأعضاء المتأثرة:

- Roots: `McpClientHandlers.RootsHandler` و `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`، وكلاهما `McpServer.SampleAsync`
  من التحميلات الزائدة، و `McpServer.AsSamplingChatClient`و
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

تعامل مع كل تحذير على أنه مهمة ترحيل. انقل الطلبات من الخادم إلى العميل إلى
طلبات متعددة الرحلات بدلًا من كتم التحذير. وإذا اضطررت إلى
الإبقاء على استدعاء لدعم الأطراف الأقدم، فاكتم التحذير `MCP9005` حول ذلك الاستدعاء وحده. ومن واجهات API
المهملة الأخرى التي ينبغي البحث عنها: `MCP9004` (SSE القديمة), `MCP9006` (الخاصة بالجلسات فقط
خيارات HTTP)، و `MCP9007` (`AuthorizationRedirectDelegate`؛ استخدم
`AuthorizationCallbackHandler`). راجع
[قائمة التشخيصات](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
تُبنى أمثلة C# في هذا المستودع بلا تحذيرات، لذا لا
تستدعي أيًا من واجهات API هذه.

## Tasks حزمة منفصلة

يُوزّع امتداد Tasks ضمن
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
وتعتمد حزمتُه تحديدًا على `ModelContextProtocol [2.4.1]`؛ لذا حدّثهما
معًا. ولم يُصنّف على أنه تجريبي.

- الخادم: `WithTasks(store)` يعلن عن `io.modelcontextprotocol/tasks` ويخدم
  ، و `tasks/get`, `tasks/update`؛ أما `tasks/cancel`.
- العميل: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`، و
  `CallToolWithPollingAsync`.

هناك ثغرتان عليك معالجتهما بنفسك:

- `InMemoryMcpTaskStore` لا يربط المهمة بمستدعيها.
- أما `tasks/cancel` المعالج فيقرّ بالطلب حتى عندما
  يرفضه المخزن. ولرفض الإلغاء، يجب أن يرمي المخزن استثناءً.

يوضح [C# مثال Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
تفعيل الميزة اختياريًا، والاستطلاع، والإلغاء، ومخزنًا يربط كل مهمة بمستدعيها.

## شغّله

استخدم .NET SDK 10.0.404 وPython 3.13.17. لا تستخدم اختبارات Python إلا
المكتبة القياسية. ابدأ كل كتلة من جذر المستودع.

النواة عديمة الحالة
([الدرس 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

متعدد الرحلات
([الدرس 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

اختبارات الدخان للوحدة 03 وفحوصات عقد SDK: ابنِ المشاريع السبعة المذكورة
في [دليل اختبارات .NET](../../tests/dotnet/README.md)، ثم شغّل:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

توقّع النتائج التالية مع الإصدار 2.4.1:

- **ينجح البناء:** `0 Warning(s)` و `0 Error(s)` لكل مشروع.
- **اختبار بروتوكول الدرس 17:** `Ran 5 tests` و `OK`.
- **اختبار سجلّ الدرس 17:** `Ran 1 test` و `OK`. يعيد الاختبار تنفيذ الخطوات التسع جميعها
  في سجلّ الاتصال المشترك، بدءًا من
  `first-request-without-discovery` إلى `missing-envelope`.
- **اختبار بروتوكول الدرس 18:** `Ran 5 tests` و `OK`.
- **اختبارات الدخان:** ثلاثة `PASS contract` أسطر (تثبيت البروتوكول، ومخرجات قابلة للبطلان
  منظّمة، ومحتوى مُعنون)، ثم
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** خمسة `PASS` فحوصات، ثم
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

تغطي هذه الفحوصات الاكتشاف، وغلاف الطلب الواحد وأخطاء الإصدارات،
وتلميحات الذاكرة المؤقتة، والمقابض المرتبطة بالمستدعي، والطلبات متعددة الرحلات، وامتداد
Tasks. لكنها لا تغطي `subscriptions/listen` أو التفويض.

## نفّذ اختبار الطرف القديم

إن [C# اختبار الترحيل الذاتي](../solution/csharp/README.md) يشغّل أطراف Python الثابتة
في [`solution/python`](../solution/python/README.md) باستخدام SDK
2.4.1. ويسجل بيانات الاتصال ويثبت أي مراجعة جرى تشغيلها. تحتاج إلى Python
3.10 أو أحدث على `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

توقّع سبعة `PASS` فحوصات، ثم
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

يؤكد التشغيل سلوك العميل الموضّح أعلاه، ويعرض تفاصيل أخرى لا تغطيها هذه
البطاقة:

- **كل خطأ JSON-RPC أثناء الاختبار يؤدي إلى الانتقال إلى الإصدار البديل,** بما في ذلك `-32601`,
  `-32602`, `-32000`، وخطأ الأذونات `-32010`. وعبر stdio، يرسل العميل
  غير المثبّت `initialize` بعد `-32010`. ويوقف غلاف المختبر ذلك
  `ConnectAsync` قبل `initialize` وصوله إلى سلك الاتصال.
- **لا يؤدي HTTP 401 و403 إلى الانتقال إلى إصدار بديل.** بل يظهران على هيئة
  `HttpRequestException`، ولا يُرسل إلا `server/discover` . ينتقل HTTP 400 الفارغ إلى الإصدار البديل.
  استجابة HTTP 400 فارغة.
- **يرسل انتهاء مهلة الاختبار `notifications/cancelled`,** ثم `initialize`.
- **يُجري العميل المثبّت الاختبار مع ذلك,** ثم يرمي `McpException` قبل
  `initialize`. وبعد `-32010`، تظل الرسالة تقول إن الخادم «يبدو
  أنه يتطلب مصافحة initialize»، لذا راجع سجلّ التتبع لمعرفة السبب الفعلي.
- **نتيجة `{}` اكتشاف فارغة تؤدي إلى رمي استثناء `JsonException`** بدلًا من الانتقال
  إلى إصدار بديل.
- **لا يتحقق العميل من `structuredContent` مقابل `outputSchema`.**
  تحقق منه بنفسك.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
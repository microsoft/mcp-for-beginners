# C# بطاقة الترحيل

> يستهدف هذا الدرس [مواصفة MCP‏ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استخدم هذه البطاقة لنقل نظير C# من مراجعة 2025-11-25 إلى
2026-07-28 باستخدام C الرسمي# SDK 2.4.1. وهي تغطي التحديث التصحيحي من 2.4.0 إلى 2.4.1
وHTTP عديم الحالة، والعملاء الذين يبدؤون بالاكتشاف، وواجهات API المهملة، ومكان وجود امتداد
Tasks.

## اختر المكتبة

- **SDK الرسمي.** استخدم C# SDK 2.4.1 على .NET SDK 10.0.404 (وقت التشغيل 10.0.15),
  استهداف `net10.0`. C# ضمن الفئة 1 في
  [قائمة SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: الاستضافة وحقن التبعيات وstdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: خوادم Streamable HTTP
    (`WithHttpTransport` و `MapMcp`).
  - `ModelContextProtocol.Core` يتوفر 2.4.1 من خلال كلتا الحزمتين.
- **حزمة واحدة، ومراجعتان.** على عكس Java، لا توجد حزمة منفصلة «حديثة».
  تختار المراجعة باستخدام `ProtocolVersion` على الخادم و
  خيارات العميل.

## من 2.4.0 إلى 2.4.1

[صدر الإصدار 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
في 2026-12-04. وهو تحديث تصحيحي للتسلسل، وليس تغييرًا في البروتوكول. إن
[عرض المقارنة](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
لا يمسّ كود اكتشاف العميل أو التفاوض. وهذه هي التغييرات الثلاثة:

- **المحتوى ذي التعليقات التوضيحية
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  في 2.4.0، تعذّر تسلسل المحتوى الذي يتضمن `annotations` وروابط الموارد التي تتضمن `icons`
  وتلقى العميل الرسالة `-32603` «حدث خطأ». أصلح الإصدار 2.4.1
  هذه المشكلة.
- **الخصائص الخالية
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  أصبحت خيارات المُسلسِل الافتراضية تكتب الآن `null` الخصائص التي يحددها المستخدم،
  في `structuredContent` وفي وسيطات الأدوات التي يرسلها العملاء. أما أنواع
  البروتوكول فما زالت تحذف الأعضاء الخالية. ويكتب خادم Tasks الآن دائمًا `ttlMs`
  (`null` يعني غير محدود)، ولا يستطيع عميل Tasks بالإصدار 2.4.0 قراءة
  `"ttlMs": null`. حدّث عملاء Tasks أولًا، أو عيّن للمخزن قيمة محدودة
  `DefaultTimeToLive`.
- **وسائط أخذ العينات
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  لم تعد بيانات الصور والصوت المأخوذة بالعينات مشفّرة بترميز base64 مرتين.

لا يؤثر أي من هذه التغييرات في الاستدعاءات التي تستخدمها أمثلة الدرس. بُنيت كل عينة من عينات C# مثال
باستخدام `0 Warning(s)` و `0 Error(s)` واجتازت مجموعة الاختبارات على كلتا
الإصدارين. وتثبت فحوصات العقد في
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) الإصلاحين
وعلى 2.4.0 تفشل للسبب المتوقع:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## الخادم: HTTP عديم الحالة هو الوضع الافتراضي

`HttpServerTransportOptions.SessionMode` يكون افتراضيًا
`HttpServerSessionMode.Stateless` اعتبارًا من 2026-07-28 (SEP-2567). `Stateless` خاصية ملائمة فوق
يختار `SessionMode`: `Stateless = true` الإعداد
`HttpServerSessionMode.Stateless`. تعيّن أمثلة الدرس هذا الإعداد صراحةً كي تكون
النية واضحة:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | الطلبات الصادرة عن 2026-07-28 | `initialize` العملاء |
| --- | --- | --- |
| `Stateless` (افتراضي) | تُخدم لكل طلب. لا يوجد `Mcp-Session-Id`؛ كما أن GET وDELETE و `/sse` معطّلة. | لا توجد جلسة؛ كل طلب مستقل. |
| `Stateful` | يُرفض مع `-32022`، لذا يخفض العميل ذو المسارين الإصدار. | أنشئ جلسة. |
| `StatefulForInitializeClients` | تُخدم لكل طلب عبر نقطة النهاية نفسها. | أنشئ جلسة. استخدم هذا لترحيل العملاء تدريجيًا. |

لا يمكن للوضع عديم الحالة إرسال طلبات من الخادم إلى العميل. استخدم طلبات
متعددة الرحلات (`input_required`) بدلًا من ذلك؛ راجع
[الدرس 18](../../18-multi-round-trip/README.md). الخيارات التي لا تكون
منطقية إلا مع الجلسات، مثل `IdleTimeout`, `MaxIdleSessionCount`و
`EventStreamStore`مهملة في ظل `MCP9006`.

`McpServerOptions.ProtocolVersion` يحدد ما يقبله الخادم:

- `null`: المراجعات الخمس كلها. `initialize` يحصل العملاء على الإصدار الذي يطلبونه
  أو `2025-11-25`. ويحصل عملاء الاكتشاف على `2026-07-28`.
- `"2026-07-28"`: يرفض الخادم `initialize`.
- قيمة أقدم: يرفض الخادم البيانات الوصفية لكل طلب الخاصة بالإصدار 2026-07-28.

## العميل: ابدأ بالاكتشاف، ثم استخدم البديل

`McpClientOptions.ProtocolVersion` يتحكم في التفاوض:

- **`null` (افتراضي).** يفضّل العميل الإصدار 2026-07-28 ويجري الفحص باستخدام
  `server/discover`. إذا فشل الفحص أو انتهت مهلته، ينتقل إلى
  `initialize` المصافحة ويخفض الإصدار إلى إصدار يقدمه الخادم.
- **`"2026-07-28"`.** هذا هو الإصدار المطلوب والإصدار الأدنى معًا.
  لا ينتقل العميل إلى إصدار بديل مطلقًا؛ بل يطرح `McpException` بدلًا من ذلك. يحمل كل
  طلب `io.modelcontextprotocol/protocolVersion` في `_meta`.
- **إصدارًا أقدم، مثل `"2025-11-25"`.** يتخطى العميل الفحص
  ويستخدم `initialize`.

ينتظر الفحص مدة `DiscoverProbeTimeout`، وهي 5 ثوانٍ افتراضيًا. قد لا يتمكن تابع
stdio البارد، مثل `dotnet` تحميل DLL على وكيل بناء مشغول، من الاستجابة خلال
هذه المهلة. عندئذٍ يطرح العميل المثبّت الإصدار الخطأ «لا يدعم الخادم إصدار البروتوكول المطلوب
'2026-07-28'»، بينما ينتقل العميل غير المثبّت بهدوء إلى
`initialize`. زد المهلة للأقران الذين يبدأون ببطء:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

حدث هذا أثناء التحقق من 2.4.1. عند تشغيل عدة مجموعات اختبارات في الوقت نفسه،
فشلت اختبارات عميل SDK عبر stdio في الدرسين 17 و18 بهذا الخطأ. شغّلهما
منفردتين، واجتازت كلتا المجموعتين الاختبارات مرتين.

## تحذّر واجهات API المهملة وقت الترجمة

تتشارك Roots وsampling وlogging تشخيصًا `MCP9005`. وتكون صيغة كل رسالة
«الميزة *الميزة* مهملة اعتبارًا من إصدار المواصفة 2026-07-28
وقد تُزال في إصدار مستقبلي. راجع SEP-2577 لمزيد من المعلومات.»
الأعضاء المتأثرة:

- Roots: `McpClientHandlers.RootsHandler` و `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`، وكلاهما `McpServer.SampleAsync`
  من التحميلات الزائدة، `McpServer.AsSamplingChatClient`و
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

تعامل مع كل تحذير على أنه مهمة ترحيل. انقل الطلبات من الخادم إلى العميل إلى
طلبات متعددة الرحلات بدلًا من كتم التحذير. وإذا كان لا بد من
الإبقاء على استدعاء للأقران الأقدم، فكتم التحذير باستخدام `MCP9005` حول ذلك الاستدعاء وحده. وابحث عن واجهات API
المهملة الأخرى: `MCP9004` (SSE القديم), `MCP9006` (وخيارات HTTP
الخاصة بالجلسات فقط)، و `MCP9007` (`AuthorizationRedirectDelegate`؛ استخدم
`AuthorizationCallbackHandler`). راجع
[قائمة التشخيصات](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
تُبنى عينات C# في هذا المستودع بلا تحذيرات، لذا لا يستدعي أي منها
واجهات API هذه.

## حزمة Tasks منفصلة

يُوزّع امتداد Tasks بوصفه
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
وتعتمد حزمته على `ModelContextProtocol [2.4.1]`بالضبط، لذا حدّثهما
معًا. ولم توسم بأنها تجريبية.

- الخادم: `WithTasks(store)` يعلن عن `io.modelcontextprotocol/tasks` ويخدم
  و `tasks/get`, `tasks/update`العميل: `tasks/cancel`.
- و `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`و
  `CallToolWithPollingAsync`.

هناك فجوتان عليك سدّهما بنفسك:

- `InMemoryMcpTaskStore` لا يربط المهمة بمستدعيها.
- المعالج `tasks/cancel` يقرّ بالطلب حتى عندما يرفض المخزن
  تنفيذه. ولرفض الإلغاء، يجب أن يطرح المخزن استثناءً.

يعرض مثال [C# لـ Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
تفعيلًا اختياريًا واستطلاعًا وإلغاءً ومخزنًا يربط كل مهمة بمستدعيها.

## شغّله

استخدم .NET SDK 10.0.404 وPython 3.13.17. لا تستخدم اختبارات Python إلا
المكتبة القياسية. ابدأ كل كتلة من جذر المستودع.

الأساس عديم الحالة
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

اختبارات الدخان للوحدة 03 وفحوصات عقد SDK: ابنِ المشاريع السبعة المدرجة
في [دليل اختبارات .NET](../../tests/dotnet/README.md)، ثم شغّل:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

توقّع النتائج التالية على 2.4.1:

- **ينجح البناء:** `0 Warning(s)` و `0 Error(s)` لكل مشروع.
- **اختبار البروتوكول للدرس 17:** `Ran 5 tests` و `OK`.
- **اختبار نص التفاعل للدرس 17:** `Ran 1 test` و `OK`. يعيد الاختبار تشغيل جميع
  الخطوات التسع لنص التفاعل المشترك على السلك، من
  `first-request-without-discovery` إلى `missing-envelope`.
- **اختبار البروتوكول للدرس 18:** `Ran 5 tests` و `OK`.
- **اختبارات الدخان:** ثلاثة `PASS contract` أسطر (تثبيت البروتوكول، ومخرجات منظّمة قابلة لأن تكون خالية،
  والمحتوى ذي التعليقات التوضيحية)، ثم
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **اختبارات Tasks:** خمسة `PASS` فحوصات، ثم
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

تغطي هذه الفحوصات الاكتشاف، والغلاف لكل طلب وأخطاء الإصدارات،
وتلميحات التخزين المؤقت، والمقابض المرتبطة بالمستدعي، والطلبات متعددة الرحلات، وامتداد
Tasks. ولا تغطي `subscriptions/listen` أو التفويض.

## نفّذ اختبار النظير القديم

يُشغّل الاختبار الذاتي لترحيل [C# المجمّد](../solution/csharp/README.md) الأقران المكتوبة بـPython والمضمّنة في
باستخدام SDK [`solution/python`](../solution/python/README.md) الإصدار 2.4.1. ويسجل حركة البيانات على السلك ويثبت أي مراجعة جرى تشغيلها. يلزمك تثبيت Python
3.10 أو إصدار أحدث على جهازك
المحلي. `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

توقّع سبعة `PASS` فحوصات، ثم
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

يؤكد التشغيل سلوك العميل الموضح أعلاه، ويعرض تفاصيل لا تغطيها هذه
البطاقة بطريقة أخرى:

- **يؤدي أي خطأ JSON-RPC أثناء الفحص إلى الانتقال إلى الإصدار البديل,** بما في ذلك `-32601`,
  `-32602`, `-32000`، وخطأ الإذن `-32010`. وعبر stdio، يرسل العميل
  غير المثبّت `initialize` بعد `-32010`. ويوقف غلاف المختبر ذلك
  `ConnectAsync` قبل `initialize` وصوله إلى السلك.
- **لا يؤدي خطأ HTTP 401 أو 403 إلى الانتقال إلى إصدار بديل.** بل يظهر على هيئة
  `HttpRequestException`، ولا يُرسل إلا `server/discover` . أما HTTP 400 الفارغ فيؤدي إلى الانتقال إلى إصدار بديل.
  يرسل HTTP 400 الفارغ الطلب إلى إصدار بديل.
- **يرسل انتهاء مهلة الفحص `notifications/cancelled`,** ثم `initialize`.
- **يُجري العميل المثبّت الفحص مع ذلك,** ثم يطرح `McpException` قبل
  `initialize`. وبعد `-32010`، تظل الرسالة تقول إن الخادم «يبدو أنه يتطلب مصافحة التهيئة»، لذا راجع
  التتبّع لمعرفة السبب الحقيقي.
- **تؤدي نتيجة `{}` اكتشاف فارغة إلى طرح استثناء `JsonException`** بدل الانتقال إلى إصدار
  بديل.
- **لا يتحقق العميل من `structuredContent` مقابل `outputSchema`.**
  تحقّق من ذلك بنفسك.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
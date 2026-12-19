# المهام في C## (.NET)

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

يستخدم هذا الإصدار
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
الحزمة الرسمية بدلًا من كتابة الامتداد يدويًا. اقرأ
[نظرة عامة على الدرس](../../README.md) أولًا. أما [حل Python](../python/README.md)
فهو المختبر الكامل. وهذا المثال أصغر. يوضّح كيفية الاشتراك الاختياري، ومقبض المهمة، والاستطلاع، والإلغاء، وكيفية ربط كل مهمة بالجهة المستدعية التي
أنشأتها.
هذا هو المقصود.

## المتطلبات الأساسية

| الأداة أو الحزمة | الإصدار |
| --- | --- |
| مجموعة تطوير البرامج .NET SDK | 10.0.404 (الهدف `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks امتداد، لذا يُوزّع في حزمة مستقلة. أما الحزمة الأساسية
`ModelContextProtocol` فلا تتضمنه.

## الملفات

| الملف | وظيفته |
| --- | --- |
| `TasksReport.csproj` | المشروع وتثبيتات الحزم الخاصة به. |
| `ReportTools.cs` | الأداة البطيئة `generate_report` لا تعرف شيئًا عن المهام. |
| `OwnedTaskStore.cs` | غلاف `IMcpTaskStore` يربط كل مهمة بالجهة المستدعية التي أنشأتها. |
| `Program.cs` | خادم stdio. `AddReportServer` يسجّل الأداة ويستدعي `WithTasks(store)`. |
| `SelfTest.cs` | خمسة اختبارات قبول على SDK الحقيقي، تُشغّل باستخدام `--self-test`. |

## تشغيل الاختبار الذاتي

في هذا الدليل:

```powershell
dotnet run -- --self-test
```

رمز الخروج هو `0` فقط عند اجتياز جميع الاختبارات. توقّع هذا الناتج. تختلف معرّفات المهام
في كل تشغيل.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

تتصل الاختبارات الأربعة الأولى بجهتين مستدعيتين، أليس وبوب، عبر تدفقات
داخل الذاكرة. تحصل كل جهة مستدعية على مثيل خادم خاص بها، لكنهما تشتركان في مخزن مهام واحد،
مثل مستخدمين سجّلا الدخول إلى عملية نشر واحدة. ويشغّل الاختبار الأخير هذا
البرنامج كخادم stdio في عملية فرعية.

يثبّت كل عميل `McpClientOptions.ProtocolVersion` على `2026-07-28`، لذا فإن
الخادم الذي لا يتحدث إلا بإصدار أقدم سيفشل في التشغيل. ولن يعود
إلى إصدار أقدم.

## تشغيل الخادم

من دون `--self-test`، يكون البرنامج خادم MCP عبر stdio. وجّهه من مضيف MCP
إليه:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

تُرسل السجلات إلى stderr، لأن stdout يحمل رسائل JSON-RPC.

## آلية العمل

يشترك الخادم في الامتداد مرة واحدة:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ويعلن عن `io.modelcontextprotocol/tasks` الامتداد و
يخدم `tasks/get`, `tasks/update`، و `tasks/cancel`. افتراضيًا، يمكن تشغيل كل أداة كمهمة. ولا يتحول الاستدعاء إلى مهمة إلا إذا طلب ذلك صراحةً:
يمكن تشغيله كمهمة فقط عند الاشتراك في الطلب:

- `CallToolAsync` لا يطلب الاشتراك، لذا تُعاد النتيجة ضمن الاستجابة مباشرةً مع
  `resultType: "complete"`.
- `CallToolAsTaskAsync` يضيف الامتداد إلى الطلب. ويعيد الخادم
  حالة `CreateTaskResult` مع `resultType: "task"`، ومعرّف مهمة، وفترة استطلاع
  ثم يشغّل الأداة في الخلفية.
- `GetTaskAsync(taskId)` يعيد `working` إلى أن تصل المهمة إلى
  `completed`, `failed`، أو `cancelled`. انتظر `PollIntervalMs` بين الاستدعاءات.
- `CancelTaskAsync(taskId)` لا يفعل سوى تحديد رغبتك في إيقاف المهمة. واصل
  الاستطلاع لمعرفة الحالة النهائية. وتحتفظ المهمة التي انتهت بالفعل
  بحالتها.

## ربط المهام بالجهة المستدعية

`InMemoryMcpTaskStore` لا يتتبّع مَن أنشأ المهمة. وبمفرده، يمكن لأي
عميل يعرف معرّف المهمة قراءتها أو إلغاءها. `OwnedTaskStore`
يلفّ المخزن المشترك مرة واحدة لكل جهة مستدعية:

- `CreateTaskAsync` يسجّل الجهة المستدعية بوصفها المالك.
- `GetTaskAsync` يعيد `null` عند طلب مهمة تخص جهة مستدعية أخرى. ثم تُجيب SDK بـ
  ، وهو الرد `-32602 Unknown task`نفسه كما في حالة المعرّف غير الموجود، لذا
  لا يستطيع أحد استكشاف معرّفات مهام الجهات المستدعية الأخرى.
- `SetCancelledAsync` و `ResolveInputRequestsAsync` يطرحان الخطأ نفسه
  عند طلب مهمة تخص جهة مستدعية أخرى.

يجب أن يؤدي رفض الإلغاء إلى **طرح استثناء**. في SDK 2.4.1، يتجاهل معالج `tasks/cancel` الإلغاء
قيمة `bool` التي `SetCancelledAsync` يعيدها. ثم يلغي العمل
الجاري إذا كان ذلك العمل على مثيل الخادم نفسه، ويقرّ دائمًا
بالطلب. ويفشل اختبار `different caller denied` التحقق إذا تجاهل المخزن
الجهة المستدعية أو أعاد `false` بدلًا من طرح استثناء.

## القيود

- **المخزن الموجود في الذاكرة.** لا تبقى المهام بعد إعادة التشغيل. يوضّح
  [حل Python](../python/README.md) مخزن SQLite دائمًا يمكنه
  استئناف مهمة من عملية جديدة.
- **هوية الجهة المستدعية سلسلة ثابتة.** يستخدم stdio مستخدمًا محليًا واحدًا، لذا
  يستخدم الخادم `local:stdio`. أما عبر HTTP، فاستخرج الجهة المستدعية من
  الهوية الموثّقة. وهذا الربط عبر HTTP **غير متحقق منه**: في هذه العينة
  إذ لا ينفّذه هذا المثال ولا يختبره.
- **حدّث الحزمتين معًا.** `ModelContextProtocol.Extensions.Tasks`
  يعتمد الإصدار 2.4.1 بالضبط على `ModelContextProtocol` 2.4.1 (`[2.4.1]`)، لذا ثبّت
  كليهما على الإصدار نفسه. اقرأ
  [ملاحظات الإصدار](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  قبل التحديث.
- **حدّث العملاء أولًا.** ابتداءً من الإصدار 2.4.1، تتضمن نتائج Tasks دائمًا
  `ttlMs`، وتُرسل مدة غير محدودة على أنها `"ttlMs": null`. لا تستطيع عملاء Tasks
  على الإصدار 2.4.0 قراءة ذلك `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  يضبط هذا الخادم `DefaultTimeToLive` على 15 دقيقة، لذا يرسل قيمة رقمية.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
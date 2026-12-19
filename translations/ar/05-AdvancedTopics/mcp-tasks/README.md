# امتداد Tasks: أعد مهمة، لا وعدًا

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تستغرق بعض استدعاءات الأدوات وقتًا أطول مما ينبغي للعميل انتظاره. باستخدام امتداد Tasks،
يمكن للخادم أن يجيب عن `tools/call` بمقبض مهمة بدلًا من
نتيجة. يحفظ العميل هذا المقبض، ويفصل الاتصال، ثم يستعلم لاحقًا.
ويمكنه الاستعلام حتى بعد إعادة تشغيله.

تخيّل المهمة كتذكرة حفظ معطف. تسلّم معطفك وتحصل على
تذكرة بدلًا من الانتظار عند المنضدة. يمكنك المغادرة والعودة ومعك
التذكرة فقط، ثم تسأل إن كان معطفك جاهزًا. لكن التذكرة لا تثبت أن
المعطف لك، لذا يظل الموظف يتحقق من هويتك.

> [!IMPORTANT]
> Tasks هو **امتداد**, رسمي لـ MCP وليس جزءًا من البروتوكول الأساسي. تعرض
> [نظرة عامة على الامتدادات](https://modelcontextprotocol.io/extensions/overview)
> أنه **تجريبي**, وفي طريقه إلى أن يصبح جزءًا من النواة (بحسب الصفحة بتاريخ 2026-12-04؛ ولا
> تذكر الصفحة موعدًا لهذه المرحلة). لا يستخدمه العملاء والخوادم إلا بعد
> التفاوض عليه. لا يتضمن Python SDK 2.3.0 تنفيذًا مدمجًا لـ Tasks.
> أنواع المهام المتاحة فيه هي فقط الأنواع التجريبية الأقدم من 2025-11-25. ينفذ هذا المختبر
> عقد الاتصال الخاص بالامتداد بنفسه، باستخدام خطافات الامتدادات في SDK:
> و `Extension` و `MethodBinding` على الخادم، و `ClientExtension`
> و `ResultClaim` على العميل.

## أهداف التعلم

- فعّل استخدام `io.modelcontextprotocol/tasks` لكل طلب، وأثبت أن
  الخادم لا يستخدم Tasks مطلقًا مع عميل لم يفعّله.
- تعامل مع شكلي النتيجة من أداة واحدة: `CallToolResult` فوري
  و `CreateTaskResult` مع `resultType: "task"`.
- احفظ مقبض مهمة، وأعد تشغيل العميل والخادم، واستعلم عن المقبض نفسه حتى اكتمال المهمة باستخدام
  المقبض `tasks/get`.
- التزم بمدة الانتظار التي يقترحها الخادم `pollIntervalMs`، واستخدم التراجع التدريجي مع
  التذبذب عند عدم اقتراح الخادم مدة انتظار.
- أجب عن طلب إدخال أثناء تنفيذ المهمة باستخدام `tasks/update`.
- اقرأ النتائج والأخطاء النهائية، وتعامل مع `tasks/cancel` على أنه طلب
  لا ضمان.
- ارفض منح مقبض مهمة لمتصل آخر.
- طبّق قواعد التفاوض العامة على الامتدادات الواردة في SEP-2133 على أي
  امتداد، وليس Tasks وحده.

## المتطلبات السابقة

أكمل دروس [الطلبات عديمة الحالة](../../03-GettingStarted/17-stateless-core/README.md),
[الطلبات متعددة جولات التفاعل](../../03-GettingStarted/18-multi-round-trip/README.md),
و [ميزات البروتوكول المتقدمة](../mcp-protocol-features/README.md). يشرح درس
الطلبات متعددة جولات التفاعل `inputRequests` و `inputResponses`، اللذين
يعيد Tasks استخدامهما.

| اللغة | بيئة التشغيل | إصدار SDK المثبت | التعليمات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [حل Python](solution/python/README.md) |

لا حاجة إلى موارد سحابية أو بيانات اعتماد للنماذج. يستخدم العرض التوضيحي
نقل stdio. كما تُشغّل الاختبارات الخادم عبر Streamable HTTP، في الذاكرة،
باستخدام متصلين تجريبيين. خصص نحو 60 إلى 75 دقيقة.

## اعرف متى تستخدم مهمة

تتناول عدة ميزات في MCP مسألة «هذا يستغرق وقتًا». لكنها تجيب عن
أسئلة مختلفة.

| الآلية | السؤال الذي تجيب عنه | مدة استمرارها |
| --- | --- | --- |
| إشعارات التقدم | «كيف يسير هذا الطلب؟» | فقط ما دام تدفق استجابة الطلب مفتوحًا. راجع [ميزات البروتوكول المتقدمة](../mcp-protocol-features/README.md#progress-and-cancellation). |
| الاشتراكات | «أخبرني عندما يتغير الفهرس.» | فقط ما دام `subscriptions/listen` التدفق مفتوحًا. راجع [الاشتراكات](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «سأستعلم لاحقًا.» | يحتفظ الخادم بحالة المهمة، لذا تستمر بعد انقطاع الاتصال إلى أن تنتهي مدة TTL الخاصة بها. |
| مفتاح عدم التكرار أو مفتاح العملية | «هل نفذت ذلك من قبل؟» | ما دامت تطبيقاتك تخزنه. هذا خيار في تصميم التطبيق، وليس ميزة في MCP. |

يمنع مفتاح عدم التكرار تكرار الأثر الجانبي عند إعادة محاولة استدعاء. أما معرّف المهمة
الذي تعيده أداة كنص، فليس سوى محتوى في نتيجة عادية. وفي كلتا
الحالتين، لا يمكن لعميل MCP عام الاستعلام عن النتيجة، ولا يعيد الخادم
‏ `resultType: "task"`‏. أما مع Tasks، فيحدد البروتوكول نفسه
المقبض، وطريقة الاستعلام، وتبادل الإدخال، والحالات النهائية، لذا
يمكن لأي عميل يدعم الامتداد متابعة المهمة.

## التفاوض على امتداد

تسري القواعد نفسها على الامتدادات أيًا كان الامتداد الذي تستخدمه. وتذكر صفحة
[إدارة الإصدارات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
ما يلي:

- معرّفات الامتدادات **يجب** أن تتبع `_meta` قواعد تسمية المفاتيح، مع
  بادئة إلزامية. فالمعرّف مثل `tasks` لا يكون صالحًا بمفرده.
- إذا كان أحد الطرفين يدعم امتدادًا ولم يكن الطرف الآخر يدعمه، فعلى الطرف
  الداعم **أن** يعود إلى سلوك البروتوكول الأساسي أو يرفض
  الطلب بخطأ مناسب.
- ينبغي **للإضافات** توثيق سلوك الرجوع المتوقع.

[يضيف SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) أن
بادئة الجهة المورّدة **ينبغي** أن تكون اسم نطاق معكوسًا، مثل
`io.modelcontextprotocol` أو `com.example`. وتستخدم الامتدادات الرسمية
`io.modelcontextprotocol` البادئة.

في 2026-07-28 لا توجد مصافحة، لذا يجري التفاوض عند كل طلب.
يعلن العميل عن الامتداد في الطلب ضمن `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

ويعلن الخادم عن المعرّف نفسه ضمن `capabilities.extensions` في
نتيجته `server/discover` . وتعني القيمة `{}` «مدعوم، بلا إعدادات».

يوثّق هذا المختبر سلوكه الاحتياطي كما يلي:

| لا يعلن العميل عن Tasks ويستدعي... | الخادم... | السبب |
| --- | --- | --- |
| `generate_report` | ينفذ التقرير بشكل متزامن ويعيد نتيجة عادية مكتملة. | الرجوع إلى السلوك الأساسي ممكن، لذا يتعامل الخادم مع الحالة بسلاسة. |
| `generate_report` مع `require_approval: true` | يعيد خطأ `-32021` مع `data.requiredCapabilities.extensions`. | تتطلب الموافقة أثناء التنفيذ مهمة، لذا يجب على الخادم رفض الطلب. |
| `tasks/get`, `tasks/update`أو `tasks/cancel` | يعيد خطأ `-32021`. | تتطلب مواصفة Tasks ذلك للعملاء الذين لم يعلنوا عن الامتداد. |

يفرض SDK أيضًا قاعدة البادئة. إن تعريف فئة فرعية من `Extension` بـ
معرّف غير مسبوق ببادئة يثير استثناء `TypeError` بمجرد أن تقرأ Python
الفئة.

## آلية عمل المهمة

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

تكون المهمة دائمًا في واحدة من خمس حالات.

| الحالة | نهائية | ما الذي `tasks/get` تتضمنه |
| --- | --- | --- |
| `working` | لا | `pollIntervalMs` عندما يقترح الخادم واحدة |
| `input_required` | لا | `inputRequests`، مع الاحتفاظ بكل طلب لم يبتّ فيه |
| `completed` | نعم | `result`، نتيجة الطلب الأصلي، حتى عندما تحتوي على `isError: true` |
| `failed` | نعم | `error`، خطأ JSON-RPC الذي أنهى المهمة |
| `cancelled` | نعم | لا شيء إضافيًا |

## شغّل المختبر

أعد إعداد [حل Python](solution/python/README.md)، ثم شغّل هذا الأمر من
`solution/python`:

```powershell
python -W error client.py
```

يبدأ العميل ثلاث عمليات خادم منفصلة عبر stdio. وتستخدم العمليات الثلاث
ملف SQLite نفسه. سيظهر لك ناتج شبيه بما يلي:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| الناتج | ما الذي يوضحه |
| --- | --- |
| `protocolVersion` | استخدم العميل والخادم الإصدار 2026-07-28. |
| `withoutExtension` | من دون تفعيل الامتداد، أعادت الأداة نفسها نتيجة عادية. لم تُنشأ أي مهمة. |
| `approvalWithoutExtension` | رُفض استدعاء لا يمكن إكماله من دون مهمة مع `-32021`. |
| `handle` | بعد التفعيل، أعاد الخادم مقبض مهمة. حفظه العميل ثم قطع الاتصال. |
| `input requested` | استعلم عميل جديد، يتواصل مع عملية خادم جديدة، عن المقبض المحفوظ واكتشف أن المهمة تتطلب موافقة. |
| `resumed` | بعد الموافقة، اكتملت المهمة بنص التقرير نفسه. |

### اقرأ تتبّع الاتصال

حُفظ التشغيل عبر Streamable HTTP في
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
ويعرض ثماني عمليات تبادل: `server/discover`، و `tools/call` يعيد
مهمة، وأربعة `tasks/get` استعلامات، و `tasks/update`، ثم `tasks/get`.
يتضمن كل طلب `io.modelcontextprotocol/protocolVersion: 2026-07-28`
في `_meta`. وقد استُبدلت معرّفات المهام بـ `<taskId>`. إليك استعلامًا يعثر على
المهمة وهي تنتظر إدخالًا:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

يحذف هذا المقتطف بعض الحقول، مثل `createdAt`, `ttlMs`، و
‏elicitation `requestedSchema`‏، و `_meta`الخادم. لاحظ أن
`tasks/get` النتيجة تستخدم `resultType: "complete"`. أما `CreateTaskResult`
من `tools/call` فيستخدم `"task"`.

للتحقق من التتبّع المضمّن، شغّل `python -W error wire_trace.py --check`
من `solution/python`.

## اعرف القواعد

تأتي هذه القواعد من
[مواصفة Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
ما لم يذكر الجدول خلاف ذلك. وتتطابق الكلمات المفتاحية تمامًا مع المواصفة.

| القاعدة | الكلمة المفتاحية | موضع ظهورها في المختبر | المصدر |
| --- | --- | --- | --- |
| يعيد الخادم `CreateTaskResult` إلى عميل لم يضمّن الامتداد في ذلك الطلب | **يجب ألا** | `intercept_tool_call` يتحقق أولًا من الامتدادات المعلنة في الطلب. | [التفاوض على الإمكانات][spec-negotiation] |
| يعيد الخادم `CreateTaskResult` وفق تقديره الخاص، لكل طلب | **يجوز** | `word_count` يجيب دائمًا فورًا. `generate_report` يعيد مهمة. | [التفاوض على الإمكانات][spec-negotiation] |
| يكون العميل الذي أعلن عن الامتداد مستعدًا للتعامل مع أي من `CallToolResult` أو `CreateTaskResult` | **يجب** | `TasksClientExtension` يدّعي `resultType: "task"`. | [التفاوض على الإمكانات][spec-negotiation] |
| يعيد الخادم الذي لا يستطيع خدمة عميل لم يعلن عن الامتداد من دون مهمة `-32021` ويذكر الامتداد | **يجب** | `require_approval` من دون تفعيل الامتداد | [التفاوض على الإمكانات][spec-negotiation] |
| `resultType` يكون `"task"` على `CreateTaskResult` ولا يظهر مطلقًا في أي نتيجة أخرى | **يجب**, **يجب ألا** | تستخدم المقابض `"task"`. `tasks/*` وتستخدم النتائج `"complete"`. | [النتائج متعددة الأشكال][spec-polymorphic] |
| يعيد الخادم `CreateTaskResult` فقط بعد إنشاء المهمة بشكل دائم | **يجب ألا** | تُعتمد عملية الإدراج في SQLite قبل إعادة المقبض. | [إنشاء المهمة][spec-creation] |
| يحترم العملاء `pollIntervalMs`، التي قد تتغير أثناء تنفيذ المهمة | **ينبغي**, **يجوز** | `TaskClient.wait` ويستخدم أحدث مدة فاصلة: 250 مللي ثانية أثناء العمل، و1000 مللي ثانية أثناء انتظار الإدخال. | [استعلام المهام][spec-polling] |
| يحفظ العملاء معرّفات المهام كي يتسنى استئناف الاستعلام بعد إعادة التشغيل | **ينبغي** | `save_handle` و `load_handle` | [استعلام المهام][spec-polling] |
| بالنسبة إلى `input_required`, `inputRequests` يتضمن كل طلب لم يبتّ فيه | **يجب** | `tasks/get` يعيد `approval-1` حتى تتم الإجابة عنه. | [استعلام المهام][spec-polling] |
| يتعامل العملاء مع كل إدخال `inputRequests` كما لو كان طلبًا مستقلًا مكافئًا | **يجب** | سياسة الإجابة الافتراضية، `decline_all`، ترفض كل ما لم يراجعه شخص. | [طلبات تحديث المهمة][spec-update] |
| كل مفتاح `inputRequests` فريد طوال عمر المهمة | **يجب** | `approval-1` ويصدر مرة واحدة. ويجيب العميل عن كل مفتاح مرة واحدة. | [طلبات تحديث المهمة][spec-update] |
| يقرّ الخادم `tasks/update` بنتيجة فارغة، ويتجاهل المفاتيح التي ليست قيد الانتظار | **يجب**, **ينبغي** | يُقرّ بالمفاتيح المجهولة والمتكررة، لكن لا أثر لها. | [طلبات تحديث المهام][spec-update] |
| يستخدم الإلغاء `tasks/cancel`ولا يستخدم أبدًا `notifications/cancelled` | **يجب ألا** | `TaskClient.cancel` | [إلغاء المهام][spec-cancel] |
| بعد إقرار الإلغاء، يمكن أن تظل الحالة `working` ويمكن أن تنتهي بحالة غير `cancelled` | **يجوز** | تتوقف المهمة الجارية عند خطوتها التالية. وتظل المهمة المكتملة `completed`. | [إلغاء المهام][spec-cancel] |
| `failed` لا يُستخدم مطلقًا لنتيجة أداة ذات `isError: true`. تتضمن المهمة الفاشلة `error`، وينبغي أن تتضمن `statusMessage` | **يجب ألا**, **يجب**, **ينبغي** | تكون الموافقة المرفوضة `completed` مع `isError`. ويكون عطل العارض `failed` مع `-32603`. | [أخطاء تنفيذ المهام][spec-exec-errors] |
| في Streamable HTTP، يضبط العميل `Mcp-Name` على `params.taskId` من أجل `tasks/get`, `tasks/update`، و `tasks/cancel` | **يجب** | تضبط نماذج الطلب `name_param = "taskId"`، لذا يملأ SDK الترويسة. | [ترويسات التوجيه][spec-routing] |
| غير صالح أو غير معروف `taskId` يعيد `-32602` | **يجب** بالنسبة إلى `tasks/get`, **ينبغي** للتحديث والإلغاء | تعيد الطرق الثلاث `-32602` "فشل استرداد المهمة: لم يتم العثور على المهمة". | [أخطاء البروتوكول][spec-protocol-errors] |
| عميل لا يعلن عن الامتداد ويرسل `tasks/get`, `tasks/update`، أو `tasks/cancel` يحصل على `-32021` | **يجب** | `_load` يستدعي SDK الخاص بـ `require_client_extension`. | [أخطاء البروتوكول][spec-protocol-errors] |
| تتمتع معرّفات المهام بقدر كافٍ من العشوائية يمنع طرفًا ثالثًا من تخمينها | **يجب** | `secrets.token_urlsafe(32)` | [اعتبارات الأمان][spec-security] |
| يصادق الخادم على كل طلب مهمة ويصرّح به | **يجب** | تُخزّن كل مهمة مع مالكها ولا تُحمّل إلا لذلك المالك. | [اعتبارات الأمان][spec-security] |
| بعد انتهاء TTL، يمكن للخادم تعليم المهمة بأنها `failed` وحذفها | **يجوز** | يحذف المختبر مهمة منتهية الصلاحية ويعيد `-32602` "انتهت صلاحية المهمة". | [استطلاع المهام][spec-polling] |
| عبر HTTP، يرفض الخادم ترويسة `Mcp-Name` التي لا تطابق المتن، مع HTTP 400 و `-32020` | **يجب** (الأساسية) | `check_routing_header` | [التحقق من صحة خادم Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### التطبيق العملي في هذا المختبر

هذه الخيارات ليست متطلبات للمواصفة. إنها ممارسات هندسية
تجعل المختبر أكثر أمانًا أو أسهل في المتابعة.

- **الخطأ نفسه عند طلب مهمة مستخدم آخر.** تتطلب المواصفة إجراء
  فحص تفويض لكل طلب مهمة، لكنها لا تحدد خطأً لحالة
  المتصل الخاطئ. يعيد المختبر خطأ `-32602` "لم يتم العثور على المهمة" نفسه الذي يعيده
  عند عدم وجود المهمة، لذا لا يستطيع المتصل معرفة ما إذا كانت مهمة شخص آخر
  موجودة.
- **التراجع مع عشوائية.** عندما يقترح الخادم فاصلًا زمنيًا، ينتظر العميل
  تلك المدة مضافًا إليها عشوائية تصل إلى 10%، ما يوزع الحمل على عدد كبير من
  العملاء. ومن دون اقتراح، يزيد مدة الانتظار تدريجيًا من ثانية واحدة إلى 30
  ثانية كحد أقصى.
- **`Mcp-Name` التحقق من صحة `tasks/*`.** يسرد جدول ترويسات النواة
  `Mcp-Name` فقط لـ `tools/call`, `resources/read`، و `prompts/get`، ولا يتحقق SDK إلا من تلك الطرق. وبما أن مواصفة Tasks تجعل العملاء
  يرسلون
  للتوجيه، يطبق المختبر قاعدة التحقق من صحة الخادم الأساسية `Mcp-Name` على
  أيضًا، حتى لا يختلف الموجّه والخادم أبدًا بشأن `tasks/*` المهمة التي يتعلق بها الطلب.
  من أجل
- **عامل كسول.** يتقدم التقرير المحاكى خطوة واحدة كلما
  حُمّلت المهمة، استنادًا إلى الساعة. وهذا يجعل الاختبارات حتمية.
  يشغّل الخادم الحقيقي العمل في الخلفية أو في قائمة انتظار.
- **تخزين SQLite.** يكفي SQLite لإثبات أن المهمة تصمد أمام
  إعادة التشغيل. أما النشر الذي يضم عدة مثيلات للخادم فيحتاج إلى تخزين مشترك،
  أو توجيه الطلبات بواسطة `Mcp-Name` إلى المثيل الذي يحتفظ بالمهمة.
- **هوية محلية على stdio.** لا يتضمن stdio مصادقة، لذا تنتمي كل
  مهمة على stdio إلى المستخدم المحلي. أما عبر HTTP، فتنتمي المهام إلى
  المتصل الذي تمت مصادقته.
- **رموز تجريبية ثابتة.** تقبل اختبارات HTTP `alice-token` و
  `bob-token`. أما الخادم الحقيقي فيتحقق من الرموز التي
  يصدرها خادم التفويض.

> [!WARNING]
> لا يثبت معرّف المهمة أن المتصل مخوّل برؤية المهمة. تسمح المواصفة
> للخادم بالتعامل مع معرّفات المهام كرموز حاملة لحالته المخزنة، لكنها
> تظل تشترط إجراء فحص المصادقة والتفويض لكل طلب مهمة.
> اربط كل مهمة بالمتصل الذي أنشأها.

## فهم الخادم

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) يعرّف فئة امتداد واحدة.
`intercept_tool_call` يعمل قبل المعالجة المعتادة للأدوات في SDK، بحيث يمكنه
اختيار شكل النتيجة:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` يسجل `tasks/get`, `tasks/update`، و `tasks/cancel` كـ
`MethodBinding` كائنات لا يقدمها SDK إلا لإصدار البروتوكول
2026-07-28. وتحمّل كل طريقة من طرق المهام المهمة بالطريقة نفسها، وفق هذا الترتيب:

1. تحقق من أن `Mcp-Name` يطابق `params.taskId` عبر HTTP.
2. تحقق من أن هذا الطلب أعلن عن الامتداد.
3. حمّل المهمة للمتصل المالك لها فقط.
4. احذف المهمة وأعد خطأً إذا انقضت مدة TTL الخاصة بها.
5. قدّم العمل المحاكى إلى الوقت الحالي.

`tasks/cancel` لا يسجل سوى النية. تتوقف المهمة الجارية عند حد
الخطوة التالية. أما المهمة التي تنتظر إدخالًا فلا يوجد عمل قيد التنفيذ، لذا تُلغى
فورًا. وتحتفظ المهمة التي انتهت بالفعل بحالتها النهائية.

لا ينفذ المختبر `tasks/result` أو `tasks/list`. فهما جزء من
واجهة Tasks التجريبية الأقدم، ولا وجود لهما في الامتداد.

## فهم العميل

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) يمنحك طريقتين لاستخدام المهمة.

- **الشفاف.** `TasksClientExtension` يعلن عن الامتداد ويتلقى
  النتائج باستخدام `resultType: "task"`. `Client.call_tool` ثم يستطلع حالة المهمة
  نيابةً عنك ويعيد النتيجة النهائية `CallToolResult`، لذا يبدو الرمز الخاص بك كما لو كان
  استدعاءً لم يستخدم مهمة قط.
- **الصريح.** `session.call_tool(..., allow_claimed=True)` يعيد
  المعرّف. احفظه، ثم مرّره لاحقًا إلى `TaskClient.wait`، التي تستطلع الحالة وتجيب عن كل طلب إدخال
  مرة واحدة، وتعيد الحالة النهائية.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` يحوّل `tools/call` مهمة نهائية إلى ما
كان سيعيده. ويرفع `MCPError` عند `failed` و `TaskCancelledError` عند
`cancelled`.

> [!NOTE]
> يوافق العرض التوضيحي على طلب الإدخال تلقائيًا ليعمل من دون
> تدخل منك. وفي بيئة مضيفة حقيقية، اعرض طلب الاستجلاء على شخص، كما تفعل مع
> طلب `elicitation/create` مباشر. المهمة ليست قناة أعلى موثوقية.

## التحقق من السلوك

من [`solution/python`](solution/python/README.md)، شغّل الاختبارات الـ21 في
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

تتحقق معظم الاختبارات أيضًا من حالة سلبية، لذا تفشل للسبب الصحيح إذا
اختل السلوك.

| الاختبار | ما الذي يثبته |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | من دون الاشتراك، يعيد الاستدعاء نتيجة كاملة ويظل مخزن المهام فارغًا. وينشئ الاستدعاء نفسه مهمة واحدة عند الاشتراك. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`، و `tasks/cancel` من عميل لم يعلن عن الامتداد تُعيد `-32021` وتذكر الامتداد. ولا يؤثر الإلغاء المرفوض. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | يُرفض الاستدعاء الذي لا يمكن تشغيله من دون مهمة، ولا تُنشأ أي مهمة. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` يعلن عن الامتداد في 2026-07-28. ويُرفض المعرّف غير المسبوق بالبادئة. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | يحصل العميل المشترك على نتيجة فورية من `word_count` وعلى مهمة من `generate_report`. وتعيد الوسيطات غير الصالحة خطأ أداة، لا مهمة. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` يعيد النتيجة النهائية لمهمة. |
| `test_task_survives_client_and_server_restart` | يستأنف خادم جديد وعميل جديد يستخدمان ملف SQLite نفسه المعرّف المحفوظ حتى الاكتمال. ولا يحتوي المعرّف المحفوظ على مالك. ويعيد المخزن الفارغ "لم يتم العثور على المهمة". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | مع تعطيل العشوائية واستخدام ساعة زائفة، ينتظر العميل الفواصل الزمنية المقترحة بالضبط (250 مللي ثانية، ثم 1000 مللي ثانية أثناء انتظار الإدخال). ويحمل كل `tasks/*` طلب معرّف المهمة في `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | الممارسة: لا تضيف العشوائية سوى وقت إضافي وتبقى دون 10%. ومن دون اقتراح، تتضاعف مدة الانتظار حتى 30 ثانية. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | ترويسة `Mcp-Name` خاطئة أو مفقودة تعيد HTTP 400 و `-32020`. أما الصحيحة فتعيد المهمة. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` يجيب عن `approval-1`، وتُستأنف المهمة وتكتمل. ويتم تجاهل المفاتيح المجهولة والمتكررة. |
| `test_declined_input_completes_with_tool_error_not_failed` | تنتهي الموافقة المرفوضة بالحالة `completed` مع `isError: true`، لا `failed`. |
| `test_completed_task_carries_the_tool_result` | تحمل المهمة المكتملة نتيجة الأداة. أما المهمة الجارية فلا نتيجة لها بعد. |
| `test_failed_task_carries_the_json_rpc_error` | تحمل المهمة الفاشلة `-32603` ورسالة حالة. `final_result` يرفعها. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | بعد إقرار الإلغاء، تظل المهمة `working`. ولا تُلغى `cancelled` إلا بعد خطوتها التالية. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | يؤدي إلغاء مهمة منتهية إلى بقائها `completed`. وتُلغى المهمة التي تنتظر إدخالًا فورًا. |
| `test_different_principal_is_denied_the_handle` | يتلقى متصل آخر يملك معرّف المهمة الصحيح "لم يتم العثور على المهمة" من طرق المهام الثلاث. وتظل مهمة المالك تكتمل. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | تعيد معرّفات المهام المجهولة والمنتهية الصلاحية `-32602`، وتُحذف المهمة المنتهية الصلاحية. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | أرسل التتبع المعتمد 2026-07-28 في كل طلب. ويُكتشف خفض الإصدار أو غياب `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | تطابق لقطة جديدة التتبع المعتمد. |
| `test_documented_client_resumes_in_new_processes` | `client.py` يعمل في عمليات فرعية حقيقية، ويطبع التقرير المعروض سابقًا، ويزيل دليل الحالة الخاص به. |

## استكشاف الأخطاء وإصلاحها

| العَرَض | السبب والحل |
| --- | --- |
| `-32021` "لم يعلن العميل عن الامتداد المطلوب" | لم يعلن الطلب عن `io.modelcontextprotocol/tasks`. مرّر `extensions=[TasksClientExtension()]` إلى `Client`. يكون الإعلان لكل طلب على حدة، لذا يجب أن يتضمن كل طلب مهمة هذا الإعلان. |
| `-32602` "فشل استرداد المهمة: لم يتم العثور على المهمة" | المعرّف خاطئ، أو أن المهمة تخص متصلًا آخر، أو أن الخادم بدأ باستخدام ملف `--db` مختلف. |
| `-32602` "فشل استرداد المهمة: انتهت صلاحية المهمة" | انقضت مدة TTL البالغة 15 دقيقة للمهمة. ابدأ مهمة جديدة. |
| HTTP 400 مع `-32020` | `Mcp-Name` لا تطابق `params.taskId`. أرسل نماذج طلبات المهام من `client.py`، فهي تضبط الترويسة نيابةً عنك. |
| `UnexpectedClaimedResult` | استدعيت `session.call_tool` على نتيجة مهمة من دون `allow_claimed=True`. استخدم `Client.call_tool`، أو مرّر `allow_claimed=True` وتعامل مع المعرّف بنفسك. |
| `test_fresh_capture_matches_the_committed_trace` يفشل بعد ترقية SDK | يسجل التتبّع اسم عميل SDK وإصداره. أعد إنشاءه باستخدام `python -W error wire_trace.py` وراجع الفرق. |

## ما الذي حلّ محله

تضمنت مواصفة 2025-11-25 أداةً تجريبية لـ
[المهام](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
في البروتوكول الأساسي. وكانت تستخدم `task` معاملًا في الطلب، وطريقةً حاجبة، و
`tasks/result` طريقة، و `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) نقل
المهام إلى هذا الامتداد وغيّر التصميم:

- يقرر الخادم، لكل طلب، ما إذا كان سيعيد مهمة. ولا يكتفي العميل إلا
  بالإعلان عن قدرته على التعامل معها.
- `tasks/get` يعيد النتيجة النهائية ضمن الاستجابة، لذا لا حاجة إلى `tasks/result`.
- لا توجد `tasks/list`، لذا لا يستطيع مستدعٍ واحد اكتشاف
  مهام مستدعٍ آخر.
- تستخدم المدخلات أثناء التنفيذ `inputRequests` و `tasks/update`، وهي الأشكال نفسها
  كما في الطلبات متعددة الجولات.

هذا الامتداد غير متوافق على مستوى السلك مع النسخة التجريبية. لا
تنسخ أمثلة أقدم `tasks/result` أو `tasks/list` إلى تنفيذ حالي. يجيب خادم هذا المختبر عن كلتا الطريقتين بـ
«الطريقة `-32601` غير
موجودة».

هذا المختبر متابعة عملية لفقرة المهام في
[ميزات البروتوكول المتقدمة](../mcp-protocol-features/README.md#logging-and-extensions),
التي لا تعلن عمدًا عن دعم المهام. للاطلاع على امتدادات Beta الأخرى، راجع
[امتدادات Beta](../mcp-beta-extensions/README.md).

## القيود

لم تُختبر هذه الأجزاء. لذا اعتبرها **غير متحقق منها**.

- اللغات الأخرى. لا يوثّق هذا الدليل إلا حل Python.
- تطبيقات OAuth وTLS ومستمعات الشبكة الحقيقية. تستخدم اختبارات HTTP
  نقل ASGI داخل الذاكرة ورموزًا تجريبية ثابتة.
- `notifications/tasks` عبر `subscriptions/listen`يمكن للخادم **يجوز له** إرسال
  حالة المهمة بهذه الطريقة، لكن هذا المختبر يكتفي بالاستطلاع.
- تحديد معدل الطلبات من جانب الخادم للعملاء الذين يستطلعون بمعدل أسرع من
  `pollIntervalMs`.
- التوجيه حسب `Mcp-Name` عبر عدة مثيلات للخادم.
- استجابات `-32601` الخاصة بـ `tasks/result` و `tasks/list` تم التحقق منها
  بطلب يدوي، لا باختبار.

## مصادر المعلومات

- [نظرة عامة على امتداد المهام](https://modelcontextprotocol.io/extensions/tasks/overview)
  و [نظرة عامة على الامتدادات](https://modelcontextprotocol.io/extensions/overview),
  التي توضح مرحلة Beta. وتُعرَّف المراحل في
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- مواصفة المهام ومخططها، المثبّتان عند `modelcontextprotocol/ext-tasks`
  الالتزام `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  و
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: امتداد المهام](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  و [SEP-2133: الامتدادات](https://modelcontextprotocol.io/seps/2133-extensions).
- صفحات Core بتاريخ 2026-07-28:
  [التفاوض على الامتدادات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [رموز الأخطاء](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  و [التحقق من صحة خادم Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (حزمة wheel المثبّتة): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` المعالجة),
  `mcp/server/request_state.py` (`authenticated_principal`)و
  `mcp_types/_types.py` (أنواع المهام الخاصة بإصدار 2025-11-25 فقط).

عُد إلى [مسار تعلم الوحدة](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
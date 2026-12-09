# امتداد Tasks: إعادة مهمة بدلاً من وعد

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تستغرق بعض استدعاءات الأدوات وقتاً أطول مما ينبغي للعميل انتظاره. باستخدام
امتداد Tasks، يمكن للخادم الرد على `tools/call` بمقبض مهمة بدلاً من
نتيجة. يحفظ العميل هذا المقبض، ويقطع الاتصال، ثم يستعلم مجدداً لاحقاً.
ويمكنه الاستعلام حتى بعد إعادة تشغيله.

تخيل المهمة كتذكرة حفظ معطف. تسلّم معطفك وتحصل على
تذكرة بدلاً من الانتظار عند المنضدة. يمكنك المغادرة والعودة بالتذكرة
فقط، ثم السؤال عما إذا كان معطفك جاهزاً. لكن التذكرة لا تثبت أن
المعطف لك، لذا يتحقق الموظف من هويتك أيضاً.

> [!IMPORTANT]
> يُعد Tasks **امتداداً**, رسمياً لـ MCP، وليس جزءاً من البروتوكول الأساسي. وتدرجه
> [نظرة عامة على الامتدادات](https://modelcontextprotocol.io/extensions/overview)
> باعتباره **تجريبياً**, وفي طريقه إلى المرحلة الأساسية (تم التحقق في 2026-12-04؛ لا تذكر الصفحة
> تاريخاً لهذه المرحلة). لا يستخدمه العملاء والخوادم إلا بعد
> التفاوض عليه. لا يتضمن Python SDK 2.3.0 تطبيقاً مدمجاً لـ Tasks.
> وأنواع المهام الوحيدة فيه هي الأنواع التجريبية الأقدم بتاريخ 2025-11-25. يطبّق هذا المختبر
> عقد الاتصال الخاص بالامتداد بنفسه، باستخدام آليات الامتداد في SDK:
> وهي `Extension` و `MethodBinding` على الخادم، و `ClientExtension`
> و `ResultClaim` على العميل.

## أهداف التعلم

- تفعيل `io.modelcontextprotocol/tasks` لكل طلب، وإظهار أن
  الخادم لا يستخدم Tasks أبداً مع عميل لم يفعّله.
- التعامل مع شكلي النتيجة من أداة واحدة: نتيجة فورية من نوع `CallToolResult` و
  نتيجة من نوع `CreateTaskResult` تحتوي على `resultType: "task"`.
- حفظ مقبض مهمة، وإعادة تشغيل العميل والخادم، ثم استطلاع المقبض
  نفسه حتى الاكتمال باستخدام `tasks/get`.
- الالتزام بقيمة `pollIntervalMs`التي يقترحها الخادم، واللجوء إلى التراجع التدريجي
  مع تفاوت عشوائي عندما لا يقترح الخادم قيمة.
- الاستجابة لطلب إدخال أثناء تنفيذ مهمة باستخدام `tasks/update`.
- قراءة النتائج والأخطاء النهائية، والتعامل مع `tasks/cancel` باعتباره طلباً
  لا ضماناً.
- رفض وصول مستدعٍ مختلف إلى مقبض مهمة.
- تطبيق قواعد التفاوض العامة بشأن الامتدادات من SEP-2133 على أي
  امتداد، وليس Tasks فقط.

## المتطلبات المسبقة

أكمل [الطلبات عديمة الحالة](../../03-GettingStarted/17-stateless-core/README.md),
[الطلبات متعددة جولات التبادل](../../03-GettingStarted/18-multi-round-trip/README.md),
و [ميزات البروتوكول المتقدمة](../mcp-protocol-features/README.md). يشرح
درس الطلبات متعددة جولات التبادل `inputRequests` و `inputResponses`، اللذين
يعيد Tasks استخدامهما.

| اللغة | بيئة التشغيل | إصدار SDK المثبّت | التعليمات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [حل Python](solution/python/README.md) |

لا يلزم أي موارد سحابية أو بيانات اعتماد للنموذج. يستخدم المثال
آلية النقل stdio. وتشغّل الاختبارات الخادم أيضاً عبر Streamable HTTP، في
الذاكرة، باستخدام مستدعيين تجريبيين. خصص نحو 60 إلى 75 دقيقة.

## اعرف متى تستخدم مهمة

تتعامل عدة ميزات في MCP مع الحالات التي تستغرق وقتاً. وهي تجيب عن
أسئلة مختلفة.

| الآلية | السؤال الذي تجيب عنه | مدة استمرارها |
| --- | --- | --- |
| إشعارات التقدم | «كيف يسير هذا الطلب؟» | فقط ما دام تدفق استجابة الطلب مفتوحاً. راجع [ميزات البروتوكول المتقدمة](../mcp-protocol-features/README.md#progress-and-cancellation). |
| الاشتراكات | «أخبرني عندما يتغير الكتالوج.» | فقط ما دام تدفق `subscriptions/listen` مفتوحاً. راجع [الاشتراكات](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «سأستعلم مجدداً لاحقاً.» | يحتفظ الخادم بحالة المهمة، فتستمر بعد انقطاع الاتصال حتى تنتهي مدة صلاحيتها TTL. |
| مفتاح عدم التكرار أو مفتاح العملية | «هل نفذت هذا بالفعل؟» | ما دام تطبيقك يخزّنه. هذا خيار في تصميم التطبيق، وليس ميزة في MCP. |

يمنع مفتاح عدم التكرار الاستدعاء المُعاد من تكرار أثر جانبي. أما معرّف
العمل الذي تعيده أداة كنص فهو مجرد محتوى في نتيجة عادية. في كلتا
الحالتين، لا يستطيع عميل MCP عام استطلاع النتيجة، ولا يعيد الخادم
أبداً `resultType: "task"`. أما مع Tasks، فيعرّف البروتوكول نفسه
المقبض وطريقة الاستطلاع وتبادل المدخلات والحالات النهائية، بحيث
يستطيع أي عميل يدعم الامتداد متابعة المهمة.

## التفاوض على امتداد

تتبع الامتدادات القواعد نفسها أياً كان الامتداد المستخدم. تنص
[صفحة الإصدارات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
على ما يلي:

- معرّفات الامتدادات **يجب** أن تتبع قواعد تسمية مفاتيح `_meta` ، مع بادئة
  إلزامية. لا يُعد معرّف مثل `tasks` صالحاً بمفرده.
- إذا كان أحد الطرفين يدعم امتداداً والآخر لا يدعمه،
  فإنه **يجب** على الطرف الداعم إما العودة إلى سلوك البروتوكول الأساسي أو رفض
  الطلب بخطأ مناسب.
- الامتدادات **ينبغي** أن توثّق سلوكها الاحتياطي المتوقع.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) يضيف أن
بادئة المورّد **ينبغي** أن تكون اسم نطاق معكوساً، مثل
`io.modelcontextprotocol` أو `com.example`. تستخدم الامتدادات الرسمية البادئة
`io.modelcontextprotocol` .

في إصدار 2026-07-28 لا توجد مصافحة، لذا يجري التفاوض في كل طلب.
يعلن العميل عن الامتداد في حقل الطلب `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

ويعلن الخادم عن المعرّف نفسه ضمن `capabilities.extensions` في
نتيجته `server/discover` . تعني القيمة `{}` «مدعوم، بلا إعدادات».

يوثّق هذا المختبر سلوكه الاحتياطي كما يلي:

| لا يعلن العميل عن Tasks ويستدعي... | الخادم... | السبب |
| --- | --- | --- |
| `generate_report` | ينفّذ التقرير بشكل متزامن ويعيد نتيجة عادية مكتملة. | تنجح العودة إلى السلوك الأساسي، لذا يتراجع الخادم بسلاسة. |
| `generate_report` مع `require_approval: true` | يعيد الخطأ `-32021` مع `data.requiredCapabilities.extensions`. | تحتاج الموافقة أثناء التنفيذ إلى مهمة، لذا يجب على الخادم رفض الطلب. |
| `tasks/get`, `tasks/update`، أو `tasks/cancel` | يعيد الخطأ `-32021`. | تتطلب مواصفة Tasks ذلك للعملاء الذين لم يعلنوا عن الامتداد. |

يفرض SDK أيضاً قاعدة البادئة. يؤدي تعريف صنف فرعي من `Extension` بمعرّف
بلا بادئة إلى إطلاق `TypeError` بمجرد أن يقرأ Python
الصنف.

## كيف تعمل المهمة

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

تكون المهمة دائماً في إحدى خمس حالات.

| الحالة | نهائية | ما يتضمنه `tasks/get` من محتوى |
| --- | --- | --- |
| `working` | لا | `pollIntervalMs` عندما يقترح الخادم قيمة |
| `input_required` | لا | `inputRequests`، ويحتوي على كل طلب معلّق |
| `completed` | نعم | `result`، نتيجة الطلب الأصلي، حتى عندما تحتوي على `isError: true` |
| `failed` | نعم | `error`، خطأ JSON-RPC الذي أنهى المهمة |
| `cancelled` | نعم | لا شيء إضافي |

## تشغيل المختبر

أعدّ [حل Python](solution/python/README.md)، ثم شغّل ما يلي من
`solution/python`:

```powershell
python -W error client.py
```

يبدأ العميل ثلاث عمليات خادم منفصلة عبر stdio. تستخدم العمليات الثلاث
ملف SQLite نفسه. سترى مخرجات مثل هذه:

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

| المخرجات | ما توضحه |
| --- | --- |
| `protocolVersion` | استخدم العميل والخادم الإصدار 2026-07-28. |
| `withoutExtension` | من دون تفعيل الخيار، أعادت الأداة نفسها نتيجة عادية. لم تُنشأ أي مهمة. |
| `approvalWithoutExtension` | رُفض الاستدعاء الذي لا يمكن إتمامه دون مهمة بالرد `-32021`. |
| `handle` | بعد تفعيل الخيار، أعاد الخادم مقبض مهمة. حفظه العميل وقطع الاتصال. |
| `input requested` | استعلم عميل جديد، يتواصل مع عملية خادم جديدة، باستخدام المقبض المحفوظ ووجد أن المهمة تحتاج إلى موافقة. |
| `resumed` | بعد الموافقة، اكتملت المهمة بنص التقرير نفسه. |

### اقرأ أثر الاتصال

يُحفظ تشغيل عبر Streamable HTTP في
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
يعرض الأثر ثمانية تبادلات: `server/discover`، و `tools/call` الذي يعيد مهمة
، وأربعة استعلامات `tasks/get` ، و `tasks/update`، و `tasks/get`.
يحمل كل طلب `io.modelcontextprotocol/protocolVersion: 2026-07-28`
في `_meta`. تُستبدل معرّفات المهام بـ `<taskId>`. في ما يلي الاستعلام الذي يجد
المهمة بانتظار إدخال:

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
الخاص بطلب الإدخال `requestedSchema`، و `_meta`الخاص بالخادم. لاحظ أن نتيجة
`tasks/get` تستخدم `resultType: "complete"`. وحده `CreateTaskResult`
من `tools/call` يستخدم `"task"`.

للتحقق من الأثر المودَع، شغّل `python -W error wire_trace.py --check`
من `solution/python`.

## تعرّف على القواعد

تأتي هذه القواعد من
[مواصفات المهام](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
ما لم يذكر الجدول خلاف ذلك. تطابق الكلمات المفتاحية ما ورد في المواصفات تمامًا.

| القاعدة | الكلمة المفتاحية | موضع ظهورها في المختبر | المصدر |
| --- | --- | --- | --- |
| يعيد الخادم `CreateTaskResult` إلى عميل لم يُدرج الامتداد في ذلك الطلب | **يجب ألا** | `intercept_tool_call` يتحقق أولًا من الامتدادات المعلنة في الطلب. | [التفاوض على القدرات][spec-negotiation] |
| يعيد الخادم `CreateTaskResult` وفق تقديره الخاص، لكل طلب | **يجوز** | `word_count` يجيب دائمًا على الفور. `generate_report` يعيد مهمة. | [التفاوض على القدرات][spec-negotiation] |
| يكون العميل الذي يعلن الامتداد مستعدًا للتعامل مع `CallToolResult` أو `CreateTaskResult` | **يجب** | `TasksClientExtension` يعلن `resultType: "task"`. | [التفاوض على القدرات][spec-negotiation] |
| يعيد الخادم الذي لا يستطيع خدمة عميل لم يعلن الامتداد دون مهمة `-32021` ويذكر اسم الامتداد | **يجب** | `require_approval` دون تفعيل الخيار | [التفاوض على القدرات][spec-negotiation] |
| `resultType` يكون `"task"` في `CreateTaskResult` ولا يكون في أي نتيجة أخرى أبدًا | **يجب**, **يجب ألا** | تستخدم المقابض `"task"`. `tasks/*` وتستخدم النتائج `"complete"`. | [النتائج متعددة الأشكال][spec-polymorphic] |
| لا يعيد الخادم `CreateTaskResult` إلا بعد إنشاء المهمة وتخزينها تخزينًا دائمًا | **يجب ألا** | تُعتمد عملية الإدراج في SQLite قبل إعادة المقبض. | [إنشاء المهمة][spec-creation] |
| يحترم العملاء `pollIntervalMs`، الذي يمكن أن يتغير أثناء المهمة | **ينبغي**, **يجوز** | `TaskClient.wait` يستخدم أحدث فاصل زمني: 250 مللي ثانية أثناء العمل و1000 مللي ثانية أثناء انتظار الإدخال. | [الاستعلام عن المهمة][spec-polling] |
| يحفظ العملاء معرّفات المهام حفظًا دائمًا ليستأنفوا الاستعلام بعد إعادة التشغيل | **ينبغي** | `save_handle` و `load_handle` | [الاستعلام عن المهمة][spec-polling] |
| بالنسبة إلى `input_required`, `inputRequests` يحتوي على كل طلب معلّق | **يجب** | `tasks/get` يعيد `approval-1` إلى أن يُجاب عنه. | [الاستعلام عن المهمة][spec-polling] |
| يتعامل العملاء مع كل إدخال في `inputRequests` كما يتعاملون مع الطلب المستقل المكافئ | **يجب** | ترفض سياسة الإجابة الافتراضية، `decline_all`، أي شيء لم يراجعه شخص. | [طلبات تحديث المهمة][spec-update] |
| كل مفتاح في `inputRequests` فريد طوال عمر المهمة | **يجب** | `approval-1` يُصدر مرة واحدة. يجيب العميل عن كل مفتاح مرة واحدة. | [طلبات تحديث المهمة][spec-update] |
| يقرّ الخادم باستلام `tasks/update` بنتيجة فارغة، ويتجاهل المفاتيح غير المعلّقة | **يجب**, **ينبغي** | يُقرّ باستلام المفاتيح غير المعروفة والمتكررة، لكن ليس لها أي أثر. | [طلبات تحديث المهمة][spec-update] |
| يستخدم الإلغاء `tasks/cancel`، ولا يستخدم أبدًا `notifications/cancelled` | **يجب ألا** | `TaskClient.cancel` | [إلغاء المهمة][spec-cancel] |
| بعد الإقرار بالإلغاء، يمكن أن تبقى الحالة `working` وأن تنتهي بحالة غير `cancelled` | **يجوز** | تتوقف المهمة الجارية عند خطوتها التالية. وتبقى المهمة المكتملة في حالة `completed`. | [إلغاء المهمة][spec-cancel] |
| `failed` لا يُستخدم أبدًا لنتيجة أداة تتضمن `isError: true`. تتضمن المهمة الفاشلة `error`، وينبغي أن تتضمن `statusMessage` | **يجب ألا**, **يجب**, **ينبغي** | الموافقة المرفوضة هي `completed` مع `isError`. أما خطأ العارض فهو `failed` مع `-32603`. | [أخطاء تنفيذ المهمة][spec-exec-errors] |
| في Streamable HTTP، يضبط العميل `Mcp-Name` على `params.taskId` لـ `tasks/get`, `tasks/update`، و `tasks/cancel` | **يجب** | تضبط نماذج الطلبات `name_param = "taskId"`، لذا تملأ SDK الترويسة. | [ترويسات التوجيه][spec-routing] |
| عندما يكون `taskId` غير صالح أو غير معروف، يُعاد `-32602` | **يجب** لـ `tasks/get`, **ينبغي** للتحديث والإلغاء | تعيد الطرق الثلاث جميعها `-32602` «تعذر استرداد المهمة: لم يُعثر على المهمة». | [أخطاء البروتوكول][spec-protocol-errors] |
| يحصل العميل الذي لم يعلن الامتداد ويرسل `tasks/get`, `tasks/update`، أو `tasks/cancel` على `-32021` | **يجب** | `_load` يستدعي التابع الخاص بـ SDK `require_client_extension`. | [أخطاء البروتوكول][spec-protocol-errors] |
| تتمتع معرّفات المهام بقدر كافٍ من العشوائية يمنع أي طرف ثالث من تخمينها | **يجب** | `secrets.token_urlsafe(32)` | [اعتبارات الأمان][spec-security] |
| يتحقق الخادم من هوية مقدّم كل طلب مهمة ومن صلاحياته | **يجب** | تُخزّن كل مهمة مع مالكها ولا تُحمّل إلا لذلك المالك. | [اعتبارات الأمان][spec-security] |
| بعد انتهاء TTL، يجوز للخادم وضع علامة `failed` على المهمة وحذفها | **يجوز** | يحذف المختبر المهمة المنتهية الصلاحية ويعيد `-32602` «انتهت صلاحية المهمة». | [الاستعلام عن المهمة][spec-polling] |
| في HTTP، يرفض الخادم ترويسة `Mcp-Name` التي لا تطابق المحتوى، ويعيد HTTP 400 و `-32020` | **يجب** (الأساسي) | `check_routing_header` | [التحقق في خادم Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### تدرّب في هذا المختبر

هذه الاختيارات ليست متطلبات للمواصفة. إنها ممارسات هندسية تجعل
المختبر أكثر أمانًا أو أسهل في اتباعه.

- **الخطأ نفسه لمهمة تخص مستدعيًا آخر.** تفرض المواصفة إجراء
  فحص تفويض لكل طلب مهمة، لكنها لا تحدد خطأً لمستدعٍ
  غير صحيح. يعيد المختبر خطأ `-32602` "المهمة غير موجودة" نفسه كما
  في حالة المهمة المفقودة، لذلك لا يستطيع المستدعي معرفة ما إذا كانت مهمة شخص آخر
  موجودة.
- **التراجع مع إضافة تفاوت عشوائي.** عندما يقترح الخادم فترةً زمنية، ينتظر العميل
  تلك المدة، مضافًا إليها تفاوت عشوائي يصل إلى 10%، ما يوزع الأحمال على العديد من
  العملاء. وإذا لم يُقترح شيء، يزيد فترة الانتظار تدريجيًا من ثانية واحدة إلى 30
  ثانية كحد أقصى.
- **`Mcp-Name` التحقق من صحة `tasks/*`.** يسرد جدول الترويسات الأساسية
  `Mcp-Name` فقط لـ `tools/call`, `resources/read`، و `prompts/get`، و
  ولا تتحقق حزمة SDK إلا من هذه الطرق. وبما أن مواصفة Tasks تلزم العملاء
  بإرسال `Mcp-Name` لأغراض التوجيه، يطبق المختبر قاعدة التحقق من صحة الخادم الأساسية
  أيضًا على `tasks/*` ، حتى لا يختلف جهاز التوجيه والخادم أبدًا بشأن
  المهمة التي يستهدفها الطلب.
- **عامل كسول.** يتقدم التقرير المحاكى خطوة واحدة في كل مرة يتم فيها
  تحميل المهمة، استنادًا إلى الساعة. وهذا يجعل الاختبارات حتمية.
  ينفذ الخادم الحقيقي العمل في الخلفية أو ضمن قائمة انتظار.
- **تخزين SQLite.** تكفي SQLite لإثبات بقاء المهمة بعد
  إعادة التشغيل. ويتطلب النشر الذي يضم عدة مثيلات للخادم تخزينًا مشتركًا،
  أو توجيهًا بحسب `Mcp-Name` إلى المثيل الذي يحتفظ بالمهمة.
- **هوية محلية عبر stdio.** لا يوفر stdio مصادقة، لذا تنتمي كل
  مهمة عبر stdio إلى المستخدم المحلي. أما عبر HTTP، فتنتمي المهام إلى
  المستدعي الذي تمت مصادقته.
- **رموز تجريبية ثابتة.** تقبل اختبارات HTTP `alice-token` و
  `bob-token`. ويتحقق الخادم الحقيقي من الرموز التي يصدرها خادم تفويض.
  يصدرها.

> [!WARNING]
> معرّف المهمة ليس دليلًا على أن المستدعي مخوّل برؤية المهمة. تسمح المواصفة
> للخادم بالتعامل مع معرّفات المهام بوصفها رموز حامل للوصول إلى الحالة المخزنة لديه، لكن
> يظل مطلوبًا منه إجراء فحص للمصادقة والتفويض لكل
> طلب مهمة. اربط كل مهمة بالمستدعي الذي أنشأها.

## فهم الخادم

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) يعرّف فئة امتداد واحدة.
`intercept_tool_call` يعمل قبل معالجة الأدوات المعتادة في حزمة SDK، لذا يمكنه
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

`methods()` يسجل `tasks/get`, `tasks/update`، و `tasks/cancel` بوصفها
`MethodBinding` كائنات لا تقدمها حزمة SDK إلا بدءًا من إصدار البروتوكول
2026-07-28. تحمّل كل طريقة من طرق المهام المهمة بالطريقة نفسها، وبهذا الترتيب:

1. تحقق من أن `Mcp-Name` يطابق `params.taskId` عبر HTTP.
2. تحقق من أن هذا الطلب أعلن عن الامتداد.
3. حمّل المهمة فقط للمستدعي الذي يملكها.
4. احذف المهمة وأعِد خطأً إذا انتهت مدة صلاحيتها.
5. قدّم العمل المحاكى إلى الوقت الحالي.

`tasks/cancel` لا يسجل إلا نية الإلغاء. تتوقف المهمة قيد التنفيذ عند حدّ خطوتها
التالية. أما المهمة التي تنتظر إدخالًا فلا يوجد عمل جارٍ فيها، لذا تُلغى
فورًا. وتحتفظ المهمة التي انتهت بالفعل بحالتها النهائية.

لا ينفذ المختبر `tasks/result` أو `tasks/list`. فهما جزء من
واجهة API التجريبية الأقدم للمهام، ولا يوجدان في الامتداد.

## فهم العميل

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) يتيح لك طريقتين لاستخدام المهمة.

- **شفاف.** `TasksClientExtension` يعلن عن الامتداد ويطلب
  النتائج باستخدام `resultType: "task"`. `Client.call_tool` ثم يستطلع حالة المهمة
  نيابةً عنك ويعيد النتيجة النهائية `CallToolResult`، لذا تبدو شيفرتك كما لو أنها
  استدعاء لم يستخدم مهمة قط.
- **صريح.** `session.call_tool(..., allow_claimed=True)` يعيد
  المعرّف. احفظه، ثم مرّره لاحقًا إلى `TaskClient.wait`، الذي يستطلع الحالة ويجيب عن
  كل طلب إدخال مرة واحدة، ويعيد الحالة النهائية.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` يحوّل المهمة النهائية إلى ما `tools/call` كان
سيعيده. ويرفع `MCPError` عند `failed` و `TaskCancelledError` عند
`cancelled`.

> [!NOTE]
> يوافق العرض التوضيحي تلقائيًا على طلب الإدخال حتى يعمل دون
> مشاركتك. وفي مضيف حقيقي، اعرض طلب الاستجلاء على شخص، كما تفعل مع طلب
> مباشر `elicitation/create` . المهمة ليست قناة ذات مستوى ثقة أعلى.

## التحقق من السلوك

من [`solution/python`](solution/python/README.md)، شغّل الاختبارات الـ21 في
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

تتحقق معظم الاختبارات أيضًا من حالة سلبية، لذا تفشل للسبب الصحيح إذا
تعطل السلوك.

| الاختبار | ما الذي يثبته |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | من دون موافقة مسبقة، يعيد الاستدعاء نتيجة كاملة ويظل مخزن المهام فارغًا. وينشئ الاستدعاء نفسه مهمة واحدة عند الموافقة المسبقة. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`، و `tasks/cancel` من عميل لم يعلن عن الامتداد تعيدان `-32021` وتذكران الامتداد. ولا يؤثر رفض الإلغاء في شيء. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | يُرفض الاستدعاء الذي لا يمكن تنفيذه دون مهمة، ولا تُنشأ أي مهمة. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` يعلن عن الامتداد في 2026-07-28. ويُرفض المعرّف غير المسبوق ببادئة. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | يحصل العميل الموافق مسبقًا على نتيجة فورية من `word_count` وعلى مهمة من `generate_report`. وتعيد الوسيطات غير الصالحة خطأ أداة، لا مهمة. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` يعيد النتيجة النهائية لمهمة. |
| `test_task_survives_client_and_server_restart` | يستأنف خادم جديد وعميل جديد، باستخدام ملف SQLite نفسه، المعرّف المحفوظ حتى الاكتمال. ولا يحتوي المعرّف المحفوظ على معلومات المالك. ويعيد المخزن الفارغ "المهمة غير موجودة". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | عند إيقاف التفاوت العشوائي واستخدام ساعة زائفة، ينتظر العميل الفترات المقترحة بالضبط (250 ms، ثم 1000 ms أثناء انتظار الإدخال). ويحمل كل `tasks/*` طلب معرّف مهمته في `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | تدريب: لا يضيف التفاوت العشوائي إلا وقتًا إضافيًا ويبقى دون 10%. ومن دون اقتراح، تتضاعف مدة الانتظار حتى 30 ثانية. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | إن كان `Mcp-Name` غير صحيح أو مفقود، يعيد HTTP 400 و `-32020`. أما الصحيح فيعيد المهمة. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` يجيب على `approval-1`، ثم تستأنف المهمة وتكتمل. ويتم تجاهل المفاتيح غير المعروفة والمكررة. |
| `test_declined_input_completes_with_tool_error_not_failed` | ينتهي رفض الموافقة بالحالة `completed` مع `isError: true`، لا `failed`. |
| `test_completed_task_carries_the_tool_result` | تحمل المهمة المكتملة نتيجة الأداة. أما المهمة قيد التنفيذ فلم تحصل على نتيجة بعد. |
| `test_failed_task_carries_the_json_rpc_error` | تحمل المهمة الفاشلة `-32603` ورسالة حالة. `final_result` يرفعها. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | بعد إقرار الإلغاء، تظل المهمة `working`. ولا تُصبح `cancelled` إلا بعد خطوتها التالية. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | يترك إلغاء مهمة منتهية حالتها `completed`. أما المهمة التي تنتظر إدخالًا فتُلغى فورًا. |
| `test_different_principal_is_denied_the_handle` | يحصل متصل آخر لديه معرّف المهمة الصحيح على رسالة «المهمة غير موجودة» من جميع طرق المهام الثلاث. وتكتمل مهمة المالك كما ينبغي. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | تُرجع معرّفات المهام غير المعروفة والمنتهية الصلاحية `-32602`، وتُحذف المهمة المنتهية الصلاحية. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | أرسل التتبّع المعتمد 2026-07-28 مع كل طلب. ويُكتشف استخدام إصدار أقدم أو غياب `Mcp-Name` ‏. |
| `test_fresh_capture_matches_the_committed_trace` | تطابق عملية التقاط جديدة التتبّع المعتمد. |
| `test_documented_client_resumes_in_new_processes` | `client.py` يعمل في عمليات فرعية حقيقية، ويطبع التقرير المعروض سابقًا، ويحذف دليل الحالة الخاص به. |

## استكشاف الأخطاء وإصلاحها

| العَرَض | السبب والحل |
| --- | --- |
| `-32021` «لم يعلن العميل عن الامتداد المطلوب» | لم يعلن الطلب عن `io.modelcontextprotocol/tasks`‏. مرّر `extensions=[TasksClientExtension()]` إلى `Client`‏. يجب تضمين الإعلان في كل طلب على حدة، لذا يجب أن يتضمنه كل طلب مهمة. |
| `-32602` «تعذّر استرداد المهمة: المهمة غير موجودة» | المعرّف غير صحيح، أو أن المهمة تخص متصلًا آخر، أو أن الخادم شُغّل باستخدام ملف `--db` ‏. |
| `-32602` «تعذّر استرداد المهمة: انتهت صلاحية المهمة» | انقضت مدة الصلاحية البالغة 15 دقيقة للمهمة. ابدأ مهمة جديدة. |
| استجابة HTTP 400 مع `-32020` | `Mcp-Name` لا يطابق `params.taskId`‏. أرسل نماذج طلب المهمة من `client.py`‏، فهي تضبط الترويسة نيابةً عنك. |
| `UnexpectedClaimedResult` | استدعيت `session.call_tool` على نتيجة مهمة من دون `allow_claimed=True`‏. استخدم `Client.call_tool`‏، أو مرّر `allow_claimed=True` وتولَّ التعامل مع المقبض بنفسك. |
| `test_fresh_capture_matches_the_committed_trace` يفشل بعد ترقية SDK | يسجّل التتبّع اسم العميل وإصداره في SDK. أعد إنشاءه باستخدام `python -W error wire_trace.py` وراجع الفروقات. |

## ما الذي يستبدله هذا

تضمّن مواصفات 2025-11-25 أداة
[للمهام](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
تجريبية في البروتوكول الأساسي. وكانت تستخدم معلَمة `task` في الطلب، وطريقة
`tasks/result` حاجبة، و `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) نقل
المهام إلى هذا الامتداد وغيّر التصميم:

- يقرر الخادم، لكل طلب، ما إذا كان سيُرجع مهمة. أما العميل فلا يفعل سوى
  الإعلان عن قدرته على التعامل مع مهمة.
- `tasks/get` تُرجع النتيجة النهائية ضمن الاستجابة، لذا لا حاجة إلى `tasks/result`.
- ولا يوجد `tasks/list`، لذا لا يستطيع متصل اكتشاف مهام متصل آخر.
  ‏.
- يستخدم الإدخال أثناء التنفيذ `inputRequests` و `tasks/update`‏، وهما بالبنى نفسها
  المستخدمة في الطلبات متعددة الرحلات ذهابًا وإيابًا.

هذا الامتداد غير متوافق على مستوى السلك مع الإصدار التجريبي. لا
تنسخ `tasks/result` أو `tasks/list` من الأمثلة الأقدم إلى تطبيق
حالي. يجيب خادم هذا المختبر عن الطريقتين برسالة `-32601` الطريقة
غير موجودة.

هذا المختبر متابعة عملية لفقرة Tasks في
[ميزات البروتوكول المتقدمة](../mcp-protocol-features/README.md#logging-and-extensions),
التي لا تعلن عن Tasks عمدًا. للاطلاع على امتدادات Beta الأخرى، راجع
[امتدادات Beta](../mcp-beta-extensions/README.md).

## القيود

لم تُختبر الأجزاء التالية. تعامل معها على أنها **غير متحقق منها**.

- لغات أخرى. لا يوثّق هذا الحل سوى Python.
- OAuth وTLS ومستمعات الشبكة الحقيقية. تستخدم اختبارات HTTP وسيلة نقل
  ASGI داخل الذاكرة ورموزًا تجريبية ثابتة.
- `notifications/tasks` عبر `subscriptions/listen`‏. يجوز للخادم **MAY** دفع
  حالة المهمة بهذه الطريقة، لكن هذا المختبر يستخدم الاستطلاع فقط.
- تحديد معدل الاستطلاع من جهة الخادم للعملاء الذين يستطلعون بوتيرة أسرع من
  `pollIntervalMs`.
- التوجيه حسب `Mcp-Name` عبر عدة مثيلات للخادم.
- تم التحقق من استجابات `-32601` لـ `tasks/result` و `tasks/list` ‏
  بطلب يدوي، لا باختبار.

## مصادر المعلومات

- [نظرة عامة على امتداد Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  و [نظرة عامة على الامتدادات](https://modelcontextprotocol.io/extensions/overview),
  التي تحدد مرحلة Beta. وتُعرّف المراحل في
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- مواصفات Tasks ومخططها، المثبتان عند `modelcontextprotocol/ext-tasks`
  الإيداع `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  و
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: امتداد Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  و [SEP-2133: الامتدادات](https://modelcontextprotocol.io/seps/2133-extensions).
- صفحات Core بتاريخ 2026-07-28:
  [التفاوض على الامتدادات](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [رموز الأخطاء](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  و [التحقق من خادم Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (حزمة wheel المثبتة): `mcp/server/extension.py` (`MethodBinding`,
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
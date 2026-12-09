# إنشاء وكيل مستضاف باستخدام Foundry Toolbox

**اختياري – يتطلب السحابة.** هذا الدرس خارج مسار المبتدئين المجاني.

**المرحلة 5 · متقدم · اختياري.** **الوقت التقديري للتخطيط:** 60–90 دقيقة،
باستثناء تجهيز موارد السحابة. **المتطلب السابق:**
[ما هو Foundry Toolbox؟](../../03-GettingStarted/16-foundry-toolbox/README.md)
(الدرس 3.16) و
[دمج MCP مع وكلاء Foundry](../mcp-foundry-agent-integration/README.md)
(الدرس 5.13).

> [!WARNING]
> **يتطلب Azure (موارد مدفوعة).** تحتاج إلى اشتراك Azure، ومشروع
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> يتضمن صندوق أدوات، ونموذج منشور. قد تترتب تكاليف على هذه الموارد
> ما دامت موجودة. تخطَّ هذا الدرس إذا كنت تتبع مسار المبتدئين المجاني؛
> فلا يعتمد أي شيء لاحق في الدورة عليه. عند الانتهاء، اتبع
> [التنظيف عند الانتهاء](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**تنويه بشأن نقطة النهاية المستضافة:** ينطبق هذا الهدف على الشيفرة المحلية
والأدوات في هذه الدورة، وليس على الخدمة المستضافة من Microsoft. لا يؤكد هذا الدرس
إصدار MCP الذي تستخدمه نقطة نهاية Foundry Toolbox المستضافة، ولم
تختبر الدورة نقطة النهاية هذه مقابل `2026-07-28`. تستدعي الأمثلة هنا صندوق الأدوات
عبر مكتبات الوكلاء من Microsoft، لذا فهي لا تطبع إصدار البروتوكول.
قبل الاعتماد على أي سلوك لـ `2026-07-28`، راجع
[وثائق Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
وشغّل
[برنامج القائمة في الدرس 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python)،
الذي يطبع الإصدار الذي يتفاوض عليه صندوق الأدوات لديك. تابع التقدم في
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ما ستتعلمه

بنهاية هذا الدرس، ستتمكن من:

- تشغيل وكيل مستضاف بلغة Python أو .NET يحصل على أدواته من صندوق أدوات
  Foundry.
- توضيح أن `require_approval=always` لا يوقف استدعاء الأداة بحد ذاته، وإضافة
  فحص موافقة من جهة المستدعي يسأل المستخدم أولًا.
- تثبيت وكيل على إصدار واحد من صندوق الأدوات، وشرح آلية الترقية.
- توضيح متى ينبغي تفعيل البحث عن الأدوات لصندوق أدوات كبير.
- وصف كيفية مصادقة صندوق الأدوات لدى أداة لاحقة نيابةً عن المستخدم.

## Toolkit وToolbox والجسر أشياء مختلفة

**Foundry Toolkit** هو إضافة لـ VS Code يمكنها إنشاء شيفرة بدء تشغيل لصندوق
أدوات. **Foundry Toolbox** هي نقطة نهاية MCP مُدارة يستخدمها هذا الدرس. أما
**جسر MCP** في [الدرس 5.13](../mcp-foundry-agent-integration/README.md) فهو
نمط في الدورة تمرر فيه شيفرتك الخاصة أدوات MCP إلى وكيل. راجع
[جدول المقارنة](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ومدخلات المسرد الخاصة بـ
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit)،
و[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox)، و
[جسر MCP](../../00-Introduction/glossary.md#mcp-bridge).

## كيف تتكامل مكونات العينة

تتضمن كل عينة برنامجين:

- **وكيل مستضاف** يوفّر بروتوكول Responses على
  `http://localhost:8088`. ويتصل بصندوق الأدوات لديك عبر MCP باستخدام
  رمز Microsoft Entra ويتيح للنموذج اختيار الأدوات.
- **مستدعٍ** صغير يرسل سؤالًا إلى الوكيل. عندما يريد الوكيل
  تشغيل أداة تتطلب موافقة، يعرض المستدعي اسم الأداة
  ووسائطها ويسألك `y/N` قبل تشغيل أي شيء.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*وصف نصي بديل:* تطرح سؤالًا على المستدعي، فيرسله المستدعي إلى
الوكيل المستضاف. يسرد الوكيل أدوات صندوق الأدوات. عندما يختار النموذج أداة
تتطلب موافقة، يعيد الوكيل طلب موافقة بدلًا من
استدعائها. يعرض المستدعي اسم الأداة ووسائطها ويسألك عن `y`.
ويرسل إجابتك في المحادثة نفسها. لا يستدعي الوكيل الأداة
إلا إذا وافقت؛ وإلا فيجيب من دون الأداة.

| اللغة | الوكيل المستضاف | المستدعي | فحص الموافقة |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

توجد خطوات الإعداد والتشغيل في [ملف README لـ Python](python/README.md) و
[ملف README لـ .NET](dotnet/README.md).

## الموافقة من مسؤولية شيفرتك

في صندوق الأدوات، يمكنك تحديد الأداة على أنها `require_approval=always`
([إعداد require_approval على أداة](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
هذا الإعداد عبارة عن **بيانات وصفية**. نقطة نهاية MCP لصندوق الأدوات **لا تمنع**
`tools/call` لهذه الأداة، لذا لا يزال بإمكان الوكيل استدعاؤها دون أن يُطلب
الإذن من أحد. كما أن جملة في مطالبة النظام مثل «اسأل دائمًا أولًا» لا
تفرض ذلك أيضًا. على الشيفرة التي تشغّل الوكيل أن تتوقف، وتسأل
المستخدم، ثم تتابع فقط بعد الحصول على موافقة. راجع
[فرض الموافقة على الأداة](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

تساعد أُطر عمل الوكلاء، لكنها ليست وسيلة التحقق:

- في Python، تقرأ `FoundryToolbox` البيانات الوصفية `require_approval`
  للأداة عندما لا تضبط `approval_mode`، وتحول استدعاء تلك الأداة إلى
  `mcp_approval_request`.
- في .NET، تغلف `AddFoundryToolboxes` أدوات `always` بحيث تُصدر طلب
  موافقة بدلًا من تشغيلها.

كلاهما **ينشئ** الطلب فحسب. ولا بد من وجود شيء يعرضه على شخص
ويرسل الإجابة. في هاتين العينتين، يتولى المستدعي ذلك، ويُتخذ القرار
بواسطة دالة صغيرة واحدة يمكنك اختبارها:

- لا توافق إلا إذا كتبت `y` أو `yes`.
- **ترفض** أي شيء آخر، بما في ذلك السطر الفارغ.
- **ترفض** عندما لا يكون هناك من يُسأل (مثلًا، إذا أُعيد توجيه الإدخال أو
  شُغّل البرنامج في CI).
- **ترفض** طلبًا لم تتلقه، أو طلبًا يفتقد اسم الأداة أو يتضمن
  وسائط ليست كائن JSON.
- ترسل الإجابة على هيئة `mcp_approval_response` مع
  `approval_request_id` المطابق، ضمن المحادثة نفسها (`previous_response_id`).

Python (`approval.py`، نسخة مختصرة؛ تطبع النسخة الكاملة أيضًا سبب الرفض):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

يتبع .NET (`ApprovalGate.cs`) القواعد نفسها في `ApprovalGate.Decide`.

> [!IMPORTANT]
> **لا توقف تخزين الاستجابات.** يحتفظ الوكيل المستضاف بكل طلب
> موافقة معلّق حتى يتمكن من مطابقته بإجابتك. إذا أرسل المستدعي
> `"store": false`، فلن يحفظ مضيف Python هذه الحالة، ولن يمكن مطابقة
> `mcp_approval_response` لديك. لا تضبط العينات أبدًا `store`.

توصي Learn باستخدام `require_approval: never` ما لم تكن بيئة التشغيل لديك قادرة على الإيقاف المؤقت،
وجمع إجابة ثم المتابعة. تستطيع هذه العينات ذلك، ولذلك تُبقي
`always`. قارن هذا بمواد الموافقة الأخرى في الدورة:

- إرشادات الموافقة في [إضافة LLM إلى العميل](../../03-GettingStarted/03-llm-client/README.md).
- الموافقة باستخدام `yes` في [الدرس 5.13](../mcp-foundry-agent-integration/README.md).
- [الموافقة من مسؤولية وكيلك](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  في الدرس 3.16.
- [وحدة الأمان](../../02-Security/README.md).

## تثبيت إصدار من صندوق الأدوات

كل تغيير على صندوق أدوات ينشئ إصدارًا جديدًا غير قابل للتغيير **إصدار**
([إدارة إصدارات صندوق الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
يصبح الإصدار الأول لصندوق الأدوات هو `default_version`. ولا تصل الإصدارات اللاحقة إلى
الوكلاء حتى
[تروّج أحدها ليكون الافتراضي](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

لصندوق الأدوات نقطتا نهاية
([الحصول على نقطة نهاية MCP لصندوق الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| الدور | نقطة النهاية | السلوك |
| --- | --- | --- |
| المستهلك | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | يقدّم دائمًا الإصدار الحالي `default_version` |
| المطوّر | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | يقدّم ذلك الإصدار تحديدًا |

اختر نقطة نهاية صندوق الأدوات المناسبة
([اختر نقطة نهاية صندوق الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **اتّبع الإصدار الافتراضي** (نقطة نهاية المستهلك). يؤدي الترويج لإصدار جديد إلى تغيير
  أدوات وكيلك من دون إعادة النشر. وتفعل العينتان ذلك افتراضيًا.
- **ثبّت إصدارًا** (نقطة نهاية المطوّر). يحتفظ وكيلك بالأدوات نفسها
  حتى تغيّر إعداداته. استخدم هذا لاختبار إصدار قبل أن
  تروّجه، أو لطرح التغييرات على وكيل واحد في كل مرة.

في عيّنة Python، ثبّت إصدارًا عن طريق تعيين `TOOLBOX_ENDPOINT` إلى
نقطة نهاية المطوّر؛ ولها الأولوية على `TOOLBOX_NAME`. تستخدم عيّنة .NET
تستخدم `AddFoundryToolboxes` مع اسم صندوق الأدوات، ما يوصّلها بنقطة نهاية المستهلك
ويتّبع الإصدار الافتراضي.

## العثور على الأدوات في صندوق أدوات كبير

عندما يحتوي صندوق الأدوات على أدوات كثيرة، فإن إرسال أوصافها كلها إلى النموذج
يهدر مساحة السياق ويزيد احتمال اختيار أدوات خاطئة.
[البحث عن الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
يعالج هذه المشكلة. أضِف `{"type": "toolbox_search"}` إلى صندوق الأدوات، أو حدّد **الأداة
البحث** في Foundry Toolkit. عندئذٍ `tools/list` يخفي أدوات صندوق الأدوات، و
يعرض أداتين مساعدتين بدلًا منها
([آلية عمل البحث عن الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` يستقبل استعلامًا بلغة طبيعية `query` واستعلامًا اختياريًا `limit`
  (القيمة الافتراضية 5، والحد الأقصى 10) ويعرض تعريفات الأدوات الأكثر تطابقًا،
  مرتّبة باستخدام BM25.
- `call_tool` يشغّل أداة تم العثور عليها حسب اسمها.

يقترح Learn استخدام البحث عن الأدوات عندما يحتوي صندوق الأدوات على أكثر من 10 إلى 15 أداة. ولتسهيل العثور على
الأدوات المهمة، عيّن `pin` أو `additional_search_text` لأداة ما
([ضبط اكتشاف الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

تظل الموافقة مطلوبة: يعرض فحص المتصل **الاسم** الحقيقي للأداة و
وسيطاتها في طلب الموافقة، لذا اقرأها بعناية قبل الموافقة على
`call_tool` الطلب. لا تحتاج العينات إلى تغييرات في التعليمات البرمجية لاستخدام البحث عن الأدوات.

## تسجيل الدخول نيابةً عن المستخدم

يسجّل وكيلك الدخول دائمًا إلى صندوق الأدوات باستخدام هوية Entra الخاصة به (وبيانات اعتماد
المطوّر عند التشغيل محليًا). تحتاج بعض الأدوات اللاحقة أيضًا إلى
معرفة **المستخدم** الذي يرسل الطلب، مثلًا لقراءة بريده أو
ملفاته فقط. أعدّ ذلك في **اتصال المشروع**, للأداة،
وليس في تعليمات الوكيل البرمجية ([إعداد تفويض المستخدم في Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

اختيار نوع مصادقة للاتصال
([اختيار نوع مصادقة](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| نوع المصادقة | الجهة التي تتصرف | ملاحظات |
| --- | --- | --- |
| `UserEntraToken` | Foundry أو هوية الوكيل، نيابةً عن المستخدم | يستخدم سياق المستخدم من طلب الوكيل الوارد |
| `AgentOnBehalfOfUser` (**معاينة**) | هوية الوكيل، نيابةً عن المستخدم | يتطلب مخطط نقطة النهاية `AgentBlueprint` المحدّد |
| `OAuth2` | يسجّل المستخدم الدخول إلى الأداة أثناء المحادثة | يُكمل المستخدم موافقة OAuth منفصلة |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*وصف نصي بديل:* يسجّل المستخدم الدخول إلى تطبيق العميل، الذي يرسل
الطلب إلى الوكيل المستضاف. يستدعي الوكيل صندوق الأدوات باستخدام رمزه المميّز الخاص ومعرّف استدعاء الطلب. يبحث صندوق الأدوات عن اتصال الأداة، ويحصل على
رمز مميّز مفوّض لهذا المستخدم، ثم يستدعي الأداة اللاحقة. وتعيد الأداة
البيانات التي يحق لهذا المستخدم وحده الاطلاع عليها.
فقط.

ضع هذه القواعد في اعتبارك:

- تمرّر عمليات التكامل مع الوكيل المستضاف معرّف استدعاء الطلب إلى صندوق الأدوات
  نيابةً عنك (ترويسة `x-agent-foundry-call-id` في). لا تضعه في التعليمات البرمجية بشكل ثابت أو تعِد استخدام معرّف
  من طلب آخر.
- [لا تدعم أدوات OpenAPI تمرير هوية OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  حتى في صندوق الأدوات. استخدم المصادقة المجهولة أو القائمة على مفتاح أو على هوية مُدارة
  لها.
- اختبر باستخدام مستخدمَين مختلفَين وتأكد من أن كلًا منهما لا يرى إلا بياناته.
  لا تسجّل الرموز المميّزة أو روابط الموافقة.

للاطلاع على المفاهيم، راجع
[خيارات تفويض المستخدم](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
و
[توصيل الوكيل بصندوق الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## الميزات قيد المعاينة

ميزات صندوق الأدوات هذه **قيد المعاينة**. وقد تتغير، وقد لا تكون
متاحة في كل منطقة:

- **المهارات** (**قيد المعاينة**):
  [المهارات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **الموصلات المُدارة** (**قيد المعاينة**): خوادم MCP مُدارة تعمل بواسطة
  [مساحات أسماء الموصلات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **المهام طويلة الأمد** (**قيد المعاينة**):
  [العمليات طويلة الأمد](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  يربط Learn هذه الميزة بمواصفة MCP `2025-11-25`. لم تختبر هذه الدورة
  مقابل `2026-07-28`؛ راجع
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** المصادقة (**قيد المعاينة**): راجع
  [تسجيل الدخول نيابةً عن المستخدم](#sign-in-on-the-users-behalf).

لا تعتمد العينات على أي ميزة قيد المعاينة.

## تشغيل العينات

1. أنشئ صندوق أدوات أو أعد استخدام صندوق موجود يحتوي على أداة واحدة على الأقل. لرؤية فحص الموافقة
   قيد التنفيذ، عيّن لإحدى الأدوات `require_approval=always`. اتبع
   [الحصول على نقطة نهاية صندوق الأدوات](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   في الدرس 3.16.
2. اتبع [ملف README لـ Python](python/README.md) أو
   [ملف README لـ .NET](dotnet/README.md) لإعداده، `.env`وشغّل الوكيل، ثم نفّذ
   المتصل.
3. اطرح سؤالًا يتطلب أداة الموافقة. أجب بـ `n` أولًا وتأكد من أن الأداة
   لا تعمل. ثم اطرح السؤال مجددًا وأجب بـ `y`.
4. شغّل الاختبارات دون اتصال. فهي تتحقق من قواعد الموافقة دون Azure.

## لغات أخرى

توفّر Microsoft عمليات تكامل لصندوق الأدوات لكل من **Python و.NET** فقط، لذا لا
يتضمن هذا الدرس عينات TypeScript أو Java أو Rust. وستحتاج لغة أخرى إلى
عميل MCP Streamable HTTP عادي، وتسجيل دخول Entra خاص بها من أجل
`https://ai.azure.com/.default`، وتنفيذها الخاص لعقد تشغيل الوكيل
المستضاف
([استخدام صندوق أدوات مع وكيل مستضاف](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
من المخطط توفير عينات للغات أخرى. وهي بانتظار اختبارها مقابل
مواصفة MCP `2026-07-28`؛ تابع التقدم في
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## التنظيف عند الانتهاء

احذف ما أنشأته لتتوقف عن دفع تكلفته. استخدم
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` الإصدار 1.25 أو الأحدث مع `microsoft.foundry` الامتداد):

1. أوقف الوكيل المحلي (Ctrl+C) واحذف ملف `.env`
   الخاص بك. إذا شغّلت مضيف Python، فيمكنك أيضًا حذف مجلد حالته المحلي
   (`~/.agentserver/state_stores`، أو المجلد الموجود في `AGENTSERVER_STATE_ROOT`).
2. احذف صندوق الأدوات. ستتوقف نقطة نهايته عن العمل بعد ذلك:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   إذا كان صندوق الأدوات مُعرّفًا في `azure.yaml`, `azd deploy --all`
   فسيعيد إنشاءه؛ أزِله من `azure.yaml` أيضًا.
3. احذف أي اتصالات أنشأتها لهذا الدرس فقط:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. إذا `azd` أنشأت مشروع Foundry لهذا الدرس، فشغّل `azd down` من
   ذلك المجلد. يؤدي ذلك إلى حذف مجموعة موارد المشروع نهائيًا و
   كل ما فيها، لذا لا تشغّله على مشروع مشترك. إذا اخترت
   مشروعًا **موجودًا** ، `azd down` يترك المشروع ومجموعة موارده
   وأي وكيل مستضاف نشرته كما هي؛ احذف ما لم تعد بحاجة إليه
   بشكل منفصل (على سبيل المثال، في مدخل Foundry).
5. إذا أنشأت مجموعة موارد خصيصًا لهذا الدرس، يمكنك حذفها من
   مدخل Azure بدلًا من ذلك.

راجع [تنظيف الموارد](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## استكشاف الأخطاء وإصلاحها

| العَرَض | ما يجب التحقق منه |
| --- | --- |
| يتوقف الوكيل بسبب خطأ إعداد مفقود | انسخ `.env.example` إلى `.env` واملأ كل قيمة. |
| خطأ HTTP 401 أو 403 من صندوق الأدوات | سجّل الدخول مجددًا باستخدام `az login`، وتحقق من دورك في المشروع. راجع [مصادقة الوكيل لدى صندوق الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| يبدأ الوكيل لكن ليس لديه أدوات | تحقق من `TOOLBOX_NAME` ومن أن الإصدار الافتراضي يحتوي على أدوات. راجع [استكشاف أخطاء الاتصال وإصلاحها](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| لا تظهر مطالبة بالموافقة | الأداة غير محددة على أنها `require_approval=always` في الإصدار الذي يستخدمه وكيلك. تحقق من الإصدار أو ثبّته. |
| رُفضت إجابة الموافقة | أرسل المستدعي الإجابة في محادثة جديدة، أو كان التخزين متوقفًا. أرسلها مع `previous_response_id` ولا تعيّن `store` إلى `false`. |
| يرفض المستدعي دون السؤال | الإدخال غير تفاعلي (مُمرّر عبر أنبوب أو ضمن CI). شغّل المستدعي في محطة طرفية. |
| أي شيء آخر | راجع [استكشاف أخطاء الدرس 3.16 وإصلاحها](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) و [استكشاف الأخطاء وإصلاحها](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). لا تُضمّن الرموز المميزة مطلقًا في طلبات الدعم. |

## تحقق من فهمك

1. تم تحديد أداة على أنها `require_approval=always`. ما الذي يمنع إجراء استدعاء غير معتمد؟
   *التعليمات البرمجية لديك: يطلب المستدعي من المستخدم، ولا تتم الموافقة إلا عند تلقي موافقة صريحة.
   نقطة نهاية صندوق الأدوات لا تمنع الاستدعاء.*
2. يعمل المستدعي ضمن CI دون محطة طرفية. ما الإجراء الذي ينبغي أن يتخذه فحص الموافقة؟
   *رفض الاستدعاء.*
3. أنشأت الإصدار 3 من صندوق أدوات، لكن الوكلاء ما زالوا يستخدمون الإصدار 2. لماذا؟
   *لم يُرقَّ الإصدار 3 إلى الإصدار الافتراضي. رقِّه، أو ثبّت الوكلاء على
   نقطة نهاية المطور للإصدار 3.*
4. متى ينبغي تفعيل البحث عن الأدوات؟ *عندما يحتوي صندوق الأدوات على عدد كبير من الأدوات (Learn
   تشير إلى أكثر من 10–15).*

## الملخص والخطوة التالية

شغّلت وكيلاً مستضافًا يحصل على أدواته من صندوق أدوات Foundry، و
أضفت فحصًا للموافقة في التعليمات البرمجية الخاصة بك لأن صندوق الأدوات لا يفرض
`require_approval`. وتعرّفت أيضًا إلى كيفية تثبيت الإصدارات والبحث في صناديق الأدوات الكبيرة،
وتسجيل الدخول نيابةً عن مستخدم. تذكّر أن [تنظّف](#clean-up-when-you-finish),
ثم تعود إلى [نظرة عامة على الموضوعات المتقدمة](../README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
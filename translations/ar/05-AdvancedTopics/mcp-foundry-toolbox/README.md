# إنشاء وكيل مستضاف باستخدام Foundry Toolbox

**اختياري – يتطلب السحابة.** هذا الدرس خارج المسار المجاني للمبتدئين.

**المرحلة 5 · متقدم · اختياري.** **الوقت التقديري:** 60–90 دقيقة،
باستثناء إعداد الموارد السحابية. **المتطلبات السابقة:**
[ما هو Foundry Toolbox؟](../../03-GettingStarted/16-foundry-toolbox/README.md)
(الدرس 3.16) و
[دمج MCP مع وكلاء Foundry](../mcp-foundry-agent-integration/README.md)
(الدرس 5.13).

> [!WARNING]
> **يتطلب Azure (موارد مدفوعة).** تحتاج إلى اشتراك Azure، و
> [مشروع Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> به toolbox، ونموذج منشور. قد تترتب تكاليف على هذه الموارد
> طوال فترة وجودها. تخطَّ هذا الدرس إذا كنت تتابع مسار المبتدئين المجاني؛
> فلا شيء في بقية الدورة يعتمد عليه. عند الانتهاء، اتبع
> [تنظيف الموارد عند الانتهاء](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**تنبيه بشأن نقطة النهاية المستضافة:** ينطبق هذا الهدف على التعليمات البرمجية والأدوات المحلية لهذه الدورة،
لا على الخدمة المستضافة من Microsoft. لا يؤكد هذا الدرس إصدار MCP الذي تستخدمه
نقطة نهاية Foundry Toolbox المستضافة، ولم تختبر الدورة
نقطة النهاية هذه مقابل `2026-07-28`. تستدعي الأمثلة هنا toolbox
من خلال مكتبات الوكلاء من Microsoft، لذا فهي لا تعرض إصدار البروتوكول.
قبل الاعتماد على أي `2026-07-28` سلوك، تحقّق من
[وثائق Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
وشغّل
[برنامج القائمة في الدرس 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
الذي يعرض الإصدار الذي يتفاوض عليه toolbox لديك. تابع التقدم في
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ما ستتعلمه

بنهاية هذا الدرس، ستتمكن من:

- تشغيل وكيل مستضاف بـ Python أو .NET يحصل على أدواته من
  toolbox.
- توضيح أن `require_approval=always` لا يوقف استدعاء الأداة بمفرده، وإضافة
  فحص موافقة من جهة المستدعي يطلب موافقة المستخدم أولاً.
- تثبيت الوكيل على إصدار واحد من toolbox، وشرح آلية الترقية.
- شرح متى ينبغي تفعيل البحث عن الأدوات في toolbox كبير.
- وصف كيفية مصادقة toolbox لدى أداة لاحقة نيابةً عن المستخدم.

## Toolkit وToolbox والجسر أشياء مختلفة

**Foundry Toolkit** هو امتداد لـ VS Code يمكنه إنشاء تعليمات برمجية أولية لـ
toolbox. **Foundry Toolbox** هو نقطة نهاية MCP مُدارة يستخدمها هذا الدرس. أما
**جسر MCP** في [الدرس 5.13](../mcp-foundry-agent-integration/README.md) فهو
نمط في الدورة تمرر فيه تعليماتك البرمجية أدوات MCP إلى وكيل. راجع
[جدول المقارنة](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ومدخلات المسرد الخاصة بـ
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) و
[جسر MCP](../../00-Introduction/glossary.md#mcp-bridge).

## كيفية تكامل المثال

يتألف كل مثال من برنامجين:

- وكيل **مستضاف** يقدم بروتوكول Responses على
  `http://localhost:8088`. ويتصل بـ toolbox لديك عبر MCP باستخدام
  رمز Microsoft Entra، ويتيح للنموذج اختيار الأدوات.
- و **مستدعٍ** صغير يرسل سؤالاً إلى الوكيل. عندما يرغب الوكيل في
  تشغيل أداة تتطلب موافقة، يعرض المستدعي اسم الأداة و
  وسائطها ويطلب موافقتك `y/N` قبل تشغيل أي شيء.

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

*وصف نصي بديل:* تطرح سؤالاً على المستدعي، فيرسله المستدعي إلى
الوكيل المستضاف. يسرد الوكيل أدوات toolbox. عندما يختار النموذج أداة
تتطلب موافقة، يعيد الوكيل طلب موافقة بدلاً من
استدعائها. يعرض المستدعي اسم الأداة ووسائطها ويطلب `y`.
موافقتك. يرسل إجابتك مرة أخرى ضمن المحادثة نفسها. يستدعي الوكيل الأداة
فقط إذا وافقت؛ وإلا فيجيب من دون الأداة.

| اللغة | الوكيل المستضاف | المستدعي | فحص الموافقة |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

تجد خطوات الإعداد والتشغيل في [ملف README لـ Python](python/README.md) و
[ملف README لـ .NET](dotnet/README.md).

## الموافقة مسؤولية تعليماتك البرمجية

في toolbox، يمكنك تمييز أداة بأنها `require_approval=always`
([تتطلب موافقة require_approval على أداة](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
هذا الإعداد عبارة عن **بيانات وصفية**. ولا تقوم نقطة نهاية MCP في toolbox **بالحظر**
`tools/call` لهذه الأداة، لذا يظل بإمكان الوكيل استدعاؤها من دون أن يُطلب من أحد
إبداء الموافقة. ولا تفرض جملة في مطالبة النظام مثل «اطلب الموافقة دائماً أولاً»
أي شيء أيضاً. يجب على التعليمات البرمجية التي تشغّل الوكيل إيقاف التنفيذ وطلب
موافقة المستخدم، ثم المتابعة بعد تلقي الموافقة فقط. راجع
[فرض الموافقة على الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

تساعد أطر عمل الوكلاء، لكنها لا تنفذ الفحص بنفسها:

- في Python، `FoundryToolbox` تقرأ `require_approval` البيانات الوصفية
  للأداة عندما لا تحدد `approval_mode`، وتحول استدعاء تلك الأداة إلى طلب موافقة.
  `mcp_approval_request`.
- في .NET، `AddFoundryToolboxes` تغلف `always` الأدوات بحيث تصدر طلب
  موافقة بدلاً من تشغيلها.

كلاهما لا يفعلان سوى **إنشاء** الطلب. وما زال هناك من يجب أن يعرضه على شخص
ويرسل الإجابة. في هذه الأمثلة، يقوم بذلك المستدعي، ويُتخذ القرار
من خلال دالة صغيرة واحدة يمكنك اختبارها:

- لا توافق إلا إذا كتبت `y` أو `yes`.
- وهي **ترفض** أي شيء آخر، بما في ذلك السطر الفارغ.
- كما أنها **ترفض** عندما لا يوجد أحد لطلب الموافقة منه (على سبيل المثال، إذا أُدخلت المدخلات عبر أنبوب أو كان
  البرنامج يعمل في CI).
- وهي **ترفض** الطلب الذي لم تتلقه، أو الطلب الذي ينقصه اسم الأداة أو
  الذي لا تكون وسائطه كائن JSON.
- وترسل الإجابة بوصفها `mcp_approval_response` مع
  `approval_request_id`المعرّف المطابق، ضمن المحادثة نفسها (`previous_response_id`).

Python (`approval.py`، مقتطف؛ كما تطبع النسخة الكاملة سبب الرفض):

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

.NET (`ApprovalGate.cs`) ويتبع القواعد نفسها في `ApprovalGate.Decide`.

> [!IMPORTANT]
> **لا توقف تخزين الاستجابات.** يحتفظ الوكيل المستضاف بكل طلب موافقة معلّق كي يتمكن من مطابقة إجابتك به. إذا أرسل المستدعي
> طلباً من دون
> `"store": false`، فلن يحفظ مضيف Python تلك الحالة، ولن يمكن مطابقة إجابتك
> `mcp_approval_response` به. لا تضبط الأمثلة مطلقاً `store`.

توصي Learn باستخدام `require_approval: never` ما لم تكن بيئة التشغيل لديك قادرة على إيقاف التنفيذ مؤقتاً،
وجمع إجابة ثم المتابعة. تستطيع هذه الأمثلة ذلك، ولذلك تحتفظ
`always`بالاستجابات. قارن هذا بمواد الموافقة الأخرى في الدورة:

- إرشادات الموافقة في [إضافة LLM إلى عميلك](../../03-GettingStarted/03-llm-client/README.md).
- موافقة ذات نوع محدد في`yes` الدرس 5.13 [الدرس 5.13](../mcp-foundry-agent-integration/README.md).
- [الموافقة مسؤولية وكيلك](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  في الدرس 3.16.
- وحدة [الأمان](../../02-Security/README.md).

## تثبيت إصدار من toolbox

ينشئ كل تغيير في toolbox إصداراً جديداً غير قابل للتغيير **إصدار**
([إدارة إصدارات toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
يصبح الإصدار الأول هو `default_version`الإصدار الافتراضي لـ toolbox. ولا تصل الإصدارات اللاحقة إلى الوكلاء إلا بعد
ترقية أحدها إلى
[الإصدار الافتراضي](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

لـ toolbox نقطتا نهاية
([الحصول على نقطة نهاية MCP لـ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| الدور | نقطة النهاية | السلوك |
| --- | --- | --- |
| المستهلك | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | تقدم دائماً الإصدار الحالي `default_version` |
| المطوّر | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | تقدم هذا الإصدار تحديداً |

اختر ما يناسبك
([اختر نقطة نهاية toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **اتباع الإصدار الافتراضي** (نقطة نهاية المستهلك). يؤدي ترقية إصدار جديد إلى تغيير
  أدوات وكيلك من دون إعادة نشر. يستخدم المثالان هذا الخيار افتراضياً.
- **تثبيت إصدار** (نقطة نهاية المطوّر). يحتفظ وكيلك بالأدوات نفسها
  إلى أن تغيّر إعداداته. استخدم هذا الخيار لاختبار إصدار قبل
  ترقيته، أو لطرح التغييرات تدريجياً على الوكلاء.

في مثال Python، ثبّت إصداراً بتعيين `TOOLBOX_ENDPOINT` إلى
نقطة نهاية المطوّر؛ فهي تتقدم على `TOOLBOX_NAME`. أما مثال .NET
فيستخدم `AddFoundryToolboxes` مع اسم toolbox، ما يوصله بنقطة نهاية المستهلك
ويتبّع الإصدار الافتراضي.

## العثور على الأدوات في toolbox كبير

عندما يحتوي toolbox على عدد كبير من الأدوات، فإن إرسال أوصافها كلها إلى النموذج
يهدر مساحة السياق ويزيد احتمال الاختيارات الخاطئة.
[يحل البحث عن الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
هذه المشكلة. أضف `{"type": "toolbox_search"}` إلى toolbox، أو اختر **البحث
عن الأدوات** في Foundry Toolkit. عندئذٍ `tools/list` يخفي أدوات toolbox و
يعيد أداتين مساعدتين بدلاً منها
([كيفية عمل البحث عن الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` يقبل لغة طبيعية `query` واستعلاماً اختيارياً `limit`
  (الافتراضي 5، والحد الأقصى 10) ويعيد تعريفات الأدوات الأكثر تطابقاً،
  مرتبة باستخدام BM25.
- `call_tool` يشغّل أداة تم اكتشافها بالاسم.

توصي Learn بالبحث عن الأدوات عندما يحتوي toolbox على أكثر من 10 إلى 15 أداة. ولتسهيل
العثور على الأدوات المهمة، عيّن `pin` أو `additional_search_text` لأداة
([ضبط اكتشاف الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

تظل الموافقة مطلوبة: يرى فحص المستدعي **اسم الأداة** الحقيقي و
وسائط الطلب في طلب الموافقة، لذا اقرأها بعناية قبل الموافقة على
`call_tool` الطلب. لا تحتاج الأمثلة إلى تغييرات في التعليمات البرمجية لاستخدام البحث عن الأدوات.

## تسجيل الدخول نيابةً عن المستخدم

يسجّل وكيلك الدخول دائماً إلى toolbox بهوية Entra الخاصة به (ببيانات اعتماد
المطوّر لديك عند التشغيل محلياً). تحتاج بعض الأدوات اللاحقة أيضاً إلى
معرفة **المستخدم الذي** يطلب الإجراء، مثلاً لقراءة بريد ذلك المستخدم أو
ملفاته فقط. أعدّ ذلك في **اتصال المشروع**, للأداة، لا في
تعليمات الوكيل البرمجية ([إعداد تفويض المستخدم في Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

اختر نوع مصادقة للاتصال
([اختيار نوع مصادقة](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| نوع المصادقة | الجهة التي تنفذ الإجراء | ملاحظات |
| --- | --- | --- |
| `UserEntraToken` | Foundry أو هوية الوكيل، نيابةً عن المستخدم | يستخدم سياق المستخدم من طلب الوكيل الوارد |
| `AgentOnBehalfOfUser` (**معاينة**) | هوية الوكيل، نيابةً عن المستخدم | يتطلب مخطط نقطة النهاية `AgentBlueprint` مخطط نقطة النهاية |
| `OAuth2` | يسجّل المستخدم الدخول إلى الأداة أثناء المحادثة | يكمل المستخدم موافقة OAuth منفصلة |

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
الطلب إلى الوكيل المستضاف. يستدعي الوكيل toolbox برمزه الخاص و
معرّف الاستدعاء الخاص بالطلب. يبحث toolbox عن اتصال الأداة، ويحصل على
رمز مفوّض لذلك المستخدم، ثم يستدعي الأداة اللاحقة. ولا تعيد الأداة إلا
البيانات التي يُسمح لذلك المستخدم برؤيتها.

ضع هذه القواعد في الحسبان:

- تمرر عمليات تكامل الوكيل المستضاف معرّف استدعاء الطلب إلى toolbox نيابةً
  عنك (في `x-agent-foundry-call-id` الترويسة). لا تضعه أبداً مباشرةً في التعليمات البرمجية ولا تعِد استخدامه
  من طلب آخر.
- [أدوات OpenAPI لا تدعم تمرير هوية OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  حتى عند استخدامها في toolbox. استخدم المصادقة المجهولة أو القائمة على مفتاح أو الهوية المُدارة
  لها.
- اختبر باستخدام مستخدمين مختلفين وتأكد من أن كل مستخدم لا يرى إلا بياناته.
  لا تسجل الرموز أو روابط الموافقة.

للاطلاع على المفاهيم، راجع
[خيارات تفويض المستخدم](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
و
[توصيل الوكيل بـ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## ميزات المعاينة

ميزات toolbox هذه في **مرحلة المعاينة**. وقد تتغير، وقد لا
تكون متاحة في جميع المناطق:

- **المهارات** (**معاينة**):
  [المهارات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **الموصلات المُدارة** (**معاينة**): خوادم MCP مُدارة تعمل بواسطة
  [مساحات أسماء الموصلات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **المهام طويلة الأمد** (**معاينة**):
  [العمليات طويلة الأمد](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  يربط Learn هذه الميزة بمواصفات MCP `2025-11-25`. لم تختبر هذه الدورة
  مقابل `2026-07-28`؛ راجع
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** المصادقة (**معاينة**): راجع
  [تسجيل الدخول نيابةً عن المستخدم](#sign-in-on-the-users-behalf).

لا تعتمد الأمثلة على أي ميزة في المعاينة.

## تشغيل الأمثلة

1. أنشئ صندوق أدوات أو أعد استخدامه، على أن يتضمن أداة واحدة على الأقل. لمعاينة فحص الموافقة
   يعمل، عيّن إحدى الأدوات `require_approval=always`. اتبع
   [الحصول على نقطة نهاية صندوق الأدوات](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   في الدرس 3.16.
2. اتبع [ملف README الخاص بـ Python](python/README.md) أو
   [ملف README الخاص بـ .NET](dotnet/README.md) للإعداد `.env`، وابدأ الوكيل وشغّل
   المتصل.
3. اطرح سؤالًا يتطلب أداة الموافقة. أجب عن `n` أولًا وتأكد من أن
   الأداة لا تعمل. ثم اسأل مرة أخرى وأجب عن `y`.
4. شغّل الاختبارات غير المتصلة. فهي تتحقق من قواعد الموافقة دون Azure.

## لغات أخرى

تتولى Microsoft صيانة تكاملات صندوق الأدوات الخاصة بـ **Python و.NET** فقط، لذلك لا يتضمن هذا
الدرس عينات لـ TypeScript أو Java أو Rust. وستحتاج لغة أخرى
إلى عميل MCP Streamable HTTP عادي، وإلى تسجيل دخول Entra خاص بها من أجل
`https://ai.azure.com/.default`، وإلى تنفيذ خاص بها لعقد
وقت تشغيل الوكيل المستضاف
([استخدام صندوق أدوات مع وكيل مستضاف](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
من المخطط توفير عينات للغات أخرى. وهي بانتظار اختبارها مقابل
مواصفات MCP `2026-07-28`؛ تابع التقدم في
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## التنظيف عند الانتهاء

احذف ما أنشأته لتتوقف عن دفع تكلفته. استخدم
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 أو إصدارًا أحدث مع `microsoft.foundry` الامتداد):

1. أوقف الوكيل المحلي (Ctrl+C) واحذف ملفك. إذا شغّلت مضيف Python، يمكنك أيضًا حذف مجلد الحالة المحلي الخاص به `.env`
   ، أو المجلد الموجود في
   (`~/.agentserver/state_stores`، أو المجلد الموجود في `AGENTSERVER_STATE_ROOT`).
2. احذف صندوق الأدوات. ستتوقف نقطة النهاية عن العمل بعد ذلك:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   إذا كان صندوق الأدوات مُعرّفًا في `azure.yaml`, `azd deploy --all`
   فسيُنشئه من جديد؛ أزِله من `azure.yaml` أيضًا.
3. احذف أي اتصالات أنشأتها لهذا الدرس فقط:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. إذا `azd` أنشأت مشروع Foundry لهذا الدرس، فشغّل `azd down` من
   ذلك المجلد. سيحذف نهائيًا مجموعة موارد المشروع وكل
   ما فيها، لذا لا تشغّله على مشروع مشترك. وإذا اخترت
   مشروعًا **موجودًا** ، `azd down` فسيُبقي المشروع ومجموعة موارده
   وأي وكيل مستضاف نشرته كما هي؛ احذف العناصر التي لم تعد بحاجة إليها
   على حدة (على سبيل المثال، من مدخل Foundry).
5. إذا أنشأت مجموعة موارد خصيصًا لهذا الدرس، فيمكنك حذفها من
   مدخل Azure بدلًا من ذلك.

راجع [تنظيف الموارد](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## استكشاف الأخطاء وإصلاحها

| العَرَض | ما ينبغي التحقق منه |
| --- | --- |
| يخرج الوكيل مع ظهور خطأ بشأن إعداد مفقود | انسخ `.env.example` إلى `.env` وأدخِل كل قيمة. |
| استجابة HTTP 401 أو 403 من صندوق الأدوات | سجّل الدخول مرة أخرى باستخدام `az login`، وتحقق من دورك في المشروع. راجع [مصادقة الوكيل لدى صندوق الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| يبدأ الوكيل لكن لا توجد لديه أدوات | تحقق من `TOOLBOX_NAME` ومن أن الإصدار الافتراضي يتضمن أدوات. راجع [استكشاف أخطاء الاتصال وإصلاحها](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| لا تظهر مطالبة بالموافقة | الأداة غير معيّنة على أنها `require_approval=always` في الإصدار الذي يستخدمه وكيلك. تحقق من الإصدار أو ثبّته. |
| رُفضت إجابة الموافقة | أرسل المتصل الإجابة في محادثة جديدة، أو كان التخزين متوقفًا. أرسلها باستخدام `previous_response_id` ولا تعيّن `store` على `false`. |
| يرفض المتصل دون أن يسأل | الإدخال غير تفاعلي (مُمرَّر عبر الأنابيب أو يعمل في CI). شغّل المتصل في طرفية. |
| أي مشكلة أخرى | راجع [استكشاف الأخطاء وإصلاحها في الدرس 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) و [استكشاف الأخطاء وإصلاحها](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). لا تُضمّن الرموز المميزة مطلقًا في طلبات الدعم. |

## تحقق من فهمك

1. تم تعيين أداة على أنها `require_approval=always`. ما الذي يمنع استدعاءً غير معتمد؟
   *الكود الخاص بك: يسأل المتصل المستخدم، ولا تتم الموافقة إلا عند الإجابة بنعم صراحةً.
   لا تمنع نقطة نهاية صندوق الأدوات الاستدعاء.*
2. يعمل المتصل لديك في CI دون طرفية. ما الإجراء الذي ينبغي أن يتخذه فحص الموافقة؟
   *رفض الاستدعاء.*
3. أنشأت الإصدار 3 من صندوق أدوات، لكن الوكلاء ما زالوا يستخدمون الإصدار 2. لماذا؟
   *لم يُرقَّ الإصدار 3 ليصبح الافتراضي. رقِّه، أو ثبّت الوكلاء على
   نقطة نهاية المطوّر للإصدار 3.*
4. متى ينبغي تفعيل البحث عن الأدوات؟ *عندما يحتوي صندوق الأدوات على أدوات كثيرة (تشير مقالة Learn
   إلى أن العدد يتجاوز 10–15).*

## الملخص والخطوة التالية

شغّلت وكيلًا مستضافًا يحصل على أدواته من صندوق أدوات Foundry، وأضفت
فحصًا للموافقة في الكود الخاص بك لأن صندوق الأدوات لا يفرض
`require_approval`ذلك. ورأيت أيضًا كيفية تثبيت الإصدارات والبحث في صناديق الأدوات الكبيرة،
وتسجيل الدخول نيابةً عن المستخدم. تذكّر أن [تنظّف الموارد](#clean-up-when-you-finish),
ثم عُد إلى [نظرة عامة على الموضوعات المتقدمة](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
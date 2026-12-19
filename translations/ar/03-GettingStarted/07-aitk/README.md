# استهلاك خادم باستخدام Microsoft Foundry Toolkit for Visual Studio Code

يستهدف هذا الدرس [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** مبتدئ؛ اختياري. **المدة التقديرية:** 45–90 دقيقة، باستثناء
الإعداد. **المتطلب السابق:** [خادمك الأول](../01-first-server/README.md).

**المسار الاختياري:** من [خادمك الأول](../01-first-server/README.md);
ثم عُد إلى [مسار التعلم](../README.md#your-learning-path).

عند إنشاء وكيل ذكاء اصطناعي، لا يقتصر الأمر على إنشاء ردود ذكية؛ بل يشمل أيضًا تمكين وكيلك من اتخاذ الإجراءات. وهنا يأتي دور بروتوكول سياق النموذج (MCP) إذ يسهّل MCP على الوكلاء الوصول إلى الأدوات والخدمات الخارجية بطريقة متسقة. تخيّل الأمر كما لو أنك توصل وكيلك بصندوق أدوات يمكنه *فعليًا* استخدامه.
هذا مجرد تشبيه، وليس منتج Microsoft Foundry Toolbox؛ راجع
[Toolkit مقابل Toolbox مقابل الجسر](#toolkit-vs-toolbox-vs-bridge).

لنفترض أنك توصل وكيلاً بخادم MCP للآلة الحاسبة. فجأة، يصبح بإمكان وكيلك إجراء العمليات الحسابية بمجرد تلقي مطالبة مثل «ما حاصل ضرب 47 في 89؟» — دون الحاجة إلى كتابة المنطق يدويًا أو إنشاء واجهات API مخصصة.

## نظرة عامة

يتناول هذا الدرس كيفية توصيل خادم MCP للآلة الحاسبة بوكيل باستخدام
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
لتمكين وكيلك من إجراء العمليات الحسابية باستخدام اللغة الطبيعية.

يعمل Microsoft Foundry Toolkit على تبسيط تطوير تطبيقات الذكاء الاصطناعي التوليدي
باستخدام النماذج المحلية والمستضافة سحابيًا.

*ملاحظة*: يدعم Toolkit حاليًا قوالب MCP لـ Python وTypeScript.

## Toolkit مقابل Toolbox مقابل الجسر

ثلاثة أسماء متشابهة تعني أشياء مختلفة
([المسرد](../../00-Introduction/glossary.md#foundry-toolkit)).

| الاسم | ماهيته | متى تستخدمه | مزيد من المعلومات |
| --- | --- | --- | --- |
| **Foundry Toolkit** | امتداد لـ VS Code، مستخدم في هذا الدرس | تطوّر الوكلاء وخوادم MCP في المحرر | [نظرة عامة على Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | نقطة نهاية MCP مُدارة في مشروع Foundry لعدة أدوات: خوادم MCP وOpenAPI وA2A والبحث على الويب وغيرها | تحتاج عدة وكلاء إلى نقطة نهاية واحدة خاضعة للحوكمة؛ يتطلب Azure (موارد مدفوعة) | [نظرة عامة على Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **جسر MCP** | نمط مستخدم في الدورة: يوفّر فيه رمز المضيف أدوات MCP لوكيل Foundry على هيئة أدوات وظائف | تريد أن يوافق رمزك على كل استدعاء وينفذه | [الدرس 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) و [استدعاء الوظائف](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

يمكن لـ Toolkit إنشاء رمز أولي لقالب toolbox. أداة Toolbox المحددة على أنها
`require_approval=always` لا تحظر `tools/call`، لذا يجب أن
[يطلب رمز وكيلك من المستخدم الإذن أولاً](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **ملاحظة حول البروتوكول:** لم يُختبر توافق Toolbox مع MCP ‏2026-07-28
> ؛ ولا تقدم هذه الدورة أي ادعاء بشأن التوافق. تابع ذلك في
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## أهداف التعلم

بنهاية هذا الدرس، ستتمكن من:

- استهلاك خادم MCP باستخدام Microsoft Foundry Toolkit.
- تكوين إعدادات وكيل لتمكينه من اكتشاف الأدوات التي يوفرها خادم MCP واستخدامها.
- استخدام أدوات MCP عبر اللغة الطبيعية.

## النهج

إليك النهج العام الذي سنتبعه:

- إنشاء وكيل وتحديد مطالبة النظام الخاصة به.
- إنشاء خادم MCP يتضمن أدوات آلة حاسبة.
- توصيل منشئ الوكلاء بخادم MCP.
- اختبار استدعاء الوكيل للأدوات باستخدام اللغة الطبيعية.

رائع، بعد أن فهمنا سير العمل، لنهيئ وكيلاً للذكاء الاصطناعي للاستفادة من الأدوات الخارجية عبر MCP وتعزيز إمكاناته!

## المتطلبات الأساسية

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 ومشروع Microsoft Foundry يتضمن نشرًا لنموذج.
  قد تترتب رسوم على طلبات النماذج.

## تمرين: استهلاك خادم

في هذا التمرين، ستنشئ وكيلاً للذكاء الاصطناعي يستخدم أدوات من
خادم MCP داخل Visual Studio Code باستخدام Microsoft Foundry Toolkit، ثم تشغّله وتحسّنه.

### -0- خطوة تمهيدية: إضافة نشر Microsoft Foundry لـ GPT-5.1

أنشئ مورد Microsoft Foundry، وانشر **GPT-5.1**, وأضف عملية النشر
إلى **My Models**. راجع
[جدول إيقاف النماذج](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
عند اختيار عملية نشر.

1. افتح **Microsoft Foundry Toolkit** من **شريط الأنشطة**.
1. في قسم **Catalog** حدّد **Models** لفتح **Model Catalog**. يؤدي تحديد **Models** إلى فتح **Model Catalog** في علامة تبويب محرر جديدة.
1. اتصل بمشروع Microsoft Foundry وحدّد عملية نشر **GPT-5.1** الخاصة بك.
1. انقر فوق **+ Add** لإضافة عملية النشر إلى قائمة **My Models** .
1. في **شريط الأنشطة**, تأكد من ظهور عملية النشر في القائمة.

### -1- إنشاء وكيل

يتيح لك **Agent (Prompt) Builder** إنشاء وكلاء مدعومين بالذكاء الاصطناعي وتخصيصهم. في هذا القسم، ستنشئ وكيلاً جديدًا وتعيّن نموذجًا لتشغيل المحادثة.

1. افتح **Microsoft Foundry Toolkit** من **شريط الأنشطة**.
1. في قسم **Tools** حدّد **Agent (Prompt) Builder**. يؤدي تحديد **Agent (Prompt) Builder** إلى فتح **Agent (Prompt) Builder** في علامة تبويب محرر جديدة.
1. انقر فوق الزر **+ New Agent** سيبدأ الامتداد معالج إعداد من خلال **لوحة الأوامر**.
1. أدخل الاسم **Calculator Agent** واضغط على **Enter**.
1. في **Agent (Prompt) Builder**, حدّد نشر Foundry **GPT-5.1** الخاص بك.

### -2- إنشاء مطالبة نظام للوكيل

بعد إنشاء هيكل الوكيل، حان الوقت لتحديد شخصيته وغرضه. في هذا القسم، ستستخدم ميزة **Generate system prompt** لوصف السلوك المقصود للوكيل — وهو هنا وكيل آلة حاسبة — وتجعل النموذج يكتب مطالبة النظام نيابة عنك.

1. في قسم **Prompts** انقر فوق الزر **Generate system prompt** يفتح هذا الزر منشئ المطالبات، الذي يستفيد من الذكاء الاصطناعي لإنشاء مطالبة نظام للوكيل.
1. في نافذة **Generate a prompt** أدخل ما يلي: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. انقر فوق الزر **Generate** سيظهر إشعار في الزاوية السفلية اليمنى يؤكد إنشاء مطالبة النظام. بعد اكتمال إنشاء المطالبة، ستظهر في حقل **System prompt** ضمن **Agent (Prompt) Builder**.
1. راجع **System prompt** وعدّله عند الضرورة.

### -3- إنشاء خادم MCP

بعد أن حددت مطالبة النظام للوكيل — التي توجه سلوكه وردوده — حان وقت تزويده بإمكانات عملية. في هذا القسم، ستنشئ خادم MCP للآلة الحاسبة بأدوات لتنفيذ عمليات الجمع والطرح والضرب والقسمة. سيتيح هذا الخادم لوكيلك إجراء عمليات حسابية فورية استجابةً للمطالبات باللغة الطبيعية.

![لقطة شاشة للقسم السفلي من واجهة Calculator Agent في Microsoft Foundry Toolkit for Visual Studio Code.](../../../../translated_images/ar/aitk-add-mcp-server.9742cfddfe808353.webp)

يتضمن Microsoft Foundry Toolkit قوالب لإنشاء خوادم MCP. سنستخدم
قالب Python لخادم MCP الخاص بالآلة الحاسبة.

أبقِ الخادم مرتبطًا بواجهة loopback لهذا التمرين المحلي. لا ترسل بيانات حساسة
في المطالبات ولا تشارك بيانات الاعتماد؛ إذ يتلقى موفر النموذج المطالبات.

*ملاحظة*: يدعم Toolkit حاليًا قوالب MCP لـ Python وTypeScript.

1. في قسم **Tools** ضمن **Agent (Prompt) Builder**, انقر فوق الزر **+ MCP Server** سيبدأ الامتداد معالج إعداد من خلال **لوحة الأوامر**.
1. حدّد **+ Add Server**.
1. حدّد **Create a New MCP Server**.
1. حدّد **python-weather** كقالب.
1. حدّد **Default folder** لحفظ قالب خادم MCP.
1. أدخل الاسم التالي للخادم: **Calculator**
1. ستُفتح نافذة جديدة في Visual Studio Code. حدّد **Yes, I trust the authors**.
1. باستخدام الوحدة الطرفية (**Terminal** > **New Terminal**)، أنشئ بيئة افتراضية: `python -m venv .venv`
1. باستخدام الوحدة الطرفية، فعّل البيئة الافتراضية:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. افتح **pyproject.toml** وتأكد من تثبيت `mcp` الاعتمادية على إصدار SDK الخاص بـ Python 2.x المستخدم في هذا الدرس: `"mcp[cli]>=2.3.0,<3"`.
1. ثبّت الاعتماديات باستخدام الوحدة الطرفية: `pip install -e .[dev]`
1. في طريقة العرض **Explorer** ضمن **شريط الأنشطة**, وسّع الدليل **src** وحدّد **server.py** لفتح الملف في المحرر.
1. استبدل الرمز في ملف **server.py** بما يلي ثم احفظه:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. افتح **src/\_\_init\_\_.py**. في mcp 2.x، يتم تمرير `host` و `port` إلى `server.run()` بدلاً من تعيينهما على `server.settings`. إذا كان القالب يتضمن `server.settings.port = port` و `server.settings.host = "127.0.0.1"`فأزل هذين السطرين وغيّر استدعاء `server.run(...)` في الفرع نفسه ليستخدم الخادم وسيلة نقل Streamable HTTP (لنقطة النهاية `/mcp`) بدلاً من وسيلة نقل SSE المهملة:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. افتح **.aitk/mcp.json**. إذا كان إدخال الخادم يستخدم `"type": "sse"` مع عنوان URL ينتهي بـ `/sse`فغيّره كي يتصل Agent Builder بنقطة نهاية Streamable HTTP (وأبقِ اسم الخادم والمنفذ اللذين أنشأهما القالب):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- تشغيل الوكيل باستخدام خادم MCP للآلة الحاسبة

بعد أن أصبح لدى وكيلك أدوات، حان وقت استخدامها! في هذا القسم، سترسل مطالبات إلى الوكيل لاختبار ما إذا كان يستخدم الأداة المناسبة من خادم MCP للآلة الحاسبة والتحقق من ذلك.

![لقطة شاشة لوكيل Calculator Agent وهو يستدعي أدوات MCP للآلة الحاسبة في Microsoft Foundry Toolkit.](../../../../translated_images/ar/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

ستشغّل خادم MCP للآلة الحاسبة على جهازك المحلي. ويستضيف **Agent
Builder** عميل MCP يتصل به.

1. اضغط على `F5` لبدء تصحيح أخطاء خادم MCP. ستُفتح **Agent (Prompt) Builder** في علامة تبويب محرر جديدة. تظهر حالة الخادم في الوحدة الطرفية.
1. في حقل **User prompt** ضمن **Agent (Prompt) Builder**, أدخل المطالبة التالية: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. انقر فوق الزر **Run** لإنشاء رد الوكيل.
1. راجع مخرجات الوكيل. نتيجة الحساب الصحيحة هي **$55**.
1. تحقق من تفاصيل استدعاء الأدوات. قد يختار النموذج أدوات مختلفة أو يجيب
   دون استخدام أي أداة. قد يتبع التنفيذ المعتمد على الأدوات الخطوات التالية:
    - يختار الوكيل أداتي **multiply** و **subtract** .
    - تُعيّن القيم المناسبة `a` و `b` لأداة **multiply** .
    - وتُعيّن القيم المناسبة `a` و `b` لأداة **subtract** .
    - يُقدَّم رد كل أداة في **Tool Response**.
    - ويُقدَّم الإخراج النهائي للنموذج في **Model Response**.
1. أرسل مطالبات إضافية لمواصلة اختبار الوكيل. يمكنك تعديل المطالبة الحالية في حقل **User prompt** بالنقر داخل الحقل واستبدال المطالبة الحالية.
1. بعد الانتهاء من اختبار الوكيل، يمكنك إيقاف الخادم عبر **الوحدة الطرفية** بإدخال **CTRL/CMD+C** للإنهاء.

## استكشاف الأخطاء وإصلاحها

إذا فشل تثبيت الاعتماديات، فتحقق من إصدار Python ومخرجات
الوحدة الطرفية، ثم أعد المحاولة بعد تفعيل البيئة الافتراضية. وإذا تعذر على الوكيل
الاتصال، فتحقق من المنفذ الذي تم إنشاؤه ومخرجات الوحدة الطرفية للخادم.

## التكليف

جرّب إضافة إدخال أداة إضافية إلى ملف **server.py** الخاص بك (مثلاً: إرجاع الجذر التربيعي لعدد). أرسل مطالبات إضافية تستلزم من الوكيل الاستفادة من أداتك الجديدة (أو الأدوات الموجودة). احرص على إعادة تشغيل الخادم لتحميل الأدوات المضافة حديثًا.

## الحل

[الحل](./solution/README.md)

## أهم النقاط

فيما يلي أهم النقاط المستفادة من هذا الفصل:

- يمكن لـ Microsoft Foundry Toolkit استهلاك خوادم MCP وأدواتها.
- يمكنك إضافة أدوات جديدة إلى خوادم MCP، لتوسيع إمكانات الوكيل وتلبية المتطلبات المتغيرة.
- يتضمن Microsoft Foundry Toolkit قوالب خوادم MCP لإنشاء أدوات مخصصة.

## اختبر فهمك

بعد إضافة أداة إلى خادم قيد التشغيل، ماذا ينبغي أن تفعل؟ أعد تشغيل
الخادم، ثم تحقق من اكتشاف المضيف للأداة الجديدة واستدعائها.

## موارد إضافية

- [وثائق Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## ما التالي

عُد إلى [مسار التعلم](../README.md#your-learning-path) لمتابعة
الدروس الأساسية ومرحلة الأمان.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
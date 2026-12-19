# البدء

يستهدف هذا الدرس [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![أنشئ أول خادم MCP لك](../../../translated_images/ar/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(انقر على الصورة أعلاه لمشاهدة فيديو هذا الدرس)_

## مسار التعلّم

أكمل أولاً [المفاهيم الأساسية](../01-CoreConcepts/README.md). ثم اتبع هذه
الدروس بالترتيب. يقوم **الخادم** بإتاحة الأدوات أو البيانات؛ بينما **العميل** يتصل به
. ويُعد النموذج اللغوي الكبير (LLM) اختياريًا في أول درسين.
يعني stdio الإدخال والإخراج القياسيين: وهما التدفقان اللذان يستخدمهما المضيف لتبادل
الرسائل مع عملية خادم محلية.

1. [أنشئ أول خادم لك](01-first-server/README.md).
2. [أنشئ عميلاً](02-client/README.md).
3. [أضف نموذجًا لغويًا كبيرًا إلى عميلك](03-llm-client/README.md).
4. [استخدم خادمًا في Visual Studio Code](04-vscode/README.md).
5. [استخدم نقل stdio المحلي](05-stdio-server/README.md).
6. [استخدم HTTP القابل للبث](06-http-streaming/README.md).
7. [افحص خادمًا وصحّح أخطاءه](13-mcp-inspector/README.md).

بعد ذلك، تعرّف على [أمان MCP](../02-Security/README.md)، ثم
[المصادقة البسيطة](11-simple-auth/README.md),
[وOAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)، و
[أمان Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
عُد إلى هنا من أجل [الاختبار](08-testing/README.md) و
[النشر](09-deployment/README.md)، ثم تابع إلى
[التنفيذ العملي](../04-PracticalImplementation/README.md).

### مسارات اختيارية

استكشف [Microsoft Foundry Toolkit](07-aitk/README.md) أو
[مضيفات MCP الأخرى](12-mcp-hosts/README.md) بعد أن تتمكن من تشغيل خادم محلي.
بعد إكمال المسار الأساسي، جرّب [الاستخدام المتقدم للخادم](10-advanced/README.md),
[الطلبات عديمة الحالة والمقابض الصريحة](17-stateless-core/README.md),
[إدخال المستخدم على جولات متعددة](18-multi-round-trip/README.md) (بما في ذلك
وضع URL: اطلب في المتصفح دون كشف بيانات الاعتماد),
[الاشتراكات وأحداث التغيير](19-subscriptions/README.md),
[ترحيل نظير من إصدار نوفمبر وإثبات البروتوكول الذي تم تشغيله](20-migrate-legacy-peer/README.md)، أو
[تطبيقات MCP](15-mcp-apps/README.md). تتجاوز هذه الموضوعات مسار المبتدئين.

أُزيلت عروض Sampling التوضيحية المستقلة. راجع
[مكان انتقال الدرس 3.14](14-sampling/README.md): اسأل مستخدمًا في 3.18، أو استدعِ
نموذجًا مباشرةً في 5.6.

**اختياري – يتطلب السحابة:** [ما هي Foundry Toolbox؟](16-foundry-toolbox/README.md)
تسرد الأدوات الموجودة في مجموعة أدوات Microsoft Foundry. وهي تتطلب موارد Azure (مدفوعة)
ولا تندرج ضمن مسار المبتدئين المجاني.

بروتوكول سياق النموذج (MCP) هو بروتوكول مفتوح يوحّد طريقة توفير التطبيقات للسياق إلى النماذج اللغوية الكبيرة. فكّر في MCP كأنه منفذ USB-C لتطبيقات الذكاء الاصطناعي؛ إذ يوفر طريقة موحّدة لربط نماذج الذكاء الاصطناعي بمصادر بيانات وأدوات مختلفة.

## أهداف التعلّم

بنهاية هذا الدرس، ستتمكن من:

- إعداد بيئات تطوير لـ MCP باستخدام C#وJava وPython وTypeScript وJavaScript
- إنشاء خوادم MCP أساسية ونشرها بميزات مخصصة (مثل الموارد والمطالبات والأدوات)
- إنشاء تطبيقات مضيفة تتصل بخوادم MCP
- اختبار تطبيقات MCP وتصحيح أخطائها
- فهم تحديات الإعداد الشائعة وحلولها
- ربط تطبيقات MCP بخدمات النماذج اللغوية الكبيرة الشائعة

## إعداد بيئة MCP

قبل البدء بالعمل مع MCP، من المهم إعداد بيئة التطوير وفهم سير العمل الأساسي. سيرشدك هذا القسم عبر خطوات الإعداد الأولية لضمان بداية سلسة مع MCP.

### المتطلبات الأساسية

قبل البدء بتطوير MCP، تأكد من توفر ما يلي:

- **بيئة التطوير**: للغة التي اخترتها (C#أو Java أو Python أو TypeScript أو JavaScript)
- **بيئة تطوير متكاملة/محرر**: Visual Studio أو Visual Studio Code أو IntelliJ أو Eclipse أو PyCharm أو أي محرر تعليمات برمجية حديث
- **مديرو الحزم**: NuGet وMaven/وGradle أو pip أو npm/وyarn
- **مفاتيح API**: للأمثلة التي تستدعي خدمة ذكاء اصطناعي خارجية فقط؛ أما الخادم والعميل
  المحليان الأولان فلا يحتاجان إلى مفتاح. أبقِ المفاتيح خارج نظام التحكم بالمصدر.


### حزم SDK الرسمية

في الفصول القادمة، ستشاهد حلولاً مبنية باستخدام Python وTypeScript،
وJava و.NET. فيما يلي حزم SDK الرسمية.

يجري طرح دعم MCP في حزم SDK `2026-07-28` بشكل مستقل لكل لغة.
قبل تشغيل أي مثال، تحقق من إصدار حزمتها وملاحظات إصدار SDK
لمعرفة إصدارات البروتوكول المدعومة. راجع
[قائمة حزم SDK الرسمية](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - تتم صيانته بالتعاون مع Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - تتم صيانته بالتعاون مع Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - التطبيق الرسمي لـ TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - التطبيق الرسمي لـ Python (`MCPServer`، وكان يُسمى `FastMCP` قبل SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - التطبيق الرسمي لـ Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - تتم صيانته بالتعاون مع Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - التطبيق الرسمي لـ Rust
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - التطبيق الرسمي لـ Go

## تحقق من فهمك

1. ما الفرق بين عميل MCP وخادم MCP؟
2. أي وسيلة نقل تبدأ خادمًا محليًا كعملية فرعية؟
3. ما الذي ينبغي أن تدرسه قبل إتاحة خادم لمستخدمين آخرين؟

يتصل عميل MCP بخادم يتيح إمكانات مثل الأدوات.
يستخدم نقل stdio عملية فرعية محلية. ادرس مرحلة الأمان قبل
إتاحة خادم للآخرين.

## النقاط الرئيسية

- من السهل إعداد بيئة تطوير MCP باستخدام حزم SDK الخاصة بكل لغة
- يتضمن إنشاء خوادم MCP إنشاء الأدوات وتسجيلها بمخططات واضحة
- تتصل عملاء MCP بالخوادم والنماذج للاستفادة من الإمكانات الموسعة
- يُعد الاختبار وتصحيح الأخطاء ضروريين لضمان موثوقية تطبيقات MCP
- تتراوح خيارات النشر بين التطوير المحلي والحلول المستندة إلى السحابة

## التدريب العملي

لدينا مجموعة من الأمثلة التي تكمّل التمارين التي ستراها في جميع فصول هذا القسم. إضافةً إلى ذلك، يتضمن كل فصل تمارينه وواجباته الخاصة

- [آلة حاسبة Java](./samples/java/calculator/README.md)
- [آلة حاسبة .NET](./samples/csharp/README.md)
- [آلة حاسبة JavaScript](./samples/javascript/README.md)
- [آلة حاسبة TypeScript](./samples/typescript/README.md)
- [آلة حاسبة Python](./samples/python/README.md)

## موارد إضافية

- [أنشئ وكلاء باستخدام بروتوكول سياق النموذج على Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## ما التالي

ابدأ بالدرس الأول: [إنشاء أول خادم MCP لك](01-first-server/README.md)

بعد Inspector، اتبع مرحلتي الأمان والاختبار في
[مسار التعلّم](#your-learning-path) قبل المتابعة إلى الوحدة 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
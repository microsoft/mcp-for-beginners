# بروتوكول سياق النموذج (MCP) للمبتدئين

![MCP للمبتدئين](../../translated_images/ar/mcp-beginners.2ce2b317996369ff.webp) 

[![المساهمون على GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![المشكلات على GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![طلبات السحب على GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![نرحب بطلبات السحب](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![قائمة MCP الأبرز](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![المراقبون على GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![التفرعات على GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![النجوم على GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord الخاص بـ Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

يقدم هذا المنهج مفتوح المصدر أساسيات بروتوكول سياق النموذج (MCP) من خلال أمثلة عملية متعددة اللغات في .NET (C#)وJava وTypeScript وJavaScript وRust وPython. صُمم للمطورين ويركز على الأساليب العملية لبناء تدفقات عمل ذكاء اصطناعي معيارية وقابلة للتوسع وآمنة، بدءًا من أول خادم يستقبل الطلبات، ووصولًا إلى الاكتشاف والتفويض والاختبار والنشر والتوجيه والتوسع.

## ما ستتعلمه

- شرح مضيفي MCP وعملائه وخوادمه وإمكاناتهم.
- شرح كيفية عمل نموذج MCP عديم الحالة والقائم على الطلبات: فلا حاجة إلى إعداد جلسة، وتصف الخوادم نفسها باستخدام `server/discover`، ويحمل كل طلب بياناته الوصفية الخاصة.
- إنشاء خادم MCP واختباره وربط عميل به.
- تطبيق ممارسات الأمان على تطبيقات MCP.
- استخدام MCP في مشاريع عملية واستكشاف الأنماط المتقدمة.

## بدء سريع

ستحتاج إلى معرفة أساسية بالبرمجة، [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)، و [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)، الذي يتضمن npm.

1. استنسخ المستودع وافتحه في VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   لتنزيله دون ترجمات، استخدم تعليمات sparse-checkout الواردة في [دعم لغات متعددة](#multi-language-support).
2. ثبّت وابنِ [نموذج خادم TypeScript الأول](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. شغّل `npm run inspector` وفقًا لما هو موضح في النموذج. استخدم إصدار Inspector المصحح 2.18.0، واختر البروتوكول الحديث، واتصل، واستدعِ `add` باستخدام `1` و `2`؛ ويُفترض أن تكون النتيجة `3`. يشرح [دليل Inspector](./03-GettingStarted/13-mcp-inspector/README.md) الأداة والتنبيه الأمني للإصدار 2.17.0.

   إذا لم تكن حزمة Inspector متاحة من سجل الحزم لديك، فاتبع [تعليمات البناء من المصدر](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)، ثم شغّل هذا الأمر من مجلد النموذج، مع استبدال `<inspector-cli-path>` بمسار CLI الذي بنيته:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. تابع باستخدام [درس الخادم الأول](./03-GettingStarted/01-first-server/README.md) و [مسار التعلم](#your-learning-journey). لاستخدام لغة أخرى، اختر [نموذج حاسبة](#basic-mcp-calculator-samples)، مثل [حاسبة Python](./03-GettingStarted/samples/python/README.md).

## إصدار MCP

يستهدف هذا المنهج [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). يستخدم MCP إصدارات بروتوكول مؤرخة؛ راجع [إصدارات المواصفات](https://modelcontextprotocol.io/specification/versioning) و [ما الجديد في MCP](./01-CoreConcepts/mcp-2026-07-28.md) للتفاصيل.

الإصدار `2026-07-28` يزيل `initialize` المصافحة وجلسة `Mcp-Session-Id` البروتوكول. لا تفتح جلسة قبل استدعاء أداة: يتضمن كل طلب إصدار البروتوكول وإمكانات العميل، ويمكن للعميل استدعاء `server/discover` أولًا لمعرفة ما يدعمه الخادم. ولا يزال بإمكان التطبيقات الاحتفاظ بحالتها الخاصة؛ فـ MCP لا يشترط حمل البروتوكول لها. أما الدروس التي تُبقي عمدًا على السلوك الأقدم فتصفه بأنه قديم.

## الحالة الحالية

اعتبارًا من 4 ديسمبر 2026، تستهدف الدروس والنماذج الأولى من الجهة المطورة في الوحدات 00-12 إصدار MCP `2026-07-28`. وقد تدعم الخوادم والمضيفات والجهات المزودة الخارجية التي تشير إليها الدروس مراجعات أخرى.

- **الفحوص الآلية:** اجتاز [سير عمل التحقق من النماذج](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([التعريف](../../.github/workflows/samples-ci.yml)) 60 مهمة على `main` في المراجعة `7977ad14`؛ وتُخطيت مهمة شرطية واحدة. ويشمل Rust وJava وJavaScript وTypeScript و.NET وPython. بعض المهام مجموعات اختبارات مشتركة تغطي عدة نماذج. ويجري التحقق من التغييرات اللاحقة ضمن طلبات السحب الخاصة بها.
- **ما لا تثبته الفحوص:** تُجري الفحوص عمليات بناء واختبارات دون اتصال. ولا تشغّل كل مقتطفات التعليمات البرمجية في الدروس، ولا تختبر موفري النماذج أو الخدمات السحابية الفعلية، أو عمليات تسجيل الدخول، أو الأدوات الرسومية. راجع المتطلبات الأساسية لكل درس لمعرفة الخطوات التي تتطلب حساباتك أو مواردك الخاصة.
- **التفاصيل والسجل:** يسرد [سجل التغييرات](./changelog.md) تغييرات المنهج حسب التاريخ. ويسجل [تقرير المعالجة](./REMEDIATION_REPORT.md) نطاق التحقق والفجوات المتبقية، بينما يمثل [تقرير التدقيق](./AUDIT_REPORT.md) خط الأساس التاريخي بتاريخ 2 ديسمبر.
- **الترجمات:** لا تُحدّث يدويًا إلا الملفات الإنجليزية. وتُنشأ النسخ المترجمة آليًا وقد تتأخر عن أحدث التغييرات الإنجليزية.

## مسار التعلم

اتبع هذه المراحل بالترتيب، أو استخدم جدول المنهج لاختيار موضوع.

1. **استوعب:** ابدأ بـ [المقدمة](./00-Introduction/README.md) و [المفاهيم الأساسية](./01-CoreConcepts/README.md).
2. **أنشئ:** خادمك الأول [عميلًا](./03-GettingStarted/01-first-server/README.md), [و](./03-GettingStarted/02-client/README.md)عميل LLM [. ثم استكشف](./03-GettingStarted/03-llm-client/README.md)VS Code [و](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [وHTTP القابل للبث](./03-GettingStarted/06-http-streaming/README.md)، و [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). ويمكنك اختياريًا تجربة [مجموعة أدوات Foundry](./03-GettingStarted/07-aitk/README.md) وغيرها من [مضيفي MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **أمّن:** ادرس [الأمان](./02-Security/README.md), [والمصادقة البسيطة](./03-GettingStarted/11-simple-auth/README.md), [وOAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)، و [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **طبّق:** استكشف [الاختبار](./03-GettingStarted/08-testing/README.md), [والنشر](./03-GettingStarted/09-deployment/README.md), [والتنفيذ العملي](./04-PracticalImplementation/README.md), [وأفضل الممارسات](./08-BestPractices/README.md)، و [دراسات الحالة](./09-CaseStudy/README.md).
5. **تعمق أكثر:** اختر من بين [المواضيع المتقدمة](./05-AdvancedTopics/README.md), [ومساهمات المجتمع](./06-CommunityContributions/README.md), [ودروس التبني المبكر](./07-LessonsfromEarlyAdoption/README.md), [وورشة العمل](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [ومختبرات قواعد البيانات](./11-MCPServerHandsOnLabs/README.md)، و [الأدوات](./12-tooling/README.md). ويمكنك اختياريًا استكشاف [الاستخدام المتقدم للخوادم](./03-GettingStarted/10-advanced/README.md), [استنباط MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)، و [تطبيقات MCP](./03-GettingStarted/15-mcp-apps/README.md).

## المنهج الكامل

الأوقات تقديرات تقريبية للتخطيط وليست مددًا مقاسة، ولا تشمل الإعداد والتنزيلات وتجهيز الموارد السحابية. الفهارس مخصصة للتنقل وليست دروسًا إضافية محددة بوقت. **مبتدئ** يفترض عدم وجود خبرة سابقة بـ MCP؛ أما **المتوسط** فيفترض القدرة على إنشاء أداة محلية؛ و **المتقدم** فيفترض القدرة على تأمينها واختبارها. يوضح كل درس مرتبط متطلباته الأساسية.

| الوحدة | الموضوع | الوصف | الرابط | المستوى | الوقت التقديري |
|--------|-------|-------------|------|-------|----------------|
| 00 | مقدمة إلى MCP | نظرة عامة على بروتوكول سياق النموذج وأهميته في مسارات عمل الذكاء الاصطناعي | [اقرأ المزيد](./00-Introduction/README.md) | مبتدئ | 20–40 دقيقة |
| 0.1 | مسرد مصطلحات MCP | تعريفات مبسطة للمضيفين والعملاء والخوادم والاكتشاف والتفويض وغيرها من المصطلحات الأساسية | [مسرد المصطلحات](./00-Introduction/glossary.md) | مبتدئ | مرجع |
| 01 | شرح المفاهيم الأساسية | استكشاف معمق للمفاهيم الأساسية في MCP | [اقرأ المزيد](./01-CoreConcepts/README.md) | مبتدئ | 20–40 دقيقة |
| 1.1 | ما الجديد في MCP (2026-07-28) | البروتوكول عديم الحالة وإطار عمل Extensions وإيقاف الميزات في المواصفة الحالية | [دليل](./01-CoreConcepts/mcp-2026-07-28.md) | مبتدئ | 20–40 دقيقة |
| 02 | الأمان في MCP | التهديدات الأمنية وأفضل الممارسات؛ وقوائم التحقق المؤسسية اختيارية | [اقرأ المزيد](./02-Security/README.md) | مبتدئ | 20–40 دقيقة |
| 2.1 | التفويض باستخدام CIMD وDCR | مقارنة التسجيل المفضل باستخدام CIMD مع البديل الاحتياطي المتوقف DCR، عبر خادم MCP محمي | [نموذج](./02-Security/samples/cimd-dcr-auth/README.md) | متقدم | 60–120 دقيقة |
| 03 | البدء مع MCP | إعداد البيئة والخوادم الأساسية/والعملاء والتكامل | [اقرأ المزيد](./03-GettingStarted/README.md) | مبتدئ | تنقل |
| 3.1 | الخادم الأول | أنشئ أول خادم MCP لك | [دليل](./03-GettingStarted/01-first-server/README.md) | مبتدئ | 45–90 دقيقة |
| 3.2 | العميل الأول | طوّر عميل MCP أساسيًا | [دليل](./03-GettingStarted/02-client/README.md) | مبتدئ | 45–90 دقيقة |
| 3.3 | عميل مع LLM | دمج نماذج اللغة الكبيرة | [دليل](./03-GettingStarted/03-llm-client/README.md) | مبتدئ | 45–90 دقيقة |
| 3.4 | التكامل مع VS Code | استخدام خوادم MCP في VS Code | [دليل](./03-GettingStarted/04-vscode/README.md) | مبتدئ | 45–90 دقيقة |
| 3.5 | خادم stdio | إنشاء خوادم باستخدام نقل stdio | [دليل](./03-GettingStarted/05-stdio-server/README.md) | مبتدئ | 45–90 دقيقة |
| 3.6 | البث عبر HTTP | تنفيذ البث عبر HTTP في MCP | [دليل](./03-GettingStarted/06-http-streaming/README.md) | مبتدئ | 45–90 دقيقة |
| 3.7 | مجموعة أدوات Microsoft Foundry | استخدام مجموعة أدوات Microsoft Foundry مع MCP | [دليل](./03-GettingStarted/07-aitk/README.md) | مبتدئ | 45–90 دقيقة |
| 3.8 | الاختبار | اختبر تنفيذ خادم MCP لديك | [دليل](./03-GettingStarted/08-testing/README.md) | متوسط | 45–90 دقيقة |
| 3.9 | النشر | انشر خوادم MCP في بيئة الإنتاج | [دليل](./03-GettingStarted/09-deployment/README.md) | متوسط | 60–120 دقيقة |
| 3.10 | الاستخدام المتقدم للخوادم | استخدام خوادم متقدمة للاستفادة من الميزات المتقدمة وتحسين البنية | [دليل](./03-GettingStarted/10-advanced/README.md) | متقدم | 60–120 دقيقة |
| 3.11 | المصادقة البسيطة | فصل يوضح المصادقة من البداية والتحكم في الوصول القائم على الأدوار (RBAC) | [دليل](./03-GettingStarted/11-simple-auth/README.md) | متوسط | 60–120 دقيقة |
| 3.12 | مضيفو MCP | تهيئة Claude Desktop وCursor وCline وغيرها من مضيفي MCP | [دليل](./03-GettingStarted/12-mcp-hosts/README.md) | مبتدئ | 45–90 دقيقة |
| 3.13 | MCP Inspector | تصحيح أخطاء خوادم MCP واختبارها باستخدام أداة Inspector | [دليل](./03-GettingStarted/13-mcp-inspector/README.md) | مبتدئ | 30–45 دقيقة |
| 3.14 | اسأل مستخدمًا أو نموذجًا (نُقل) | مُبقي عليه للإشارات المرجعية القديمة: اسأل مستخدمًا في 3.18، أو اسأل نموذجًا في 5.6 أو 3.3 | [إلى أين تتجه الآن](./03-GettingStarted/14-sampling/README.md) | مرجع | 5 دقائق |
| 3.15 | تطبيقات MCP | أنشئ تطبيقات MCP | [دليل](./03-GettingStarted/15-mcp-apps/README.md) | متقدم | 60–120 دقيقة |
| 3.16 | ما هي مجموعة أدوات Foundry؟ | **اختياري – يتطلب سحابة.** اعرض الأدوات في مجموعة أدوات Microsoft Foundry باستخدام MCP Inspector وPython؛ ويتطلب موارد Azure (مدفوعة) | [دليل](./03-GettingStarted/16-foundry-toolbox/README.md) | متوسط | 30–45 دقيقة |
| 3.17 | الطلبات عديمة الحالة والمقابض الصريحة | الاكتشاف والبيانات الوصفية والسلال المرتبطة بالمتصل ونسختان متماثلتان خلف التوجيه بالتناوب؛ Python وTypeScript وC#، بالإضافة إلى منافذ Java وRust للتبادل الأساسي | [دليل](./03-GettingStarted/17-stateless-core/README.md) | متوسط | 45–60 دقيقة |
| 3.18 | إدخال المستخدم متعدد جولات التبادل | الاستيضاح والموافقة الصريحة وحالة الاستمرار المحمية وإعادة المحاولة الآمنة؛ يطرح وضع URL الأسئلة في المتصفح دون كشف بيانات الاعتماد؛ Python وTypeScript وC#، بالإضافة إلى عميل Java متكافئ لوضع URL | [دليل](./03-GettingStarted/18-multi-round-trip/README.md) | متوسط | 45–60 دقيقة |
| 3.19 | الاشتراكات وأحداث التغيير | الاستماع إلى التغييرات والإقرار بها وتصفيتها وإعادة الاستماع بعد انقطاع البث وإزالة التكرارات عند إعادة المحاولة باستخدام مفتاح عملية؛ Python | [دليل](./03-GettingStarted/19-subscriptions/README.md) | متوسط | 30–45 دقيقة |
| 3.20 | ترحيل نظير من إصدار نوفمبر | فحص النظراء القدامى والجدد، والرجوع إلى البديل فقط عند السماح بذلك وعدم الرجوع مطلقًا عند خطأ التفويض، وإثبات الإصدار الذي نُفّذ باستخدام تتبّع على مستوى البروتوكول؛ مختبر Python مع بطاقات ترحيل لـ Python وTypeScript وC#وJava وRust | [دليل](./03-GettingStarted/20-migrate-legacy-peer/README.md) | متقدم | 60–75 دقيقة |
| 04 | التنفيذ العملي | حزم SDK وتصحيح الأخطاء والاختبار وقوالب المطالبات القابلة لإعادة الاستخدام | [اقرأ المزيد](./04-PracticalImplementation/README.md) | متوسط | 60–120 دقيقة |
| 4.1 | تقسيم الصفحات | التعامل مع مجموعات النتائج الكبيرة باستخدام تقسيم الصفحات المستند إلى المؤشرات | [دليل](./04-PracticalImplementation/pagination/README.md) | متوسط | 45–90 دقيقة |
| 4.2 | التخزين المؤقت | تخزين كتالوج مؤقتًا دون مشاركة بيانات مستأجر: `ttlMs`, `cacheScope`، وذاكرات تخزين مؤقت خاصة لكل سياق تفويض، وإبطالها عند حدوث تغيير | [دليل](./04-PracticalImplementation/caching/README.md) | متوسط | 30–45 دقيقة |
| 05 | موضوعات متقدمة في MCP | الذكاء الاصطناعي متعدد الوسائط والتوسّع واستخدام المؤسسات | [اقرأ المزيد](./05-AdvancedTopics/README.md) | متقدم | التنقّل |
| 5.1 | التكامل مع Azure | تكامل MCP مع Azure | [دليل](./05-AdvancedTopics/mcp-integration/README.md) | متقدم | 60–120 دقيقة |
| 5.2 | تعدد الوسائط | العمل مع وسائط متعددة | [دليل](./05-AdvancedTopics/mcp-multi-modality/README.md) | متقدم | 60–120 دقيقة |
| 5.3 | عرض توضيحي لـ OAuth2 | تنفيذ المصادقة باستخدام OAuth2 | [دليل](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | متوسط | 60–120 دقيقة |
| 5.4 | السياق الصريح | استخدام الوسيطات ومعرّفات URI للموارد والمقابض التي يصدرها الخادم؛ تم إهمال Roots القديمة في MCP `2026-07-28` | [دليل](./05-AdvancedTopics/mcp-root-contexts/README.md) | متقدم | 60–120 دقيقة |
| 5.5 | التوجيه | استراتيجيات توجيه MCP | [دليل](./05-AdvancedTopics/mcp-routing/README.md) | متقدم | 60–120 دقيقة |
| 5.6 | استدعاء نموذج مباشرةً | إنشاء المحتوى مباشرةً باستخدام موفّر نموذج، مع حدود للتكلفة وموافقة منفصلة؛ تم إهمال Sampling القديم في MCP `2026-07-28` | [دليل](./05-AdvancedTopics/mcp-sampling/README.md) | متقدم | 60–120 دقيقة |
| 5.7 | التوسّع | توسيع نطاق تطبيقات MCP | [دليل](./05-AdvancedTopics/mcp-scaling/README.md) | متقدم | 60–120 دقيقة |
| 5.8 | الأمان | اعتبارات أمنية متقدمة | [دليل](./05-AdvancedTopics/mcp-security/README.md) | متقدم | 60–120 دقيقة |
| 5.9 | البحث على الويب | تنفيذ إمكانات البحث على الويب | [دليل](./05-AdvancedTopics/web-search-mcp/README.md) | متقدم | 60–120 دقيقة |
| 5.10 | البث في الوقت الفعلي | إنشاء وظائف البث في الوقت الفعلي | [دليل](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | متقدم | 60–120 دقيقة |
| 5.11 | البحث في الوقت الفعلي | تنفيذ البحث في الوقت الفعلي | [دليل](./05-AdvancedTopics/mcp-realtimesearch/README.md) | متقدم | 60–120 دقيقة |
| 5.12 | مصادقة Entra ID | المصادقة باستخدام Microsoft Entra ID | [دليل](./05-AdvancedTopics/mcp-security-entra/README.md) | متوسط | 60–120 دقيقة |
| 5.13 | التكامل مع Foundry | التكامل مع Microsoft Foundry | [دليل](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | متقدم | 60–120 دقيقة |
| 5.14 | هندسة السياق | تقنيات فعّالة لهندسة السياق | [دليل](./05-AdvancedTopics/mcp-contextengineering/README.md) | متقدم | 60–120 دقيقة |
| 5.15 | ناقل MCP مخصص | تنفيذات النواقل المخصصة | [دليل](./05-AdvancedTopics/mcp-transport/README.md) | متقدم | 60–120 دقيقة |
| 5.16 | ميزات البروتوكول | إشعارات التقدم والإلغاء وقوالب الموارد | [دليل](./05-AdvancedTopics/mcp-protocol-features/README.md) | متقدم | 60–120 دقيقة |
| 5.17 | الاستدلال العدائي متعدد الوكلاء | يتجادل وكيلان حول وجهتي نظر متعارضتين باستخدام أدوات MCP مشتركة، ويقيّم النتيجة وكيل حَكَم | [دليل](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | متقدم | 60–120 دقيقة |
| 5.18 | وكيل مستضاف باستخدام مجموعة أدوات Foundry | **اختياري – يتطلب السحابة.** وكيل مستضاف بـ Python أو .NET يستخدم مجموعة أدوات Foundry، مع فحص موافقة من جهة المتصل وتثبيت الإصدار والبحث عن الأدوات؛ يتطلب Azure (موارد مدفوعة) | [دليل](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | متقدم | 60–90 دقيقة |
| 5.19 | امتدادات تجريبية | **اختياري.** قارن Skills وServer Cards وEvents حسب مرحلة دورة الحياة؛ وشغّل تركيبة Events محلية في وضع الاستقصاء | [دليل](./05-AdvancedTopics/mcp-beta-extensions/README.md) | متقدم | 45–60 دقيقة |
| 5.20 | امتداد Tasks | أعِد مهمة، لا وعدًا: اشترك اختياريًا، واستقصِ الحالة، وقدّم المدخلات، وألغِ، واستأنف بعد إعادة التشغيل (امتداد تجريبي)؛ Python وC# | [دليل](./05-AdvancedTopics/mcp-tasks/README.md) | متقدم | 60–75 دقيقة |
| 5.21 | سياسة البوابة | فوّض الطلب الذي تمرّره البوابة فعليًا: تحقّق من التوجيه ومن `Mcp-Param-*` الرؤوس مقارنةً بالمتن، وفوّض استنادًا إلى الرمز المميّز، وارفع مستويات النطاقات، ومرّر سياق التتبّع W3C، وأعِد محاولة عمليات الكتابة المفقودة بأمان؛ Python وTypeScript؛ وسياسة APIM اختيارية | [دليل](./05-AdvancedTopics/mcp-gateway-policy/README.md) | متقدم | 75–90 دقيقة |
| 5.22 | مصادقة المؤسسات (اختياري) | من أصدر هذا الرمز المميّز، ولمن؟ قارن تفويض المستخدم وبيانات اعتماد العميل (من آلة إلى آلة) وتبادل Enterprise-Managed Authorization ID-JAG بحسب جهة الإصدار والجمهور، باستخدام جهات إصدار محلية فقط؛ Python وTypeScript | [دليل](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | متقدم | 60–90 دقيقة |
| 06 | المساهمات المجتمعية | كيفية المساهمة في منظومة MCP | [دليل](./06-CommunityContributions/README.md) | متوسط | 20–40 دقيقة |
| 6.1 | الاكتشاف لا يعني الثقة | تحقّق من إدراج في سجل، وثبّت تعريفات الأدوات، وافصل الاكتشاف عن الأذونات | [دليل](./06-CommunityContributions/discover-vs-trust/README.md) | متوسط | 45–60 دقيقة |
| 07 | رؤى من التبنّي المبكر | قصص تنفيذ واقعية | [دليل](./07-LessonsfromEarlyAdoption/README.md) | متوسط | 20–40 دقيقة |
| 7.1 | خوادم Microsoft MCP | استكشف أمثلة لخوادم Microsoft MCP | [دليل](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | متوسط | 20–40 دقيقة |
| 08 | أفضل الممارسات لـ MCP | الأداء والتعامل مع الأعطال والمرونة | [دليل](./08-BestPractices/README.md) | متوسط | 20–40 دقيقة |
| 8.1 | خدمات جانبية للموثوقية | استكشف أنماط الموثوقية | [دليل](./08-BestPractices/reliability-sidecars/README.md) | متوسط | 60–120 دقيقة |
| 8.2 | تصميم الأدوات | صمّم أدوات يستطيع النموذج اختيارها ويمكن للعميل الوثوق بها: نتائج منظّمة وحدود للمخططات وتعريفات مثبتة | [دليل](./08-BestPractices/tool-design/README.md) | متوسط | 60–90 دقيقة |
| 09 | دراسات حالة MCP | أمثلة على التنفيذ العملي | [دليل](./09-CaseStudy/README.md) | متوسط | 20–40 دقيقة |
| 9.1 | دراسة حالة MCP للتوثيق | استكشف سيناريو خادم توثيق | [دليل](./09-CaseStudy/docs-mcp/README.md) | متوسط | 45–90 دقيقة |
| 10 | ورشة عملية | إنشاء خادم MCP باستخدام مجموعة أدوات Microsoft Foundry | [ورشة عمل](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | متوسط | التنقّل |
| 10.1 | النماذج والوكلاء | استكشف النماذج والوكلاء | [المختبر 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | متوسط | 45–90 دقيقة |
| 10.2 | وكيل المتصفح | ربط وكيل متصفح | [المختبر 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | متوسط | 45–90 دقيقة |
| 10.3 | خادم الطقس | إنشاء خادم للطقس | [المختبر 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | متوسط | 45–90 دقيقة |
| 10.4 | سير عمل التطوير | أتمتة سير عمل Git والمحرّر | [المختبر 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | متوسط | 45–90 دقيقة |
| 11 | تكامل خادم MCP مع قاعدة البيانات | مسار تعلّم عملي شامل من 13 مختبرًا لتكامل PostgreSQL | [المختبرات](./11-MCPServerHandsOnLabs/README.md) | متقدم | التنقّل |
| 11.1 | مقدمة | نظرة عامة على MCP مع تكامل قاعدة البيانات وحالة استخدام تحليلات البيع بالتجزئة | [المختبر 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.2 | البنية الأساسية | فهم بنية خادم MCP وطبقات قاعدة البيانات وأنماط الأمان | [المختبر 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.3 | الأمان وتعدد المستأجرين | أمان مستوى الصفوف والمصادقة والوصول إلى البيانات متعددة المستأجرين | [المختبر 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.4 | إعداد البيئة | إعداد بيئة التطوير وDocker وموارد Azure | [المختبر 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.5 | تصميم قاعدة البيانات | إعداد PostgreSQL وتصميم مخطط البيع بالتجزئة والبيانات النموذجية | [المختبر 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.6 | تنفيذ خادم MCP | إنشاء خادم مع تكامل قاعدة البيانات | [المختبر 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.7 | تطوير الأدوات | إنشاء أدوات للاستعلام عن قاعدة البيانات واستكشاف المخطط | [المختبر 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.8 | البحث الدلالي | تنفيذ تضمينات المتجهات باستخدام Azure OpenAI وpgvector | [المختبر 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.9 | الاختبار وتصحيح الأخطاء | استراتيجيات الاختبار وأدوات تصحيح الأخطاء وأساليب التحقق | [المختبر 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.10 | التكامل مع VS Code | تهيئة تكامل MCP في VS Code واستخدام AI Chat | [المختبر 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.11 | استراتيجيات النشر | النشر باستخدام Docker وAzure Container Apps واعتبارات التوسّع | [المختبر 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.11a | نسختان متماثلتان فعليتان | **اختياري.** نفّذ الاستدعاء نفسه على عمليتين متماثلتين باستخدام مخزن مشترك، وأعِد تشغيل إحداهما، وأعِد المحاولة بأمان، واربط آثار التتبّع؛ يتوفر قالب Azure اختياري محدود الميزانية | [دليل](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | متقدم | 45–60 دقيقة |
| 11.12 | المراقبة | Application Insights والتسجيل ومراقبة الأداء | [المختبر 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 11.13 | أفضل الممارسات | تحسين الأداء وتعزيز الأمان ونصائح الإنتاج | [المختبر 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | متقدم | 45–90 دقيقة لكل مختبر |
| 12 | الأدوات | ربط خوادم MCP بالتطبيقات المضيفة | [دليل](./12-tooling/README.md) | متوسط | 20–40 دقيقة |
| 12.1 | تطبيق Copilot | استخدام خوادم MCP في تطبيق Copilot | [دليل](./12-tooling/01-copilot-app/README.md) | متوسط | 45–90 دقيقة |

## مشروعات نماذج التعليمات البرمجية

اختر نموذج حاسبة للبدء، ثم استكشف التطبيقات العملية.

### نماذج حاسبة أساسية لـ MCP

| اللغة | الوصف | الرابط |
|----------|-------------|------|
| C# | مثال على خادم MCP | [عرض التعليمات البرمجية](./03-GettingStarted/samples/csharp/README.md) |
| Java | حاسبة MCP | [عرض التعليمات البرمجية](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | عرض توضيحي لـ MCP | [عرض الشيفرة](./03-GettingStarted/samples/javascript/README.md) |
| Python | خادم MCP | [عرض الشيفرة](./03-GettingStarted/samples/python/README.md) |
| TypeScript | مثال على MCP | [عرض الشيفرة](./03-GettingStarted/samples/typescript/README.md) |
| Rust | مثال على MCP | [عرض الشيفرة](./03-GettingStarted/samples/rust/README.md) |

### تطبيقات متقدمة لـ MCP

| اللغة | الوصف | الرابط |
|----------|-------------|------|
| C# | مثال متقدم | [عرض الشيفرة](./04-PracticalImplementation/samples/csharp/README.md) |
| Java مع Spring | مثال على تطبيق حاوية | [عرض الشيفرة](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | مثال متقدم | [عرض الشيفرة](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | تطبيق معقد | [عرض الشيفرة](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | مثال على حاوية | [عرض الشيفرة](./04-PracticalImplementation/samples/typescript/README.md) |

## خلفية أساسية

إن MCP بروتوكول: مجموعة مشتركة من القواعد لتبادل المعلومات. أما التطبيق الذي يعمل بوصفه **مضيف MCP** فهو يدير التفاعلات مع نموذج وينشئ **عميلًا** لكل **خادم MCP** يتصل به. ويتواصل كل عميل مع خادم واحد فقط. وتتيح الخوادم إمكانات مثل الأدوات والموارد والمطالبات. النموذج نفسه ليس عميل MCP.

## المساعدة والموارد

- استخدم [دليل الدراسة](./study_guide.md) للاطلاع على مخطط مرئي ومسارات تعلم مقترحة، و [المسرد](./00-Introduction/glossary.md) للتعرّف على المصطلحات غير المألوفة، و [سجل التغييرات](./changelog.md) لمتابعة تحديثات المنهج.
- انضم إلى [Discord الخاص بـ Microsoft Foundry](https://discord.gg/nTYy5BXMWG) لمناقشة MCP، أو زر [منتدى مطوري Microsoft Foundry](https://aka.ms/foundry/forum) لإرسال ملاحظات حول المنتج والإبلاغ عن الأخطاء.
- استكشف [وثائق MCP](https://modelcontextprotocol.io/) و [مجتمع MCP](https://modelcontextprotocol.io/community/communication).

### دعم لغات متعددة

#### الترجمات التي يتولى صيانتها [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[العربية](./README.md) | [البنغالية](../bn/README.md) | [البلغارية](../bg/README.md) | [البورمية (ميانمار)](../my/README.md) | [الصينية (المبسطة)](../zh-CN/README.md) | [الصينية (التقليدية، هونغ كونغ)](../zh-HK/README.md) | [الصينية (التقليدية، ماكاو)](../zh-MO/README.md) | [الصينية (التقليدية، تايوان)](../zh-TW/README.md) | [الكرواتية](../hr/README.md) | [التشيكية](../cs/README.md) | [الدنماركية](../da/README.md) | [الهولندية](../nl/README.md) | [الإستونية](../et/README.md) | [الفنلندية](../fi/README.md) | [الفرنسية](../fr/README.md) | [الألمانية](../de/README.md) | [اليونانية](../el/README.md) | [العبرية](../he/README.md) | [الهندية](../hi/README.md) | [المجرية](../hu/README.md) | [الإندونيسية](../id/README.md) | [الإيطالية](../it/README.md) | [اليابانية](../ja/README.md) | [الكانادية](../kn/README.md) | [الخميرية](../km/README.md) | [الكورية](../ko/README.md) | [الليتوانية](../lt/README.md) | [الملايوية](../ms/README.md) | [المالايالامية](../ml/README.md) | [الماراثية](../mr/README.md) | [النيبالية](../ne/README.md) | [الإنجليزية النيجيرية العامية](../pcm/README.md) | [النرويجية](../no/README.md) | [الفارسية (الفارسية)](../fa/README.md) | [البولندية](../pl/README.md) | [البرتغالية (البرازيل)](../pt-BR/README.md) | [البرتغالية (البرتغال)](../pt-PT/README.md) | [البنجابية (الغورموخية)](../pa/README.md) | [الرومانية](../ro/README.md) | [الروسية](../ru/README.md) | [الصربية (السيريلية)](../sr/README.md) | [السلوفاكية](../sk/README.md) | [السلوفينية](../sl/README.md) | [الإسبانية](../es/README.md) | [السواحيلية](../sw/README.md) | [السويدية](../sv/README.md) | [التاغالوغية (الفلبينية)](../tl/README.md) | [التاميلية](../ta/README.md) | [التيلوغوية](../te/README.md) | [التايلاندية](../th/README.md) | [التركية](../tr/README.md) | [الأوكرانية](../uk/README.md) | [الأردية](../ur/README.md) | [الفيتنامية](../vi/README.md)

> **تفضّل استنساخ المستودع محليًا؟?**
>
> يضم هذا المستودع ترجمات بأكثر من 50 لغة، ما يزيد حجم التنزيل بشكل ملحوظ. لاستنساخه دون الترجمات، استخدم السحب المتناثر:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> وهذا يمنحك كل ما تحتاج إليه لإكمال الدورة التدريبية مع تنزيل أسرع بكثير.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 المساهمة في مجتمع التعلم

يزداد هذا المنهج قوةً بفضل مساهمات متعلمين مثلك! سواء أكنت تصلح خطأً مطبعيًا، أو تقترح شرحًا أوضح، أو تضيف مثالًا جديدًا، فإن مساهماتك تساعد المبتدئين الآخرين على النجاح.

شكرًا لـ Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) على مساهمته بعينات الشيفرة.

صُممت عملية المساهمة لتكون مرحّبة وداعمة. وتتطلب معظم المساهمات اتفاقية ترخيص المساهم (CLA)، لكن الأدوات المؤتمتة سترشدك خلال العملية بسلاسة.

## 📜 التعلم مفتوح المصدر

هذا المنهج بأكمله متاح بموجب ترخيص MIT [LICENSE](../../LICENSE)، ما يعني أنه يمكنك استخدامه وتعديله ومشاركته بحرية. وهذا يدعم مهمتنا في إتاحة المعرفة بـ MCP للمطورين في كل مكان.
## 🤝 إرشادات المساهمة

يرحب هذا المشروع بالمساهمات والاقتراحات. وتتطلب معظم المساهمات موافقتك على
اتفاقية ترخيص المساهم (CLA) التي تقرّ فيها بأن لديك الحق في منحنا، وأنك تمنحنا فعلًا،
حقوق استخدام مساهمتك. للاطلاع على التفاصيل، تفضل بزيارة <https://cla.opensource.microsoft.com>.

عند إرسال طلب سحب، سيحدد روبوت CLA تلقائيًا ما إذا كان يلزمك تقديم
اتفاقية CLA، وسيضبط طلب السحب بالشكل المناسب (مثلًا، فحص الحالة أو تعليق). ما عليك سوى اتباع التعليمات
التي يقدمها الروبوت. لن تحتاج إلى القيام بذلك إلا مرة واحدة عبر جميع المستودعات التي تستخدم اتفاقية CLA الخاصة بنا.

اعتمد هذا المشروع [مدونة قواعد السلوك مفتوحة المصدر من Microsoft](https://opensource.microsoft.com/codeofconduct/).
للمزيد من المعلومات، راجع [الأسئلة الشائعة حول مدونة قواعد السلوك](https://opensource.microsoft.com/codeofconduct/faq/) أو
تواصل مع [opencode@microsoft.com](mailto:opencode@microsoft.com) لطرح أي أسئلة أو تعليقات إضافية.

---

*هل أنت مستعد لبدء رحلتك مع MCP؟ ابدأ بـ [الوحدة 00 - مقدمة إلى MCP](./00-Introduction/README.md) واتخذ خطواتك الأولى في عالم تطوير بروتوكول سياق النموذج!*



## 🎒 دورات أخرى
يقدم فريقنا دورات أخرى! اطّلع على:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j للمبتدئين](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js للمبتدئين](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain للمبتدئين](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / الوكلاء
[![AZD للمبتدئين](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![الذكاء الاصطناعي الطرفي للمبتدئين](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP للمبتدئين](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![وكلاء الذكاء الاصطناعي للمبتدئين](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### سلسلة الذكاء الاصطناعي التوليدي
[![الذكاء الاصطناعي التوليدي للمبتدئين](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![الذكاء الاصطناعي التوليدي (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![الذكاء الاصطناعي التوليدي (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![الذكاء الاصطناعي التوليدي (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### التعلم الأساسي
[![تعلم الآلة للمبتدئين](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![علوم البيانات للمبتدئين](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![الذكاء الاصطناعي للمبتدئين](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![الأمن السيبراني للمبتدئين](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![تطوير الويب للمبتدئين](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![إنترنت الأشياء للمبتدئين](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![تطوير الواقع الممتد للمبتدئين](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### سلسلة Copilot
[![Copilot للبرمجة الثنائية بمساعدة الذكاء الاصطناعي](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot لـ C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![مغامرة Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
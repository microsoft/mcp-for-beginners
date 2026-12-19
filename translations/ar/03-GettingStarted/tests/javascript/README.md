# فحوصات البروتوكول في JavaScript وTypeScript

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## ما ستتعلمه

استخدم هذا المرجع الاختياري، ذي المستوى المتوسط، مع
[الاختبار وتصحيح الأخطاء](../../08-testing/README.md).
وهو جزء من تقدير مدة الدرس البالغة 45–90 دقيقة، دون احتساب الإعداد.
ستشغّل الاختبارات النموذجية، ثم تتحقق مما إذا كانت الخوادم تستجيب بشكل صحيح
لعميل MCP حقيقي.

## المتطلبات الأساسية

أكمل [الخادم الأول في TypeScript](../../01-first-server/solution/typescript/README.md).
للمراجعة حول الأدوات والموارد والمطالبات، راجع
[المفاهيم الأساسية](../../../01-CoreConcepts/README.md).
استخدم Node.js 26.14.0 LTS وnpm. تستخدم الأوامر أدناه Bash (أو Git Bash على
Windows) من جذر المستودع. اقرأ [الوحدة 02](../../../02-Security/README.md)
قبل العمل على نماذج المصادقة. لا تحتاج الاختبارات إلى بيانات اعتماد حقيقية.

## آلية عمل الفحوصات

لكل نموذج تبعياته الخاصة. يستورد المشغّل المشترك SDK 2.4.0
من نموذج الخادم الأول بدلًا من تثبيت نسخة أخرى. إصدار Node
adapter هو 2.1.2؛ وتثبّت النماذج التي تستخدم امتداد MCP Apps الإصدار 2.0.4.

## الخطوة 1: التثبيت والبناء

ثبّت الحزم المحددة بدقة في كل ملف قفل قبل البناء. كما أن المجلد الأصل
[MCP Apps](../../15-mcp-apps/README.md) يبني المُشغّل `my-app` أيضًا، لذا يحتاج كلاهما
إلى حزمتهما أولًا. شغّل هذه الكتلة في Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## الخطوة 2: اختبار النماذج كلٌّ على حدة

شغّل الاختبارات الخاصة بالنماذج من جذر المستودع:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## الخطوة 3: اختبار الخوادم معًا

شغّل مجموعة اختبارات البروتوكول المشتركة مرة واحدة من جذر المستودع:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

تحقق من أن ملخص الاختبارات النهائي في Node يعرض صفرًا من حالات الفشل. إذا أشار المشغّل إلى
غياب حزمة SDK أو `build/index.js`، فتحقق من النموذج الذي
يذكره الخطأ. أكمل الحلقتين في الخطوة 1 قبل إعادة تشغيل الخطوة 3.

يشغّل المشغّل تسعة خوادم تستخدم الإدخال والإخراج القياسيين (stdio),
وثلاثة أهداف HTTP، ومضيف اختبار لـ MCP Apps. تستخدم عملاؤه
`2026-07-28` المراجعة دون الرجوع إلى إصدار أقدم. وهي تستكشف
الميزات، وتسرد الأدوات وتستدعيها، وتقرأ الموارد والقوالب والمطالبات
حيثما توفرت. وتفحص اختبارات أخرى الرسائل مباشرةً: فعلى سبيل المثال،
يعيد الإصدار غير المدعوم `-32022` ويعيد المورد المفقود `-32602`.

وتحوّل مجموعة الاختبارات نفسها الشيفرة المستقلة الفعلية إلى صيغة وسيطة وتشغّلها
`02-client/client_example_typescript.ts`، كما تشغّل العميل الأساسي
المبني.

تغطي اختبارات HTTP ترويسات التوجيه، وفحوصات Host وOrigin المحليين،
وحالات فشل المصادقة، وفحوصات الرمز المميّز الواردة في
[المصادقة البسيطة](../../11-simple-auth/README.md):
النطاق والمستخدم والجهة المُصدرة والجمهور وانتهاء الصلاحية. كما تتحقق من
غياب ترويسات جلسة البروتوكول، وتتأكد من عدم وجود
تدفّق GET مستقل.
يستخدم تمرين JWT أسماء ملفات محددة صراحةً، لا حالة الاتصال.
مختبر JWT المستقل تمرين على توقيع الرموز المميّزة، وليس خادم MCP.

تحاكي اختبارات عميل النموذج المزوّد أثناء تشغيل خادم MCP حقيقي.
لا حاجة إلى بيانات اعتماد سحابية أو نشر أو خدمات مدفوعة.
يتطلب عرض المتصفح، والاتصال المباشر بالمزوّد، وعمليات التكامل الخارجية مع المحررات، ونشر
الحاويات/السحابي

## Inspector

استخدم Inspector 2.18.0 مع `--protocol-era modern`إذا أعاد السجل 404
لهذا الإصدار، فابنِ
[الإصدار الرسمي](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
بدلًا من استبداله بحزمة أقدم. اختبارات SDK ليست عمليات تشغيل لـ Inspector.

يبسّط Inspector المخرجات التي يعرضها. كما تتحقق الاختبارات المشتركة من
الحقول في رسائل البروتوكول الأصلية.

## تحقق من فهمك

هل يعني نجاح اختبار عميل النموذج أن المزوّد الفعلي لديك قد أُعدّ؟
لا. تتم محاكاة استجابة النموذج؛ بينما يظل العميل يستدعي خادم MCP
محليًا حقيقيًا.

## الملخص والخطوة التالية

تتحقق الاختبارات المركزة من النماذج كلٌّ على حدة. وتتحقق المجموعة المشتركة من
الرسائل التي يتبادلها العملاء والخوادم. عُد إلى
[الاختبار وتصحيح الأخطاء](../../08-testing/README.md) للتخطيط لاختبارك الخاص.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
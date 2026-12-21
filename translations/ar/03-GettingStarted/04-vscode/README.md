# استخدام خادم من وضع الوكيل في GitHub Copilot

يستهدف هذا الدرس [مواصفة MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** مبتدئ. **الوقت التقديري:** 45–90 دقيقة، باستثناء وقت الإعداد.
**المتطلب السابق:** [إنشاء عميل](../02-client/README.md)، وخادم MCP محلي،
وVisual Studio Code وامتداد GitHub Copilot.
يستخدم التمرين Node.js 26.14.0 LTS ونسخة مستنسخة كاملة من المستودع.

**المسار:** [السابق: عميل مع نموذج لغوي كبير](../03-llm-client/README.md) |
[التالي: نقل stdio](../05-stdio-server/README.md).

يُعد Visual Studio Code مع GitHub Copilot مضيفًا لـ MCP. ينشئ المضيف
عميل MCP لكل خادم، ما يتيح أدوات ذلك الخادم في
محررك. على سبيل المثال، يمكن لخادم GitHub MCP أن يتيح لك العمل مع GitHub عبر
المطالبات بدلًا من كتابة كل أمر في الطرفية.

## نظرة عامة

يتناول هذا الدرس كيفية ربط خادم MCP بجلسة Copilot في
Visual Studio Code.

## أهداف التعلّم

بحلول نهاية هذا الدرس، ستكون قادرًا على:

- استخدام خادم MCP عبر Visual Studio Code.
- تشغيل إمكانات مثل الأدوات عبر GitHub Copilot.
- تهيئة Visual Studio Code للعثور على خادم MCP وإدارته.

## الاستخدام

استخدم واجهة VS Code لإضافة الخادم إلى جلسة Copilot. راجع أمر
الخادم وأذوناته قبل تشغيله.

### أمثلة سابقة للواجهة

توضح لقطات الشاشة هذه واجهة سابقة. اتبع الخطوات الحالية
أدناه لجلسات Copilot.

![قائمة سابقة لأنماط الدردشة مع تحديد Agent.](../../../../translated_images/ar/chat-mode-agent.729a22473f822216.webp)
![أداة اختيار سابقة تسرد أدوات خادمي fetch وmemory.](../../../../translated_images/ar/agent-mode-select-tools.522c7ba5df0848f8.webp)
![قائمة سابقة بالخوادم تعرض خادمي fetch وmemory متوقفين.](../../../../translated_images/ar/mcp-list-servers.fce89eefe3f30032.webp)

لنتحدث أكثر عن كيفية استخدام الواجهة المرئية في الأقسام التالية.

## النهج

إليك النهج الذي نحتاج إلى اتباعه على مستوى عالٍ:

- تهيئة ملف للعثور على خادم MCP.
- بدء/الاتصال بذلك الخادم لعرض إمكاناته.
- استخدام تلك الإمكانات عبر واجهة GitHub Copilot Chat.

رائع، بعد أن فهمنا سير العمل، لنجرب استخدام خادم MCP عبر Visual Studio Code من خلال تمرين.

## تمرين: استخدام خادم

في هذا التمرين، سنهيئ Visual Studio Code للعثور على خادم MCP لديك ليكون بالإمكان استخدامه من واجهة GitHub Copilot Chat.

### -1- إنشاء الخادم

يفترض هذا المثال أنك فتحت هذا المستودع في VS Code، ويبدأ بـ
[أول خادم TypeScript](../01-first-server/solution/typescript/README.md).
أنشئ ذلك الخادم أولًا، في مجلد مشروعه الخاص:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- إضافة الخادم إلى Copilot

1. في جلسة دردشة في VS Code، اختر **Copilot** كهدف للجلسة.
1. افتح لوحة الأوامر، وشغّل **MCP: Add Server**, واختر **Command
   (stdio)**.
1. أدخل `node` متبوعًا بالمسار المطلق إلى الملف المبني
   `01-first-server/solution/typescript/build/index.js` في نسخة المستودع التي لديك.
   ضع المسار بين علامتي اقتباس إذا كان يحتوي على مسافات.
1. سمِّ الخادم `hello-mcp`، واختر **Global** > **Copilot Global**.
   راجع مطالبة الثقة بالخادم قبل قبولها.

يستخدم الإعداد الموجّه التهيئة الأصلية لـ Copilot. أما التنسيق الأقدم
`.vscode/mcp.json` `servers` فتديره المحررات وينتمي إلى
بيئة Local المهملة؛ ويمكن تمرير الإدخالات الحالية المؤهلة، لكن
ينبغي عدم استخدامها كإعداد افتراضي لإعداد Copilot جديد. راجع
[مرجع التهيئة](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
لمشاركة مساحة العمل والتوافق.

### -3- تشغيل أداة

1. اطلب من Copilot استخدام `hello-mcp` أداة الجمع لإضافة 22 و1.
1. راجع استدعاء الأداة ووافق عليه إذا طُلب منك ذلك. تحقق من تفاصيل استدعاء الأداة
   للتأكد من أنها استخدمت أداة `add` وأرجعت 23.

إذا لم يبدأ الخادم، فتحقق من المسار المطلق، وتأكد من أن `node` موجود في
PATH لديك، وافحص مخرجات الخادم عبر **MCP: List Servers**. للحصول على
مزيد من المساعدة، راجع [استكشاف مشكلات MCP وإصلاحها](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## التكليف

أضف الخادم إلى Copilot، واستدعِ `add` أداته، وافحص النتيجة.
ثم عطّل الخادم عندما لا تعود بحاجة إليه.

## الحل

[الحل](./solution/README.md)

## أهم النقاط

فيما يلي أهم النقاط المستفادة من هذا الفصل:

- يعمل Visual Studio Code مع GitHub Copilot كمضيف ينشئ عميلًا لكل
  خادم MCP يتصل به.
- واجهة GitHub Copilot Chat هي طريقة التفاعل مع الخوادم.
- تختلف التهيئة الأصلية لـ Copilot عن التنسيق الأقدم الذي تديره المحررات.
  لا تضع مفاتيح API في ملفات التهيئة المشتركة.

## تحقق من فهمك

لماذا يجب التحقق من استدعاء الأداة إلى جانب رد الدردشة؟ تعرض تفاصيل استدعاء الأداة
أداة MCP التي تم استدعاؤها وما أعادته.

## أمثلة

- [آلة حاسبة بلغة Java](../samples/java/calculator/README.md)
- [آلة حاسبة بلغة .NET](../samples/csharp/README.md)
- [آلة حاسبة بلغة JavaScript](../samples/javascript/README.md)
- [آلة حاسبة بلغة TypeScript](../samples/typescript/README.md)
- [آلة حاسبة بلغة Python](../samples/python/README.md)

## موارد إضافية

- [مستندات Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## ما التالي

- التالي: [إنشاء خادم stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
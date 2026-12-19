# خادم stdio بـ TypeScript

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

شغّل خادم MCP محليًا يتواصل عبر الإدخال والإخراج القياسيين.
يشغّل المضيف الخادم كعملية فرعية ويتبادل
طلبات واستجابات JSON-RPC منظّمة عبر هذين التدفقين.

## ما ستتعلمه

اكتشف الأدوات واستدعها باستخدام نقل stdio.

## المتطلبات المسبقة

استخدم Node.js 26.14.0 LTS وSDK المعياري 2.4.0.
يرافق هذا المثال [درس stdio](../../README.md).

## الإعداد والتشغيل

من هذا الدليل:

```sh
npm ci
npm run build
npm run inspector
```

حدّد حقبة البروتوكول الحديثة في Inspector. وللتحقق باستخدام CLI فقط:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

تتضمن قائمة الأدوات `add`, `multiply`, `get_greeting`، و `get_server_info`.
على سبيل المثال، `add` مع `a` مضبوطًا على `2` و `b` مضبوطًا على `3` يعيد
`2 + 3 = 5`.

إذا لم يعثر سجل الحزم لديك على Inspector 2.18.0، فاستخدم
[تعليمات الإنشاء من المصدر](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
كبديل يستخدم CLI فقط.

استدعِ `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`، و `get_server_info()`.
`serveStdio(createServer)` يتولى اكتشاف الأدوات وأغلفة الطلبات الحديثة
(المعلومات المصاحبة لكل طلب). يضيف SDK حقول النقل `resultType`
والتخزين المؤقت لوصف اكتمال الاستجابة وإمكانية إعادة استخدامها؛ ولا يقوم المستدعون
بتهيئة جلسة MCP. تُرسل تشخيصات بدء التشغيل إلى stderr، وليس إلى stdout.

`npm start` ينتظر إدخال JSON-RPC ولا يفتح منفذ HTTP. ويبدأ المضيف
هذه العملية بنفسه عادةً. استخدم مضيفًا يدعم `2026-07-28`
الاكتشاف، وثبّت ذلك الإصدار بدلًا من افتراض الإصدار الافتراضي لـ SDK.

## استكشاف الأخطاء وإصلاحها

إذا تعذّر على Inspector بدء الخادم، فتحقق من أن `npm ci` و `npm run build`
قد اكتمل في هذا الدليل قبل إعادة المحاولة.

## تحقق من فهمك

هل يفتح `npm start` منفذ HTTP؟ لا. ينتظر الخادم رسائل stdio.

## الملخص

يشغّل مضيف MCP الخادم كعملية فرعية ويتبادل الرسائل عبر stdio.

## ما الخطوة التالية

تابع مع [HTTP القابل للبث](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
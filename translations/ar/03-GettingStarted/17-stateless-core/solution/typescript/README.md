# نواة عديمة الحالة بلغة TypeScript

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تعرّف على التفاوض الحديث والبيانات الوصفية لكل استدعاء والمقابض الصريحة والتوزيع بالتناوب
للطلبات. اقرأ [الدرس والتحذير بشأن الهوية المقتصرة على البيئة المحلية](../../README.md)
قبل تشغيل وضع HTTP.

## المتطلبات الأساسية والإعداد

استخدم Node.js 26.14.0 وPython 3.13.17 لمشغّل الاختبارات المعتمد على المكتبة القياسية.
في هذا الدليل:

```powershell
npm ci
npm run build
```

العميل المعياري/الخادم/الحزم الأساسية مثبتة الإصدار عند 2.4.0، ومحوّل Node مثبت الإصدار عند
2.1.2، وZod عند 4.6.7، وTypeScript عند 6.0.3. الحد الأدنى لدعم SDK المعياري
هو 2.0.0؛ ويستخدم المثال الإصدار الأحدث المستهدف في المستودع.

إنّ `cross-spawn` التجاوز يثبّت إصدار الإصدار 7.1.1 من المنبع
`f408280b07671b1c24d22c7282259016da80403a`، وفقًا لعرف المستودع
لتبعية إنشاء العمليات المعدّلة في Windows. يتحقق npm من سلامة أرشيف
ملف القفل؛ ولا حاجة إلى تجاوز TLS.

## شغّل

```powershell
npm run client
```

يختبر العميل خادم STDIO حقيقيًا باستخدام التفاوض التلقائي الذي يقتصر على الإصدارات الحديثة.
توقّع ظهور الاكتشاف واسمي الأداتين ونتيجة تتضمن `guide`.

لتشغيل HTTP، اترك هذا الخادم قيد التشغيل:

```powershell
npm start -- --http
```

في طرفية أخرى:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

توقّع `guide` في النتيجة. تتحقق الاختبارات من أن النسخة المتماثلة المُعادة تختلف
عن نسخة الإنشاء. أوقف الخادم باستخدام Ctrl+C.

## تحقّق

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

توقّع اجتياز خمسة اختبارات من `test_protocol.py`، ثم اجتياز اختبار واحد من
المشترك `test_transcript.py`، وظهور أداتين. تشغّل الاختبارات خوادمها وتوقفها بنفسها. تفاصيل مصدر واجهة API وحدود الأدلة موجودة في
الدرس [الدرس](../../README.md#inspector-and-source-provenance).

## لماذا يغلّف الخادم ناقل STDIO

تنص المواصفة على أن الخادم **يجب أن** يردّ على الطلب الذي لا يدعم إصدار البروتوكول الذي
يستخدمه، وذلك بـ `UnsupportedProtocolVersionError` (`-32022`)، وأنه
يقبل كل طلب أو يرفضه على نحو مستقل
([التفاوض على إصدار البروتوكول](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
في SDK 2.4.0، `serveStdio` لا يتحقق من الإصدار إلا عند فتح الاتصال.
بعد الطلب الحديث الأول، يمرّر الطلبات اللاحقة من دون التحقق منها.

`server.ts` لذلك يمرّر ناقلًا صغيرًا من نوع `VersionCheckedStdio` إلى
`serveStdio`. ويُرجع `-32022` لأي طلب يعلن عن إصدار غير مدعوم من
، ويمرّر كل ما عداه. تفشل خطوة
`unsupported-version` في سجلّ التفاعل المشترك من دونه. أما معالج HTTP فيتحقق من كل
طلب أصلًا، لذا لا يحتاج إلى غلاف. وتتضمن
[بطاقة ترحيل TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
التفاصيل.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
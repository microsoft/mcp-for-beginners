# مختبر المصادقة المؤسسية: حل TypeScript

> يستهدف هذا الدرس [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

يشغّل هذا النقل العقد الأساسي للمختبر داخل العملية، باستخدام الجهات المُصدِرة المحلية نفسها،
والجماهير ومعرّفات العملاء نفسها المستخدمة في [حل Python](../python/README.md). وهو
لا يحتاج إلى MCP SDK، لأنه يغطي إصدار الرموز والتحقق منها بدلًا من نقل
MCP. يُنشئ كل تشغيل مفاتيح التوقيع الخاصة به، لذا لا يحتوي المستودع على أي
مفاتيح.

## المتطلبات الأساسية

- Node.js 26.14.0
- لا حاجة إلى موارد سحابية أو حسابات أو اتصال بالشبكة

## تشغيله

شغّله من هذا المجلد:

```powershell
npm ci
npm run build
npm test
```

توقّع `tests 13`, `pass 13`، و `fail 0`. لطباعة ملخص كل سيناريو الخالي من
الرموز، شغّل `npm start`.

## ما الذي تثبته الاختبارات

ينتهي كل اختبار بتدقيق، ضمن `src/audit.ts`، يتحقق من كل رمز
تم إصداره أو قبوله، ويُصدر خطأً إذا وسّع أي تدفق نطاق الوصول. كما أن التدفق الذي يجب أن
يتوقف لا يتضمن أي استجابة رمز أو نتيجة أداة.

| المعيار | الاختبار |
| --- | --- |
| ثلاثة جماهير متميزة في تبادل ID-JAG، ويرفض خادم MCP رمز ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| لا يتضمن رمز بيانات اعتماد العميل موضوع مستخدم، ولا يمكنه استدعاء أداة مفوّضة من مستخدم | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| يُرفض الرمز ذو الجمهور غير الصحيح، مع وجود حالة ضابطة ذات جمهور صحيح | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| الرجوع إلى تفويض المستخدم عند عدم الإعلان عن EMA | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| إخفاق سليم عند اشتراط EMA أو عدم توفر خيار رجوع | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| يؤدي عدم تطابق RFC 9207 `iss` إلى إيقاف العميل قبل أي طلب رمز | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| يؤدي رفض رمز التحديث إلى إعادة التفويض بالنطاقات نفسها | `handles a declined refresh token by re-authorizing with the same scopes` |
| عدم إرسال `offline_access` طلب عند عدم إدراجه في AS | `doesn't ask for offline_access when the AS doesn't list it` |
| لا تضيف عملية التحديث أي نطاقات | `never lets a refresh add scopes` |
| عناوين URL للبيانات الوصفية ذات المسارات، وفق ترتيب SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| تُفهرس بيانات الاعتماد حسب الجهة المُصدِرة | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| تفويض المستخدم باستخدام PKCE، `resource`، والارتقاء بمستوى المصادقة | `user delegation steps up to notes:write and acts for Alice` |

إذا أزلت `iss` مقارنة `checkAuthorizationResponse` في
`src/client.ts`، فسيفشل اختبارا RFC 9207.

## ما لا يتضمنه هذا النقل

يغطي مختبر Python هذه الأمور أيضًا، لكن هذا النقل لا يغطيها:

- موفّرات المصادقة في MCP Python SDK مقابل بيانات الاختبار
- تسجيل CIMD وDCR بعد انتقال الخادم، وتسجيل DCR `application_type`
- جداول انتهاكات مطالبات ID-JAG وسياسة مجموعات IdP
- اختبار يرسل ترويسات `Mcp-Method` أو `Mcp-Name` غير متطابقة. ويتحقق خادم
  الموارد منها، لكن لا يرسل أي اختبار في هذا النقل حالة عدم تطابق.
- فحوص اتساق النص المفرغ وملف README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
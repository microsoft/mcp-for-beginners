# نواة عديمة الحالة باستخدام .NET

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تعلّم الاكتشاف الفعلي والبيانات الوصفية لكل طلب والمقابض الصريحة والتخويل عبر النسخ المتماثلة. اقرأ
تحذير التخويل. اقرأ [الدرس والتحذير بشأن الهوية المتاحة محليًا فقط](../../README.md)
قبل تشغيل وضع HTTP.

## المتطلبات الأساسية والإعداد

استخدم .NET SDK 10.0.404 وPython 3.13.17 لمشغّل الاختبارات المعتمد على المكتبة القياسية.
في هذا الدليل:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` و `ModelContextProtocol.AspNetCore` مثبّتتان على
2.4.1، مع استهداف `net10.0`. الحد الأدنى لإصدار SDK المدعوم هو 2.0.0؛ وتستخدم هذه العينة
الهدف الأحدث للمستودع. يتعامل التجميع مع التحذيرات على أنها أخطاء.

## شغّل

```powershell
dotnet run --no-build -- --client
```

توقّع `Discovered 2026-07-28`، واسمي الأداتين، ونتيجةً تتضمن `guide`.
يثبّت العميل المراجعة وينفّذ اكتشافًا فعليًا دون الرجوع إلى الآلية القديمة.

في وضع HTTP، أبقِ هذا الخادم قيد التشغيل:

```powershell
dotnet run --no-build -- --http
```

في نافذة طرفية أخرى:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

توقّع نتيجة JSON تتضمن `guide`. تتحقق الاختبارات من أن الإنشاء و
المتابعة يستخدمان نسختين متماثلتين مختلفتين. أوقف الخادم باستخدام Ctrl+C.

## تحقّق

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

توقّع اجتياز خمسة اختبارات وظهور أداتين في القائمة. تشغّل الاختبارات وتوقف
خوادمها الخاصة. يرد مصدر API وحدود الأدلة في [الدرس](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
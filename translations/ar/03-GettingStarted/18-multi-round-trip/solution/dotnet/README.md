# إدخال متعدد جولات الذهاب والإياب مع .NET

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تعلّم `InputRequiredException`، والحالة المحمية محدودة الوقت، وحزمة SDK
ومعالج الاستيضاح الذي يطلب قرارًا فعليًا من المستخدم. اقرأ
[حدود الهوية وإعادة التشغيل](../../README.md#protect-continuation-state).

## المتطلبات الأساسية والإعداد

استخدم .NET SDK 10.0.404 وPython 3.13.17 لمشغّل الاختبارات المعتمد على المكتبة القياسية.
في هذا المجلد:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` و `ModelContextProtocol.AspNetCore` مثبتان على
2.4.1، مع استهداف `net10.0`. الحد الأدنى لإصدار SDK المدعوم هو 2.0.0؛ ويستخدم هذا المثال
الهدف الأحدث للمستودع. يعامل التجميع التحذيرات على أنها أخطاء.

## شغّل

```powershell
dotnet run --no-build -- --client
```

توقّع `input_required: original request has ended`. اكتب `brief` عند
ظهور المطالبة، ثم توقّع `complete: brief note about MCP`كرّر باستخدام `decline`
أو `cancel`؛ وتوقّع عدم ظهور أي ملاحظة. تعيد SDK الحالة وتحاول مجددًا فقط بعد أن
يعيد المعالج قرار المستخدم.

بالنسبة إلى HTTP، اترك هذا الخادم قيد التشغيل:

```powershell
dotnet run --no-build -- --http
```

في نافذة طرفية أخرى:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

التفاعل هو نفسه. أوقف الخادم باستخدام Ctrl+C.

## تحقّق

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

توقّع اجتياز خمسة اختبارات وظهور أداة `preview_note` تُشغّل الاختبارات خوادمها الخاصة وتوقفها.
يتحقق Inspector من الاكتشاف؛ وتختبر اختبارات عميل SDK
جولة الذهاب والإياب كاملة. اطّلع على [مصادر API والأدلة](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
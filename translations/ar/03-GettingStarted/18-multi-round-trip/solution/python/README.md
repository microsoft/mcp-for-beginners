# إدخال متعدد الجولات ذهابًا وإيابًا في Python

يستهدف هذا الدرس [مواصفات MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تعلّم كيفية إعادة `input_required`، مع حماية الحالة والحصول على قرار من المستخدم و
إعادة المحاولة مع إعادة عرض الحالة بدقة. اقرأ
[هوية الدرس وحدود إعادة التشغيل](../../README.md#protect-continuation-state).

## المتطلبات الأساسية والإعداد

استخدم Python 3.13.17. في هذا الدليل:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS/على Linux، فعّل البيئة باستخدام `source .venv/bin/activate` بدلًا من ذلك.
الإصدارات المثبّتة هي MCP SDK 2.3.0 وUvicorn 0.54.0 وhttpx2 2.17.0.
الحد الأدنى للإصدار المدعوم من SDK هو 2.0.0؛ وتستخدم هذه العيّنة الإصدار الأحدث المستهدف في المستودع.

## شغّل

```powershell
python -W error client.py
```

توقّع `input_required: original request has ended`. اكتب `brief` عند
عند المطالبة، ثم توقّع `complete: brief note about MCP`. كرّر باستخدام `decline`
أو `cancel`؛ توقّع ألا تظهر أي ملاحظة. لا يقدّم العميل الموافقة تلقائيًا أبدًا.

للاتصال عبر HTTP، أبقِ هذا الخادم قيد التشغيل:

```powershell
python -W error server.py --http
```

في نافذة طرفية أخرى وباستخدام البيئة نفسها:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

التفاعل هو نفسه. أوقف الخادم باستخدام Ctrl+C.

## شغّل مختبر وضع URL

`url_server.py` يكشف `demo_forecast`، الذي يجمع مفتاح API وهميًا على
صفحته الخاصة على واجهة loopback. `url_client.py` يعرض عنوان URL الدقيق، ويطلب الإذن قبل أن
يفتح متصفحًا، ولا يجلب عنوان URL بنفسه مطلقًا، ويعيد محاولة الاستدعاء الأصلي
لمعرفة النتيجة. اقرأ
[شرح الدرس خطوة بخطوة](../../README.md#ask-in-the-browser-without-exposing-credentials)
أولًا.

```powershell
python -W error url_client.py
```

اكتب `open`، وسجّل الدخول إلى الصفحة باسم `local-process`، وأدخل مفتاحًا مثل
`demo-key-12345`، ثم اضغط على Enter في الطرفية. توقّع
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
اكتب `decline` بدلًا من ذلك لرؤية
`error: decline: the demo service isn't connected, so no forecast was fetched`.
أضف `--no-browser` لطباعة عنوان URL بدلًا من فتح متصفح.

للاتصال عبر HTTP، أبقِ `python -W error url_server.py --http` قيد التشغيل، ثم شغّل:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

سجّل الدخول إلى الصفحة باسم `local-alice`، وهي الهوية التي يرسلها هذا العميل.

يرفض كلا العميلين أي `resultType` لا يتعرفان عليه بدلًا من اعتباره
مكتملًا؛ راجع
[تحقّق من resultType قبل اتخاذ أي إجراء](../../README.md#check-resulttype-before-you-act).

## تحقّق من

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

توقّع نجاح خمسة اختبارات للبروتوكول، `Ran 27 tests` مع `OK` لوضع URL
و `resultType` الاختبارات، وأداة `preview_note` . تشغّل الاختبارات خوادمها وتوقفها
الخاصة بها، وتنتظر حتى يستجيب كل خادم HTTP قبل بدء الاختبارات.
يتحقق Inspector من الاكتشاف؛ وتختبر اختبارات عميل SDK دورة الذهاب والإياب كاملة.
راجع [مصادر API والأدلة](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
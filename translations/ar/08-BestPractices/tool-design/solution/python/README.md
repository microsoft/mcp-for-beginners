# تصميم الأدوات في Python

> يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

أنشئ مكتبًا للطلبات تتاح أدواته ليختار النموذج من بينها، ويمكن للعميل أن
يتحقق منها قبل الوثوق بها. اقرأ [نظرة عامة على الدرس](../../README.md) أولًا.

## المتطلبات الأساسية والإعداد

استخدم Python 3.13.17. في هذا المجلد:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS/Linux، فعِّل البيئة باستخدام `source .venv/bin/activate` بدلًا من ذلك.
`requirements.txt` يثبّت MCP SDK 2.3.0، بالإضافة إلى Pydantic وإصدارات `jsonschema`
الإصدارات التي يحلّ إليها، بحيث تظل المخططات المُولّدة والبصمات التجزئية في
`tool_pins.json` ثابتة.

## شغّل

```powershell
python -W error demo.py
python pin_tools.py --check
```

يتصل العرض التوضيحي بـ `server.py` و `untrusted_server.py` داخل العملية، ويطبع
تقرير JSON. قارنه بـ [المخرجات المتوقعة](../../README.md#run-the-lab).
يطبع فحص التثبيت ذي الإصدارات المحددة `All 4 tool definitions match their pins.` ويخرج برمز
0. ويخرج برمز 1 إذا تغيّر أي تعريف للأدوات أو ترتيبها.

لتشغيل مكتب الطلبات عبر stdio، مثلًا باستخدام MCP Inspector، استخدم:

```powershell
python server.py
```

إذا غيّرت اسم أداة أو عنوانها أو وصفها أو مخططاتها أو تعليقاتها التوضيحية عن
قصد، فراجع التعريف الجديد، ثم شغّل `python pin_tools.py` لإعادة كتابة
`tool_pins.json`.

## التحقق

```powershell
python -W error -m unittest -v test_tool_design
```

توقّع اجتياز 37 اختبارًا. يتصل معظمها مباشرةً بخادم داخل العملية. أحدها
يبدأ `server.py` مرتين كعملية فرعية عبر stdio للتحقق من أن قائمة الأدوات
هي نفسها بعد إعادة التشغيل. ويحظر اختبار الشبكة عمليات البحث عبر DNS، واتصالات المقابس غير المحلية، وجلب عناوين URL أثناء التحقق من القيم
البعيدة `$ref` البعيدة.

إذا كان لديك `pytest` مثبّتًا، فسيشغّل مجموعة الاختبارات نفسها:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# نواة عديمة الحالة في Python

يستهدف هذا الدرس [مواصفة MCP لعام 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تعلّم الاستكشاف والبيانات الوصفية لكل استدعاء والمقابض الصريحة و
التفويض بين النسخ المتماثلة. اقرأ [الدرس والتحذير بشأن الهوية المقتصرة على التشغيل المحلي](../../README.md)
قبل تشغيل وضع HTTP.

## المتطلبات الأساسية والإعداد

استخدم Python 3.13.17. أنشئ في هذا الدليل بيئة افتراضية وفعّلها،
ثم ثبّت الإصدارات المحددة حرفيًا:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS/وLinux، فعّلها باستخدام `source .venv/bin/activate` بدلًا من ذلك.
الإصدارات المحددة هي MCP SDK 2.3.0 وUvicorn 0.54.0 وhttpx2 2.17.0.
الحد الأدنى لإصدار دعم SDK هو 2.0.0؛ أما الإصدار المستهدف في المستودع فهو 2.3.0.

## شغّل

```powershell
python -W error client.py
```

توقّع اكتشاف `2026-07-28`، ورفض
الإصدار غير المدعوم عمدًا (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`، و
`Documents: guide`. يُبلغ استدعاءا STDIO كلاهما عن النسخة المتماثلة `stdio`.

بالنسبة إلى HTTP، اترك هذا الخادم قيد التشغيل:

```powershell
python -W error server.py --http
```

في نافذة طرفية أخرى تستخدم البيئة نفسها:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

توقّع ظهور نسختين متماثلتين مختلفتين عند الإنشاء والمتابعة، بالإضافة إلى `Documents: guide`.
أوقف الخادم باستخدام Ctrl+C.

تمرّر البوابة أجزاء الاستجابة فورًا، بما في ذلك إقرارات الاشتراك
للاشتراك. وحده `subscriptions/listen` لا توجد له مهلة انتظار للقراءة؛ أما الاستدعاءات العادية
فتحتفظ بمهلة انتظار مدتها خمس ثوانٍ للاستجابة من الخادم المنبع. وتغلق البوابة الاستجابة الواردة من الخادم
عند انتهاء تدفق البيانات إلى الجهة المستهلكة. راجع [الدرس 3.19](../../../19-subscriptions/README.md)
لأحداث التغيير وإعادة الاستماع؛ لا يتغير فهرس هذه الحزمة.
يوفّر إصدار الخادم المحدد صراحةً بيانات الهوية الموصى بها للاستجابة
ولا تحل هذه الهوية أبدًا محل بيانات اعتماد الدرس.

## تحقّق

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

توقّع نجاح خمسة اختبارات وظهور أداتين في القائمة. تشغّل الاختبارات خوادمها
الخاصة ثم توقفها. ستجد مصدر واجهة API وحدود الأدلة في [الدرس](../../README.md#inspector-and-source-provenance).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
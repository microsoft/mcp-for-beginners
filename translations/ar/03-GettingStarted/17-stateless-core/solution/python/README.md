# نواة عديمة الحالة في Python

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تعلّم الاكتشاف والبيانات الوصفية لكل استدعاء والمقابض الصريحة والتفويض عبر النسخ المتماثلة
والتفويض. اقرأ [الدرس وتحذير الهوية المحلي فقط](../../README.md)
قبل تشغيل وضع HTTP.

## المتطلبات الأساسية والإعداد

استخدم Python 3.13.17. في هذا المجلد، أنشئ بيئة افتراضية وفعّلها،
ثم ثبّت الإصدارات المثبتة المحددة بدقة:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS/على Linux، فعّل باستخدام `source .venv/bin/activate` بدلًا من ذلك.
الإصدارات المثبتة هي MCP SDK 2.3.0 وUvicorn 0.54.0 وhttpx2 2.17.0.
الحد الأدنى لإصدار SDK المدعوم هو 2.0.0؛ والإصدار المستهدف للمستودع هو 2.3.0.

## شغّل

```powershell
python -W error client.py
```

توقّع اكتشاف `2026-07-28`، ورفض
الإصدار (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`، و
`Documents: guide`تُظهر مكالمتا STDIO كلتاهما النسخة المتماثلة `stdio`.

بالنسبة إلى HTTP، اترك هذا الخادم قيد التشغيل:

```powershell
python -W error server.py --http
```

في نافذة طرفية أخرى وباستخدام البيئة نفسها:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

توقّع ظهور نسخ متماثلة مختلفة عند الإنشاء والمتابعة، بالإضافة إلى `Documents: guide`.
أوقف الخادم باستخدام Ctrl+C.

تمرّر البوابة أجزاء الاستجابة فورًا، بما في ذلك إقرارات الاشتراك
بالاستلام. وحده `subscriptions/listen` لا يملك مهلة لانتظار القراءة؛ أما الاستدعاءات العادية
فتحتفظ بمهلة خمس ثوانٍ للاتصال بالجهة العليا. ويغلق استجابة الجهة العليا
عند انتهاء تدفق الجهة المستهلكة. راجع [الدرس 3.19](../../../19-subscriptions/README.md)
للاطلاع على أحداث التغيير وإعادة الاستماع؛ لا يتغير فهرس هذه المجموعة.
يوفّر إصدار الخادم الصريح بيانات هوية الاستجابة الموصى بها
الوصفية. ولا تحل هذه الهوية محل بيانات اعتماد الدرس.

## تحقّق

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

توقّع اجتياز خمسة اختبارات وظهور أداتين في القائمة. تشغّل الاختبارات خوادمها
الخاصة وتوقفها. يرد مصدر واجهة API وحدود الأدلة في [الدرس](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
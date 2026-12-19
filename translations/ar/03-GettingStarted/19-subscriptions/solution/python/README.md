# الاشتراكات في Python

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استمع إلى تغييرات اللوحة، وأعِد الجلب عند كل حدث، واستعد بعد أن
يغلق الخادم التدفق. اقرأ [نظرة عامة على الدرس](../../README.md) أولًا.

## المتطلبات الأساسية والإعداد

استخدم Python 3.13.17. في هذا الدليل:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS/Linux، فعِّل باستخدام `source .venv/bin/activate` بدلًا من ذلك.
القيد الوحيد هو MCP SDK 2.3.0.

## شغّل

```powershell
python -W error client.py
```

يبدأ العميل `server.py` عبر stdio، ويستعرض دورة حياة اشتراك واحدة
ويطبع تقريرًا بتنسيق JSON. قارنه بـ
[الناتج المتوقع](../../README.md#run-the-lab).

## تحقّق

```powershell
python -W error -m unittest -v test_subscriptions
```

توقّع اجتياز الاختبارات الأربعة عشر. يتصل معظمها مباشرةً بخادم داخل العملية.
أما اختبار فقدان النقل، فيشغّل موزّع JSON-RPC الخاص بـ SDK عبر تدفقات ذاكرة
ويغلق مخرجات الخادم من دون نتيجة إكمال، ويفتح
اتصالًا جديدًا. ويتحقق من `SubscriptionLost`، وإعادة الاستماع، ولقطة جديدة
بعد تغيير فائت، ومن عدم إعادة تشغيل الأحداث، وتسليم الأحداث الجديدة.
توجّه اختبارات إعادة المحاولة الخادم عبر `recording_relay` من
`wire_recorder.py`، وتسقط الرد الأول `add_task` ، ثم تعيد المحاولة بوجود ومن دون
وجود `operation_key`.
كعملية فرعية باستخدام `--record`، ثم تتحقق من التتبّع المسجّل.

## تسجيل تتبّع على مستوى البروتوكول

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

لتسجيل أي خادم stdio، بأي لغة كانت، ضع أداة التسجيل أمام
الأمر: `python wire_recorder.py --out trace.jsonl -- <server command>`.
راجع [ميّز تدفق الاستماع عن تدفق الاستدعاء](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
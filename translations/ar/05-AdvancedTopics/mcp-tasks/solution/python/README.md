# المهام في Python

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

فعّل `io.modelcontextprotocol/tasks` الامتداد، واحفظ مقبض مهمة،
أعد التشغيل، واستطلع المقبض نفسه حتى تظهر النتيجة. اقرأ
[نظرة عامة على الدرس](../../README.md) أولاً.

## المتطلبات الأساسية والإعداد

استخدم Python 3.13.17. في هذا الدليل:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS/Linux، فعّل باستخدام `source .venv/bin/activate` بدلاً من ذلك.
الإصدار المثبّت الوحيد هو MCP SDK 2.3.0. يأتي SQLite مع Python.

## الملفات

| الملف | وظيفته |
| --- | --- |
| `server.py` | خادم التقارير. `TasksExtension` يقدّم عقد Tasks عبر الأسلاك ويخزّن المهام في SQLite. |
| `client.py` | نماذج Tasks، `TaskClient`, `TasksClientExtension`، وعرض توضيحي عبر stdio يعيد التشغيل في منتصف المهمة. |
| `wire_trace.py` | يشغّل الخادم عبر Streamable HTTP في الذاكرة مع عميلين توضيحيين ويسجّل الاتصال عبر الأسلاك. |
| `fixtures/wire-trace-2026-07-28.json` | تتبّع الاتصال المحفوظ في المستودع. |
| `test_tasks.py` | 21 اختبارًا، اختبار واحد لكل سلوك في [الدرس](../../README.md#verify-the-behavior). |

## التشغيل

```powershell
python -W error client.py
```

يبدأ العميل `server.py` ثلاث مرات عبر stdio. وتشارك كل عملية خادم
ملف SQLite واحدًا، لذا يمكن للعملية الثالثة استئناف مهمة أنشأتها العملية الثانية
. يطبع العميل تقرير JSON. قارنه بـ
[المخرجات المتوقعة](../../README.md#run-the-lab).

يحذف العميل دليل حالته (`.task-state`) عند الخروج. للاحتفاظ بـ
`tasks.db` و `handle.json` حتى تتمكن من فحصهما، شغّل
`python -W error client.py --keep-state`.

## فحص تتبّع الاتصال

```powershell
python -W error wire_trace.py --check
```

توقّع سطرًا يبدأ بـ `Checked 8 exchanges` وينتهي بـ
`every request sent 2026-07-28.` ويتحقق الفحص أيضًا من أن كل
`tasks/*` طلب أرسل معرّف مهمته في ترويسة `Mcp-Name` .

يسجّل fixture اسم العميل وإصداره الخاصين بـ SDK. بعد ترقية
SDK، أعد إنشاءه باستخدام `python -W error wire_trace.py` وراجع
الفرق قبل إرساله في commit.

## التحقّق

```powershell
python -W error -m unittest -v test_tasks
```

توقّع اجتياز 21 اختبارًا. يُشغّل معظمها على خادم Streamable HTTP في الذاكرة
باستخدام ساعة زائفة، لذا لا ينتظر شيء ولا يستمع أي شيء على منفذ. أما
اختبار إعادة التشغيل فيغلق خادمًا وعميلًا، ثم يفتح خادمًا وعميلًا جديدين
على ملف SQLite نفسه. ويشغّل اختبار العميل الموثّق `client.py` بصفته
عملية فرعية.

يمكنك أيضًا تشغيل الاختبارات نفسها باستخدام pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

توقّع `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
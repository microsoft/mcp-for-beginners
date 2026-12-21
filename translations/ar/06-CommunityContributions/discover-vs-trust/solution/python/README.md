# الاكتشاف لا يعني الثقة في Python

> يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تحقّق من قائمة السجل المحلية، وثبّت تعريفات الأدوات التي وافق عليها شخص،
واحتفظ بمخرجات الأدوات كبيانات مقتبسة. اقرأ [نظرة عامة على المختبر](../../README.md)
أولًا.

## المتطلبات المسبقة والإعداد

استخدم Python 3.13.17. في هذا الدليل:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS/Linux، فعّل البيئة باستخدام `source .venv/bin/activate` بدلًا من ذلك. التبعية الوحيدة هي
تثبيت MCP SDK 2.3.0. يستخدم فحص المخطط `jsonschema`، التي يثبتها SDK
مسبقًا.

## شغّل

```powershell
python -W error client.py
```

يتحقق العميل من القوائم الثلاث في `fixtures`، ويبدأ `server.py` على
stdio ثلاث مرات، ويطبع تقرير JSON. قارنه بـ
[المخرجات المتوقعة](../../README.md#run-the-lab).

الاختيارية هي Beta وغير مطلوبة. يبدأ كل تشغيل الـ fixture على منفذ
`127.0.0.1` متاح، ثم يوقفه:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## الملفات

| الملف | الغرض |
| --- | --- |
| `trust_gate.py` | التحقق من القائمة، ومطابقة الحزمة، وقائمة السماح المرتبطة بالأصل، وتجزئة التعريفات، وبوابة الأدوات، والمخرجات المقتبسة |
| `server.py` | الـ `MCPServer` fixture. شغّله باستخدام `--variant trusted` أو `--variant changed` عبر stdio. للاختيارية، `loopback_http` يقدّمه على `127.0.0.1` مع AI Catalog وServer Card. |
| `client.py` | شرح التشغيلات الثلاثة |
| `server_card.py` | استرجاع بطاقة الاختيارية Beta والتحقق منها ومقارنتها بـ `server/discover` |
| `server_card_elective.py` | يشغّل الاختيارية لنسخة واحدة من البطاقة |
| `skill_gate.py` | بوابة المضيف للاختيارية Skills: فحوصات manifest، وموافقات مرتبطة بالأصل، وقراءات موثّقة عند الطلب، و `allowed-tools` يمنح |
| `fixtures/skills.json` | ثلاث `skills/list` لقطات مسجّلة: موثوقة، وملف مضاف، ووصف متغيّر |
| `test_discover_vs_trust.py` | الاختبارات الـ 37 دون اتصال |
| `fixtures/` | قائمة صالحة، وأخرى غير صالحة، وأخرى ذات namespace خاطئ، وبيانات الحزمة المحلية الوصفية مع `mcp-name` علامتها |
| `schema/` | مخططا السجل المثبتان ومخطط Server Card، وتراخيصهما، و [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) مع عناوين URL وعمليات الإيداع وهاشات SHA-256 |

## التحقّق

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

توقّع اجتياز 37 اختبارًا. يمكنك أيضًا تشغيلها باستخدام
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

لا تستخدم الاختبارات أي اتصال بالشبكة يتجاوز `127.0.0.1` ولا بيانات اعتماد، كما أن الـ fixture
لا يكتب أبدًا في أي مكان. يتصل معظمها بخادم داخل العملية. تبدأ اختبارات الاختيارية
خادم HTTP التجريبي على منفذ loopback متاح، وتشغّل اختبارات السكريبت الموثّق
و `client.py` و `server_card_elective.py` كعمليتي subprocess مع
اعتبار التحذيرات أخطاءً.

| فئة الاختبار | ما الذي تثبته |
| --- | --- |
| `ListingTests` | تجتاز القائمة الصالحة التحقق. وتخفق القائمة غير الصالحة في اجتياز المخطط المثبّت، كما تخفق القائمة ذات namespace الخاطئ بسبب namespace والملكية. وتُرفض الـ namespaces المشابهة، وعدم تطابق الحزم، وعلامات npm أو OCI الخاطئة، ونطاقات الإصدارات، وتغيّر بايتات المخطط. |
| `DiscoveryIsNotPermissionTests` | لا يمكن استدعاء أداة مكتشفة حتى تُضاف إلى قائمة السماح. `readOnlyHint` لا يمنح الموافقة. فالموافقة تتبع الأصل المهيأ، لا `serverInfo`. |
| `ToolPoisoningTests` | يجتاز التعريف الذي لم يتغير التحقق. ويُحظر الوصف المتغيّر أو الأداة الجديدة أو التغيير في التعليقات التوضيحية حتى يوافق شخص عليها. وتظل المخرجات المتغيّرة والنصوص المحقونة بيانات مقتبسة مرتبطة بأصلها. |
| `ServerCardElectiveTests` | الاختيارية Beta: تتطابق البطاقة الدقيقة مع `server/discover` ولا تمنح شيئًا، بينما تخسر البطاقة المنحرفة أمام `server/discover`، وتخفق البطاقة غير الصالحة في اجتياز المخطط، ويُرفض HTTP العادي خارج loopback، ويجب أن يتضمن إدخال الكتالوج واحدًا بالضبط من `url` أو `data`. |
| `DocumentedScriptsTests` | يعمل كلا السكريبتين باستخدام `-W error`، ولا يكتبان شيئًا إلى stderr، ويطبعان النتائج الرئيسية. |

عُد إلى [نظرة عامة على المختبر](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
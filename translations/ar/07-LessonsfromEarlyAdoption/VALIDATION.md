# أدلة التحقق للوحدة 07

**تم التحقق:** 2026-12-03. **النطاق:** المصدر الإنجليزي وPython المحلي الجديد
العينة ضمن `07-LessonsfromEarlyAdoption` فقط. لا يشهد هذا السجل بصحة
الوحدات الأخرى أو النسخ المترجمة أو الخوادم الخارجية أو عمليات النشر الإنتاجية.

## النتيجة

يعمل خادم Python البديل والعميل باستخدام
`mcp==2.3.0` الحزمة. **نجحت اختبارات التكامل التسعة** بعد استعادة
الاعتماديات المباشرة المثبتة إلى بيئة جديدة. وهي تختبر عمليات فعلية
عبر stdio والطلبات الحديثة الخام، لا حزمة SDK وهمية.

السيناريوهات التجارية الثلاثة توضيحية. لم تكن نتائج العملاء التي سبق
تأكيدها وضمانات الامتثال مدعومة بأدلة في
المقالات، وقد أُزيلت. تظل النتائج الحقيقية للعملاء **غير مؤكدة**.

## أدلة النتائج والاستبدالات

روابط المصادر الأصلية أدناه مثبتة عند خط الأساس الذي خضع للمراجعة،
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`وليس إلى فرع متغير.

| النتيجة | الأدلة الأصلية | الحل والأدلة |
| --- | --- | --- |
| 07-01: جهات تبنٍّ ونتائج رقمية بلا مصادر | [ادعاء دعم النتائج](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) خفض التكاليف بنسبة 30% وتحسين الاتساق بنسبة 45%؛ [وادعاء النتيجة المالية](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) تسريع عمليات النشر بنسبة 40%. لم تُرفق بهذه الأرقام دراسة أو نسبة إلى عميل أو مجموعة بيانات أو منهجية قياس. | **غير مؤكدة**, وليست نتائج مقاسة. [README.md](README.md) يحدد الآن السيناريوهات المختلقة، ويحافظ على الدروس المتعلقة بالمجال، ويوضح كيف يمكن قياس النتائج. لم تُذكر أرقام أداء بديلة. |
| 07-02: مقطع Python ليس مثالًا قابلًا للتشغيل باستخدام حزمة SDK الرسمية | [تستخدم عمليات الاستيراد والمعالجات الأصلية](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) و `modelcontextprotocol.create_server`, `ServerConfig`ومعالجات تطبيق غير معرّفة. في بيئة حزمة SDK الرسمية النظيفة، `find_spec("modelcontextprotocol")` تم استيراد `None`; `mcp.server.mcpserver.MCPServer` بنجاح. | استُبدل بـ [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) و [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)استنادًا إلى [مثال التسجيل الرسمي](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)إضافةً إلى اختبارات stdio فعلية. |
| 07-03: مقطع الرعاية الصحية وضمان الامتثال بلا أساس قابل للتشغيل | [مقطع C# الأصلي](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) يستخدم `MCPHostClient`, `EncryptionLevel.Medical`و `HIPAACompliantAuthProvider` من دون حزمة/أو تنفيذ للمشروع، ثم يدّعي الامتثال الكامل لمعيار HIPAA. | استُبدل بأداة مرجعية اصطناعية للرعاية الصحية جرى تشغيلها. تظل الفائدة السريرية والامتثال **غير مؤكدين**; إذ لم يُجرَ أي تقييم سريري أو قانوني. ولا يُدّعى أن المقطع المحذوف قد جرى تجميعه. |
| 07-04: مقطع التمويل يفتقر إلى تنفيذ قابل للتشغيل | [مقطع Java الأصلي](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) يشير إلى `org.mcp`, `SOCCompliantAccessControl`وموفّرات خاصة بالتطبيق من دون مصدر أو بيان بناء. | استُبدل بحساب عشري محدود النطاق عبر MCP. وتغطي الاختبارات نتيجة معروفة، واحتمالات صفر/واحتمالات كاملة والاسترداد، والحد الأقصى للتعرض، وتقريب نصف السنت، والمدخلات غير الصالحة. يظل تجميع مقطع Java القديم **غير مؤكد**; إذ لم يوجد مشروع Java كامل في هذه الوحدة. |
| 07-05: أمثلة Playwright وAzure المعاد بناؤها ليست تطبيقات ناشر قابلة للتنفيذ | [يستخدم كود المتصفح الأصلي](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) من `createServer` من قسم `modelcontextprotocol`; [Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) قسم Azure الاستضافة المُدارة و `mcp.microsoft.com/v1` موردًا مخصصًا من دون تنفيذ. | استُبدل بروابط مصادر الناشر وحدود تجارب محددة. يحدد [مصدر Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) الحزمة الفعلية. ويميز [مصدر Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) بين أدوات الخدمة والاستضافة البعيدة. لم يُشغَّل أي من التنفيذين الخارجيين. |
| 07-06: تتضمن تعليمات الإعداد حزمًا غير متطابقة وإرشادات قديمة للمضيف | [يوجّه دليل المورّد الأصلي](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) إعدادات VS Code إلى `settings.json`؛ وتُضمّن الأسطر 278 و319 و338 أسماء قديمة لحزم MarkItDown وPlaywright وDev Box. | [يربط الدليل المنقح](microsoft-mcp-servers.md) بإرشادات المضيف الحالية وأدلة الناشر المثبتة. والهويات الصحيحة الموثقة هي Python `markitdown-mcp`وnpm `@playwright/mcp`والمعرّف في الدليل `@microsoft/devbox-mcp`. يظل التثبيت **غير مؤكد**; وقد أُزيلت أوامر التثبيت بنقرة واحدة غير المثبتة بدلًا من استبدالها بصمت. |
| 07-07: أمر Foundry القديم ليس إرشادات للخدمة الحالية | [يثبّت إعداد Foundry الأصلي](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) التنفيذ التجريبي القائم على Git. | ويشير [إشعار الناشر](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) صراحةً إلى أن تلك المعلومات قديمة، ويوجه القراء إلى معاينة بعيدة. ويحافظ الدليل الآن على هذا التمييز. يظل توفر المعاينة ودعم البروتوكول **غير مؤكد**. |
| 07-08: تبالغ أوصاف الخوادم الخارجية في ادعاءات التوافق والنتائج | [تؤكد النظرة العامة الأصلية](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) وجود أثر واقعي من دون قياسات؛ [وتزعم حكاية المتصفح](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) أن اختبارًا مولدًا نجح من المحاولة الأولى من دون أثر قابل للتنفيذ. | لكل تكامل خارجي الآن حدود تنفيذ **غير مؤكدة** للبروتوكول/فأوصاف المصادر ليست نتائج اكتشاف أو شهادات أمنية أو أدلة إنتاجية مقاسة. وقد أُزيلت نسبة الإسناد غير المتاحة إلى مدونة SQL والحكايات غير المدعومة. |

هذه نتائج تتعلق بالتوثيق وقابلية إعادة إنتاج العينات. لا ينشر هذا السجل
معلومات خاصة عن الثغرات الأمنية ولا يدّعي إجراء تقييم أمني
شامل.

## المصادر والتحقق من الإصدارات

أعاد [عنوان URL لأحدث مواصفة](https://modelcontextprotocol.io/specification/latest)
التوجيه إلى `2026-07-28.md` أثناء هذه المراجعة. ويحدد
[سجل التغييرات ذي الإصدار](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
الطلبات عديمة الحالة والاكتشاف وبيانات تعريف النتائج وحقول التخزين المؤقت وتغييرات
رموز الأخطاء التي تستخدمها الاختبارات.

حُلّت علامة SDK الرسمية لـPython `v2.3.0` من خلال واجهة Git المرجعية لدى GitHub
إلى الالتزام `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
وأبلغت الحزمة المثبتة عن الإصدار `2.3.0`. روابط مصادر التسجيل والمطالبات والاكتشاف والتبني
موجودة في [README للعينة](samples/python/README.md).
أما بيانات المجال والصيغة فهي شيفرة تعليمية أصلية.

جرت مراجعة أوصاف القدرات الخارجية بالاستناد إلى مصادر الناشرين التالية:

| مستودع الناشر | المراجعة التي خضعت للفحص | المصدر |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [الدليل](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) و [README الخاص بـAzure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README الخاص بـMCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [إشعار الإيقاف](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

تُنسب أوصاف Dev Box وSQL وMicrosoft 365 Agents Toolkit إلى
دليل Microsoft، لا إلى فحص تطبيقاتها.
ولا يُدّعى تشغيل أي من عمليات التكامل الخارجية العشر.

## إعادة إجراء الفحوص المحلية

من جذر المستودع في PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

في التشغيل المسجل، وُضعت البيئة الافتراضية في مساحة تخزين عناصر الجلسة
بدلًا من إيداعها في المستودع. واستخدمت الأوامر المسار المطلق لمفسر Python في
تلك البيئة؛ أما إصدار المسار النسبي أعلاه فهو
سير العمل المكافئ للمساهمين.

| الفحص | النتيجة المرصودة |
| --- | --- |
| بيئة التشغيل | Windows x64، وCPython `3.13.17` |
| استعادة اعتماديات جديدة | رمز الخروج 0؛ `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | رمز الخروج 0؛ `No broken requirements found.` |
| تجميع Python | رمز الخروج 0 |
| Pytest | رمز الخروج 0؛ `9 passed` |
| العميل الموثق | رمز الخروج 0؛ الحقول المرصودة أدناه |
| فحص Markdown | رمز الخروج 0؛ CLI `0.24.2`، والمحرك `0.42.2` |

حقول العميل المرصودة (مقتطف، وليس المخرجات الكاملة):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

تثبت [اختبارات التكامل](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) ما يلي:

- اكتشاف فعلي من الخادم مع تعطيل التخزين المؤقت، تتبعه فحوص للقدرات ذات الأنواع المحددة،
  والأدوات والموارد والمطالبات.
- موضوعا الدعم وعلامات المراجعة البشرية، وبيانات الرعاية الصحية الاصطناعية الثابتة،
  و `"12.00"` نتيجة الخسارة المتوقعة.
- خمس حالات مالية حدّية، بما فيها حدود الخسارة الصفرية/والكاملة، والحد الأقصى
  للتعرض، وسلوك التقريب إلى الأعلى عند نصف السنت.
- أخطاء صريحة لمورد غير معروف،/ولمعاملات بيانات العينة المفقودة، وأربعة عشر إدخالًا ماليًا غير صالح،
  تشمل القيم غير المنتهية والسالبة والخارجة عن النطاق،
  والدقة الزائدة والنوع الخاطئ والترميز العلمي والسطر الجديد اللاحق.
- JSON-RPC لمورد مفقود `-32602`.
- العميل الموثق بالكامل كعملية منفصلة.
- اكتشاف القوائم الخام عبر stdio **من دون تهيئة**, حقول النتيجة المطلوبة
  وحقول التخزين المؤقت، وبيانات تعريف الخادم، وإصدار غير مدعوم `-32022`.

الطلبات الخام مستقلة عن تسلسل العميل عالي المستوى.
وهذا ليس اختبارًا شاملًا للتوافق مع البروتوكول.

## فحص مستقل باستخدام Inspector CLI

في 2026-12-03، أبلغ Inspector CLI الرسمي عن الإصدار `2.17.0` و
سرد أدوات الخادم الجديد واستدعاها بنجاح في **الوضع** الحديث.
جرى التحقق من نسخة المصدر للقراءة فقط عند
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
وأبلغ Node.js عن `v26.14.0`. وهذه أدلة تخص **CLI المبني من المصدر**,
لا حزمة npm المنشورة أو واجهة المتصفح أو تدقيق شجرة Inspector.

انتهى كلا الاستدعاءين برمز خروج صفري. `tools/list` أعاد ثلاثة أدوات:
`lookup_support_article`, `get_training_case`و `estimate_demo_expected_loss`.
وأعاد استدعاء `estimate_demo_expected_loss` القيمة `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`و `formula_version="demo-el-v1"`.

تستخدم الأوامر أدناه بيئة Python نفسها المذكورة أعلاه. عيّن `$node` إلى
ملف Node التنفيذي، `$inspector` إلى
`clients\cli\build\index.js`لبناء المصدر، و `$artifacts` إلى
مجلد خدش خاص موجود `inspector-client.json` يحتوي على `{}`. تظل الإعدادات والحالة
في مجلد الخدش هذا، لا في إعدادات Inspector الخاصة بمستخدم آخر.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` يحافظ على المدخلات العشرية كسلاسل نصية بدلًا من الاعتماد على
المفتاح/وتحويل القيمة. يشغّل كل أمر عملية خادم stdio خاصة به.
حفظ التشغيل المسجل ملفات JSON الكاملة للنتائج، بالإضافة إلى الملفات المقابلة
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`و
`module07-inspector-loss.stderr.log` في مساحة تخزين عناصر الجلسة. وفُحصت
النتائج المحللة للتأكد من وجود ثلاثة أدوات بالضبط ونتيجة اصطناعية ناجحة
للخسارة المتوقعة مقدارها `"12.00"`.

يضيف هذا أدلة من عميل آخر للخادم المحلي وحده. ولا يتحقق من
التكاملات الخارجية أو HTTP أو مسارات عمل الواجهة أو التوافق الكامل مع البروتوكول.

## القيود والتحقق المستمر

**غير مؤكدة:** نقل HTTP وترويساته، وتفويض OAuth عن بُعد،/والنشر السحابي،
ومسارات عمل المتصفح، وتكاملات قواعد بيانات EHR،/واستدعاءات الموفّرين،
والفعالية السريرية، وصحة نماذج المخاطر، والامتثال، ومراجعات الخوادم الخارجية،
والتنفيذ على أنظمة غير Windows، وإصدارات وقت التشغيل غير CPython
`3.13.17`. لم يكن أي منها مطلوبًا أو خاضعًا للاختبار في اختبارات العينة المحلية.

الاعتماديات مثبتة بإصدارات مباشرة، وليست ملف قفل انتقاليًا كاملًا.
يتطلب توفر الحزم مستقبلًا وعمليات الاستعادة النظيفة المستقبلية أدلة جديدة.
ولا يثبت اجتياز هذه الفحوص حداثة المحتوى أو سلامته مستقبلًا.

يتكون عقد التحقق من `requirements-test.txt`وأمر pytest
أعلاه وأمر العميل الموثق. وقد قُدّم إلى
مسؤول CI الجذري المنسق؛ ولا يحرر هذا التغيير المحصور بالوحدة مسارات عمل الجذر
ولا يدّعي تشغيلها.

التغييرات الإنجليزية التي تتطلب إعادة ترجمة آلية اعتيادية:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`و
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
لم تُغيّر أي ملفات ضمن `translations/` أو `translated_images/` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
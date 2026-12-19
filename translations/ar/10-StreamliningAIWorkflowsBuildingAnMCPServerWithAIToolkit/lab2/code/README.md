# عينة وكيل المتصفح

استخدم CPython **3.13.17**, مجموعة تطوير برمجيات MCP **2.3.0**, Playwright **1.65.2**,
مجموعة تطوير برمجيات OpenAI **3.59.0**, وdebugpy اختياريًا **1.8.22**.
يستهدف هذا الدرس [مواصفات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
يلتف الخادم حول Playwright مباشرةً بدلًا من بدء تشغيل خادم خارجي غير مثبّت بإصدار محدد من
MCP.

هذا هو التطبيق العملي القابل للتشغيل المرافق لـ [المختبر 2](../README.md). يبدأ تشغيل خادم MCP
لصفحة مضمّنة وعميل يستدعي أداته الوحيدة للقراءة فقط.
ثبّت Python 3.13.17 قبل تشغيل الأوامر أدناه.

## التثبيت والتشغيل

من هذا الدليل في PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

يستخدم الإعداد الافتراضي الخالي من بيانات الاعتماد stdio. ويكتشف الخادم صراحةً،
ويطبع البروتوكول `2026-07-28`ويعيد ملخصًا للصفحة يتضمن العنوان
`MCP browser lesson` وثلاثة عناوين. ينتقل Chromium إلى
`https://lesson.invalid/`لكن Playwright ينفّذ هذا الطلب من
`lesson.html`؛ ويُجهَض كل طلب شبكة آخر.

بالنسبة إلى uv، عيّن `UV_PROJECT_ENVIRONMENT` إلى المسار المخصص القصير
`$env:TEMP\mcp10-browser-uv` قبل المزامنة. شغّل هذه الأوامر:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

راجع
[ملاحظات إعداد الوحدة والمنصات](../../README.md#install-and-test-the-complete-module).

## استخدم HTTP القابل للبث

في إحدى الطرفيتين، ارجع إلى دليل هذه العينة وعيّن `$python` إلى
المفسّر الخاص بالبيئة التي أنشأتها. بالنسبة إلى pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

بالنسبة إلى uv، عيّن بيئة المشروع إلى المسار نفسه الذي استخدمته لـ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

ابدأ تشغيل الخادم:

```powershell
& $python .\browser_server.py http
```

في طرفية ثانية، ارجع إلى دليل هذه العينة وعيّن `$python` إلى
المفسّر الخاص بالبيئة التي أنشأتها. بالنسبة إلى pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

بالنسبة إلى uv، عيّن بيئة المشروع إلى المسار نفسه الذي استخدمته لـ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

ثم ابدأ تشغيل العميل باستخدام أي من البيئتين:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` يغيّر عنوان الاستماع وقائمة السماح بـ// Origin معًا. حدّث
عنوان URL للعميل أيضًا. يرتبط الخادم بواجهة loopback فقط؛ لا تعرّض هذا
الخادم التعليمي غير المصادق عليه للعامة. أوقفه باستخدام Ctrl+C عند الانتهاء.

## استدلال اختياري باستخدام Microsoft Foundry

استخدم عملية نشر موجودة تدعم الأدوات. يجب أن يكون عنوان نقطة النهاية هو عنوان URL الأساسي لمورد HTTPS،
وليس عنوان URL لمشروع أو عنوان URL ينتهي بالفعل بـ `/openai/v1/`.
عيّن بيانات الاعتماد في الطرفية أو في مدير أسرار معتمد، ولا تضعها أبدًا في الشيفرة المصدرية
للتحكم بالإصدارات. على سبيل المثال:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

يتيح هذا الاستدلال المدفوع. يستدعي العميل واجهة
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
باستخدام اسم عملية النشر، والاستدعاءات غير المتزامنة، ومن دون إعادة محاولات تلقائية للاستدلال،
وحلقة أدوات محدودة. ولا يستخدم MCP Sampling أو نقطة نهاية GitHub Models المتقادمة.
أبلغ عن أخطاء المزوّد بدلًا من تعويض بيانات الاعتماد المفقودة
أو عمليات النشر غير المتاحة بنموذج ثابت في الشيفرة.

## الفحص وتصحيح الأخطاء والاختبار

استخدم [تعليمات Inspector المشتركة](../../inspector/README.md) مع
`browser_server.py stdio` أو نقطة نهاية HTTP. استدعِ `inspect_lesson_page`
مع `{}`يؤدي غياب Chromium إلى ظهور خطأ من الأداة: شغّل أمر تثبيت المتصفح
بدلًا من افتراض أن متصفح النظام متوافق.

لوضع نقاط توقّف Python، حدّد هذه البيئة الافتراضية في VS Code و
شغّل النص البرمجي عبر Python Debugger، أو نفّذ:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

أرفق مصحح الأخطاء بالمنفذ 5678، ثم وصّل العميل بشكل منفصل.
لا يتضمن ذلك ملف تعريف تصحيح أخطاء مهيأ مسبقًا لـ Toolkit.

لإجراء جميع الاختبارات، أنشئ [بيئة التحقق في جذر الوحدة](../../README.md#install-and-test-the-complete-module),
ثم شغّل من دليل الوحدة:

```powershell
& $python -m pytest -q tests
```

يغطي هذا التنفيذ الفعلي للمتصفح، وstdio الحديث،/واكتشاف HTTP وبيانات
البيانات الوصفية، ورسائل أدوات المزوّد المكتوبة الأنواع، واستدعاءات المزوّد غير الصالحة. يتطلب الاستدلال المباشر عبر
Foundry والمضيفون المرئيون تحققًا تفاعليًا منفصلًا.

## استكشاف الأخطاء وإصلاحها

- إذا أفادت أداة المتصفح بأن Chromium غير موجود، فشغّل
  `& $python -m playwright install chromium` في البيئة نفسها.
- إذا تعذّر اتصال HTTP، فابدأ تشغيل الخادم أولًا، وتحقق من عنوان URL والمنفذ،
  وأوقف أي خادم آخر يستخدم ذلك المنفذ.
- إذا `server/discover` انتهت مهلته، فتحقق من إصدار Python المحدد وبيئة
  البيئة وابحث عن أخطاء الخادم. يعني انتهاء المهلة أن الاكتشاف لم
  يكتمل؛ فلا تعتبره تشغيلًا ناجحًا ولا تستخدم بروتوكولًا أقدم بصمت.
  إذا ظل stdio غير متاح، فجرّب خطوات HTTP القابل للبث
  [المحلية](#use-streamable-http) بدلًا من ذلك.
- إذا `--model` أفاد بغياب متغيرات البيئة، فعيّن القيم الثلاث
  `AZURE_OPENAI_...` الموضحة أعلاه. تحقق من إمكانية الوصول إلى عملية النشر ومن
  تفاصيل أخطاء المزوّد بدلًا من وضع بيانات الاعتماد في الملفات المصدرية.

ارجع إلى [المختبر 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
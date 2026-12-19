# فحص خوادم ورشة العمل

يستهدف هذا الدرس [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

يُعدّ MCP Inspector عميلًا اختياريًا لعرض إمكانات الخادم واستدعائها
استخدمه مع [المختبرات 2–4](../README.md#learning-path) بعد
تثبيت بيئة Python الخاصة بالوحدة. تحتاج إلى Inspector **2.18.0**,
Node.js **26.14.0 LTS**, وGit وإمكانية الوصول إلى مستودع المصدر وnpm.
أبقِ Inspector منفصلًا عن تبعيات وقت التشغيل لخوادم Python.
يستخدم هذا الإجراء المصدر الرسمي عند المراجعة الثابتة
`20660ba5501e9a2637f46301782fdb4c595cad7e`، الموسوم `2.18.0`.

يتجنب هذا البناء من المصدر الاعتماد على توفر حزمة Inspector المطابقة في السجل. إذا فشلت مراجعة التبعيات أو عملية التثبيت، فحلّ
المشكلة قبل المتابعة بدلًا من استبدال Inspector بإصدار أقدم.
هذا المصدر

## بناء CLI الرسمي

نفّذ الأوامر من دليل Module 10 في PowerShell. إذا اقترب مسار نسخة المستودع على Windows من الحد الأقصى لطول المسار،
فاستخدم بدلًا منه مسارًا قصيرًا لنسخة المستودع:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

توقّع `2.18.0`. تظل مراجعة المصدر ثابتة. وتحافظ عمليات تجاوز التبعيات المحلية الصريحة
على تثبيت المصدر الرسمي الثابت cross-spawn 7.1.1 الخاص بورشة العمل
وتثبيت shell-quote، كما تحدّث minimatch. ويسجّل تحديث القفل المحدود النطاق
سلامة ملفاته قبل `npm ci`؛ احتفظ
بملف القفل المحلي الناتج. تمنع عمليات التثبيت تشغيل البرامج النصية لدورة الحياة؛ أما البناء فهو
خطوة صريحة خضعت للمراجعة. لا تشغّل `npm audit fix` ولا تُرخِ عمليات التحقق من السلامة
لإنجاح الإعداد. يتطلب فشل التدقيق أو تعذّر إتاحته مراجعة، لا الادعاء بأن النتيجة نظيفة.
استخدم سجل npm معتمدًا إذا تعذر الوصول إلى السجل الرسمي.
‏

## اختبر المختبرات الثلاثة جميعًا عبر stdio

اضبط `$python` على [بيئة التحقق من صحة الوحدة](../README.md#install-and-test-the-complete-module).
نفّذ الأوامر من Module 10، لا من دليل `inspector` التوثيق هذا:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

يستخدم العصر الحديث `server/discover`، وليس `initialize`. توقّع أن تتضمن نتيجة المتصفح
، وأن تحدد نتيجة الطقس `MCP browser lesson`، وأن تحدد نتيجة الطقس
طقسًا اصطناعيًا لمدينة سياتل. يطبّع Inspector نتائج CLI وقد يحذف من غلاف النقل
`resultType: "complete"`؛ وتتحقق اختبارات real-SDK من ذلك الحقل الخام. مثال
‏Git/المحرر
يعرض الأدوات عمدًا من دون السماح بآثار جانبية. وتختبر
[الاختبارات المعزولة](../lab4/code/github_mcp_server/README.md#debug-and-test)
فعليًا استنساخ نسخة مؤقتة والتقاط تشغيل المحرر.

## اختبر Streamable HTTP

شغّل خادمًا واحدًا في كل مرة باستخدام `http` الأمر الموثق الخاص به. وفي نافذة طرفية أخرى، عُد إلى
Module 10 واضبط `$inspector` و `$modern` من جديد، ثم
شغّل:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

كرّر ذلك لخوادم المتصفح والطقس ومحرر/‏Git. أوقف كل مستمع
قبل إعادة استخدام المنفذ الخاص به. افحص ترويسات التوجيه والبيانات الوصفية في
[اختبارات HTTP الخاصة بـreal-SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)؛ فاستجابة HTTP 200 وحدها
لا تثبت التوافق مع البروتوكول.

## واجهة الويب الاختيارية وتصحيح الأخطاء المرئي

لا يتضمن بناء CLI أعلاه واجهة الويب أو المشغّل. لبنائهما من المصدر نفسه
الذي جرى التحقق منه، ثبّت المشاريع الفرعية وشغّل
نصوص البناء الخاصة بالمشروع الأصلي:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

افتح عنوان URL المحلي الكامل الذي يطبعه Inspector، بما في ذلك أي رمز مميز. أبقِ
الرمز المميز والوكيل خاصين، واتصل بنقطة النهاية
المحلّية، واعرض الإمكانات، واستدعِ أداة البيانات التجريبية. لا تعطّل
مصادقة Inspector ولا تكشف الوكيل للعامة.

تجاوزات الويب مستقلة عن تجاوزات المجلد الجذر، لأن npm يتعامل مع
ذلك الدليل كمشروع منفصل. إذا لم تكن واجهة المستخدم الاختيارية متاحة،
فاستخدم أوامر CLI أعلاه. أوقف المشغّل والخادم عند الانتهاء.

## استكشاف الأخطاء وإصلاحها

- إذا اختلفت مراجعة المصدر، فتوقف وتحقق من الوسم ومصدر الشبكة.
- إذا فشل التثبيت أو التدقيق، فراجع الخطأ المُبلّغ عنه بشأن التبعية أو السجل؛
  ولا تتجاوز عمليات التحقق.
- إذا تعذر على العميل الاتصال عبر HTTP، فتحقق من أن الخادم يعمل على
  عنوان URL المعروض ومن عدم استخدام عملية أخرى للمنفذ.

عُد إلى [المختبر 2](../lab2/README.md), [المختبر 3](../lab3/README.md)، أو
[المختبر 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
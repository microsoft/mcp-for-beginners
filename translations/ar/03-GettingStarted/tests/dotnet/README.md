# اختبر عينات .NET محليًا

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
ويستخدم C الرسمي# SDK 2.4.1.

## ما ستتعلمه

استخدم هذا المرجع الاختياري، متوسط المستوى، مع
[الاختبار وتصحيح الأخطاء](../../08-testing/README.md).
وهو جزء من تقدير مدة ذلك الدرس، البالغ 45–90 دقيقة، باستثناء الإعداد.
ستنشئ العينات، وتجري فحصًا محليًا واحدًا عبر خمسة خوادم، وتميز
نتيجة أداة عن اختبار لنموذج مباشر.

## المتطلبات الأساسية

أكمل درس [الخادم الأول لـ .NET](../../01-first-server/solution/dotnet/README.md).
للمراجعة بشأن العملاء والأدوات ووسائل النقل، راجع
[المفاهيم الأساسية](../../../01-CoreConcepts/README.md).
استخدم نسخة كاملة من المستودع، وPowerShell 7، و
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(بيئة التشغيل 10.0.15). لا تكفي بيئة التشغيل وحدها لإنشاء العينات.

إذا لم تكن SDK مثبتة في `PATH`، فعيّن `DOTNET_HOST_PATH` إلى `dotnet`
القابل للتنفيذ و `DOTNET_ROOT` إلى دليل تثبيته.

## آلية عمل الفحص

يختبر *اختبارًا سريعًا* عددًا من العمليات الأساسية من البداية إلى النهاية. يبدأ هذا الاختبار
تجميعات Debug (ملفات DLL)، ويكتشف ميزات كل خادم، ثم
يستدعي أدواته. يجيب بديل محلي عن طلب النموذج؛ ولا حاجة إلى
بيانات اعتماد سحابية.

## الإنشاء والتشغيل

### الخطوة 1: إنشاء العينات

من جذر المستودع، شغّل كتلة PowerShell التالية:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### الخطوة 2: تشغيل الاختبار السريع

في الطرفية نفسها، شغّل:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

السطران الأخيران عند نجاح التشغيل هما:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

إذا لم يتمكن PowerShell من العثور على SDK، فشغّل `& $dotnet --list-sdks` وابحث عن
`10.0.404`. إذا كان أحد ملفات DLL مفقودًا، فأعد تنفيذ الخطوة 1 من جذر المستودع:
يبحث المشغّل عن `bin/Debug/net10.0`، وليس عن إصدار Release.

## ما الذي تغطيه الاختبارات

يطلب العميل `2026-07-28` من دون الرجوع إلى إصدار أقدم.
ويستخدم `server/discover` لمعرفة ما يدعمه كل خادم، `tools/list`
لسرد أدواته، و `tools/call` لاستدعاء كل منها. وتتحقق الاختبارات أيضًا من
أنواع النتائج، ومعلومات ذاكرة التخزين المؤقت، وترتيب النتائج القابل للتكرار، وخطأ
الإصدار غير المدعوم (`-32022`). تتضمن طلبات HTTP معلومات التوجيه الخاصة بها؛
ولا تحتاج إلى مصافحة تهيئة قديمة أو ترويسة جلسة.

تختبر اختبارات الوحدات الحسابية الآلة الحاسبة مباشرة، بما في ذلك الأعداد الأولية
والقسمة على صفر. يجب أن يطبع العميل الأساسي `Result: Sum 4`. أما
فيطلب عميل النموذج من البديل استدعاء `add`؛ ومن دون موافقة تفاعلية
يرفض العميل الاستدعاء قبل إرساله إلى خادم MCP.

كما يجمع المشغّل `02-client/client_example_csharp.cs`
الفعلية في مشروع مؤقت وينفذها باستخدام خادم stdio الحقيقي.

تحدد ثلاثة اختبارات للعقد سلوك SDK الذي قد يتغير عند ترقية الإصدار.
يشغّل كل اختبار خادمًا وعميلًا ضمن العملية نفسها، ويقرأ JSON المنقول عبر الاتصال:

- **تثبيت البروتوكول.** عميل مضبوط على `McpClientOptions.ProtocolVersion` بقيمة
  `2026-07-28` يرسل ذلك الإصدار في كل طلب ضمن `_meta`. وعند الاتصال بخادم
  لا يدعم إلا `2025-11-25`يفشل بدلًا من الرجوع إلى
  `initialize`.
- **مخرجات منظّمة تقبل القيم الفارغة.** يُكتب عنصر `null` تتطلبه مخططات مخرجات الأداة
  على أنه `null`، وتُقبل نتيجة `null` قياسية. أما المخططات التي لا تسمح بـ
  فتقبلها. والمخطط الذي لا يسمح بـ `null` يرفضها.
- **محتوى مشروح ببيانات وصفية.** تجتاز بيانات المحتوى `annotations` (الجمهور والأولوية) و
  رابط المورد `icons` الاختبار ذهابًا وإيابًا. ويُرفض دور جمهور غير معروف.

يفشل اختبارا القيم الفارغة والمحتوى المشروح ببيانات وصفية مع C# SDK 2.4.0، الذي أسقط العناصر
المطلوبة `null` وأعاد `-32603` للمحتوى المشروح ببيانات وصفية. وقد أصلح الإصدار
2.4.1 المشكلتين.

تعلن هذه الخوادم عن أدوات، لا عن موارد أو مطالبات. ولا تختبر المجموعة
استدعاءات سحابية مباشرة، أو Docker، أو النشر، أو المحررات التفاعلية، أو النشر
المسبق الأصلي (وإنشاء ملف تنفيذي مستقل).
ولا حاجة إلى بيانات اعتماد أو خدمات مدفوعة.

## فحوصات Inspector CLI

لفحص نتيجة بعينها بنفسك، استخدم Node.js 26.14.0 LTS و
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
هذه الخطوة اختيارية ومنفصلة عن اختبارات SDK.

مرّر `--protocol-era modern` لاختبار بروتوكول هذا الدرس. وشغّل ملف DLL
المُجمّع بدلًا من `dotnet run` كي لا يظهر ناتج الإنشاء
على الاتصال. إذا لم يتضمن السجل لديك إصدار Inspector المحدد
فاستخدم الإصدار المطابق من المصدر بدلًا من إصدار أقدم.

اتبع [دليل إنشاء Inspector من المصدر](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
حتى فحص الإصدار. في جلسة PowerShell تلك، `$inspector` يحتوي
على المسار المطلق لملف CLI المُنشأ. عُد إلى جذر هذا المستودع،
ثم اسرد أدوات الخادم الأول واستدعِ `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

تتضمن القائمة `add`؛ ويُرجع الاستدعاء نصًا `Sum 6`. بالنسبة إلى HTTP، شغّل
عينة HTTP أولًا واستبدل وسيطَي الملف التنفيذي وDLL بـ
`http://127.0.0.1:3001/mcp --transport http`. استخدم اسم الأداة `add_numbers`;
ونص نتيجتها هو `6`. يغلّف ناتج JSON الخاص بـ CLI بيانات الأداة ضمن `result`.
لا تتحقق هذه الأوامر من واجهة Inspector التفاعلية.

## فحص التبعيات الأصلية

للتحقق من المشاريع والحزم التي تعتمد عليها، استخدم جلسة PowerShell نفسها
المستخدمة في الخطوة 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

اقرأ ناتج أداة الفحص إلى جانب رمز الخروج. فقد يبلّغ الأمر الناجح
مع ذلك عن حزم معرضة للثغرات؛ كما أن تعذّر الوصول إلى مصدر التحذيرات لا يعني أن
الفحص سليم.

## تحقق من فهمك

لماذا لا يستدعي استدعاء النموذج الوهمي الأداة؟ يُجرى الاختبار من دون
موافقة تفاعلية، لذا يرفض العميل الاستدعاء المقترح.

## ملخص والخطوة التالية

تربط الفحوصات المحلية عميلًا حقيقيًا بالعينات من دون استدعاء نموذج مباشر.
عُد إلى [الاختبار وتصحيح الأخطاء](../../08-testing/README.md) من أجل
اختيار فحص لخادمك.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
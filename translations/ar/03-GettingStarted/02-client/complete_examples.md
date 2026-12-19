# أمثلة مستقلة لعملاء MCP

يستهدف هذا الدرس [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تكمل هذه الأمثلة المستقلة [دليل العميل](./README.md).
اختر لغة واحدة لمعرفة كيفية اكتشاف العميل لخادم واستدعائه لأدواته.
لا تقدم جميع الأمثلة العمليات نفسها.

## ما ستتعلمه

تعرّف على وسيلة النقل، وابدأ عميلاً، وافحص نتائج أدواته.

## المتطلبات الأساسية

أكمل درسي [الخادم الأول](../01-first-server/README.md) و
[العميل الأول](./README.md) ثبّت بيئة تشغيل اللغة و
التبعيات المدرجة للمثال الذي تختاره. يتصل Java بخادم
قيد التشغيل بالفعل؛ أما الأمثلة الأخرى فتبدأ خوادمها عبر الإدخال والإخراج
القياسي (stdio).

## العملاء المتاحون

### 1. عميل Java (`client_example_java.java`)

- **وسيلة النقل**: HTTP القابل للبث
- **الخادم المستهدف**: `http://127.0.0.1:8080/mcp`
- **الميزات**:
  - الاكتشاف الحديث وإمكانات الخادم
  - عرض قائمة الأدوات
  - عمليات الآلة الحاسبة (جمع، وطرح، وضرب، وقسمة، ومساعدة)
  - يطبع نتائج الأدوات

**للتشغيل:**

يعلن الملف عن `SDKClient` ويستخدم Java SDK الحديث الرسمي 2.2.0.
ابدأ الخادم الأول لـ Java، ثم جمّع هذه النسخة المستقلة باستخدام Java 25
وMaven 3.9.16 من هذا المجلد. يستخدم مثال PowerShell هذا مجلداً مؤقتاً
للإخراج من دون استبدال مصدر الحل:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

احذف هذا المجلد المؤقت المحدد عند الانتهاء.
يتضمن الإخراج الأدوات المتاحة ونتائج عمليات الآلة الحاسبة
وأداة المساعدة.

### 2. C# عميل (`client_example_csharp.cs`)

- **وسيلة النقل**: الإدخال والإخراج القياسي (الإدخال القياسي/الإخراج)
- **الخادم المستهدف**: خادم .NET الأول المجمّع، الذي يبدأ باستخدام `dotnet`
- **الميزات**:
  - بدء الخادم تلقائياً عبر وسيلة نقل الإدخال والإخراج القياسي
  - عرض قائمة الأدوات
  - أداة `add` الأداة (تنشر حزمة C# SDK الطريقة `Add` باسم `add`)
  - استخراج نتيجة نصية من `CallToolResult`

**للتشغيل:** استخدم .NET SDK 10.0.404. أنشئ الخادم من هذا المجلد،
ثم أنشئ مشروع وحدة تحكم بجوار المثال:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

تظهر قائمة الأدوات و `Add 5 + 3 = Sum 8` في الإخراج.
اختر مجلداً جديداً `csharp-example` كيلا تستبدل الملفات الموجودة.

### 3. عميل TypeScript (`client_example_typescript.ts`)

- **وسيلة النقل**: الإدخال والإخراج القياسي (الإدخال القياسي/الإخراج)
- **الخادم المستهدف**: خادم TypeScript من `01-first-server/solution/typescript`
- **الميزات**:
  - عرض قائمة الأدوات و `add` الأداة
  - عرض قوالب الموارد وقراءتها `greeting://World`
  - عرض قائمة المطالبات و `review-code` المطالبة
  - يغلق الاتصال لكي تنتهي العملية

**للتشغيل:** باستخدام Node.js 26.14.0، يبدأ العميل الخادم باستخدام
`node build/index.js`، لذا شغّله من مشروع TypeScript الخاص بالخادم الأول.
تحقق من أن `src/client_example_typescript.ts` غير موجود قبل النسخ:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

يتضمن الإخراج `Add 5 + 3 = 8`، ومورداً للتحية ومطالبة المراجعة.
تبقى النسخة في مجلد `src` مشروع الخادم الأول.

### 4. عميل Python (`client_example_python.py`)

- **وسيلة النقل**: الإدخال والإخراج القياسي (الإدخال القياسي/الإخراج)  
- **الخادم المستهدف**: خادم Python من `01-first-server/solution/python`
- **الميزات**:
  - غير متزامن/نمط await للعمليات
  - اكتشاف الأدوات و `add` و `subtract` الأدوات
  - عرض قوالب الموارد وقراءتها `greeting://World`

**للتشغيل:** من هذا المجلد، استخدم CPython 3.13.17 وبيئة افتراضية
مثبّت فيها MCP Python SDK. راجع
[دليل الخادم الأول لـ Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

يسرد الإخراج الأدوات ونتائج الجمع والطرح والتحية.
يعتمد التمثيل الدقيق للنتائج المنظّمة على SDK.

## الاختلافات الرئيسية بين التطبيقات

| اللغة | وسيلة النقل | بدء الخادم | التنفيذ | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP القابل للبث | خارجي | متزامن | Java MCP SDK |
| C# | الإدخال والإخراج القياسي | تلقائي | غير متزامن/await | .NET MCP SDK |
| TypeScript | الإدخال والإخراج القياسي | تلقائي | غير متزامن/await | Node MCP SDK |
| Python | الإدخال والإخراج القياسي | تلقائي | AsyncIO | Python MCP SDK |

## اختبر مدى فهمك

أي مثال يحتاج إلى بدء الخادم بشكل منفصل؟ عميل Java؛ أما عملاء الإدخال والإخراج القياسي
فيبدأون خوادمهم بأنفسهم.

## الملخص

توضح هذه العملاء كيفية اكتشاف الأدوات واستدعائها باستخدام HTTP أو الإدخال والإخراج القياسي.

## ما التالي

تابع إلى [درس عميل LLM](../03-llm-client/README.md).

## استكشاف الأخطاء وإصلاحها

### المشكلات الشائعة

1. **رفض الاتصال**: بالنسبة إلى Java، تحقق من الخادم ونقطة النهاية.
2. **الوحدة غير موجودة**: ثبّت MCP SDK المطلوب للغتك
3. **الإذن مرفوض**: تحقق من أذونات الملفات عند استخدام وسيلة نقل الإدخال والإخراج القياسي
4. **الأداة غير موجودة**: تحقق من أن الخادم ينفّذ الأدوات المتوقعة

### نصائح لتصحيح الأخطاء

1. **فعّل التسجيل المطوّل** في MCP SDK
2. **تحقق من سجلات الخادم** بحثاً عن رسائل الخطأ
3. **تحقق من أسماء الأدوات وتواقيعها** وتطابقها بين العميل والخادم
4. **اختبر باستخدام MCP Inspector** أولاً للتحقق من وظائف الخادم

## الوثائق ذات الصلة

- [الدرس الرئيسي للعميل](./README.md)
- [أمثلة خادم MCP](../01-first-server/README.md)
- [دمج MCP مع LLM](../03-llm-client/README.md)
- [وثائق MCP الرسمية](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
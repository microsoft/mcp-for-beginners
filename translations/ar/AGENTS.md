# AGENTS.md

## نظرة عامة على المشروع

**MCP للمبتدئين** هو منهج تعليمي مفتوح المصدر لتعلّم بروتوكول سياق النموذج (MCP) - وهو إطار موحّد للتفاعلات بين نماذج الذكاء الاصطناعي وتطبيقات العميل. يوفّر هذا المستودع مواد تعليمية شاملة تتضمن أمثلة برمجية عملية بلغات برمجة متعددة.

### التقنيات الأساسية

- **لغات البرمجة**: C#, Java وJavaScript وTypeScript وPython وRust
- **الأطر ومجموعات تطوير البرمجيات**: 
  - مجموعة تطوير MCP المعيارية (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - مجموعة تطوير MCP لـ Python 2.x (`MCPServer`، المعروفة سابقًا باسم FastMCP) للغة Python
  - LangChain4j (Java)
- **قواعد البيانات**: PostgreSQL مع إضافة pgvector
- **المنصات السحابية**: Azure (Container Apps وOpenAI وContent Safety وApplication Insights)
- **أدوات البناء**: npm وMaven وpip وCargo
- **التوثيق**: Markdown مع ترجمة آلية إلى لغات متعددة (أكثر من 48 لغة)

### البنية

- **13 وحدة تعليمية (00-12)**: مسار تعلّم متدرج من الأساسيات إلى الموضوعات المتقدمة
- **مختبرات عملية**: تمارين عملية مع شيفرة حلول كاملة بلغات متعددة
- **مشاريع نموذجية**: تطبيقات عملية لخوادم وعملاء MCP
- **نظام الترجمة**: سير عمل آلي في GitHub Actions لدعم لغات متعددة
- **ملفات الصور**: دليل مركزي للصور مع نسخ مترجمة

## إصدارات MCP الحالية

تم التحقق في **2026-12-04 (UTC)** بالرجوع إلى المصادر الرسمية أدناه. هذه
إصدارات مستهدفة للترحيل، وليست ادعاءً بأن جميع الأمثلة قد رُحّلت بالفعل.
تشير صفحة المواصفات وسجل الإصدارات المنشورة الكامل
كلاهما إلى أن **2026-07-28** هو أحدث إصدار مستقر. لا تستهدف
مسودة أو إصدارًا مرشحًا.

| المكوّن | الإصدار المستهدف | دعم البروتوكول أو سياسة بيئة التشغيل | المصدر الرسمي |
|---|---|---|---|
| مواصفات MCP | `2026-07-28` | الإصدار المستقر الحالي | [المواصفات](https://modelcontextprotocol.io/specification/2026-07-28), [الإصدارات](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [سجل التغييرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| مجموعة تطوير Python (`mcp`) | `2.3.0` | استخدم واجهة برمجة التطبيقات الحالية `MCPServer` وتحقق من البروتوكول المستهدف | [الإصدار](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/مجموعة تطوير JavaScript | `2.4.0` | استخدم حزم العميل والخادم والنواة المعيارية؛ ولا تستخدم المحوّل القديم في الأمثلة الجديدة | [الإصدار](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/محوّل JavaScript لـ Node | `2.1.2` | لإصدارات المحوّل تسلسل إصدارات خاص بها | [إصدارات الحزم](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| مجموعة تطوير# C (`ModelContextProtocol`) | `2.4.1` | تحقق من الاكتشاف الحديث والتفاوض لكل طلب، لا من إصدار الحزمة فحسب؛ إذ يصلح 2.4.1 تسلسل المحتوى المشروح، ويكتب الخصائص المعرّفة من المستخدم بقيمة null، ويصلح ترميز base64 المزدوج في أخذ العينات؛ أما إضافة Tasks فهي (2026-12-04) حزمة 2.4.1 منفصلة `ModelContextProtocol.Extensions.Tasks` إصدار الحزمة (اعتمادية بإصدار محدد) | [الإصدار](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| مجموعة تطوير Java | `2.2.0` | استخدم `io.modelcontextprotocol.modern`؛ فالواجهة القديمة ليست الهدف | [الإصدار](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | حدّد `MODERN` صراحةً؛ فالافتراضي القديم لا يثبت المطابقة | [الإصدار](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| مجموعة تطوير Rust (`rmcp`) | `3.12.1` | تحقق من سلوك البروتوكول المستهدف بعد ترحيل الواجهة البرمجية | [الإصدار](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| مجموعة تطوير Go، إذا كان الاستبدال يتطلب Go | `1.9.0` | يدعم الإصدار المستهدف؛ لا تضف لغة أخرى ما لم يوجد سبب خاص بالدرس | [الإصدار](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | استخدم هذا الإصدار المستقر، لا إصدارًا أقدم افتراضيًا في مرآة الحزم | [الإصدار](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| مجموعة اختبارات المطابقة من المصدر الأساسي | `0.2.0-alpha.12` (التزام `c37eec888e1c6ff140af79987a40008548b7cc5f`) | مثبّت في [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml)؛ وتُسجّل الإخفاقات المتوقعة كخط أساس في [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). تثبيت لإصدار ما قبل الإصدار: علامة npm `latest` تسبق (`0.1.16`) وهو لا يتضمن مجموعة متطلبات له. أعد التثبيت على إصدار مستقر عند توفر إصدار يغطي `2026-07-28` هذا الإصدار `2026-07-28` | [مستودع المطابقة](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | أحدث إصدار LTS جرى التحقق منه؛ استخدم الهدف نفسه في إرشادات الأمثلة وCI | [فهرس الإصدارات](https://nodejs.org/dist/index.json) |
| مجموعة تطوير .NET / وقت التشغيل | `10.0.404` / `10.0.15` | قناة LTS النشطة الحالية؛ استهدف `net10.0` | [بيانات الإصدار الوصفية](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | أحدث عائلة Java من إصدارات LTS هي 25 | [عائلات LTS](https://api.adoptium.net/v3/info/available_releases), [الإصدار](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | إصدار CPython مدعوم اختير للتحقق القابل لإعادة الإنتاج من الأمثلة؛ وليس ادعاءً بأن 3.13 هو أحدث إصدار فرعي | [إصدارات Windows](https://www.python.org/downloads/windows/), [الإصدار](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | جرى التحقق من أحدث مترجم مستقر | [بيان القناة المستقرة](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

يجب أن يذكر كل درس حالي وكل ملف README لعينة ما يلي:

> يستهدف هذا الدرس [مواصفات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استخدم [سجل تغييرات الإصدار](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
بوصفه قائمة تحقق للترحيل. لا تكفي ترقية مجموعة تطوير البرمجيات وحدها: اختبر
`server/discover`والبيانات الوصفية للطلب، `resultType`وأخطاء الإصدارات، وكل
ميزة يتيحها المثال. رقِّ الأمثلة أو استبدلها بدلًا من عرض
سلوك البروتوكول القديم على أنه حديث. أبقِ العوائق التي لا يمكن تجنبها واضحة، و
ضع علامة على عمليات التحقق التي لم تُنفّذ **غير متحقق منه** مع توضيح السبب.

إن نجاح استدعاء في MCP Inspector، ونجاح استعادة حزمة، واجتياز سيناريو
من مجموعة اختبارات المطابقة الأساسية تجيب عن ثلاثة أسئلة مختلفة: «هل يجيب هذا
النظير عن هذا الاستدعاء؟» و«هل تُحل تبعيات هذه الحزم؟» و«هل يفي هذا
التنفيذ بعمليات التحقق لهذا السيناريو؟». لا تعرض أحدها دليلًا
على الآخر.

**سجل التدقيق:** تظل عمليات التدقيق السابقة المؤرخة وتحليلات الفجوات محفوظة في السجل
لإمكانية التتبع. عندما يتعارض تدقيق أحدث أو هذا الجدول مع مصدر أقدم، يكون المصدر الأحدث تأريخًا هو المعتمد. وضّح ذلك صراحةً عند تحديث صفحة
تشير إلى تدقيق أقدم، بدلًا من حذف السجل السابق.
القديم.

## أوامر الإعداد

هذا مستودع يركّز على التوثيق. يجري معظم الإعداد ضمن مشاريع العينات والمختبرات الفردية.

### إعداد المستودع

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### العمل مع مشاريع العينات

توجد مشاريع العينات في:
- `03-GettingStarted/samples/` أمثلة خاصة بكل لغة
- `03-GettingStarted/01-first-server/solution/` التطبيقات الأولى للخوادم
- `03-GettingStarted/02-client/solution/` تطبيقات العملاء
- `11-MCPServerHandsOnLabs/` مختبرات تكامل قواعد البيانات الشاملة

يتضمن كل مشروع عينة تعليمات الإعداد الخاصة به:

#### مشاريع/TypeScript وJavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### مشاريع Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### مشاريع Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## سير عمل التطوير

### الاستعداد لإصدار MCP 7-28

#### قائمة التحقق من جاهزية المستودع

- [x] **وضوح المعلومات للمساهمين الجدد**: يحدد هذا الملف غرض المستودع،
  وبنيته وقواعد المساهمة ومسارات إعداد العينات.
- [x] **أوامر البناء/والاختبار/والتدقيق مع الأعلام الدقيقة**:
  - تدقيق توثيق المستودع:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - تدقيق أنماط الروابط في توثيق المستودع:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - التحقق من عينات TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - التحقق من عينات Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - التحقق من عينات Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **سير عمل واقعي واحد يمكن تحويله إلى أداة MCP**:
  `validate_curriculum_change`
- [x] **المدخلات/والمخرجات محددة بوضوح** (راجع المواصفات أدناه).
- [x] **الصلاحيات وأنماط الإخفاق موثقة** (راجع المواصفات أدناه).
- [x] **إمكانية اختبار CI موضحة صراحةً** (أوامر حتمية، و
  رموز خروج ومخرجات قابلة للقراءة آليًا).

#### سير عمل مرشح لأداة MCP: `validate_curriculum_change`

##### الهدف

التحقق من تغييرات توثيق المنهج ومن سلامة شيفرة عينات ممثلة
قبل الدمج.

##### المدخلات

- `changed_paths: string[]` (مطلوب) - المسارات النسبية التي تغيّرت في طلب السحب.
- `run_docs_lint: boolean` (افتراضي `true`)
- `run_links_audit: boolean` (افتراضي `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (الكل افتراضيًا `false`)

##### المخرجات

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### الصلاحيات

- قراءة ملفات مساحة العمل وكتابة الملفات الناتجة عن الأداة (مثل تقارير
  التدقيق وسجلات الاختبار) فقط؛ دون كتابة إلى `translations/` أو
  `translated_images/`.
- تنفيذ أوامر shell محلية.
- إمكانية اختيارية للوصول إلى الشبكة عند استعادة الحزم (`npm ci`,
  `python -m pip install`, `mvn` وحل التبعيات).
- لا توجد صلاحية لدفع التغييرات أو دمجها أو تعديل `translations/` أو
  `translated_images/`.

##### أنماط الإخفاق

- `E_NO_INPUT_PATHS`: `changed_paths` فارغ.
- `E_INVALID_PATH`: يتجاوز مسار الإدخال جذر المستودع.
- `E_LINT_FAILED`: ينتهي تدقيق Markdown برمز غير صفري.
- `E_LINK_AUDIT_FAILED`: ينتهي أمر تدقيق الروابط برمز غير صفري.
- `E_SAMPLE_TEST_FAILED`: اختبار العينة أو/البناء ينتهي برمز غير صفري.
- `E_TIMEOUT`: تجاوز الأمر المهلة المحددة.

##### عقد CI الموصى به

لأتمتة التحقق، أعدّ مهمة CI بحيث:

- تبدأ عند طلبات السحب التي تشمل `*.md`أو شيفرة العينات أو هذا الملف.
- تشغّل الأوامر الدقيقة المذكورة أعلاه.
- تحفظ السجلات كعناصر أثر.
- تفشل المهمة عند أي رمز خروج غير صفري.

#### إذا كنت توفّر خادم MCP من هذا المستودع

- [ ] اقرأ سجل تغييرات MCP النهائي `2026-07-28` للمواصفات:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] تحقق من أن إصدار مجموعة تطوير البرمجيات المحدد يدعم MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] أزل افتراضات الجلسات والمصافحة؛ وتعامل مع كل طلب على أنه
  مكتفٍ بذاته:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] أرسل `Mcp-Method` و `Mcp-Name` ترويسات لطلبات HTTP الخام:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] أعِد Invalid Params (`-32602`) عند غياب مورد.
- [ ] رحّل Roots وSampling وLogging وDynamic Client Registration المتوقّعة للإهمال
  إلى البدائل المناسبة:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] استخدم إضافة Tasks بدلًا من واجهة API الأساسية التجريبية السابقة:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] راجع التفويض لتحسين تحصين OAuth وOpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### بنية التوثيق

- **الوحدات 00-12**: محتوى المنهج الأساسي بترتيب متسلسل (الوحدة 12 هي `12-tooling`)
- **الترجمات/**: إصدارات خاصة بكل لغة (تُنشأ تلقائيًا، ولا تعدّلها مباشرةً)
- **translated_images/**: إصدارات الصور الموطّنة (تُنشأ تلقائيًا)
- **الصور/**: الصور والرسوم التخطيطية المصدرية

### إجراء تغييرات على التوثيق

1. عدّل ملفات Markdown الإنجليزية فقط في أدلة الوحدات الموجودة في الجذر (00-12)
2. حدّث الصور في دليل `images/` عند الحاجة
3. سينشئ إجراء GitHub المسمى co-op-translator الترجمات تلقائيًا
4. تُجدّد الترجمات عند الدفع إلى الفرع main

### العمل مع الترجمات

- **الترجمة الآلية**: يتولى سير عمل GitHub Actions جميع الترجمات
- **لا تعدّل يدويًا ملفات** في دليل `translations/` هذا
- تُضمّن بيانات الترجمة الوصفية في كل ملف مترجم
- اللغات المدعومة: أكثر من 48 لغة، منها العربية والصينية والفرنسية والألمانية والهندية واليابانية والكورية والبرتغالية والروسية والإسبانية وغيرها الكثير

## إرشادات الاختبار

### التحقق من التوثيق

نظرًا إلى أن هذا المستودع يركّز أساسًا على التوثيق، ينصبّ الاختبار على ما يلي:

1. **تدقيق أنماط الروابط**: سرد روابط Markdown لمراجعتها

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **التحقق من أمثلة الشيفرة**: اختبر أن أمثلة الشيفرة تُبنى بنجاح/وشغّل

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **تدقيق Markdown**: تحقق من اتساق التنسيق

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### اختبار مشاريع العينات

تتضمن كل عينة خاصة بلغة معينة نهج الاختبار الخاص بها:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## إرشادات تنسيق التعليمات البرمجية

### أسلوب التوثيق

- استخدم لغة واضحة وسهلة للمبتدئين
- أدرج أمثلة برمجية بلغات متعددة حيثما أمكن
- اتبع أفضل ممارسات Markdown:
  - استخدم عناوين بنمط ATX (`#` صياغة)
  - استخدم كتلًا برمجية مسوّرة مع معرّفات اللغة
  - أدرج نصًا بديلًا وصفيًا للصور
  - حافظ على طول الأسطر ضمن حدود معقولة (لا يوجد حد صارم، لكن تحلَّ بالمعقولية)

### أسلوب أمثلة التعليمات البرمجية

#### TypeScript/JavaScript
- استخدم وحدات ES (`import`/`export`)
- اتبع اصطلاحات الوضع الصارم في TypeScript
- أدرج تعليقات توضيحية للأنواع
- استهدف ES2022

#### Python
- اتبع إرشادات أسلوب PEP 8
- استخدم تلميحات الأنواع عند الاقتضاء
- أدرج سلاسل التوثيق للدوال والفئات
- استخدم ميزات Python الحديثة (الإصدار 3.10 أو أحدث، وهو الحد الأدنى المدعوم من `mcp` SDK)

#### Java
- اتبع اصطلاحات Spring Boot
- استخدم ميزات Java 21
- اتبع بنية مشروع Maven القياسية
- أدرج تعليقات Javadoc

### تنظيم الملفات

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## البناء والنشر

### نشر التوثيق

يستخدم المستودع GitHub Pages أو خدمة مشابهة لاستضافة التوثيق (إن انطبق ذلك). تؤدي التغييرات على الفرع الرئيسي إلى بدء ما يلي:

1. سير عمل الترجمة (`.github/workflows/co-op-translator.yml`)
2. ترجمة جميع ملفات Markdown الإنجليزية تلقائيًا
3. توطين الصور حسب الحاجة

### لا حاجة إلى عملية بناء

يحتوي هذا المستودع أساسًا على وثائق بصيغة Markdown. لا حاجة إلى خطوة تجميع أو بناء لمحتوى المنهج الأساسي.

### نشر المشاريع النموذجية

قد تتضمن المشاريع النموذجية الفردية إرشادات للنشر:
- راجع `03-GettingStarted/09-deployment/` للحصول على إرشادات نشر خوادم MCP
- أمثلة نشر Azure Container Apps في `11-MCPServerHandsOnLabs/`

## إرشادات المساهمة

### عملية طلب السحب

1. **التفرع والاستنساخ**: أنشئ تفرعًا للمستودع واستنسخ تفرعك محليًا
2. **إنشاء فرع**: استخدم أسماء فروع وصفية (مثلًا، `fix/typo-module-3`, `add/python-example`)
3. **إجراء التغييرات**: حرّر ملفات Markdown الإنجليزية فقط (وليس الترجمات)
4. **الاختبار محليًا**: تحقق من عرض Markdown على نحو صحيح
5. **إرسال طلب السحب**: استخدم عناوين وأوصافًا واضحة لطلبات السحب
6. **اتفاقية الترخيص CLA**: وقّع اتفاقية ترخيص المساهمين من Microsoft عند مطالبتك بذلك

### تنسيق عنوان طلب السحب

استخدم عناوين واضحة ووصفية:
- `[Module XX] Brief description` للتغييرات الخاصة بوحدة
- `[Samples] Description` للتغييرات في التعليمات البرمجية النموذجية
- `[Docs] Description` للتحديثات العامة للتوثيق

### ما يمكنك المساهمة به

- إصلاح الأخطاء في الوثائق أو أمثلة التعليمات البرمجية
- أمثلة برمجية جديدة بلغات إضافية
- توضيحات وتحسينات للمحتوى الحالي
- دراسات حالة أو أمثلة عملية جديدة
- الإبلاغ عن مشكلات تتعلق بمحتوى غير واضح أو غير صحيح

### ما يجب عدم فعله

- لا تعدّل مباشرةً الملفات في `translations/` الدليل
- لا تعدّل `translated_images/` الدليل
- لا تضف ملفات ثنائية كبيرة دون مناقشة ذلك
- لا تغيّر ملفات سير عمل الترجمة دون التنسيق مع الآخرين

## ملاحظات إضافية

### صيانة المستودع

- **سجل التغييرات**: يُوثَّق جميع التغييرات المهمة في `changelog.md`
- **دليل الدراسة**: استخدم `study_guide.md` للاطلاع على نظرة عامة للتنقل بين وحدات المنهج
- **قوالب المشكلات**: استخدم قوالب المشكلات في GitHub للإبلاغ عن الأخطاء وطلب الميزات
- **مدونة السلوك**: يجب على جميع المساهمين الالتزام بمدونة سلوك المصدر المفتوح من Microsoft

### مسار التعلم

اتبع الوحدات بالترتيب (00-12) لتحقيق أفضل تعلّم:
1. **00-02**: الأساسيات (مقدمة، ومفاهيم أساسية، وأمان)
2. **03**: البدء بالتنفيذ العملي
3. **04-05**: التنفيذ العملي والموضوعات المتقدمة
4. **06-10**: المجتمع، وأفضل الممارسات، والتطبيقات الواقعية
5. **11**: مختبرات شاملة لتكامل قواعد البيانات (13 مختبرًا متتابعًا)
6. **12**: أدوات تطوير MCP

### موارد الدعم

- **التوثيق**: https://modelcontextprotocol.io/
- **المواصفات**: https://modelcontextprotocol.io/specification/2026-07-28/
- **المجتمع والنقاش**: [Discord الخاص بـ Microsoft Foundry](https://aka.ms/foundry/discord)
- **دورات ذات صلة**: راجع README.md للاطلاع على مسارات التعلم الأخرى من Microsoft

### استكشاف المشكلات الشائعة وإصلاحها

**س: يفشل طلب السحب الخاص بي في اجتياز فحص الترجمة**
ج: تأكد من أنك لم تحرر سوى ملفات Markdown الإنجليزية في أدلة الوحدات الجذرية، وليس النسخ المترجمة.

**س: كيف أضيف لغة جديدة؟?**
ج: تُدار إتاحة اللغات عبر سير عمل co-op-translator. افتح مشكلة لمناقشة إضافة لغات جديدة.

**س: لا تعمل أمثلة التعليمات البرمجية**
ج: تأكد من اتباعك تعليمات الإعداد الواردة في ملف README الخاص بالعينة المحددة. تحقق من تثبيت الإصدارات الصحيحة من التبعيات.

**س: لا تظهر الصور**
ج: تحقق من أن مسارات الصور نسبية وتستخدم شرطات مائلة للأمام. ينبغي أن تكون الصور في الدليل `images/` أو في `translated_images/` للنسخ الموطّنة.

### اعتبارات الأداء

- قد يستغرق اكتمال سير عمل الترجمة عدة دقائق
- ينبغي تحسين الصور الكبيرة قبل إيداعها
- حافظ على تركيز ملفات Markdown الفردية واجعل أحجامها معقولة
- استخدم روابط نسبية لتحسين قابلية النقل

### حوكمة المشروع

يتبع هذا المشروع ممارسات Microsoft للمصدر المفتوح:
- ترخيص MIT للتعليمات البرمجية والوثائق
- مدونة سلوك المصدر المفتوح من Microsoft
- يلزم توقيع اتفاقية CLA للمساهمات
- المشكلات الأمنية: اتبع إرشادات SECURITY.md
- الدعم: راجع SUPPORT.md للاطلاع على موارد المساعدة

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
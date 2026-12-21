# خدمة خادم MCP لآلة حاسبة أساسية

> [!NOTE]
> يستهدف هذا الدرس [مواصفات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> استخدم Java 25 LTS (Temurin 25.0.5.1+2)وMaven 3.9.16 وSpring Boot 4.1.2،
> وSpring AI 2.1.0 وMCP Java SDK 2.2.0 وLangChain4j 1.24.1.
> يخدم `MODERN` طلبات POST مستقلة عند `/mcp`.

توفّر هذه الخدمة عمليات حاسبة أساسية عبر بروتوكول سياق النموذج (MCP) باستخدام Spring Boot مع نقل WebFlux Streamable HTTP. وهي مصممة كمثال بسيط للمبتدئين الذين يتعلمون تنفيذات MCP.

لمزيد من المعلومات، راجع [مرجع MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## ما ستتعلمه

إنشاء خادم حاسبة محلي، واكتشاف أدواته، والتمييز بين
اختبار بروتوكول دون اتصال وعميل يستند إلى نموذج.

## المتطلبات الأساسية

راجع [درس الخادم الأول](../../../01-first-server/README.md) و
ثبّت Java 25. يقوم غلاف Maven المضمّن بتنزيل Maven عند الحاجة.
يتطلب Inspector الإصدار 26.14.0 من Node.js؛ كما يحتاج عميل النموذج الاختياري إلى
نشر على Microsoft Foundry وبيانات اعتماد.

## نظرة عامة

تستعرض الخدمة ما يلي:
- دعم نقل Streamable HTTP (`/mcp` نقطة النهاية)
- تسجيل الأدوات تلقائيًا باستخدام `@Tool` تعليقات Spring AI التوضيحية
- وظائف الحاسبة الأساسية:
  - الجمع والطرح والضرب والقسمة
  - حساب القوة والجذر التربيعي
  - حساب باقي القسمة (الباقي) والقيمة المطلقة
  - دالة مساعدة لوصف العمليات

## استخدام الخدمة

تعرض الخدمة نقاط API التالية عبر بروتوكول MCP:

- `add(a, b)`: جمع عددين
- `subtract(a, b)`: طرح العدد الثاني من الأول
- `multiply(a, b)`: ضرب عددين
- `divide(a, b)`: قسمة العدد الأول على الثاني (مع التحقق من القسمة على صفر)
- `power(base, exponent)`: حساب قوة عدد
- `squareRoot(number)`: حساب الجذر التربيعي (مع التحقق من عدم سلبية العدد)
- `modulus(a, b)`: حساب باقي القسمة
- `absolute(number)`: حساب القيمة المطلقة
- `help()`: الحصول على معلومات حول العمليات المتاحة

## عميل الاختبار

يتضمن المشروع عميل اختبار بسيطًا ضمن `com.microsoft.mcp.sample.client` الحزمة. وتعرض الفئة `SDKClient` العمليات المتاحة في خدمة الحاسبة.

## استخدام عميل LangChain4j

يتضمن المشروع عميلًا تجريبيًا باستخدام LangChain4j في
`com.microsoft.mcp.sample.client.LangChain4jClient` يوضح كيفية
دمج خدمة الحاسبة مع نموذج Microsoft Foundry.

### المتطلبات الأساسية

1. أنشئ موردًا في Microsoft Foundry وانشر نموذجًا نشطًا مثل
   `gpt-5.1`.
2. اضبط نقطة نهاية النموذج ومفتاح API واسم النشر:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   في PowerShell، استخدم:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. تحقق من
   [جدول تقاعد نماذج Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   قبل اختيار عملية نشر.
4. تأكد من تشغيل خادم الحاسبة على `localhost:8080`.

### تشغيل عميل LangChain4j

يوضح هذا المثال ما يلي:
- الاتصال بخادم حاسبة MCP عبر نقل Streamable HTTP (`http://localhost:8080/mcp`)
- استخدام LangChain4j لإنشاء روبوت دردشة يستفيد من عمليات الحاسبة
- التكامل مع نموذج منشور على Microsoft Foundry

يرسل العميل الاستعلامات النموذجية التالية لتوضيح الوظائف:
1. حساب مجموع عددين
2. إيجاد الجذر التربيعي لعدد
3. الحصول على معلومات المساعدة حول عمليات الحاسبة المتاحة

بعد تشغيل الخادم، افتح نافذة طرفية ثانية في دليل هذا المشروع، ثم
شغّل العميل. يوجد العميل ضمن مصادر الاختبار، لذا يحتاج إلى
مسار فئة الاختبار:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

في PowerShell، استخدم:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

تحقق من مخرجات وحدة التحكم لمعرفة كيفية استخدام النموذج لأدوات الحاسبة.
تعتمد الاستجابات على النموذج المنشور. يسجل العميل الطلبات
والاستجابات، لذا لا تشارك السجلات التي تحتوي على معلومات حساسة.

### إعداد نموذج Microsoft Foundry

يستخدم عميل LangChain4j نقطة النهاية المتوافقة مع Azure OpenAI v1 التي يتيحها
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` يجب أن يطابق الاسم المعيّن للنموذج عند نشره،
وقد يختلف عن اسم النموذج الأساسي.

## التبعيات

يتطلب المشروع التبعيات الأساسية التالية:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

يستخدم الخادم نقل Streamable HTTP بدءًا من `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## إنشاء المشروع

أنشئ المشروع باستخدام Maven:
```bash
./mvnw clean verify
```

في Windows، شغّل `.\mvnw.cmd clean verify`. تبدأ الاختبارات بمنفذ عشوائي للاتصال المحلي
وتستخدم MCP Java SDK 2.2.0 وLangChain4j 1.24.1 لاكتشاف جميع أدوات الحاسبة
واستدعائها.
لا حاجة إلى بيانات اعتماد سحابية. وتظل استدعاءات Microsoft Foundry المباشرة
خطوة منفصلة تتطلب بيانات اعتماد.

يرتبط الخادم بـ `127.0.0.1` ويتحقق من ترويسات Host وOrigin بمقارنتها بقوائم السماح للاتصال المحلي. ويحمل كل طلب نسخته وإمكاناته الخاصة.
يرتبط الخادم بـ

## تشغيل الخادم

### استخدم Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### استخدام MCP Inspector

يُعد MCP Inspector أداة مفيدة للتفاعل مع خدمات MCP. لاستخدامه مع خدمة الحاسبة هذه:

1. **ثبّت MCP Inspector وشغّله** في نافذة طرفية جديدة:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **افتح واجهة الويب** بالنقر على عنوان URL الذي يعرضه التطبيق (عادةً http://localhost:6274)

3. **اضبط الاتصال**:
   - عيّن نوع النقل على "Streamable HTTP"
   - عيّن عنوان URL إلى نقطة نهاية MCP للخادم قيد التشغيل: `http://127.0.0.1:8080/mcp`
   - انقر على "Connect"

4. **استخدم الأدوات**:
   - انقر على "List Tools" للاطلاع على عمليات الحاسبة المتاحة
   - اختر أداة وانقر على "Run Tool" لتنفيذ عملية

توضح لقطة الشاشة التاريخية التالية من Inspector v0.10.2 نتيجة `divide`
فقط. إن نقل SSE وعنوان URL فيها `/sse` ليسَا الإعداد الحالي الموضح أعلاه.

![Inspector بإصدار أقدم يعرض قسمة 1 على 2 بنتيجة ناجحة مقدارها 0.50.](../../../../../../translated_images/ar/tool.c75a0b2380efcf1a.webp)

لإجراء فحص حتمي لسطر الأوامر باستخدام البروتوكول الحالي، حدّد حقبة البروتوكول صراحةً:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

تعيد الأداة `5.00 + 3.00 = 8.00`. وإلا فإن أهداف Inspector المحددة يدويًا
تستخدم افتراضيًا حقبة البروتوكول الأقدم.

### استخدام Docker

يتضمن المشروع ملف Dockerfile للنشر ضمن حاوية:

1. **أنشئ صورة Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **شغّل حاوية Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

سيؤدي ذلك إلى:
- إنشاء صورة Docker متعددة المراحل باستخدام Maven 3.9.16 وEclipse Temurin 25
- إنشاء صورة حاوية محسّنة
- إتاحة الخدمة على المنفذ 8080
- بدء تشغيل خدمة حاسبة MCP داخل الحاوية

يمكنك الوصول إلى الخدمة على `http://localhost:8080` بعد تشغيل الحاوية.
`SERVER_ADDRESS` يتيح إعادة توجيه منافذ الحاوية؛ ويظل منفذ المضيف المنشور
محصورًا بالاتصال المحلي. راجع قوائم السماح والتفويض قبل أي نشر
خارج الجهاز المحلي. ويُعد تشغيل الحاوية منفصلًا عن اختبارات Maven.

## استكشاف الأخطاء وإصلاحها

### مشكلات الاتصال الشائعة بالنموذج

1. **أخطاء المصادقة**: تحقّق من أن `AZURE_OPENAI_API_KEY` ينتمي إلى
   المورد الذي حدّده `AZURE_OPENAI_ENDPOINT`.
2. **تعذّر العثور على عملية النشر**: تحقّق من أن `AZURE_OPENAI_DEPLOYMENT` يطابق تمامًا
   اسم النشر في Microsoft Foundry.
3. **تقييد المعدل**: راجع حصة النشر وأعِد المحاولة بعد الفترة الزمنية
   التي تعيدها الخدمة.
4. **رفض الاتصال بالحاسبة**: تأكد من تشغيل الخادم على المنفذ
   8080. يستخدم عميل LangChain4j `localhost`، بينما يستمع الخادم على المنفذ
   للاتصال المحلي عبر IPv4 (`127.0.0.1`). إذا كان `localhost` يُحل إلى IPv6 على
   جهازك، فاضبط Java لتفضيل IPv4 قبل بدء عميل Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   في صدفة POSIX، استخدم
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` بدلًا من ذلك.

لمزيد من المساعدة، راجع
[وثائق LangChain4j](https://github.com/langchain4j/langchain4j) و
[وثائق Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## تحقق من فهمك

هل يتطلب اجتياز اختبار محلي نشر نموذج فعليًا؟ لا. تستخدم اختبارات Maven
بيانات اختبار محلية؛ أما استدعاءات النموذج الفعلية فتحتاج إلى بيانات اعتماد ونشر منفصلين.

## الملخص

تعرض الحاسبة أدوات حسابية عبر نقل Streamable HTTP محلي. وتختبر
الاختبارات دون اتصال خدمة MCP بصورة منفصلة عن عميل النموذج الاختياري.

## الخطوات التالية

تابع إلى [عميلك الأول](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
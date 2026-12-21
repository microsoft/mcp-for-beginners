# خدمة MCP للحاسبة الأساسية

> [!NOTE]
> يستهدف هذا الدرس [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> ويستخدم Spring Boot 4.1.2 وSpring AI 2.1.0 وMCP Java SDK 2.2.0 وJava 25 LTS.
> يقدّم `MODERN` طلبات POST مستقلة على `/mcp`.

توفر هذه الخدمة عمليات حاسبة أساسية عبر بروتوكول سياق النموذج (‏MCP) باستخدام Spring Boot ونقل WebFlux Streamable HTTP. صُممت لتكون مثالًا بسيطًا للمبتدئين الذين يتعلمون تطبيقات MCP.

## ما ستتعلمه

إنشاء خادم HTTP محلي، واكتشاف أدوات الحاسبة أو استدعاؤها.

لمزيد من المعلومات، راجع [مبتدئ خادم MCP](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) الوثائق المرجعية.


## استخدام الخدمة

تعرض الخدمة الأدوات التالية عبر بروتوكول MCP:

- `add(a, b)`: جمع عددين
- `subtract(a, b)`: طرح العدد الثاني من الأول
- `multiply(a, b)`: ضرب عددين
- `divide(a, b)`: قسمة العدد الأول على الثاني (مع التحقق من القسمة على الصفر)
- `power(base, exponent)`: حساب أس عدد
- `squareRoot(number)`: حساب الجذر التربيعي (مع التحقق من الأعداد السالبة)
- `modulus(a, b)`: حساب باقي القسمة
- `absolute(number)`: حساب القيمة المطلقة
- `help()`: عرض عمليات الحاسبة المتاحة

## المتطلبات الأساسية

- Java 25 LTS (‏JDK)، مثل [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). يحمّل غلاف Maven المضمّن Maven 3.9.16.
- [‏Node.js 26.14.0 LTS](https://nodejs.org/) من أجل `npx`، لاختبار الخادم
  باستخدام MCP Inspector.

نفّذ الأوامر أدناه من هذا المجلد.

## التبعيات

يتطلب المشروع التبعيات الأساسية التالية:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

يُحدَّد النقل في `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

يرتبط الخادم على `127.0.0.1`. ولا يسمح مدقّق ترويسة SDK إلا بقيم
‏Host وOrigin المحلية. ولا يتطلب جلسة أو
مصافحة تهيئة: يحمل كل طلب نسخته وإمكاناته.
لا يصادق هذا المثال المحلي على هوية المستدعين؛ فلا تعرضه للعامة.

## إنشاء المشروع

أنشئ المشروع باستخدام غلاف Maven:

```bash
./mvnw clean verify
```

في Windows استخدم `.\mvnw.cmd clean verify`. تبدأ الاختبارات على منفذ محلي عشوائي،
وتستخدم عميل SDK الرسمي لاكتشاف الأدوات التسع واستدعائها، وتتحقق من
أنواع النتائج على مستوى السلك وسياسة التخزين المؤقت وعدم تطابق الإصدار ورفض Origin.

## تشغيل الخادم

### استخدم Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

يستمع الخادم على `127.0.0.1:8080`. اتركه قيد التشغيل أثناء اختباره،
لأن Inspector يتصل به عبر HTTP. تحقّق منه باستخدام
`curl http://127.0.0.1:8080/health`؛ تتضمن الاستجابة `"status":"UP"`.

### استخدام MCP Inspector

‏MCP Inspector أداة مفيدة للتفاعل مع خدمات MCP. لاستخدامها مع خدمة الحاسبة هذه:

1. **ثبّت MCP Inspector وشغّله** في نافذة طرفية جديدة:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **افتح واجهة الويب** بالنقر على عنوان URL الذي يعرضه التطبيق (عادةً http://localhost:6274)

3. **اضبط الاتصال**:
   - عيّن نوع النقل إلى "Streamable HTTP"
   - عيّن عنوان URL إلى نقطة نهاية MCP للخادم قيد التشغيل:
     `http://127.0.0.1:8080/mcp`
   - انقر على "Connect"

4. **استخدم الأدوات**:
   - انقر على "List Tools" لعرض عمليات الحاسبة المتاحة
   - حدّد أداة وانقر على "Run Tool" لتنفيذ عملية

توضح هذه الصورة التاريخية من Inspector 0.10.2 استدعاء أداة. وهي تعرض نقل HTTP+SSE
المهجور، وليس إعدادات الاتصال الحالية الواردة أعلاه.

![لقطة سابقة من Inspector تعرض مدخلات القسمة ونتيجة ناجحة مقدارها 0.50.](../../../../../../translated_images/ar/tool.40e180a7b0d0fe20.webp)

### استخدام MCP Inspector في وضع CLI

أثناء تشغيل الخادم، يمكنك أيضًا اختباره من سطر الأوامر:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

نص النتيجة `add` هو `5.00 + 3.00 = 8.00`. وقد تختلف الحقول الأخرى في مخرجات
Inspector.

مرّر `--protocol-era modern` صراحةً: وإلا فستستخدم أهداف Inspector المؤقتة
الإعدادات الافتراضية لعصر البروتوكول الأقدم. يطبّع Inspector مخرجات CLI؛ أما
استجابة الخادم الخام فتتضمن أيضًا `resultType: "complete"`، وهو ما تغطيه
اختبارات السلك الآلية.

## استكشاف الأخطاء وإصلاحها

إذا تعذّر على العميل الاتصال، فتحقق من أن الخادم يعمل على المنفذ 8080.
إذا لم تكن حزمة Inspector المثبّتة متاحة في سجل npm لديك، فاستخدم
[تعليمات البناء من المصدر](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
كخيار بديل يقتصر على CLI.

## تحقّق من فهمك

لماذا يجب إبقاء خادم Java قيد التشغيل عند استخدام Inspector؟ يتصل Inspector
بنقطة نهاية HTTP الحالية للخادم بدلًا من تشغيل الخادم.

## الملخص

يعرض الخادم المحلي أدوات الحاسبة عبر Streamable HTTP.

## الخطوات التالية

تابع إلى [أول عميل لك](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# بنیادی کیلکولیٹر MCP سروس

> [!NOTE]
> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS استعمال کریں (Temurin 25.0.5.1+2)، Maven 3.9.16، Spring Boot 4.1.2،
> Spring AI 2.1.0، MCP Java SDK 2.2.0 اور LangChain4j 1.24.1۔
> یہ `MODERN` ٹرانسپورٹ پر آزاد POST درخواستیں پیش کرتی ہے `/mcp`.

یہ سروس Model Context Protocol کے ذریعے کیلکولیٹر کے بنیادی آپریشن فراہم کرتی ہے (MCP) اور Streamable HTTP ٹرانسپورٹ کے لیے Spring Boot استعمال کرتی ہے۔ یہ MCP کی تنصیبات سیکھنے والے نوآموز افراد کے لیے ایک سادہ مثال کے طور پر بنائی گئی ہے۔

مزید معلومات کے لیے دیکھیں [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) حوالہ جاتی دستاویزات۔

## آپ کیا سیکھیں گے

مقامی کیلکولیٹر سرور بنائیں، اس کے ٹولز دریافت کریں، اور فرق سمجھیں
آف لائن پروٹوکول ٹیسٹ اور ماڈل پر مبنی کلائنٹ کے درمیان۔

## ضروریات

مطالعہ کریں [پہلے سرور کا سبق](../../../01-first-server/README.md) اور
Java 25 انسٹال کریں۔ شامل Maven wrapper ضرورت پڑنے پر Maven ڈاؤن لوڈ کرتا ہے۔
Inspector کے لیے Node.js 26.14.0 درکار ہے؛ اختیاری ماڈل کلائنٹ کے لیے یہ بھی درکار ہے
Microsoft Foundry کی تعیناتی اور اسناد۔

## جائزہ

یہ سروس درج ذیل خصوصیات دکھاتی ہے:
- Streamable HTTP ٹرانسپورٹ کی معاونت (`/mcp` اینڈپوائنٹ)
- Spring AI کی مدد سے خودکار ٹول رجسٹریشن `@Tool` تشریح
- کیلکولیٹر کے بنیادی افعال:
  - جمع، تفریق، ضرب، تقسیم
  - قوت کا حساب اور جذر
  - ماڈیولس (باقی) اور مطلق قدر
  - آپریشنز کی وضاحت کے لیے مدد کا فنکشن

## سروس استعمال کریں

یہ سروس MCP پروٹوکول کے ذریعے درج ذیل API اینڈپوائنٹس فراہم کرتی ہے:

- `add(a, b)`دو اعداد کو جمع کریں
- `subtract(a, b)`دوسرے عدد کو پہلے عدد سے منہا کریں
- `multiply(a, b)`دو اعداد کو ضرب دیں
- `divide(a, b)`پہلے عدد کو دوسرے عدد سے تقسیم کریں (صفر کی جانچ کے ساتھ)
- `power(base, exponent)`کسی عدد کی قوت معلوم کریں
- `squareRoot(number)`کسی عدد کا جذر معلوم کریں (منفی عدد کی جانچ کے ساتھ)
- `modulus(a, b)`تقسیم کا باقی معلوم کریں
- `absolute(number)`مطلق قدر معلوم کریں
- `help()`دستیاب آپریشنز کے بارے میں معلومات حاصل کریں

## کلائنٹ کی جانچ

ایک سادہ ٹیسٹ کلائنٹ شامل ہے `com.microsoft.mcp.sample.client` پیکیج میں۔ `SDKClient` کلاس کیلکولیٹر سروس کے دستیاب آپریشنز دکھاتی ہے۔

## LangChain4j کلائنٹ استعمال کریں

اس پروجیکٹ میں LangChain4j کی مثال پر مبنی کلائنٹ شامل ہے
`com.microsoft.mcp.sample.client.LangChain4jClient` جو دکھاتا ہے کہ کیسے
کیلکولیٹر سروس کو Microsoft Foundry ماڈل کے ساتھ مربوط کیا جائے۔

### ضروریات

1. Microsoft Foundry resource بنائیں اور کوئی فعال ماڈل تعینات کریں، مثلاً
   `gpt-5.1`.
2. ماڈل کا اینڈپوائنٹ، API key اور deployment name سیٹ کریں:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell میں یہ استعمال کریں:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. جانچیں
   [Microsoft Foundry ماڈل کی ریٹائرمنٹ کا شیڈول](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   تعیناتی منتخب کرنے سے پہلے۔
4. یقینی بنائیں کہ کیلکولیٹر سرور اس پتے پر چل رہا ہے `localhost:8080`.

### LangChain4j کلائنٹ چلائیں

یہ مثال درج ذیل باتیں دکھاتی ہے:
- Streamable HTTP ٹرانسپورٹ کے ذریعے کیلکولیٹر MCP سرور سے جڑنا (`http://localhost:8080/mcp`)
- کیلکولیٹر آپریشنز سے فائدہ اٹھانے والا چیٹ بوٹ بنانے کے لیے LangChain4j استعمال کرنا
- تعینات کردہ Microsoft Foundry ماڈل کے ساتھ انضمام

کلائنٹ فعالیت دکھانے کے لیے درج ذیل نمونہ سوالات بھیجتا ہے:
1. دو اعداد کا مجموعہ معلوم کرنا
2. کسی عدد کا جذر معلوم کرنا
3. کیلکولیٹر کے دستیاب آپریشنز کے بارے میں مدد کی معلومات حاصل کرنا

سرور چلنے کے بعد، اس پروجیکٹ ڈائریکٹری میں دوسرا ٹرمینل کھولیں اور
کلائنٹ چلائیں۔ کلائنٹ ٹیسٹ سورسز میں ہے، اس لیے اسے ٹیسٹ
کلاس پاتھ درکار ہے:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell میں یہ استعمال کریں:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

ماڈل کیلکولیٹر ٹولز کیسے استعمال کرتا ہے، یہ دیکھنے کے لیے کنسول آؤٹ پٹ دیکھیں۔
جوابات تعینات کردہ ماڈل پر منحصر ہوتے ہیں۔ کلائنٹ درخواستیں اور
جوابات لاگ کرتا ہے، اس لیے حساس معلومات والے لاگز شیئر نہ کریں۔

### Microsoft Foundry ماڈل کی تشکیل

LangChain4j کلائنٹ Microsoft Foundry کے فراہم کردہ Azure OpenAI v1 سے مطابقت رکھنے والا اینڈپوائنٹ استعمال کرتا ہے:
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

`AZURE_OPENAI_DEPLOYMENT` اس نام سے مطابقت رکھنا چاہیے جو ماڈل کو تفویض کیا گیا تھا
تعیناتی کے وقت؛ یہ بنیادی ماڈل کے نام سے مختلف ہو سکتا ہے۔

## انحصارات

اس پروجیکٹ کے لیے درج ذیل اہم انحصارات درکار ہیں:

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

سرور Streamable HTTP ٹرانسپورٹ پر منتقل ہوتا ہے `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## پروجیکٹ بنائیں

Maven کے ذریعے پروجیکٹ بنائیں:
```bash
./mvnw clean verify
```

Windows پر چلائیں `.\mvnw.cmd clean verify`۔ ٹیسٹ ایک بے ترتیب loopback
پورٹ استعمال کرتے ہیں اور MCP Java SDK 2.2.0 اور LangChain4j 1.24.1 کے ذریعے
کیلکولیٹر کے ہر ٹول کو دریافت کرتے اور چلاتے ہیں۔
کلاؤڈ اسناد درکار نہیں۔ Microsoft Foundry کو براہِ راست کال کرنا ایک
الگ مرحلہ ہے جس کے لیے اسناد درکار ہوتی ہیں۔

سرور کو باندھتا ہے `127.0.0.1` اور Host اور Origin ہیڈرز کی جانچ loopback کی منظور شدہ فہرستوں سے کرتا ہے۔ ہر درخواست اپنا ورژن اور صلاحیتیں ساتھ لے کر آتی ہے۔
ہر درخواست اپنی ورژن اور صلاحیتیں ساتھ لے کر آتی ہے۔

## سرور چلائیں

### Java استعمال کریں

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector استعمال کریں

MCP Inspector، MCP سروسز کے ساتھ تعامل کے لیے ایک مفید ٹول ہے۔ اسے اس کیلکولیٹر سروس کے ساتھ استعمال کرنے کے لیے:

1. **MCP Inspector انسٹال کریں اور چلائیں** ایک نئی ٹرمینل ونڈو میں:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ویب UI تک رسائی حاصل کریں** ایپ کے دکھائے ہوئے URL پر کلک کرکے (عموماً http://localhost:6274)

3. **کنکشن ترتیب دیں**:
   - ٹرانسپورٹ کی قسم "Streamable HTTP" پر سیٹ کریں
   - URL کو اپنے چلتے ہوئے سرور کے MCP اینڈپوائنٹ پر سیٹ کریں: `http://127.0.0.1:8080/mcp`
   - "Connect" پر کلک کریں

4. **ٹولز استعمال کریں**:
   - دستیاب کیلکولیٹر آپریشنز دیکھنے کے لیے "List Tools" پر کلک کریں
   - کوئی ٹول منتخب کریں اور آپریشن چلانے کے لیے "Run Tool" پر کلک کریں

Inspector v0.10.2 کا درج ذیل پرانا اسکرین شاٹ صرف ایک `divide`
نتیجہ دکھاتا ہے۔ اس کا SSE ٹرانسپورٹ اور `/sse` URL اوپر دی گئی موجودہ ترتیب نہیں ہے۔

![پرانا Inspector، جس میں 1 کو 2 سے تقسیم کرنے پر کامیاب نتیجہ 0.50 دکھایا گیا ہے۔](../../../../../../translated_images/ur/tool.c75a0b2380efcf1a.webp)

موجودہ پروٹوکول کی قابلِ تکرار CLI جانچ کے لیے پروٹوکول کا دور واضح طور پر فراہم کریں:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

یہ ٹول واپس کرتا ہے `5.00 + 3.00 = 8.00`۔ بصورتِ دیگر، Inspector کے عارضی اہداف
پرانے پروٹوکول دور کو بطورِ طے شدہ اختیار کرتے ہیں۔

### Docker استعمال کریں

اس پروجیکٹ میں کنٹینر کے اندر تعیناتی کے لیے Dockerfile شامل ہے:

1. **Docker امیج بنائیں**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker کنٹینر چلائیں**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

اس سے یہ ہوگا:
- Maven 3.9.16 اور Eclipse Temurin 25 کے ساتھ متعدد مراحل پر مشتمل Docker امیج بنے گی
- ایک بہتر کنٹینر امیج بنے گی
- سروس پورٹ 8080 پر دستیاب ہوگی
- کنٹینر کے اندر MCP کیلکولیٹر سروس شروع ہوگی

آپ سروس تک اس پتے پر رسائی حاصل کر سکتے ہیں `http://localhost:8080` جب کنٹینر چل رہا ہو۔
`SERVER_ADDRESS` کنٹینر کے پورٹ فارورڈنگ کی اجازت دیتا ہے؛ شائع کردہ میزبان پورٹ
صرف loopback تک محدود رہتا ہے۔ غیر مقامی تعیناتی سے پہلے منظور شدہ فہرستوں اور اجازتوں کا جائزہ لیں۔
کنٹینر میں اجرا Maven ٹیسٹس سے الگ ہے۔

## مسائل کا ازالہ

### ماڈل کنکشن کے عام مسائل

1. **توثیق کی خرابیاں**: تصدیق کریں کہ `AZURE_OPENAI_API_KEY` اس سے تعلق رکھتا ہے
   وہ resource جس کی شناخت اس سے ہوتی ہے `AZURE_OPENAI_ENDPOINT`.
2. **تعیناتی نہیں ملی**: تصدیق کریں کہ `AZURE_OPENAI_DEPLOYMENT` بالکل مطابقت رکھتا ہے
   Microsoft Foundry میں تعیناتی کے نام سے۔
3. **شرح کی حد**: تعیناتی کے کوٹے کا جائزہ لیں اور اس وقفے کے بعد دوبارہ کوشش کریں
   جو سروس نے واپس کیا ہے۔
4. **کیلکولیٹر کنکشن مسترد ہوا**: تصدیق کریں کہ سرور اس پورٹ پر چل رہا ہے
   8080. LangChain4j کلائنٹ استعمال کرتا ہے `localhost`، جبکہ سرور اس پر سنتا ہے
   IPv4 loopback (`127.0.0.1`)۔ اگر `localhost` آپ کی مشین پر IPv6 پر resolve ہوتا ہے تو Maven کلائنٹ شروع کرنے سے پہلے Java کو IPv4 کو ترجیح دینے کے لیے ترتیب دیں:
   اپنی مشین پر، Maven کلائنٹ شروع کرنے سے پہلے Java کو IPv4 کو ترجیح دینے کے لیے ترتیب دیں:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX shell میں یہ استعمال کریں
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` اس کے بجائے۔

مزید مدد کے لیے دیکھیں
[LangChain4j دستاویزات](https://github.com/langchain4j/langchain4j) اور
[Microsoft Foundry دستاویزات](https://learn.microsoft.com/azure/ai-foundry/).

## اپنی سمجھ کا جائزہ لیں

کیا مقامی ٹیسٹ پاس ہونے کے لیے براہِ راست ماڈل کی تعیناتی درکار ہے؟ نہیں۔ Maven ٹیسٹس
مقامی fixtures استعمال کرتے ہیں؛ براہِ راست ماڈل کالز کے لیے الگ اسناد اور تعیناتی درکار ہے۔

## خلاصہ

کیلکولیٹر مقامی Streamable HTTP پر حسابی ٹولز فراہم کرتا ہے۔ آف لائن
ٹیسٹس اختیاری ماڈل کلائنٹ سے الگ MCP سروس کی جانچ کرتے ہیں۔

## اگلا مرحلہ

جاری رکھیں [اپنے پہلے کلائنٹ کے ساتھ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# سرویس MCP ماشین‌حساب پایه

> [!NOTE]
> این درس بر مشخصات زیر متمرکز است: [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> از Java 25 LTS استفاده کنید (Temurin 25.0.5.1+2)، Maven 3.9.16، Spring Boot 4.1.2،
> Spring AI 2.1.0، MCP Java SDK 2.2.0 و LangChain4j 1.24.1.
> این `MODERN` انتقال، درخواست‌های POST مستقل را در نشانی زیر پاسخ می‌دهد `/mcp`.

این سرویس، عملیات پایهٔ ماشین‌حساب را از طریق پروتکل (MCP) با استفاده از Spring Boot و انتقال HTTP جریانی WebFlux ارائه می‌دهد. این سرویس به‌عنوان نمونه‌ای ساده برای مبتدیانی طراحی شده است که با پیاده‌سازی‌های MCP آشنا می‌شوند.

برای اطلاعات بیشتر، به [راهنمای مرجع راه‌انداز سرور MCP](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) مراجعه کنید.

## آنچه یاد خواهید گرفت

یک سرور ماشین‌حساب محلی بسازید، ابزارهای آن را پیدا کنید و تفاوت میان یک
آزمون آفلاین پروتکل و یک کلاینت متکی به مدل را تشخیص دهید.

## پیش‌نیازها

مرور کنید [درس نخستین سرور](../../../01-first-server/README.md) و
Java 25 را نصب کنید. در صورت نیاز، پوشه‌بندی Maven ارائه‌شده Maven را دانلود می‌کند.
Inspector به Node.js 26.14.0 نیاز دارد؛ کلاینت مدل اختیاری نیز به یک
استقرار Microsoft Foundry و اطلاعات احراز هویت نیاز دارد.

## نمای کلی

این سرویس موارد زیر را نمایش می‌دهد:
- پشتیبانی از انتقال Streamable HTTP (`/mcp` نقطهٔ پایانی)
- ثبت خودکار ابزارها با استفاده از `@Tool` حاشیه‌نویسی‌های Spring AI
- توابع پایهٔ ماشین‌حساب:
  - جمع، تفریق، ضرب و تقسیم
  - محاسبهٔ توان و جذر
  - باقی‌ماندهٔ تقسیم (باقی‌مانده) و قدر مطلق
  - تابع راهنما برای شرح عملیات

## استفاده از سرویس

این سرویس، نقطه‌های پایانی API زیر را از طریق پروتکل MCP ارائه می‌دهد:

- `add(a, b)`‏: جمع دو عدد
- `subtract(a, b)`‏: تفریق عدد دوم از عدد اول
- `multiply(a, b)`‏: ضرب دو عدد
- `divide(a, b)`‏: تقسیم عدد اول بر عدد دوم (با بررسی صفر بودن مقسوم‌علیه)
- `power(base, exponent)`‏: محاسبهٔ توان یک عدد
- `squareRoot(number)`‏: محاسبهٔ جذر یک عدد (با بررسی منفی بودن عدد)
- `modulus(a, b)`‏: محاسبهٔ باقی‌ماندهٔ تقسیم
- `absolute(number)`‏: محاسبهٔ قدر مطلق
- `help()`‏: دریافت اطلاعات دربارهٔ عملیات موجود

## کلاینت آزمون

یک کلاینت آزمون ساده در بستهٔ `com.microsoft.mcp.sample.client` گنجانده شده است. کلاس `SDKClient` عملیات موجود در سرویس ماشین‌حساب را نمایش می‌دهد.

## استفاده از کلاینت LangChain4j

این پروژه نمونه‌ای از کلاینت LangChain4j را در
`com.microsoft.mcp.sample.client.LangChain4jClient` دارد که نشان می‌دهد چگونه می‌توان
سرویس ماشین‌حساب را با یک مدل Microsoft Foundry یکپارچه کرد.

### پیش‌نیازها

1. یک منبع Microsoft Foundry ایجاد کنید و مدلی فعال مانند
   `gpt-5.1`.
2. نقطهٔ پایانی مدل، کلید API و نام استقرار را تنظیم کنید:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   در PowerShell، از این دستور استفاده کنید:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. برنامهٔ زمان‌بندی بازنشستگی مدل‌های
   [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   را پیش از انتخاب استقرار بررسی کنید.
4. مطمئن شوید سرور ماشین‌حساب روی `localhost:8080`.

### اجرای کلاینت LangChain4j

این نمونه موارد زیر را نمایش می‌دهد:
- اتصال به سرور MCP ماشین‌حساب از طریق انتقال Streamable HTTP (`http://localhost:8080/mcp`)
- استفاده از LangChain4j برای ساخت ربات گفت‌وگویی که از عملیات ماشین‌حساب بهره می‌گیرد
- یکپارچه‌سازی با مدل مستقرشدهٔ Microsoft Foundry

کلاینت برای نمایش عملکرد، پرس‌وجوهای نمونهٔ زیر را ارسال می‌کند:
1. محاسبهٔ مجموع دو عدد
2. یافتن جذر یک عدد
3. دریافت اطلاعات راهنما دربارهٔ عملیات ماشین‌حساب موجود

وقتی سرور در حال اجراست، یک ترمینال دوم در این پوشهٔ پروژه باز کنید و
کلاینت را اجرا کنید. کلاینت در منابع آزمون قرار دارد، بنابراین به مسیر کلاس آزمون
نیاز دارد:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

در PowerShell، از این دستور استفاده کنید:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

خروجی کنسول را بررسی کنید تا ببینید مدل چگونه از ابزارهای ماشین‌حساب استفاده می‌کند.
پاسخ‌ها به مدل مستقرشده بستگی دارند. کلاینت درخواست‌ها و
پاسخ‌ها را ثبت می‌کند؛ بنابراین گزارش‌های حاوی اطلاعات حساس را به اشتراک نگذارید.

### پیکربندی مدل Microsoft Foundry

کلاینت LangChain4j از نقطهٔ پایانی سازگار با Azure OpenAI v1 استفاده می‌کند که توسط
Microsoft Foundry ارائه می‌شود:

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

`AZURE_OPENAI_DEPLOYMENT` باید با نامی که هنگام استقرار به مدل اختصاص داده شده است مطابقت داشته باشد
؛ این نام ممکن است با نام مدل اصلی تفاوت داشته باشد.

## وابستگی‌ها

این پروژه به وابستگی‌های کلیدی زیر نیاز دارد:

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

سرور در `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## ساخت پروژه

پروژه را با Maven بسازید:
```bash
./mvnw clean verify
```

در Windows، اجرا کنید `.\mvnw.cmd clean verify`. آزمون‌ها یک درگاه تصادفی حلقهٔ محلی راه‌اندازی می‌کنند و از
MCP Java SDK 2.2.0 و LangChain4j 1.24.1 برای یافتن و فراخوانی
تمام ابزارهای ماشین‌حساب استفاده می‌کنند.
به اطلاعات احراز هویت ابری نیازی نیست. فراخوانی‌های زندهٔ Microsoft Foundry
مرحله‌ای جداگانه هستند که به اطلاعات احراز هویت نیاز دارد.

سرور به `127.0.0.1` متصل می‌شود و سرآیندهای Host و Origin را با فهرست‌های مجاز
حلقهٔ محلی اعتبارسنجی می‌کند. هر درخواست، نسخه و قابلیت‌های مختص به خود را دارد.

## اجرای سرور

### استفاده از Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### استفاده از MCP Inspector

MCP Inspector ابزاری مفید برای تعامل با سرویس‌های MCP است. برای استفاده از آن با این سرویس ماشین‌حساب:

1. **MCP Inspector را نصب و اجرا کنید** در پنجرهٔ ترمینال جدید:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **به رابط وب دسترسی پیدا کنید** و روی نشانی نمایش‌داده‌شده توسط برنامه کلیک کنید (که معمولاً http://localhost:6274)

3. **اتصال را پیکربندی کنید**:
   - نوع انتقال را روی «Streamable HTTP» تنظیم کنید
   - نشانی را روی نقطهٔ پایانی MCP سرور در حال اجرا تنظیم کنید: `http://127.0.0.1:8080/mcp`
   - روی «Connect» کلیک کنید

4. **از ابزارها استفاده کنید**:
   - روی «List Tools» کلیک کنید تا عملیات ماشین‌حساب موجود را ببینید
   - یک ابزار را انتخاب کنید و برای اجرای عملیات روی «Run Tool» کلیک کنید

تصویر صفحهٔ تاریخی زیر از Inspector v0.10.2، `divide`
فقط نتیجه را نشان می‌دهد. انتقال SSE و نشانی `/sse` آن، پیکربندی فعلی بالا نیست.

![نمای قدیمی Inspector که تقسیم 1 بر 2 را با نتیجهٔ موفق 0.50 نشان می‌دهد.](../../../../../../translated_images/fa/tool.c75a0b2380efcf1a.webp)

برای بررسی قطعی پروتکل فعلی از طریق CLI، دورهٔ پروتکل را صریحاً مشخص کنید:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

ابزار مقدار `5.00 + 3.00 = 8.00`را برمی‌گرداند. در غیر این صورت، مقصدهای موقت Inspector
به‌طور پیش‌فرض از دورهٔ قدیمی‌تر پروتکل استفاده می‌کنند.

### استفاده از Docker

این پروژه برای استقرار کانتینری، Dockerfile دارد:

1. **ساخت تصویر Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **اجرای کانتینر Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

این کار موارد زیر را انجام می‌دهد:
- ساخت یک تصویر Docker چندمرحله‌ای با Maven 3.9.16 و Eclipse Temurin 25
- ایجاد یک تصویر کانتینر بهینه‌شده
- ارائهٔ سرویس روی درگاه 8080
- راه‌اندازی سرویس ماشین‌حساب MCP درون کانتینر

پس از اجرای کانتینر می‌توانید از طریق `http://localhost:8080` به سرویس دسترسی پیدا کنید.
`SERVER_ADDRESS` انتقال درگاه کانتینر را ممکن می‌کند؛ درگاه منتشرشده روی میزبان
فقط برای حلقهٔ محلی قابل دسترسی می‌ماند. پیش از هرگونه استقرار غیرمحلی، فهرست‌های مجاز و مجوزدهی را بررسی کنید. اجرای کانتینر از آزمون‌های Maven جداست.
اجرای کانتینر از آزمون‌های Maven جداست.

## عیب‌یابی

### مشکلات رایج اتصال به مدل

1. **خطاهای احراز هویت**: تأیید کنید که `AZURE_OPENAI_API_KEY` به
   منبع مشخص‌شده با `AZURE_OPENAI_ENDPOINT`.
2. **استقرار پیدا نشد**: تأیید کنید که `AZURE_OPENAI_DEPLOYMENT` دقیقاً با
   نام استقرار در Microsoft Foundry مطابقت دارد.
3. **محدودیت نرخ**: سهمیهٔ استقرار را بررسی کنید و پس از بازهٔ زمانی
   اعلام‌شده توسط سرویس، دوباره تلاش کنید.
4. **اتصال به ماشین‌حساب رد شد**: تأیید کنید سرور روی درگاه
   8080. کلاینت LangChain4j از `localhost`استفاده می‌کند، درحالی‌که سرور روی
   حلقهٔ محلی IPv4 (`127.0.0.1`)گوش می‌دهد. اگر `localhost` در دستگاه شما به IPv6
   تبدیل می‌شود، پیش از اجرای کلاینت Maven، Java را طوری پیکربندی کنید که IPv4 را ترجیح دهد:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   در پوستهٔ POSIX، از
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` به‌جای آن استفاده کنید.

برای راهنمایی بیشتر، به مستندات
[LangChain4j](https://github.com/langchain4j/langchain4j) و
[Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## مراجعه کنید.

بررسی کنید که آموخته‌هایتان را: آیا موفقیت آزمون محلی به استقرار زندهٔ مدل نیاز دارد؟ خیر. آزمون‌های Maven
از نمونه‌های محلی استفاده می‌کنند؛ فراخوانی‌های زندهٔ مدل به اطلاعات احراز هویت جداگانه و یک استقرار نیاز دارند.

## خلاصه

ماشین‌حساب ابزارهای حسابی را از طریق HTTP جریانی محلی ارائه می‌دهد. آزمون‌های آفلاین
سرویس MCP را جدا از کلاینت مدل اختیاری آزمایش می‌کنند.

## گام بعدی

ادامه دهید و [نخستین کلاینت خود را بسازید](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
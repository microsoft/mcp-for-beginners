# سرویس MCP ماشین‌حساب پایه

> [!NOTE]
> این درس با هدف [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> از Spring Boot 4.1.2، Spring AI 2.1.0، MCP Java SDK 2.2.0 و Java 25 LTS استفاده می‌کند.
> این `MODERN` انتقال، درخواست‌های مستقل POST را در نشانی `/mcp`.

این سرویس عملیات پایهٔ ماشین‌حساب را از طریق پروتکل زمینهٔ مدل ارائه می‌دهد (MCP) و با Spring Boot و انتقال HTTP جریانیِ WebFlux کار می‌کند. این سرویس به‌عنوان نمونه‌ای ساده برای مبتدیانی طراحی شده است که در حال یادگیری پیاده‌سازی‌های MCP هستند.

## آنچه یاد می‌گیرید

یک سرور HTTP محلی بسازید و ابزارهای ماشین‌حساب آن را پیدا یا فراخوانی کنید.

برای اطلاعات بیشتر، به مستندات مرجع [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) مراجعه کنید.


## استفاده از سرویس

این سرویس ابزارهای زیر را از طریق پروتکل MCP ارائه می‌کند:

- `add(a, b)`: جمع کردن دو عدد
- `subtract(a, b)`: کم کردن عدد دوم از عدد اول
- `multiply(a, b)`: ضرب کردن دو عدد
- `divide(a, b)`: تقسیم عدد اول بر عدد دوم (با بررسی صفر)
- `power(base, exponent)`: محاسبهٔ توان یک عدد
- `squareRoot(number)`: محاسبهٔ جذر (با بررسی منفی بودن عدد)
- `modulus(a, b)`: محاسبهٔ باقیماندهٔ تقسیم
- `absolute(number)`: محاسبهٔ قدرمطلق
- `help()`: فهرست کردن عملیات‌های موجود ماشین‌حساب

## پیش‌نیازها

- Java 25 LTS (JDK)، برای مثال [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Maven wrapper ارائه‌شده، Maven 3.9.16 را دریافت می‌کند.
- [Node.js 26.14.0 LTS](https://nodejs.org/) برای `npx`، جهت آزمایش سرور
  با MCP Inspector.

دستورهای زیر را از این پوشه اجرا کنید.

## وابستگی‌ها

پروژه به وابستگی‌های کلیدی زیر نیاز دارد:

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

انتقال در `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

سرور به `127.0.0.1`متصل می‌شود. اعتبارسنج سربرگ SDK فقط مقادیر حلقهٔ محلی را برای
Host و Origin مجاز می‌داند. به نشست یا دست‌دهیِ آغازین نیاز ندارد
؛ هر درخواست نسخه و قابلیت‌های خود را همراه دارد.
این نمونهٔ محلی، فراخوانندگان را احراز هویت نمی‌کند؛ آن را به‌صورت عمومی در دسترس قرار ندهید.

## ساخت پروژه

پروژه را با استفاده از Maven wrapper بسازید:

```bash
./mvnw clean verify
```

در ویندوز از `.\mvnw.cmd clean verify`استفاده کنید. آزمون‌ها یک درگاه محلی تصادفی را راه‌اندازی می‌کنند،
از کلاینت رسمی SDK برای یافتن و فراخوانی هر ۹ ابزار استفاده می‌کنند و
انواع نتایج در سطح سیم، خط‌مشی حافظهٔ نهان، ناسازگاری نسخه و رد Origin را بررسی می‌کنند.

## اجرای سرور

### از Java استفاده کنید

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

سرور روی `127.0.0.1:8080`گوش می‌دهد. هنگام آزمایش، آن را در حال اجرا نگه دارید،
چون Inspector از طریق HTTP به آن متصل می‌شود. با
`curl http://127.0.0.1:8080/health`بررسی کنید؛ پاسخ شامل `"status":"UP"`.

### استفاده از MCP Inspector

MCP Inspector ابزاری کاربردی برای تعامل با سرویس‌های MCP است. برای استفاده از آن با این سرویس ماشین‌حساب:

1. **MCP Inspector را نصب و اجرا کنید** در پنجرهٔ ترمینال جدید:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **رابط وب را باز کنید** با کلیک روی نشانی اینترنتی‌ای که برنامه نمایش می‌دهد (که معمولاً http://localhost:6274)

3. **اتصال را پیکربندی کنید**:
   - نوع انتقال را روی «Streamable HTTP» تنظیم کنید
   - نشانی را روی نقطهٔ پایانی MCP سرورِ در حال اجرا تنظیم کنید:
     `http://127.0.0.1:8080/mcp`
   - روی «Connect» کلیک کنید

4. **از ابزارها استفاده کنید**:
   - روی «List Tools» کلیک کنید تا عملیات‌های موجود ماشین‌حساب را ببینید
   - ابزاری را انتخاب کنید و برای اجرای عملیات روی «Run Tool» کلیک کنید

این تصویر تاریخی از Inspector 0.10.2، فراخوانی یک ابزار را نشان می‌دهد. تصویر، انتقال HTTP+SSE
منسوخ‌شده را نشان می‌دهد، نه تنظیمات اتصال فعلیِ بالا.

![نمایی قدیمی از Inspector که ورودی‌های تقسیم و نتیجهٔ موفق 0.50 را نشان می‌دهد.](../../../../../../translated_images/fa/tool.40e180a7b0d0fe20.webp)

### استفاده از MCP Inspector در حالت CLI

وقتی سرور در حال اجراست، می‌توانید آن را از خط فرمان هم آزمایش کنید:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

متن نتیجهٔ `add` ، برابر است با `5.00 + 3.00 = 8.00`. ممکن است فیلدهای دیگر در خروجی
Inspector متفاوت باشند.

صریحاً مقدار `--protocol-era modern` را وارد کنید: هدف‌های موردی Inspector در غیر این صورت
به‌طور پیش‌فرض از دورهٔ پروتکلی قدیمی‌تر استفاده می‌کنند. Inspector خروجی CLI خود را یکسان‌سازی می‌کند؛
پاسخ خام سرور همچنین شامل `resultType: "complete"`است که در آزمون‌های خودکار سیم بررسی می‌شود.
آزمون‌های خودکار سیم.

## عیب‌یابی

اگر کلاینت نمی‌تواند متصل شود، بررسی کنید که سرور روی درگاه 8080 در حال اجرا باشد.
اگر بستهٔ ثابت‌شدهٔ Inspector در رجیستری npm شما موجود نیست، از
[دستورالعمل‌های ساخت از منبع](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
به‌عنوان جایگزینی که فقط CLI دارد استفاده کنید.

## درک خود را بیازمایید

چرا هنگام استفاده از Inspector باید سرور Java را در حال اجرا نگه داشت؟ Inspector به
نقطهٔ پایانی HTTP موجود سرور متصل می‌شود، نه اینکه سرور را راه‌اندازی کند.

## خلاصه

سرور محلی، ابزارهای ماشین‌حساب را از طریق Streamable HTTP ارائه می‌کند.

## گام بعدی

ادامه دهید و [اولین کلاینت خود را بسازید](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
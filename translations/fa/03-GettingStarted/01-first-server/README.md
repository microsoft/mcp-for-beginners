# شروع کار با MCP

این درس بر اساس [مشخصات MCP نسخه 2026-07-28 است](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** مبتدی. **برآورد زمان:** ۴۵ تا ۹۰ دقیقه، بدون احتساب راه‌اندازی.
**پیش‌نیاز:** [مفاهیم پایه](../../01-CoreConcepts/README.md) و آشنایی مقدماتی با
برنامه‌نویسی به زبان دلخواهتان.

**مسیر یادگیری:** [قبلی: مفاهیم پایه](../../01-CoreConcepts/README.md) |
[بعدی: ساخت کلاینت](../02-client/README.md).

به نخستین گام‌های خود با پروتکل زمینهٔ مدل (MCP)! خوش آمدید. چه با MCP تازه آشنا شده باشید و چه بخواهید درک خود را عمیق‌تر کنید، این راهنما مراحل ضروری راه‌اندازی و توسعه را به شما نشان می‌دهد. خواهید دید که MCP چگونه ادغام یکپارچهٔ مدل‌های هوش مصنوعی با برنامه‌ها را ممکن می‌کند و یاد می‌گیرید چگونه محیط خود را به‌سرعت برای ساخت و آزمایش راهکارهای مبتنی بر MCP آماده کنید.

> خلاصه؛ اگر برنامه‌های هوش مصنوعی می‌سازید، می‌دانید که می‌توانید ابزارها و منابع دیگری را به LLM خود اضافه کنید (مدل زبانی بزرگ)تا LLM دانش بیشتری داشته باشد. اما اگر آن ابزارها و منابع را روی یک سرور قرار دهید، هر کلاینتی می‌تواند از قابلیت‌های برنامه و سرور استفاده کند،/حتی بدون LLM.

## مرور کلی

این درس شما را در ساخت و آزمایش یک سرور پایهٔ MCP راهنمایی می‌کند. درس
بعدی، کلاینتی را معرفی می‌کند که به آن متصل می‌شود.

پروتکل زمینهٔ مدل (MCP) پروتکلی باز است که روش ارائهٔ زمینه به LLMها توسط برنامه‌ها را استاندارد می‌کند. MCP را مانند درگاه USB-C برای برنامه‌های هوش مصنوعی در نظر بگیرید؛ این پروتکل روشی استاندارد برای اتصال مدل‌های هوش مصنوعی به منابع داده و ابزارهای مختلف فراهم می‌کند.

## اهداف یادگیری

در پایان این درس، می‌توانید:

- محیط‌های توسعهٔ MCP را برای C#، Java، Python، TypeScript و Rust راه‌اندازی کنید
- یک سرور محلی MCP با ابزارها و منابع مختص هر زبان بسازید
- سرور را آزمایش کنید و مشکلات رایج راه‌اندازی را عیب‌یابی کنید

## راه‌اندازی محیط MCP

پیش از شروع کار با MCP، آماده‌سازی محیط توسعه و درک روند کار پایه اهمیت دارد. این بخش مراحل اولیهٔ راه‌اندازی را شرح می‌دهد تا شروعی بی‌دردسر با MCP داشته باشید.

### پیش‌نیازها

پیش از شروع توسعهٔ MCP، مطمئن شوید موارد زیر را دارید:

- **محیط توسعه**: برای زبان انتخابی شما (C#، Java، Python، TypeScript یا Rust)
- **IDE/ویرایشگر**: Visual Studio، Visual Studio Code، IntelliJ، Eclipse، PyCharm یا هر ویرایشگر کد مدرن دیگری
- **مدیران بسته**: NuGet، Maven/Gradle، pip، npm/yarn یا Cargo
- **کلیدهای API**: برای سرور محلی لازم نیست. نمونه‌هایی که با یک هوش مصنوعی تماس می‌گیرند
  ممکن است به کلید نیاز داشته باشند؛ هرگز آن را در مخزن کد ثبت نکنید.

## ساختار پایهٔ سرور MCP

یک سرور MCP معمولاً شامل موارد زیر است:

- **پیکربندی سرور**: تنظیم درگاه، احراز هویت و سایر گزینه‌ها
- **منابع**: داده‌ها و زمینه‌ای که در اختیار LLMها قرار می‌گیرد
- **ابزارها**: قابلیت‌هایی که مدل‌ها می‌توانند فراخوانی کنند
- **پرامپت‌ها**: قالب‌هایی برای تولید یا ساختاربندی متن

در این تمرین، سروری می‌سازید، ابزاری ثبت می‌کنید و آن را راه‌اندازی می‌کنید تا
درخواست‌ها را پردازش کند. نمونهٔ TypeScript همچنین یک منبع خوشامدگویی
و یک پرامپت بازبینی کد ثبت می‌کند.

### شکل یک درخواست و پاسخ

SDK پوشش JSON-RPC را برایتان می‌سازد، اما آشنایی با آن هنگام
خواندن گزارش‌ها یا ردگیری‌های Inspector مفید است. در اینجا یک `tools/call` درخواست برای
`add` ابزاری که می‌سازید، به‌همراه نتیجهٔ آن آمده است. ساختار با
رونوشت سیمیِ مشترک [دوره مطابقت دارد](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| فیلد | معنا |
| --- | --- |
| `jsonrpc`, `id` | قالب‌بندی JSON-RPC 2.0. پاسخ، شناسهٔ درخواست را تکرار می‌کند `id` تا کلاینت بتواند آن‌ها را تطبیق دهد. تلاش مجدد از شناسهٔ جدیدی استفاده می‌کند `id`. |
| `method`, `params.name`, `params.arguments` | کار موردنظر: فراخوانی `add` ابزار با این آرگومان‌ها. |
| `_meta` › `protocolVersion` | در هر درخواست الزامی است. سرور در صورت `-32022` پشتیبانی‌نکردن از نسخه، پاسخ می‌دهد. |
| `_meta` › `clientCapabilities` | در هر درخواست الزامی است، حتی اگر خالی باشد. سرورها نباید قابلیت‌ها را از درخواست‌های قبلی استنباط کنند. |
| `_meta` › `clientInfo` | اختیاری است. کلاینت‌ها بهتر است آن را ارسال کنند. این مقدار خوداظهاری و تأییدنشده است؛ بنابراین سرورها نباید از آن برای تصمیم‌های امنیتی استفاده کنند. اطلاعات اعتبارنامه باید در لایهٔ انتقال، مانند سرآیند HTTP، `Authorization` ارسال شود، نه در اینجا. |
| `result.resultType` | در نتایج نسخهٔ 2026-07-28 الزامی است. `complete` یعنی این پاسخ نهایی است. |
| `result.content` | خروجی ابزار. حتی فراخوانی ناموفق ابزار هم نتیجه‌ای دارد که شامل `isError: true`. |
| `result._meta` › `serverInfo` | اختیاری است. سرورها بهتر است آن را ارسال کنند؛ این مقدار مانند `clientInfo`. |

هیچ `initialize` مذاکرهٔ اولیه‌ای پیش از این درخواست وجود ندارد و شناسهٔ نشست هم در کار نیست: هر
درخواست نسخه و قابلیت‌های خودش را دارد. در HTTP، همین مقادیر
در سرآیندهای `Mcp-Method`, `Mcp-Name`و `MCP-Protocol-Version`
نیز تکرار می‌شوند که در بخش [جریان‌سازی HTTP](../06-http-streaming/README.md).
با آن‌ها آشنا می‌شوید. برای فهرست کامل فیلدهای هر درخواست، ببینید
[فیلدهای عمومی: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## آزمایش و اشکال‌زدایی

پیش از آزمایش سرور MCP، آشنایی با ابزارهای موجود و بهترین روش‌های اشکال‌زدایی اهمیت دارد. آزمایش مؤثر اطمینان می‌دهد سرور شما مطابق انتظار رفتار کند و کمک می‌کند مشکلات را سریع شناسایی و برطرف کنید. بخش بعدی روش‌های پیشنهادی برای اعتبارسنجی پیاده‌سازی MCP شما را شرح می‌دهد.

MCP ابزارهایی برای آزمایش و اشکال‌زدایی سرورهایتان فراهم می‌کند:

- **ابزار Inspector**, این رابط گرافیکی به شما امکان می‌دهد به سرور متصل شوید و ابزارها، پرامپت‌ها و منابع خود را آزمایش کنید.
- **curl**, همچنین می‌توانید با ابزار خط فرمانی مانند curl یا کلاینت‌های دیگری که قادر به ایجاد و اجرای فرمان‌های HTTP هستند، به سرور متصل شوید.

### استفاده از MCP Inspector

ابزار [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ابزاری دیداری برای آزمایش است که به شما کمک می‌کند:

1. **قابلیت‌های سرور را کشف کنید**: منابع، ابزارها و پرامپت‌های موجود را به‌طور خودکار شناسایی کنید
2. **اجرای ابزار را آزمایش کنید**: پارامترهای مختلف را امتحان کنید و پاسخ‌ها را بی‌درنگ ببینید
3. **فرادادهٔ سرور را مشاهده کنید**: اطلاعات، طرح‌واره‌ها و پیکربندی‌های سرور را بررسی کنید

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

این دستور را از راهکار [TypeScript](./solution/typescript/README.md).
ساخته‌شده اجرا کنید. در Inspector دورهٔ پروتکل مدرن را انتخاب کنید، سپس به سرور متصل شوید و
ابزارهای آن را فهرست کنید. اگر نسخهٔ 2.18.0 در رجیستری npm شما موجود نیست، ببینید
درس [Inspector](../13-mcp-inspector/README.md#installation) را برای
جایگزین نسخهٔ رسمی.

این تصویر قدیمی از Inspector 0.8.0 یک سرور stdio متصل را نشان می‌دهد:
نشانگر سبز **متصل** قابل مشاهده است. چیدمان و زبانه‌های آن مرجع
Inspector 2.18.0 نیستند.

![Inspector 0.8.0 در حال نمایش یک سرور stdio متصل با نشانگر سبز «متصل».](../../../../translated_images/fa/connected.73d1e042c24075d3.webp)

## مشکلات رایج راه‌اندازی و راه‌حل‌ها

| مشکل | راه‌حل احتمالی |
|-------|-------------------|
| اتصال رد شد | بررسی کنید سرور در حال اجرا باشد و درگاه درست باشد |
| خطاهای اجرای ابزار | اعتبارسنجی پارامترها و مدیریت خطا را بررسی کنید |
| خطاهای احراز هویت | اعتبار کلیدهای API و مجوزها را بررسی کنید |
| خطاهای اعتبارسنجی طرح‌واره | مطمئن شوید پارامترها با طرح‌وارهٔ تعریف‌شده مطابقت دارند |
| سرور راه‌اندازی نمی‌شود | تداخل درگاه یا وابستگی‌های مفقود را بررسی کنید |
| خطاهای CORS | سرآیندهای مناسب CORS را برای درخواست‌های میان‌مبدأ پیکربندی کنید |
| مشکلات احراز هویت | اعتبار توکن و مجوزها را بررسی کنید |

## توسعهٔ محلی

در توسعهٔ محلی، کلاینت می‌تواند سروری را به‌عنوان زیرفرایند راه‌اندازی کند و
پیام‌ها را از طریق ورودی و خروجی استاندارد (stdio)مبادله کند. راهکار
[TypeScript](./solution/typescript/README.md) نحوهٔ ساخت
و اجرای آن را توضیح می‌دهد. سرور منتظر پیام‌های MCP در stdin می‌ماند و درگاه HTTP باز نمی‌کند؛
سعی نکنید با نشانی مرورگر به آن متصل شوید.

## ساخت نخستین سرور MCP

در درس قبلی [مفاهیم پایه](../../01-CoreConcepts/README.md) را پوشش دادیم؛ حالا وقت آن است که دانسته‌ها را به کار بگیریم.

### سرور چه کارهایی می‌تواند انجام دهد

پیش از شروع کدنویسی، بیایید قابلیت‌های سرور را مرور کنیم:

برای نمونه، یک سرور MCP می‌تواند:

- به فایل‌ها و پایگاه‌های دادهٔ محلی دسترسی پیدا کند
- به APIهای راه دور متصل شود
- محاسبات انجام دهد
- با ابزارها و سرویس‌های دیگر ادغام شود
- رابط کاربری برای تعامل فراهم کند

حالا که می‌دانیم چه کارهایی می‌توانیم از آن بخواهیم، بیایید کدنویسی را شروع کنیم.

## تمرین: ساخت سرور

یک زبان را انتخاب کنید و در هر مرحله بخش مربوط به آن را دنبال کنید. برای ساخت سرور:

- SDK مربوط به MCP را نصب کنید.
- پروژه‌ای بسازید و ساختار آن را راه‌اندازی کنید.
- کد سرور را بنویسید.
- سرور را آزمایش کنید.

### -۱- ساخت پروژه

#### TypeScript

از راهکار ثبت‌شده در مخزن [TypeScript](solution/typescript/README.md)استفاده کنید یا یک پروژهٔ جدید ES module بسازید:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

برای Java، یک پروژهٔ Spring Boot بسازید:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

فایل zip را استخراج کنید:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

پیکربندی کامل زیر را به فایل *pom.xml* اضافه کنید:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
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

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

نمونهٔ ثبت‌شده در مخزن از Spring Boot 4.1.2، Spring AI 2.1.0، MCP Java SDK
2.2.0 و Java 25 استفاده می‌کند. نیازی به مخازن snapshot یا milestone نیست.

پروتکل مدرنِ مستقل را که در نشانی `/mcp`ارائه می‌شود، در
*src/main/resources/application.properties*. انتخاب کنید. به
انتقال پیش‌فرض تکیه نکنید و حالت قدیمی Streamable HTTP مبتنی بر نشست را جایگزین آن نکنید:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

برای سرور HTTP محلی، فایل ثبت‌شده در مخزن را کپی کنید
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
و در همان مسیر بسته در پروژه‌تان قرار دهید. این فایل سرآیندهای Host و Origin
را برای دسترسی loopback اعتبارسنجی می‌کند. سرور نمونه‌ای محلی است، نه یک
استقرار امن راه دور.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -۲- افزودن وابستگی‌ها

حالا که پروژه را ساخته‌اید، بیایید وابستگی‌ها را اضافه کنیم:

#### TypeScript

از Node.js 26.14.0 LTS استفاده کنید. SDK ماژولار را نصب کنید، نه بستهٔ یکپارچهٔ قدیمی را:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

در macOS یا Linux، محیط را با دستور `source venv/bin/activate`
فعال کنید.

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -۳- ساخت فایل‌های پروژه

#### TypeScript

بستهٔ [راهکار](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) شامل فایل قفل و اسکریپت‌های ساختِ بازتولیدپذیر است. از اسکریپت‌های آن برای `tsconfig.json`ایجاد، `src/index.ts`و ساخت استفاده کنید `npm run build`.

#### Python

فایلی با نام *server.py* در ویرایشگرتان ایجاد کنید.

#### .NET

بسته‌های NuGet موردنیاز را نصب کنید (این درس از SDK دات‌نت ۱۰ استفاده می‌کند):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

در پروژه‌های Java Spring Boot، ساختار پروژه به‌طور خودکار ایجاد می‌شود.

#### Rust

در Rust، یک فایل *src/main.rs* هنگام اجرای دستور به‌طور پیش‌فرض ساخته می‌شود `cargo init`. فایل را باز کنید و کد پیش‌فرض را حذف کنید.

### -۴- نوشتن کد سرور

#### TypeScript

سرور مدرن و نقطهٔ ورود سرویس‌دهی را وارد کنید. ثبت‌ها را در یک کارخانه قرار دهید؛ نقطهٔ ورود سرویس‌دهی، کشف، فرادادهٔ هر درخواست و فیلدهای نتیجهٔ روی سیم را اضافه می‌کند.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

برای Java، مؤلفه‌های اصلی سرور را ایجاد کنید. ابتدا کلاس برنامهٔ اصلی را ویرایش کنید:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

سرویس ماشین‌حساب را ایجاد کنید *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>مؤلفه‌های تشخیصی اختیاری Java</summary>

این موارد افزوده‌شده، سرور را
برای محیط عملیاتی ایمن نمی‌کنند؛ استقرار راه دور به کنترل‌های بیشتری نیاز دارد.

پیکربندی راه‌اندازی ایجاد کنید *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

کنترل‌کنندهٔ سلامت ایجاد کنید *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

مدیریت‌کنندهٔ استثنا ایجاد کنید *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

بنر سفارشی ایجاد کنید *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

کد زیر را در بالای فایل *src/main.rs* قرار دهید. این کار کتابخانه‌ها و ماژول‌های لازم برای سرور MCP شما را وارد می‌کند.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

سرور ماشین‌حساب ساده خواهد بود و می‌تواند دو عدد را با هم جمع کند. بیایید ساختاری برای نمایش درخواست ماشین‌حساب تعریف کنیم.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

سپس ساختاری برای نمایش سرور ماشین‌حساب ایجاد کنید. این ساختار مسیریاب ابزارها را نگه می‌دارد؛ مسیریابی که برای ثبت ابزارها به کار می‌رود.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

اکنون می‌توانیم `Calculator` ساختار را پیاده‌سازی کنیم تا نمونه‌ای تازه از سرور ایجاد شود، و گردانندهٔ سرور را برای ارائهٔ اطلاعات سرور پیاده‌سازی کنیم.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

در نهایت، باید تابع main را برای راه‌اندازی سرور پیاده‌سازی کنیم. این تابع نمونه‌ای از ساختار `Calculator` را ایجاد می‌کند و آن را از طریق ورودی استاندارد ارائه می‌دهد/و خروجی.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

اکنون سرور برای ارائهٔ اطلاعات پایه دربارهٔ خودش آماده است. در ادامه، ابزاری برای انجام جمع اضافه می‌کنیم.

### -۵- افزودن ابزار و منبع

با افزودن کد زیر، یک ابزار و یک منبع اضافه کنید:

#### TypeScript

درون factory، ابزاری با طرح‌وارهٔ کامل و یک الگوی منبع ثبت کنید:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

نتایج ابزار شامل `content`هستند؛ نتایج منبع شامل `contents`هستند. SDK، `resultType: "complete"` را در مرز ارتباطی اضافه می‌کند.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

در کد بالا، ما:

- ابزاری تعریف کردیم `add` که پارامترهایی می‌گیرد `a` و `b`که هر دو عدد صحیح هستند.
- منبعی با نام `greeting` ایجاد کردیم که پارامتری می‌گیرد `name`.

#### .NET

این کد را به فایل Program.cs خود اضافه کنید:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

ابزارها در مرحلهٔ قبل ایجاد شده‌اند.

#### Rust

یک ابزار جدید درون بلوک `impl Calculator` اضافه کنید:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -۶- کد نهایی

بیایید آخرین کد موردنیاز برای راه‌اندازی سرور را اضافه کنیم:

#### TypeScript

به‌جای سیم‌کشی دستی یک اتصال قدیمی، factory را ارائه کنید. کامل `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

یک فایل Program.cs با محتوای زیر ایجاد کنید:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

کلاس کامل برنامهٔ اصلی شما باید به این شکل باشد:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

کد نهایی سرور Rust باید به این شکل باشد:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -۷- آزمایش سرور

سرور را با دستور زیر راه‌اندازی کنید:

#### TypeScript

پیش از اتصال یک کلاینت، آن را بسازید:

```sh
npm run build
```

`npm start` منتظر پیام‌های JSON-RPC در stdin می‌ماند. کلاینت یا Inspector معمولاً این فرایند را خودش راه‌اندازی می‌کند.

#### Python

```sh
mcp run server.py
```

سرور از طریق stdio منتظر اتصال کلاینت می‌ماند. پیش از راه‌اندازی
Inspector، که فرایند سرور خودش را اجرا می‌کند، آن را با Ctrl+C متوقف کنید.

#### .NET

از پوشهٔ پروژه:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

برای قالب‌بندی و اجرای سرور، دستورهای زیر را اجرا کنید:

```sh
cargo fmt
cargo run
```

### -۸- اجرا با استفاده از Inspector

Inspector ابزار بسیار خوبی است که می‌تواند سرور شما را راه‌اندازی کند و امکان تعامل با آن را برای آزمایش عملکردش فراهم می‌کند. بیایید آن را راه‌اندازی کنیم:

> [!NOTE]
> ممکن است مقدار فیلد «command» متفاوت باشد، زیرا این فیلد شامل دستور اجرای سرور با محیط اجرای خاص شماست/

#### TypeScript

Inspector نسخهٔ 2.18.0 را با قابلیت کشف مدرن فعال اجرا کنید:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

دورهٔ پروتکل **مدرن** را در رابط کاربری Inspector نیز انتخاب کنید. کلاینت باید `2026-07-28`را مشخص کند؛ مقدار پیش‌فرض کلاینت SDK قدیمی است.

#### Python

از پوشه‌ای که `server.py`در آن قرار دارد، Inspector تثبیت‌شده را اجرا کنید:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

اگر از ابزار یا محیط توسعه‌ای استفاده می‌کنید که امکان پیکربندی دستورها و آرگومان‌های اجرای اسکریپت‌ها را می‌دهد، 
حتماً مقدار `python` را در فیلد `Command` قرار دهید و `server.py` را به‌عنوان `Arguments`تنظیم کنید. این کار اجرای درست اسکریپت را تضمین می‌کند.

#### .NET

از پوشهٔ پروژه:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

مطمئن شوید سرور ماشین‌حساب در حال اجراست، سپس Inspector را راه‌اندازی کنید:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

در رابط وب Inspector:

1. «Streamable HTTP» را به‌عنوان نوع انتقال انتخاب کنید
2. نشانی را این‌گونه تنظیم کنید: `http://127.0.0.1:8080/mcp`
3. روی «Connect» کلیک کنید

تصویر قدیمی Inspector نسخهٔ 0.10.2 در ادامه، نتیجهٔ یک ابزار را نشان می‌دهد. این تصویر
از انتقال منسوخ‌شدهٔ HTTP+SSE استفاده می‌کند، نه پیکربندی فعلی Java که در بالا آمده است.

![Inspector نسخهٔ 0.10.2 که نتیجهٔ تقسیم را با HTTP+SSE قدیمی نشان می‌دهد.](../../../../translated_images/fa/tool.163d33e3ee307e20.webp)

در ادامه، با سرور تعامل کنید.

دو تصویر بعدی Inspector نسخهٔ 0.8.0 را با سرور stdio متفاوتی نشان می‌دهند.
این تصاویر فقط وضعیت اتصال را نمایش می‌دهند، نه پیکربندی Java یا
چیدمان فعلی Inspector را.

![Inspector نسخهٔ 0.8.0 که سرور stdio قطع‌شده و دکمهٔ Connect را نشان می‌دهد.](../../../../translated_images/fa/connect.141db0b2bd05f096.webp)

1. به سرور متصل شوید. تصویر قدیمی زیر، نشانگر سبز
   **متصل** را نشان می‌دهد.

   ![Inspector نسخهٔ 0.8.0 که سرور stdio متصل‌شده و نشانگر سبز Connected را نشان می‌دهد.](../../../../translated_images/fa/connected.73d1e042c24075d3.webp)

1. انتخاب کنید **ابزارها**, تا فهرست ابزارها نمایش داده شود؛ سپس `add`را انتخاب کنید و مقادیر پارامترها را وارد کنید.

   تصویر قدیمی stdio در زیر، یک نتیجهٔ `add` را نشان می‌دهد:

   ![Inspector نسخهٔ 0.8.0 که ورودی‌های جمع ۷ و ۹ و نتیجهٔ ۱۶ را نشان می‌دهد.](../../../../translated_images/fa/ran-tool.a5a6ee878c1369ec.webp)

تبریک! موفق شدید نخستین سرور خود را ایجاد و اجرا کنید!

#### Rust

برای اجرای سرور Rust با رابط خط فرمان MCP Inspector، از دستور زیر استفاده کنید:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDKهای رسمی

MCP برای چندین زبان، SDKهای رسمی ارائه می‌کند:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - با همکاری Microsoft نگهداری می‌شود
- [SDK زبان Java](https://github.com/modelcontextprotocol/java-sdk) - با همکاری Spring AI نگهداری می‌شود
- [SDK زبان TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - پیاده‌سازی رسمی TypeScript
- [SDK زبان Python](https://github.com/modelcontextprotocol/python-sdk) - پیاده‌سازی رسمی Python
- [SDK زبان Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - پیاده‌سازی رسمی Kotlin
- [SDK زبان Swift](https://github.com/modelcontextprotocol/swift-sdk) - با همکاری Loopwork AI نگهداری می‌شود
- [SDK زبان Rust](https://github.com/modelcontextprotocol/rust-sdk) - پیاده‌سازی رسمی Rust

## نکات کلیدی

- راه‌اندازی محیط توسعهٔ MCP با SDKهای ویژهٔ هر زبان ساده است
- ساخت سرورهای MCP شامل ایجاد و ثبت ابزارها با طرح‌واره‌های روشن است
- آزمایش و اشکال‌زدایی برای پیاده‌سازی‌های قابل‌اعتماد MCP ضروری‌اند

## درک خود را بسنجید

وقتی کلاینتی یک ابزار سرور را فراخوانی می‌کند چه اتفاقی می‌افتد؟ سرور گردانندهٔ ابزار را اجرا می‌کند
و نتیجهٔ آن را به کلاینت بازمی‌گرداند. یک گردانندهٔ امن باید ورودی‌هایش را اعتبارسنجی کند
کند.

## نمونه‌ها

- [ماشین‌حساب Java](../samples/java/calculator/README.md)
- [ماشین‌حساب .NET](../../../../03-GettingStarted/samples/csharp)
- [ماشین‌حساب JavaScript](../samples/javascript/README.md)
- [ماشین‌حساب TypeScript](../samples/typescript/README.md)
- [ماشین‌حساب Python](../../../../03-GettingStarted/samples/python)
- [ماشین‌حساب Rust](../../../../03-GettingStarted/samples/rust)

## تمرین

یک سرور سادهٔ MCP با ابزاری به انتخاب خود ایجاد کنید:

1. ابزار را با زبان دلخواه خود پیاده‌سازی کنید (.NET، Java، Python، TypeScript یا Rust).
2. پارامترهای ورودی و مقادیر بازگشتی را تعریف کنید.
3. ابزار Inspector را اجرا کنید تا از عملکرد درست سرور مطمئن شوید.
4. پیاده‌سازی را با ورودی‌های گوناگون آزمایش کنید.

## راه‌حل

[راه‌حل](./solution/README.md)

## منابع بیشتر

- [ساخت عامل‌ها با استفاده از Model Context Protocol در Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## مرحلهٔ بعد

بعدی: [آشنایی با کلاینت‌های MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
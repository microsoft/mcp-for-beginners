# البدء باستخدام MCP

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** مبتدئ. **الوقت التقديري للتخطيط:** 45–90 دقيقة، دون احتساب الإعداد.
**المتطلبات المسبقة:** [المفاهيم الأساسية](../../01-CoreConcepts/README.md) والبرمجة الأساسية
بلغتك المختارة.

**المسار:** [السابق: المفاهيم الأساسية](../../01-CoreConcepts/README.md) |
[التالي: إنشاء عميل](../02-client/README.md).

مرحبًا بك في خطواتك الأولى مع بروتوكول سياق النموذج (MCP)! سواء كنت جديدًا على MCP أو تتطلع إلى تعميق فهمك، سيرشدك هذا الدليل خلال الإعداد الأساسي وعملية التطوير. ستكتشف كيف يتيح MCP التكامل السلس بين نماذج الذكاء الاصطناعي والتطبيقات، وستتعلم كيف تجهز بيئتك سريعًا لإنشاء حلول مدعومة بـ MCP واختبارها.

> الخلاصة؛ إذا كنت تبني تطبيقات ذكاء اصطناعي، فأنت تعلم أنه يمكنك إضافة أدوات وموارد أخرى إلى نموذج اللغة الكبير (LLM)، لجعله أكثر معرفة. ومع ذلك، إذا وضعت تلك الأدوات والموارد على خادم، فيمكن لأي عميل استخدام إمكانات التطبيق والخادم، سواء أكان لديه نموذج LLM أم لا.

## نظرة عامة

يرشدك هذا الدرس خلال بناء خادم MCP أساسي واختباره. يقدم
الدرس التالي عميلًا يتصل به.

بروتوكول سياق النموذج (MCP) هو بروتوكول مفتوح يوحّد طريقة توفير التطبيقات للسياق لنماذج LLM. تخيّل MCP كمنفذ USB-C لتطبيقات الذكاء الاصطناعي، فهو يوفر طريقة موحدة لربط نماذج الذكاء الاصطناعي بمصادر البيانات والأدوات المختلفة.

## أهداف التعلم

بنهاية هذا الدرس، ستتمكن من:

- إعداد بيئات التطوير لـ MCP باستخدام C# وJava وPython وTypeScript وRust
- إنشاء خادم MCP محلي باستخدام أدوات وموارد خاصة باللغة
- اختبار الخادم واستكشاف مشكلات الإعداد الشائعة وإصلاحها

## إعداد بيئة MCP

قبل أن تبدأ العمل باستخدام MCP، من المهم تجهيز بيئة التطوير وفهم سير العمل الأساسي. سيرشدك هذا القسم خلال خطوات الإعداد الأولية لضمان بداية سلسة مع MCP.

### المتطلبات المسبقة

قبل التعمق في تطوير MCP، تأكد من توفر ما يلي:

- **بيئة التطوير**: للغة التي اخترتها (C# أو Java أو Python أو TypeScript أو Rust)
- **بيئة التطوير المتكاملة/المحرر**: Visual Studio أو Visual Studio Code أو IntelliJ أو Eclipse أو PyCharm أو أي محرر شيفرة حديث
- **مديرو الحزم**: NuGet أو Maven/Gradle أو pip أو npm/yarn أو Cargo
- **مفاتيح API**: ليست مطلوبة للخادم المحلي. قد تتطلب الأمثلة التي تستدعي خدمة
  ذكاء اصطناعي مفتاحًا؛ لا تضعه أبدًا في نظام التحكم بالمصدر.

## البنية الأساسية لخادم MCP

يتضمن خادم MCP عادةً ما يلي:

- **إعدادات الخادم**: إعداد المنفذ والمصادقة والإعدادات الأخرى
- **الموارد**: البيانات والسياق المتاحان لنماذج LLM
- **الأدوات**: الوظائف التي يمكن للنماذج استدعاؤها
- **المطالبات**: قوالب لإنشاء النصوص أو تنظيمها

في التمرين، ستنشئ خادمًا وتسجل أداة وتشغله
لمعالجة الطلبات. ويسجل مثال TypeScript أيضًا موردًا للتحية
ومطالبة لمراجعة الشيفرة.

### شكل الطلب والاستجابة

تنشئ SDK غلاف JSON-RPC نيابةً عنك، لكن من المفيد التعرف عليه
عند قراءة السجلات أو آثار Inspector. إليك طلب `tools/call` لأداة
`add` التي ستنشئها، متبوعًا بنتيجته. يتطابق الشكل مع
[النص المشترك لتبادل البيانات](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) في الدورة.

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

| الحقل | معناه |
| --- | --- |
| `jsonrpc`, `id` | تأطير JSON-RPC 2.0. تكرر الاستجابة `id` للطلب كي يتمكن العميل من مطابقتهما. تستخدم إعادة المحاولة `id` جديدًا. |
| `method`, `params.name`, `params.arguments` | الإجراء المطلوب: استدعاء أداة `add` بهذه الوسيطات. |
| `_meta` › `protocolVersion` | مطلوب في كل طلب. يجيب الخادم بـ `-32022` إذا لم يكن يدعم الإصدار. |
| `_meta` › `clientCapabilities` | مطلوب في كل طلب، حتى عندما يكون فارغًا. يجب ألا تستنتج الخوادم الإمكانات من الطلبات السابقة. |
| `_meta` › `clientInfo` | اختياري. يُستحسن أن ترسله العملاء. يتم الإبلاغ عنه ذاتيًا دون التحقق منه، لذا يُستحسن ألا تستخدمه الخوادم في قرارات الأمان. تنتقل بيانات الاعتماد عبر وسيلة النقل، مثل ترويسة HTTP `Authorization`، وليس هنا مطلقًا. |
| `result.resultType` | مطلوب في نتائج 2026-07-28. تعني `complete` أن هذه هي الإجابة النهائية. |
| `result.content` | مخرجات الأداة. يظل استدعاء الأداة الفاشل نتيجة، مع `isError: true`. |
| `result._meta` › `serverInfo` | اختياري. يُستحسن أن ترسله الخوادم؛ ويتم الإبلاغ عنه ذاتيًا، مثل `clientInfo`. |

لا يوجد تفاوض `initialize` قبل هذا الطلب ولا معرّف جلسة: يحمل كل
طلب إصداره وإمكاناته الخاصة. عبر HTTP، تُكرر القيم نفسها أيضًا في ترويسات
`Mcp-Method` و`Mcp-Name` و`MCP-Protocol-Version`،
التي ستتعرف عليها في [البث عبر HTTP](../06-http-streaming/README.md).
للاطلاع على القائمة الكاملة للحقول الخاصة بكل طلب، انظر
[الحقول العامة: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## الاختبار وتصحيح الأخطاء

قبل أن تبدأ اختبار خادم MCP، من المهم فهم الأدوات المتاحة وأفضل الممارسات لتصحيح الأخطاء. يضمن الاختبار الفعال أن يعمل الخادم كما هو متوقع ويساعدك على تحديد المشكلات وحلها بسرعة. يوضح القسم التالي الأساليب الموصى بها للتحقق من صحة تنفيذ MCP لديك.

يوفر MCP أدوات تساعدك على اختبار خوادمك وتصحيح أخطائها:

- **أداة Inspector**، تتيح لك هذه الواجهة الرسومية الاتصال بخادمك واختبار أدواتك ومطالباتك ومواردك.
- **curl**، يمكنك أيضًا الاتصال بخادمك باستخدام أداة سطر أوامر مثل curl أو عملاء آخرين قادرين على إنشاء أوامر HTTP وتنفيذها.

### استخدام MCP Inspector

[MCP Inspector](https://github.com/modelcontextprotocol/inspector) أداة اختبار مرئية تساعدك على:

1. **اكتشاف إمكانات الخادم**: الكشف تلقائيًا عن الموارد والأدوات والمطالبات المتاحة
2. **اختبار تنفيذ الأدوات**: تجربة وسائط مختلفة ومشاهدة الاستجابات في الوقت الفعلي
3. **عرض بيانات الخادم الوصفية**: فحص معلومات الخادم والمخططات والإعدادات

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.17.0 node build/index.js
```

شغّل هذا من [حل TypeScript](./solution/typescript/README.md) المبني.
اختر حقبة البروتوكول الحديثة في Inspector، ثم اتصل بالخادم
واعرض قائمة أدواته. إذا لم يتوفر الإصدار 2.17.0 في سجل npm لديك، فراجع
[درس Inspector](../13-mcp-inspector/README.md#installation) للاطلاع على
البديل ذي الإصدار الرسمي.

توضح لقطة الشاشة الأقدم هذه من Inspector 0.8.0 خادم stdio متصلًا:
يظهر مؤشر **متصل** الأخضر. لا يُعد تخطيطها وعلامات تبويبها
مرجعًا لـ Inspector 2.17.0.

![يعرض Inspector 0.8.0 خادم stdio متصلًا ومؤشرًا أخضر للاتصال.](../../../../translated_images/ar/connected.73d1e042c24075d3.webp)

## مشكلات الإعداد الشائعة وحلولها

| المشكلة | الحل المحتمل |
|-------|-------------------|
| رفض الاتصال | تحقق من تشغيل الخادم وصحة المنفذ |
| أخطاء تنفيذ الأدوات | راجع التحقق من صحة الوسيطات ومعالجة الأخطاء |
| إخفاقات المصادقة | تحقق من مفاتيح API والأذونات |
| أخطاء التحقق من صحة المخطط | تأكد من مطابقة الوسيطات للمخطط المحدد |
| عدم بدء الخادم | تحقق من تعارض المنافذ أو فقدان التبعيات |
| أخطاء CORS | أعد إعداد ترويسات CORS المناسبة للطلبات عبر الأصول |
| مشكلات المصادقة | تحقق من صلاحية الرمز المميز والأذونات |

## التطوير المحلي

في التطوير المحلي، يمكن للعميل تشغيل خادم كعملية فرعية
وتبادل الرسائل عبر الإدخال والإخراج القياسيين (stdio). يشرح
[حل TypeScript](./solution/typescript/README.md) كيفية إنشائه
وتشغيله. فهو ينتظر رسائل MCP عبر stdin ولا يفتح منفذ HTTP؛
فلا تحاول الاتصال به باستخدام عنوان URL لمتصفح.

## بناء أول خادم MCP

تناولنا [المفاهيم الأساسية](../../01-CoreConcepts/README.md) في درس سابق، وحان الآن وقت تطبيق تلك المعرفة.

### ما الذي يمكن للخادم فعله

قبل أن نبدأ كتابة الشيفرة، دعنا نتذكر ما الذي يمكن للخادم فعله:

يمكن لخادم MCP، على سبيل المثال:

- الوصول إلى الملفات وقواعد البيانات المحلية
- الاتصال بواجهات API البعيدة
- إجراء العمليات الحسابية
- التكامل مع الأدوات والخدمات الأخرى
- توفير واجهة مستخدم للتفاعل

رائع، بعد أن عرفنا ما يمكننا أن نطلب منه، لنبدأ كتابة الشيفرة.

## تمرين: إنشاء خادم

اختر لغة واحدة واتبع قسمها في كل خطوة. لإنشاء خادم:

- ثبّت MCP SDK.
- أنشئ مشروعًا وأعد بنية المشروع.
- اكتب شيفرة الخادم.
- اختبر الخادم.

### -1- إنشاء مشروع

#### TypeScript

استخدم [حل TypeScript](solution/typescript/README.md) المضمّن في المستودع، أو أنشئ مشروع وحدة ES جديدًا:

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

بالنسبة إلى Java، أنشئ مشروع Spring Boot:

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

فك ضغط ملف zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

أضف الإعدادات الكاملة التالية إلى ملف *pom.xml*:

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

يستخدم المثال المضمّن في المستودع Spring Boot 4.1.2 وSpring AI 2.1.0 وMCP Java SDK
2.2.0 وJava 25. لا حاجة إلى مستودعات اللقطات أو الإصدارات المرحلية.

اختر البروتوكول الحديث المستقل ذاتيًا، الذي يُقدَّم عند `/mcp`، في
*src/main/resources/application.properties*. لا تعتمد على قيمة افتراضية لوسيلة النقل
ولا تستبدلها بوضع Streamable HTTP القديم القائم على الجلسات:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

لخادم HTTP المحلي، انسخ
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
المضمّن في المستودع إلى مسار الحزمة نفسه في مشروعك. فهو يتحقق من ترويسات Host وOrigin
للسماح بالوصول عبر واجهة الاسترجاع المحلية. هذا الخادم مثال محلي، وليس
عملية نشر بعيدة مؤمّنة.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- إضافة التبعيات

بعد إنشاء مشروعك، لنضف التبعيات:

#### TypeScript

استخدم Node.js 26.14.0 LTS. ثبّت SDK المنفصلة، لا الحزمة الأحادية القديمة:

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

على macOS أو Linux، فعّل البيئة باستخدام `source venv/bin/activate`
بدلًا من ذلك.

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

### -3- إنشاء ملفات المشروع

#### TypeScript

تتضمن [حزمة الحل](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) ملف قفل قابلًا لإعادة الإنتاج ونصوص بناء. استخدم `tsconfig.json`، وأنشئ `src/index.ts`، وابنِ باستخدام `npm run build`.

#### Python

أنشئ ملفًا باسم *server.py* في المحرر.

#### .NET

ثبّت حزم NuGet المطلوبة (يستخدم هذا الدرس .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

تُنشأ بنية المشروع تلقائيًا لمشاريع Java Spring Boot.

#### Rust

بالنسبة إلى Rust، يُنشأ ملف *src/main.rs* افتراضيًا عند تشغيل `cargo init`. افتح الملف واحذف الشيفرة الافتراضية.

### -4- إنشاء شيفرة الخادم

#### TypeScript

استورد الخادم الحديث ونقطة الدخول الخاصة بتقديم الخدمة. ضع التسجيلات في مصنع؛ إذ تضيف نقطة الدخول الخاصة بتقديم الخدمة آليات الاكتشاف والبيانات الوصفية لكل طلب وحقول النتائج على سلك الاتصال.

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

بالنسبة إلى Java، أنشئ مكونات الخادم الأساسية. أولًا، عدّل فئة التطبيق الرئيسية:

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

أنشئ خدمة الآلة الحاسبة *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>مكونات Java التشخيصية الاختيارية</summary>

لا تؤمّن هذه الإضافات الخادم
للإنتاج؛ إذ يتطلب النشر البعيد ضوابط إضافية.

أنشئ إعداد بدء التشغيل *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

أنشئ وحدة تحكم للصحة *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

أنشئ معالج استثناءات *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

أنشئ شعارًا مخصصًا *src/main/resources/banner.txt*:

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

أضف الشيفرة التالية إلى أعلى ملف *src/main.rs*. يستورد هذا المكتبات والوحدات اللازمة لخادم MCP.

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

سيكون خادم الحاسبة بسيطًا، إذ يمكنه جمع عددين. لننشئ بنية لتمثيل طلب الحاسبة.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

بعد ذلك، أنشئ بنية لتمثيل خادم الحاسبة. ستحتوي هذه البنية على موجّه الأدوات، الذي يُستخدم لتسجيل الأدوات.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

الآن، يمكننا تنفيذ البنية `Calculator` لإنشاء مثيل جديد من الخادم، وتنفيذ معالج الخادم لتوفير معلومات عنه.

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

أخيرًا، نحتاج إلى تنفيذ الدالة الرئيسية لبدء الخادم. ستنشئ هذه الدالة مثيلًا من البنية `Calculator` وتقدّمه عبر الإدخال/الإخراج القياسي.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

أصبح الخادم جاهزًا الآن لتقديم معلومات أساسية عن نفسه. بعد ذلك، سنضيف أداة لإجراء عملية الجمع.

### -5- إضافة أداة ومورد

أضف أداة وموردًا بإضافة الشيفرة التالية:

#### TypeScript

سجّل أداة ذات مخطط كامل وقالب مورد داخل المصنع:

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

تحتوي نتائج الأدوات على `content`؛ وتحتوي نتائج الموارد على `contents`. تضيف حزمة SDK ‏`resultType: "complete"` عند حدّ الاتصال.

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

في الشيفرة السابقة، قمنا بما يلي:

- تعريف أداة `add` التي تستقبل المعاملين `a` و`b`، وكلاهما عدد صحيح.
- إنشاء مورد باسم `greeting` يستقبل المعامل `name`.

#### .NET

أضف هذا إلى ملف Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

أُنشئت الأدوات بالفعل في الخطوة السابقة.

#### Rust

أضف أداة جديدة داخل الكتلة `impl Calculator`:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- الشيفرة النهائية

لنضف آخر جزء من الشيفرة التي نحتاج إليها ليتمكن الخادم من البدء:

#### TypeScript

قدّم المصنع بدلًا من توصيل اتصال قديم يدويًا. أكمل `src/index.ts`:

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

أنشئ ملف Program.cs بالمحتوى التالي:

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

ينبغي أن يبدو صنف التطبيق الرئيسي كاملًا كما يلي:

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

ينبغي أن تبدو الشيفرة النهائية لخادم Rust كما يلي:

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

### -7- اختبار الخادم

ابدأ الخادم باستخدام الأمر التالي:

#### TypeScript

أنشئ البناء قبل الاتصال بعميل:

```sh
npm run build
```

ينتظر `npm start` طلبات JSON-RPC على الإدخال القياسي. عادةً ما يشغّل العميل أو Inspector هذه العملية بنفسه.

#### Python

```sh
mcp run server.py
```

ينتظر الخادم اتصال عميل عبر الإدخال/الإخراج القياسي. أوقفه باستخدام Ctrl+C قبل بدء
Inspector، الذي يشغّل عملية الخادم الخاصة به.

#### .NET

من مجلد المشروع:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

شغّل الأوامر التالية لتنسيق الخادم وتشغيله:

```sh
cargo fmt
cargo run
```

### -8- التشغيل باستخدام Inspector

يُعد Inspector أداة رائعة يمكنها بدء تشغيل خادمك وتتيح لك التفاعل معه لاختبار عمله. لنبدأ تشغيله:

> [!NOTE]
> قد يبدو حقل "command" مختلفًا، لأنه يحتوي على الأمر اللازم لتشغيل خادم باستخدام بيئة التشغيل الخاصة بك/

#### TypeScript

شغّل Inspector 2.17.0 مع تفعيل الاكتشاف الحديث:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/index.js --protocol-era modern --method tools/list
```

اختر أيضًا بروتوكول **modern** في واجهة Inspector. يجب على العميل تثبيت الإصدار `2026-07-28`؛ أما الإعداد الافتراضي لعميل SDK فهو legacy.

#### Python

من المجلد الذي يحتوي على `server.py`، ابدأ تشغيل Inspector المثبّت بإصدار محدد:

```sh
npx @modelcontextprotocol/inspector@2.17.0 mcp run server.py
```

إذا كنت تستخدم أداة أو بيئة تطوير متكاملة تتيح لك ضبط الأوامر والوسائط لتشغيل البرامج النصية،
فتأكد من تعيين `python` في الحقل `Command`، وتعيين `server.py` على `Arguments`. يضمن ذلك تشغيل البرنامج النصي على نحو صحيح.

#### .NET

من مجلد المشروع:

```sh
npx @modelcontextprotocol/inspector@2.17.0 dotnet run
```

#### Java

تأكد من تشغيل خادم الحاسبة، ثم ابدأ تشغيل Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.17.0
```

في واجهة Inspector على الويب:

1. اختر "Streamable HTTP" نوعًا للنقل
2. عيّن عنوان URL إلى: `http://127.0.0.1:8080/mcp`
3. انقر على "Connect"

توضح لقطة الشاشة التالية الأقدم، من Inspector 0.10.2، نتيجة أداة. وهي
تعرض وسيلة النقل HTTP+SSE المهملة، لا إعداد Java الحالي أعلاه.

![Inspector 0.10.2 يعرض نتيجة قسمة عبر HTTP+SSE القديم.](../../../../translated_images/ar/tool.163d33e3ee307e20.webp)

بعد ذلك، تفاعل مع الخادم.

تعرض لقطتا الشاشة التاليتان Inspector 0.8.0 مع خادم stdio مختلف.
وهما توضحان حالة الاتصال فقط، لا إعداد Java أو تخطيط Inspector
الحالي.

![Inspector 0.8.0 يعرض خادم stdio غير متصل وزر Connect.](../../../../translated_images/ar/connect.141db0b2bd05f096.webp)

1. اتصل بالخادم. تعرض لقطة الشاشة الأقدم أدناه مؤشر
   **Connected** الأخضر.

   ![Inspector 0.8.0 يعرض خادم stdio متصلًا ومؤشر Connected أخضر.](../../../../translated_images/ar/connected.73d1e042c24075d3.webp)

1. اختر **Tools**، واعرض قائمة الأدوات، واختر `add`، ثم أدخل قيم المعاملات.

   توضح لقطة شاشة stdio الأقدم أدناه نتيجة `add`:

   ![Inspector 0.8.0 يعرض مدخلي add بالقيمتين 7 و9 والنتيجة 16.](../../../../translated_images/ar/ran-tool.a5a6ee878c1369ec.webp)

تهانينا، لقد أنشأت خادمك الأول وشغّلته بنجاح!

#### Rust

لتشغيل خادم Rust باستخدام واجهة سطر الأوامر الخاصة بـ MCP Inspector، استخدم الأمر التالي:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### حزم SDK الرسمية

يوفر MCP حزم SDK رسمية لعدة لغات:

- [حزمة SDK لـ C#](https://github.com/modelcontextprotocol/csharp-sdk) - تُصان بالتعاون مع Microsoft
- [حزمة SDK لـ Java](https://github.com/modelcontextprotocol/java-sdk) - تُصان بالتعاون مع Spring AI
- [حزمة SDK لـ TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - التطبيق الرسمي للغة TypeScript
- [حزمة SDK لـ Python](https://github.com/modelcontextprotocol/python-sdk) - التطبيق الرسمي للغة Python
- [حزمة SDK لـ Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - التطبيق الرسمي للغة Kotlin
- [حزمة SDK لـ Swift](https://github.com/modelcontextprotocol/swift-sdk) - تُصان بالتعاون مع Loopwork AI
- [حزمة SDK لـ Rust](https://github.com/modelcontextprotocol/rust-sdk) - التطبيق الرسمي للغة Rust

## أهم النقاط

- إعداد بيئة تطوير MCP أمر مباشر بفضل حزم SDK الخاصة بكل لغة
- يتضمن إنشاء خوادم MCP إنشاء الأدوات وتسجيلها باستخدام مخططات واضحة
- يُعد الاختبار وتصحيح الأخطاء ضروريين لتنفيذ MCP موثوق

## اختبر فهمك

ماذا يحدث عندما يستدعي العميل أداة على الخادم؟ يشغّل الخادم معالج الأداة
ويعيد نتيجتها إلى العميل. يجب أن يتحقق المعالج الآمن من صحة
مدخلاته.

## أمثلة

- [حاسبة Java](../samples/java/calculator/README.md)
- [حاسبة .NET](../../../../03-GettingStarted/samples/csharp)
- [حاسبة JavaScript](../samples/javascript/README.md)
- [حاسبة TypeScript](../samples/typescript/README.md)
- [حاسبة Python](../../../../03-GettingStarted/samples/python)
- [حاسبة Rust](../../../../03-GettingStarted/samples/rust)

## المهمة

أنشئ خادم MCP بسيطًا باستخدام أداة من اختيارك:

1. نفّذ الأداة باللغة التي تفضلها (.NET أو Java أو Python أو TypeScript أو Rust).
2. حدّد معلمات الإدخال والقيم المرجعة.
3. شغّل أداة Inspector للتأكد من أن الخادم يعمل كما هو متوقع.
4. اختبر التنفيذ باستخدام مدخلات متنوعة.

## الحل

[الحل](./solution/README.md)

## موارد إضافية

- [إنشاء وكلاء باستخدام بروتوكول سياق النماذج على Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## ما التالي

التالي: [بدء استخدام عملاء MCP](../02-client/README.md)


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
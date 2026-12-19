# MCP کے ساتھ آغاز

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** ابتدائی۔ **منصوبہ بندی کا تخمینہ:** 45–90 منٹ، سیٹ اپ کے وقت کے علاوہ۔
**پیشگی ضرورت:** [بنیادی تصورات](../../01-CoreConcepts/README.md) اور بنیادی
اپنی منتخب کردہ زبان میں پروگرامنگ۔

**سفر:** [پچھلا: بنیادی تصورات](../../01-CoreConcepts/README.md) |
[اگلا: کلائنٹ بنائیں](../02-client/README.md).

Model Context Protocol کے ساتھ اپنے پہلے قدموں میں خوش آمدید (MCP)! چاہے آپ MCP میں نئے ہوں یا اپنی سمجھ کو مزید گہرا کرنا چاہتے ہوں، یہ رہنما آپ کو ضروری سیٹ اپ اور ترقیاتی عمل سے گزارے گا۔ آپ جانیں گے کہ MCP کس طرح AI ماڈلز اور ایپلیکیشنز کے درمیان آسان انضمام ممکن بناتا ہے، اور MCP سے چلنے والے حل بنانے اور آزمانے کے لیے اپنے ماحول کو تیزی سے تیار کرنا سیکھیں گے۔

> TLDR؛ اگر آپ AI ایپس بناتے ہیں، تو آپ جانتے ہیں کہ اپنے LLM میں ٹولز اور دیگر وسائل شامل کر کے اسے (بڑے زبان کے ماڈل)کو زیادہ معلوماتی بنا سکتے ہیں۔ تاہم، اگر آپ ان ٹولز اور وسائل کو سرور پر رکھیں، تو ایپ اور سرور کی صلاحیتیں ہر ایسے کلائنٹ کے لیے دستیاب ہو سکتی ہیں جس کے پاس/LLM نہ ہو۔

## جائزہ

یہ سبق آپ کو ایک بنیادی MCP سرور بنانے اور آزمانے کا طریقہ بتاتا ہے۔
اگلا سبق اس سے منسلک ہونے والا کلائنٹ متعارف کراتا ہے۔

Model Context Protocol (MCP) ایک کھلا پروٹوکول ہے جو معیاری بناتا ہے کہ ایپلیکیشنز LLMs کو سیاق و سباق کیسے فراہم کرتی ہیں۔ MCP کو AI ایپلیکیشنز کے لیے USB-C پورٹ کی طرح سمجھیں—یہ AI ماڈلز کو مختلف ڈیٹا ذرائع اور ٹولز سے منسلک کرنے کا معیاری طریقہ فراہم کرتا ہے۔

## سیکھنے کے مقاصد

اس سبق کے اختتام تک، آپ یہ کر سکیں گے:

- C میں MCP کے لیے ترقیاتی ماحول ترتیب دینا#, Java، Python، TypeScript، اور Rust
- زبان کے مطابق ٹولز اور وسائل کے ساتھ مقامی MCP سرور بنانا
- سرور کو آزمانا اور سیٹ اپ کے عام مسائل حل کرنا

## اپنا MCP ماحول ترتیب دینا

MCP کے ساتھ کام شروع کرنے سے پہلے، اپنے ترقیاتی ماحول کو تیار کرنا اور بنیادی طریقۂ کار سمجھنا ضروری ہے۔ یہ حصہ ابتدائی سیٹ اپ کے مراحل میں آپ کی رہنمائی کرے گا تاکہ MCP کے ساتھ کام کا آغاز آسان ہو۔

### پیشگی ضروریات

MCP کی ترقی شروع کرنے سے پہلے، یقینی بنائیں کہ آپ کے پاس یہ موجود ہے:

- **ترقیاتی ماحول**: اپنی منتخب کردہ زبان کے لیے (C#, Java، Python، TypeScript، یا Rust)
- **IDE/ایڈیٹر**: Visual Studio، Visual Studio Code، IntelliJ، Eclipse، PyCharm، یا کوئی بھی جدید کوڈ ایڈیٹر
- **پیکیج مینیجرز**: NuGet، Maven/Gradle، pip، npm/yarn، یا Cargo
- **API کیز**: مقامی سرور کے لیے درکار نہیں۔ AI
  سروس کو کال کرنے والی مثالوں کے لیے کلید درکار ہو سکتی ہے؛ اسے کبھی بھی سورس کنٹرول میں شامل نہ کریں۔

## بنیادی MCP سرور کی ساخت

MCP سرور میں عموماً یہ شامل ہوتے ہیں:

- **سرور کی تشکیل**: پورٹ، توثیق، اور دیگر ترتیبات کا سیٹ اپ
- **وسائل**: وہ ڈیٹا اور سیاق و سباق جو LLMs کو دستیاب کرایا جاتا ہے
- **ٹولز**: وہ فعالیت جسے ماڈلز استعمال کر سکتے ہیں
- **پرامپٹس**: متن بنانے یا اس کی ساخت مرتب کرنے کے سانچے

مشق میں، آپ ایک سرور بنائیں گے، ایک ٹول رجسٹر کریں گے، اور اسے شروع کریں گے تاکہ وہ
درخواستیں سنبھال سکے۔ TypeScript کی مثال ایک سلام کا وسیلہ بھی رجسٹر کرتی ہے
اور کوڈ کا جائزہ لینے والا پرامپٹ۔

### ایک درخواست اور جواب کی مثال

SDK آپ کے لیے JSON-RPC کا لفافہ تیار کرتا ہے، لیکن لاگز یا Inspector ٹریس پڑھتے وقت اسے پہچاننا
مفید ہے۔ یہاں ایک `tools/call` اس ٹول کی درخواست ہے
`add` جسے آپ بنائیں گے، اور اس کے بعد اس کا نتیجہ۔ اس کی ساخت
کورس کے [مشترکہ وائر ٹرانسکرپٹ](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| فیلڈ | اس کا مطلب |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 کی فریمنگ۔ جواب درخواست کی `id` کو دہراتا ہے تاکہ کلائنٹ ان کی مطابقت کر سکے۔ دوبارہ کوشش میں نئی `id`. |
| `method`, `params.name`, `params.arguments` | کیا کرنا ہے: ان دلائل کے ساتھ `add` ٹول کو کال کریں۔ |
| `_meta` › `protocolVersion` | ہر درخواست میں لازمی۔ اگر سرور اس ورژن کو سپورٹ نہ کرے تو وہ `-32022` جواب دیتا ہے۔ |
| `_meta` › `clientCapabilities` | ہر درخواست میں لازمی، چاہے خالی ہو۔ سرورز کو پہلے کی درخواستوں سے صلاحیتوں کا اندازہ نہیں لگانا چاہیے۔ |
| `_meta` › `clientInfo` | اختیاری۔ کلائنٹس کو اسے بھیجنا چاہیے۔ یہ خود رپورٹ کیا جاتا ہے اور اس کی تصدیق نہیں ہوتی، اس لیے سرورز کو اسے حفاظتی فیصلوں کے لیے استعمال نہیں کرنا چاہیے۔ اسناد ٹرانسپورٹ میں بھیجی جاتی ہیں، مثلاً HTTP `Authorization` ہیڈر میں، یہاں نہیں۔ |
| `result.resultType` | 2026-07-28 کے نتائج میں لازمی۔ `complete` کا مطلب ہے کہ یہ آخری جواب ہے۔ |
| `result.content` | ٹول کا آؤٹ پٹ۔ ناکام ٹول کال بھی نتیجہ ہی ہوتی ہے، جس میں `isError: true`. |
| `result._meta` › `serverInfo` | اختیاری۔ سرورز کو اسے بھیجنا چاہیے؛ یہ بھی خود رپورٹ کیا جاتا ہے، جیسے `clientInfo`. |

اس درخواست سے پہلے کوئی `initialize` ہینڈشیک نہیں ہوتا اور کوئی سیشن ID بھی نہیں: ہر
درخواست اپنا ورژن اور صلاحیتیں ساتھ لے کر آتی ہے۔ HTTP پر یہی اقدار
میں بھی منعکس ہوتی ہیں، اور `Mcp-Method`, `Mcp-Name`ہیڈرز میں بھی، جن سے آپ `MCP-Protocol-Version`
میں واقف ہوں گے۔ [HTTP اسٹریمنگ](../06-http-streaming/README.md).
فی درخواست فیلڈز کی مکمل فہرست کے لیے، ملاحظہ کریں
[عمومی فیلڈز: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## آزمائش اور ڈیبگنگ

اپنے MCP سرور کی آزمائش شروع کرنے سے پہلے، دستیاب ٹولز اور ڈیبگنگ کے بہترین طریقوں کو سمجھنا ضروری ہے۔ مؤثر آزمائش یقینی بناتی ہے کہ آپ کا سرور توقع کے مطابق کام کرے اور مسائل کی فوری شناخت اور حل میں مدد دیتی ہے۔ درج ذیل حصہ آپ کے MCP نفاذ کی توثیق کے لیے تجویز کردہ طریقوں کا خاکہ پیش کرتا ہے۔

MCP سرورز کی آزمائش اور ڈیبگنگ میں مدد کے لیے ٹولز فراہم کرتا ہے:

- **Inspector ٹول**, یہ گرافیکل انٹرفیس آپ کو اپنے سرور سے منسلک ہونے اور ٹولز، پرامپٹس اور وسائل آزمانے دیتا ہے۔
- **curl**, آپ curl جیسے کمانڈ لائن ٹول یا HTTP کمانڈز بنانے اور چلانے والے دوسرے کلائنٹس سے بھی اپنے سرور سے منسلک ہو سکتے ہیں۔

### MCP Inspector کا استعمال

یہ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ایک بصری آزمائشی ٹول ہے جو آپ کی مدد کرتا ہے:

1. **سرور کی صلاحیتیں دریافت کرنا**: دستیاب وسائل، ٹولز، اور پرامپٹس خودکار طور پر تلاش کرنا
2. **ٹول کی عمل کاری آزمانا**: مختلف پیرامیٹرز آزمانا اور حقیقی وقت میں جوابات دیکھنا
3. **سرور کا میٹاڈیٹا دیکھنا**: سرور کی معلومات، اسکیماؤں، اور ترتیبات کا معائنہ کرنا

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

تیار شدہ [TypeScript حل](./solution/typescript/README.md).
Inspector میں جدید پروٹوکول دور منتخب کریں، پھر سرور سے منسلک ہو کر
اس کے ٹولز کی فہرست دیکھیں۔ اگر آپ کی npm رجسٹری میں ورژن 2.18.0 دستیاب نہ ہو تو دیکھیں
اس [Inspector سبق](../13-mcp-inspector/README.md#installation) میں
سرکاری ریلیز کا متبادل۔

یہ پرانا Inspector 0.8.0 اسکرین شاٹ ایک منسلک stdio سرور دکھاتا ہے:
سبز **منسلک** اشارہ نظر آ رہا ہے۔ اس کی ترتیب اور ٹیبز
Inspector 2.18.0 کے لیے حوالہ نہیں ہیں۔

![Inspector 0.8.0 میں منسلک stdio سرور اور سبز منسلک ہونے کا اشارہ دکھایا گیا ہے۔](../../../../translated_images/ur/connected.73d1e042c24075d3.webp)

## سیٹ اپ کے عام مسائل اور حل

| مسئلہ | ممکنہ حل |
|-------|-------------------|
| کنکشن مسترد کر دیا گیا | دیکھیں کہ سرور چل رہا ہے اور پورٹ درست ہے |
| ٹول کی عمل کاری میں خرابیاں | پیرامیٹر کی توثیق اور خرابیوں کے انتظام کا جائزہ لیں |
| توثیق کی ناکامیاں | API کیز اور اجازتوں کی تصدیق کریں |
| اسکیما کی توثیق میں خرابیاں | یقینی بنائیں کہ پیرامیٹرز متعین کردہ اسکیما سے مطابقت رکھتے ہیں |
| سرور شروع نہیں ہو رہا | پورٹ کے ٹکراؤ یا غائب انحصارات کی جانچ کریں |
| CORS کی خرابیاں | مختلف اصل سے آنے والی درخواستوں کے لیے مناسب CORS ہیڈرز ترتیب دیں |
| توثیق کے مسائل | ٹوکن کی موزونیت اور اجازتوں کی تصدیق کریں |

## مقامی ترقی

مقامی ترقی کے لیے، کلائنٹ سرور کو ذیلی عمل کے طور پر شروع کر سکتا ہے اور
معیاری ان پٹ اور آؤٹ پٹ کے ذریعے پیغامات کا تبادلہ کر سکتا ہے (stdio)۔
[TypeScript حل](./solution/typescript/README.md) اسے بنانے کا طریقہ بتاتا ہے
اور چلانے کا طریقہ بھی۔ یہ stdin پر MCP پیغامات کا انتظار کرتا ہے اور HTTP پورٹ نہیں کھولتا؛
اس سے براؤزر URL کے ذریعے منسلک ہونے کی کوشش نہ کریں۔

## اپنا پہلا MCP سرور بنانا

ہم نے پچھلے سبق میں [بنیادی تصورات](../../01-CoreConcepts/README.md) کا احاطہ کیا تھا، اب اس علم کو عملی طور پر استعمال کرنے کا وقت ہے۔

### سرور کیا کر سکتا ہے

کوڈ لکھنا شروع کرنے سے پہلے، آئیے یاد کر لیں کہ سرور کیا کر سکتا ہے:

مثال کے طور پر، ایک MCP سرور یہ کر سکتا ہے:

- مقامی فائلوں اور ڈیٹابیسز تک رسائی
- دور دراز API سے منسلک ہونا
- حساب کتاب کرنا
- دوسرے ٹولز اور سروسز کے ساتھ انضمام
- تعامل کے لیے یوزر انٹرفیس فراہم کرنا

اچھا، اب جب کہ ہم جانتے ہیں کہ ہم اس سے کیا کر سکتے ہیں، تو آئیے کوڈ لکھنا شروع کریں۔

## مشق: سرور بنانا

ایک زبان منتخب کریں اور ہر مرحلے میں اس کا متعلقہ حصہ مکمل کریں۔ سرور بنانے کے لیے:

- MCP SDK انسٹال کریں۔
- پروجیکٹ بنائیں اور اس کی ساخت ترتیب دیں۔
- سرور کا کوڈ لکھیں۔
- سرور آزمائیں۔

### -1- پروجیکٹ بنائیں

#### TypeScript

ریپوزٹری میں شامل [TypeScript حل](solution/typescript/README.md)استعمال کریں، یا نیا ES module پروجیکٹ بنائیں:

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

Java کے لیے Spring Boot پروجیکٹ بنائیں:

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

zip فائل نکالیں:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

درج ذیل مکمل تشکیل اپنی *pom.xml* فائل میں شامل کریں:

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

ریپوزٹری میں شامل نمونہ Spring Boot 4.1.2، Spring AI 2.1.0، MCP Java SDK
2.2.0، اور Java 25 استعمال کرتا ہے۔ کسی snapshot یا milestone ریپوزٹری کی ضرورت نہیں۔

خودکفیل جدید پروٹوکول منتخب کریں، جو یہاں پیش کیا گیا ہے `/mcp`میں،
*src/main/resources/application.properties*. ٹرانسپورٹ کی
ڈیفالٹ ترتیب پر انحصار نہ کریں اور نہ ہی پرانے سیشن پر مبنی Streamable HTTP موڈ کو متبادل کے طور پر استعمال کریں:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

مقامی HTTP سرور کے لیے، ریپوزٹری میں شامل
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
کو اپنے پروجیکٹ میں اسی پیکیج راستے پر نقل کریں۔ یہ لوپ بیک رسائی کے لیے Host اور Origin ہیڈرز کی توثیق کرتا ہے۔
یہ سرور ایک مقامی مثال ہے، محفوظ دور دراز
تعیناتی نہیں۔

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- انحصارات شامل کریں

اب جب آپ نے اپنا پروجیکٹ بنا لیا ہے، تو اگلا مرحلہ انحصارات شامل کرنا ہے:

#### TypeScript

Node.js 26.14.0 LTS استعمال کریں۔ تقسیم شدہ SDK انسٹال کریں، پرانا یک سنگی پیکیج نہیں:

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

macOS یا Linux پر، ماحول فعال کرنے کے لیے `source venv/bin/activate`
اس کے بجائے استعمال کریں۔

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

### -3- پروجیکٹ فائلیں بنائیں

#### TypeScript

یہ [حل کا پیکیج](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) دوبارہ تیار کیے جا سکنے والے lockfile اور build scripts شامل کرتا ہے۔ اس کے `tsconfig.json`استعمال کریں، `src/index.ts`بنائیں، اور اس کے ساتھ build کریں `npm run build`.

#### Python

اپنے ایڈیٹر میں *server.py* نام کی فائل بنائیں۔

#### .NET

درکار NuGet پیکیجز انسٹال کریں (اس سبق میں .NET 10 SDK استعمال ہوتا ہے):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot پروجیکٹس کے لیے، پروجیکٹ کی ساخت خودکار طور پر بنائی جاتی ہے۔

#### Rust

Rust میں، *src/main.rs* فائل بطور ڈیفالٹ بن جاتی ہے جب آپ `cargo init`چلاتے ہیں۔ فائل کھولیں اور ڈیفالٹ کوڈ حذف کریں۔

### -4- سرور کا کوڈ بنائیں

#### TypeScript

جدید سرور اور اسے چلانے کا انٹری پوائنٹ درآمد کریں۔ رجسٹریشنز کو ایک فیکٹری میں رکھیں؛ چلانے کا انٹری پوائنٹ دریافت، فی درخواست میٹاڈیٹا، اور وائر کے نتیجے کے فیلڈز شامل کرتا ہے۔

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

Java کے لیے، سرور کے بنیادی اجزا بنائیں۔ پہلے، مرکزی ایپلیکیشن کلاس میں ترمیم کریں:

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

کیلکولیٹر سروس بنائیں *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>اختیاری Java تشخیصی اجزا</summary>

یہ اضافے سرور کو
پروڈکشن کے لیے محفوظ نہیں بناتے؛ دور دراز تعیناتی کے لیے اضافی کنٹرولز درکار ہیں۔

آغاز کی تشکیل بنائیں *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

ہیلتھ کنٹرولر بنائیں *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

استثنا کا ہینڈلر بنائیں *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

حسب ضرورت بینر بنائیں *src/main/resources/banner.txt*:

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

کے اوپری حصے میں درج ذیل کوڈ شامل کریں *src/main.rs* فائل۔ اس سے آپ کے MCP سرور کے لیے ضروری لائبریریاں اور ماڈیول درآمد ہوتے ہیں۔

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

کیلکولیٹر سرور ایک سادہ سرور ہوگا جو دو نمبروں کو جمع کر سکتا ہے۔ آئیے کیلکولیٹر کی درخواست کی نمائندگی کرنے کے لیے ایک اسٹرکچر بنائیں۔

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

اگلا، کیلکولیٹر سرور کی نمائندگی کرنے کے لیے ایک اسٹرکچر بنائیں۔ اس اسٹرکچر میں ٹول راؤٹر ہوگا، جو ٹولز رجسٹر کرنے کے لیے استعمال ہوتا ہے۔

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

اب ہم `Calculator` اسٹرکچر نافذ کر کے سرور کی نئی مثال بنا سکتے ہیں، اور سرور کی معلومات فراہم کرنے کے لیے سرور ہینڈلر نافذ کر سکتے ہیں۔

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

آخر میں، سرور شروع کرنے کے لیے ہمیں مین فنکشن نافذ کرنا ہوگا۔ یہ فنکشن `Calculator` اسٹرکچر کی ایک مثال بنائے گا اور اسے معیاری ان پٹ/آؤٹ پٹ کے ذریعے پیش کرے گا۔

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

سرور اب اپنے بارے میں بنیادی معلومات فراہم کرنے کے لیے تیار ہے۔ اگلا، ہم جمع کرنے کا عمل انجام دینے کے لیے ایک ٹول شامل کریں گے۔

### -5- ایک ٹول اور ریسورس شامل کرنا

درج ذیل کوڈ شامل کر کے ایک ٹول اور ریسورس شامل کریں:

#### TypeScript

فیکٹری کے اندر، مکمل اسکیما اور ریسورس ٹیمپلیٹ کے ساتھ ایک ٹول رجسٹر کریں:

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

ٹول کے نتائج میں `content`شامل ہوتے ہیں؛ ریسورس کے نتائج میں `contents`شامل ہوتے ہیں۔ SDK `resultType: "complete"` کو وائر باؤنڈری پر شامل کرتا ہے۔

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

پچھلے کوڈ میں ہم نے:

- ایک ٹول متعین کیا `add` جو پیرامیٹرز لیتا ہے `a` اور `b`دونوں انٹیجر ہیں۔
- ایک ریسورس بنایا جس کا نام `greeting` ہے اور جو پیرامیٹر لیتا ہے `name`.

#### .NET

اسے اپنی Program.cs فائل میں شامل کریں:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

پچھلے مرحلے میں ٹولز پہلے ہی بنائے جا چکے ہیں۔

#### Rust

کے اندر ایک نیا ٹول شامل کریں `impl Calculator` بلاک:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- حتمی کوڈ

آئیے سرور شروع کرنے کے لیے درکار آخری کوڈ شامل کریں:

#### TypeScript

پرانے کنکشن کو دستی طور پر جوڑنے کے بجائے فیکٹری پیش کریں۔ مکمل کریں `src/index.ts`:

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

درج ذیل مواد کے ساتھ Program.cs فائل بنائیں:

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

آپ کی مکمل مین ایپلیکیشن کلاس کچھ اس طرح دکھائی دینی چاہیے:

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

Rust سرور کا حتمی کوڈ کچھ اس طرح دکھائی دینا چاہیے:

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

### -7- سرور کی جانچ کریں

درج ذیل کمانڈ سے سرور شروع کریں:

#### TypeScript

کلائنٹ سے جڑنے سے پہلے بلڈ کریں:

```sh
npm run build
```

`npm start` stdin پر JSON-RPC کا انتظار کرتا ہے۔ کلائنٹ یا Inspector عموماً اس عمل کو خود شروع کرتا ہے۔

#### Python

```sh
mcp run server.py
```

سرور stdio کے ذریعے کلائنٹ کا انتظار کرتا ہے۔ شروع کرنے سے پہلے اسے Ctrl+C سے روکیں
Inspector، جو اپنا سرور عمل شروع کرتا ہے۔

#### .NET

پروجیکٹ ڈائریکٹری سے:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

سرور کو فارمیٹ اور چلانے کے لیے درج ذیل کمانڈز چلائیں:

```sh
cargo fmt
cargo run
```

### -8- Inspector کے ذریعے چلائیں

Inspector ایک بہترین ٹول ہے جو آپ کا سرور شروع کر سکتا ہے اور آپ کو اس کے ساتھ تعامل کرنے دیتا ہے، تاکہ آپ جانچ سکیں کہ یہ کام کرتا ہے یا نہیں۔ آئیے اسے شروع کریں:

> [!NOTE]
> "command" فیلڈ میں یہ مختلف دکھائی دے سکتا ہے، کیونکہ اس میں آپ کے مخصوص رن ٹائم کے ساتھ سرور چلانے کی کمانڈ ہوتی ہے/

#### TypeScript

جدید ڈسکوری فعال کر کے Inspector 2.18.0 چلائیں:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

پروٹوکول کا دور منتخب کریں **modern** Inspector UI میں بھی۔ کلائنٹ کو لازماً مخصوص کرنا ہوگا `2026-07-28`؛ SDK کلائنٹ کی ڈیفالٹ ترتیب legacy ہے۔

#### Python

اس ڈائریکٹری سے جس میں `server.py`موجود ہو، مخصوص Inspector شروع کریں:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

اگر آپ کوئی ایسا ٹول یا IDE استعمال کر رہے ہیں جو اسکرپٹس چلانے کے لیے کمانڈز اور آرگیومنٹس ترتیب دینے دیتا ہے، 
تو یقینی بنائیں کہ آپ `python` کو `Command` فیلڈ میں اور `server.py` کو `Arguments`کے طور پر مقرر کریں۔ اس سے اسکرپٹ درست طور پر چلتا ہے۔

#### .NET

پروجیکٹ ڈائریکٹری سے:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

یقینی بنائیں کہ آپ کا کیلکولیٹر سرور چل رہا ہے، پھر Inspector شروع کریں:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector کے ویب انٹرفیس میں:

1. ٹرانسپورٹ کی قسم کے طور پر "Streamable HTTP" منتخب کریں
2. URL کو اس پر سیٹ کریں: `http://127.0.0.1:8080/mcp`
3. "Connect" پر کلک کریں

Inspector 0.10.2 کا درج ذیل پرانا اسکرین شاٹ ٹول کا نتیجہ دکھاتا ہے۔ یہ
پرانا HTTP+SSE ٹرانسپورٹ دکھاتا ہے، نہ کہ اوپر موجود موجودہ Java سیٹ اپ۔

![Inspector 0.10.2، پرانے HTTP+SSE کے ذریعے تقسیم کا نتیجہ دکھا رہا ہے۔](../../../../translated_images/ur/tool.163d33e3ee307e20.webp)

اگلا، سرور کے ساتھ تعامل کریں۔

اگلے دو اسکرین شاٹس مختلف stdio سرور کے ساتھ Inspector 0.8.0 دکھاتے ہیں۔
یہ صرف کنکشن کی حالت دکھاتے ہیں، Java کی ترتیب یا
موجودہ Inspector لے آؤٹ نہیں۔

![Inspector 0.8.0، منقطع stdio سرور اور Connect بٹن دکھا رہا ہے۔](../../../../translated_images/ur/connect.141db0b2bd05f096.webp)

1. سرور سے جڑیں۔ نیچے دیا گیا پرانا اسکرین شاٹ سبز
   **Connected** اشارے کو دکھاتا ہے۔

   ![Inspector 0.8.0، منسلک stdio سرور اور سبز Connected اشارہ دکھا رہا ہے۔](../../../../translated_images/ur/connected.73d1e042c24075d3.webp)

1. منتخب کریں **Tools**, ٹولز کی فہرست دکھائیں، `add`منتخب کریں، اور پیرامیٹر کی قدریں درج کریں۔

   نیچے دیا گیا پرانا stdio اسکرین شاٹ ایک `add` نتیجہ دکھاتا ہے:

   ![Inspector 0.8.0، جمع کے لیے 7 اور 9 کے ان پٹس اور 16 کا نتیجہ دکھا رہا ہے۔](../../../../translated_images/ur/ran-tool.a5a6ee878c1369ec.webp)

مبارک ہو، آپ نے اپنا پہلا سرور بنا کر چلا لیا ہے!

#### Rust

Rust سرور کو MCP Inspector CLI کے ساتھ چلانے کے لیے، درج ذیل کمانڈ استعمال کریں:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### سرکاری SDKs

MCP متعدد زبانوں کے لیے سرکاری SDKs فراہم کرتا ہے:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft کے اشتراک سے برقرار رکھا جاتا ہے
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI کے اشتراک سے برقرار رکھا جاتا ہے
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - TypeScript کا سرکاری نفاذ
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Python کا سرکاری نفاذ
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Kotlin کا سرکاری نفاذ
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI کے اشتراک سے برقرار رکھا جاتا ہے
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Rust کا سرکاری نفاذ

## اہم نکات

- زبان کے مخصوص SDKs کے ساتھ MCP ڈویلپمنٹ ماحول ترتیب دینا آسان ہے
- MCP سرورز بنانے میں واضح اسکیماؤں کے ساتھ ٹولز بنانا اور رجسٹر کرنا شامل ہے
- قابلِ اعتماد MCP نفاذ کے لیے جانچ اور ڈیبگنگ ضروری ہیں

## اپنی سمجھ جانچیں

جب کوئی کلائنٹ سرور کے ٹول کو کال کرتا ہے تو کیا ہوتا ہے؟ سرور ٹول کا
ہینڈلر چلاتا ہے اور اس کا نتیجہ کلائنٹ کو لوٹاتا ہے۔ ایک محفوظ ہینڈلر کو اپنے
ان پٹس کی توثیق کرنی چاہیے۔

## نمونے

- [Java کیلکولیٹر](../samples/java/calculator/README.md)
- [.NET کیلکولیٹر](../../../../03-GettingStarted/samples/csharp)
- [JavaScript کیلکولیٹر](../samples/javascript/README.md)
- [TypeScript کیلکولیٹر](../samples/typescript/README.md)
- [Python کیلکولیٹر](../../../../03-GettingStarted/samples/python)
- [Rust کیلکولیٹر](../../../../03-GettingStarted/samples/rust)

## اسائنمنٹ

اپنی پسند کے ٹول کے ساتھ ایک سادہ MCP سرور بنائیں:

1. اپنی پسندیدہ زبان میں ٹول نافذ کریں (.NET، Java، Python، TypeScript، یا Rust).
2. ان پٹ پیرامیٹرز اور لوٹائی جانے والی قدریں متعین کریں۔
3. یہ یقینی بنانے کے لیے Inspector ٹول چلائیں کہ سرور حسبِ منشا کام کرتا ہے۔
4. مختلف ان پٹس کے ساتھ نفاذ کی جانچ کریں۔

## حل

[حل](./solution/README.md)

## اضافی وسائل

- [Azure پر Model Context Protocol کا استعمال کرتے ہوئے ایجنٹس بنائیں](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## اگلا کیا ہے

اگلا: [MCP کلائنٹس کے ساتھ شروعات](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
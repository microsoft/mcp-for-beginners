# بنیادی کیلکولیٹر MCP سروس

> [!NOTE]
> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> یہ Spring Boot 4.1.2، Spring AI 2.1.0، MCP Java SDK 2.2.0 اور Java 25 LTS استعمال کرتا ہے۔
> یہ `MODERN` ٹرانسپورٹ آزاد POST درخواستیں یہاں فراہم کرتا ہے `/mcp`.

یہ سروس Model Context Protocol کے ذریعے کیلکولیٹر کے بنیادی آپریشن فراہم کرتی ہے (MCP) اور WebFlux Streamable HTTP ٹرانسپورٹ کے ساتھ Spring Boot استعمال کرتی ہے۔ اسے MCP کے نفاذ سیکھنے والے مبتدیوں کے لیے ایک سادہ مثال کے طور پر بنایا گیا ہے۔

## آپ کیا سیکھیں گے

ایک مقامی HTTP سرور بنائیں اور اس کے کیلکولیٹر ٹولز دریافت کریں یا کال کریں۔

مزید معلومات کے لیے دیکھیں [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) حوالہ جاتی دستاویزات۔


## سروس استعمال کریں

یہ سروس MCP پروٹوکول کے ذریعے درج ذیل ٹولز فراہم کرتی ہے:

- `add(a, b)`: دو اعداد کو جمع کریں
- `subtract(a, b)`: دوسرے عدد کو پہلے عدد سے منہا کریں
- `multiply(a, b)`: دو اعداد کو ضرب دیں
- `divide(a, b)`: پہلے عدد کو دوسرے عدد سے تقسیم کریں (اور صفر کی جانچ کریں)
- `power(base, exponent)`: کسی عدد کی قوت معلوم کریں
- `squareRoot(number)`: مربع جذر معلوم کریں (اور منفی عدد کی جانچ کریں)
- `modulus(a, b)`: تقسیم کے بعد باقی معلوم کریں
- `absolute(number)`: مطلق قدر معلوم کریں
- `help()`: دستیاب کیلکولیٹر آپریشنز کی فہرست دکھائیں

## ضروریات

- Java 25 LTS (JDK)، مثلاً [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)۔ شامل Maven wrapper، Maven 3.9.16 ڈاؤن لوڈ کرتا ہے۔
- [Node.js 26.14.0 LTS](https://nodejs.org/) کے لیے `npx`، سرور کی جانچ کرنے کے لیے
  MCP Inspector کے ساتھ۔

نیچے دی گئی کمانڈز اس ڈائریکٹری سے چلائیں۔

## انحصارات

اس پروجیکٹ کو درج ذیل اہم انحصارات درکار ہیں:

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

ٹرانسپورٹ کا انتخاب یہاں کیا جاتا ہے `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

سرور اس پتے پر منسلک ہوتا ہے `127.0.0.1`۔ اس کا SDK ہیڈر ویلیڈیٹر صرف لوپ بیک
Host اور Origin کی اقدار کی اجازت دیتا ہے۔ اسے سیشن یا ابتدائی
ہینڈشیک درکار نہیں: ہر درخواست اپنا ورژن اور صلاحیتیں ساتھ بھیجتی ہے۔
یہ مقامی مثال کال کرنے والوں کی تصدیق نہیں کرتی؛ اسے عوامی طور پر دستیاب نہ کریں۔

## پروجیکٹ بنائیں

Maven wrapper استعمال کرکے پروجیکٹ بنائیں:

```bash
./mvnw clean verify
```

Windows پر استعمال کریں `.\mvnw.cmd clean verify`۔ ٹیسٹس ایک بے ترتیب مقامی پورٹ شروع کرتے ہیں،
تمام نو ٹولز دریافت کرنے اور کال کرنے کے لیے سرکاری SDK کلائنٹ استعمال کرتے ہیں، اور
وائر لیول کے نتائج کی اقسام، کیش پالیسی، ورژن کے عدم تطابق اور Origin کی ممانعت کی جانچ کرتے ہیں۔

## سرور چلائیں

### Java استعمال کریں

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

سرور یہاں درخواستیں سنتا ہے `127.0.0.1:8080`۔ اسے ٹیسٹ کرتے وقت چلتا رہنے دیں،
کیونکہ Inspector اس سے HTTP کے ذریعے منسلک ہوتا ہے۔ اسے اس سے جانچیں
`curl http://127.0.0.1:8080/health`؛ جواب میں شامل ہے `"status":"UP"`.

### MCP Inspector استعمال کریں

MCP Inspector، MCP سروسز کے ساتھ تعامل کے لیے ایک مفید ٹول ہے۔ اسے اس کیلکولیٹر سروس کے ساتھ استعمال کرنے کے لیے:

1. **MCP Inspector انسٹال اور چلائیں** ایک نئے ٹرمینل ونڈو میں:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ویب UI کھولیں** ایپ میں دکھائے گئے URL پر کلک کرکے (جو عموماً ہوتا ہے http://localhost:6274)

3. **کنکشن ترتیب دیں**:
   - ٹرانسپورٹ کی قسم "Streamable HTTP" پر سیٹ کریں
   - URL کو اپنے چلتے ہوئے سرور کے MCP اینڈپوائنٹ پر سیٹ کریں:
     `http://127.0.0.1:8080/mcp`
   - "Connect" پر کلک کریں

4. **ٹولز استعمال کریں**:
   - دستیاب کیلکولیٹر آپریشنز دیکھنے کے لیے "List Tools" پر کلک کریں
   - کوئی ٹول منتخب کریں اور آپریشن چلانے کے لیے "Run Tool" پر کلک کریں

یہ تاریخی Inspector 0.10.2 تصویر ایک ٹول کال دکھاتی ہے۔ اس میں دکھایا گیا ہے
فرسودہ HTTP+SSE ٹرانسپورٹ، نہ کہ اوپر دی گئی موجودہ کنکشن ترتیبات۔

![پرانا Inspector، جس میں تقسیم کے اِن پٹس اور 0.50 کا کامیاب نتیجہ دکھایا گیا ہے۔](../../../../../../translated_images/ur/tool.40e180a7b0d0fe20.webp)

### MCP Inspector کو CLI موڈ میں استعمال کریں

سرور چلنے کے دوران آپ اسے کمانڈ لائن سے بھی ٹیسٹ کر سکتے ہیں:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

اس کا `add` نتیجے کا متن ہے `5.00 + 3.00 = 8.00`۔ کے دیگر فیلڈز
Inspector آؤٹ پٹ مختلف ہو سکتے ہیں۔

واضح طور پر `--protocol-era modern` فراہم کریں: بصورت دیگر عارضی Inspector اہداف
پرانے پروٹوکول دور کو ڈیفالٹ بناتے ہیں۔ Inspector اپنے CLI آؤٹ پٹ کو یکساں بناتا ہے؛
خام سرور جواب میں یہ بھی شامل ہوتا ہے `resultType: "complete"`، جس کی جانچ
خودکار وائر ٹیسٹس کرتے ہیں۔

## مسائل کا ازالہ

اگر کلائنٹ منسلک نہیں ہو پا رہا تو دیکھیں کہ سرور پورٹ 8080 پر چل رہا ہے۔
اگر آپ کی npm رجسٹری میں مخصوص Inspector پیکیج موجود نہیں ہے تو
[سورس سے بنانے کی ہدایات](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
صرف CLI کے متبادل کے طور پر استعمال کریں۔

## اپنی سمجھ کو جانچیں

Inspector استعمال کرتے وقت Java سرور کو چلتا کیوں رکھنا چاہیے؟ Inspector اس سے منسلک ہوتا ہے
سرور کے موجودہ HTTP اینڈپوائنٹ سے، بجائے اس کے کہ سرور کو شروع کرے۔

## خلاصہ

مقامی سرور Streamable HTTP پر کیلکولیٹر ٹولز فراہم کرتا ہے۔

## اگلا مرحلہ

آگے بڑھیں [اپنے پہلے کلائنٹ کی طرف](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
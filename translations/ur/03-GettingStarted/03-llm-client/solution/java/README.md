# Calculator LLM کلائنٹ

> [!NOTE]
> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> اس میں LangChain4j 1.24.1 اور Spring Boot 4.1.2 استعمال ہوتے ہیں۔ کلائنٹ واضح طور پر منتخب کرتا ہے
> `2026-07-28`، اس لیے یہ کبھی خاموشی سے پرانے ہینڈشیک پر واپس نہیں جاتا۔
> باب 1 کا سرور، Spring AI 2.1.0 کے `MODERN` ٹرانسپورٹ کے ساتھ شروع کریں۔

ایک Java ایپلیکیشن جو دکھاتی ہے کہ LangChain4j استعمال کرکے MCP سے کیسے جڑا جائے (ماڈل کانٹیکسٹ پروٹوکول) MiniMax کے OpenAI-compatible API کے ذریعے کیلکولیٹر سروس۔
LLM ایک بڑا زبان ماڈل ہوتا ہے۔ ٹول کی تعریف ماڈل کو بتاتی ہے کہ کون سے
آپریشنز دستیاب ہیں اور وہ کون سے آرگیومنٹس قبول کرتے ہیں۔

## آپ کیا سیکھیں گے

ایک ماڈل کو کیلکولیٹر سرور سے جوڑیں اور اس کے جوابات کا جائزہ لیں۔

## ضروریات

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (یا شامل Maven wrapper استعمال کریں)
- MiniMax API key
- یہ [کیلکولیٹر سرور](../../../01-first-server/solution/java/README.md)
  اس پتے پر چل رہا ہو `http://127.0.0.1:8080/mcp`

کمانڈز اس ڈائریکٹری سے چلائیں۔ فراہم کنندہ کی درخواستوں پر چارجز لگ سکتے ہیں۔
مثال کے پرامپٹس اور ٹول کی تعریفیں MiniMax کو بھیجی جاتی ہیں؛ اگر آپ انہیں تبدیل کریں تو
غیر حساس مثالیں استعمال کریں۔

ماڈل کی تجویز کردہ ہر ٹول کال کے لیے، دکھائے گئے نام اور آرگیومنٹس کا جائزہ لیں۔
منظوری کے لیے `y` درج کریں؛ کوئی اور جواب، یا انٹرایکٹو
کنسول کے بغیر چلانے کی صورت میں، کال مسترد کر دی جائے گی۔ منظوری سے یہ ثابت نہیں ہوتا کہ کوئی ٹول محفوظ ہے۔

## API key حاصل کریں

یہ ایپلیکیشن MiniMax کے OpenAI-compatible API کو استعمال کرتی ہے۔ اپنی key اور endpoint حاصل کرنے کے لیے یہ مراحل اپنائیں:

### 1. ایک endpoint منتخب کریں
1. استعمال کریں `https://api.minimax.io/v1` عالمی endpoint کے لیے
2. استعمال کریں `https://api.minimaxi.com/v1` چین کے endpoint کے لیے

### 2. ایک API key بنائیں
1. اپنے MiniMax اکاؤنٹ سے MiniMax API key بنائیں
2. key کو کسی محفوظ جگہ پر رکھیں

### 3. ماحول کے متغیرات سیٹ کریں

#### Windows پر (Command Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Windows پر (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### macOS پر/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## سیٹ اپ اور انسٹالیشن

1. **پروجیکٹ ڈائریکٹری کلون کریں یا اس پر جائیں**

2. **انحصارات انسٹال کریں**:
   ```cmd
   mvnw clean install
   ```
   macOS پر/Linux:
   ```bash
   ./mvnw clean install
   ```
   یا اگر آپ کے سسٹم میں Maven عالمی طور پر انسٹال ہے:
   ```cmd
   mvn clean install
   ```

3. **ماحول کے متغیرات سیٹ کریں** (اوپر "API key حاصل کریں" والا حصہ دیکھیں)

4. **MCP Calculator Service شروع کریں**:
   کلائنٹ سے پہلے منسلک کیلکولیٹر سرور شروع کریں۔ اس کا Streamable HTTP
   endpoint یہ ہے `http://127.0.0.1:8080/mcp`.

## ایپلیکیشن چلائیں

Windows پر:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

macOS پر/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## ایپلیکیشن کیا کرتی ہے

یہ ایپلیکیشن کیلکولیٹر سروس کے ساتھ تین بنیادی تعاملات دکھاتی ہے:

1. **جمع**: 24.5 اور 17.3 کا مجموعہ نکالتا ہے
2. **مربع جذر**: 144 کا مربع جذر نکالتا ہے
3. **مدد**: دستیاب کیلکولیٹر فنکشنز دکھاتا ہے

## متوقع آؤٹ پٹ

کامیابی سے چلنے پر، آپ کو اس سے ملتا جلتا آؤٹ پٹ نظر آنا چاہیے:
ماڈل کے الفاظ اور ٹول کے انتخاب مختلف ہو سکتے ہیں۔

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## مسائل کا ازالہ

### عام مسائل

1. **"OPENAI_API_KEY ماحول کا متغیر سیٹ نہیں ہے"**
   - سیٹ کریں `OPENAI_API_KEY` اسی ٹرمینل میں جہاں آپ ایپلیکیشن چلاتے ہیں۔
   - اگر آپ نیا ٹرمینل کھولیں تو ایپلیکیشن چلانے سے پہلے اسے دوبارہ سیٹ کریں۔

2. **سے کنکشن مسترد ہو گیا `127.0.0.1:8080`**
   - یقینی بنائیں کہ MCP کیلکولیٹر سروس پورٹ 8080 پر چل رہی ہے
   - دیکھیں کہ آیا کوئی دوسری سروس پورٹ 8080 استعمال کر رہی ہے

3. **"توثیق ناکام ہوگئی"**
   - تصدیق کریں کہ آپ کی API key درست ہے
   - چیک کریں کہ `OPENAI_BASE_URL` آپ کے مطلوبہ endpoint سے مطابقت رکھتا ہے

4. **Maven build کی خرابیاں**
   - یقینی بنائیں کہ آپ Java 25 LTS استعمال کر رہے ہیں: `java -version`
   - build صاف کرنے کی کوشش کریں: `mvnw clean`

### ڈیبگنگ

ڈیبگ لاگنگ فعال کرنے کے لیے، چلاتے وقت درج ذیل JVM آرگیومنٹ شامل کریں:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

لاگز میں درخواست کا ڈیٹا ہو سکتا ہے؛ غیر حساس مثالیں استعمال کریں اور انہیں
شیئر کرنے سے پہلے ان کا جائزہ لیں۔

## کنفیگریشن

ایپلیکیشن اس طرح کنفیگر کی گئی ہے:

- استعمال کریں `MiniMax-M3.1-Flash` پہلے سے طے شدہ طور پر؛ سیٹ کریں `MINIMAX_MODEL_ID=MiniMax-M3` اس کے لیے
  دوسرا موجودہ ماڈل
- واضح طور پر کنفیگر کردہ پرانی یا حسبِ ضرورت `MINIMAX_MODEL_ID` قدروں کو برقرار رکھیں؛
  دستیابی آپ کے endpoint پر منحصر ہے
- اس سے جڑیں `OPENAI_BASE_URL` جب یہ سیٹ ہو؛ بصورتِ دیگر استعمال کریں `https://api.minimaxi.com/v1` جب `MINIMAX_REGION=cn_zh`، یا `https://api.minimax.io/v1` پہلے سے طے شدہ طور پر
- MCP سروس سے اس پتے پر جڑیں `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- درخواستوں کے لیے 60 سیکنڈ کا ٹائم آؤٹ استعمال کریں

## انحصارات

اس پروجیکٹ میں استعمال ہونے والے اہم انحصارات:
- **LangChain4j**: AI انٹیگریشن اور ٹول مینجمنٹ کے لیے
- **LangChain4j MCP**: Model Context Protocol سپورٹ کے لیے
- **LangChain4j OpenAI official**: MiniMax OpenAI-compatible API انٹیگریشن کے لیے
- **Spring Boot**: ایپلیکیشن فریم ورک اور dependency injection کے لیے

## کلاؤڈ اسناد کے بغیر ٹیسٹ کریں

چلائیں `mvn clean verify` مقامی mocks کے خلاف model-request ٹیسٹ چلانے کے لیے،
اور موجودہ پروٹوکول کا MCP fixture ٹیسٹ، جو پروڈکشن کلائنٹ فیکٹری کو آزماتا ہے۔
MiniMax یا Azure کو کوئی درخواست نہیں بھیجی جاتی۔ لائیو ماڈل کالز کے لیے آپ کی
اپنی اسناد درکار ہیں، اور آف لائن ٹیسٹ سوٹ ان کی تصدیق نہیں کرتا۔

## لائسنس

ریپوزٹری کا [لائسنس](../../../../../../LICENSE) تفصیلات کے لیے دیکھیں۔

## اپنی سمجھ جانچیں

کیا آف لائن ٹیسٹ یہ ثابت کرتا ہے کہ آپ کی فراہم کنندہ کی اسناد کام کرتی ہیں؟ نہیں۔ لائیو کالز
کے لیے آپ کی اپنی اسناد اور ایک دستیاب تعیناتی درکار ہے۔

## خلاصہ

کلائنٹ ماڈل کو MCP سرور کے فراہم کردہ کیلکولیٹر ٹولز سے جوڑتا ہے۔

## اگلا مرحلہ

آگے بڑھیں [VS Code میں سرور استعمال کرتے ہوئے۔](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
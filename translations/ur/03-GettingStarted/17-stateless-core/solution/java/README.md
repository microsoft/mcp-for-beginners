# جاوا کے ساتھ اسٹیٹ لیس بنیادی حصہ

> یہ سبق اس معیار کے لیے ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

دریافت، ہر درخواست کا میٹا ڈیٹا، واضح ہینڈلز، اور ریپلیکس کے درمیان
سرکاری MCP Java SDK کے ساتھ اجازت کاری سیکھیں۔ پڑھیں
[سبق اور صرف مقامی شناخت سے متعلق تنبیہ](../../README.md) HTTP
موڈ چلانے سے پہلے۔

یہ پورٹ صرف SDK کا جدید API استعمال کرتا ہے، `io.modelcontextprotocol.modern`۔ یہ
لیگیسی `io.modelcontextprotocol.server` اور
`io.modelcontextprotocol.client` پیکیجز یا Spring استعمال نہیں کرتا۔ یہ Python،
TypeScript، اور C# کے حلوں جیسا برتاؤ کرتا ہے اور انہی زبانوں سے آزاد ٹیسٹ پاس کرتا ہے۔

## ضروریات اور سیٹ اپ

معیاری لائبریری کے ٹیسٹ رنرز کے لیے Eclipse Temurin JDK 25.0.5.1+2، Apache Maven 3.9.x، اور Python 3.13.17 استعمال کریں۔ اس ڈائریکٹری میں:
یہ اس کے ساتھ کمپائل ہوتا ہے

```powershell
mvn -B -ntp clean verify
```

یہ کمپائل ہوتا ہے `--release 25`، تین JUnit ٹیسٹ چلاتا ہے، اور دو
قابلِ اجرا JAR بناتا ہے: `target\server.jar` اور `target\client.jar`۔ کمپائلیشن میں
تنبیہات کو غلطیاں سمجھا جاتا ہے۔

مقررہ ورژنز یہ ہیں:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` اور Jackson 3 JSON
  میپر).
- `tomcat-embed-core` 11.0.29، وہ servlet کنٹینر جو SDK چلاتا ہے
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20، جو stderr پر لاگ کرتا ہے تاکہ STDIO صاف رہے۔
- JUnit 6.1.3۔

SDK خود اس پر انحصار کرتا ہے `reactor-core` 3.9.0-RC1، جو وہ ورژن ہے جسے
`mcp-core` 2.2.0 مقرر کرتا ہے۔ یہ نمونہ اسے اووررائیڈ نہیں کرتا۔

سورس فائلیں یہاں موجود ہیں `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` اس میں دو ٹولز اور مشترکہ باسکٹ اسٹور ہے:
  سرور کے جاری کردہ ہینڈلز جو کال کرنے والے سے منسلک ہیں، 300 سیکنڈ کی میعاد، اور
  100 باسکٹ کی حد۔
- `StatelessServer.java` ایک SDK چلاتا ہے `McpServer` STDIO پر، یا `--http`
  گیٹ وے کے پیچھے دو Tomcat ریپلیکس چلاتا ہے۔
- `LocalBoundary.java` ایک servlet فلٹر ہے جس میں Origin، Host، اور
  تدریسی ٹوکن کی جانچیں ہیں۔ یہ کال کرنے والے کو ٹرانسپورٹ کے ذریعے SDK تک پہنچاتا ہے
  سیاق و سباق۔
- `Gateway.java` ایک راؤنڈ رابن HTTP گیٹ وے ہے جو ہر جواب میں ایک `X-Replica` ہیڈر
  شامل کرتا ہے۔
- `StatelessClient.java` SDK کلائنٹ ہے: دریافت، غیر معاون ورژن کی
  جانچ، کیش کے اشارے، اور ایسا ہینڈل جو دوسرے ریپلیکا پر بھی کام جاری رکھتا ہے۔

## چلائیں

```powershell
java -jar target\client.jar
```

کلائنٹ چلاتا ہے `target\server.jar` STDIO پر اور یہ دکھاتا ہے:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

کلائنٹ ریویژن مقرر کرتا ہے اور حقیقی دریافت کرتا ہے، کسی لیگیسی
متبادل کے بغیر۔

HTTP کے لیے، اس سرور کو چلتا رہنے دیں:

```powershell
java -jar target\server.jar --http
```

یہ دکھاتا ہے `{"url":"http://127.0.0.1:8017/mcp"}`۔ استعمال کریں `--port 0` منتخب کرنے کے لیے
خالی پورٹ۔ دوسرے ٹرمینل میں:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

یہ توقع رکھیں `Created on A; continued on B` (یا `B` پھر `A`) اور
`Documents: guide`۔ Ctrl+C سے سرور بند کریں۔

## تصدیق کریں

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

یہ توقع رکھیں:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **پروٹوکول ٹیسٹ:** پانچ ٹیسٹ کامیاب۔
- **ٹرانسکرپٹ ٹیسٹ:** ایک کامیاب ٹیسٹ جو تمام نو مراحل کو دوبارہ چلاتا ہے
  مشترکہ وائر ٹرانسکرپٹ۔
- **انسپکٹر:** درج ذیل دو ٹولز اسی ترتیب سے دکھاتا ہے: `create_basket` پھر
  `add_document`.

ٹیسٹ اپنے سرور خود شروع اور بند کرتے ہیں۔ API کی بنیاد اور شواہد کی
حدود [سبق](../../README.md#inspector-and-source-provenance).

## یہاں Java SDK کیا کرتا ہے اور کیا نہیں

SDK پروٹوکول کا بنیادی حصہ سنبھالتا ہے۔ یہ نمونہ ان کاموں کے لیے اس پر انحصار کرتا ہے:

- `server/discover` اور ہر درخواست کا `_meta` لفافہ۔ ایسی درخواست جس میں
  `_meta` موجود نہ ہو، Invalid Params (`-32602`)دیتی ہے۔ غیر معاون ورژن پر
  `-32022`آتا ہے، جس میں معاون ورژنز درج ہوتے ہیں `data.supported`.
- کیش کے اشارے۔ `ToolsFeature.ofSync` طے شدہ طور پر `tools/list` کو `ttlMs=0` اور
  `cacheScope=private`۔ ریپوزٹری ٹولز کو ایک مقررہ ترتیب میں واپس کرتی ہے۔
- جانچنا کہ `Mcp-Method` اور `Mcp-Name` ہیڈرز باڈی سے مطابقت رکھتے ہیں، اور عدم مطابقت پر
  `-32020` جاری کیا جاتا ہے۔
- ہر ٹول کی ان پٹ
  اور آؤٹ پٹ اسکیماؤں کے مطابق ٹول کے دلائل اور ساختہ نتائج کی توثیق کرنا۔
- کے ذریعے Host ہیڈر کی جانچ `DefaultServerTransportSecurityValidator`.
- HTTP پر، کوئی سیشن ہیڈر نہیں ہوتا۔ ہر درخواست الگ سنبھالی جاتی ہے، اس لیے
  گیٹ وے اسے کسی بھی ریپلیکا کو بھیج سکتا ہے۔

نمونہ خود کچھ چیزیں شامل کرتا ہے، اور کچھ حصے نافذ نہیں کیے گئے:

- **Origin کی توثیق.** سبق صرف `http` Origins قبول کرتا ہے،
  `localhost` یا `127.0.0.1`؛ خالی اور غیر لوپ بیک Origins کو 403 ملتا ہے۔
- **کال کرنے والے کی شناخت.** بیئرر ٹوکن سے کال کرنے والے کی میپنگ نمونے کا کوڈ ہے اور
  صرف تدریس کے لیے دستاویزی کردہ دو مقامی ٹوکن قبول کرتی ہے۔ SDK وہ
  `contextExtractor` ہُک فراہم کرتا ہے جو کال کرنے والے کو ٹولز تک پہنچاتا ہے۔ STDIO پر
  ہیڈرز نہیں ہوتے، اس لیے کال کرنے والا `local-process`.
- **غیر معاون ورژن کی جانچ.** SDK کلائنٹ ہمیشہ اپنا پروٹوکول ورژن بھیجتا ہے۔ کلائنٹ
  درخواست کا لفافہ `1900-01-01` خود بناتا ہے اور اسے
  SDK ٹرانسپورٹ کے `exchange` میتھڈ کے ذریعے بھیجتا ہے۔
- **ریپلیکس اور گیٹ وے.** دونوں ریپلیکس ایک ہی JVM میں چلتے ہیں اور باسکٹ
  اسٹور اور وہ کلید مشترک رکھتے ہیں جو متعدد راؤنڈ ٹرپ والی درخواست کی حالت کو سیل کرتی ہے۔ الگ الگ
  پروسیسز کے بیڑے کو ڈیٹابیس اور ترتیب دی گئی مشترکہ کلید درکار ہوگی۔
  گیٹ وے نمونے کا کوڈ ہے، SDK کا حصہ نہیں۔
- **استعمال میں نہیں لایا گیا.** متعدد راؤنڈ ٹرپ والی درخواستیں (`input_required`),
  `subscriptions/listen`، اور وسائل SDK کے زیرِ معاون ہیں مگر استعمال نہیں کیے گئے
  اس سبق میں، اس لیے ٹیسٹ ان کی جانچ نہیں کرتے۔
- **معاون نہیں.** Tasks ایکسٹینشن Java SDK 2.2.0 میں معاون نہیں ہے
  ([سرور](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [کلائنٹ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  یہ نمونہ ایکسٹینشن کی معاونت کا کوئی دعویٰ نہیں کرتا۔
- **API کا استحکام.** جدید API میں 3.0 تک معمولی ریلیزز کے دوران تبدیلی ہو سکتی ہے۔
- **عارضی ڈائریکٹریز.** Tomcat یہاں خالی عارضی ڈائریکٹریز بناتا ہے
  `%TEMP%\mcp-for-beginners-17-java`۔ آپ انہیں اجرا کے بعد حذف کر سکتے ہیں۔

## منتقلی میں فرق

یہ 2025-11-25 ریویژن کے لیے لکھے گئے Java سرور سے تبدیلیاں ہیں۔
ماخذ:
[Java SDK 2.2.0 کے ریلیز نوٹس](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
اور [specification changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x سلسلے کے اندر API کی تبدیلیوں کے لیے دیکھیں
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API کا انتخاب.** 2025-11-25 کے دور کا سرور لیگیسی
  `io.modelcontextprotocol.server.McpServer`استعمال کرتا ہے۔ یہ سرور استعمال کرتا ہے
  `io.modelcontextprotocol.modern.server.McpServer`۔ آپ پروٹوکول کا انتخاب
  پیکیج منتخب کرکے کرتے ہیں؛ خودکار طور پر کچھ نہیں بدلتا۔
- **ہینڈ شیک.** اور `initialize` کا `notifications/initialized` تبادلہ ختم ہو گیا ہے۔ جدید سرور
  کو غیر معاون ورژن کے ساتھ مسترد کرتا ہے `initialize` کی خرابی۔ کلائنٹس کال کرتے ہیں
  ، یا براہِ راست درخواست بھیجتے ہیں۔ `server/discover`۔
- **صلاحیتیں اور ورژن.** یہ ایک بار فی کنکشن طے کیے جاتے تھے۔ اب
  ہر درخواست انہیں اس میں لے کر آتی ہے `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`، اور
  `clientInfo`).
- **سیشنز.** کوئی `Mcp-Session-Id` ہیڈر نہیں اور فی سیشن کوئی حالت نہیں۔
  سرور کوئی سیشن ہیڈر نہیں بھیجتا۔ حالت سرور کے جاری کردہ ہینڈلز میں ہوتی ہے
  جو کال کرنے والے سے منسلک ہوتے ہیں۔
- **HTTP ہیڈرز.** کلائنٹس بھیجتے ہیں `Mcp-Method` اور `Mcp-Name`، جبکہ سرور
  انہیں باڈی سے ملا کر جانچتا ہے۔
- **کیٹلاگز.** سرور پر رجسٹر کردہ وضاحتوں کی جگہ
  آپ کے نافذ کردہ ریپوزٹریز لیتی ہیں، مثلاً `McpSyncToolRepository`، جن میں کیش کے
  اشارے ہوتے ہیں۔
- **سرور سے کلائنٹ کی جانب درخواستیں.** سیمپلنگ، ایلیسیٹیشن، روٹس، اور پنگ کی جگہ
  نتائج نے لے لی ہے۔ روٹس، سیمپلنگ، اور لاگنگ `input_required` فرسودہ قرار دیے گئے ہیں۔
  ۔

لیگیسی اسٹیٹ لیس آپشن (`McpStatelessSyncServer` کے ساتھ
`HttpServletStatelessServerTransport`) 2026-07-28 کا پروٹوکول نہیں ہے۔ یہ اب بھی
2025-11-25 اور اس سے پہلے کے ریویژنز بولتا ہے۔ 2.2.0 کے ریلیز نوٹس میں کہا گیا ہے کہ جدید
پیکیج موجود ہے "تاکہ اس 'جدید، اسٹیٹ لیس' پروٹوکول کو
'لیگیسی، اسٹیٹ لیس' نفاذ سے الگ شناخت دی جا سکے"۔ اگر آپ Spring AI 2.1.0 استعمال کرتے ہیں تو
`MODERN` موڈ واضح طور پر منتخب کریں؛ لیگیسی طے شدہ ترتیب سرور کو اس کے مطابق نہیں بناتی
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
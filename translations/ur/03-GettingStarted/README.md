# شروع کریں

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![اپنا پہلا MCP سرور بنائیں](../../../translated_images/ur/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_

## آپ کا تعلیمی راستہ

پہلے مکمل کریں [بنیادی تصورات](../01-CoreConcepts/README.md)۔ پھر ان
اسباق کو ترتیب سے مکمل کریں۔ ایک **سرور** ٹولز یا ڈیٹا فراہم کرتا ہے؛ ایک **کلائنٹ** اس سے منسلک ہوتا ہے
۔ ایک بڑا لسانی ماڈل (LLM) پہلے دو اسباق کے لیے اختیاری ہے۔
Stdio کا مطلب معیاری ان پٹ اور آؤٹ پٹ ہے: وہ سلسلے جنہیں میزبان تبادلے کے لیے استعمال کرتا ہے
مقامی سرور کے عمل کے ساتھ پیغامات کا۔

1. [اپنا پہلا سرور بنائیں](01-first-server/README.md).
2. [ایک کلائنٹ بنائیں](02-client/README.md).
3. [اپنے کلائنٹ میں LLM شامل کریں](03-llm-client/README.md).
4. [Visual Studio Code میں سرور استعمال کریں](04-vscode/README.md).
5. [مقامی stdio ٹرانسپورٹ استعمال کریں](05-stdio-server/README.md).
6. [Streamable HTTP استعمال کریں](06-http-streaming/README.md).
7. [سرور کا معائنہ اور ڈیبگ کریں](13-mcp-inspector/README.md).

اگلا مطالعہ کریں [MCP سیکیورٹی](../02-Security/README.md)، پھر
[سادہ توثیق](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)، اور
[Microsoft Entra سیکیورٹی](../05-AdvancedTopics/mcp-security-entra/README.md).
اس کے لیے یہاں واپس آئیں [ٹیسٹنگ](08-testing/README.md) اور
[تعیناتی](09-deployment/README.md)، پھر آگے بڑھیں
[عملی نفاذ](../04-PracticalImplementation/README.md).

### اختیاری راستے

دریافت کریں [Microsoft Foundry Toolkit](07-aitk/README.md) یا
[دیگر MCP میزبانوں کو](12-mcp-hosts/README.md) جب آپ مقامی سرور چلا سکیں۔
بنیادی راستہ مکمل کرنے کے بعد آزمائیں [سرور کا جدید استعمال](10-advanced/README.md),
[بغیر حالت کی درخواستیں اور واضح ہینڈلز](17-stateless-core/README.md),
[متعدد مراحل پر مشتمل صارف کا اِن پٹ](18-multi-round-trip/README.md) (بشمول
URL موڈ: اسناد ظاہر کیے بغیر براؤزر میں پوچھیں),
[سبسکرپشنز اور تبدیلی کے ایونٹس](19-subscriptions/README.md),
[نومبر کے پیئر کو منتقل کریں اور ثابت کریں کہ کون سا پروٹوکول چلا](20-migrate-legacy-peer/README.md)، یا
[MCP Apps](15-mcp-apps/README.md)۔ یہ ابتدائی راستے سے آگے کے موضوعات ہیں۔

علیحدہ Sampling ڈیموز ہٹا دیے گئے ہیں۔ دیکھیں
[سبق 3.14 کہاں منتقل ہوا](14-sampling/README.md): 3.18 میں صارف سے پوچھیں، یا کال کریں
5.6 میں براہِ راست ایک ماڈل کو۔

**اختیاری — کلاؤڈ درکار ہے:** [Foundry Toolbox کیا ہے؟](16-foundry-toolbox/README.md)
Microsoft Foundry toolbox میں موجود ٹولز کی فہرست دیتا ہے۔ اس کے لیے Azure کے (معاوضہ طلب وسائل)
درکار ہیں اور یہ مفت ابتدائی کورس کا حصہ نہیں ہے۔

ماڈل کانٹیکسٹ پروٹوکول (MCP) ایک کھلا پروٹوکول ہے جو معیاری بناتا ہے کہ ایپلی کیشنز LLMs کو سیاق و سباق کیسے فراہم کرتی ہیں۔ MCP کو AI ایپلی کیشنز کے لیے USB-C پورٹ کی طرح سمجھیں—یہ AI ماڈلز کو مختلف ڈیٹا ذرائع اور ٹولز سے منسلک کرنے کا معیاری طریقہ فراہم کرتا ہے۔

## تعلیمی مقاصد

اس سبق کے اختتام تک، آپ یہ کر سکیں گے:

- C میں MCP کے لیے ترقیاتی ماحول ترتیب دیں#, Java، Python، TypeScript، اور JavaScript
- حسبِ ضرورت خصوصیات کے ساتھ بنیادی MCP سرورز بنائیں اور تعینات کریں (وسائل، پرامپٹس، اور ٹولز)
- ایسی میزبان ایپلی کیشنز بنائیں جو MCP سرورز سے منسلک ہوں
- MCP نفاذات کی جانچ اور ڈیبگ کریں
- سیٹ اپ کے عام مسائل اور ان کے حل سمجھیں
- اپنے MCP نفاذات کو مقبول LLM سروسز سے منسلک کریں

## اپنا MCP ماحول ترتیب دینا

MCP کے ساتھ کام شروع کرنے سے پہلے، اپنے ترقیاتی ماحول کو تیار کرنا اور بنیادی طریقۂ کار سمجھنا اہم ہے۔ یہ حصہ آپ کو ابتدائی سیٹ اپ کے مراحل سے گزارے گا تاکہ MCP کے ساتھ آپ کا آغاز آسان ہو۔

### پیشگی تقاضے

MCP کی ترقی شروع کرنے سے پہلے، یقینی بنائیں کہ آپ کے پاس یہ چیزیں موجود ہیں:

- **ترقیاتی ماحول**: اپنی منتخب کردہ زبان کے لیے (C#، Java، Python، TypeScript، یا JavaScript)
- **IDE/ایڈیٹر**: Visual Studio، Visual Studio Code، IntelliJ، Eclipse، PyCharm، یا کوئی بھی جدید کوڈ ایڈیٹر
- **پیکیج مینیجرز**: NuGet، Maven/Gradle، pip، یا npm/yarn
- **API کیز**: صرف ان مثالوں کے لیے جو کسی بیرونی AI سروس کو کال کرتی ہیں؛ پہلے
  مقامی سرور اور کلائنٹ کے لیے کسی کی ضرورت نہیں۔ کیز کو سورس کنٹرول سے باہر رکھیں۔


### سرکاری SDKs

آنے والے ابواب میں آپ Python، TypeScript،
Java اور .NET کے ذریعے بنائے گئے حل دیکھیں گے۔ یہ رہے سرکاری SDKs۔

MCP کے لیے SDK سپورٹ `2026-07-28` ہر زبان کے لیے الگ الگ جاری کی جا رہی ہے۔
کوئی مثال چلانے سے پہلے، اس کے پیکیج ورژن اور SDK کے ریلیز نوٹس میں
معاونت یافتہ پروٹوکول نظرثانیوں کی جانچ کریں۔ دیکھیں
[سرکاری SDK فہرست](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft کے اشتراک سے برقرار رکھا جاتا ہے
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI کے اشتراک سے برقرار رکھا جاتا ہے
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - سرکاری TypeScript نفاذ
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - سرکاری Python نفاذ (`MCPServer`، جسے کہا جاتا تھا `FastMCP` SDK 2.x سے پہلے)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - سرکاری Kotlin نفاذ
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI کے اشتراک سے برقرار رکھا جاتا ہے
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - سرکاری Rust نفاذ
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - سرکاری Go نفاذ

## اپنی سمجھ جانچیں

1. MCP کلائنٹ اور MCP سرور میں کیا فرق ہے؟
2. کون سا ٹرانسپورٹ مقامی سرور کو ذیلی عمل کے طور پر شروع کرتا ہے؟
3. سرور کو دوسرے صارفین کے لیے دستیاب کرنے سے پہلے آپ کو کس چیز کا مطالعہ کرنا چاہیے؟

MCP کلائنٹ ایک سرور سے منسلک ہوتا ہے، جو ٹولز جیسی صلاحیتیں فراہم کرتا ہے۔
stdio ٹرانسپورٹ ایک مقامی ذیلی عمل استعمال کرتا ہے۔ سرور کو
دوسروں کے لیے دستیاب کرنے سے پہلے سیکیورٹی کے مرحلے کا مطالعہ کریں۔

## اہم نکات

- زبان کے لحاظ سے مخصوص SDKs کے ساتھ MCP ترقیاتی ماحول ترتیب دینا آسان ہے
- MCP سرورز بنانے میں واضح اسکیما کے ساتھ ٹولز تخلیق اور رجسٹر کرنا شامل ہے
- MCP کلائنٹس توسیع شدہ صلاحیتوں سے فائدہ اٹھانے کے لیے سرورز اور ماڈلز سے منسلک ہوتے ہیں
- قابلِ اعتماد MCP نفاذات کے لیے ٹیسٹنگ اور ڈیبگنگ ضروری ہیں
- تعیناتی کے اختیارات مقامی ترقی سے لے کر کلاؤڈ پر مبنی حل تک ہیں

## مشق

ہمارے پاس نمونوں کا ایک مجموعہ ہے جو اس حصے کے تمام ابواب میں موجود مشقوں کی تکمیل کرتا ہے۔ مزید یہ کہ ہر باب کی اپنی مشقیں اور اسائنمنٹس بھی ہیں

- [Java کیلکولیٹر](./samples/java/calculator/README.md)
- [.NET کیلکولیٹر](./samples/csharp/README.md)
- [JavaScript کیلکولیٹر](./samples/javascript/README.md)
- [TypeScript کیلکولیٹر](./samples/typescript/README.md)
- [Python کیلکولیٹر](./samples/python/README.md)

## اضافی وسائل

- [Azure پر Model Context Protocol استعمال کرتے ہوئے ایجنٹس بنائیں](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## اگلا کیا ہے

پہلے سبق سے آغاز کریں: [اپنا پہلا MCP سرور بنانا](01-first-server/README.md)

Inspector کے بعد، سیکیورٹی اور ٹیسٹنگ کے مراحل پر عمل کریں
[آپ کے تعلیمی راستے میں](#your-learning-path) ماڈیول 4 جاری رکھنے سے پہلے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
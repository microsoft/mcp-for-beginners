# ‎.NET کے نمونوں کو مقامی طور پر آزمائیں

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
یہ آفیشل C# SDK 2.4.1 استعمال کرتا ہے۔

## آپ کیا سیکھیں گے

اس اختیاری، درمیانی درجے کے حوالے کو اس کے ساتھ استعمال کریں
[جانچ اور ڈیبگنگ](../../08-testing/README.md).
یہ اس سبق کے 45–90 منٹ کے تخمینے کا حصہ ہے، جس میں سیٹ اپ کا وقت شامل نہیں۔
آپ نمونے بنائیں گے، پانچ سرورز پر ایک مقامی جانچ چلائیں گے، اور فرق بتائیں گے کہ
کسی ٹول کا نتیجہ ہے یا براہِ راست ماڈل کی جانچ کا۔

## پیشگی تقاضے

مکمل کریں [.NET کا پہلا سرور](../../01-first-server/solution/dotnet/README.md).
کلائنٹس، ٹولز اور ٹرانسپورٹس کا اعادہ کرنے کے لیے دیکھیں
[بنیادی تصورات](../../../01-CoreConcepts/README.md).
مکمل ریپوزٹری کلون، PowerShell 7، اور
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15)۔ صرف runtime سے نمونے نہیں بنائے جا سکتے۔

اگر SDK، `PATH`پر موجود نہیں ہے تو `DOTNET_HOST_PATH` کو اس کے `dotnet`
قابلِ اجرا فائل کے طور پر اور `DOTNET_ROOT` کو اس کی انسٹالیشن ڈائریکٹری کے طور پر سیٹ کریں۔

## جانچ کیسے کام کرتی ہے

ایک *ابتدائی جانچ* چند ضروری کارروائیوں کو شروع سے آخر تک جانچتی ہے۔ یہ شروع کرتی ہے
مرتب کردہ Debug اسمبلیاں (DLLs)، ہر سرور کی خصوصیات دریافت کرتی ہے، اور
اس کے ٹولز کو چلاتی ہے۔ ایک مقامی متبادل ماڈل کی درخواست کا جواب دیتا ہے؛ کلاؤڈ
اسناد کی ضرورت نہیں۔

## بنائیں اور چلائیں

### مرحلہ 1: نمونے بنائیں

ریپوزٹری کے روٹ سے، یہ PowerShell بلاک چلائیں:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### مرحلہ 2: ابتدائی جانچ چلائیں

اسی ٹرمینل میں چلائیں:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

کامیاب رَن کی آخری دو سطریں یہ ہیں:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

اگر PowerShell کو SDK نہ ملے تو چلائیں `& $dotnet --list-sdks` اور تلاش کریں
`10.0.404`۔ اگر DLL موجود نہ ہو تو ریپوزٹری کے روٹ سے مرحلہ 1 دوبارہ چلائیں:
رنر تلاش کرتا ہے `bin/Debug/net10.0`، نہ کہ Release بلڈ۔

## جانچوں میں کیا شامل ہے

کلائنٹ درخواست کرتا ہے `2026-07-28` اور کسی پرانے ورژن پر واپس نہیں جاتا۔
یہ استعمال کرتا ہے `server/discover` یہ جاننے کے لیے کہ ہر سرور کن چیزوں کی معاونت کرتا ہے، `tools/list`
اس کے ٹولز کی فہرست بنانے کے لیے، اور `tools/call` ہر ایک کو چلانے کے لیے۔ جانچیں یہ بھی دیکھتی ہیں
نتائج کی اقسام، کیش کی معلومات، دہرائے جانے پر یکساں ترتیب، اور غیر معاون
ورژن کی خرابی (`-32022`)۔ HTTP درخواستوں میں ان کی اپنی روٹنگ کی معلومات ہوتی ہیں؛
انہیں پرانے طرز کے ابتدائی مصافحے یا سیشن ہیڈر کی ضرورت نہیں۔

حسابی یونٹ ٹیسٹ کیلکولیٹر کو براہِ راست جانچتے ہیں، جس میں اولی اعداد
اور صفر سے تقسیم بھی شامل ہیں۔ بنیادی کلائنٹ کو یہ دکھانا چاہیے `Result: Sum 4`۔
ماڈل کلائنٹ کے لیے، متبادل پروگرام کال کرنے کی درخواست کرتا ہے `add`؛ باہمی منظوری کے بغیر
کلائنٹ MCP سرور کو بھیجنے سے پہلے اس کال کو مسترد کر دیتا ہے۔

رنر اصل `02-client/client_example_csharp.cs`
کو ایک عارضی پروجیکٹ میں مرتب بھی کرتا ہے اور حقیقی stdio سرور کے خلاف چلاتا ہے۔

تین معاہداتی جانچیں SDK کے ایسے رویّے کو متعین کرتی ہیں جسے ورژن کی تبدیلی بدل سکتی ہے۔
ہر جانچ ایک اِن پراسیس سرور اور کلائنٹ چلاتی ہے اور تار پر موجود JSON پڑھتی ہے:

- **پروٹوکول کا تعین.** ایک کلائنٹ جس میں `McpClientOptions.ProtocolVersion` کو
  `2026-07-28` پر سیٹ کیا گیا ہو، ہر درخواست میں وہ ورژن بھیجتا ہے `_meta`۔ ایسے سرور کے خلاف
  جو صرف معاونت کرتا ہو `2025-11-25`، یہ
  `initialize`.
- **قابلِ قدر آؤٹ پٹ.** ایک `null` رکن، جس کی ٹول کے آؤٹ پٹ
  اسکیما میں ضرورت ہو، اسے `null`لکھا جاتا ہے، اور ایک اسکیلر `null` نتیجہ
  قبول کیا جاتا ہے۔ ایسی اسکیما جو `null` کی اجازت نہ دے، اسے مسترد کرتی ہے۔
- **تشریح شدہ مواد.** مواد `annotations` (سامعین اور ترجیح) اور
  وسائل کے لنک `icons` کا سفرِ واپسی درست رہتا ہے۔ نامعلوم سامعین کا کردار مسترد کر دیا جاتا ہے۔

قابلِ قدر اور تشریح شدہ مواد کی جانچیں C# SDK 2.4.0 میں ناکام ہوتی ہیں، جس نے
درکار `null` ارکان کو حذف کر دیا تھا اور تشریح شدہ مواد کے لیے `-32603` واپس کیا تھا۔ ورژن
2.4.1 نے دونوں مسائل درست کیے۔

یہ سرور وسائل یا پرامپٹس نہیں بلکہ ٹولز کی تشہیر کرتے ہیں۔ ٹیسٹ سوٹ
براہِ راست کلاؤڈ کالز، Docker، تعیناتی، انٹرایکٹو ایڈیٹرز یا مقامی
وقت سے پہلے اشاعت (ایک خودمختار قابلِ اجرا فائل بنانا).
کسی سند یا قابلِ معاوضہ سروس کی ضرورت نہیں۔

## Inspector CLI کی جانچیں

کسی انفرادی نتیجے کا خود معائنہ کرنے کے لیے، Node.js 26.14.0 LTS اور
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
استعمال کریں۔ یہ اختیاری مرحلہ SDK ٹیسٹوں سے الگ ہے۔

پاس کریں `--protocol-era modern` اس سبق کے پروٹوکول کو جانچنے کے لیے۔ ایک
مرتب کردہ DLL چلائیں، نہ کہ `dotnet run` تاکہ بلڈ کا آؤٹ پٹ کنکشن پر ظاہر نہ ہو
۔ اگر آپ کی رجسٹری میں پن شدہ Inspector
ورژن موجود نہیں تو پرانے ورژن کے بجائے اسی سے مطابقت رکھنے والی سورس ریلیز استعمال کریں۔

پیروی کریں [Inspector کی سورس سے بلڈ کرنے کی گائیڈ](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
ورژن کی جانچ تک۔ اس PowerShell سیشن میں، `$inspector` میں موجود ہے
تعمیر شدہ CLI فائل کا مطلق راستہ۔ اس ریپوزٹری کے روٹ پر واپس جائیں،
پھر پہلے سرور کے ٹولز کی فہرست بنائیں اور چلائیں `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

فہرست میں یہ شامل ہے `add`؛ کال متنی نتیجہ دیتی ہے `Sum 6`۔ HTTP کے لیے،
پہلے HTTP نمونہ شروع کریں اور قابلِ اجرا فائل اور DLL کے آرگیومنٹس کی جگہ
`http://127.0.0.1:3001/mcp --transport http`استعمال کریں۔ ٹول کا نام `add_numbers`;
اس کا نتیجہ متن ہے `6`۔ CLI کا JSON آؤٹ پٹ ٹول کے ڈیٹا کو اس میں لپیٹتا ہے `result`.
یہ کمانڈز انٹرایکٹو Inspector UI کی جانچ نہیں کرتیں۔

## مقامی انحصارات کی جانچ

پروجیکٹس اور ان کے زیرِ استعمال پیکیجز کی جانچ کے لیے، وہی
PowerShell سیشن استعمال کریں جو مرحلہ 1 میں استعمال کیا تھا:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

اسکینر کا آؤٹ پٹ بھی پڑھیں اور اس کا ایگزٹ کوڈ بھی۔ کامیاب کمانڈ بھی
کمزور پیکیجز کی اطلاع دے سکتی ہے؛ مشاورتی ماخذ دستیاب نہ ہونا
اسکین کے صاف ہونے کا ثبوت نہیں۔

## اپنی سمجھ جانچیں

نقلی ماڈل کال ٹول کیوں نہیں چلاتی؟ ٹیسٹ باہمی منظوری کے بغیر چلتا ہے،
اس لیے کلائنٹ مجوزہ کال مسترد کر دیتا ہے۔

## خلاصہ اور اگلا مرحلہ

مقامی جانچیں براہِ راست ماڈل کو کال کیے بغیر ایک حقیقی کلائنٹ کو نمونوں سے جوڑتی ہیں۔
واپس جائیں [جانچ اور ڈیبگنگ](../../08-testing/README.md) تاکہ
اپنے سرور کے لیے کوئی جانچ منتخب کریں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# اسٹینڈ الون MCP کلائنٹ کی مثالیں

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ اسٹینڈ الون مثالیں تکمیل کرتی ہیں [کلائنٹ کے ٹیوٹوریل کی](./README.md).
یہ دیکھنے کے لیے ایک زبان منتخب کریں کہ کلائنٹ سرور کیسے دریافت کرتا ہے اور اس کے ٹولز کو کیسے کال کرتا ہے۔
تمام مثالیں ایک جیسی کارروائیاں فراہم نہیں کرتیں۔

## آپ کیا سیکھیں گے

ٹرانسپورٹ کی شناخت کریں، کلائنٹ شروع کریں، اور اس کے ٹولز کے نتائج کا معائنہ کریں۔

## ضروریات

مکمل کریں [پہلے سرور کے](../01-first-server/README.md) اور
[پہلے کلائنٹ کے](./README.md) اسباق۔ زبان کا رن ٹائم اور
اپنی منتخب کردہ مثال کے لیے درج انحصارات انسٹال کریں۔ Java پہلے سے
چلتے ہوئے سرور سے منسلک ہوتا ہے؛ دوسری مثالیں اپنا سرور معیاری اِن پٹ اور
آؤٹ پٹ کے ذریعے (stdio).

## دستیاب کلائنٹس

### 1. Java کلائنٹ (`client_example_java.java`)

- **ٹرانسپورٹ**: Streamable HTTP
- **ہدف سرور**: `http://127.0.0.1:8080/mcp`
- **خصوصیات**:
  - جدید دریافت اور سرور کی صلاحیتیں
  - ٹولز کی فہرست
  - کیلکولیٹر کی کارروائیاں (جمع، تفریق، ضرب، تقسیم، مدد)
  - ٹول کے نتائج پرنٹ کرتا ہے

**چلانے کے لیے:**

فائل میں اعلان کیا گیا ہے `SDKClient` اور آفیشل جدید Java SDK 2.2.0 استعمال کیا گیا ہے۔
پہلے Java سرور کو شروع کریں، پھر اس اسٹینڈ الون نقل کو اس ڈائریکٹری سے Java 25
اور Maven 3.9.16 کے ساتھ کمپائل کریں۔ یہ PowerShell مثال ایک عارضی
آؤٹ پٹ ڈائریکٹری استعمال کرتی ہے اور حل کے سورس کو تبدیل نہیں کرتی:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

کام مکمل ہونے پر صرف اس مخصوص عارضی ڈائریکٹری کو حذف کریں۔
آؤٹ پٹ میں دستیاب ٹولز اور کیلکولیٹر کی کارروائیوں
اور مدد کے ٹول کے نتائج شامل ہوتے ہیں۔

### 2. C# کلائنٹ (`client_example_csharp.cs`)

- **ٹرانسپورٹ**: Stdio (معیاری اِن پٹ/آؤٹ پٹ)
- **ہدف سرور**: کمپائل شدہ .NET پہلا سرور، جسے اس کے ساتھ شروع کیا گیا ہے `dotnet`
- **خصوصیات**:
  - stdio ٹرانسپورٹ کے ذریعے سرور خودکار طور پر شروع ہوتا ہے
  - ٹولز کی فہرست
  - یہ `add` ٹول (C# SDK اس طریقے کو شائع کرتا ہے `Add` کے طور پر `add`)
  - متن کے نتیجے کا اخذ، اس سے `CallToolResult`

**چلانے کے لیے:** .NET SDK 10.0.404 استعمال کریں۔ اس ڈائریکٹری سے سرور بنائیں،
پھر مثال کے ساتھ ایک کنسول پروجیکٹ بنائیں:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

ٹولز کی فہرست اور `Add 5 + 3 = Sum 8` آؤٹ پٹ میں ظاہر ہوتے ہیں۔
ایک نئی `csharp-example` ڈائریکٹری منتخب کریں تاکہ موجودہ فائلوں پر لکھا نہ جائے۔

### 3. TypeScript کلائنٹ (`client_example_typescript.ts`)

- **ٹرانسپورٹ**: Stdio (معیاری اِن پٹ/آؤٹ پٹ)
- **ہدف سرور**: یہاں سے TypeScript سرور `01-first-server/solution/typescript`
- **خصوصیات**:
  - ٹولز کی فہرست اور `add` ٹول
  - وسائل کے سانچوں کی فہرست اور مطالعہ `greeting://World`
  - پرومپٹس کی فہرست اور `review-code` پرومپٹ
  - کنکشن بند کرتا ہے تاکہ عمل ختم ہو جائے

**چلانے کے لیے:** Node.js 26.14.0 کے ساتھ، کلائنٹ سرور کو اس طرح شروع کرتا ہے
`node build/index.js`، اس لیے اسے first-server TypeScript پروجیکٹ سے چلائیں۔
تصدیق کریں کہ `src/client_example_typescript.ts` نقل کرنے سے پہلے موجود نہیں ہے:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

آؤٹ پٹ میں شامل ہیں `Add 5 + 3 = 8`، ایک استقبالیہ وسیلہ اور جائزے کا پرومپٹ۔
نقل first-server پروجیکٹ کی `src` ڈائریکٹری میں رہتی ہے۔

### 4. Python کلائنٹ (`client_example_python.py`)

- **ٹرانسپورٹ**: Stdio (معیاری اِن پٹ/آؤٹ پٹ)  
- **ہدف سرور**: یہاں سے Python سرور `01-first-server/solution/python`
- **خصوصیات**:
  - Async/کارروائیوں کے لیے await پیٹرن
  - ٹول کی دریافت اور `add` اور `subtract` ٹولز
  - وسائل کے سانچوں کی فہرست اور مطالعہ `greeting://World`

**چلانے کے لیے:** اس ڈائریکٹری سے CPython 3.13.17 اور ورچوئل ماحول استعمال کریں
جس میں MCP Python SDK انسٹال ہو۔ دیکھیں
[Python کے پہلے سرور کی رہنمائی](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

آؤٹ پٹ میں ٹولز، جمع اور تفریق کے نتائج، اور ایک استقبالیہ درج ہیں۔
ساختہ نتائج کی عین نمائندگی SDK پر منحصر ہوتی ہے۔

## عمل درآمد کے طریقوں میں اہم فرق

| زبان | ٹرانسپورٹ | سرور کا آغاز | عمل درآمد | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | بیرونی | ہم وقت | Java MCP SDK |
| C# | Stdio | خودکار | Async/await | .NET MCP SDK |
| TypeScript | Stdio | خودکار | Async/await | Node MCP SDK |
| Python | Stdio | خودکار | AsyncIO | Python MCP SDK |

## اپنی سمجھ جانچیں

کس مثال میں سرور الگ سے شروع کرنا ضروری ہے؟ Java کلائنٹ میں؛ stdio
کلائنٹس اپنے سرور خود شروع کرتے ہیں۔

## خلاصہ

یہ کلائنٹس HTTP یا stdio استعمال کرتے ہوئے دریافت اور ٹول کالز کی مثالیں پیش کرتے ہیں۔

## آگے کیا ہے

جاری رکھیں [LLM کلائنٹ کے سبق کی طرف](../03-llm-client/README.md).

## مسائل کا حل

### عام مسائل

1. **کنکشن سے انکار**: Java کے لیے سرور اور اینڈ پوائنٹ چیک کریں۔
2. **ماڈیول نہیں ملا**: اپنی زبان کے لیے مطلوبہ MCP SDK انسٹال کریں
3. **اجازت مسترد ہوئی**: stdio ٹرانسپورٹ کے لیے فائل کی اجازتیں چیک کریں
4. **ٹول نہیں ملا**: تصدیق کریں کہ سرور متوقع ٹولز نافذ کرتا ہے

### ڈیبگ کرنے کی تجاویز

1. **تفصیلی لاگنگ فعال کریں** اپنے MCP SDK میں
2. **سرور کے لاگز دیکھیں** خرابی کے پیغامات کے لیے
3. **تصدیق کریں کہ ٹول کے نام اور دستخط** کلائنٹ اور سرور میں ایک جیسے ہیں
4. **MCP Inspector کے ساتھ ٹیسٹ کریں** سرور کی فعالیت کی توثیق کے لیے پہلے

## متعلقہ دستاویزات

- [کلائنٹ کا مرکزی ٹیوٹوریل](./README.md)
- [MCP سرور کی مثالیں](../01-first-server/README.md)
- [LLM انٹیگریشن کے ساتھ MCP](../03-llm-client/README.md)
- [MCP کی آفیشل دستاویزات](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
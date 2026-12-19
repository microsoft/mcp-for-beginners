# MCP stdio سرور - .NET حل

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) سرکاری C# SDK 2.4.1 کے ساتھ۔

## جائزہ

یہ حل HTTP listener کھولنے کے بجائے معیاری اِن پٹ اور آؤٹ پٹ کے ذریعے رابطہ کرتا ہے۔ SDK دریافت، ہر درخواست کے لیے ورژن اور صلاحیتوں کا میٹا ڈیٹا، اور `resultType` فیلڈز نافذ کرتا ہے۔

## آپ کیا سیکھیں گے

stdio سرور شروع کریں اور اس کے چار ٹولز کا معائنہ کریں۔

## شرائطِ پیشگی

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (رن ٹائم 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) Inspector 2.18.0 کے لیے
- .NET dependency injection کی بنیادی سمجھ
- جائزہ لیں [stdio سبق](../../README.md).

## سیٹ اپ کی ہدایات

اس ڈائریکٹری سے یہ کمانڈز چلائیں۔

### مرحلہ 1: انحصارات بحال کریں

```bash
dotnet restore
```

### مرحلہ 2: پروجیکٹ بنائیں

```bash
dotnet build
```

## سرور چلانا

stdio سرور پرانے HTTP پر مبنی سرور سے مختلف طریقے سے چلتا ہے۔ ویب سرور شروع کرنے کے بجائے، یہ stdin/stdout کے ذریعے بات چیت کرتا ہے:

```bash
dotnet run
```

**اہم**: سرور رکا ہوا محسوس ہوگا—یہ معمول کی بات ہے! یہ stdin سے JSON-RPC پیغامات کا انتظار کر رہا ہے۔
سرور فراہم کردہ ناموں اور اعداد کو stderr پر لاگ کرتا ہے۔ غیر حساس
مثالیں استعمال کریں اور لاگز شیئر کرنے سے پہلے ان کا جائزہ لیں۔

## سرور کی جانچ

خودکار جانچ کے لیے، مکمل repository clone سے [.NET کی جانچ کی ہدایات](../../../tests/dotnet/README.md) پر عمل کریں۔ وہ protocol version کو مقرر کرتی ہیں `2026-07-28` اور دریافت اور چاروں ٹولز کی جانچ کرتی ہیں۔

### طریقہ 1: MCP Inspector استعمال کرنا (تجویز کردہ)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

یہ کام کرے گا:
1. آپ کے سرور کو subprocess کے طور پر چلائے گا
2. جانچ کے لیے ویب انٹرفیس کھولے گا
3. آپ کو سرور کے تمام ٹولز کی انٹرایکٹو جانچ کرنے دے گا

### طریقہ 2: براہِ راست کمانڈ لائن سے جانچ

انٹرایکٹو UI کھولے بغیر ٹولز کی فہرست دکھائیں:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

اگر آپ کی npm registry میں Inspector کی مقررہ ریلیز موجود نہیں، تو
[.NET کی جانچ کی ہدایات](../../../tests/dotnet/README.md) اسے بنانے کا طریقہ
سورس سے بنانے کی وضاحت کرتی ہیں۔ احتیاطاً `--protocol-era modern` استعمال کریں تاکہ CLI کے پرانے
ڈیفالٹ سے بچا جا سکے۔

### دستیاب ٹولز

سرور یہ ٹولز فراہم کرتا ہے:

- **add_numbers(a, b)**: دو اعداد کو جمع کریں
- **multiply_numbers(a, b)**: دو اعداد کو ضرب دیں
- **get_greeting(name)**: ذاتی نوعیت کا خیرمقدمی پیغام تیار کریں
- **get_server_info()**: سرور کے بارے میں معلومات حاصل کریں

یہ C# طریقوں کو کہا جاتا ہے `AddNumbers`, `MultiplyNumbers`، وغیرہ؛ MCP C# SDK انہیں snake_caseمیں شائع کرتا ہے، اس لیے ٹولز چلاتے وقت یہ نام استعمال کریں۔

### Claude Desktop کے ساتھ جانچ

اس سرور کو Claude Desktop کے ساتھ استعمال کرنے کے لیے، یہ configuration اپنے `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

پہلے build کریں اور مرتب شدہ DLL کا مطلق path استعمال کریں، کیونکہ Claude
Desktop سرور کو اس فولڈر سے شروع نہیں کرتا۔ اس سے build کا آؤٹ پٹ بھی
stdio protocol stream سے باہر رہتا ہے۔

## پروجیکٹ کی ساخت

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## ٹرانسپورٹ کا انتخاب

یہ console application استعمال کرتی ہے `Host.CreateApplicationBuilder()` اور `WithStdioServerTransport()`۔ نیٹ ورک سروس کے لیے علیحدہ [Streamable HTTP نمونہ](../../../06-http-streaming/solution/dotnet/README.md)استعمال کریں، جو ASP.NET Core اور `app.MapMcp()`.

**پرانے طریقے سے متعلق نوٹ:** HTTP+SSE متروک ہے۔ Streamable HTTP اب بھی معاون ہے؛ یہ متروک HTTP+SSE طریقے جیسا ٹرانسپورٹ نہیں ہے۔

## ترقیاتی خصوصیات

- **Dependency Injection**: سروسز اور logging کے لیے مکمل DI معاونت
- **ساختہ Logging**: stderr پر مناسب logging، استعمال کرتے ہوئے `ILogger<T>`
- **Tool Attributes**: صاف ستھری ٹول تعریف، استعمال کرتے ہوئے `[McpServerTool]` attributes
- **Async معاونت**: تمام ٹولز async کارروائیوں کی معاونت کرتے ہیں
- **خرابیوں کا انتظام**: خرابیوں کا خوش اسلوبی سے انتظام اور logging

## ترقی کے لیے تجاویز

- استعمال کریں `ILogger` logging کے لیے (stdout پر براہِ راست کبھی نہ لکھیں)
- بنائیں `dotnet build` جانچ سے پہلے
- بصری debugging کے لیے Inspector سے جانچیں
- تمام logging stderr پر جاتی ہے: `Program.cs` سیٹ کرتا ہے `LogToStandardErrorThreshold = LogLevel.Trace` console logger پر، جس کا طے شدہ ہدف stdout ہے
- سرور بندش کے سگنلز کو خوش اسلوبی سے سنبھالتا ہے

یہ حل .NET اور موجودہ MCP specification استعمال کرتے ہوئے stdio ٹرانسپورٹ کی مثال پیش کرتا ہے
۔

## مسائل کا ازالہ

اگر Inspector سرور شروع نہ کر سکے، تو تصدیق کریں کہ `dotnet build` مکمل ہو چکا ہے اور
مرتب شدہ DLL اوپر دکھائے گئے path پر موجود ہے۔

## اپنی سمجھ جانچیں

سرور کے لاگز stderr پر کیوں جانے چاہییں؟ stdout کلائنٹ کو MCP پیغامات پہنچاتا ہے۔

## خلاصہ

سرور HTTP پورٹ کھولے بغیر stdio کے ذریعے ٹول کالز سنبھالتا ہے۔

## اگلا مرحلہ

آگے جاری رکھیں [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
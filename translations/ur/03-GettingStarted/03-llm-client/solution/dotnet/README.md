# یہ نمونہ چلائیں

اس سبق کا ہدف [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ہے، آفیشل C# SDK 2.4.1 کے ساتھ۔

ایک .NET کلائنٹ چلائیں جو ایک ماڈل کو مقامی کیلکولیٹر سرور سے جوڑتا ہے۔

## آپ کیا سیکھیں گے

MCP ٹولز کو ماڈل کی ٹول تعریفوں میں تبدیل کریں اور منتخب کردہ ٹول چلائیں۔

## ضروریات

> [!NOTE]
> ایک فعال ماڈل، مثلاً `gpt-5.1` Microsoft Foundry میں تعینات کریں اور ترتیب دیں
> اس کا endpoint، API key اور deployment name۔
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

استعمال کریں [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
مکمل repository clone استعمال کریں اور اسی directory سے commands چلائیں۔ Provider
کی درخواستوں پر اخراجات ہو سکتے ہیں۔ مقررہ حسابی prompt اور ٹول کی تعریفیں
model provider کو بھیجی جاتی ہیں؛ اگر آپ ان میں تبدیلی کریں تو غیر حساس مثالیں استعمال کریں۔
ٹول کال کے دلائل پرنٹ کیے جاتے ہیں، اس لیے آؤٹ پٹ شیئر کرنے سے پہلے اس کا جائزہ لیں۔

MCP کلائنٹ پروٹوکول ورژن کو مقرر کرتا ہے `2026-07-28` تاکہ ٹولز کی دریافت اور ہر درخواست کا metadata خاموشی سے کسی پرانے handshake پر واپس نہ چلا جائے۔ OpenAI کلائنٹ ماڈل کو براہِ راست کال کرتا ہے؛ یہ نمونہ سرور کی جانب سے شروع کی گئی MCP sampling استعمال نہیں کرتا۔

## سرور بنائیں

کلائنٹ مرتب کردہ .NET سرور کو `02-client/solution/server`سے شروع کرتا ہے، اس لیے پہلے اسے build کریں:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## لائبریریاں انسٹال کریں

```sh
dotnet restore
```

اس سے OpenAI .NET کلائنٹ اور Model Context Protocol SDK انسٹال ہوتے ہیں۔

## چلائیں

```sh
dotnet run
```

ایسے ماڈل کے ساتھ جو `add` ٹول منتخب کرے، اس کا نام اور دلائل دیکھیں اور
درج کریں `y` منظوری کے لیے۔ انکار یا غیر تعاملی ان پٹ کی صورت میں عمل محفوظ طور پر روک دیا جاتا ہے۔ آؤٹ پٹ
ذیل کی مثال جیسا ہو سکتا ہے؛ ماڈل کا انتخاب اور جواب مختلف ہو سکتے ہیں۔

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

کلائنٹ سرور کے ٹولز کی فہرست حاصل کرتا ہے، ان کی تعریفیں ماڈل کو فراہم کرتا ہے،
اور جب ماڈل کوئی ٹول منتخب کرتا ہے تو نتیجہ پرنٹ کرتا ہے۔ یہ نمونہ ٹول کا نتیجہ
مزید جواب کے لیے ماڈل کو واپس نہیں بھیجتا۔

## کلاؤڈ کی اسناد کے بغیر ٹیسٹ کریں

مکمل repository clone میں، [.NET ٹیسٹ کی ہدایات](../../../tests/dotnet/README.md)پر عمل کریں۔ ٹیسٹ سوٹ ایک مقامی mock model endpoint شروع کرتا ہے، تیار کردہ ٹول کی تعریف کی جانچ کرتا ہے، اور تصدیق کرتا ہے کہ غیر تعاملی ٹول کال مسترد ہو جاتی ہے۔ یہ کلاؤڈ کو کوئی کال نہیں کرتا اور اسناد کی ضرورت نہیں ہوتی۔

Microsoft Foundry پر حقیقی عمل درآمد کے لیے اسناد اور ایک فعال deployment درکار ہے۔
Mock کلاؤڈ کی اجازت یا ماڈل کی دستیابی کی توثیق نہیں کرتا۔

## مسائل کا حل

اگر کلائنٹ اپنا سرور شروع نہ کر سکے تو تصدیق کریں کہ `dotnet build` سرور کی directory میں مکمل ہوا ہے۔ Provider کی خرابیوں کے لیے اسی terminal میں endpoint، deployment name،
اور API key کی جانچ کریں؛ key شیئر نہ کریں۔
اور API key کی جانچ کریں؛ key شیئر نہ کریں۔

## اپنی سمجھ کو جانچیں

کیا آف لائن mock آپ کی cloud deployment تک رسائی کی تصدیق کرتا ہے؟ نہیں۔ یہ
کلاؤڈ کی درخواست کیے بغیر کلائنٹ اور MCP سرور کی جانچ کرتا ہے۔

## خلاصہ

کلائنٹ ماڈل کو MCP ٹول کی تعریفیں فراہم کرتا ہے اور سرور کو کال کرتا ہے۔

## اگلا مرحلہ

آگے جاری رکھیں [VS Code میں سرور استعمال کرتے ہوئے](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
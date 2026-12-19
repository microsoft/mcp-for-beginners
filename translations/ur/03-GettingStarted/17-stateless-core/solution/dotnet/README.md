# ‏.NET کے ساتھ اسٹیٹ لیس کور

یہ سبق اس [MCP تصریح 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

حقیقی دریافت، فی درخواست میٹاڈیٹا، واضح ہینڈلز، اور نقلوں کے درمیان
اجازت کاری سیکھاتا ہے۔ HTTP موڈ چلانے سے پہلے [سبق اور صرف مقامی شناخت سے متعلق انتباہ](../../README.md)
پڑھیں۔

## ضروریات اور سیٹ اپ

معیاری لائبریری ٹیسٹ رنر کے لیے .NET SDK 10.0.404 اور Python 3.13.17 استعمال کریں۔
اس ڈائریکٹری میں:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` اور `ModelContextProtocol.AspNetCore` کو اس ورژن پر مقفل کیا گیا ہے
2.4.1، جس کا ہدف ہے `net10.0`۔ SDK کی کم از کم معاونت یافتہ ورژن 2.0.0 ہے؛ یہ نمونہ استعمال کرتا ہے
ریپوزٹری کا نسبتاً نیا ٹارگٹ۔ تالیف کے دوران وارننگز کو غلطیاں سمجھا جاتا ہے۔

## چلائیں

```powershell
dotnet run --no-build -- --client
```

توقع کریں کہ `Discovered 2026-07-28`، دونوں ٹولز کے نام، اور ایسا نتیجہ جس میں `guide`.
کلائنٹ ریویژن کو مقفل کرتا ہے اور پرانے متبادل کے بغیر حقیقی دریافت انجام دیتا ہے۔

HTTP کے لیے، اس سرور کو چلتا رہنے دیں:

```powershell
dotnet run --no-build -- --http
```

ایک اور ٹرمینل میں:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

ایسا JSON نتیجہ متوقع ہے جس میں `guide`۔ ٹیسٹ تصدیق کرتے ہیں کہ تخلیق اور
جاری رکھنا مختلف ریپلیکا استعمال کرتے ہیں۔ سرور کو Ctrl+C سے روکیں۔

## تصدیق کریں

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

توقع کریں کہ پانچ ٹیسٹ کامیاب ہوں گے اور دو ٹولز فہرست میں ہوں گے۔ ٹیسٹ اپنے سرور چلاتے اور بند کرتے ہیں۔ API کی ماخذی نسبت اور شواہد کی حدود بیان کرنے والا
سبق [سبق](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
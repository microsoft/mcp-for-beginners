# .NET کے ساتھ متعدد راؤنڈ ٹرپس والا اِن پٹ

یہ سبق ہدف بناتا ہے [MCP تفصیلات 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

سیکھیں `InputRequiredException`، وقت کی حد کے ساتھ محفوظ حالت، اور ایک SDK
elicitation handler جو صارف سے حقیقی فیصلہ طلب کرتا ہے۔ شناخت اور replay کی حدود پڑھیں
[شناخت اور replay کی حدود](../../README.md#protect-continuation-state).

## ضروریات اور سیٹ اپ

معیاری لائبریری ٹیسٹ رنر کے لیے .NET SDK 10.0.404 اور Python 3.13.17 استعمال کریں۔
اس ڈائریکٹری میں:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` اور `ModelContextProtocol.AspNetCore` کا ورژن مقرر ہے
2.4.1، جس کا ہدف ہے `net10.0`۔ SDK کے لیے کم از کم مطلوبہ ورژن 2.0.0 ہے؛ یہ نمونہ استعمال کرتا ہے
ریپوزٹری کا نیا ہدف۔ کمپائلیشن میں انتباہات کو خرابیوں کے طور پر لیا جاتا ہے۔

## چلائیں

```powershell
dotnet run --no-build -- --client
```

توقع کریں کہ `input_required: original request has ended`۔ درج کریں `brief` جب
کا اشارہ ملنے پر، پھر توقع کریں کہ `complete: brief note about MCP`کے ساتھ دوبارہ آزمائیں `decline`
یا `cancel`؛ نوٹ کی توقع نہ کریں۔ SDK حالت کو واپس دکھاتا ہے اور صرف تب دوبارہ کوشش کرتا ہے جب
ہینڈلر صارف کا فیصلہ واپس کرتا ہے۔

HTTP کے لیے، اس سرور کو چلتا رہنے دیں:

```powershell
dotnet run --no-build -- --http
```

دوسرے ٹرمینل میں:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

تعامل وہی ہے۔ Ctrl+C سے سرور بند کریں۔

## تصدیق کریں

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

پانچ ٹیسٹ کامیاب ہونے اور `preview_note` ٹول کی توقع کریں۔ ٹیسٹ شروع اور بند کرتے ہیں
اپنے سرورز کو۔ Inspector دریافت کی جانچ کرتا ہے؛ SDK کلائنٹ ٹیسٹ مکمل راؤنڈ ٹرپ کو آزماتے ہیں۔
دیکھیے [API کے ماخذ اور شواہد](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
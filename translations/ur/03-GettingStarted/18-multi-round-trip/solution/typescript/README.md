# TypeScript میں متعدد round-trip ان پٹ

یہ سبق ہدف رکھتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ٹائپ شدہ elicitation مددگار، دستخط شدہ state، واضح صارف ان پٹ، اور دوبارہ کوشش کرنا سیکھیں
ایک نئی ID کے ساتھ۔ پڑھیں [شناخت اور replay کی حدود](../../README.md#protect-continuation-state).

## ضروریات اور سیٹ اپ

معیاری لائبریری کے ٹیسٹ رنر کے لیے Node.js 26.14.0 اور Python 3.13.17 استعمال کریں۔
اس ڈائریکٹری میں:

```powershell
npm ci
npm run build
```

ماڈیولر کلائنٹ/سرور/اور کور پیکجز 2.4.0 پر پن ہیں، جبکہ Node اڈاپٹر
2.1.2 پر، Zod 4.6.7 پر، اور TypeScript 6.0.3 پر پن ہیں۔ ماڈیولر SDK کی کم از کم معاونت
2.0.0 ہے؛ اس نمونے میں ریپوزٹری کا نسبتاً نیا ہدف استعمال ہوا ہے۔

یہ `cross-spawn` override upstream 7.1.1 ریلیز کے commit کو پن کرتا ہے
`f408280b07671b1c24d22c7282259016da80403a`، ریپوزٹری کے رواج کے مطابق
پیچ شدہ Windows process-spawning انحصار کے لیے۔ npm لاک فائل کے
آرکائیو کی سالمیت کی توثیق کرتا ہے؛ TLS بائی پاس کی ضرورت نہیں۔

## چلائیں

```powershell
npm run client
```

توقع کریں `input_required: original request has ended`. ٹائپ کریں `brief` جب
اشارہ دیا جائے۔ مواد کی `complete:` array میں شامل ہے `brief note about MCP`.
دہرائیں `decline` یا `cancel`؛ توقع کریں کہ نتیجے میں نوٹ کے بغیر خرابی ہو۔

HTTP کے لیے، اس سرور کو چلتا رہنے دیں:

```powershell
npm start -- --http
```

ایک اور ٹرمینل میں:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

تعامل یکساں ہے۔ Ctrl+C سے سرور روکیں۔

## تصدیق کریں

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

توقع کریں کہ پانچ ٹیسٹ کامیاب ہوں اور `preview_note` ٹول۔ ٹیسٹ اپنے سرور خود شروع اور بند کرتے ہیں۔
Inspector دریافت کو جانچتا ہے؛ SDK کلائنٹ کے ٹیسٹ مکمل راؤنڈ ٹرپ کو آزماتے ہیں۔ ملاحظہ کریں
مکمل round trip۔ ملاحظہ کریں [API کے ماخذ اور شواہد](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# پائتھن میں اسٹیٹ لیس کور

یہ سبق [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

دریافت، ہر کال کے میٹاڈیٹا، واضح ہینڈلز، اور مختلف ریپلیکس کے درمیان
اجازت کاری سیکھیں۔ اسے چلانے سے پہلے [سبق اور صرف مقامی شناخت سے متعلق تنبیہ](../../README.md)
HTTP موڈ چلانے سے پہلے پڑھیں۔

## پیشگی تقاضے اور سیٹ اپ

Python 3.13.17 استعمال کریں۔ اس ڈائریکٹری میں ایک ورچوئل ماحول بنائیں اور اسے فعال کریں،
پھر عین مقررہ ورژنز انسٹال کریں:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS پر/Linux پر، اس کے بجائے اسے فعال کرنے کے لیے `source .venv/bin/activate` چلائیں۔
مقررہ ورژنز MCP SDK 2.3.0، Uvicorn 0.54.0، اور httpx2 2.17.0 ہیں۔
SDK کے لیے کم از کم معاون ورژن 2.0.0 ہے؛ 2.3.0 اس ریپوزٹری کا ہدف ہے۔

## چلائیں

```powershell
python -W error client.py
```

توقع کریں کہ دریافت میں `2026-07-28`، دانستہ طور پر غیر معاون
ورژن (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`، اور
`Documents: guide`دونوں STDIO کالز ریپلیکا کی اطلاع دیتی ہیں `stdio`.

HTTP کے لیے، اس سرور کو چلتا رہنے دیں:

```powershell
python -W error server.py --http
```

اسی ماحول کے ساتھ ایک دوسرے ٹرمینل میں:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

تخلیق اور تسلسل کے لیے مختلف ریپلیکس کی توقع کریں، نیز `Documents: guide`.
سرور کو Ctrl+C سے روکیں۔

گیٹ وے جوابی حصوں کو فوراً آگے بھیجتا ہے، بشمول سبسکرپشن
تصدیقات۔ صرف `subscriptions/listen` کے لیے پڑھنے کا ٹائم آؤٹ نہیں ہے؛ عام
کالز میں اپ اسٹریم ٹائم آؤٹ پانچ سیکنڈ برقرار رہتا ہے۔ یہ اپ اسٹریم جواب کو
ڈاؤن اسٹریم اسٹریم ختم ہونے پر بند کر دیتا ہے۔ دیکھیں [سبق 3.19](../../../19-subscriptions/README.md)
تبدیلی کے واقعات اور دوبارہ سننے کے لیے؛ اس باسکٹ کا کیٹلاگ تبدیل نہیں ہوتا۔
سرور کا واضح ورژن تجویز کردہ جوابی شناخت
کا میٹاڈیٹا فراہم کرتا ہے۔ یہ شناخت تدریسی اسناد کی جگہ کبھی نہیں لیتی۔

## تصدیق کریں

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

توقع کریں کہ پانچ ٹیسٹ کامیاب ہوں گے اور دو ٹولز درج ہوں گے۔ ٹیسٹ اپنے
سرورز خود شروع اور بند کرتے ہیں۔ API کی ماخذیت اور شواہد کی حدود [سبق میں ہیں](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
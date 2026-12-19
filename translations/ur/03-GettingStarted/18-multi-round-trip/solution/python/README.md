# Python میں متعدد راؤنڈ ٹرپس کے ساتھ ان پٹ

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

واپس کرنا سیکھیں `input_required`، حالت محفوظ رکھیں، صارف سے فیصلہ حاصل کریں، اور
عین حالت کی بازگشت کے ساتھ دوبارہ کوشش کریں۔ پڑھیں
[سبق میں شناخت اور ری پلے کی حدود](../../README.md#protect-continuation-state).

## ضروریات اور سیٹ اپ

Python 3.13.17 استعمال کریں۔ اس ڈائریکٹری میں:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS پر/Linux پر، فعال کرنے کے لیے `source .venv/bin/activate` اس کے بجائے۔
متعین ورژنز MCP SDK 2.3.0، Uvicorn 0.54.0، اور httpx2 2.17.0 ہیں۔
SDK کی معاونت کا کم از کم ورژن 2.0.0 ہے؛ اس نمونے میں ریپوزٹری کا جدید تر ہدف استعمال کیا گیا ہے۔

## چلائیں

```powershell
python -W error client.py
```

توقع کریں کہ `input_required: original request has ended`. ٹائپ کریں `brief` جب
پوچھا جائے، پھر توقع کریں کہ `complete: brief note about MCP`. اسے اس کے ساتھ دہرائیں `decline`
یا `cancel`؛ کسی نوٹ کی توقع نہ کریں۔ کلائنٹ رضامندی خودکار طور پر فراہم نہیں کرتا۔

HTTP کے لیے، اس سرور کو چلتا رہنے دیں:

```powershell
python -W error server.py --http
```

اسی ماحول کے ساتھ دوسرے ٹرمینل میں:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

بات چیت کا طریقہ وہی ہے۔ سرور روکنے کے لیے Ctrl+C دبائیں۔

## URL موڈ کی لیب چلائیں

`url_server.py` فراہم کرتا ہے `demo_forecast`، جو ایک فرضی API key جمع کرتا ہے
اس کے اپنے لوپ بیک صفحے پر۔ `url_client.py` عین URL دکھاتا ہے، پوچھتا ہے کہ آیا اسے
براؤزر میں کھولا جائے، خود URL حاصل نہیں کرتا، اور نتیجے کے لیے اصل کال پر دوبارہ کوشش کرتا ہے۔ پڑھیں
نتیجے کے لیے۔ پہلے پڑھیں
[سبق کی مرحلہ وار وضاحت](../../README.md#ask-in-the-browser-without-exposing-credentials)
پہلے۔

```powershell
python -W error url_client.py
```

ٹائپ کریں `open`، صفحے پر اس نام سے سائن ان کریں `local-process`، اس جیسی key درج کریں
`demo-key-12345`، پھر ٹرمینل میں Enter دبائیں۔ توقع کریں کہ
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
ٹائپ کریں `decline` اس کے بجائے یہ دیکھنے کے لیے
`error: decline: the demo service isn't connected, so no forecast was fetched`.
شامل کریں `--no-browser` براؤزر کھولنے کے بجائے URL پرنٹ کرنے کے لیے۔

HTTP کے لیے، `python -W error url_server.py --http` کو چلتا رہنے دیں، پھر چلائیں:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

صفحے پر اس نام سے سائن ان کریں `local-alice`، یہی شناخت کلائنٹ بھیجتا ہے۔

دونوں کلائنٹس ایک `resultType` کو مسترد کرتے ہیں جسے وہ نہیں پہچانتے، بجائے اس کے کہ اسے
مکمل سمجھیں؛ دیکھیں
[عمل کرنے سے پہلے resultType چیک کریں](../../README.md#check-resulttype-before-you-act).

## تصدیق کریں

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

توقع کریں کہ پروٹوکول کے پانچ ٹیسٹ کامیاب ہوں گے، `Ran 27 tests` کے ساتھ `OK` URL موڈ کے لیے
اور `resultType` ٹیسٹوں کے لیے، اور `preview_note` ٹول۔ ٹیسٹ اپنے سرورز شروع کرکے بند کرتے ہیں،
اور شروع ہونے سے پہلے ہر HTTP سرور کے جواب کا انتظار کرتے ہیں۔
Inspector دریافت کی جانچ کرتا ہے؛ SDK کلائنٹ ٹیسٹ پورے راؤنڈ ٹرپ کو آزماتے ہیں۔
دیکھیں [API کے ماخذ اور شواہد](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
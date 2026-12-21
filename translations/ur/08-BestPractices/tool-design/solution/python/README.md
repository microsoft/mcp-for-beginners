# Python میں ٹولز کا ڈیزائن

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ایک آرڈر ڈیسک بنائیں جس کے ٹولز میں سے ماڈل انتخاب کر سکے اور جنہیں کلائنٹ جانچ سکتا ہے
ان پر اعتماد کرنے سے پہلے۔ پہلے [سبق کا جائزہ](../../README.md) پڑھیں۔

## ضروری پیشگی معلومات اور سیٹ اپ

Python 3.13.17 استعمال کریں۔ اس ڈائریکٹری میں:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS پر/Linux پر، فعال کرنے کے لیے `source .venv/bin/activate` اس کے بجائے۔
`requirements.txt` MCP SDK 2.3.0 کے ساتھ Pydantic اور `jsonschema`
اس کے طے کردہ ورژنز کو بھی مقرر کرتا ہے، تاکہ تیار کردہ اسکیما اور
`tool_pins.json` میں موجود ہیش ویلیوز مستحکم رہیں۔

## چلائیں

```powershell
python -W error demo.py
python pin_tools.py --check
```

ڈیمو کنیکٹ ہوتا ہے `server.py` اور `untrusted_server.py` کو اسی عمل میں، اور پرنٹ کرتا ہے
ایک JSON رپورٹ۔ اس کا موازنہ [متوقع آؤٹ پٹ](../../README.md#run-the-lab).
پن چیک پرنٹ کرتا ہے `All 4 tool definitions match their pins.` اور ختم ہوتا ہے
کوڈ 0 کے ساتھ۔ اگر کسی ٹول کی تعریف یا ٹولز کی ترتیب تبدیل ہوئی ہو تو یہ کوڈ 1 کے ساتھ ختم ہوتا ہے۔

مثال کے طور پر MCP Inspector کے ساتھ، آرڈر ڈیسک کو stdio پر چلانے کے لیے یہ استعمال کریں:

```powershell
python server.py
```

اگر آپ جان بوجھ کر کسی ٹول کا نام، عنوان، تفصیل، اسکیما، یا تشریحات تبدیل کرتے ہیں
تو نئی تعریف کا جائزہ لیں، پھر چلائیں `python pin_tools.py` دوبارہ لکھنے کے لیے
`tool_pins.json`.

## تصدیق کریں

```powershell
python -W error -m unittest -v test_tool_design
```

37 ٹیسٹ کامیاب ہونے کی توقع رکھیں۔ زیادہ تر براہِ راست in-process سرور سے جڑتے ہیں۔ ایک ٹیسٹ
چلاتا ہے `server.py` دو بار stdio ذیلی عمل کے طور پر، تاکہ جانچا جا سکے کہ ٹولز کی فہرست
دوبارہ شروع کرنے کے بعد بھی وہی ہے۔ نیٹ ورک ٹیسٹ ریموٹ ویلیوز کی جانچ کے دوران DNS تلاش، نان لوپ بیک
ساکٹ کنکشنز، اور URL سے مواد حاصل کرنے کو روکتا ہے۔ یہ ریموٹ `$ref` ویلیوز

اگر آپ کے پاس `pytest` انسٹال ہے، تو یہ اسی ٹیسٹ سوٹ کو چلاتا ہے:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
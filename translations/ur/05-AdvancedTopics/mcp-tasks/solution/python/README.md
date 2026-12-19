# پائتھن میں ٹاسکس

اس سبق کا ہدف [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اس `io.modelcontextprotocol/tasks` ایکسٹینشن کو فعال کریں، ٹاسک ہینڈل محفوظ کریں،
دوبارہ شروع کریں، اور اسی ہینڈل کو نتیجہ آنے تک پول کریں۔
[سبق کا جائزہ](../../README.md) پہلے پڑھیں۔

## ضروریات اور سیٹ اپ

Python 3.13.17 استعمال کریں۔ اس ڈائریکٹری میں:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS پر/Linux پر فعال کرنے کے لیے `source .venv/bin/activate` اس کے بجائے۔
صرف ایک پن MCP SDK 2.3.0 کا ہے۔ SQLite پائتھن کے ساتھ آتا ہے۔

## فائلیں

| فائل | اس کا کام |
| --- | --- |
| `server.py` | رپورٹ سرور۔ `TasksExtension` Tasks کے وائر معاہدے کو نافذ کرتا ہے اور ٹاسکس کو SQLite میں محفوظ کرتا ہے۔ |
| `client.py` | Tasks کے ماڈلز، `TaskClient`, `TasksClientExtension`، اور stdio ڈیمو جو کام کے دوران دوبارہ شروع ہوتا ہے۔ |
| `wire_trace.py` | دو ڈیمو کالرز کے ساتھ سرور کو میموری میں موجود Streamable HTTP پر چلاتا ہے اور وائر کو ریکارڈ کرتا ہے۔ |
| `fixtures/wire-trace-2026-07-28.json` | وائر ٹریس جو ریپوزٹری میں شامل ہے۔ |
| `test_tasks.py` | 21 ٹیسٹ، ہر ایک رویے کے لیے، اس [سبق](../../README.md#verify-the-behavior). |

## چلائیں

```powershell
python -W error client.py
```

کلائنٹ `server.py` کو stdio کے ذریعے تین بار شروع کرتا ہے۔ ہر سرور عمل
ایک ہی SQLite فائل استعمال کرتا ہے، اس لیے تیسرا عمل دوسرے عمل کے بنائے ہوئے ٹاسک کو دوبارہ جاری رکھ سکتا ہے۔
کلائنٹ JSON رپورٹ دکھاتا ہے۔ اس کا موازنہ کریں
[متوقع آؤٹ پٹ](../../README.md#run-the-lab).

کلائنٹ اپنی اسٹیٹ ڈائریکٹری حذف کر دیتا ہے (`.task-state`) اس کے بند ہونے پر۔ اسے برقرار رکھنے کے لیے
`tasks.db` اور `handle.json` تاکہ آپ ان کا معائنہ کر سکیں، چلائیں
`python -W error client.py --keep-state`.

## وائر ٹریس کی جانچ کریں

```powershell
python -W error wire_trace.py --check
```

ایسی سطر کی توقع کریں جو اس سے شروع ہو `Checked 8 exchanges` اور اس پر ختم ہو
`every request sent 2026-07-28.` یہ جانچ اس بات کی بھی تصدیق کرتی ہے کہ ہر
`tasks/*` درخواست میں اس کی ٹاسک ID، اس `Mcp-Name` ہیڈر میں شامل تھی۔

فکسچر SDK کا اپنا کلائنٹ نام اور ورژن ریکارڈ کرتا ہے۔ SDK کو اپ گریڈ کرنے کے بعد
اسے SDK کے ذریعے دوبارہ بنائیں `python -W error wire_trace.py` اور
کمیٹ کرنے سے پہلے فرق کا جائزہ لیں۔

## تصدیق کریں

```powershell
python -W error -m unittest -v test_tasks
```

21 ٹیسٹ کامیاب ہونے کی توقع کریں۔ زیادہ تر میموری میں موجود Streamable HTTP سرور کے خلاف چلتے ہیں
جس میں فرضی گھڑی ہوتی ہے، لہٰذا نہ کچھ انتظار کرتا ہے اور نہ کوئی پورٹ پر سن رہا ہوتا ہے۔
دوبارہ شروع کرنے کا ٹیسٹ ایک سرور اور کلائنٹ بند کرتا ہے، پھر اسی SQLite فائل پر نیا سرور اور کلائنٹ کھولتا ہے۔
دستاویزی کلائنٹ کا ٹیسٹ بطور `client.py` ایک
ذیلی عمل چلتا ہے۔

آپ یہی ٹیسٹ pytest کے ساتھ بھی چلا سکتے ہیں:

```powershell
python -m pytest -q -p no:cacheprovider
```

توقع کریں `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
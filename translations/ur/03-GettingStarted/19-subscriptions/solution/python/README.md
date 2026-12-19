# Python میں سبسکرپشنز

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

بورڈ میں ہونے والی تبدیلیوں کو سنیں، ہر ایونٹ پر دوبارہ ڈیٹا حاصل کریں، اور بحالی کریں جب سرور
اسٹریم بند کر دے۔ پہلے یہ [سبق کا جائزہ](../../README.md) پڑھیں۔

## ضروریات اور سیٹ اپ

Python 3.13.17 استعمال کریں۔ اس ڈائریکٹری میں:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux میں، فعال کرنے کے لیے `source .venv/bin/activate` اس کے بجائے۔
صرف MCP SDK 2.3.0 کو پن کیا گیا ہے۔

## چلائیں

```powershell
python -W error client.py
```

کلائنٹ شروع ہوتا ہے `server.py` stdio کے ذریعے، ایک سبسکرپشن کے پورے لائف سائیکل سے گزرتا ہے
اور JSON رپورٹ پرنٹ کرتا ہے۔ اس کا موازنہ کریں
[متوقع آؤٹ پٹ](../../README.md#run-the-lab).

## تصدیق کریں

```powershell
python -W error -m unittest -v test_subscriptions
```

14 ٹیسٹ کامیاب ہونے کی توقع رکھیں۔ زیادہ تر ٹیسٹ براہِ راست ایک in-process سرور سے جڑتے ہیں۔
اس کے بجائے، ٹرانسپورٹ کے منقطع ہونے والا ٹیسٹ SDK کے JSON-RPC ڈسپیچر کو میموری
اسٹریمز پر چلاتا ہے، تکمیل کا نتیجہ موصول ہوئے بغیر سرور کا آؤٹ پٹ بند کرتا ہے، اور ایک
نیا کنکشن کھولتا ہے۔ یہ جانچتا ہے `SubscriptionLost`، دوبارہ سننا، ایک تازہ اسنیپ شاٹ
جو تبدیلی چھوٹ جانے کے بعد لیا جائے، ایونٹس کو دوبارہ نہ چلانا، اور نئے ایونٹس کی ترسیل۔
دوبارہ کوشش والے ٹیسٹ سرور کو اس کے ذریعے بھیجتے ہیں `recording_relay` سے
`wire_recorder.py`، پہلی `add_task` جواب کو گرا دیتے ہیں، اور پھر اس کے ساتھ اور اس کے بغیر دوبارہ کوشش کرتے ہیں
ایک `operation_key`۔ دستاویزی کلائنٹ کا ٹیسٹ stdio کلائنٹ کو بطور
سب پروسیس چلاتا ہے، جس میں `--record`شامل ہوتا ہے، پھر ریکارڈ شدہ ٹریس کی جانچ کرتا ہے۔

## وائر ٹریس ریکارڈ کریں

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

کسی بھی زبان میں کسی بھی stdio سرور کا ٹریس ریکارڈ کرنے کے لیے، ریکارڈر کو اس کی
کمانڈ کے آگے رکھیں: `python wire_recorder.py --out trace.jsonl -- <server command>`.
دیکھیں [سننے والی اسٹریم اور کال اسٹریم میں فرق پہچانیں۔](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
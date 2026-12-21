# Python نمونہ: Foundry Toolbox کے ساتھ میزبان ایجنٹ

**اختیاری — کلاؤڈ درکار ہے.** یہ نمونہ اس کا حصہ ہے
[سبق 5.18](../README.md)، جو مفت ابتدائی ٹریک سے باہر ہے۔

> [!WARNING]
> **Azure درکار ہے (بامعاوضہ وسائل).** آپ کو ایک Azure سبسکرپشن، ایک
> Microsoft Foundry پروجیکٹ درکار ہے جس میں ٹول باکس ہو، اور ایک تعینات کردہ ماڈل۔ یہ
> وسائل موجود رہنے کے دوران پیسے خرچ کر سکتے ہیں۔ مکمل ہونے پر
> [صفائی کریں](#clean-up) کے مراحل پر عمل کریں۔

<!-- Separate callouts. -->

> اس سبق کا ہدف ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**میزبان اینڈ پوائنٹ سے متعلق تنبیہ:** یہ ہدف اس کورس کے مقامی کوڈ
اور ٹولنگ پر لاگو ہوتا ہے، میزبان Foundry Toolbox اینڈ پوائنٹ پر نہیں۔ یہ نمونہ اس بات کی
تصدیق نہیں کرتا کہ اینڈ پوائنٹ MCP کی کون سی نظرثانی استعمال کرتا ہے۔ کسی بھی
[سبق 5.18](../README.md) رویے پر انحصار کرنے سے پہلے، اور `2026-07-28` رویے پر، اور
میں اپنی پیش رفت درج کریں [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## یہاں کیا ہے

| فائل | مقصد |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | میزبان ایجنٹ `http://localhost:8088`پر چلتا ہے۔ اسے ٹول باکس سے اپنے ٹولز ملتے ہیں جس کا `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | ایجنٹ کو سوال بھیجتا ہے اور منظوری درکار ہونے والا کوئی بھی ٹول چلانے سے پہلے آپ سے پوچھتا ہے۔ |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | منظوری کی جانچ: صرف معیاری لائبریری استعمال ہوتی ہے، اس لیے جانچنا آسان ہے۔ |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | منظوری کی جانچ کے آف لائن ٹیسٹ۔ Azure کی ضرورت نہیں۔ |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | آپ کی ترتیبات کے لیے سانچہ۔ اسے `.env`میں کاپی کریں؛ اسے کبھی commit نہ کریں `.env`. |

## شرائطِ ضروری

- Python 3.13 یا اس کے بعد کا ورژن۔
- ایک Azure سبسکرپشن، ایک Foundry پروجیکٹ، ایک تعینات کردہ چیٹ ماڈل، اور ایک
  ٹول باکس۔ منظوری کے مظاہرے کے لیے، ٹول باکس کے ایک ٹول کو نشان زد کریں
  `require_approval=always`۔ دیکھیں
  [ٹول باکس کا اینڈ پوائنٹ حاصل کریں](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ، [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  میں سائن اِن ہو، `az login`اور اسے پروجیکٹ تک رسائی حاصل ہو۔

## سیٹ اپ

یہ کمانڈز اس `python` فولڈر سے چلائیں:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ترمیم کریں `.env` اور یہ سیٹ کریں:

- `FOUNDRY_PROJECT_ENDPOINT`: آپ کے پروجیکٹ کا اینڈ پوائنٹ،
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: آپ کے ماڈل کی تعیناتی کا نام۔
- `TOOLBOX_NAME`: آپ کے ٹول باکس کا نام۔ ایجنٹ ٹول باکس کا طے شدہ
  ورژن استعمال کرتا ہے۔
- اختیاری `TOOLBOX_ENDPOINT`: اسے ورژن والے اینڈ پوائنٹ پر سیٹ کریں
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) تاکہ ایک ورژن مقرر ہو جائے
  ورژن۔ اسے `TOOLBOX_NAME`.

## آف لائن ٹیسٹ چلائیں

یہ ٹیسٹ Azure کے بغیر منظوری کے اصولوں کی جانچ کرتے ہیں:

```bash
python -m pytest -q
```

## ایجنٹ اور کالر چلائیں

1. ایک ٹرمینل میں میزبان ایجنٹ شروع کریں:

   ```bash
   python main.py
   ```

2. دوسرے ٹرمینل میں (اسی ورچوئل ماحول کو فعال رکھ کر)، ایسا
   سوال پوچھیں جس کے لیے آپ کے منظوری والے ٹول کی ضرورت ہو:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. جب ایجنٹ کسی ایسے ٹول کو استعمال کرنا چاہے جس کے لیے منظوری درکار ہو، تو کالر ٹول کا
   نام اور دلائل دکھا کر پوچھتا ہے `Approve this MCP tool call? (y/N):`۔ درج کریں `n`
   (یا Enter دبائیں) اور تصدیق کریں کہ ٹول نہیں چلتا۔ کالر کو دوبارہ چلائیں
   اور درج کریں `y` تاکہ اسے چلنے دیں۔

اگر آپ کالر کو اِن پٹ پائپ کریں یا اسے ٹرمینل کے بغیر چلائیں، تو یہ ہر
منظوری کی درخواست بغیر پوچھے مسترد کر دیتا ہے۔ کالر کبھی `"store": false`,
نہیں بھیجتا، کیونکہ میزبان کو آپ کے جواب کو درخواست سے ملانے کے لیے محفوظ حالت درکار ہوتی ہے۔ دیکھیں
[منظوری دینا آپ کے کوڈ کی ذمہ داری ہے](../README.md#approval-is-your-codes-job).

## صفائی کریں

1. ایجنٹ کو Ctrl+C سے روکیں، `.env`حذف کریں، اور
   اگر ضرورت نہ ہو تو اسے غیر فعال کرکے حذف کریں `.venv` ۔
2. ٹول باکس اور اپنے بنائے ہوئے دیگر وسائل حذف کریں۔ مکمل ہونے پر
   [صفائی کرنے کے مراحل پر عمل کریں](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
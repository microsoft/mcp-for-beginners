# خوردہ ڈیٹا بیس اور بازیافت کا حل

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استعمال کریں **CPython 3.13.17**, **mcp 2.3.0**, اور اختیاری **Inspector 2.18.0**.
یہ تمام 13 ماڈیول 11 لیبز کے لیے مشترکہ قابلِ اجرا ایپ ہے
[تمام 13 ماڈیول 11 لیبز](../README.md). پہلے
[تعارف](../00-Introduction/README.md), پھر سیٹ اپ کے لیے یہ رہنما استعمال کریں۔
ہر لیب میں سیٹ اپ، ڈاؤن لوڈز اور فراہمی کے وقت کو چھوڑ کر 45–90 منٹ لگتے ہیں۔

## آپ کیا بنائیں گے

ایپ صرف پڑھنے کے لیے صحت، اسکیما، فروخت کا خلاصہ، معنوی/ہائبرڈ تلاش،
اور سفارش کے ٹولز فراہم کرتی ہے۔ سرور آفیشل `MCPServer` روٹر۔
کلائنٹس واضح طور پر دریافت کرتے ہیں `mode="2026-07-28"`اسٹور کا انتخاب نہ ہونے پر
متعدد راؤنڈ ٹرپ درخواست استعمال ہوتی ہے (MRTR): سرور ان پٹ مانگتا ہے اور کلائنٹ
جواب کے ساتھ دوبارہ کوشش کرتا ہے۔ ٹیسٹ مکمل شدہ اور ان پٹ درکار نتائج کا معائنہ کرتے ہیں
اصل stdio وائر پر۔

پروڈکشن میں PostgreSQL استعمال ہوتا ہے/Microsoft Foundry میں pgvector اور Azure OpenAI۔
ٹیسٹ کنسٹرکٹر انجیکشن کے ذریعے صرف ان بیرونی حدود کو بدلتے ہیں۔
کوئی پروڈکشن موک سوئچ، جعلی ویکٹر فال بیک، من مانا SQL ٹول،
یا غیر مصدقہ HTTP listener موجود نہیں ہے۔

## بیرونی خدمات کے بغیر چلائیں

PowerShell میں ریپوزٹری کی جڑ سے:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

تصدیق کریں کہ Python یہ رپورٹ کرتا ہے `3.13.17`macOS پر/Linux پر، بدلیں
`.venv/bin/python` اور متعلقہ شیل نحو استعمال کریں۔

ٹیسٹ کی ضروریات میں رن ٹائم کی ضروریات بھی شامل ہیں۔ رن ٹائم کے تمام براہِ راست
ورژن pin کیے گئے ہیں [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)ٹیسٹ کی ضروریات
SQL نحو کی جانچ کے لیے PostgreSQL parser بھی انسٹال کرتی ہیں۔ کسی کلاؤڈ لاگ اِن،
ڈیٹا بیس، Docker daemon، معاوضہ شدہ سروس، یا ڈیسک ٹاپ ہوسٹ کی ضرورت نہیں۔

موجود نہ ہونے پر `TEST_DATABASE_URL` ایک واضح لائیو ڈیٹا بیس skip ہوتا ہے۔ ایک
کامیاب آف لائن رن میں کوئی ناکام ٹیسٹ نہیں ہوتا؛ skip، RLS کی تصدیق نہیں کرتا۔
آف لائن جعلی اجزا ٹیسٹ کے لیے مخصوص کوڈ ہیں `tests/fakes.py` اور
`tests/stdio_server.py`میں؛ انہیں اپنے پروڈکشن سرور کے طور پر نہ چلائیں۔

## اصل ایپ کو ترتیب دیں

جائزہ لیں [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example)۔ ضرورت ہو تو اسے مقامی طور پر نقل کریں، لیکن یاد رکھیں کہ
Python خودکار طور پر لوڈ نہیں کرتا `.env` ۔ قدریں اپنے شیل
یا ہوسٹ کے ذریعے فراہم کریں۔ پُر شدہ connection strings یا tokens کبھی commit نہ کریں۔

| ترتیب | مطلب |
| --- | --- |
| `DATABASE_URL` | محدود، پاس ورڈ سے محفوظ asyncpg PostgreSQL DSN؛ یہ فراہمی کے لیے استعمال ہونے والا/سپر یوزر لاگ اِن نہیں |
| `ALLOWED_STORES` | قابلِ اعتماد مقامی آپریٹر کے منتخب کردہ، کوما سے جدا کردہ اسٹور IDs، مثلاً `seattle` |
| `AZURE_OPENAI_ENDPOINT` | تلاش تک اختیاری/ingestion: پروجیکٹ پاتھ کے بغیر HTTPS ریسورس endpoint |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | آپ کی اصل مطابقت رکھنے والی embedding deployment کا نام |
| `EMBEDDING_DIMENSIONS` | `1536`، جو schema اور adapter سے مطابقت رکھتا ہو |
| `INGEST_DATABASE_URL` | صرف آپریٹر کے لیے ingestion DSN؛ MCP ہوسٹ کو کبھی فراہم نہ کریں |
| `TEST_DATABASE_URL` | محدود runtime لاگ اِن استعمال کرنے والا، اختیاری طور پر فعال کیا گیا seeded عارضی ڈیٹا بیس |

یہ ایک **مقامی stdio اعتماد کی حد**. قبول نہ کریں `ALLOWED_STORES` کی طرف سے
ٹول کالرز، کلائنٹ میٹاڈیٹا، یا غیر مصدقہ HTTP headers۔ دور دراز سے/متعدد صارفین کی
سروس کے لیے مکمل کریں [اضافی اجازت نامے کا ڈیزائن](../02-Security/README.md)
listener ظاہر کرنے سے پہلے۔

## PostgreSQL فراہم کریں

ایک نیا مخصوص، عارضی ڈیٹا بیس استعمال کریں جس میں pgvector دستیاب ہو اور مناسب
پاس ورڈ/TLS/نیٹ ورک ترتیب ہو۔ فراہمی کے آپریٹر کی حیثیت سے، لاگو کریں
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) ایک بار، پھر [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
پیروی کریں [ڈیٹا بیس لیب](../04-Database/README.md) کردار کے/پاس ورڈ کے مراحل کے لیے۔

اسکیما صرف SELECT کی اجازت والا `mcp_reader` کردار بناتا ہے اور تمام tenant
ٹیبلز پر RLS نافذ کرتا ہے۔ ایپ کو اس کردار کا وارث الگ non-owner لاگ اِن دیں۔ اسے کبھی
سپر یوزر، `BYPASSRLS`تحریری اجازتیں، یا من مانا اسکیما بنانے کی اجازت نہ دیں۔
آغاز واضح طور پر بائی پاس کرنے والے کرداروں سے انکار کرتا ہے؛ ڈیٹا بیس کی اجازتوں اور/ملکیت کے لیے اب بھی
آپریٹر کا جائزہ اور لائیو تصدیق ضروری ہے۔

Seed ڈیٹا مصنوعی ہے اور اس کے معلوم مجموعے ہیں: Seattle میں بارش کی جیکٹ کی آمدنی
`"160.00"` دو یونٹس کے لیے ہے؛ Redmond میں باغبانی کے دستانوں کی آمدنی `"36.00"` تین کے لیے ہے۔
seed script میں کوئی embeddings گھڑی نہیں گئیں۔

## اصل انحصارات کے ساتھ چلائیں

جب `DATABASE_URL` اور `ALLOWED_STORES=seattle` فراہم ہوں، تو چلائیں:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

masked prompt پر مکمل runtime DSN درج کریں، مثلاً
`postgresql://zava_app:<password>@<host>:5432/zava_lab` اپنے اصل
پاس ورڈ اور ہوسٹ کے ساتھ۔ PostgreSQL connection URIs کی ضرورت کے مطابق پاس ورڈ میں محفوظ حروف کو
فیصد-انکوڈ کریں۔ اسناد کسی tracked
فائل یا issue میں نہ چسپاں کریں۔
نتیجے میں بننے والا environment variable اس عمل اور اس کے
بچوں کے لیے قابلِ مطالعہ ہے؛ قابلِ اعتماد terminal استعمال کریں اور مکمل ہونے پر اسے صاف کریں
`Remove-Item Env:DATABASE_URL`.

کلائنٹ اس ماحول کا Python استعمال کرتے ہوئے لانچ کرتا ہے `server.py`، واضح طور پر
دریافت کرتا ہے، اور Seattle فروخت رپورٹ کی درخواست کرتا ہے۔ سرور کے لیے ہوسٹ
کمانڈ ہے `python server.py` اس virtual environment کا استعمال کرتے ہوئے۔
یہ MCP stdio ان پٹ کا انتظار کرتا ہے؛ یہ browser URL نہیں ہے۔

صرف تلاش اور ingestion کے لیے Foundry کی ترتیب درکار ہے۔ استعمال کریں
[تلاش کی لیب](../07-Semantic-Search/README.md) الگ provider
شناخت کو رسائی دینے، حقیقی vectors بنانے کے لیے `python ingest.py`، اور موازنہ کریں
معنوی/ہائبرڈ/سفارش کے نتائج۔ ماڈل کی تبدیلی کے لیے مطابقت رکھنے والی
دوبارہ ingestion ضروری ہے، vector spaces کو ملانے کے بجائے۔

## حقیقی PostgreSQL تنہائی کی تصدیق کریں

مقرر کریں `TEST_DATABASE_URL` پہلے سے seed کیے گئے
مخصوص ڈیٹا بیس کے لیے محدود runtime لاگ اِن پر۔ پھر چلائیں `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

پہلے مقرر کریں `DATABASE_URL` اوپر دیے گئے masked prompt کا استعمال کرتے ہوئے۔ لائیو ٹیسٹ کو درکار ہے
دونوں seeded اسٹورز تک رسائی کی اجازت، اس لیے فراہمی کے لاگ اِن کے بجائے
لیب 04 کا محدود ڈیٹا بیس لاگ اِن استعمال کریں۔ مکمل ہونے پر دونوں environment variables
صاف کر دیں۔

یہ ٹیسٹ ڈیٹا بیس فراہم نہیں کرتا، نہ/ڈیٹا بیس حذف کرتا، کردار بناتا، یا کچھ deploy کرتا ہے۔
یہ context کے بغیر حقیقی RLS انکار، دوبارہ استعمال شدہ connection پر دونوں اسٹورز،
متوازی آپریشنز، rollback صفائی، اور مسترد شدہ تحریروں کی جانچ کرتا ہے۔ DSN کے بغیر،
pytest ان جانچوں کو چھوڑ دیتا ہے؛ mocks حقیقی RLS رویے کو ثابت نہیں کرتے۔

## آپ نے کیا سیکھا

ایک مربوط ایپ پروٹوکول routing، محفوظ ڈیٹا بیس رسائی، retrieval،
اور عملی حدود سکھا سکتی ہے، نامکمل ٹکڑوں کی نقل کیے بغیر۔
واپس جائیں [سبق کے نقشے پر](../README.md) یا شروع کریں
[تعارف۔](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# MCP نصاب کی توثیقی آڈٹ

> **تاریخی بنیاد، 2 دسمبر 2026:** یہ جزوی رپورٹ محفوظ رکھتی ہے
> اصل آڈٹ اسنیپ شاٹس اور نمونے کے نتائج؛ یہ موجودہ منتقلی کی
> حیثیت یا سیکیورٹی کلیئرنس کی رپورٹ نہیں ہے۔ دیکھیں
> [اصلاحی رپورٹ](./REMEDIATION_REPORT.md) بعد کی تبدیلیوں، موجودہ
> تصدیقی کوریج اور باقی رکاوٹوں کے لیے۔ وہ معاون رپورٹ
> الگ سے [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> اس کے نسبتی لنک کے لیے ضروری ہے کہ PR ضم کیا جائے۔
>
> **تصحیح، 3 دسمبر 2026:** رابطہ کار آڈٹ کے معائنے میں
> ہر ریکارڈ کی اصل حالت سے پتا چلا کہ 185 ریکارڈ والے دونوں ایکسپورٹس میں
> **184 کھلے الرٹس** (21 انتہائی اہم، 45 زیادہ، 96 درمیانے، 22 کم) اور ایک درمیانے درجے کا
> الرٹ بھی تھا جو اس آڈٹ سے پہلے، 23 اکتوبر کو ٹھیک ہو چکا تھا۔ ایک آزاد
> صفحہ وار سوال نے ان حالتوں کی تصدیق کی۔ 184 کی گنتی والا پش بینر
> درست تھا؛ واپس کیے گئے 185 ریکارڈز کا مطلب 185 کھلے الرٹس نہیں تھا۔ کوئی بھی بندش
> مجوزہ پیچز کے کھاتے میں نہیں ڈالی گئی۔ ذیل میں اصل گنتی
> تاریخی رپورٹنگ کے طور پر برقرار ہے، موجودہ حالت کی درست کردہ گنتی نہیں؛ دیکھیں
> [اصلاحی رپورٹ](./REMEDIATION_REPORT.md) حتمی تطبیق کے لیے۔
> مسترد کردہ Dependabot
> الرٹس، کھلے کوڈ اسکیننگ الرٹس اور ریپوزٹری ایڈوائزریز کی ہر ایک کی تعداد
> صفر تھی؛ ان گنتیوں سے اسکینر کی کوریج ثابت نہیں ہوتی۔ سیکرٹ اسکیننگ
> نے HTTP 404 واپس کیا، اور سیکیورٹی سیٹنگز نے HTTP 403/404 واپس کیا، اس لیے یہ
> ابھی بھی **غیر تصدیق شدہ**. کھلے PRs میں موجود پیچز سے براہِ راست الرٹس بند نہیں ہوتے۔

## انتظامی خلاصہ

**حیثیت: جزوی؛ سیکیورٹی کلیئرنس نہیں.** اس آڈٹ کا آغاز
`main` پر `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2 دسمبر کو ہوا،
2026. تیار کردہ تراجم اور ترجمہ شدہ تصاویر کو خارج رکھا گیا۔
اصلاح کی تفصیلات تیار کردہ پل ریکوئسٹس کا حوالہ دیتی ہیں، پہلے سے
ضم کی گئی تبدیلیوں کا نہیں `main`.

موجودہ تصریح اب بھی **2026-07-28**. آزمائے گئے متعدد نمونے
وہی نظرثانی استعمال کرتے ہیں؛ آزمائے گئے آٹھ JavaScript/TypeScript سرور اب بھی بات چیت کے لیے
2025-11-25 استعمال کرتے ہیں۔ یہ پرانے نظام کے ساتھ مطابقت کی مثالیں ہیں، موجودہ پروٹوکول کی
عمل درآمد نہیں۔

GitHub کے دونوں صفحہ وار اسنیپ شاٹس میں **185 کھلے Dependabot الرٹس**.
تھے۔ کوئی الرٹ مسترد نہیں کیا گیا، کوئی پل ریکوئسٹ ضم نہیں کی گئی، اور کوئی سیکرٹ
روٹیٹ نہیں کیا گیا۔ سیکرٹ اسکیننگ تک رسائی نہیں تھی؛ کوڈ اسکیننگ الرٹس کا خالی
جواب یہ ثابت نہیں کرتا کہ CodeQL ریپوزٹری کا احاطہ کرتا ہے۔

| شدت | پہلے فعال | بعد میں فعال | مقامی طور پر اصل حد سے باہر ہونے والے نئے | آڈٹ شدہ مین برانچ میں پہلے ہی درست | مقامی طور پر اب بھی متاثر یا اپ گریڈ نہ کیے گئے |
|---|---:|---:|---:|---:|---:|
| انتہائی اہم | 21 | 21 | 4 | 2 | 15 |
| زیادہ | 45 | 45 | 36 | 0 | 9 |
| درمیانہ | 97 | 97 | 89 | 1 | 7 |
| کم | 22 | 22 | 20 | 0 | 2 |
| کل | 185 | 185 | 149 | 3 | 33 |

یہ **الرٹ کی الگ الگ مثالوں کی گنتی ہے،**, منفرد خامیوں کی نہیں۔ مقامی
حد کا تقابل، GitHub کی جانب سے حل کیے جانے، تازہ جامع ایڈوائزری
اسکین یا قابلِ استحصال ہونے کا ثبوت نہیں ہے۔ GitHub کی گنتیاں اس وقت تک تبدیل نہیں ہوں گی جب تک
مینٹینرز قابلِ اطلاق تبدیلیاں ضم نہیں کرتے اور GitHub الرٹس کی دوبارہ گنتی نہیں کرتا۔

محدود رسائی والی معاون رپورٹ میں 185 قطاروں کا Alert Register، اصل
اور حتمی ورژن کا تقابل، ایڈوائزری شناخت کار، اصلاحی گروپس، انفرادی
رکاوٹیں اور مکمل انوینٹری شامل ہیں۔ خام توثیق شدہ الرٹ ایکسپورٹس اور
ترمیم شدہ سیکرٹ اسکین امیدوار دانستہ طور پر **اس عوامی
ریپوزٹری میں**, کے مطابق [SECURITY.md](./SECURITY.md).
معاون رپورٹ اور کمانڈ کے شواہد آڈٹ سیشن کے ساتھ محفوظ ہیں۔

## بنیادی معلومات

سرکاری ذرائع کی جانچ **2026-12-02 UTC**. پیکیج کا ورژن،
پروٹوکول کا ورژن نہیں ہوتا، اور ریلیز کا اعلان یہ ثابت نہیں کرتا کہ کوئی نمونہ بن جاتا ہے۔

| جزو | مشاہدہ شدہ تازہ ترین مستحکم ورژن | ماخذ اور وضاحت |
|---|---|---|
| MCP تصریح | 2026-07-28 | [تصریح](https://modelcontextprotocol.io/specification), [ریلیز](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [تبدیلیوں کی فہرست](https://modelcontextprotocol.io/specification/2026-07-28/changelog). صفحہ وار ریلیز کی مکمل تاریخ میں اس سے نئی کوئی ریلیز یا RC نہیں تھی؛ 2026-07-28-RC حتمی ریلیز سے پہلے کا ہے۔ |
| Python `mcp` | 2.3.0 | [سرکاری ریلیز](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)؛ Python 3.10 یا اس کے بعد کا ورژن۔ |
| TypeScript تقسیم شدہ SDK | 2.4.0 | [سرکاری ریلیز](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0)؛ client، server، core اور server-legacy کے الگ پیکیجز ہیں۔ Node adapter کی ریلیز 2.1.2 ہے۔ |
| TypeScript یک سنگی `@modelcontextprotocol/sdk` | 1.32.2 | [سرکاری ریلیز](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). غیر موجود یک سنگی SDK 2.4.0 انسٹال نہ کریں۔ |
| C# `ModelContextProtocol` | 2.4.0 | [سرکاری ریلیز](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). یہاں رن ٹائم پر عمل درآمد کی تصدیق نہیں ہوئی۔ |
| Java SDK | 2.2.0 | [سرکاری ریلیز](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [سرکاری ریلیز](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI اور بنیادی Java SDK کے ورژن نمبر مختلف ہیں۔ |
| Rust `rmcp` | 3.12.1 | [سرکاری ریلیز](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | موجود نہیں | آڈٹ شدہ انگریزی ماڈیولز میں Go کے ٹریک کیے جانے والے کوئی dependency manifests نہیں ملے۔ |
| MCP Inspector | 2.17.0 ریلیز | [سرکاری ریلیز](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). ترتیب شدہ npm مرر نے 2.16.0 بتایا؛ اشاعت کی برابری اور Inspector 2.17.0 پر عمل درآمد **غیر تصدیق شدہ**. |
| اجازت کاری | 2026-07-28 | [اجازت کاری کے سرکاری تقاضے](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| سیکیورٹی کے بہترین طریقے | 2026-07-28 | [سرکاری سیکیورٹی رہنمائی](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## الرٹس کا رجسٹر

محدود رسائی والے رجسٹر میں ہر فعال الرٹ کے لیے ایک قطار ہے، جس میں ماخذ،
نمبر، GHSA/CVE، شدت اور فراہم کردہ CVSS اسکور، پیکیج، ایکو سسٹم، مینی فیسٹ،
ماڈیول، متاثرہ حد، پیچ شدہ ورژن، انحصار کا تعلق اور دائرۂ کار،
Dependabot PR، UTC دنوں میں عمر، بنیادی ورژن، حتمی ورژن اور فیصلہ درج ہیں۔
غائب فیلڈز کو **غیر تصدیق شدہ**, کے طور پر نشان زد کیا گیا ہے، ان کا اندازہ نہیں لگایا گیا۔

ایکسپورٹ میں کھلے اور مسترد کردہ Dependabot الرٹس کے تمام صفحات، کھلے
کوڈ اسکیننگ الرٹس اور ریپوزٹری ایڈوائزریز شامل ہیں۔ دونوں اسنیپ شاٹس میں یہ نتائج ملے:

| ماخذ | مشاہدہ شدہ نتیجہ |
|---|---|
| کھلے Dependabot الرٹس | 185: 179 npm، 2 pip، 4 Rust |
| مسترد کردہ Dependabot الرٹس | 0 |
| کھلے کوڈ اسکیننگ الرٹس | 0؛ اسکینر کی فعالیت اور زبانوں کی کوریج کی تصدیق نہیں ہوئی |
| کھلے سیکرٹ اسکیننگ الرٹس | **غیر تصدیق شدہ: HTTP 404**, غیر فعال یا ناقابلِ رسائی |
| ریپوزٹری سیکیورٹی ایڈوائزریز | 0 |
| کھلے Dependabot PRs | 0؛ جائزے یا انضمام کے لیے کوئی Dependabot PR نہیں |

تین فعال الرٹس آڈٹ شدہ `main` لاک فائلوں کے مقابلے میں پرانے ہیں۔
محدود رسائی والے ضمیمے میں عین شواہد درج ہیں اور اس سے پہلے دوبارہ گنتی کی سفارش کی گئی ہے کہ
انہیں مسترد کرنے پر `inaccurate` غور کیا جائے۔ انہیں ان اصلاحات کے کھاتے میں نہیں ڈالا گیا۔
دوسرے غیر حل شدہ گروپس کے لیے ذمہ دار کردار، واضح رکاوٹ اور
عبوری تخفیف مقرر ہے؛ ریپوزٹری نے کسی فرد کو ذمہ دار نہیں ٹھہرایا۔

### تیار کردہ پل ریکوئسٹس

| دائرۂ کار | پل ریکوئسٹ | اصل الرٹس کی نئی طور پر حل شدہ مثالیں | حدود |
|---|---|---:|---|
| ماڈیول 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | تمام 12 auth ٹیسٹ کامیاب ہیں؛ اس کا مطلب یہ دعویٰ نہیں کہ npm-audit صاف ہے۔ |
| ماڈیول 03 npm اور کیلکولیٹرز | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | دو placeholder ٹیسٹ کمانڈز ناکام ہوتی ہیں؛ basic-host کی صاف تنصیب رکی ہوئی ہے؛ پرانے SDK کی منتقلی نامکمل ہے۔ |
| ماڈیول 10 لیب لاکس | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | پہلے ہی پیچ شدہ دو یتیم لاک اندراجات بھی ہٹائے گئے؛ بیرونی Git/ڈیسک ٹاپ ایکشنز نہیں چلائے گئے۔ |

مقامی پیکیج مینیجر کے ذریعے dependency resolution کیا گیا۔ تبدیل نہ ہونے والے npm آرٹیفیکٹس کی موجودہ SHA512 integrity
قدریں برقرار رکھی گئیں۔ Python لاکس میں ان کے اصل
عوامی آرٹیفیکٹ URLs اور ہیشز برقرار ہیں؛ ان کے dependency graphs مقامی `uv`
دوبارہ تخلیق سے مطابقت رکھتے ہیں۔ مرر کے مخصوص registry URLs دانستہ طور پر شامل نہیں کیے گئے۔
ماڈیول 04 میں انحصار کی خالص تبدیلی نہیں ہوئی: کی گئی اپ ڈیٹ نے
اس کے باقی الرٹس حل نہیں کیے۔

## انوینٹری

جامد انوینٹری میں شامل ہیں **نمونوں کے 77 ممکنہ/لیب روٹس** اور **46
dependency manifests** ماڈیول 00 سے 12 تک۔ کچھ روٹس مرکزی
اسباق یا ایمبیڈڈ کوڈ کی لیبز ہیں؛ اس کا یہ مطلب نہیں کہ 77 الگ سے چلنے والی
ایپلی کیشنز ہیں یا ہر fenced snippet کی مکمل فہرست ہے۔

<!-- audit:inventory-summary -->

| شناخت شدہ قسم | ممکنہ روٹس |
|---|---|
| C# | 10 |
| C#، Java، Python، Rust، TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/ایمبیڈڈ snippets | 16 |
| نوٹ بک | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

محدود رسائی والی انوینٹری میں ہر روٹ کے مطلوبہ فیلڈز شامل ہیں: ماڈیول، راستہ،
زبان، ظاہر کردہ رن ٹائم، دستیاب ہونے پر MCP SDK کا اعلان اور حل شدہ ورژن،
ذکر کردہ اور مشاہدہ شدہ پروٹوکول ورژن، ٹرانسپورٹ کے اشارے، auth
جائزے کی حیثیت، ٹیسٹ کی شناخت، README/چلانے کے مراحل کے جائزے کی حیثیت اور شدت کے لحاظ سے الرٹس کی تعداد
بھی شامل ہے۔ کلیدی لفظوں کے میل کو اجازت کاری یا ٹرانسپورٹ کے درست رویے کا ثبوت نہیں سمجھا گیا۔
یا ٹرانسپورٹ کے رویے کا ثبوت نہیں سمجھا گیا۔

### مقررہ ورژن اور مطابقت کے فیصلے

- auth نمونے کے موجودہ modular TypeScript پیکیجز SDK 2.4.0 پر حل ہوتے ہیں؛
  ان کے manifest کی ورژن حدود اس مستحکم سلسلے سے مطابقت رکھتی ہیں۔
- آزمائے گئے یک سنگی SDK 1.x نمونے پرانے نظام کے ہیں۔ ان کے لیبل برقرار رکھیں، جب تک
  imports، APIs، manifests، clients اور پروٹوکول کی جانچ سب ایک ساتھ منتقل نہ ہوں؛ صرف
  کامیاب TypeScript build کافی نہیں۔
- کیس اسٹڈی میں Python کا `<2` cap، Chainlit کی/Semantic Kernel
  مطابقت برقرار رکھتا ہے۔ تازہ محدود resolution کامیاب رہا `pip-audit`. ہٹانا
  اس cap کو، integration آزمائے بغیر، **غیر تصدیق شدہ**.
- ہے۔ Rust کی `rmcp` 2.1.0 declarations مستحکم 3.12.1 سے پرانی ہیں۔ Spring
  AI 2.0.2 استعمال کرنے والی Java مثالیں 2.1.0 سے پرانی ہیں۔ ان پابندیوں کے تحت مطابقت اور اصلاح
  کے لیے درکار ٹول چینز دستیاب نہیں؛ کوئی غیر آزمودہ بڑی اپ گریڈ نہیں کی گئی۔
- C# کی 2.4.0 declarations مشاہدہ شدہ SDK بنیادی ورژن سے مطابقت رکھتی ہیں، لیکن پیکیج کی بحالی،
  builds، ٹیسٹس اور پروٹوکول پر عمل درآمد بدستور **غیر تصدیق شدہ**.
- ہیں۔ Inspector کے انحصارات میں SDK کے پرانے اور قبل از ریلیز اجزا شامل ہیں۔
  مرر کے فرق کی وجہ سے یہ دعویٰ نہیں کیا جا سکتا کہ تازہ ترین Inspector انسٹال کیا گیا تھا۔

محدود رسائی والے ضمیمے میں ماخذ کی سطروں کے مطابق مقررہ ورژنز کا اشاریہ اور فیصلے شامل ہیں۔
نثری متن میں ذکر کو خودکار طور پر نافذ شدہ dependency caps نہیں سمجھا جاتا۔

## تصریح سے مطابقت

ذیل کی حیثیتیں لاگو ہوتی ہیں **حوالہ شدہ شواہد پر،**, ریپوزٹری میں ہر وقوعے پر نہیں۔
درست دستاویزات، رن ٹائم کی مطابقت سے الگ چیز ہیں۔

<!-- audit:conformance -->

| تقاضا | جائزہ | فائل/سطر کے شواہد | وضاحت |
|---|---|---|---|
| بے حالت بنیادی حصہ اور درخواست کا metadata | رہنما میں درست؛ پرانا کوڈ بدستور موجود | `01-CoreConcepts/mcp-2026-07-28.md:73` | جدید Python کے دریافت سے متعلق سات چیکس کامیاب ہوئے؛ آزمائے گئے آٹھ JS/TS اہداف اب بھی پرانا handshake استعمال کرتے ہیں۔ |
| دریافت اور ورژن کی خرابیاں | رہنما اور آزمائے گئے جدید ذیلی حصے میں درست | `01-CoreConcepts/mcp-2026-07-28.md:73` | سات اہداف نے غیر معاون ورژن کو -32022 کے ساتھ مسترد کیا۔ |
| Routing headers اور ہٹایا گیا GET/دوبارہ شروع کرنے کی سہولت | رہنما میں درست؛ HTTP کے دیگر نمونے غیر تصدیق شدہ | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Auth HTTP ٹیسٹس کامیاب؛ پوری ریپوزٹری کے لیے HTTP مطابقت کا کوئی دعویٰ نہیں۔ |
| MRTR کی input درخواستیں اور جوابات | غلط مثال درست کی گئی | `01-CoreConcepts/mcp-2026-07-28.md:106` | مثال اب method/params اور object schema استعمال کرتی ہے؛ InputRequiredResult کو MCP 2.3.0 کی اقسام کے مقابلے میں validate کیا گیا۔ |
| لازمی resultType | وضاحت شامل کی گئی؛ آزمودہ ذیلی حصہ درست | `01-CoreConcepts/mcp-2026-07-28.md:135` | مشاہدہ شدہ جدید کامیاب smoke جوابات میں سبھی complete رکھتے ہیں۔ |
| ہٹایا گیا ping اور logging/setLevel | وضاحت شامل کی گئی | `01-CoreConcepts/mcp-2026-07-28.md:151` | ہر درخواست کے لیے log level درج ہے؛ ان methods کی عدم موجودگی کی جامع جانچ نہیں کی گئی۔ |
| Tasks اور توسیعات | رہنما میں درست؛ مطالعہ گائیڈ کے لیبل درست کیے گئے | `01-CoreConcepts/mcp-2026-07-28.md:170` | تجرباتی Tasks انضمامات کو مکمل طور پر نہیں چلایا گیا۔ |
| Cache فیلڈز اور متعین فہرستیں | نامکمل وضاحت درست کی گئی؛ آزمودہ ذیلی حصے میں مشاہدہ کیا گیا | `01-CoreConcepts/mcp-2026-07-28.md:144` | جدید cacheable smoke جوابات کا معائنہ کیا گیا؛ ہر عمل کے اندر دہرائی گئی tool فہرستوں کی ترتیب برقرار رہی۔ |
| غائب resource کی خرابی -32602 | رہنما میں درست؛ رن ٹائم پر خرابیوں کی کوریج غیر تصدیق شدہ | `01-CoreConcepts/mcp-2026-07-28.md:225` | یہ دعویٰ نہیں کہ ہر سرور کے غائب resource والے branch کو آزمایا گیا۔ |
| 3.14 نمونہ گیری | متروک ہونے کا درست نوٹس اور متبادل | `03-GettingStarted/14-sampling/README.md:4` | فراہم کنندہ سے منسلک متبادل، اسناد کے بغیر UNVERIFIED کالز کرتا ہے۔ |
| 5.4 جڑیں | متروک ہونے کا درست نوٹس اور متبادل | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | واضح کیا گیا ہے کہ جڑیں رسائی کنٹرول کا طریقۂ کار نہیں ہیں۔ |
| 5.6 نمونہ گیری | متروک ہونے کا درست نوٹس اور متبادل | `05-AdvancedTopics/mcp-sampling/README.md:4` | ٹیوننگ/فراہم کنندہ کی مثالوں پر مکمل طور پر عمل درآمد نہیں کیا گیا۔ |
| واضح بین النداء ہینڈلز | گائیڈ میں درست؛ اجازت سے متعلق وضاحت شامل کر دی گئی | `01-CoreConcepts/mcp-2026-07-28.md:93` | کال کرنے والے کی پابندی، فی آپریشن اجازت، میعاد ختم ہونے اور منسوخی کو دستاویزی شکل دی گئی ہے۔ |
| میزبان/کلائنٹ/سرور/ماڈل کی اصطلاحات | نمونے میں شامل بنیادی تعریفوں میں درست؛ عالمی جائزہ UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | میزبان کلائنٹ کے اجزا بناتا ہے؛ ماڈل کا ارادہ بذاتِ خود MCP ٹرانسپورٹ کا نفاذ نہیں ہوتا۔ |

<!-- /audit:conformance -->

Python کے سات اہداف نے 2026-07-28 کی دریافت قبول کی اور ایک غیر معاون
ورژن کو `-32022`کے ساتھ مسترد کیا؛ آٹھ JavaScript/TypeScript اہداف نے پرانا
متبادل بھی طے کیا۔ بار بار آنے والی `tools/list` درخواستوں کی ترتیب ہر آزمائشی
عمل کے اندر مستحکم تھی۔ اس سے مختلف انسٹینسز کے درمیان ترتیب یا تمام
مطابقتی سوئٹ کے منظرناموں کا ثبوت نہیں ملتا۔

## نمونے کے نتائج

**PASS** ذیل کا مطلب ہے کہ نام زدہ جانچ کامیاب ہوئی، یہ نہیں کہ ہر مطلوبہ
اینڈ ٹو اینڈ منظرنامہ کامیاب ہوا۔ **FIXED** دوبارہ پیدا کیے گئے اور درست کیے گئے
نقص کی نشاندہی کرتا ہے۔ **FAIL** کا مطلب ہے کہ چلائی گئی جانچ ناکام ہوئی۔ **BLOCKED** کا مطلب ہے کہ مطلوبہ
کوریج نامکمل ہے۔ ہر روٹ کی مکمل میٹرکس درج ذیل ہے۔

<!-- audit:sample-results -->

| روٹ | چلائی گئی جانچیں | حیثیت | وضاحت |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm bundle PASS | BLOCKED | Build/install کی جانچیں کامیاب ہوئیں؛ مکمل نمونے کی/انضمامی کوریج نامکمل ہے |
| `03-GettingStarted/01-first-server/solution/dotnet` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/01-first-server/solution/java` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `03-GettingStarted/01-first-server/solution/rust` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/01-first-server/solution/typescript` | npm bundle PASS؛ stdio PASS (2025-11-25) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `03-GettingStarted/02-client` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/02-client/solution/dotnet` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/02-client/solution/java` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/02-client/solution/python` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/02-client/solution/rust` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/02-client/solution/server` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/02-client/solution/typescript` | npm bundle PASS؛ stdio PASS (2025-11-25) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `03-GettingStarted/03-llm-client/solution/dotnet` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/03-llm-client/solution/java` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/03-llm-client/solution/python` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/03-llm-client/solution/rust` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm bundle PASS؛ stdio PASS (2025-11-25) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm bundle PASS؛ stdio PASS (2025-11-25) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/06-http-streaming/solution/python` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `03-GettingStarted/10-advanced/code/typescript` | npm bundle FAIL | FAIL | Build کامیاب؛ درج شدہ ٹیسٹ ناکام ہونے والا عارضی ٹیسٹ ہے |
| `03-GettingStarted/11-simple-auth/code/basic/python` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm bundle PASS | BLOCKED | Build/install کی جانچیں کامیاب ہوئیں؛ مکمل نمونے کی/انضمامی کوریج نامکمل ہے |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm bundle PASS | BLOCKED | Build/install کی جانچیں کامیاب ہوئیں؛ مکمل نمونے کی/انضمامی کوریج نامکمل ہے |
| `03-GettingStarted/11-simple-auth/solution/python` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm bundle PASS | BLOCKED | Build/install کی جانچیں کامیاب ہوئیں؛ مکمل نمونے کی/انضمامی کوریج نامکمل ہے |
| `03-GettingStarted/14-sampling/code/python` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/14-sampling/solution/python` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm bundle FAIL | FAIL | Build کامیاب؛ درج شدہ ٹیسٹ ناکام ہونے والا عارضی ٹیسٹ ہے |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm bundle FAIL | BLOCKED | مطلوبہ mirror artifact دستیاب نہ ہونے کے باعث صاف تنصیب رکی ہوئی ہے |
| `03-GettingStarted/samples/csharp/src` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/samples/java/calculator` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/samples/javascript` | npm bundle PASS؛ stdio PASS (2025-11-25) | FIXED | دوبارہ پیدا ہونے والی stdout پروٹوکول کی خرابی درست کر دی گئی؛ حساب اور صفر سے تقسیم کی رجعتی جانچ کامیاب |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28)؛ pytest کے 2 ٹیسٹ اور براہِ راست پروٹوکول/فنکشن کی جانچیں PASS | PASS | Calculator کی stdio جانچیں کامیاب؛ یہ عمومی مطابقت کی سند نہیں |
| `03-GettingStarted/samples/rust` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `03-GettingStarted/samples/typescript` | npm bundle PASS؛ stdio PASS (2025-11-25) | FIXED | دوبارہ پیدا ہونے والی stdout پروٹوکول کی خرابی درست کر دی گئی؛ حساب اور صفر سے تقسیم کی رجعتی جانچ کامیاب |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `04-PracticalImplementation/samples/java/containerapp` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `04-PracticalImplementation/samples/javascript` | npm bundle PASS؛ stdio PASS (2025-11-25) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `04-PracticalImplementation/samples/typescript` | npm bundle PASS؛ stdio PASS (2025-11-25) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `05-AdvancedTopics` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `05-AdvancedTopics/mcp-oauth2-demo` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `05-AdvancedTopics/web-search-mcp` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `08-BestPractices/reliability-sidecars/python` | unittest کے 6 کیس PASS | PASS | دستاویزی مقامی قابلِ اعتماد ہونے کی جانچ کی گئی؛ میزبانی شدہ سروس کے ساتھ انضمام کا دعویٰ نہیں |
| `09-CaseStudy/docs-mcp/solution/python` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | stdio کی اسموک جانچ کامیاب؛ مکمل README/کلاؤڈ/HTTP کی توثیق نہیں |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm bundle PASS | BLOCKED | Build/install کی جانچیں کامیاب ہوئیں؛ مکمل نمونے کی/انضمامی کوریج نامکمل ہے |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | دریافت/mock weather کامیاب؛ بیرونی Git اور VS Code ٹولز کو دانستہ طور پر نہیں چلایا گیا |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm bundle PASS | BLOCKED | Build/install کی جانچیں کامیاب ہوئیں؛ مکمل نمونے کی/انضمامی کوریج نامکمل ہے |
| `11-MCPServerHandsOnLabs/00-Introduction` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `11-MCPServerHandsOnLabs/01-Architecture` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `11-MCPServerHandsOnLabs/02-Security` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `11-MCPServerHandsOnLabs/03-Setup` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `11-MCPServerHandsOnLabs/04-Database` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | رن ٹائم UNVERIFIED؛ صرف جامد فہرست | BLOCKED | صرف README پر مبنی مطلوبہ صاف سیٹ اپ، رن ٹائم/ٹول کالز یا انضمامات کی مکمل جانچ نہیں ہوئی |
| `11-MCPServerHandsOnLabs/06-Tools` | غیر مصدقہ رن ٹائم؛ صرف جامد فہرست | مسدود | درکار صاف README-only سیٹ اپ، رن ٹائم/ٹول کالز، یا انٹیگریشنز کی مکمل آزمائش نہیں ہوئی |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | غیر مصدقہ رن ٹائم؛ صرف جامد فہرست | مسدود | درکار صاف README-only سیٹ اپ، رن ٹائم/ٹول کالز، یا انٹیگریشنز کی مکمل آزمائش نہیں ہوئی |
| `11-MCPServerHandsOnLabs/08-Testing` | غیر مصدقہ رن ٹائم؛ صرف جامد فہرست | مسدود | درکار صاف README-only سیٹ اپ، رن ٹائم/ٹول کالز، یا انٹیگریشنز کی مکمل آزمائش نہیں ہوئی |
| `11-MCPServerHandsOnLabs/09-VS-Code` | غیر مصدقہ رن ٹائم؛ صرف جامد فہرست | مسدود | درکار صاف README-only سیٹ اپ، رن ٹائم/ٹول کالز، یا انٹیگریشنز کی مکمل آزمائش نہیں ہوئی |
| `11-MCPServerHandsOnLabs/10-Deployment` | غیر مصدقہ رن ٹائم؛ صرف جامد فہرست | مسدود | درکار صاف README-only سیٹ اپ، رن ٹائم/ٹول کالز، یا انٹیگریشنز کی مکمل آزمائش نہیں ہوئی |
| `11-MCPServerHandsOnLabs/11-Monitoring` | غیر مصدقہ رن ٹائم؛ صرف جامد فہرست | مسدود | درکار صاف README-only سیٹ اپ، رن ٹائم/ٹول کالز، یا انٹیگریشنز کی مکمل آزمائش نہیں ہوئی |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | غیر مصدقہ رن ٹائم؛ صرف جامد فہرست | مسدود | درکار صاف README-only سیٹ اپ، رن ٹائم/ٹول کالز، یا انٹیگریشنز کی مکمل آزمائش نہیں ہوئی |

<!-- /audit:sample-results -->

### کمانڈز اور مشاہدہ شدہ نتیجہ

| جانچ | کمانڈز | مشاہدہ شدہ شواہد |
|---|---|---|
| npm پروجیکٹ کی جانچیں | 17 میں سے ہر پروجیکٹ میں: `npm ci --ignore-scripts --no-audit --no-fund`، متعین کردہ build، جہاں موجود ہوں وہاں متعین کردہ tests | 14 کمانڈ بنڈل کامیاب ہوئے، 3 ناکام۔ زیادہ تر پروجیکٹس میں ٹیسٹ موجود نہیں ہیں۔ لائف سائیکل اسکرپٹس جان بوجھ کر غیر فعال رکھی گئیں، اس لیے یہ README کے ہر سیٹ اپ طریقۂ کار کا لفظی نفاذ نہیں ہے۔ |
| کیلکولیٹر ریگریشن | JavaScript `npm test`؛ TypeScript `npm test` builds کے بعد مشترکہ ٹیسٹ چلاتا ہے | دونوں کامیاب ہوئے۔ اصلاح سے پہلے، stdout کا ابتدائی متن JSON parsing میں ناکامی کا سبب بنا۔ چاروں حسابی ٹولز اور صفر سے تقسیم کی جانچ کی گئی۔ |
| TypeScript توثیق | `npm run build` اور `npm test` | Build اور 12 ٹیسٹ کامیاب ہوئے۔ بیرونی authorization-provider سائن اِن کی آزمائش نہیں کی گئی۔ |
| Python کیلکولیٹر | `python -m pytest -q`؛ موجودہ `test_calculator.py` | دو pytest ٹیسٹ اور براہِ راست پروٹوکول/فنکشن کی جانچیں کامیاب ہوئیں۔ |
| قابلِ اعتماد سائیڈکار | `python -m unittest discover` اس کی مثال والی ڈائریکٹری میں | چھ ٹیسٹ کامیاب ہوئے، جن میں ناکامی کے بعد/دوبارہ آغاز/اور ہم وقتی کارروائی کے معاملات شامل ہیں۔ |
| Stdio پروٹوکول کی فوری جانچ | سیشن تک محدود `smoke-stdio.py` ہر سرور شروع کرتا ہے اور JSON-RPC بھیجتا ہے | 14 PASS، 1 BLOCKED۔ دریافت یا پرانی initialization، ٹولز کی بار بار فہرست، جائزہ شدہ محفوظ ٹول کالز، ظاہر کردہ وسائل/ٹیمپلیٹس اور پرامپٹس کی آزمائش کی گئی۔ درکار جدید `resultType` اور cache فیلڈز کا معائنہ کیا گیا۔ |
| Python نحو | تمام ٹریک شدہ انگریزی Python فائلوں کو parse کریں `ast.parse` | 39 فائلیں parse ہوئیں۔ اس سے رن ٹائم کی درستگی ثابت نہیں ہوتی۔ |
| لیب لاک کی بحالی | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | دونوں حتمی مستند لاکس بحال کیے گئے؛ ہر ایک میں 38 پیکیجز۔ فوری جانچیں انہی عین لیب ماحولوں میں کی گئیں۔ |

ایڈوانسڈ TypeScript اور MCP Apps my-app پروجیکٹس build ہوتے ہیں، لیکن ان کے متعین کردہ
test اسکرپٹس ناکام placeholders ہیں۔ Basic-host صاف
تنصیب مکمل نہیں کر سکتا کیونکہ تشکیل شدہ mirror ایک درکار artifact کے لیے 404 لوٹاتا ہے۔
ان ناکامیوں کو خاموشی سے نہ ہٹائیں اور نہ ہی نمونوں کو مکمل طور پر آزمودہ کہیں۔

الگ تھلگ آڈٹ ٹولنگ میں Node 24.23.0 اور Python 3.13.14 استعمال ہوئے۔ میزبان پر
.NET runtime موجود تھا لیکن .NET SDK نہیں تھا، اور Java/Maven یا Rust/Cargo toolchain بھی موجود نہیں تھی۔
ان builds، tests، native scanners اور براہِ راست پروٹوکول جانچوں کی حیثیت **غیر مصدقہ**.
مشترکہ مشین پر عالمی رن ٹائم میں کوئی تبدیلی نہیں کی گئی۔

کلاؤڈ پر منحصر کوڈ، ماڈل کی ریٹائرمنٹ/تعیناتی کی دستیابی، Azure
ترتیب، براہِ راست OAuth-provider فلو، ڈیٹابیس RLS علیحدگی، VS Code
تعامل، اور auth ٹیسٹوں سے باہر HTTP رویہ بدستور **غیر مصدقہ**.
کوئی اسناد فراہم نہیں کی گئیں۔ تعیناتی کے aliases کو
مستند ماڈل IDs نہ سمجھا جائے۔ README کے ہر اقتباس کو compile یا اس کے
نفاذ سے موازنہ نہیں کیا گیا، اور تمام لیبز میں غائب فوری جانچیں شامل نہیں کی گئیں۔

## سیکیورٹی کے نتائج

### مواد کا جائزہ

یہ [ماخذ سیکیورٹی گائیڈ](./02-Security/mcp-security-best-practices.md)
پہلے ہی token audience validation، passthrough کی ممانعت، caller-bound handles،
کم سے کم مراعات، ان پٹ کی حدود، ٹول کی تعریف میں تبدیلیاں، اور proxy consent کا احاطہ کرتی ہے۔
یہ [auth نمونہ](./02-Security/samples/cimd-dcr-auth/README.md) فرق واضح کرتا ہے کہ
resource-server کی توثیق اور client/authorization-server کی ذمہ داریاں الگ ہیں،
CIMD کو ترجیح دیتا ہے، PKCE اور SSRF کنٹرولز بیان کرتا ہے، اور JWT اور
scope ٹیسٹوں کی آزمائش کی گئی ہے۔ یہ مشاہدات ہر سیکیورٹی اقتباس کا مکمل جائزہ نہیں ہیں۔

<!-- audit:security-coverage -->

| موضوع | جائزہ | فائل/لائن کے شواہد |
|---|---|---|
| OAuth 2.1 / PKCE | auth سیٹ اپ میں موجود؛ براہِ راست provider فلو غیر مصدقہ | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| محفوظ وسائل کا میٹاڈیٹا اور resource indicators | auth رہنمائی میں موجود؛ providers کے درمیان interoperability غیر مصدقہ | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Audience validation / passthrough نہیں | موجود؛ JWT/scope ٹیسٹ auth نمونے میں کامیاب | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 issuer validation | issuer غائب ہونے کی مشروط صورت کا اصول درست کیا گیا؛ client browser فلو غیر مصدقہ | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD کو ترجیح / DCR فرسودہ | موجود؛ طریقۂ کار کی درجہ بندی آزمائی گئی | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused deputy | موجود؛ مکمل proxy نفاذ غیر مصدقہ | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | authorization-server کی ذمہ داری کے طور پر دستاویزی؛ نفاذ کا دائرہ غیر مصدقہ | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| سیشن اور handle ہائی جیکنگ | handles کے لیے موجود؛ تمام برقرار رکھے گئے پرانے سیشن غیر مصدقہ | `02-Security/mcp-security-best-practices.md:56` |
| Prompt injection، poisoning اور rug pulls | حدود/میٹاڈیٹا میں تبدیلی کے کنٹرول موجود؛ مؤثریت غیر مصدقہ | `02-Security/mcp-security-best-practices.md:76` |
| کم سے کم مراعات اور ان پٹ کی توثیق | موجود؛ اس بات کا ثبوت نہیں کہ ہر شامل مثال ان پر عمل کرتی ہے | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS rebinding | تمام HTTP مثالوں میں غیر مصدقہ | `03-GettingStarted/11-simple-auth/README.md:235` |
| رازوں کی ہینڈلنگ اور token/PII logging | اسکینر کی جزوی کوریج؛ تاریخ اور لاگنگ کے تمام راستے غیر مصدقہ | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID اور ڈیٹابیس RLS | منتخب متن کا معائنہ کیا گیا؛ tenant کی علیحدگی اور براہِ راست شناختی فلو غیر مصدقہ | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

درست کیے گئے تدریسی متن میں مشروط طور پر غائب ہونے والے`iss` رد کیے جانے،
integrity-protected MRTR state، اور ہر handle آپریشن پر authorization کی وضاحت ہے۔
ڈیٹابیس، ایڈوانسڈ OAuth، Entra ID اور دیگر بڑی شامل مثالوں
کو اب بھی رن ٹائم اور سطر بہ سطر معنوی جائزے کی ضرورت ہے۔ یہ دعویٰ نہیں کیا جاتا کہ
تمام authorization، shell، SQL، فائل پاتھ، Origin، token logging، یا PII کی ہینڈلنگ
محفوظ ہے۔

### کوڈ کے جائزے کی کوریج

اس ماحول میں دستیاب سیکیورٹی جائزہ معاون صرف تبدیل شدہ
فائلیں قبول کرتا تھا اور ابتدائی diff خالی ہونے پر بنیادی جائزے سے انکار کرتا تھا۔ لہٰذا
اس کا خالی diff جواب **نہیں ہے** بنیادی کمزوریوں کا جائزہ۔
یہاں کسی نئی بنیادی ماخذی کمزوری کی آزادانہ تصدیق کا دعویٰ نہیں کیا جاتا۔

| # | شدت | فائل | لائنیں | کمزوری | اعتماد |
|---|----------|------|-------|---------------|------------|

خالی جدول درج کرتا ہے **نامکمل بنیادی جائزہ**, نہ کہ ذخیرے میں خطرہ نہ ہونے کو۔
معلوم انحصاری انتباہات محدود رسائی والے Alert Register میں مکمل طور پر درج ہیں۔
ممکنہ طور پر حساس ماخذی نتائج MSRC کے ذریعے رپورٹ کیے جائیں، عوامی مسائل کے ذریعے نہیں۔

### انحصارات اور رازوں کے اسکینرز

| اسکینر | نتیجہ | کوریج کی حدود |
|---|---|---|
| `npm audit --package-lock-only --json` | تمام 17 npm manifests پر کوشش کی گئی؛ تشکیل شدہ آڈٹ سروس پر HTTP 429 کی وجہ سے بڑے پیمانے پر رکاوٹ آئی | بعد میں auth پروجیکٹ کا کامیاب آڈٹ اب بھی ایک غیر حل شدہ معلوم مشاورتی انتباہ دکھاتا ہے۔ براہِ راست registry رسائی TLS میں ناکام ہوئی۔ ناکامی کا مطلب صفر کمزوریاں نہیں؛ نئی مشاورتی اطلاع کی کوریج غیر مصدقہ ہے۔ |
| `pip-audit` | پانچوں Python manifest/حل کے اہداف میں کوئی معلوم کمزوریاں نہیں، جن کا جائزہ لیا گیا | کیلکولیٹر ماحول، ایڈوانسڈ requirements، محدود case-study requirements، اور دونوں عین منجمد لیب ماحول۔ ٹولنگ کے ابتدائی طور پر پرانے pip کو الگ تھلگ ماحول میں اپ گریڈ کرکے دوبارہ آڈٹ کیا گیا۔ حسبِ نشاندہی یہ نئی resolution یا عین ماحول کی جانچیں ہیں، تمام تاریخی لاکس کا اسکین نہیں۔ |
| NuGet native اسکین | **غیر مصدقہ** | `dotnet list package --vulnerable --include-transitive` غائب SDK درکار ہے۔ |
| OWASP dependency-check | **غیر مصدقہ** | Java/Maven ٹولنگ موجود نہیں۔ |
| `cargo audit` | **غیر مصدقہ** | Rust/Cargo ٹولنگ موجود نہیں۔ Rust کے چار انتباہات بدستور دستاویزی ہیں۔ |
| `govulncheck` | لاگو نہیں | Go manifests نہیں ملے۔ |
| Gitleaks 8.30.1 | ورکنگ ٹری کے تین مخفی امیدوار | نجی جانچ میں ایک غیر خفیہ shell substitution اور دستاویزات کے دو میعاد ختم شدہ JWTs کی شناخت ہوئی۔ ان ٹوکنز کی دستخطی توثیق اور موجودہ قبولیت غیر مصدقہ ہے؛ کسی کی بھی فعال سند کے طور پر تصدیق نہیں ہوئی۔ تیار کردہ تراجم، انحصارات اور builds کو خارج رکھا گیا۔ Git history اسکین نہیں کی گئی۔ |

مکمل کردہ اضافی اسکینز میں فعال رجسٹر سے آگے کوئی نئی ایپلیکیشن مشاورتی اطلاع تصدیق شدہ نہیں ہوئی
۔ نامکمل native اسکینز کی وجہ سے یہ اس بات کا ثبوت نہیں کہ GitHub نے ہر مسئلہ ڈھونڈ لیا۔ اگر کوئی امیدوار حقیقی سند ہو تو
اسے افشا شدہ سمجھیں: مالک کو اسے فوراً تبدیل کرنا چاہیے اور
history دوبارہ لکھنے کے بارے میں فیصلہ کرنا چاہیے۔ token کی قدریں issues، PRs یا اس رپورٹ میں نقل نہ کریں۔
token کی قدریں issues، PRs یا اس رپورٹ میں نقل نہ کریں۔

### ذخیرے کی سیکیورٹی ترتیبات

صرف ترتیبات کا معائنہ کیا گیا؛ کسی میں تبدیلی نہیں کی گئی۔

| ترتیب | مشاہدہ | تجویز کردہ اقدام |
|---|---|---|
| Dependabot alerts | 185 فعال انتباہات تک صرف پڑھنے کی رسائی کام کر رہی تھی؛ ترتیبات کے endpoint نے HTTP 404 دیا | کسی منتظم کو ترتیبات کی تصدیق کرنی چاہیے اور merge کے بعد دوبارہ حساب کی اجازت دینی چاہیے۔ |
| سیکیورٹی اپ ڈیٹس | **غیر مصدقہ: HTTP 404** | منتظم کی تصدیق درکار؛ Dependabot کے کھلے PRs نہ ہونا اس بات کا ثبوت نہیں کہ اپ ڈیٹس غیر فعال ہیں۔ |
| ورژن اپ ڈیٹس | کوئی ٹریک شدہ `.github/dependabot.yml` یا `.yaml` نہیں ملا | مینٹینر کے جائزے کے بعد ہر manifest ڈائریکٹری اور ecosystem کی کوریج شامل کریں۔ |
| CodeQL ڈیفالٹ سیٹ اپ/زبانیں | **غیر مصدقہ: HTTP 403**, منتظم کی اجازت درکار؛ کوئی CodeQL workflow ٹریک شدہ نہیں ملا | موجود زبانوں کے لیے اصل ترتیب اور کوریج کی تصدیق کریں۔ |
| رازوں کی اسکیننگ/push protection | **غیر مصدقہ**: alert endpoint نے 404 دیا، جوابی مواد میں ذخیرے کی سیکیورٹی ترتیبات موجود نہیں | منتظم کو غیر فعال خصوصیات اور ناکافی رسائی میں فرق کرنا چاہیے۔ |
| نجی خطرے کی رپورٹنگ | API نے واضح طور پر واپس کیا `enabled: false` | مینٹینرز سے پالیسی کی تصدیق کریں؛ MSRC رپورٹنگ کا دستاویزی راستہ ہے۔ منظوری کے بغیر متبادل رپورٹنگ راستہ فعال نہ کریں۔ |

## دستاویزات کے مسائل

لنک چیکر نے تجزیہ کیا **انگریزی Markdown کی 158 فائلوں کا**, اور اسے ملا **599 مقامی
لنک کے واقعات** اور **601 منفرد بیرونی اہداف** نئی رپورٹ سے پہلے۔
اسے 583 موجودہ مقامی راستے اور 16 غائب راستوں کے واقعات ملے۔ بیرونی
نتائج میں 530 قابلِ رسائی، 34 HTTP 404/GET کے ذریعے 410 امیدواروں کی تصدیق،
27 غیر مصدقہ HTTP جوابات، 9 نیٹ ورک ناکامیاں، اور ایک خارج کردہ مثال/مقامی URL شامل تھے۔
تصدیق درکار یا سیاق پر منحصر 404 کا مطلب یہ نہیں کہ وسیلہ ختم ہو گیا ہے۔

<!-- audit:links -->

| ماخذ | ہدف | نتیجہ |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | راستہ موجود نہیں (4 مقامات) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | راستہ موجود نہیں (2 مقامات) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | راستہ موجود نہیں (2 مقامات) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | راستہ موجود نہیں (4 مقامات) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | راستہ موجود نہیں (2 مقامات) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | راستہ موجود نہیں (2 مقامات) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET نے 404 دیا؛ متبادل غیر مصدقہ |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; replacement UNVERIFIED |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; replacement UNVERIFIED |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; replacement UNVERIFIED |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; replacement UNVERIFIED |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; replacement UNVERIFIED |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; replacement UNVERIFIED |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; replacement UNVERIFIED |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; replacement UNVERIFIED |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; replacement UNVERIFIED |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; replacement UNVERIFIED |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; replacement UNVERIFIED |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; replacement UNVERIFIED |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; replacement UNVERIFIED |

<!-- /audit:links -->

خام HTML لنکس، سرخیوں کے اینکرز، متحرک طور پر تیار کردہ URLs، اور
فینسڈ مثالوں کے اندر موجود URLs کی جامع جانچ نہیں کی گئی۔ محدود شواہد میں
تمام URL/ماخذی نقشے شامل ہیں۔ محض کسی
جانچ کو خاموش کرنے کے لیے کوئی متبادل URL قیاساً شامل نہیں کیا گیا۔

روٹ README اور مطالعاتی رہنما اب اس آڈٹ سے لنک کرتے ہیں اور پرانے
نمونوں کو موجودہ SDK کی دستیابی سے الگ واضح کرتے ہیں۔ چینج لاگ میں یہ اصلاحات درج ہیں۔
دونوں کیلکولیٹر READMEs اپنے حقیقی پرانے پروٹوکول، ٹیسٹنگ اور
stderr کی ضروریات بیان کرتے ہیں۔ دیگر اسنیپٹس اور پورے نصاب کی جدول کو
ہر تبدیل شدہ انحصار کے حوالے سے جامع طور پر ہم آہنگ نہیں کیا گیا۔

PR #1279 پہلے سرور، کلائنٹ، اور LLM کلائنٹ کے TypeScript README میں کم از کم مطلوبہ ورژن
Node.js 20 تک بڑھاتا ہے، جو Node.js 18 کے ساتھ مطابقت کا وعدہ کرنے کے بجائے مقفل Hono اڈاپٹر سے میل کھاتا ہے۔
ان منصوبوں میں Node کے تمام مقفل انجن ورژن کی حدود
20.0.0 کو قبول کرتی ہیں؛ یہ میٹاڈیٹا کی جانچ ہے، Node.js 20 پر عمل درآمد نہیں۔

## ترجیحی تدارک

| ترجیح | اقدام | ذمہ دار ماڈیول/کردار | محنت |
|---|---|---|---|
| انتہائی اہم | دائرۂ کار تک محدود تین PRs کا جائزہ لے کر انہیں ضم کریں، پھر الرٹس دوبارہ دیکھیں؛ خودکار طور پر بند ہونے کا مفروضہ نہ رکھیں | ماڈیولز 02، 03، 10 کے نگران | M |
| انتہائی اہم | باقی ایڈوائزری گروپس حل کریں اور ہر متاثرہ راستے کی توثیق کریں؛ رکاوٹیں محدود رجسٹر میں درج ہیں | ماڈیولز 03، 04، 10 اور Rust نمونے کے نگران | L |
| زیادہ | خفیہ معلومات کے ممکنہ امیدواروں اور ناقابلِ رسائی سیکرٹ اسکیننگ الرٹس کی نجی طور پر جانچ کریں؛ صرف حقیقی اسناد کی شناخت ہونے پر انہیں تبدیل کریں | ریپوزٹری سکیورٹی کا ذمہ دار، اسناد کے مالکان | M |
| زیادہ | بنیادی سورس سکیورٹی جائزہ، مقامی ایکوسسٹم اسکین، HTTP جانچ، کلاؤڈ/ڈیٹابیس کی جانچ، اور صرف README پر مبنی صاف انسٹالیشن مکمل کریں | تمام نمونوں کے مالکان | L |
| زیادہ | پروٹوکول سطح کے ریگریشن ٹیسٹس کے ساتھ پرانے SDK نمونوں کو منتقل کریں؛ تصدیق ہونے تک پرانے ہونے کے واضح لیبل برقرار رکھیں | ماڈیولز 03، 04، 09، 10 | L |
| درمیانی | ناکام پلیس ہولڈر ٹیسٹس کی جگہ درست ٹیسٹس شامل کریں اور غائب اسموک ٹیسٹس شامل کریں؛ ہر نمونے کے عمل درآمد کے شواہد مکمل کریں | ماڈیول 03 اور باقی لیبز | L |
| درمیانی | کسی بھی جائز طور پر مسترد کرنے سے پہلے، تین پرانے الرٹس کو ڈیفالٹ برانچ کے انحصاری گراف سے ملائیں | ریپوزٹری سکیورٹی منتظم | S |
| درمیانی | سکیورٹی ترتیبات کی تصدیق کریں اور نگران کے جائزے کے تحت ورژن اپ ڈیٹس کی کوریج شامل کریں | ریپوزٹری کے منتظمین | M |
| کم | تصدیق شدہ مقامی لنکس درست کریں اور بیرونی 404 امیدواروں کے متبادل کی توثیق کریں | ماڈیولز 02 سے 12 اور روٹ نیویگیشن | M |
| کم | منظور شدہ انگریزی ماخذ کی تبدیلیاں ضم ہونے کے بعد تراجم دوبارہ تیار کریں | ترجمہ خودکاری کے ذمہ دار | S |

## انسانی فیصلے

- حل طلب الرٹ گروپس اور نامکمل نمونوں کے لیے جواب دہ مالکان مقرر کریں
  عمل درآمد؛ اس رپورٹ میں ذمہ دارانہ کرداروں کے لیے کسی مخصوص فرد کا نام نہیں دیا گیا۔
- فیصلہ کریں کہ پرانے اسباق برقرار رکھنے ہیں یا مکمل طور پر توثیق شدہ SDK منتقلی کے لیے وسائل فراہم کرنے ہیں۔
- ناقابلِ دستیابی پیچ شدہ اجزا تک رسائی بحال کریں، یا مطابقت کے جائزے کے بعد معاونت یافتہ
  متبادل منتخب کریں۔ سرٹیفکیٹ کی جانچ کو نظرانداز نہ کریں۔
- محدود اطلاقی
  شواہد کا معائنہ کرنے کے بعد ہی الرٹس مسترد کرنے کا فیصلہ کریں؛ یہاں ایسا کوئی فیصلہ نہیں کیا گیا۔
- اگر اسناد کا کوئی ممکنہ امیدوار حقیقی ہو تو اسے تبدیل کریں اور فیصلہ کریں کہ آیا تاریخِ ریکارڈ کو
  دوبارہ لکھنے کی ضرورت ہے۔ اسناد کی تبدیلی یا تاریخِ ریکارڈ کو تباہ کن طور پر تبدیل کرنے کی کوئی کوشش نہیں کی گئی۔
- کسی منتظم سے ناقابلِ رسائی اسکینر ترتیبات کی توثیق کروائیں اور فیصلہ کریں کہ آیا
  MSRC پالیسی کے تحت نجی رپورٹنگ کی غیرفعالی دانستہ ہے۔
- منظور شدہ کلاؤڈ/ڈیٹابیس ٹیسٹ ماحول اور اسناد فراہم کریں
  باقی براہِ راست توثیقوں کے لیے محفوظ ذرائع سے۔

## شواہد اور نتیجہ

آڈٹ سیشن میں وقت کے نشانات کے ساتھ پہلے اور/بعد کے الرٹ ایکسپورٹس، API کی خامیاں،
سرکاری ریلیز میٹاڈیٹا، انوینٹری اور پن JSON، npm کمانڈ لاگز،
`pip-audit` آؤٹ پٹس، stdio درخواست کی جانچ کے عین نتائج، لنک کے نتائج، اور ایک
ترمیم شدہ Gitleaks رپورٹ محفوظ ہیں۔ محدود ساتھی دستاویز ان اجزا کا حوالہ دیتی ہے
اور اسناد یا خام تصدیق شدہ سکیورٹی ریکارڈز کو کمیٹ کیے بغیر۔

**تازہ ترین MCP تفصیلات کے مطابق موجودہ: جزوی طور پر۔ تمام نمونے کام کرتے ہیں:
ثابت نہیں۔ محفوظ: ثابت نہیں.** بنیادی جائزہ تازہ ترین ہے اور
تدریسی اور کیلکولیٹر کی مخصوص خامیاں درست کر دی گئی ہیں، لیکن مشاہدہ کیے گئے آٹھ
سرور اب بھی پرانے پروٹوکول پر ہیں اور عمل درآمد کی سکیورٹی کی خاطر خواہ/کوریج
غیر مصدقہ ہے۔ آخری براہِ راست استفسار میں اب بھی **Dependabot کے 185 کھلے الرٹس ہیں:
21 انتہائی اہم، 45 زیادہ، 97 درمیانی، اور 22 کم**. تین PRs مقامی طور پر اصل 149
الرٹ مثالوں کو ان کی رپورٹ کردہ حدود سے باہر لے جاتی ہیں؛ تین دیگر براہِ راست الرٹس
آڈٹ شدہ main میں پہلے ہی صاف تھیں، جبکہ 33 مقامی طور پر متاثرہ یا غیر حل شدہ ہیں
سیکرٹ اسکیننگ کی تعداد نامعلوم ہے، صفر نہیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
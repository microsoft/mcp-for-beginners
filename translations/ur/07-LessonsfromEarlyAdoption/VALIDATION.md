# ماڈیول 07 کی توثیقی شہادت

**جانچ کی گئی:** 2026-12-03. **دائرۂ کار:** انگریزی ماخذ اور نیا مقامی Python
نمونے کے تحت `07-LessonsfromEarlyAdoption` صرف۔ یہ ریکارڈ تصدیق نہیں کرتا کہ
دیگر ماڈیولز، ترجمہ شدہ نقول، بیرونی سرورز یا پروڈکشن تعیناتیاں بھی شامل ہیں۔

## نتیجہ

متبادل Python سرور اور کلائنٹ سرکاری
`mcp==2.3.0` پیکیج **انضمامی نو ٹیسٹ کامیاب ہوئے** بحال کرنے کے بعد
ایک نئے ماحول میں پن شدہ براہِ راست انحصارات۔ یہ حقیقی
stdio ذیلی عمل اور خام جدید درخواستوں کی جانچ کرتے ہیں، فرضی SDK کی نہیں۔

کاروباری تینوں منظرنامے وضاحتی مثالیں ہیں۔ پہلے بیان کردہ صارفین کے
نتائج اور تعمیل کی یقین دہانیاں مضامین میں موجود شہادت سے ثابت نہیں تھیں، اس لیے
انہیں ہٹا دیا گیا ہے۔ حقیقی صارفین کے نتائج اب بھی **غیر مصدقہ**.

## نتائج اور متبادل کے شواہد

ذیل میں اصل ماخذ کے لنکس نظرثانی شدہ بنیادی نسخے پر مقفل ہیں،
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`کسی مسلسل بدلتی شاخ پر نہیں۔

| نتیجہ | اصل شہادت | حل اور شہادت |
| --- | --- | --- |
| 07-01: ماخذ کے بغیر اختیار کرنے والوں اور عددی نتائج کے دعوے | [معاونت کا نتیجہ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) لاگت میں 30% کمی اور یکسانیت میں 45% بہتری کا دعویٰ کرتا ہے؛ [مالیاتی نتیجہ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) تعیناتیوں میں 40% تیزی کا دعویٰ کرتا ہے۔ ان اعداد کے ساتھ کوئی مطالعہ، صارف سے نسبت، ڈیٹا سیٹ یا پیمائش کا طریقہ فراہم نہیں کیا گیا۔ | **غیر مصدقہ**, پیمائش شدہ نتائج نہیں۔ [README.md](README.md) اب فرضی منظرناموں کی نشاندہی کرتا ہے، ان کے شعبہ جاتی اسباق برقرار رکھتا ہے، اور وضاحت کرتا ہے کہ نتائج کی پیمائش کیسے کی جا سکتی ہے۔ کارکردگی کے متبادل اعداد و شمار کا کوئی دعویٰ نہیں کیا گیا۔ |
| 07-02: Python کا ٹکڑا قابلِ عمل سرکاری SDK مثال نہیں | [اصل درآمدات اور ہینڈلرز](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) استعمال کرتے ہیں `modelcontextprotocol.create_server`, `ServerConfig`، اور ایسے ایپلی کیشن ہینڈلرز جن کی تعریف نہیں کی گئی۔ صاف ستھرے سرکاری SDK ماحول میں، `find_spec("modelcontextprotocol")` واپس کیا `None`; `mcp.server.mcpserver.MCPServer` کامیابی سے درآمد ہوا۔ | اس کی جگہ یہ شامل کیا گیا [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) اور [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)، جو [سرکاری رجسٹریشن مثال](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)پر مبنی ہیں، نیز حقیقی stdio ٹیسٹ۔ |
| 07-03: صحت کی نگہداشت کا ٹکڑا اور تعمیل کی یقین دہانی قابلِ عمل بنیاد نہیں رکھتے | [اصل C# ٹکڑا](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) استعمال کرتا ہے `MCPHostClient`, `EncryptionLevel.Medical`، اور `HIPAACompliantAuthProvider` بغیر کسی پیکیج/پروجیکٹ کے نفاذ کے، پھر مکمل HIPAA تعمیل کا دعویٰ کرتا ہے۔ | اس کی جگہ صحت کی نگہداشت کے حوالہ جاتی فرضی ٹول کو چلا کر شامل کیا گیا۔ طبی افادیت اور تعمیل اب بھی **غیر مصدقہ**; کوئی طبی یا قانونی جائزہ نہیں کیا گیا۔ یہ دعویٰ نہیں کیا جاتا کہ ہٹائے گئے ٹکڑے کو کمپائل کیا گیا تھا۔ |
| 07-04: مالیاتی ٹکڑے میں قابلِ عمل نفاذ موجود نہیں | [اصل Java ٹکڑا](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) حوالہ دیتا ہے `org.mcp`, `SOCCompliantAccessControl`، اور ایسے ایپلی کیشن سے مخصوص فراہم کنندگان کو جن کے لیے نہ ماخذ موجود ہے نہ بلڈ مینی فیسٹ۔ | اس کی جگہ MCP پر محدود اعشاری حساب شامل کیا گیا۔ ٹیسٹ معلوم نتیجے، صفر/اور مکمل امکانات اور بحالی، زیادہ سے زیادہ ایکسپوژر، نصف سینٹ کی راؤنڈنگ، اور غلط اِن پٹ کی جانچ کرتے ہیں۔ پرانے ٹکڑے کی Java کمپائلیشن **غیر مصدقہ**; اس ماڈیول میں Java کا کوئی مکمل پروجیکٹ موجود نہیں تھا۔ |
| 07-05: دوبارہ تشکیل دی گئی Playwright اور Azure مثالیں ناشر کے قابلِ عمل نفاذ نہیں ہیں | [اصل براؤزر کوڈ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) استعمال کرتا ہے `createServer` سے `modelcontextprotocol`; [Azure سیکشن](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) منظم ہوسٹنگ اور ایک `mcp.microsoft.com/v1` کسٹم وسیلے کو بغیر کسی نفاذ کے پیش کرتا ہے۔ | اس کی جگہ ناشر کے ماخذ کے لنکس اور تجربے کی ٹھوس حدود شامل کی گئیں۔ [Playwright کا ماخذ](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) اس کے اصل پیکیج کی نشاندہی کرتا ہے۔ [Azure کا ماخذ](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) سروس ٹولز اور ریموٹ ہوسٹنگ میں فرق واضح کرتا ہے۔ کسی بھی بیرونی نفاذ کو چلایا نہیں گیا۔ |
| 07-06: سیٹ اپ ہدایات میں غیر مماثل پیکیجز اور پرانی ہوسٹ رہنمائی شامل ہے | [اصل وینڈر گائیڈ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code کی ترتیب کو بھیجتی ہے `settings.json`؛ سطریں 278، 319 اور 338 پرانے MarkItDown، Playwright اور Dev Box پیکیج نام شامل کرتی ہیں۔ | [نظرثانی شدہ گائیڈ](microsoft-mcp-servers.md) موجودہ ہوسٹ رہنمائی اور ناشر کے پن شدہ شواہد کے لنکس دیتی ہے۔ دستاویزی طور پر درست شناختیں Python `markitdown-mcp`، npm `@playwright/mcp`، اور ڈائریکٹری میں درج `@microsoft/devbox-mcp`ہیں۔ تنصیب اب بھی **غیر مصدقہ**; غیر پن شدہ ایک کلک کمانڈز کو خاموشی سے بدلنے کے بجائے ہٹا دیا گیا۔ |
| 07-07: پرانی Foundry کمانڈ موجودہ سروس کی رہنمائی نہیں | [اصل Foundry سیٹ اپ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) تجرباتی Git پر مبنی نفاذ انسٹال کرتا ہے۔ | ناشر کا [نوٹس](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) واضح طور پر اس معلومات کو فرسودہ قرار دیتا ہے اور قارئین کو ریموٹ پیش منظر کی طرف بھیجتا ہے۔ گائیڈ اب اس فرق کو برقرار رکھتی ہے۔ پیش منظر کی دستیابی اور پروٹوکول کی معاونت اب بھی **غیر مصدقہ**. |
| 07-08: بیرونی سرورز کی وضاحتیں مطابقت اور نتائج کو بڑھا چڑھا کر بیان کرتی ہیں | [اصل جائزہ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) پیمائش کے بغیر حقیقی دنیا کے اثرات کا دعویٰ کرتا ہے؛ [براؤزر کا قصہ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) دعویٰ کرتا ہے کہ تیار کردہ ٹیسٹ پہلی بار چلانے پر کامیاب ہوا، مگر اس کا کوئی قابلِ عمل نمونہ موجود نہیں۔ | اب ہر بیرونی انضمام کے لیے واضح **غیر مصدقہ** پروٹوکول/عمل درآمد کی حد مقرر ہے۔ ماخذ کی وضاحتیں دریافت کے نتائج، سیکیورٹی سرٹیفکیشن یا پیداواری صلاحیت کے پیمائش شدہ شواہد نہیں ہیں۔ دستیاب نہ ہونے والے SQL بلاگ کی نسبت اور غیر ثابت شدہ قصے ہٹا دیے گئے۔ |

یہ دستاویزات اور نمونوں کی دوبارہ تیاری سے متعلق نتائج ہیں۔ یہ ریکارڈ
نجی کمزوریوں کی معلومات شائع نہیں کرتا اور نہ ہی جامع
سیکیورٹی جائزے کا دعویٰ کرتا ہے۔

## ماخذ اور نسخے کی جانچ

یہ [تازہ ترین تفصیلاتی URL](https://modelcontextprotocol.io/specification/latest)
نظرثانی کے دوران ری ڈائریکٹ ہوا `2026-07-28.md` کی طرف۔
[نسخہ بند تبدیلیوں کا ریکارڈ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
اسٹیٹ لیس درخواستیں، دریافت، نتائج کا میٹا ڈیٹا، کیش فیلڈز اور
ٹیسٹوں میں استعمال ہونے والی ایرر کوڈ کی تبدیلیاں متعین کرتا ہے۔

سرکاری Python SDK ٹیگ `v2.3.0` GitHub کی Git حوالہ API کے ذریعے
اس کمٹ پر حل ہوا `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
انسٹال شدہ پیکیج نے یہ نسخہ بتایا `2.3.0`۔ رجسٹریشن، پرامپٹ،
دریافت اور اختیار کرنے کے ماخذ کے لنکس [نمونے کے README](samples/python/README.md).
میں موجود ہیں۔ شعبہ جاتی فکسچرز اور فارمولا اصل تدریسی کوڈ ہیں۔

بیرونی صلاحیتوں کی وضاحتیں ناشر کے ان ماخذوں سے جانچی گئیں:

| ناشر کا ذخیرہ | نظرثانی شدہ ترمیم | ماخذ |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ڈائریکٹری](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) اور [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [فرسودگی کا نوٹس](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box، SQL اور Microsoft 365 Agents Toolkit کی وضاحتیں
Microsoft ڈائریکٹری سے منسوب ہیں، نہ کہ ان کے نفاذ کے معائنے سے۔
یہ دعویٰ نہیں کیا جاتا کہ دس میں سے کوئی بیرونی انضمام چلایا گیا ہے۔

## مقامی جانچ دوبارہ چلائیں

PowerShell میں ذخیرے کی بنیادی ڈائریکٹری سے:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

ریکارڈ شدہ رن میں ورچوئل ماحول ذخیرے میں شامل کرنے کے بجائے
سیشن کے آرٹیفیکٹ اسٹوریج میں رکھا گیا تھا۔ کمانڈز نے اس ماحول کا
مطلق Python ایگزیکیوٹیبل استعمال کیا؛ اوپر دیا گیا نسبتی راستے والا نسخہ
تعاون کرنے والوں کے مساوی طریقۂ کار کی مثال ہے۔

| جانچ | مشاہدہ شدہ نتیجہ |
| --- | --- |
| رن ٹائم | Windows x64، CPython `3.13.17` |
| انحصارات کی تازہ بحالی | ایگزٹ 0؛ `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | ایگزٹ 0؛ `No broken requirements found.` |
| Python کمپائلیشن | ایگزٹ 0 |
| Pytest | ایگزٹ 0؛ `9 passed` |
| دستاویزی کلائنٹ | ایگزٹ 0؛ مشاہدہ شدہ فیلڈز ذیل میں |
| Markdown لنٹ | ایگزٹ 0؛ CLI `0.24.2`، انجن `0.42.2` |

کلائنٹ کے مشاہدہ شدہ فیلڈز (اقتباس، مکمل آؤٹ پٹ نہیں):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

یہ [انضمامی ٹیسٹ](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) ثابت کرتے ہیں:

- کیشنگ بند ہونے پر سرور سے حقیقی دریافت، پھر قسم کے مطابق
  صلاحیتوں کی جانچ، ٹولز، وسائل اور پرامپٹس۔
- دونوں معاونتی موضوعات اور انسانی جائزے کے نشانات، صحت کی نگہداشت کا مقررہ فکسچر،
  اور `"12.00"` متوقع نقصان کا نتیجہ۔
- پانچ مالیاتی حدی صورتیں، جن میں صفر/اور مکمل نقصان کی حدیں، زیادہ سے زیادہ
  ایکسپوژر، اور نصف سینٹ پر راؤنڈ ہاف اپ کا برتاؤ شامل ہیں۔
- نامعلوم کے لیے واضح غلطیاں/وسیلے کے غائب دلائل اور چودہ غلط
  مالیاتی اقدار، جن میں غیر محدود، منفی، حد سے باہر،
  حد سے زیادہ اعشاری دقت، غلط قسم، سائنسی علامت، اور آخر میں نئی سطر والے اِن پٹس شامل ہیں۔
- غائب وسیلے کے لیے JSON-RPC `-32602`.
- مکمل دستاویزی کلائنٹ ایک الگ عمل کے طور پر۔
- خام stdio دریافت اور فہرستیں **ابتدائیہ کاری کے**, بغیر
  مطلوبہ نتیجے `-32022`.

اور کیش فیلڈز، سرور کی شناخت کا میٹا ڈیٹا، اور غیر معاون نسخے
خام درخواستیں اعلیٰ سطح کے کلائنٹ کی سیریلائزیشن سے آزاد ہیں۔ یہ پروٹوکول کی مطابقت کی جامع جانچ نہیں ہے۔

## آزاد Inspector CLI جانچ

2026-12-03 کو سرکاری Inspector CLI نے یہ نسخہ بتایا `2.17.0` اور
نئے سرور کے ٹولز کو کامیابی سے فہرست میں دکھایا اور چلایا، **جدید** موڈ میں۔
صرف مطالعے کے لیے دستیاب ماخذ چیک آؤٹ کی تصدیق
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js نے یہ رپورٹ کیا `v26.14.0`۔ یہ اس **ماخذ سے بنائے گئے CLI**,
کا ثبوت ہے، شائع شدہ npm پیکیج، براؤزر UI یا Inspector ٹری کے آڈٹ کا نہیں۔

دونوں کمانڈز صفر کے ساتھ ختم ہوئیں۔ `tools/list` نے تین ٹولز واپس کیے:
`lookup_support_article`, `get_training_case`، اور `estimate_demo_expected_loss`.
چلانے پر `estimate_demo_expected_loss` نے یہ واپس کیا `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`، اور `formula_version="demo-el-v1"`.

ذیل کی کمانڈز اوپر والا Python ماحول استعمال کرتی ہیں۔ مقرر کریں `$node` کو
Node ایگزیکیوٹیبل، `$inspector` کو ماخذ بلڈ کے
`clients\cli\build\index.js`پر، اور `$artifacts` کو موجودہ نجی عارضی
ڈائریکٹری پر، جس میں `inspector-client.json` موجود ہو، `{}`کے ساتھ۔ ترتیب اور حالت
اسی عارضی ڈائریکٹری میں رہتی ہیں، کسی دوسرے صارف کی Inspector ترتیب میں نہیں۔

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` اعشاری اِن پٹس کو سٹرنگز کی صورت میں محفوظ رکھتا ہے، بجائے اس کے کہ
کلید/کی قدر کو زبردستی دوسری قسم میں بدلا جائے۔ ہر کمانڈ اپنا الگ stdio سرور عمل شروع کرتی ہے۔
ریکارڈ شدہ رن نے مکمل نتیجے کی JSON فائلیں اور متعلقہ
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`، اور
`module07-inspector-loss.stderr.log` سیشن کے آرٹیفیکٹ اسٹوریج میں محفوظ کیے۔ تجزیہ شدہ
نتائج میں عین تین ٹولز اور کامیاب، فرضی
متوقع نقصان کا نتیجہ `"12.00"`.

یہ صرف مقامی سرور کے لیے مختلف کلائنٹس کے ذریعے اضافی شہادت فراہم کرتا ہے۔ یہ
بیرونی انضمامات، HTTP، UI ورک فلو یا مکمل پروٹوکول مطابقت کی تصدیق نہیں کرتا۔

## حدود اور جاری توثیق

**غیر مصدقہ:** HTTP ٹرانسپورٹ اور ہیڈرز، ریموٹ OAuth/اجازت کاری، کلاؤڈ
تعیناتی، براؤزر ورک فلو، EHR/ڈیٹابیس انضمامات، فراہم کنندگان کی کالز،
طبی افادیت، خطرے کے ماڈل کی صحت، تعمیل، بیرونی سرورز کی
نظرثانی، غیر Windows عمل درآمد، اور CPython کے علاوہ رن ٹائم
`3.13.17`نسخے۔ مقامی فکسچر ٹیسٹوں نے ان میں سے کسی کو لازم نہیں کیا اور نہ ہی آزمایا۔

انحصارات براہِ راست نسخہ جاتی پن ہیں، مکمل بالواسطہ لاک فائل نہیں۔
آئندہ پیکیج کی دستیابی اور نئی صاف بحالیوں کے لیے نئے شواہد درکار ہوں گے۔
ان جانچوں میں کامیابی مستقبل میں تازہ ہونے یا محفوظ ہونے کو ثابت نہیں کرتی۔

توثیق کا معاہدہ ان چیزوں پر مشتمل ہے: `requirements-test.txt`، اوپر دی گئی pytest
کمانڈ، اور دستاویزی کلائنٹ کمانڈ۔ یہ
رابطہ کار روٹ-CI مالک کو فراہم کیا گیا؛ صرف اس ماڈیول کی اس تبدیلی سے روٹ ورک فلو میں ترمیم نہیں ہوتی
اور نہ ہی ان ورک فلو کے چلائے جانے کا دعویٰ کیا جاتا ہے۔

انگریزی میں وہ تبدیلیاں جن کے لیے معمول کے خودکار دوبارہ ترجمے کی ضرورت ہے:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`، اور
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
کے تحت کوئی فائل `translations/` یا `translated_images/` میں تبدیل نہیں کی گئی۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
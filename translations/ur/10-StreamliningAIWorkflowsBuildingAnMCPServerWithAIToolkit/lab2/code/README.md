# براؤزر ایجنٹ کا نمونہ

CPython استعمال کریں **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, اور اختیاری debugpy **1.8.22**.
یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
سرور، کسی ایسے بیرونی
MCP سرور کو شروع کرنے کے بجائے، Playwright کو براہِ راست لپیٹتا ہے جس کا ورژن متعین نہ ہو۔

یہ [Lab 2](../README.md)کا قابلِ اجرا ساتھی ہے۔ یہ ایک بنڈل شدہ صفحے کے لیے MCP
سرور اور ایک کلائنٹ شروع کرتا ہے جو اس کے واحد صرف مطالعے والے ٹول کو کال کرتا ہے۔
نیچے دیے گئے کمانڈز چلانے سے پہلے Python 3.13.17 انسٹال کریں۔

## انسٹال کریں اور چلائیں

PowerShell میں اس ڈائریکٹری سے:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

اسناد کے بغیر ڈیفالٹ stdio استعمال کرتا ہے۔ یہ واضح طور پر سرور دریافت کرتا ہے،
پروٹوکول پرنٹ کرتا ہے `2026-07-28`اور صفحے کا خلاصہ لوٹاتا ہے جس میں عنوان
`MCP browser lesson` اور تین سرخیاں ہوتی ہیں۔ Chromium نیویگیٹ کرتا ہے
`https://lesson.invalid/`لیکن Playwright اس درخواست کو یہاں سے پورا کرتا ہے
`lesson.html`؛ نیٹ ورک کی ہر دوسری درخواست روک دی جاتی ہے۔

uv کے لیے، `UV_PROJECT_ENVIRONMENT` مختصر مخصوص راستے پر سیٹ کریں
`$env:TEMP\mcp10-browser-uv` ہم آہنگی سے پہلے۔ یہ کمانڈز چلائیں:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

دیکھیں
[ماڈیول کے سیٹ اپ اور پلیٹ فارم سے متعلق نوٹس](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP استعمال کریں

ایک ٹرمینل میں، اس نمونے کی ڈائریکٹری میں واپس جائیں اور `$python` اس انٹرپریٹر پر سیٹ کریں
اس ماحول کے لیے جو آپ نے بنایا ہے۔ pip کے لیے:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv کے لیے، پروجیکٹ کے ماحول کو اسی راستے پر سیٹ کریں جو آپ نے `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

کے لیے استعمال کیا تھا۔ سرور شروع کریں:

```powershell
& $python .\browser_server.py http
```

دوسرے ٹرمینل میں، اس نمونے کی ڈائریکٹری میں واپس جائیں اور `$python` اس پر سیٹ کریں
انٹرپریٹر جو آپ نے بنائے ہوئے ماحول کے لیے ہے۔ pip کے لیے:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv کے لیے، پروجیکٹ کے ماحول کو اسی راستے پر سیٹ کریں جو آپ نے `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

کے لیے استعمال کیا تھا۔ پھر ان میں سے کسی بھی ماحول کے ساتھ کلائنٹ شروع کریں:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` سننے والے اور Host/Origin کی اجازت یافتہ فہرست دونوں کو ایک ساتھ تبدیل کرتا ہے۔
کلائنٹ کا URL بھی اپ ڈیٹ کریں۔ سرور صرف loopback پر بندھتا ہے؛ اس غیر توثیق شدہ
تدریسی سرور کو عوامی طور پر ظاہر نہ کریں۔ کام مکمل ہونے پر اسے Ctrl+C سے روک دیں۔

## اختیاری Microsoft Foundry inference

ٹولز کے قابل کسی موجودہ deployment کو استعمال کریں۔ endpoint لازماً HTTPS
resource کا بنیادی URL ہونا چاہیے، نہ کہ project URL یا ایسا URL جو پہلے ہی `/openai/v1/`.
پر ختم ہوتا ہو۔ اسناد اپنے ٹرمینل یا منظور شدہ secret manager میں رکھیں، کبھی بھی source
control میں نہیں۔ مثال کے طور پر:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

اس سے ادائیگی والا inference فعال ہوتا ہے۔ کلائنٹ
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
کو آپ کے deployment name، asynchronous calls، خودکار inference retries کے بغیر،
اور محدود tool loop کے ساتھ کال کرتا ہے۔ یہ MCP Sampling یا بند کیے گئے GitHub Models
endpoint کو استعمال نہیں کرتا۔ فراہم کنندہ کی خرابیوں کی اطلاع دیں؛ گم شدہ اسناد
یا غیر دستیاب deployments کی جگہ hardcoded model استعمال نہ کریں۔

## معائنہ، ڈیبگ اور ٹیسٹ کریں

استعمال کریں [مشترکہ Inspector کی ہدایات](../../inspector/README.md) کے ساتھ
`browser_server.py stdio` یا HTTP endpoint۔ کال کریں `inspect_lesson_page`
کو `{}`کے ساتھ۔ اگر Chromium موجود نہ ہو تو ٹول کی خرابی سامنے آتی ہے: براؤزر انسٹال کرنے کا
کمانڈ چلائیں، یہ فرض کرنے کے بجائے کہ سسٹم کا براؤزر مطابقت رکھتا ہے۔

Python breakpoints کے لیے، VS Code میں یہ virtual environment منتخب کریں اور
اسکرپٹ کو Python Debugger کے ذریعے شروع کریں، یا چلائیں:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

debugger کو port 5678 سے منسلک کریں اور کلائنٹ کو الگ سے connect کریں۔
Toolkit کا پہلے سے ترتیب دیا ہوا کوئی debug profile شامل نہیں ہے۔

تمام ٹیسٹوں کے لیے، [ماڈیول کی جڑ میں validation environment](../../README.md#install-and-test-the-complete-module),
بنائیں، پھر ماڈیول ڈائریکٹری سے چلائیں:

```powershell
& $python -m pytest -q tests
```

یہ حقیقی براؤزر اجرا، جدید stdio/HTTP discovery اور wire
metadata، ٹائپ شدہ provider tool messages، اور provider کی غلط کالوں کو جانچتا ہے۔ براہِ راست
Foundry inference اور بصری hosts کے لیے الگ interactive validation درکار ہے۔

## مسائل کا حل

- اگر براؤزر ٹول بتائے کہ Chromium موجود نہیں، تو چلائیں
  `& $python -m playwright install chromium` اسی ماحول میں۔
- اگر HTTP کنیکٹ نہ ہو، تو پہلے سرور شروع کریں، URL اور port چیک کریں،
  اور اس port کو استعمال کرنے والے کسی دوسرے سرور کو روک دیں۔
- اگر `server/discover` کا وقت ختم ہو جائے، تو منتخب Python version اور
  environment چیک کریں اور سرور کی خرابیوں کا جائزہ لیں۔ ٹائم آؤٹ کا مطلب ہے کہ discovery مکمل
  نہیں ہوئی؛ اسے کامیاب اجرا نہ سمجھیں اور خاموشی سے پرانا
  protocol استعمال نہ کریں۔ اگر stdio پھر بھی دستیاب نہ ہو، تو مقامی
  [Streamable HTTP کے مراحل](#use-streamable-http) اس کے بجائے آزمائیں۔
- اگر `--model` بتائے کہ environment variables موجود نہیں، تو اوپر بیان کردہ تینوں
  `AZURE_OPENAI_...` values سیٹ کریں۔ deployment تک رسائی اور
  provider کی خرابی کی تفصیلات دیکھیں، اسناد source files میں رکھنے کے بجائے۔

واپس جائیں [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
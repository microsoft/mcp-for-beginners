# یہ نمونہ چلانا

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ کلائنٹ ایک بڑے زبان کے ماڈل (LLM) فراہم کنندہ سے استعمال کرتا ہے: یہ فہرست بناتا ہے
MCP سرور کے ٹولز کی، انہیں ماڈل کے حوالے کرتا ہے، اور ماڈل کے منتخب کردہ ٹول کو چلاتا ہے۔

## آپ کیا سیکھیں گے

ماڈل کو MCP ٹول کی تعریفیں دیں اور اس کے منتخب کردہ ٹول کو چلائیں۔

## شرائطِ پیشگی

آپ کو درکار ہے [Node.js](https://nodejs.org/) 26.14.0 LTS اور ایک ماڈل deployment
Microsoft Foundry (Azure OpenAI)میں۔ Node.js کا معاونت یافتہ LTS ریلیز استعمال کریں۔
نیچے دیے گئے کمانڈز اس ڈائریکٹری سے چلائیں۔ فراہم کنندہ کی درخواستوں پر چارجز لگ سکتے ہیں۔

## -1- انحصاریاں نصب کریں

```bash
npm ci
```

## -2- Microsoft Foundry ترتیب دیں

آف لائن جانچ کے لیے، چلائیں `npm test`۔ یہ نمونہ بناتا ہے، ماڈل کے
اینڈپوائنٹ کو localhost پر نقلی بناتا ہے، اور منظوری اور غیر تعاملاتی انکار کی جانچ کرتا ہے۔ یہ
Microsoft Foundry کی فعال deployment کی تصدیق نہیں کرتا۔

Microsoft Foundry میں ایک فعال ماڈل، مثلاً `gpt-5.1` تعینات کریں، پھر یہ سیٹ کریں:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

PowerShell میں، یہی قدریں اس طرح سیٹ کریں:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

placeholder values کو اپنی قدروں سے بدلیں۔ `AZURE_OPENAI_DEPLOYMENT` ہے
deployment کا نام، جو ماڈل کے نام سے مختلف ہو سکتا ہے۔ کلیدیں commit نہ کریں۔
فراہم کنندہ کو prompt اور ٹول کی وضاحتیں موصول ہوتی ہیں۔ غیر حساس
مثالیں استعمال کریں اور اپنے فراہم کنندہ کی ڈیٹا ہینڈلنگ کی پالیسیوں کا جائزہ لیں۔

## -3- نمونہ بنائیں

```bash
npm run build
```

## -4- کلائنٹ چلائیں

```sh
npm run client
```

کلائنٹ سرور کو شروع کرتا ہے (`build/index.js`) معیاری اِن پٹ اور
آؤٹ پٹ (stdio) کے ذریعے اور کام مکمل ہونے پر باہر نکل جاتا ہے۔ آپ کو اس سے ملتا جلتا نتیجہ نظر آنا چاہیے:
اگر ماڈل کوئی ٹول منتخب کرے، تو اس کے نام اور دلائل کا جائزہ لیں اور درج کریں `y` تاکہ
اس کی منظوری دیں۔ انکار یا غیر تعاملاتی اِن پٹ کی صورت میں عمل محفوظ طور پر روک دیا جاتا ہے۔ ماڈل
کوئی ٹول منتخب کیے بغیر بھی جواب دے سکتا ہے۔

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

یہ نمونہ ٹول کا نتیجہ دکھاتا ہے؛ یہ حتمی جواب کے لیے اس نتیجے کو
ماڈل کو واپس نہیں بھیجتا۔ لاگز میں ٹول کے دلائل اور نتائج شامل ہوتے ہیں، اس لیے
غیر حساس اِن پٹ استعمال کریں اور لاگز شیئر کرنے سے پہلے ان کا جائزہ لیں۔

## مسائل کا ازالہ

اگر کلائنٹ اطلاع دے کہ `AZURE_OPENAI_ENDPOINT` اور
`AZURE_OPENAI_API_KEY` درکار ہیں، تو دونوں کو اس ٹرمینل میں سیٹ کریں جہاں آپ
کلائنٹ چلاتے ہیں۔ اگر deployment نہیں مل سکتی، تو endpoint اور
`AZURE_OPENAI_DEPLOYMENT` کو اپنی Foundry deployment کے مطابق چیک کریں۔

## اپنی سمجھ جانچیں

کیا آف لائن جانچ یہ ثابت کرتی ہے کہ آپ کی Foundry deployment کام کرتی ہے؟ نہیں۔ یہ
ماڈل کے endpoint کو نقلی بناتی ہے اور کلاؤڈ کی اجازتوں کی جانچ نہیں کرتی۔

## خلاصہ

ماڈل ایک ٹول منتخب کرتا ہے اور MCP کلائنٹ اسے چلاتا ہے۔

## آگے کیا ہے

اگلا مرحلہ جاری رکھیں [VS Code میں سرور استعمال کرتے ہوئے](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# موجودہ MCP سے Microsoft Foundry ایجنٹس کو جوڑیں

اس سبق کا ہدف ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python استعمال کریں **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, اور `openai` **3.44.0**, میں پن کیا گیا ہے
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**مرحلہ 5 · اعلیٰ درجے کا · متوقع 60–120 منٹ**, سیٹ اپ، ڈاؤن لوڈز،
اور کلاؤڈ کی فراہمی کے علاوہ۔ مکمل کریں [ماڈیول 09](../../09-CaseStudy/README.md)
اور [مرحلہ 3 کا Entra سبق](../mcp-security-entra/README.md). آف لائن
ٹیسٹوں کے لیے Foundry پروجیکٹ درکار نہیں؛ لائیو bridge کے لیے درکار ہے۔
کردار پر مبنی رسائی کا کنٹرول (RBAC) تفویض کردہ کرداروں کے ذریعے اجازتیں فراہم کرتا ہے۔

## سیکھنے کے مقاصد

- ایک حقیقی MCP سرور دریافت کریں اور اس کے ٹولز Foundry ایجنٹ کے لیے دستیاب بنائیں۔
- پروجیکٹ اینڈ پوائنٹ اور موجودہ ماڈل ڈیپلائمنٹ ترتیب دیں۔
- ایجنٹ کے فنکشن کالز کو باضابطہ، ورژن پن کیے گئے MCP کلائنٹ کے ذریعے روٹ کریں۔
- منظوری لازمی قرار دیں، ماخذ کا ڈیٹا محفوظ رکھیں، اور ٹول کی ناکامیوں کو سامنے لائیں۔
- ایپلیکیشن کے بنائے ہوئے مکالموں اور ایجنٹ ورژنز کو صاف کریں۔

## ہوسٹ سائیڈ bridge کیوں استعمال کریں

اس مثال میں **Foundry function tools اور باضابطہ MCP کلائنٹ**
کا استعمال ٹولز کو مربوط کرنے، منظوری کی درخواست کرنے اور جوابات سنبھالنے کے لیے کیا گیا ہے۔ یہ
یہ فرض نہیں کرتی کہ ہوسٹ کیا گیا native-MCP connector ہدفی ریویژن کو سپورٹ کرتا ہے۔

یہ [bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) ایک بناتا ہے `PromptAgentDefinition` کے ساتھ
`FunctionTool` MCP سرور سے دریافت کیے گئے schemas۔ مقامی ہوسٹ
منظور شدہ function calls کو استعمال کرتے ہوئے چلاتا ہے `Client(..., mode="2026-07-28")`، پھر
`function_call_output` آئٹمز Foundry Responses API کے ذریعے واپس بھیجتا ہے۔
allowlist میں صرف پڑھنے کے لیے دستیاب `route_query` ٹول شامل ہے۔

Microsoft Foundry پروڈکٹ کا نام ہے؛ Python پیکیج بدستور
`azure-ai-projects`. `agents.create_version` اور
`get_openai_client()`، نہ کہ threads/پرانے Persistent Agents API کے runs۔
Responses کی ہر درخواست میں ایک `AgentReference` شامل ہوتا ہے، جو بنائے گئے
ورژن کے ساتھ پن کیا گیا ہے۔ bridge صرف preview میں دستیاب agent endpoint استعمال نہیں کرتا اور نہ ہی خاموشی سے کسی دوسرے عمل کے بنائے ہوئے تازہ ترین ورژن پر منتقل ہوتا ہے۔
کسی دوسرے عمل کے بنائے ہوئے تازہ ترین ورژن پر منتقل ہوتا ہے۔

## Bridge، Toolkit اور Toolbox کا تقابل

اس سبق کا bridge ایک کورس کا طریقۂ کار ہے، Microsoft کی پروڈکٹ نہیں: آپ کا ہوسٹ
کوڈ، Foundry ایجنٹ کو MCP ٹولز function tools کے طور پر فراہم کرتا ہے اور ہر
کال کی منظوری دیتا ہے۔ [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
مختلف ہے: یہ Foundry پروجیکٹ میں ایک منظم MCP endpoint ہے۔ Toolbox کا کوئی ٹول
جس پر `require_approval=always` روک نہیں لگاتا `tools/call`، اس لیے ایجنٹ کا کوڈ
اب بھی پہلے صارف سے پوچھنا ضروری ہے، جیسا کہ یہ bridge کرتا ہے۔ Toolbox کی مطابقت
MCP 2026-07-28 کے ساتھ **آزمائی نہیں گئی**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) VS Code ایکسٹینشن ہے۔
ان تینوں کا موازنہ یہاں کریں
[Toolkit، Toolbox اور bridge کا تقابل](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Bridge چلائیں

ایجنٹ بنانا اور ماڈل چلانا چارجز کا باعث بن سکتا ہے؛ بجٹ والا مجاز
پروجیکٹ استعمال کریں۔

سے `05-AdvancedTopics`پن کی گئی ضروریات انسٹال کریں،
`az login`کے ساتھ سائن اِن کریں، اور **اپنے** Foundry پروجیکٹ میں دکھایا گیا endpoint استعمال کریں:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

اپنی شناخت کو مطلوبہ پروجیکٹ اور ماڈل کی اجازتیں دیں۔ ماڈل،
ٹول اور علاقائی دستیابی مختلف ہو سکتی ہے؛ مقررہ علاقوں کی فہرست یا سخت کوڈ کیے گئے ماڈل نام پر انحصار کرنے کے بجائے، انہیں اپنے پروجیکٹ میں چیک کریں۔
ٹول اور علاقائی دستیابی مختلف ہو سکتی ہے؛ مقررہ علاقوں کی فہرست یا سخت کوڈ کیے گئے ماڈل نام پر انحصار کرنے کے بجائے، انہیں اپنے پروجیکٹ میں چیک کریں۔

bridge چلاتا ہے [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) کو ایک
مقامی stdio subprocess کے طور پر۔ ہر درخواست کردہ ٹول کے لیے اس کے عین دلائل اور قسم کا جائزہ لیں،
منظوری دینے کے لیے `yes` ۔ کوئی بھی دوسرا اندراج عمل کو مسترد کر دیتا ہے۔ ایجنٹ
allowlist میں اضافہ نہیں کر سکتا۔ یہ لوپ زیادہ سے زیادہ چھ جوابات کے بعد رک جاتا ہے۔

ٹول کے نتائج میں ایک `source` فیلڈ برقرار رہتا ہے جو ماخذ کی شناخت بتاتا ہے۔ ماخذ کا لیبل
بیرونی حوالہ نہیں ہے؛ اس کے بجائے ویب سرچ استعمال کرتے وقت URLs اور تاریخیں محفوظ رکھیں اور دعووں کی آزادانہ تصدیق کریں۔ ٹول کا آؤٹ پٹ قابلِ اعتماد ہدایت نہیں ہے۔
بیرونی حوالہ نہیں ہے؛ اس کے بجائے ویب سرچ استعمال کرتے وقت URLs اور تاریخیں محفوظ رکھیں اور دعووں کی آزادانہ تصدیق کریں۔ ٹول کا آؤٹ پٹ قابلِ اعتماد ہدایت نہیں ہے۔

## نوٹ بکس

استعمال کریں [Python نوٹ بک](./mcp_support_python.ipynb) اسی bridge کو چلانے کے لیے۔
یہ [آف لائن نوٹ بک](./mcp_support_local.ipynb) دریافت، ٹولز،
وسائل، پرامپٹس، اور MRTR کی مشق کرتی ہے، Azure اسناد کے بغیر۔

مقامی نوٹ بک، Foundry چلانے سے پہلے کنکشن اور ٹول آرکیسٹریشن کی حدود سمجھاتی ہے۔
مقامی نوٹ بک، Foundry چلانے سے پہلے کنکشن اور ٹول آرکیسٹریشن کی حدود سمجھاتی ہے۔

## حدود کی جانچ

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

ٹیسٹ موجودہ Foundry SDK ماڈل اقسام کو بناتے ہیں، کلاؤڈ کلائنٹ کا فرضی روپ استعمال کرتے ہیں،
اور سبق کے سرور سے ایک حقیقی جدید MCP کلائنٹ کو جوڑتے ہیں۔ یہ منظوری
اور انکار، نتائج کی جمع آوری، نامعلوم ٹول کو مسترد کرنے، اور صفائی کا احاطہ کرتے ہیں۔
پروگرام صرف اسی مکالمے اور ایجنٹ ورژن کو حذف کرتا ہے جو اس نے بنایا ہو۔
غلطیاں نمایاں رہتی ہیں، بشمول صفائی کی ناکامیاں۔

آف لائن ٹیسٹ لائیو Foundry ایجنٹ بنانے، ماڈل چلانے،
بلنگ، یا Entra کی اجازتوں کو نہیں آزماتے؛ ان کے لیے ترتیب دیے گئے وسائل اور
اسناد درکار ہیں۔ ٹیسٹ native hosted MCP adapter کی مطابقت بھی
ثابت نہیں کرتے۔ bridge کو
ہوسٹ کیے گئے MCP ٹول سے تب تک تبدیل نہ کریں جب تک آپ اس کی دریافت، ورژن مذاکرات،
HTTP روٹنگ، [متعدد راؤنڈ ٹرپ درخواستوں،](../mcp-protocol-features/README.md#mrtr)
(MRTR), اور اجازت کے رویے کی تصدیق نہ کر لیں۔ MRTR کے ذریعے سرور اِن پٹ مانگ سکتا ہے
اس سے پہلے کہ کلائنٹ جواب کے ساتھ آپریشن دوبارہ آزمائے۔

## ڈیپلائمنٹ کی سکیورٹی

stdio کے لیے، فراہم کنندہ کی اسناد ماحول یا managed
identity سے حاصل کریں۔ Foundry ٹوکن کو MCP ٹوکن کے طور پر کبھی نہ بھیجیں۔ ریموٹ MCP وسیلے
کو اپنے الگ audience-bound credential، محفوظ protected-resource metadata، اور
اجازت کی جانچ درکار ہوتی ہے؛ دیکھیں [Entra ID](../mcp-security-entra/README.md).
غیر محدود custom Authorization headers یا خودکار منظوریوں کو
آسان راستے کے طور پر استعمال نہ کریں۔

## مشق

allowlist میں شامل فرضی ٹول کو آزمائے گئے ٹولز میں سے کسی ایک سے بدلیں
[سرچ ٹولز](../web-search-mcp/README.md)۔ اس کا schema اور ماخذ کے
URLs برقرار رکھیں، منظوری لازمی کریں، اور مسترد شدہ کالز اور rate-limit
کی ناکامیوں کے ٹیسٹ شامل کریں۔ کلاؤڈ کی مشق صرف مجاز پروجیکٹ اور بجٹ کے ساتھ کریں۔

## جانچ اور خلاصہ

کیا ماڈل کی ٹول درخواست خودبخود ٹول چلاتی ہے؟ نہیں۔ bridge اس کی allowlist چیک کرتا ہے
اور صارف سے عین دلائل کی منظوری مانگتا ہے۔ یہ Foundry کو الگ
نتیجہ واپس بھیجتا ہے اور اپنے بنائے ہوئے وسائل کو صاف کرتا ہے۔

## حوالہ جات

- [Foundry function calling](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry prompt agents](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## اگلا کیا ہے

**پچھلا:** [ریئل ٹائم ویب سرچ](../mcp-realtimesearch/README.md) ·
**اگلا:** [کانٹیکسٹ انجینئرنگ](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
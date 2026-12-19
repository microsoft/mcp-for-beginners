# قابلِ اجرا جدید MCP مثالیں

یہ نمونے ہدف بناتے ہیں [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python استعمال کریں **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, اور
`azure-ai-ml` **1.35.2**, میں مکمل پنز کے ساتھ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)۔ ٹیسٹ استعمال کرتے ہیں `pytest` **9.2.0**.
متعدد دوروں پر مشتمل درخواستیں (MRTR) سرور کو کلائنٹ کے
جواب کے ساتھ کسی عمل کو دوبارہ آزمانے سے پہلے ان پٹ کی درخواست کرنے دیتے ہیں۔

پیروی کریں [ماڈیول سیٹ اپ](../README.md#run-and-validate) بنانے اور فعال کرنے کے لیے
ایک ورچوئل ماحول۔ `05-AdvancedTopics`چلائیں:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| ماخذ | سبق | بیرونی سروس |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) اور [کلائنٹ](../../../../05-AdvancedTopics/samples/advanced_client.py) | کانٹیکسٹ ہینڈلز، روٹنگ، میڈیا، پیش رفت، وسائل، پرامپٹس، MRTR | کوئی نہیں؛ عوامی مصنوعی فکسچرز |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | بے حالت Streamable HTTP، Host/Origin چیکس | کوئی نہیں؛ صرف حسابی عمل، مقامی اور غیر مستند رسائی والا |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | محدود اسٹریم اڈاپٹر اور صفائی | کوئی نہیں؛ عمل کے اندر SDK قطاریں |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling کے لیے براہِ راست فراہم کنندہ کا متبادل | ترتیب دیا گیا Foundry ماڈل ڈیپلائمنٹ |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | جائزہ شدہ Azure ML جاب اور رجسٹرڈ ماڈل ٹول | ترتیب دیا گیا ورک اسپیس، جاب، اور ماڈل |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | مشترکہ MCP شواہد کی بنیاد پر دو مخالف ایجنٹس اور ایک منصف | داخل کیا گیا فراہم کنندہ کلائنٹ |
| [تلاش سرور](../../../../05-AdvancedTopics/web-search-mcp/server.py) | چار SerpAPI ٹولز | لائیو اجرا کے لیے SerpAPI کلید |
| [Foundry برج](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | جدید MCP کے ذریعے منظور شدہ ایجنٹ فنکشن کالز | ترتیب دیا گیا Foundry پروجیکٹ |

ٹیسٹ معاوضہ طلب/کلاؤڈ فراہم کنندگان کو ان کی حد پر فرضی بناتے ہیں، کبھی بھی پروڈکشن کے
متبادل کے طور پر نہیں۔ مقامی ٹیسٹ لائیو Azure/Foundry، SerpAPI، یا
تقسیم شدہ بروکرز کو نہیں آزماتے؛ ان کے لیے مختص وسائل اور اسناد درکار ہیں۔ کوئی بھی
مقامی ٹیسٹ پاس ہونا، کلاؤڈ کی اجازت یا گنجائش کا دعویٰ نہیں ہے۔

کانٹیکسٹ سرور کی شناخت کا تعلق سسٹم شروع کرنے والے OS صارف سے ہے، جو صرف مقامی
stdio کے لیے موزوں ہے۔ اسے مشترکہ HTTP سروس کے طور پر ظاہر نہ کریں۔ استعمال کریں
[OAuth مثال](../mcp-oauth2-demo/README.md) اور
[سیکیورٹی رہنمائی](../mcp-security/README.md) محفوظ ریموٹ وسائل کے لیے۔

بنیادی SDK APIs کے لیے، ملاحظہ کریں
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry فنکشن کالنگ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
اور [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

واپس جائیں [ماڈیول انڈیکس](../README.md) تاکہ سبق اور اس کی مشق منتخب کر سکیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
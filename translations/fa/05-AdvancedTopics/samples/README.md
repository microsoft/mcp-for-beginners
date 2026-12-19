# نمونه‌های پیشرفته MCP قابل اجرا

این نمونه‌ها برای [مشخصات MCP در 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
از Python استفاده کنید **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, و
`azure-ai-ml` **1.35.2**, با نسخه‌های دقیق در
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). آزمون‌ها از `pytest` **9.2.0**.
درخواست‌های رفت‌وبرگشت چندباره (MRTR) به سرور اجازه می‌دهند پیش از آنکه کلاینت
عملیاتی را با پاسخ دوباره امتحان کند، ورودی درخواست کند.

برای ایجاد و فعال‌سازی از [راهنمای راه‌اندازی ماژول](../README.md#run-and-validate) یک محیط مجازی استفاده کنید. از
، اجرا کنید: `05-AdvancedTopics`، اجرا کنید:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| منبع | درس | سرویس خارجی |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) و [کلاینت](../../../../05-AdvancedTopics/samples/advanced_client.py) | مدیریت context، مسیریابی، رسانه، پیشرفت، منابع، promptها، MRTR | هیچ‌کدام؛ داده‌های آزمایشی مصنوعی عمومی |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP جریانیِ بدون حالت، Host/بررسی‌های Origin | هیچ‌کدام؛ فقط محاسبات حسابی، محلی و بدون احراز هویت |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | آداپتور جریان محدودشده و پاک‌سازی | هیچ‌کدام؛ صف‌های SDK درون‌فرایندی |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | جایگزینی مستقیم ارائه‌دهنده برای Sampling | استقرار مدل Foundry پیکربندی‌شده |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | کار Azure ML بررسی‌شده و ابزار مدل ثبت‌شده | فضای کاری، کار و مدل پیکربندی‌شده |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | دو عامل مخالف به‌علاوه داور، بر پایه شواهد MCP مشترک | کلاینت ارائه‌دهنده تزریق‌شده |
| [سرور جست‌وجو](../../../../05-AdvancedTopics/web-search-mcp/server.py) | چهار ابزار SerpAPI | کلید SerpAPI برای اجرای زنده |
| [پل Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | فراخوانی‌های تأییدشدهٔ تابع عامل از طریق MCP مدرن | پروژه Foundry پیکربندی‌شده |

آزمون‌ها ارائه‌دهندگان ابری پولی را/در مرز آن‌ها شبیه‌سازی می‌کنند، نه به‌عنوان یک جایگزین تولیدی
پشتیبان. آزمون‌های محلی، Azure زنده/Foundry، SerpAPI یا
کارگزارهای توزیع‌شده را آزمایش نمی‌کنند؛ این موارد به منابع و اعتبارنامه‌های فراهم‌شده نیاز دارند. هیچ
آزمون محلیِ موفقی به‌منزلهٔ تأیید مجوز یا ظرفیت ابری نیست.

اتصال هویت در سرور context، کاربر سیستم‌عاملی است که آن را اجرا می‌کند و فقط برای
stdio محلی مناسب است. آن را به‌عنوان سرویس HTTP مشترک در معرض دسترسی قرار ندهید. از
[نمونهٔ OAuth](../mcp-oauth2-demo/README.md) و
[راهنمای امنیتی](../mcp-security/README.md) برای منابع راه‌دور محافظت‌شده استفاده کنید.

برای آشنایی با APIهای زیربنایی SDK، به این موارد مراجعه کنید:
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[فراخوانی تابع Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
و [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

به [نمایهٔ ماژول](../README.md) برگردید تا درس و تمرین مربوط به آن را انتخاب کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
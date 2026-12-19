# أمثلة MCP متقدمة قابلة للتشغيل

تستهدف هذه النماذج [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
استخدم Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, و
`azure-ai-ml` **1.35.2**, مع التثبيتات الكاملة في
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). `pytest` **9.2.0**.
تتيح الطلبات متعددة الجولات ذهابًا وإيابًا (MRTR) للخادم طلب مُدخلات قبل أن
يعيد العميل محاولة تنفيذ عملية باستخدام الاستجابة.

اتبع [إعداد الوحدة](../README.md#run-and-validate) لإنشاء بيئة افتراضية وتفعيلها
من `05-AdvancedTopics`، شغّل:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| المصدر | الدرس | الخدمة الخارجية |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) و [العميل](../../../../05-AdvancedTopics/samples/advanced_client.py) | معالجات السياق، التوجيه، الوسائط، التقدّم، الموارد، المطالبات، MRTR | لا شيء؛ بيانات اصطناعية عامة |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP قابل للبث دون حالة، وفحوصات Host/وOrigin | لا شيء؛ عمليات حسابية فقط، محلية ولا تتطلب مصادقة |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | محوّل تدفّق محدود وتنظيف | لا شيء؛ قوائم انتظار SDK داخل العملية |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | استبدال مباشر للمزوّد من أجل Sampling | نشر نموذج Foundry مُعدّ |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | أداة وظيفة Azure ML ونموذج مسجّل خضعا للمراجعة | مساحة عمل ووظيفة ونموذج مُعدّون |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | وكيلان متعارضان بالإضافة إلى حكم، يستندون إلى أدلة MCP مشتركة | عميل مزوّد محقون |
| [خادم بحث](../../../../05-AdvancedTopics/web-search-mcp/server.py) | أربع أدوات SerpAPI | مفتاح SerpAPI للتنفيذ المباشر |
| [جسر Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | استدعاءات وظائف الوكيل المعتمدة عبر MCP الحديث | مشروع Foundry مُعدّ |

تحاكي الاختبارات المزوّدين السحابيين المدفوعين/عند حدودهم، ولا تستخدمهم مطلقًا بوصفهم بديلًا للإنتاج
الاحتياطي. لا تختبر الاختبارات المحلية Azure مباشرةً/أو Foundry أو SerpAPI،
ولا الوسطاء الموزّعين؛ فهذه تتطلب موارد وبيانات اعتماد مُجهّزة. ولا يُعدّ اجتياز
أي اختبار محلي ادعاءً بوجود تفويض أو سعة سحابية.

يرتبط إثبات الهوية في خادم السياق بمستخدم نظام التشغيل الذي أطلقه، وهو مناسب
للاستخدام المحلي عبر stdio فقط. لا تعرضه كخدمة HTTP مشتركة. استخدم
[مثال OAuth](../mcp-oauth2-demo/README.md) و
[إرشادات الأمان](../mcp-security/README.md) للموارد البعيدة المحمية.

للاطّلاع على واجهات SDK الأساسية، راجع
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[استدعاء وظائف Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
و [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

عُد إلى [فهرس الوحدة](../README.md) لاختيار درس وتمرينه.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# الاختبار وتصحيح الأخطاء

يستهدف هذا الدرس [مواصفة MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** متوسط. **الوقت التقديري:** 45–90 دقيقة، دون احتساب الإعداد.
**المتطلب السابق:** [Inspector](../13-mcp-inspector/README.md) ومرحلة الأمان
الموضحة في [مسار التعلّم](../README.md#your-learning-path).

**المسار:**
[السابق: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[التالي: النشر](../09-deployment/README.md).

قبل البدء باختبار خادم MCP، من المهم فهم الأدوات المتاحة وأفضل الممارسات لتصحيح الأخطاء. يضمن الاختبار الفعّال أن يعمل خادمك كما هو متوقع، ويساعدك على تحديد المشكلات وحلها بسرعة. يوضح القسم التالي الأساليب الموصى بها للتحقق من صحة تنفيذ MCP لديك.

## نظرة عامة

يتناول هذا الدرس كيفية اختيار نهج الاختبار المناسب وأداة الاختبار الأكثر فاعلية.

إن [بوابة المصدر الأولي المثبّتة](../../.github/conformance/README.md) تختبر الآن
كلا الدورين: 37 سيناريو خادم مطلوبًا و32 سيناريو عميل مطلوبًا في Python SDK،
مع عناصر تحكم سلبية وأدلة محفوظة على مستوى بروتوكول الاتصال. ولا تزال
مهمة الخادم الناجحة التي تراعي خط الأساس تعرض حالات الفشل المعروفة؛ لذا فهي ليست اجتيازًا
نظيفًا لاختبار المطابقة. ولا يملك اختبار العميل خط أساس للفشل، كما أن استثناءه الموثّق
للمحاكاة القديمة لا يُعد دليلًا على بروتوكول يوليو.

## أهداف التعلّم

بنهاية هذا الدرس، ستتمكن من:

- وصف أساليب مختلفة للاختبار.
- استخدام أدوات مختلفة لاختبار التعليمات البرمجية بفاعلية.


## اختبار خوادم MCP

يوفر MCP أدوات لمساعدتك على اختبار خوادمك وتصحيح أخطائها:

- **MCP Inspector**: أداة لسطر الأوامر يمكن تشغيلها كأداة CLI وكأداة مرئية.
- **الاختبار اليدوي**: يمكنك استخدام أداة مثل curl لإرسال طلبات الويب، لكن أي أداة قادرة على تنفيذ HTTP ستفي بالغرض.
- **اختبار الوحدات**: يمكنك استخدام إطار الاختبار الذي تفضله لاختبار ميزات كل من الخادم والعميل.

### استخدام MCP Inspector

مبنيّ على Node.js. ويمكن لأمر `npx` تنزيل حزمة
عندما لا تكون متاحة محليًا بالفعل؛ وقد يخزّن npm الحزمة التي تم تنزيلها مؤقتًا.

يساعدك [MCP Inspector](https://github.com/modelcontextprotocol/inspector) على:

- **اكتشاف إمكانات الخادم**: الكشف تلقائيًا عن الموارد والأدوات والمطالبات المتاحة
- **اختبار تنفيذ الأدوات**: تجربة معاملات مختلفة ومشاهدة الاستجابات في الوقت الفعلي
- **عرض بيانات الخادم الوصفية**: فحص معلومات الخادم والمخططات والإعدادات

أنشئ [خادم TypeScript الأول](../01-first-server/solution/typescript/README.md)
وشغّل الأمر التالي من دليله:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

يبدأ الأمر Inspector والخادم المحلي المحدد. اتبع
الرابط المعروض إلى واجهة الويب، واختر حقبة البروتوكول الحديثة، ثم
اتصل لفحص أدوات الخادم وموارده ومطالبه.

تُظهر الصورة التالية Inspector 0.10.2 قبل الاتصال بخادم محلي؛
وقد تختلف الواجهة الحالية.

![نسخة أقدم من Inspector تعرض خادم Node stdio غير متصل.](../../../../translated_images/ar/connect.141db0b2bd05f096.webp)

يمكنك أيضًا تشغيل هذه الأداة في وضع CLI، وفي هذه الحالة تضيف `--cli` السمة. إليك مثالًا على تشغيل الأداة في وضع «CLI» لسرد جميع الأدوات على الخادم:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

إذا لم يعثر سجل npm لديك على Inspector 2.18.0، فاستخدم
[تعليمات البناء من المصدر](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
كبديل يقتصر على CLI.

### الاختبار اليدوي

إلى جانب تشغيل أداة Inspector لاختبار إمكانات الخادم، يمكنك اتباع نهج مشابه بتشغيل عميل قادر على استخدام HTTP، مثل curl.

طلبات HTTP الحديثة مستقلة. فلا توجد مصافحة للتهيئة ولا
معرّف جلسة بروتوكول. ابدأ تشغيل [خادم TypeScript الأساسي المُصادَق عليه](../11-simple-auth/code/basic/typescript/README.md)
على المنفذ `http://127.0.0.1:8000/mcp`، مع تعيين `MCP_TOKEN` سرّ مُنشأ محليًا
في كلا الطرفين. يستخدم مثال Bash التالي curl؛ أما في PowerShell،
فاستخدم `curl.exe` وصيغة متغيرات البيئة المقابلة.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

تتضمن نتائج الاتصال الناجحة `resultType: "complete"`. كما تتضمن عمليات الاكتشاف والقوائم
بيانات وصفية للتخزين المؤقت مثل `ttlMs` و `cacheScope`. قد تزيل أساليب التيسير في Inspector وSDK
هذه الحقول أو توحّد تنسيقها؛ لذا افحص الاستجابات الخام
عند التحقق من عقد الاتصال. وتُرجع المراجعات غير المدعومة الخطأ
`-32022`. تؤدي بيانات الاعتماد المفقودة إلى HTTP 401؛ أما قيم Host وOrigin المرفوضة
فتؤدي إلى 403. ولا يتيح المثال تدفق GET مستقلًا.

استخدم [مجموعة اختبارات البروتوكول الآلية لـ JS/وTS](../tests/javascript/README.md) لـ
التحقق من هذه العقود بشكل قابل للتكرار دون بيانات اعتماد سحابية.

### اختبار الوحدات

أنشئ اختبارات وحدات لأدواتك ومواردك للتأكد من أنها تعمل كما هو متوقع. إليك بعض التعليمات البرمجية للاختبار كمثال.
ثبّت [متطلبات الاختبار المشتركة لـ Python](../tests/python/README.md),
واحفظ هذا المثال باسم `test_example.py`ثم شغّله في البيئة نفسها:

```sh
python -m pytest -q test_example.py
```

يعرض التشغيل الناجح اختبارًا واحدًا.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

تنفذ التعليمات البرمجية السابقة ما يلي:

- تستخدم إطار pytest الذي يتيح لك إنشاء الاختبارات على هيئة دوال واستخدام عبارات assert.
- تنشئ خادم MCP يتضمن `add` أداة.
- تستخدم `assert` عبارة للتحقق من استيفاء شروط معينة.

لمزيد من الأمثلة، راجع [اختبارات أساليب القوائم في Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

باستخدام الملف أعلاه، يمكنك اختبار خادمك للتأكد من إنشاء الإمكانات كما ينبغي.

تتضمن جميع SDKs الرئيسية أقسامًا مشابهة للاختبار، لذا يمكنك تكييفها مع بيئة التشغيل التي اخترتها.

### ثلاث أدوات، وثلاثة أسئلة

النتيجة الخضراء من أداة واحدة لا تجيب عن سؤال أداة أخرى:

| الدليل | السؤال الذي يجيب عنه | ما الذي لا يثبته |
| --- | --- | --- |
| استدعاء ناجح في Inspector 2.18.0 | هل يستطيع هذا العميل الوصول إلى هذا الخادم والحصول على نتيجة مرة واحدة؟ | أي مراجعة بروتوكول جرى تشغيلها، أو كيفية تعامل الخادم مع المدخلات غير الصالحة |
| استعادة الحزم | هل تم تثبيت إصدار SDK المثبّت؟ | أن التعليمات البرمجية تستخدم الواجهة البرمجية الحديثة أو تتفاوض `2026-07-28` |
| اجتياز سيناريو اختبار مطابقة من المصدر الأولي | هل يستوفي الخادم أحد متطلبات المواصفة المحددة؟ | أن أدواتك صحيحة، أو أن السيناريوهات التي لم تشغّلها ستنجح |

يشغّل هذا المستودع بوابة اختبار مطابقة من المصدر الأولي بإصدار مثبّت ضمن CI. ويوضح
[دليل بوابة اختبار المطابقة](../../.github/conformance/README.md) الإصدار المحدد من
الحزمة والالتزام والسيناريوهات، ويتضمن خادمًا معطوبًا عمدًا يجب أن يؤدي إلى فشل
المهمة. استخدمه نموذجًا لإعداد CI لديك: ثبّت إصدار المجموعة، وسجّل السيناريوهات التي شُغّلت،
واحتفظ بتركيبة اختبار سلبية واحدة.

## تحقق من فهمك

لماذا تختبر وسيطة أداة غير صالحة؟ للتحقق من أن الإدخال غير الصالح ينتج
خطأً بدلًا من اعتباره نتيجة ناجحة.

## الملخص

استخدم Inspector للاستكشاف التفاعلي، وHTTP الخام لفحص تفاصيل الاتصال،
والاختبارات الآلية لإجراء فحوصات قابلة للتكرار.

## أمثلة 

- [آلة حاسبة Java](../samples/java/calculator/README.md)
- [آلة حاسبة .NET](../samples/csharp/README.md)
- [آلة حاسبة JavaScript](../samples/javascript/README.md)
- [آلة حاسبة TypeScript](../samples/typescript/README.md)
- [آلة حاسبة Python](../samples/python/README.md)

## موارد إضافية

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## ما الخطوة التالية

- التالي: [النشر](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
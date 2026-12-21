# بطاقة ترحيل Python

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استخدم هذه البطاقة لنقل خادم وعميل MCP مكتوبين بـPython من SDK 1.x
(وما قبله، بتاريخ 2025-11-25) إلى MCP Python SDK 2.3.0 (2026-07-28). وPython هو
مسار المختبر القابل للتشغيل. شُغّلت كل المقاطع البرمجية وسجلات التتبّع هنا باستخدام `mcp==2.3.0`
على Python 3.13. والدليل الرسمي هو
[الترحيل إلى v2](https://py.sdk.modelcontextprotocol.io/migration/).

## الخادم: `FastMCP` يصبح `MCPServer`

يقدّم دليل الترحيل
[أُعيدت تسمية FastMCP إلى MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
قسمًا يشرح إعادة التسمية. أما `mcp.server.fastmcp` فلم تعد الحزمة موجودة في
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

داخل الأداة، `ctx.fastmcp` أصبح الآن `ctx.mcp_server`. أما `@server.tool()`
فلا تتغير دوالك فيما عدا ذلك. وعند استخدام stdio، `server.run()` يردّ
`server/discover` ولكل طلب `_meta` بتاريخ 2026-07-28، ولا يزال يقبل
مصافحة `initialize` من عميل أقدم. لهذا يمكن لعملية واحدة إنتاج
سجلي التتبّع، قبل التغيير وبعده، أدناه.

## العميل: تتحول الطبقات الصريحة إلى `Client(target)`

في 1.x، كنت تنشئ الطبقات الثلاث بنفسك: وسيلة نقل وجلسة و
`initialize` مصافحة. ولا يزال هذا التقسيم يعمل على 2.3.0، كما أنه يظل متوافقًا مع
2025-11-25. وهكذا يلتقط المختبر سجل التتبّع قبل التغيير (`capture_before` في
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

في 2.3.0، يتولى `Client` الطبقات الثلاث كلها ويختار البروتوكول باستخدام `mode`
([يكون الوضع الافتراضي للعميل هو mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | ما الذي يُرسل أولًا عبر الشبكة | مع `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (الافتراضي) | `server/discover`. وعند تلقي رد قديم، يعود إلى `initialize`. | `2026-07-28` |
| `"2026-07-28"` | لا شيء. يعتمد العميل الإصدار من دون إجراء استكشاف. | `2026-07-28` |
| `"legacy"` | `initialize`، بايتًا ببايت كما في 1.x. | `2025-11-25` |

يعرض العمود الثالث القيمة المطبوعة `client.protocol_version` عند تشغيل
المقطع باستخدام كل وضع. يوجد الحقل `mode` وتوثيقه في
`mcp/client/client.py` L335-342، كما أن `Client.__aenter__` (L452-475) تتفرع بناءً عليه:
وتستدعيه `"legacy"` تستدعي `initialize`, `"auto"` تستدعي `negotiate_auto`، بينما يستدعي التثبيت
يستدعي التثبيت `adopt` من دون استكشاف (L467).

### إعدادان افتراضيان ينبغي معرفتهما قبل الاعتماد عليهما

- **`mode="auto"` يعود إلى الوضع الاحتياطي عند وقوع أي خطأ تقريبًا.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) يستدعي `initialize()` لكل خطأ في JSON-RPC
  باستثناء الخطأ -32022 عند عدم وجود إصدار مشترك (L71-81). وعبر HTTP، تحوّل وسيلة النقل
  استجابة 401 المجردة إلى خطأ في JSON-RPC، ولذلك تؤدي مطالبة الاتصال برمز مميز مفقود
  إلى الرجوع لإصدار أقدم. ويسجل الاختبار
  `test_sdk_auto_mode_downgrades_on_a_bare_401` ذلك. أما
  `negotiate()` في المختبر فأشد صرامة: فلا يؤدي خطأ الصلاحيات أو HTTP 401/أو 403 إلى اختيار
  أي حقبة.
- **الإعداد المثبّت `mode` لا يرسل أي استكشاف.** مع خادم قديم لا يتحقق من
  وجود `initialize`، يكون الطلب الأول هو طلبك الحقيقي، `tools/call`ويشغّله الخادم القديم. ثم ترفض SDK الرد، لأن النتيجة لا تتضمن
  أي
  مما يبيّن أن الاختبار `resultType`أن الاستدعاء نُفّذ قبل أن يلاحظ العميل ذلك. إذا كانت الآثار الجانبية مهمة، فأجرِ استكشافًا أولًا
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` باستخدام
  في هذا المختبر، أو استخدم
  مع آلية معالجة المصادقة الخاصة بك `negotiate()` للمصادقة `mode="auto"` والمعالجة.
  للمصادقة.

مهلة الاستكشاف في `mode="auto"` هي `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). وهي ليست `Client` وسيطة، لذا يستخدم المختبر
`negotiate()` بدلًا منها، وتجتاز الاختبارات بعد 0.5 ثانية. `probe_timeout` بعد 0.5 ثانية.

## سجل التتبّع الملتقط

إليك استدعاء `get_forecast` نفسه مع `modern_peer.py`نفسه، من
سجلات التتبّع المعتمدة. اختُصرت الأسطر باستخدام `…`.

**قبل** (`traces/before-2025-11-25.jsonl`): مصافحة، ثم طلبات مجردة.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**بعد** (`traces/after-2026-07-28.jsonl`): استكشاف واحد، ثم كل الطلبات
يتضمن كل منها `_meta`، ولكل نتيجة قيمة `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

لا تظهر أي من هذه الأمور عند إعادة تسمية الواردات. لكن سجل التتبّع يوضحها: لا `initialize`ولا
`notifications/initialized`، وإصدار مضمّن في كل طلب. `prove_revision()`
في `probe_client.py` يقرأ سجل تتبّع ويعيد `legacy 2025-11-25` لـ
الملف الأول و `modern 2026-07-28` للملف الثاني.
`test_committed_traces_prove_old_and_new` يتحقق من ذلك، و
`test_fresh_captures_match_the_committed_traces` يفشل إذا اختلف الالتقاط الجديد
عن الملفات المعتمدة.

## فحوصات SDK 2.3 `x-mcp-header` عند تسجيل أداة

تذكر صفحة الأدوات بتاريخ 2026-07-28 أن `x-mcp-header` «يجب تطبيقها فقط على
المعلمات ذات الأنواع البدائية (عدد صحيح، سلسلة نصية، قيمة منطقية). ولا يُسمح بالمعلمات من
النوع number»
([تعريفات الأدوات](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
ابتداءً من 2.3.0، تفرض SDK هذا الشرط عند تسجيل الأداة، لا عند
استدعاء عميل لها. وتذكر
[ملاحظات إصدار 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
ذلك `@mcp.tool()`, `add_tool`وترفع `Tool.from_function` استثناءً
`InvalidSignature` (في PR #3620). وفي SDK المثبّتة، يوجد رفع الاستثناء عند
`mcp/server/mcpserver/tools/base.py` L109، والقواعد في
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` وهذا يثبت ذلك: إذ يؤدي المعامل `float`
إلى رفع استثناء عند المُزيّن، بينما يُسجّل تعليق النوع نفسه على معامل `str`
دون مشكلة. إذا كان خادم 1.x يتضمن تعليق ترويسة على معامل من نوع `float`,
`str | None`قائمة أو تعداد، فسيفشل الآن وقت الاستيراد. وبالنسبة إلى ترويسة اختيارية، تقدم ملاحظات الإصدار
التوجيه التالي
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## عمليات إعادة تسمية أخرى ستصادفها

وفقًا لـ [دليل الترحيل](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` أصبح الآن `MCPError`
  ([إعادة تسمية McpError](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` أُزيل. استخدم `streamable_http_client`، أو مرّر سلسلة URL إلى
  المزال `Client`
  ([streamablehttp_client أُزيل](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` و `httpx-sse` استُبدلا بـ `httpx2`
  ([تبديل httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- إذا كان سير عمل stdio يعتمد على أخذ العينات أو الاستثارة أو
  الجذور التي يبدأها الخادم، فيوصي الدليل بتمرير `mode="legacy"`. ويرفض اتصال بتاريخ 2026-07-28
  هذه الميزات باستخدام `NoBackChannelError`.

## تشغيل سجل المحادثة المشترك

يحتوي درس [الدرس الأساسي عديم الحالة](../../17-stateless-core/README.md) على
[سجل محادثة عبر الشبكة](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) يجب على خادم كل
لغة إعادة تشغيله. بدءًا من
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

توقّع `Ran 1 test` و `OK`. وقد لوحظت هذه النتيجة في هذه البطاقة.

ثم شغّل مجموعة اختبارات هذا المختبر من
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (للاطلاع على ملف
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

توقّع `Ran 20 tests` و `OK`.

العودة إلى [نظرة عامة على الدرس](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
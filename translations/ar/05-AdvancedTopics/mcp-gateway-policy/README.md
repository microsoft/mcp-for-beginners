# سياسة البوابة: أذِن بالطلب الذي تمرّره البوابة فعليًا

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تضع كثير من عمليات نشر MCP بوابةً أمام الخادم. توجّه البوابة حركة المرور،
وتحدّ من معدّلها وتأذن بها، وغالبًا من دون تحليل JSON. منذ
2026-07-28، تنسخ عملاء HTTP طريقة JSON-RPC واسم الأداة أو المورد،
ومعاملات الأداة المحددة إلى ترويسات HTTP كي تتمكن البوابات من تنفيذ ذلك
بكلفة منخفضة. هذه الترويسات ادعاءات يرسلها العميل وليست حقائق. في هذا المختبر،
تنشئ بوابة تثبت تطابق الترويسات مع متن الطلب، وتتحقق من
الرمز المميز، ثم تمنح الإذن استنادًا إلى الرمز المميز والمتن الذي تمرّره، لا
إلى ترويسة بمفردها مطلقًا.

تخيّل مكتب الاستقبال في مبنى مكاتب. تقول بطاقة الزائر لديك: «الطابق 3،
اجتماع مع سام». يتحقق الحارس من مطابقة البطاقة للحجز في
سجل الزوار، ويتحقق من بطاقة هويتك، ثم يقرر استنادًا إلى الحجز وبطاقة
الهوية. إذا خالفت البطاقة الحجز، فستعود إلى مكتب الاستقبال،
والبطاقة وحدها لا تفتح أي باب مطلقًا.

## أهداف التعلم

- تحقّق من `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`و `Mcp-Param-*`
  مقارنتهما بمتن JSON-RPC، وارفض عدم التطابق برمز HTTP 400 و `-32020`.
- أضف تعليقات توضيحية إلى وسيط غير سري للأداة باستخدام `x-mcp-header`، وتعرّف على
  التعليقات التوضيحية التي تحظرها المواصفة.
- أبقِ المصادقة (التوقيع والجهة المُصدِرة والجمهور وانتهاء الصلاحية) منفصلة عن
  التفويض (النطاقات)، وأثبت أن الترويسات المسقطة لا تمنح إمكانية الوصول مطلقًا.
- أعِد `403 insufficient_scope` تحديًا، ثم نفّذ تصعيدًا محدودًا يطلب
  مجموعة النطاقات واتعامل مع مستخدم يرفض.
- مرّر سياق W3C `traceparent`, `tracestate`و `baggage` عبر قفزة MCP إلى
  موفّر لاحق، وأسقط البيانات الحساسة في الطريق.
- أعِد محاولة عملية كتابة فُقدت استجابتها باستخدام معرّف طلب جديد ومفتاح
  العملية نفسه، لكي تُنفّذ الكتابة مرة واحدة.

## المتطلبات الأساسية

أكمل [الترحيب بـ MCP المحمي بـ OAuth](../mcp-oauth2-demo/README.md),
[توجيه طلبات أدوات MCP](../mcp-routing/README.md)و
[الطلبات عديمة الحالة والمقابض الصريحة](../../03-GettingStarted/17-stateless-core/README.md).
تقدّم [عينة التفويض CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
فحوص الترويسة وRFC 9207 التي يعتمد عليها هذا المختبر.

| اللغة | بيئة التشغيل | إصدار SDK المثبّت | التعليمات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [حل Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` و `@modelcontextprotocol/client` 2.4.0 | [حل TypeScript](solution/typescript/README.md) |

لست بحاجة إلى اشتراك سحابي أو موفّر هوية حقيقي أو بيانات اعتماد إنتاجية.
يعمل كل شيء على `127.0.0.1` باستخدام جهة إصدار محلية مفتاح توقيعها
عام عن قصد، لذا لا تعِد استخدامه مطلقًا. سياسة Azure API Management
في نهاية هذا الدرس اختيارية وغير مختبرة.

## مسار تدفق الطلب

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

يتكون كل حل من الأجزاء الأربعة نفسها:

| الجزء | Python | TypeScript | وظيفته |
| --- | --- | --- | --- |
| البوابة | `gateway.py` | `src/gateway.ts` | تتحقق، وتصادق، وتفوّض، وتسجل مقطعًا، وتمرّر وحدات البايت التي تحققت منها تمامًا. |
| خادم MCP | `server.py` | `src/server.ts` | يتيح `get_forecast(region)` و `book_slot(operation_key, region, slot)`، ويعيد التحقق من النطاقات، ويتصل بالموفّر. |
| العميل المضيف | `client.py` | `src/client.ts` | يعكس الترويسات، ويرفع مستوى النطاقات، ويمرّر سياق التتبّع، ويعيد محاولة الاستجابات المفقودة بأمان. |
| جهة إصدار المختبر | `tokens.py` | `src/tokens.ts` | تصدر رموز HS256 المميزة وتتحقق منها، وتجري تبادل موافقة ورمزًا وهميًا. |

## تشغيل المختبر

من [`solution/python`](solution/python/README.md)، ثبّت SDK المحدد وشغّل
العميل المضيف. سيبدأ الموفّر وخادم MCP والبوابة
على منافذ استرجاع محلية مجانية.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

المخرجات المتوقعة:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| المخرجات | ما توضحه |
| --- | --- |
| `tools/list` | لم تُستبعد أي من الأداتين، لذا فإن `x-mcp-header` التعليقات التوضيحية صالحة. |
| `same_trace` | يشترك مقطع الخادم في معرّف التتبّع مع المضيف. |
| `provider hop` | أرسل المضيف `tenant=contoso,user.email=alice@example.com`. لم يصل إلى الموفّر إلا `tenant` العنصر المسموح به. |
| `step-up consent` | كان للرمز المميز `forecast:read`. طلب `book_slot` التحدي `slots:book`، وطلب العميل اتحاد كليهما. |
| `book_slot` | أسقطت البوابة الاستجابة الأولى بعد تثبيت الحجز. استخدمت إعادة المحاولة معرّف طلب جديدًا ومفتاح العملية نفسه، لذلك أعاد المخزن الحجز بدلًا من إنشاء حجز ثانٍ. |

يتضمن حل TypeScript اختبارات فقط. من
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## تحقّق من ترويسات التوجيه بمقارنتها بالمتن

يرسل عميل Streamable HTTP هذه الترويسات مع كل POST. تستطيع البوابة
قراءتها دون تحليل JSON، لذا يجب عليها أولًا إثبات صحتها.

| الترويسة | مصدر المتن | مطلوبة في |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | كل طلب |
| `Mcp-Method` | `method` | كل طلب |
| `Mcp-Name` | `params.name` | `tools/call` و `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

الطريقة التي لا تسمّي شيئًا، مثل `tools/list` أو `server/discover`، ليس لها
`Mcp-Name`، وتقبلها البوابة:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

ابدأ بطلب صالح وغيّر شيئًا واحدًا، فترفضه البوابة
قبل تمرير أي شيء. هذه هي حالات الرفض نفسها التي
[ترسلها عينة الأمان 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
إلى خادمها:

| التغيير على طلب صالح | النتيجة | اختبار Python |
| --- | --- | --- |
| أزِل `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| أرسِل `Mcp-Method: tools/list` مع `tools/call` متن | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| أرسِل `tools/call` من دون `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| أرسِل `resources/read` مع `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| أزِل `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| أرسِل `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` مع `data.supported` | `test_older_protocol_version_rejected_400_32022` |

الطلب الصالح `tools/list` أعلاه، من دون `Mcp-Name`، هو
`test_tools_list_without_mcp_name_passes`.

بالنسبة إلى `resources/read`, `Mcp-Name` يحمل URI، مثل
`Mcp-Name: forecast://regions`. أما القيمة التي لا يمكن نقلها كنص ASCII عادي فتستخدم
عنصرًا نائبًا `=?base64?...?=` ، وتفك البوابة ترميزه قبل المقارنة.

تجري البوابة فحوصها بترتيب ثابت، ويوقف كل إخفاق
الطلب قبل تمرير أي شيء:

1. ارفض طلب المتصفح `Origin` (403)، والمتن غير المنسق بصيغة JSON (415)، أو متنًا يتجاوز
   64 KB (413).
2. تحقّق من رمز الحامل المميز (401).
3. حلّل طلب JSON-RPC واحدًا (`-32700` أو `-32600`).
4. ارفض تكرار ترويسة توجيه، أو غياب `MCP-Protocol-Version`
   (`-32020`)، أو إصدارًا لا تدعمه البوابة (`-32022`).
5. تحقّق من `Mcp-Method` و `Mcp-Name` بمقارنتهما بالمتن (`-32020`).
6. ابحث عن الأداة أو الطريقة في سياسة البوابة. أي شيء غير مدرج يُرفض
   403 `access_denied`.
7. تحقّق من كل ترويسة `Mcp-Param-*` بمقارنتها بمعاملات الأداة (`-32020`).
8. تحقّق من النطاقات (403 `insufficient_scope`).
9. سجّل مقطعًا للبوابة ومرّر وحدات البايت التي تم التحقق منها.

يؤدي عدم تطابق ترويسة مع المتن إلى HTTP 400 وخطأ JSON-RPC،
مثلًا:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## اعكس وسيطًا غير سري باستخدام `Mcp-Param-Region`

قد يطلب الخادم من العملاء نسخ وسيط أداة إلى `Mcp-Param-{Name}`
ترويسة. منطقة التوقعات ليست سرية، لذا يضيف خادم Python تعليقًا توضيحيًا إليها:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` ثم يعيد مخطط الخاصية هذا، ويرسل العميل
`Mcp-Param-Region: north` مع كل استدعاء:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

تجعل المواصفة التعليق التوضيحي غير صالح إذا كانت قيمته فارغة أو لم تكن
رمزًا مميزًا وفق RFC 9110 أو كررت حالة أخرى للتعليق التوضيحي دون تمييز حالة الأحرف. ويكون غير صالح أيضًا على
معامل `number`, `object`أو `array` خاصية يمكن الوصول إليها عبر
عن طريق `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
أو `$ref`. يجب على العملاء إسقاط أي أداة ذات تعليق توضيحي غير صالح من
قائمة أدواتهم. ويذهب SDK الخاص بـ Python إلى أبعد من ذلك ويرفض تسجيل الأداة.

> [!IMPORTANT]
> يمكن للوكلاء وموازنات التحميل والسجلات الاطلاع على قيم الترويسات. لا تضف أبدًا تعليقًا توضيحيًا إلى
> كلمة مرور أو مفتاح API أو رمز مميز أو بيانات شخصية. تنص المواصفة على أن الخوادم
> **ينبغي ألا** تفعل ذلك.

وتمرّر البوابة أيضًا ترويسة `Mcp-Param-*` لا تتعرف عليها، كما تتطلب
المواصفة، لكن تلك الترويسة لا تغيّر أبدًا قرارًا متعلقًا بالسياسة.

## صادِق أولًا، ثم فوّض استنادًا إلى المتن

تجري البوابة فحصين منفصلين، ويغطي اختبار كل إخفاق
على حدة.

**المصادقة** تجيب عن سؤال «من المتصل؟». تتحقق البوابة من
التوقيع، `iss`, `aud`و `exp`. يفشل الرمز المميز الصادر عن جهة إصدار أخرى حتى
لو تضمّن جميع النطاقات، كما يفشل الرمز الصادر لمورد آخر
لأن الجمهور يجب أن يكون عنوان URL الخاص بهذه البوابة. وكلاهما يعيد 401 `invalid_token`.
يعيد الطلب الذي لا يحتوي على رمز مميز 401 من دون رمز خطأ، إضافةً إلى `scope` و
`resource_metadata` كي يعرف العميل من أين يبدأ:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**التفويض** يجيب عن سؤال «هل يُسمح لهذا المتصل بفعل ما يطلبه المتن؟». تقوم البوابة
بقراءة اسم الأداة من المتن (بعد التأكد من تطابق الترويسات معه) و
تبحث عن النطاق المطلوب. `slots:admin` يعني ضمنًا `slots:book`، لأن
على الخوادم مراعاة التسلسلات الهرمية للنطاقات. ويؤدي غياب النطاق إلى
تحدٍ واحد يسرد كل النطاقات التي تتطلبها العملية:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

لا تمنح الترويسات المسقطة صلاحية التفويض مطلقًا. فالطلب الذي تسمّي ترويساته
`get_forecast` بينما يستدعي المتن `book_slot` يفشل في فحص الترويسات قبل
تشغيل أي منطق للنطاقات. لا تُستمد هوية المتصل إلا من مطالبة `sub`
الرمز المميز. وتتجاهل البوابة `clientInfo` ولا تمرّر إلا قائمة مسموحًا بها من
الترويسات، لذا فإن ترويسة مثل `X-User: admin` لا تصل أبدًا إلى الخادم.

يعيد خادم MCP التحقق من الرمز المميز نفسه والنطاقات، لذا لا يمكن لطلب
يتجاوز البوابة أن يفعل أكثر مما يسمح به رمزه المميز. وعندما
يتصل الخادم بالموفّر، يستخدم بيانات اعتماده الخاصة، لا رمز المستخدم المميز مطلقًا.

## ارفع مستوى الصلاحيات عند غياب نطاق

عندما يتلقى المضيف `403 insufficient_scope`، فإنه:

1. يقرأ `scope` من التحدي.
2. يطلب اتحاد النطاقات التي طلبها سابقًا والنطاقات التي تضمنها التحدي.
   في Python، ينفّذ `union_scopes()` من `mcp.client.auth.utils` هذه المهمة.
3. ينفّذ الموافقة. تستدعي جهة إصدار المختبر دالة استدعاء للموافقة يمكن للاختبار ضبطها
   للموافقة أو الرفض أو منح بعض النطاقات فقط.
4. يتحقق من `iss` في استجابة التفويض ومقارنته بالجهة المُصدِرة المسجّلة
   قبل استبدال الرمز (RFC 9207).
5. يعيد المحاولة مرة واحدة للطلب الأصلي باستخدام الرمز الجديد ومعرّف طلب جديد.

يسمح العميل بالتصعيد مرة واحدة لكل خادم وعملية. وإذا
رفض المستخدم، يرفع العميل `StepUpDeclined`، ويحتفظ برمزه الحالي، ولا
يعرض المطالبة مجددًا لهذه العملية. وتظل الاستدعاءات التي سمح بها الرمز القديم
تعمل. وإذا لم تمنح الجهة المُصدِرة سوى بعض النطاقات، تفشل إعادة المحاولة
أيضًا، ويتوقف العميل بدلًا من الدخول في حلقة.

> [!NOTE]
> لا يتضمن مُصدِر المختبر إعادة توجيه للمتصفح أو PKCE أو الاكتشاف أو تسجيل
> العميل. فهو يعرض فقط منطق الموافقة واتحاد النطاقات و `iss`وإعادة المحاولة. استخدم
> عينة تفويض [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> أو موفّر هوية حقيقيًا لتنفيذ تدفق رمز التفويض الكامل.

## تمرير أثر عبر قفزة MCP

يضع المضيف سياق تتبع W3C في `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

كل قفزة تنشئ امتدادًا فرعيًا له معرّف التتبع نفسه ومعرّف امتداد جديد:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

امتدادا البوابة والخادم شقيقان لأن البوابة تمرّر
المتن دون تغيير، ولذلك يظل `_meta.traceparent` يشير إلى امتداد المضيف. ولجعل
البوابة هي الأصل للخادم، سيتعين عليها إعادة كتابة المتن الذي تحققّت من
صحته للتو.

في القفزة إلى الموفّر، يرسل الخادم التتبع في ترويسات HTTP القياسية. ولا
يمرّر `tracestate` إلا عندما يكون `traceparent` مُحلّلًا، كما يحتفظ فقط بمفاتيح الأمتعة
المسموح بها. ويحذف خصائص الأعضاء المفصولة بفواصل منقوطة
لأن قائمة السماح بالمفاتيح لا تسمح بتلك الخصائص. وهذا يحذف
`user.email` سواء كعضو منفصل أو كخاصية في `tenant`. أما
`traceparent` غير الصالح فلا يؤدي إلى فشل الاستدعاء. ينشئ الخادم تتبعًا جديدًا ويحذف
`tracestate`، وفقًا لما يقتضيه سياق تتبع W3C.

## إعادة محاولة طلب فُقدت استجابته دون تكرار الأثر الجانبي

في 2026-07-28، يؤدي تعطل تدفق الاستجابة إلى فقدان الطلب قيد التنفيذ. ولا توجد
إعادة `Last-Event-ID` تشغيل. يجب على العميل إرسال الطلب مجددًا بمعرّف
طلب جديد، لذا يجب أن يجعل تطبيقك إعادة المحاولة آمنة.

تمرّر بوابة الاختبار استدعاء `book_slot` ، وتسمح بتأكيد الحجز،
ثم تعيد تدفق أحداث فارغًا. لا يرى العميل استجابة، ويرفع
`ResponseLost`. ثم يرسل الوسيطات نفسها، بما في ذلك
`operation_key`نفسه، باستخدام معرّف JSON-RPC جديد. ويُفهرس مخزن الحجوزات بحسب المتصل
ومفتاح العملية، ولذلك يعيد الحجز الأول مع `replayed: true`
بدلًا من إجراء حجز آخر. يبيّن اختبار مطابق أن استخدام مفتاح جديد يؤدي إلى
حجزين، ويبيّن اختبار آخر أن إعادة استخدام مفتاح مع وسيطات مختلفة تؤدي إلى فشل.

> [!TIP]
> أنشئ مفتاح العملية مرة واحدة لكل نية مستخدم، قبل المحاولة
> الأولى، وأعِد استخدامه في كل إعادة محاولة لتلك النية.

## المتطلبات المعيارية وممارسات المختبر

| القاعدة | المستوى | المصدر | دليل المختبر |
| --- | --- | --- | --- |
| أرسل `Mcp-Method` في كل طلب و `Mcp-Name` في `tools/call`, `resources/read`، و `prompts/get` | مطلوب | [ترويسات الطلب القياسية](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | اختبارات التوجيه |
| ارفض ترويسة توجيه مفقودة أو غير متطابقة برمز 400 و `-32020` | يجب | [التحقق من الخادم](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | اختبارات التوجيه |
| يجب على الوسيط الذي يعتمد على الترويسات المنسوخة رفض إصدار غائب أو أقدم | ينبغي | [التحقق من الخادم](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | اختبارات الإصدار |
| يجوز للخوادم إضافة تعليقات توضيحية إلى الوسيطات؛ وينسخها العملاء ويحذفون الأدوات ذات التعليقات غير الصالحة | يجوز / يجب | [ترويسات مخصصة من وسيطات الأداة](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` الاختبارات |
| لا تضف تعليقات توضيحية إلى الوسيطات الحساسة | ينبغي ألا | [الأدوات: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` هي القيمة الوحيدة التي تحمل تعليقًا توضيحيًا |
| تحقق من قيم الترويسات بمقارنتها بالمتن؛ ومرّر الترويسات غير المعروفة `Mcp-Param-*` الترويسات | يجب | [سلوك الخادم للترويسات المخصصة](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` الاختبارات |
| تحقق من ترويسة `Origin` وارفض القيمة غير الصالحة برمز 403 | يجب | [الأمان ونقطة النهاية](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | اختبار Origin |
| تحقق من جمهور الرمز؛ وأعِد 401 للرمز غير الصالح أو المنتهي الصلاحية | يجب | [معالجة الرمز](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | اختبارات المصادقة |
| لا تمرّر رمز العميل إلى واجهة API لاحقة | يجب ألا | [اعتبارات الأمان](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | اختبار بيانات اعتماد الموفّر |
| أعِد 403 مع `insufficient_scope`, `scope`و `resource_metadata`مع إدراج جميع النطاقات المطلوبة في تحدٍ واحد | ينبغي | [أخطاء وقت التشغيل الخاصة بنقص النطاقات](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | اختبارات النطاقات |
| راعِ التسلسلات الهرمية للنطاقات | يجب | [تدفق تفويض التصعيد](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` اختبار |
| اطلب اتحاد النطاقات، وأعِد المحاولة بضع مرات كحد أقصى، وتتبّع المحاولات | ينبغي | [تدفق تفويض التصعيد](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | اختبارات التصعيد |
| تحقق من `iss` الموجود قبل استبدال الرمز | يجب | [التحقق من استجابة التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | اختبارات RFC 9207 |
| عند وجود `traceparent`, `tracestate`، و `baggage` اتبع تنسيقات W3C | يجب | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | اختبارات التتبع |
| أعِد إصدار طلب من تدفق معطوب باستخدام معرّف طلب جديد | يجب | [عنصر سجل التغييرات 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | اختبارات الاستجابة المفقودة |
| ارفض الأدوات غير المعروفة، واسمح بالترويسات المُمرّرة وفق قائمة سماح، ونقِّ الأمتعة، واستخدم مفتاح عملية | الممارسة | هذا المختبر | كل مجموعات الاختبار |

## مواءمة عمليات التحقق مع Azure API Management (اختياري)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) يعرض المخطط نفسه عمليات التحقق على هيئة سياسة Azure API
Management، باتباع
[إعداد حدود APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
يستخدم `validate-jwt` للمصادقة، ويحلل المتن باستخدام
`preserveContent: true`، ويقارن `Mcp-Method`, `Mcp-Name`، و
`Mcp-Param-Region` مع المتن، ويتحقق من النطاقات في الرمز الذي تم التحقق من صحته، ثم
يمرّر الطلب باستخدام `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` هذا تطبيق اختياري لم يُختبر. لم يتم نشره أو تشغيله. اختبر
> ه في مثيل غير إنتاجي من API Management قبل الاعتماد عليه. وتُعد
> اختبارات Python وTypeScript مرجعًا للسلوك.

## اختلافات SDK التي ستلاحظها

- **التعليقات التوضيحية غير الصالحة:** يرفع Python الخطأ `InvalidSignature` عند تسجيل
  الأداة. أما TypeScript 2.4.0 فيسجل تحذيرًا ويُسجل الأداة على أي حال، لذا يتحقق
  اختبار TypeScript من ماسح التعليقات التوضيحية الخاص بالبوابة.
- **عمليات التحقق من التوجيه:** تتحقق دالة `classify_inbound_request()` في Python من `Mcp-Name`.
  التحقق من الوجود والاسم داخليًا في TypeScript SDK، لذا
  `src/gateway.ts` ينفّذها بنفسه.
- **تحدي الرمز المفقود:** لا ترسل كلتا بوابتي المختبر رمز خطأ عندما يكون
  الرمز مفقودًا، كما توصي الفقرة 3.1 من RFC 6750. أما
  فإن `requireBearerAuth` TypeScript SDK نفسه `invalid_token`.
- **يضيف:** البنية
  يشغّل Python البوابة والخادم والموفّر بوصفها ثلاثة مستمعات على واجهة الاسترجاع. أما TypeScript فيشغّل البوابة فقط على واجهة الاسترجاع، ويستدعي
  الخادم والموفّر ضمن العملية.

## التحقق من السلوك

يحتوي Python على 44 اختبارًا في `test_gateway.py`، ويحتوي TypeScript على 27 اختبارًا في
`test/gateway.test.ts`. وهي اختبارات غير متصلة بالإنترنت وتستخدم منافذ استرجاع مؤقتة.

| المعيار | اختبار Python | اختبار TypeScript |
| --- | --- | --- |
| طلب صالح دون `Mcp-Name` ينجح | `test_tools_list_without_mcp_name_passes` | «tools/تنجح القائمة دون Mcp-Name» |
| `Mcp-Name` هو URI في `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | لم يُنقل |
| غياب أو عدم تطابق `Mcp-Method` يؤدي إلى 400 و `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | «غياب Mcp-Method مرفوض برمز 400 و-32020»، «يُرفض Mcp-Method المخالف للمتن» |
| غياب أو عدم تطابق `Mcp-Name` مرفوض ولا يُمرّر | `test_missing_mcp_name_on_tools_call_rejected` | «يُرفض Mcp-Name المخالف للمتن ولا يُمرّر»، «يُرفض استدعاء tools/دون Mcp-Name ولا يُمرّر» |
| يُتحقق من إصدار البروتوكول | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | «يؤدي غياب إصدار البروتوكول إلى -32020، ويؤدي الإصدار الأقدم إلى -32022» |
| الترويسات المكررة، و `Origin`، وطلبات GET مرفوضة | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | «تُرفض ترويسة توجيه مكررة» |
| يتم نسخ تعليق توضيحي `Mcp-Param-Region` صالح والتحقق منه | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | «يحمل المخطط المدرج x-mcp-header ويقوم عميل SDK بنسخه» |
| يُرفض التعليق التوضيحي غير الصالح | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | «تعليقات x-mcp-header التوضيحية الصالحة وغير الصالحة» |
| ترويسة/غير متطابقة مع المتن أو مفقودة `Mcp-Param` الترويسة مرفوضة | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | «تُرفض ترويسة Region المخالفة للمتن ولا تُمرّر»، «تُرفض ترويسة Region المفقودة» |
| ترويسة غير معروفة `Mcp-Param` تُمرّر ولا تمنح أي صلاحيات | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | لم يُنقل |
| المصادقة: الرمز المفقود، والجهة المُصدِرة، والجمهور، وانتهاء الصلاحية، والتوقيع | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | «يؤدي الرمز المفقود إلى 401 مع بيانات وصفية للمورد ودون رمز خطأ»، «يؤدي الرمز من جهة مُصدِرة خاطئة إلى 401 حتى مع كل النطاقات»، «يؤدي الرمز الخاص بمورد آخر إلى 401»، «يؤدي الرمز المنتهي الصلاحية إلى 401» |
| التفويض: النطاقات منفصلة عن الجهة المُصدِرة | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | «يؤدي غياب النطاق إلى 403 insufficient_scope مع النطاق المطلوب» |
| الترويسات المُسقطة و `clientInfo` لا تمنحان صلاحية | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | «الترويسات المُسقطة لا تمنح صلاحية: تشير الترويسات إلى أداة مسموح بها بينما يشير المتن إلى أخرى»، «تُستمد الهوية من الرمز، لا من clientInfo أو ترويسة» |
| يعيد الخادم التحقق من النطاقات | `test_server_rechecks_scope_when_gateway_bypassed` | «يعيد الخادم التحقق من النطاقات عند تجاوز البوابة» |
| التصعيد: التحدي والموافقة والاتحاد وإعادة محاولة واحدة | `test_step_up_challenge_consent_union_and_single_retry` | «التحدي والموافقة واتحاد النطاقات وإعادة محاولة واحدة» |
| رفض التصعيد يحافظ على الصلاحية الحالية ولا يؤدي إلى تكرار المحاولة | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | «يحافظ الرفض على الصلاحية الحالية ولا يؤدي إلى تكرار المحاولة» |
| إعادة محاولات التصعيد محدودة | `test_step_up_bounded_when_issuer_grants_subset` | «تكون إعادة المحاولات محدودة عندما لا تمنح الجهة المُصدِرة سوى مجموعة جزئية» |
| يجري التحقق من `iss` RFC 9207 قبل استبدال الرمز | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | «RFC 9207: تؤدي قيمة iss الخاطئة أو المفقودة إلى الإيقاف قبل تبادل الرمز» |
| معرّف التتبع نفسه وروابط الأصل الصحيحة لدى الموفّر | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | «معرّف التتبع نفسه، ومعرّفات امتداد جديدة، والاحتفاظ بـ tracestate، وحذف الأمتعة الحساسة» |
| `tracestate` تم الاحتفاظ به، وحُذفت الأمتعة الحساسة، ولم يُمرّر رمز المستخدم | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | «معرّف التتبع نفسه، ومعرّفات امتداد جديدة، والاحتفاظ بـ tracestate، وحذف الأمتعة الحساسة» |
| غير الصالح `traceparent` ينشئ تتبعًا جديدًا | `test_malformed_traceparent_starts_new_trace_not_rejected` | «تؤدي traceparent غير الصالحة إلى بدء تتبع جديد بدلًا من فشل الاستدعاء» |
| استجابة مفقودة: معرّف جديد، والمفتاح نفسه، وأثر جانبي واحد، دون `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | «معرّف طلب جديد، ومفتاح العملية نفسه، وحجز واحد» |
| تؤدي الاستجابة المفقودة عند نفاد محاولات إعادة المحاولة إلى `ResponseLost` | `test_fresh_key_retry_would_double_book` | «تظهر الاستجابة المفقودة على هيئة ResponseLost عند نفاد محاولات إعادة المحاولة» |
| يحجز المفتاح الجديد مرتين، ويؤدي استخدام مفتاح موجود مع وسيطات جديدة إلى الفشل | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | لم يُنقل |
| يتطابق ناتج العرض التوضيحي الموثّق | `test_documented_demo_output` | لا ينطبق |

## ما لا يغطيه هذا المختبر

- موفّر هوية حقيقي، وعمليات إعادة التوجيه في المتصفح، وPKCE، واكتشاف خادم
  التفويض، وتسجيل العميل، ورموز التحديث.
- حزمة تطوير برمجيات OpenTelemetry ومُصدِّر. يسجّل المختبر الامتدادات في الذاكرة كي تتمكن الاختبارات
  من التحقق منها.
- التخزين المؤقت للاستجابات عند البوابة. تحقّق من نتيجة كل طلب `cacheScope` قبل أن تقوم
  ذاكرة تخزين مؤقت وسيطة مشتركة بتخزينها.
- امتداد Tasks، وتحديد معدل الطلبات، وإدارة المفاتيح في بيئة الإنتاج.

## مصدر المعلومات

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`، و
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (يرفض قيمة غير صالحة `x-mcp-header` عند التسجيل) و
  `src/mcp/client/auth/utils.py` (`union_scopes` و
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) و
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- تتبع أنماط المختبر `02-Security/samples/cimd-dcr-auth` في هذا
  المستودع، دون تغييره.
- [نقل HTTP القابل للبث](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  و [سجل التغييرات بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)، و
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

عُد إلى دروس [المواضيع المتقدمة](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
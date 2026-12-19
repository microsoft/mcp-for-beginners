# عينة تفويض CIMD

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**مختبر متقدم اختياري. الوقت المقدّر:** من 60 إلى 120 دقيقة، دون احتساب الإعداد،
والتنزيلات وإعداد المزوّد وتجهيز الموارد السحابية. أكمل
[درس الأمان](../../README.md), [درس المصادقة البسيطة](../../../03-GettingStarted/11-simple-auth/README.md),
و [درس OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) أولًا.
يتطلب هذا المختبر مزوّد تفويض خارجيًا متوافقًا ونقطة نهاية
HTTPS عامة؛ أما الاختبارات المحلية فلا تتطلب ذلك.
تشرح [المصطلحات المتقدمة](../../README.md#terms-for-the-advanced-references)
مفاهيم JWT وPKCE ومفاهيم التفويض ذات الصلة.

تقارن هذه العينة المكتوبة بـ TypeScript طريقتين يمكن لعميل OAuth من خلالهما الحصول على هوية
قبل الوصول إلى خادم MCP محمي:

- **مستندات بيانات تعريف معرّف العميل (CIMD)** تستخدم عنوان HTTPS ثابتًا بوصفه
  `client_id`. وهذه هي الآلية المفضلة للعملاء وخوادم التفويض
  التي لا تربطها علاقة سابقة.
- **التسجيل الديناميكي للعميل (DCR)** يطلب من خادم التفويض إصدار
  معرّف عميل مبهم أثناء التشغيل. ويحتفظ MCP بـ `2026-07-28` DCR للتوافق
  مع الإصدارات السابقة فقط.

تستخدم العينة الإصدار الثابت v2 من SDK الخاص بـ MCP لـ TypeScript، ونموذج
طلبات MCP `2026-07-28` عديم الحالة. وقد صُممت لتعمل مع خادم تفويض خارجي لـ OAuth 2.1/وOpenID
Connect، مثل Auth0. خادم MCP هو خادم موارد: يتحقق من صحة رموز الوصول، لكنه لا يصادق المستخدمين ولا يصدر
الرموز.
الرموز.

**الإصدارات المستهدفة:** [خادم MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
وTypeScript/والعميل/الأساسي **2.4.0**, ومهايئ Node **2.1.2**, وExpress
ومهايئ Express **2.0.2**. يرفض الخادم حركة المرور القديمة؛ وتثبّت برامج الاختبار
المراجعة بدلًا من تفعيل الرجوع التلقائي إلى الإصدارات القديمة. اتبع
[متطلبات التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
و [أفضل ممارسات الأمان](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## أهداف التعلّم

بإكمال هذه العينة، ستتمكن من:

- شرح سبب تفضيل CIMD على DCR لعملاء MCP الجدد.
- نشر مستند CIMD صالح لعميل أصلي عام.
- إعداد خادم موارد MCP لاكتشاف OAuth والتحقق من JWT.
- اختبار CIMD وDCR مع خادم MCP وخادم التفويض نفسيهما.
- فرض نطاق OAuth داخل إحدى أدوات MCP.
- تحديد المسؤوليات التي تقع على عاتق العميل وخادم الموارد و
  خادم التفويض.

## البنية

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

يختار خادم التفويض آلية التسجيل ويتحقق منها.
لا يرى خادم MCP سوى المطالبة التي تم التحقق منها `client_id` . عنوان HTTPS
ذو مسار يتبع بنية معرّف CIMD؛ لكنه لا يثبت أن المزوّد
تحقق من صحة مستند البيانات الوصفية. ولا يكفي المعرّف المبهم لإثبات استخدام DCR، لأن العميل المسجّل مسبقًا يمكنه أيضًا استخدام معرّف مبهم؛ أما الخيار
الاختياري
`DCR_CLIENT_ID_PREFIX` فيقدم تلميحًا خاصًا بالمزوّد لأغراض العرض التوضيحي.

## أولوية التسجيل

ينبغي لعملاء MCP الذين يدعمون جميع الآليات استخدام الترتيب التالي:

1. استخدم معلومات العميل المسجّل مسبقًا إذا كانت متاحة بالفعل.
2. استخدم CIMD عندما يعلن خادم التفويض عن
   `client_id_metadata_document_supported: true`.
3. استخدم DCR كخيار احتياطي فقط عندما يعلن الخادم عن
   `registration_endpoint`.
4. اطلب من المستخدم معلومات العميل المسجّل مسبقًا إذا لم يتوفر أي مما سبق
   متاحًا.

## بنية المشروع

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## المتطلبات الأساسية

- Node.js **26.14.0 LTS** أو أحدث. تستخدم البرامج النصية `--env-file` و `--import`.
- خادم تفويض OAuth 2.1/وOpenID Connect يدعم ما يلي:
  - تدفق رمز التفويض مع PKCE باستخدام S256.
  - بيانات تعريف الموارد المحمية من OAuth ومؤشرات الموارد.
  - رموز وصول JWT ونقطة نهاية JWKS.
  - CIMD، بالإضافة إلى DCR إذا أردت مقارنة الخيار الاحتياطي القديم.
- MCP Inspector **2.18.0** أو عميل MCP حديث آخر `2026-07-28` على نحو صريح.
- عنوان URL عام عبر HTTPS لمستند CIMD. يناسب نفق التطوير
  هذا المختبر؛ أما في بيئة الإنتاج فاستخدم نطاقًا ثابتًا.

## التثبيت والاختبار

من جذر المستودع، انتقل إلى دليل العينة:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

في PowerShell، استخدم `cd 02-Security\samples\cimd-dcr-auth` بدلًا من ذلك. ثم شغّل:

```bash
npm ci
npm run build
npm test
```

تستخدم الاختبارات مفاتيح توقيع محلية مؤقتة، وجهة إصدار اختبارية على عنوان الاسترجاع المحلي،
وتطبيق HTTP نفسه ومدقق JWT المستخدمين بواسطة `npm start`. ولا تحتاج إلى حساب لدى خادم
تفويض. ينتهي التشغيل الناجح دون أي اختبارات فاشلة.
تغطي الاختبارات ما يلي:

- بنية مستند CIMD وقيود عناوين URL.
- التصنيف الدقيق لمعرّفات العملاء ذات عناوين URL والمعرّفات المبهمة.
- التعامل مع طلبات DCR واستجاباتها.
- رفض نقاط نهاية DCR غير الآمنة، باستثناء عناوين الاسترجاع المحلية.
- التحقق من توقيع JWT والجهة المُصدرة والجمهور وانتهاء الصلاحية ومعرّف العميل والنطاق.
- الاكتشاف واستخدام كلتا الأداتين عبر HTTP فعلي، دون ترويسات المصافحة أو الجلسة.
- `resultType`وتلميحات التخزين المؤقت الخاص وترويسات HTTP المطلوبة و `-32022` الأخطاء.
- المضيف/وفحوصات Origin وتحليل Bearer ورفض الرموز ورفع مستوى نطاق HTTP. `403` رفع مستوى النطاق.
- تبادل رمز التفويض باستخدام S256 مع `resource` وبيانات الاعتماد المرتبطة بالجهة المُصدرة
  باستخدام عميل SDK الرسمي. تحاكي بيئة الاختبار موافقة المستخدم؛
  وهذا ليس اختبار تسجيل دخول تفاعليًا عبر المتصفح أو إلى مزوّد حقيقي.
- فحوصات RFC 9207 قبل تبادل الرمز، بما في ذلك وجود `iss` من دون
  إعلان، وغياب `iss` عندما يُعلن عن الدعم.
- تسجيل جديد بعد اختيار خادم تفويض مختلف.

لا تجلب بيئة الاختبار عنوان URL عامًا لـ CIMD ولا تنفذ خادم تفويض
خاصًا بالإنتاج. يظل استضافة المستند عبر HTTPS عام، وإعدادات الموافقة لدى المزوّد،
والتحقق من CIMD وسياسة رموز التحديث وإعدادات لوحة التحكم بحاجة إلى
تحقق يدوي.

### التكامل مع Inspector

اضبط `INSPECTOR_CLI` على المسار المطلق لنقطة إدخال CLI الخاصة بـ Inspector المثبّت أو المبني من المصدر
الإصدار 2.18.0، ثم شغّل:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

يبدأ هذا خدمات معزولة على عنوان الاسترجاع المحلي، ويشغّل Inspector الفعلي مع
`--transport http --protocol-era modern --connect-timeout 15000`، ويسرد
الأدوات، ويستدعي كلتا الأداتين باستخدام JWT اختباري تم التحقق منه، ثم يوقف كل شيء.
ولا يستخدم حالة OAuth المحفوظة لديك.

## إعداد خادم التفويض

تختلف أسماء عناصر التحكم الدقيقة حسب المزوّد. أعد إعداد الإمكانات التالية:

1. أنشئ خادم API أو موارد يتطابق معرّفه تمامًا مع عنوان URL الخاص بـ MCP
   بما في ذلك `/mcp`، مثلًا `http://127.0.0.1:3001/mcp`.
2. استخدم رموز وصول RS256 وأدرج مطالبة `client_id` أو `azp` .
3. أضف `tool:greet` الإذن أو النطاق.
4. فعّل تدفق رمز التفويض مع PKCE باستخدام S256 للعملاء الأصليين العامين.
5. فعّل تسجيل مستندات بيانات تعريف معرّف العميل.
6. للمقارنة فقط، فعّل التسجيل الديناميكي للعميل.
7. تأكد من أن بيانات تعريف خادم التفويض تعلن عن:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` عند تفعيل DCR
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` عندما تتضمن الاستجابات
     RFC 9207 `iss`

### مثال Auth0

في Auth0، فعّل تسجيل مستند بيانات تعريف معرّف العميل، وتسجيل التطبيقات الديناميكي لـ OIDC،
وتوافق معلمة الموارد. أنشئ API
يكون معرّفه عنوان MCP URL الدقيق وأضف إليه `tool:greet` الإذن.
اسمح لمستخدم الاختبار وعملاء الجهات الخارجية بطلب هذا الإذن.

تتغير لوحات معلومات المزوّدين ومدى توفر الميزات بمرور الوقت. راجع
وثائق المزوّد قبل استخدام هذه الإعدادات خارج هذا المختبر.

## إعداد العينة

أنشئ `.env` انطلاقًا من المثال:

```powershell
Copy-Item .env.example .env
```

في الأصداف المتوافقة مع bash:

```bash
cp .env.example .env
```

اضبط القيم التالية:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

تفاصيل مهمة:

- `AUTHORIZATION_SERVER_ISSUER` يجب أن يتطابق تمامًا مع `issuer` في بيانات تعريف خادم التفويض المكتشفة
  بما في ذلك أي شرطة مائلة أخيرة.
- `MCP_SERVER_URL` يجب أن يتطابق مع جمهور رمز الوصول.
- `CLIENT_METADATA_URL` يجب أن يستخدم HTTPS، وأن يحتوي على مسار غير جذري، وأن يكون
  عنوان URL العام الذي يخدم مسار بيانات التعريف. تُرفض سلاسل الاستعلامات والأجزاء
  لضمان تطابق المسار و `client_id` على الدوام.
- `OAUTH_REDIRECT_URIS` قائمة سماح مفصولة بفواصل. القيمة الافتراضية هي عنوان استرجاع MCP
  Inspector المحلي.
- `DCR_CLIENT_ID_PREFIX` اختياري ويعتمد على المزوّد. اتركه فارغًا عندما
  لا يتوفر لدى مزوّدك بادئة DCR موثوقة.

## نشر مستند CIMD

ابدأ نفقًا يوجّه مصدر HTTPS العام إلى `127.0.0.1:3001`.
اضبط `CLIENT_METADATA_URL` على ذلك المصدر مع إضافة `/client-metadata.json`إليه، ثم شغّل:

```bash
npm run build
npm start
```

تحقق من مستندي الاكتشاف كليهما:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

تعيد نقطة نهاية الصحة `{"status":"ok"}`؛ وتعيد نقاط نهاية بيانات التعريف
بصيغة JSON. تحقق من `client_id` في بيانات تعريف العميل، ومن معرّف المورد
في بيانات تعريف المورد المحمي، بمقارنتهما بعناوين URL التي أعددتها.

يجب أن تكون قيمة `client_id` التي يعيدها عنوان URL العام لبيانات التعريف عبر HTTPS مطابقة حرفيًا
لعنوان URL ذلك. ويجب أن يتحقق خادم التفويض من المستند ومن
URI لإعادة التوجيه قبل إصدار الرمز.

> [!NOTE]
> تستضيف العينة مستند العميل وخادم موارد MCP في عملية واحدة
> لتبسيط المختبر. في بيئة الإنتاج، يتولى عميل MCP ملكية مستند CIMD الخاص به ويستضيفه
> بشكل مستقل عن خادم الموارد.

## مقارنة CIMD وDCR

ابدأ MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

استخدم Streamable HTTP واتصل بـ `http://127.0.0.1:3001/mcp`.
استخدم Inspector 2.18.0 في **وضع البروتوكول** الحديث؛ لا تحدد الرجوع التلقائي إلى الإصدارات
القديمة. إذا لم ينشر السجل الإصدار 2.18.0، فاستخدم
[مصدر الإصدار الرسمي](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
بدلًا من استخدام إصدار أقدم من Inspector.

### CIMD (الخيار المفضّل)

1. أدخل عنوان URL العام لـ `CLIENT_METADATA_URL` بوصفه معرّف عميل OAuth.
2. اطلب `tool:greet` بالإضافة إلى أي نطاقات هوية يتطلبها مزوّدك.
3. أكمل تسجيل الدخول والموافقة.
4. استدعِ `registration-info`. سيعرض `mechanism: "cimd"`.
5. استدعِ `greet` باستخدام `{"name":"Ada"}`. مع `tool:greet`، تكون نتيجة النص
   `Hello, Ada.` أما بدون هذا النطاق، فيتحدى الخادم الطلب بدلًا من ذلك.

### DCR (الخيار الاحتياطي للتوافق)

1. امسح حالة OAuth المحفوظة في Inspector.
2. اترك معرّف عميل OAuth فارغًا حتى يتمكن Inspector من استخدام
   `registration_endpoint`.
3. أكمل تسجيل الدخول والموافقة.
4. استدعِ `registration-info`.
5. إذا كان `DCR_CLIENT_ID_PREFIX` يطابق المعرّفات التي أنشأها المزوّد، فإن الأداة
   تعرض `mechanism: "dcr"`؛ وإلا فستعرض على نحو صحيح
   `opaque-client-id`.

يمكنك أيضًا عرض طلب التسجيل مباشرةً:

```bash
npm run build
npm run register:dcr
```

تطبع الأداة المساعدة معرّف العميل الذي أعاده الخادم، لكنها لا تطبع سر العميل مطلقًا.
تعامل مع أي سر مُعاد على أنه حساس وخزّنه في مخزن أسرار مناسب.

## استكشاف الأخطاء وإصلاحها

- **متغير بيئة مفقود:** تحقق من `.env` مقابل `.env.example` و
  أعد تشغيل الخادم. لا تشارك الرموز أو الأسرار عند طلب المساعدة.
- **عدم تطابق الجهة المُصدرة أو الجمهور:** قارن الجهة المُصدرة التي أعددتها،
  بما في ذلك الشرطة المائلة الأخيرة، ببيانات تعريف المزوّد. يجب أن يتطابق جمهور الرمز
  مع `MCP_SERVER_URL`بما في ذلك `/mcp`.
- **النطاق غير كافٍ:** اطلب `tool:greet` من المزوّد واحصل على
  رمز جديد قبل استدعاء `greet`.
- **لم يُجلب CIMD:** تحقق من إمكانية الوصول إلى عنوان URL العام لبيانات التعريف عبر HTTPS
  من قِبل المزوّد، ومن تطابقه تمامًا مع القيمة التي يعيدها `client_id`.
  يختلف دعم المزوّد وإعدادات الموافقة.
- **حزمة Inspector غير متاحة:** استخدم إصدار المصدر الرسمي المرتبط
  أعلاه؛ فمجموعة الاختبارات المحلية لا تتطلب Inspector.

أوقف الخادم باستخدام Ctrl+C، وأوقف نفق التطوير عند الانتهاء.

## الأدوات

| الأداة | النطاق المطلوب | الغرض |
| --- | --- | --- |
| `registration-info` | عميل تم التحقق منه | الإبلاغ عن نوع معرّف العميل |
| `greet` | `tool:greet` | عرض التفويض لكل أداة |

## ملاحظات أمنية

- تحقق من توقيعات JWT باستخدام نقطة نهاية JWKS الخاصة بخادم التفويض.
- اشترط التطابق التام للجهة المُصدرة والجمهور.
- اشترط مطالبتي انتهاء الصلاحية ومعرّف العميل.
- لا تقبل مطلقًا رمزًا صادرًا لمورد مختلف.
- لا تمرر مطلقًا رمز MCP إلى واجهة API لاحقة.
- اربط بيانات اعتماد DCR بالجهة المُصدرة التي أنشأتها.
- اربط الرموز المميزة وعمليات التسجيل بالجهة المُصدرة؛ وأعِد التسجيل عند تغيير
  خوادم التفويض. قبل تبادل الرمز، قارن أي قيمة موجودة لـ
  `iss` بالجهة المُصدرة المسجّلة قبل إعادة التوجيه، حتى إن لم يُعلن عن
  دعمها. ارفض غياب `iss` عندما تعلن بيانات التعريف عن دعمها.
- تحقّق من معرّفات URI لإعادة التوجيه الخاصة بـ CIMD باستخدام المطابقة التامة.
- طبّق ضوابط SSRF عندما يجلب خادم التفويض عناوين URL الخاصة بـ CIMD.
- فرض سياسة العناوين المحلولة وإعادة التوجيه لعمليات OAuth/وجلب CIMD، مع وضع حدود
  لأحجام الاستجابات/ومهل زمنية، وتقييد حركة الخروج عبر الشبكة. يتحقق هذا المختبر المحلي من
  مخططات نقاط النهاية المضبوطة وهوية المُصدِر، وليس من سياسة SSRF عامة
  لبيانات وصفية عامة عشوائية.
- استخدم HTTPS لنقاط نهاية التفويض والبيانات الوصفية خارج واجهة loopback
  في بيئة التطوير.
- لا تستنتج DCR من معرّف عميل مبهم، إلا إذا وثّق المزوّد
  اصطلاحًا موثوقًا للمعرّفات.

## السلوك الحالي على مستوى البروتوكول

يحمل كل طلب إصدار البروتوكول المحجوز ومعلومات العميل وإمكاناته
ضمن `_meta`. ويتطلب HTTP أيضًا `MCP-Protocol-Version`, `Mcp-Method`,
و `Mcp-Name` لـ `tools/call`. يوفّر SDK هذه الحقول ويتحقق من صحتها.
استخدم `server/discover`، لا `initialize`؛ وتُرجع GET وDELETE `405`.
يتحقق الخادم من `Host` ومن وجود `Origin`، ويتحقق من كل JWT، كما
يتحدى `greet` باستخدام `403 insufficient_scope` قبل الاستدعاء عند الحاجة.
`registration-info` يظل يعمل مع رمز مميّز تم التحقق منه لكنه يفتقر إلى `tool:greet`.

يصدر SDK `resultType: "complete"` ويجعل القيمة الافتراضية للاكتشاف القابل للتخزين المؤقت/قائمة
النتائج هي `ttlMs: 0`, `cacheScope: "private"`. يعلن هذا المثال عن الأدوات
فقط: لم تُنفّذ فيه الموارد أو المطالبات أو الاشتراكات أو تفاعلات MRTR.
للاطلاع على إرشادات MRTR بشأن معرّفات الحالة الصريحة وعزل نظام الملفات وتسجيل كل طلب
راجع [قائمة التحقق الخاصة بالوحدة](../../README.md#secure-the-current-request-model).

### ملاحظات حول الميزات القديمة

[إن Roots وSampling وLogging وDCR مهملة، لكنها لم تُزل](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
تقارن أداة DCR الاختيارية بين آليات التسجيل؛ لكنها لا تفعّل
تقديم خدمة بروتوكول MCP القديم. يُفضّل استخدام CIMD أو التسجيل المسبق للعملاء الجدد.

## المراجع

- [مواصفات تفويض MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [تسجيل عملاء MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [أفضل ممارسات أمان MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [دليل التفويض لـ MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [التسجيل الديناميكي لعملاء OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [مسودة مستند معرّف عميل OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## إقرار

استُلهم نهج التعليم بالمقارنة جنبًا إلى جنب من
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). هذا
المثال تنفيذ أصلي ومحايد تجاه المزوّد، أُنشئ باستخدام
MCP TypeScript SDK v2 الرسمي لهذا المنهج.

## ما تعلّمته

يتحقق الخادم المحلي من الرموز المميّزة في كل طلب، ويتطلب `tool:greet`
لـ `greet`. إن CIMD وDCR طريقتان لتحديد العميل أو تسجيله؛ ولا يحل أي منهما
محل التحقق من الرمز المميّز أو التفويض بواسطة خادم الموارد.

## واصل رحلتك

**السابق:** [درس الأمان](../../README.md) و
[درس OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**التالي:** [أمان Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
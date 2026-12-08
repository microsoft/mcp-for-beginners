# عيّنة تفويض CIMD

يستهدف هذا الدرس [مواصفة MCP لعام 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**مختبر متقدم اختياري. الوقت المقدّر:** 60–120 دقيقة، دون احتساب الإعداد،
والتنزيلات، وإعداد المزوّد، وتجهيز الموارد السحابية. أكمل أولاً
[درس الأمان](../../README.md)، و[المصادقة البسيطة](../../../03-GettingStarted/11-simple-auth/README.md)،
و[درس OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
يتطلب هذا المختبر مزوّد تفويض خارجيًا متوافقًا ونقطة نهاية عامة
تستخدم HTTPS؛ أما الاختبارات المحلية فلا تتطلب ذلك.
تحدد [المصطلحات المتقدمة](../../README.md#terms-for-the-advanced-references)
مفاهيم JWT وPKCE والتفويض ذات الصلة.

تقارن عيّنة TypeScript هذه بين طريقتين يمكن لعميل OAuth من خلالهما الحصول على هوية
قبل الوصول إلى خادم MCP محمي:

- **مستندات بيانات تعريف معرّف العميل (CIMD)** تستخدم عنوان URL ثابتًا عبر HTTPS بوصفه
  `client_id`. وهذه هي الآلية المفضلة للعملاء وخوادم التفويض
  التي لا تربط بينها علاقة مسبقة.
- **التسجيل الديناميكي للعميل (DCR)** يطلب من خادم التفويض إنشاء
  معرّف عميل مبهم وقت التشغيل. يحتفظ MCP `2026-07-28` بـ DCR لأغراض التوافق مع الإصدارات السابقة
  فقط.

تستخدم العيّنة الإصدار المستقر v2 من حزمة MCP TypeScript SDK ونموذج الطلبات
عديم الحالة MCP `2026-07-28`. وقد صُممت لخادم تفويض OAuth 2.1/OpenID
Connect خارجي مثل Auth0. خادم MCP هو خادم موارد:
يتحقق من رموز الوصول، لكنه لا يصادق المستخدمين ولا يصدر
الرموز.

**الهدف:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/)،
والخادم/العميل/النواة في TypeScript **2.4.0**، ومحوّل Node **2.1.2**، ومحوّل Express
**2.0.2**. يرفض الخادم حركة المرور القديمة؛ وتثبّت عملاء الاختبار
المراجعة بدلاً من تفعيل الرجوع التلقائي إلى الإصدارات القديمة. اتبع
[متطلبات التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
و[أفضل ممارسات الأمان](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## أهداف التعلم

بإكمال هذه العيّنة، ستتمكن من:

- توضيح سبب تفضيل CIMD على DCR لعملاء MCP الجدد.
- نشر مستند CIMD صالح لعميل أصلي عام.
- إعداد خادم موارد MCP لاكتشاف OAuth والتحقق من JWT.
- تجربة CIMD وDCR مع خادم MCP وخادم تفويض واحد.
- فرض نطاق OAuth داخل أداة MCP.
- تحديد المسؤوليات التي تقع على العميل وخادم الموارد وخادم
  التفويض.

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

يختار خادم التفويض آلية التسجيل ويتحقق من صحتها.
لا يرى خادم MCP سوى المطالبة `client_id` التي تم التحقق منها. عنوان HTTPS
يتضمن مسارًا له شكل معرّف CIMD؛ لكنه لا يثبت أن المزوّد
تحقق من مستند بيانات التعريف. ولا يكفي المعرّف المبهم لإثبات استخدام DCR، لأن
العميل المسجل مسبقًا يمكنه أيضًا استخدام معرّف مبهم؛ ويوفر الإعداد الاختياري
`DCR_CLIENT_ID_PREFIX` تلميحًا تجريبيًا خاصًا بالمزوّد.

## أولوية التسجيل

ينبغي لعملاء MCP الذين يدعمون جميع الآليات اتباع هذا الترتيب:

1. استخدم معلومات العميل المسجلة مسبقًا إذا كانت متاحة بالفعل.
2. استخدم CIMD عندما يعلن خادم التفويض عن
   `client_id_metadata_document_supported: true`.
3. استخدم DCR كخيار احتياطي فقط عندما يعلن الخادم عن
   `registration_endpoint`.
4. اطلب من المستخدم معلومات العميل المسجلة مسبقًا إذا لم يتوفر أي مما سبق
   .

## تخطيط المشروع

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

- Node.js **26.14.0 LTS** أو أحدث. تستخدم البرامج النصية `--env-file` و`--import`.
- خادم تفويض OAuth 2.1/OpenID Connect يدعم ما يلي:
  - تدفق رمز التفويض مع S256 PKCE.
  - بيانات تعريف الموارد المحمية في OAuth ومؤشرات الموارد.
  - رموز وصول JWT ونقطة نهاية JWKS.
  - CIMD، بالإضافة إلى DCR إذا أردت مقارنة الخيار الاحتياطي القديم.
- MCP Inspector **2.17.0** أو عميل MCP `2026-07-28` حديث آخر محدد صراحةً.
- عنوان URL عام عبر HTTPS لمستند CIMD. يصلح نفق التطوير
لهذا المختبر؛ استخدم نطاقًا ثابتًا في بيئة الإنتاج.

## التثبيت والاختبار

من جذر المستودع، انتقل إلى مجلد العيّنة:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

في PowerShell، استخدم `cd 02-Security\samples\cimd-dcr-auth` بدلاً من ذلك. ثم شغّل:

```bash
npm ci
npm run build
npm test
```

تستخدم الاختبارات مفاتيح توقيع محلية مؤقتة، وجهة إصدار اختبارية على loopback، و
تطبيق HTTP نفسه ومدقّق JWT المستخدمين بواسطة `npm start`. ولا تحتاج إلى حساب لدى خادم
تفويض. ينتهي التشغيل الناجح دون إخفاق أي اختبار.
تغطي الاختبارات ما يلي:

- بنية مستند CIMD وقيود عنوان URL.
- التصنيف الدقيق لعناوين URL ومعرّفات العملاء المبهمة.
- معالجة طلب التسجيل الديناميكي للعميل (DCR) واستجابته.
- رفض نقاط نهاية DCR غير الآمنة التي لا تستخدم loopback.
- التحقق من توقيع JWT والجهة المُصدرة والجمهور والانتهاء ومعرّف العميل والنطاق.
- الاكتشاف والأداتين عبر HTTP فعلي، من دون ترويسات مصافحة أو جلسة.
- `resultType`، وتلميحات التخزين المؤقت الخاصة، وترويسات HTTP المطلوبة، وأخطاء `-32022`.
- فحوصات Host/Origin، وتحليل Bearer، ورفض الرموز، ورفع متطلبات النطاق عبر HTTP `403`.
- تبادل رمز التفويض S256 باستخدام `resource` وفق RFC 8707، وبيانات اعتماد
  مرتبطة بالمُصدر باستخدام عميل SDK الرسمي. تحاكي بيانات الاختبار موافقة المستخدم؛
  وهذا ليس اختبارًا لتسجيل دخول تفاعلي عبر المتصفح أو لدى مزوّد حقيقي.
- فحوصات RFC 9207 قبل تبادل الرمز، بما في ذلك وجود `iss` من دون
  إعلان عنه، وغياب `iss` عند الإعلان عن الدعم.
- التسجيل من جديد بعد اختيار خادم تفويض مختلف.

لا تجلب بيانات الاختبار عنوان URL عامًا لمستند CIMD، ولا تنفذ خادم
تفويض إنتاجيًا. لا يزال يتعين التحقق يدويًا من استضافة المستند العام عبر HTTPS وموافقة المزوّد،
والتحقق من CIMD، وسياسة رموز التحديث، وإعدادات لوحة التحكم.


### التكامل مع Inspector

عيّن `INSPECTOR_CLI` إلى المسار المطلق لنقطة دخول CLI الخاصة بـ Inspector 2.17.0،
سواء كانت مثبّتة أو مبنية من المصدر، ثم شغّل:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

يبدأ هذا خدمات loopback معزولة، ويشغّل Inspector الفعلي باستخدام
`--transport http --protocol-era modern --connect-timeout 15000`، ويسرد
الأدوات، ويستدعي كلتا الأداتين برمز JWT اختباري تم التحقق منه، ثم يوقف كل شيء.
ولا يستخدم حالة OAuth المحفوظة لديك.

## إعداد خادم التفويض

تختلف أسماء عناصر التحكم الدقيقة باختلاف المزوّد. أعدّ الإمكانات التالية:

1. أنشئ واجهة برمجية أو خادم موارد يكون معرّفه مطابقًا تمامًا لعنوان URL الخاص بـ MCP
   بما في ذلك `/mcp`، على سبيل المثال `http://127.0.0.1:3001/mcp`.
2. استخدم رموز وصول RS256، وأدرج مطالبة `client_id` أو `azp`.
3. أضف الإذن أو النطاق `tool:greet`.
4. فعّل تدفق رمز التفويض مع S256 PKCE للعملاء الأصليين العامين.
5. فعّل مستندات بيانات تعريف معرّف العميل.
6. فعّل التسجيل الديناميكي للعميل للمقارنة فقط.
7. تأكد من أن بيانات تعريف خادم التفويض تعلن عن:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` عند تفعيل DCR
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` عندما تتضمن الاستجابات
     `iss` وفق RFC 9207

### مثال Auth0

في Auth0، فعّل تسجيل مستند بيانات تعريف معرّف العميل، والتسجيل الديناميكي
لتطبيقات OIDC، والتوافق مع معامل المورد. أنشئ واجهة برمجية
يكون معرّفها عنوان URL الخاص بـ MCP نفسه تمامًا، وأضف الإذن `tool:greet`.
اسمح للمستخدم الاختباري والعملاء الخارجيين بطلب هذا الإذن.

تتغير لوحات تحكم المزوّدين ومدى توفر الميزات بمرور الوقت. راجع
وثائق المزوّد قبل استخدام هذه الإعدادات خارج هذا المختبر.

## إعداد العيّنة

أنشئ `.env` من المثال:

```powershell
Copy-Item .env.example .env
```

في الصدَفات المتوافقة مع bash:

```bash
cp .env.example .env
```

عيّن القيم التالية:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

تفاصيل مهمة:

- يجب أن يطابق `AUTHORIZATION_SERVER_ISSUER` القيمة `issuer` تمامًا في بيانات تعريف خادم التفويض
  المكتشفة، بما في ذلك أي شرطة مائلة في النهاية.
- يجب أن يطابق `MCP_SERVER_URL` جمهور رمز الوصول.
- يجب أن يستخدم `CLIENT_METADATA_URL` بروتوكول HTTPS، وأن يتضمن مسارًا غير جذر،
  وأن يكون عنوان URL العام الذي يقدّم مسار بيانات التعريف. تُرفض سلاسل الاستعلامات وأجزاء URL
  لضمان تطابق المسار و`client_id`.
- ‏`OAUTH_REDIRECT_URIS` قائمة سماح مفصولة بفواصل. القيمة الافتراضية هي عنوان رد الاتصال
  عبر loopback الخاص بـ MCP Inspector.
- ‏`DCR_CLIENT_ID_PREFIX` اختياري وخاص بالمزوّد. اتركه فارغًا عندما
  لا يكون لدى مزوّدك بادئة موثوقة لـ DCR.

## نشر مستند CIMD

ابدأ نفقًا يوجّه مصدر HTTPS العام إلى `127.0.0.1:3001`.
عيّن `CLIENT_METADATA_URL` إلى ذلك المصدر مع إضافة `/client-metadata.json`، ثم شغّل:

```bash
npm run build
npm start
```

تحقّق من مستندي الاكتشاف:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

تُرجع نقطة نهاية الصحة `{"status":"ok"}`؛ أما نقاط نهاية بيانات التعريف فترجع
JSON. تحقّق من أن `client_id` في بيانات تعريف العميل ومعرّف المورد
في بيانات تعريف الموارد المحمية يطابقان عناوين URL التي أعددتها.

يجب أن تكون قيمة `client_id` التي يعيدها عنوان URL العام لبيانات التعريف عبر HTTPS
مطابقة لهذا العنوان بايتًا ببايت. يجب على خادم التفويض التحقق من المستند
ومعرّف URI لإعادة التوجيه قبل إصدار الرمز.

> [!NOTE]
> تستضيف العيّنة مستند العميل وخادم موارد MCP في عملية واحدة
> لإبقاء المختبر صغيرًا. في بيئة الإنتاج، يملك عميل MCP مستند CIMD الخاص به
> ويستضيفه بصورة مستقلة عن خادم الموارد.

## مقارنة CIMD وDCR

ابدأ MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.17.0
```

استخدم Streamable HTTP واتصل بـ `http://127.0.0.1:3001/mcp`.
استخدم Inspector 2.17.0 في وضع البروتوكول **الحديث**؛ ولا تحدد
الرجوع التلقائي إلى الإصدارات القديمة. إذا لم يكن السجل قد نشر الإصدار 2.17.0، فاستخدم
[مصدر الإصدار الرسمي](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
بدلاً من الاستعاضة عنه بإصدار أقدم من Inspector.

### CIMD (المفضّل)

1. أدخل `CLIENT_METADATA_URL` العام بوصفه معرّف عميل OAuth.
2. اطلب `tool:greet` بالإضافة إلى أي نطاقات هوية يتطلبها مزوّدك.
3. أكمل تسجيل الدخول والموافقة.
4. استدعِ `registration-info`. ويعرض `mechanism: "cimd"`.
5. استدعِ `greet` باستخدام `{"name":"Ada"}`. مع `tool:greet`، تكون نتيجة النص
   `Hello, Ada.`. أما من دون هذا النطاق، فيتحدى الخادم الطلب بدلاً من ذلك.

### DCR (خيار احتياطي للتوافق)

1. امسح حالة OAuth المحفوظة في Inspector.
2. اترك معرّف عميل OAuth فارغًا حتى يتمكن Inspector من استخدام
   `registration_endpoint` المُعلن عنه.
3. أكمل تسجيل الدخول والموافقة.
4. استدعِ `registration-info`.
5. إذا طابق `DCR_CLIENT_ID_PREFIX` المعرّفات التي أنشأها المزوّد، فستعرض الأداة
   `mechanism: "dcr"`؛ وإلا فستعرض على نحو صحيح
   `opaque-client-id`.

يمكنك أيضًا عرض طلب التسجيل مباشرةً:

```bash
npm run build
npm run register:dcr
```

تطبع الأداة المساعدة معرّف العميل المعاد، لكنها لا تطبع مطلقًا سرّ العميل.
تعامل مع أي سرّ مُعاد على أنه حساس، وخزّنه في مخزن أسرار مناسب.

## استكشاف الأخطاء وإصلاحها

- **متغير بيئة مفقود:** تحقّق من `.env` بمقارنته مع `.env.example` ثم
  أعد تشغيل الخادم. لا تشارك الرموز أو الأسرار عند طلب المساعدة.
- **عدم تطابق الجهة المُصدرة أو الجمهور:** قارن الجهة المُصدرة المُعدّة
  بدقة، بما في ذلك الشرطة المائلة في النهاية، مع بيانات تعريف المزوّد. يجب أن يطابق جمهور الرمز
  `MCP_SERVER_URL`، بما في ذلك `/mcp`.
- **نطاق غير كافٍ:** اطلب `tool:greet` من المزوّد واحصل على
  رمز جديد قبل استدعاء `greet`.
- **لم يتم جلب CIMD:** تحقّق من إمكانية وصول المزوّد إلى عنوان URL العام
  لبيانات التعريف عبر HTTPS، ومن مطابقته تمامًا لـ `client_id` المُعاد.
  يختلف دعم المزوّد وإعدادات الموافقة.
- **حزمة Inspector غير متاحة:** استخدم إصدار المصدر الرسمي المرتبط
  أعلاه؛ فمجموعة الاختبارات المحلية لا تتطلب Inspector.

أوقف الخادم باستخدام Ctrl+C وأوقف نفق التطوير عند الانتهاء.

## الأدوات

| الأداة | النطاق المطلوب | الغرض |
| --- | --- | --- |
| `registration-info` | عميل تم التحقق منه | الإبلاغ عن نوع معرّف العميل |
| `greet` | `tool:greet` | توضيح التفويض لكل أداة |

## ملاحظات الأمان

- تحقّق من تواقيع JWT عبر نقطة نهاية JWKS الخاصة بخادم التفويض.
- اشترط تطابق الجهة المُصدرة والجمهور بدقة.
- اشترط وجود مطالبتي الانتهاء ومعرّف العميل.
- لا تقبل مطلقًا رمزًا صادرًا لمورد مختلف.
- لا تمرّر مطلقًا رمز MCP إلى واجهة برمجية لاحقة.
- اربط بيانات اعتماد DCR بالجهة المُصدرة التي أنشأتها.
- اربط الرموز وعمليات التسجيل بالجهة المُصدرة؛ وأعد التسجيل عند تغيير
  خوادم التفويض. قبل تبادل الرمز، قارن أي قيمة موجودة لـ
  `iss` بدقة مع الجهة المُصدرة المسجلة قبل إعادة التوجيه، حتى إن لم يُعلن عنها.
  وارفض غياب `iss` عندما تعلن بيانات التعريف عن دعمها.
- تحقّق من مطابقة عناوين إعادة التوجيه الخاصة بـ CIMD مطابقةً تامة.
- طبّق ضوابط SSRF عندما يجلب خادم التفويض عناوين URL الخاصة بـ CIMD.
- فرض سياسات العناوين المحلولة وإعادة التوجيه لعمليات الجلب عبر OAuth/CIMD، مع تقييد
  أحجام الاستجابات والمهل الزمنية، وتقييد الوصول الصادر إلى الشبكة. يفحص هذا المختبر المحلي
  مخططات نقاط النهاية المُهيّأة وهوية المُصدِر، وليس
  سياسة SSRF عامة للبيانات الوصفية العامة العشوائية.
- استخدم HTTPS لنقاط نهاية التفويض والبيانات الوصفية خارج بيئة تطوير
  loopback.
- لا تستنتج استخدام DCR من معرّف عميل مُبهم ما لم يوثّق موفّر الخدمة
  اصطلاحًا موثوقًا للمعرّفات.

## السلوك الحالي على مستوى الاتصال

يتضمن كل طلب إصدار البروتوكول المحجوز، ومعلومات العميل، والإمكانات
في `_meta`. وتتطلب HTTP أيضًا `MCP-Protocol-Version` و`Mcp-Method`،
و`Mcp-Name` لـ `tools/call`. يوفّر SDK هذه الحقول ويتحقق منها.
استخدم `server/discover`، وليس `initialize`؛ وتُرجع GET وDELETE القيمة `405`.
يتحقق الخادم من `Host` ووجود `Origin`، ويتحقق من كل JWT، ويصدر
تحديًا لـ `greet` باستخدام `403 insufficient_scope` قبل الاستدعاء عند الحاجة.
يظل `registration-info` يعمل مع رمز مميّز تم التحقق منه ويفتقر إلى `tool:greet`.

يصدر SDK القيمة `resultType: "complete"`، ويضبط افتراضيًا نتائج الاكتشاف/القوائم القابلة للتخزين المؤقت
على `ttlMs: 0` و`cacheScope: "private"`. يعلن هذا المثال عن الأدوات
فقط: لا ينفّذ موارد أو مطالبات أو اشتراكات أو تفاعلات MRTR.
لمعرفة إرشادات MRTR بشأن معرّفات الحالة الصريحة، وعزل نظام الملفات، وتسجيل كل طلب،
راجع [قائمة التحقق للوحدة](../../README.md#secure-the-current-request-model).

### ملاحظات قديمة

[تم إهمال Roots وSampling وLogging وDCR، ولم تُزل](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
تقارن أداة المساعدة الاختيارية لـ DCR آليات التسجيل؛ لكنها لا تفعّل
تقديم خدمة بروتوكول MCP القديم. فضّل CIMD أو التسجيل المسبق للعملاء الجدد.

## المراجع

- [مواصفة التفويض لـ MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [تسجيل عميل MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [أفضل ممارسات أمان MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [دليل التفويض لـ MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [تسجيل العميل الديناميكي لـ OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [مسودة مستند بيانات تعريف معرّف عميل OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## شكر وتقدير

استُلهم نهج التعليم بالمقارنة جنبًا إلى جنب من
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). هذا
المثال تطبيق أصلي محايد تجاه موفّري الخدمة، أُنشئ باستخدام
MCP TypeScript SDK v2 الرسمي لهذا المنهج.

## ما تعلمته

يتحقق الخادم المحلي من الرموز المميّزة في كل طلب، ويشترط `tool:greet`
لـ `greet`. يُعد CIMD وDCR طريقتين لتحديد هوية العميل أو تسجيله؛ ولا يحل أي منهما
محل التحقق من الرموز المميّزة أو التفويض من قِبل خادم الموارد.

## تابع رحلتك

**السابق:** [درس الأمان](../../README.md) و
[درس OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**التالي:** [أمان Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# CIMD اجازت کاری کی مثال

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**اختیاری اعلیٰ درجے کی مشق۔ متوقع وقت:** 60–120 منٹ، تیاری کے وقت کے علاوہ،
ڈاؤن لوڈز، فراہم کنندہ کی ترتیب، اور کلاؤڈ کی فراہمی۔ پہلے مکمل کریں
[سیکیورٹی کا سبق](../../README.md), [سادہ توثیق](../../../03-GettingStarted/11-simple-auth/README.md),
اور [OAuth کا سبق](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) ۔
اس مشق کے لیے ایک مطابقت رکھنے والا بیرونی اجازت کاری فراہم کنندہ اور عوامی
HTTPS اینڈپوائنٹ درکار ہے؛ مقامی ٹیسٹوں کے لیے نہیں۔
یہ [اعلیٰ درجے کی اصطلاحات](../../README.md#terms-for-the-advanced-references)
JWT، PKCE، اور متعلقہ اجازت کاری کے تصورات کی وضاحت کرتی ہیں۔

یہ TypeScript نمونہ OAuth کلائنٹ کے لیے شناخت حاصل کرنے کے دو طریقوں کا موازنہ کرتا ہے
محفوظ MCP سرور تک رسائی سے پہلے:

- **کلائنٹ ID میٹاڈیٹا دستاویزات (CIMD)** ایک مستحکم HTTPS URL کو بطور
  `client_id`استعمال کرتے ہیں۔ کلائنٹس اور ایسے اجازت کاری
  سرورز کے لیے یہ ترجیحی طریقہ ہے جن کا پہلے سے کوئی تعلق موجود نہ ہو۔
- **متحرک کلائنٹ رجسٹریشن (DCR)** اجازت کاری سرور سے جاری کرنے کی درخواست کرتا ہے
  رن ٹائم پر ایک غیرشفاف کلائنٹ ID۔ MCP `2026-07-28` DCR کو صرف پسماندہ
  مطابقت کے لیے برقرار رکھتا ہے۔

یہ نمونہ مستحکم MCP TypeScript SDK v2 اور اسٹیٹ لیس
MCP `2026-07-28` درخواست ماڈل استعمال کرتا ہے۔ اسے کسی بیرونی OAuth 2.1/OpenID
Connect اجازت کاری سرور، مثلاً Auth0، کے لیے بنایا گیا ہے۔ MCP سرور ایک وسائل
کا سرور ہے: یہ رسائی ٹوکنز کی توثیق کرتا ہے، مگر صارفین کی شناخت نہیں کرتا اور نہ ہی
ٹوکن جاری کرتا ہے۔

**ہدف:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript سرور/کلائنٹ/core **2.4.0**, Node adapter **2.1.2**, اور Express
adapter **2.0.2**. سرور پرانے ٹریفک کو مسترد کرتا ہے؛ ٹیسٹ کلائنٹس
نظرثانی کو مقرر کرتے ہیں، خودکار پرانے متبادل کو فعال نہیں کرتے۔ پیروی کریں
[اجازت کاری کے تقاضوں](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
اور [سیکیورٹی کے بہترین طریقوں](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## سیکھنے کے مقاصد

اس نمونے کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

- وضاحت کرنا کہ نئے MCP کلائنٹس کے لیے CIMD کو DCR پر کیوں ترجیح دی جاتی ہے۔
- عوامی مقامی کلائنٹ کے لیے درست CIMD دستاویز شائع کرنا۔
- OAuth دریافت اور JWT توثیق کے لیے MCP وسائل سرور ترتیب دینا۔
- ایک ہی MCP سرور اور اجازت کاری سرور کے ساتھ CIMD اور DCR آزمانا۔
- MCP ٹول کے اندر OAuth اسکوپ نافذ کرنا۔
- شناخت کرنا کہ کون سی ذمہ داریاں کلائنٹ، وسائل سرور، اور
  اجازت کاری سرور کی ہیں۔

## معماری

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

اجازت کاری سرور رجسٹریشن کا طریقہ منتخب اور توثیق کرتا ہے۔
MCP سرور کو صرف نتیجے میں تصدیق شدہ `client_id` کلیم نظر آتا ہے۔ راستے والا HTTPS URL
CIMD شناخت کنندہ کی ساخت رکھتا ہے؛ یہ ثابت نہیں کرتا کہ فراہم کنندہ نے میٹاڈیٹا
دستاویز کی توثیق کی۔ غیرشفاف ID یہ ثابت کرنے کے لیے کافی نہیں کہ یہ DCR ہے، کیونکہ
پہلے سے رجسٹر شدہ کلائنٹ بھی غیرشفاف ID استعمال کر سکتا ہے؛ اختیاری
`DCR_CLIENT_ID_PREFIX` ترتیب فراہم کنندہ کے مخصوص ڈیمو کا اشارہ دیتی ہے۔

## رجسٹریشن کی ترجیح

ایسے MCP کلائنٹس جو تمام طریقوں کی معاونت کرتے ہیں، انہیں یہ ترتیب اختیار کرنی چاہیے:

1. اگر پہلے سے دستیاب ہو تو پہلے سے رجسٹر شدہ کلائنٹ کی معلومات استعمال کریں۔
2. جب اجازت کاری سرور تشہیر کرے تو CIMD استعمال کریں
   `client_id_metadata_document_supported: true`.
3. صرف اس صورت میں DCR کو متبادل کے طور پر استعمال کریں جب سرور تشہیر کرے
   `registration_endpoint`.
4. اگر اوپر دی گئی کوئی بھی چیز دستیاب نہ ہو تو صارف سے پہلے سے رجسٹر شدہ کلائنٹ کی معلومات
   طلب کریں۔

## پروجیکٹ کی ترتیب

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

## پیشگی تقاضے

- Node.js **26.14.0 LTS** یا اس سے نیا۔ اسکرپٹس استعمال کرتی ہیں `--env-file` اور `--import`.
- ایک OAuth 2.1/OpenID Connect اجازت کاری سرور جو ان کی معاونت کرتا ہو:
  - S256 PKCE کے ساتھ اجازت کوڈ فلو۔
  - OAuth Protected Resource Metadata اور Resource Indicators۔
  - JWT رسائی ٹوکنز اور JWKS اینڈپوائنٹ۔
  - CIMD، نیز DCR اگر آپ پرانے متبادل کا موازنہ کرنا چاہتے ہیں۔
- MCP Inspector **2.18.0** یا کوئی اور واضح طور پر جدید MCP `2026-07-28` کلائنٹ۔
- CIMD دستاویز کے لیے عوامی HTTPS URL۔ ترقیاتی ٹنل
  اس مشق کے لیے موزوں ہے؛ پروڈکشن میں مستحکم ڈومین استعمال کریں۔

## انسٹال اور ٹیسٹ کریں

ریپوزٹری کی جڑ سے نمونے کی ڈائریکٹری میں جائیں:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShell میں استعمال کریں `cd 02-Security\samples\cimd-dcr-auth` اس کے بجائے۔ پھر چلائیں:

```bash
npm ci
npm run build
npm test
```

ٹیسٹ عارضی مقامی دستخطی کلیدیں، لوپ بیک ٹیسٹ جاری کنندہ، اور وہی
HTTP ایپلیکیشن اور JWT تصدیق کار استعمال کرتے ہیں جو `npm start`استعمال کرتا ہے۔ انہیں اجازت کاری سرور کے
اکاؤنٹ کی ضرورت نہیں۔ کامیاب اجرا میں کوئی ٹیسٹ ناکام ہوئے بغیر ختم ہوتا ہے۔
ٹیسٹ ان چیزوں کا احاطہ کرتے ہیں:

- CIMD دستاویز کی ساخت اور URL کی پابندیاں۔
- URL اور غیرشفاف کلائنٹ IDs کی درست درجہ بندی۔
- DCR درخواست اور جواب کا انتظام۔
- غیر محفوظ، غیر لوپ بیک DCR اینڈپوائنٹس کو مسترد کرنا۔
- JWT دستخط، جاری کنندہ، سامع، میعاد، کلائنٹ ID، اور اسکوپ کی توثیق۔
- دریافت اور دونوں ٹولز حقیقی HTTP پر، بغیر ہینڈشیک یا سیشن ہیڈرز کے۔
- `resultType`، نجی کیش اشارے، مطلوبہ HTTP ہیڈرز، اور `-32022` غلطیاں۔
- Host/Origin کی جانچ، Bearer کی تجزیہ کاری، ٹوکن مسترد کرنا، اور HTTP `403` اسکوپ میں اضافے کا مرحلہ۔
- RFC 8707 کے ساتھ S256 اجازت کوڈ کا تبادلہ `resource` اور جاری کنندہ کی بنیاد پر کلید کردہ
  سرکاری SDK کلائنٹ کے ساتھ اسناد۔ فکسچر صارف کی رضامندی کی نقل کرتا ہے؛
  یہ انٹرایکٹو براؤزر یا حقیقی فراہم کنندہ میں سائن ان کا ٹیسٹ نہیں ہے۔
- کوڈ کے تبادلے سے پہلے RFC 9207 کی جانچ، بشمول موجود `iss` کے بغیر
  اشتہار اور غائب `iss` جب معاونت کی تشہیر کی گئی ہو۔
- مختلف اجازت کاری سرور منتخب کرنے کے بعد نئی رجسٹریشن۔

فکسچر عوامی CIMD URL حاصل نہیں کرتا اور نہ ہی پروڈکشن اجازت کاری
سرور نافذ کرتا ہے۔ عوامی HTTPS دستاویز کی میزبانی اور آپ کے فراہم کنندہ کی رضامندی،
CIMD توثیق، ریفریش ٹوکن پالیسی، اور ڈیش بورڈ کی ترتیب کے لیے اب بھی
دستی تصدیق درکار ہے۔

### Inspector انضمام

مقرر کریں `INSPECTOR_CLI` انسٹال شدہ یا سورس سے بنائے گئے Inspector
2.18.0 CLI انٹری پوائنٹ کے مکمل راستے پر، پھر چلائیں:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

یہ الگ تھلگ لوپ بیک سروسز شروع کرتا ہے، اصل Inspector چلاتا ہے، اس کے ساتھ
`--transport http --protocol-era modern --connect-timeout 15000`،
ٹولز کی فہرست بناتا ہے، تصدیق شدہ ٹیسٹ JWT کے ساتھ دونوں ٹولز کو کال کرتا ہے، اور سب کچھ بند کر دیتا ہے۔
یہ آپ کی محفوظ کردہ OAuth حالت استعمال نہیں کرتا۔

## اجازت کاری سرور ترتیب دیں

کنٹرولز کے درست نام فراہم کنندہ کے لحاظ سے مختلف ہوتے ہیں۔ ان صلاحیتوں کو ترتیب دیں:

1. ایک API یا وسائل سرور بنائیں جس کا شناخت کنندہ آپ کے MCP
   URL سے بعینہٖ مطابقت رکھتا ہو، بشمول `/mcp`، مثلاً `http://127.0.0.1:3001/mcp`.
2. RS256 رسائی ٹوکنز استعمال کریں اور شامل کریں `client_id` یا `azp` کلیم۔
3. شامل کریں `tool:greet` اجازت یا اسکوپ۔
4. عوامی مقامی کلائنٹس کے لیے S256 PKCE کے ساتھ اجازت کوڈ فلو فعال کریں۔
5. Client ID Metadata Documents فعال کریں۔
6. صرف موازنے کے لیے Dynamic Client Registration فعال کریں۔
7. یقینی بنائیں کہ اجازت کاری سرور کا میٹاڈیٹا یہ تشہیر کرتا ہو:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` جب DCR فعال ہو
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` جب جوابات
     میں RFC 9207 شامل ہو `iss`

### Auth0 کی مثال

Auth0 کے لیے Client ID Metadata Document Registration، OIDC Dynamic
Application Registration، اور Resource Parameter compatibility فعال کریں۔ ایک API بنائیں
جس کا شناخت کنندہ بالکل MCP URL ہو اور اس میں شامل کریں `tool:greet` اجازت۔
ٹیسٹ صارف اور تیسرے فریق کے کلائنٹس کو اس اجازت کی درخواست کرنے کی اجازت دیں۔

فراہم کنندگان کے ڈیش بورڈ اور فیچر کی دستیابی وقت کے ساتھ بدلتے ہیں۔
اس مشق سے باہر یہ ترتیبات استعمال کرنے سے پہلے فراہم کنندہ کی دستاویزات دیکھیں۔

## نمونہ ترتیب دیں

بنائیں `.env` مثال سے:

```powershell
Copy-Item .env.example .env
```

bash سے مطابقت رکھنے والے شیلز میں:

```bash
cp .env.example .env
```

یہ قدریں مقرر کریں:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

اہم تفصیلات:

- `AUTHORIZATION_SERVER_ISSUER` کا عین مطابق ہونا ضروری ہے `issuer` دریافت شدہ
  اجازت کاری سرور کے میٹاڈیٹا میں، بشمول آخر میں آنے والا سلیش۔
- `MCP_SERVER_URL` رسائی ٹوکن کے سامع سے مطابقت رکھنا چاہیے۔
- `CLIENT_METADATA_URL` HTTPS استعمال کرنا، غیر جڑ راستہ رکھنا، اور وہ
  عوامی URL ہونا چاہیے جو میٹاڈیٹا روٹ فراہم کرتا ہے۔ کوئری اسٹرنگز اور ٹکڑے
  مسترد کیے جاتے ہیں تاکہ روٹ اور `client_id` یکساں رہیں۔
- `OAUTH_REDIRECT_URIS` کوما سے جدا کردہ اجازت فہرست ہے۔ طے شدہ قدر MCP
  Inspector کا لوپ بیک کال بیک ہے۔
- `DCR_CLIENT_ID_PREFIX` اختیاری اور فراہم کنندہ کے لحاظ سے مخصوص ہے۔ اسے خالی چھوڑیں جب
  آپ کے فراہم کنندہ کے پاس DCR کا قابلِ اعتماد سابقہ نہ ہو۔

## CIMD دستاویز شائع کریں

ایک ٹنل شروع کریں جو عوامی HTTPS origin کو آگے بھیجے `127.0.0.1:3001`.
مقرر کریں `CLIENT_METADATA_URL` اس origin اور `/client-metadata.json`کے مجموعے پر، پھر چلائیں:

```bash
npm run build
npm start
```

دونوں دریافت دستاویزات کی تصدیق کریں:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

صحت کا اینڈپوائنٹ واپس کرتا ہے `{"status":"ok"}`؛ میٹاڈیٹا اینڈپوائنٹس واپس کرتے ہیں
JSON۔ کلائنٹ میٹاڈیٹا میں `client_id` اور محفوظ وسائل کے میٹاڈیٹا میں وسائل کے شناخت کنندہ کو اپنے ترتیب کردہ URLs سے ملائیں۔
کے مطابق جانچیں۔

عوامی HTTPS میٹاڈیٹا URL سے `client_id` واپس آنے والی قدر حرف بہ حرف
اسی URL جیسی ہونی چاہیے۔ ٹوکن جاری کرنے سے پہلے اجازت کاری سرور کو دستاویز اور
اس کے redirect URI کی توثیق کرنی چاہیے۔

> [!NOTE]
> یہ نمونہ مشق کو مختصر رکھنے کے لیے کلائنٹ دستاویز اور MCP وسائل سرور کی میزبانی ایک ہی عمل میں کرتا ہے۔
> پروڈکشن میں MCP کلائنٹ اپنی CIMD دستاویز کا مالک ہوتا ہے اور اسے وسائل سرور سے
> آزادانہ طور پر میزبانی کرتا ہے۔

## CIMD اور DCR کا موازنہ کریں

MCP Inspector شروع کریں:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Streamable HTTP استعمال کریں اور اس سے منسلک ہوں `http://127.0.0.1:3001/mcp`.
Inspector 2.18.0 کو **جدید** پروٹوکول موڈ میں استعمال کریں؛ خودکار
پرانا متبادل منتخب نہ کریں۔ اگر رجسٹری نے 2.18.0 شائع نہیں کیا تو استعمال کریں
[سرکاری ریلیز کا ماخذ](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
پرانے Inspector کو متبادل کے طور پر استعمال کرنے کے بجائے۔

### CIMD (ترجیحی)

1. عوامی `CLIENT_METADATA_URL` کو OAuth Client ID کے طور پر درج کریں۔
2. درخواست کریں `tool:greet` اور اپنے فراہم کنندہ کے مطلوبہ شناختی اسکوپس۔
3. سائن ان اور رضامندی مکمل کریں۔
4. کال کریں `registration-info`. یہ رپورٹ کرتا ہے `mechanism: "cimd"`.
5. کال کریں `greet` کے ساتھ `{"name":"Ada"}`کے ساتھ `tool:greet`، اس کا متنی نتیجہ یہ ہے
   `Hello, Ada.` اس اسکوپ کے بغیر، سرور اس کے بجائے درخواست کو چیلنج کرتا ہے۔

### DCR (مطابقت کا متبادل)

1. Inspector کی محفوظ کردہ OAuth حالت صاف کریں۔
2. OAuth Client ID خالی چھوڑیں تاکہ Inspector مشتہر کردہ
   `registration_endpoint`.
3. سائن ان اور رضامندی مکمل کریں۔
4. کال کریں `registration-info`.
5. اگر `DCR_CLIENT_ID_PREFIX` فراہم کنندہ کے بنائے ہوئے IDs سے مطابقت رکھتا ہے تو ٹول
   رپورٹ کرتا ہے `mechanism: "dcr"`؛ بصورت دیگر یہ درست طور پر رپورٹ کرتا ہے
   `opaque-client-id`.

آپ رجسٹریشن کی درخواست براہِ راست بھی دکھا سکتے ہیں:

```bash
npm run build
npm run register:dcr
```

مددگار واپس کیا گیا کلائنٹ ID دکھاتا ہے، مگر کلائنٹ سیکرٹ کبھی نہیں دکھاتا۔
واپس کیے گئے کسی بھی سیکرٹ کو حساس سمجھیں اور اسے مناسب سیکرٹ اسٹور میں محفوظ کریں۔

## مسائل کا ازالہ

- **ماحولیاتی متغیر غائب ہے:** جانچیں `.env` کے مقابلے میں `.env.example` اور
  سرور دوبارہ شروع کریں۔ مدد طلب کرتے وقت ٹوکنز یا سیکرٹس شیئر نہ کریں۔
- **جاری کنندہ یا سامع میں عدم مطابقت:** ترتیب کردہ جاری کنندہ کا بعینہٖ موازنہ کریں،
  بشمول آخر کے سلیش کے، فراہم کنندہ کے میٹاڈیٹا سے۔ ٹوکن کا سامع
  مطابقت رکھنا چاہیے `MCP_SERVER_URL`، بشمول `/mcp`.
- **ناکافی اسکوپ:** درخواست کریں `tool:greet` فراہم کنندہ سے اور حاصل کریں
  کال کرنے سے پہلے نیا ٹوکن `greet`.
- **CIMD حاصل نہیں کیا جا رہا:** تصدیق کریں کہ عوامی HTTPS میٹاڈیٹا URL
  فراہم کنندہ کے لیے قابلِ رسائی ہے اور اس کے واپس کردہ `client_id`.
  سے بالکل مطابقت رکھتا ہے۔ فراہم کنندہ کی معاونت اور رضامندی کی ترتیبات مختلف ہوتی ہیں۔
- **Inspector پیکیج دستیاب نہیں:** اوپر منسلک سرکاری سورس ریلیز استعمال کریں
  ؛ مقامی ٹیسٹ سوٹ کے لیے Inspector درکار نہیں۔

کام مکمل ہونے پر Ctrl+C سے سرور روکیں اور ترقیاتی ٹنل بند کریں۔

## ٹولز

| ٹول | مطلوبہ اسکوپ | مقصد |
| --- | --- | --- |
| `registration-info` | تصدیق شدہ کلائنٹ | کلائنٹ ID کی قسم رپورٹ کریں |
| `greet` | `tool:greet` | فی ٹول اجازت کاری کا مظاہرہ کریں |

## سیکیورٹی نوٹس

- اجازت کاری سرور کے JWKS اینڈپوائنٹ کے ذریعے JWT دستخطوں کی توثیق کریں۔
- جاری کنندہ اور سامع کا عین مطابق مطابقت ہونا لازم قرار دیں۔
- میعاد اور کلائنٹ ID کلیمز لازم قرار دیں۔
- کبھی بھی کسی دوسرے وسائل کے لیے جاری کردہ ٹوکن قبول نہ کریں۔
- MCP ٹوکن کبھی بھی کسی ڈاؤن اسٹریم API کو نہ دیں۔
- DCR اسناد کو اس جاری کنندہ سے منسلک رکھیں جس نے انہیں بنایا تھا۔
- ٹوکنز اور رجسٹریشنز کو جاری کنندہ کے لحاظ سے کلید کریں؛ تبدیل کرتے وقت دوبارہ رجسٹر کریں
  اجازت کاری سرورز۔ کوڈ کا تبادلہ کرنے سے پہلے، موجود ہونے پر
  `iss` کو redirect کرنے سے پہلے ریکارڈ کردہ جاری کنندہ سے بعینہٖ ملائیں، چاہے اس کی
  تشہیر نہ کی گئی ہو۔ غائب `iss` کو مسترد کریں جب میٹاڈیٹا معاونت کی تشہیر کرے۔
- CIMD ری ڈائریکٹ URIs کی عین مطابقت کے ساتھ توثیق کریں۔
- جب authorization server، CIMD URLs حاصل کرے تو SSRF کنٹرولز نافذ کریں۔
- OAuth کے لیے حل شدہ پتوں اور ری ڈائریکٹ کی پالیسی نافذ کریں/CIMD کی بازیافتوں کے لیے محدود
  جوابی سائز،/ٹائم آؤٹس، اور نیٹ ورک سے باہر جانے پر پابندی۔ یہ مقامی لیب جانچتی ہے
  کنفیگر کردہ endpoint اسکیمز اور issuer کی شناخت، نہ کہ عمومی مقصد کی SSRF
  من مانے عوامی میٹاڈیٹا کے لیے پالیسی۔
- لوپ بیک
  ترقیاتی ماحول سے باہر authorization اور میٹاڈیٹا endpoints کے لیے HTTPS استعمال کریں۔
- جب تک فراہم کنندہ کوئی قابلِ اعتماد شناختی
  روایت دستاویز نہ کرے، کسی مبہم client ID سے DCR اخذ نہ کریں۔

## موجودہ wire رویہ

ہر درخواست میں مخصوص protocol version، client info اور صلاحیتیں شامل ہوتی ہیں
میں `_meta`. HTTP میں مزید یہ درکار ہے `MCP-Protocol-Version`, `Mcp-Method`,
اور `Mcp-Name` کے لیے `tools/call`. SDK یہ فیلڈز فراہم کرتا اور ان کی توثیق کرتا ہے۔
استعمال کریں `server/discover`نہ کہ `initialize`؛ GET اور DELETE واپس کرتے ہیں `405`.
سرور توثیق کرتا ہے `Host` اور موجود ہو تو `Origin`، ہر JWT کی توثیق کرتا ہے، اور
درکار ہونے پر نفاذ سے پہلے `greet` کے ساتھ `403 insufficient_scope` چیلنج کرتا ہے۔
`registration-info` اب بھی ایسے تصدیق شدہ ٹوکن کے ساتھ کام کرتا ہے جس میں `tool:greet`.

SDK جاری کرتا ہے `resultType: "complete"` اور قابلِ کیش دریافت کے/فہرست کے
نتائج کو بطورِ ڈیفالٹ `ttlMs: 0`, `cacheScope: "private"`پر سیٹ کرتا ہے۔ یہ نمونہ ٹولز کی تشہیر کرتا ہے
صرف: اس میں resources، prompts، subscriptions یا MRTR تعاملات نافذ نہیں کیے گئے۔
MRTR کے لیے، صریح state handles، فائل سسٹم کی علیحدگی، اور فی درخواست لاگنگ سے متعلق
رہنمائی کے لیے دیکھیں [ماڈیول کی چیک لسٹ](../../README.md#secure-the-current-request-model).

### پرانے نوٹس

[Roots، Sampling، Logging اور DCR منسوخ شدہ ہیں، ختم نہیں کیے گئے](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
اختیاری DCR helper رجسٹریشن کے طریقوں کا موازنہ کرتا ہے؛ یہ
پرانے MCP protocol کی فراہمی فعال نہیں کرتا۔ نئے clients کے لیے CIMD یا پیشگی رجسٹریشن کو ترجیح دیں۔

## حوالہ جات

- [MCP authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP سیکیورٹی کے بہترین طریقے](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 کی authorization گائیڈ](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document کا مسودہ](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## اعتراف

ساتھ ساتھ تدریس کا یہ طریقہ متاثر تھا
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)سے۔ یہ
نمونہ ایک اصل، فراہم کنندہ سے غیر وابستہ نفاذ ہے، جو اس نصاب کے لیے سرکاری
MCP TypeScript SDK v2 کے ساتھ بنایا گیا ہے۔

## آپ نے کیا سیکھا

مقامی سرور ہر درخواست پر ٹوکن کی توثیق کرتا ہے اور لازمی قرار دیتا ہے `tool:greet`
کے لیے `greet`۔ CIMD اور DCR کلائنٹ کی شناخت یا رجسٹریشن کے طریقے ہیں؛ ان میں سے کوئی بھی
resource server کی جانب سے ٹوکن کی توثیق یا authorization کی جگہ نہیں لیتا۔

## اپنا سفر جاری رکھیں

**پچھلا:** [سیکیورٹی کا سبق](../../README.md) اور
[OAuth کا سبق](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**اگلا:** [Microsoft Entra سیکیورٹی](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
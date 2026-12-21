# CIMD ခွင့်ပြုချက်နမူနာ

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**ရွေးချယ်နိုင်သော အဆင့်မြင့်လက်တွေ့ခန်း။ ခန့်မှန်းကြာချိန်:** မိနစ် ၆၀–၁၂၀၊ စတင်ပြင်ဆင်ချိန်
ဒေါင်းလုဒ်လုပ်ခြင်း၊ provider ပြင်ဆင်သတ်မှတ်ခြင်းနှင့် cloud အရင်းအမြစ်များ စီမံပေးခြင်းတို့ မပါဝင်ပါ။ ဤအရာများကို အရင်ပြီးအောင်လုပ်ပါ-
[လုံခြုံရေးသင်ခန်းစာ](../../README.md), [ရိုးရှင်းသော အထောက်အထားစိစစ်ခြင်း](../../../03-GettingStarted/11-simple-auth/README.md),
နှင့် [OAuth သင်ခန်းစာ](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) ။
ဤလက်တွေ့ခန်းအတွက် တွဲဖက်အသုံးပြုနိုင်သော ပြင်ပ authorization provider နှင့် အများသုံး
HTTPS endpoint လိုအပ်သည်။ ဒေသတွင်းစမ်းသပ်မှုများတွင် မလိုအပ်ပါ။
အဆင့်မြင့်ဝေါဟာရများ [အဆင့်မြင့်ဝေါဟာရများ](../../README.md#terms-for-the-advanced-references)
တွင် JWT၊ PKCE နှင့် သက်ဆိုင်ရာ authorization သဘောတရားများကို သတ်မှတ်ဖော်ပြထားသည်။

ဤ TypeScript နမူနာတွင် OAuth client က ကာကွယ်ထားသော MCP server ကို မဝင်ရောက်မီ အထောက်အထားတစ်ခုကို ရယူနိုင်သည့် နည်းလမ်းနှစ်မျိုးကို နှိုင်းယှဉ်ထားသည်
။

- **Client ID Metadata Documents (CIMD)** သည် တည်ငြိမ်သော HTTPS URL ကို
  `client_id`အဖြစ် အသုံးပြုသည်။ ဤနည်းလမ်းသည် ကြိုတင်ရှိပြီးသား ဆက်ဆံရေးမရှိသော client များနှင့် authorization
  server များအတွက် ဦးစားပေးသုံးသင့်သော နည်းလမ်းဖြစ်သည်။
- **Dynamic Client Registration (DCR)** က authorization server ကို
  runtime တွင် ဖတ်မရသော client ID တစ်ခု ထုတ်ပေးရန် တောင်းဆိုသည်။ MCP `2026-07-28` က DCR ကို နောက်ပြန်
  လိုက်ဖက်ညီမှုအတွက်သာ ထားရှိသည်။

ဤနမူနာတွင် တည်ငြိမ်သော MCP TypeScript SDK v2 နှင့် stateless
MCP `2026-07-28` request မော်ဒယ်ကို အသုံးပြုထားသည်။ Auth0 ကဲ့သို့သော ပြင်ပ OAuth 2.1/OpenID
Connect authorization server အတွက် ဒီဇိုင်းထုတ်ထားသည်။ MCP server သည် resource
server ဖြစ်သည်။ ၎င်းသည် access token များကို စစ်ဆေးအတည်ပြုသော်လည်း အသုံးပြုသူများကို အထောက်အထားမစစ်ဆေးသလို token များကိုလည်း ထုတ်မပေးပါ
။

**ပစ်မှတ်:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript server/client/core **2.4.0**, Node adapter **2.1.2**, နှင့် Express
adapter **2.0.2**. Server သည် legacy traffic ကို ငြင်းပယ်သည်။ စမ်းသပ် client များက
အလိုအလျောက် legacy fallback ကို ဖွင့်မည့်အစား revision ကို သတ်မှတ်ထားသည်။ အောက်ပါ
[authorization လိုအပ်ချက်များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
နှင့် [လုံခြုံရေး အကောင်းဆုံးကျင့်ထုံးများ](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## သင်ယူမှု ရည်မှန်းချက်များ

ဤနမူနာကို ပြီးမြောက်ပါက အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်-

- MCP client အသစ်များအတွက် DCR ထက် CIMD ကို အဘယ်ကြောင့် ဦးစားပေးသင့်ကြောင်း ရှင်းပြနိုင်မည်။
- အများသုံး native client အတွက် မှန်ကန်သော CIMD စာရွက်စာတမ်းကို ထုတ်ပြန်နိုင်မည်။
- OAuth discovery နှင့် JWT အတည်ပြုခြင်းအတွက် MCP resource server ကို ပြင်ဆင်သတ်မှတ်နိုင်မည်။
- MCP server နှင့် authorization server တစ်ခုတည်းဖြင့် CIMD နှင့် DCR ကို စမ်းသပ်နိုင်မည်။
- MCP tool အတွင်း OAuth scope တစ်ခုကို အတည်ပြုနိုင်မည်။
- client၊ resource server နှင့်
  authorization server တို့၏ တာဝန်များကို ခွဲခြားသိရှိနိုင်မည်။

## ဖွဲ့စည်းပုံ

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

authorization server က registration နည်းလမ်းကို ရွေးချယ်ပြီး အတည်ပြုသည်။
MCP server သည် အတည်ပြုပြီးသား ရရှိလာသော `client_id` claim ကိုသာ မြင်ရသည်။ path ပါဝင်သည့် HTTPS URL
သည် CIMD identifier ပုံစံရှိသော်လည်း provider က metadata စာရွက်စာတမ်းကို အတည်ပြုခဲ့ကြောင်း သက်သေမပြပါ
။ ဖတ်မရသော ID တစ်ခုရှိရုံဖြင့် DCR ဖြစ်ကြောင်း သက်သေမပြနိုင်ပါ။ Учир нь
ကြိုတင်မှတ်ပုံတင်ထားသော client တစ်ခုလည်း ဖတ်မရသော ID ကို အသုံးပြုနိုင်သည်။ ရွေးချယ်နိုင်သော
`DCR_CLIENT_ID_PREFIX` setting သည် provider အလိုက် ကွဲပြားသည့် နမူနာအညွှန်းကို ပေးသည်။

## မှတ်ပုံတင်ခြင်း ဦးစားပေးအစီအစဉ်

နည်းလမ်းအားလုံးကို ပံ့ပိုးသော MCP client များသည် အောက်ပါအစီအစဉ်အတိုင်း အသုံးပြုသင့်သည်-

1. ကြိုတင်မှတ်ပုံတင်ထားသော client အချက်အလက် ရှိပြီးသားဆိုလျှင် ၎င်းကို အသုံးပြုပါ။
2. authorization server က ကြေညာထားပါက CIMD ကို အသုံးပြုပါ
   `client_id_metadata_document_supported: true`.
3. server က ကြေညာထားပါက DCR ကို နောက်ဆုံးအစားထိုးနည်းလမ်းအဖြစ်သာ အသုံးပြုပါ
   `registration_endpoint`.
4. အထက်ပါနည်းလမ်းများ မရရှိပါက ကြိုတင်မှတ်ပုံတင်ထားသော client အချက်အလက်ကို အသုံးပြုသူထံမှ
   တောင်းခံပါ။

## ပရောဂျက် ဖိုင်ဖွဲ့စည်းပုံ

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

## ကြိုတင်လိုအပ်ချက်များ

- Node.js **26.14.0 LTS** သို့မဟုတ် အသစ်။ script များတွင် `--env-file` နှင့် `--import`.
- OAuth 2.1/OpenID Connect authorization server တစ်ခု လိုအပ်ပြီး အောက်ပါတို့ကို ပံ့ပိုးရမည်-
  - S256 PKCE ပါဝင်သော Authorization code flow။
  - OAuth Protected Resource Metadata နှင့် Resource Indicators။
  - JWT access token များနှင့် JWKS endpoint တစ်ခု။
  - CIMD နှင့်၊ legacy fallback ကို နှိုင်းယှဉ်လိုပါက DCR လည်း။
- MCP Inspector **2.18.0** သို့မဟုတ် အခြားသော ခေတ်မီ MCP `2026-07-28` client တစ်ခု။
- CIMD စာရွက်စာတမ်းအတွက် အများသုံး HTTPS URL တစ်ခု။ ဖွံ့ဖြိုးရေး tunnel တစ်ခုကို
  ဤလက်တွေ့ခန်းအတွက် အသုံးပြုနိုင်သည်။ ထုတ်လုပ်ရေးတွင် တည်ငြိမ်သော domain ကို အသုံးပြုပါ။

## တပ်ဆင်ပြီး စမ်းသပ်ခြင်း

repository ၏ root မှ နမူနာလမ်းညွှန်သို့ ဝင်ပါ-

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShell တွင် `cd 02-Security\samples\cimd-dcr-auth` ကို အသုံးပြုပါ။ ထို့နောက် အောက်ပါတို့ကို လုပ်ဆောင်ပါ-

```bash
npm ci
npm run build
npm test
```

စမ်းသပ်မှုများတွင် ယာယီ local signing key များ၊ loopback test issuer တစ်ခုနှင့်
အသုံးပြုသည့် HTTP application နှင့် JWT verifier တို့ကို အသုံးပြုသည်- `npm start`။ ၎င်းတို့အတွက်
authorization server အကောင့် မလိုအပ်ပါ။ အောင်မြင်ပါက မအောင်မြင်သော စမ်းသပ်မှုမရှိဘဲ ပြီးဆုံးမည်။
စမ်းသပ်မှုများတွင် အောက်ပါတို့ကို စစ်ဆေးသည်-

- CIMD စာရွက်စာတမ်းပုံစံနှင့် URL ကန့်သတ်ချက်များ။
- URL နှင့် ဖတ်မရသော client ID များကို မှန်ကန်စွာ အမျိုးအစားခွဲခြင်း။
- DCR တောင်းဆိုချက်နှင့် တုံ့ပြန်ချက် ကိုင်တွယ်ခြင်း။
- လုံခြုံမှုမရှိသော loopback မဟုတ်သည့် DCR endpoint များကို ငြင်းပယ်ခြင်း။
- JWT လက်မှတ်၊ issuer၊ audience၊ သက်တမ်းကုန်ဆုံးချိန်၊ client ID နှင့် scope တို့ကို အတည်ပြုခြင်း။
- handshake သို့မဟုတ် session header မပါဘဲ အမှန်တကယ် HTTP မှတစ်ဆင့် discovery နှင့် tool နှစ်ခုလုံးကို စမ်းသပ်ခြင်း။
- `resultType`, private cache အညွှန်းများ၊ လိုအပ်သော HTTP header များနှင့် `-32022` အမှားများ။
- Host/Origin စစ်ဆေးမှုများ၊ Bearer parsing၊ token ငြင်းပယ်ခြင်းနှင့် HTTP `403` scope တိုးမြှင့်မှု။
- RFC 8707 ပါဝင်သော S256 authorization-code အပြန်အလှန်ဖလှယ်မှု `resource` နှင့် issuer အလိုက်သတ်မှတ်ထားသော
  အထောက်အထားများကို official SDK client ဖြင့် အသုံးပြုသည်။ fixture သည် အသုံးပြုသူ၏ သဘောတူညီမှုကို အတုယူထားသည်။
  ဤသည် browser မှတစ်ဆင့် အပြန်အလှန်လုပ်ဆောင်ခြင်း သို့မဟုတ် တကယ့် provider ထံ အကောင့်ဝင်ခြင်း စမ်းသပ်မှုမဟုတ်ပါ။
- code အပြန်အလှန်မလုပ်မီ RFC 9207 စစ်ဆေးမှုများ၊ ပါဝင်သော `iss` ကြေညာချက်မရှိဘဲ
  နှင့် ပံ့ပိုးကြောင်း ကြေညာထားသည့်အခါ မရှိသော `iss` တို့ ပါဝင်သည်။
- အခြား authorization server ကို ရွေးချယ်ပြီးနောက် မှတ်ပုံတင်မှုအသစ် ပြုလုပ်ခြင်း။

fixture သည် အများသုံး CIMD URL ကို မရယူသလို production authorization server ကိုလည်း
အကောင်အထည်မဖော်ပါ။ အများသုံး HTTPS စာရွက်စာတမ်း hosting နှင့် သင့် provider ၏ သဘောတူညီမှု၊
CIMD အတည်ပြုခြင်း၊ refresh-token မူဝါဒနှင့် dashboard ပြင်ဆင်မှုတို့ကို
ကိုယ်တိုင် ထပ်မံစစ်ဆေးရန် လိုအပ်သည်။

### Inspector ပေါင်းစည်းစမ်းသပ်မှု

သတ်မှတ်ပါ `INSPECTOR_CLI` ထည့်သွင်းထားသော သို့မဟုတ် source မှ build လုပ်ထားသော Inspector ၏ absolute path
2.18.0 CLI entry point သို့၊ ထို့နောက် အောက်ပါ command ကို လုပ်ဆောင်ပါ-

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

ဤနည်းဖြင့် သီးခြား loopback service များကို စတင်ကာ
`--transport http --protocol-era modern --connect-timeout 15000`ဖြင့် အမှန်တကယ် Inspector ကို လုပ်ဆောင်ပြီး
tool များကို စာရင်းပြုစုကာ၊ အတည်ပြုပြီးသော စမ်းသပ် JWT ဖြင့် tool နှစ်ခုလုံးကို ခေါ်ယူပြီး အားလုံးကို ပိတ်ပစ်သည်။
သိမ်းဆည်းထားသော သင်၏ OAuth အခြေအနေကို အသုံးမပြုပါ။

## Authorization Server ကို ပြင်ဆင်သတ်မှတ်ခြင်း

Provider အလိုက် ထိန်းချုပ်မှုအမည်များ ကွဲပြားနိုင်သည်။ အောက်ပါလုပ်ဆောင်ချက်များကို ပြင်ဆင်သတ်မှတ်ပါ-

1. သင်၏ MCP URL နှင့် အတိအကျကိုက်ညီသော identifier ပါသည့် API သို့မဟုတ် resource server တစ်ခု ဖန်တီးပါ
   အပါအဝင် `/mcp`ဥပမာ `http://127.0.0.1:3001/mcp`.
2. RS256 access token များကို အသုံးပြုပြီး `client_id` သို့မဟုတ် `azp` claim တစ်ခု ပါဝင်စေပါ။
3. ထည့်ပါ `tool:greet` permission သို့မဟုတ် scope။
4. အများသုံး native client များအတွက် S256 PKCE ပါဝင်သော authorization code flow ကို ဖွင့်ပါ။
5. Client ID Metadata Documents ကို ဖွင့်ပါ။
6. နှိုင်းယှဉ်မှုအတွက်သာ Dynamic Client Registration ကို ဖွင့်ပါ။
7. authorization server metadata တွင် အောက်ပါတို့ကို ကြေညာထားကြောင်း သေချာစေပါ-
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` DCR ကို ဖွင့်ထားသည့်အခါ
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` တုံ့ပြန်ချက်များတွင်
     RFC 9207 ပါဝင်သည့်အခါ `iss`

### Auth0 နမူနာ

Auth0 အတွက် Client ID Metadata Document Registration၊ OIDC Dynamic
Application Registration နှင့် Resource Parameter compatibility ကို ဖွင့်ပါ။ API တစ်ခု ဖန်တီးပြီး
၎င်း၏ identifier ကို အတိအကျ MCP URL သတ်မှတ်ကာ `tool:greet` permission ကို ထည့်ပါ။
စမ်းသပ်အသုံးပြုသူနှင့် ပြင်ပ client များကို ထို permission တောင်းခံခွင့်ပြုပါ။

Provider dashboard များနှင့် လုပ်ဆောင်ချက်ရရှိနိုင်မှုသည် အချိန်နှင့်အမျှ ပြောင်းလဲနိုင်သည်။ ဤဆက်တင်များကို
ဤလက်တွေ့ခန်းပြင်ပတွင် အသုံးမပြုမီ provider စာရွက်စာတမ်းကို စစ်ဆေးပါ။

## နမူနာကို ပြင်ဆင်သတ်မှတ်ခြင်း

ဖန်တီးပါ `.env` နမူနာမှ

```powershell
Copy-Item .env.example .env
```

bash နှင့် ကိုက်ညီသော shell များတွင်-

```bash
cp .env.example .env
```

အောက်ပါတန်ဖိုးများကို သတ်မှတ်ပါ-

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

အရေးကြီးသော အသေးစိတ်အချက်များ-

- `AUTHORIZATION_SERVER_ISSUER` အတိအကျ ကိုက်ညီရမည် `issuer` ရှာဖွေတွေ့ရှိထားသော
  authorization server metadata တွင်၊ နောက်ဆုံး slash ပါဝင်ပါက ထိုအတိုင်းပင် ဖြစ်ရမည်။
- `MCP_SERVER_URL` access token audience နှင့် ကိုက်ညီရမည်။
- `CLIENT_METADATA_URL` HTTPS ကို အသုံးပြုရမည်၊ root မဟုတ်သော path ပါဝင်ရမည်၊ ၎င်းသည်
  metadata route ကို ဝန်ဆောင်မှုပေးသည့် အများသုံး URL ဖြစ်ရမည်။ Query string နှင့် fragment များကို
  ပယ်ချသဖြင့် route နှင့် `client_id` တူညီနေမည်။
- `OAUTH_REDIRECT_URIS` သည် comma ဖြင့်ခွဲထားသော ခွင့်ပြုစာရင်းဖြစ်သည်။ ပုံမှန်တန်ဖိုးမှာ MCP
  Inspector loopback callback ဖြစ်သည်။
- `DCR_CLIENT_ID_PREFIX` သည် ရွေးချယ်နိုင်ပြီး provider အပေါ်မူတည်သည်။
  သင့် provider တွင် ယုံကြည်စိတ်ချရသော DCR prefix မရှိပါက ၎င်းကို ဗလာထားပါ။

## CIMD စာရွက်စာတမ်းကို ထုတ်ပြန်ခြင်း

၎င်း၏ အများသုံး HTTPS origin ကို `127.0.0.1:3001`.
သို့ ပို့ဆောင်ပေးမည့် tunnel တစ်ခု စတင်ပါ။ `CLIENT_METADATA_URL` ကို ထို origin နှင့် `/client-metadata.json`ပေါင်း၍ သတ်မှတ်ပြီးနောက် အောက်ပါတို့ကို လုပ်ဆောင်ပါ-

```bash
npm run build
npm start
```

discovery စာရွက်စာတမ်းနှစ်ခုလုံးကို အတည်ပြုပါ-

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

health endpoint သည် `{"status":"ok"}`ကို ပြန်ပေးသည်။ metadata endpoint များသည်
JSON ကို ပြန်ပေးသည်။ client metadata ရှိ `client_id` နှင့် protected resource metadata ရှိ resource identifier
တို့ကို သင်ပြင်ဆင်ထားသော URL များနှင့် နှိုင်းယှဉ်စစ်ဆေးပါ။

အများသုံး HTTPS metadata URL မှ ပြန်ပေးသော `client_id` သည် ထို URL နှင့် byte တစ်လုံးချင်းစီ အတိအကျတူညီရမည်။
authorization server သည် token မထုတ်ပေးမီ စာရွက်စာတမ်းနှင့်
၎င်း၏ redirect URI ကို အတည်ပြုရမည်။

> [!NOTE]
> လက်တွေ့ခန်းကို ရိုးရှင်းစေရန် နမူနာတွင် client စာရွက်စာတမ်းနှင့် MCP resource server ကို process တစ်ခုတည်းတွင် တင်ထားသည်။
> Production တွင် MCP client သည် ၎င်း၏ CIMD စာရွက်စာတမ်းကို resource server နှင့် သီးခြားစီ ပိုင်ဆိုင်ပြီး တင်ထားရမည်။
> ။

## CIMD နှင့် DCR ကို နှိုင်းယှဉ်ခြင်း

MCP Inspector ကို စတင်ပါ-

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Streamable HTTP ကို အသုံးပြုပြီး `http://127.0.0.1:3001/mcp`.
နှင့် ချိတ်ဆက်ပါ။ **ခေတ်မီ** protocol mode တွင် Inspector 2.18.0 ကို အသုံးပြုပါ။ အလိုအလျောက်
legacy fallback ကို မရွေးပါနှင့်။ Registry တွင် 2.18.0 ကို မထုတ်ပြန်ရသေးပါက
[တရားဝင် release source](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
ကို အသုံးပြုပါ။ အဟောင်း Inspector ကို အစားထိုးမသုံးပါနှင့်။

### CIMD (ဦးစားပေး)

1. အများသုံး `CLIENT_METADATA_URL` ကို OAuth Client ID အဖြစ် ထည့်ပါ။
2. တောင်းဆိုပါ `tool:greet` နှင့် သင့် provider က လိုအပ်သော identity scope များကိုပါ။
3. အကောင့်ဝင်ခြင်းနှင့် သဘောတူညီခြင်းကို ပြီးမြောက်အောင်လုပ်ပါ။
4. ကို ခေါ်ပါ `registration-info`။ ၎င်းက `mechanism: "cimd"`.
5. ကို ခေါ်ပါ `greet` နှင့် `{"name":"Ada"}`။ `tool:greet`ဖြင့် ၎င်း၏ စာသားရလဒ်မှာ
   `Hello, Ada.` ဖြစ်သည်။ ထို scope မပါလျှင် server က တောင်းဆိုမှုကို challenge ပြန်လုပ်မည်။

### DCR (လိုက်ဖက်ညီမှုအတွက် အစားထိုးနည်းလမ်း)

1. Inspector ၏ သိမ်းဆည်းထားသော OAuth အခြေအနေကို ရှင်းလင်းပါ။
2. Inspector က ကြေညာထားသော
   `registration_endpoint`.
3. ကို အသုံးပြုနိုင်ရန် OAuth Client ID ကို ဗလာထားပါ။
4. အကောင့်ဝင်ခြင်းနှင့် သဘောတူညီခြင်းကို ပြီးမြောက်အောင်လုပ်ပါ။ `registration-info`.
5. ကို ခေါ်ပါ `DCR_CLIENT_ID_PREFIX` သည် provider က ထုတ်ပေးသော ID များနှင့် ကိုက်ညီပါက tool က
   ကို ပြသမည် `mechanism: "dcr"`ဖြစ်သည်။ မဟုတ်ပါက မှန်ကန်စွာ
   `opaque-client-id`.

ကို ပြသမည်။

```bash
npm run build
npm run register:dcr
```

မှတ်ပုံတင်ရန် တောင်းဆိုချက်ကို တိုက်ရိုက်ပြသနိုင်သည်-
အကူအညီပေးသည့် script သည် ပြန်ရလာသော client ID ကိုသာ ပြသပြီး client secret ကို မည်သည့်အခါမျှ မပြသပါ။

## ပြန်ရလာသော secret များကို အရေးကြီးသော အချက်အလက်အဖြစ် သဘောထားပြီး သင့်လျော်သော secret store တွင် သိမ်းဆည်းပါ။

- **ပြဿနာဖြေရှင်းခြင်း:** ပတ်ဝန်းကျင် variable ပျောက်နေသည် `.env` ကို စစ်ဆေးပါ `.env.example` နှင့်
  နှိုင်းယှဉ်ပြီး server ကို ပြန်စတင်ပါ။ အကူအညီတောင်းသည့်အခါ token သို့မဟုတ် secret များကို မမျှဝေပါနှင့်။
- **Issuer သို့မဟုတ် audience မကိုက်ညီခြင်း:** ပြင်ဆင်သတ်မှတ်ထားသော issuer ကို
  နောက်ဆုံး slash အပါအဝင် provider metadata နှင့် အတိအကျ နှိုင်းယှဉ်ပါ။ Token audience
  သည် `MCP_SERVER_URL`နှင့် ကိုက်ညီရမည်၊ `/mcp`.
- **scope အလုံအလောက်မရှိခြင်း:** ကို တောင်းခံပါ `tool:greet` provider ထံမှ ရယူပြီး
  အသစ်သော token ရယူပြီးမှ `greet`.
- **CIMD ကို မရယူနိုင်ခြင်း:** အများသုံး HTTPS metadata URL သည်
  provider ထံမှ ရရှိသော URL နှင့် အတိအကျတူညီပြီး ၎င်းထံမှ `client_id`.
  ဝင်ရောက်ကြည့်ရှုနိုင်ကြောင်း အတည်ပြုပါ။ Provider ပံ့ပိုးမှုနှင့် သဘောတူညီမှုဆက်တင်များသည် ကွဲပြားနိုင်သည်။
- **Inspector package မရရှိနိုင်ခြင်း:** အထက်တွင် ချိတ်ဆက်ထားသော တရားဝင် source release ကို အသုံးပြုပါ
  ။ ဒေသတွင်း test suite အတွက် Inspector မလိုအပ်ပါ။

ပြီးသွားသောအခါ Ctrl+C ဖြင့် server ကို ရပ်ပြီး development tunnel ကိုလည်း ပိတ်ပါ။

## Tools

| Tool | လိုအပ်သော scope | ရည်ရွယ်ချက် |
| --- | --- | --- |
| `registration-info` | အတည်ပြုပြီးသော client | client ID အမျိုးအစားကို အစီရင်ခံရန် |
| `greet` | `tool:greet` | tool တစ်ခုချင်းစီအလိုက် authorization ကို ပြသရန် |

## လုံခြုံရေး မှတ်ချက်များ

- authorization server ၏ JWKS endpoint မှတစ်ဆင့် JWT လက်မှတ်များကို အတည်ပြုပါ။
- issuer နှင့် audience တို့ အတိအကျကိုက်ညီရန် လိုအပ်စေပါ။
- သက်တမ်းကုန်ဆုံးချိန်နှင့် client ID claim များ လိုအပ်စေပါ။
- အခြား resource အတွက် ထုတ်ပေးထားသော token ကို မည်သည့်အခါမျှ လက်မခံပါနှင့်။
- MCP token ကို downstream API သို့ မည်သည့်အခါမျှ လွှဲပို့မသုံးပါနှင့်။
- DCR အထောက်အထားများကို ၎င်းတို့ကို ဖန်တီးပေးခဲ့သော issuer နှင့် ချိတ်ဆက်ထားပါ။
- token နှင့် registration များကို issuer အလိုက် သော့သတ်မှတ်ပါ။ ပြောင်းလဲသည့်အခါ
  authorization server များကို ပြန်လည်မှတ်ပုံတင်ပါ။ code တစ်ခုကို အပြန်အလှန်ဖလှယ်မီ လမ်းညွှန်မလုပ်ခင် မှတ်တမ်းတင်ထားသော issuer နှင့်အတူ ပါဝင်နေသည့်
  `iss` တန်ဖိုးမှန်သမျှကို အတိအကျ နှိုင်းယှဉ်ပါ၊ ၎င်းကို
  ကြေညာထားခြင်းမရှိလျှင်တောင်။ ပျောက်နေသော `iss` ကို metadata တွင် ပံ့ပိုးကြောင်း ကြေညာထားပါက ငြင်းပယ်ပါ။
- CIMD ပြန်ညွှန်း URI များကို အတိအကျ ကိုက်ညီမှုဖြင့် အတည်ပြုပါ။
- ခွင့်ပြုချက်ပေးသည့်ဆာဗာက CIMD URL များကို ရယူသည့်အခါ SSRF ကာကွယ်မှုများကို အသုံးပြုပါ။
- OAuth အတွက် ဖြေရှင်းထားသောလိပ်စာနှင့် ပြန်ညွှန်းမှုဆိုင်ရာ မူဝါဒကို ကျင့်သုံးပါ/CIMD ရယူမှုများကို ကန့်သတ်ထားပြီး
  တုံ့ပြန်မှုအရွယ်အစားများ၊/အချိန်ကုန်ဆုံးကန့်သတ်ချက်များနှင့် ကန့်သတ်ထားသော ကွန်ရက်အပြင်ထွက်မှုတို့ကို သတ်မှတ်ပါ။ ဤ local lab သည်
  သတ်မှတ်ထားသော endpoint scheme များနှင့် ထုတ်ပေးသူ၏ အထောက်အထားကို စစ်ဆေးသည်၊ ယေဘုယျရည်ရွယ်ချက်သုံး SSRF
  အများပြည်သူသုံး မည်သည့် metadata မဆိုအတွက် မူဝါဒကို စစ်ဆေးခြင်းမဟုတ်ပါ။
- loopback ပြင်ပရှိ ခွင့်ပြုချက်နှင့် metadata endpoint များအတွက် HTTPS ကို အသုံးပြုပါ
  ဖွံ့ဖြိုးရေးအတွက်။
- ပံ့ပိုးပေးသူက ယုံကြည်စိတ်ချရသော အမှတ်အသားသတ်မှတ်ပုံကို မှတ်တမ်းတင်ထားခြင်းမရှိလျှင် အတိအကျမမြင်ရသော client ID မှ DCR ကို
  ယုံကြည်စိတ်ချရသော အမှတ်အသားသတ်မှတ်ပုံဟု မယူဆပါနှင့်။

## လက်ရှိ wire အပြုအမူ

တောင်းဆိုမှုတိုင်းတွင် သတ်မှတ်ထားသော ပရိုတိုကောဗားရှင်း၊ client အချက်အလက်နှင့် စွမ်းဆောင်ရည်များ ပါဝင်သည်
တွင် `_meta`. HTTP တွင်လည်း ထပ်မံလိုအပ်သည် `MCP-Protocol-Version`, `Mcp-Method`,
နှင့် `Mcp-Name` အတွက် `tools/call`။ SDK သည် ဤအကွက်များကို ဖြည့်စွက်ပြီး အတည်ပြုပေးသည်။
အသုံးပြုပါ `server/discover`၊ မဟုတ်ဘဲ `initialize`; GET နှင့် DELETE တို့က `405`.
ဆာဗာသည် `Host` နှင့် ရှိပါက `Origin`ကို အတည်ပြုပြီး JWT တစ်ခုစီကို စစ်ဆေးကာ
လိုအပ်သည့်အခါ အသုံးမပြုမီ `greet` ကို `403 insufficient_scope` ဖြင့် စိန်ခေါ်သည်။
`registration-info` အတည်ပြုပြီးသော token တွင် မပါရှိသော်လည်း အလုပ်လုပ်နေဆဲဖြစ်သည် `tool:greet`.

SDK သည် ထုတ်ပေးပြီး `resultType: "complete"` cache လုပ်နိုင်သော discovery/စာရင်း
ရလဒ်များကို မူလသတ်မှတ်ချက်အဖြစ် `ttlMs: 0`, `cacheScope: "private"`။ ဤနမူနာတွင် tools များကိုသာ ကြော်ငြာထားသည်
resources၊ prompts၊ subscriptions သို့မဟုတ် MRTR အပြန်အလှန်လုပ်ဆောင်မှုများကို အကောင်အထည်ဖော်ထားခြင်းမရှိပါ။
MRTR အတွက် ရှင်းလင်းစွာသတ်မှတ်ထားသော state handle များ၊ ဖိုင်စနစ်ခွဲထားမှုနှင့် တောင်းဆိုမှုတစ်ခုချင်းစီအလိုက် မှတ်တမ်းတင်ခြင်းဆိုင်ရာ
လမ်းညွှန်ချက်များကို ကြည့်ရန် [module စစ်ဆေးရန်စာရင်း](../../README.md#secure-the-current-request-model).

### မူဟောင်းဆိုင်ရာ မှတ်စုများ

[Roots၊ Sampling၊ Logging နှင့် DCR တို့ကို ဖယ်ရှားခြင်းမဟုတ်ဘဲ ရပ်ဆိုင်းထားသည်](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
ရွေးချယ်နိုင်သော DCR အကူအညီက မှတ်ပုံတင်ခြင်းနည်းလမ်းများကို နှိုင်းယှဉ်ပေးသည်၊ ၎င်းက
မူဟောင်း MCP ပရိုတိုကောကို ဝန်ဆောင်မှုပေးခြင်းအား ဖွင့်ပေးခြင်းမဟုတ်ပါ။ client အသစ်များအတွက် CIMD သို့မဟုတ် ကြိုတင်မှတ်ပုံတင်ခြင်းကို ဦးစားပေးပါ။

## ကိုးကားချက်များ

- [MCP ခွင့်ပြုချက်ပေးခြင်းဆိုင်ရာ သတ်မှတ်ချက်](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP client မှတ်ပုံတင်ခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP လုံခြုံရေးဆိုင်ရာ အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 ခွင့်ပြုချက်ပေးခြင်းလမ်းညွှန်](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document မူကြမ်း](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## ကျေးဇူးတင်လွှာ

ဘေးချင်းယှဉ် သင်ကြားရေးနည်းလမ်းကို အောက်ပါတို့ထံမှ စိတ်ကူးရယူထားသည်
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). ဤ
နမူနာသည် တရားဝင် MCP TypeScript SDK v2 ကို အသုံးပြု၍ ဤသင်ရိုးအတွက် ဖန်တီးထားသော မူရင်း၊ ပံ့ပိုးသူမရွေး အကောင်အထည်ဖော်မှုတစ်ခုဖြစ်သည်။
ဖြစ်သည်။

## သင်သင်ယူခဲ့သည့်အရာများ

local ဆာဗာသည် တောင်းဆိုမှုတိုင်းတွင် token များကို အတည်ပြုပြီး `tool:greet`
အတွက် `greet`လိုအပ်သည်။ CIMD နှင့် DCR တို့သည် client တစ်ခုကို သတ်မှတ်ရန် သို့မဟုတ် မှတ်ပုံတင်ရန် နည်းလမ်းများဖြစ်ပြီး ၎င်းတို့ထဲမှ မည်သည့်နည်းလမ်းမျှ
resource server က token များကို အတည်ပြုခြင်း သို့မဟုတ် ခွင့်ပြုချက်ပေးခြင်းကို အစားမထိုးပါ။

## သင်၏ခရီးကို ဆက်လက်ပါ

**ယခင်:** [လုံခြုံရေးသင်ခန်းစာ](../../README.md) နှင့်
[OAuth သင်ခန်းစာ](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**နောက်တစ်ခု:** [Microsoft Entra လုံခြုံရေး](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
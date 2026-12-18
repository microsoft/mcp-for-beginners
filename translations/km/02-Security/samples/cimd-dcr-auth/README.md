# គំរូការអនុញ្ញាត CIMD

មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**មន្ទីរពិសោធន៍កម្រិតខ្ពស់ជាជម្រើស។ រយៈពេលប៉ាន់ស្មាន:** ៦០–១២០ នាទី ដោយមិនរាប់បញ្ចូលការរៀបចំ
ការទាញយក ការកំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវា និងការរៀបចំធនធាន cloud។ សូមបញ្ចប់
[មេរៀនសុវត្ថិភាព](../../README.md), [ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណសាមញ្ញ](../../../03-GettingStarted/11-simple-auth/README.md),
និង [មេរៀន OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) ជាមុនសិន។
មន្ទីរពិសោធន៍នេះត្រូវការអ្នកផ្តល់សេវាការអនុញ្ញាតខាងក្រៅដែលឆបគ្នា និងចំណុចបញ្ចប់
HTTPS សាធារណៈ; ការធ្វើតេស្តក្នុងតំបន់មិនត្រូវការទេ។
ពាក្យ [កម្រិតខ្ពស់](../../README.md#terms-for-the-advanced-references)
ពន្យល់អំពី JWT, PKCE និងគោលគំនិតពាក់ព័ន្ធនឹងការអនុញ្ញាត។

គំរូ TypeScript នេះប្រៀបធៀបវិធីពីរដែលកម្មវិធី OAuth client អាចប្រើដើម្បីទទួលបានអត្តសញ្ញាណ
មុនពេលចូលប្រើម៉ាស៊ីនមេ MCP ដែលបានការពារ៖

- **ឯកសារមេតាទិន្នន័យលេខសម្គាល់ Client (CIMD)** ប្រើ URL HTTPS ថេរជា
  `client_id`។ នេះជាយន្តការដែលបានណែនាំសម្រាប់ client និងម៉ាស៊ីនមេ
  ការអនុញ្ញាតដែលមិនមានទំនាក់ទំនងពីមុន។
- **ការចុះឈ្មោះ Client ថាមវន្ត (DCR)** ស្នើឱ្យម៉ាស៊ីនមេការអនុញ្ញាតបង្កើត
  លេខសម្គាល់ client ដែលមិនបង្ហាញអត្ថន័យនៅពេលដំណើរការ។ MCP `2026-07-28` រក្សា DCR តែសម្រាប់
  ភាពឆបគ្នាថយក្រោយប៉ុណ្ណោះ។

គំរូនេះប្រើ MCP TypeScript SDK v2 ដែលមានស្ថេរភាព និង
MCP `2026-07-28` គំរូសំណើគ្មានស្ថានភាព។ វាត្រូវបានរចនាឡើងសម្រាប់ម៉ាស៊ីនមេអនុញ្ញាត OAuth 2.1 ខាងក្រៅ/OpenID
Connect ដូចជា Auth0។ ម៉ាស៊ីនមេ MCP ជាម៉ាស៊ីនមេធនធាន៖ វាផ្ទៀងផ្ទាត់ access token ប៉ុន្តែមិនផ្ទៀងផ្ទាត់អត្តសញ្ញាណអ្នកប្រើ ឬចេញ
token ទេ។
។

**គោលដៅ:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
ម៉ាស៊ីនមេ TypeScript/client/ស្នូល **2.4.0**, អាដាប់ទ័រ Node **2.1.2**, និងអាដាប់ទ័រ
Express **2.0.2**. ម៉ាស៊ីនមេបដិសេធចរាចរណ៍ចាស់; client សម្រាប់ការធ្វើតេស្តកំណត់
កំណែពិធីការ ជំនួសឱ្យការបើកការប្ដូរទៅប្រើកំណែចាស់ដោយស្វ័យប្រវត្តិ។ អនុវត្តតាម
[តម្រូវការការអនុញ្ញាត](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
និង [ការអនុវត្តល្អបំផុតផ្នែកសុវត្ថិភាព](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## គោលបំណងសិក្សា

បន្ទាប់ពីបញ្ចប់គំរូនេះ អ្នកនឹងអាច៖

- ពន្យល់ថាហេតុអ្វីបានជា CIMD ត្រូវបានណែនាំជាង DCR សម្រាប់ MCP client ថ្មី។
- បោះពុម្ពផ្សាយឯកសារ CIMD ត្រឹមត្រូវសម្រាប់ client native សាធារណៈ។
- កំណត់រចនាសម្ព័ន្ធម៉ាស៊ីនមេធនធាន MCP សម្រាប់ការរកឃើញ OAuth និងការផ្ទៀងផ្ទាត់ JWT។
- សាកល្បង CIMD និង DCR ជាមួយម៉ាស៊ីនមេ MCP និងម៉ាស៊ីនមេការអនុញ្ញាតដូចគ្នា។
- អនុវត្ត OAuth scope នៅក្នុងឧបករណ៍ MCP។
- សម្គាល់ថាការទទួលខុសត្រូវណាខ្លះជារបស់ client ម៉ាស៊ីនមេធនធាន និង
  ម៉ាស៊ីនមេការអនុញ្ញាត។

## ស្ថាបត្យកម្ម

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

ម៉ាស៊ីនមេការអនុញ្ញាតជ្រើសរើស និងផ្ទៀងផ្ទាត់យន្តការចុះឈ្មោះ។
ម៉ាស៊ីនមេ MCP មើលឃើញតែ claim ដែលបានផ្ទៀងផ្ទាត់ `client_id` ដែលទទួលបានប៉ុណ្ណោះ។ URL HTTPS
ដែលមាន path គឺមានទម្រង់ជាអត្តសញ្ញាណ CIMD; វាមិនបញ្ជាក់ថាអ្នកផ្តល់សេវា
បានផ្ទៀងផ្ទាត់ឯកសារមេតាទិន្នន័យទេ។ លេខសម្គាល់មិនបង្ហាញអត្ថន័យមិនគ្រប់គ្រាន់ដើម្បីបញ្ជាក់ DCR ទេ ព្រោះ client ដែលបានចុះឈ្មោះជាមុនក៏អាចប្រើលេខសម្គាល់បែបនេះបានដែរ; ការកំណត់
ជាជម្រើស
`DCR_CLIENT_ID_PREFIX` ផ្តល់ព័ត៌មានណែនាំសម្រាប់ការបង្ហាញសាកល្បងជាក់លាក់តាមអ្នកផ្តល់សេវា។

## លំដាប់អាទិភាពនៃការចុះឈ្មោះ

MCP client ដែលគាំទ្រគ្រប់យន្តការទាំងអស់ គួរប្រើលំដាប់នេះ៖

1. ប្រើព័ត៌មាន client ដែលបានចុះឈ្មោះជាមុន ប្រសិនបើមានរួចហើយ។
2. ប្រើ CIMD នៅពេលម៉ាស៊ីនមេការអនុញ្ញាតប្រកាស
   `client_id_metadata_document_supported: true`.
3. ប្រើ DCR ជាជម្រើសបម្រុងតែពេលម៉ាស៊ីនមេប្រកាស
   `registration_endpoint`.
4. ស្នើអ្នកប្រើឱ្យផ្តល់ព័ត៌មាន client ដែលបានចុះឈ្មោះជាមុន នៅពេលគ្មានជម្រើសខាងលើណាមួយ
   អាចប្រើបាន។

## ប្លង់គម្រោង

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

## តម្រូវការជាមុន

- Node.js **26.14.0 LTS** ឬថ្មីជាងនេះ។ ស្គ្រីបប្រើ `--env-file` និង `--import`.
- ម៉ាស៊ីនមេអនុញ្ញាត OAuth 2.1/OpenID Connect ដែលគាំទ្រ៖
  - លំហូរ Authorization Code ជាមួយ S256 PKCE។
  - OAuth Protected Resource Metadata និង Resource Indicators។
  - access token ជា JWT និងចំណុចបញ្ចប់ JWKS។
  - CIMD និង DCR ប្រសិនបើអ្នកចង់ប្រៀបធៀបជម្រើសបម្រុងចាស់។
- MCP Inspector **2.18.0** ឬ MCP client ទំនើបផ្សេងទៀតដែលបានបញ្ជាក់ច្បាស់ថាជា `2026-07-28` ទំនើប។
- URL HTTPS សាធារណៈសម្រាប់ឯកសារ CIMD។ Tunnel សម្រាប់អភិវឌ្ឍន៍គឺសមស្រប
  សម្រាប់មន្ទីរពិសោធន៍; ប្រើ domain ថេរនៅក្នុងផលិតកម្ម។

## ដំឡើង និងសាកល្បង

ពីថត root របស់ឃ្លាំងកូដ ចូលទៅកាន់ថតគំរូ៖

```bash
cd 02-Security/samples/cimd-dcr-auth
```

នៅក្នុង PowerShell សូមប្រើ `cd 02-Security\samples\cimd-dcr-auth` ជំនួសវិញ។ បន្ទាប់មកដំណើរការ៖

```bash
npm ci
npm run build
npm test
```

ការធ្វើតេស្តប្រើកូនសោចុះហត្ថលេខាក្នុងតំបន់បង្កើតឡើងបណ្ដោះអាសន្ន អ្នកចេញ token សម្រាប់ការធ្វើតេស្តតាម loopback និង
កម្មវិធី HTTP ដូចគ្នា ព្រមទាំងកម្មវិធីផ្ទៀងផ្ទាត់ JWT ដែលប្រើដោយ `npm start`។ ពួកវាមិនត្រូវការគណនីម៉ាស៊ីនមេ
ការអនុញ្ញាតទេ។ ការដំណើរការជោគជ័យនឹងបិទដោយគ្មានការធ្វើតេស្តបរាជ័យ។
ការធ្វើតេស្តគ្របដណ្តប់លើ៖

- ទម្រង់ឯកសារ CIMD និងលក្ខខណ្ឌកំណត់ URL។
- ការចាត់ថ្នាក់ URL និងលេខសម្គាល់ client ដែលមិនបង្ហាញអត្ថន័យឱ្យបានត្រឹមត្រូវ។
- ការគ្រប់គ្រងសំណើ និងការឆ្លើយតប DCR។
- ការបដិសេធចំណុចបញ្ចប់ DCR ដែលមិនមានសុវត្ថិភាព និងមិនមែន loopback។
- ការផ្ទៀងផ្ទាត់ហត្ថលេខា JWT, issuer, audience, expiry, client ID និង scope។
- ការរកឃើញ និងឧបករណ៍ទាំងពីរតាម HTTP ពិត ដោយគ្មានក្បាល handshake ឬ session។
- `resultType`, សញ្ញាណែនាំឃ្លាំងសម្ងាត់ឯកជន ក្បាល HTTP ដែលតម្រូវ និង `-32022` កំហុស។
- ការត្រួតពិនិត្យ Host/និង Origin ការវិភាគ Bearer token ការបដិសេធ token និងជំហាន HTTP `403` សម្រាប់ scope។
- ការប្ដូរ authorization code ជាមួយ S256 តាម RFC 8707 `resource` និងព័ត៌មានសម្គាល់ដែលកំណត់តាម issuer
  ដោយប្រើ SDK client ផ្លូវការ។ ឧបករណ៍សាកល្បងក្លែងធ្វើការយល់ព្រមពីអ្នកប្រើ;
  នេះមិនមែនជាការធ្វើតេស្តចូលប្រើតាម browser អន្តរកម្ម ឬចូលគណនីអ្នកផ្តល់សេវាពិតទេ។
- ការត្រួតពិនិត្យ RFC 9207 មុនប្ដូរ code រួមទាំងករណីមាន `iss` ដោយគ្មាន
  ការប្រកាស និងករណីខ្វះ `iss` នៅពេលមានការប្រកាសថាគាំទ្រ។
- ការចុះឈ្មោះថ្មីបន្ទាប់ពីជ្រើសរើសម៉ាស៊ីនមេការអនុញ្ញាតផ្សេង។

ឧបករណ៍សាកល្បងមិនទាញយក URL CIMD សាធារណៈ ឬអនុវត្តម៉ាស៊ីនមេ
ការអនុញ្ញាតសម្រាប់ផលិតកម្មទេ។ ការបង្ហោះឯកសារតាម HTTPS សាធារណៈ និងការកំណត់ consent របស់អ្នកផ្តល់សេវា
ការផ្ទៀងផ្ទាត់ CIMD គោលការណ៍ refresh token និងការកំណត់ dashboard នៅតែត្រូវការ
ការផ្ទៀងផ្ទាត់ដោយដៃ។

### ការរួមបញ្ចូល Inspector

កំណត់ `INSPECTOR_CLI` ទៅជាផ្លូវដាច់ខាតនៃចំណុចចូល CLI របស់ Inspector ដែលបានដំឡើង ឬ build ពី source
កំណែ 2.18.0 បន្ទាប់មកដំណើរការ៖

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

វាចាប់ផ្តើមសេវា loopback ដាច់ដោយឡែក ដំណើរការ Inspector ពិតប្រាកដជាមួយ
`--transport http --protocol-era modern --connect-timeout 15000`, រាយបញ្ជី
ឧបករណ៍ ហៅឧបករណ៍ទាំងពីរដោយប្រើ JWT សាកល្បងដែលបានផ្ទៀងផ្ទាត់ ហើយបិទដំណើរការទាំងអស់។
វាមិនប្រើស្ថានភាព OAuth ដែលអ្នកបានរក្សាទុកទេ។

## កំណត់រចនាសម្ព័ន្ធម៉ាស៊ីនមេការអនុញ្ញាត

ឈ្មោះបញ្ជាផ្សេងៗគ្នាតាមអ្នកផ្តល់សេវា។ កំណត់សមត្ថភាពទាំងនេះ៖

1. បង្កើត API ឬម៉ាស៊ីនមេធនធានដែលអត្តសញ្ញាណរបស់វាត្រូវគ្នាទាំងស្រុងនឹង MCP
   URL រួមទាំង `/mcp`ឧទាហរណ៍ `http://127.0.0.1:3001/mcp`.
2. ប្រើ access token RS256 ហើយបញ្ចូល claim `client_id` ឬ `azp` ។
3. បន្ថែម `tool:greet` permission ឬ scope។
4. បើកលំហូរ Authorization Code ជាមួយ S256 PKCE សម្រាប់ client native សាធារណៈ។
5. បើក Client ID Metadata Documents។
6. សម្រាប់ការប្រៀបធៀបតែប៉ុណ្ណោះ សូមបើក Dynamic Client Registration។
7. ធានាថាមេតាទិន្នន័យរបស់ម៉ាស៊ីនមេការអនុញ្ញាតប្រកាសថាគាំទ្រ៖
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` នៅពេលបើក DCR
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` នៅពេលការឆ្លើយតប
     រួមបញ្ចូល RFC 9207 `iss`

### ឧទាហរណ៍ Auth0

សម្រាប់ Auth0 សូមបើក Client ID Metadata Document Registration, OIDC Dynamic
Application Registration និងភាពឆបគ្នាជាមួយ Resource Parameter។ បង្កើត API
ដែលមានអត្តសញ្ញាណជាអាសយដ្ឋាន MCP ពិតប្រាកដ ហើយបន្ថែម `tool:greet` permission។
អនុញ្ញាតឱ្យអ្នកប្រើសាកល្បង និង client ភាគីទីបីស្នើ permission នោះ។

ផ្ទាំងគ្រប់គ្រងអ្នកផ្តល់សេវា និងភាពអាចប្រើបាននៃមុខងារអាចផ្លាស់ប្តូរតាមពេលវេលា។ សូមពិនិត្យ
ឯកសាររបស់អ្នកផ្តល់សេវា មុនប្រើការកំណត់ទាំងនេះក្រៅពីមន្ទីរពិសោធន៍នេះ។

## កំណត់រចនាសម្ព័ន្ធគំរូ

បង្កើត `.env` ពីឧទាហរណ៍៖

```powershell
Copy-Item .env.example .env
```

នៅលើ shell ដែលឆបគ្នាជាមួយ bash៖

```bash
cp .env.example .env
```

កំណត់តម្លៃទាំងនេះ៖

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

ចំណុចសំខាន់ៗ៖

- `AUTHORIZATION_SERVER_ISSUER` ត្រូវតែត្រូវគ្នាពិតប្រាកដនឹង `issuer` នៅក្នុងមេតាទិន្នន័យម៉ាស៊ីនមេការអនុញ្ញាតដែលបានរកឃើញ
  រួមទាំងសញ្ញា slash នៅខាងចុង ប្រសិនបើមាន។
- `MCP_SERVER_URL` ត្រូវតែត្រូវគ្នានឹង audience របស់ access token។
- `CLIENT_METADATA_URL` ត្រូវប្រើ HTTPS មាន path ដែលមិនមែនជា root និងជាអាសយដ្ឋាន
  សាធារណៈដែលបម្រើ route មេតាទិន្នន័យ។ ខ្សែអក្សរសំណួរ និង fragment ត្រូវបាន
  បដិសេធ ដើម្បីឱ្យ route និង `client_id` នៅតែដូចគ្នាបេះបិទ។
- `OAUTH_REDIRECT_URIS` ជាបញ្ជីអនុញ្ញាតដែលបំបែកដោយសញ្ញាក្បៀស។ តម្លៃលំនាំដើមគឺ callback loopback របស់
  MCP Inspector។
- `DCR_CLIENT_ID_PREFIX` ជាជម្រើស និងអាស្រ័យលើអ្នកផ្តល់សេវា។ ទុកឱ្យទទេ ប្រសិនបើ
  អ្នកផ្តល់សេវារបស់អ្នកមិនមានបុព្វបទ DCR ដែលអាចទុកចិត្តបាន។

## បោះពុម្ពផ្សាយឯកសារ CIMD

ចាប់ផ្តើម tunnel ដែលបញ្ជូនប្រភព HTTPS សាធារណៈទៅកាន់ `127.0.0.1:3001`.
កំណត់ `CLIENT_METADATA_URL` ឱ្យស្មើនឹងប្រភពនោះ បូកនឹង `/client-metadata.json`, បន្ទាប់មកដំណើរការ៖

```bash
npm run build
npm start
```

ផ្ទៀងផ្ទាត់ឯកសាររកឃើញទាំងពីរ៖

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

ចំណុចបញ្ចប់ health បញ្ជូនត្រឡប់ `{"status":"ok"}`; ចំណុចបញ្ចប់មេតាទិន្នន័យបញ្ជូនត្រឡប់
ជា JSON។ ពិនិត្យ `client_id` នៅក្នុងមេតាទិន្នន័យ client និងអត្តសញ្ញាណធនធាន
នៅក្នុងមេតាទិន្នន័យធនធានដែលបានការពារ ឱ្យត្រូវនឹង URL ដែលអ្នកបានកំណត់។

តម្លៃ `client_id` ដែលបានបញ្ជូនត្រឡប់ដោយ URL មេតាទិន្នន័យ HTTPS សាធារណៈ ត្រូវតែដូចគ្នាបេះបិទតាម byte
នឹង URL នោះ។ ម៉ាស៊ីនមេការអនុញ្ញាតត្រូវផ្ទៀងផ្ទាត់ឯកសារ និង
redirect URI របស់វា មុនពេលចេញ token។

> [!NOTE]
> គំរូនេះបង្ហោះឯកសារ client និងម៉ាស៊ីនមេធនធាន MCP ក្នុងដំណើរការតែមួយ
> ដើម្បីរក្សាមន្ទីរពិសោធន៍ឱ្យសាមញ្ញ។ ក្នុងបរិយាកាសផលិតកម្ម client MCP ជាម្ចាស់ និងបង្ហោះឯកសារ CIMD របស់ខ្លួន
> ដោយឯករាជ្យពីម៉ាស៊ីនមេធនធាន។

## ប្រៀបធៀប CIMD និង DCR

ចាប់ផ្តើម MCP Inspector៖

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

ប្រើ Streamable HTTP ហើយភ្ជាប់ទៅ `http://127.0.0.1:3001/mcp`.
ប្រើ Inspector 2.18.0 ក្នុងរបៀប protocol **ទំនើប** ; កុំជ្រើសការប្ដូរទៅប្រើ
កំណែចាស់ដោយស្វ័យប្រវត្តិ។ ប្រសិនបើ registry មិនទាន់បានផ្សព្វផ្សាយ 2.18.0 សូមប្រើ
[ប្រភពចេញផ្សាយផ្លូវការ](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
ជំនួសឱ្យការប្រើ Inspector ចាស់ជាងនេះ។

### CIMD (ជម្រើសដែលបានណែនាំ)

1. បញ្ចូល `CLIENT_METADATA_URL` សាធារណៈជា OAuth Client ID។
2. ស្នើ `tool:greet` បូកនឹង identity scope ណាមួយដែលអ្នកផ្តល់សេវារបស់អ្នកត្រូវការ។
3. បញ្ចប់ការចូលប្រើ និងការយល់ព្រម។
4. ហៅ `registration-info`។ វាបង្ហាញ `mechanism: "cimd"`.
5. ហៅ `greet` ជាមួយ `{"name":"Ada"}`។ នៅពេលមាន `tool:greet`, លទ្ធផលអត្ថបទរបស់វាគឺ
   `Hello, Ada.` បើគ្មាន scope នោះ ម៉ាស៊ីនមេនឹងស្នើសុំការផ្ទៀងផ្ទាត់សំណើជំនួសវិញ។

### DCR (ជម្រើសបម្រុងសម្រាប់ភាពឆបគ្នា)

1. សម្អាតស្ថានភាព OAuth ដែល Inspector បានរក្សាទុក។
2. ទុក OAuth Client ID ឱ្យទទេ ដើម្បីឱ្យ Inspector អាចប្រើ
   `registration_endpoint`.
3. ដែលបានប្រកាស។ បញ្ចប់ការចូលប្រើ និងការយល់ព្រម។
4. ហៅ `registration-info`.
5. ប្រសិនបើ `DCR_CLIENT_ID_PREFIX` ត្រូវគ្នានឹង ID ដែលអ្នកផ្តល់សេវាបង្កើត ឧបករណ៍
   បង្ហាញ `mechanism: "dcr"`; បើមិនដូច្នោះទេ វាបង្ហាញយ៉ាងត្រឹមត្រូវថា
   `opaque-client-id`.

អ្នកក៏អាចបង្ហាញសំណើចុះឈ្មោះដោយផ្ទាល់បានដែរ៖

```bash
npm run build
npm run register:dcr
```

កម្មវិធីជំនួយបង្ហាញ client ID ដែលបានទទួល ប៉ុន្តែមិនដែលបង្ហាញ client secret ទេ។
ចាត់ទុក secret ណាមួយដែលទទួលបានថាជាព័ត៌មានរសើប ហើយរក្សាទុកវាក្នុងឃ្លាំងសម្ងាត់សម្ងាត់ដែលសមស្រប។

## ការដោះស្រាយបញ្ហា

- **ខ្វះអថេរបរិស្ថាន:** ពិនិត្យ `.env` ធៀបនឹង `.env.example` ហើយ
  ចាប់ផ្តើមម៉ាស៊ីនមេឡើងវិញ។ កុំចែករំលែក token ឬ secret នៅពេលស្នើសុំជំនួយ។
- **Issuer ឬ audience មិនត្រូវគ្នា:** ប្រៀបធៀប issuer ដែលបានកំណត់ឱ្យត្រូវគ្នាពិតប្រាកដ
  រួមទាំងសញ្ញា slash នៅខាងចុង ជាមួយមេតាទិន្នន័យរបស់អ្នកផ្តល់សេវា។ Audience របស់ token
  ត្រូវតែត្រូវគ្នានឹង `MCP_SERVER_URL`, រួមទាំង `/mcp`.
- **Scope មិនគ្រប់គ្រាន់:** ស្នើ `tool:greet` ពីអ្នកផ្តល់សេវា ហើយទទួលបាន
  token ថ្មី មុនហៅ `greet`.
- **មិនទាញយក CIMD:** ផ្ទៀងផ្ទាត់ថា URL មេតាទិន្នន័យ HTTPS សាធារណៈ
  អាចចូលប្រើបានដោយអ្នកផ្តល់សេវា ហើយត្រូវគ្នាពិតប្រាកដនឹងតម្លៃដែលវាបញ្ជូនត្រឡប់ `client_id`.
  ការគាំទ្រ និងការកំណត់ consent ខុសគ្នាតាមអ្នកផ្តល់សេវា។
- **កញ្ចប់ Inspector មិនអាចប្រើបាន:** ប្រើប្រភពចេញផ្សាយផ្លូវការដែលភ្ជាប់
  ខាងលើ; ឈុតតេស្តក្នុងតំបន់មិនត្រូវការ Inspector ទេ។

បញ្ឈប់ម៉ាស៊ីនមេដោយចុច Ctrl+C ហើយបញ្ឈប់ tunnel អភិវឌ្ឍន៍នៅពេលបញ្ចប់។

## ឧបករណ៍

| ឧបករណ៍ | Scope ដែលត្រូវការ | គោលបំណង |
| --- | --- | --- |
| `registration-info` | Client ដែលបានផ្ទៀងផ្ទាត់ | រាយការណ៍ប្រភេទ client ID |
| `greet` | `tool:greet` | បង្ហាញការអនុញ្ញាតតាមឧបករណ៍នីមួយៗ |

## កំណត់សម្គាល់សុវត្ថិភាព

- ផ្ទៀងផ្ទាត់ហត្ថលេខា JWT តាមរយៈចំណុចបញ្ចប់ JWKS របស់ម៉ាស៊ីនមេការអនុញ្ញាត។
- ទាមទារឱ្យ issuer និង audience ត្រូវគ្នាពិតប្រាកដ។
- ទាមទារ claim expiration និង client ID។
- កុំទទួលយក token ដែលចេញសម្រាប់ធនធានផ្សេង។
- កុំបញ្ជូន MCP token បន្តទៅ API ផ្នែកខាងក្រោម។
- ភ្ជាប់ព័ត៌មានសម្ងាត់ DCR ទៅនឹង issuer ដែលបានបង្កើតវា។
- កំណត់ token និងការចុះឈ្មោះតាម issuer; ចុះឈ្មោះឡើងវិញនៅពេលប្ដូរ
  ម៉ាស៊ីនមេការអនុញ្ញាត។ មុនប្ដូរ code សូមប្រៀបធៀបតម្លៃណាមួយដែលមាន
  `iss` ឱ្យត្រូវគ្នាពិតប្រាកដនឹង issuer ដែលបានកត់ត្រាមុនបញ្ជូនបន្ត ទោះបីវាមិនត្រូវបាន
  ប្រកាសក៏ដោយ។ បដិសេធនៅពេលខ្វះ `iss` ប្រសិនបើមេតាទិន្នន័យប្រកាសថាគាំទ្រ។
- ផ្ទៀងផ្ទាត់ URI បញ្ជូនបន្ត CIMD ដោយផ្គូផ្គងយ៉ាងត្រឹមត្រូវ។
- អនុវត្តវិធានការគ្រប់គ្រង SSRF នៅពេលម៉ាស៊ីនមេផ្ដល់សិទ្ធិទាញយក URL របស់ CIMD។
- អនុវត្តគោលការណ៍អាសយដ្ឋានដែលបានដោះស្រាយ និងការបញ្ជូនបន្ត សម្រាប់ OAuth/ការទាញយក CIMD ដោយកំណត់
  ទំហំការឆ្លើយតប/ពេលវេលាអស់កំណត់ និងការចេញចូលបណ្ដាញដែលបានដាក់កម្រិត។ មន្ទីរពិសោធន៍មូលដ្ឋាននេះពិនិត្យ
  គ្រោងការណ៍ចំណុចបញ្ចប់ដែលបានកំណត់រចនាសម្ព័ន្ធ និងអត្តសញ្ញាណអ្នកចេញផ្សាយ មិនមែនគោលការណ៍ SSRF សម្រាប់គោលបំណងទូទៅ
  សម្រាប់ទិន្នន័យមេតាសាធារណៈតាមអំពើចិត្តទេ។
- ប្រើ HTTPS សម្រាប់ចំណុចបញ្ចប់ការផ្ដល់សិទ្ធិ និងទិន្នន័យមេតា ដែលនៅក្រៅ loopback
  សម្រាប់ការអភិវឌ្ឍ។
- កុំសន្និដ្ឋានថាជា DCR ដោយផ្អែកលើ client ID ដែលមិនបង្ហាញន័យ លុះត្រាតែអ្នកផ្ដល់សេវាបញ្ជាក់អំពី
  ទម្រង់សម្គាល់អត្តសញ្ញាណដែលអាចទុកចិត្តបាន។

## ឥរិយាបថ wire បច្ចុប្បន្ន

សំណើនីមួយៗមានកំណែពិធីការដែលបានបម្រុងទុក ព័ត៌មានអំពី client និងសមត្ថភាព
ក្នុង `_meta`។ HTTP ក៏តម្រូវឱ្យមាន `MCP-Protocol-Version`, `Mcp-Method`,
និង `Mcp-Name` សម្រាប់ `tools/call`។ SDK ផ្ដល់ និងផ្ទៀងផ្ទាត់វាលទាំងនេះ។
ប្រើ `server/discover`មិនមែន `initialize`ទេ; GET និង DELETE ត្រឡប់ `405`.
ម៉ាស៊ីនមេផ្ទៀងផ្ទាត់ `Host` និង `Origin`ដែលមាន បន្ទាប់មកផ្ទៀងផ្ទាត់ JWT នីមួយៗ ហើយ
ផ្ញើការប្រឈម `greet` ជាមួយ `403 insufficient_scope` មុនពេលហៅប្រើ នៅពេលចាំបាច់។
`registration-info` នៅតែដំណើរការជាមួយថូខិនដែលបានផ្ទៀងផ្ទាត់ ប៉ុន្តែខ្វះ `tool:greet`.

SDK បញ្ចេញ `resultType: "complete"` ហើយកំណត់លំនាំដើមឱ្យការរកឃើញដែលអាចដាក់ក្នុងឃ្លាំងសម្ងាត់បាន/បញ្ជី
លទ្ធផលទៅជា `ttlMs: 0`, `cacheScope: "private"`។ ឧទាហរណ៍នេះប្រកាសតែ tools ប៉ុណ្ណោះ
៖ មិនបានអនុវត្ត resources, prompts, subscriptions ឬអន្តរកម្ម MRTR ទេ។
សម្រាប់ការណែនាំអំពី MRTR, state handles ជាក់លាក់ ការបំបែកប្រព័ន្ធឯកសារ និងការកត់ត្រាតាមសំណើនីមួយៗ សូមមើល
សូមមើល [បញ្ជីត្រួតពិនិត្យម៉ូឌុល](../../README.md#secure-the-current-request-model).

### កំណត់ចំណាំអំពីកំណែចាស់

[Roots, Sampling, Logging និង DCR ត្រូវបានលែងប្រើ ប៉ុន្តែមិនបានលុបចេញទេ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
ជំនួយការ DCR ជាជម្រើសប្រៀបធៀបយន្តការចុះឈ្មោះ; វាមិនបើកដំណើរការ
ការផ្ដល់សេវាពិធីការ MCP ចាស់ទេ។ សម្រាប់ client ថ្មី គួរប្រើ CIMD ឬការចុះឈ្មោះជាមុន។

## ឯកសារយោង

- [លក្ខណៈបច្ចេកទេសការផ្ដល់សិទ្ធិ MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [ការចុះឈ្មោះ client MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [ការអនុវត្តល្អបំផុតសម្រាប់សុវត្ថិភាព MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [មគ្គុទ្ទេសក៍ការផ្ដល់សិទ្ធិរបស់ MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [ការចុះឈ្មោះ client OAuth ថាមវន្ត (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [សេចក្ដីព្រាងឯកសារទិន្នន័យមេតា Client ID របស់ OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## ការថ្លែងអំណរគុណ

វិធីសាស្ត្របង្រៀនដោយបង្ហាញប្រៀបធៀបនេះ ទទួលបានការបំផុសគំនិតពី
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)។ គំរូនេះ
គឺជាការអនុវត្តដើមដែលមិនពឹងផ្អែកលើអ្នកផ្ដល់សេវាណាមួយ និងត្រូវបានបង្កើតឡើងដោយប្រើ MCP TypeScript SDK v2 ផ្លូវការ សម្រាប់កម្មវិធីសិក្សានេះ។
សម្រាប់កម្មវិធីសិក្សានេះ។

## អ្វីដែលអ្នកបានរៀន

ម៉ាស៊ីនមេមូលដ្ឋានផ្ទៀងផ្ទាត់ថូខិនក្នុងសំណើនីមួយៗ ហើយតម្រូវឱ្យមាន `tool:greet`
សម្រាប់ `greet`។ CIMD និង DCR ជាវិធីសម្គាល់ ឬចុះឈ្មោះ client; វិធីទាំងពីរមិន
ជំនួសការផ្ទៀងផ្ទាត់ថូខិន ឬការអនុញ្ញាតដោយម៉ាស៊ីនមេធនធានទេ។

## បន្តដំណើររបស់អ្នក

**មុន:** [មេរៀនសុវត្ថិភាព](../../README.md) និង
[មេរៀន OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**បន្ទាប់:** [សុវត្ថិភាព Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
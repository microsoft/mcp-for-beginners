# CIMD অনুমোদন নমুনা

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**ঐচ্ছিক উন্নত ল্যাব। আনুমানিক সময়:** ৬০–১২০ মিনিট, সেটআপ বাদে,
ডাউনলোড, প্রদানকারী কনফিগারেশন এবং ক্লাউড প্রভিশনিং। প্রথমে সম্পন্ন করুন
[নিরাপত্তা পাঠ](../../README.md), [সাধারণ প্রমাণীকরণ](../../../03-GettingStarted/11-simple-auth/README.md),
এবং [OAuth পাঠ](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) ।
এই ল্যাবের জন্য একটি সামঞ্জস্যপূর্ণ বহিরাগত অনুমোদন প্রদানকারী এবং একটি সর্বজনীন
HTTPS এন্ডপয়েন্ট প্রয়োজন; স্থানীয় পরীক্ষাগুলোর জন্য নয়।
এই [উন্নত পরিভাষা](../../README.md#terms-for-the-advanced-references)
JWT, PKCE এবং সংশ্লিষ্ট অনুমোদন ধারণাগুলো সংজ্ঞায়িত করে।

এই TypeScript নমুনায় একটি সুরক্ষিত MCP সার্ভারে প্রবেশের আগে OAuth ক্লায়েন্টের পরিচয় পাওয়ার
দুটি পদ্ধতির তুলনা করা হয়েছে:

- **ক্লায়েন্ট আইডি মেটাডেটা ডকুমেন্ট (CIMD)** একটি স্থিতিশীল HTTPS URL-কে
  `client_id`হিসেবে ব্যবহার করে। ক্লায়েন্ট এবং অনুমোদন
  সার্ভারের মধ্যে আগে থেকে কোনো সম্পর্ক না থাকলে এটিই পছন্দের পদ্ধতি।
- **ডায়নামিক ক্লায়েন্ট নিবন্ধন (DCR)** অনুমোদন সার্ভারকে অনুরোধ করে যেন সেটি
  রানটাইমে একটি অস্বচ্ছ ক্লায়েন্ট ID তৈরি করে। MCP `2026-07-28` DCR-কে কেবল পশ্চাৎমুখী
  সামঞ্জস্যের জন্য রেখে দেয়।

নমুনাটিতে স্থিতিশীল MCP TypeScript SDK v2 এবং স্টেটলেস
MCP `2026-07-28` অনুরোধ মডেল ব্যবহৃত হয়েছে। এটি Auth0-এর মতো একটি বহিরাগত OAuth 2.1/OpenID
Connect অনুমোদন সার্ভারের জন্য তৈরি। MCP সার্ভারটি একটি রিসোর্স
সার্ভার: এটি অ্যাক্সেস টোকেন যাচাই করে, কিন্তু ব্যবহারকারীদের প্রমাণীকরণ করে না বা টোকেন ইস্যু
করে না।

**লক্ষ্য:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript সার্ভার/ক্লায়েন্ট/কোর **2.4.0**, Node অ্যাডাপ্টার **2.1.2**, এবং Express
অ্যাডাপ্টার **2.0.2**. সার্ভারটি লিগ্যাসি ট্র্যাফিক প্রত্যাখ্যান করে; পরীক্ষা ক্লায়েন্টগুলো
স্বয়ংক্রিয় লিগ্যাসি ফলব্যাক সক্রিয় না করে নির্দিষ্ট
[অনুমোদনের প্রয়োজনীয়তাগুলো](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
এবং [নিরাপত্তার সর্বোত্তম অনুশীলনগুলো](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## শেখার লক্ষ্য

এই নমুনাটি সম্পন্ন করলে আপনি পারবেন:

- নতুন MCP ক্লায়েন্টের জন্য DCR-এর চেয়ে CIMD কেন পছন্দনীয়, তা ব্যাখ্যা করতে।
- একটি সর্বজনীন নেটিভ ক্লায়েন্টের জন্য বৈধ CIMD ডকুমেন্ট প্রকাশ করতে।
- OAuth আবিষ্কার এবং JWT যাচাইয়ের জন্য MCP রিসোর্স সার্ভার কনফিগার করতে।
- একই MCP সার্ভার ও অনুমোদন সার্ভারের সঙ্গে CIMD এবং DCR পরীক্ষা করতে।
- একটি MCP টুলের ভেতরে OAuth স্কোপ কার্যকর করতে।
- ক্লায়েন্ট, রিসোর্স সার্ভার এবং
  অনুমোদন সার্ভারের কোন দায়িত্বগুলো, তা শনাক্ত করতে।

## স্থাপত্য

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

নিবন্ধন পদ্ধতি নির্বাচন ও যাচাই করে অনুমোদন সার্ভার।
MCP সার্ভার কেবল ফলস্বরূপ যাচাইকৃত `client_id` ক্লেইমটি দেখে। পাথসহ একটি HTTPS URL
CIMD শনাক্তকারীর গঠন মেনে চলে; তবে এটি প্রমাণ করে না যে প্রদানকারী
মেটাডেটা ডকুমেন্ট যাচাই করেছে। অস্বচ্ছ ID DCR প্রমাণের জন্য যথেষ্ট নয়, কারণ একটি
আগে থেকে নিবন্ধিত ক্লায়েন্টও অস্বচ্ছ ID ব্যবহার করতে পারে; ঐচ্ছিক
`DCR_CLIENT_ID_PREFIX` সেটিংটি প্রদানকারী-নির্দিষ্ট ডেমো ইঙ্গিত দেয়।

## নিবন্ধনের অগ্রাধিকার

সব পদ্ধতি সমর্থনকারী MCP ক্লায়েন্টদের এই ক্রম অনুসরণ করা উচিত:

1. আগে থেকে নিবন্ধিত ক্লায়েন্টের তথ্য পাওয়া গেলে সেটি ব্যবহার করুন।
2. অনুমোদন সার্ভার বিজ্ঞাপন দিলে CIMD ব্যবহার করুন
   `client_id_metadata_document_supported: true`.
3. সার্ভার বিজ্ঞাপন দিলে কেবল ফলব্যাক হিসেবে DCR ব্যবহার করুন
   `registration_endpoint`.
4. উপরের কোনোটিই
   উপলভ্য না থাকলে ব্যবহারকারীর কাছে আগে থেকে নিবন্ধিত ক্লায়েন্টের তথ্য চান।

## প্রকল্পের বিন্যাস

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

## পূর্বশর্ত

- Node.js **26.14.0 LTS** বা পরবর্তী সংস্করণ। স্ক্রিপ্টগুলো ব্যবহার করে `--env-file` এবং `--import`.
- একটি OAuth 2.1/OpenID Connect অনুমোদন সার্ভার, যা সমর্থন করে:
  - S256 PKCE-সহ অনুমোদন কোড ফ্লো।
  - OAuth Protected Resource Metadata এবং Resource Indicators।
  - JWT অ্যাক্সেস টোকেন এবং একটি JWKS এন্ডপয়েন্ট।
  - CIMD, এবং লিগ্যাসি ফলব্যাকের তুলনা করতে চাইলে DCR।
- MCP Inspector **2.18.0** অথবা অন্য কোনো স্পষ্টভাবে আধুনিক MCP `2026-07-28` ক্লায়েন্ট।
- CIMD ডকুমেন্টের জন্য একটি সর্বজনীন HTTPS URL। একটি ডেভেলপমেন্ট টানেল
  ল্যাবের জন্য উপযুক্ত; প্রোডাকশনে স্থিতিশীল ডোমেইন ব্যবহার করুন।

## ইনস্টল ও পরীক্ষা

রিপোজিটরির রুট থেকে নমুনা ডিরেক্টরিতে যান:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShell-এ ব্যবহার করুন `cd 02-Security\samples\cimd-dcr-auth` এর পরিবর্তে। এরপর চালান:

```bash
npm ci
npm run build
npm test
```

পরীক্ষাগুলো ক্ষণস্থায়ী স্থানীয় সাইনিং কী, একটি লুপব্যাক টেস্ট ইস্যুয়ার এবং
একই HTTP অ্যাপ্লিকেশন ও JWT যাচাইকারী ব্যবহার করে, যা `npm start`দ্বারা ব্যবহৃত হয়। এগুলোর জন্য কোনো
অনুমোদন সার্ভার অ্যাকাউন্ট দরকার নেই। সফলভাবে চালালে কোনো ব্যর্থ পরীক্ষা ছাড়াই প্রস্থান হবে।
পরীক্ষাগুলোতে রয়েছে:

- CIMD ডকুমেন্টের গঠন এবং URL সংক্রান্ত সীমাবদ্ধতা।
- URL এবং অস্বচ্ছ ক্লায়েন্ট ID-এর সঠিক শ্রেণিবিন্যাস।
- DCR অনুরোধ ও প্রতিক্রিয়া পরিচালনা।
- নিরাপত্তাহীন, লুপব্যাক নয় এমন DCR এন্ডপয়েন্ট প্রত্যাখ্যান।
- JWT স্বাক্ষর, ইস্যুয়ার, অডিয়েন্স, মেয়াদোত্তীর্ণতা, ক্লায়েন্ট ID এবং স্কোপ যাচাই।
- প্রকৃত HTTP-এর মাধ্যমে আবিষ্কার এবং উভয় টুল, কোনো হ্যান্ডশেক বা সেশন হেডার ছাড়াই।
- `resultType`প্রাইভেট ক্যাশ ইঙ্গিত, আবশ্যক HTTP হেডার এবং `-32022` ত্রুটি।
- হোস্ট/Origin পরীক্ষা, Bearer পার্সিং, টোকেন প্রত্যাখ্যান এবং HTTP `403` স্কোপ উন্নীতকরণ।
- RFC 8707-সহ S256 অনুমোদন-কোড বিনিময় `resource` এবং ইস্যুয়ার-নির্দিষ্ট
  অফিশিয়াল SDK ক্লায়েন্ট ব্যবহার করে ক্রেডেনশিয়াল। ফিক্সচারটি ব্যবহারকারীর সম্মতি অনুকরণ করে;
  এটি ইন্টারঅ্যাকটিভ ব্রাউজার বা প্রকৃত প্রদানকারীর সাইন-ইন পরীক্ষা নয়।
- কোড বিনিময়ের আগে RFC 9207 পরীক্ষা, যার মধ্যে রয়েছে উপস্থিত `iss` বিজ্ঞাপন ছাড়া
  এবং অনুপস্থিত `iss` সমর্থনের বিজ্ঞাপন থাকলে।
- ভিন্ন অনুমোদন সার্ভার নির্বাচন করার পর নতুন নিবন্ধন।

ফিক্সচারটি সর্বজনীন CIMD URL থেকে ডকুমেন্ট আনে না বা প্রোডাকশন
অনুমোদন সার্ভার বাস্তবায়ন করে না। সর্বজনীন HTTPS ডকুমেন্ট হোস্টিং এবং আপনার প্রদানকারীর সম্মতি,
CIMD যাচাই, রিফ্রেশ-টোকেন নীতি ও ড্যাশবোর্ড কনফিগারেশন এখনো
ম্যানুয়ালি যাচাই করতে হবে।

### Inspector ইন্টিগ্রেশন

নির্ধারণ করুন `INSPECTOR_CLI` ইনস্টল করা বা সোর্স থেকে তৈরি Inspector-এর
2.18.0 CLI এন্ট্রি পয়েন্টের পরম পাথ হিসেবে, তারপর চালান:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

এতে বিচ্ছিন্ন লুপব্যাক সার্ভিস চালু হয়, প্রকৃত Inspector-কে
`--transport http --protocol-era modern --connect-timeout 15000`দিয়ে চালানো হয়,
টুলগুলো তালিকাভুক্ত করা হয়, যাচাইকৃত টেস্ট JWT দিয়ে উভয় টুল কল করা হয় এবং সবকিছু বন্ধ করা হয়।
এটি আপনার সংরক্ষিত OAuth অবস্থা ব্যবহার করে না।

## অনুমোদন সার্ভার কনফিগার করুন

প্রদানকারীভেদে নিয়ন্ত্রণগুলোর সঠিক নাম ভিন্ন হয়। এই সক্ষমতাগুলো কনফিগার করুন:

1. একটি API বা রিসোর্স সার্ভার তৈরি করুন, যার শনাক্তকারী আপনার MCP
   URL-এর সঙ্গে হুবহু মেলে, যার মধ্যে `/mcp`রয়েছে, যেমন `http://127.0.0.1:3001/mcp`.
2. RS256 অ্যাক্সেস টোকেন ব্যবহার করুন এবং একটি `client_id` অথবা `azp` ক্লেইম অন্তর্ভুক্ত করুন।
3. যোগ করুন `tool:greet` পারমিশন বা স্কোপ।
4. সর্বজনীন নেটিভ ক্লায়েন্টের জন্য S256 PKCE-সহ অনুমোদন কোড ফ্লো সক্রিয় করুন।
5. Client ID Metadata Documents সক্রিয় করুন।
6. শুধু তুলনার জন্য Dynamic Client Registration সক্রিয় করুন।
7. নিশ্চিত করুন যে অনুমোদন সার্ভারের মেটাডেটায় বিজ্ঞাপিত আছে:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` DCR সক্রিয় থাকলে
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` প্রতিক্রিয়ায় থাকলে
     RFC 9207 অন্তর্ভুক্ত থাকে `iss`

### Auth0 উদাহরণ

Auth0-এর জন্য Client ID Metadata Document Registration, OIDC Dynamic
Application Registration এবং Resource Parameter সামঞ্জস্য সক্রিয় করুন। এমন একটি API তৈরি করুন,
যার শনাক্তকারী হুবহু MCP URL, এবং যোগ করুন `tool:greet` পারমিশন।
পরীক্ষার ব্যবহারকারী ও তৃতীয় পক্ষের ক্লায়েন্টকে ওই পারমিশন চাইতে অনুমতি দিন।

প্রদানকারীর ড্যাশবোর্ড ও বৈশিষ্ট্যের উপলভ্যতা সময়ের সঙ্গে বদলায়। এই সেটিংগুলো
এই ল্যাবের বাইরে ব্যবহার করার আগে প্রদানকারীর ডকুমেন্টেশন দেখুন।

## নমুনা কনফিগার করুন

তৈরি করুন `.env` উদাহরণ থেকে:

```powershell
Copy-Item .env.example .env
```

bash-সামঞ্জস্যপূর্ণ শেলে:

```bash
cp .env.example .env
```

এই মানগুলো সেট করুন:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

গুরুত্বপূর্ণ বিবরণ:

- `AUTHORIZATION_SERVER_ISSUER` হুবহু মেলাতে হবে `issuer` আবিষ্কৃত
  অনুমোদন সার্ভারের মেটাডেটায়, শেষে থাকা স্ল্যাশসহ।
- `MCP_SERVER_URL` অ্যাক্সেস টোকেনের অডিয়েন্সের সঙ্গে মিলতে হবে।
- `CLIENT_METADATA_URL` HTTPS ব্যবহার করতে হবে, নন-রুট পাথ থাকতে হবে এবং এটি হতে হবে
  মেটাডেটা রুট পরিবেশনকারী সর্বজনীন URL। কোয়েরি স্ট্রিং এবং ফ্র্যাগমেন্ট
  প্রত্যাখ্যান করা হয়, যাতে রুট এবং `client_id` অভিন্ন থাকে।
- `OAUTH_REDIRECT_URIS` কমা দিয়ে আলাদা করা একটি অনুমোদিত তালিকা। ডিফল্ট হলো MCP
  Inspector-এর লুপব্যাক কলব্যাক।
- `DCR_CLIENT_ID_PREFIX` ঐচ্ছিক এবং প্রদানকারী-নির্দিষ্ট। ফাঁকা রাখুন, যদি
  আপনার প্রদানকারীর নির্ভরযোগ্য DCR প্রিফিক্স না থাকে।

## CIMD ডকুমেন্ট প্রকাশ করুন

একটি টানেল চালু করুন, যা এর সর্বজনীন HTTPS origin-কে ফরোয়ার্ড করবে `127.0.0.1:3001`.
সেট করুন `CLIENT_METADATA_URL` সেই origin-এর সঙ্গে `/client-metadata.json`যোগ করে, তারপর চালান:

```bash
npm run build
npm start
```

উভয় আবিষ্কার ডকুমেন্ট যাচাই করুন:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

হেলথ এন্ডপয়েন্ট ফেরত দেয় `{"status":"ok"}`; মেটাডেটা এন্ডপয়েন্টগুলো ফেরত দেয়
JSON। পরীক্ষা করুন `client_id` ক্লায়েন্ট মেটাডেটায় এবং রিসোর্স শনাক্তকারী
সুরক্ষিত রিসোর্স মেটাডেটায়, আপনার কনফিগার করা URL-এর সঙ্গে মেলে কি না।

সর্বজনীন HTTPS মেটাডেটা URL থেকে `client_id` ফেরত আসা মানটি অক্ষরে অক্ষরে
সেই URL-এর সঙ্গে অভিন্ন হতে হবে। টোকেন ইস্যু করার আগে অনুমোদন সার্ভারকে ডকুমেন্ট এবং
এর রিডাইরেক্ট URI যাচাই করতে হবে।

> [!NOTE]
> ল্যাবটি ছোট রাখতে নমুনায় ক্লায়েন্ট ডকুমেন্ট এবং MCP রিসোর্স সার্ভার একই প্রসেসে হোস্ট করা হয়েছে।
> প্রোডাকশনে MCP ক্লায়েন্ট নিজের CIMD ডকুমেন্টের মালিক এবং সেটি নিজেই
> রিসোর্স সার্ভার থেকে স্বাধীনভাবে হোস্ট করে।

## CIMD এবং DCR তুলনা করুন

MCP Inspector চালু করুন:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Streamable HTTP ব্যবহার করুন এবং এতে সংযোগ করুন `http://127.0.0.1:3001/mcp`.
Inspector 2.18.0 ব্যবহার করুন **আধুনিক** প্রোটোকল মোডে; স্বয়ংক্রিয়
লিগ্যাসি ফলব্যাক নির্বাচন করবেন না। রেজিস্ট্রিতে 2.18.0 প্রকাশিত না হলে,
[অফিশিয়াল রিলিজ সোর্স](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
ব্যবহার করুন, পুরোনো Inspector-এর বিকল্প হিসেবে নয়।

### CIMD (পছন্দের)

1. সর্বজনীনটি লিখুন `CLIENT_METADATA_URL` OAuth Client ID হিসেবে।
2. অনুরোধ করুন `tool:greet` এবং আপনার প্রদানকারীর প্রয়োজনীয় যেকোনো পরিচয় স্কোপ।
3. সাইন-ইন এবং সম্মতি সম্পন্ন করুন।
4. কল করুন `registration-info`. এটি জানায় `mechanism: "cimd"`.
5. কল করুন `greet` দিয়ে `{"name":"Ada"}`সহ `tool:greet`এর টেক্সট ফলাফল হলো
   `Hello, Ada.` ওই স্কোপ ছাড়া সার্ভার অনুরোধকে চ্যালেঞ্জ করে।

### DCR (সামঞ্জস্যের ফলব্যাক)

1. Inspector-এর সংরক্ষিত OAuth অবস্থা মুছে ফেলুন।
2. OAuth Client ID ফাঁকা রাখুন, যাতে Inspector বিজ্ঞাপিত
   `registration_endpoint`.
3. সাইন-ইন এবং সম্মতি সম্পন্ন করুন।
4. কল করুন `registration-info`.
5. যদি `DCR_CLIENT_ID_PREFIX` প্রদানকারীর তৈরি ID-গুলোর সঙ্গে মেলে, তাহলে টুলটি
   জানায় `mechanism: "dcr"`; অন্যথায় সঠিকভাবে জানায়
   `opaque-client-id`.

নিবন্ধনের অনুরোধটি সরাসরিও প্রদর্শন করতে পারেন:

```bash
npm run build
npm run register:dcr
```

সহায়কটি ফেরত আসা ক্লায়েন্ট ID দেখায়, কিন্তু কখনো ক্লায়েন্ট সিক্রেট দেখায় না।
ফেরত আসা যেকোনো সিক্রেটকে সংবেদনশীল হিসেবে বিবেচনা করুন এবং উপযুক্ত সিক্রেট স্টোরে রাখুন।

## সমস্যা সমাধান

- **পরিবেশ ভেরিয়েবল অনুপস্থিত:** যাচাই করুন `.env` এর সঙ্গে `.env.example` এবং
  সার্ভার পুনরায় চালু করুন। সাহায্য চাইলে টোকেন বা সিক্রেট শেয়ার করবেন না।
- **ইস্যুয়ার বা অডিয়েন্সে অমিল:** কনফিগার করা ইস্যুয়ারটির সঙ্গে প্রদানকারীর মেটাডেটা হুবহু তুলনা করুন,
  শেষের স্ল্যাশসহ। টোকেনের অডিয়েন্স
  মিলতে হবে `MCP_SERVER_URL`এর সঙ্গে, যার মধ্যে `/mcp`.
- **অপর্যাপ্ত স্কোপ:** অনুরোধ করুন `tool:greet` প্রদানকারীর কাছ থেকে এবং সংগ্রহ করুন
  কল করার আগে নতুন টোকেন `greet`.
- **CIMD আনা হচ্ছে না:** যাচাই করুন যে সর্বজনীন HTTPS মেটাডেটা URL-টি
  প্রদানকারীর কাছে পৌঁছানো যায় এবং ফেরত আসা `client_id`.
  URL-এর সঙ্গে হুবহু মেলে। প্রদানকারীর সমর্থন ও সম্মতির সেটিং ভিন্ন হতে পারে।
- **Inspector প্যাকেজ অনুপলভ্য:** উপরে লিঙ্ক করা অফিসিয়াল সোর্স রিলিজটি
  ব্যবহার করুন; স্থানীয় টেস্ট স্যুটের জন্য Inspector প্রয়োজন নেই।

শেষ হলে Ctrl+C দিয়ে সার্ভার বন্ধ করুন এবং ডেভেলপমেন্ট টানেল থামান।

## টুলসমূহ

| টুল | প্রয়োজনীয় স্কোপ | উদ্দেশ্য |
| --- | --- | --- |
| `registration-info` | যাচাইকৃত ক্লায়েন্ট | ক্লায়েন্ট ID-এর ধরন জানানো |
| `greet` | `tool:greet` | প্রতি-টুল অনুমোদন প্রদর্শন |

## নিরাপত্তা সংক্রান্ত নোট

- অনুমোদন সার্ভারের JWKS এন্ডপয়েন্টের মাধ্যমে JWT স্বাক্ষর যাচাই করুন।
- ইস্যুয়ার এবং অডিয়েন্সের হুবহু মিল আবশ্যক করুন।
- মেয়াদোত্তীর্ণতা ও ক্লায়েন্ট ID ক্লেইম আবশ্যক করুন।
- অন্য রিসোর্সের জন্য ইস্যু করা টোকেন কখনো গ্রহণ করবেন না।
- MCP টোকেন কখনো ডাউনস্ট্রিম API-তে পাঠাবেন না।
- DCR ক্রেডেনশিয়ালগুলো যে ইস্যুয়ার তৈরি করেছে, তার সঙ্গেই আবদ্ধ রাখুন।
- টোকেন ও নিবন্ধন ইস্যুয়ার অনুযায়ী সংরক্ষণ করুন; পরিবর্তন করলে পুনরায় নিবন্ধন করুন
  অনুমোদন সার্ভার। কোড বিনিময়ের আগে, উপস্থিত থাকলে, তুলনা করুন
  `iss` রিডাইরেক্ট করার আগে নথিবদ্ধ করা ইস্যুয়ারের সঙ্গে হুবহু, বিজ্ঞাপিত না হলেও।
  অনুপস্থিত থাকলে প্রত্যাখ্যান করুন `iss` যখন মেটাডেটায় সমর্থনের বিজ্ঞাপন থাকে।
- CIMD রিডাইরেক্ট URI-গুলো হুবহু মিলিয়ে যাচাই করুন।
- কোনো authorization server CIMD URL আনলে SSRF নিয়ন্ত্রণ প্রয়োগ করুন।
- OAuth-এর জন্য রেজলভ করা ঠিকানা ও রিডাইরেক্ট নীতি প্রয়োগ করুন/CIMD আনার ক্ষেত্রে, সীমাবদ্ধ রাখুন
  প্রতিক্রিয়ার আকার/টাইমআউট এবং বহির্গামী নেটওয়ার্ক অ্যাক্সেস। এই স্থানীয় ল্যাব যাচাই করে
  কনফিগার করা endpoint-এর স্কিম ও issuer-এর পরিচয়, সাধারণ উদ্দেশ্যের SSRF
  যেকোনো পাবলিক metadata-র জন্য নীতি নয়।
- লুপব্যাকের বাইরের authorization ও metadata endpoint-এর জন্য HTTPS ব্যবহার করুন
  ডেভেলপমেন্টে।
- provider নির্ভরযোগ্য identifier convention নথিভুক্ত না করলে অস্বচ্ছ client ID থেকে DCR অনুমান করবেন না।
  নির্ভরযোগ্য identifier convention।

## বর্তমান wire আচরণ

প্রতিটি অনুরোধে সংরক্ষিত protocol version, client info এবং capabilities থাকে
এ `_meta`। HTTP-এর জন্য আরও প্রয়োজন `MCP-Protocol-Version`, `Mcp-Method`,
এবং `Mcp-Name` এর জন্য `tools/call`। SDK এই ক্ষেত্রগুলো সরবরাহ ও যাচাই করে।
ব্যবহার করুন `server/discover`নয় `initialize`; GET এবং DELETE ফেরত দেয় `405`.
সার্ভার যাচাই করে `Host` এবং উপস্থিত থাকলে `Origin`, প্রতিটি JWT যাচাই করে, এবং
চ্যালেঞ্জ করে `greet` কে `403 insufficient_scope` প্রয়োজন হলে invocation-এর আগে।
`registration-info` যাচাইকৃত token-এ না থাকলেও কাজ করে `tool:greet`.

SDK নির্গত করে `resultType: "complete"` এবং cache করা যায় এমন discovery/তালিকার
ফলাফল ডিফল্টভাবে `ttlMs: 0`, `cacheScope: "private"`। এই নমুনায় শুধু tools ঘোষণা করা হয়
: এতে resources, prompts, subscriptions বা MRTR interaction বাস্তবায়িত নেই।
MRTR-এর জন্য, স্পষ্ট state handle, filesystem isolation এবং প্রতিটি অনুরোধের logging-সংক্রান্ত
নির্দেশনার জন্য দেখুন [মডিউল চেকলিস্ট](../../README.md#secure-the-current-request-model).

### পুরোনো নোট

[Roots, Sampling, Logging এবং DCR অবচিত, তবে অপসারিত নয়](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
ঐচ্ছিক DCR helper নিবন্ধন পদ্ধতিগুলোর তুলনা করে; এটি চালু করে না
পুরোনো MCP protocol পরিবেশন। নতুন client-এর জন্য CIMD বা আগে থেকে নিবন্ধন করাই ভালো।

## তথ্যসূত্র

- [MCP authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 authorization guide](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## স্বীকৃতি

পাশাপাশি রেখে শেখানোর এই পদ্ধতিটি অনুপ্রাণিত হয়েছে
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)থেকে। এই
নমুনাটি একটি মৌলিক, provider-নিরপেক্ষ বাস্তবায়ন, যা তৈরি করা হয়েছে এই পাঠ্যক্রমের জন্য সরকারি
MCP TypeScript SDK v2 ব্যবহার করে।

## আপনি যা শিখেছেন

স্থানীয় সার্ভার প্রতিটি অনুরোধে token যাচাই করে এবং প্রয়োজন করে `tool:greet`
এর জন্য `greet`। CIMD ও DCR হলো client শনাক্ত বা নিবন্ধনের উপায়; কোনোটিই
resource server-এর token যাচাই বা authorization-কে প্রতিস্থাপন করে না।

## আপনার যাত্রা চালিয়ে যান

**পূর্ববর্তী:** [নিরাপত্তা পাঠ](../../README.md) এবং
[OAuth পাঠ](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**পরবর্তী:** [Microsoft Entra নিরাপত্তা](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
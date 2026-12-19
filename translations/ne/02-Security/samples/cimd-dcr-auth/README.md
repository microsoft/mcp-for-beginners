# CIMD प्राधिकरणको नमुना

यो पाठले लक्षित गर्छ [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**वैकल्पिक उन्नत प्रयोगशाला। अनुमानित समय:** सेटअप बाहेक ६०–१२० मिनेट,
डाउनलोड, प्रदायक कन्फिगरेसन र क्लाउड व्यवस्था। पहिले पूरा गर्नुहोस्
[सुरक्षा पाठ](../../README.md), [सामान्य प्रमाणीकरण](../../../03-GettingStarted/11-simple-auth/README.md),
र [OAuth पाठ](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) ।
यो प्रयोगशालाका लागि मिल्दो बाह्य प्राधिकरण प्रदायक र सार्वजनिक
HTTPS endpoint चाहिन्छ; स्थानीय परीक्षणहरूलाई चाहिँ पर्दैन।
यी [उन्नत पदहरू](../../README.md#terms-for-the-advanced-references)
ले JWT, PKCE र सम्बन्धित प्राधिकरण अवधारणाहरू परिभाषित गर्छन्।

यो TypeScript नमुनाले सुरक्षित MCP सर्भरमा पहुँच गर्नुअघि OAuth client ले पहिचान प्राप्त गर्ने
दुई तरिकाको तुलना गर्छ:

- **Client ID Metadata Documents (CIMD)** ले स्थिर HTTPS URL लाई
  `client_id`का रूपमा प्रयोग गर्छ। यो पहिलेबाट कुनै सम्बन्ध नभएका client र प्राधिकरण
  सर्भरहरूका लागि सिफारिस गरिएको विधि हो।
- **Dynamic Client Registration (DCR)** ले प्राधिकरण सर्भरलाई
  चलिरहेको समयमा अपारदर्शी client ID सिर्जना गर्न अनुरोध गर्छ। MCP `2026-07-28` ले DCR लाई पछिल्लो संस्करणसँग अनुकूलता
  का लागि मात्र राखेको छ।

नमुनाले स्थिर MCP TypeScript SDK v2 र स्टेटलेस
MCP `2026-07-28` अनुरोध मोडेल प्रयोग गर्छ। यो Auth0 जस्तो बाह्य OAuth 2.1/OpenID
Connect प्राधिकरण सर्भरका लागि बनाइएको हो। MCP सर्भर स्रोत
सर्भर हो: यसले पहुँच टोकनहरू प्रमाणीकरण गर्छ, तर प्रयोगकर्तालाई प्रमाणीकरण गर्दैन वा टोकन जारी
गर्दैन।

**लक्ष्य:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript सर्भर/client/core **2.4.0**, Node adapter **2.1.2**, र Express
adapter **2.0.2**. सर्भरले पुरानो ट्राफिक अस्वीकार गर्छ; परीक्षण clientहरूले स्वचालित पुरानो संस्करणमा फर्कने सुविधा सक्षम गर्नुको सट्टा
संस्करण
[प्राधिकरणसम्बन्धी आवश्यकताहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
र [सुरक्षा उत्तम अभ्यासहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## सिकाइका उद्देश्यहरू

यो नमुना पूरा गरेपछि, तपाईंले यी काम गर्न सक्नुहुनेछ:

- नयाँ MCP clientहरूका लागि DCR भन्दा CIMD किन राम्रो छ भनेर व्याख्या गर्ने।
- सार्वजनिक native client का लागि मान्य CIMD कागजात प्रकाशित गर्ने।
- OAuth खोज र JWT प्रमाणीकरणका लागि MCP स्रोत सर्भर कन्फिगर गर्ने।
- एउटै MCP सर्भर र प्राधिकरण सर्भरमा CIMD र DCR प्रयोग गर्ने।
- MCP उपकरणभित्र OAuth स्कोप लागू गर्ने।
- कुन जिम्मेवारी client, स्रोत सर्भर र
  प्राधिकरण सर्भरका हुन् भनेर पहिचान गर्ने।

## संरचना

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

प्राधिकरण सर्भरले दर्ता विधि छान्छ र त्यसलाई प्रमाणीकरण गर्छ।
MCP सर्भरले केवल प्रमाणीकरण गरिएको नतिजा `client_id` दाबी देख्छ। पथसहितको HTTPS URL
मा CIMD पहिचानको ढाँचा हुन्छ; तर यसले प्रदायकले मेटाडेटा कागजात प्रमाणीकरण गरेको प्रमाणित गर्दैन। अपारदर्शी ID ले DCR भएको प्रमाण दिँदैन, किनकि
पहिल्यै दर्ता गरिएको client ले पनि अपारदर्शी ID प्रयोग गर्न सक्छ; वैकल्पिक
सेटिङले
`DCR_CLIENT_ID_PREFIX` प्रदायक-विशिष्ट प्रदर्शन सङ्केत दिन्छ।

## दर्ताको प्राथमिकता

सबै विधि समर्थन गर्ने MCP clientहरूले यो क्रम पालना गर्नुपर्छ:

1. पहिल्यै उपलब्ध भएमा पूर्वदर्ता गरिएको client जानकारी प्रयोग गर्नुहोस्।
2. प्राधिकरण सर्भरले विज्ञापन गरेको अवस्थामा CIMD प्रयोग गर्नुहोस्
   `client_id_metadata_document_supported: true`.
3. सर्भरले विज्ञापन गरेको अवस्थामा मात्र DCR लाई वैकल्पिक विधिका रूपमा प्रयोग गर्नुहोस्
   `registration_endpoint`.
4. माथिका कुनै पनि विकल्प उपलब्ध नभएमा प्रयोगकर्तासँग पूर्वदर्ता गरिएको client जानकारी
   माग्नुहोस्।

## परियोजनाको संरचना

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

## पूर्वापेक्षाहरू

- Node.js **26.14.0 LTS** वा नयाँ। स्क्रिप्टहरूले प्रयोग गर्छन् `--env-file` र `--import`.
- OAuth 2.1/यी सुविधा समर्थन गर्ने OpenID Connect प्राधिकरण सर्भर:
  - S256 PKCE सहितको Authorization code flow।
  - OAuth Protected Resource Metadata र Resource Indicators।
  - JWT पहुँच टोकन र JWKS endpoint।
  - CIMD, र पुरानो वैकल्पिक विधिसँग तुलना गर्न चाहेमा DCR पनि।
- MCP Inspector **2.18.0** वा अन्य स्पष्ट रूपमा आधुनिक MCP `2026-07-28` client।
- CIMD कागजातका लागि सार्वजनिक HTTPS URL। विकासका लागि टनेल उपयुक्त
  हुन्छ; उत्पादनमा स्थिर डोमेन प्रयोग गर्नुहोस्।

## स्थापना र परीक्षण

रिपोजिटरीको मूल फोल्डरबाट नमुना डाइरेक्टरीमा जानुहोस्:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShell मा प्रयोग गर्नुहोस् `cd 02-Security\samples\cimd-dcr-auth` यसको सट्टा। त्यसपछि चलाउनुहोस्:

```bash
npm ci
npm run build
npm test
```

परीक्षणहरूले अस्थायी स्थानीय हस्ताक्षर कुञ्जी, loopback परीक्षण issuer र
द्वारा प्रयोग गरिने त्यही HTTP एप्लिकेसन तथा JWT प्रमाणीकरणकर्ता `npm start`प्रयोग गर्छन्। तिनलाई प्राधिकरण सर्भरको खाता
चाहिँदैन। सफलतापूर्वक चल्दा कुनै परीक्षण असफल नभई बाहिरिन्छ।
परीक्षणहरूमा यी कुरा समेटिन्छन्:

- CIMD कागजातको ढाँचा र URL का सीमाहरू।
- URL र अपारदर्शी client ID को सही वर्गीकरण।
- DCR अनुरोध र प्रतिक्रिया व्यवस्थापन।
- सुरक्षित नभएका loopback बाहेकका DCR endpoint अस्वीकार गर्ने।
- JWT हस्ताक्षर, issuer, audience, म्याद समाप्ति, client ID र स्कोप प्रमाणीकरण।
- वास्तविक HTTP मार्फत खोज र दुवै उपकरण, handshake वा session header बिना।
- `resultType`निजी cache सङ्केत, आवश्यक HTTP header र `-32022` त्रुटिहरू।
- Host/Origin जाँच, Bearer पार्सिङ, टोकन अस्वीकार र HTTP `403` स्कोप वृद्धि।
- RFC 8707 सहितको S256 authorization-code आदानप्रदान `resource` र issuer-keyed
  आधिकारिक SDK client प्रयोग गरेरका प्रमाणपत्र। नमुनाले प्रयोगकर्ताको सहमति नक्कल गर्छ;
  यो अन्तरक्रियात्मक ब्राउजर वा वास्तविक प्रदायकमा साइन-इन परीक्षण होइन।
- कोड आदानप्रदानअघि RFC 9207 जाँच, जसमा उपस्थित `iss` विज्ञापनबिना
  र समर्थन विज्ञापन गरिएको अवस्थामा `iss` अनुपस्थित हुने कुरा समावेश छन्।
- अर्को प्राधिकरण सर्भर छानेपछि नयाँ दर्ता।

यस नमुनाले सार्वजनिक CIMD URL बाट कागजात प्राप्त गर्दैन र उत्पादनस्तरको
प्राधिकरण सर्भर लागू गर्दैन। सार्वजनिक HTTPS कागजात होस्टिङ र तपाईंको प्रदायकको सहमति,
CIMD प्रमाणीकरण, refresh-token नीति र ड्यासबोर्ड कन्फिगरेसनको अझै
हातैले जाँच गर्नुपर्छ।

### Inspector एकीकरण

सेट गर्नुहोस् `INSPECTOR_CLI` स्थापित वा स्रोतबाट बनाइएको Inspector
2.18.0 CLI entry point को पूर्ण पथमा, त्यसपछि चलाउनुहोस्:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

यसले पृथक loopback सेवाहरू सुरु गर्छ, वास्तविक Inspector चलाउँछ र
`--transport http --protocol-era modern --connect-timeout 15000`मार्फत
उपकरणहरूको सूची देखाउँछ, प्रमाणित परीक्षण JWT प्रयोग गरी दुवै उपकरण चलाउँछ र सबै बन्द गर्छ।
यसले तपाईंको सुरक्षित गरिएको OAuth अवस्था प्रयोग गर्दैन।

## प्राधिकरण सर्भर कन्फिगर गर्नुहोस्

ठ्याक्कै देखिने नियन्त्रणका नाम प्रदायकअनुसार फरक हुन्छन्। यी क्षमताहरू कन्फिगर गर्नुहोस्:

1. तपाईंको MCP
   URL सँग ठ्याक्कै मेल खाने पहिचान भएको API वा स्रोत सर्भर बनाउनुहोस्, जसमा `/mcp`समेत समावेश होस्; उदाहरणका लागि `http://127.0.0.1:3001/mcp`.
2. RS256 पहुँच टोकन प्रयोग गर्नुहोस् र `client_id` वा `azp` दाबी समावेश गर्नुहोस्।
3. थप्नुहोस् `tool:greet` अनुमति वा स्कोप।
4. सार्वजनिक native client का लागि S256 PKCE सहितको authorization code flow सक्षम गर्नुहोस्।
5. Client ID Metadata Documents सक्षम गर्नुहोस्।
6. तुलनाका लागि मात्र Dynamic Client Registration सक्षम गर्नुहोस्।
7. प्राधिकरण सर्भरको मेटाडेटाले यी कुराहरू विज्ञापन गरेको सुनिश्चित गर्नुहोस्:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` DCR सक्षम हुँदा
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` प्रतिक्रियाहरूमा
     RFC 9207 समावेश हुँदा `iss`

### Auth0 उदाहरण

Auth0 का लागि Client ID Metadata Document Registration, OIDC Dynamic Application Registration र Resource Parameter अनुकूलता सक्षम गर्नुहोस्। एउटा API बनाउनुहोस्
जसको पहिचान ठ्याक्कै MCP URL हो, अनि थप्नुहोस्
अनुमति। `tool:greet` परीक्षण प्रयोगकर्ता र तेस्रो-पक्ष clientहरूलाई त्यो अनुमति माग्न दिनुहोस्।
प्रदायकका ड्यासबोर्ड र सुविधाहरूको उपलब्धता समयसँगै परिवर्तन हुन्छ। यी सेटिङहरू प्रयोगशालाबाहिर प्रयोग गर्नुअघि

प्रदायकको कागजात जाँच गर्नुहोस्।
नमुनाको कन्फिगरेसन गर्नुहोस्

## बनाउनुहोस्

उदाहरणबाट: `.env` bash सँग मिल्ने shell मा:

```powershell
Copy-Item .env.example .env
```

यी मानहरू सेट गर्नुहोस्:

```bash
cp .env.example .env
```

महत्त्वपूर्ण विवरणहरू:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

ठ्याक्कै मिल्नुपर्छ

- `AUTHORIZATION_SERVER_ISSUER` खोजिएको `issuer` प्राधिकरण सर्भरको मेटाडेटासँग, पछाडिको slash समेत।
  पहुँच टोकनको audience सँग मिल्नुपर्छ।
- `MCP_SERVER_URL` HTTPS प्रयोग गर्नुपर्छ, मूल पथ हुनु हुँदैन, र यो
- `CLIENT_METADATA_URL` मेटाडेटा मार्ग उपलब्ध गराउने सार्वजनिक URL हुनुपर्छ। Query string र fragment
  अस्वीकार गरिन्छन्, ताकि मार्ग र
  उस्तै रहून्। `client_id` अल्पविरामले छुट्याइएको अनुमति सूची हो। पूर्वनिर्धारित मान MCP
- `OAUTH_REDIRECT_URIS` Inspector को loopback callback हो।
  वैकल्पिक र प्रदायक-विशिष्ट हो।
- `DCR_CLIENT_ID_PREFIX` तपाईंको प्रदायकसँग भरपर्दो DCR prefix छैन भने यसलाई खाली छोड्नुहोस्।
  CIMD कागजात प्रकाशित गर्नुहोस्

## सार्वजनिक HTTPS origin लाई फर्वार्ड गर्ने टनेल सुरु गर्नुहोस्

यसमा `127.0.0.1:3001`.
त्यो origin र `CLIENT_METADATA_URL` पछि जोडिएको मानमा सेट गर्नुहोस्, त्यसपछि चलाउनुहोस्: `/client-metadata.json`दुवै खोज कागजात प्रमाणित गर्नुहोस्:

```bash
npm run build
npm start
```

health endpoint ले

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

फिर्ता गर्छ; मेटाडेटा endpointहरूले `{"status":"ok"}`JSON फिर्ता गर्छन्। जाँच गर्नुहोस्
client मेटाडेटामा र स्रोत पहिचान `client_id` सुरक्षित स्रोत मेटाडेटामा तपाईंले कन्फिगर गरेका URL सँग मेल खान्छ कि खाँदैन।
सार्वजनिक HTTPS मेटाडेटा URL बाट प्राप्त भएको

ठ्याक्कै byte-for-byte `client_id` त्यही URL सँग समान हुनुपर्छ। टोकन जारी गर्नुअघि प्राधिकरण सर्भरले कागजात र
यसको redirect URI प्रमाणीकरण गर्नुपर्छ।
प्रयोगशाला सानो राख्न यो नमुनाले एउटै प्रक्रियामा client कागजात र MCP स्रोत सर्भर होस्ट गर्छ।

> [!NOTE]
> उत्पादनमा MCP client ले स्रोत सर्भरबाट स्वतन्त्र रूपमा आफ्नो CIMD
> कागजातको स्वामित्व लिन्छ र होस्ट गर्छ।
> CIMD र DCR तुलना गर्नुहोस्

## MCP Inspector सुरु गर्नुहोस्:

Streamable HTTP प्रयोग गरेर जडान गर्नुहोस्

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector 2.18.0 लाई `http://127.0.0.1:3001/mcp`.
आधुनिक **प्रोटोकल मोडमा प्रयोग गर्नुहोस्; स्वचालित** पुरानो संस्करणमा फर्कने विकल्प नछान्नुहोस्। Registry मा 2.18.0 प्रकाशित नभएको भए
पुरानो Inspector प्रयोग गर्नुको सट्टा
[आधिकारिक रिलीज स्रोत](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
प्रयोग गर्नुहोस्।

### CIMD (सिफारिस गरिएको)

1. सार्वजनिक `CLIENT_METADATA_URL` लाई OAuth Client ID का रूपमा प्रविष्ट गर्नुहोस्।
2. अनुरोध गर्नुहोस् `tool:greet` र प्रदायकले आवश्यक ठानेका पहिचान स्कोपहरू पनि।
3. साइन-इन र सहमति पूरा गर्नुहोस्।
4. चलाउनुहोस् `registration-info`। यसले देखाउँछ `mechanism: "cimd"`.
5. चलाउनुहोस् `greet` लाई `{"name":"Ada"}`सँग। `tool:greet`हुँदा यसको पाठ नतिजा
   `Hello, Ada.` त्यो स्कोप नभएमा सर्भरले अनुरोधलाई चुनौती दिन्छ।

### DCR (अनुकूलताका लागि वैकल्पिक विधि)

1. Inspector मा सुरक्षित गरिएको OAuth अवस्था मेटाउनुहोस्।
2. OAuth Client ID खाली छोड्नुहोस्, ताकि Inspector ले विज्ञापन गरिएको
   `registration_endpoint`.
3. साइन-इन र सहमति पूरा गर्नुहोस्।
4. चलाउनुहोस् `registration-info`.
5. यदि `DCR_CLIENT_ID_PREFIX` प्रदायकले सिर्जना गरेका ID सँग मेल खान्छ भने, उपकरणले
   देखाउँछ `mechanism: "dcr"`; अन्यथा यसले सही रूपमा
   `opaque-client-id`.

पनि देखाउँछ।

```bash
npm run build
npm run register:dcr
```

दर्ता अनुरोध प्रत्यक्ष रूपमा पनि देखाउन सक्नुहुन्छ:
सहायकले फर्काइएको client ID देखाउँछ, तर client secret कहिल्यै देखाउँदैन।

## फर्काइएको कुनै पनि secret लाई संवेदनशील ठान्नुहोस् र उचित secret store मा राख्नुहोस्।

- **समस्या निवारण:** वातावरण भेरिएबल छैन `.env` जाँच गर्नुहोस् `.env.example` सँग मिल्छ कि मिल्दैन, अनि सर्भर पुनः सुरु गर्नुहोस्। सहयोग माग्दा टोकन वा secret साझा नगर्नुहोस्।
  Issuer वा audience मेल खाएन
- **कन्फिगर गरिएको issuer लाई प्रदायकको मेटाडेटासँग ठ्याक्कै तुलना गर्नुहोस्,:** पछाडिको slash समेत। टोकनको audience
  सँग मेल खानुपर्छ
  यसमा `MCP_SERVER_URL`समेत। `/mcp`.
- **स्कोप अपर्याप्त:** अनुरोध गर्नुहोस् `tool:greet` प्रदायकबाट र
  कल गर्नुअघि नयाँ टोकन प्राप्त गर्नुहोस् `greet`.
- **CIMD प्राप्त भएन:** सार्वजनिक HTTPS मेटाडेटा URL
  प्रदायकबाट पहुँचयोग्य छ र फर्काइएको URL सँग ठ्याक्कै मेल खान्छ भनी सुनिश्चित गर्नुहोस् `client_id`.
  प्रदायकको समर्थन र सहमति सेटिङ फरक हुन सक्छन्।
- **Inspector प्याकेज उपलब्ध छैन:** माथि लिङ्क गरिएको आधिकारिक स्रोत रिलीज
  प्रयोग गर्नुहोस्; स्थानीय परीक्षण समुहलाई Inspector आवश्यक पर्दैन।

काम सकिएपछि Ctrl+C थिचेर सर्भर र विकास टनेल बन्द गर्नुहोस्।

## उपकरणहरू

| उपकरण | आवश्यक स्कोप | उद्देश्य |
| --- | --- | --- |
| `registration-info` | प्रमाणित client | client ID को प्रकार देखाउनुहोस् |
| `greet` | `tool:greet` | प्रति-उपकरण प्राधिकरण देखाउनुहोस् |

## सुरक्षासम्बन्धी टिप्पणीहरू

- प्राधिकरण सर्भरको JWKS endpoint मार्फत JWT हस्ताक्षर प्रमाणीकरण गर्नुहोस्।
- Issuer र audience ठ्याक्कै मेल खानुपर्ने बनाउनुहोस्।
- म्याद समाप्ति र client ID दाबीहरू आवश्यक बनाउनुहोस्।
- अर्को स्रोतका लागि जारी गरिएको टोकन कहिल्यै स्वीकार नगर्नुहोस्।
- MCP टोकनलाई पछिल्लो API मा कहिल्यै नपठाउनुहोस्।
- DCR प्रमाणहरू तिनलाई सिर्जना गर्ने issuer सँग बाँधेर राख्नुहोस्।
- टोकन र दर्तालाई issuer अनुसार पहिचान गर्नुहोस्; परिवर्तन गर्दा पुनः दर्ता गर्नुहोस्
  प्राधिकरण सर्भरहरू। कोड आदानप्रदान गर्नुअघि, उपस्थित भएमा
  `iss` redirect गर्नुअघि अभिलेख गरिएको issuer सँग ठ्याक्कै तुलना गर्नुहोस्, यो
  विज्ञापन नगरिएको भए पनि। मेटाडेटाले समर्थन विज्ञापन गर्दा `iss` अनुपस्थित भए अस्वीकार गर्नुहोस्।
- CIMD रिडाइरेक्ट URI हरूलाई ठ्याक्कै मिलाएर प्रमाणीकरण गर्नुहोस्।
- प्राधिकरण सर्भरले CIMD URL हरू ल्याउँदा SSRF नियन्त्रणहरू लागू गर्नुहोस्।
- OAuth का लागि समाधान गरिएको ठेगाना र रिडाइरेक्टसम्बन्धी नीति लागू गर्नुहोस्/CIMD ल्याउँदा सीमित
  प्रतिक्रिया आकारहरू/समयसीमा र सीमित नेटवर्क पहुँच। यो स्थानीय प्रयोगशालाले जाँच गर्छ
  कन्फिगर गरिएका एन्डपोइन्ट स्किम र जारीकर्ताको पहिचान, सामान्य प्रयोजनको SSRF
  मनमाना सार्वजनिक मेटाडेटाका लागि नीति होइन।
- लूपब्याक
  विकास बाहेकका प्राधिकरण र मेटाडेटा एन्डपोइन्टहरूका लागि HTTPS प्रयोग गर्नुहोस्।
- प्रदायकले भरपर्दो पहिचानकर्ता परम्परा दस्तावेज नगरेसम्म अपारदर्शी क्लाइन्ट ID बाट DCR भएको
  अनुमान नगर्नुहोस्।

## हालको वायर व्यवहार

हरेक अनुरोधमा आरक्षित प्रोटोकल संस्करण, क्लाइन्ट जानकारी र क्षमताहरू हुन्छन्
मा `_meta`. HTTP का लागि थप रूपमा `MCP-Protocol-Version`, `Mcp-Method`,
र `Mcp-Name` का लागि `tools/call`आवश्यक हुन्छ। SDK ले यी फाँटहरू उपलब्ध गराउँछ र प्रमाणीकरण गर्छ।
प्रयोग गर्नुहोस् `server/discover`, होइन `initialize`; GET र DELETE ले फर्काउँछन् `405`.
सर्भरले प्रमाणीकरण गर्छ `Host` र भएमा `Origin`, प्रत्येक JWT प्रमाणित गर्छ, र
आवश्यक पर्दा आह्वान गर्नुअघि `greet` मार्फत `403 insufficient_scope` चुनौती दिन्छ।
`registration-info` प्रमाणित टोकनमा यो नभए पनि अझै काम गर्छ `tool:greet`.

SDK ले जारी गर्छ `resultType: "complete"` र क्यास गर्न मिल्ने खोजका/सूचीका
नतिजाहरूलाई पूर्वनिर्धारित रूपमा `ttlMs: 0`, `cacheScope: "private"`मा राख्छ। यो नमुनाले उपकरणहरू
मात्र देखाउँछ: स्रोतहरू, प्रम्प्टहरू, सदस्यताहरू वा MRTR अन्तर्क्रियाहरू कार्यान्वयन गरिएका छैनन्।
MRTR का लागि स्पष्ट स्थिति ह्यान्डलहरू, फाइल प्रणाली अलगाव र प्रत्येक अनुरोधको लगिङसम्बन्धी
मार्गदर्शनका लागि [मोड्युल जाँचसूची हेर्नुहोस्](../../README.md#secure-the-current-request-model).

### विरासतसम्बन्धी टिप्पणीहरू

[Roots, Sampling, Logging र DCR हटाइएका होइनन्, पदावनत गरिएका हुन्](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
वैकल्पिक DCR सहायकले दर्ता संयन्त्रहरूको तुलना गर्छ; यसले
विरासत MCP प्रोटोकल सेवा सक्षम गर्दैन। नयाँ क्लाइन्टका लागि CIMD वा पूर्व-दर्तालाई प्राथमिकता दिनुहोस्।

## सन्दर्भहरू

- [MCP प्राधिकरण विशिष्टता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP क्लाइन्ट दर्ता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP सुरक्षा उत्तम अभ्यासहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 प्राधिकरण मार्गदर्शिका](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth गतिशील क्लाइन्ट दर्ता (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth क्लाइन्ट ID मेटाडेटा दस्तावेजको मस्यौदा](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## आभार

सँगसँगै सिकाउने यस दृष्टिकोणबाट प्रेरित भएको हो
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)। यो
यस पाठ्यक्रमका लागि आधिकारिक MCP TypeScript SDK v2 प्रयोग गरेर बनाइएको मौलिक, प्रदायक-निरपेक्ष
नमुना कार्यान्वयन हो।

## तपाईंले के सिक्नुभयो

स्थानीय सर्भरले प्रत्येक अनुरोधमा टोकन प्रमाणित गर्छ र `tool:greet`
लाई `greet`का लागि आवश्यक ठान्छ। CIMD र DCR क्लाइन्ट पहिचान गर्ने वा दर्ता गर्ने तरिका हुन्; दुवैले
स्रोत सर्भरद्वारा गरिने टोकन प्रमाणीकरण वा प्राधिकरणलाई प्रतिस्थापन गर्दैनन्।

## आफ्नो यात्रा जारी राख्नुहोस्

**अघिल्लो:** [सुरक्षा पाठ](../../README.md) र
[OAuth पाठ](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**अर्को:** [Microsoft Entra सुरक्षा](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
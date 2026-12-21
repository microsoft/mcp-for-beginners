# CIMD प्राधिकरण नमूना

यह पाठ लक्षित करता है [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**वैकल्पिक उन्नत लैब। अनुमानित समय:** 60–120 मिनट, सेटअप को छोड़कर,
डाउनलोड, प्रदाता कॉन्फ़िगरेशन और क्लाउड प्रावधान। पहले पूरा करें
[सुरक्षा पाठ](../../README.md), [सरल प्रमाणीकरण](../../../03-GettingStarted/11-simple-auth/README.md),
और [OAuth पाठ](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) ।
इस लैब के लिए एक संगत बाहरी प्राधिकरण प्रदाता और सार्वजनिक
HTTPS endpoint आवश्यक है; स्थानीय परीक्षणों के लिए नहीं।
ये [उन्नत शब्द](../../README.md#terms-for-the-advanced-references)
JWT, PKCE और संबंधित प्राधिकरण अवधारणाओं को परिभाषित करते हैं।

यह TypeScript नमूना OAuth क्लाइंट द्वारा पहचान प्राप्त करने के दो तरीकों की तुलना करता है
सुरक्षित MCP सर्वर तक पहुँचने से पहले:

- **Client ID Metadata Documents (CIMD)** स्थिर HTTPS URL को
  `client_id`के रूप में उपयोग करते हैं। यह उन क्लाइंटों और प्राधिकरण
  सर्वरों के लिए पसंदीदा तरीका है जिनके बीच पहले से कोई संबंध नहीं है।
- **Dynamic Client Registration (DCR)** प्राधिकरण सर्वर से यह अनुरोध करता है कि वह जारी करे
  रनटाइम पर एक अपारदर्शी क्लाइंट ID। MCP `2026-07-28` DCR को केवल पश्चगामी
  संगतता के लिए बनाए रखता है।

यह नमूना स्थिर MCP TypeScript SDK v2 और स्टेटलेस
MCP `2026-07-28` अनुरोध मॉडल का उपयोग करता है। इसे Auth0 जैसे बाहरी OAuth 2.1/OpenID
Connect प्राधिकरण सर्वर के लिए डिज़ाइन किया गया है। MCP सर्वर एक संसाधन
सर्वर है: यह एक्सेस टोकन को मान्य करता है, लेकिन उपयोगकर्ताओं को प्रमाणित नहीं करता या टोकन जारी नहीं करता
।

**लक्ष्य:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript सर्वर/क्लाइंट/कोर **2.4.0**, Node अडैप्टर **2.1.2**, और Express
अडैप्टर **2.0.2**. सर्वर पुराने ट्रैफ़िक को अस्वीकार करता है; परीक्षण क्लाइंट
स्वचालित पुराने फ़ॉलबैक को सक्षम करने के बजाय इस
[प्राधिकरण आवश्यकताओं](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
और [सुरक्षा सर्वोत्तम तरीकों](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## सीखने के उद्देश्य

इस नमूने को पूरा करने पर, आप सक्षम होंगे:

- समझाना कि नए MCP क्लाइंटों के लिए DCR की तुलना में CIMD को प्राथमिकता क्यों दी जाती है।
- सार्वजनिक नेटिव क्लाइंट के लिए एक मान्य CIMD दस्तावेज़ प्रकाशित करना।
- OAuth डिस्कवरी और JWT सत्यापन के लिए MCP संसाधन सर्वर कॉन्फ़िगर करना।
- एक ही MCP सर्वर और प्राधिकरण सर्वर के साथ CIMD और DCR का परीक्षण करना।
- MCP टूल के भीतर OAuth स्कोप लागू करना।
- पहचानना कि क्लाइंट, संसाधन सर्वर और
  प्राधिकरण सर्वर की कौन-सी ज़िम्मेदारियाँ हैं।

## आर्किटेक्चर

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

प्राधिकरण सर्वर पंजीकरण तंत्र चुनता और मान्य करता है।
MCP सर्वर को केवल परिणामी सत्यापित `client_id` क्लेम दिखाई देता है। पथ वाला HTTPS URL
CIMD पहचानकर्ता के प्रारूप जैसा होता है; इससे यह साबित नहीं होता कि प्रदाता ने मेटाडेटा दस्तावेज़
को मान्य किया है। अपारदर्शी ID से DCR साबित नहीं होता, क्योंकि पहले से पंजीकृत क्लाइंट भी अपारदर्शी ID का उपयोग कर सकता है; वैकल्पिक
सेटिंग एक प्रदाता-विशिष्ट डेमो संकेत देती है।
`DCR_CLIENT_ID_PREFIX` सेटिंग

## पंजीकरण प्राथमिकता

ऐसे MCP क्लाइंट जो सभी तंत्रों का समर्थन करते हैं, उन्हें यह क्रम अपनाना चाहिए:

1. पहले से पंजीकृत क्लाइंट जानकारी उपलब्ध हो तो उसका उपयोग करें।
2. जब प्राधिकरण सर्वर विज्ञापित करे, तब CIMD का उपयोग करें
   `client_id_metadata_document_supported: true`.
3. फ़ॉलबैक के रूप में DCR का उपयोग तभी करें जब सर्वर विज्ञापित करे
   `registration_endpoint`.
4. यदि ऊपर दिए गए विकल्पों में से कोई भी
   उपलब्ध न हो, तो उपयोगकर्ता से पहले से पंजीकृत क्लाइंट जानकारी माँगें।

## प्रोजेक्ट लेआउट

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

## आवश्यकताएँ

- Node.js **26.14.0 LTS** या नया। स्क्रिप्ट उपयोग करती हैं `--env-file` और `--import`.
- एक OAuth 2.1/OpenID Connect प्राधिकरण सर्वर जो इनका समर्थन करता हो:
  - S256 PKCE के साथ Authorization code flow।
  - OAuth Protected Resource Metadata और Resource Indicators।
  - JWT access token और JWKS endpoint।
  - CIMD, और यदि आप पुराने फ़ॉलबैक की तुलना करना चाहते हैं तो DCR भी।
- MCP Inspector **2.18.0** या स्पष्ट रूप से आधुनिक कोई अन्य MCP `2026-07-28` क्लाइंट।
- CIMD दस्तावेज़ के लिए सार्वजनिक HTTPS URL। विकास टनल लैब
  के लिए उपयुक्त है; प्रोडक्शन में स्थिर डोमेन का उपयोग करें।

## इंस्टॉल करें और परीक्षण करें

रिपॉज़िटरी के रूट से नमूना डायरेक्टरी में जाएँ:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShell में, इसके बजाय `cd 02-Security\samples\cimd-dcr-auth` का उपयोग करें। फिर चलाएँ:

```bash
npm ci
npm run build
npm test
```

परीक्षण अस्थायी स्थानीय साइनिंग कुंजियों, लूपबैक परीक्षण जारीकर्ता और
MCP द्वारा उपयोग किए गए उसी HTTP एप्लिकेशन और JWT सत्यापक का उपयोग करते हैं `npm start`। इनके लिए किसी
प्राधिकरण सर्वर खाते की आवश्यकता नहीं है। सफल रन बिना किसी विफल परीक्षण के समाप्त होता है।
परीक्षणों में शामिल हैं:

- CIMD दस्तावेज़ का प्रारूप और URL सीमाएँ।
- URL और अपारदर्शी क्लाइंट ID का सही वर्गीकरण।
- DCR अनुरोध और प्रतिक्रिया का प्रबंधन।
- असुरक्षित नॉन-लूपबैक DCR endpoint को अस्वीकार करना।
- JWT हस्ताक्षर, जारीकर्ता, ऑडियंस, समाप्ति, क्लाइंट ID और स्कोप का सत्यापन।
- वास्तविक HTTP पर डिस्कवरी और दोनों टूल, बिना हैंडशेक या सेशन हेडर के।
- `resultType`निजी कैश संकेत, आवश्यक HTTP हेडर और `-32022` त्रुटियाँ।
- Host/Origin जाँच, Bearer पार्सिंग, टोकन अस्वीकृति और HTTP `403` स्कोप अपग्रेड।
- RFC 8707 के साथ S256 authorization-code एक्सचेंज `resource` और जारीकर्ता-कुंजीबद्ध
  आधिकारिक SDK क्लाइंट का उपयोग करके क्रेडेंशियल। फ़िक्स्चर उपयोगकर्ता की सहमति का अनुकरण करता है;
  यह इंटरैक्टिव ब्राउज़र या वास्तविक प्रदाता साइन-इन परीक्षण नहीं है।
- कोड एक्सचेंज से पहले RFC 9207 जाँच, जिसमें मौजूद `iss` विज्ञापन के बिना
  और अनुपस्थित `iss` शामिल है, जब समर्थन विज्ञापित हो।
- किसी भिन्न प्राधिकरण सर्वर को चुनने के बाद नया पंजीकरण।

फ़िक्स्चर किसी सार्वजनिक CIMD URL को फ़ेच नहीं करता और न ही प्रोडक्शन
प्राधिकरण सर्वर लागू करता है। सार्वजनिक HTTPS दस्तावेज़ होस्टिंग और आपके प्रदाता की सहमति,
CIMD सत्यापन, रीफ़्रेश टोकन नीति और डैशबोर्ड कॉन्फ़िगरेशन की अब भी
मैन्युअल रूप से पुष्टि करनी होगी।

### Inspector एकीकरण

सेट करें `INSPECTOR_CLI` किसी इंस्टॉल किए गए या स्रोत से बनाए गए Inspector के पूर्ण पथ पर
2.18.0 CLI एंट्री पॉइंट, फिर चलाएँ:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

यह अलग-थलग लूपबैक सेवाएँ शुरू करता है, वास्तविक Inspector को
`--transport http --protocol-era modern --connect-timeout 15000`के साथ चलाता है,
टूल सूचीबद्ध करता है, सत्यापित परीक्षण JWT के साथ दोनों टूल कॉल करता है और सब कुछ बंद कर देता है।
यह आपकी सहेजी हुई OAuth स्थिति का उपयोग नहीं करता।

## प्राधिकरण सर्वर कॉन्फ़िगर करें

नियंत्रणों के सटीक नाम प्रदाता के अनुसार अलग-अलग होते हैं। इन क्षमताओं को कॉन्फ़िगर करें:

1. एक API या संसाधन सर्वर बनाएँ जिसका पहचानकर्ता आपके MCP
   URL से पूरी तरह मेल खाता हो, जिसमें `/mcp`शामिल हो, उदाहरण के लिए `http://127.0.0.1:3001/mcp`.
2. RS256 एक्सेस टोकन का उपयोग करें और इसमें `client_id` या `azp` क्लेम शामिल करें।
3. जोड़ें `tool:greet` अनुमति या स्कोप।
4. सार्वजनिक नेटिव क्लाइंटों के लिए S256 PKCE के साथ authorization code flow सक्षम करें।
5. Client ID Metadata Documents सक्षम करें।
6. केवल तुलना के लिए Dynamic Client Registration सक्षम करें।
7. सुनिश्चित करें कि प्राधिकरण सर्वर मेटाडेटा में ये विज्ञापित हों:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` जब DCR सक्षम हो
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` जब प्रतिक्रियाओं में
     RFC 9207 शामिल हो `iss`

### Auth0 उदाहरण

Auth0 के लिए Client ID Metadata Document Registration, OIDC Dynamic
Application Registration और Resource Parameter compatibility सक्षम करें। एक API बनाएँ
जिसका पहचानकर्ता सटीक MCP URL हो और उसमें `tool:greet` अनुमति जोड़ें।
परीक्षण उपयोगकर्ता और तृतीय-पक्ष क्लाइंटों को उस अनुमति का अनुरोध करने दें।

प्रदाता डैशबोर्ड और सुविधाओं की उपलब्धता समय के साथ बदलती रहती है। इन सेटिंग्स को
इस लैब के बाहर उपयोग करने से पहले प्रदाता का दस्तावेज़ देखें।

## नमूना कॉन्फ़िगर करें

बनाएँ `.env` उदाहरण से:

```powershell
Copy-Item .env.example .env
```

bash-संगत शेल में:

```bash
cp .env.example .env
```

ये मान सेट करें:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

महत्वपूर्ण विवरण:

- `AUTHORIZATION_SERVER_ISSUER` का ठीक-ठीक मेल होना चाहिए `issuer` डिस्कवर किए गए
  प्राधिकरण सर्वर मेटाडेटा से, जिसमें अंत का स्लैश भी शामिल है।
- `MCP_SERVER_URL` का एक्सेस टोकन ऑडियंस से मेल खाना चाहिए।
- `CLIENT_METADATA_URL` HTTPS का उपयोग करना चाहिए, इसमें नॉन-रूट पथ होना चाहिए और यह वही
  सार्वजनिक URL होना चाहिए जो मेटाडेटा रूट उपलब्ध कराता है। क्वेरी स्ट्रिंग और फ़्रैगमेंट
  अस्वीकार किए जाते हैं, ताकि रूट और `client_id` एक जैसे बने रहें।
- `OAUTH_REDIRECT_URIS` कॉमा से अलग की गई अनुमति-सूची है। डिफ़ॉल्ट MCP
  Inspector लूपबैक कॉलबैक है।
- `DCR_CLIENT_ID_PREFIX` वैकल्पिक और प्रदाता-विशिष्ट है। इसे खाली छोड़ें, यदि
  आपके प्रदाता में कोई विश्वसनीय DCR प्रीफ़िक्स न हो।

## CIMD दस्तावेज़ प्रकाशित करें

एक टनल शुरू करें जो उसके सार्वजनिक HTTPS origin को फ़ॉरवर्ड करे `127.0.0.1:3001`.
सेट करें `CLIENT_METADATA_URL` उस origin के साथ-साथ `/client-metadata.json`पर, फिर चलाएँ:

```bash
npm run build
npm start
```

दोनों डिस्कवरी दस्तावेज़ों की पुष्टि करें:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

हेल्थ endpoint लौटाता है `{"status":"ok"}`; मेटाडेटा endpoint लौटाते हैं
JSON। क्लाइंट मेटाडेटा में `client_id` और संरक्षित संसाधन मेटाडेटा में संसाधन पहचानकर्ता
को अपने कॉन्फ़िगर किए गए URL से मिलाकर जाँचें।

सार्वजनिक HTTPS मेटाडेटा URL से लौटाया गया `client_id` उस URL के बाइट-टू-बाइट
एक जैसा होना चाहिए। टोकन जारी करने से पहले प्राधिकरण सर्वर को दस्तावेज़ और
उसके redirect URI को मान्य करना होगा।

> [!NOTE]
> लैब को छोटा रखने के लिए नमूना क्लाइंट दस्तावेज़ और MCP संसाधन सर्वर को एक ही प्रक्रिया में होस्ट करता है
> । प्रोडक्शन में MCP क्लाइंट अपने CIMD दस्तावेज़ का स्वामित्व रखता है और उसे संसाधन सर्वर से स्वतंत्र रूप से
> होस्ट करता है।

## CIMD और DCR की तुलना करें

MCP Inspector शुरू करें:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Streamable HTTP का उपयोग करें और इससे कनेक्ट करें `http://127.0.0.1:3001/mcp`.
Inspector 2.18.0 को **आधुनिक** प्रोटोकॉल मोड में उपयोग करें; स्वचालित
पुराना फ़ॉलबैक न चुनें। यदि रजिस्ट्री ने 2.18.0 प्रकाशित नहीं किया है, तो
[आधिकारिक रिलीज़ स्रोत](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
का उपयोग करें, किसी पुराने Inspector को विकल्प के रूप में न लें।

### CIMD (पसंदीदा)

1. सार्वजनिक `CLIENT_METADATA_URL` को OAuth Client ID के रूप में दर्ज करें।
2. अनुरोध करें `tool:greet` और आपके प्रदाता द्वारा आवश्यक कोई भी पहचान स्कोप।
3. साइन-इन और सहमति पूरी करें।
4. कॉल करें `registration-info`। यह रिपोर्ट करता है `mechanism: "cimd"`.
5. कॉल करें `greet` के साथ `{"name":"Ada"}`के साथ `tool:greet`, इसका टेक्स्ट परिणाम है
   `Hello, Ada.` उस स्कोप के बिना, सर्वर अनुरोध को चुनौती देता है।

### DCR (संगतता फ़ॉलबैक)

1. Inspector की सहेजी हुई OAuth स्थिति साफ़ करें।
2. OAuth Client ID खाली छोड़ें, ताकि Inspector विज्ञापित
   `registration_endpoint`.
3. साइन-इन और सहमति पूरी करें।
4. कॉल करें `registration-info`.
5. यदि `DCR_CLIENT_ID_PREFIX` प्रदाता द्वारा जनरेट की गई IDs से मेल खाता है, तो टूल
   रिपोर्ट करता है `mechanism: "dcr"`; अन्यथा यह सही रूप से रिपोर्ट करता है
   `opaque-client-id`.

आप पंजीकरण अनुरोध को सीधे भी प्रदर्शित कर सकते हैं:

```bash
npm run build
npm run register:dcr
```

हेल्पर लौटाई गई क्लाइंट ID दिखाता है, लेकिन क्लाइंट सीक्रेट कभी नहीं दिखाता।
लौटाए गए किसी भी सीक्रेट को संवेदनशील मानें और उचित सीक्रेट स्टोर में रखें।

## समस्या निवारण

- **पर्यावरण वेरिएबल अनुपलब्ध है:** जाँचें `.env` का मिलान करें `.env.example` से और
  सर्वर रीस्टार्ट करें। सहायता माँगते समय टोकन या सीक्रेट साझा न करें।
- **जारीकर्ता या ऑडियंस मेल नहीं खाते:** कॉन्फ़िगर किए गए जारीकर्ता की तुलना करें,
  अंत के स्लैश सहित, प्रदाता मेटाडेटा से। टोकन ऑडियंस
  का मेल होना चाहिए `MCP_SERVER_URL`से, जिसमें `/mcp`.
- **अपर्याप्त स्कोप:** अनुरोध करें `tool:greet` प्रदाता से और प्राप्त करें
  कॉल करने से पहले नया टोकन `greet`.
- **CIMD फ़ेच नहीं हुआ:** पुष्टि करें कि सार्वजनिक HTTPS मेटाडेटा URL
  प्रदाता के लिए पहुँच योग्य है और उसके लौटाए गए `client_id`.
  से ठीक-ठीक मेल खाता है। प्रदाता का समर्थन और सहमति सेटिंग अलग-अलग होती हैं।
- **Inspector पैकेज उपलब्ध नहीं है:** ऊपर लिंक किए गए आधिकारिक स्रोत रिलीज़ का
  उपयोग करें; स्थानीय परीक्षण सुइट के लिए Inspector आवश्यक नहीं है।

समाप्त होने पर Ctrl+C से सर्वर रोकें और विकास टनल बंद करें।

## टूल

| टूल | आवश्यक स्कोप | उद्देश्य |
| --- | --- | --- |
| `registration-info` | सत्यापित क्लाइंट | क्लाइंट ID का प्रकार बताएँ |
| `greet` | `tool:greet` | प्रति-टूल प्राधिकरण प्रदर्शित करें |

## सुरक्षा संबंधी नोट

- प्राधिकरण सर्वर के JWKS endpoint के माध्यम से JWT हस्ताक्षरों को मान्य करें।
- जारीकर्ता और ऑडियंस का सटीक मिलान आवश्यक करें।
- समाप्ति और क्लाइंट ID क्लेम आवश्यक करें।
- किसी भिन्न संसाधन के लिए जारी टोकन कभी स्वीकार न करें।
- MCP टोकन को कभी किसी डाउनस्ट्रीम API तक न पहुँचाएँ।
- DCR क्रेडेंशियल को उन्हें बनाने वाले जारीकर्ता से संबद्ध रखें।
- टोकन और पंजीकरण को जारीकर्ता के आधार पर कुंजीबद्ध करें; बदलते समय फिर से पंजीकरण करें
  प्राधिकरण सर्वर। कोड का एक्सचेंज करने से पहले, मौजूद किसी भी
  `iss` की तुलना रीडायरेक्ट करने से पहले दर्ज किए गए जारीकर्ता से सटीक रूप से करें, भले ही उसका
  विज्ञापन न किया गया हो। अनुपस्थित `iss` को अस्वीकार करें, जब मेटाडेटा समर्थन का विज्ञापन करता हो।
- CIMD रीडायरेक्ट URI का सटीक मिलान करके सत्यापन करें।
- जब कोई प्राधिकरण सर्वर CIMD URL फ़ेच करे, तो SSRF नियंत्रण लागू करें।
- OAuth के लिए समाधान किए गए पतों और रीडायरेक्ट नीति को लागू करें/CIMD फ़ेच पर, सीमित
  प्रतिक्रिया आकार/टाइमआउट और प्रतिबंधित नेटवर्क आउटबाउंड। यह स्थानीय लैब जाँचती है
  कॉन्फ़िगर किए गए एंडपॉइंट स्कीम और जारीकर्ता की पहचान, न कि मनमाने सार्वजनिक मेटाडेटा के लिए सामान्य-उद्देश्य वाली SSRF
  नीति।
- लूपबैक
  डेवलपमेंट के बाहर प्राधिकरण और मेटाडेटा एंडपॉइंट के लिए HTTPS का उपयोग करें।
- जब तक प्रदाता कोई विश्वसनीय पहचानकर्ता परंपरा दस्तावेज़ित न करे, तब तक अपारदर्शी क्लाइंट ID से DCR का अनुमान
  न लगाएँ।

## वर्तमान वायर व्यवहार

हर अनुरोध में आरक्षित प्रोटोकॉल संस्करण, क्लाइंट जानकारी और क्षमताएँ शामिल होती हैं
में `_meta`। HTTP के लिए इसके अतिरिक्त आवश्यक है `MCP-Protocol-Version`, `Mcp-Method`,
और `Mcp-Name` के लिए `tools/call`। SDK इन फ़ील्ड को प्रदान करता है और सत्यापित करता है।
उपयोग करें `server/discover`न कि `initialize`; GET और DELETE लौटाते हैं `405`.
सर्वर सत्यापित करता है `Host` और मौजूद होने पर `Origin`, हर JWT का सत्यापन करता है, और
चुनौती देता है `greet` के साथ `403 insufficient_scope` आवश्यकता होने पर आह्वान से पहले।
`registration-info` अब भी ऐसे सत्यापित टोकन के साथ काम करता है जिसमें `tool:greet`.

SDK जारी करता है `resultType: "complete"` और कैश किए जा सकने वाले डिस्कवरी/सूची
के परिणामों के लिए डिफ़ॉल्ट रूप से `ttlMs: 0`, `cacheScope: "private"`पर सेट करता है। यह नमूना केवल टूल का विज्ञापन करता है
: इसमें संसाधन, प्रॉम्प्ट, सब्सक्रिप्शन या MRTR इंटरैक्शन लागू नहीं किए गए हैं।
MRTR के लिए, स्पष्ट स्थिति हैंडल, फ़ाइल सिस्टम पृथक्करण और प्रति-अनुरोध लॉगिंग संबंधी
मार्गदर्शन के लिए देखें [मॉड्यूल चेकलिस्ट](../../README.md#secure-the-current-request-model).

### विरासत संबंधी नोट

[Roots, Sampling, Logging और DCR को अप्रचलित घोषित किया गया है, हटाया नहीं गया](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
वैकल्पिक DCR हेल्पर पंजीकरण तंत्रों की तुलना करता है; यह
विरासत MCP प्रोटोकॉल सर्विंग सक्षम नहीं करता। नए क्लाइंट के लिए CIMD या पूर्व-पंजीकरण को प्राथमिकता दें।

## संदर्भ

- [MCP प्राधिकरण विनिर्देश](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP क्लाइंट पंजीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP सुरक्षा के सर्वोत्तम तरीके](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 प्राधिकरण मार्गदर्शिका](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth डायनेमिक क्लाइंट पंजीकरण (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth क्लाइंट ID मेटाडेटा दस्तावेज़ का मसौदा](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## आभार

साथ-साथ सिखाने का यह तरीका इससे प्रेरित था
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). यह
इस पाठ्यक्रम के लिए आधिकारिक MCP TypeScript SDK v2 के साथ बनाया गया एक मौलिक, प्रदाता-निरपेक्ष कार्यान्वयन
नमूना है।

## आपने क्या सीखा

स्थानीय सर्वर हर अनुरोध पर टोकन का सत्यापन करता है और आवश्यक करता है `tool:greet`
के लिए `greet`। CIMD और DCR क्लाइंट की पहचान करने या उसे पंजीकृत करने के तरीके हैं; इनमें से कोई भी
संसाधन सर्वर द्वारा टोकन सत्यापन या प्राधिकरण का स्थान नहीं लेता।

## अपनी यात्रा जारी रखें

**पिछला:** [सुरक्षा पाठ](../../README.md) और
[OAuth पाठ](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**अगला:** [Microsoft Entra सुरक्षा](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
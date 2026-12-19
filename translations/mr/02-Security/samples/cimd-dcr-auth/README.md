# CIMD अधिकृतता नमुना

हा धडा यासाठी आहे [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**पर्यायी प्रगत प्रयोगशाळा. अंदाजे वेळ:** सेटअप वगळून 60–120 मिनिटे,
डाउनलोड, प्रदाता कॉन्फिगरेशन आणि क्लाउड तरतूद यांसह. प्रथम हे पूर्ण करा:
[सुरक्षा धडा](../../README.md), [साधे प्रमाणीकरण](../../../03-GettingStarted/11-simple-auth/README.md),
आणि [OAuth धडा](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) पूर्ण करा.
या प्रयोगशाळेसाठी सुसंगत बाह्य अधिकृतता प्रदाता आणि सार्वजनिक
HTTPS एंडपॉइंट आवश्यक आहे; स्थानिक चाचण्यांसाठी नाही.
ही [प्रगत संज्ञा](../../README.md#terms-for-the-advanced-references)
JWT, PKCE आणि संबंधित अधिकृतता संकल्पना स्पष्ट करतात.

हा TypeScript नमुना संरक्षित MCP सर्व्हरमध्ये प्रवेश करण्यापूर्वी OAuth क्लायंट ओळख कशी मिळवू शकतो याचे दोन मार्ग तुलना करतो
:

- **क्लायंट आयडी मेटाडेटा दस्तऐवज (CIMD)** स्थिर HTTPS URL चा वापर
  `client_id`म्हणून करतात. क्लायंट आणि अधिकृतता
  सर्व्हरमध्ये आधीपासून संबंध नसताना ही पसंतीची पद्धत आहे.
- **डायनॅमिक क्लायंट नोंदणी (DCR)** अधिकृतता सर्व्हरला तयार करण्यास सांगते
  रनटाइममध्ये अपारदर्शक क्लायंट आयडी. MCP `2026-07-28` DCR फक्त मागील आवृत्त्यांशी
  सुसंगततेसाठी राखून ठेवते.

हा नमुना स्थिर MCP TypeScript SDK v2 आणि स्टेटलेस
MCP `2026-07-28` विनंती मॉडेल वापरतो. तो Auth0 सारख्या बाह्य OAuth 2.1/OpenID
Connect अधिकृतता सर्व्हरसाठी तयार केला आहे. MCP सर्व्हर हा संसाधन
सर्व्हर आहे: तो ॲक्सेस टोकनची पडताळणी करतो, पण वापरकर्त्यांचे प्रमाणीकरण किंवा टोकन जारी करत
नाही.

**लक्ष्य:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript सर्व्हर/क्लायंट/कोर **2.4.0**, Node अडॅप्टर **2.1.2**, आणि Express
अडॅप्टर **2.0.2**. सर्व्हर जुन्या ट्रॅफिकला नकार देतो; चाचणी क्लायंट्स
स्वयंचलित जुन्या पर्यायाकडे परत जाण्याऐवजी आवृत्ती
[अधिकृततेच्या आवश्यकता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
आणि [सुरक्षा सर्वोत्तम पद्धती](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## शिकण्याची उद्दिष्टे

हा नमुना पूर्ण केल्यानंतर, तुम्ही हे करू शकाल:

- नवीन MCP क्लायंटसाठी DCR पेक्षा CIMD का पसंतीचे आहे हे स्पष्ट करा.
- सार्वजनिक नेटिव्ह क्लायंटसाठी वैध CIMD दस्तऐवज प्रकाशित करा.
- OAuth शोध आणि JWT पडताळणीसाठी MCP संसाधन सर्व्हर कॉन्फिगर करा.
- एकाच MCP सर्व्हर आणि अधिकृतता सर्व्हरसह CIMD आणि DCR वापरून पाहा.
- MCP टूलमध्ये OAuth स्कोप लागू करा.
- क्लायंट, संसाधन सर्व्हर आणि
  अधिकृतता सर्व्हर यांच्या जबाबदाऱ्या ओळखा.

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

नोंदणीची पद्धत अधिकृतता सर्व्हर निवडतो आणि तिची पडताळणी करतो.
MCP सर्व्हरला फक्त परिणामी पडताळलेला `client_id` दावा दिसतो. पथ असलेला HTTPS URL
CIMD आयडीचा आकार दर्शवतो; परंतु प्रदात्याने मेटाडेटा दस्तऐवजाची
पडताळणी केली हे सिद्ध होत नाही. अपारदर्शक आयडीवरून DCR सिद्ध होत नाही, कारण पूर्वनोंदणीकृत क्लायंटही अपारदर्शक आयडी वापरू शकतो; पर्यायी
नोंदणीकृत क्लायंटदेखील अपारदर्शक आयडी वापरू शकतो; पर्यायी
`DCR_CLIENT_ID_PREFIX` सेटिंग प्रदाता-विशिष्ट डेमो संकेत देते.

## नोंदणी प्राधान्यक्रम

सर्व पद्धतींना समर्थन देणाऱ्या MCP क्लायंटनी हा क्रम वापरावा:

1. पूर्वनोंदणीकृत क्लायंटची माहिती आधीपासून उपलब्ध असल्यास ती वापरा.
2. अधिकृतता सर्व्हर जाहिरात करत असल्यास CIMD वापरा
   `client_id_metadata_document_supported: true`.
3. सर्व्हर जाहिरात करत असल्यासच पर्यायी पद्धत म्हणून DCR वापरा
   `registration_endpoint`.
4. वरीलपैकी काहीही
   उपलब्ध नसल्यास वापरकर्त्याकडून पूर्वनोंदणीकृत क्लायंटची माहिती मागा.

## प्रकल्पाची रचना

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

## पूर्वतयारी

- Node.js **26.14.0 LTS** किंवा त्यानंतरची आवृत्ती. स्क्रिप्ट्स वापरतात `--env-file` आणि `--import`.
- OAuth 2.1/OpenID Connect अधिकृतता सर्व्हर, जो खालील बाबींना समर्थन देतो:
  - S256 PKCE सह Authorization code flow.
  - OAuth Protected Resource Metadata आणि Resource Indicators.
  - JWT ॲक्सेस टोकन आणि JWKS एंडपॉइंट.
  - CIMD, तसेच मागील आवृत्तीतील पर्यायाची तुलना करायची असल्यास DCR.
- MCP Inspector **2.18.0** किंवा अन्य स्पष्टपणे आधुनिक MCP `2026-07-28` क्लायंट.
- CIMD दस्तऐवजासाठी सार्वजनिक HTTPS URL. विकासासाठी टनेल
  या प्रयोगशाळेसाठी योग्य आहे; उत्पादनासाठी स्थिर डोमेन वापरा.

## स्थापना आणि चाचणी

रिपॉझिटरीच्या मूळ फोल्डरमधून नमुना निर्देशिकेत जा:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShell मध्ये, त्याऐवजी `cd 02-Security\samples\cimd-dcr-auth` वापरा. मग चालवा:

```bash
npm ci
npm run build
npm test
```

चाचण्यांमध्ये तात्पुरत्या स्थानिक साइनिंग की, लूपबॅक चाचणी issuer आणि
याच HTTP ॲप्लिकेशन व JWT पडताळकाचा वापर होतो, जो `npm start`द्वारे वापरला जातो. त्यासाठी
अधिकृतता सर्व्हर खाते आवश्यक नाही. चाचणी यशस्वी झाल्यास कोणतीही चाचणी अयशस्वी न होता प्रक्रिया पूर्ण होते.
चाचण्यांमध्ये खालील बाबी समाविष्ट आहेत:

- CIMD दस्तऐवजाचा आकार आणि URL संबंधी बंधने.
- URL आणि अपारदर्शक क्लायंट आयडींचे योग्य वर्गीकरण.
- DCR विनंती आणि प्रतिसाद हाताळणी.
- असुरक्षित, लूपबॅक नसलेल्या DCR एंडपॉइंटना नकार.
- JWT स्वाक्षरी, issuer, audience, कालबाह्यता, क्लायंट आयडी आणि स्कोप पडताळणी.
- प्रत्यक्ष HTTP द्वारे शोध आणि दोन्ही टूल्स; हँडशेक किंवा सेशन हेडर्सशिवाय.
- `resultType`, खाजगी कॅशे संकेत, आवश्यक HTTP हेडर्स आणि `-32022` त्रुटी.
- Host/Origin तपासण्या, Bearer पार्सिंग, टोकन नकार आणि HTTP `403` स्कोप वाढ.
- RFC 8707 सह S256 authorization-code देवाणघेवाण `resource` आणि issuer-आधारित
  अधिकृत SDK क्लायंट वापरणारी क्रेडेन्शियल्स. फिक्स्चर वापरकर्त्याच्या संमतीचे अनुकरण करते;
  ही परस्परसंवादी ब्राउझर किंवा प्रत्यक्ष प्रदात्याच्या साइन-इनची चाचणी नाही.
- कोड देवाणघेवाणीपूर्वी RFC 9207 तपासण्या; त्यात उपस्थित `iss` जाहिरात
  नसताना आणि समर्थनाची जाहिरात केल्यावर `iss` गहाळ असणे यांचा समावेश आहे.
- वेगळा अधिकृतता सर्व्हर निवडल्यानंतर नवीन नोंदणी.

फिक्स्चर सार्वजनिक CIMD URL वरून माहिती घेत नाही किंवा उत्पादनासाठीचा
अधिकृतता सर्व्हर लागू करत नाही. सार्वजनिक HTTPS दस्तऐवज होस्टिंग आणि तुमच्या प्रदात्याची संमती,
CIMD पडताळणी, रिफ्रेश-टोकन धोरण आणि डॅशबोर्ड कॉन्फिगरेशनची अजूनही
स्वतः पडताळणी करणे आवश्यक आहे.

### Inspector एकत्रीकरण

सेट करा `INSPECTOR_CLI` स्थापित किंवा सोर्समधून बिल्ड केलेल्या Inspector
2.18.0 CLI एंट्री पॉइंटचा परिपूर्ण पथ, मग चालवा:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

यामुळे वेगळ्या लूपबॅक सेवा सुरू होतात, प्रत्यक्ष Inspector चालतो आणि
`--transport http --protocol-era modern --connect-timeout 15000`याद्या दाखवतो
टूल्सना पडताळलेल्या चाचणी JWT सह कॉल करतो आणि सर्वकाही बंद करतो.
तो तुमची जतन केलेली OAuth स्थिती वापरत नाही.

## अधिकृतता सर्व्हर कॉन्फिगर करा

प्रदात्यानुसार नियंत्रणांची अचूक नावे बदलतात. या क्षमता कॉन्फिगर करा:

1. असा API किंवा संसाधन सर्व्हर तयार करा, ज्याचा आयडेंटिफायर तुमच्या MCP
   URL शी तंतोतंत जुळतो, त्यात `/mcp`समाविष्ट असून, उदाहरणार्थ `http://127.0.0.1:3001/mcp`.
2. RS256 ॲक्सेस टोकन वापरा आणि त्यात `client_id` किंवा `azp` दावा समाविष्ट करा.
3. जोडा `tool:greet` परवानगी किंवा स्कोप.
4. सार्वजनिक नेटिव्ह क्लायंटसाठी S256 PKCE सह authorization code flow सक्षम करा.
5. Client ID Metadata Documents सक्षम करा.
6. फक्त तुलनेसाठी Dynamic Client Registration सक्षम करा.
7. अधिकृतता सर्व्हरच्या मेटाडेटामध्ये खालील जाहिरात असल्याची खात्री करा:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` DCR सक्षम असताना
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` प्रतिसादांमध्ये
     RFC 9207 समाविष्ट असताना `iss`

### Auth0 उदाहरण

Auth0 साठी Client ID Metadata Document Registration, OIDC Dynamic
Application Registration आणि Resource Parameter सुसंगतता सक्षम करा. असा API तयार करा
ज्याचा आयडेंटिफायर अचूक MCP URL आहे आणि त्यात `tool:greet` परवानगी जोडा.
चाचणी वापरकर्ता आणि तृतीय-पक्ष क्लायंटना त्या परवानगीची विनंती करू द्या.

प्रदात्यांचे डॅशबोर्ड आणि उपलब्ध वैशिष्ट्ये काळानुसार बदलतात. या सेटिंग्ज
या प्रयोगशाळेबाहेर वापरण्यापूर्वी प्रदात्याचे दस्तऐवज तपासा.

## नमुना कॉन्फिगर करा

तयार करा `.env` उदाहरणावरून:

```powershell
Copy-Item .env.example .env
```

bash-सुसंगत शेलवर:

```bash
cp .env.example .env
```

ही मूल्ये सेट करा:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

महत्त्वाचे तपशील:

- `AUTHORIZATION_SERVER_ISSUER` अगदी तंतोतंत जुळले पाहिजे `issuer` शोधलेल्या
  अधिकृतता सर्व्हरच्या मेटाडेटामधील, शेवटच्या स्लॅशसह.
- `MCP_SERVER_URL` ॲक्सेस टोकनच्या audience शी जुळले पाहिजे.
- `CLIENT_METADATA_URL` HTTPS वापरणे, रूट नसलेला पथ असणे आणि तो
  मेटाडेटा रूट पुरवणारा सार्वजनिक URL असणे आवश्यक आहे. क्वेरी स्ट्रिंग आणि फ्रॅगमेंट्स
  नाकारले जातात, त्यामुळे रूट आणि `client_id` समान राहतात.
- `OAUTH_REDIRECT_URIS` ही स्वल्पविरामाने विभक्त केलेली अनुमती यादी आहे. डीफॉल्ट MCP
  Inspector लूपबॅक कॉलबॅक आहे.
- `DCR_CLIENT_ID_PREFIX` पर्यायी आणि प्रदाता-विशिष्ट आहे. जर
  तुमच्या प्रदात्याकडे विश्वासार्ह DCR उपसर्ग नसेल, तर ते रिकामे ठेवा.

## CIMD दस्तऐवज प्रकाशित करा

सार्वजनिक HTTPS मूळ पत्त्याला फॉरवर्ड करणारा टनेल सुरू करा `127.0.0.1:3001`.
सेट करा `CLIENT_METADATA_URL` त्या पत्त्यासह `/client-metadata.json`आणि मग चालवा:

```bash
npm run build
npm start
```

दोन्ही शोध दस्तऐवज तपासा:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

हेल्थ एंडपॉइंट परत करतो `{"status":"ok"}`; मेटाडेटा एंडपॉइंट्स परत करतात
JSON. क्लायंट मेटाडेटामधील `client_id` आणि संरक्षित संसाधन मेटाडेटामधील संसाधन आयडेंटिफायर तपासा
आणि ते तुमच्या कॉन्फिगर केलेल्या URL शी जुळतात याची खात्री करा.

सार्वजनिक HTTPS मेटाडेटा URL द्वारे `client_id` परत केलेले मूल्य त्या URL शी बाइट-टू-बाइट
तंतोतंत समान असले पाहिजे. टोकन जारी करण्यापूर्वी अधिकृतता सर्व्हरने दस्तऐवज आणि
त्याच्या redirect URI ची पडताळणी केली पाहिजे.

> [!NOTE]
> प्रयोगशाळा सोपी ठेवण्यासाठी नमुना एकाच प्रक्रियेत क्लायंट दस्तऐवज आणि MCP संसाधन सर्व्हर होस्ट करतो.
> उत्पादनात, MCP क्लायंट स्वतःचा CIMD दस्तऐवज संसाधन सर्व्हरपासून
> स्वतंत्रपणे मालकीचा ठेवतो आणि होस्ट करतो.

## CIMD आणि DCR यांची तुलना करा

MCP Inspector सुरू करा:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Streamable HTTP वापरा आणि याच्याशी कनेक्ट करा `http://127.0.0.1:3001/mcp`.
Inspector 2.18.0 मध्ये **आधुनिक** प्रोटोकॉल मोड वापरा; स्वयंचलित
जुना पर्याय निवडू नका. रजिस्ट्रीमध्ये 2.18.0 उपलब्ध नसल्यास,
[अधिकृत रिलीझ सोर्स](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
जुन्या Inspector ऐवजी वापरा.

### CIMD (पसंतीची)

1. सार्वजनिक `CLIENT_METADATA_URL` OAuth Client ID म्हणून द्या.
2. विनंती करा `tool:greet` आणि तुमच्या प्रदात्याला आवश्यक असलेले कोणतेही ओळख स्कोप.
3. साइन-इन आणि संमती पूर्ण करा.
4. कॉल करा `registration-info`. ते अहवाल देते `mechanism: "cimd"`.
5. कॉल करा `greet` यासह `{"name":"Ada"}`सह `tool:greet`, त्याचा मजकूर परिणाम असा आहे
   `Hello, Ada.` हा स्कोप नसल्यास, सर्व्हर विनंतीला आव्हान देतो.

### DCR (सुसंगततेसाठी पर्यायी पद्धत)

1. Inspector ची जतन केलेली OAuth स्थिती पुसून टाका.
2. OAuth Client ID रिकामे ठेवा, जेणेकरून Inspector जाहिरात केलेली पद्धत वापरू शकेल
   `registration_endpoint`.
3. साइन-इन आणि संमती पूर्ण करा.
4. कॉल करा `registration-info`.
5. जर `DCR_CLIENT_ID_PREFIX` प्रदात्याने तयार केलेल्या आयडींशी जुळत असेल, तर टूल
   अहवाल देते `mechanism: "dcr"`; अन्यथा ते योग्यरीत्या अहवाल देते
   `opaque-client-id`.

नोंदणी विनंती थेट दाखवूनही तुम्ही हे प्रात्यक्षिक करू शकता:

```bash
npm run build
npm run register:dcr
```

हेल्पर परत केलेला क्लायंट आयडी दाखवतो, पण क्लायंट सिक्रेट कधीही दाखवत नाही.
परत आलेल्या कोणत्याही सिक्रेटला संवेदनशील समजा आणि योग्य सिक्रेट स्टोअरमध्ये ठेवा.

## समस्यानिवारण

- **पर्यावरण व्हेरिएबल गहाळ:** तपासा `.env` याची तुलना `.env.example` आणि
  सर्व्हर पुन्हा सुरू करा. मदत मागताना टोकन किंवा सिक्रेट शेअर करू नका.
- **Issuer किंवा audience जुळत नाही:** कॉन्फिगर केलेला issuer तंतोतंत जुळतो का याची तुलना करा,
  शेवटच्या स्लॅशसह, प्रदात्याच्या मेटाडेटाशी. टोकनचे audience
  जुळले पाहिजे `MCP_SERVER_URL`, यासह `/mcp`.
- **अपुरा स्कोप:** विनंती करा `tool:greet` प्रदात्याकडून आणि मिळवा
  कॉल करण्यापूर्वी नवीन टोकन `greet`.
- **CIMD मिळवले जात नाही:** सार्वजनिक HTTPS मेटाडेटा URL
  प्रदात्याला उपलब्ध आहे आणि त्याने परत केलेल्या URL शी तंतोतंत जुळते याची खात्री करा `client_id`.
  प्रदात्याचे समर्थन आणि संमती सेटिंग्ज वेगवेगळी असतात.
- **Inspector पॅकेज उपलब्ध नाही:** वर लिंक केलेला अधिकृत सोर्स रिलीझ
  वापरा; स्थानिक चाचणी संचासाठी Inspector आवश्यक नाही.

पूर्ण झाल्यावर Ctrl+C वापरून सर्व्हर थांबवा आणि विकास टनेल बंद करा.

## टूल्स

| टूल | आवश्यक स्कोप | उद्देश |
| --- | --- | --- |
| `registration-info` | पडताळलेला क्लायंट | क्लायंट आयडीचा प्रकार कळवा |
| `greet` | `tool:greet` | प्रति-टूल अधिकृतता दाखवा |

## सुरक्षा टिपा

- अधिकृतता सर्व्हरच्या JWKS एंडपॉइंटद्वारे JWT स्वाक्षऱ्यांची पडताळणी करा.
- Issuer आणि audience तंतोतंत जुळणे आवश्यक ठेवा.
- कालबाह्यता आणि क्लायंट आयडी दावे आवश्यक ठेवा.
- वेगळ्या संसाधनासाठी जारी केलेले टोकन कधीही स्वीकारू नका.
- MCP टोकन पुढील API कडे कधीही पाठवू नका.
- DCR क्रेडेन्शियल्स ती तयार करणाऱ्या issuer शी बांधून ठेवा.
- टोकन आणि नोंदण्या issuer नुसार ओळखा; बदलताना पुन्हा नोंदणी करा
  अधिकृतता सर्व्हर. कोडची देवाणघेवाण करण्यापूर्वी, उपस्थित असलेले कोणतेही
  `iss` रीडायरेक्ट करण्यापूर्वी नोंदवलेल्या issuer शी तंतोतंत जुळवा, जरी त्याची
  जाहिरात केलेली नसली तरी. गहाळ `iss` मेटाडेटामध्ये समर्थनाची जाहिरात असल्यास नाकारा.
- CIMD रीडायरेक्ट URI चे अचूक जुळणी करून प्रमाणीकरण करा.
- अधिकृतता सर्व्हर CIMD URL आणत असताना SSRF नियंत्रण लागू करा.
- OAuth साठी निराकरण केलेल्या पत्त्यांवरील आणि रीडायरेक्टवरील धोरण लागू करा/CIMD आणण्याच्या बाबतीत, मर्यादित
  प्रतिसाद आकार/टाइमआउट आणि प्रतिबंधित नेटवर्क इग्रेशन. ही स्थानिक लॅब
  कॉन्फिगर केलेल्या एंडपॉइंट स्कीम आणि जारीकर्त्याची ओळख तपासते; सामान्य उद्देशाचे SSRF
  मनमानी सार्वजनिक मेटाडेटासाठी धोरण तपासत नाही.
- लूपबॅकच्या बाहेरील अधिकृतता आणि मेटाडेटा एंडपॉइंटसाठी HTTPS वापरा
  विकास.
- प्रदाता विश्वसनीय ओळखकर्ता परंपरा स्पष्ट करत नसेल, तर अपारदर्शक क्लायंट ID वरून DCR गृहीत धरू
  नका.

## सध्याचे वायर वर्तन

प्रत्येक विनंतीमध्ये राखीव प्रोटोकॉल आवृत्ती, क्लायंटची माहिती आणि क्षमता असतात
मध्ये `_meta`. HTTP साठी याव्यतिरिक्त `MCP-Protocol-Version`, `Mcp-Method`,
आणि `Mcp-Name` साठी `tools/call`. SDK ही फील्ड पुरवते आणि त्यांची पडताळणी करते.
वापरा `server/discover`, नव्हे `initialize`; GET आणि DELETE प्रतिसाद देतात `405`.
सर्व्हर पडताळतो `Host` आणि उपलब्ध असल्यास `Origin`, प्रत्येक JWT ची पडताळणी करतो आणि
आवश्यकतेनुसार आवाहनापूर्वी `greet` ला `403 insufficient_scope` सह आव्हान देतो.
`registration-info` तरीही पडताळलेला टोकन वापरून कार्य करते, जरी त्यात `tool:greet`.

SDK पाठवते `resultType: "complete"` आणि कॅशे करता येण्याजोग्या शोधाचे डीफॉल्ट/यादी
निकालांसाठी `ttlMs: 0`, `cacheScope: "private"`असते. हा नमुना फक्त टूल्सची जाहिरात करतो
: संसाधने, प्रॉम्प्ट, सदस्यता किंवा MRTR परस्परसंवाद अंमलात आणलेले नाहीत.
MRTR साठी, स्पष्ट स्थिती हँडल्स, फाइलसिस्टम विलगीकरण आणि प्रत्येक विनंतीचे लॉगिंग याविषयीचे
मार्गदर्शन पाहण्यासाठी [मॉड्यूल तपासणीसूची](../../README.md#secure-the-current-request-model).

### जुन्या आवृत्तीच्या नोंदी

[Roots, Sampling, Logging आणि DCR नापसंत केले आहेत; काढून टाकलेले नाहीत](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
पर्यायी DCR हेल्पर नोंदणी यंत्रणांची तुलना करतो; तो
जुना MCP प्रोटोकॉल सेवा देणे सक्षम करत नाही. नवीन क्लायंटसाठी CIMD किंवा पूर्वनोंदणीला प्राधान्य द्या.

## संदर्भ

- [MCP अधिकृतता तपशील](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP क्लायंट नोंदणी](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP सुरक्षा सर्वोत्तम पद्धती](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 अधिकृतता मार्गदर्शक](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth डायनॅमिक क्लायंट नोंदणी (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth क्लायंट ID मेटाडेटा दस्तऐवजाचा मसुदा](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## आभार

समांतर शिकवण्याची पद्धत यापासून प्रेरित होती
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). हा
नमुना या अभ्यासक्रमासाठी अधिकृत MCP TypeScript SDK v2 वापरून तयार केलेली, मूळ आणि प्रदात्यापासून स्वतंत्र अंमलबजावणी आहे.
या अभ्यासक्रमासाठी अधिकृत MCP TypeScript SDK v2 वापरून तयार केलेली.

## तुम्ही काय शिकलात

स्थानिक सर्व्हर प्रत्येक विनंतीवर टोकनची पडताळणी करतो आणि `tool:greet`
साठी `greet`आवश्यक करतो. CIMD आणि DCR हे क्लायंट ओळखण्याचे किंवा नोंदणी करण्याचे मार्ग आहेत; यापैकी कोणताही
संसाधन सर्व्हरकडून होणाऱ्या टोकन पडताळणीची किंवा अधिकृततेची जागा घेत नाही.

## तुमचा पुढील प्रवास

**मागील:** [सुरक्षा धडा](../../README.md) आणि
[OAuth धडा](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**पुढील:** [Microsoft Entra सुरक्षा](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
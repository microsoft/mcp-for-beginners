# हे टोकन कोणी जारी केले आणि ते कोणासाठी आहे?

> हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

प्रत्येक अॅक्सेस टोकन दोन प्रश्नांची उत्तरे देते: ते कोणी जारी केले आणि ते कोणासाठी आहे. या
प्रयोगशाळेत तुम्ही MCP सर्व्हरसाठी टोकन मिळवण्याचे तीन मार्ग एकाच वेळी
स्थानिक फिक्स्चरवर वापरून पाहता. मग प्रत्येक टोकनचा जारीकर्ता (`iss`), विषय
(`sub`)आणि प्रेक्षक (`aud`)वाचता आणि चुकीचे उत्तर देणारी टोकने सर्व्हर नाकारतात हे पाहता
यापैकी कोणत्याही प्रश्नाचे.

कार्यालयीन इमारतीची कल्पना करा. एक **अभ्यागत बॅज** हे वापरकर्ता प्रतिनिधीकरण आहे: स्वागतकक्ष
एका पाहुण्याने साइन इन केल्यानंतर त्याच्यासाठी आणि एका मजल्यासाठी बॅज **छापतो. एक
व्हॅन पास** हे क्लायंट क्रेडेन्शियल्स आहेत: वाहनाला आत येऊ देतात, पण त्यामागे कोणीही नसते
म्हणून ते कोणाचेही कार्यालय उघडू शकत नाही. एक **कर्मचारी बॅज** मुख्य कार्यालयाने
जारी केलेले हे Enterprise-Managed Authorization (EMA)आहे: मुख्य कार्यालय
कर्मचाऱ्याची हमी देते आणि स्थानिक स्वागतकक्ष त्या पत्राच्या बदल्यात मजल्याचा बॅज देतो. कोणीही
दरवाजा थेट उघडण्यासाठी मुख्य कार्यालयाचे पत्र वापरत नाही.

या प्रयोगशाळेत दोन Stable authorization extensions, क्लायंट मेटाडेटा कसे
शोधतात यातील एक बदल, आणि टोकनचा गैरवापर रोखणाऱ्या तपासण्या समाविष्ट आहेत:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  पाथ असलेल्या जारीकर्त्यांसाठी (SEP-2351)
- [Refresh tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  जे जारी करण्यास authorization server नकार देऊ शकतो (SEP-2207)
- Authorization response issuer checks
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))आणि प्रति जारीकर्ता ठेवलेली क्लायंट
  क्रेडेन्शियल्स

> [!IMPORTANT]
> येथील सर्व काही शिकवण्यासाठीचे फिक्स्चर आहे. ओळख प्रदाता, authorization
> सर्व्हर आणि MCP सर्व्हर हे Python ऑब्जेक्ट्स आहेत, जे तात्पुरत्या
> ES256 की आणि निश्चित घड्याळ वापरून टोकनवर स्वाक्षरी करतात. विनंत्या प्रक्रिया सोडत नाहीत. ही
> फिक्स्चर उत्पादनात वापरू नका. त्याऐवजी तुमचा ओळख प्रदाता आणि MCP SDK वापरा.

## अध्ययनाची उद्दिष्टे

- हे तीन प्रवाह चित्रित करा: authorization code आणि PKCE वापरून वापकर्ता प्रतिनिधीकरण,
  मशीन-टू-मशीन (M2M) क्लायंट क्रेडेन्शियल्स एक्स्टेंशनसह, आणि EMA द्वारे
  ओळख दाव्याची अॅक्सेस टोकनसाठी देवाणघेवाण.
- प्रत्येक प्रवाहातील प्रत्येक टोकनचा जारीकर्ता, विषय आणि प्रेक्षक सांगा आणि
  ID टोकन, ID-JAG आणि अॅक्सेस टोकन यांचे प्रेक्षक वेगवेगळे का
  आहेत हे स्पष्ट करा.
- सेवा ओळख आणि एंटरप्राइझ
  ओळख प्रदात्यामार्फत प्रतिनिधित्व केलेला वापरकर्ता (IdP).
- यांची तुलना करा. Authorization server एखादे एक्स्टेंशन जाहीर करत नसेल ते ओळखा आणि
  मुख्य प्रवाहाकडे परत जा किंवा व्यवस्थितपणे अपयशी व्हा.
- MCP ला आवश्यक असलेल्या क्रमाने, पाथ असलेल्या जारीकर्त्यासाठी मेटाडेटा URL तयार करा.
- Refresh token जारी करण्यास नकार देणाऱ्या authorization server ला हाताळा,
  अधिक प्रवेश न मागता.
- जारीकर्ता तपासण्यांतील तीन प्रकार ओळखा: मेटाडेटा जारीकर्ता, authorization response
  जारीकर्ता आणि अॅक्सेस टोकन जारीकर्ता.
- क्लायंट क्रेडेन्शियल्स authorization server जारीकर्त्यानुसार ठेवा आणि
  शिफारस केलेल्या क्रमाने नोंदणी करा.

## पूर्वतयारी

OAuth चे विभाग वाचा: [MCP सुरक्षा](../../02-Security/README.md).
[Entra ID धडा](../mcp-security-entra/README.md) आणि
[OAuth 2.0 डेमो](../mcp-oauth2-demo/README.md) खरा टेनंट आणि Spring
authorization server दाखवतात. या प्रयोगशाळेला यापैकी कशाचीही गरज नाही.

| भाषा | रनटाइम | निश्चित SDK | सूचना |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python उपाय](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | काहीही नाही; TypeScript `6.0.3` बिल्डसाठी | [TypeScript उपाय](solution/typescript/README.md) |
| HTTP | कोणताही Markdown व्ह्यूअर | काहीही नाही | [ट्रान्सक्रिप्ट](#run-the-lab) |

क्लाउड संसाधने, खाती किंवा नेटवर्क प्रवेश आवश्यक नाही. TypeScript
पोर्ट समान स्थानिक जारीकर्त्यांसह मुख्य करार चालवतो. यात
Python मधील प्रत्येक चाचणी पुन्हा केलेली नाही; README पहा.

६० ते ९० मिनिटे राखून ठेवा.

## पक्षांची ओळख करून घ्या

| पक्ष | ओळखचिन्ह | भूमिका |
| --- | --- | --- |
| Enterprise IdP | `https://idp.example.com` | वापरकर्त्यांना साइन इन करतो आणि ID टोकन व ID-JAG जारी करतो |
| MCP authorization server, टेनंट 1 | `https://auth.example.com/tenant1` | दोन्ही MCP सर्व्हरसाठी अॅक्सेस टोकन जारी करतो. त्याच्या जारीकर्त्यात पाथ आहे. |
| MCP authorization server, टेनंट 2 | `https://auth.example.com/tenant2` | फक्त नोट्स सर्व्हर स्थलांतरित झाल्यावर वापरला जातो |
| MCP server A | `https://mcp.example.com/notes` | नोट्स टूल्स: `list_my_notes`, `create_note`, `index_stats` |
| MCP server B | `https://mcp.example.com/reports` | रिपोर्ट्स टूल: `nightly_summary` |
| वापरकर्ते | `00u-alice` (finance), `00u-bob` (sales) | एंटरप्राइझ धोरण finance ला वाचन आणि लेखन, तर sales ला फक्त वाचनाची परवानगी देते |

क्लायंट्स आहेत `notes-desktop` (वापरकर्ता साइन इन करतो असे डेस्कटॉप अॅप),
`notes-agent` (एंटरप्राइझ IdP हमी देतो असा AI एजंट)आणि दोन सेवा
ज्यांना वापरकर्ता नाही: `notes-indexer` आणि `nightly-report-bot`.

## अॅक्सेस टोकन मिळवण्याचे तीन मार्ग

### authorization code आणि PKCE वापरून वापकर्ता प्रतिनिधीकरण

हा मुख्य MCP प्रवाह आहे. Alice डेस्कटॉप अॅप वापरते. अॅप तिचा ब्राउझर
PKCE चॅलेंजसह MCP authorization server कडे पाठवते
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) आणि `resource`
पॅरामीटर ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) जो MCP सर्व्हरचे नाव देतो.
परत मिळणारे अॅक्सेस टोकन Alice बद्दल आणि त्या एका
सर्व्हरसाठी असते.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

जेव्हा `create_note` परत करतो `403 insufficient_scope`, तेव्हा अॅप
[स्टेप-अप प्रवाह](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
चालवते आणि आधी मागितलेल्या परवानग्या तसेच चॅलेंजने
नमूद केलेल्या परवानग्यांची एकत्रित मागणी करते (SEP-2350). पहा [ट्रान्सक्रिप्ट 01](transcripts/01-user-delegation.md).

### क्लायंट क्रेडेन्शियल्स एक्स्टेंशनद्वारे मशीन-टू-मशीन

रात्रीची जॉब वापरकर्त्याविना चालते. स्वाक्षरी केलेल्या क्लायंट
दाव्याद्वारे ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ती स्वतःची ओळख सिद्ध करते आणि
हा `client_credentials` ग्रँट वापरते. ब्राउझर किंवा संमती स्क्रीन नसते.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

पहा [ट्रान्सक्रिप्ट 02](transcripts/02-client-credentials.md). यात
`notes-indexer`दुसरी सेवा देखील दाखवली आहे, जी क्लायंट सिक्रेटने प्रमाणीकरण करते.

### एंटरप्राइझ-व्यवस्थापित प्राधिकरण

Alice तिच्या कंपनीच्या IdP द्वारे AI एजंटमध्ये आधीच साइन इन झाली आहे, त्यामुळे एजंटकडे
तिचे ID टोकन आहे. एजंट IdP ला ते ID टोकन
Identity Assertion JWT Authorization Grant (ID-JAG) मध्ये रूपांतरित करण्यास सांगते; यासाठी टोकन एक्स्चेंज
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))वापरले जाते. मग एजंट
JWT bearer grant सह MCP authorization server कडे ID-JAG सादर करतो. Alice ला
संमती स्क्रीन दिसत नाही आणि एजंट काय करू शकतो हे IdP चे धोरण ठरवते.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

पहा [ट्रान्सक्रिप्ट 03](transcripts/03-enterprise-managed-authorization.md). त्याची
शेवटची विनंती ID-JAG थेट MCP सर्व्हरकडे पाठवते आणि तो ती नाकारतो.

## प्रत्येक टोकनचा जारीकर्ता आणि प्रेक्षक वाचा

### ID-JAG एक्स्चेंजमधील जारीकर्ते आणि प्रेक्षक

तीन टोकने, दोन जारीकर्ते, तीन प्रेक्षक. प्रत्येक टोकन फक्त
पुढच्या टप्प्यावरच वैध असते. लेबले ही फिक्स्चरमधील वास्तविक क्लेम मूल्ये आहेत आणि चाचणी
वायरवरील टोकनांशी त्यांची तुलना करते.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- हे **ID टोकन**'चा प्रेक्षक SSO क्लायंट आहे (`notes-agent-sso`). ते सिद्ध करते की
  Alice ने एजंटमध्ये साइन इन केले. ते इतर कुठेही उपयोगी नाही.
- हे **ID-JAG**'चा प्रेक्षक MCP authorization server चा जारीकर्ता आहे. EMA
  स्पेसिफिकेशननुसार टोकन एक्स्चेंजमधील `audience` "**MUST** हे Resource Authorization Server चा जारीकर्ता
  ओळखचिन्ह असणे आवश्यक आहे", आणि `resource`सेट केले असल्यास,
  "**MUST** हे MCP Server चे Resource Identifier असणे आवश्यक आहे"
  ([EMA विभाग 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- हे **अॅक्सेस टोकन**'चे प्रेक्षक MCP सर्व्हर आहे. Authorization server ने
  "**MUST**" ते "खालील `resource` क्लेम
  मध्ये ओळखलेल्या MCP Server पुरतेच मर्यादित ठेवले पाहिजे" (EMA विभाग 5.1).

MCP सर्व्हर फक्त `at+jwt` टोकने
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) स्वतःच्या authorization server कडून आलेली आणि स्वतःला प्रेक्षक मानणारीच स्वीकारतो. त्यामुळे
Alice दोन्हींचा विषय असली तरी तो ID-JAG कधीही स्वीकारत नाही.
असेच.

### क्लायंट क्रेडेन्शियल्स करारातील जारीकर्ते आणि प्रेक्षक

M2M मध्ये क्लायंट स्वतःचा दावा जारी करतो आणि कुठेही वापरकर्ता नसतो.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

क्लायंट क्रेडेन्शियल्स एक्स्टेंशननुसार दाव्याचे `iss` आणि `sub` हे
क्लायंट ID असते आणि त्याचे `aud` हे authorization server चे जारीकर्ता ओळखचिन्ह असते, जे
"एकमेव मूल्य" असते; टोकन एंडपॉइंट URL नव्हे
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
फिक्स्चर टोकन एंडपॉइंटला उद्देशून असलेला दावा नाकारते आणि
पुन्हा वापरलेला दावाही नाकारते.

### प्रयोगशाळेतील प्रत्येक टोकन

| टोकन | जारीकर्ता (`iss`) | विषय (`sub`) | प्रेक्षक (`aud`) | कोणासाठी कार्य करते | तपासणारा |
| --- | --- | --- | --- | --- | --- |
| वापकर्ता प्रतिनिधीकरण अॅक्सेस टोकन | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, यांच्यामार्फत `notes-desktop` | MCP server A |
| क्लायंट दावा | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | कोणीही नाही. तो क्लायंटची ओळख सिद्ध करतो. | MCP authorization server |
| क्लायंट क्रेडेन्शियल्स अॅक्सेस टोकन | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | स्वतः सेवा | MCP server B |
| ID टोकन | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, एजंटमध्ये साइन इन करताना | एजंट |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, यांच्यामार्फत `notes-agent` | MCP authorization server |
| EMA अॅक्सेस टोकन | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, यांच्यामार्फत `notes-agent` | MCP server A |

server B साठीचे टोकन server A येथे नाकारले जाते; तसेच दोन्ही
सर्व्हर प्रेक्षक म्हणून असलेले टोकन, टेनंट 2 मधील टोकन, मूळ जारीकर्त्याचे नाव
`https://auth.example.com`असलेले टोकन आणि कालबाह्य टोकनही नाकारले जातात. प्रत्येकाला
`401 invalid_token`.

## सेवा ओळख विरुद्ध वापकर्ता प्रतिनिधीकरण

दोन्ही एक्स्टेंशन्स ब्राउझर टाळतात, त्यामुळे त्यांत गोंधळ होणे सोपे आहे. फरक हा
टोकन कोणाबद्दल आहे यात आहे. येथे, `notes-indexer` क्लायंट क्रेडेन्शियल्स वापरते आणि
`notes-agent` त्याच नोट्स सर्व्हरवर EMA वापरते.

| प्रश्न | क्लायंट क्रेडेन्शियल्स (सेवा ओळख) | एंटरप्राइझ-व्यवस्थापित प्राधिकरण (वापकर्ता प्रतिनिधीकरण) |
| --- | --- | --- |
| एक्स्टेंशन | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| कोण सुरू करतो | वापरकर्ता उपस्थित नसताना नियोजित जॉब | Alice, ज्या AI एजंटमध्ये तिने साइन इन केले आहे त्याद्वारे |
| विनंतीकर्त्याची हमी कोण देतो | क्लायंट स्वतः, सिक्रेट किंवा स्वाक्षरी केलेला दावा वापरून | एंटरप्राइझ IdP, Alice बद्दलच्या ID-JAG सह |
| MCP authorization server वरील ग्रँट | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ब्राउझर रीडायरेक्ट | काहीही नाही | काहीही नाही. एजंट MCP authorization server च्या authorization endpoint ला कधीही भेट देत नाही. |
| अॅक्सेस टोकन `sub` | `notes-indexer`, क्लायंट | `00u-alice`, वापरकर्ता |
| अॅक्सेस टोकन `client_id` | `notes-indexer` | `notes-agent` |
| अॅक्सेस टोकन `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| स्कोपची मर्यादा कोण ठरवतो | त्या क्लायंटसाठी authorization server ने दिलेली परवानगी (`notes:read`) | वापरकर्त्याच्या गटासाठी IdP धोरण, त्यानंतर authorization server |
| `list_my_notes` (वापरकर्त्यासाठी कार्य करते) | 403 `user_delegation_required` | 200, यांच्या वतीने कार्य करत `00u-alice` |
| `index_stats` (सेवा टूल) | 200, वापरकर्ता नाही: सेवा स्वतःच्या रूपात कार्य करते | 200, च्या वतीने कार्य करते `00u-alice` |
| रिफ्रेश टोकन | काहीही नाही. त्याच क्रेडेन्शियल्ससह नवीन टोकन मागवा. | काहीही नाही. IdP कडून नवीन ID-JAG मिळवा. |

क्लायंट क्रेडेन्शियल्स टोकनमध्ये `sub` समान `client_id`नोट्स सर्व्हर
याचा अर्थ “वापरकर्ता नाही” असा घेतो आणि वापरकर्त्याच्या वतीने कार्य करणारी टूल्स नाकारतो. ही सर्व्हरची
या लॅबमधील धोरण आहे; एक्स्टेंशनचा नियम नाही. सेवा कोणती
टूल्स वापरू शकते हे तुमचा सर्व्हर ठरवतो. वापरकर्त्याच्या subject शी जुळणारा क्लायंट ID वापरून कधीही
त्या वापरकर्त्याच्या रूपात कार्य करू देऊ नका; या लॅबमधील authorization server अशा क्लायंटची
नोंदणी नाकारतो.

EMA मधूनही धोरण त्याच प्रकारे लागू होते. Bob विक्री विभागात आहे, म्हणून IdP त्याला
`notes:read` फक्त `create_note` मागतो तेव्हा `notes:write`एजंट पुढील
पातळीवर जाण्याचा प्रयत्न करतो, पण IdP तरीही फक्त वाचनाची परवानगी देतो आणि एजंट
`403 insufficient_scope` पुन्हा प्रयत्न करण्याऐवजी थांबतो.

## एक्स्टेंशनची वाटाघाटी करा आणि ते उपलब्ध नसल्यास पर्यायी पद्धत वापरा

एक्स्टेंशनचा वापर ऐच्छिक आहे: “एक्स्टेंशनचा वापर ऐच्छिक असतो आणि ते डीफॉल्टनुसार कधीही सक्रिय नसते”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
प्रत्येक बाजू ती कशाला समर्थन देते हे सांगते:

- क्लायंट प्रत्येक विनंतीच्या
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`मध्ये एक्स्टेंशनची नोंद करतो. प्रत्येक
  ट्रान्स्क्रिप्टमध्ये ते दिसते `tools/call`.
- EMA साठी, क्लायंट MCP authorization server च्या मेटाडेटामध्ये
  `urn:ietf:params:oauth:grant-profile:id-jag` साठी तपासतो
  `authorization_grant_profiles_supported` (EMA विभाग 6)आणि IdP च्या
  मेटाडेटामध्ये `urn:ietf:params:oauth:token-type:id-jag` साठी
  `identity_chaining_requested_token_types_supported`.
- क्लायंट क्रेडेन्शियल्ससाठी, authorization server `client_credentials`
  मध्ये सूचीबद्ध करतो `grant_types_supported`. MCP सर्व्हर हे एक्स्टेंशन
  च्या `server/discover` क्षमतांमध्येही जाहीर करू शकतो; एक्स्टेंशन त्याला ऐच्छिक, पण
  शिफारस केलेले म्हणते.

एखादी बाजू एक्स्टेंशनला समर्थन देत नसेल, तर “समर्थन देणाऱ्या बाजूने
एकतर मुख्य प्रोटोकॉलच्या वर्तनाकडे परतावे किंवा एक्स्टेंशन अनिवार्य असल्यास विनंती योग्य
त्रुटीसह नाकारावी”
([सौम्य पर्यायी वर्तन](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
लॅबमध्ये दोन्ही परिणाम तपासले जातात:

| परिस्थिती | क्लायंट काय करतो | प्रवेश मंजूर |
| --- | --- | --- |
| Authorization server ID-JAG प्रोफाइल जाहीर करत नाही आणि एजंटकडे पर्यायी पद्धत आहे | मुख्य authorization code प्रवाह वापरतो. तो IdP ला कधीही कॉल करत नाही. | तेच `notes:read` जे त्याने मागितले असते |
| तेच, पण एजंटला EMA आवश्यक आहे | उपस्थित करतो `ExtensionUnavailable` टोकनची कोणतीही विनंती पाठवण्यापूर्वी | काहीही नाही |
| Authorization server समर्थन देत नाही `client_credentials` | उपस्थित करतो `ExtensionUnavailable`. कोणतीही क्रेडेन्शियल्स पाठवली जात नाहीत. | काहीही नाही |
| MCP सर्व्हर क्लायंट क्रेडेन्शियल्स एक्स्टेंशन जाहीर करत नाही | तरीही कार्य करते: authorization server चे मेटाडेटा निर्णय घेते | `reports:read` फक्त |

पर्यायी पद्धतीकडे परतणे म्हणजे अधिक मागणे नव्हे. पर्यायी पद्धत वापरणारा क्लायंट MCP सर्व्हरने नमूद केलेले
स्कोप मागतो; एक्स्टेंशनने परवानगी दिली असती ते काहीही नाही. पहा
[ट्रान्स्क्रिप्ट 04](transcripts/04-extension-not-advertised.md).

## पाथ असलेल्या issuer चे मेटाडेटा शोधा

टेनंट 1 च्या issuer मध्ये पाथ आहे: `https://auth.example.com/tenant1`. तेथे
नाव URL मध्ये ठेवण्याचे दोन `/.well-known/` मार्ग आहेत:

- **पाथमध्ये घालणे** well-known नाव होस्ट आणि पाथ यांच्या मध्ये ठेवते.
- **पाथच्या शेवटी जोडणे** well-known नाव पाथनंतर जोडते.

पाथ घटक असलेल्या issuer URL साठी, “क्लायंटने **MUST** एंडपॉइंट्स खालील
प्राधान्यक्रमाने वापरून पाहावेत”
([Authorization server शोध](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. पाथमध्ये घालून मिळवलेले OAuth 2.0 authorization server मेटाडेटा:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. पाथमध्ये घालून केलेला OpenID Connect शोध:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. पाथच्या शेवटी जोडून केलेला OpenID Connect शोध:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP सारख्या पाथ नसलेल्या issuer साठी, क्लायंट प्रथम
`/.well-known/oauth-authorization-server` आणि नंतर
`/.well-known/openid-configuration` रूटवर तपासतो.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

फिक्स्चर टेनंट 1 चे मेटाडेटा या तीनपैकी कोणत्याही URL वर देऊ शकते. ते होस्टच्या रूटवर एक बनावट नोंदही
देते, जी issuer म्हणून `https://auth.example.com`
नमूद करते आणि `notes:admin` स्कोप देते. क्लायंट पहिल्या `200`वरच थांबतो; तो कधीही
रूट URL मागत नाही आणि ज्याचे `issuer` त्याने शोधलेल्या issuer शी तंतोतंत जुळत नाही असे कोणतेही दस्तऐवज नाकारतो. स्पेसिफिकेशननुसार issuer वेगळे असल्यास,
“क्लायंटने
MUST NOT **मेटाडेटा वापरू नये”. MCP Python SDK हीच** यादी तयार करते
आणि एक चाचणी दोन्हींची तुलना करते. पहा
[ट्रान्स्क्रिप्ट 05](transcripts/05-pathful-issuer-discovery.md), जिथे पहिले दोन
URL प्रतिसाद देतात `404`.

## रिफ्रेश टोकन मिळेल असे गृहीत धरू नका

या [रिफ्रेश टोकनविषयक नियमांमुळे](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) क्लायंटला परवानगी मिळते, हमी नाही. Authorization server सूचीबद्ध करत असल्यास क्लायंट "**MAY** जोडू शकतो
`offline_access` हे `scope` पॅरामीटरमध्ये,” जेव्हा authorization server
मध्ये ते सूचीबद्ध करतो `scopes_supported`आणि तो "**MUST NOT** रिफ्रेश टोकन
दिलं जाईल असे गृहीत धरू नये; निर्णय घेण्याचा अधिकार AS कडे राहतो”. MCP सर्व्हरने "**SHOULD NOT**" सूचीबद्ध करू
`offline_access` त्यांच्या संरक्षित संसाधन मेटाडेटामध्ये.

टेनंट 1 मध्ये सूचीबद्ध आहे `offline_access` आणि `refresh_token` ग्रँट; पण या
परिस्थितीत ते रिफ्रेश टोकन देत नाही. ते मंजूर करते `notes:read` आणि वगळते
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

क्लायंट अतिरिक्त स्कोपसह पुन्हा प्रयत्न करत नाही आणि त्याच्याकडे टोकन नसल्याने रिफ्रेश
विनंतीही पाठवत नाही. प्रवेश टोकनची मुदत संपल्यावर, तो पहिल्यांदा मागितलेले तंतोतंत तेच स्कोप वापरून पुन्हा अधिकृतता घेतो. पहा
ट्रान्स्क्रिप्ट 06
[लॅबमध्ये सर्वत्र दोन संबंधित नियम लागू होतात:](transcripts/06-refresh-token-declined.md).

रिफ्रेशमुळे स्कोप कधीही वाढत नाही. मूळ मंजुरीपेक्षा अधिक स्कोप मागणारी रिफ्रेश विनंती

- नाकारली जाते
  RFC 6749 विभाग 6 `invalid_scope`
  ([रिफ्रेश टोकन दुसऱ्या संसाधनाकडे हलवता येत नाही आणि फिरवलेले प्रत्येक रिफ्रेश](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  टोकन एकदाच वापरता येते. अधिक स्कोपसाठी नेहमी वापरकर्त्याला पुन्हा विचारावे लागते.
  EMA प्रवेश टोकनसोबत रिफ्रेश टोकन मिळत नाही. Authorization server
- ID-JAG साठी “Refresh Token परत देऊ नये” अशी SHOULD सूचना आहे; प्रवेश टोकनची मुदत संपल्यावर क्लायंटला नवीन
  ID-JAG मिळतो
  ID-JAG विभाग 4.4.3
  ([तीन वेगवेगळे issuer तपासा](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## “Issuer” हा शब्द तीन स्वतंत्र तपासण्यांमध्ये येतो आणि प्रत्येक तपासणी वेगळा

हल्ला रोखते:
तपासणी

| तुलना | याच्या विरुद्ध | नियम | जुळत नसल्यास | मेटाडेटा issuer |
| --- | --- | --- | --- | --- |
| मेटाडेटा दस्तऐवजातील | `issuer` तुम्ही URL तयार करण्यासाठी वापरलेला issuer | RFC 8414 विभाग 3.3 | [मेटाडेटा वापरू नका](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Authorization प्रतिसादातील issuer |
| तुमच्या अॅपकडे परत येणाऱ्या रीडायरेक्टवरील | `iss` तुम्ही वापरकर्त्याला ज्या issuer कडे पाठवले | RFC 9207 विभाग 2.4 | [कोड रिडीम करू नका आणि त्रुटी दाखवू नका](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | प्रवेश टोकन issuer |
| टोकनमधील claim | `iss` MCP सर्व्हरचा स्वतःचा authorization server | RFC 9068 विभाग 4 | [दुसरी तपासणी गोंधळ निर्माण करणारा हल्ला रोखते; यात दुर्भावनायुक्त authorization server](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

तुमच्या अॅपला दुसऱ्या सर्व्हरचा कोड त्याच्याकडे पाठवण्यास फसवतो. MCP क्लायंटने
MUST "**टोकन एंडपॉइंटवर authorization code पाठवण्यापूर्वी RFC9207 विभाग 2.4 मधील**
पडताळणी लागू करावी”; तसेच ते साध्या स्ट्रिंगची
तुलना करतात—केस समान करणे किंवा शेवटचा स्लॅश सामान्यीकृत करणे न करता
Authorization प्रतिसादाचे प्रमाणीकरण
([प्रतिसादात](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` क्लायंटची कृती | उपस्थित |
| --- | --- | --- |
| `true` | नोंदवलेल्या issuer शी तुलना करा | अनुपस्थित |
| `true` | प्रतिसाद नाकारा | किंवा अनुपस्थित |
| `false` उपस्थित | नोंदवलेल्या issuer शी तुलना करा | किंवा अनुपस्थित |
| `false` अनुपस्थित | पुढे जा | लॅबच्या चाचण्या त्या तक्त्यातील प्रत्येक ओळ MCP Python SDK च्या |

विरुद्ध चालवतात
`validate_authorization_response_iss`आणि जुळत नसल्यास टोकनची कोणतीही विनंती होण्यापूर्वी
क्लायंट थांबतो याची खात्री करतात. मधील TypeScript नमुन्यात
[MCP सुरक्षा](../../02-Security/samples/cimd-dcr-auth/README.md) हीच
तपासणी
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“issuer जुळत नसल्यास टोकन एक्सचेंजपूर्वी थांबलेच पाहिजे”.

> [!WARNING]
> टोकनचा subject तुम्हाला ते कोणी जारी केले हे सांगत नाही. ID-JAG आणि प्रवेश
> टोकन दोन्ही `00u-alice`शी संबंधित असतात. नेहमी तपासा `iss`, `aud`आणि `typ`
> दोन्ही एकत्र; तसेच तुम्ही कॉन्फिगर केलेल्या issuer वरच विश्वास ठेवा.

## प्रत्येक authorization server साठी एकदाच नोंदणी करा

प्रत्येक पर्यायाला समर्थन देणाऱ्या क्लायंटने "**SHOULD**" या क्रमाने नोंदणी करावी
([क्लायंट नोंदणी](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. त्या authorization server साठी आधीच नोंदणी केलेली क्लायंट माहिती.
2. Client ID Metadata Document (CIMD), जेव्हा authorization server
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR)निश्चित करतो; हे मागील आवृत्त्यांशी
   सुसंगततेसाठी ठेवले असून अवमूल्यित आहे.
4. वापरकर्त्याला विचारा.

क्रेडेन्शियल्स ती जारी करणाऱ्या authorization server शी संबंधित असतात. क्लायंटने
"**MUST** ती क्रेडेन्शियल्स विशिष्ट authorization server शी जोडली पाहिजेत
ज्याने ती जारी केली, आणि त्या authorization server च्या `issuer` ओळखकर्त्याच्या आधारे; तसेच
"**MUST NOT** वेगळ्या authorization server ची क्लायंट क्रेडेन्शियल्स पुन्हा वापरू नयेत”
(त्याच पानावर, Authorization Server Binding).

मध्ये [ट्रान्स्क्रिप्ट 07](transcripts/07-client-registration.md), नोट्स सर्व्हर
टेनंट 1 वरून टेनंट 2 कडे हलतो. तीन डेस्कटॉप क्लायंटकडे टेनंट 1 ने जारी केलेली `notes-desktop`,
क्रेडेन्शियल्स आहेत, म्हणून त्यांपैकी कोणीही ती टेनंट 2 कडे पाठवत नाही:

- CIMD क्लायंट त्याचा HTTPS क्लायंट ID वापरतो; तो CIMD ला समर्थन देणाऱ्या कोणत्याही authorization
  server वर चालतो. तो नोंदणी एंडपॉइंटला कधीही कॉल करत नाही.
- वगळणारा DCR क्लायंट `application_type` नाकारला जातो, कारण OIDC
  त्याला `web` मानतो आणि `web` अॅप लूपबॅक रीडायरेक्ट URI वापरू शकत नाही. DCR
  क्लायंटने "**MUST** योग्य `application_type`".
- पाठवणारा DCR क्लायंट `application_type: "native"` यशस्वी होतो आणि
  नवीन क्लायंट ID टेनंट 2 च्या issuer अंतर्गत साठवतो.

DCR सेवेसाठी ओळखही तयार करू शकत नाही. या
लॅबमधील authorization server फक्त सार्वजनिक क्लायंटची नोंदणी करतो, ज्यांच्याकडे `authorization_code` आणि
`refresh_token` ग्रँट असतात; तसेच CIMD दस्तऐवज स्वतःला
`client_credentials`.

## देऊ शकत नाही

ट्रान्स्क्रिप्टमधील प्रत्येक MCP विनंतीसोबत `Mcp-Method` आणि `Mcp-Name`
हेडर JSON-RPC बॉडीसोबत असतात
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
फिक्स्चर MCP सर्व्हर टोकन तपासतो आणि नंतर ज्या विनंतीचे हेडर तिच्या बॉडीशी
जुळत नाहीत ती HTTP `400` आणि JSON-RPC त्रुटीसह नाकारतो `-32020`, कोणतेही टूल
चालवण्यापूर्वी. प्रत्येक
विनंतीमध्ये क्लायंट त्याची प्रोटोकॉल आवृत्ती आणि क्लायंटची माहितीही `_meta` मध्ये पाठवतो
कारण सत्रात ती लक्षात ठेवली जात नाही.

## लॅब चालवा

सेटअपसाठी [Python उपाय](solution/python/README.md) अनुसरा, मग
येथून डेमो चालवा `solution/python`:

```powershell
python -W error demo.py
```

डेमो आठ प्रसंग चालवतो आणि एक JSON अहवाल छापतो. कमिट केलेले HTTP
ट्रान्स्क्रिप्ट वायरवरील त्याच विनंत्या दाखवतात:

| ट्रान्स्क्रिप्ट | कशाकडे लक्ष द्यावे |
| --- | --- |
| [01 वापरकर्ता प्रतिनिधीकरण](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` रीडायरेक्टवरील, पुढील स्तरावर जाणे `notes:read notes:write` |
| [02 क्लायंट क्रेडेन्शियल्स](transcripts/02-client-credentials.md) | क्लायंट assertion, `sub` याच्या समान `client_id`, `403 user_delegation_required` |
| [03 एंटरप्राइझ-व्यवस्थापित अधिकृतता](transcripts/03-enterprise-managed-authorization.md) | टोकन एक्सचेंज `audience`, JWT bearer grant, MCP सर्व्हरने नाकारलेला ID-JAG |
| [04 एक्स्टेंशन जाहीर केलेले नाही](transcripts/04-extension-not-advertised.md) | IdP विनंती नाही, authorization code प्रवाहाकडे पर्यायी वळण |
| [05 पाथ असलेल्या issuer चा शोध](transcripts/05-pathful-issuer-discovery.md) | दोन `404` उत्तरे, मग तिसऱ्या URL वरील मेटाडेटा |
| [06 रिफ्रेश टोकन नाकारले](transcripts/06-refresh-token-declined.md) | `offline_access` विनंती केले, `notes:read` मंजूर केले, पुन्हा अधिकृतता |
| [07 क्लायंट नोंदणी](transcripts/07-client-registration.md) | CIMD, नाकारलेली DCR विनंती, त्यानंतर `application_type` `native` |

### अपेक्षित आउटपुट

अहवाल येथे संक्षिप्त केला आहे: काही की वगळल्या आहेत आणि दाखवलेले प्रत्येक मूल्य
डेमोशी तंतोतंत जुळते. या ब्लॉकची तपासणी करणारी चाचणी `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## वर्तनाची पडताळणी करा

येथून `solution/python`, चालवा:

```powershell
python -W error -m pytest -q
```

३३ चाचण्या यशस्वी होण्याची अपेक्षा आहे. प्रत्येक चाचणीचा शेवट ऑडिटने होतो, जे विनंती
लॉग वाचते, जारी केलेले किंवा स्वीकारलेले प्रत्येक टोकन पडताळते आणि त्याची तुलना
कॉन्फिगरेशनमधून घेतलेल्या मर्यादांशी करते: प्रत्येक MCP सर्व्हरने परिभाषित केलेले स्कोप, प्रत्येक
सेवेची अनुमती आणि प्रत्येक गटाचे IdP धोरण. रिफ्रेशची तपासणीही
तो ज्या ग्रँटमधून आला त्याच्याशी केली जाते. त्यामुळे एखादा प्रवाह गुपचूप प्रवेश
वाढवत असतानाही कोणतीही चाचणी यशस्वी होत नाही; आणि मेटा-चाचणी सिद्ध करते की ऑडिट प्रत्येक प्रकारची प्रवेशवाढ पकडते.

| निकष | चाचणी |
| --- | --- |
| ID-JAG एक्स्चेंज आकृतीतील जारीकर्ते आणि प्रेक्षक प्रत्यक्ष टोकनशी जुळतात | `test_c1_id_jag_exchange_issuers_and_audiences` |
| क्लायंट क्रेडेन्शियल्स करार आकृतीतील जारीकर्ते आणि प्रेक्षक प्रत्यक्ष टोकनशी जुळतात | `test_c1_client_credentials_contract_issuers_and_audiences` |
| सेवा ओळख विरुद्ध वापरकर्ता प्रतिनिधीकरण तक्ता फिक्स्चरशी जुळतो | `test_c2_service_identity_versus_user_delegation_table` |
| फक्त स्थानिक मेटाडेटा; सॉकेट्स अक्षम | `test_c3_all_metadata_comes_from_local_fixtures` |
| पाथयुक्त जारीकर्ता: प्रथम जोडणे, नंतर जोडून लिहिणे, SEP-2351 क्रमाने | `test_c4_pathful_issuer_insertion_then_appending_order` |
| अधिकृतता सर्व्हर रिफ्रेश टोकन नाकारतो आणि क्लायंट त्याच स्कोपसह पुन्हा अधिकृतता घेतो | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE सह वापरकर्ता प्रतिनिधीकरण आणि `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| तीन वेगळे प्रेक्षक; MCP सर्व्हर कधीही ID-JAG स्वीकारत नाही | `test_c1_id_jag_exchange_issuers_and_audiences` |
| चुकीच्या प्रेक्षकाचे टोकन नाकारले जाते | `test_wrong_audience_token_rejected` |
| EMA जाहिरात केलेले नसल्यास पर्यायी मार्ग | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| क्लायंट क्रेडेन्शियल्स समर्थित नाहीत | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` टोकन विनंतीपूर्वी विसंगती नाकारली जाते | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| जारीकर्त्याच्या तीन तपासण्या वेगळ्या आहेत | `test_three_issuer_checks_are_distinct` |
| रिफ्रेशमुळे स्कोप कधीही वाढत नाही | `test_refresh_never_broadens_scope` |
| EMA रिफ्रेश टोकनऐवजी नवीन ID-JAG वापरून नूतनीकरण करते | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| अधिकृतता सर्व्हर चुकीचे ID-JAG नाकारतो: चुकीचा `aud`, `resource`, `client_id`, `typ`, किंवा स्वाक्षरी की, कालबाह्य, विषय नाही, किंवा ID-JAG पेक्षा अधिक स्कोप | `test_as_rejects_id_jag_claim_violations` |
| टोकन एक्स्चेंजच्या वेळी IdP गट धोरण आणि प्रेक्षक नियम लागू करतो | `test_idp_enforces_policy_on_token_exchange` |
| क्लायंट क्रेडेन्शियल्स प्रत्येक सेवेच्या अनुमत मर्यादेत राहतात | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| दोन्ही टोकन एंडपॉइंट एकाहून अधिक क्लायंट प्रमाणीकरण पद्धती HTTP 400 सह नाकारतात `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` आणि `Mcp-Name` बॉडीशी जुळले पाहिजे | `test_mcp_request_headers_must_match_body` |
| जारीकर्त्यानुसार अनुक्रमित क्रेडेन्शियल्स | `test_credentials_keyed_by_issuer_after_server_moves` |
| नोंदणी क्रम, CIMD आणि DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK पुरवठादार फिक्स्चरवर कार्य करतात | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| ऑडिट प्रवेशवाढ पकडते | `test_audit_detects_each_kind_of_broadening` |
| ट्रान्सक्रिप्ट्स आणि हे README फिक्स्चरशी जुळतात | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

हे [TypeScript पोर्ट](solution/typescript/README.md) यासह चाचण्या चालवते
तेच ऑडिट. येथून `solution/typescript`, चालवा `npm ci`, `npm run build`, आणि
`npm test`. त्यात तीन प्रेक्षक, चुकीच्या प्रेक्षकाचे नाकारणे,
पर्यायी मार्ग आणि त्याचे स्वच्छ अपयश, RFC 9207 `iss` विसंगती, नाकारलेले
रिफ्रेश टोकन, पाथयुक्त डिस्कव्हरी आणि जारीकर्त्यानुसार अनुक्रमित क्रेडेन्शियल्स समाविष्ट आहेत.

## प्रत्यक्ष टेनंटवर वापरून पाहा

प्रत्यक्ष ओळख प्रदात्याविरुद्ध प्रयोगशाळा पुन्हा चालवण्यासाठी, प्रथम त्याचे प्रकाशित
मेटाडेटा तपासा. येथे शोधा `authorization_grant_profiles_supported` MCP वरील
अधिकृतता सर्व्हरवर आणि `identity_chaining_requested_token_types_supported`
IdP वर. यांपैकी काहीही उपलब्ध नसेल, तर प्रदाता EMA समर्थित करत नाही आणि तुमच्या
क्लायंटने ट्रान्सक्रिप्ट 04 प्रमाणे पर्यायी मार्ग वापरावा. त्यानंतर डीकोड केलेल्या टोकनची तुलना
यातील तक्त्याशी करा [प्रयोगशाळेतील प्रत्येक टोकन](#every-token-in-the-lab).

> [!NOTE]
> ही प्रयोगशाळा Microsoft Entra ID, Okta किंवा इतर कोणत्याही
> होस्टेड IdP विरुद्ध चालवलेली नाही. एखादा प्रदाता ID-JAG जारी करतो का आणि कोणते क्लेम्स देतो, हे
> **असत्यापित** आहे. येथे [Entra ID धडा](../mcp-security-entra/README.md)
> प्रत्यक्ष टेनंटसह कार्यरत वापरकर्ता प्रतिनिधीकरण संरचना दाखवतो.

## ही प्रयोगशाळा काय पडताळत नाही

या बाबी चाचण्यांमध्ये चालवलेल्या नाहीत आणि प्रत्येकावर **असत्यापित**:

- Microsoft Entra ID आणि Okta यांसह प्रत्यक्ष ओळख प्रदात्यांचे वर्तन.
- प्रत्यक्ष नेटवर्किंग आणि TLS. सर्व विनंत्या प्रक्रियेतील फंक्शन कॉल्स आहेत.
- TypeScript पोर्टमध्ये पुन्हा न केलेले Python प्रयोगशाळेचे भाग, उदाहरणार्थ
  SDK पुरवठादार चाचण्या आणि CIMD व DCR नोंदणी. README मध्ये त्यांची यादी आहे.
- या README ची Markdown लिंटिंग आणि Mermaid रेंडरिंग.
- संपूर्ण MCP सर्व्हर अनुरूपता. फिक्स्चर सर्व्हर फक्त `tools/call` उत्तर देतो.
  त्याचा capabilities ऑब्जेक्ट तोच आहे जो एखादा `server/discover` परिणाम देईल,
  पण तो `server/discover` पद्धत उपलब्ध करून देत नाही.
- टोकन एक्स्चेंजचा विषय म्हणून SAML assertions किंवा IdP रिफ्रेश टोकन्स.
- उत्पादनातील की व्यवस्थापन. फिक्स्चर्स सुरू होताना तात्पुरत्या की तयार करतात.

## इतर धड्यांशी याचा संबंध

- [MCP सुरक्षा](../../02-Security/README.md) MCP साठी OAuth ची ओळख करून देते आणि त्यात
  TypeScript CIMD आणि DCR नमुना आहे.
- [Entra ID](../mcp-security-entra/README.md) वापरकर्ता प्रतिनिधीकरणासाठी सर्वसाधारण Entra प्रवेश
  टोकन्स जारी करते. त्यात ID-JAG एक्स्चेंज दाखवलेले नाही.
- [OAuth 2.0 डेमो](../mcp-oauth2-demo/README.md) Spring अधिकृतता
  सर्व्हर चालवतो `client_credentials`. तो क्लायंट क्रेडेन्शियल्स
  विस्ताराच्या करारापूर्वीचा आहे, उदाहरणार्थ क्लायंट assertion प्रेक्षक.

## स्रोतांचा उगम

खालील प्रकाशित पृष्ठांनुसार 2026-12-03 रोजी तपासले. दोन्ही अधिकृतता
विस्तारांची नोंद **स्थिर** म्हणून
[विस्तारांच्या आढाव्यात](https://modelcontextprotocol.io/extensions/overview).

### मानक स्रोत

| विषय | स्रोत | स्थिती |
| --- | --- | --- |
| EMA: टोकन एक्स्चेंज `audience` आणि `resource` (आवश्यक), प्रवेश टोकन प्रेक्षक (आवश्यक), याद्वारे डिस्कव्हरी `authorization_grant_profiles_supported` | [EMA आढावा](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA विनिर्देश 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) कलमे 4, 5.1, 6 | SEP-990, स्थिर |
| ID-JAG स्वरूप, `typ` `oauth-id-jag+jwt`, रिफ्रेश टोकन नाही (नसावे), IdP मेटाडेटा | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) कलमे 4.4.1, 4.4.3, 7 | IETF इंटरनेट-ड्राफ्ट |
| क्लायंट क्रेडेन्शियल्स: assertion `iss`, `sub`, आणि `aud` (फक्त जारीकर्ता), मधील क्लायंट क्षमता `_meta`, पर्यायी सर्व्हर जाहिरात | [OAuth क्लायंट क्रेडेन्शियल्स](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [विनिर्देश 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, स्थिर |
| विस्तार ऐच्छिक आहेत; समर्थित नसल्यास पर्यायी मार्ग वापरा किंवा नकार द्या | [विस्तारांचा आढावा](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | सध्याचे |
| पाथयुक्त जारीकर्ता डिस्कव्हरीचा क्रम (आवश्यक), अचूक मेटाडेटा जारीकर्ता (आवश्यक) | [अधिकृतता सर्व्हर डिस्कव्हरी](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (शक्य), रिफ्रेश टोकन गृहीत धरू नये (करू नये), रिसोर्स मेटाडेटामध्ये नाही (नसावे) | [रिफ्रेश टोकन्स](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| स्टेप-अप स्कोप्सची एकत्रित मागणी करतो | [स्टेप-अप अधिकृतता प्रवाह](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| अधिकृतता प्रतिसाद `iss` पडताळणी (आवश्यक), नॉर्मलायझेशन नाही (करू नये) | [अधिकृतता प्रतिसाद पडताळणी](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| नोंदणी क्रम (असावे), `application_type` (आवश्यक), जारीकर्त्यानुसार अनुक्रमित क्रेडेन्शियल्स (आवश्यक) | [क्लायंट नोंदणी](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR कालबाह्य |
| रिफ्रेशमुळे स्कोप वाढू शकत नाही | [RFC 6749 कलम 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| मेटाडेटा URL आणि जारीकर्ता जुळतात | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) कलमे 3.1 आणि 3.3 | RFC |
| प्रवेश टोकन `typ` `at+jwt` आणि `iss` आणि `aud` तपासण्या | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) कलम 4 | RFC |
| टोकन एक्स्चेंज, JWT bearer grant आणि क्लायंट assertions, PKCE, रिसोर्स इंडिकेटर्स, संरक्षित रिसोर्स मेटाडेटा | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### प्रयोगशाळेतील पद्धत, विनिर्देश नव्हे

- हा `user_delegation_required` एरर आणि सेवा टोकन्स वापरकर्ता साधनांना कॉल करू शकत नाहीत हा नियम
  या प्रयोगशाळेचे सर्व्हर धोरण आहे.
- IdP चे गट धोरण, प्रत्येक सेवेची स्कोप अनुमती आणि
  अधिकृतता सर्व्हरने वगळण्याची निवड `offline_access` या फिक्स्चरमधील सेटिंग्ज आहेत.
- रिफ्रेश टोकन नाकारल्यानंतर त्याच स्कोपसह पुन्हा अधिकृतता घेणे ही सुरक्षित
  पद्धत आहे, जी वरील MUST NOT मधून अनुसरते. विनिर्देश पुढे क्लायंटने काय करावे हे
  निर्धारित करत नाही.
- वापरकर्ता विषयाशी जुळणारा क्लायंट ID नाकारणे, पुन्हा वापरलेली
  assertions नाकारणे आणि assertion ची मुदत ३०० सेकंदांपर्यंत मर्यादित ठेवणे हे सुरक्षा-कठोरतेचे
  निर्णय आहेत.
- `X-Fixture-User` ब्राउझर सत्राची जागा घेतो. प्रत्यक्ष अधिकृतता सर्व्हर
  कुकीज आणि साइन-इन पृष्ठ वापरतात.

परत जा [प्रगत विषय](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
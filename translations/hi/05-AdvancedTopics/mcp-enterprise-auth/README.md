# यह टोकन किसने जारी किया, और यह किसके लिए है?

> यह पाठ इनके लिए है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

हर एक्सेस टोकन दो सवालों के जवाब देता है: इसे किसने जारी किया, और यह किसके लिए है।
इस लैब में आप MCP सर्वर के लिए टोकन प्राप्त करने के तीन तरीके साथ-साथ चलाते हैं,
स्थानीय फ़िक्स्चर के विरुद्ध। फिर आप हर टोकन के जारीकर्ता (`iss`), विषय
(`sub`)और ऑडियंस (`aud`)को पढ़ते हैं, और देखते हैं कि सर्वर उन टोकनों को अस्वीकार कर देते हैं जो
किसी भी सवाल का गलत जवाब देते हैं।

कार्यालय की इमारत के बारे में सोचें। एक **आगंतुक बैज** उपयोगकर्ता प्रतिनिधिमंडल है: स्वागत-कक्ष
एक मेहमान के साइन इन करने के बाद, उसके लिए एक मंज़िल का बैज **डिलीवरी
वैन पास** क्लाइंट क्रेडेंशियल्स हैं: इससे वाहन अंदर आ सकता है, लेकिन उसके पीछे कोई व्यक्ति नहीं होता,
इसलिए यह किसी का कार्यालय नहीं खोल सकता। एक **कर्मचारी बैज** मुख्य
कार्यालय द्वारा जारी किया गया, Enterprise-Managed Authorization (EMA)है: मुख्य कार्यालय
कर्मचारी की पुष्टि करता है, और स्थानीय स्वागत-कक्ष उस पत्र को मंज़िल के बैज से बदल देता है। कोई भी
दरवाज़ा सीधे खोलने के लिए मुख्य कार्यालय के पत्र का इस्तेमाल नहीं करता।

इस लैब में दो स्थिर प्राधिकरण एक्सटेंशन, क्लाइंट मेटाडेटा खोजने के तरीके में एक बदलाव,
और टोकनों के दुरुपयोग को रोकने वाली जाँचें शामिल हैं:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, स्थिर)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, स्थिर)
- [प्राधिकरण सर्वर की खोज](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  पाथ वाले जारीकर्ताओं के लिए (SEP-2351)
- [रीफ़्रेश टोकन](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  जिसे जारी करने से प्राधिकरण सर्वर मना कर सकता है (SEP-2207)
- प्राधिकरण प्रतिक्रिया में जारीकर्ता की जाँच
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), और क्लाइंट
  क्रेडेंशियल, जो हर जारीकर्ता के लिए अलग रखे जाते हैं

> [!IMPORTANT]
> यहाँ सब कुछ शिक्षण के लिए बनाया गया फ़िक्स्चर है। पहचान प्रदाता, प्राधिकरण
> सर्वर और MCP सर्वर Python ऑब्जेक्ट हैं, जो अस्थायी
> ES256 कुंजियों और एक स्थिर घड़ी से टोकन पर हस्ताक्षर करते हैं। अनुरोध प्रक्रिया से बाहर नहीं जाते। इन
> फ़िक्स्चर को प्रोडक्शन में न कॉपी करें। इसके बजाय अपने पहचान प्रदाता और MCP SDK का इस्तेमाल करें।

## सीखने के उद्देश्य

- तीनों फ़्लो बनाएँ: प्राधिकरण कोड और PKCE के साथ उपयोगकर्ता प्रतिनिधिमंडल,
  मशीन-से-मशीन (M2M) क्लाइंट क्रेडेंशियल्स एक्सटेंशन के साथ, और EMA
  में पहचान दावे का एक्सेस टोकन के लिए आदान-प्रदान।
- हर फ़्लो के हर टोकन का जारीकर्ता, विषय और ऑडियंस बताएँ, और
  समझाएँ कि ID टोकन, ID-JAG और एक्सेस टोकन की ऑडियंस तीन
  अलग-अलग क्यों होती हैं।
- सेवा पहचान की तुलना एंटरप्राइज़ पहचान
  प्रदाता (IdP).
- के ज़रिए प्रतिनिधित्व किए गए उपयोगकर्ता से करें। पहचानें कि प्राधिकरण सर्वर किसी एक्सटेंशन की घोषणा नहीं करता, और
  मुख्य फ़्लो पर वापस जाएँ या साफ़ तौर पर विफल हों।
- पाथ वाले जारीकर्ता के लिए मेटाडेटा URL, MCP द्वारा आवश्यक क्रम में बनाएँ।
- ऐसे प्राधिकरण सर्वर को संभालें जो रीफ़्रेश टोकन जारी करने से मना कर दे,
  बिना अधिक एक्सेस माँगे।
- जारीकर्ता की तीन जाँचों में अंतर समझें: मेटाडेटा जारीकर्ता, प्राधिकरण प्रतिक्रिया
  जारीकर्ता और एक्सेस टोकन जारीकर्ता।
- क्लाइंट क्रेडेंशियल को प्राधिकरण सर्वर के जारीकर्ता के अनुसार रखें, और पंजीकरण
  अनुशंसित क्रम में करें।

## पूर्वापेक्षाएँ

OAuth के अनुभाग पढ़ें: [MCP security](../../02-Security/README.md)।
[Entra ID lesson](../mcp-security-entra/README.md) और
[OAuth 2.0 demo](../mcp-oauth2-demo/README.md) में एक वास्तविक टेनेंट और Spring
प्राधिकरण सर्वर दिखाया गया है। इस लैब के लिए इनमें से किसी की ज़रूरत नहीं है।

| भाषा | रनटाइम | पिन किया गया SDK | निर्देश |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | कोई नहीं; TypeScript `6.0.3` बिल्ड के लिए | [TypeScript समाधान](solution/typescript/README.md) |
| HTTP | कोई भी Markdown व्यूअर | कोई नहीं | [ट्रांसक्रिप्ट](#run-the-lab) |

क्लाउड संसाधनों, खातों या नेटवर्क एक्सेस की आवश्यकता नहीं है। TypeScript
पोर्ट समान स्थानीय जारीकर्ताओं के साथ मुख्य कॉन्ट्रैक्ट चलाता है। इसमें
Python के सभी परीक्षण दोहराए नहीं गए हैं; इसकी README देखें।

60 से 90 मिनट का समय रखें।

## पक्षकारों से परिचित हों

| पक्षकार | पहचानकर्ता | भूमिका |
| --- | --- | --- |
| एंटरप्राइज़ IdP | `https://idp.example.com` | उपयोगकर्ताओं को साइन इन कराता है और ID टोकन तथा ID-JAG जारी करता है |
| MCP प्राधिकरण सर्वर, टेनेंट 1 | `https://auth.example.com/tenant1` | दोनों MCP सर्वरों के लिए एक्सेस टोकन जारी करता है। इसके जारीकर्ता में एक पाथ है। |
| MCP प्राधिकरण सर्वर, टेनेंट 2 | `https://auth.example.com/tenant2` | इसका इस्तेमाल केवल तब होता है जब नोट्स सर्वर बदलता है |
| MCP सर्वर A | `https://mcp.example.com/notes` | नोट्स टूल: `list_my_notes`, `create_note`, `index_stats` |
| MCP सर्वर B | `https://mcp.example.com/reports` | रिपोर्ट टूल: `nightly_summary` |
| उपयोगकर्ता | `00u-alice` (वित्त), `00u-bob` (बिक्री) | एंटरप्राइज़ नीति वित्त को पढ़ने और लिखने, तथा बिक्री को केवल पढ़ने की अनुमति देती है |

क्लाइंट हैं `notes-desktop` (एक डेस्कटॉप ऐप, जिसमें उपयोगकर्ता साइन इन करता है),
`notes-agent` (एक AI एजेंट, जिसकी पुष्टि एंटरप्राइज़ IdP करता है), और दो सेवाएँ
जिनमें कोई उपयोगकर्ता नहीं है: `notes-indexer` और `nightly-report-bot`.

## एक्सेस टोकन पाने के तीन तरीके

### प्राधिकरण कोड और PKCE के साथ उपयोगकर्ता प्रतिनिधिमंडल

यह मुख्य MCP फ़्लो है। Alice डेस्कटॉप ऐप का इस्तेमाल करती है। ऐप उसके ब्राउज़र को
PKCE चैलेंज के साथ MCP प्राधिकरण सर्वर पर भेजता है
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) और एक `resource`
पैरामीटर ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) का इस्तेमाल करता है, जो
MCP सर्वर का नाम बताता है। वापस मिलने वाला एक्सेस टोकन Alice के बारे में है और उसी एक
सर्वर के लिए है।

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

जब `create_note` लौटाता है `403 insufficient_scope`तो ऐप
[स्टेप-अप फ़्लो](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
चलाता है और पहले माँगी गई अनुमतियों तथा चैलेंज में
बताई गई अनुमतियों के सम्मिलित रूप की माँग करता है (SEP-2350)। देखें [ट्रांसक्रिप्ट 01](transcripts/01-user-delegation.md).

### क्लाइंट क्रेडेंशियल्स एक्सटेंशन के साथ मशीन-से-मशीन

रात में चलने वाले जॉब का कोई उपयोगकर्ता नहीं है। यह हस्ताक्षरित क्लाइंट
अभिकथन ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) से अपनी पहचान साबित करता है और
इसका इस्तेमाल करता है `client_credentials` ग्रांट। इसमें कोई ब्राउज़र या सहमति स्क्रीन नहीं है।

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

देखें [ट्रांसक्रिप्ट 02](transcripts/02-client-credentials.md)। इसमें
`notes-indexer`एक दूसरी सेवा भी दिखाई गई है, जो क्लाइंट सीक्रेट से प्रमाणीकरण करती है।

### एंटरप्राइज़-प्रबंधित प्राधिकरण

Alice पहले ही अपनी कंपनी के IdP के ज़रिए AI एजेंट में साइन इन कर चुकी है, इसलिए एजेंट
के पास उसका ID टोकन है। एजेंट IdP से उस ID टोकन का आदान-प्रदान करके एक
Identity Assertion JWT Authorization Grant (ID-JAG) पाने के लिए टोकन एक्सचेंज
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))का इस्तेमाल करता है। फिर वह
JWT bearer ग्रांट के साथ ID-JAG को MCP प्राधिकरण सर्वर के सामने प्रस्तुत करता है। Alice को
सहमति स्क्रीन नहीं दिखती, और IdP की नीति तय करती है कि एजेंट क्या कर सकता है।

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

देखें [ट्रांसक्रिप्ट 03](transcripts/03-enterprise-managed-authorization.md)। इसका
आख़िरी अनुरोध ID-JAG को सीधे MCP सर्वर पर भेजता है, जो इसे अस्वीकार कर देता है।

## हर टोकन का जारीकर्ता और ऑडियंस पढ़ें

### ID-JAG एक्सचेंज में जारीकर्ता और ऑडियंस

तीन टोकन, दो जारीकर्ता, तीन ऑडियंस। हर टोकन केवल
अगले चरण तक मान्य है। लेबल फ़िक्स्चर के वास्तविक क्लेम मान हैं, और एक परीक्षण
टोकनों की तुलना वायर पर मौजूद टोकनों से करता है।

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

- इसका **ID token**'का ऑडियंस SSO क्लाइंट है (`notes-agent-sso`)। यह साबित करता है कि
  Alice ने एजेंट में साइन इन किया है। यह कहीं और काम नहीं आता।
- इसका **ID-JAG**'ऑडियंस MCP प्राधिकरण सर्वर का जारीकर्ता है। EMA
  विशिष्टता कहती है कि टोकन एक्सचेंज का `audience` "**MUST** Resource Authorization Server का जारीकर्ता
  पहचानकर्ता होना चाहिए", और `resource`, यदि सेट किया गया हो, तो
  "**MUST** MCP Server का Resource Identifier होना चाहिए"
  ([EMA अनुभाग 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- इसका **access token**'ऑडियंस MCP सर्वर है। प्राधिकरण सर्वर को इसे
  "**MUST**" "ID-JAG में मौजूद `resource` क्लेम
  द्वारा पहचाने गए MCP Server तक सीमित रखना चाहिए" (EMA अनुभाग 5.1).

MCP सर्वर केवल अपने `at+jwt` टोकन
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) प्राधिकरण सर्वर से
स्वीकार करता है, जहाँ ऑडियंस स्वयं वह सर्वर होता है। इसीलिए यह ID-JAG को कभी स्वीकार नहीं करता,
भले ही दोनों में Alice विषय हो।

### क्लाइंट क्रेडेंशियल्स कॉन्ट्रैक्ट में जारीकर्ता और ऑडियंस

M2M में क्लाइंट अपना अभिकथन जारी करता है, और इसमें कहीं भी कोई उपयोगकर्ता नहीं होता।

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

क्लाइंट क्रेडेंशियल्स एक्सटेंशन कहता है कि अभिकथन का `iss` और `sub` होना चाहिए
क्लाइंट ID, और इसका `aud` प्राधिकरण सर्वर का जारीकर्ता पहचानकर्ता होना चाहिए, "
एकमात्र मान के रूप में", न कि टोकन एंडपॉइंट URL
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
फ़िक्स्चर उस अभिकथन को अस्वीकार करता है जिसका पता टोकन एंडपॉइंट हो, और यह
दोबारा चलाए गए अभिकथन को भी अस्वीकार करता है।

### लैब का हर टोकन

| टोकन | जारीकर्ता (`iss`) | विषय (`sub`) | ऑडियंस (`aud`) | किसकी ओर से कार्य करता है | किसके द्वारा जाँचा जाता है |
| --- | --- | --- | --- | --- | --- |
| उपयोगकर्ता प्रतिनिधिमंडल का एक्सेस टोकन | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, के ज़रिए `notes-desktop` | MCP सर्वर A |
| क्लाइंट अभिकथन | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | कोई नहीं। यह क्लाइंट की पहचान साबित करता है। | MCP प्राधिकरण सर्वर |
| क्लाइंट क्रेडेंशियल्स का एक्सेस टोकन | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | स्वयं सेवा | MCP सर्वर B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, एजेंट में साइन इन करती हुई | एजेंट |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, के ज़रिए `notes-agent` | MCP प्राधिकरण सर्वर |
| EMA एक्सेस टोकन | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, के ज़रिए `notes-agent` | MCP सर्वर A |

सर्वर B के लिए टोकन सर्वर A पर अस्वीकार कर दिया जाता है। ऐसा उस टोकन के साथ भी होता है जिसकी
ऑडियंस में दोनों सर्वर हों, टेनेंट 2 का टोकन हो, रूट जारीकर्ता का नाम बताने वाला टोकन
`https://auth.example.com`हो, या जिसकी समय-सीमा समाप्त हो गई हो। हर टोकन को
`401 invalid_token`.

## सेवा पहचान बनाम उपयोगकर्ता प्रतिनिधिमंडल

दोनों एक्सटेंशन ब्राउज़र को छोड़ देते हैं, इसलिए इनमें भ्रम होना आसान है। अंतर यह है कि
टोकन किसके बारे में है। यहाँ, `notes-indexer` क्लाइंट क्रेडेंशियल्स का इस्तेमाल करता है और
`notes-agent` उसी नोट्स सर्वर पर EMA का इस्तेमाल करता है।

| सवाल | क्लाइंट क्रेडेंशियल्स (सेवा पहचान) | एंटरप्राइज़-प्रबंधित प्राधिकरण (उपयोगकर्ता प्रतिनिधिमंडल) |
| --- | --- | --- |
| एक्सटेंशन | `io.modelcontextprotocol/oauth-client-credentials` (स्थिर) | `io.modelcontextprotocol/enterprise-managed-authorization` (स्थिर) |
| इसे कौन शुरू करता है | एक शेड्यूल किया गया जॉब, जिसमें कोई उपयोगकर्ता मौजूद नहीं होता | Alice, एक ऐसे AI एजेंट के ज़रिए जिसमें उसने साइन इन किया है |
| कॉल करने वाले की पुष्टि कौन करता है | क्लाइंट स्वयं, सीक्रेट या हस्ताक्षरित अभिकथन के ज़रिए | एंटरप्राइज़ IdP, Alice के बारे में ID-JAG के ज़रिए |
| MCP प्राधिकरण सर्वर पर ग्रांट | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ब्राउज़र रीडायरेक्ट | कोई नहीं | कोई नहीं। एजेंट कभी MCP प्राधिकरण सर्वर के प्राधिकरण एंडपॉइंट पर नहीं जाता। |
| एक्सेस टोकन `sub` | `notes-indexer`, क्लाइंट | `00u-alice`, उपयोगकर्ता |
| एक्सेस टोकन `client_id` | `notes-indexer` | `notes-agent` |
| एक्सेस टोकन `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| स्कोप की सीमा कौन तय करता है | उस क्लाइंट के लिए प्राधिकरण सर्वर की अनुमति (`notes:read`) | पहले उपयोगकर्ता के समूह के लिए IdP नीति, फिर प्राधिकरण सर्वर |
| `list_my_notes` (किसी उपयोगकर्ता की ओर से कार्य करता है) | 403 `user_delegation_required` | 200, की ओर से कार्य करता हुआ `00u-alice` |
| `index_stats` (सेवा टूल) | 200, कोई उपयोगकर्ता नहीं: सेवा स्वयं के रूप में कार्य करती है | 200, की ओर से कार्य करते हुए `00u-alice` |
| रीफ़्रेश टोकन | कुछ नहीं। समान क्रेडेंशियल के साथ नया टोकन अनुरोध करें। | कुछ नहीं। IdP से नया ID-JAG प्राप्त करें। |

क्लाइंट क्रेडेंशियल टोकन का `sub` के बराबर `client_id`. नोट्स सर्वर
इसे "कोई उपयोगकर्ता नहीं" मानता है और किसी उपयोगकर्ता की ओर से कार्य करने वाले टूल को अस्वीकार करता है। यह इस लैब की सर्वर
नीति है, एक्सटेंशन का नियम नहीं। आपका सर्वर तय करता है कि सेवा किन
टूल को कॉल कर सकती है। किसी ऐसे क्लाइंट ID को, जो संयोग से किसी उपयोगकर्ता के
subject से मेल खाता हो, उस उपयोगकर्ता के रूप में कार्य न करने दें; इस लैब का authorization server ऐसे क्लाइंट को
रजिस्टर करने से मना करता है।

EMA के ज़रिए भी नीति इसी तरह लागू होती है। Bob बिक्री विभाग में है, इसलिए IdP उसे
`notes:read` केवल देता है। जब `create_note` माँगता है `notes:write`, एजेंट
आगे बढ़ता है, IdP फिर भी केवल पढ़ने की अनुमति देता है, और एजेंट
`403 insufficient_scope` के बजाय रुक जाता है।

## एक्सटेंशन पर बातचीत करें, और उसके न होने पर फ़ॉलबैक करें

एक्सटेंशन वैकल्पिक हैं: "एक्सटेंशन वैकल्पिक हैं और डिफ़ॉल्ट रूप से कभी सक्रिय नहीं होते"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
हर पक्ष बताता है कि वह किन चीज़ों का समर्थन करता है:

- क्लाइंट हर अनुरोध के
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`में एक्सटेंशन सूचीबद्ध करता है।
  ट्रांसक्रिप्ट में यह हर `tools/call`.
- के लिए, क्लाइंट MCP authorization server के मेटाडेटा में
  `urn:ietf:params:oauth:grant-profile:id-jag` को
  `authorization_grant_profiles_supported` (EMA अनुभाग 6)में जाँचता है, और IdP के
  मेटाडेटा में `urn:ietf:params:oauth:token-type:id-jag` को
  `identity_chaining_requested_token_types_supported`.
- क्लाइंट क्रेडेंशियल के लिए, authorization server `client_credentials`
  को `grant_types_supported`में सूचीबद्ध करता है। MCP सर्वर एक्सटेंशन को
  अपनी `server/discover` क्षमताओं में भी घोषित कर सकता है, जिसे एक्सटेंशन वैकल्पिक, लेकिन
  अनुशंसित, कहता है।

जब किसी एक पक्ष द्वारा एक्सटेंशन का समर्थन नहीं किया जाता, तो "समर्थन करने वाले पक्ष को
या तो कोर प्रोटोकॉल के व्यवहार पर फ़ॉलबैक करना चाहिए या अनुरोध अनिवार्य होने पर उसे
उपयुक्त त्रुटि के साथ अस्वीकार करना चाहिए"
([सहज रूप से सीमित कार्यक्षमता पर जाना](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
लैब दोनों नतीजों की जाँच करती है:

| स्थिति | क्लाइंट क्या करता है | पहुँच प्रदान की गई |
| --- | --- | --- |
| Authorization server ID-JAG प्रोफ़ाइल का प्रचार नहीं करता, और एजेंट के पास फ़ॉलबैक है | कोर authorization code फ़्लो का उपयोग करता है। यह IdP को कभी कॉल नहीं करता। | उसी `notes:read` की माँग करता जो यह करता |
| वही, लेकिन एजेंट को EMA आवश्यक है | उत्पन्न करता है `ExtensionUnavailable` कोई भी token अनुरोध भेजने से पहले | कुछ नहीं |
| Authorization server समर्थन नहीं करता `client_credentials` | उत्पन्न करता है `ExtensionUnavailable`. कोई क्रेडेंशियल नहीं भेजा जाता। | कुछ नहीं |
| MCP सर्वर क्लाइंट क्रेडेंशियल एक्सटेंशन का प्रचार नहीं करता | फिर भी काम करता है: निर्णय authorization server का मेटाडेटा करता है | `reports:read` केवल |

फ़ॉलबैक करने का मतलब कभी भी अधिक माँगना नहीं होता। फ़ॉलबैक क्लाइंट उन्हीं
स्कोप का अनुरोध करता है जिन्हें MCP सर्वर ने नाम दिया है, न कि उन स्कोप का जिनकी अनुमति एक्सटेंशन दे सकता था। देखें
[ट्रांसक्रिप्ट 04](transcripts/04-extension-not-advertised.md).

## पाथ वाले issuer का मेटाडेटा खोजें

टेनेंट 1 के issuer में एक पाथ है: `https://auth.example.com/tenant1`. इसे URL में डालने के दो
तरीके हैं: `/.well-known/` इस तरह का नाम:

- **पाथ में प्रविष्टि** well-known नाम को होस्ट और पाथ के बीच रखती है।
- **पाथ के अंत में जोड़ना** well-known नाम को पाथ के बाद जोड़ता है।

पाथ घटकों वाले issuer URL के लिए, "क्लाइंट **को अवश्य** समापन बिंदुओं को निम्नलिखित प्राथमिकता क्रम में
आज़माना चाहिए"
([Authorization server की खोज](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. पाथ में प्रविष्टि के साथ OAuth 2.0 authorization server मेटाडेटा:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. पाथ में प्रविष्टि के साथ OpenID Connect खोज:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. पाथ के अंत में जोड़ने के साथ OpenID Connect खोज:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

बिना पाथ वाले issuer के लिए, जैसे IdP, क्लाइंट पहले
`/.well-known/oauth-authorization-server` और फिर
`/.well-known/openid-configuration` को मूल पाथ पर आज़माता है।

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

फ़िक्स्चर टेनेंट 1 का मेटाडेटा तीनों में से किसी भी URL पर दे सकता है। यह
होस्ट के मूल पाथ पर एक भ्रामक दस्तावेज़ भी देता है, जो issuer का नाम `https://auth.example.com`
रखता है और एक `notes:admin` स्कोप प्रदान करता है। क्लाइंट पहले `200`पर रुक जाता है और कभी
मूल URL का अनुरोध नहीं करता; साथ ही ऐसे किसी भी दस्तावेज़ को अस्वीकार करता है जिसका `issuer` ठीक-ठीक
वही issuer न हो जिसकी उसने खोज की थी। विनिर्देश कहता है कि यदि issuers अलग हों, तो
"क्लाइंट को **कदापि नहीं** मेटाडेटा का उपयोग करना चाहिए"। MCP Python SDK भी वही
सूची बनाता है, और एक परीक्षण दोनों की तुलना करता है। देखें
[ट्रांसक्रिप्ट 05](transcripts/05-pathful-issuer-discovery.md), जहाँ पहले दो
URL ये लौटाते हैं `404`.

## रीफ़्रेश टोकन मिलने की उम्मीद न रखें

ये [रीफ़्रेश टोकन के नियम](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) क्लाइंट को अनुमति देते हैं, वादा नहीं। क्लाइंट "**सकता है** जोड़ सकता है
`offline_access` को `scope` पैरामीटर में", जब authorization server इसे
में सूचीबद्ध करता है `scopes_supported`, और इसे "**कदापि नहीं** यह मानना चाहिए कि रीफ़्रेश टोकन
जारी किए जाएँगे; AS के पास निर्णय लेने का अधिकार रहता है"। MCP सर्वरों को "**नहीं करना चाहिए**" सूचीबद्ध
`offline_access` इन्हें अपने संरक्षित संसाधन मेटाडेटा में।

टेनेंट 1 सूचीबद्ध करता है `offline_access` और `refresh_token` अनुदान, लेकिन इस
परिदृश्य में वह रीफ़्रेश टोकन जारी नहीं करने का निर्णय लेता है। वह `notes:read` देता है और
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

क्लाइंट अतिरिक्त स्कोप के साथ दोबारा प्रयास नहीं करता, और ऐसा रीफ़्रेश
अनुरोध नहीं भेजता जिसके लिए उसके पास टोकन ही न हो। जब access token की अवधि समाप्त होती है, तो वह फिर से प्राधिकरण प्राप्त करता है
बिल्कुल उन्हीं स्कोप के साथ जिनका उसने पहली बार अनुरोध किया था। देखें
[ट्रांसक्रिप्ट 06](transcripts/06-refresh-token-declined.md).

पूरी लैब में दो संबंधित नियम लागू होते हैं:

- रीफ़्रेश कभी भी स्कोप का दायरा नहीं बढ़ाता। मूल
  अनुमति से अधिक माँगने वाला रीफ़्रेश अनुरोध, `invalid_scope`
  ([RFC 6749 अनुभाग 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  के अनुसार, रीफ़्रेश टोकन को किसी अन्य संसाधन पर नहीं ले जा सकता, और हर रोटेट किया गया रीफ़्रेश
  टोकन केवल एक बार काम करता है। अधिक स्कोप के लिए हमेशा उपयोगकर्ता से दोबारा पूछना होता है।
- EMA access token के साथ कोई रीफ़्रेश टोकन नहीं आता। Authorization server
  को ID-JAG के लिए "रीफ़्रेश टोकन नहीं लौटाना चाहिए", और access token की अवधि समाप्त होने पर क्लाइंट को नया
  ID-JAG मिलता है
  ([ID-JAG अनुभाग 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## तीन अलग-अलग issuers की जाँच करें

"Issuer" तीन अलग-अलग जाँचों में आता है, और हर जाँच एक अलग
हमले को रोकती है:

| जाँच | तुलना करें | इसके साथ | नियम | मेल न खाने पर |
| --- | --- | --- | --- | --- |
| मेटाडेटा issuer | `issuer` मेटाडेटा दस्तावेज़ में | उस issuer से जिसकी मदद से आपने URL बनाया | [RFC 8414 अनुभाग 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | मेटाडेटा का उपयोग न करें |
| Authorization response issuer | `iss` आपके ऐप पर वापस redirect किए गए response में | उस issuer से जहाँ आपने उपयोगकर्ता को भेजा था | [RFC 9207 अनुभाग 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | कोड रिडीम न करें और त्रुटि न दिखाएँ |
| Access token issuer | `iss` टोकन में claim | MCP सर्वर के अपने authorization server से | [RFC 9068 अनुभाग 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

दूसरी जाँच एक mix-up हमले को रोकती है, जिसमें एक दुर्भावनापूर्ण authorization server
आपके ऐप को दूसरे सर्वर का कोड उसे भेजने के लिए बहकाता है। MCP क्लाइंट को "**अवश्य**
RFC9207 अनुभाग 2.4 में दिए गए सत्यापन को लागू करना चाहिए, इससे पहले कि वे
किसी भी token endpoint पर authorization code भेजें", और वे साधारण string
तुलना का उपयोग करते हैं, जिसमें न तो अक्षरों के केस को अनदेखा किया जाता है और न ही अंतिम स्लैश को सामान्यीकृत किया जाता है
([Authorization response का सत्यापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` response में | क्लाइंट की कार्रवाई |
| --- | --- | --- |
| `true` | मौजूद | दर्ज issuer से तुलना करें |
| `true` | अनुपस्थित | response अस्वीकार करें |
| `false` या अनुपस्थित | मौजूद | दर्ज issuer से तुलना करें |
| `false` या अनुपस्थित | अनुपस्थित | आगे बढ़ें |

लैब के परीक्षण इस तालिका की हर पंक्ति को MCP Python SDK के
`validate_authorization_response_iss`के विरुद्ध चलाते हैं, और जाँचते हैं कि मेल न खाने पर
क्लाइंट किसी भी token अनुरोध से पहले रुक जाए। इसमें TypeScript नमूना
[MCP सुरक्षा](../../02-Security/samples/cimd-dcr-auth/README.md) भी वही
जाँचें
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"issuer मेल न खाने पर token exchange से पहले रुकना चाहिए"।

> [!WARNING]
> टोकन का subject यह नहीं बताता कि उसे किसने जारी किया। ID-JAG और access
> token, दोनों `00u-alice`के बारे में हैं। हमेशा जाँचें `iss`, `aud`, और `typ`
> दोनों को साथ में, और केवल उन्हीं issuers पर भरोसा करें जिन्हें आपने कॉन्फ़िगर किया है।

## हर authorization server के लिए एक बार रजिस्टर करें

हर विकल्प का समर्थन करने वाले क्लाइंट को "**चाहिए**" इस क्रम में रजिस्टर करना
([क्लाइंट रजिस्ट्रेशन](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. उस authorization server के लिए पहले से रजिस्टर की गई क्लाइंट जानकारी।
2. एक Client ID Metadata Document (CIMD), जब authorization server
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR)निर्धारित करता है, जिसे अप्रचलित घोषित किया गया है और
   पिछली संगतता के लिए रखा गया है।
4. उपयोगकर्ता से पूछें।

क्रेडेंशियल उसी authorization server के होते हैं जिसने उन्हें जारी किया है। क्लाइंट को
"**अवश्य** उन क्रेडेंशियल को उसी विशिष्ट authorization server से जोड़ना चाहिए
जिसने उन्हें जारी किया है, और इस जोड़ के लिए authorization server के `issuer` identifier का उपयोग करना चाहिए", और
"**कदापि नहीं** किसी दूसरे authorization server के क्लाइंट क्रेडेंशियल दोबारा उपयोग करने चाहिए"
(उसी पृष्ठ पर, Authorization Server Binding).

में [ट्रांसक्रिप्ट 07](transcripts/07-client-registration.md), नोट्स सर्वर
टेनेंट 1 से टेनेंट 2 पर जाता है। तीन डेस्कटॉप क्लाइंट के पास `notes-desktop`,
टेनेंट 1 द्वारा जारी किए गए हैं, इसलिए कोई भी उन्हें टेनेंट 2 को नहीं भेजता:

- CIMD क्लाइंट अपने HTTPS क्लाइंट ID का उपयोग करता है, जो CIMD का समर्थन करने वाले किसी भी authorization
  server पर काम करता है। यह रजिस्ट्रेशन endpoint को कभी कॉल नहीं करता।
- ऐसा DCR क्लाइंट जो `application_type` छोड़ देता है, अस्वीकार कर दिया जाता है, क्योंकि OIDC
  इसे `web` मानता है और `web` ऐप loopback redirect URI का उपयोग नहीं कर सकता। DCR
  क्लाइंट को "**अवश्य** उपयुक्त `application_type`".
- निर्दिष्ट करना चाहिए। ऐसा DCR क्लाइंट जो `application_type: "native"` भेजता है, सफल होता है और
  नई क्लाइंट ID को टेनेंट 2 के issuer के अंतर्गत सहेजता है।

DCR सेवा पहचान भी नहीं बना सकता। इस
लैब में authorization server केवल सार्वजनिक क्लाइंट को `authorization_code` और
`refresh_token` अनुदान के साथ रजिस्टर करता है, और CIMD दस्तावेज़ स्वयं को
`client_credentials`.

## ऐसा अनुरोध मेटाडेटा भेजें जिसे सर्वर जाँच सके

ट्रांसक्रिप्ट में हर MCP अनुरोध के साथ `Mcp-Method` और `Mcp-Name`
हेडर, JSON-RPC बॉडी के साथ भेजे जाते हैं
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
फ़िक्स्चर MCP सर्वर टोकन की जाँच करता है, फिर ऐसे अनुरोध को अस्वीकार करता है जिसके हेडर
बॉडी से मेल न खाते हों; वह HTTP `400` और JSON-RPC त्रुटि के साथ अस्वीकार करता है `-32020`, इससे पहले कि वह
कोई भी टूल चलाए।
क्लाइंट हर `_meta` अनुरोध में अपना प्रोटोकॉल संस्करण और क्लाइंट जानकारी भी
भेजता है, क्योंकि कोई सत्र इन्हें याद नहीं रखता।

## लैब चलाएँ

सेटअप के लिए [Python समाधान](solution/python/README.md) का पालन करें, फिर
से डेमो चलाएँ `solution/python`:

```powershell
python -W error demo.py
```

डेमो आठ परिदृश्य चलाता है और एक JSON रिपोर्ट प्रिंट करता है। कमिट किए गए HTTP
ट्रांसक्रिप्ट में वायर पर भेजे गए वही अनुरोध दिखते हैं:

| ट्रांसक्रिप्ट | क्या देखना है |
| --- | --- |
| [01 उपयोगकर्ता प्रतिनिधिमंडल](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` redirect पर, आगे की अनुमति `notes:read notes:write` |
| [02 क्लाइंट क्रेडेंशियल](transcripts/02-client-credentials.md) | क्लाइंट assertion, `sub` बराबर है `client_id`, `403 user_delegation_required` |
| [03 एंटरप्राइज़-प्रबंधित प्राधिकरण](transcripts/03-enterprise-managed-authorization.md) | Token exchange `audience`, JWT bearer grant, MCP सर्वर द्वारा अस्वीकृत ID-JAG |
| [04 एक्सटेंशन का प्रचार नहीं किया गया](transcripts/04-extension-not-advertised.md) | कोई IdP अनुरोध नहीं, authorization code फ़्लो पर फ़ॉलबैक |
| [05 पाथ वाले issuer की खोज](transcripts/05-pathful-issuer-discovery.md) | दो `404` उत्तर, फिर तीसरे URL पर मेटाडेटा |
| [06 रिफ़्रेश टोकन अस्वीकृत](transcripts/06-refresh-token-declined.md) | `offline_access` अनुरोधित, `notes:read` प्रदान किए गए, पुनः प्राधिकरण |
| [07 क्लाइंट पंजीकरण](transcripts/07-client-registration.md) | CIMD, अस्वीकृत DCR अनुरोध, फिर `application_type` `native` |

### अपेक्षित आउटपुट

यहाँ रिपोर्ट संक्षिप्त की गई है: कुछ कुंजियाँ छोड़ दी गई हैं, और दिखाया गया प्रत्येक मान
डेमो से बिल्कुल मेल खाता है। एक परीक्षण इस ब्लॉक की तुलना `demo.py`.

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

## व्यवहार सत्यापित करें

यहाँ से `solution/python`, चलाएँ:

```powershell
python -W error -m pytest -q
```

33 परीक्षण सफल होने की अपेक्षा करें। हर परीक्षण का अंत एक ऑडिट से होता है, जो अनुरोध
लॉग पढ़ता है, जारी किए गए या स्वीकार किए गए हर टोकन को सत्यापित करता है, और उसकी तुलना
कॉन्फ़िगरेशन से ली गई सीमाओं से करता है: प्रत्येक MCP सर्वर द्वारा परिभाषित स्कोप, हर
सेवा की अनुमति और प्रत्येक समूह की IdP नीति। रिफ़्रेश की भी उस ग्रांट के
खिलाफ़ जाँच होती है जिससे वह आया था। इसलिए कोई परीक्षण तब सफल नहीं हो सकता जब कोई फ़्लो चुपचाप
पहुँच का दायरा बढ़ा दे, और एक मेटा-टेस्ट साबित करता है कि ऑडिट हर तरह के दायरा-विस्तार को पकड़ता है।

| मानदंड | परीक्षण |
| --- | --- |
| ID-JAG एक्सचेंज आरेख में जारीकर्ता और ऑडियंस वास्तविक टोकनों से मेल खाते हैं | `test_c1_id_jag_exchange_issuers_and_audiences` |
| क्लाइंट क्रेडेंशियल अनुबंध आरेख में जारीकर्ता और ऑडियंस वास्तविक टोकनों से मेल खाते हैं | `test_c1_client_credentials_contract_issuers_and_audiences` |
| सेवा पहचान बनाम उपयोगकर्ता प्रतिनिधिमंडल तालिका फ़िक्स्चर से मेल खाती है | `test_c2_service_identity_versus_user_delegation_table` |
| केवल स्थानीय मेटाडेटा, सॉकेट अक्षम | `test_c3_all_metadata_comes_from_local_fixtures` |
| पाथयुक्त जारीकर्ता: SEP-2351 क्रम में पहले जोड़ना, फिर अपेंड करना | `test_c4_pathful_issuer_insertion_then_appending_order` |
| प्राधिकरण सर्वर रिफ़्रेश टोकन अस्वीकार करता है, और क्लाइंट उन्हीं स्कोप के साथ पुनः प्राधिकरण करता है | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE के साथ उपयोगकर्ता प्रतिनिधिमंडल और `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| तीन अलग-अलग ऑडियंस, और MCP सर्वर कभी ID-JAG स्वीकार नहीं करता | `test_c1_id_jag_exchange_issuers_and_audiences` |
| गलत ऑडियंस वाला टोकन अस्वीकार किया जाता है | `test_wrong_audience_token_rejected` |
| EMA का विज्ञापन न होने पर फ़ॉलबैक | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| क्लाइंट क्रेडेंशियल समर्थित नहीं | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` टोकन अनुरोध से पहले बेमेल को अस्वीकार किया जाता है | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| जारीकर्ता की तीन जाँचें अलग-अलग हैं | `test_three_issuer_checks_are_distinct` |
| रिफ़्रेश से स्कोप कभी व्यापक नहीं होता | `test_refresh_never_broadens_scope` |
| EMA, रिफ़्रेश टोकन के बजाय नए ID-JAG से नवीनीकरण करता है | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| प्राधिकरण सर्वर अमान्य ID-JAG अस्वीकार करता है: गलत `aud`, `resource`, `client_id`, `typ`, या हस्ताक्षर कुंजी, समाप्त हो चुका, विषय नहीं, या ID-JAG की सीमा से बाहर का स्कोप | `test_as_rejects_id_jag_claim_violations` |
| IdP टोकन एक्सचेंज के समय समूह नीति और ऑडियंस नियम लागू करता है | `test_idp_enforces_policy_on_token_exchange` |
| क्लाइंट क्रेडेंशियल हर सेवा की अनुमति की सीमा में रहते हैं | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| दोनों टोकन एंडपॉइंट HTTP 400 के साथ एक से अधिक क्लाइंट प्रमाणीकरण विधियों को अस्वीकार करते हैं `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` और `Mcp-Name` का अनुरोध बॉडी से मेल खाना ज़रूरी है | `test_mcp_request_headers_must_match_body` |
| जारीकर्ता के अनुसार कुंजीबद्ध क्रेडेंशियल | `test_credentials_keyed_by_issuer_after_server_moves` |
| पंजीकरण क्रम, CIMD और DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK प्रोवाइडर फ़िक्स्चर के साथ काम करते हैं | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| ऑडिट दायरा-विस्तार पकड़ता है | `test_audit_detects_each_kind_of_broadening` |
| ट्रांसक्रिप्ट और यह README फ़िक्स्चर से मेल खाते हैं | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

का [TypeScript पोर्ट](solution/typescript/README.md) के साथ परीक्षण चलाता है
वही ऑडिट। यहाँ से `solution/typescript`, चलाएँ `npm ci`, `npm run build`, और
`npm test`। ये तीनों ऑडियंस, गलत ऑडियंस की अस्वीकृति,
फ़ॉलबैक और उसकी साफ़-सुथरी विफलता, RFC 9207 के `iss` बेमेल, अस्वीकृत
रिफ़्रेश टोकन, पाथयुक्त डिस्कवरी, और जारीकर्ता के अनुसार कुंजीबद्ध क्रेडेंशियल को कवर करते हैं।

## इसे किसी वास्तविक टेनेंट के साथ आज़माएँ

किसी वास्तविक पहचान प्रदाता के साथ लैब दोहराने के लिए, पहले उसका प्रकाशित
मेटाडेटा जाँचें। देखें कि `authorization_grant_profiles_supported` MCP पर
प्राधिकरण सर्वर और `identity_chaining_requested_token_types_supported`
IdP पर उपलब्ध है या नहीं। यदि इनमें से कोई भी अनुपस्थित है, तो प्रोवाइडर EMA का समर्थन नहीं करता और आपके
क्लाइंट को ट्रांसक्रिप्ट 04 की तरह फ़ॉलबैक करना चाहिए। फिर डिकोड किए गए टोकनों की तुलना
इस तालिका से करें [लैब का हर टोकन](#every-token-in-the-lab).

> [!NOTE]
> यह लैब Microsoft Entra ID, Okta या किसी अन्य
> होस्टेड IdP के साथ नहीं चलाई गई है। कोई दिया गया प्रोवाइडर ID-JAG जारी करता है या नहीं, और किन क्लेम के साथ, यह
> **असत्यापित** है। [Entra ID पाठ](../mcp-security-entra/README.md)
> वास्तविक टेनेंट के साथ काम करने वाला उपयोगकर्ता प्रतिनिधिमंडल सेटअप दिखाता है।

## यह लैब किन बातों को सत्यापित नहीं करती

ये परीक्षणों के दायरे से बाहर हैं, और हर एक को **असत्यापित**:

- वास्तविक पहचान प्रदाताओं का व्यवहार, जिनमें Microsoft Entra ID और Okta शामिल हैं।
- वास्तविक नेटवर्किंग और TLS। सभी अनुरोध इन-प्रोसेस फ़ंक्शन कॉल हैं।
- Python लैब के वे हिस्से जिन्हें TypeScript पोर्ट दोहराता नहीं है, जैसे
  SDK प्रोवाइडर परीक्षण और CIMD तथा DCR पंजीकरण। README में उनकी सूची है।
- इस README की Markdown लिंटिंग और Mermaid रेंडरिंग।
- पूर्ण MCP सर्वर अनुरूपता। फ़िक्स्चर सर्वर केवल `tools/call` का उत्तर देता है।
  इसकी capabilities ऑब्जेक्ट वही है जो कोई `server/discover` परिणाम ले जाएगा,
  लेकिन यह `server/discover` विधि उपलब्ध नहीं कराता।
- टोकन एक्सचेंज विषय के रूप में SAML अभिकथन या IdP रिफ़्रेश टोकन।
- प्रोडक्शन कुंजी प्रबंधन। फ़िक्स्चर स्टार्टअप पर अस्थायी कुंजियाँ बनाते हैं।

## यह अन्य पाठों से किस तरह संबंधित है

- [MCP सुरक्षा](../../02-Security/README.md) MCP के लिए OAuth का परिचय देता है और इसमें
  TypeScript CIMD तथा DCR नमूना है।
- [Entra ID](../mcp-security-entra/README.md) उपयोगकर्ता प्रतिनिधिमंडल के लिए सामान्य Entra एक्सेस
  टोकन जारी करता है। यह ID-JAG एक्सचेंज नहीं दिखाता।
- [OAuth 2.0 डेमो](../mcp-oauth2-demo/README.md) एक Spring प्राधिकरण
  सर्वर चलाता है, जिसमें `client_credentials`शामिल है। यह क्लाइंट क्रेडेंशियल
  एक्सटेंशन के अनुबंध से पुराना है, जैसे क्लाइंट अभिकथन ऑडियंस।

## स्रोत का उद्गम

2026-12-03 को नीचे दिए गए प्रकाशित पृष्ठों के आधार पर जाँचा गया। दोनों प्राधिकरण
एक्सटेंशन को **स्थिर** के रूप में
[एक्सटेंशन अवलोकन](https://modelcontextprotocol.io/extensions/overview).

### मानक स्रोत

| विषय | स्रोत | स्थिति |
| --- | --- | --- |
| EMA: टोकन एक्सचेंज `audience` और `resource` (अनिवार्य), एक्सेस टोकन ऑडियंस (अनिवार्य), डिस्कवरी इसके माध्यम से `authorization_grant_profiles_supported` | [EMA अवलोकन](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA विनिर्देश 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) अनुभाग 4, 5.1, 6 | SEP-990, स्थिर |
| ID-JAG प्रारूप, `typ` `oauth-id-jag+jwt`, रिफ़्रेश टोकन नहीं (नहीं करना चाहिए), IdP मेटाडेटा | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) अनुभाग 4.4.1, 4.4.3, 7 | IETF इंटरनेट-ड्राफ़्ट |
| क्लाइंट क्रेडेंशियल: अभिकथन `iss`, `sub`, और `aud` (केवल जारीकर्ता), क्लाइंट क्षमता इसमें `_meta`, सर्वर द्वारा वैकल्पिक विज्ञापन | [OAuth क्लाइंट क्रेडेंशियल](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [विनिर्देश 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, स्थिर |
| एक्सटेंशन वैकल्पिक हैं; असमर्थित होने पर फ़ॉलबैक करें या अस्वीकार करें | [एक्सटेंशन अवलोकन](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | वर्तमान |
| पाथयुक्त जारीकर्ता डिस्कवरी क्रम (अनिवार्य), मेटाडेटा जारीकर्ता सटीक होना चाहिए (अनिवार्य) | [प्राधिकरण सर्वर डिस्कवरी](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (हो सकता है), रिफ़्रेश टोकन मानकर नहीं चलना चाहिए (कदापि नहीं करना चाहिए), रिसोर्स मेटाडेटा में नहीं (नहीं करना चाहिए) | [रिफ़्रेश टोकन](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| स्टेप-अप स्कोप का सम्मिलित समूह माँगता है | [स्टेप-अप प्राधिकरण फ़्लो](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| प्राधिकरण प्रतिक्रिया `iss` सत्यापन (अनिवार्य), सामान्यीकरण नहीं (कदापि नहीं करना चाहिए) | [प्राधिकरण प्रतिक्रिया सत्यापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| पंजीकरण क्रम (करना चाहिए), `application_type` (अनिवार्य), जारीकर्ता के अनुसार कुंजीबद्ध क्रेडेंशियल (अनिवार्य) | [क्लाइंट पंजीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR अप्रचलित |
| रिफ़्रेश से स्कोप का विस्तार नहीं हो सकता | [RFC 6749 अनुभाग 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| मेटाडेटा URL और जारीकर्ता का मेल | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) अनुभाग 3.1 और 3.3 | RFC |
| एक्सेस टोकन `typ` `at+jwt` और `iss` और `aud` जाँचें | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) अनुभाग 4 | RFC |
| टोकन एक्सचेंज, JWT बियरर ग्रांट और क्लाइंट अभिकथन, PKCE, रिसोर्स संकेतक, संरक्षित रिसोर्स मेटाडेटा | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### लैब अभ्यास, विनिर्देश नहीं

- यह `user_delegation_required` त्रुटि और यह नियम कि सेवा टोकन उपयोगकर्ता टूल को
  कॉल नहीं कर सकते, इस लैब की सर्वर नीति हैं।
- IdP की समूह नीति, प्रति-सेवा स्कोप अनुमतियाँ, और
  को छोड़ने का प्राधिकरण सर्वर का विकल्प `offline_access` फ़िक्स्चर सेटिंग्स हैं।
- अस्वीकृत रिफ़्रेश टोकन के बाद उन्हीं स्कोप के साथ पुनः प्राधिकरण करना एक सुरक्षित
  अभ्यास है, जो ऊपर दिए गए अनिवार्य निषेध से निकलता है। विनिर्देश यह
  निर्धारित नहीं करता कि क्लाइंट आगे क्या करे।
- ऐसी क्लाइंट ID अस्वीकार करना जो किसी उपयोगकर्ता विषय से मेल खाती हो, दोबारा उपयोग किए गए
  अभिकथनों को अस्वीकार करना, और अभिकथन का जीवनकाल 300 सेकंड तक सीमित रखना सुरक्षा-कठोरता के
  विकल्प हैं।
- `X-Fixture-User` ब्राउज़र सत्र का स्थान लेता है। वास्तविक प्राधिकरण सर्वर
  कुकीज़ और साइन-इन पृष्ठ का उपयोग करते हैं।

वापस जाएँ: [उन्नत विषय](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
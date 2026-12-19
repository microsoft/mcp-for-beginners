# यो टोकन कसले जारी गर्‍यो, र कसका लागि हो?

> यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

हरेक पहुँच टोकनले दुई प्रश्नको जवाफ दिन्छ: यो कसले जारी गर्‍यो, र यो कसका लागि हो।
यस प्रयोगशालामा तपाईँले MCP सर्भरका लागि टोकन प्राप्त गर्ने तीनवटा तरिका सँगसँगै
स्थानीय फिक्स्चरहरूमा प्रयोग गर्नुहुन्छ। त्यसपछि हरेक टोकनको जारीकर्ता (`iss`), विषय
(`sub`), र लक्षित प्राप्तकर्ता (`aud`)हेर्नुहुन्छ, र यीमध्ये कुनै प्रश्नको गलत जवाफ दिने टोकन सर्भरले अस्वीकार गरेको
पनि देख्नुहुन्छ।

कार्यालय भवनको कल्पना गर्नुहोस्। **आगन्तुक परिचयपत्र** प्रयोगकर्ता प्रतिनिधिमण्डल हो: स्वागत कक्षले
एक पाहुनाका लागि, एउटै तलामा जान मिल्ने गरी, पाहुनाले साइन इन गरेपछि छाप्छ। **डेलिभरी
गाडी पास** क्लाइन्ट प्रमाणपत्र हो: यसले गाडीलाई भित्र जान दिन्छ, तर पछाडि कुनै व्यक्ति हुँदैन
त्यसैले यसले कसैको कार्यालय खोल्न सक्दैन। **कर्मचारी परिचयपत्र** मुख्य
कार्यालयले जारी गरेको Enterprise-Managed Authorization (EMA)हो: मुख्य कार्यालयले
कर्मचारीको प्रत्याभूति दिन्छ, र स्थानीय स्वागत कक्षले त्यो पत्रलाई तलाको पाससँग साट्छ। कसैले पनि
ढोका सिधै खोल्न मुख्य कार्यालयको पत्र प्रयोग गर्दैन।

यस प्रयोगशालामा दुईवटा स्थिर प्राधिकरण विस्तार, क्लाइन्टहरूले मेटाडेटा पत्ता लगाउने तरिकामा
एउटा परिवर्तन, र टोकनको दुरुपयोग रोक्ने जाँचहरू समावेश छन्:

- [इन्टरप्राइज-व्यवस्थित प्राधिकरण](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, स्थिर)
- [OAuth क्लाइन्ट प्रमाणपत्र](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, स्थिर)
- [प्राधिकरण सर्भरको खोज](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  पथ भएका जारीकर्ताहरूका लागि (SEP-2351)
- [रिफ्रेस टोकनहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  जुन प्राधिकरण सर्भरले जारी गर्न अस्वीकार गर्न सक्छ (SEP-2207)
- प्राधिकरण जवाफमा जारीकर्ताको जाँच
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), र प्रति जारीकर्ता सुरक्षित राखिने
  क्लाइन्ट प्रमाणपत्रहरू

> [!IMPORTANT]
> यहाँका सबै कुरा सिकाइका लागि बनाइएका फिक्स्चर हुन्। पहिचान प्रदायक, प्राधिकरण
> सर्भरहरू, र MCP सर्भरहरू Python का वस्तुहरू हुन्, जसले अस्थायी
> ES256 कुञ्जी र स्थिर घडी प्रयोग गरी टोकनमा हस्ताक्षर गर्छन्। अनुरोधहरू प्रक्रियाबाहिर जाँदैनन्। फिक्स्चरहरूलाई
> उत्पादन प्रणालीमा नक्कल नगर्नुहोस्। यसको सट्टा आफ्नो पहिचान प्रदायक र MCP SDK प्रयोग गर्नुहोस्।

## सिकाइका उद्देश्यहरू

- तीनवटा प्रवाह चित्रण गर्नुहोस्: प्राधिकरण कोड र PKCE सहितको प्रयोगकर्ता प्रतिनिधिमण्डल,
  मेसिनदेखि मेसिन (M2M) क्लाइन्ट प्रमाणपत्र विस्तारसहितको प्रवाह, र EMA मार्फत
  पहिचान दाबीलाई पहुँच टोकनमा साट्ने प्रक्रिया।
- हरेक प्रवाहका प्रत्येक टोकनको जारीकर्ता, विषय, र लक्षित प्राप्तकर्ता बताउनुहोस्, र
  ID token, ID-JAG, र access token का लक्षित प्राप्तकर्ताहरू
  किन फरक-फरक छन् भनेर व्याख्या गर्नुहोस्।
- सेवा पहिचान र इन्टरप्राइज
  पहिचान प्रदायकमार्फत प्रतिनिधित्व गरिएको प्रयोगकर्ताबीचको भिन्नता बताउनुहोस् (IdP).
- प्राधिकरण सर्भरले कुनै विस्तारको जानकारी नदिएको अवस्था पहिचान गर्नुहोस्, र
  मूल प्रवाहमा फर्कनुहोस् वा व्यवस्थित रूपमा असफल हुनुहोस्।
- MCP ले तोकेको क्रमअनुसार पथ भएको जारीकर्ताका मेटाडेटा URL बनाउनुहोस्।
- रिफ्रेस टोकन जारी गर्न अस्वीकार गर्ने प्राधिकरण सर्भर सम्हाल्नुहोस्,
  थप पहुँच नमागीकन।
- जारीकर्ताका तीन जाँच छुट्याउनुहोस्: मेटाडेटा जारीकर्ता, प्राधिकरण जवाफ
  जारीकर्ता, र पहुँच टोकन जारीकर्ता।
- क्लाइन्ट प्रमाणपत्रहरूलाई प्राधिकरण सर्भरको जारीकर्ताअनुसार राख्नुहोस्, र
  सिफारिस गरिएको क्रममा दर्ता गर्नुहोस्।

## पूर्वापेक्षाहरू

OAuth का खण्डहरू पढ्नुहोस्: [MCP सुरक्षा](../../02-Security/README.md).
[Entra ID पाठ](../mcp-security-entra/README.md) र
[OAuth 2.0 डेमो](../mcp-oauth2-demo/README.md) ले वास्तविक टेनन्ट र Spring
प्राधिकरण सर्भर देखाउँछन्। यस प्रयोगशालालाई यीमध्ये कुनै पनि चाहिँदैन।

| भाषा | रनटाइम | निश्चित SDK | निर्देशनहरू |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | कुनै पनि छैन; TypeScript `6.0.3` निर्माणका लागि | [TypeScript समाधान](solution/typescript/README.md) |
| HTTP | कुनै पनि Markdown दर्शक | कुनै पनि छैन | [ट्रान्सक्रिप्टहरू](#run-the-lab) |

क्लाउड स्रोत, खाता, वा नेटवर्क पहुँच आवश्यक पर्दैन। TypeScript
पोर्टले उही स्थानीय जारीकर्ताहरूसहित मूल सम्झौता चलाउँछ। यसले
Python का सबै परीक्षण दोहोर्‍याउँदैन; यसको README हेर्नुहोस्।

६० देखि ९० मिनेट छुट्याउनुहोस्।

## पक्षहरू चिनौँ

| पक्ष | पहिचानकर्ता | भूमिका |
| --- | --- | --- |
| इन्टरप्राइज IdP | `https://idp.example.com` | प्रयोगकर्तालाई साइन इन गराउँछ र ID token तथा ID-JAG जारी गर्छ |
| MCP प्राधिकरण सर्भर, टेनन्ट १ | `https://auth.example.com/tenant1` | दुवै MCP सर्भरका लागि पहुँच टोकन जारी गर्छ। यसको जारीकर्तामा पथ छ। |
| MCP प्राधिकरण सर्भर, टेनन्ट २ | `https://auth.example.com/tenant2` | नोट्स सर्भर सारिँदा मात्र प्रयोग गरिन्छ |
| MCP सर्भर A | `https://mcp.example.com/notes` | नोट्सका उपकरणहरू: `list_my_notes`, `create_note`, `index_stats` |
| MCP सर्भर B | `https://mcp.example.com/reports` | रिपोर्ट उपकरण: `nightly_summary` |
| प्रयोगकर्ताहरू | `00u-alice` (वित्त), `00u-bob` (बिक्री) | इन्टरप्राइज नीतिले वित्तलाई पढ्ने र लेख्ने, बिक्रीलाई पढ्ने मात्र अधिकार दिन्छ |

क्लाइन्टहरू `notes-desktop` (प्रयोगकर्ताले साइन इन गर्ने डेस्कटप एप),
`notes-agent` (इन्टरप्राइज IdP ले प्रत्याभूति दिएको AI एजेन्ट)र दुईवटा सेवा हुन्
जसमा कुनै प्रयोगकर्ता छैन: `notes-indexer` र `nightly-report-bot`.

## पहुँच टोकन प्राप्त गर्ने तीन तरिका

### प्राधिकरण कोड र PKCE मार्फत प्रयोगकर्ता प्रतिनिधिमण्डल

यो मूल MCP प्रवाह हो। Alice ले डेस्कटप एप प्रयोग गर्छिन्। एपले उनको ब्राउजरलाई
PKCE challenge सहित MCP प्राधिकरण सर्भरमा पठाउँछ
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) र `resource`
प्यारामिटर ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) जसले MCP
सर्भरको नाम दिन्छ। फर्केर आउने पहुँच टोकन Alice का बारेमा र त्यही एउटा सर्भरका लागि हुन्छ।
।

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

जब `create_note` फर्काउँछ `403 insufficient_scope`, एपले
[अतिरिक्त प्रमाणीकरणको प्रवाह](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
चलाउँछ र पहिले मागेका स्कोपहरू तथा चुनौतीले
नाम दिएका स्कोपहरूको संयुक्त सेट माग्छ (SEP-2350). हेर्नुहोस् [ट्रान्सक्रिप्ट 01](transcripts/01-user-delegation.md).

### क्लाइन्ट प्रमाणपत्र विस्तारसहित मेसिनदेखि मेसिन प्रवाह

रातिको काममा कुनै प्रयोगकर्ता हुँदैन। यसले हस्ताक्षर गरिएको क्लाइन्ट
दाबीमार्फत ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) आफ्नो पहिचान प्रमाणित गर्छ र
यो `client_credentials` अनुदान प्रकार प्रयोग गर्छ। ब्राउजर हुँदैन र सहमति स्क्रिन पनि हुँदैन।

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

हेर्नुहोस् [ट्रान्सक्रिप्ट 02](transcripts/02-client-credentials.md). यसले
`notes-indexer`क्लाइन्ट सेक्रेटबाट प्रमाणीकरण गर्ने दोस्रो सेवा पनि देखाउँछ।

### इन्टरप्राइज-व्यवस्थित प्राधिकरण

Alice पहिले नै आफ्नो कम्पनीको IdP मार्फत AI एजेन्टमा साइन इन गरिसकेकी छिन्, त्यसैले एजेन्टसँग
उनको ID token छ। एजेन्टले उक्त ID token लाई
Identity Assertion JWT Authorization Grant (ID-JAG) मा साट्न IdP लाई अनुरोध गर्छ। यो token exchange
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))प्रयोग गरेर गरिन्छ। त्यसपछि एजेन्टले
JWT bearer grant सहित ID-JAG MCP प्राधिकरण सर्भरमा प्रस्तुत गर्छ। Alice लाई
सहमति स्क्रिन देखिँदैन, र एजेन्टले के गर्न पाउँछ भन्ने कुरा IdP को नीतिले तय गर्छ।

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

हेर्नुहोस् [ट्रान्सक्रिप्ट 03](transcripts/03-enterprise-managed-authorization.md). यसको
अन्तिम अनुरोधले ID-JAG सिधै MCP सर्भरमा पठाउँछ, जसले त्यसलाई अस्वीकार गर्छ।

## हरेक टोकनको जारीकर्ता र लक्षित प्राप्तकर्ता पढ्नुहोस्

### ID-JAG साटफेरमा जारीकर्ता र लक्षित प्राप्तकर्ताहरू

तीनवटा टोकन, दुई जारीकर्ता, तीन लक्षित प्राप्तकर्ता। हरेक टोकन अर्को
चरणसम्मका लागि मात्र मान्य हुन्छ। लेबलहरू फिक्स्चरका वास्तविक दाबी मान हुन्, र एउटा परीक्षणले
तिनलाई नेटवर्कमा आदानप्रदान भएका टोकनसँग तुलना गर्छ।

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

- यस **ID token**'को लक्षित प्राप्तकर्ता SSO क्लाइन्ट हो (`notes-agent-sso`). यसले प्रमाणित गर्छ कि
  Alice एजेन्टमा साइन इन गरिन्। यो अरू कतै काम लाग्दैन।
- यस **ID-JAG**'को लक्षित प्राप्तकर्ता MCP प्राधिकरण सर्भरको जारीकर्ता हो। EMA
  विनिर्देशअनुसार token exchange मा `audience` "**अनिवार्य रूपमा** जारीकर्ता
  «स्रोत प्राधिकरण सर्भरको» पहिचानकर्ता हुनुपर्छ, र `resource`यदि सेट गरिएको छ भने,
  "**अनिवार्य रूपमा** «MCP सर्भरको स्रोत पहिचानकर्ता» हुनुपर्छ
  ([EMA खण्ड 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- यस **पहुँच टोकन**'को लक्षित प्राप्तकर्ता MCP सर्भर हो। प्राधिकरण सर्भरले
  "**अनिवार्य रूपमा**" यसलाई «ID-JAG मा रहेको `resource` दाबीले पहिचान गरेको
  MCP सर्भरमा मात्र सीमित गर्नुपर्छ» (EMA खण्ड 5.1).

MCP सर्भरले केवल आफ्नै प्राधिकरण सर्भरबाट आएका `at+jwt` टोकनहरू
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) स्वीकार गर्छ, र त्यसमा आफैँलाई लक्षित प्राप्तकर्ता बनाइएको हुन्छ। त्यसैले Alice दुवैको विषय भए पनि
यसले ID-JAG कहिल्यै स्वीकार गर्दैन।
।

### क्लाइन्ट प्रमाणपत्र सम्झौतामा जारीकर्ता र लक्षित प्राप्तकर्ताहरू

M2M मा क्लाइन्टले आफ्नै दाबी जारी गर्छ, र कतै पनि प्रयोगकर्ता हुँदैन।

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

क्लाइन्ट प्रमाणपत्र विस्तारले दाबीको `iss` र `sub` लाई
क्लाइन्ट ID भन्छ, र यसको `aud` लाई प्राधिकरण सर्भरको जारीकर्ता पहिचानकर्ता «
एकमात्र मानका रूपमा», टोकन एन्डपोइन्ट URL होइन
([OAuth क्लाइन्ट प्रमाणपत्र](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
फिक्स्चरले टोकन एन्डपोइन्टलाई लक्षित गरिएको दाबी अस्वीकार गर्छ, र
पहिले प्रयोग भइसकेको दाबीलाई पनि अस्वीकार गर्छ।

### प्रयोगशालाका प्रत्येक टोकन

| टोकन | जारीकर्ता (`iss`) | विषय (`sub`) | लक्षित प्राप्तकर्ता (`aud`) | कसको तर्फबाट काम गर्छ | कसले जाँच गर्छ |
| --- | --- | --- | --- | --- | --- |
| प्रयोगकर्ता प्रतिनिधिमण्डलको पहुँच टोकन | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, मार्फत `notes-desktop` | MCP सर्भर A |
| क्लाइन्ट दाबी | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | कसैको पनि होइन। यसले क्लाइन्टको पहिचान प्रमाणित गर्छ। | MCP प्राधिकरण सर्भर |
| क्लाइन्ट प्रमाणपत्रको पहुँच टोकन | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | सेवा आफैँ | MCP सर्भर B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, एजेन्टमा साइन इन गर्दै | एजेन्ट |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, मार्फत `notes-agent` | MCP प्राधिकरण सर्भर |
| EMA पहुँच टोकन | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, मार्फत `notes-agent` | MCP सर्भर A |

सर्भर B का लागि बनाइएको टोकन सर्भर A मा अस्वीकार हुन्छ। दुवै
सर्भरलाई लक्षित गर्ने टोकन, टेनन्ट २ बाट आएको टोकन, मूल जारीकर्ताको नाम
`https://auth.example.com`र म्याद सकिएको टोकन पनि अस्वीकार हुन्छन्। प्रत्येक टोकनले
`401 invalid_token`.

## सेवा पहिचान र प्रयोगकर्ता प्रतिनिधिमण्डल

दुवै विस्तारले ब्राउजर छोड्छन्, त्यसैले तिनलाई झुक्किन सजिलो हुन्छ। फरक चाहिँ
टोकन कसका बारेमा हो भन्नेमा छ। यहाँ, `notes-indexer` ले क्लाइन्ट प्रमाणपत्र प्रयोग गर्छ र
`notes-agent` ले उही नोट्स सर्भरमा EMA प्रयोग गर्छ।

| प्रश्न | क्लाइन्ट प्रमाणपत्र (सेवा पहिचान) | इन्टरप्राइज-व्यवस्थित प्राधिकरण (प्रयोगकर्ता प्रतिनिधिमण्डल) |
| --- | --- | --- |
| विस्तार | `io.modelcontextprotocol/oauth-client-credentials` (स्थिर) | `io.modelcontextprotocol/enterprise-managed-authorization` (स्थिर) |
| कसले सुरु गर्छ | निर्धारित काम, कुनै प्रयोगकर्ता उपस्थित हुँदैन | Alice, आफूले साइन इन गरेको AI एजेन्टमार्फत |
| अनुरोधकर्ताको प्रत्याभूति कसले दिन्छ | क्लाइन्ट आफैँले, सेक्रेट वा हस्ताक्षर गरिएको दाबीमार्फत | इन्टरप्राइज IdP ले, Alice का बारेमा रहेको ID-JAG मार्फत |
| MCP प्राधिकरण सर्भरमा अनुदान | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ब्राउजर रिडाइरेक्ट | कुनै पनि होइन | कुनै पनि होइन। एजेन्ट MCP प्राधिकरण सर्भरको प्राधिकरण एन्डपोइन्टमा कहिल्यै जाँदैन। |
| पहुँच टोकन `sub` | `notes-indexer`, क्लाइन्ट | `00u-alice`, प्रयोगकर्ता |
| पहुँच टोकन `client_id` | `notes-indexer` | `notes-agent` |
| पहुँच टोकन `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| स्कोपहरूलाई कसले सीमित गर्छ | त्यो क्लाइन्टका लागि प्राधिकरण सर्भरले दिएको अनुमति (`notes:read`) | पहिले प्रयोगकर्ताको समूहका लागि IdP नीति, त्यसपछि प्राधिकरण सर्भर |
| `list_my_notes` (प्रयोगकर्ताको तर्फबाट काम गर्छ) | 403 `user_delegation_required` | 200, को तर्फबाट काम गर्दै `00u-alice` |
| `index_stats` (सेवा उपकरण) | 200, प्रयोगकर्ता छैन: सेवा आफैँका रूपमा काम गर्छ | 200, का तर्फबाट काम गर्दै `00u-alice` |
| Refresh token | केही पनि होइन। उही प्रमाणपत्रहरू प्रयोग गरेर नयाँ टोकन अनुरोध गर्नुहोस्। | केही पनि होइन। IdP बाट नयाँ ID-JAG प्राप्त गर्नुहोस्। |

क्लाइन्ट प्रमाणपत्र टोकनको `sub` बराबर `client_id`हुन्छ। नोट्स सर्भरले
यसलाई "प्रयोगकर्ता छैन" भनेर लिन्छ र प्रयोगकर्ताका तर्फबाट काम गर्ने उपकरणहरू अस्वीकार गर्छ। यो सर्भरको
यस प्रयोगशालाको नीति हो, एक्सटेन्सनको नियम होइन। तपाईंको सर्भरले आफैँ निर्णय गर्छ कि
सेवाले कुन उपकरणहरू प्रयोग गर्न सक्छ। कुनै प्रयोगकर्ताको subject सँग संयोगवश मेल खाने क्लाइन्ट ID लाई त्यो प्रयोगकर्ता बनेर काम गर्न कहिल्यै नदिनुहोस्; यस प्रयोगशालाको
प्राधिकरण सर्भरले यस्तो क्लाइन्ट दर्ता गर्न अस्वीकार गर्छ।
छ।

EMA मार्फत पनि नीति उस्तै काम गर्छ। Bob बिक्री टोलीमा भएकाले IdP ले उसलाई
`notes:read` मात्र दिन्छ। जब `create_note` का लागि अनुरोध गर्छ `notes:write`एजेन्टले अधिकार बढाउन खोज्छ, तर
IdP ले अझै पनि पढ्ने मात्र अनुमति दिन्छ, र एजेन्टले
`403 insufficient_scope` पुनः प्रयास गर्नुको सट्टा रोकिन्छ।

## एक्सटेन्सनको वार्ता गर्नुहोस्, र उपलब्ध नभएमा वैकल्पिक प्रक्रियामा जानुहोस्

एक्सटेन्सनहरू वैकल्पिक रूपमा प्रयोग गरिन्छन्: "एक्सटेन्सनहरू वैकल्पिक रूपमा प्रयोग गरिन्छन् र पूर्वनिर्धारित रूपमा कहिल्यै सक्रिय हुँदैनन्"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
प्रत्येक पक्षले आफूले समर्थन गर्ने कुरा बताउँछ:

- क्लाइन्टले प्रत्येक अनुरोधको
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`मा एक्सटेन्सन समावेश गर्छ।
  ट्रान्सक्रिप्टहरूमा यो प्रत्येक `tools/call`.
- का लागि देखिन्छ। EMA प्रयोग गर्दा, क्लाइन्टले MCP प्राधिकरण सर्भरको मेटाडेटामा
  `urn:ietf:params:oauth:grant-profile:id-jag` को
  `authorization_grant_profiles_supported` (EMA खण्ड ६)हेर्छ, र IdP को
  मेटाडेटामा `urn:ietf:params:oauth:token-type:id-jag` हेर्छ
  `identity_chaining_requested_token_types_supported`.
- क्लाइन्ट प्रमाणपत्रका लागि, प्राधिकरण सर्भरले `client_credentials`
  लाई `grant_types_supported`मा सूचीबद्ध गर्छ। MCP सर्भरले पनि एक्सटेन्सनलाई
  आफ्नो `server/discover` क्षमताहरूमा विज्ञापन गर्न सक्छ, जसलाई एक्सटेन्सनले वैकल्पिक तर
  सिफारिस गरिएको भन्छ।

जब कुनै एक पक्षले एक्सटेन्सन समर्थन गर्दैन, "समर्थन गर्ने पक्षले
या त मूल प्रोटोकलको व्यवहारमा फर्किनुपर्छ वा एक्सटेन्सन अनिवार्य भएमा
उपयुक्त त्रुटिसहित अनुरोध अस्वीकार गर्नुपर्छ"
([सहज रूपमा सीमित क्षमतामा काम गर्नु](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
प्रयोगशालाले दुवै नतिजा जाँच्छ:

| अवस्था | क्लाइन्टले गर्ने काम | पहुँच प्रदान गरियो |
| --- | --- | --- |
| प्राधिकरण सर्भरले ID-JAG प्रोफाइल विज्ञापन गर्दैन, र एजेन्टसँग वैकल्पिक प्रक्रिया छ | मूल authorization code flow प्रयोग गर्छ। यसले IdP लाई कहिल्यै कल गर्दैन। | त्यही `notes:read` यसले अनुरोध गर्ने थियो |
| त्यही, तर एजेन्टलाई EMA आवश्यक छ | उत्पन्न गर्छ `ExtensionUnavailable` कुनै टोकन अनुरोध पठाउनुअघि | केही हुँदैन |
| प्राधिकरण सर्भरले समर्थन गर्दैन `client_credentials` | उत्पन्न गर्छ `ExtensionUnavailable`। कुनै प्रमाणपत्र पठाइँदैन। | केही हुँदैन |
| MCP सर्भरले क्लाइन्ट प्रमाणपत्र एक्सटेन्सन विज्ञापन गर्दैन | तैपनि काम गर्छ: प्राधिकरण सर्भरको मेटाडेटाले निर्णय गर्छ | `reports:read` मात्र |

वैकल्पिक प्रक्रियामा फर्कनु भनेको बढी अनुमति माग्नु होइन। वैकल्पिक प्रक्रिया अपनाउने क्लाइन्टले
MCP सर्भरले नाम दिएका स्कोपहरू मात्र अनुरोध गर्छ, एक्सटेन्सनले अनुमति दिन सक्ने अन्य कुनै कुरा होइन। हेर्नुहोस्
[ट्रान्सक्रिप्ट 04](transcripts/04-extension-not-advertised.md).

## पथ भएको issuer को मेटाडेटा पत्ता लगाउनुहोस्

Tenant 1 को issuer मा पथ छ: `https://auth.example.com/tenant1`। URL मा
नाम राख्ने दुई `/.well-known/` तरिका छन्:

- **पथभित्र राख्ने** विधिले होस्ट र पथको बीचमा well-known नाम राख्छ।
- **पथको पछाडि जोड्ने** विधिले पथपछि well-known नाम थप्छ।

पथका भाग भएका issuer URL का लागि, "क्लाइन्टहरूले **अनिवार्य रूपमा** तलको प्राथमिकता क्रमअनुसार endpoint हरू
प्रयास गर्नुपर्छ"
([प्राधिकरण सर्भर पत्ता लगाउने प्रक्रिया](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. पथभित्र राखिएको OAuth 2.0 प्राधिकरण सर्भर मेटाडेटा:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. पथभित्र राखिएको OpenID Connect पत्ता लगाउने प्रक्रिया:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. पथको पछाडि जोडिएको OpenID Connect पत्ता लगाउने प्रक्रिया:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP जस्तो पथ नभएको issuer का लागि, क्लाइन्टले पहिले
`/.well-known/oauth-authorization-server` र त्यसपछि
`/.well-known/openid-configuration` मूल पथमा प्रयास गर्छ।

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

फिक्स्चरले Tenant 1 को मेटाडेटा यी तीनमध्ये जुनसुकै URL मा उपलब्ध गराउन सक्छ। यसले
होस्टको मूल पथमा issuer को नाम दिने भ्रामक मेटाडेटा पनि `https://auth.example.com`
र एउटा `notes:admin` स्कोप प्रस्ताव गर्छ। क्लाइन्ट पहिलो `200`मै रोकिन्छ, कहिल्यै
मूल URL अनुरोध गर्दैन, र `issuer` खोजिएको issuer सँग ठ्याक्कै मेल नखाने
कुनै पनि कागजात अस्वीकार गर्छ। विनिर्देशअनुसार, यदि issuer हरू फरक छन् भने,
"क्लाइन्टले **कदापि हुँदैन** मेटाडेटा प्रयोग गर्न"। MCP Python SDK ले पनि उही
सूची बनाउँछ, र एउटा परीक्षणले दुवैको तुलना गर्छ। हेर्नुहोस्
[ट्रान्सक्रिप्ट 05](transcripts/05-pathful-issuer-discovery.md)जहाँ पहिलो दुई
URL ले जवाफ दिन्छन् `404`.

## refresh token मा भर नपर्नुहोस्

यो [refresh token सम्बन्धी नियमहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) ले क्लाइन्टलाई अनुमति दिन्छ, प्रतिज्ञा गर्दैन। क्लाइन्टले "**सक्छ** थप्न
`offline_access` प्यारामिटरमा" `scope` जब प्राधिकरण सर्भरले
मा `scopes_supported`यसलाई सूचीबद्ध गरेको हुन्छ, र यसले "**हुँदैन** refresh token
जारी हुन्छन् भनेर मान्न; AS सँग निर्णय गर्ने अधिकार रहन्छ"। MCP सर्भरहरूले "**हुँदैन**" सूचीबद्ध
`offline_access` आफ्नो संरक्षित स्रोत मेटाडेटामा।

Tenant 1 ले `offline_access` र `refresh_token` grant सूचीबद्ध गर्छ, तर यस
परिदृश्यमा यसले एउटा जारी नगर्ने निर्णय गर्छ। यसले `notes:read` दिन्छ र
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

क्लाइन्टले थप स्कोपसहित पुनः प्रयास गर्दैन, र आफूसँग नभएको refresh token प्रयोग गरेर refresh
अनुरोध पनि पठाउँदैन। पहुँच टोकनको म्याद सकिएपछि, यसले पहिलो पटक मागेकै स्कोपहरूसहित पुनः प्राधिकरण गर्छ। हेर्नुहोस्
ट्रान्सक्रिप्ट 06
[ट्रान्सक्रिप्ट 06](transcripts/06-refresh-token-declined.md).

प्रयोगशालाभरि दुई सम्बन्धित नियम लागू हुन्छन्:

- refresh गर्दा स्कोप कहिल्यै बढ्दैन। मूल grant भन्दा बढी माग्ने refresh अनुरोधले
  त्रुटि पाउँछ `invalid_scope`
  ([RFC 6749 खण्ड 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  refresh token अर्को स्रोतमा सार्न सकिँदैन, र घुमाइएको प्रत्येक refresh token एकपटक मात्र काम गर्छ। थप स्कोपका लागि सधैँ प्रयोगकर्तासँग फेरि अनुमति माग्नुपर्छ।
  थप स्कोपका लागि सधैँ प्रयोगकर्तासँग फेरि अनुमति माग्नुपर्छ।
- EMA पहुँच टोकनसँग refresh token हुँदैन। प्राधिकरण सर्भरले
  ID-JAG का लागि "Refresh Token फिर्ता गर्नु हुँदैन", र पहुँच टोकनको म्याद सकिएपछि क्लाइन्टले नयाँ
  ID-JAG प्राप्त गर्छ
  ([ID-JAG खण्ड 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## तीन फरक issuer जाँच्नुहोस्

"Issuer" तीनवटा अलग-अलग जाँचमा आउँछ, र प्रत्येकले फरक
आक्रमण रोक्छ:

| जाँच | तुलना गरिने कुरा | सँग | नियम | मेल नभएमा |
| --- | --- | --- | --- | --- |
| मेटाडेटा issuer | `issuer` मेटाडेटा कागजातमा रहेको | तपाईंले URL बनाएको issuer | [RFC 8414 खण्ड 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | मेटाडेटा प्रयोग नगर्नुहोस् |
| प्राधिकरण प्रतिक्रियाको issuer | `iss` तपाईंको एपमा फर्कने redirect मा रहेको | तपाईंले प्रयोगकर्तालाई पठाएको issuer | [RFC 9207 खण्ड 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | कोड साट्न नदिनुहोस्, र त्रुटि नदेखाउनुहोस् |
| पहुँच टोकनको issuer | `iss` टोकनमा रहेको claim | MCP सर्भरको आफ्नै प्राधिकरण सर्भर | [RFC 9068 खण्ड 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

दोस्रो जाँचले भ्रममा पार्ने आक्रमण रोक्छ, जहाँ एउटा दुर्भावनापूर्ण प्राधिकरण सर्भरले
तपाईंको एपलाई अर्को सर्भरको कोड आफूलाई पठाउन झुक्याउँछ। MCP क्लाइन्टहरूले "**अनिवार्य रूपमा**
प्रसारण गर्नुअघि RFC9207 खण्ड 2.4 को प्रमाणीकरण
कुनै पनि टोकन endpoint मा authorization code पठाउनुअघि लागू गर्नुपर्छ", र तिनीहरूले साधारण string
तुलना गर्छन्; अक्षरको ठूलो-सानो भेद मिलाउने वा अन्तिम slash सामान्यीकरण गर्ने काम गर्दैनन्
([प्राधिकरण प्रतिक्रिया प्रमाणीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` प्रतिक्रियामा | क्लाइन्टको कार्य |
| --- | --- | --- |
| `true` | उपस्थित | रेकर्ड गरिएको issuer सँग तुलना गर्नुहोस् |
| `true` | अनुपस्थित | प्रतिक्रिया अस्वीकार गर्नुहोस् |
| `false` वा अनुपस्थित | उपस्थित | रेकर्ड गरिएको issuer सँग तुलना गर्नुहोस् |
| `false` वा अनुपस्थित | अनुपस्थित | अगाडि बढ्नुहोस् |

प्रयोगशालाका परीक्षणहरूले तालिकाका प्रत्येक पङ्क्तिलाई MCP Python SDK को
`validate_authorization_response_iss`विरुद्ध चलाउँछन्, र mismatch भएमा
टोकन अनुरोध गर्नुअघि क्लाइन्ट रोकिन्छ भन्ने जाँच्छन्।
[MCP सुरक्षा](../../02-Security/samples/cimd-dcr-auth/README.md) मा पनि उही
जाँचहरू
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"issuer नमिलेमा token exchange अघि नै रोक्नुपर्छ"।

> [!WARNING]
> टोकनको subject ले कसले जारी गर्‍यो भन्ने बताउँदैन। ID-JAG र पहुँच टोकन दुवै
> सम्बन्धित छन् `00u-alice`सँग। सधैँ जाँच गर्नुहोस् `iss`, `aud`र `typ`
> दुवै, र आफूले कन्फिगर गरेका issuer हरूलाई मात्र विश्वास गर्नुहोस्।

## प्रत्येक प्राधिकरण सर्भरका लागि एकपटक दर्ता गर्नुहोस्

हरेक विकल्प समर्थन गर्ने क्लाइन्टहरूले "**गर्नुपर्छ**" यस क्रममा दर्ता:
([क्लाइन्ट दर्ता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. त्यो प्राधिकरण सर्भरका लागि पूर्वदर्ता गरिएको क्लाइन्ट जानकारी।
2. Client ID Metadata Document (CIMD), जब प्राधिकरण सर्भरले
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR)सक्षम गरेको हुन्छ; यो पुरानो भइसकेको छ र
   पछाडिसँग मिल्दोजुल्दोपनका लागि राखिएको हो।
4. प्रयोगकर्तालाई सोध्नुहोस्।

प्रमाणपत्रहरू जारी गर्ने प्राधिकरण सर्भरकै हुन्छन्। क्लाइन्टहरूले
"**अनिवार्य रूपमा** ती प्रमाणपत्रहरू जारी गर्ने विशिष्ट प्राधिकरण सर्भरसँग सम्बन्धित गर्नुपर्छ,
प्राधिकरण सर्भरको `issuer` पहिचानकर्ताका आधारमा", र
"**हुँदैन** अर्को प्राधिकरण सर्भरका क्लाइन्ट प्रमाणपत्र पुनः प्रयोग गर्न"
(उही पृष्ठमा, Authorization Server Binding).

मा [ट्रान्सक्रिप्ट 07](transcripts/07-client-registration.md)नोट्स सर्भर
Tenant 1 बाट Tenant 2 मा सर्छ। तीन डेसктप क्लाइन्टसँग Tenant 1 ले जारी गरेका `notes-desktop`,
प्रमाणपत्रहरू छन्, त्यसैले कुनैले पनि ती Tenant 2 मा पठाउँदैन:

- CIMD क्लाइन्टले HTTPS क्लाइन्ट ID प्रयोग गर्छ, जुन CIMD समर्थन गर्ने जुनसुकै प्राधिकरण
  सर्भरमा काम गर्छ। यसले दर्ता endpoint लाई कहिल्यै कल गर्दैन।
- DCR क्लाइन्टले `application_type` नदिँदा अस्वीकार हुन्छ, किनकि OIDC
  यसलाई `web` मान्छ, र `web` एपले loopback redirect URI प्रयोग गर्न सक्दैन। DCR
  क्लाइन्टहरूले "**अनिवार्य रूपमा** उपयुक्त `application_type`".
- निर्दिष्ट गर्नुपर्छ। DCR क्लाइन्टले `application_type: "native"` पठाउँदा सफल हुन्छ, र
  नयाँ क्लाइन्ट ID Tenant 2 को issuer अन्तर्गत भण्डारण गर्छ।

DCR ले सेवा पहिचान पनि सिर्जना गर्न सक्दैन। यस
प्रयोगशालाको प्राधिकरण सर्भरले केवल सार्वजनिक क्लाइन्टहरूलाई `authorization_code` र
`refresh_token` grant का साथ दर्ता गर्छ, र CIMD कागजातले आफैँलाई
`client_credentials`.

## सर्भरले जाँच्न सक्ने अनुरोध मेटाडेटा पठाउनुहोस्

ट्रान्सक्रिप्टहरूमा रहेका प्रत्येक MCP अनुरोधसँग `Mcp-Method` र `Mcp-Name`
JSON-RPC मुख्य भागसँगै हेडरहरू байна
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
फिक्स्चर MCP सर्भरले टोकन जाँच्छ, त्यसपछि हेडरहरू
मुख्य भागसँग नमिलेको अनुरोधलाई HTTP `400` र JSON-RPC त्रुटिसहित अस्वीकार गर्छ, `-32020`त्यसअघि
कुनै उपकरण चलाउँदैन।
क्लाइन्टले आफ्नो प्रोटोकल संस्करण र क्लाइन्ट जानकारी पनि `_meta` प्रत्येक
अनुरोधमा पठाउँछ, किनकि कुनै सेसनले ती सम्झेर राख्दैन।

## प्रयोगशाला चलाउनुहोस्

अनुसरण गर्नुहोस् [Python समाधान](solution/python/README.md) सेटअप गर्न, त्यसपछि
बाट डेमो चलाउनुहोस् `solution/python`:

```powershell
python -W error demo.py
```

डेमोले आठवटा परिदृश्य चलाएर एउटा JSON रिपोर्ट छाप्छ। कमिट गरिएका HTTP
ट्रान्सक्रिप्टहरूले तारमा भएका उही अनुरोधहरू देखाउँछन्:

| ट्रान्सक्रिप्ट | के हेर्ने |
| --- | --- |
| [01 प्रयोगकर्ता तर्फबाट अनुमति](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` redirect मा, अधिकार बढाएर `notes:read notes:write` |
| [02 क्लाइन्ट प्रमाणपत्र](transcripts/02-client-credentials.md) | क्लाइन्ट assertion, `sub` बराबर हुन्छ `client_id`, `403 user_delegation_required` |
| [03 उद्यमद्वारा व्यवस्थित प्राधिकरण](transcripts/03-enterprise-managed-authorization.md) | टोकन आदानप्रदान `audience`, JWT bearer grant, MCP सर्भरद्वारा ID-JAG अस्वीकृत |
| [04 एक्सटेन्सन विज्ञापन गरिएको छैन](transcripts/04-extension-not-advertised.md) | IdP अनुरोध हुँदैन, authorization code flow मा फर्किन्छ |
| [05 पथ भएको issuer पत्ता लगाउने प्रक्रिया](transcripts/05-pathful-issuer-discovery.md) | दुईवटा `404` जवाफ, त्यसपछि तेस्रो URL मा मेटाडेटा |
| [06 रिफ्रेस टोकन अस्वीकार गरियो](transcripts/06-refresh-token-declined.md) | `offline_access` अनुरोध गरिएको, `notes:read` प्रदान गरिएको, पुनःप्राधिकरण |
| [07 क्लाइन्ट दर्ता](transcripts/07-client-registration.md) | CIMD, अस्वीकृत DCR अनुरोध, त्यसपछि `application_type` `native` |

### अपेक्षित नतिजा

यहाँ प्रतिवेदन संक्षिप्त गरिएको छ: केही कुञ्जीहरू हटाइएका छन्, र देखाइएको प्रत्येक मान
डेमोसँग ठ्याक्कै मेल खान्छ। एउटा परीक्षणले यो ब्लकलाई `demo.py`.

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

## व्यवहार प्रमाणित गर्नुहोस्

बाट `solution/python`, चलाउनुहोस्:

```powershell
python -W error -m pytest -q
```

३३ वटा परीक्षण सफल हुने अपेक्षा गर्नुहोस्। प्रत्येक परीक्षणको अन्त्यमा एउटा अडिट हुन्छ, जसले अनुरोध
लग पढ्छ, जारी गरिएका वा स्वीकार गरिएका प्रत्येक टोकन जाँच्छ, र त्यसलाई
कन्फिगरेसनबाट लिइएका सीमाहरूसँग तुलना गर्छ: प्रत्येक MCP सर्भरले परिभाषित गरेका स्कोपहरू, प्रत्येक
सेवाको अनुमति, र प्रत्येक समूहको IdP नीति। रिफ्रेसलाई पनि
त्यो आएको ग्रान्टसँग तुलना गरिन्छ। त्यसैले कुनै पनि फ्लोले चुपचाप पहुँच
बढाउँदा परीक्षण सफल हुँदैन, र मेटा-परीक्षणले अडिटले प्रत्येक प्रकारको पहुँच-विस्तार समात्छ भन्ने प्रमाणित गर्छ।

| मापदण्ड | परीक्षण |
| --- | --- |
| ID-JAG विनिमय रेखाचित्रका जारीकर्ता र लक्षित दर्शक वास्तविक टोकनहरूसँग मेल खान्छन् | `test_c1_id_jag_exchange_issuers_and_audiences` |
| क्लाइन्ट क्रेडेन्सियल्स कन्ट्र्याक्ट रेखाचित्रका जारीकर्ता र लक्षित दर्शक वास्तविक टोकनहरूसँग मेल खान्छन् | `test_c1_client_credentials_contract_issuers_and_audiences` |
| सेवा पहिचान र प्रयोगकर्ता प्रतिनिधित्व तालिका फिक्स्चरहरूसँग मेल खान्छ | `test_c2_service_identity_versus_user_delegation_table` |
| स्थानीय मेटाडेटा मात्र, सकेटहरू बन्द गरिएको | `test_c3_all_metadata_comes_from_local_fixtures` |
| पथयुक्त जारीकर्ता: SEP-2351 को क्रमअनुसार पहिले थप्ने, त्यसपछि जोड्ने | `test_c4_pathful_issuer_insertion_then_appending_order` |
| प्राधिकरण सर्भरले रिफ्रेस टोकन अस्वीकार गर्छ, र क्लाइन्टले उही स्कोपहरू लिएर पुनःप्राधिकरण गर्छ | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE सहितको प्रयोगकर्ता प्रतिनिधित्व र `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| तीनवटा छुट्टाछुट्टै लक्षित दर्शक, र MCP सर्भरले ID-JAG कहिल्यै स्वीकार गर्दैन | `test_c1_id_jag_exchange_issuers_and_audiences` |
| गलत लक्षित दर्शक भएको टोकन अस्वीकार गरिन्छ | `test_wrong_audience_token_rejected` |
| EMA घोषणा नगरिएको अवस्थामा वैकल्पिक उपाय | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| क्लाइन्ट क्रेडेन्सियल्स समर्थित छैन | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` बेमेल टोकन अनुरोध गर्नुअघि नै अस्वीकार गरिन्छ | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| तीनवटा जारीकर्ता जाँच छुट्टाछुट्टै छन् | `test_three_issuer_checks_are_distinct` |
| रिफ्रेसले स्कोप कहिल्यै फराकिलो बनाउँदैन | `test_refresh_never_broadens_scope` |
| EMA ले रिफ्रेस टोकन होइन, नयाँ ID-JAG लिएर नवीकरण गर्छ | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| प्राधिकरण सर्भरले खराब ID-JAG हरू अस्वीकार गर्छ: गलत `aud`, `resource`, `client_id`, `typ`, वा हस्ताक्षर कुञ्जी, म्याद सकिएको, विषय नभएको, वा ID-JAG को सीमाभन्दा बाहिरको स्कोप | `test_as_rejects_id_jag_claim_violations` |
| टोकन विनिमयका बेला IdP ले समूह नीति र लक्षित दर्शकका नियम लागू गर्छ | `test_idp_enforces_policy_on_token_exchange` |
| क्लाइन्ट क्रेडेन्सियल्स प्रत्येक सेवाको अनुमति-सीमाभित्रै रहन्छन् | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| दुवै टोकन एन्डपोइन्टले क्लाइन्ट प्रमाणीकरणका धेरै विधि भएमा HTTP 400 फर्काउँछन् `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` र `Mcp-Name` बडीसँग मेल खानुपर्छ | `test_mcp_request_headers_must_match_body` |
| जारीकर्ताका आधारमा कुञ्जीबद्ध गरिएका क्रेडेन्सियल्स | `test_credentials_keyed_by_issuer_after_server_moves` |
| दर्ता क्रम, CIMD, र DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK प्रदायकहरू फिक्स्चरहरूमा काम गर्छन् | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| अडिटले पहुँच-विस्तार समात्छ | `test_audit_detects_each_kind_of_broadening` |
| ट्रान्सक्रिप्टहरू र यो README फिक्स्चरहरूसँग मेल खान्छन् | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

यो [TypeScript पोर्टले](solution/typescript/README.md) सँगै परीक्षणहरू चलाउँछ
उही अडिट। `solution/typescript`बाट, चलाउनुहोस् `npm ci`, `npm run build`, र
`npm test`। तिनले तीनवटा लक्षित दर्शक, गलत लक्षित दर्शकको अस्वीकृति,
वैकल्पिक उपाय र त्यसको स्पष्ट विफलता, RFC 9207 `iss` बेमेल, अस्वीकृत
रिफ्रेस टोकन, पथयुक्त खोज, र जारीकर्ताका आधारमा कुञ्जीबद्ध गरिएका क्रेडेन्सियल्स समेट्छन्।

## वास्तविक टेनन्टमा प्रयोग गरेर हेर्नुहोस्

वास्तविक पहिचान प्रदायकमा यो प्रयोगशाला दोहोर्‍याउन, पहिले त्यसले प्रकाशित गरेको
मेटाडेटा जाँच्नुहोस्। `authorization_grant_profiles_supported` MCP को
प्राधिकरण सर्भरमा र `identity_chaining_requested_token_types_supported`
IdP मा खोज्नुहोस्। यदि यीमध्ये कुनै छैन भने, प्रदायकले EMA समर्थन गर्दैन र तपाईंको
क्लाइन्टले ट्रान्सक्रिप्ट 04 मा जस्तै वैकल्पिक उपाय अपनाउनुपर्छ। त्यसपछि डिकोड गरिएका टोकनहरू
को तालिकासँग तुलना गर्नुहोस् [प्रयोगशालाका प्रत्येक टोकन](#every-token-in-the-lab).

> [!NOTE]
> यो प्रयोगशाला Microsoft Entra ID, Okta वा अन्य कुनै
> होस्ट गरिएको IdP मा चलाइएको छैन। कुनै प्रदायकले ID-JAG जारी गर्छ कि गर्दैन, र कुन-कुन क्लेमसहित गर्छ भन्ने कुरा
> **अपुष्ट** छ। [Entra ID पाठले](../mcp-security-entra/README.md)
> वास्तविक टेनन्टमा प्रयोगकर्ताको प्रतिनिधित्व सेटअप काम गरेको देखाउँछ।

## यो प्रयोगशालाले के प्रमाणित गर्दैन

यी कुरा परीक्षणमा चलाइएका थिएनन्, र प्रत्येकलाई **अपुष्ट**:

- Microsoft Entra ID र Okta लगायत वास्तविक पहिचान प्रदायकहरूको व्यवहार।
- वास्तविक नेटवर्किङ र TLS। सबै अनुरोधहरू प्रक्रियाभित्रका फङ्सन कल हुन्।
- TypeScript पोर्टमा नदोहोर्‍याइएका Python प्रयोगशालाका केही भागहरू, जस्तै
  SDK प्रदायक परीक्षणहरू र CIMD तथा DCR दर्ता। तिनको सूची README मा छ।
- यो README को Markdown linting र Mermaid रेन्डरिङ।
- पूर्ण MCP सर्भर अनुरूपता। फिक्स्चर सर्भरले `tools/call` मात्र जवाफ दिन्छ।
  यसको capabilities वस्तु त्यही हो जुन `server/discover` नतिजामा रहने थियो,
  तर यसले `server/discover` विधि उपलब्ध गराउँदैन।
- टोकन विनिमयको विषयका रूपमा SAML assertion वा IdP रिफ्रेस टोकनहरू।
- उत्पादनका लागि कुञ्जी व्यवस्थापन। फिक्स्चरहरूले सुरु हुँदा अस्थायी कुञ्जीहरू बनाउँछन्।

## यो अन्य पाठहरूसँग कसरी सम्बन्धित छ

- [MCP सुरक्षा](../../02-Security/README.md) ले MCP का लागि OAuth परिचय गराउँछ र यसमा
  TypeScript CIMD र DCR नमुना छ।
- [Entra ID](../mcp-security-entra/README.md) ले प्रयोगकर्ता प्रतिनिधित्वका लागि सामान्य Entra पहुँच
  टोकनहरू जारी गर्छ। यसले ID-JAG विनिमय देखाउँदैन।
- [OAuth 2.0 डेमो](../mcp-oauth2-demo/README.md) ले Spring प्राधिकरण
  सर्भर चलाउँछ, जसमा `client_credentials`छ। यो क्लाइन्ट क्रेडेन्सियल्स
  एक्सटेन्सनको कन्ट्र्याक्ट, जस्तै क्लाइन्ट assertion को लक्षित दर्शक, आउनुभन्दा अघिको हो।

## स्रोतको उत्पत्ति

तलका प्रकाशित पृष्ठहरूसँग 2026-12-03 मा जाँच गरिएको। दुवै प्राधिकरण
एक्सटेन्सनलाई **स्थिर** भनी
[एक्सटेन्सनहरूको सिंहावलोकनमा](https://modelcontextprotocol.io/extensions/overview).

### मानक स्रोतहरू

| विषय | स्रोत | स्थिति |
| --- | --- | --- |
| EMA: टोकन विनिमय `audience` र `resource` (अनिवार्य), पहुँच टोकनको लक्षित दर्शक (अनिवार्य), यसमार्फत खोज `authorization_grant_profiles_supported` | [EMA सिंहावलोकन](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA विनिर्देश 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) खण्ड 4, 5.1, 6 | SEP-990, स्थिर |
| ID-JAG ढाँचा, `typ` `oauth-id-jag+jwt`, रिफ्रेस टोकन छैन (गर्नु हुँदैन), IdP मेटाडेटा | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) खण्ड 4.4.1, 4.4.3, 7 | IETF इन्टरनेट-मस्यौदा |
| क्लाइन्ट क्रेडेन्सियल्स: assertion `iss`, `sub`, र `aud` (जारीकर्ता मात्र), क्लाइन्ट क्षमता `_meta`मा, सर्भरको वैकल्पिक घोषणा | [OAuth क्लाइन्ट क्रेडेन्सियल्स](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [विनिर्देश 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, स्थिर |
| एक्सटेन्सनहरू वैकल्पिक रूपमा सक्षम गरिन्छन्; समर्थन नभए वैकल्पिक उपाय अपनाउनुहोस् वा अस्वीकार गर्नुहोस् | [एक्सटेन्सनहरूको सिंहावलोकन](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | हालको |
| पथयुक्त जारीकर्ता खोज्ने क्रम (अनिवार्य), मेटाडेटाको जारीकर्ता ठ्याक्कै मिल्नुपर्ने (अनिवार्य) | [प्राधिकरण सर्भर खोज](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (हुन सक्छ), रिफ्रेस टोकन छ भनी नमान्ने (गर्नु हुँदैन), स्रोत मेटाडेटामा नहुने (गर्नु हुँदैन) | [रिफ्रेस टोकनहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| स्टेप-अपले स्कोपहरूको एकीकृत सेट अनुरोध गर्छ | [स्टेप-अप प्राधिकरण फ्लो](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| प्राधिकरण प्रतिक्रियाको `iss` प्रमाणीकरण (अनिवार्य), सामान्यीकरण नगर्ने (गर्नु हुँदैन) | [प्राधिकरण प्रतिक्रिया प्रमाणीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| दर्ता क्रम (गर्नुपर्छ), `application_type` (अनिवार्य), जारीकर्ताका आधारमा कुञ्जीबद्ध गरिएका क्रेडेन्सियल्स (अनिवार्य) | [क्लाइन्ट दर्ता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR बहिष्कृत |
| रिफ्रेसले स्कोप फराकिलो बनाउन सक्दैन | [RFC 6749 खण्ड 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| मेटाडेटा URL र जारीकर्ता मेल खान्छन् | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) खण्ड 3.1 र 3.3 | RFC |
| पहुँच टोकन `typ` `at+jwt` र `iss` र `aud` जाँचहरू | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) खण्ड 4 | RFC |
| टोकन विनिमय, JWT bearer grant र क्लाइन्ट assertion, PKCE, स्रोत सूचकहरू, सुरक्षित स्रोत मेटाडेटा | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### प्रयोगशालाको अभ्यास, विनिर्देश होइन

- यो `user_delegation_required` त्रुटि र सेवा टोकनहरूले प्रयोगकर्ता उपकरणहरू कल गर्न नपाउने नियम
  यस प्रयोगशालाको सर्भर नीति हो।
- IdP को समूह नीति, प्रत्येक सेवाका स्कोप अनुमति, र
  प्राधिकरण सर्भरले छोड्ने `offline_access` सेटिङहरू फिक्स्चरका हुन्।
- रिफ्रेस टोकन अस्वीकार भएपछि उही स्कोपहरू लिएर पुनःप्राधिकरण गर्नु सुरक्षित
  अभ्यास हो, जुन माथिको MUST NOT बाट निष्कर्ष निकालिन्छ। विनिर्देशले
  क्लाइन्टले त्यसपछि के गर्छ भनेर तोकेको छैन।
- प्रयोगकर्ता विषयसँग मेल खाने क्लाइन्ट ID अस्वीकार गर्नु, पुनःप्रयोग गरिएका
  assertion अस्वीकार गर्नु, र assertion को अवधि 300 सेकेन्डमा सीमित गर्नु सुरक्षा सुदृढीकरणका
  विकल्पहरू हुन्।
- `X-Fixture-User` ब्राउजर सत्रको सट्टा प्रयोग गरिएको हो। वास्तविक प्राधिकरण सर्भरहरूले
  कुकीहरू र साइन-इन पृष्ठ प्रयोग गर्छन्।

फर्कनुहोस् [उन्नत विषयहरू](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
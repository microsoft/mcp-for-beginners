# ఈ టోకెన్‌ను ఎవరు జారీ చేశారు, అది ఎవరి కోసం?

> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ప్రతి యాక్సెస్ టోకెన్ రెండు ప్రశ్నలకు సమాధానమిస్తుంది: దాన్ని ఎవరు జారీ చేశారు, అది ఎవరి కోసం. ఈ ప్రయోగశాలలో
ఒక MCP సర్వర్ కోసం టోకెన్ పొందే మూడు మార్గాలను పక్కపక్కనే, స్థానిక పరీక్షా డేటాతో
మీరు ప్రయత్నిస్తారు. ఆ తర్వాత ప్రతి టోకెన్ యొక్క జారీదారు (`iss`), విషయం
(`sub`), మరియు ఆడియన్స్ (`aud`)చదివి, ఈ ప్రశ్నల్లో దేనికైనా తప్పు సమాధానం ఇచ్చే టోకెన్లను సర్వర్లు తిరస్కరించడాన్ని
చూస్తారు.

ఒక కార్యాలయ భవనాన్ని ఊహించుకోండి. ఒక **సందర్శకుడి బ్యాడ్జ్** అనేది వినియోగదారు తరఫున అనుమతి: రిసెప్షన్
ఒక అతిథి సైన్ ఇన్ అయిన తర్వాత, అతని కోసం ఒక అంతస్తుకు దాన్ని ముద్రిస్తుంది. ఒక **డెలివరీ
వ్యాన్ పాస్** అనేది క్లయింట్ క్రెడెన్షియల్స్: అది వాహనాన్ని లోపలికి అనుమతిస్తుంది, కానీ దాని వెనుక ఎవరూ లేరు
కాబట్టి అది ఎవరి కార్యాలయాన్నీ తెరవలేదు. ఒక **ఉద్యోగి బ్యాడ్జ్** ప్రధాన కార్యాలయం జారీ చేసినది
అనేది ఎంటర్‌ప్రైజ్-మేనేజ్డ్ ఆథరైజేషన్ (EMA): ప్రధాన కార్యాలయం ఆ
ఉద్యోగికి హామీ ఇస్తుంది, స్థానిక రిసెప్షన్ ఆ లేఖను అంతస్తు బ్యాడ్జ్‌గా మారుస్తుంది. ఎవరూ
తలుపు తెరవడానికి ప్రధాన కార్యాలయపు లేఖను నేరుగా ఉపయోగించరు.

ఈ ప్రయోగశాలలో రెండు Stable ఆథరైజేషన్ ఎక్స్‌టెన్షన్‌లు, క్లయింట్లు మెటాడేటాను కనుగొనే విధానంలో ఒక మార్పు,
మరియు టోకెన్ల దుర్వినియోగాన్ని నిరోధించే తనిఖీలు ఉన్నాయి:

- [ఎంటర్‌ప్రైజ్-మేనేజ్డ్ ఆథరైజేషన్](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth క్లయింట్ క్రెడెన్షియల్స్](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [ఆథరైజేషన్ సర్వర్ డిస్కవరీ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  పాత్ ఉన్న జారీదారుల కోసం (SEP-2351)
- [రిఫ్రెష్ టోకెన్లు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  వాటిని జారీ చేయడానికి ఆథరైజేషన్ సర్వర్ నిరాకరించవచ్చు (SEP-2207)
- ఆథరైజేషన్ ప్రతిస్పందన జారీదారు తనిఖీలు
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), మరియు క్లయింట్
  క్రెడెన్షియల్స్ జారీదారు ఆధారంగా నిల్వ చేయడం

> [!IMPORTANT]
> ఇక్కడ ఉన్నవన్నీ బోధనా ప్రయోగాల కోసం రూపొందించిన నమూనాలు. గుర్తింపు ప్రదాత, ఆథరైజేషన్
> సర్వర్లు, మరియు MCP సర్వర్లు తాత్కాలిక ES256 కీలతో, స్థిరమైన గడియారాన్ని ఉపయోగించి టోకెన్లపై సంతకం చేసే Python ఆబ్జెక్టులు.
> అభ్యర్థనలు ప్రక్రియను దాటి బయటకు వెళ్లవు. ఈ నమూనాలను ప్రొడక్షన్‌లోకి కాపీ చేయవద్దు.
> బదులుగా మీ గుర్తింపు ప్రదాతను, MCP SDKను ఉపయోగించండి.

## అభ్యసన లక్ష్యాలు

- మూడు ఫ్లోలను చిత్రించండి: ఆథరైజేషన్ కోడ్, PKCEతో వినియోగదారు తరఫున అనుమతి,
  మెషిన్-టు-మెషిన్ (M2M) క్లయింట్ క్రెడెన్షియల్స్ ఎక్స్‌టెన్షన్‌తో, మరియు EMA ద్వారా
  గుర్తింపు అసర్షన్‌ను యాక్సెస్ టోకెన్‌గా మార్చడం.
- ప్రతి ఫ్లోలోని ప్రతి టోకెన్ యొక్క జారీదారు, విషయం, ఆడియన్స్‌ను పేర్కొని,
  ID టోకెన్, ID-JAG, మరియు యాక్సెస్ టోకెన్‌లకు మూడు
  వేర్వేరు ఆడియన్స్‌లు ఎందుకు ఉన్నాయో వివరించండి.
- సేవా గుర్తింపును, ఎంటర్‌ప్రైజ్ గుర్తింపు ప్రదాత ద్వారా ప్రతినిధిగా ఉన్న వినియోగదారుతో పోల్చండి
  గుర్తింపు ప్రదాత (IdP).
- ఒక ఆథరైజేషన్ సర్వర్ ఎక్స్‌టెన్షన్‌ను ప్రకటించనప్పుడు గుర్తించి,
  కోర్ ఫ్లోకు మారండి లేదా సరిగ్గా విఫలం చేయండి.
- MCP నిర్దేశించిన క్రమంలో, పాత్ ఉన్న జారీదారు కోసం మెటాడేటా URLలను రూపొందించండి.
- రిఫ్రెష్ టోకెన్ జారీ చేయడానికి నిరాకరించే ఆథరైజేషన్ సర్వర్‌ను నిర్వహించండి,
  అదనపు యాక్సెస్ అడగకుండా.
- మూడు జారీదారు తనిఖీలను వేరుగా గుర్తించండి: మెటాడేటా జారీదారు, ఆథరైజేషన్ ప్రతిస్పందన
  జారీదారు, మరియు యాక్సెస్ టోకెన్ జారీదారు.
- క్లయింట్ క్రెడెన్షియల్స్‌ను ఆథరైజేషన్ సర్వర్ జారీదారు ఆధారంగా ఉంచి,
  సిఫార్సు చేసిన క్రమంలో నమోదు చేయండి.

## ముందస్తు అవసరాలు

OAuth విభాగాలను చదవండి [MCP భద్రత](../../02-Security/README.md).
[Entra ID పాఠం](../mcp-security-entra/README.md) మరియు
[OAuth 2.0 డెమో](../mcp-oauth2-demo/README.md) నిజమైన టెనెంట్‌ను, Spring
ఆథరైజేషన్ సర్వర్‌ను చూపిస్తాయి. ఈ ప్రయోగశాలకు అవేవీ అవసరం లేదు.

| భాష | రన్‌టైమ్ | నిర్దిష్ట SDK | సూచనలు |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python పరిష్కారం](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | ఏదీ లేదు; TypeScript `6.0.3` బిల్డ్ కోసం | [TypeScript పరిష్కారం](solution/typescript/README.md) |
| HTTP | ఏదైనా Markdown వీక్షకం | ఏదీ లేదు | [ట్రాన్స్‌క్రిప్ట్‌లు](#run-the-lab) |

క్లౌడ్ వనరులు, ఖాతాలు లేదా నెట్‌వర్క్ యాక్సెస్ అవసరం లేదు. TypeScript
పోర్ట్ అదే స్థానిక జారీదారులతో కోర్ కాంట్రాక్ట్‌ను అమలు చేస్తుంది. ఇది
ప్రతి Python పరీక్షనూ పునరావృతం చేయదు; దాని README చూడండి.

60 నుంచి 90 నిమిషాల సమయం కేటాయించండి.

## పాల్గొనే పక్షాలను తెలుసుకోండి

| పక్షం | గుర్తింపు | పాత్ర |
| --- | --- | --- |
| ఎంటర్‌ప్రైజ్ IdP | `https://idp.example.com` | వినియోగదారులను సైన్ ఇన్ చేసి, ID టోకెన్లు మరియు ID-JAGలను జారీ చేస్తుంది |
| MCP ఆథరైజేషన్ సర్వర్, టెనెంట్ 1 | `https://auth.example.com/tenant1` | రెండు MCP సర్వర్ల కోసం యాక్సెస్ టోకెన్లను జారీ చేస్తుంది. దీని జారీదారుకు పాత్ ఉంది. |
| MCP ఆథరైజేషన్ సర్వర్, టెనెంట్ 2 | `https://auth.example.com/tenant2` | నోట్స్ సర్వర్ మారినప్పుడు మాత్రమే ఉపయోగించబడుతుంది |
| MCP సర్వర్ A | `https://mcp.example.com/notes` | నోట్స్ టూల్స్: `list_my_notes`, `create_note`, `index_stats` |
| MCP సర్వర్ B | `https://mcp.example.com/reports` | రిపోర్ట్స్ టూల్: `nightly_summary` |
| వినియోగదారులు | `00u-alice` (ఫైనాన్స్), `00u-bob` (సేల్స్) | ఎంటర్‌ప్రైజ్ విధానం ప్రకారం ఫైనాన్స్‌కు చదవడం, రాయడం; సేల్స్‌కు చదవడం మాత్రమే |

క్లయింట్లు `notes-desktop` (వినియోగదారు సైన్ ఇన్ చేసే డెస్క్‌టాప్ యాప్),
`notes-agent` (ఎంటర్‌ప్రైజ్ IdP హామీ ఇచ్చే AI ఏజెంట్), మరియు రెండు సేవలు
వినియోగదారు లేకుండా: `notes-indexer` మరియు `nightly-report-bot`.

## యాక్సెస్ టోకెన్ పొందే మూడు మార్గాలు

### ఆథరైజేషన్ కోడ్, PKCEతో వినియోగదారు తరఫున అనుమతి

ఇది కోర్ MCP ఫ్లో. ఆలిస్ డెస్క్‌టాప్ యాప్‌ను ఉపయోగిస్తుంది. ఆ యాప్ ఆమె బ్రౌజర్‌ను
PKCE ఛాలెంజ్‌తో MCP ఆథరైజేషన్ సర్వర్‌కు పంపుతుంది
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) మరియు ఒక `resource`
పారామీటర్‌ను ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) MCP సర్వర్‌ను సూచించే
పంపుతుంది. తిరిగి వచ్చే యాక్సెస్ టోకెన్ ఆలిస్‌కు సంబంధించినది, ఆ ఒక్క
సర్వర్ కోసమే.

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

ఎప్పుడు `create_note` తిరిగి ఇస్తుందో `403 insufficient_scope`, యాప్
[అదనపు అనుమతి ఫ్లోను](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ప్రారంభించి, ఇంతకు ముందు అడిగినవి మరియు ఛాలెంజ్ సూచించిన వాటి
రెండింటి కలయికను అడుగుతుంది (SEP-2350). చూడండి [ట్రాన్స్‌క్రిప్ట్ 01](transcripts/01-user-delegation.md).

### క్లయింట్ క్రెడెన్షియల్స్ ఎక్స్‌టెన్షన్‌తో మెషిన్-టు-మెషిన్

రాత్రిపూట నడిచే పనికి వినియోగదారు ఉండరు. సంతకం చేసిన క్లయింట్
అసర్షన్‌తో ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) తన గుర్తింపును నిరూపించుకుని
ఈ `client_credentials` గ్రాంట్‌ను ఉపయోగిస్తుంది. బ్రౌజర్ లేదా సమ్మతి తెర ఉండవు.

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

చూడండి [ట్రాన్స్‌క్రిప్ట్ 02](transcripts/02-client-credentials.md). ఇది
`notes-indexer`క్లయింట్ సీక్రెట్‌తో ప్రమాణీకరించుకునే రెండో సేవనూ చూపిస్తుంది.

### ఎంటర్‌ప్రైజ్-మేనేజ్డ్ ఆథరైజేషన్

ఆలిస్ ఇప్పటికే తన కంపెనీ IdP ద్వారా AI ఏజెంట్‌లో సైన్ ఇన్ అయింది, కాబట్టి ఆ ఏజెంట్
ఆమె ID టోకెన్‌ను కలిగి ఉంటుంది. ఆ ID టోకెన్‌ను
Identity Assertion JWT Authorization Grant (ID-JAG) గా టోకెన్ మార్పిడి ద్వారా పొందమని ఏజెంట్ IdPని అడుగుతుంది
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). తర్వాత అది
JWT బేరర్ గ్రాంట్‌తో ID-JAGను MCP ఆథరైజేషన్ సర్వర్‌కు సమర్పిస్తుంది. ఆలిస్‌కు
సమ్మతి తెర కనిపించదు; ఏజెంట్ ఏమి చేయవచ్చో IdP విధానం నిర్ణయిస్తుంది.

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

చూడండి [ట్రాన్స్‌క్రిప్ట్ 03](transcripts/03-enterprise-managed-authorization.md). దాని
చివరి అభ్యర్థన ID-JAGను నేరుగా MCP సర్వర్‌కు పంపుతుంది; సర్వర్ దాన్ని తిరస్కరిస్తుంది.

## ప్రతి టోకెన్ జారీదారు, ఆడియన్స్‌ను చదవండి

### ID-JAG మార్పిడిలో జారీదారులు, ఆడియన్స్‌లు

మూడు టోకెన్లు, ఇద్దరు జారీదారులు, మూడు ఆడియన్స్‌లు. ప్రతి టోకెన్
తదుపరి దశలో మాత్రమే చెల్లుతుంది. లేబుళ్లు నమూనాలోని నిజమైన క్లెయిమ్ విలువలు; ఒక పరీక్ష
వాటిని నెట్‌వర్క్‌లో పంపిన టోకెన్లతో పోలుస్తుంది.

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

- ఆ **ID టోకెన్**'యొక్క ఆడియన్స్ SSO క్లయింట్ (`notes-agent-sso`)ది. అది నిరూపించేది
  ఆలిస్ ఏజెంట్‌లో సైన్ ఇన్ అయిందని మాత్రమే. మరెక్కడా అది పనికిరాదు.
- ఆ **ID-JAG**'యొక్క ఆడియన్స్ MCP ఆథరైజేషన్ సర్వర్ జారీదారు. EMA
  నిర్దేశం ప్రకారం టోకెన్ మార్పిడి `audience` "**తప్పనిసరిగా** జారీదారు
  గుర్తింపుదారు కావాలి; Resource Authorization Server", అలాగే `resource`ఉంటే,
  "**తప్పనిసరిగా** Resource Identifier of the MCP Server" కావాలి
  ([EMA విభాగం 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- ఆ **యాక్సెస్ టోకెన్**'యొక్క ఆడియన్స్ MCP సర్వర్. ఆథరైజేషన్ సర్వర్
  "**తప్పనిసరిగా**" దాన్ని "దీనిలోని MCP Serverకే పరిమితం చేయాలి: `resource` క్లెయిమ్
  ID-JAGలో" (EMA విభాగం 5.1).

MCP సర్వర్ అంగీకరించేది తన `at+jwt` టోకెన్లను మాత్రమే
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) ఆథరైజేషన్ సర్వర్ నుంచి వచ్చిన, తమ ఆడియన్స్‌గా ఆ సర్వర్‌నే కలిగిన
టోకెన్లు. ఆలిస్ ఇద్దరిలోనూ విషయం అయినప్పటికీ, అది ID-JAGను
ఎప్పుడూ అంగీకరించకపోవడానికి కారణం ఇదే.

### క్లయింట్ క్రెడెన్షియల్స్ కాంట్రాక్ట్‌లో జారీదారులు, ఆడియన్స్‌లు

M2Mలో క్లయింట్ తన అసర్షన్‌ను తానే జారీ చేస్తుంది; ఎక్కడా వినియోగదారు ఉండరు.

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

క్లయింట్ క్రెడెన్షియల్స్ ఎక్స్‌టెన్షన్ ప్రకారం అసర్షన్‌లోని `iss` మరియు `sub` అనేవి
క్లయింట్ ID; దాని `aud` అనేది ఆథరైజేషన్ సర్వర్ జారీదారు గుర్తింపుదారు, అది
"ఒకే విలువగా" ఉండాలి; టోకెన్ ఎండ్‌పాయింట్ URL కాదు
([OAuth క్లయింట్ క్రెడెన్షియల్స్](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
టోకెన్ ఎండ్‌పాయింట్‌కు ఉద్దేశించిన అసర్షన్‌ను నమూనా తిరస్కరిస్తుంది; అలాగే
మళ్లీ పంపిన అసర్షన్‌నూ తిరస్కరిస్తుంది.

### ప్రయోగశాలలోని ప్రతి టోకెన్

| టోకెన్ | జారీదారు (`iss`) | విషయం (`sub`) | ఆడియన్స్ (`aud`) | ఎవరి తరఫున పనిచేస్తుంది | ఎవరు తనిఖీ చేస్తారు |
| --- | --- | --- | --- | --- | --- |
| వినియోగదారు తరఫున అనుమతి యాక్సెస్ టోకెన్ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ఆలిస్, ఈ మార్గం ద్వారా `notes-desktop` | MCP సర్వర్ A |
| క్లయింట్ అసర్షన్ | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | ఎవరూ కాదు. ఇది క్లయింట్ గుర్తింపును నిరూపిస్తుంది. | MCP ఆథరైజేషన్ సర్వర్ |
| క్లయింట్ క్రెడెన్షియల్స్ యాక్సెస్ టోకెన్ | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | సేవే | MCP సర్వర్ B |
| ID టోకెన్ | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | ఆలిస్, ఏజెంట్‌లో సైన్ ఇన్ అవుతూ | ఏజెంట్ |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | ఆలిస్, ఈ మార్గం ద్వారా `notes-agent` | MCP ఆథరైజేషన్ సర్వర్ |
| EMA యాక్సెస్ టోకెన్ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ఆలిస్, ఈ మార్గం ద్వారా `notes-agent` | MCP సర్వర్ A |

సర్వర్ B కోసం ఉన్న టోకెన్‌ను సర్వర్ A తిరస్కరిస్తుంది. అలాగే, రెండు
సర్వర్లనూ ఆడియన్స్‌గా కలిగిన టోకెన్, టెనెంట్ 2 నుంచి వచ్చిన టోకెన్, మూల జారీదారు పేరును సూచించే టోకెన్,
`https://auth.example.com`మరియు గడువు ముగిసిన టోకెన్‌నూ తిరస్కరిస్తుంది. ప్రతిదానికి
`401 invalid_token`.

## సేవా గుర్తింపు, వినియోగదారు తరఫున అనుమతి

రెండు ఎక్స్‌టెన్షన్‌లలోనూ బ్రౌజర్ ఉండదు, కాబట్టి వాటిని సులభంగా గందరగోళపరచవచ్చు. తేడా ఏమిటంటే
టోకెన్ ఎవరిని గురించి చెబుతుందనేది. ఇక్కడ, `notes-indexer` క్లయింట్ క్రెడెన్షియల్స్‌ను ఉపయోగిస్తుంది;
`notes-agent` అదే నోట్స్ సర్వర్‌తో EMAను ఉపయోగిస్తుంది.

| ప్రశ్న | క్లయింట్ క్రెడెన్షియల్స్ (సేవా గుర్తింపు) | ఎంటర్‌ప్రైజ్-మేనేజ్డ్ ఆథరైజేషన్ (వినియోగదారు తరఫున అనుమతి) |
| --- | --- | --- |
| ఎక్స్‌టెన్షన్ | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| ఎవరు ప్రారంభిస్తారు | వినియోగదారు లేని షెడ్యూల్ చేసిన పని | తాను సైన్ ఇన్ చేసిన AI ఏజెంట్ ద్వారా ఆలిస్ |
| అభ్యర్థికి ఎవరు హామీ ఇస్తారు | క్లయింట్ స్వయంగా, సీక్రెట్ లేదా సంతకం చేసిన అసర్షన్‌తో | ఆలిస్ గురించి ID-JAGతో ఎంటర్‌ప్రైజ్ IdP |
| MCP ఆథరైజేషన్ సర్వర్‌లో గ్రాంట్ | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| బ్రౌజర్ దారిమార్పు | ఏదీ లేదు | ఏదీ లేదు. ఏజెంట్ MCP ఆథరైజేషన్ సర్వర్ ఆథరైజేషన్ ఎండ్‌పాయింట్‌కు వెళ్లదు. |
| యాక్సెస్ టోకెన్ `sub` | `notes-indexer`, క్లయింట్ | `00u-alice`, వినియోగదారు |
| యాక్సెస్ టోకెన్ `client_id` | `notes-indexer` | `notes-agent` |
| యాక్సెస్ టోకెన్ `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| స్కోప్‌లను ఎవరు పరిమితం చేస్తారు | ఆ క్లయింట్‌కు ఆథరైజేషన్ సర్వర్ అనుమతించిన పరిధి (`notes:read`) | వినియోగదారు గ్రూప్‌కు IdP విధానం; ఆ తర్వాత ఆథరైజేషన్ సర్వర్ |
| `list_my_notes` (వినియోగదారు తరఫున పనిచేస్తుంది) | 403 `user_delegation_required` | 200, తరఫున పనిచేస్తూ `00u-alice` |
| `index_stats` (సేవా సాధనం) | 200, వినియోగదారు లేరు: సేవ తన స్వరూపంలోనే పనిచేస్తుంది | 200, తరఫున పనిచేస్తూ `00u-alice` |
| రిఫ్రెష్ టోకెన్ | ఏదీ లేదు. అదే ఆధారాలతో కొత్త టోకెన్‌ను అభ్యర్థించండి. | ఏదీ లేదు. IdP నుంచి కొత్త ID-JAG పొందండి. |

క్లయింట్ ఆధారాల టోకెన్‌లో `sub` దీనికి సమానం `client_id`. నోట్స్ సర్వర్
దాన్ని “వినియోగదారు లేరు”గా పరిగణించి, మరొకరి తరఫున పనిచేసే సాధనాలను నిరాకరిస్తుంది. ఇది సర్వర్
ఈ ల్యాబ్‌లోని విధానం; ఎక్స్‌టెన్షన్ నియమం కాదు. సేవ ఏ
సాధనాలను పిలవవచ్చో మీ సర్వర్ నిర్ణయిస్తుంది. యాదృచ్ఛికంగా వినియోగదారుడి
సబ్జెక్ట్‌కు సరిపడే క్లయింట్ IDని ఆ వినియోగదారుడిగా పనిచేయనివ్వకండి; ఈ ల్యాబ్‌లోని
ఆథరైజేషన్ సర్వర్ అటువంటి క్లయింట్‌ను నమోదు చేయడానికి నిరాకరిస్తుంది.

EMAలోనూ విధానం ఇదే. బాబ్ సేల్స్ విభాగంలో ఉన్నందున, IdP అతనికి
`notes:read` మాత్రమే ఇస్తుంది. ఎప్పుడు `create_note` అభ్యర్థిస్తే `notes:write`, ఏజెంట్
మరింత అనుమతి కోరుతుంది; IdP ఇప్పటికీ చదవడానికి మాత్రమే అనుమతిస్తుంది, కాబట్టి ఏజెంట్
`403 insufficient_scope` మళ్లీ ప్రయత్నించకుండా ఆగిపోతుంది.

## ఎక్స్‌టెన్షన్‌పై చర్చించి, అది లేనప్పుడు ప్రత్యామ్నాయానికి మారండి

ఎక్స్‌టెన్షన్‌లు ఐచ్ఛికం: “ఎక్స్‌టెన్షన్‌లు ఐచ్ఛికం, డిఫాల్ట్‌గా ఎప్పుడూ క్రియాశీలంగా ఉండవు”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
ప్రతి పక్షం తనకు మద్దతున్న అంశాలను తెలియజేస్తుంది:

- క్లయింట్ ప్రతి అభ్యర్థనలోని
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`లో ఎక్స్‌టెన్షన్‌ను జాబితా చేస్తుంది. ఈ
  ట్రాన్స్‌క్రిప్ట్‌లలో అది ప్రతి `tools/call`.
- EMA కోసం, క్లయింట్ MCP ఆథరైజేషన్ సర్వర్ మెటాడేటాలో
  `urn:ietf:params:oauth:grant-profile:id-jag` లో
  `authorization_grant_profiles_supported` (EMA విభాగం 6)ను, అలాగే IdP యొక్క
  మెటాడేటాలో `urn:ietf:params:oauth:token-type:id-jag` ను తనిఖీ చేస్తుంది
  `identity_chaining_requested_token_types_supported`.
- క్లయింట్ ఆధారాల కోసం, ఆథరైజేషన్ సర్వర్ `client_credentials`
  లో `grant_types_supported`ను జాబితా చేస్తుంది. MCP సర్వర్ ఈ ఎక్స్‌టెన్షన్‌ను
  తన `server/discover` సామర్థ్యాల్లోనూ ప్రకటించవచ్చు; ఎక్స్‌టెన్షన్ దీన్ని ఐచ్ఛికమైనదిగా, అయితే
  సిఫార్సు చేయబడినదిగా పేర్కొంటుంది.

ఒక పక్షానికి ఎక్స్‌టెన్షన్ మద్దతు లేనప్పుడు, “మద్దతు ఉన్న పక్షం
కోర్ ప్రోటోకాల్ ప్రవర్తనకు తిరిగి వెళ్లాలి లేదా ఎక్స్‌టెన్షన్ తప్పనిసరి అయితే
తగిన లోపంతో అభ్యర్థనను తిరస్కరించాలి”
([సజావుగా ప్రత్యామ్నాయానికి మారడం](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
ల్యాబ్ ఈ రెండు ఫలితాలనూ పరీక్షిస్తుంది:

| పరిస్థితి | క్లయింట్ చేసే పని | అనుమతి మంజూరు |
| --- | --- | --- |
| ఆథరైజేషన్ సర్వర్ ID-JAG ప్రొఫైల్‌ను ప్రకటించదు, ఏజెంట్‌కు ప్రత్యామ్నాయ మార్గం ఉంటుంది | కోర్ ఆథరైజేషన్ కోడ్ ఫ్లోను ఉపయోగిస్తుంది. IdPని ఎప్పుడూ పిలవదు. | అదే `notes:read` అది అభ్యర్థించి ఉండేది |
| అదే, కానీ ఏజెంట్‌కు EMA తప్పనిసరి | లోపాన్ని చూపిస్తుంది `ExtensionUnavailable` టోకెన్ అభ్యర్థనను పంపే ముందు | ఏమీ లేదు |
| ఆథరైజేషన్ సర్వర్ దీనికి మద్దతు ఇవ్వదు `client_credentials` | లోపాన్ని చూపిస్తుంది `ExtensionUnavailable`. ఆధారాలు ఏవీ పంపబడవు. | ఏమీ లేదు |
| MCP సర్వర్ క్లయింట్ ఆధారాల ఎక్స్‌టెన్షన్‌ను ప్రకటించదు | అయినా పనిచేస్తుంది: ఆథరైజేషన్ సర్వర్ మెటాడేటానే నిర్ణయిస్తుంది | `reports:read` మాత్రమే |

ప్రత్యామ్నాయానికి మారడం అంటే ఎప్పుడూ ఎక్కువ అనుమతి అడగడం కాదు. ప్రత్యామ్నాయ క్లయింట్
MCP సర్వర్ పేర్కొన్న స్కోప్‌లనే అభ్యర్థిస్తుంది; ఎక్స్‌టెన్షన్ అనుమతించి ఉండగలిగిన వాటిని కాదు. చూడండి
[ట్రాన్స్‌క్రిప్ట్ 04](transcripts/04-extension-not-advertised.md).

## పాత్ ఉన్న ఇష్యూయర్ మెటాడేటాను కనుగొనండి

టెనెంట్ 1 యొక్క ఇష్యూయర్‌కు పాత్ ఉంది: `https://auth.example.com/tenant1`. దీన్ని URLలో చేర్చడానికి రెండు
మార్గాలు ఉన్నాయి: `/.well-known/` ఇలాంటి URLలో పేరు చేర్చడానికి:

- **పాత్‌లో చొప్పించడం** హోస్ట్‌కి, పాత్‌కి మధ్య well-known పేరును ఉంచుతుంది.
- **పాత్‌కు జోడించడం** పాత్ తర్వాత well-known పేరును జతచేస్తుంది.

పాత్ భాగాలున్న ఇష్యూయర్ URLల కోసం, “క్లయింట్లు **తప్పనిసరిగా** ఎండ్‌పాయింట్‌లను ఈ
ప్రాధాన్యత క్రమంలో ప్రయత్నించాలి”
([ఆథరైజేషన్ సర్వర్ డిస్కవరీ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. పాత్‌లో చొప్పింపుతో OAuth 2.0 ఆథరైజేషన్ సర్వర్ మెటాడేటా:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. పాత్‌లో చొప్పింపుతో OpenID Connect డిస్కవరీ:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. పాత్‌కు జోడింపుతో OpenID Connect డిస్కవరీ:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP వంటి పాత్ లేని ఇష్యూయర్ కోసం, క్లయింట్ ముందుగా
`/.well-known/oauth-authorization-server` ను, ఆ తర్వాత
`/.well-known/openid-configuration` ను రూట్‌లో ప్రయత్నిస్తుంది.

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

ఫిక్చర్ టెనెంట్ 1 మెటాడేటాను ఈ మూడు URLల్లో దేనిలోనైనా అందించగలదు. అది
హోస్ట్ రూట్‌లో, ఇష్యూయర్‌గా `https://auth.example.com`
పేర్కొని ఒక `notes:admin` స్కోప్ అందించే నకిలీ మెటాడేటానూ అందిస్తుంది. క్లయింట్ మొదటి `200`వద్దనే ఆగిపోతుంది;
రూట్ URLను ఎప్పుడూ అభ్యర్థించదు, అలాగే `issuer` ఖచ్చితంగా
చూసిన ఇష్యూయర్‌కు సరిపోని ఏ పత్రాన్నైనా తిరస్కరిస్తుంది. ఇష్యూయర్‌లు వేరుగా ఉంటే,
“క్లయింట్ **తప్పనిసరిగా చేయకూడదు** మెటాడేటాను ఉపయోగించడాన్ని”. MCP Python SDK కూడా ఇదే
జాబితాను రూపొందిస్తుంది; ఒక పరీక్ష ఈ రెండింటినీ పోలుస్తుంది. చూడండి
[ట్రాన్స్‌క్రిప్ట్ 05](transcripts/05-pathful-issuer-discovery.md), ఇందులో మొదటి రెండు
URLలు తిరిగి ఇస్తాయి `404`.

## రిఫ్రెష్ టోకెన్‌పై ఆధారపడకండి

ఈ [రిఫ్రెష్ టోకెన్ నియమాలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) క్లయింట్‌లకు అనుమతినిస్తాయి, హామీ ఇవ్వవు. ఆథరైజేషన్ సర్వర్ జాబితా చేస్తే, క్లయింట్ "**చేయవచ్చు** దీనిని జోడించవచ్చు
`offline_access` కు `scope` పారామీటర్”; ఆథరైజేషన్ సర్వర్ దీన్ని
లో జాబితా చేసినప్పుడు `scopes_supported`మరియు అది "**తప్పనిసరిగా చేయకూడదు** రిఫ్రెష్ టోకెన్‌లు
జారీ అవుతాయని భావించడం; నిర్ణయాధికారం AS వద్దే ఉంటుంది”. MCP సర్వర్‌లు "**చేయకూడదు**" జాబితా చేయడం
`offline_access` తమ రక్షిత వనరుల మెటాడేటాలో.

టెనెంట్ 1 జాబితా చేస్తుంది `offline_access` మరియు `refresh_token` గ్రాంట్‌ను, కానీ ఈ
సందర్భంలో అది రిఫ్రెష్ టోకెన్ జారీ చేయకూడదని నిర్ణయిస్తుంది. అది మంజూరు చేసేది `notes:read` మరియు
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

క్లయింట్ అదనపు స్కోప్‌లతో మళ్లీ ప్రయత్నించదు; తన వద్ద లేని టోకెన్ కోసం రిఫ్రెష్
అభ్యర్థనను కూడా పంపదు. యాక్సెస్ టోకెన్ గడువు ముగిసినప్పుడు, మొదట అడిగిన స్కోప్‌లనే
ఖచ్చితంగా ఉపయోగించి మళ్లీ ఆథరైజ్ అవుతుంది. చూడండి
[ట్రాన్స్‌క్రిప్ట్ 06](transcripts/06-refresh-token-declined.md).

ల్యాబ్ అంతటా రెండు సంబంధిత నియమాలు వర్తిస్తాయి:

- రిఫ్రెష్ వల్ల స్కోప్ ఎప్పుడూ విస్తరించదు. మొదటి
  గ్రాంట్‌లో ఉన్నదానికంటే ఎక్కువగా కోరే రిఫ్రెష్ అభ్యర్థనకు `invalid_scope`
  ([RFC 6749 విభాగం 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  రిఫ్రెష్ టోకెన్‌ను మరొక వనరుకు మార్చలేరు; రొటేట్ చేసిన ప్రతి రిఫ్రెష్ టోకెన్‌ను ఒక్కసారే ఉపయోగించవచ్చు. ఎక్కువ స్కోప్ కావాలంటే వినియోగదారుని మళ్లీ అడగాలి.
  ఎక్కువ స్కోప్ అంటే వినియోగదారుని మళ్లీ అడగడమే.
- EMA యాక్సెస్ టోకెన్‌లతో రిఫ్రెష్ టోకెన్ ఉండదు. ఆథరైజేషన్ సర్వర్
  ID-JAG కోసం “రిఫ్రెష్ టోకెన్‌ను తిరిగి ఇవ్వకూడదు”; యాక్సెస్ టోకెన్ గడువు ముగిసినప్పుడు క్లయింట్‌కు కొత్త
  ID-JAG లభిస్తుంది
  ([ID-JAG విభాగం 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## మూడు వేర్వేరు ఇష్యూయర్‌లను తనిఖీ చేయండి

“ఇష్యూయర్” అనే అంశం మూడు వేర్వేరు తనిఖీల్లో వస్తుంది; ప్రతి తనిఖీ వేర్వేరు
దాడిని అడ్డుకుంటుంది:

| తనిఖీ | పోల్చేది | దేనితో | నియమం | సరిపోకపోతే |
| --- | --- | --- | --- | --- |
| మెటాడేటా ఇష్యూయర్ | `issuer` మెటాడేటా పత్రంలోని | URL రూపొందించడానికి మీరు ఉపయోగించిన ఇష్యూయర్‌తో | [RFC 8414 విభాగం 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | మెటాడేటాను ఉపయోగించవద్దు |
| ఆథరైజేషన్ ప్రతిస్పందన ఇష్యూయర్ | `iss` మీ యాప్‌కు తిరిగి మళ్లించే ప్రతిస్పందనలోని | వినియోగదారుని మీరు పంపిన ఇష్యూయర్‌తో | [RFC 9207 విభాగం 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | కోడ్‌ను రీడీమ్ చేయవద్దు; లోపాన్ని చూపవద్దు |
| యాక్సెస్ టోకెన్ ఇష్యూయర్ | `iss` టోకెన్‌లోని క్లెయిమ్‌ను | MCP సర్వర్ యొక్క స్వంత ఆథరైజేషన్ సర్వర్‌తో | [RFC 9068 విభాగం 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

రెండవ తనిఖీ మిక్స్-అప్ దాడిని అడ్డుకుంటుంది. ఇందులో హానికరమైన ఆథరైజేషన్ సర్వర్
మీ యాప్‌ను మోసగించి, మరో సర్వర్ కోడ్‌ను తనకు పంపేలా చేస్తుంది. MCP క్లయింట్లు "**తప్పనిసరిగా**
RFC 9207 విభాగం 2.4లోని ధృవీకరణను అమలు చేయాలి
ఏ టోకెన్ ఎండ్‌పాయింట్‌కైనా ఆథరైజేషన్ కోడ్‌ను పంపే ముందు”; వారు సాధారణ స్ట్రింగ్
పోలికను ఉపయోగిస్తారు; అక్షరాల కేస్‌ను ఏకరీతిగా మార్చడం లేదా చివరి స్లాష్‌ను సాధారణీకరించడం చేయరు
([ఆథరైజేషన్ ప్రతిస్పందన ధృవీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` ప్రతిస్పందనలో | క్లయింట్ చర్య |
| --- | --- | --- |
| `true` | ఉంది | నమోదు చేసిన ఇష్యూయర్‌తో పోల్చండి |
| `true` | లేదు | ప్రతిస్పందనను తిరస్కరించండి |
| `false` లేదా లేదు | ఉంది | నమోదు చేసిన ఇష్యూయర్‌తో పోల్చండి |
| `false` లేదా లేదు | లేదు | కొనసాగండి |

ల్యాబ్ పరీక్షలు ఆ పట్టికలోని ప్రతి వరుసను MCP Python SDK యొక్క
`validate_authorization_response_iss`తో పరీక్షిస్తాయి; ఇష్యూయర్ సరిపోకపోతే
టోకెన్ అభ్యర్థనకు ముందే క్లయింట్ ఆగిపోతుందని కూడా నిర్ధారిస్తాయి. లోని TypeScript ఉదాహరణ
[MCP భద్రత](../../02-Security/samples/cimd-dcr-auth/README.md) అదే
తనిఖీలను కలిగి ఉంది
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“ఇష్యూయర్ సరిపోలకపోతే టోకెన్ మార్పిడికి ముందే ఆగాలి”.

> [!WARNING]
> టోకెన్‌లోని సబ్జెక్ట్ దాన్ని ఎవరు జారీ చేశారో చెప్పదు. ID-JAG, యాక్సెస్
> టోకెన్ రెండూ `00u-alice`కు సంబంధించినవే. ఎల్లప్పుడూ తనిఖీ చేయండి `iss`, `aud`ను, `typ`
> ను కలిపి; మీరు కాన్ఫిగర్ చేసిన ఇష్యూయర్‌లను మాత్రమే విశ్వసించండి.

## ప్రతి ఆథరైజేషన్ సర్వర్‌కు ఒక్కసారి నమోదు చేయండి

ప్రతి ఎంపికకు మద్దతు ఇచ్చే క్లయింట్లు "**చేయాలి**" ఈ క్రమంలో నమోదు చేసుకోవాలి
([క్లయింట్ నమోదు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. ఆ ఆథరైజేషన్ సర్వర్ కోసం ముందే నమోదు చేసిన క్లయింట్ సమాచారం.
2. క్లయింట్ ID మెటాడేటా పత్రం (CIMD), ఆథరైజేషన్ సర్వర్
   `client_id_metadata_document_supported`.
3. డైనమిక్ క్లయింట్ నమోదు (DCR)ను సెట్ చేసినప్పుడు; ఇది పాతబడినది, కానీ
   వెనుకటి సంస్కరణలతో అనుకూలత కోసం ఉంచబడింది.
4. వినియోగదారుని అడగండి.

ఆధారాలు వాటిని జారీ చేసిన ఆథరైజేషన్ సర్వర్‌కే చెందుతాయి. క్లయింట్లు
"**తప్పనిసరిగా** ఆధారాలను వాటిని జారీ చేసిన నిర్దిష్ట ఆథరైజేషన్ సర్వర్‌తో అనుసంధానించాలి
ఆ ఆథరైజేషన్ సర్వర్ యొక్క `issuer` గుర్తింపుదారుతో సూచించాలి”; అలాగే
"**తప్పనిసరిగా చేయకూడదు** వేరే ఆథరైజేషన్ సర్వర్‌కు చెందిన క్లయింట్ ఆధారాలను మళ్లీ ఉపయోగించడం”
(అదే పేజీలో, ఆథరైజేషన్ సర్వర్ బైండింగ్).

లో [ట్రాన్స్‌క్రిప్ట్ 07](transcripts/07-client-registration.md), నోట్స్ సర్వర్
టెనెంట్ 1 నుంచి టెనెంట్ 2కు మారుతుంది. మూడు డెస్క్‌టాప్ క్లయింట్ల వద్ద టెనెంట్ 1 జారీ చేసిన `notes-desktop`,
ఉన్నాయి; కాబట్టి ఏదీ వాటిని టెనెంట్ 2కు పంపదు:

- CIMD క్లయింట్ తన HTTPS క్లయింట్ IDని ఉపయోగిస్తుంది; ఇది CIMDకు మద్దతిచ్చే ఏ ఆథరైజేషన్
  సర్వర్‌లోనైనా పనిచేస్తుంది. ఇది నమోదు ఎండ్‌పాయింట్‌ను ఎప్పుడూ పిలవదు.
- ను వదిలేసే DCR క్లయింట్ `application_type` తిరస్కరించబడుతుంది, ఎందుకంటే OIDC
  దాన్ని `web` గా పరిగణిస్తుంది; అలాగే `web` యాప్ లూప్‌బ్యాక్ റീడైరెక్ట్ URIని ఉపయోగించలేరు. DCR
  క్లయింట్లు "**తప్పనిసరిగా** తగినదాన్ని పేర్కొనాలి `application_type`".
- ను పంపే DCR క్లయింట్ `application_type: "native"` విజయవంతమవుతుంది; కొత్తదాన్ని నిల్వ చేస్తుంది
  క్లయింట్ IDని టెనెంట్ 2 ఇష్యూయర్ కింద.

DCR ద్వారా సేవా గుర్తింపునూ సృష్టించలేరు. ఈ
ల్యాబ్‌లోని ఆథరైజేషన్ సర్వర్ పబ్లిక్ క్లయింట్‌లను మాత్రమే నమోదు చేస్తుంది; వాటికి `authorization_code` మరియు
`refresh_token` గ్రాంట్‌లు అవసరం, CIMD పత్రం తనకుతానే
`client_credentials`.

## సర్వర్ తనిఖీ చేయగల అభ్యర్థన మెటాడేటాను పంపండి

ట్రాన్స్‌క్రిప్ట్‌లలోని ప్రతి MCP అభ్యర్థనతో `Mcp-Method` మరియు `Mcp-Name`
హెడర్‌లు JSON-RPC బాడీతో పాటు ఉంటాయి
([స్ట్రీమబుల్ HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
ఫిక్చర్ MCP సర్వర్ టోకెన్‌ను తనిఖీ చేస్తుంది; ఆపై హెడర్‌లు
బాడీతో ఏకీభవించని అభ్యర్థనను HTTP `400` మరియు JSON-RPC లోపంతో తిరస్కరిస్తుంది `-32020`, ఏ సాధనాన్నీ
అమలు చేయకముందే. క్లయింట్
ప్రతి `_meta` అభ్యర్థనలోనూ ప్రోటోకాల్ వెర్షన్, క్లయింట్ సమాచారం
లో పంపుతుంది; ఎందుకంటే వాటిని గుర్తుంచుకునే సెషన్ ఏదీ లేదు.

## ల్యాబ్‌ను అమలు చేయండి

ముందుగా [Python పరిష్కారం](solution/python/README.md) ను అనుసరించి సెటప్ చేయండి; ఆపై
నుంచి డెమోను అమలు చేయండి `solution/python`:

```powershell
python -W error demo.py
```

డెమో ఎనిమిది సందర్భాలను అమలు చేసి, ఒక JSON నివేదికను ముద్రిస్తుంది. కమిట్ చేసిన HTTP
ట్రాన్స్‌క్రిప్ట్‌లు వైర్‌పై జరిగిన అదే అభ్యర్థనలను చూపిస్తాయి:

| ట్రాన్స్‌క్రిప్ట్ | ఏమి గమనించాలి |
| --- | --- |
| [01 వినియోగదారు తరఫున అనుమతి](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` రీడైరెక్ట్‌లో, మరింత అనుమతికి దశలవారీ మార్పు `notes:read notes:write` |
| [02 క్లయింట్ ఆధారాలు](transcripts/02-client-credentials.md) | క్లయింట్ అసర్షన్, `sub` దీనికి సమానం `client_id`, `403 user_delegation_required` |
| [03 ఎంటర్‌ప్రైజ్ నిర్వహిత ఆథరైజేషన్](transcripts/03-enterprise-managed-authorization.md) | టోకెన్ మార్పిడి `audience`, JWT బేరర్ గ్రాంట్, MCP సర్వర్ తిరస్కరించిన ID-JAG |
| [04 ఎక్స్‌టెన్షన్ ప్రకటించబడలేదు](transcripts/04-extension-not-advertised.md) | IdP అభ్యర్థన లేదు; ఆథరైజేషన్ కోడ్ ఫ్లోకు ప్రత్యామ్నాయంగా మారుతుంది |
| [05 పాత్ ఉన్న ఇష్యూయర్ డిస్కవరీ](transcripts/05-pathful-issuer-discovery.md) | రెండు `404` సమాధానాలు; ఆపై మూడవ URLలో మెటాడేటా |
| [06 రిఫ్రెష్ టోకెన్ తిరస్కరించబడింది](transcripts/06-refresh-token-declined.md) | `offline_access` అభ్యర్థించబడినవి, `notes:read` మంజూరైనవి, మళ్లీ అధీకరణ |
| [07 క్లయింట్ నమోదు](transcripts/07-client-registration.md) | CIMD, తిరస్కరించబడిన DCR అభ్యర్థన, ఆపై `application_type` `native` |

### ఆశించిన అవుట్‌పుట్

నివేదికను ఇక్కడ సంక్షిప్తం చేశాం: కొన్ని కీలు వదిలివేయబడ్డాయి, చూపిన ప్రతి విలువ
డెమోతో సరిగ్గా సరిపోతుంది. ఈ బ్లాక్‌ను దీనితో పోల్చే పరీక్ష `demo.py`.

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

## ప్రవర్తనను ధృవీకరించండి

నుండి `solution/python`, అమలు చేయండి:

```powershell
python -W error -m pytest -q
```

33 పరీక్షలు విజయవంతమవుతాయని ఆశించండి. ప్రతి పరీక్ష అభ్యర్థనను చదివే ఆడిట్‌తో ముగుస్తుంది
లాగ్, జారీ చేయబడిన లేదా ఆమోదించబడిన ప్రతి టోకెన్‌ను ధృవీకరించి, దానిని
కాన్ఫిగరేషన్ నుంచి తీసుకున్న పరిమితులతో పోలుస్తుంది: ప్రతి MCP సర్వర్ నిర్వచించే స్కోప్‌లు, ప్రతి
సేవకు అనుమతించబడిన పరిమితి, అలాగే ప్రతి సమూహం యొక్క IdP విధానం. రిఫ్రెష్ కూడా అది వచ్చిన
గ్రాంట్‌తో పోల్చి తనిఖీ చేయబడుతుంది. కాబట్టి ఏ ప్రవాహమైనా నిశ్శబ్దంగా
ప్రాప్యతను విస్తరించినా ఏ పరీక్షా విజయవంతం కాలేదు; ప్రతి రకమైన విస్తరణను ఆడిట్ గుర్తిస్తుందని మెటా-పరీక్ష నిరూపిస్తుంది.

| ప్రమాణం | పరీక్ష |
| --- | --- |
| ID-JAG మార్పిడి రేఖాచిత్రంలోని జారీదారులు, ఆడియెన్స్‌లు వాస్తవ టోకెన్‌లతో సరిపోతాయి | `test_c1_id_jag_exchange_issuers_and_audiences` |
| క్లయింట్ క్రెడెన్షియల్స్ ఒప్పంద రేఖాచిత్రంలోని జారీదారులు, ఆడియెన్స్‌లు వాస్తవ టోకెన్‌లతో సరిపోతాయి | `test_c1_client_credentials_contract_issuers_and_audiences` |
| సేవా గుర్తింపు మరియు వినియోగదారు ప్రతినిధిత్వ పట్టిక ఫిక్చర్‌లతో సరిపోతుంది | `test_c2_service_identity_versus_user_delegation_table` |
| స్థానిక మెటాడేటా మాత్రమే; సాకెట్లు నిలిపివేయబడ్డాయి | `test_c3_all_metadata_comes_from_local_fixtures` |
| పాత్ ఉన్న జారీదారు: SEP-2351 క్రమంలో ముందుగా చొప్పించడం, ఆపై జోడించడం | `test_c4_pathful_issuer_insertion_then_appending_order` |
| అధీకరణ సర్వర్ రిఫ్రెష్ టోకెన్‌ను తిరస్కరిస్తుంది; క్లయింట్ అదే స్కోప్‌లతో మళ్లీ అధీకరణ చేస్తుంది | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCEతో వినియోగదారు ప్రతినిధిత్వం మరియు `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| మూడు వేర్వేరు ఆడియెన్స్‌లు; MCP సర్వర్ ID-JAGను ఎప్పుడూ ఆమోదించదు | `test_c1_id_jag_exchange_issuers_and_audiences` |
| తప్పు ఆడియెన్స్ ఉన్న టోకెన్ తిరస్కరించబడుతుంది | `test_wrong_audience_token_rejected` |
| EMA ప్రకటించబడనప్పుడు ప్రత్యామ్నాయ విధానం | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| క్లయింట్ క్రెడెన్షియల్స్‌కు మద్దతు లేదు | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` టోకెన్ అభ్యర్థనకు ముందే సరిపోలకపోవడం తిరస్కరించబడుతుంది | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| మూడు జారీదారు తనిఖీలు వేర్వేరుగా ఉంటాయి | `test_three_issuer_checks_are_distinct` |
| రిఫ్రెష్ ఎప్పుడూ స్కోప్‌ను విస్తరించదు | `test_refresh_never_broadens_scope` |
| EMA రిఫ్రెష్ టోకెన్‌తో కాకుండా కొత్త ID-JAGతో పునరుద్ధరిస్తుంది | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| అధీకరణ సర్వర్ తప్పు ID-JAGలను తిరస్కరిస్తుంది: తప్పు `aud`, `resource`, `client_id`, `typ`, లేదా సంతకం కీ, గడువు ముగిసినది, సబ్జెక్ట్ లేనిది, లేదా ID-JAG పరిధిని మించిన స్కోప్ | `test_as_rejects_id_jag_claim_violations` |
| టోకెన్ మార్పిడి సమయంలో IdP సమూహ విధానాన్ని, ఆడియెన్స్ నియమాలను అమలు చేస్తుంది | `test_idp_enforces_policy_on_token_exchange` |
| క్లయింట్ క్రెడెన్షియల్స్ ప్రతి సేవకు అనుమతించిన పరిధిలోనే ఉంటాయి | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| రెండు టోకెన్ ఎండ్‌పాయింట్‌లు బహుళ క్లయింట్ ప్రామాణీకరణ పద్ధతులను HTTP 400తో తిరస్కరిస్తాయి `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` మరియు `Mcp-Name` బాడీకి సరిపోవాలి | `test_mcp_request_headers_must_match_body` |
| జారీదారుని బట్టి కీలకీకరించిన క్రెడెన్షియల్స్ | `test_credentials_keyed_by_issuer_after_server_moves` |
| నమోదు క్రమం, CIMD, మరియు DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK ప్రొవైడర్‌లు ఫిక్చర్‌లతో పనిచేస్తాయి | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| విస్తరణను ఆడిట్ గుర్తిస్తుంది | `test_audit_detects_each_kind_of_broadening` |
| ట్రాన్స్‌క్రిప్ట్‌లు, ఈ README ఫిక్చర్‌లతో సరిపోతాయి | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

దీని [TypeScript పోర్ట్](solution/typescript/README.md) పరీక్షలను దీనితో అమలు చేస్తుంది
అదే ఆడిట్. నుండి `solution/typescript`, అమలు చేయండి `npm ci`, `npm run build`, మరియు
`npm test`. అవి మూడు ఆడియెన్స్‌లు, తప్పు ఆడియెన్స్ తిరస్కరణ,
ప్రత్యామ్నాయ విధానం మరియు దాని సరైన వైఫల్యం, RFC 9207 `iss` సరిపోలకపోవడం, తిరస్కరించబడిన
రిఫ్రెష్ టోకెన్, పాత్ ఉన్న డిస్కవరీ, మరియు జారీదారుని బట్టి కీలకీకరించిన క్రెడెన్షియల్స్‌ను కవర్ చేస్తాయి.

## నిజమైన టెనెంట్‌తో ప్రయత్నించండి

నిజమైన ఐడెంటిటీ ప్రొవైడర్‌తో ఈ ప్రయోగశాలను మళ్లీ నిర్వహించడానికి, ముందుగా దాని ప్రచురిత
మెటాడేటాను తనిఖీ చేయండి. వీటిని చూడండి `authorization_grant_profiles_supported` MCPలో
అధీకరణ సర్వర్‌లో మరియు `identity_chaining_requested_token_types_supported`
IdPలో. వీటిలో ఏదైనా లేకపోతే, ప్రొవైడర్ EMAకు మద్దతు ఇవ్వదు; మీ
క్లయింట్ ట్రాన్స్‌క్రిప్ట్ 04లోలాగా ప్రత్యామ్నాయ విధానాన్ని అనుసరించాలి. తర్వాత డీకోడ్ చేసిన టోకెన్‌లను
లోని పట్టికతో పోల్చండి [ప్రయోగశాలలోని ప్రతి టోకెన్](#every-token-in-the-lab).

> [!NOTE]
> ఈ ప్రయోగశాలను Microsoft Entra ID, Okta లేదా మరే ఇతర
> హోస్ట్ చేసిన IdPతోనూ నిర్వహించలేదు. ఒక నిర్దిష్ట ప్రొవైడర్ ID-JAGలను జారీ చేస్తుందా, వాటిలో ఏ క్లెయిమ్‌లు ఉంటాయి అనేది
> **ధృవీకరించబడలేదు** ఇక్కడ. ఈ [Entra ID పాఠం](../mcp-security-entra/README.md)
> నిజమైన టెనెంట్‌తో పనిచేసే వినియోగదారు ప్రతినిధిత్వ సెటప్‌ను చూపిస్తుంది.

## ఈ ప్రయోగశాల ధృవీకరించనివి

ఇవి పరీక్షల్లో నిర్వహించిన పరిధికి వెలుపలివి; ప్రతి అంశం ఇలా గుర్తించబడింది **ధృవీకరించబడలేదు**:

- Microsoft Entra ID, Okta సహా నిజమైన ఐడెంటిటీ ప్రొవైడర్‌ల ప్రవర్తన.
- నిజమైన నెట్‌వర్కింగ్, TLS. అన్ని అభ్యర్థనలూ ప్రక్రియలోని ఫంక్షన్ కాల్‌లు.
- TypeScript పోర్ట్‌లో పునరావృతం కాని Python ప్రయోగశాల భాగాలు, ఉదాహరణకు
  SDK ప్రొవైడర్ పరీక్షలు, CIMD మరియు DCR నమోదు. వాటి జాబితా READMEలో ఉంది.
- ఈ READMEకి Markdown లింటింగ్, Mermaid రెండరింగ్.
- పూర్తి MCP సర్వర్ అనుగుణ్యత. ఫిక్చర్ సర్వర్ `tools/call` మాత్రమే స్పందిస్తుంది.
  దాని సామర్థ్యాల ఆబ్జెక్ట్, ఒక `server/discover` ఫలితం కలిగి ఉండే అదే ఆబ్జెక్ట్;
  కానీ అది `server/discover` పద్ధతిని అందించదు.
- టోకెన్ మార్పిడి సబ్జెక్ట్‌గా SAML assertions లేదా IdP రిఫ్రెష్ టోకెన్‌లు.
- ఉత్పత్తి కీ నిర్వహణ. ఫిక్చర్‌లు ప్రారంభంలో తాత్కాలిక కీలను రూపొందిస్తాయి.

## ఇది ఇతర పాఠాలతో ఎలా సంబంధం కలిగి ఉంది

- [MCP భద్రత](../../02-Security/README.md) MCP కోసం OAuthను పరిచయం చేస్తుంది; ఇందులో
  TypeScript CIMD, DCR నమూనా ఉన్నాయి.
- [Entra ID](../mcp-security-entra/README.md) వినియోగదారు ప్రతినిధిత్వం కోసం సాధారణ Entra యాక్సెస్
  టోకెన్‌లను జారీ చేస్తుంది. ఇది ID-JAG మార్పిడిని చూపించదు.
- [OAuth 2.0 డెమో](../mcp-oauth2-demo/README.md) Spring అధీకరణ
  సర్వర్‌ను నడుపుతుంది `client_credentials`. ఇది క్లయింట్ క్రెడెన్షియల్స్
  విస్తరణ ఒప్పందానికి, ఉదాహరణకు క్లయింట్ assertion ఆడియెన్స్‌కు, ముందు రూపొందించబడింది.

## మూలాల ప్రామాణికత

క్రింద ఉన్న ప్రచురిత పేజీలతో 2026-12-03న తనిఖీ చేయబడింది. రెండు అధీకరణ
విస్తరణలూ ఇలా జాబితా చేయబడ్డాయి: **స్థిరమైనవి** లో
[విస్తరణల సమీక్ష](https://modelcontextprotocol.io/extensions/overview).

### నియమబద్ధ మూలాలు

| విషయం | మూలం | స్థితి |
| --- | --- | --- |
| EMA: టోకెన్ మార్పిడి `audience` మరియు `resource` (తప్పనిసరిగా), యాక్సెస్ టోకెన్ ఆడియెన్స్ (తప్పనిసరిగా), డిస్కవరీ ద్వారా `authorization_grant_profiles_supported` | [EMA సమీక్ష](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA స్పెసిఫికేషన్ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) విభాగాలు 4, 5.1, 6 | SEP-990, స్థిరమైనది |
| ID-JAG ఫార్మాట్, `typ` `oauth-id-jag+jwt`, రిఫ్రెష్ టోకెన్ లేదు (చేయకూడదు), IdP మెటాడేటా | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) విభాగాలు 4.4.1, 4.4.3, 7 | IETF ఇంటర్నెట్-డ్రాఫ్ట్ |
| క్లయింట్ క్రెడెన్షియల్స్: assertion `iss`, `sub`, మరియు `aud` (జారీదారు మాత్రమే), క్లయింట్ సామర్థ్యం `_meta`లో, ఐచ్ఛిక సర్వర్ ప్రకటన | [OAuth క్లయింట్ క్రెడెన్షియల్స్](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [స్పెసిఫికేషన్ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, స్థిరమైనది |
| విస్తరణలను ఐచ్ఛికంగా ప్రారంభించాలి; మద్దతు లేకపోతే ప్రత్యామ్నాయ విధానాన్ని అనుసరించాలి లేదా తిరస్కరించాలి | [విస్తరణల సమీక్ష](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | ప్రస్తుత |
| పాత్ ఉన్న జారీదారు డిస్కవరీ క్రమం (తప్పనిసరిగా), మెటాడేటాలో ఖచ్చితమైన జారీదారు (తప్పనిసరిగా) | [అధీకరణ సర్వర్ డిస్కవరీ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (చేయవచ్చు), రిఫ్రెష్ టోకెన్ ఉందని ఊహించకూడదు (తప్పనిసరిగా చేయకూడదు), రిసోర్స్ మెటాడేటాలో లేదు (చేయకూడదు) | [రిఫ్రెష్ టోకెన్‌లు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| స్టెప్-అప్ స్కోప్‌ల సమ్మేళనాన్ని అభ్యర్థిస్తుంది | [స్టెప్-అప్ అధీకరణ ప్రవాహం](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| అధీకరణ ప్రతిస్పందన `iss` ధృవీకరణ (తప్పనిసరిగా), సాధారణీకరణ లేదు (తప్పనిసరిగా చేయకూడదు) | [అధీకరణ ప్రతిస్పందన ధృవీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| నమోదు క్రమం (చేయాలి), `application_type` (తప్పనిసరిగా), జారీదారుని బట్టి కీలకీకరించిన క్రెడెన్షియల్స్ (తప్పనిసరిగా) | [క్లయింట్ నమోదు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR నిలిపివేయబడింది |
| రిఫ్రెష్ స్కోప్‌ను విస్తరించదు | [RFC 6749 విభాగం 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| మెటాడేటా URLలు, జారీదారు సరిపోలాలి | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) విభాగాలు 3.1, 3.3 | RFC |
| యాక్సెస్ టోకెన్ `typ` `at+jwt` మరియు `iss` మరియు `aud` తనిఖీలు | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) విభాగం 4 | RFC |
| టోకెన్ మార్పిడి, JWT బేరర్ గ్రాంట్ మరియు క్లయింట్ assertions, PKCE, రిసోర్స్ సూచికలు, రక్షిత రిసోర్స్ మెటాడేటా | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### స్పెసిఫికేషన్ కాదు—ప్రయోగశాల ఆచరణ

- ఈ `user_delegation_required` లోపం, అలాగే సేవా టోకెన్‌లతో వినియోగదారు సాధనాలను పిలవలేరనే నియమం
  ఈ ప్రయోగశాల సర్వర్ విధానం.
- IdP సమూహ విధానం, ప్రతి సేవకు అనుమతించిన స్కోప్‌లు, అలాగే
  ను వదిలివేయాలనే అధీకరణ సర్వర్ నిర్ణయం `offline_access` ఫిక్చర్ సెట్టింగ్‌లు.
- రిఫ్రెష్ టోకెన్ తిరస్కరించబడిన తర్వాత అదే స్కోప్‌లతో మళ్లీ అధీకరణ చేయడం సురక్షితమైన
  ఆచరణ; ఇది పై MUST NOT నియమం నుంచి ఉద్భవిస్తుంది. క్లయింట్ తర్వాత ఏమి చేయాలో స్పెసిఫికేషన్
  నిర్దేశించదు.
- వినియోగదారు సబ్జెక్ట్‌తో సరిపోలే క్లయింట్ IDని తిరస్కరించడం, మళ్లీ ఉపయోగించిన
  assertionsను తిరస్కరించడం, assertion గడువును 300 సెకన్లకు పరిమితం చేయడం—ఇవన్నీ భద్రతను బలోపేతం చేసే
  ఎంపికలు.
- `X-Fixture-User` బ్రౌజర్ సెషన్‌కు బదులుగా ఉపయోగించబడుతుంది. నిజమైన అధీకరణ సర్వర్‌లు
  కుకీలు, సైన్-ఇన్ పేజీని ఉపయోగిస్తాయి.

తిరిగి వెళ్లండి: [అధునాతన అంశాలు](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
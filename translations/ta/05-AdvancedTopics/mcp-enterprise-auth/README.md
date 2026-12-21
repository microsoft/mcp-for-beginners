# இந்த டோக்கனை வழங்கியது யார், இது யாருக்காக?

> இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ஒவ்வொரு அணுகல் டோக்கனும் இரண்டு கேள்விகளுக்குப் பதிலளிக்கிறது: இதை வழங்கியது யார், இது யாருக்காக? இதில்
இந்த ஆய்வகத்தில், MCP சேவையகத்துக்கான டோக்கனைப் பெறும் மூன்று வழிகளைப்
உள்ளூர் fixture-களில் பக்கம்பக்கமாகச் செயல்படுத்துகிறீர்கள். பின்னர் ஒவ்வொரு டோக்கனின் வழங்குநர் (`iss`), பொருள்
(`sub`), மற்றும் பார்வையாளர் (`aud`)ஆகியவற்றைப் படித்து, இந்தக் கேள்விகளில் ஏதேனும் ஒன்றுக்குத் தவறாகப் பதிலளிக்கும் டோக்கன்களைச் சேவையகங்கள் நிராகரிப்பதைப்
பார்ப்பீர்கள்.

ஒரு அலுவலகக் கட்டிடத்தை நினைத்துப் பாருங்கள். ஒரு **வருகையாளர் அடையாள அட்டை** என்பது பயனர் சார்பளிப்பு: வரவேற்பறை
ஒரு விருந்தினர் உள்நுழைந்த பிறகு, அவருக்காகவும் ஒரு தளத்திற்காகவும் அதை அச்சிடுகிறது. ஒரு **விநியோக
வாகன அனுமதிச்சீட்டு** என்பது கிளையன்ட் சான்றளிப்புகள்: அது ஒரு வாகனத்தை உள்ளே அனுமதிக்கிறது, ஆனால் அதன் பின்னால் எந்த நபரும் இல்லை; எனவே அது யாருடைய அலுவலகத்தையும் திறக்காது. ஒரு
பணியாளர் அடையாள அட்டை **தலைமை** அலுவலகத்தால் வழங்கப்படுவது Enterprise-Managed Authorization
EMA (தலைமை அலுவலகம்)பணியாளருக்குச் சான்றளித்து, உள்ளூர் வரவேற்பறை அந்தக் கடிதத்தை ஒரு தள அனுமதிச்சீட்டாக மாற்றுகிறது. யாரும்
தலைமை அலுவலகத்தின் கடிதத்தை நேரடியாகக் கதவைத் திறக்கப் பயன்படுத்துவதில்லை.
ஆய்வகத்தில் இரண்டு Stable அங்கீகார விரிவாக்கங்கள், கிளையன்ட்கள் மெட்டாடேட்டாவைக் கண்டறியும் முறையில் ஒரு மாற்றம், மேலும் டோக்கன்கள் தவறாகப் பயன்படுத்தப்படுவதைத் தடுக்கும் சரிபார்ப்புகள் ஆகியவை உள்ளன:

இந்த ஆய்வகத்தில் இரண்டு Stable அங்கீகார விரிவாக்கங்கள், கிளையன்ட்கள் மெட்டாடேட்டாவைக் கண்டறியும் முறையில் ஒரு மாற்றம், மேலும் டோக்கன்கள் தவறாகப் பயன்படுத்தப்படுவதைத் தடுக்கும் சரிபார்ப்புகள் ஆகியவை உள்ளன:
இவை:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [அங்கீகாரச் சேவையகக் கண்டறிதல்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  பாதையைக் கொண்ட வழங்குநர்களுக்கானது (SEP-2351)
- [புதுப்பிப்பு டோக்கன்கள்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  அங்கீகாரச் சேவையகம் வழங்க மறுக்கக்கூடியவை (SEP-2207)
- அங்கீகாரப் பதில் வழங்குநர் சரிபார்ப்புகள்
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), மற்றும் கிளையன்ட்
  சான்றளிப்புகள் ஒவ்வொரு வழங்குநருக்கும் தனித்தனியாக வைக்கப்படுகின்றன

> [!IMPORTANT]
> இங்குள்ள அனைத்தும் கற்பித்தலுக்கான fixture-கள். அடையாள வழங்குநர், அங்கீகாரச்
> சேவையகங்கள், மற்றும் MCP சேவையகங்கள் ஆகியவை, தற்காலிக
> ES256 விசைகள் மற்றும் நிலையான கடிகாரத்தைப் பயன்படுத்தி டோக்கன்களில் கையொப்பமிடும் Python பொருள்கள். கோரிக்கைகள் செயல்முறையை விட்டு வெளியேறுவதில்லை. இந்த
> fixture-களை உற்பத்திச் சூழலில் பயன்படுத்த வேண்டாம். அதற்குப் பதிலாக உங்கள் அடையாள வழங்குநரையும் MCP SDK-யையும் பயன்படுத்துங்கள்.

## கற்றல் நோக்கங்கள்

- மூன்று ஓட்டங்களையும் வரைந்து காட்டுங்கள்: அங்கீகாரக் குறியீடு மற்றும் PKCE-ஐப் பயன்படுத்தும் பயனர் சார்பளிப்பு,
  கணினி-கணினி (M2M) கிளையன்ட் சான்றளிப்புகள் விரிவாக்கத்துடன், மற்றும் EMA
  அடையாளச் சான்றை அணுகல் டோக்கனாகப் பரிமாறுதல்.
- ஒவ்வொரு ஓட்டத்திலும் உள்ள ஒவ்வொரு டோக்கனின் வழங்குநர், பொருள், பார்வையாளர் ஆகியவற்றைக் குறிப்பிடுங்கள்; மேலும்
  ID token, ID-JAG, மற்றும் அணுகல் டோக்கன் ஆகியவற்றுக்கு ஏன் மூன்று
  வெவ்வேறு பார்வையாளர்கள் உள்ளனர் என்பதை விளக்குங்கள்.
- நிறுவன
  அடையாள வழங்குநர் (IdP).
- ஒரு அங்கீகாரச் சேவையகம் ஓர் விரிவாக்கத்தை அறிவிக்காதபோது அதைக் கண்டறிந்து,
  அடிப்படை ஓட்டுக்குத் திரும்புங்கள் அல்லது முறையாகத் தோல்வியடையுங்கள்.
- MCP கோரும் வரிசையில், பாதையைக் கொண்ட வழங்குநருக்கான மெட்டாடேட்டா URL-களை உருவாக்குங்கள்.
- புதுப்பிப்பு டோக்கனை வழங்க மறுக்கும் அங்கீகாரச் சேவையகத்தைக் கையாளுங்கள்;
  கூடுதல் அணுகலைக் கோராமல்.
- மூன்று வழங்குநர் சரிபார்ப்புகளையும் வேறுபடுத்திக் கூறுங்கள்: மெட்டாடேட்டா வழங்குநர், அங்கீகாரப் பதில்
  வழங்குநர், அணுகல் டோக்கன் வழங்குநர்.
- கிளையன்ட் சான்றளிப்புகளை அங்கீகாரச் சேவையக வழங்குநரின் அடிப்படையில் வைத்துப் பதிவு செய்யுங்கள்; மேலும்
  பரிந்துரைக்கப்பட்ட வரிசையில் பதிவு செய்யுங்கள்.

## முன்தேவைகள்

இதிலுள்ள OAuth பகுதிகளைப் [படிக்கவும்: MCP பாதுகாப்பு](../../02-Security/README.md).
[Entra ID பாடமும்](../mcp-security-entra/README.md) மற்றும்
[OAuth 2.0 செயல்விளக்கமும்](../mcp-oauth2-demo/README.md) உண்மையான tenant மற்றும் Spring
அங்கீகாரச் சேவையகத்தைக் காட்டுகின்றன. இந்த ஆய்வகத்துக்கு அவை இரண்டும் தேவையில்லை.

| மொழி | இயக்கச் சூழல் | நிலைப்படுத்தப்பட்ட SDK | வழிமுறைகள் |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python தீர்வு](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | எதுவுமில்லை; TypeScript `6.0.3` உருவாக்கத்திற்குப் | [TypeScript தீர்வு](solution/typescript/README.md) |
| HTTP | எந்த Markdown பார்வையாளரும் | எதுவுமில்லை | [உரையாடல் பதிவுகள்](#run-the-lab) |

கிளவுட் வளங்கள், கணக்குகள், அல்லது பிணைய அணுகல் எதுவும் தேவையில்லை. TypeScript
பதிப்பு அதே உள்ளூர் வழங்குநர்களைப் பயன்படுத்தி அடிப்படை ஒப்பந்தத்தை இயக்குகிறது. அது
ஒவ்வொரு Python சோதனையையும் மீண்டும் செய்யாது; அதன் README-ஐப் பார்க்கவும்.

60 முதல் 90 நிமிடங்கள் வரை திட்டமிடுங்கள்.

## பங்கேற்பாளர்களை அறிந்துகொள்ளுங்கள்

| பங்கேற்பாளர் | அடையாளங்காட்டி | பங்கு |
| --- | --- | --- |
| நிறுவன IdP | `https://idp.example.com` | பயனர்களை உள்நுழையச் செய்து, ID token-களையும் ID-JAG-களையும் வழங்குகிறது |
| MCP அங்கீகாரச் சேவையகம், tenant 1 | `https://auth.example.com/tenant1` | இரண்டு MCP சேவையகங்களுக்குமான அணுகல் டோக்கன்களை வழங்குகிறது. அதன் வழங்குநரில் ஒரு பாதை உள்ளது. |
| MCP அங்கீகாரச் சேவையகம், tenant 2 | `https://auth.example.com/tenant2` | குறிப்புகள் சேவையகம் மாற்றப்படும் போது மட்டுமே பயன்படுத்தப்படுகிறது |
| MCP சேவையகம் A | `https://mcp.example.com/notes` | குறிப்புகள் கருவிகள்: `list_my_notes`, `create_note`, `index_stats` |
| MCP சேவையகம் B | `https://mcp.example.com/reports` | அறிக்கைகள் கருவி: `nightly_summary` |
| பயனர்கள் | `00u-alice` (நிதி), `00u-bob` (விற்பனை) | நிறுவனக் கொள்கை நிதிப் பிரிவுக்கு வாசிப்பு மற்றும் எழுதுதல் அனுமதியையும், விற்பனைப் பிரிவுக்கு வாசிப்பு மட்டும் அனுமதியையும் வழங்குகிறது |

கிளையன்ட்கள் `notes-desktop` (ஒரு பயனர் உள்நுழையும் டெஸ்க்டாப் செயலி),
`notes-agent` (நிறுவன IdP சான்றளிக்கும் ஓர் AI முகவர்)மற்றும் பயனர்கள் இல்லாத இரண்டு சேவைகள்
ஆகியவை: `notes-indexer` மற்றும் `nightly-report-bot`.

## அணுகல் டோக்கனைப் பெறும் மூன்று வழிகள்

### அங்கீகாரக் குறியீடு மற்றும் PKCE வழியிலான பயனர் சார்பளிப்பு

இதுவே அடிப்படை MCP ஓட்டம். ஆலிஸ் ஒரு டெஸ்க்டாப் செயலியைப் பயன்படுத்துகிறார். அந்தச் செயலி, PKCE சவாலுடன் அவரது உலாவியை
MCP அங்கீகாரச் சேவையகத்துக்கு அனுப்புகிறது
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) மற்றும் ஒரு `resource`
அளவுருவை ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) அந்த
MCP சேவையகத்தைக் குறிப்பிடுமாறு அனுப்புகிறது. திரும்ப வரும் அணுகல் டோக்கன் ஆலிஸைப் பற்றியது; அந்த ஒரு
சேவையகத்திற்கானது.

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

எப்போது `create_note` திரும்புகிறது `403 insufficient_scope`எனில், செயலி
[கூடுதல் அனுமதி கோரும் ஓட்டத்தை](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
இயக்கி, முன்பு கோரியவற்றையும் சவால்
குறிப்பிடும் அனுமதிகளையும் சேர்த்துக் கோருகிறது (SEP-2350). இதைப் பார்க்கவும்: [உரையாடல் பதிவு 01](transcripts/01-user-delegation.md).

### கிளையன்ட் சான்றளிப்புகள் விரிவாக்கத்துடன் கணினி-கணினி தொடர்பு

இரவு நேரப் பணிக்கு பயனர் எவரும் இல்லை. கையொப்பமிட்ட கிளையன்ட்
சான்றை ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) பயன்படுத்தி அது தனது சொந்த அடையாளத்தை நிரூபித்து
அதன் `client_credentials` grant-ஐப் பயன்படுத்துகிறது. உலாவியோ ஒப்புதல் திரையோ இல்லை.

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

பார்க்கவும்: [உரையாடல் பதிவு 02](transcripts/02-client-credentials.md). இது மேலும்
`notes-indexer`கிளையன்ட் ரகசியத்துடன் அங்கீகரிக்கும் இரண்டாவது சேவையையும் காட்டுகிறது.

### நிறுவனத்தால் நிர்வகிக்கப்படும் அங்கீகாரம்

ஆலிஸ் ஏற்கெனவே தனது நிறுவனத்தின் IdP வழியாக AI முகவரில் உள்நுழைந்துள்ளார்; எனவே அந்த முகவரிடம் அவரது ID token உள்ளது. அந்த முகவர், அந்த ID token-ஐ
பரிமாறி, IdP-யிடம் ஒரு
அடையாளச் சான்று JWT அங்கீகார Grant-ஐ (ID-JAG) பெறுமாறு கோருகிறது
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). பின்னர் அது
JWT bearer grant-ஐப் பயன்படுத்தி ID-JAG-ஐ MCP அங்கீகாரச் சேவையகத்திடம் சமர்ப்பிக்கிறது. ஆலிஸுக்கு
ஒப்புதல் திரை எதுவும் தெரிவதில்லை; முகவர் என்ன செய்யலாம் என்பதை IdP-யின் கொள்கை தீர்மானிக்கிறது.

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

பார்க்கவும்: [உரையாடல் பதிவு 03](transcripts/03-enterprise-managed-authorization.md). அதன்
கடைசிக் கோரிக்கை ID-JAG-ஐ நேரடியாக MCP சேவையகத்துக்கு அனுப்புகிறது; சேவையகம் அதை நிராகரிக்கிறது.

## ஒவ்வொரு டோக்கனின் வழங்குநரையும் பார்வையாளரையும் படியுங்கள்

### ID-JAG பரிமாற்றத்தில் வழங்குநர்களும் பார்வையாளர்களும்

மூன்று டோக்கன்கள், இரண்டு வழங்குநர்கள், மூன்று பார்வையாளர்கள். ஒவ்வொரு டோக்கனும் அடுத்த
இணைப்பில் மட்டுமே செல்லுபடியாகும். இங்குள்ள பெயர்கள் fixture-இலிருந்து எடுக்கப்பட்ட உண்மையான claim மதிப்புகள்; ஒரு சோதனை
அவற்றை கம்பி வழியாக அனுப்பப்படும் டோக்கன்களுடன் ஒப்பிடுகிறது.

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

- அந்த **ID token-இன்**'பார்வையாளர் SSO கிளையன்ட் (`notes-agent-sso`)ஆகும். அது
  ஆலிஸ் முகவரில் உள்நுழைந்தார் என்பதை நிரூபிக்கிறது. வேறெங்கும் இதனால் பயனில்லை.
- அந்த **ID-JAG-இன்**'பார்வையாளர் MCP அங்கீகாரச் சேவையகத்தின் வழங்குநர். EMA
  விவரக்குறிப்பு, டோக்கன் பரிமாற்றத்தின் `audience` "**MUST** என்பது Resource Authorization Server-இன் வழங்குநர்
  அடையாளங்காட்டியாக இருக்க வேண்டும் என்று கூறுகிறது; மேலும் `resource`அமைக்கப்பட்டிருந்தால்,
  "**MUST** என்பது MCP Server-இன் Resource Identifier ஆக இருக்க வேண்டும்
  ([EMA பிரிவு 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- அந்த **அணுகல் டோக்கனின்**'பார்வையாளர் MCP சேவையகம். அங்கீகாரச் சேவையகம்
  "**MUST**" அதை “இதிலுள்ள `resource` claim
  மூலம் அடையாளம் காணப்படும் MCP Server-க்கு மட்டும்” கட்டுப்படுத்த வேண்டும் (EMA பிரிவு 5.1).

MCP சேவையகம் ஏற்றுக்கொள்வது அதன் சொந்த அங்கீகாரச் சேவையகத்திலிருந்து வரும் `at+jwt` RFC 9068
([டோக்கன்களை மட்டுமே](https://datatracker.ietf.org/doc/html/rfc9068)) ; அவற்றில் பார்வையாளர் அந்தச் சேவையகமாகவே இருக்க வேண்டும். ஆலிஸ் இரண்டிலும் பொருளாக இருந்தாலும், அது ஏன் ID-JAG-ஐ
ஒருபோதும் ஏற்றுக்கொள்வதில்லை என்பதற்கான காரணம் இதுவே.
ஆகும்.

### கிளையன்ட் சான்றளிப்புகள் ஒப்பந்தத்தில் வழங்குநர்களும் பார்வையாளர்களும்

M2M-இல், கிளையன்ட் தனது சொந்தச் சான்றை வழங்குகிறது; பயனர் எவரும் எங்கும் இல்லை.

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

கிளையன்ட் சான்றளிப்புகள் விரிவாக்கம், அந்தச் சான்றின் `iss` மற்றும் `sub` ஆகியவை
கிளையன்ட் ID என்றும், அதன் `aud` என்பது அங்கீகாரச் சேவையகத்தின் வழங்குநர் அடையாளங்காட்டி “
ஒரே மதிப்பாக” இருக்க வேண்டும் என்றும் கூறுகிறது; டோக்கன் முனைய URL அல்ல
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
fixture, டோக்கன் முனையத்துக்கு அனுப்பப்பட்ட சான்றை நிராகரிக்கிறது; மேலும்
மீண்டும் பயன்படுத்தப்படும் சான்றையும் நிராகரிக்கிறது.

### ஆய்வகத்தில் உள்ள ஒவ்வொரு டோக்கனும்

| டோக்கன் | வழங்குநர் (`iss`) | பொருள் (`sub`) | பார்வையாளர் (`aud`) | யாருக்காகச் செயல்படுகிறது | சரிபார்ப்பவர் |
| --- | --- | --- | --- | --- | --- |
| பயனர் சார்பளிப்பு அணுகல் டோக்கன் | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ஆலிஸ், இதன் வழியாக `notes-desktop` | MCP சேவையகம் A |
| கிளையன்ட் சான்று | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | யாருக்காகவும் இல்லை. இது கிளையன்ட்டின் அடையாளத்தை நிரூபிக்கிறது. | MCP அங்கீகாரச் சேவையகம் |
| கிளையன்ட் சான்றளிப்புகள் அணுகல் டோக்கன் | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | சேவை தானே | MCP சேவையகம் B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | முகவரில் உள்நுழையும் ஆலிஸ் | முகவர் |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | ஆலிஸ், இதன் வழியாக `notes-agent` | MCP அங்கீகாரச் சேவையகம் |
| EMA அணுகல் டோக்கன் | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ஆலிஸ், இதன் வழியாக `notes-agent` | MCP சேவையகம் A |

சேவையகம் B-க்கான டோக்கன் சேவையகம் A-வில் நிராகரிக்கப்படும். இரண்டு
சேவையகங்களையும் பார்வையாளர்களாகக் கொண்ட டோக்கன், tenant 2-இலிருந்து வந்த டோக்கன், மூல வழங்குநரைக் குறிப்பிடும் டோக்கன்
`https://auth.example.com`மற்றும் காலாவதியான டோக்கன் ஆகியவையும் நிராகரிக்கப்படும். ஒவ்வொன்றுக்கும்
`401 invalid_token`.

## சேவை அடையாளம் மற்றும் பயனர் சார்பளிப்பு

இரண்டு விரிவாக்கங்களும் உலாவியைத் தவிர்ப்பதால் அவற்றைக் குழப்புவது எளிது. வேறுபாடு என்னவென்றால்,
டோக்கன் யாரைப் பற்றியது என்பதுதான். இங்கே, `notes-indexer` குறிப்புகள் சேவையகத்துக்கு எதிராக கிளையன்ட் சான்றளிப்புகளைப் பயன்படுத்துகிறது;
`notes-agent` அதே குறிப்புகள் சேவையகத்துக்கு எதிராக EMA-ஐப் பயன்படுத்துகிறது.

| கேள்வி | கிளையன்ட் சான்றளிப்புகள் (சேவை அடையாளம்) | நிறுவனத்தால் நிர்வகிக்கப்படும் அங்கீகாரம் (பயனர் சார்பளிப்பு) |
| --- | --- | --- |
| விரிவாக்கம் | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| இதைத் தொடங்குவது யார் | பயனர் யாரும் இல்லாத திட்டமிடப்பட்ட பணி | தான் உள்நுழைந்த AI முகவர் வழியாக ஆலிஸ் |
| அழைப்பவருக்குச் சான்றளிப்பவர் யார் | ரகசியம் அல்லது கையொப்பமிட்ட சான்று மூலம் கிளையன்ட் தானே | ஆலிஸைப் பற்றிய ID-JAG மூலம் நிறுவன IdP |
| MCP அங்கீகாரச் சேவையகத்தில் உள்ள Grant | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| உலாவி வழிமாற்றம் | எதுவுமில்லை | எதுவுமில்லை. முகவர் MCP அங்கீகாரச் சேவையகத்தின் அங்கீகார முனையத்தை ஒருபோதும் அணுகுவதில்லை. |
| அணுகல் டோக்கன் `sub` | `notes-indexer`, கிளையன்ட் | `00u-alice`, பயனர் |
| அணுகல் டோக்கன் `client_id` | `notes-indexer` | `notes-agent` |
| அணுகல் டோக்கன் `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| அனுமதி வரம்புகளை நிர்ணயிப்பவர் யார் | அந்தக் கிளையன்ட்டுக்கான அங்கீகாரச் சேவையகத்தின் அனுமதி (`notes:read`) | பயனரின் குழுவுக்கான IdP கொள்கை, பின்னர் அங்கீகாரச் சேவையகம் |
| `list_my_notes` (ஒரு பயனருக்காகச் செயல்படுகிறது) | 403 `user_delegation_required` | 200, இதற்காகச் செயல்படுகிறது `00u-alice` |
| `index_stats` (சேவை கருவி) | 200, பயனர் இல்லை: சேவை தானாகச் செயல்படுகிறது | 200, சார்பாகச் செயல்படுகிறது `00u-alice` |
| புதுப்பிப்பு டோக்கன் | எதுவுமில்லை. அதே சான்றுகளுடன் புதிய டோக்கனைக் கோரவும். | எதுவுமில்லை. IdP-யிடமிருந்து புதிய ID-JAG-ஐப் பெறவும். |

ஒரு கிளையன்ட் கிரெடென்ஷியல்ஸ் டோக்கனின் மதிப்பு `sub` இதற்குச் சமம் `client_id`. குறிப்புகள் சேவையகம்
அதை “பயனர் இல்லை” எனக் கருதி, ஒரு பயனருக்காகச் செயல்படும் கருவிகளை மறுக்கிறது. இது அந்தச் சேவையகத்தின்
கொள்கை; இந்த ஆய்வகத்தில் இது நீட்டிப்பின் விதி அல்ல. ஒரு சேவை எந்தக்
கருவிகளை அழைக்கலாம் என்பதை உங்கள் சேவையகமே தீர்மானிக்கிறது. பயனரின்
subject-உடன் தற்செயலாகப் பொருந்தும் client ID-ஐ, அந்தப் பயனராகச் செயல்பட ஒருபோதும் அனுமதிக்காதீர்கள்; இந்த ஆய்வகத்தின் authorization server அத்தகைய client-ஐப்
பதிவு செய்ய மறுக்கிறது.

EMA வழியாகவும் கொள்கை அதேபோலச் செயல்படுகிறது. Bob விற்பனைப் பிரிவில் இருப்பதால், IdP அவருக்கு
`notes:read` மட்டுமே வழங்குகிறது. எப்போது `create_note` கோருகிறதோ `notes:write`அப்போது முகவர்
மேம்படுத்த முயல்கிறது; IdP இன்னும் வாசிப்பு மட்டுமே எனக் கூறுகிறது, மேலும் முகவர்
`403 insufficient_scope` மீண்டும் முயல்வதற்குப் பதிலாக அதனுடன் நிறுத்துகிறது.

## நீட்டிப்பைப் பேசி ஒப்பந்தம் செய்யுங்கள்; அது இல்லாதபோது மாற்று வழியைப் பயன்படுத்துங்கள்

நீட்டிப்புகள் விருப்பத் தேர்வானவை: “நீட்டிப்புகள் விருப்பத் தேர்வானவை; இயல்பாக ஒருபோதும் செயல்பாட்டில் இருக்காது”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
ஒவ்வொரு தரப்பும் தாங்கள் எதை ஆதரிக்கின்றன என்று தெரிவிக்கின்றன:

- ஒவ்வொரு கோரிக்கையின்
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`இலும் கிளையன்ட் அந்த நீட்டிப்பைப் பட்டியலிடுகிறது. இந்த
  உரையாடல் பதிவுகள் அதை ஒவ்வொரு `tools/call`.
- லும் காட்டுகின்றன. EMA-க்காக, கிளையன்ட் MCP authorization server-இன் metadata-வில்
  `urn:ietf:params:oauth:grant-profile:id-jag` ஐ
  `authorization_grant_profiles_supported` (EMA பிரிவு 6)லும், IdP-யின்
  metadata-வில் `urn:ietf:params:oauth:token-type:id-jag` ஐயும் சரிபார்க்கிறது
  `identity_chaining_requested_token_types_supported`.
- கிளையன்ட் கிரெடென்ஷியல்களுக்காக, authorization server `client_credentials`
  ஐ `grant_types_supported`இல் பட்டியலிடுகிறது. MCP சேவையகமும் இந்த நீட்டிப்பைத் தனது
  திறன்களில் `server/discover` விளம்பரப்படுத்தலாம்; நீட்டிப்பு இதை விருப்பமானது, ஆனால்
  பரிந்துரைக்கப்படுவது என்று அழைக்கிறது.

ஒரு தரப்பு நீட்டிப்பை ஆதரிக்காதபோது, “ஆதரிக்கும் தரப்பு
மைய நெறிமுறை நடத்தைக்கு மாற்றாகச் செயல்பட வேண்டும் அல்லது நீட்டிப்பு கட்டாயமானதாக இருந்தால்
பொருத்தமான பிழையுடன் கோரிக்கையை மறுக்க வேண்டும்”
([மாற்று வழியில் சீராகச் செயல்படுதல்](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
இந்த ஆய்வகம் இரு முடிவுகளையும் சோதிக்கிறது:

| நிலைமை | கிளையன்ட் என்ன செய்கிறது | அணுகல் வழங்கப்பட்டது |
| --- | --- | --- |
| Authorization server ID-JAG சுயவிவரத்தை விளம்பரப்படுத்தவில்லை; முகவரிடம் மாற்று வழி உள்ளது | மைய authorization code flow-ஐப் பயன்படுத்துகிறது. அது IdP-ஐ ஒருபோதும் அழைப்பதில்லை. | அதே `notes:read` அது கேட்டிருக்கும் |
| அதே நிலை, ஆனால் முகவருக்கு EMA தேவை | எழுப்புகிறது `ExtensionUnavailable` எந்த டோக்கன் கோரிக்கையையும் அனுப்புவதற்கு முன் | எதுவுமில்லை |
| Authorization server ஆதரிக்கவில்லை `client_credentials` | எழுப்புகிறது `ExtensionUnavailable`. சான்றுகள் எதுவும் அனுப்பப்படுவதில்லை. | எதுவுமில்லை |
| MCP சேவையகம் கிளையன்ட் கிரெடென்ஷியல்ஸ் நீட்டிப்பை விளம்பரப்படுத்தவில்லை | இன்னும் செயல்படுகிறது: authorization server metadata தான் தீர்மானிக்கிறது | `reports:read` மட்டும் |

மாற்று வழியைப் பயன்படுத்துவது என்பது ஒருபோதும் கூடுதலாகக் கோருவது என்று பொருளல்ல. மாற்று வழியைப் பயன்படுத்தும் கிளையன்ட், MCP சேவையகம் குறிப்பிட்ட
scopes-ஐயே கோருகிறது; நீட்டிப்பு அனுமதித்திருக்கக்கூடிய வேறு எதையும் அல்ல. பார்க்கவும்
[உரையாடல் பதிவு 04](transcripts/04-extension-not-advertised.md).

## பாதை கொண்ட issuer-இன் metadata-ஐக் கண்டறிதல்

Tenant 1-இன் issuer-இல் ஒரு பாதை உள்ளது: `https://auth.example.com/tenant1`. இதை URL-இல் சேர்க்க இரண்டு
வழிகள் உள்ளன; ஒரு `/.well-known/` பெயரை அப்படிப்பட்ட URL-இல் சேர்க்கலாம்:

- **பாதைச் செருகல்** well-known பெயரை host-க்கும் பாதைக்கும் இடையில் வைக்கிறது.
- **பாதைச் சேர்த்தல்** well-known பெயரைப் பாதைக்குப் பிறகு சேர்க்கிறது.

பாதைக் கூறுகளைக் கொண்ட issuer URL-களுக்கு, “கிளையன்ட்கள் **கட்டாயம்** பின்வரும் முன்னுரிமை வரிசையில் endpoint-களை
முயற்சிக்க வேண்டும்”
([Authorization server கண்டறிதல்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. பாதைச் செருகலுடன் கூடிய OAuth 2.0 authorization server metadata:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. பாதைச் செருகலுடன் கூடிய OpenID Connect கண்டறிதல்:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. பாதைச் சேர்த்தலுடன் கூடிய OpenID Connect கண்டறிதல்:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP போன்ற பாதையற்ற issuer-க்கு, கிளையன்ட் முதலில்
`/.well-known/oauth-authorization-server` முயற்சித்து, அதன் பிறகு
`/.well-known/openid-configuration` மூலப் பாதையில் முயற்சிக்கிறது.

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

இந்த fixture, மூன்று URL-களில் எதிலும் tenant 1-இன் metadata-ஐ வழங்க முடியும். மேலும் அது
issuer என்று குறிப்பிடும் ஒரு போலி metadata-வையும் host-இன் மூலப் பாதையில் வழங்குகிறது `https://auth.example.com`
மேலும் ஒரு `notes:admin` scope-ஐ வழங்குகிறது. கிளையன்ட் முதலில் கிடைக்கும் `200`இடத்திலேயே நிற்கிறது; ஒருபோதும்
மூல URL-ஐக் கோருவதில்லை; அதன் `issuer` சரியாக
கண்டறிந்த issuer-உடன் பொருந்தாத எந்த ஆவணத்தையும் ஏற்க மறுக்கிறது. issuer-கள் வேறுபட்டால்,
“கிளையன்ட் **கட்டாயம் கூடாது** அந்த metadata-ஐப் பயன்படுத்த” வேண்டும் என்று விவரக்குறிப்பு கூறுகிறது. MCP Python SDK-யும் அதே
பட்டியலை உருவாக்குகிறது; ஒரு சோதனை இரண்டையும் ஒப்பிடுகிறது. பார்க்கவும்
[உரையாடல் பதிவு 05](transcripts/05-pathful-issuer-discovery.md), இதில் முதல் இரண்டு
URL-கள் பதிலளிக்கின்றன `404`.

## புதுப்பிப்பு டோக்கனை நம்பியிருக்க வேண்டாம்

இந்த [புதுப்பிப்பு டோக்கன் விதிகள்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) கிளையன்ட்களுக்கு அனுமதி அளிக்கின்றன; உறுதி அளிப்பதில்லை. ஒரு கிளையன்ட் "**அனுமதிக்கப்படலாம்** சேர்க்க
`offline_access` ஐ `scope` அளவுருவில்”, authorization server அவற்றைப் பட்டியலிட்டிருந்தால்
இல் `scopes_supported`; மேலும் அது "**கட்டாயம் கூடாது** புதுப்பிப்பு டோக்கன்கள் வழங்கப்படும் என்று
கருத; AS-க்கே முடிவெடுக்கும் உரிமை உண்டு”. MCP சேவையகங்கள் "**பரிந்துரைக்கப்படுவதில்லை**" பட்டியலிடுவது
`offline_access` தங்களின் பாதுகாக்கப்பட்ட resource metadata-வில்.

Tenant 1 பட்டியலிடுகிறது `offline_access` மற்றும் `refresh_token` grant-ஐ; ஆனால் இந்த
சூழலில் அது டோக்கன் வழங்க மறுக்கிறது. அது `notes:read` ஐ வழங்கி,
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

அதை நீக்குகிறது. கிளையன்ட் கூடுதல் scopes-உடன் மீண்டும் முயல்வதில்லை; மேலும் தன்னிடம் இல்லாத புதுப்பிப்பு
டோக்கனைக் கொண்டு கோரிக்கையும் அனுப்புவதில்லை. அணுகல் டோக்கன் காலாவதியானதும், முதலில் கோரிய அதே scopes-உடன் மீண்டும் authorization செய்கிறது. பார்க்கவும்
உரையாடல் பதிவு 06
[உரையாடல் பதிவு 06](transcripts/06-refresh-token-declined.md).

ஆய்வகம் முழுவதிலும் இரண்டு தொடர்புடைய விதிகள் பொருந்துகின்றன:

- புதுப்பிப்பு ஒருபோதும் scope-ஐ விரிவுபடுத்தாது. தொடக்கத்தில் வழங்கப்பட்டதைவிட அதிகமாகக் கோரும் புதுப்பிப்பு கோரிக்கைக்கு
  பதில் `invalid_scope`
  ([RFC 6749 பிரிவு 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  புதுப்பிப்பு டோக்கன் வேறு resource-க்கு மாற முடியாது; மேலும் சுழற்சியில் மாற்றப்படும் ஒவ்வொரு புதுப்பிப்பு
  டோக்கனும் ஒருமுறை மட்டுமே செயல்படும். அதிக scope எப்போதும் பயனரிடம் மீண்டும் கேட்பதையே குறிக்கும்.
- EMA அணுகல் டோக்கன்களுடன் புதுப்பிப்பு டோக்கன் வழங்கப்படுவதில்லை. Authorization server
  ID-JAG-க்காக “புதுப்பிப்பு டோக்கனைத் திருப்பி வழங்கக் கூடாது”; அணுகல் டோக்கன் காலாவதியானதும் கிளையன்ட் புதிய
  ID-JAG-ஐப் பெறுகிறது
  ([ID-JAG பிரிவு 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## மூன்று வேறுபட்ட issuer-களைச் சரிபார்த்தல்

“Issuer” என்பது மூன்று தனித்தனி சரிபார்ப்புகளில் வருகிறது; ஒவ்வொன்றும் வேறுவிதமான
தாக்குதலைத் தடுக்கிறது:

| சரிபார்ப்பு | ஒப்பிடுவது | இதனுடன் | விதி | பொருந்தாவிட்டால் |
| --- | --- | --- | --- | --- |
| Metadata issuer | `issuer` metadata ஆவணத்தில் உள்ளதை | நீங்கள் URL-ஐ உருவாக்கப் பயன்படுத்திய issuer | [RFC 8414 பிரிவு 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | metadata-ஐப் பயன்படுத்தாதீர்கள் |
| Authorization response issuer | `iss` உங்கள் பயன்பாட்டுக்குத் திரும்பும் redirect-இல் உள்ளதை | பயனரை நீங்கள் அனுப்பிய issuer | [RFC 9207 பிரிவு 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | குறியீட்டை redeem செய்யாதீர்கள்; பிழையையும் காட்டாதீர்கள் |
| அணுகல் டோக்கன் issuer | `iss` டோக்கனில் உள்ள claim-ஐ | MCP சேவையகத்தின் சொந்த authorization server | [RFC 9068 பிரிவு 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

இரண்டாவது சரிபார்ப்பு குழப்பத் தாக்குதலைத் தடுக்கிறது; இதில் தீங்கிழைக்கும் authorization server
உங்கள் பயன்பாட்டை ஏமாற்றி, மற்றொரு சேவையகத்தின் குறியீட்டை அதற்கு அனுப்பச் செய்கிறது. MCP கிளையன்ட்கள் "**கட்டாயம்**
அனுப்புவதற்கு முன் RFC9207 பிரிவு 2.4-இல் உள்ள சரிபார்ப்பைப்
பயன்படுத்த வேண்டும்”; மேலும் அவை எளிய சரம் ஒப்பீட்டைப் பயன்படுத்தி ஒப்பிடுகின்றன; எழுத்து வகையை மாற்றுவதோ பின்னொட்டு சாய்வுக்கோட்டை இயல்பாக்குவதோ இல்லை
என்பதைச் சரிபார்க்கின்றன
([Authorization response சரிபார்ப்பு](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` பதிலில் உள்ளது | கிளையன்ட் நடவடிக்கை |
| --- | --- | --- |
| `true` | உள்ளது | பதிவுசெய்த issuer-உடன் ஒப்பிடு |
| `true` | இல்லை | பதிலை நிராகரி |
| `false` அல்லது இல்லை | உள்ளது | பதிவுசெய்த issuer-உடன் ஒப்பிடு |
| `false` அல்லது இல்லை | இல்லை | தொடர்க |

ஆய்வகத்தின் சோதனைகள், அந்த அட்டவணையின் ஒவ்வொரு வரியையும் MCP Python SDK-க்கு எதிராக இயக்குகின்றன; அதன்
`validate_authorization_response_iss`ஐயும் சரிபார்க்கின்றன
பொருந்தாமை ஏற்பட்டால், எந்த டோக்கன் கோரிக்கையும் அனுப்பப்படுவதற்கு முன்பே கிளையன்ட் நிறுத்தப்படுகிறதா என்று. இதில் உள்ள TypeScript எடுத்துக்காட்டு
[MCP பாதுகாப்பு](../../02-Security/samples/cimd-dcr-auth/README.md) இதிலும் அதே
சரிபார்ப்புகளைக் கொண்டுள்ளது
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“issuer பொருந்தாவிட்டால், டோக்கன் பரிமாற்றத்திற்கு முன்பே நிறுத்த வேண்டும்”.

> [!WARNING]
> டோக்கனின் subject, அதை யார் வெளியிட்டார் என்பதை உங்களுக்குச் சொல்லாது. ID-JAG மற்றும் அணுகல்
> டோக்கன் இரண்டும் `00u-alice`ஐக் குறிக்கின்றன. எப்போதும் சரிபார்க்கவும் `iss`, `aud`ஐயும் `typ`
> ஒன்றாக; நீங்கள் கட்டமைத்த issuer-களை மட்டுமே நம்பவும்.

## ஒவ்வொரு authorization server-க்கும் ஒருமுறை பதிவு செய்யவும்

ஒவ்வொரு விருப்பத்தையும் ஆதரிக்கும் கிளையன்ட்கள் "**பரிந்துரைக்கப்படுகின்றனர்**" இந்த வரிசையில் பதிவு செய்ய:
([கிளையன்ட் பதிவு](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. அந்த authorization server-க்கான முன்பதிவு செய்யப்பட்ட கிளையன்ட் தகவல்.
2. ஒரு Client ID Metadata Document (CIMD)authorization server அமைத்திருந்தால்
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR); இது நீக்கப்படுவதாக அறிவிக்கப்பட்டது, இருப்பினும்
   பின்தங்கிய இணக்கத்தன்மைக்காகத் தக்கவைக்கப்பட்டுள்ளது.
4. பயனரிடம் கேளுங்கள்.

சான்றுகள், அவற்றை வழங்கிய authorization server-க்குச் சொந்தமானவை. கிளையன்ட்கள்
"**கட்டாயம்** அந்தச் சான்றுகளை அவற்றை வழங்கிய குறிப்பிட்ட authorization server-உடன் இணைக்க வேண்டும்
அந்த authorization server-இன் `issuer` அடையாளத்தைக் கொண்டு”, மேலும்
"**கட்டாயம் கூடாது** வேறொரு authorization server-இலிருந்து பெற்ற கிளையன்ட் சான்றுகளை மீண்டும் பயன்படுத்த”
(அதே பக்கம், Authorization Server Binding).

இல் [உரையாடல் பதிவு 07](transcripts/07-client-registration.md)குறிப்புகள் சேவையகம்
tenant 1-இலிருந்து tenant 2-க்கு மாறுகிறது. மூன்று desktop கிளையன்ட்களிடமும் tenant 1 வழங்கிய `notes-desktop`,
சான்றுகள் உள்ளன; எனவே அவற்றில் எதுவும் அவற்றை tenant 2-க்கு அனுப்புவதில்லை:

- CIMD கிளையன்ட் அதன் HTTPS client ID-ஐப் பயன்படுத்துகிறது; இது CIMD-ஐ ஆதரிக்கும் எந்த authorization server-இலும் செயல்படும். அது பதிவு endpoint-ஐ ஒருபோதும் அழைப்பதில்லை.
  ஒரு DCR கிளையன்ட்
- ஐ விடுபடுத்தினால் நிராகரிக்கப்படுகிறது; ஏனெனில் OIDC `application_type` அதை
  எனக் கருதுகிறது; மேலும் ஒரு `web` பயன்பாட்டால் loopback redirect URI-ஐப் பயன்படுத்த முடியாது. DCR `web` கிளையன்ட்கள்
  கட்டாயம் "**பொருத்தமான** ஒன்றைக் குறிப்பிட வேண்டும் `application_type`".
- ஐ அனுப்பும் DCR கிளையன்ட் `application_type: "native"` வெற்றிபெற்று, புதிய
  client ID-ஐ tenant 2-இன் issuer-இன் கீழ் சேமிக்கிறது.

DCR வழியாகவும் சேவை அடையாளத்தை உருவாக்க முடியாது. இந்த
ஆய்வகத்தின் authorization server, பொதுக் கிளையன்ட்களை மட்டுமே `authorization_code` மற்றும்
`refresh_token` grant-களுடன் பதிவு செய்கிறது; மேலும் CIMD ஆவணம் தனக்குத்தானே
`client_credentials`.

## சேவையகம் சரிபார்க்கக்கூடிய கோரிக்கை metadata-ஐ அனுப்புதல்

உரையாடல் பதிவுகளில் உள்ள ஒவ்வொரு MCP கோரிக்கையிலும் `Mcp-Method` மற்றும் `Mcp-Name`
தலைப்புகள் JSON-RPC உடலுடன் சேர்ந்து உள்ளன
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Fixture MCP சேவையகம் டோக்கனைச் சரிபார்த்த பிறகு, அதன் தலைப்புகள் உடலுடன்
ஒத்துப்போகாத கோரிக்கையை HTTP `400` மற்றும் JSON-RPC பிழையுடன் நிராகரிக்கிறது `-32020`, எந்த
கருவியையும் இயக்குவதற்கு முன். அந்த
கிளையன்ட்டும் தனது நெறிமுறைப் பதிப்பையும் கிளையன்ட் தகவலையும் `_meta` ஒவ்வொரு
கோரிக்கையிலும் அனுப்புகிறது; ஏனெனில் அவற்றை நினைவில் வைத்திருக்கும் அமர்வு எதுவும் இல்லை.

## ஆய்வகத்தை இயக்குங்கள்

அமைப்பதற்கான வழிமுறைகளைப் பின்பற்றவும்: [Python தீர்வு](solution/python/README.md) பிறகு
இலிருந்து செயல்விளக்கத்தை இயக்கவும் `solution/python`:

```powershell
python -W error demo.py
```

செயல்விளக்கம் எட்டு காட்சிகளை இயக்கி, ஒரு JSON அறிக்கையை அச்சிடுகிறது. சமர்ப்பிக்கப்பட்ட HTTP
உரையாடல் பதிவுகள், அதே கோரிக்கைகள் கம்பி வழியாகச் செல்வதைக் காட்டுகின்றன:

| உரையாடல் பதிவு | எதைக் கவனிக்க வேண்டும் |
| --- | --- |
| [01 பயனர் சார்பாகச் செயல்படுதல்](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` redirect-இல், மேம்படுத்துதல் `notes:read notes:write` |
| [02 கிளையன்ட் கிரெடென்ஷியல்ஸ்](transcripts/02-client-credentials.md) | கிளையன்ட் assertion, `sub` சமம் `client_id`, `403 user_delegation_required` |
| [03 நிறுவனத்தால் நிர்வகிக்கப்படும் authorization](transcripts/03-enterprise-managed-authorization.md) | டோக்கன் பரிமாற்றம் `audience`, JWT bearer grant, MCP சேவையகம் ID-JAG-ஐ நிராகரிக்கிறது |
| [04 நீட்டிப்பு விளம்பரப்படுத்தப்படவில்லை](transcripts/04-extension-not-advertised.md) | IdP கோரிக்கை இல்லை; authorization code flow-க்கு மாற்று வழி |
| [05 பாதை கொண்ட issuer கண்டறிதல்](transcripts/05-pathful-issuer-discovery.md) | இரண்டு `404` பதில்கள்; பின்னர் மூன்றாவது URL-இல் metadata |
| [06 புதுப்பிப்பு டோக்கன் நிராகரிக்கப்பட்டது](transcripts/06-refresh-token-declined.md) | `offline_access` கோரப்பட்டது, `notes:read` வழங்கப்பட்டது, மீள்-அங்கீகாரம் |
| [07 கிளையன்ட் பதிவு](transcripts/07-client-registration.md) | CIMD, நிராகரிக்கப்பட்ட DCR கோரிக்கை, பின்னர் `application_type` `native` |

### எதிர்பார்க்கப்படும் வெளியீடு

அறிக்கை இங்கே சுருக்கப்பட்டுள்ளது: சில விசைகள் விடப்பட்டுள்ளன; காட்டப்படும் ஒவ்வொரு மதிப்பும்
டெமோவுடன் சரியாகப் பொருந்துகிறது. இந்தத் தொகுதியை இதனுடன் ஒப்பிட்டுச் சரிபார்க்க ஒரு சோதனை உள்ளது `demo.py`.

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

## நடத்தையைச் சரிபார்க்கவும்

இதிலிருந்து `solution/python`, இயக்கவும்:

```powershell
python -W error -m pytest -q
```

33 சோதனைகள் வெற்றிபெறும் என எதிர்பார்க்கவும். ஒவ்வொரு சோதனையும் கோரிக்கையைப் படிக்கும் தணிக்கையுடன் முடிவடைகிறது
பதிவு, வழங்கப்பட்ட அல்லது ஏற்கப்பட்ட ஒவ்வொரு டோக்கனையும் சரிபார்த்து, அதை இதனுடன் ஒப்பிடுகிறது
உள்ளமைவிலிருந்து எடுக்கப்பட்ட வரம்புகள்: ஒவ்வொரு MCP சேவையகமும் வரையறுக்கும் ஸ்கோப்புகள், ஒவ்வொரு
சேவையின் அனுமதி, ஒவ்வொரு குழுவின் IdP கொள்கை. புதுப்பித்தலும் அது வந்த
அனுமதியுடன் ஒப்பிட்டுச் சரிபார்க்கப்படுகிறது. ஆகவே, எந்தப் பாய்வும் மறைமுகமாக அணுகலை
விரிவுபடுத்தினாலும் எந்தச் சோதனையும் வெற்றிபெற முடியாது; மேலும், ஒவ்வொரு விரிவாக்கத்தையும் தணிக்கை கண்டறிவதை ஒரு மெட்டா-சோதனை நிரூபிக்கிறது.

| அளவுகோல் | சோதனை |
| --- | --- |
| ID-JAG பரிமாற்ற வரைபடத்தில் உள்ள வழங்குநர்களும் இலக்கு பார்வையாளர்களும் உண்மையான டோக்கன்களுடன் பொருந்துகின்றன | `test_c1_id_jag_exchange_issuers_and_audiences` |
| கிளையன்ட் நற்சான்றிதழ் ஒப்பந்த வரைபடத்தில் உள்ள வழங்குநர்களும் இலக்கு பார்வையாளர்களும் உண்மையான டோக்கன்களுடன் பொருந்துகின்றன | `test_c1_client_credentials_contract_issuers_and_audiences` |
| சேவை அடையாளம் மற்றும் பயனர் ஒப்படைப்பு அட்டவணை சோதனைத் தரவுகளுடன் பொருந்துகிறது | `test_c2_service_identity_versus_user_delegation_table` |
| உள்ளக மெட்டாடேட்டா மட்டுமே; சாக்கெட்டுகள் முடக்கப்பட்டுள்ளன | `test_c3_all_metadata_comes_from_local_fixtures` |
| பாதையைக் கொண்ட வழங்குநர்: SEP-2351 வரிசைப்படி முதலில் சேர்த்தல், பின்னர் பின்னொட்டாக இணைத்தல் | `test_c4_pathful_issuer_insertion_then_appending_order` |
| அங்கீகாரச் சேவையகம் புதுப்பிப்பு டோக்கனை நிராகரிக்கிறது; கிளையன்ட் அதே ஸ்கோப்புகளுடன் மீண்டும் அங்கீகரிக்கிறது | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE உடனான பயனர் ஒப்படைப்பு மற்றும் `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| மூன்று தனித்துவமான இலக்கு பார்வையாளர்கள்; MCP சேவையகம் ஒருபோதும் ID-JAG-ஐ ஏற்காது | `test_c1_id_jag_exchange_issuers_and_audiences` |
| தவறான இலக்கு பார்வையாளரைக் கொண்ட டோக்கன் நிராகரிக்கப்படுகிறது | `test_wrong_audience_token_rejected` |
| EMA விளம்பரப்படுத்தப்படாதபோது மாற்று வழியைப் பயன்படுத்துதல் | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| கிளையன்ட் நற்சான்றிதழ்கள் ஆதரிக்கப்படவில்லை | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` பொருத்தமின்மை டோக்கன் கோரிக்கைக்கு முன்பே நிராகரிக்கப்படுகிறது | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| மூன்று வழங்குநர் சரிபார்ப்புகளும் தனித்துவமானவை | `test_three_issuer_checks_are_distinct` |
| புதுப்பித்தல் ஸ்கோப்பை ஒருபோதும் விரிவாக்காது | `test_refresh_never_broadens_scope` |
| EMA, புதுப்பிப்பு டோக்கனுக்குப் பதிலாகப் புதிய ID-JAG மூலம் புதுப்பிக்கிறது | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| தவறான ID-JAG-களை அங்கீகாரச் சேவையகம் நிராகரிக்கிறது: தவறான `aud`, `resource`, `client_id`, `typ`, அல்லது கையொப்பமிடும் விசை, காலாவதியானது, பொருள் இல்லை, அல்லது ID-JAG-இன் ஸ்கோப்பை மீறுவது | `test_as_rejects_id_jag_claim_violations` |
| டோக்கன் பரிமாற்றத்தின்போது IdP குழுக் கொள்கையையும் இலக்கு பார்வையாளர் விதிகளையும் செயல்படுத்துகிறது | `test_idp_enforces_policy_on_token_exchange` |
| கிளையன்ட் நற்சான்றிதழ்கள் ஒவ்வொரு சேவையின் அனுமதி வரம்புக்குள்ளும் இருக்கின்றன | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| இரண்டு டோக்கன் முடிவுப்புள்ளிகளும் பல கிளையன்ட் அங்கீகார முறைகளை HTTP 400 பிழையுடன் நிராகரிக்கின்றன `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` மற்றும் `Mcp-Name` உடலுடன் பொருந்த வேண்டும் | `test_mcp_request_headers_must_match_body` |
| வழங்குநரின் அடிப்படையில் விசைப்படுத்தப்பட்ட நற்சான்றிதழ்கள் | `test_credentials_keyed_by_issuer_after_server_moves` |
| பதிவு வரிசை, CIMD, மற்றும் DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK வழங்குநர்கள் சோதனைத் தரவுகளுடன் செயல்படுகின்றனர் | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| விரிவாக்கத்தைத் தணிக்கை கண்டறிகிறது | `test_audit_detects_each_kind_of_broadening` |
| உரையாடல் பதிவுகளும் இந்த README-யும் சோதனைத் தரவுகளுடன் பொருந்துகின்றன | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

இந்த [TypeScript போர்ட்](solution/typescript/README.md) சோதனைகளை இதைப் பயன்படுத்தி இயக்குகிறது
அதே தணிக்கை. இதிலிருந்து `solution/typescript`, இயக்கவும் `npm ci`, `npm run build`, மேலும்
`npm test`இவை மூன்று இலக்கு பார்வையாளர்கள், தவறான இலக்கு பார்வையாளர் நிராகரிப்பு,
மாற்று வழியும் அதன் முறையான தோல்வியும், RFC 9207-இன் `iss` பொருத்தமின்மை, நிராகரிக்கப்பட்ட
புதுப்பிப்பு டோக்கன், பாதையைக் கொண்ட கண்டறிதல், மற்றும் வழங்குநரின் அடிப்படையில் விசைப்படுத்தப்பட்ட நற்சான்றிதழ்கள் ஆகியவற்றை உள்ளடக்குகின்றன.

## உண்மையான டெனன்ட்டில் முயற்சிக்கவும்

உண்மையான அடையாள வழங்குநரைக் கொண்டு இந்த ஆய்வகத்தை மீண்டும் நடத்த, அது வெளியிட்டுள்ள
மெட்டாடேட்டாவை முதலில் சரிபார்க்கவும். இதில் தேடவும் `authorization_grant_profiles_supported` MCP-இல் உள்ள
அங்கீகாரச் சேவையகத்திலும் `identity_chaining_requested_token_types_supported`
IdP-இல் உள்ளவற்றையும். இவற்றில் ஏதேனும் ஒன்று இல்லையெனில், அந்த வழங்குநர் EMA-ஐ ஆதரிக்கவில்லை; உங்கள்
கிளையன்ட் உரையாடல் பதிவு 04-இல் காட்டியபடி மாற்று வழியைப் பயன்படுத்த வேண்டும். பின்னர் டிகோடு செய்யப்பட்ட டோக்கன்களை ஒப்பிடவும்
இதிலுள்ள அட்டவணையுடன் [ஆய்வகத்தில் உள்ள ஒவ்வொரு டோக்கனும்](#every-token-in-the-lab).

> [!NOTE]
> இந்த ஆய்வகம் Microsoft Entra ID, Okta அல்லது வேறு எந்த
> ஹோஸ்ட் செய்யப்பட்ட IdP-யுடனும் இயக்கப்படவில்லை. ஒரு குறிப்பிட்ட வழங்குநர் ID-JAG-களை வழங்குகிறதா, அவற்றில் என்ன கூற்றுகள் இடம்பெறுகின்றன என்பது
> **சரிபார்க்கப்படவில்லை** இங்கே. இந்த [Entra ID பாடம்](../mcp-security-entra/README.md)
> உண்மையான டெனன்ட்டைப் பயன்படுத்தி செயல்படும் பயனர் ஒப்படைப்பு அமைப்பைக் காட்டுகிறது.

## இந்த ஆய்வகம் எதைச் சரிபார்க்கவில்லை

இவை சோதனைகளில் இயக்கப்படாதவை; ஒவ்வொன்றும் இவ்வாறு குறிக்கப்பட்டுள்ளது **சரிபார்க்கப்படவில்லை**:

- Microsoft Entra ID மற்றும் Okta உட்பட, உண்மையான அடையாள வழங்குநர்களின் நடத்தை.
- உண்மையான நெட்வொர்க்கிங் மற்றும் TLS. எல்லா கோரிக்கைகளும் செயல்முறைக்குள் செயல்பாட்டு அழைப்புகளாகும்.
- TypeScript போர்ட் மீண்டும் செய்யாத Python ஆய்வகத்தின் சில பகுதிகள், உதாரணமாக
  SDK வழங்குநர் சோதனைகள் மற்றும் CIMD, DCR பதிவு. அவற்றை அதன் README பட்டியலிடுகிறது.
- இந்த README-யின் Markdown லின்டிங் மற்றும் Mermaid ரெண்டரிங்.
- முழுமையான MCP சேவையக இணக்கத்தன்மை. சோதனைத் தரவுச் சேவையகம் `tools/call` மட்டுமே பதிலளிக்கிறது.
  அதன் capabilities பொருள், ஒரு `server/discover` முடிவு கொண்டிருக்கும் பொருளைப் போன்றது,
  ஆனால் அது `server/discover` முறையை வழங்குவதில்லை.
- டோக்கன் பரிமாற்றத்திற்கான பொருளாக SAML உறுதிப்படுத்தல்களோ IdP புதுப்பிப்பு டோக்கன்களோ பயன்படுத்தப்படுவதில்லை.
- உற்பத்தி நிலை விசை மேலாண்மை. தொடக்கத்தில் சோதனைத் தரவுகள் தற்காலிக விசைகளை உருவாக்குகின்றன.

## இது மற்ற பாடங்களுடன் எவ்வாறு தொடர்புடையது

- [MCP பாதுகாப்பு](../../02-Security/README.md) MCP-க்கான OAuth-ஐ அறிமுகப்படுத்துகிறது; அதில்
  TypeScript CIMD மற்றும் DCR மாதிரி உள்ளது.
- [Entra ID](../mcp-security-entra/README.md) பயனர் ஒப்படைப்புக்காகப் பொதுவான Entra அணுகல்
  டோக்கன்களை வழங்குகிறது. அதில் ID-JAG பரிமாற்றம் காட்டப்படவில்லை.
- [OAuth 2.0 டெமோ](../mcp-oauth2-demo/README.md) Spring அங்கீகாரச்
  சேவையகத்தை இயக்குகிறது; அதில் `client_credentials`உள்ளது. இது கிளையன்ட் நற்சான்றிதழ்
  விரிவாக்கத்தின் ஒப்பந்தம், எடுத்துக்காட்டாக கிளையன்ட் உறுதிப்படுத்தல் இலக்கு பார்வையாளர், அறிமுகப்படுத்தப்படுவதற்கு முந்தையது.

## மூலத் தகவல்களின் ஆதாரம்

கீழே உள்ள வெளியிடப்பட்ட பக்கங்களுடன் 2026-12-03 அன்று சரிபார்க்கப்பட்டது. இரண்டு அங்கீகார
விரிவாக்கங்களும் இவ்வாறு பட்டியலிடப்பட்டுள்ளன: **நிலையானது** இல்
[விரிவாக்கங்களின் கண்ணோட்டம்](https://modelcontextprotocol.io/extensions/overview).

### நியம ஆதாரங்கள்

| தலைப்பு | ஆதாரம் | நிலை |
| --- | --- | --- |
| EMA: டோக்கன் பரிமாற்றம் `audience` மற்றும் `resource` (கட்டாயம்), அணுகல் டோக்கன் இலக்கு பார்வையாளர் (கட்டாயம்), இதன் வழியாகக் கண்டறிதல் `authorization_grant_profiles_supported` | [EMA கண்ணோட்டம்](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA விவரக்குறிப்பு 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) பிரிவுகள் 4, 5.1, 6 | SEP-990, நிலையானது |
| ID-JAG வடிவம், `typ` `oauth-id-jag+jwt`, புதுப்பிப்பு டோக்கன் இல்லை (செய்யக்கூடாது), IdP மெட்டாடேட்டா | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) பிரிவுகள் 4.4.1, 4.4.3, 7 | IETF இணைய வரைவு |
| கிளையன்ட் நற்சான்றிதழ்கள்: உறுதிப்படுத்தல் `iss`, `sub`, மற்றும் `aud` (வழங்குநர் மட்டும்), கிளையன்ட் திறன் `_meta`இல்; சேவையகத்தின் விருப்ப விளம்பரப்படுத்தல் | [OAuth கிளையன்ட் நற்சான்றிதழ்கள்](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [விவரக்குறிப்பு 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, நிலையானது |
| விரிவாக்கங்கள் விருப்பத் தேர்வானவை; ஆதரிக்கப்படாவிட்டால் மாற்று வழியைப் பயன்படுத்தவும் அல்லது நிராகரிக்கவும் | [விரிவாக்கங்களின் கண்ணோட்டம்](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | தற்போதையது |
| பாதையைக் கொண்ட வழங்குநருக்கான கண்டறிதல் வரிசை (கட்டாயம்), சரியான மெட்டாடேட்டா வழங்குநர் (கட்டாயம்) | [அங்கீகாரச் சேவையகக் கண்டறிதல்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (அனுமதிக்கப்படலாம்), புதுப்பிப்பு டோக்கன் இருப்பதாகக் கருதக்கூடாது (கூடாது), வள மெட்டாடேட்டாவில் இல்லை (செய்யக்கூடாது) | [புதுப்பிப்பு டோக்கன்கள்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| ஸ்டெப்-அப், ஸ்கோப்புகளின் ஒன்றிணைப்பைக் கோருகிறது | [ஸ்டெப்-அப் அங்கீகாரப் பாய்வு](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| அங்கீகாரப் பதில் `iss` சரிபார்ப்பு (கட்டாயம்), இயல்பாக்கம் இல்லை (கூடாது) | [அங்கீகாரப் பதில் சரிபார்ப்பு](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| பதிவு வரிசை (வேண்டும்), `application_type` (கட்டாயம்), வழங்குநரின் அடிப்படையில் விசைப்படுத்தப்பட்ட நற்சான்றிதழ்கள் (கட்டாயம்) | [கிளையன்ட் பதிவு](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR கைவிடப்பட்டது |
| புதுப்பித்தல் ஸ்கோப்பை விரிவாக்க முடியாது | [RFC 6749 பிரிவு 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| மெட்டாடேட்டா URL-களும் வழங்குநரும் பொருந்துகின்றன | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) பிரிவுகள் 3.1 மற்றும் 3.3 | RFC |
| அணுகல் டோக்கன் `typ` `at+jwt` மற்றும் `iss` மற்றும் `aud` சரிபார்ப்புகள் | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) பிரிவு 4 | RFC |
| டோக்கன் பரிமாற்றம், JWT தாங்கி அனுமதிப்பத்திரம் மற்றும் கிளையன்ட் உறுதிப்படுத்தல்கள், PKCE, வளக் குறியீடுகள், பாதுகாக்கப்பட்ட வள மெட்டாடேட்டா | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### விவரக்குறிப்பு அல்ல, ஆய்வக நடைமுறை

- இந்த `user_delegation_required` பிழையும் சேவை டோக்கன்களால் பயனர் கருவிகளை
  அழைக்க முடியாது என்ற விதியும் இந்த ஆய்வகத்தின் சேவையகக் கொள்கையாகும்.
- IdP-யின் குழுக் கொள்கை, ஒவ்வொரு சேவைக்குமான ஸ்கோப் அனுமதிகள், மற்றும்
  அங்கீகாரச் சேவையகம் `offline_access` ஐ விடுவிக்கத் தேர்ந்தெடுப்பது ஆகியவை சோதனைத் தரவு அமைப்புகளாகும்.
- புதுப்பிப்பு டோக்கன் நிராகரிக்கப்பட்ட பிறகு அதே ஸ்கோப்புகளுடன் மீண்டும் அங்கீகரிப்பது பாதுகாப்பான
  நடைமுறையாகும்; இது மேலே உள்ள MUST NOT விதியிலிருந்து பெறப்படுகிறது. கிளையன்ட் அடுத்து என்ன செய்ய வேண்டும் என்பதை விவரக்குறிப்பு
  குறிப்பிடவில்லை.
- பயனர் பொருளுடன் பொருந்தும் கிளையன்ட் ID-ஐ மறுப்பது, மீண்டும் பயன்படுத்தப்படும் உறுதிப்படுத்தல்களை நிராகரிப்பது,
  உறுதிப்படுத்தலின் வாழ்நாளை 300 விநாடிகளாகக் கட்டுப்படுத்துவது ஆகியவை பாதுகாப்பை வலுப்படுத்தும்
  தேர்வுகளாகும்.
- `X-Fixture-User` உலாவி அமர்வுக்குப் பதிலாகப் பயன்படுத்தப்படுகிறது. உண்மையான அங்கீகாரச் சேவையகங்கள்
  குக்கீகளையும் உள்நுழைவுப் பக்கத்தையும் பயன்படுத்துகின்றன.

திரும்பிச் செல்லவும்: [மேம்பட்ட தலைப்புகள்](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
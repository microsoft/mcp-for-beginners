# តើអ្នកណាបានចេញថូខិននេះ ហើយចេញឱ្យអ្នកណា?

> មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ថូខិនចូលប្រើនីមួយៗឆ្លើយសំណួរពីរ៖ តើអ្នកណាបានចេញវា ហើយវាសម្រាប់អ្នកណា? ក្នុង
មន្ទីរពិសោធន៍នេះ អ្នកដំណើរការវិធីបីយ៉ាងដើម្បីទទួលថូខិនសម្រាប់ម៉ាស៊ីនមេ MCP ដោយប្រៀបធៀបគ្នា
ជាមួយ fixture ក្នុងតំបន់។ បន្ទាប់មក អ្នកអាន issuer (`iss`)subject
(`sub`)និង audience (`aud`)របស់ថូខិននីមួយៗ ហើយមើលម៉ាស៊ីនមេបដិសេធថូខិនដែល
ឆ្លើយសំណួរណាមួយមិនត្រឹមត្រូវ។

សូមគិតពីអគារការិយាល័យមួយ។ **ផ្លាកសម្គាល់អ្នកមកទស្សនា** គឺជាការប្រគល់សិទ្ធិឱ្យអ្នកប្រើ៖ បញ្ជរទទួលភ្ញៀវ
បោះពុម្ពវាសម្រាប់ភ្ញៀវម្នាក់ នៅជាន់មួយ បន្ទាប់ពីភ្ញៀវចូលគណនី។ **ផ្លាកសម្គាល់
រថយន្តដឹកទំនិញ** គឺជាព័ត៌មានសម្គាល់អតិថិជន៖ វាអនុញ្ញាតឱ្យយានយន្តចូល ប៉ុន្តែគ្មានមនុស្សណាម្នាក់នៅពីក្រោយ
វាទេ ដូច្នេះវាមិនអាចបើកការិយាល័យរបស់នរណាម្នាក់បានឡើយ។ **ផ្លាកសម្គាល់បុគ្គលិក** ដែលចេញដោយការិយាល័យកណ្តាល
គឺជា Enterprise-Managed Authorization (EMA)៖ ការិយាល័យកណ្តាលធានាអះអាងចំពោះ
បុគ្គលិក ហើយបញ្ជរទទួលភ្ញៀវក្នុងតំបន់ប្តូរលិខិតនោះជាផ្លាកសម្រាប់ជាន់។ គ្មាននរណាម្នាក់
ប្រើលិខិតរបស់ការិយាល័យកណ្តាលដើម្បីបើកទ្វារដោយផ្ទាល់ទេ។

មន្ទីរពិសោធន៍នេះគ្របដណ្តប់លើផ្នែកបន្ថែមសិទ្ធិអនុញ្ញាត Stable ចំនួនពីរ ការផ្លាស់ប្តូរមួយចំពោះវិធីដែលម៉ាស៊ីនភ្ញៀវ
ស្វែងរកទិន្នន័យមេតា និងការត្រួតពិនិត្យដែលការពារការប្រើថូខិនខុស៖

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`SEP-1046, Stable)
- [ការរកឃើញម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  សម្រាប់ issuer ដែលមាន path (SEP-2351)
- [ថូខិនធ្វើឱ្យស្រស់](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ដែលម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាតអាចបដិសេធមិនចេញ (SEP-2207)
- ការត្រួតពិនិត្យ issuer នៃចម្លើយសិទ្ធិអនុញ្ញាត
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))និងព័ត៌មានសម្គាល់អតិថិជន
  ដែលរក្សាទុកតាម issuer នីមួយៗ

> [!IMPORTANT]
> អ្វីៗទាំងអស់នៅទីនេះគឺជា fixture សម្រាប់បង្រៀន។ អ្នកផ្តល់អត្តសញ្ញាណ ម៉ាស៊ីនមេ
> សិទ្ធិអនុញ្ញាត និងម៉ាស៊ីនមេ MCP គឺជាវត្ថុ Python ដែលចុះហត្ថលេខាលើថូខិនដោយប្រើសោ
> ES256 បណ្តោះអាសន្ន និងនាឡិកាដែលកំណត់ថេរ។ សំណើមិនចាកចេញពីដំណើរការនេះទេ។ កុំចម្លង
> fixture ទៅប្រើក្នុងប្រព័ន្ធផលិតកម្ម។ សូមប្រើអ្នកផ្តល់អត្តសញ្ញាណ និង MCP SDK របស់អ្នកជំនួសវិញ។

## គោលបំណងនៃការរៀន

- គូរលំហូរទាំងបី៖ ការប្រគល់សិទ្ធិឱ្យអ្នកប្រើដោយប្រើ authorization code និង PKCE,
  ម៉ាស៊ីនទៅម៉ាស៊ីន (M2M) ដោយប្រើផ្នែកបន្ថែម client credentials និង
  ការប្តូរ identity assertion ទៅជាថូខិនចូលប្រើ។
- ប្រាប់ issuer, subject និង audience នៃថូខិននីមួយៗក្នុងលំហូរនីមួយៗ ហើយ
  ពន្យល់ថាហេតុអ្វី ID token, ID-JAG និង access token មាន
  audience ខុសគ្នាទាំងបី។
- ប្រៀបធៀបអត្តសញ្ញាណសេវាកម្មជាមួយអ្នកប្រើដែលត្រូវបានប្រគល់សិទ្ធិតាមរយៈអ្នកផ្តល់អត្តសញ្ញាណ
  របស់សហគ្រាស (IdP).
- រកឃើញពេលម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាតមិនប្រកាសផ្នែកបន្ថែម ហើយត្រឡប់ទៅ
  លំហូរស្នូល ឬបញ្ចប់ដោយស្អាត។
- បង្កើត URL ទិន្នន័យមេតាសម្រាប់ issuer ដែលមាន path តាមលំដាប់ដែល MCP តម្រូវ។
- ដោះស្រាយម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាតដែលបដិសេធមិនចេញថូខិនធ្វើឱ្យស្រស់
  ដោយមិនស្នើសុំសិទ្ធិចូលប្រើបន្ថែម។
- បែងចែកការត្រួតពិនិត្យ issuer ទាំងបី៖ issuer ក្នុងទិន្នន័យមេតា issuer ក្នុងចម្លើយសិទ្ធិអនុញ្ញាត
  និង issuer ក្នុង access token។
- រក្សាព័ត៌មានសម្គាល់អតិថិជនតាម issuer របស់ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត ហើយចុះឈ្មោះតាម
  លំដាប់ដែលបានណែនាំ។

## តម្រូវការជាមុន

អានផ្នែក OAuth នៃ [សុវត្ថិភាព MCP](../../02-Security/README.md)។
[មេរៀន Entra ID](../mcp-security-entra/README.md) និង
[ការបង្ហាញ OAuth 2.0](../mcp-oauth2-demo/README.md) បង្ហាញ tenant ពិត និងម៉ាស៊ីនមេ
សិទ្ធិអនុញ្ញាត Spring។ មន្ទីរពិសោធន៍នេះមិនត្រូវការរបស់ទាំងពីរនោះទេ។

| ភាសា | បរិស្ថានដំណើរការ | SDK ដែលកំណត់កំណែថេរ | សេចក្តីណែនាំ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [ដំណោះស្រាយ Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | គ្មាន; TypeScript `6.0.3` សម្រាប់ការបង្កើត | [ដំណោះស្រាយ TypeScript](solution/typescript/README.md) |
| HTTP | កម្មវិធីមើល Markdown ណាមួយ | គ្មាន | [កំណត់ហេតុប្រតិបត្តិការ](#run-the-lab) |

មិនត្រូវការធនធាន cloud គណនី ឬការចូលប្រើបណ្តាញទេ។ កំណែ TypeScript
ដំណើរការកិច្ចសន្យាស្នូលដោយប្រើ issuer ក្នុងតំបន់ដូចគ្នា។ វាមិនធ្វើឡើងវិញ
នូវការធ្វើតេស្ត Python ទាំងអស់ទេ; សូមមើល README របស់វា។

គ្រោងចំណាយពេលពី 60 ទៅ 90 នាទី។

## ស្គាល់អ្នកចូលរួម

| អ្នកចូលរួម | អត្តសញ្ញាណសម្គាល់ | តួនាទី |
| --- | --- | --- |
| Enterprise IdP | `https://idp.example.com` | ចូលគណនីឱ្យអ្នកប្រើ ហើយចេញ ID token និង ID-JAG |
| ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត MCP, tenant 1 | `https://auth.example.com/tenant1` | ចេញ access token សម្រាប់ម៉ាស៊ីនមេ MCP ទាំងពីរ។ issuer របស់វាមាន path។ |
| ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត MCP, tenant 2 | `https://auth.example.com/tenant2` | ប្រើតែនៅពេលម៉ាស៊ីនមេ notes ផ្លាស់ប្តូរទីតាំងប៉ុណ្ណោះ |
| ម៉ាស៊ីនមេ MCP A | `https://mcp.example.com/notes` | ឧបករណ៍ Notes៖ `list_my_notes`, `create_note`, `index_stats` |
| ម៉ាស៊ីនមេ MCP B | `https://mcp.example.com/reports` | ឧបករណ៍ Reports៖ `nightly_summary` |
| អ្នកប្រើ | `00u-alice` (ផ្នែកហិរញ្ញវត្ថុ), `00u-bob` (ផ្នែកលក់) | គោលការណ៍សហគ្រាសផ្តល់សិទ្ធិអាន និងសរសេរដល់ផ្នែកហិរញ្ញវត្ថុ ហើយផ្តល់សិទ្ធិអានតែប៉ុណ្ណោះដល់ផ្នែកលក់ |

ម៉ាស៊ីនភ្ញៀវទាំងនេះគឺជា `notes-desktop` (កម្មវិធីលើកុំព្យូទ័រដែលអ្នកប្រើចូលគណនីទៅក្នុង),
`notes-agent` (ភ្នាក់ងារ AI ដែល Enterprise IdP ធានាអះអាងឱ្យ)និងសេវាកម្មពីរ
ដែលគ្មានអ្នកប្រើ៖ `notes-indexer` និង `nightly-report-bot`.

## វិធីបីយ៉ាងដើម្បីទទួល access token

### ការប្រគល់សិទ្ធិឱ្យអ្នកប្រើដោយប្រើ authorization code និង PKCE

នេះគឺជាលំហូរស្នូលរបស់ MCP។ Alice ប្រើកម្មវិធីលើកុំព្យូទ័រ។ កម្មវិធីបញ្ជូនកម្មវិធីរុករករបស់នាង
ទៅកាន់ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត MCP ជាមួយ PKCE challenge
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) និង `resource`
ប៉ារ៉ាម៉ែត្រ ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ដែលដាក់ឈ្មោះ
ម៉ាស៊ីនមេ MCP។ access token ដែលត្រឡប់មកវិញគឺអំពី Alice ហើយសម្រាប់ម៉ាស៊ីនមេនោះតែមួយ
ប៉ុណ្ណោះ។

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

នៅពេល `create_note` ត្រឡប់មកវិញ `403 insufficient_scope`កម្មវិធីដំណើរការ
[លំហូរបង្កើនកម្រិតសិទ្ធិ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ហើយស្នើសុំការរួមបញ្ចូលគ្នានៃអ្វីដែលវាបានស្នើពីមុន និងអ្វីដែល challenge
បានកំណត់ឈ្មោះ (SEP-2350)។ សូមមើល [កំណត់ហេតុប្រតិបត្តិការ 01](transcripts/01-user-delegation.md).

### ម៉ាស៊ីនទៅម៉ាស៊ីនដោយប្រើផ្នែកបន្ថែម client credentials

ការងារដែលដំណើរការរៀងរាល់យប់គ្មានអ្នកប្រើទេ។ វាបញ្ជាក់អត្តសញ្ញាណរបស់ខ្លួនដោយប្រើ client
assertion ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ហើយប្រើ
grant `client_credentials` ។ គ្មានកម្មវិធីរុករក និងគ្មានអេក្រង់យល់ព្រមទេ។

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

សូមមើល [កំណត់ហេតុប្រតិបត្តិការ 02](transcripts/02-client-credentials.md)។ វាក៏បង្ហាញ
`notes-indexer`ដែលជាសេវាកម្មទីពីរដែលផ្ទៀងផ្ទាត់អត្តសញ្ញាណដោយប្រើ client secret។

### សិទ្ធិអនុញ្ញាតដែលគ្រប់គ្រងដោយសហគ្រាស

Alice បានចូលគណនីទៅក្នុងភ្នាក់ងារ AI តាមរយៈ IdP របស់ក្រុមហ៊ុននាងរួចហើយ ដូច្នេះភ្នាក់ងារ
មាន ID token របស់នាង។ ភ្នាក់ងារស្នើឱ្យ IdP ប្តូរ ID token នោះទៅជា
Identity Assertion JWT Authorization Grant (ID-JAG) ដោយប្រើ token exchange
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))។ បន្ទាប់មកវាបង្ហាញ
ID-JAG ទៅកាន់ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត MCP ដោយប្រើ JWT bearer grant។ Alice មិនឃើញ
អេក្រង់យល់ព្រមទេ ហើយគោលការណ៍របស់ IdP សម្រេចថាភ្នាក់ងារអាចធ្វើអ្វីបាន។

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

សូមមើល [កំណត់ហេតុប្រតិបត្តិការ 03](transcripts/03-enterprise-managed-authorization.md)។ សំណើ
ចុងក្រោយរបស់វាបញ្ជូន ID-JAG ដោយផ្ទាល់ទៅម៉ាស៊ីនមេ MCP ដែលបដិសេធវា។

## អាន issuer និង audience របស់ថូខិននីមួយៗ

### Issuer និង audience ក្នុងការប្តូរ ID-JAG

ថូខិនបី, issuer ពីរ, audience បី។ ថូខិននីមួយៗមានសុពលភាពត្រឹមតែជំហានបន្ទាប់
ប៉ុណ្ណោះ។ ស្លាកទាំងនេះជាតម្លៃ claim ពិតពី fixture ហើយការធ្វើតេស្ត
ប្រៀបធៀបពួកវាជាមួយថូខិនដែលបានបញ្ជូន។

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

- អត្ថបទ **ID token**'របស់វាគឺ SSO client (`notes-agent-sso`)។ វាបញ្ជាក់ថា
  Alice បានចូលគណនីទៅក្នុងភ្នាក់ងារ។ វាគ្មានប្រយោជន៍នៅទីកន្លែងផ្សេងទៀតទេ។
- អត្ថបទ **ID-JAG**'របស់វាគឺ issuer របស់ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត MCP។ លក្ខណៈបច្ចេកទេស EMA
  ចែងថា token exchange `audience` "**MUST** ជា issuer
  identifier របស់ Resource Authorization Server" ហើយ `resource`ក៏
  "**MUST** ជា Resource Identifier របស់ MCP Server"
  ([ផ្នែក 4 នៃ EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- អត្ថបទ **access token**'របស់វាគឺម៉ាស៊ីនមេ MCP។ ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត
  "**MUST**" កំណត់វា "ឱ្យប្រើបានតែជាមួយ MCP Server ដែលបានកំណត់អត្តសញ្ញាណដោយ `resource` claim
  ក្នុង ID-JAG" (ផ្នែក 5.1 នៃ EMA).

ម៉ាស៊ីនមេ MCP ទទួលយកតែ `at+jwt` ថូខិន
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) ពីម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាតរបស់ខ្លួនប៉ុណ្ណោះ ដោយកំណត់ខ្លួនវាជា
audience។ នេះជាមូលហេតុដែលវាមិនដែលទទួលយក
ID-JAG ទេ ទោះបីជា Alice ជា subject នៃថូខិនទាំងពីរក៏ដោយ។

### Issuer និង audience ក្នុងកិច្ចសន្យា client credentials

ក្នុង M2M ម៉ាស៊ីនភ្ញៀវចេញ assertion ដោយខ្លួនឯង ហើយគ្មានអ្នកប្រើនៅកន្លែងណាទេ។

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

ផ្នែកបន្ថែម client credentials ចែងថា assertion របស់វាមាន `iss` និង `sub` ជា
client ID ហើយ `aud` របស់វាគឺតម្លៃ issuer identifier របស់ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត "ជា
តម្លៃតែមួយគត់" មិនមែនជា URL របស់ token endpoint ទេ
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
fixture បដិសេធ assertion ដែលមានគោលដៅជា token endpoint ហើយវាក៏
បដិសេធ assertion ដែលត្រូវបានប្រើឡើងវិញផងដែរ។

### ថូខិនទាំងអស់ក្នុងមន្ទីរពិសោធន៍

| ថូខិន | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | ធ្វើសកម្មភាពជំនួស | ត្រួតពិនិត្យដោយ |
| --- | --- | --- | --- | --- | --- |
| access token សម្រាប់ការប្រគល់សិទ្ធិឱ្យអ្នកប្រើ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice តាមរយៈ `notes-desktop` | ម៉ាស៊ីនមេ MCP A |
| client assertion | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | គ្មាននរណាទេ។ វាបញ្ជាក់អត្តសញ្ញាណរបស់ម៉ាស៊ីនភ្ញៀវ។ | ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត MCP |
| access token សម្រាប់ client credentials | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | សេវាកម្មនោះផ្ទាល់ | ម៉ាស៊ីនមេ MCP B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice ដែលកំពុងចូលគណនីទៅក្នុងភ្នាក់ងារ | ភ្នាក់ងារ |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice តាមរយៈ `notes-agent` | ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត MCP |
| access token របស់ EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice តាមរយៈ `notes-agent` | ម៉ាស៊ីនមេ MCP A |

ថូខិនសម្រាប់ម៉ាស៊ីនមេ B នឹងត្រូវម៉ាស៊ីនមេ A បដិសេធ ហើយថូខិនដែលមានម៉ាស៊ីនមេទាំងពីរ
ក្នុង audience ក៏ដូចគ្នាដែរ។ ថូខិនពី tenant 2 ថូខិនដែលដាក់ឈ្មោះ root issuer
`https://auth.example.com`និងថូខិនដែលផុតកំណត់ ក៏ត្រូវបដិសេធដែរ។ ថូខិននីមួយៗទទួលបាន
`401 invalid_token`.

## អត្តសញ្ញាណសេវាកម្ម ប្រៀបធៀបនឹងការប្រគល់សិទ្ធិឱ្យអ្នកប្រើ

ផ្នែកបន្ថែមទាំងពីររំលងកម្មវិធីរុករក ដូច្នេះងាយច្រឡំ។ ភាពខុសគ្នាគឺ
តើថូខិនសំដៅលើអ្នកណា។ នៅទីនេះ `notes-indexer` ប្រើ client credentials ហើយ
`notes-agent` ប្រើ EMA ជាមួយម៉ាស៊ីនមេ notes ដូចគ្នា។

| សំណួរ | Client credentials (អត្តសញ្ញាណសេវាកម្ម) | សិទ្ធិអនុញ្ញាតដែលគ្រប់គ្រងដោយសហគ្រាស (ការប្រគល់សិទ្ធិឱ្យអ្នកប្រើ) |
| --- | --- | --- |
| ផ្នែកបន្ថែម | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| អ្នកណាចាប់ផ្តើម | ការងារដែលបានកំណត់ពេល ដោយគ្មានអ្នកប្រើនៅទីនោះ | Alice តាមរយៈភ្នាក់ងារ AI ដែលនាងបានចូលគណនី |
| អ្នកណាធានាអះអាងចំពោះអ្នកហៅ | ម៉ាស៊ីនភ្ញៀវផ្ទាល់ ដោយប្រើ secret ឬ assertion ដែលបានចុះហត្ថលេខា | Enterprise IdP ដោយប្រើ ID-JAG អំពី Alice |
| Grant នៅម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ការប្តូរទិសកម្មវិធីរុករក | គ្មាន | គ្មានទេ។ ភ្នាក់ងារមិនដែលចូលទៅកាន់ authorization endpoint របស់ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត MCP ឡើយ។ |
| Access token `sub` | `notes-indexer`ម៉ាស៊ីនភ្ញៀវ | `00u-alice`អ្នកប្រើ |
| Access token `client_id` | `notes-indexer` | `notes-agent` |
| Access token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| អ្នកណាកំណត់ព្រំដែន scope | ការអនុញ្ញាតរបស់ម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាតសម្រាប់ម៉ាស៊ីនភ្ញៀវនោះ (`notes:read`) | គោលការណ៍ IdP សម្រាប់ក្រុមរបស់អ្នកប្រើ បន្ទាប់មកគឺម៉ាស៊ីនមេសិទ្ធិអនុញ្ញាត |
| `list_my_notes` (ធ្វើសកម្មភាពជំនួសអ្នកប្រើ) | 403 `user_delegation_required` | 200, ធ្វើសកម្មភាពជំនួស `00u-alice` |
| `index_stats` (ឧបករណ៍សេវា) | 200, គ្មានអ្នកប្រើ៖ សេវាធ្វើសកម្មភាពក្នុងនាមខ្លួនឯង | 200, ធ្វើសកម្មភាពក្នុងនាម `00u-alice` |
| ថូខឹនធ្វើឱ្យស្រស់ | គ្មានទេ។ ស្នើសុំថូខឹនថ្មីដោយប្រើព័ត៌មានសម្គាល់ដូចគ្នា។ | គ្មានទេ។ ទទួល ID-JAG ថ្មីពី IdP។ |

ថូខឹនព័ត៌មានសម្គាល់អតិថិជនមាន `sub` ស្មើនឹង `client_id`។ ម៉ាស៊ីនមេកំណត់ចំណាំ
ចាត់ទុកវាថាជា «គ្មានអ្នកប្រើ» ហើយបដិសេធឧបករណ៍ដែលធ្វើសកម្មភាពក្នុងនាមអ្នកប្រើ។ នេះជាគោលការណ៍របស់ម៉ាស៊ីនមេ
នៅក្នុងមន្ទីរពិសោធន៍នេះ មិនមែនជាច្បាប់របស់ផ្នែកបន្ថែមទេ។ ម៉ាស៊ីនមេរបស់អ្នកកំណត់ថា
សេវាអាចហៅឧបករណ៍ណាខ្លះ។ កុំអនុញ្ញាតឱ្យ client ID ដែលចៃដន្យត្រូវគ្នានឹង
subject របស់អ្នកប្រើ ធ្វើសកម្មភាពជាអ្នកប្រើនោះឡើយ; ម៉ាស៊ីនមេអនុញ្ញាតសិទ្ធិក្នុងមន្ទីរពិសោធន៍នេះបដិសេធមិន
ចុះឈ្មោះ client បែបនេះទេ។

គោលការណ៍ដំណើរការដូចគ្នាតាមរយៈ EMA ដែរ។ Bob ស្ថិតក្នុងផ្នែកលក់ ដូច្នេះ IdP ផ្តល់ឱ្យគាត់
`notes:read` តែប៉ុណ្ណោះ។ នៅពេល `create_note` ស្នើសុំ `notes:write`ភ្នាក់ងារបង្កើនកម្រិតសិទ្ធិ
ឡើងវិញ, IdP នៅតែផ្តល់តែសិទ្ធិអាន ហើយភ្នាក់ងារបញ្ឈប់ដោយបង្ហាញ
`403 insufficient_scope` ជំនួសឱ្យការព្យាយាមម្តងទៀត។

## ចរចាផ្នែកបន្ថែម ហើយប្រើវិធីបម្រុងទុកនៅពេលវាមិនមាន

ផ្នែកបន្ថែមត្រូវជ្រើសរើសប្រើ៖ «ផ្នែកបន្ថែមត្រូវជ្រើសរើសប្រើ ហើយមិនសកម្មតាមលំនាំដើមឡើយ»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
ភាគីនីមួយៗបញ្ជាក់អ្វីដែលខ្លួនគាំទ្រ៖

- client រាយផ្នែកបន្ថែមក្នុងសំណើនីមួយៗរបស់
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`។ ប្រតិចារឹក
  បង្ហាញវាក្នុងរាល់ `tools/call`.
- សម្រាប់ EMA, client ពិនិត្យ metadata របស់ម៉ាស៊ីនមេអនុញ្ញាត MCP ដើម្បីរក
  `urn:ietf:params:oauth:grant-profile:id-jag` នៅក្នុង
  `authorization_grant_profiles_supported` (ផ្នែកទី 6 របស់ EMA), និង metadata របស់ IdP សម្រាប់
  metadata សម្រាប់ `urn:ietf:params:oauth:token-type:id-jag` នៅក្នុង
  `identity_chaining_requested_token_types_supported`.
- សម្រាប់ព័ត៌មានសម្គាល់ client, ម៉ាស៊ីនមេអនុញ្ញាតរាយ `client_credentials`
  នៅក្នុង `grant_types_supported`។ ម៉ាស៊ីនមេ MCP ក៏អាចផ្សព្វផ្សាយផ្នែកបន្ថែមនៅក្នុង
  សមត្ថភាពរបស់វា `server/discover` ដែលផ្នែកបន្ថែមចាត់ទុកថាជាជម្រើស ប៉ុន្តែ
  ណែនាំឱ្យប្រើ។

នៅពេលភាគីណាមួយមិនគាំទ្រផ្នែកបន្ថែម «ភាគីដែលគាំទ្រត្រូវ
ប្រើឥរិយាបថពិធីការស្នូលជាវិធីបម្រុងទុក ឬបដិសេធសំណើដោយមាន
កំហុសសមស្រប ប្រសិនបើផ្នែកបន្ថែមនោះចាំបាច់»
([ការបន្ថយមុខងារដោយរលូន](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
មន្ទីរពិសោធន៍សាកល្បងលទ្ធផលទាំងពីរ៖

| ស្ថានភាព | អ្វីដែល client ធ្វើ | លទ្ធផលនៃការអនុញ្ញាត |
| --- | --- | --- |
| ម៉ាស៊ីនមេអនុញ្ញាតមិនផ្សព្វផ្សាយទម្រង់ ID-JAG ហើយភ្នាក់ងារមានវិធីបម្រុងទុក | ប្រើលំហូរលេខកូដអនុញ្ញាតស្នូល។ វាមិនហៅ IdP ទេ។ | ដូចគ្នា `notes:read` ដែលវានឹងស្នើសុំ |
| ដូចគ្នា ប៉ុន្តែភ្នាក់ងារតម្រូវឱ្យមាន EMA | បង្កើតកំហុស `ExtensionUnavailable` មុនពេលផ្ញើសំណើថូខឹនណាមួយ | គ្មានអ្វីទេ |
| ម៉ាស៊ីនមេអនុញ្ញាតមិនគាំទ្រ `client_credentials` | បង្កើតកំហុស `ExtensionUnavailable`។ មិនផ្ញើព័ត៌មានសម្គាល់ទេ។ | គ្មានអ្វីទេ |
| ម៉ាស៊ីនមេ MCP មិនផ្សព្វផ្សាយផ្នែកបន្ថែមព័ត៌មានសម្គាល់ client ទេ | នៅតែដំណើរការ៖ metadata របស់ម៉ាស៊ីនមេអនុញ្ញាតជាអ្នកកំណត់ | `reports:read` តែប៉ុណ្ណោះ |

ការប្រើវិធីបម្រុងទុកមិនដែលមានន័យថាស្នើសុំសិទ្ធិបន្ថែមទេ។ client ដែលប្រើវិធីបម្រុងទុកស្នើសុំ
scope ដែលម៉ាស៊ីនមេ MCP បានដាក់ឈ្មោះ មិនមែនអ្វីដែលផ្នែកបន្ថែមអាចអនុញ្ញាតនោះទេ។ សូមមើល
[ប្រតិចារឹក 04](transcripts/04-extension-not-advertised.md).

## ស្វែងរក metadata របស់ issuer ដែលមាន path

issuer របស់ Tenant 1 មាន path៖ `https://auth.example.com/tenant1`។ មានពីរ
វិធីដាក់ `/.well-known/` ឈ្មោះទៅក្នុង URL ដូចនេះ៖

- **ការបញ្ចូលក្នុង path** ដាក់ឈ្មោះ well-known នៅចន្លោះ host និង path។
- **ការបន្ថែមនៅចុង path** ដាក់ឈ្មោះ well-known នៅខាងក្រោយ path។

ចំពោះ URL របស់ issuer ដែលមានសមាសភាគ path «client **ត្រូវតែ** សាកល្បង endpoint តាមលំដាប់អាទិភាព
ដូចខាងក្រោម»
([ការស្វែងរកម៉ាស៊ីនមេអនុញ្ញាត](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. metadata របស់ម៉ាស៊ីនមេអនុញ្ញាត OAuth 2.0 ដោយបញ្ចូលក្នុង path៖
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. ការស្វែងរក OpenID Connect ដោយបញ្ចូលក្នុង path៖
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. ការស្វែងរក OpenID Connect ដោយបន្ថែមនៅចុង path៖
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

សម្រាប់ issuer ដែលគ្មាន path ដូចជា IdP, client សាកល្បង
`/.well-known/oauth-authorization-server` ហើយបន្ទាប់មក
`/.well-known/openid-configuration` នៅឫស។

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

fixture អាចផ្តល់ metadata របស់ tenant 1 តាម URL ទាំងបី។ វាក៏
ផ្តល់ឯកសារបញ្ឆោតនៅឫស host ដែលកំណត់ issuer ជា `https://auth.example.com`
ហើយផ្តល់ `notes:admin` scope។ client ឈប់នៅ `200`ដំបូង ហើយមិនដែល
ស្នើសុំ URL ឫសទេ ព្រមទាំងបដិសេធឯកសារណាដែល `issuer` មិនត្រូវគ្នាពិតប្រាកដនឹង
issuer ដែលវាបានស្វែងរក។ សេចក្ដីបញ្ជាក់ចែងថា ប្រសិនបើ issuer ខុសគ្នា
«client **មិនត្រូវ** ប្រើ metadata នោះទេ»។ MCP Python SDK បង្កើតបញ្ជី
ដូចគ្នា ហើយការសាកល្បងមួយប្រៀបធៀបបញ្ជីទាំងពីរ។ សូមមើល
[ប្រតិចារឹក 05](transcripts/05-pathful-issuer-discovery.md)ដែល URL ពីរដំបូង
ត្រឡប់ `404`.

## កុំរំពឹងថានឹងមានថូខឹនធ្វើឱ្យស្រស់

ច្បាប់ [ថូខឹនធ្វើឱ្យស្រស់](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) ផ្តល់សិទ្ធិដល់ client មិនមែនជាការសន្យាទេ។ client "**អាច** បន្ថែម
`offline_access` ទៅក្នុងប៉ារ៉ាម៉ែត្រ `scope` នៅពេលម៉ាស៊ីនមេអនុញ្ញាតរាយ
វានៅក្នុង `scopes_supported`ហើយវា "**មិនត្រូវ** សន្មតថានឹងមានការផ្តល់
ថូខឹនធ្វើឱ្យស្រស់ទេ; AS រក្សាសិទ្ធិសម្រេច»។ ម៉ាស៊ីនមេ MCP "**មិនគួរ**" រាយ
`offline_access` ក្នុង metadata ធនធានដែលបានការពាររបស់ពួកវាទេ។

Tenant 1 រាយ `offline_access` និង grant `refresh_token` ប៉ុន្តែក្នុង
សេណារីយ៉ូនេះ វាជ្រើសរើសមិនផ្តល់ថូខឹននោះ។ វាផ្តល់ `notes:read` ហើយមិនផ្តល់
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

client មិនព្យាយាមម្តងទៀតដោយបន្ថែម scope ទេ ហើយក៏មិនផ្ញើសំណើធ្វើឱ្យស្រស់ដែលខ្លួនគ្មានថូខឹនសម្រាប់ប្រើដែរ
ដែរ។ នៅពេលថូខឹនចូលប្រើផុតកំណត់ វាអនុញ្ញាតសារជាថ្មី
ដោយប្រើ scope ដូចគ្នាពិតប្រាកដនឹងអ្វីដែលវាបានស្នើសុំលើកដំបូង។ សូមមើល
[ប្រតិចារឹក 06](transcripts/06-refresh-token-declined.md).

ច្បាប់ពាក់ព័ន្ធពីរអនុវត្តគ្រប់ទីកន្លែងក្នុងមន្ទីរពិសោធន៍៖

- ការធ្វើឱ្យស្រស់មិនដែលពង្រីក scope ទេ។ សំណើធ្វើឱ្យស្រស់ដែលស្នើសុំលើសពី
  grant ដើមនឹងទទួល `invalid_scope`
  ([ផ្នែកទី 6 នៃ RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  ថូខឹនធ្វើឱ្យស្រស់មិនអាចផ្លាស់ទៅធនធានផ្សេងបានទេ ហើយថូខឹនធ្វើឱ្យស្រស់ដែលប្ដូរថ្មីនីមួយៗ
  ប្រើបានតែម្តង។ ការស្នើសុំ scope បន្ថែមតែងតែមានន័យថាត្រូវសួរអ្នកប្រើម្ដងទៀត។
- ថូខឹនចូលប្រើ EMA មិនភ្ជាប់មកជាមួយថូខឹនធ្វើឱ្យស្រស់ទេ។ ម៉ាស៊ីនមេអនុញ្ញាត
  «មិនគួរត្រឡប់ Refresh Token ទេ» សម្រាប់ ID-JAG ហើយ client ទទួលបាន
  ID-JAG ថ្មីនៅពេលថូខឹនចូលប្រើផុតកំណត់
  ([ផ្នែកទី 4.4.3 នៃ ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## ពិនិត្យ issuer បីផ្សេងគ្នា

«Issuer» ត្រូវបានពិនិត្យក្នុងចំណុចដាច់ដោយឡែកបី ហើយចំណុចនីមួយៗទប់ស្កាត់
ការវាយប្រហារផ្សេងគ្នា៖

| ការពិនិត្យ | អ្វីដែលត្រូវប្រៀបធៀប | ធៀបនឹង | ច្បាប់ | ពេលមិនត្រូវគ្នា |
| --- | --- | --- | --- | --- |
| issuer ក្នុង metadata | `issuer` ក្នុងឯកសារ metadata | issuer ដែលអ្នកបានប្រើបង្កើត URL | [ផ្នែកទី 3.3 នៃ RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | កុំប្រើ metadata |
| issuer ក្នុងការឆ្លើយតបអនុញ្ញាត | `iss` ក្នុងការបញ្ជូនត្រឡប់ទៅកម្មវិធីរបស់អ្នក | issuer ដែលអ្នកបានបញ្ជូនអ្នកប្រើទៅ | [ផ្នែកទី 2.4 នៃ RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | កុំដោះដូរកូដ ហើយកុំបង្ហាញកំហុស |
| issuer របស់ថូខឹនចូលប្រើ | `iss` claim ក្នុងថូខឹន | ម៉ាស៊ីនមេអនុញ្ញាតផ្ទាល់របស់ម៉ាស៊ីនមេ MCP | [ផ្នែកទី 4 នៃ RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

ការពិនិត្យទីពីរទប់ស្កាត់ការវាយប្រហារបំភាន់អត្តសញ្ញាណ ដែលម៉ាស៊ីនមេអនុញ្ញាតព្យាបាទ
បោកឱ្យកម្មវិធីរបស់អ្នកផ្ញើកូដរបស់ម៉ាស៊ីនមេផ្សេងទៅឱ្យវា។ client MCP "**ត្រូវតែ**
អនុវត្តការផ្ទៀងផ្ទាត់ក្នុងផ្នែកទី 2.4 នៃ RFC9207 មុននឹងបញ្ជូន
កូដអនុញ្ញាតទៅកាន់ endpoint ថូខឹនណាមួយ» ហើយពួកវាប្រៀបធៀបដោយប្រើខ្សែអក្សរធម្មតា
ដោយមិនបម្លែងអក្សរតូចធំ និងមិនធ្វើឱ្យសញ្ញា slash នៅចុងក្រោយមានទម្រង់ស្តង់ដារឡើយ
([ការផ្ទៀងផ្ទាត់ការឆ្លើយតបអនុញ្ញាត](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` ក្នុងការឆ្លើយតប | សកម្មភាពរបស់ client |
| --- | --- | --- |
| `true` | មាន | ប្រៀបធៀបនឹង issuer ដែលបានកត់ត្រា |
| `true` | អវត្តមាន | បដិសេធការឆ្លើយតប |
| `false` ឬអវត្តមាន | មាន | ប្រៀបធៀបនឹង issuer ដែលបានកត់ត្រា |
| `false` ឬអវត្តមាន | អវត្តមាន | បន្ត |

ការសាកល្បងរបស់មន្ទីរពិសោធន៍អនុវត្តគ្រប់ជួរដេកក្នុងតារាងនោះលើ MCP Python SDK
`validate_authorization_response_iss`ហើយពិនិត្យថា ភាពមិនត្រូវគ្នាធ្វើឱ្យ
client ឈប់មុនពេលមានសំណើថូខឹនណាមួយ។ គំរូ TypeScript នៅក្នុង
[សុវត្ថិភាព MCP](../../02-Security/samples/cimd-dcr-auth/README.md) មានការពិនិត្យ
ដូចគ្នានៅក្នុង
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«ភាពមិនត្រូវគ្នារបស់ issuer ត្រូវបញ្ឈប់មុនការដោះដូរថូខឹន»។

> [!WARNING]
> subject របស់ថូខឹនមិនប្រាប់អ្នកថានរណាជាអ្នកចេញវាទេ។ ID-JAG និងថូខឹនចូលប្រើ
> ទាំងពីរនិយាយអំពី `00u-alice`។ ត្រូវពិនិត្យ `iss`, `aud`និង `typ`
> ទាំងពីរ ហើយជឿទុកចិត្តតែ issuer ដែលអ្នកបានកំណត់រចនាសម្ព័ន្ធប៉ុណ្ណោះ។

## ចុះឈ្មោះម្ដងសម្រាប់ម៉ាស៊ីនមេអនុញ្ញាតនីមួយៗ

client ដែលគាំទ្រគ្រប់ជម្រើស "**គួរតែ**" ចុះឈ្មោះតាមលំដាប់នេះ
([ការចុះឈ្មោះ client](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. ព័ត៌មាន client ដែលបានចុះឈ្មោះជាមុនសម្រាប់ម៉ាស៊ីនមេអនុញ្ញាតនោះ។
2. ឯកសារ metadata របស់ Client ID (CIMD), នៅពេលម៉ាស៊ីនមេអនុញ្ញាតកំណត់
   `client_id_metadata_document_supported`.
3. ការចុះឈ្មោះ client ថាមវន្ត (DCR), ដែលត្រូវបានលែងប្រើហើយ ប៉ុន្តែរក្សាទុកសម្រាប់
   ភាពឆបគ្នាថយក្រោយ។
4. សួរអ្នកប្រើ។

ព័ត៌មានសម្គាល់ជាកម្មសិទ្ធិរបស់ម៉ាស៊ីនមេអនុញ្ញាតដែលបានចេញវា។ client
"**ត្រូវតែ** ភ្ជាប់ព័ត៌មានសម្គាល់ទាំងនោះទៅនឹងម៉ាស៊ីនមេអនុញ្ញាតជាក់លាក់
ដែលបានចេញវា ដោយប្រើ `issuer` អត្តសញ្ញាណរបស់ម៉ាស៊ីនមេអនុញ្ញាតនោះជាគន្លឹះ ហើយ
"**មិនត្រូវ** ប្រើព័ត៌មានសម្គាល់ client ឡើងវិញពីម៉ាស៊ីនមេអនុញ្ញាតផ្សេងឡើយ»
(ទំព័រដដែល, ការភ្ជាប់ទៅម៉ាស៊ីនមេអនុញ្ញាត).

នៅក្នុង [ប្រតិចារឹក 07](transcripts/07-client-registration.md), ម៉ាស៊ីនមេកំណត់ចំណាំ
ផ្លាស់ពី tenant 1 ទៅ tenant 2។ client លើកុំព្យូទ័របីមាន `notes-desktop`,
ដែល tenant 1 បានចេញ ដូច្នេះគ្មានមួយណាផ្ញើវាទៅ tenant 2 ទេ៖

- client CIMD ប្រើ client ID HTTPS របស់វា ដែលដំណើរការជាមួយម៉ាស៊ីនមេអនុញ្ញាតណាមួយ
  ដែលគាំទ្រ CIMD។ វាមិនដែលហៅ endpoint ចុះឈ្មោះទេ។
- client DCR ដែលមិនបញ្ចូល `application_type` ត្រូវបានបដិសេធ ព្រោះ OIDC
  ចាត់ទុកវាថាជា `web` ហើយកម្មវិធី `web` មិនអាចប្រើ URI បញ្ជូនត្រឡប់ loopback បានទេ។ client DCR
  ទាំងឡាយ "**ត្រូវតែ** បញ្ជាក់ `application_type`".
- client DCR ដែលផ្ញើ `application_type: "native"` ទទួលជោគជ័យ ហើយរក្សាទុក
  client ID ថ្មីនៅក្រោម issuer របស់ tenant 2។

DCR ក៏មិនអាចបង្កើតអត្តសញ្ញាណសេវាបានដែរ។ ម៉ាស៊ីនមេអនុញ្ញាតក្នុង
មន្ទីរពិសោធន៍នេះចុះឈ្មោះតែ client សាធារណៈដែលមាន `authorization_code` និង grant
`refresh_token` ប៉ុណ្ណោះ ហើយឯកសារ CIMD មិនអាចផ្ដល់ឱ្យខ្លួនឯងនូវ
`client_credentials`.

## ផ្ញើ metadata សំណើដែលម៉ាស៊ីនមេអាចពិនិត្យបាន

រាល់សំណើ MCP ក្នុងប្រតិចារឹកមាន `Mcp-Method` និង `Mcp-Name`
header រួមជាមួយតួ JSON-RPC
([HTTP ដែលអាចបញ្ជូនជាបន្តបន្ទាប់](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
ម៉ាស៊ីនមេ MCP ក្នុង fixture ពិនិត្យថូខឹន រួចបដិសេធសំណើដែល header របស់វា
មិនស្របនឹងតួសំណើ ដោយត្រឡប់ HTTP `400` និងកំហុស JSON-RPC `-32020`, មុនពេលវា
ដំណើរការឧបករណ៍ណាមួយ។ client
ក៏ផ្ញើកំណែពិធីការ និងព័ត៌មាន client របស់វាក្នុង `_meta` រាល់
សំណើផងដែរ ព្រោះគ្មាន session ណាចងចាំព័ត៌មានទាំងនេះទេ។

## ដំណើរការមន្ទីរពិសោធន៍

អនុវត្តតាម [ដំណោះស្រាយ Python](solution/python/README.md) ដើម្បីដំឡើង បន្ទាប់មកដំណើរការ
ការបង្ហាញសាកល្បងពី `solution/python`:

```powershell
python -W error demo.py
```

ការបង្ហាញសាកល្បងដំណើរការសេណារីយ៉ូចំនួនប្រាំបី ហើយបោះពុម្ពរបាយការណ៍ JSON មួយ។ ប្រតិចារឹក HTTP ដែលបាន commit
បង្ហាញសំណើដូចគ្នានៅលើបណ្ដាញ៖

| ប្រតិចារឹក | ចំណុចដែលត្រូវរកមើល |
| --- | --- |
| [01 ការប្រគល់សិទ្ធិពីអ្នកប្រើ](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` នៅពេលបញ្ជូនត្រឡប់, បង្កើនកម្រិតសិទ្ធិទៅ `notes:read notes:write` |
| [02 ព័ត៌មានសម្គាល់ client](transcripts/02-client-credentials.md) | ការអះអាង client, `sub` ស្មើនឹង `client_id`, `403 user_delegation_required` |
| [03 ការអនុញ្ញាតដែលគ្រប់គ្រងដោយសហគ្រាស](transcripts/03-enterprise-managed-authorization.md) | ការដោះដូរថូខឹន `audience`, grant អ្នកកាន់ JWT, ID-JAG ត្រូវបានម៉ាស៊ីនមេ MCP បដិសេធ |
| [04 មិនបានផ្សព្វផ្សាយផ្នែកបន្ថែម](transcripts/04-extension-not-advertised.md) | គ្មានសំណើទៅ IdP, ប្រើលំហូរលេខកូដអនុញ្ញាតជាវិធីបម្រុងទុក |
| [05 ការស្វែងរក issuer ដែលមាន path](transcripts/05-pathful-issuer-discovery.md) | ចម្លើយចំនួនពីរ `404` បន្ទាប់មកទទួល metadata នៅ URL ទីបី |
| [06 ថូខឹនធ្វើឱ្យស្រស់ត្រូវបានបដិសេធ](transcripts/06-refresh-token-declined.md) | `offline_access` ដែលបានស្នើសុំ, `notes:read` ដែលបានផ្តល់, ការផ្ទៀងផ្ទាត់សិទ្ធិឡើងវិញ |
| [07 ការចុះឈ្មោះម៉ាស៊ីនភ្ញៀវ](transcripts/07-client-registration.md) | CIMD, សំណើ DCR ដែលត្រូវបានបដិសេធ បន្ទាប់មក `application_type` `native` |

### លទ្ធផលដែលរំពឹងទុក

របាយការណ៍ត្រូវបានសង្ខេបនៅទីនេះ៖ គន្លឹះខ្លះត្រូវបានលុបចេញ ហើយតម្លៃនីមួយៗដែលបង្ហាញ
ត្រូវគ្នាយ៉ាងពិតប្រាកដនឹងការបង្ហាញសាកល្បង។ តេស្តមួយពិនិត្យប្លុកនេះជាមួយ `demo.py`.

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

## ផ្ទៀងផ្ទាត់ឥរិយាបថ

ពី `solution/python`សូមដំណើរការ៖

```powershell
python -W error -m pytest -q
```

រំពឹងថានឹងមានតេស្តជោគជ័យចំនួន 33។ តេស្តនីមួយៗបញ្ចប់ដោយការធ្វើសវនកម្ម ដែលអានកំណត់ហេតុ
សំណើ ពិនិត្យថូខឹននីមួយៗដែលបានចេញ ឬទទួលយក ហើយផ្ទៀងផ្ទាត់វាជាមួយ
ដែនកំណត់ដែលយកពីការកំណត់រចនាសម្ព័ន្ធ៖ ស្កូបដែលម៉ាស៊ីនមេ MCP នីមួយៗកំណត់ ប្រាក់កំណត់របស់សេវាកម្មនីមួយៗ និង
គោលការណ៍ IdP របស់ក្រុមនីមួយៗ។ ការធ្វើឱ្យស្រស់ក៏ត្រូវបានពិនិត្យផងដែរ
ជាមួយសិទ្ធិផ្តល់ដែលវាមកពី។ ដូច្នេះ គ្មានតេស្តណាអាចជោគជ័យបានទេ ខណៈដែលលំហូរណាមួយលួច
ពង្រីកសិទ្ធិចូលប្រើ ហើយតេស្តមេមួយបញ្ជាក់ថាការធ្វើសវនកម្មចាប់បានការពង្រីកគ្រប់ប្រភេទ។

| លក្ខណៈវិនិច្ឆ័យ | តេស្ត |
| --- | --- |
| អ្នកចេញ និងទស្សនិកជនក្នុងដ្យាក្រាមផ្លាស់ប្តូរ ID-JAG ត្រូវគ្នានឹងថូខឹនពិតប្រាកដ | `test_c1_id_jag_exchange_issuers_and_audiences` |
| អ្នកចេញ និងទស្សនិកជនក្នុងដ្យាក្រាមកិច្ចសន្យា client credentials ត្រូវគ្នានឹងថូខឹនពិតប្រាកដ | `test_c1_client_credentials_contract_issuers_and_audiences` |
| តារាងអត្តសញ្ញាណសេវាកម្មធៀបនឹងការផ្ទេរសិទ្ធិអ្នកប្រើប្រាស់ ត្រូវគ្នានឹងទិន្នន័យសាកល្បង | `test_c2_service_identity_versus_user_delegation_table` |
| មានតែទិន្នន័យមេតាក្នុងស្រុកប៉ុណ្ណោះ ដោយបិទ socket | `test_c3_all_metadata_comes_from_local_fixtures` |
| អ្នកចេញមានផ្លូវ៖ បញ្ចូល រួចបន្ថែម តាមលំដាប់ SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| ម៉ាស៊ីនមេផ្តល់សិទ្ធិបដិសេធថូខឹនធ្វើឱ្យស្រស់ ហើយម៉ាស៊ីនភ្ញៀវផ្ទៀងផ្ទាត់សិទ្ធិឡើងវិញដោយប្រើស្កូបដដែល | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| ការផ្ទេរសិទ្ធិអ្នកប្រើប្រាស់ជាមួយ PKCE និង `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| មានទស្សនិកជនបីផ្សេងគ្នា ហើយម៉ាស៊ីនមេ MCP មិនដែលទទួលយក ID-JAG ទេ | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ថូខឹនដែលមានទស្សនិកជនខុសត្រូវបានបដិសេធ | `test_wrong_audience_token_rejected` |
| ការប្តូរទៅប្រើជម្រើសបម្រុង នៅពេលមិនមានការផ្សព្វផ្សាយ EMA | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| មិនគាំទ្រ client credentials | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ភាពមិនត្រូវគ្នាត្រូវបានបដិសេធមុនសំណើថូខឹន | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| ការត្រួតពិនិត្យអ្នកចេញទាំងបីខុសគ្នាពីគ្នា | `test_three_issuer_checks_are_distinct` |
| ការធ្វើឱ្យស្រស់មិនពង្រីកស្កូបឡើយ | `test_refresh_never_broadens_scope` |
| EMA បន្តសុពលភាពដោយប្រើ ID-JAG ថ្មី មិនមែនថូខឹនធ្វើឱ្យស្រស់ទេ | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| ម៉ាស៊ីនមេផ្តល់សិទ្ធិបដិសេធ ID-JAG ដែលមិនត្រឹមត្រូវ៖ ខុស `aud`, `resource`, `client_id`, `typ`, ឬសោចុះហត្ថលេខា ផុតកំណត់ គ្មានប្រធានបទ ឬស្កូបលើសពី ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP អនុវត្តគោលការណ៍ក្រុម និងច្បាប់ទស្សនិកជន នៅពេលផ្លាស់ប្តូរថូខឹន | `test_idp_enforces_policy_on_token_exchange` |
| client credentials ស្ថិតក្នុងដែនកំណត់របស់សេវាកម្មនីមួយៗ | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| ចំណុចបញ្ចប់ថូខឹនទាំងពីរបដិសេធវិធីសាស្ត្រផ្ទៀងផ្ទាត់អត្តសញ្ញាណម៉ាស៊ីនភ្ញៀវច្រើនជាមួយ HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` និង `Mcp-Name` ត្រូវតែត្រូវគ្នានឹងតួសំណើ | `test_mcp_request_headers_must_match_body` |
| ព័ត៌មានសម្ងាត់ដែលចងភ្ជាប់នឹងអ្នកចេញ | `test_credentials_keyed_by_issuer_after_server_moves` |
| លំដាប់ចុះឈ្មោះ, CIMD និង DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| អ្នកផ្តល់សេវា SDK Python របស់ MCP ដំណើរការជាមួយទិន្នន័យសាកល្បង | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| ការធ្វើសវនកម្មចាប់បានការពង្រីក | `test_audit_detects_each_kind_of_broadening` |
| ប្រតិចារឹក និង README នេះត្រូវគ្នានឹងទិន្នន័យសាកល្បង | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

កំណែ [TypeScript](solution/typescript/README.md) ដំណើរការតេស្តដោយប្រើ
ការធ្វើសវនកម្មដូចគ្នា។ ពី `solution/typescript`សូមដំណើរការ `npm ci`, `npm run build`និង
`npm test`។ ពួកវាគ្របដណ្តប់លើទស្សនិកជនទាំងបី ការបដិសេធទស្សនិកជនខុស ការប្តូរទៅប្រើ
ជម្រើសបម្រុង និងការបរាជ័យស្អាត ភាពមិនត្រូវគ្នា RFC 9207 `iss` ថូខឹនធ្វើឱ្យស្រស់ដែលត្រូវបានបដិសេធ ការរកឃើញផ្លូវមានឈ្មោះ និង
ព័ត៌មានសម្ងាត់ដែលចងភ្ជាប់នឹងអ្នកចេញ។

## សាកល្បងជាមួយ tenant ពិត

ដើម្បីធ្វើម្តងទៀតនូវការសាកល្បងនេះជាមួយអ្នកផ្តល់អត្តសញ្ញាណពិត សូមពិនិត្យទិន្នន័យមេតា
ដែលបានបោះពុម្ពផ្សាយរបស់វាជាមុន។ សូមរកមើល `authorization_grant_profiles_supported` នៅលើម៉ាស៊ីនមេផ្តល់សិទ្ធិ MCP
និង `identity_chaining_requested_token_types_supported`
នៅលើ IdP។ ប្រសិនបើខ្វះណាមួយ នោះអ្នកផ្តល់សេវាមិនគាំទ្រ EMA ទេ ហើយ
ម៉ាស៊ីនភ្ញៀវរបស់អ្នកគួរតែប្តូរទៅជម្រើសបម្រុងដូចក្នុងប្រតិចារឹក 04។ បន្ទាប់មកប្រៀបធៀបថូខឹនដែលបានឌិកូដ
ជាមួយតារាងក្នុង [ថូខឹនទាំងអស់ក្នុងការសាកល្បង](#every-token-in-the-lab).

> [!NOTE]
> ការសាកល្បងនេះមិនទាន់ត្រូវបានដំណើរការជាមួយ Microsoft Entra ID, Okta ឬ IdP
> ដែលបង្ហោះនៅកន្លែងណាមួយផ្សេងទៀតទេ។ ថាតើអ្នកផ្តល់សេវាណាមួយចេញ ID-JAG ឬអត់ ហើយចេញជាមួយ claim ណាខ្លះ គឺ
> **មិនទាន់បានផ្ទៀងផ្ទាត់** នៅទីនេះ។ [មេរៀន Entra ID](../mcp-security-entra/README.md)
> បង្ហាញការរៀបចំផ្ទេរសិទ្ធិអ្នកប្រើប្រាស់ដែលដំណើរការជាមួយ tenant ពិត។

## អ្វីដែលការសាកល្បងនេះមិនបានផ្ទៀងផ្ទាត់

ចំណុចទាំងនេះស្ថិតក្រៅវិសាលភាពដែលតេស្តបានដំណើរការ ហើយចំណុចនីមួយៗត្រូវបានសម្គាល់ថា **មិនទាន់បានផ្ទៀងផ្ទាត់**:

- ឥរិយាបថរបស់អ្នកផ្តល់អត្តសញ្ញាណពិត រួមទាំង Microsoft Entra ID និង Okta។
- បណ្តាញ និង TLS ពិត។ សំណើទាំងអស់ជាការហៅមុខងារក្នុងដំណើរការតែមួយ។
- ផ្នែកខ្លះនៃការសាកល្បង Python ដែលកំណែ TypeScript មិនបានធ្វើឡើងវិញ ដូចជា
  តេស្តអ្នកផ្តល់សេវា SDK និងការចុះឈ្មោះ CIMD និង DCR។ README របស់វារាយបញ្ជីចំណុចទាំងនោះ។
- ការត្រួតពិនិត្យ Markdown lint និងការបង្ហាញ Mermaid នៃ README នេះ។
- ការអនុលោមពេញលេញរបស់ម៉ាស៊ីនមេ MCP។ ម៉ាស៊ីនមេទិន្នន័យសាកល្បងឆ្លើយតប `tools/call` តែប៉ុណ្ណោះ។
  វត្ថុ capabilities របស់វាគឺជាវត្ថុដែលលទ្ធផល `server/discover` នឹងមាន
  ប៉ុន្តែវាមិនផ្តល់សេវាកម្ម `server/discover` method ទេ។
- ការអះអាង SAML ឬថូខឹនធ្វើឱ្យស្រស់របស់ IdP ជាប្រធានបទនៃការផ្លាស់ប្តូរថូខឹន។
- ការគ្រប់គ្រងសោសម្រាប់ប្រើប្រាស់ក្នុងប្រព័ន្ធផលិតកម្ម។ ទិន្នន័យសាកល្បងបង្កើតសោបណ្តោះអាសន្ននៅពេលចាប់ផ្តើម។

## ទំនាក់ទំនងជាមួយមេរៀនផ្សេងទៀត

- [សុវត្ថិភាព MCP](../../02-Security/README.md) ណែនាំ OAuth សម្រាប់ MCP និងមាន
  គំរូ CIMD និង DCR ជា TypeScript។
- [Entra ID](../mcp-security-entra/README.md) ចេញ
  ថូខឹនចូលប្រើ Entra ទូទៅសម្រាប់ការផ្ទេរសិទ្ធិអ្នកប្រើប្រាស់។ វាមិនបង្ហាញការផ្លាស់ប្តូរ ID-JAG ទេ។
- [ការបង្ហាញ OAuth 2.0](../mcp-oauth2-demo/README.md) ដំណើរការ
  ម៉ាស៊ីនមេផ្តល់សិទ្ធិ Spring ជាមួយ `client_credentials`។ វាមានមុនកិច្ចសន្យារបស់
  ផ្នែកបន្ថែម client credentials ដូចជា audience របស់ client assertion។

## ប្រភពឯកសារយោង

បានពិនិត្យនៅថ្ងៃទី 2026-12-03 ធៀបនឹងទំព័រដែលបានបោះពុម្ពផ្សាយខាងក្រោម។ ផ្នែកបន្ថែមការផ្តល់សិទ្ធិ
ទាំងពីរត្រូវបានចុះបញ្ជីថា **មានស្ថិរភាព** នៅក្នុង
[ទិដ្ឋភាពទូទៅនៃផ្នែកបន្ថែម](https://modelcontextprotocol.io/extensions/overview).

### ប្រភពមានអានុភាព

| ប្រធានបទ | ប្រភព | ស្ថានភាព |
| --- | --- | --- |
| EMA៖ ការផ្លាស់ប្តូរថូខឹន `audience` និង `resource` (ត្រូវតែ)ទស្សនិកជនថូខឹនចូលប្រើ (ត្រូវតែ)ការរកឃើញតាមរយៈ `authorization_grant_profiles_supported` | [ទិដ្ឋភាពទូទៅ EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [លក្ខណៈបច្ចេកទេស EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) ផ្នែក 4, 5.1, 6 | SEP-990, មានស្ថិរភាព |
| ទម្រង់ ID-JAG, `typ` `oauth-id-jag+jwt`, គ្មានថូខឹនធ្វើឱ្យស្រស់ (មិនគួរ)ទិន្នន័យមេតា IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) ផ្នែក 4.4.1, 4.4.3, 7 | សេចក្តីព្រាងអ៊ីនធឺណិតរបស់ IETF |
| Client credentials៖ assertion `iss`, `sub`, និង `aud` (មានតែអ្នកចេញប៉ុណ្ណោះ), សមត្ថភាពម៉ាស៊ីនភ្ញៀវនៅក្នុង `_meta`, ការផ្សព្វផ្សាយជាជម្រើសពីម៉ាស៊ីនមេ | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [លក្ខណៈបច្ចេកទេស 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, មានស្ថិរភាព |
| ផ្នែកបន្ថែមជាជម្រើស៖ ប្តូរទៅជម្រើសបម្រុង ឬបដិសេធនៅពេលមិនគាំទ្រ | [ទិដ្ឋភាពទូទៅនៃផ្នែកបន្ថែម](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | បច្ចុប្បន្ន |
| លំដាប់រកឃើញអ្នកចេញដែលមានផ្លូវ (ត្រូវតែ)អ្នកចេញទិន្នន័យមេតាពិតប្រាកដ (ត្រូវតែ) | [ការរកឃើញម៉ាស៊ីនមេផ្តល់សិទ្ធិ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (អាច), មិនសន្មត់ថាមានថូខឹនធ្វើឱ្យស្រស់ទេ (មិនត្រូវ)មិនមាននៅក្នុងទិន្នន័យមេតាធនធានទេ (មិនគួរ) | [ថូខឹនធ្វើឱ្យស្រស់](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| សំណើ step-up សុំស្កូបរួមបញ្ចូលគ្នា | [លំហូរការផ្តល់សិទ្ធិ Step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| ការឆ្លើយតបការផ្តល់សិទ្ធិ `iss` ការផ្ទៀងផ្ទាត់ (ត្រូវតែ), មិនធ្វើឱ្យមានទម្រង់ស្តង់ដារ (មិនត្រូវ) | [ការផ្ទៀងផ្ទាត់ការឆ្លើយតបការផ្តល់សិទ្ធិ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| លំដាប់ចុះឈ្មោះ (គួរ), `application_type` (ត្រូវតែ), ព័ត៌មានសម្ងាត់ដែលចងភ្ជាប់នឹងអ្នកចេញ (ត្រូវតែ) | [ការចុះឈ្មោះម៉ាស៊ីនភ្ញៀវ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR ត្រូវបានលែងប្រើ |
| ការធ្វើឱ្យស្រស់មិនអាចពង្រីកស្កូបបានទេ | [RFC 6749 ផ្នែក 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL ទិន្នន័យមេតា និងអ្នកចេញត្រូវគ្នា | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) ផ្នែក 3.1 និង 3.3 | RFC |
| ថូខឹនចូលប្រើ `typ` `at+jwt` និង `iss` និង `aud` ការត្រួតពិនិត្យ | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) ផ្នែក 4 | RFC |
| ការផ្លាស់ប្តូរថូខឹន, JWT bearer grant និង client assertions, PKCE, សូចនាករធនធាន, ទិន្នន័យមេតាធនធានដែលបានការពារ | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### ការអនុវត្តក្នុងការសាកល្បង មិនមែនលក្ខណៈបច្ចេកទេស

- កំហុស `user_delegation_required` និងច្បាប់ដែលថូខឹនសេវាកម្មមិនអាច
  ហៅឧបករណ៍អ្នកប្រើប្រាស់បាន គឺជាគោលការណ៍ម៉ាស៊ីនមេរបស់ការសាកល្បងនេះ។
- គោលការណ៍ក្រុមរបស់ IdP ប្រាក់កំណត់ស្កូបតាមសេវាកម្មនីមួយៗ និង
  ជម្រើសរបស់ម៉ាស៊ីនមេផ្តល់សិទ្ធិក្នុងការលុប `offline_access` គឺជាការកំណត់របស់ទិន្នន័យសាកល្បង។
- ការផ្ទៀងផ្ទាត់សិទ្ធិឡើងវិញដោយប្រើស្កូបដដែល បន្ទាប់ពីថូខឹនធ្វើឱ្យស្រស់ត្រូវបានបដិសេធ គឺជាការអនុវត្តប្រកបដោយសុវត្ថិភាព
  ដែលកើតចេញពីច្បាប់ «មិនត្រូវ» ខាងលើ។ លក្ខណៈបច្ចេកទេសមិនបាន
  កំណត់ថាម៉ាស៊ីនភ្ញៀវត្រូវធ្វើអ្វីបន្ទាប់ទេ។
- ការបដិសេធ client ID ដែលត្រូវគ្នានឹងប្រធានបទអ្នកប្រើប្រាស់ ការបដិសេធ assertion ដែលបានប្រើឡើងវិញ
  និងការកំណត់អាយុកាល assertion ត្រឹម 300 វិនាទី គឺជាជម្រើស
  សម្រាប់ពង្រឹងសុវត្ថិភាព។
- `X-Fixture-User` ជំនួសឱ្យសម័យប្រើកម្មវិធីរុករក។ ម៉ាស៊ីនមេផ្តល់សិទ្ធិពិតប្រាកដ
  ប្រើខូឃី និងទំព័រចូលគណនី។

ត្រឡប់ទៅ [ប្រធានបទកម្រិតខ្ពស់](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
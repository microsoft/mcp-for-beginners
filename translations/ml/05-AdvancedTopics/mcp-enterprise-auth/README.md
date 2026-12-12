# ഈ ടോക്കൺ ആരാണ് നൽകിയതും, ഇത് ആർക്കുവേണ്ടിയുള്ളതുമാണ്?

> ഈ പാഠഭാഗം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഓരോ ആക്സസ് ടോക്കണും രണ്ട് ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുന്നു: ഇത് ആരാണ് നൽകിയതും, ആർക്കുവേണ്ടിയുള്ളതുമാണ്. ഈ
ലാബിൽ, പ്രാദേശിക ഫിക്‌സ്ചറുകൾക്കെതിരെ, MCP സെർവറിനായി ടോക്കൺ നേടാനുള്ള മൂന്ന് രീതികൾ നിങ്ങൾ
ഒപ്പം പ്രവർത്തിപ്പിക്കുന്നു. തുടർന്ന് ഓരോ ടോക്കണിലെയും issuer (`iss`), subject
(`sub`), audience (`aud`)എന്നിവ പരിശോധിക്കുകയും, ഈ രണ്ട് ചോദ്യങ്ങളിൽ ഏതെങ്കിലുമൊന്നിന് തെറ്റായ ഉത്തരം നൽകുന്ന ടോക്കണുകൾ സെർവറുകൾ നിരസിക്കുന്നത്
നിരീക്ഷിക്കുകയും ചെയ്യുന്നു.

ഒരു ഓഫീസ് കെട്ടിടത്തെക്കുറിച്ച് ചിന്തിക്കുക. ഒരു **സന്ദർശക ബാഡ്ജ്** ഉപയോക്തൃ പ്രതിനിധീകരണമാണ്: സന്ദർശകൻ സൈൻ ഇൻ ചെയ്തശേഷം, റിസപ്ഷൻ
ഒരു അതിഥിക്കായി, ഒരു നിലയിലേക്ക് പോകാനായി അത് അച്ചടിക്കുന്നു. ഒരു **വിതരണ
വാൻ പാസ്** ക്ലയന്റ് ക്രെഡൻഷ്യലുകളാണ്: അത് ഒരു വാഹനത്തെ അകത്തേക്ക് കടത്തിവിടും, പക്ഷേ അതിനു പിന്നിൽ ഒരു വ്യക്തിയുമില്ല.
അതിനാൽ അതിന് ആരുടെയും ഓഫീസ് തുറക്കാനാവില്ല. ഒരു **ജീവനക്കാരന്റെ ബാഡ്ജ്** ആസ്ഥാന
ഓഫീസ് നൽകുന്നതാണ് Enterprise-Managed Authorization (EMA): ആസ്ഥാന ഓഫീസ് ജീവനക്കാരന് ഉറപ്പുനൽകുന്നു, കൂടാതെ പ്രാദേശിക റിസപ്ഷൻ ആ കത്ത് നിലയിലേക്കുള്ള ബാഡ്ജാക്കി മാറ്റുന്നു. ആരും
വാതിൽ നേരിട്ട് തുറക്കാൻ ആസ്ഥാന ഓഫീസിന്റെ കത്ത് ഉപയോഗിക്കുന്നില്ല.
ആസ്ഥാന ഓഫീസിന്റെ കത്ത് ഉപയോഗിച്ച് ആരും നേരിട്ട് വാതിൽ തുറക്കുന്നില്ല.

ഈ ലാബിൽ രണ്ട് Stable ഓതറൈസേഷൻ എക്സ്റ്റൻഷനുകളും, ക്ലയന്റുകൾ മെറ്റാഡാറ്റ കണ്ടെത്തുന്ന രീതിയിലെ ഒരു മാറ്റവും, ടോക്കണുകൾ ദുരുപയോഗം ചെയ്യാതിരിക്കാൻ സഹായിക്കുന്ന പരിശോധനകളും ഉൾപ്പെടുന്നു:
ടോക്കണുകളുടെ ദുരുപയോഗം തടയുന്ന പരിശോധനകളും:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [ഓതറൈസേഷൻ സെർവർ കണ്ടെത്തൽ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  പാത്തുള്ള issuers-നായി (SEP-2351)
- [റിഫ്രഷ് ടോക്കണുകൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ഓതറൈസേഷൻ സെർവർ നൽകാതിരിക്കാൻ തീരുമാനിക്കാവുന്നവ (SEP-2207)
- ഓതറൈസേഷൻ പ്രതികരണത്തിലെ issuer പരിശോധനകൾ
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), കൂടാതെ ക്ലയന്റ്
  ക്രെഡൻഷ്യലുകൾ ഓരോ issuer-നും പ്രത്യേകം സൂക്ഷിക്കൽ

> [!IMPORTANT]
> ഇവിടെയുള്ളതെല്ലാം പഠനത്തിനുള്ള ഫിക്‌സ്ചറുകളാണ്. ഐഡന്റിറ്റി പ്രൊവൈഡറും ഓതറൈസേഷൻ
> സെർവറുകളും MCP സെർവറുകളും താൽക്കാലിക
> ES256 കീകളും നിശ്ചിത ക്ലോക്കും ഉപയോഗിച്ച് ടോക്കണുകളിൽ ഒപ്പിടുന്ന Python ഒബ്ജക്റ്റുകളാണ്. അഭ്യർത്ഥനകളൊന്നും പ്രോസസിന് പുറത്തേക്ക് പോകുന്നില്ല. ഈ
> ഫിക്‌സ്ചറുകൾ പ്രൊഡക്ഷനിലേക്ക് പകർത്തരുത്. പകരം നിങ്ങളുടെ ഐഡന്റിറ്റി പ്രൊവൈഡറും MCP SDK-യും ഉപയോഗിക്കുക.

## പഠനലക്ഷ്യങ്ങൾ

- മൂന്ന് ഫ്ലോകൾ വരച്ചുകാണിക്കുക: authorization code-ഉം PKCE-യും ഉപയോഗിച്ചുള്ള ഉപയോക്തൃ പ്രതിനിധീകരണം,
  മെഷീൻ-ടു-മെഷീൻ (M2M) ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് എക്സ്റ്റൻഷൻ ഉപയോഗിച്ചുള്ള ഫ്ലോ, കൂടാതെ EMA
  ഒരു ഐഡന്റിറ്റി അസർഷനെ ആക്സസ് ടോക്കണായി മാറ്റുന്ന പ്രക്രിയ.
- ഓരോ ഫ്ലോയിലെയും എല്ലാ ടോക്കണുകളുടെയും issuer, subject, audience എന്നിവ പറയുകയും
  ID token, ID-JAG, access token എന്നിവയ്ക്ക് മൂന്ന്
  വ്യത്യസ്ത audiences ഉള്ളതെന്തുകൊണ്ടെന്ന് വിശദീകരിക്കുകയും ചെയ്യുക.
- ഒരു സർവീസ് ഐഡന്റിറ്റിയെയും എന്റർപ്രൈസ്
  ഐഡന്റിറ്റി പ്രൊവൈഡർ (IdP).
- പ്രതിനിധീകരിക്കുന്ന ഉപയോക്താവിനെയും താരതമ്യം ചെയ്യുക. ഓതറൈസേഷൻ സെർവർ ഒരു എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തുന്നില്ലെന്ന് കണ്ടെത്തി,
  കോർ ഫ്ലോയിലേക്ക് മടങ്ങുകയോ വൃത്തിയായി പരാജയപ്പെടുകയോ ചെയ്യുക.
- MCP ആവശ്യപ്പെടുന്ന ക്രമത്തിൽ, പാത്തുള്ള issuer-നുള്ള മെറ്റാഡാറ്റ URL-കൾ നിർമ്മിക്കുക.
- റിഫ്രഷ് ടോക്കൺ നൽകാൻ വിസമ്മതിക്കുന്ന ഓതറൈസേഷൻ സെർവറിനെ കൈകാര്യം ചെയ്യുക,
  കൂടുതൽ ആക്സസ് ആവശ്യപ്പെടാതെ.
- മൂന്ന് issuer പരിശോധനകൾ വേർതിരിച്ചറിയുക: മെറ്റാഡാറ്റ issuer, ഓതറൈസേഷൻ പ്രതികരണ
  issuer, ആക്സസ് ടോക്കൺ issuer.
- ഓതറൈസേഷൻ സെർവർ issuer അനുസരിച്ച് ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ സൂക്ഷിക്കുകയും,
  ശുപാർശ ചെയ്യുന്ന ക്രമത്തിൽ രജിസ്റ്റർ ചെയ്യുകയും ചെയ്യുക.

## മുൻവ്യവസ്ഥകൾ

OAuth വിഭാഗങ്ങൾ വായിക്കുക: [MCP security](../../02-Security/README.md).
[Entra ID lesson](../mcp-security-entra/README.md) യും
[OAuth 2.0 demo](../mcp-oauth2-demo/README.md) യും യഥാർത്ഥ ടെനന്റും Spring
ഓതറൈസേഷൻ സെർവറും കാണിക്കുന്നു. ഈ ലാബിന് അവയൊന്നും ആവശ്യമില്ല.

| ഭാഷ | റൺടൈം | പിൻ ചെയ്ത SDK | നിർദ്ദേശങ്ങൾ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python പരിഹാരം](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | ഒന്നുമില്ല; TypeScript `6.0.3` ബിൽഡിനായി | [TypeScript പരിഹാരം](solution/typescript/README.md) |
| HTTP | ഏതെങ്കിലും Markdown വ്യൂവർ | ഒന്നുമില്ല | [ട്രാൻസ്ക്രിപ്റ്റുകൾ](#run-the-lab) |

ക്ലൗഡ് വിഭവങ്ങളോ അക്കൗണ്ടുകളോ നെറ്റ്‌വർക്ക് ആക്‌സസോ ആവശ്യമില്ല. TypeScript
പോർട്ട് അതേ പ്രാദേശിക issuers ഉപയോഗിച്ച് കോർ കരാർ പ്രവർത്തിപ്പിക്കുന്നു. അത്
എല്ലാ Python ടെസ്റ്റുകളും ആവർത്തിക്കുന്നില്ല; README കാണുക.

60 മുതൽ 90 മിനിറ്റ് വരെ സമയം കണക്കാക്കുക.

## പങ്കാളികളെ പരിചയപ്പെടുക

| പങ്കാളി | ഐഡന്റിഫയർ | പങ്ക് |
| --- | --- | --- |
| എന്റർപ്രൈസ് IdP | `https://idp.example.com` | ഉപയോക്താക്കളെ സൈൻ ഇൻ ചെയ്യിക്കുകയും ID token-ുകളും ID-JAG-കളും നൽകുകയും ചെയ്യുന്നു |
| MCP ഓതറൈസേഷൻ സെർവർ, ടെനന്റ് 1 | `https://auth.example.com/tenant1` | രണ്ട് MCP സെർവറുകൾക്കുമായി ആക്സസ് ടോക്കണുകൾ നൽകുന്നു. ഇതിന്റെ issuer-ന് ഒരു പാത്തുണ്ട്. |
| MCP ഓതറൈസേഷൻ സെർവർ, ടെനന്റ് 2 | `https://auth.example.com/tenant2` | notes സെർവർ മാറ്റുമ്പോൾ മാത്രം ഉപയോഗിക്കുന്നു |
| MCP സെർവർ A | `https://mcp.example.com/notes` | കുറിപ്പുകൾക്കുള്ള ടൂളുകൾ: `list_my_notes`, `create_note`, `index_stats` |
| MCP സെർവർ B | `https://mcp.example.com/reports` | റിപ്പോർട്ടുകൾക്കുള്ള ടൂൾ: `nightly_summary` |
| ഉപയോക്താക്കൾ | `00u-alice` (ഫിനാൻസ്), `00u-bob` (സെയിൽസ്) | എന്റർപ്രൈസ് നയം ഫിനാൻസിന് വായിക്കാനും എഴുതാനും, സെയിൽസിന് വായിക്കാൻ മാത്രം അനുമതി നൽകുന്നു |

ക്ലയന്റുകൾ `notes-desktop` (ഉപയോക്താവ് സൈൻ ഇൻ ചെയ്യുന്ന ഡെസ്ക്ടോപ്പ് ആപ്പ്),
`notes-agent` (എന്റർപ്രൈസ് IdP ഉറപ്പുനൽകുന്ന AI ഏജന്റ്), കൂടാതെ രണ്ട് സേവനങ്ങൾ
ഉപയോക്താവില്ലാത്തവ: `notes-indexer` കൂടാതെ `nightly-report-bot`.

## ആക്സസ് ടോക്കൺ നേടാനുള്ള മൂന്ന് വഴികൾ

### authorization code-ഉം PKCE-യും ഉപയോഗിച്ചുള്ള ഉപയോക്തൃ പ്രതിനിധീകരണം

ഇതാണ് കോർ MCP ഫ്ലോ. ആലീസ് ഒരു ഡെസ്ക്ടോപ്പ് ആപ്പ് ഉപയോഗിക്കുന്നു. ആപ്പ് അവളുടെ ബ്രൗസറിനെ PKCE ചലഞ്ചോടുകൂടി MCP ഓതറൈസേഷൻ സെർവറിലേക്ക്
അയയ്ക്കുന്നു
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) കൂടാതെ ഒരു `resource`
പാരാമീറ്റർ ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) MCP സെർവറിനെ സൂചിപ്പിക്കുന്ന
പാരാമീറ്ററും അയയ്ക്കുന്നു. തിരികെ ലഭിക്കുന്ന ആക്സസ് ടോക്കൺ ആലീസിനെക്കുറിച്ചും ആ ഒരു
സെർവറിനുവേണ്ടിയുമാണ്.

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

അത് `create_note` തിരികെ നൽകുമ്പോൾ `403 insufficient_scope`, ആപ്പ്
[step-up flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
പ്രവർത്തിപ്പിക്കുകയും, മുമ്പ് ആവശ്യപ്പെട്ടതും ചലഞ്ച്
സൂചിപ്പിക്കുന്നതുമായ അനുമതികളുടെ സംയുക്തം ആവശ്യപ്പെടുകയും (SEP-2350)ചെയ്യുന്നു. കാണുക: [ട്രാൻസ്ക്രിപ്റ്റ് 01](transcripts/01-user-delegation.md).

### ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് എക്സ്റ്റൻഷൻ ഉപയോഗിച്ചുള്ള മെഷീൻ-ടു-മെഷീൻ

രാത്രികാല ജോലിക്ക് ഉപയോക്താവില്ല. ഒപ്പിട്ട ക്ലയന്റ് അസർഷൻ ഉപയോഗിച്ച് അത് സ്വന്തം ഐഡന്റിറ്റി
തെളിയിക്കുന്നു ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) കൂടാതെ
the `client_credentials` grant ഉപയോഗിക്കുന്നു. ബ്രൗസറോ സമ്മത സ്ക്രീനോ ഇല്ല.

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

കാണുക: [ട്രാൻസ്ക്രിപ്റ്റ് 02](transcripts/02-client-credentials.md). ഇതിൽ
`notes-indexer`ക്ലയന്റ് സീക്രട്ട് ഉപയോഗിച്ച് ഓതന്റിക്കേറ്റ് ചെയ്യുന്ന രണ്ടാമത്തെ സേവനവും കാണിക്കുന്നു.

### എന്റർപ്രൈസ് മാനേജ്ഡ് ഓതറൈസേഷൻ

ആലീസ് തന്റെ കമ്പനിയുടെ IdP വഴി ഇതിനകം ഒരു AI ഏജന്റിൽ സൈൻ ഇൻ ചെയ്തിട്ടുണ്ട്; അതിനാൽ ഏജന്റിന്റെ കൈവശം അവളുടെ ID token ഉണ്ട്. ആ ID token ഒരു
ഐഡന്റിറ്റി അസർഷൻ JWT ഓതറൈസേഷൻ ഗ്രാന്റായി
മാറ്റാൻ ഏജന്റ് IdP-യോട് ആവശ്യപ്പെടുന്നു (ID-JAG) ടോക്കൺ എക്സ്ചേഞ്ച് ഉപയോഗിച്ച്
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))ചെയ്യുന്നു. തുടർന്ന് അത്
JWT bearer grant ഉപയോഗിച്ച് ID-JAG-യെ MCP ഓതറൈസേഷൻ സെർവറിന് സമർപ്പിക്കുന്നു. ആലീസിന്
സമ്മത സ്ക്രീൻ കാണിക്കില്ല; ഏജന്റിന് എന്തുചെയ്യാമെന്ന് IdP-യുടെ നയമാണ് തീരുമാനിക്കുന്നത്.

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

കാണുക: [ട്രാൻസ്ക്രിപ്റ്റ് 03](transcripts/03-enterprise-managed-authorization.md). ഇതിലെ
അവസാന അഭ്യർത്ഥന ID-JAG നേരിട്ട് MCP സെർവറിന് അയയ്ക്കുന്നു; അത് അത് നിരസിക്കുന്നു.

## ഓരോ ടോക്കണിന്റെയും issuer-ഉം audience-ഉം പരിശോധിക്കുക

### ID-JAG എക്സ്ചേഞ്ചിലെ issuers-ഉം audiences-ഉം

മൂന്ന് ടോക്കണുകൾ, രണ്ട് issuers, മൂന്ന് audiences. ഓരോ ടോക്കണും അടുത്ത ഘട്ടത്തിൽ മാത്രമേ
ഉപയോഗിക്കാനാകൂ. ലേബലുകൾ ഫിക്‌സ്ചറിൽ നിന്നുള്ള യഥാർത്ഥ claim മൂല്യങ്ങളാണ്; ഒരു ടെസ്റ്റ്
അവയെ നെറ്റ്‌വർക്കിലൂടെ അയച്ച ടോക്കണുകളുമായി താരതമ്യം ചെയ്യുന്നു.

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

- ആ **ID token**'ന്റെ audience SSO ക്ലയന്റാണ് (`notes-agent-sso`). ഇത് തെളിയിക്കുന്നത്
  ആലീസ് ഏജന്റിൽ സൈൻ ഇൻ ചെയ്തു എന്നാണ്. മറ്റൊരിടത്തും ഇത് പ്രയോജനപ്പെടില്ല.
- ആ **ID-JAG**'ന്റെ audience MCP ഓതറൈസേഷൻ സെർവറിന്റെ issuer ആണ്. EMA
  സ്‌പെസിഫിക്കേഷൻ പറയുന്നത്, ടോക്കൺ എക്സ്ചേഞ്ചിലെ `audience` "**MUST** എന്നത് issuer
  Identifier of the Resource Authorization Server" ആയിരിക്കണമെന്നും, `resource`സജ്ജീകരിച്ചിട്ടുണ്ടെങ്കിൽ,
  "**MUST** എന്നത് Resource Identifier of the MCP Server" ആയിരിക്കണമെന്നും ആണ്
  ([EMA section 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- ആ **ആക്സസ് ടോക്കണിന്റെ**'audience MCP സെർവറാണ്. ഓതറൈസേഷൻ സെർവർ അത്
  "**MUST**" ID-JAG-യിലെ `resource` claim
  ൽ തിരിച്ചറിഞ്ഞ MCP സെർവറിലേക്ക് മാത്രമായി പരിമിതപ്പെടുത്തണം" (EMA section 5.1).

MCP സെർവർ സ്വീകരിക്കുന്നത് സ്വന്തം `at+jwt` ടോക്കണുകൾ
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) ൽ നിർവചിച്ചിരിക്കുന്നതും, സ്വന്തം
ഓതറൈസേഷൻ സെർവറിൽ നിന്നുള്ളതും, അതിൽ താനേ audience ആയിരിക്കുന്നതുമായ ടോക്കണുകളാണ്. അതുകൊണ്ടാണ് ആലീസ് രണ്ടിന്റെയും subject ആയിരുന്നാലും,
അത് ഒരിക്കലും ID-JAG സ്വീകരിക്കാത്തത്.

### ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് കരാറിലെ issuers-ഉം audiences-ഉം

M2M-ൽ, ക്ലയന്റ് സ്വന്തം അസർഷൻ നൽകുന്നു; ഉപയോക്താവ് എവിടെയും ഇല്ല.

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

ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് എക്സ്റ്റൻഷൻ പറയുന്നത്, അസർഷന്റെ `iss` യും `sub` യും
ക്ലയന്റ് ID ആയിരിക്കണമെന്നും, അതിന്റെ `aud` ഓതറൈസേഷൻ സെർവറിന്റെ issuer identifier ആയിരിക്കണമെന്നും,
ടോക്കൺ എൻഡ്‌പോയിന്റ് URL അല്ല, "ഏക മൂല്യം" എന്ന നിലയിൽ ആയിരിക്കണമെന്നും ആണ്
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
ടോക്കൺ എൻഡ്‌പോയിന്റിനെ ലക്ഷ്യമാക്കിയ അസർഷൻ ഫിക്‌സ്ചർ നിരസിക്കുന്നു; വീണ്ടും ഉപയോഗിച്ച അസർഷനും
അത് നിരസിക്കുന്നു.

### ലാബിലെ എല്ലാ ടോക്കണുകളും

| ടോക്കൺ | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | ആർക്കുവേണ്ടി പ്രവർത്തിക്കുന്നു | ആരാണ് പരിശോധിക്കുന്നത് |
| --- | --- | --- | --- | --- | --- |
| ഉപയോക്തൃ പ്രതിനിധീകരണ ആക്സസ് ടോക്കൺ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ആലീസ്, ഇതിലൂടെ: `notes-desktop` | MCP സെർവർ A |
| ക്ലയന്റ് അസർഷൻ | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | ആർക്കുവേണ്ടിയുമല്ല. ഇത് ക്ലയന്റിന്റെ ഐഡന്റിറ്റി തെളിയിക്കുന്നു. | MCP ഓതറൈസേഷൻ സെർവർ |
| ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് ആക്സസ് ടോക്കൺ | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | സേവനം തന്നെയാണ് | MCP സെർവർ B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | ആലീസ്, ഏജന്റിൽ സൈൻ ഇൻ ചെയ്യുമ്പോൾ | ഏജന്റ് |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | ആലീസ്, ഇതിലൂടെ: `notes-agent` | MCP ഓതറൈസേഷൻ സെർവർ |
| EMA ആക്സസ് ടോക്കൺ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ആലീസ്, ഇതിലൂടെ: `notes-agent` | MCP സെർവർ A |

സെർവർ B-യ്ക്കുള്ള ടോക്കൺ സെർവർ A-യിൽ നിരസിക്കപ്പെടും. രണ്ട്
സെർവറുകളും audience ആയി ഉൾക്കൊള്ളുന്ന ടോക്കണും, ടെനന്റ് 2-ൽ നിന്നുള്ള ടോക്കണും, root issuer-നെ സൂചിപ്പിക്കുന്ന ടോക്കണും
`https://auth.example.com`അതുപോലെ നിരസിക്കപ്പെടും; കാലഹരണപ്പെട്ട ടോക്കണും നിരസിക്കപ്പെടും. ഓരോന്നിനും
`401 invalid_token`.

## സേവന ഐഡന്റിറ്റിയും ഉപയോക്തൃ പ്രതിനിധീകരണവും

രണ്ട് എക്സ്റ്റൻഷനുകളും ബ്രൗസർ ഒഴിവാക്കുന്നതിനാൽ അവയെ എളുപ്പം കുഴയ്ക്കാം. വ്യത്യാസം ഇതാണ്:
ടോക്കൺ ആരെക്കുറിച്ചാണ്. ഇവിടെ, `notes-indexer` ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ ഉപയോഗിക്കുന്നു;
`notes-agent` അതേ notes സെർവറിനെതിരെ EMA ഉപയോഗിക്കുന്നു.

| ചോദ്യം | ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ (സേവന ഐഡന്റിറ്റി) | എന്റർപ്രൈസ് മാനേജ്ഡ് ഓതറൈസേഷൻ (ഉപയോക്തൃ പ്രതിനിധീകരണം) |
| --- | --- | --- |
| എക്സ്റ്റൻഷൻ | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| ആരാണ് ആരംഭിക്കുന്നത് | ഉപയോക്താവില്ലാത്ത ഷെഡ്യൂൾ ചെയ്ത ജോലി | താൻ സൈൻ ഇൻ ചെയ്തിട്ടുള്ള AI ഏജന്റിലൂടെ ആലീസ് |
| വിളിക്കുന്നയാൾക്ക് ആരാണ് ഉറപ്പുനൽകുന്നത് | ക്ലയന്റ് തന്നെ, ഒരു സീക്രട്ട് അല്ലെങ്കിൽ ഒപ്പിട്ട അസർഷൻ ഉപയോഗിച്ച് | ആലീസിനെക്കുറിച്ചുള്ള ID-JAG ഉപയോഗിച്ച് എന്റർപ്രൈസ് IdP |
| MCP ഓതറൈസേഷൻ സെർവറിലെ grant | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ബ്രൗസർ റീഡയറക്ട് | ഒന്നുമില്ല | ഒന്നുമില്ല. ഏജന്റ് MCP ഓതറൈസേഷൻ സെർവറിന്റെ ഓതറൈസേഷൻ എൻഡ്‌പോയിന്റ് സന്ദർശിക്കുന്നില്ല. |
| ആക്സസ് ടോക്കൺ `sub` | `notes-indexer`, ക്ലയന്റിനെ | `00u-alice`, ഉപയോക്താവിനെ |
| ആക്സസ് ടോക്കൺ `client_id` | `notes-indexer` | `notes-agent` |
| ആക്സസ് ടോക്കൺ `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| സ്കോപ്പുകൾക്ക് പരിധി നിശ്ചയിക്കുന്നത് ആര് | ആ ക്ലയന്റിനായി ഓതറൈസേഷൻ സെർവർ അനുവദിച്ച പരിധി (`notes:read`) | ഉപയോക്താവിന്റെ ഗ്രൂപ്പിനുള്ള IdP നയം, തുടർന്ന് ഓതറൈസേഷൻ സെർവർ |
| `list_my_notes` (ഒരു ഉപയോക്താവിനുവേണ്ടി പ്രവർത്തിക്കുന്നു) | 403 `user_delegation_required` | 200, പ്രവർത്തിക്കുന്നത് `00u-alice` |
| `index_stats` (സേവന ഉപകരണം) | 200, ഉപയോക്താവില്ല: സേവനം സ്വയം എന്ന നിലയിൽ പ്രവർത്തിക്കുന്നു | 200, വേണ്ടി പ്രവർത്തിക്കുന്നു `00u-alice` |
| Refresh token | ഒന്നുമില്ല. അതേ ക്രെഡൻഷ്യലുകൾ ഉപയോഗിച്ച് പുതിയ ടോക്കൺ അഭ്യർത്ഥിക്കുക. | ഒന്നുമില്ല. IdP-യിൽ നിന്ന് പുതിയ ID-JAG നേടുക. |

ഒരു client credentials ടോക്കണിന് `sub` തുല്യമായ `client_id`. നോട്ട്സ് സെർവർ
അതിനെ “ഉപയോക്താവില്ല” എന്ന് കണക്കാക്കി, ഒരു ഉപയോക്താവിനു വേണ്ടി പ്രവർത്തിക്കുന്ന ഉപകരണങ്ങൾ നിരസിക്കുന്നു. ഇത് ഈ ലാബിലെ സെർവർ
നയമാണ്; extension-ന്റെ നിയമമല്ല. ഒരു സേവനത്തിന് ഏതൊക്കെ
ഉപകരണങ്ങൾ വിളിക്കാമെന്ന് നിങ്ങളുടെ സെർവർ തീരുമാനിക്കുന്നു. യാദൃച്ഛികമായി ഒരു ഉപയോക്താവിന്റെ
subject-നോട് പൊരുത്തപ്പെടുന്ന client ID-യെ ആ ഉപയോക്താവായി പ്രവർത്തിക്കാൻ ഒരിക്കലും അനുവദിക്കരുത്; ഈ ലാബിലെ authorization server അത്തരം
client രജിസ്റ്റർ ചെയ്യാൻ അനുവദിക്കുന്നില്ല.

EMA വഴിയും നയം ഇതേപോലെ പ്രവർത്തിക്കുന്നു. Bob വിൽപ്പന വിഭാഗത്തിലാണ്, അതിനാൽ IdP അവന്
`notes:read` മാത്രം നൽകുന്നു. എപ്പോൾ `create_note` അഭ്യർത്ഥിക്കുന്നു `notes:write`, agent
മുന്നോട്ട് പോകുന്നു; IdP ഇപ്പോഴും വായനാനുമതി മാത്രമാണ് നൽകുന്നതെന്ന് പറയുന്നു, തുടർന്ന് agent
`403 insufficient_scope` വീണ്ടും ശ്രമിക്കുന്നതിനുപകരം നിർത്തുന്നു.

## extension ചർച്ച ചെയ്യുക; ഇല്ലെങ്കിൽ fallback ഉപയോഗിക്കുക

Extensions ഐച്ഛികമാണ്: “Extensions ഐച്ഛികമാണ്; സ്വതവേ ഒരിക്കലും സജീവമല്ല”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
ഓരോ വശവും തങ്ങൾ പിന്തുണയ്ക്കുന്നതെന്തെന്ന് വ്യക്തമാക്കുന്നു:

- ക്ലയന്റ് ഓരോ അഭ്യർത്ഥനയുടെയും
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`ൽ extension പട്ടികപ്പെടുത്തുന്നു. ഈ
  ട്രാൻസ്ക്രിപ്റ്റുകളിൽ അത് ഓരോ `tools/call`.
- EMA-യ്ക്കായി, ക്ലയന്റ് MCP authorization server-ന്റെ metadata-യിൽ
  `urn:ietf:params:oauth:grant-profile:id-jag` എന്ന്
  `authorization_grant_profiles_supported` (EMA വിഭാഗം 6)ലും, IdP-യുടെ
  metadata-യിൽ `urn:ietf:params:oauth:token-type:id-jag` എന്ന്
  `identity_chaining_requested_token_types_supported`.
- client credentials-നായി, authorization server `client_credentials`
  ൽ പട്ടികപ്പെടുത്തുന്നു `grant_types_supported`. ഒരു MCP സെർവറിന് extension-നെ
  സ്വന്തം `server/discover` capabilities-ലും പരസ്യപ്പെടുത്താം; extension ഇതിനെ ഐച്ഛികമെങ്കിലും
  ശുപാർശ ചെയ്യുന്നതായി പറയുന്നു.

ഒരു വശം extension പിന്തുണയ്ക്കാത്തപ്പോൾ, “പിന്തുണയ്ക്കുന്ന വശം ഒന്നുകിൽ
കോർ പ്രോട്ടോക്കോൾ പെരുമാറ്റത്തിലേക്ക് fallback ചെയ്യണം, അല്ലെങ്കിൽ extension നിർബന്ധമാണെങ്കിൽ
അനുയോജ്യമായ പിശകോടെ അഭ്യർത്ഥന നിരസിക്കണം”
([ക്രമാനുസൃതമായ കുറച്ചുപിന്തുണ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
ലാബ് ഇരു സാഹചര്യങ്ങളും പരിശോധിക്കുന്നു:

| സാഹചര്യം | ക്ലയന്റ് ചെയ്യുന്നത് | അനുവദിച്ച ആക്സസ് |
| --- | --- | --- |
| authorization server ID-JAG profile പരസ്യപ്പെടുത്തുന്നില്ല, കൂടാതെ agent-ന് fallback ഉണ്ട് | കോർ authorization code flow ഉപയോഗിക്കുന്നു. IdP-യെ ഒരിക്കലും വിളിക്കുന്നില്ല. | അതേ `notes:read` അത് അഭ്യർത്ഥിക്കുമായിരുന്നത് |
| അതേ, പക്ഷേ agent-ന് EMA ആവശ്യമാണ് | ഉയർത്തുന്നു `ExtensionUnavailable` ടോക്കൺ അഭ്യർത്ഥന അയയ്ക്കുന്നതിന് മുമ്പ് | ഒന്നുമില്ല |
| authorization server പിന്തുണയ്ക്കുന്നില്ല `client_credentials` | ഉയർത്തുന്നു `ExtensionUnavailable`. ക്രെഡൻഷ്യലുകളൊന്നും അയയ്ക്കുന്നില്ല. | ഒന്നുമില്ല |
| MCP സെർവർ client credentials extension പരസ്യപ്പെടുത്തുന്നില്ല | എന്നിട്ടും പ്രവർത്തിക്കുന്നു: authorization server metadata തീരുമാനിക്കുന്നത് | `reports:read` മാത്രമാണ് |

Fallback എന്നത് കൂടുതൽ ആവശ്യപ്പെടുക എന്നർത്ഥമല്ല. Fallback ക്ലയന്റ് അഭ്യർത്ഥിക്കുന്നത്
MCP സെർവർ വ്യക്തമാക്കിയ scope-കളാണ്; extension അനുവദിച്ചേക്കാവുന്ന മറ്റൊന്നുമല്ല. കാണുക
[ട്രാൻസ്ക്രിപ്റ്റ് 04](transcripts/04-extension-not-advertised.md).

## path ഉള്ള issuer-ന്റെ metadata കണ്ടെത്തുക

Tenant 1-ന്റെ issuer-ന് ഒരു path ഉണ്ട്: `https://auth.example.com/tenant1`. ഇത് URL-ൽ ഒരു
പേര് ചേർക്കാനുള്ള `/.well-known/` രണ്ട് വഴികളുണ്ട്:

- **Path insertion** well-known പേര് host-നും path-നും ഇടയിൽ ചേർക്കുന്നു.
- **Path appending** well-known പേര് path-നുശേഷം ചേർക്കുന്നു.

path ഘടകങ്ങളുള്ള issuer URL-കൾക്കായി, “clients **നിർബന്ധമായും** endpoint-കൾ താഴെപ്പറയുന്ന
മുൻഗണനാക്രമത്തിൽ ശ്രമിക്കണം”
([Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. path insertion ഉപയോഗിച്ചുള്ള OAuth 2.0 authorization server metadata:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. path insertion ഉപയോഗിച്ചുള്ള OpenID Connect discovery:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. path appending ഉപയോഗിച്ചുള്ള OpenID Connect discovery:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP പോലുള്ള path ഇല്ലാത്ത issuer-നായി, ക്ലയന്റ് ആദ്യം
`/.well-known/oauth-authorization-server` ശ്രമിക്കുന്നു; തുടർന്ന്
`/.well-known/openid-configuration` റൂട്ടിൽ ശ്രമിക്കുന്നു.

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

fixture-ന് tenant 1-ന്റെ metadata ഈ മൂന്ന് URL-കളിലേതിലും നൽകാനാകും. കൂടാതെ
host റൂട്ടിൽ issuer എന്ന് പറയുന്ന ഒരു വ്യാജ metadataയും നൽകുന്നു `https://auth.example.com`
അതിൽ ഒരു `notes:admin` scope വാഗ്ദാനം ചെയ്യുന്നു. ക്ലയന്റ് ആദ്യത്തെ `200`ൽ തന്നെ നിർത്തുന്നു; ഒരിക്കലും
റൂട്ട് URL അഭ്യർത്ഥിക്കുന്നില്ല, കൂടാതെ `issuer` കൃത്യമായി പൊരുത്തപ്പെടാത്ത ഒരു രേഖയും സ്വീകരിക്കുന്നില്ല
അത് തിരഞ്ഞ issuer-നോട്. issuer-കൾ വ്യത്യസ്തമാണെങ്കിൽ, സ്പെസിഫിക്കേഷൻ പറയുന്നത്
“ക്ലയന്റ് **പാടില്ല** metadata ഉപയോഗിക്കാൻ” എന്നാണ്. MCP Python SDK ഇതേ
പട്ടിക സൃഷ്ടിക്കുന്നു; ഒരു ടെസ്റ്റ് രണ്ടും താരതമ്യം ചെയ്യുന്നു. കാണുക
[ട്രാൻസ്ക്രിപ്റ്റ് 05](transcripts/05-pathful-issuer-discovery.md), അതിൽ ആദ്യ രണ്ട്
URL-കൾ നൽകുന്നത് `404`.

## refresh token ലഭിക്കുമെന്ന് കരുതരുത്

ഇവ [refresh token നിയമങ്ങൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) ക്ലയന്റുകൾക്ക് അനുമതി നൽകുന്നു, ഉറപ്പല്ല. ഒരു ക്ലയന്റ് "**ചെയ്യാം** ചേർക്കാൻ
`offline_access` എന്ന പരാമീറ്ററിലേക്ക് `scope` authorization server അത്
ൽ പട്ടികപ്പെടുത്തിയിട്ടുണ്ടെങ്കിൽ `scopes_supported`, കൂടാതെ അത് "**പാടില്ല** refresh token-കൾ
നൽകുമെന്ന് കരുതാൻ; AS-ന് വിവേചനാധികാരം നിലനിൽക്കുന്നു.” MCP സെർവറുകൾ "**ചെയ്യരുത്**" പട്ടികപ്പെടുത്താൻ
`offline_access` അവയുടെ protected resource metadata-യിൽ.

Tenant 1 പട്ടികപ്പെടുത്തുന്നു `offline_access` യും `refresh_token` grant-ഉം, എന്നാൽ ഈ
സാഹചര്യത്തിൽ അത് ഒന്ന് നൽകാൻ വിസമ്മതിക്കുന്നു. അത് നൽകുന്നത് `notes:read` യും ഒഴിവാക്കുന്നു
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

ക്ലയന്റ് അധിക scope-കളോടെ വീണ്ടും ശ്രമിക്കുന്നില്ല; കൂടാതെ അതിന്റെ കൈവശമില്ലാത്ത refresh
ടോക്കണിനായി അഭ്യർത്ഥനയും അയയ്ക്കുന്നില്ല. access token കാലഹരണപ്പെടുമ്പോൾ, അത് വീണ്ടും authorization നേടുന്നു
ആദ്യമായി അഭ്യർത്ഥിച്ച അതേ scope-കളോടെ. കാണുക
[ട്രാൻസ്ക്രിപ്റ്റ് 06](transcripts/06-refresh-token-declined.md).

ലാബിലെ എല്ലായിടത്തും രണ്ട് ബന്ധപ്പെട്ട നിയമങ്ങൾ ബാധകമാണ്:

- Refresh ഒരിക്കലും scope വികസിപ്പിക്കില്ല. യഥാർത്ഥ
  grant-നെക്കാൾ കൂടുതൽ ആവശ്യപ്പെടുന്ന refresh അഭ്യർത്ഥനയ്ക്ക് `invalid_scope`
  ([RFC 6749 വിഭാഗം 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  refresh token മറ്റൊരു resource-ലേക്ക് മാറ്റാനാവില്ല; rotate ചെയ്ത ഓരോ refresh
  token-ും ഒരിക്കൽ മാത്രമേ പ്രവർത്തിക്കൂ. കൂടുതൽ scope വേണമെങ്കിൽ ഉപയോക്താവിനോട് വീണ്ടും ചോദിക്കണം.
- EMA access token-ുകൾക്കൊപ്പം refresh token ലഭിക്കില്ല. authorization server
  ID-JAG-ന് “Refresh Token തിരികെ നൽകരുത്”; access token കാലഹരണപ്പെടുമ്പോൾ ക്ലയന്റിന് പുതിയ
  ID-JAG ലഭിക്കുന്നു
  ([ID-JAG വിഭാഗം 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## മൂന്ന് വ്യത്യസ്ത issuer-കൾ പരിശോധിക്കുക

“Issuer” എന്നത് മൂന്ന് വ്യത്യസ്ത പരിശോധനകളിൽ വരുന്നു; ഓരോന്നും വ്യത്യസ്തമായൊരു
ആക്രമണം തടയുന്നു:

| പരിശോധന | താരതമ്യം ചെയ്യുന്നത് | ഇതുമായി | നിയമം | പൊരുത്തപ്പെടാത്തപ്പോൾ |
| --- | --- | --- | --- | --- |
| Metadata issuer | `issuer` metadata രേഖയിലെ | നിങ്ങൾ URL നിർമ്മിച്ച issuer | [RFC 8414 വിഭാഗം 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | metadata ഉപയോഗിക്കരുത് |
| Authorization response issuer | `iss` നിങ്ങളുടെ ആപ്പിലേക്കുള്ള redirect-ൽ | ഉപയോക്താവിനെ നിങ്ങൾ അയച്ച issuer | [RFC 9207 വിഭാഗം 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | code redeem ചെയ്യരുത്; പിശക് കാണിക്കരുത് |
| Access token issuer | `iss` token-ിലെ claim | MCP സെർവറിന്റെ സ്വന്തം authorization server | [RFC 9068 വിഭാഗം 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

രണ്ടാമത്തെ പരിശോധന mix-up ആക്രമണം തടയുന്നു; അതിൽ ഒരു ദുഷ്ട authorization server
മറ്റൊരു സെർവറിന്റെ code അതിലേക്ക് അയയ്ക്കാൻ നിങ്ങളുടെ ആപ്പിനെ കബളിപ്പിക്കുന്നു. MCP ക്ലയന്റുകൾ "**നിർബന്ധമായും**
RFC9207 വിഭാഗം 2.4-ലെ പരിശോധന പ്രയോഗിക്കണം; അതിനു മുമ്പ്
ഏതെങ്കിലും token endpoint-ലേക്ക് authorization code അയയ്ക്കണം”; കൂടാതെ അവർ ലളിതമായ string
താരതമ്യമാണ് നടത്തുന്നത്; case മാറ്റുകയോ അവസാനത്തെ slash സാധാരണവൽക്കരിക്കുകയോ ഇല്ല
([Authorization response സാധൂകരിക്കൽ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` പ്രതികരണത്തിൽ | ക്ലയന്റിന്റെ നടപടി |
| --- | --- | --- |
| `true` | ഉണ്ട് | രേഖപ്പെടുത്തിയ issuer-നോട് താരതമ്യം ചെയ്യുക |
| `true` | ഇല്ല | പ്രതികരണം നിരസിക്കുക |
| `false` അല്ലെങ്കിൽ ഇല്ല | ഉണ്ട് | രേഖപ്പെടുത്തിയ issuer-നോട് താരതമ്യം ചെയ്യുക |
| `false` അല്ലെങ്കിൽ ഇല്ല | ഇല്ല | തുടരുക |

ലാബിലെ ടെസ്റ്റുകൾ ഈ പട്ടികയിലെ ഓരോ വരിയും MCP Python SDK-ക്കെതിരെ പ്രവർത്തിപ്പിക്കുന്നു
`validate_authorization_response_iss`; പൊരുത്തക്കേട് ഉണ്ടായാൽ
ഏതെങ്കിലും token അഭ്യർത്ഥനയ്ക്ക് മുമ്പ് ക്ലയന്റ് നിർത്തുന്നുവെന്ന് അവ പരിശോധിക്കുന്നു. ഇതിലെ TypeScript മാതൃക
[MCP സുരക്ഷ](../../02-Security/samples/cimd-dcr-auth/README.md) ലും അതേ
പരിശോധനകൾ
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“issuer പൊരുത്തക്കേട് token കൈമാറ്റത്തിന് മുമ്പ് തന്നെ നിർത്തണം.”

> [!WARNING]
> ഒരു token-ന്റെ subject അതിന്റെ issuer ആരാണെന്ന് നിങ്ങളോട് പറയുന്നില്ല. ID-JAG-യും access
> token-ും രണ്ടും `00u-alice`നെക്കുറിച്ചാണ്. എപ്പോഴും പരിശോധിക്കുക `iss`, `aud`, കൂടാതെ `typ`
> ഇവ രണ്ടും; നിങ്ങൾ ക്രമീകരിച്ച issuer-കളെ മാത്രം വിശ്വസിക്കുക.

## ഓരോ authorization server-നും ഒരിക്കൽ മാത്രം രജിസ്റ്റർ ചെയ്യുക

എല്ലാ ഓപ്ഷനുകളും പിന്തുണയ്ക്കുന്ന ക്ലയന്റുകൾ "**ചെയ്യണം**" ഈ ക്രമത്തിൽ രജിസ്റ്റർ ചെയ്യാൻ
([Client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. ആ authorization server-നായി മുൻകൂട്ടി രജിസ്റ്റർ ചെയ്ത client വിവരങ്ങൾ.
2. ഒരു Client ID Metadata Document (CIMD), authorization server
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR)ആയി സജ്ജീകരിക്കുമ്പോൾ; ഇത് ഒഴിവാക്കേണ്ടതായി പ്രഖ്യാപിച്ചിട്ടുണ്ടെങ്കിലും
   പിന്നോട്ടുള്ള അനുയോജ്യതയ്ക്കായി നിലനിർത്തിയിരിക്കുന്നു.
4. ഉപയോക്താവിനോട് ചോദിക്കുക.

ക്രെഡൻഷ്യലുകൾ നൽകിയ authorization server-നാണ് അവയുടമസ്ഥത. ക്ലയന്റുകൾ
"**നിർബന്ധമായും** ആ ക്രെഡൻഷ്യലുകളെ അവ നൽകിയ പ്രത്യേക authorization server-നോട് ബന്ധിപ്പിക്കണം
authorization server-ന്റെ `issuer` identifier ഉപയോഗിച്ച്”; കൂടാതെ
"**പാടില്ല** മറ്റൊരു authorization server-ിൽ നിന്നുള്ള client ക്രെഡൻഷ്യലുകൾ വീണ്ടും ഉപയോഗിക്കാൻ”
(അതേ പേജ്, Authorization Server Binding).

ൽ [ട്രാൻസ്ക്രിപ്റ്റ് 07](transcripts/07-client-registration.md), നോട്ട്സ് സെർവർ
tenant 1-ൽ നിന്ന് tenant 2-ലേക്ക് മാറുന്നു. മൂന്ന് desktop ക്ലയന്റുകളുടെ കൈവശം tenant 1 നൽകിയ `notes-desktop`,
ഉണ്ട്; അതിനാൽ അവയൊന്നും tenant 2-ലേക്ക് അത് അയയ്ക്കുന്നില്ല:

- CIMD ക്ലയന്റ് അതിന്റെ HTTPS client ID ഉപയോഗിക്കുന്നു; അത് CIMD പിന്തുണയ്ക്കുന്ന ഏത് authorization
  server-ലും പ്രവർത്തിക്കുന്നു. ഇത് registration endpoint ഒരിക്കലും വിളിക്കുന്നില്ല.
- ഒഴിവാക്കുന്ന DCR ക്ലയന്റ് `application_type` നിരസിക്കപ്പെടുന്നു; കാരണം OIDC
  അതിനെ `web` ആയി കണക്കാക്കുന്നു, കൂടാതെ ഒരു `web` апп loopback redirect URI ഉപയോഗിക്കാനാവില്ല. DCR
  ക്ലയന്റുകൾ "**നിർബന്ധമായും** അനുയോജ്യമായ ഒരു `application_type`".
- അയയ്ക്കുന്ന DCR ക്ലയന്റ് `application_type: "native"` വിജയിക്കുകയും പുതിയ
  client ID-യെ tenant 2-ന്റെ issuer-ന് കീഴിൽ സൂക്ഷിക്കുകയും ചെയ്യുന്നു.

DCR-ന് ഒരു service identity സൃഷ്ടിക്കാനും കഴിയില്ല. ഈ
ലാബിലെ authorization server public client-കളെ മാത്രമേ രജിസ്റ്റർ ചെയ്യൂ; അവയ്ക്ക് `authorization_code` യും
`refresh_token` grant-കളും മാത്രമേയുള്ളൂ; ഒരു CIMD രേഖയ്ക്ക് സ്വയം
`client_credentials`.

## നൽകാനും കഴിയില്ല

ട്രാൻസ്ക്രിപ്റ്റുകളിലെ ഓരോ MCP അഭ്യർത്ഥനയും ഉൾക്കൊള്ളുന്നു `Mcp-Method` യും `Mcp-Name`
JSON-RPC body-ക്കൊപ്പം headers-ഉം
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
fixture MCP സെർവർ ആദ്യം token പരിശോധിക്കുന്നു; തുടർന്ന് അതിന്റെ headers
body-യുമായി പൊരുത്തപ്പെടാത്ത അഭ്യർത്ഥന HTTP `400` യും JSON-RPC പിശക് `-32020`ഉം നൽകി നിരസിക്കുന്നു; അത്
ഏതെങ്കിലും ഉപകരണം പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പാണ്. കൂടാതെ
ക്ലയന്റും അതിന്റെ protocol version-ഉം client വിവരങ്ങളും `_meta` ൽ ഓരോ
അഭ്യർത്ഥനയിലും അയയ്ക്കുന്നു; കാരണം അവ ഓർമ്മിക്കുന്ന ഒരു session ഇല്ല.

## ലാബ് പ്രവർത്തിപ്പിക്കുക

സജ്ജീകരിക്കാൻ [Python പരിഹാരം](solution/python/README.md) പിന്തുടരുക; തുടർന്ന്
ൽ നിന്ന് demo പ്രവർത്തിപ്പിക്കുക `solution/python`:

```powershell
python -W error demo.py
```

demo എട്ട് സാഹചര്യങ്ങൾ പ്രവർത്തിപ്പിച്ച് ഒരു JSON റിപ്പോർട്ട് പ്രിന്റ് ചെയ്യുന്നു. commit ചെയ്ത HTTP
ട്രാൻസ്ക്രിപ്റ്റുകൾ വയറിലൂടെ സഞ്ചരിക്കുന്ന അതേ അഭ്യർത്ഥനകൾ കാണിക്കുന്നു:

| ട്രാൻസ്ക്രിപ്റ്റ് | എന്താണ് ശ്രദ്ധിക്കേണ്ടത് |
| --- | --- |
| [01 ഉപയോക്തൃ പ്രതിനിധീകരണം](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` redirect-ൽ, ഉയർന്ന അനുമതിയിലേക്ക് മാറൽ `notes:read notes:write` |
| [02 Client credentials](transcripts/02-client-credentials.md) | Client assertion, `sub` തുല്യമാണ് `client_id`, `403 user_delegation_required` |
| [03 എന്റർപ്രൈസ് നിയന്ത്രിത authorization](transcripts/03-enterprise-managed-authorization.md) | Token exchange `audience`, JWT bearer grant, ID-JAG MCP സെർവർ നിരസിക്കുന്നു |
| [04 Extension പരസ്യപ്പെടുത്തിയിട്ടില്ല](transcripts/04-extension-not-advertised.md) | IdP അഭ്യർത്ഥനയില്ല; authorization code flow-ലേക്ക് fallback |
| [05 Path ഉള്ള issuer കണ്ടെത്തൽ](transcripts/05-pathful-issuer-discovery.md) | രണ്ട് `404` ഉത്തരങ്ങൾ; തുടർന്ന് മൂന്നാമത്തെ URL-ൽ metadata |
| [06 പുതുക്കൽ ടോക്കൺ നിരസിച്ചു](transcripts/06-refresh-token-declined.md) | `offline_access` അഭ്യർത്ഥിച്ചത്, `notes:read` അനുവദിച്ചത്, വീണ്ടും അംഗീകാരം നേടൽ |
| [07 ക്ലയന്റ് രജിസ്ട്രേഷൻ](transcripts/07-client-registration.md) | CIMD, നിരസിച്ച DCR അഭ്യർത്ഥന, തുടർന്ന് `application_type` `native` |

### പ്രതീക്ഷിക്കുന്ന ഫലം

റിപ്പോർട്ട് ഇവിടെ സംക്ഷിപ്തമാക്കിയിരിക്കുന്നു: ചില കീകൾ ഒഴിവാക്കിയിട്ടുണ്ട്, കാണിച്ചിരിക്കുന്ന ഓരോ മൂല്യവും
ഡെമോയുമായി കൃത്യമായി പൊരുത്തപ്പെടുന്നു. ഈ ബ്ലോക്കിനെ `demo.py`.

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

## പ്രവർത്തനം പരിശോധിക്കുക

ഇതിൽ നിന്ന് `solution/python`, പ്രവർത്തിപ്പിക്കുക:

```powershell
python -W error -m pytest -q
```

33 പരിശോധനകൾ വിജയിക്കുമെന്ന് പ്രതീക്ഷിക്കുക. ഓരോ പരിശോധനയും അഭ്യർത്ഥന വായിക്കുന്ന ഓഡിറ്റിലാണ് അവസാനിക്കുന്നത്
ലോഗ്, നൽകിയതോ സ്വീകരിച്ചതോ ആയ ഓരോ ടോക്കണും പരിശോധിച്ച് അതിനെ
ക്രമീകരണത്തിൽ നിന്നുള്ള പരിധികളുമായി താരതമ്യം ചെയ്യുന്നു: ഓരോ MCP സെർവറും നിർവചിക്കുന്ന സ്കോപ്പുകൾ, ഓരോ
സേവനത്തിന്റെയും അനുവദനീയ പരിധി, ഓരോ ഗ്രൂപ്പിന്റെയും IdP നയം. പുതുക്കലും അത് വന്ന
ഗ്രാന്റുമായി താരതമ്യം ചെയ്യുന്നു. അതിനാൽ ഏതെങ്കിലും ഫ്ലോ നിശ്ശബ്ദമായി ആക്സസ്
വിപുലീകരിച്ചാലും ഒരു പരിശോധനയും വിജയിക്കില്ല; ഓഡിറ്റ് ഓരോ തരത്തിലുള്ള വിപുലീകരണവും കണ്ടെത്തുമെന്ന് ഒരു മെറ്റാ-പരിശോധന തെളിയിക്കുന്നു.

| മാനദണ്ഡം | പരിശോധന |
| --- | --- |
| ID-JAG എക്സ്ചേഞ്ച് ഡയഗ്രാമിലെ ഇഷ്യൂവറുകളും ഓഡിയൻസുകളും യഥാർത്ഥ ടോക്കണുകളുമായി പൊരുത്തപ്പെടുന്നു | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് കരാർ ഡയഗ്രാമിലെ ഇഷ്യൂവറുകളും ഓഡിയൻസുകളും യഥാർത്ഥ ടോക്കണുകളുമായി പൊരുത്തപ്പെടുന്നു | `test_c1_client_credentials_contract_issuers_and_audiences` |
| സേവന ഐഡന്റിറ്റിയും ഉപയോക്തൃ ഡെലിഗേഷനും സംബന്ധിച്ച പട്ടിക ഫിക്‌ചറുകളുമായി പൊരുത്തപ്പെടുന്നു | `test_c2_service_identity_versus_user_delegation_table` |
| ലോക്കൽ മെറ്റാഡാറ്റ മാത്രം; സോക്കറ്റുകൾ പ്രവർത്തനരഹിതമാക്കി | `test_c3_all_metadata_comes_from_local_fixtures` |
| പാത്ത്ഫുൾ ഇഷ്യൂവർ: ആദ്യം ചേർക്കൽ, തുടർന്ന് കൂട്ടിച്ചേർക്കൽ; SEP-2351 ക്രമത്തിൽ | `test_c4_pathful_issuer_insertion_then_appending_order` |
| അംഗീകാര സെർവർ പുതുക്കൽ ടോക്കൺ നിരസിക്കുന്നു; ക്ലയന്റ് അതേ സ്കോപ്പുകളോടെ വീണ്ടും അംഗീകാരം നേടുന്നു | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE ഉപയോഗിച്ചുള്ള ഉപയോക്തൃ ഡെലിഗേഷനും `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| മൂന്ന് വ്യത്യസ്ത ഓഡിയൻസുകൾ; MCP സെർവർ ഒരിക്കലും ID-JAG സ്വീകരിക്കുന്നില്ല | `test_c1_id_jag_exchange_issuers_and_audiences` |
| തെറ്റായ ഓഡിയൻസുള്ള ടോക്കൺ നിരസിക്കുന്നു | `test_wrong_audience_token_rejected` |
| EMA പരസ്യപ്പെടുത്തിയിട്ടില്ലാത്തപ്പോൾ ഫാൾബാക്ക് | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ പിന്തുണയ്ക്കുന്നില്ല | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ടോക്കൺ അഭ്യർത്ഥനയ്ക്ക് മുമ്പ് പൊരുത്തക്കേട് നിരസിക്കുന്നു | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| മൂന്ന് ഇഷ്യൂവർ പരിശോധനകൾ വ്യത്യസ്തമാണ് | `test_three_issuer_checks_are_distinct` |
| പുതുക്കൽ ഒരിക്കലും സ്കോപ്പ് വിപുലീകരിക്കുന്നില്ല | `test_refresh_never_broadens_scope` |
| EMA പുതുക്കൽ ടോക്കണല്ല, പുതിയ ID-JAG ഉപയോഗിച്ച് പുതുക്കുന്നു | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| അംഗീകാര സെർവർ തെറ്റായ ID-JAG-കൾ നിരസിക്കുന്നു: തെറ്റായ `aud`, `resource`, `client_id`, `typ`, അല്ലെങ്കിൽ ഒപ്പിടൽ കീ, കാലഹരണപ്പെട്ടത്, സബ്ജക്ട് ഇല്ലാത്തത്, അല്ലെങ്കിൽ ID-JAG-നെക്കാൾ വിശാലമായ സ്കോപ്പ് | `test_as_rejects_id_jag_claim_violations` |
| ടോക്കൺ എക്സ്ചേഞ്ചിൽ IdP ഗ്രൂപ്പ് നയവും ഓഡിയൻസ് നിയമങ്ങളും പ്രയോഗിക്കുന്നു | `test_idp_enforces_policy_on_token_exchange` |
| ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ ഓരോ സേവനത്തിന്റെയും അനുവദനീയ പരിധിക്കുള്ളിൽ തന്നെ തുടരുന്നു | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| രണ്ട് ടോക്കൺ എൻഡ്‌പോയിന്റുകളും ഒന്നിലധികം ക്ലയന്റ് ഓതന്റിക്കേഷൻ രീതികൾ HTTP 400 ഉപയോഗിച്ച് നിരസിക്കുന്നു `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` കൂടാതെ `Mcp-Name` ബോഡിയുമായി പൊരുത്തപ്പെടണം | `test_mcp_request_headers_must_match_body` |
| ഇഷ്യൂവർ അനുസരിച്ച് ക്രെഡൻഷ്യലുകൾ കീ ചെയ്തിരിക്കുന്നു | `test_credentials_keyed_by_issuer_after_server_moves` |
| രജിസ്ട്രേഷൻ ക്രമം, CIMD, DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK പ്രൊവൈഡറുകൾ ഫിക്‌ചറുകൾക്കെതിരെ പ്രവർത്തിക്കുന്നു | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| വിപുലീകരണം ഓഡിറ്റ് കണ്ടെത്തുന്നു | `test_audit_detects_each_kind_of_broadening` |
| ട്രാൻസ്ക്രിപ്റ്റുകളും ഈ README-യും ഫിക്‌ചറുകളുമായി പൊരുത്തപ്പെടുന്നു | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

ഈ [TypeScript പോർട്ട്](solution/typescript/README.md) ഉപയോഗിച്ച് പരിശോധനകൾ നടത്തുന്നു
അതേ ഓഡിറ്റ്. ഇതിൽ നിന്ന് `solution/typescript`, പ്രവർത്തിപ്പിക്കുക `npm ci`, `npm run build`, കൂടാതെ
`npm test`. ഇവ മൂന്ന് ഓഡിയൻസുകൾ, തെറ്റായ ഓഡിയൻസ് നിരസിക്കൽ,
ഫാൾബാക്കും അതിന്റെ ശരിയായ പരാജയവും, RFC 9207 `iss` പൊരുത്തക്കേട്, നിരസിച്ച
പുതുക്കൽ ടോക്കൺ, പാത്ത്ഫുൾ ഡിസ്കവറി, ഇഷ്യൂവർ അനുസരിച്ച് കീ ചെയ്ത ക്രെഡൻഷ്യലുകൾ എന്നിവ ഉൾക്കൊള്ളുന്നു.

## യഥാർത്ഥ ടെനന്റിൽ പരീക്ഷിക്കുക

ഒരു യഥാർത്ഥ ഐഡന്റിറ്റി പ്രൊവൈഡറിനെതിരെ ലാബ് ആവർത്തിക്കാൻ, അതിന്റെ പ്രസിദ്ധീകരിച്ച
മെറ്റാഡാറ്റ ആദ്യം പരിശോധിക്കുക. ഇവ ഉണ്ടോയെന്ന് നോക്കുക: `authorization_grant_profiles_supported` MCP-യിലെ
ഓതറൈസേഷൻ സെർവറിലും `identity_chaining_requested_token_types_supported`
IdP-യിലും. ഇവയിൽ ഏതെങ്കിലും ഇല്ലെങ്കിൽ, ആ പ്രൊവൈഡർ EMA പിന്തുണയ്ക്കുന്നില്ല; നിങ്ങളുടെ
ക്ലയന്റ് ട്രാൻസ്ക്രിപ്റ്റ് 04-ൽ കാണിച്ചിരിക്കുന്നതുപോലെ ഫാൾബാക്ക് ചെയ്യണം. തുടർന്ന് ഡീകോഡ് ചെയ്ത ടോക്കണുകൾ
ഇതിലെ പട്ടികയുമായി താരതമ്യം ചെയ്യുക: [ലാബിലെ ഓരോ ടോക്കണും](#every-token-in-the-lab).

> [!NOTE]
> ഈ ലാബ് Microsoft Entra ID, Okta, അല്ലെങ്കിൽ മറ്റേതെങ്കിലും
> ഹോസ്റ്റുചെയ്ത IdP-ക്കെതിരെ പ്രവർത്തിപ്പിച്ചിട്ടില്ല. ഏതെങ്കിലും പ്രൊവൈഡർ ID-JAG-കൾ നൽകുന്നുണ്ടോ, അവയിൽ ഏതൊക്കെ ക്ലെയിമുകളോടെയാണ് നൽകുന്നത് എന്നത്
> **പരിശോധിച്ചിട്ടില്ല** ഇവിടെ. ഈ [Entra ID പാഠം](../mcp-security-entra/README.md)
> യഥാർത്ഥ ടെനന്റിൽ പ്രവർത്തിക്കുന്ന ഉപയോക്തൃ ഡെലിഗേഷൻ സജ്ജീകരണം കാണിക്കുന്നു.

## ഈ ലാബ് പരിശോധിക്കാത്ത കാര്യങ്ങൾ

പരിശോധനകൾ നടത്തിയ പരിധിക്ക് പുറത്തുള്ളവയാണ് ഇവ; ഓരോന്നും **പരിശോധിച്ചിട്ടില്ല**:

- Microsoft Entra ID, Okta എന്നിവ ഉൾപ്പെടെയുള്ള യഥാർത്ഥ ഐഡന്റിറ്റി പ്രൊവൈഡറുകളുടെ പെരുമാറ്റം.
- യഥാർത്ഥ നെറ്റ്‌വർക്കിംഗും TLS-ഉം. എല്ലാ അഭ്യർത്ഥനകളും പ്രോസസിനുള്ളിലെ ഫംഗ്ഷൻ കോളുകളാണ്.
- TypeScript പോർട്ട് ആവർത്തിക്കാത്ത Python ലാബിന്റെ ഭാഗങ്ങൾ, ഉദാഹരണത്തിന്
  SDK പ്രൊവൈഡർ പരിശോധനകളും CIMD, DCR രജിസ്ട്രേഷനും. അവ README-യിൽ പട്ടികപ്പെടുത്തിയിരിക്കുന്നു.
- ഈ README-യുടെ Markdown ലിന്റിങ്ങും Mermaid റെൻഡറിങ്ങും.
- പൂർണ്ണ MCP സെർവർ അനുസൃതത. ഫിക്‌ചർ സെർവർ `tools/call` മാത്രമാണ് മറുപടി നൽകുന്നത്.
  അതിന്റെ capabilities ഒബ്ജക്റ്റ് ഒരു `server/discover` ഫലത്തിൽ ഉൾപ്പെടുന്നതാണ്,
  എന്നാൽ അത് `server/discover` രീതി നൽകുന്നില്ല.
- ടോക്കൺ എക്സ്ചേഞ്ച് സബ്ജക്ടായി SAML assertions-കളോ IdP പുതുക്കൽ ടോക്കണുകളോ.
- പ്രൊഡക്ഷൻ കീ മാനേജ്മെന്റ്. ഫിക്‌ചറുകൾ സ്റ്റാർട്ടപ്പിൽ താൽക്കാലിക കീകൾ സൃഷ്ടിക്കുന്നു.

## മറ്റ് പാഠങ്ങളുമായുള്ള ബന്ധം

- [MCP സുരക്ഷ](../../02-Security/README.md) MCP-ക്കായുള്ള OAuth പരിചയപ്പെടുത്തുകയും
  TypeScript CIMD, DCR സാമ്പിൾ നൽകുകയും ചെയ്യുന്നു.
- [Entra ID](../mcp-security-entra/README.md) ഉപയോക്തൃ ഡെലിഗേഷനായി സാധാരണ Entra ആക്സസ്
  ടോക്കണുകൾ നൽകുന്നു. ID-JAG എക്സ്ചേഞ്ച് ഇതിൽ കാണിക്കുന്നില്ല.
- [OAuth 2.0 ഡെമോ](../mcp-oauth2-demo/README.md) ഒരു Spring ഓതറൈസേഷൻ
  സെർവർ പ്രവർത്തിപ്പിക്കുന്നു; അതിൽ `client_credentials`ഉണ്ട്. ഇത് ക്ലയന്റ് ക്രെഡൻഷ്യൽസ്
  എക്സ്റ്റൻഷന്റെ കരാറിന് മുമ്പുള്ളതാണ്; ഉദാഹരണത്തിന്, ക്ലയന്റ് അസർഷൻ ഓഡിയൻസ്.

## ഉറവിടങ്ങളുടെ പ്രാമാണികത

താഴെ നൽകിയിരിക്കുന്ന പ്രസിദ്ധീകരിച്ച പേജുകൾക്കെതിരെ 2026-12-03-ന് പരിശോധിച്ചു. രണ്ട് ഓതറൈസേഷൻ
എക്സ്റ്റൻഷനുകളും ഇങ്ങനെ പട്ടികപ്പെടുത്തിയിരിക്കുന്നു: **സ്ഥിരതയുള്ളത്** ഇതിൽ
[എക്സ്റ്റൻഷനുകളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview).

### നിയമപരമായ ഉറവിടങ്ങൾ

| വിഷയം | ഉറവിടം | നില |
| --- | --- | --- |
| EMA: ടോക്കൺ എക്സ്ചേഞ്ച് `audience` കൂടാതെ `resource` (നിർബന്ധമായും വേണം), ആക്സസ് ടോക്കൺ ഓഡിയൻസ് (നിർബന്ധമായും വേണം), ഡിസ്കവറി ഇതിലൂടെ `authorization_grant_profiles_supported` | [EMA അവലോകനം](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA സ്പെസിഫിക്കേഷൻ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) വിഭാഗങ്ങൾ 4, 5.1, 6 | SEP-990, സ്ഥിരതയുള്ളത് |
| ID-JAG ഫോർമാറ്റ്, `typ` `oauth-id-jag+jwt`, പുതുക്കൽ ടോക്കൺ പാടില്ല (ഉചിതമല്ല), IdP മെറ്റാഡാറ്റ | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) വിഭാഗങ്ങൾ 4.4.1, 4.4.3, 7 | IETF ഇന്റർനെറ്റ്-ഡ്രാഫ്റ്റ് |
| ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ: അസർഷൻ `iss`, `sub`, കൂടാതെ `aud` (ഇഷ്യൂവർ മാത്രം), ക്ലയന്റ് ശേഷി ഇതിൽ `_meta`, സെർവർ പരസ്യപ്പെടുത്തൽ ഐച്ഛികം | [OAuth ക്ലയന്റ് ക്രെഡൻഷ്യൽസ്](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [സ്പെസിഫിക്കേഷൻ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, സ്ഥിരതയുള്ളത് |
| എക്സ്റ്റൻഷനുകൾ ഓപ്റ്റ്-ഇൻ ആണ്; പിന്തുണയില്ലെങ്കിൽ ഫാൾബാക്ക് ചെയ്യുക അല്ലെങ്കിൽ നിരസിക്കുക | [എക്സ്റ്റൻഷനുകളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | നിലവിലുള്ളത് |
| പാത്ത്ഫുൾ ഇഷ്യൂവർ ഡിസ്കവറി ക്രമം (നിർബന്ധമായും വേണം), കൃത്യമായ മെറ്റാഡാറ്റ ഇഷ്യൂവർ (നിർബന്ധമായും വേണം) | [ഓതറൈസേഷൻ സെർവർ ഡിസ്കവറി](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (അനുവദനീയമാണ്), പുതുക്കൽ ടോക്കൺ ഉണ്ടെന്ന് കരുതരുത് (നിർബന്ധമായും പാടില്ല), റിസോഴ്‌സ് മെറ്റാഡാറ്റയിൽ ഇല്ല (ഉചിതമല്ല) | [പുതുക്കൽ ടോക്കണുകൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| സ്റ്റെപ്പ്-അപ്പ് സ്കോപ്പുകളുടെ യൂണിയൻ അഭ്യർത്ഥിക്കുന്നു | [സ്റ്റെപ്പ്-അപ്പ് ഓതറൈസേഷൻ ഫ്ലോ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| ഓതറൈസേഷൻ പ്രതികരണം `iss` സാധൂകരണം (നിർബന്ധമായും വേണം), സാധാരണവൽക്കരിക്കരുത് (നിർബന്ധമായും പാടില്ല) | [ഓതറൈസേഷൻ പ്രതികരണ സാധൂകരണം](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| രജിസ്ട്രേഷൻ ക്രമം (ഉചിതം), `application_type` (നിർബന്ധമായും വേണം), ഇഷ്യൂവർ അനുസരിച്ച് കീ ചെയ്ത ക്രെഡൻഷ്യലുകൾ (നിർബന്ധമായും വേണം) | [ക്ലയന്റ് രജിസ്ട്രേഷൻ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR ഒഴിവാക്കി |
| പുതുക്കൽ സ്കോപ്പ് വിപുലീകരിക്കരുത് | [RFC 6749 വിഭാഗം 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| മെറ്റാഡാറ്റ URL-കളും ഇഷ്യൂവറും പൊരുത്തപ്പെടുന്നു | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) വിഭാഗങ്ങൾ 3.1, 3.3 | RFC |
| ആക്സസ് ടോക്കൺ `typ` `at+jwt` കൂടാതെ `iss` കൂടാതെ `aud` പരിശോധനകൾ | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) വിഭാഗം 4 | RFC |
| ടോക്കൺ എക്സ്ചേഞ്ച്, JWT ബെയറർ ഗ്രാന്റ്, ക്ലയന്റ് അസർഷനുകൾ, PKCE, റിസോഴ്‌സ് ഇൻഡിക്കേറ്ററുകൾ, സംരക്ഷിത റിസോഴ്‌സ് മെറ്റാഡാറ്റ | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### സ്പെസിഫിക്കേഷനല്ല, ലാബ് പ്രയോഗം

- ഈ `user_delegation_required` പിശകും സേവന ടോക്കണുകൾക്ക് ഉപയോക്തൃ ഉപകരണങ്ങൾ വിളിക്കാനാവില്ലെന്ന നിയമവും
  ഈ ലാബിന്റെ സെർവർ നയമാണ്.
- IdP-യുടെ ഗ്രൂപ്പ് നയം, ഓരോ സേവനത്തിനുമുള്ള സ്കോപ്പ് പരിധികൾ, കൂടാതെ
  ഓതറൈസേഷൻ സെർവർ ഒഴിവാക്കാൻ തീരുമാനിക്കുന്ന `offline_access` എന്നിവ ഫിക്‌ചർ ക്രമീകരണങ്ങളാണ്.
- പുതുക്കൽ ടോക്കൺ നിരസിച്ചശേഷം അതേ സ്കോപ്പുകളോടെ വീണ്ടും അംഗീകാരം നേടുന്നത് സുരക്ഷിതമായ
  പ്രയോഗമാണ്; മുകളിലെ നിർബന്ധമായും പാടില്ല എന്ന വ്യവസ്ഥയിൽ നിന്നാണ് ഇത് വരുന്നത്. സ്പെസിഫിക്കേഷൻ
  ക്ലയന്റ് തുടർന്ന് എന്ത് ചെയ്യണമെന്ന് നിർദേശിക്കുന്നില്ല.
- ഉപയോക്തൃ സബ്ജക്ടുമായി പൊരുത്തപ്പെടുന്ന ക്ലയന്റ് ID നിരസിക്കൽ, വീണ്ടും പ്ലേ ചെയ്ത അസർഷനുകൾ നിരസിക്കൽ,
  അസർഷന്റെ കാലാവധി 300 സെക്കൻഡായി പരിമിതപ്പെടുത്തൽ എന്നിവ സുരക്ഷാ
  ശക്തിപ്പെടുത്തൽ തീരുമാനങ്ങളാണ്.
- `X-Fixture-User` ബ്രൗസർ സെഷനു പകരമാണ്. യഥാർത്ഥ ഓതറൈസേഷൻ സെർവറുകൾ
  കുക്കികളും സൈൻ-ഇൻ പേജും ഉപയോഗിക്കുന്നു.

തിരികെ പോകുക: [വിപുലമായ വിഷയങ്ങൾ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
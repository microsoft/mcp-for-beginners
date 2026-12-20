# ഈ ടോക്കൺ ആരാണ് നൽകിയതും, ആർക്കുവേണ്ടിയുള്ളതുമാണ്?

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഓരോ ആക്‌സസ് ടോക്കണും രണ്ട് ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുന്നു: അത് നൽകിയത് ആരാണ്, അത് ആർക്കുവേണ്ടിയാണ്. ഇതിൽ
ലാബിൽ, ഒരു MCP സെർവറിനായി ടോക്കൺ നേടാനുള്ള മൂന്ന് മാർഗങ്ങൾ പ്രാദേശിക ഫിക്‌ചറുകൾക്കെതിരെ നിങ്ങൾ സമാന്തരമായി പ്രവർത്തിപ്പിക്കുന്നു.
തുടർന്ന് ഓരോ ടോക്കണിന്റെയും issuer (`iss`), subject
(`sub`), audience (`aud`)എന്നിവ വായിക്കുകയും, ഈ ചോദ്യങ്ങളിലേതിനും തെറ്റായ ഉത്തരം നൽകുന്ന ടോക്കണുകളെ സെർവറുകൾ നിരസിക്കുന്നത് കാണുകയും ചെയ്യുന്നു.
രണ്ടിനും തെറ്റായ ഉത്തരം നൽകുന്ന ടോക്കണുകളെ സെർവറുകൾ നിരസിക്കുന്നത്.

ഒരു ഓഫീസ് കെട്ടിടത്തെക്കുറിച്ച് ചിന്തിക്കൂ. ഒരു **സന്ദർശക ബാഡ്ജ്** ഉപയോക്താവിന്റെ പ്രതിനിധീകരിച്ചുള്ള അനുമതിയാണ്: അതിഥി സൈൻ ഇൻ ചെയ്തശേഷം, ഒരു നിലയിലേക്ക് പോകാൻ സ്വീകരണകേന്ദ്രം
ഒരു അതിഥിക്കായി അത് അച്ചടിക്കുന്നു. ഒരു **ഡെലിവറി
വാൻ പാസ്** ക്ലയന്റ് ക്രെഡൻഷ്യലുകളാണ്: അത് ഒരു വാഹനത്തിന് അകത്തേക്ക് പ്രവേശനം നൽകുന്നു, എന്നാൽ അതിന് പിന്നിൽ ആരുമില്ലാത്തതിനാൽ
ആർക്കും ഓഫീസിൽ പ്രവേശിക്കാൻ അതിന് കഴിയില്ല. ഒരു **ജീവനക്കാരന്റെ ബാഡ്ജ്** ആസ്ഥാന ഓഫീസ് നൽകുന്നതാണ്
എന്റർപ്രൈസ്-മാനേജ്ഡ് ഓതറൈസേഷൻ (EMA): ആസ്ഥാന ഓഫീസ് ജീവനക്കാരന് ഉറപ്പുനൽകുന്നു, തുടർന്ന് പ്രാദേശിക സ്വീകരണകേന്ദ്രം ആ കത്ത് ഒരു നിലയിലേക്കുള്ള ബാഡ്ജാക്കി മാറ്റുന്നു. ആരും
ഒരു വാതിൽ നേരിട്ട് തുറക്കാൻ ആസ്ഥാന ഓഫീസിന്റെ കത്ത് ഉപയോഗിക്കുന്നില്ല.
ആസ്ഥാന ഓഫീസിന്റെ കത്ത് ഉപയോഗിച്ച് ആരും നേരിട്ട് വാതിൽ തുറക്കുന്നില്ല.

ഈ ലാബിൽ രണ്ട് Stable authorization വിപുലീകരണങ്ങളും, ക്ലയന്റുകൾ മെറ്റാഡാറ്റ കണ്ടെത്തുന്ന രീതിയിലെ ഒരു മാറ്റവും, ടോക്കണുകൾ ദുരുപയോഗം ചെയ്യാതിരിക്കാനുള്ള പരിശോധനകളും ഉൾപ്പെടുന്നു:
ടോക്കണുകൾ ദുരുപയോഗിക്കപ്പെടാതിരിക്കാൻ സഹായിക്കുന്ന പരിശോധനകളും:

- [എന്റർപ്രൈസ്-മാനേജ്ഡ് ഓതറൈസേഷൻ](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [ഓതറൈസേഷൻ സെർവർ കണ്ടെത്തൽ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  പാത്തുള്ള issuer-ുകൾക്കായി (SEP-2351)
- [റിഫ്രഷ് ടോക്കണുകൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  നൽകാൻ ഓതറൈസേഷൻ സെർവർ വിസമ്മതിച്ചേക്കാം (SEP-2207)
- ഓതറൈസേഷൻ പ്രതികരണത്തിലെ issuer പരിശോധനകൾ
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), കൂടാതെ ഓരോ issuer-നും പ്രത്യേകം സൂക്ഷിക്കുന്ന ക്ലയന്റ്
  ക്രെഡൻഷ്യലുകൾ

> [!IMPORTANT]
> ഇവിടെയുള്ളതെല്ലാം പഠനത്തിനായുള്ള ഫിക്‌ചറുകളാണ്. ഐഡന്റിറ്റി പ്രൊവൈഡറും ഓതറൈസേഷൻ
> സെർവറുകളും MCP സെർവറുകളും താൽക്കാലികമായി ഉപയോഗിക്കുന്ന ES256 കീകളും സ്ഥിരമായ ക്ലോക്കും ഉപയോഗിച്ച് ടോക്കണുകളിൽ ഒപ്പിടുന്ന Python ഒബ്ജക്റ്റുകളാണ്.
> അഭ്യർത്ഥനകളൊന്നും പ്രോസസിന് പുറത്തേക്ക് പോകുന്നില്ല. ഈ ഫിക്‌ചറുകൾ പ്രൊഡക്ഷനിൽ ഉപയോഗിക്കരുത്.
> പകരം, നിങ്ങളുടെ ഐഡന്റിറ്റി പ്രൊവൈഡറും MCP SDK-യും ഉപയോഗിക്കുക.

## പഠനലക്ഷ്യങ്ങൾ

- മൂന്ന് ഫ്ലോകൾ വരച്ചുകാണിക്കുക: authorization code-ഉം PKCE-യും ഉപയോഗിച്ചുള്ള ഉപയോക്തൃ പ്രതിനിധീകരണം,
  മെഷീൻ-ടു-മെഷീൻ (M2M) ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് വിപുലീകരണത്തോടൊപ്പം, കൂടാതെ EMA
  ഐഡന്റിറ്റി അസർഷനെ ആക്‌സസ് ടോക്കണിനായി കൈമാറ്റം ചെയ്യൽ.
- ഓരോ ഫ്ലോയിലെയും ഓരോ ടോക്കണിന്റെയും issuer, subject, audience എന്നിവ പറയുകയും,
  ID ടോക്കണിനും ID-JAG-നും ആക്‌സസ് ടോക്കണിനും മൂന്ന് വ്യത്യസ്ത audience-ുകൾ ഉള്ളത് എന്തുകൊണ്ടെന്ന്
  വിശദീകരിക്കുകയും ചെയ്യുക.
- ഒരു സേവന ഐഡന്റിറ്റിയെ എന്റർപ്രൈസ് ഐഡന്റിറ്റി പ്രൊവൈഡർ വഴി പ്രതിനിധീകരിക്കപ്പെടുന്ന ഉപയോക്താവുമായി
  താരതമ്യം ചെയ്യുക (IdP).
- ഒരു ഓതറൈസേഷൻ സെർവർ വിപുലീകരണം പരസ്യപ്പെടുത്താത്തപ്പോൾ അത് തിരിച്ചറിയുകയും,
  കോർ ഫ്ലോയിലേക്ക് മാറുകയോ വൃത്തിയായി പരാജയപ്പെടുകയോ ചെയ്യുക.
- MCP ആവശ്യപ്പെടുന്ന ക്രമത്തിൽ, പാത്തുള്ള issuer-നുള്ള മെറ്റാഡാറ്റ URL-കൾ നിർമ്മിക്കുക.
- റിഫ്രഷ് ടോക്കൺ നൽകാൻ വിസമ്മതിക്കുന്ന ഓതറൈസേഷൻ സെർവറിനെ കൈകാര്യം ചെയ്യുക,
  കൂടുതൽ ആക്‌സസ് ആവശ്യപ്പെടാതെ.
- മൂന്ന് issuer പരിശോധനകൾ തമ്മിലുള്ള വ്യത്യാസം തിരിച്ചറിയുക: മെറ്റാഡാറ്റ issuer, ഓതറൈസേഷൻ പ്രതികരണ
  issuer, ആക്‌സസ് ടോക്കൺ issuer.
- ഓതറൈസേഷൻ സെർവർ issuer അനുസരിച്ച് ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ വേർതിരിച്ച് സൂക്ഷിക്കുകയും,
  ശുപാർശ ചെയ്യുന്ന ക്രമത്തിൽ രജിസ്റ്റർ ചെയ്യുകയും ചെയ്യുക.

## മുൻവ്യവസ്ഥകൾ

OAuth വിഭാഗങ്ങൾ വായിക്കുക: [MCP സുരക്ഷ](../../02-Security/README.md).
[Entra ID പാഠവും](../mcp-security-entra/README.md) അതുപോലെ
[OAuth 2.0 ഡെമോയും](../mcp-oauth2-demo/README.md) ഒരു യഥാർത്ഥ tenant-ഉം Spring ഓതറൈസേഷൻ സെർവറും കാണിക്കുന്നു.
ഈ ലാബിന് അവ രണ്ടും ആവശ്യമില്ല.

| ഭാഷ | റൺടൈം | പിൻ ചെയ്ത SDK | നിർദ്ദേശങ്ങൾ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python പരിഹാരം](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | ഒന്നുമില്ല; TypeScript `6.0.3` ബിൽഡിനായി | [TypeScript പരിഹാരം](solution/typescript/README.md) |
| HTTP | ഏതെങ്കിലും Markdown വ്യൂവർ | ഒന്നുമില്ല | [ട്രാൻസ്ക്രിപ്റ്റുകൾ](#run-the-lab) |

ക്ലൗഡ് റിസോഴ്‌സുകളോ അക്കൗണ്ടുകളോ നെറ്റ്‌വർക്ക് ആക്‌സസോ ആവശ്യമില്ല. TypeScript
പോർട്ട്, അതേ പ്രാദേശിക issuer-ുകൾ ഉപയോഗിച്ച് കോർ കരാർ പ്രവർത്തിപ്പിക്കുന്നു. എല്ലാ Python ടെസ്റ്റുകളും ഇത് ആവർത്തിക്കുന്നില്ല;
വിശദാംശങ്ങൾക്ക് അതിന്റെ README കാണുക.

60 മുതൽ 90 മിനിറ്റ് വരെ സമയം മാറ്റിവെക്കുക.

## കക്ഷികളെ പരിചയപ്പെടുക

| കക്ഷി | ഐഡന്റിഫയർ | പങ്ക് |
| --- | --- | --- |
| എന്റർപ്രൈസ് IdP | `https://idp.example.com` | ഉപയോക്താക്കളെ സൈൻ ഇൻ ചെയ്യിക്കുകയും ID ടോക്കണുകളും ID-JAG-കളും നൽകുകയും ചെയ്യുന്നു |
| MCP ഓതറൈസേഷൻ സെർവർ, tenant 1 | `https://auth.example.com/tenant1` | രണ്ട് MCP സെർവറുകൾക്കുമുള്ള ആക്‌സസ് ടോക്കണുകൾ നൽകുന്നു. ഇതിന്റെ issuer-ന് ഒരു പാത്തുണ്ട്. |
| MCP ഓതറൈസേഷൻ സെർവർ, tenant 2 | `https://auth.example.com/tenant2` | നോട്ട്സ് സെർവർ മാറുമ്പോൾ മാത്രം ഉപയോഗിക്കുന്നു |
| MCP സെർവർ A | `https://mcp.example.com/notes` | നോട്ട്സ് ടൂളുകൾ: `list_my_notes`, `create_note`, `index_stats` |
| MCP സെർവർ B | `https://mcp.example.com/reports` | റിപ്പോർട്ട്സ് ടൂൾ: `nightly_summary` |
| ഉപയോക്താക്കൾ | `00u-alice` (ഫിനാൻസ്), `00u-bob` (സെയിൽസ്) | എന്റർപ്രൈസ് നയം ഫിനാൻസിന് വായിക്കാനും എഴുതാനും, സെയിൽസിന് വായിക്കാൻ മാത്രം അനുമതി നൽകുന്നു |

ക്ലയന്റുകൾ `notes-desktop` (ഉപയോക്താവ് സൈൻ ഇൻ ചെയ്യുന്ന ഡെസ്‌ക്‌ടോപ്പ് ആപ്പും),
`notes-agent` (എന്റർപ്രൈസ് IdP ഉറപ്പുനൽകുന്ന AI ഏജന്റും)ഉം രണ്ട് സേവനങ്ങളും
ഉപയോക്താവില്ലാത്തവ: `notes-indexer` കൂടാതെ `nightly-report-bot`.

## ആക്‌സസ് ടോക്കൺ നേടാനുള്ള മൂന്ന് മാർഗങ്ങൾ

### authorization code-ഉം PKCE-യും ഉപയോഗിച്ചുള്ള ഉപയോക്തൃ പ്രതിനിധീകരണം

ഇതാണ് അടിസ്ഥാന MCP ഫ്ലോ. ആലീസ് ഒരു ഡെസ്‌ക്‌ടോപ്പ് ആപ്പ് ഉപയോഗിക്കുന്നു. ആപ്പ് അവളുടെ ബ്രൗസറിനെ PKCE ചലഞ്ചോടുകൂടി MCP ഓതറൈസേഷൻ സെർവറിലേക്ക്
അയയ്ക്കുന്നു
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) കൂടാതെ ഒരു `resource`
പാരാമീറ്ററും ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ഉപയോഗിച്ച്
MCP സെർവറിനെ സൂചിപ്പിക്കുന്നു. തിരികെ ലഭിക്കുന്ന ആക്‌സസ് ടോക്കൺ ആലീസിനെക്കുറിച്ചുള്ളതും ആ സെർവറിനുവേണ്ടിയുള്ളതുമാണ്.
ആ സെർവറിനുവേണ്ടിയുള്ളതുമാണ്.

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

എപ്പോൾ `create_note` തിരികെ നൽകുന്നു `403 insufficient_scope`, ആപ്പ്
[സ്റ്റെപ്പ്-അപ്പ് ഫ്ലോ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
പ്രവർത്തിപ്പിച്ച്, മുമ്പ് ആവശ്യപ്പെട്ടതും ചലഞ്ച്
സൂചിപ്പിക്കുന്നതുമായ അനുമതികളുടെ സംയോജനം (SEP-2350)ആവശ്യപ്പെടുന്നു. കാണുക: [ട്രാൻസ്ക്രിപ്റ്റ് 01](transcripts/01-user-delegation.md).

### ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് വിപുലീകരണം ഉപയോഗിച്ചുള്ള മെഷീൻ-ടു-മെഷീൻ

ഒരു രാത്രികാല ജോലിക്ക് ഉപയോക്താവില്ല. ഒപ്പിട്ട ക്ലയന്റ് അസർഷൻ ഉപയോഗിച്ച് അത് സ്വന്തം ഐഡന്റിറ്റി
തെളിയിക്കുന്നു ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ഉപയോഗിക്കുന്നു
ആ `client_credentials` ഗ്രാന്റ്. ബ്രൗസറോ സമ്മത സ്ക്രീനോ ഇല്ല.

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

### എന്റർപ്രൈസ്-മാനേജ്ഡ് ഓതറൈസേഷൻ

ആലീസ് ഇതിനകം കമ്പനിയുടെ IdP വഴി ഒരു AI ഏജന്റിൽ സൈൻ ഇൻ ചെയ്തിട്ടുണ്ട്, അതിനാൽ ഏജന്റിന്റെ കൈവശം അവളുടെ ID ടോക്കണുണ്ട്. ആ ID ടോക്കൺ
ഒരു
ഐഡന്റിറ്റി അസർഷൻ JWT ഓതറൈസേഷൻ ഗ്രാന്റിലേക്ക് (ID-JAG) ടോക്കൺ എക്സ്ചേഞ്ച് ഉപയോഗിച്ച്
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))മാറ്റാൻ ഏജന്റ് IdP-യോട് ആവശ്യപ്പെടുന്നു. തുടർന്ന് അത്
ID-JAG-നെ JWT bearer grant സഹിതം MCP ഓതറൈസേഷൻ സെർവറിന് നൽകുന്നു. ആലീസിന്
സമ്മത സ്ക്രീനൊന്നും കാണില്ല; ഏജന്റിന് എന്തുചെയ്യാമെന്ന് IdP-യുടെ നയമാണ് തീരുമാനിക്കുന്നത്.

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
അവസാന അഭ്യർത്ഥന ID-JAG നേരിട്ട് MCP സെർവറിന് അയയ്ക്കുന്നു; സെർവർ അത് നിരസിക്കുന്നു.

## ഓരോ ടോക്കണിന്റെയും issuer-ഉം audience-ഉം പരിശോധിക്കുക

### ID-JAG എക്സ്ചേഞ്ചിലെ issuer-ുകളും audience-ുകളും

മൂന്ന് ടോക്കണുകൾ, രണ്ട് issuer-ുകൾ, മൂന്ന് audience-ുകൾ. ഓരോ ടോക്കണും അടുത്ത ഘട്ടത്തിൽ മാത്രമേ
സാധുവാകൂ. ലേബലുകൾ ഫിക്‌ചറിലെ യഥാർത്ഥ claim മൂല്യങ്ങളാണ്; ഒരു ടെസ്റ്റ്
വിനിമയത്തിലുള്ള ടോക്കണുകളുമായി അവയെ താരതമ്യം ചെയ്യുന്നു.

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

- ആ **ID ടോക്കണിന്റെ**'audience SSO ക്ലയന്റാണ് (`notes-agent-sso`). അത്
  ആലീസ് ഏജന്റിൽ സൈൻ ഇൻ ചെയ്തെന്ന് തെളിയിക്കുന്നു. മറ്റൊരിടത്തും ഇത് പ്രയോജനപ്പെടില്ല.
- ആ **ID-JAG-ന്റെ**'audience MCP ഓതറൈസേഷൻ സെർവറിന്റെ issuer ആണ്. EMA
  സ്പെസിഫിക്കേഷൻ പറയുന്നത്, ടോക്കൺ എക്സ്ചേഞ്ചിലെ `audience` "**MUST** Resource Authorization Server-ന്റെ issuer
  ഐഡന്റിഫയർ ആയിരിക്കണം എന്നാണ്; കൂടാതെ `resource`സജ്ജീകരിച്ചിട്ടുണ്ടെങ്കിൽ,
  "**MUST** MCP Server-ന്റെ Resource Identifier ആയിരിക്കണം"
  ([EMA വിഭാഗം 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- ആ **ആക്‌സസ് ടോക്കണിന്റെ**'audience MCP സെർവറാണ്. ഓതറൈസേഷൻ സെർവർ അത്
  "**MUST**" ID-JAG-ലെ `resource` claim
  ഉപയോഗിച്ച് തിരിച്ചറിയുന്ന MCP Server-ലേക്ക് മാത്രം പരിമിതപ്പെടുത്തണം" (EMA വിഭാഗം 5.1).

MCP സെർവർ സ്വീകരിക്കുന്നത് സ്വന്തം ഓതറൈസേഷൻ സെർവറിൽ നിന്നുള്ള `at+jwt` ടോക്കണുകൾ
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) മാത്രമാണ്; audience ആയി ആ സെർവർ തന്നെയായിരിക്കണം. അതുകൊണ്ടാണ് ആലീസ് രണ്ടിന്റെയും subject ആയിരുന്നാലും,
അത് ID-JAG ഒരിക്കലും സ്വീകരിക്കാത്തത്.
ആലീസ് രണ്ടിന്റെയും subject ആയിരുന്നാലും, അത് ID-JAG ഒരിക്കലും സ്വീകരിക്കുന്നില്ല.

### ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് കരാറിലെ issuer-ുകളും audience-ുകളും

M2M-ൽ, ക്ലയന്റ് സ്വന്തം അസർഷൻ നൽകുന്നു; ഉപയോക്താവ് എവിടെയും ഉൾപ്പെടുന്നില്ല.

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

ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് വിപുലീകരണം അസർഷന്റെ `iss` യും `sub` യും
ക്ലയന്റ് ID ആയിരിക്കണമെന്നും, അതിന്റെ `aud` ഓതറൈസേഷൻ സെർവറിന്റെ issuer ഐഡന്റിഫയർ ആയിരിക്കണമെന്നും പറയുന്നു —
ടോക്കൺ എൻഡ്‌പോയിന്റ് URL അല്ല, “ഏക മൂല്യമായി”
([OAuth ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
ടോക്കൺ എൻഡ്‌പോയിന്റിനെ ലക്ഷ്യമിടുന്ന അസർഷനുകൾ ഫിക്‌ചർ നിരസിക്കുന്നു; വീണ്ടും ഉപയോഗിക്കുന്ന അസർഷനുകളും
അത് നിരസിക്കുന്നു.

### ലാബിലെ എല്ലാ ടോക്കണുകളും

| ടോക്കൺ | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | പ്രവർത്തിക്കുന്നത് | പരിശോധിക്കുന്നത് |
| --- | --- | --- | --- | --- | --- |
| ഉപയോക്തൃ പ്രതിനിധീകരണ ആക്‌സസ് ടോക്കൺ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ആലീസ്, പ്രതിനിധീകരിക്കുന്നത് `notes-desktop` | MCP സെർവർ A |
| ക്ലയന്റ് അസർഷൻ | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | ആരുമല്ല. ഇത് ക്ലയന്റിന്റെ ഐഡന്റിറ്റി തെളിയിക്കുന്നു. | MCP ഓതറൈസേഷൻ സെർവർ |
| ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് ആക്‌സസ് ടോക്കൺ | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | സേവനം തന്നെയാണ് | MCP സെർവർ B |
| ID ടോക്കൺ | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | ആലീസ്, ഏജന്റിൽ സൈൻ ഇൻ ചെയ്യുമ്പോൾ | ഏജന്റ് |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | ആലീസ്, പ്രതിനിധീകരിക്കുന്നത് `notes-agent` | MCP ഓതറൈസേഷൻ സെർവർ |
| EMA ആക്‌സസ് ടോക്കൺ | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | ആലീസ്, പ്രതിനിധീകരിക്കുന്നത് `notes-agent` | MCP സെർവർ A |

സെർവർ B-യ്ക്കുള്ള ടോക്കൺ സെർവർ A നിരസിക്കും; രണ്ട് സെർവറുകളും audience ആയുള്ള ടോക്കണും
tenant 2-ൽ നിന്നുള്ള ടോക്കണും, root issuer-നെ സൂചിപ്പിക്കുന്ന ടോക്കണും
`https://auth.example.com`കാലഹരണപ്പെട്ട ടോക്കണും നിരസിക്കും. ഓരോന്നിനും ലഭിക്കുന്നത്
`401 invalid_token`.

## സേവന ഐഡന്റിറ്റിയും ഉപയോക്തൃ പ്രതിനിധീകരണവും

രണ്ട് വിപുലീകരണങ്ങളും ബ്രൗസർ ഒഴിവാക്കുന്നതിനാൽ, അവ തമ്മിൽ ആശയക്കുഴപ്പമുണ്ടാകാൻ എളുപ്പമാണ്. വ്യത്യാസം
ടോക്കൺ ആരെക്കുറിച്ചാണ് എന്നതാണ്. ഇവിടെ, `notes-indexer` ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ ഉപയോഗിക്കുകയും
`notes-agent` അതേ നോട്ട്സ് സെർവറിൽ EMA ഉപയോഗിക്കുകയും ചെയ്യുന്നു.

| ചോദ്യം | ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ (സേവന ഐഡന്റിറ്റി) | എന്റർപ്രൈസ്-മാനേജ്ഡ് ഓതറൈസേഷൻ (ഉപയോക്തൃ പ്രതിനിധീകരണം) |
| --- | --- | --- |
| വിപുലീകരണം | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| ആരാണ് ആരംഭിക്കുന്നത് | ഉപയോക്താവ് ഇല്ലാത്ത ഷെഡ്യൂൾ ചെയ്ത ജോലി | താൻ സൈൻ ഇൻ ചെയ്തിട്ടുള്ള AI ഏജന്റ് വഴിയുള്ള ആലീസ് |
| വിളിക്കുന്നയാൾക്ക് ആരാണ് ഉറപ്പുനൽകുന്നത് | സീക്രട്ടോ ഒപ്പിട്ട അസർഷനോ ഉപയോഗിച്ച് ക്ലയന്റ് തന്നെ | ആലീസിനെക്കുറിച്ചുള്ള ID-JAG ഉപയോഗിച്ച് എന്റർപ്രൈസ് IdP |
| MCP ഓതറൈസേഷൻ സെർവറിലെ ഗ്രാന്റ് | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| ബ്രൗസർ റീഡയറക്ട് | ഒന്നുമില്ല | ഒന്നുമില്ല. ഏജന്റ് MCP ഓതറൈസേഷൻ സെർവറിന്റെ ഓതറൈസേഷൻ എൻഡ്‌പോയിന്റ് ഒരിക്കലും സന്ദർശിക്കുന്നില്ല. |
| ആക്‌സസ് ടോക്കൺ `sub` | `notes-indexer`, ക്ലയന്റ് | `00u-alice`, ഉപയോക്താവ് |
| ആക്‌സസ് ടോക്കൺ `client_id` | `notes-indexer` | `notes-agent` |
| ആക്‌സസ് ടോക്കൺ `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| സ്കോപ്പുകൾക്ക് പരിധി നിശ്ചയിക്കുന്നത് ആര് | ആ ക്ലയന്റിനായി ഓതറൈസേഷൻ സെർവർ അനുവദിക്കുന്ന പരിധി (`notes:read`) | ആദ്യം ഉപയോക്താവിന്റെ ഗ്രൂപ്പിനുള്ള IdP നയം, തുടർന്ന് ഓതറൈസേഷൻ സെർവർ |
| `list_my_notes` (ഒരു ഉപയോക്താവിനുവേണ്ടി പ്രവർത്തിക്കുന്നു) | 403 `user_delegation_required` | 200, പ്രതിനിധീകരിച്ച് പ്രവർത്തിക്കുന്നു `00u-alice` |
| `index_stats` (സേവന ടൂൾ) | 200, ഉപയോക്താവില്ല: സേവനം സ്വന്തം നിലയിലാണ് പ്രവർത്തിക്കുന്നത് | 200, വേണ്ടി പ്രവർത്തിക്കുന്നത് `00u-alice` |
| റിഫ്രഷ് ടോക്കൺ | ഒന്നുമില്ല. അതേ ക്രെഡൻഷ്യലുകൾ ഉപയോഗിച്ച് പുതിയ ടോക്കൺ അഭ്യർത്ഥിക്കുക. | ഒന്നുമില്ല. IdP-യിൽ നിന്ന് പുതിയ ID-JAG നേടുക. |

ഒരു ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് ടോക്കണിന് `sub` തുല്യമാണ് `client_id`. notes സെർവർ
അതിനെ “ഉപയോക്താവില്ല” എന്നായി കണക്കാക്കി, ഒരു ഉപയോക്താവിന് വേണ്ടി പ്രവർത്തിക്കുന്ന ടൂളുകൾ നിരസിക്കുന്നു. ഇത് ഈ ലാബിലെ സെർവർ
നയമാണ്; എക്സ്റ്റൻഷനിൽ നിന്നുള്ള നിയമമല്ല. ഒരു സേവനത്തിന് ഏതെല്ലാം
ടൂളുകൾ വിളിക്കാമെന്ന് നിങ്ങളുടെ സെർവർ തീരുമാനിക്കുന്നു. യാദൃച്ഛികമായി ഏതെങ്കിലും ഉപയോക്താവിന്റെ
subject-നോട് പൊരുത്തപ്പെടുന്ന client ID-യെ ആ ഉപയോക്താവായി പ്രവർത്തിക്കാൻ ഒരിക്കലും അനുവദിക്കരുത്; ഈ ലാബിലെ authorization server അത്തരം ക്ലയന്റിനെ
രജിസ്റ്റർ ചെയ്യാൻ നിരസിക്കുന്നു.

EMA വഴിയും നയം അതേ രീതിയിൽ പ്രവർത്തിക്കുന്നു. Bob sales-ലായതിനാൽ IdP അവന്
`notes:read` മാത്രം നൽകുന്നു. `create_note` ആവശ്യപ്പെടുമ്പോൾ `notes:write`, ഏജന്റ്
മുകളിലേക്ക് ഉയർത്താൻ ശ്രമിക്കുന്നു; IdP ഇപ്പോഴും വായനാമാത്രമെന്ന് പറയുന്നു, തുടർന്ന് ഏജന്റ്
`403 insufficient_scope` ഉപയോഗിച്ച് വീണ്ടും ശ്രമിക്കാതെ നിർത്തുന്നു.

## എക്സ്റ്റൻഷൻ ചർച്ച ചെയ്ത് പിന്തുണയില്ലെങ്കിൽ പകരം മാർഗത്തിലേക്ക് മാറുക

എക്സ്റ്റൻഷനുകൾ ഓപ്റ്റ്-ഇൻ ആണ്: “എക്സ്റ്റൻഷനുകൾ ഓപ്റ്റ്-ഇൻ ആണ്; ഡിഫോൾട്ടായി ഒരിക്കലും സജീവമല്ല”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
ഓരോ വശവും തങ്ങൾ പിന്തുണയ്ക്കുന്നതെന്തെന്ന് വ്യക്തമാക്കുന്നു:

- ക്ലയന്റ് ഓരോ അഭ്യർത്ഥനയുടെയും
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`ൽ എക്സ്റ്റൻഷൻ ഉൾപ്പെടുത്തുന്നു.
  ട്രാൻസ്ക്രിപ്റ്റുകളിൽ അത് ഓരോ `tools/call`.
- EMA-യ്ക്കായി, ക്ലയന്റ് MCP authorization server-ന്റെ മെറ്റാഡാറ്റയിൽ
  `urn:ietf:params:oauth:grant-profile:id-jag` എന്നത് പരിശോധിക്കുന്നു
  `authorization_grant_profiles_supported` (EMA വിഭാഗം 6)ലും IdP-യുടെ
  മെറ്റാഡാറ്റയിൽ `urn:ietf:params:oauth:token-type:id-jag` എന്നതും
  `identity_chaining_requested_token_types_supported`.
- ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾക്കായി, authorization server `client_credentials`
  എന്നത് `grant_types_supported`ൽ പട്ടികപ്പെടുത്തുന്നു. ഒരു MCP സെർവറിന് എക്സ്റ്റൻഷൻ അതിന്റെ
  കഴിവുകളിലും പരസ്യപ്പെടുത്താം; എക്സ്റ്റൻഷൻ അതിനെ ഓപ്ഷണൽ, എന്നാൽ `server/discover` ശുപാർശ ചെയ്യപ്പെടുന്നത് എന്ന് വിളിക്കുന്നു
  .

ഒരു വശം എക്സ്റ്റൻഷനെ പിന്തുണയ്ക്കാത്തപ്പോൾ, “പിന്തുണയ്ക്കുന്ന വശം
കോർ പ്രോട്ടോക്കോൾ പെരുമാറ്റത്തിലേക്ക് മടങ്ങുകയോ, എക്സ്റ്റൻഷൻ നിർബന്ധമാണെങ്കിൽ അഭ്യർത്ഥന അനുയോജ്യമായ പിശകോടെ നിരസിക്കുകയോ വേണം”
എന്ന് പറയുന്നു
([തകരാറില്ലാത്ത പകരംമാറ്റം](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
ലാബ് ഈ രണ്ട് ഫലങ്ങളും പരിശോധിക്കുന്നു:

| സാഹചര്യം | ക്ലയന്റ് ചെയ്യുന്നത് | അനുവദിച്ച പ്രവേശനം |
| --- | --- | --- |
| authorization server ID-JAG പ്രൊഫൈൽ പരസ്യപ്പെടുത്തുന്നില്ല, ഏജന്റിന് പകരം മാർഗമുണ്ട് | കോർ ഓതറൈസേഷൻ കോഡ് ഫ്ലോ ഉപയോഗിക്കുന്നു. IdP-യെ ഒരിക്കലും വിളിക്കുന്നില്ല. | അതേ `notes:read` അത് അഭ്യർത്ഥിക്കുമായിരുന്ന |
| അതേ, എന്നാൽ ഏജന്റിന് EMA നിർബന്ധമാണ് | ഉയർത്തുന്നു `ExtensionUnavailable` ടോക്കൺ അഭ്യർത്ഥനയൊന്നും അയയ്ക്കുന്നതിന് മുമ്പ് | ഒന്നുമില്ല |
| authorization server പിന്തുണയ്ക്കുന്നില്ല `client_credentials` | ഉയർത്തുന്നു `ExtensionUnavailable`. ക്രെഡൻഷ്യലുകളൊന്നും അയയ്ക്കുന്നില്ല. | ഒന്നുമില്ല |
| MCP സെർവർ client credentials എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തുന്നില്ല | എന്നിട്ടും പ്രവർത്തിക്കുന്നു: authorization server മെറ്റാഡാറ്റയാണ് തീരുമാനിക്കുന്നത് | `reports:read` മാത്രം |

പകരംമാർഗത്തിലേക്ക് മാറുന്നത് കൂടുതൽ ആവശ്യപ്പെടുക എന്നർത്ഥമല്ല. പകരംമാർഗം ഉപയോഗിക്കുന്ന ക്ലയന്റ് MCP സെർവർ വ്യക്തമാക്കിയ
സ്കോപ്പുകളാണ് അഭ്യർത്ഥിക്കുന്നത്; എക്സ്റ്റൻഷൻ അനുവദിച്ചേക്കാവുന്ന മറ്റൊന്നുമല്ല. കാണുക
[ട്രാൻസ്ക്രിപ്റ്റ് 04](transcripts/04-extension-not-advertised.md).

## പാതയുള്ള issuer-ന്റെ മെറ്റാഡാറ്റ കണ്ടെത്തുക

Tenant 1-ന്റെ issuer-ന് ഒരു പാതയുണ്ട്: `https://auth.example.com/tenant1`. ഇത് URL-ൽ
ഒരു `/.well-known/` നാമം ചേർക്കാനുള്ള രണ്ട് വഴികളിലൊന്നാണ്:

- **പാതയ്ക്കുള്ളിൽ ചേർക്കൽ** ഹോസ്റ്റിനും പാതയ്ക്കും ഇടയിൽ well-known നാമം ചേർക്കുന്നു.
- **പാതയുടെ അവസാനം ചേർക്കൽ** പാതയ്ക്ക് ശേഷം well-known നാമം ചേർക്കുന്നു.

പാതാ ഘടകങ്ങളുള്ള issuer URL-കൾക്കായി, “ക്ലയന്റുകൾ **നിർബന്ധമായും** എൻഡ്‌പോയിന്റുകൾ താഴെക്കൊടുത്തിരിക്കുന്ന
മുൻഗണനാക്രമത്തിൽ ശ്രമിക്കണം”
([Authorization server കണ്ടെത്തൽ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. പാതയ്ക്കുള്ളിൽ ചേർക്കലോടെയുള്ള OAuth 2.0 authorization server മെറ്റാഡാറ്റ:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. പാതയ്ക്കുള്ളിൽ ചേർക്കലോടെയുള്ള OpenID Connect കണ്ടെത്തൽ:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. പാതയുടെ അവസാനം ചേർക്കലോടെയുള്ള OpenID Connect കണ്ടെത്തൽ:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP പോലെ പാതയില്ലാത്ത issuer-നായി, ക്ലയന്റ് ആദ്യം
`/.well-known/oauth-authorization-server` ഉം തുടർന്ന്
`/.well-known/openid-configuration` റൂട്ട് തലത്തിൽ ശ്രമിക്കുന്നു.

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

ഫിക്ചറിന് tenant 1-ന്റെ മെറ്റാഡാറ്റ ഈ മൂന്ന് URL-കളിലേതിൽ വേണമെങ്കിലും നൽകാനാകും. ഹോസ്റ്റ് റൂട്ടിൽ issuer ആയി
പറയുന്ന ഒരു വ്യാജ എൻട്രിയും അത് നൽകുന്നു `https://auth.example.com`
ഒരു `notes:admin` സ്കോപ്പും നൽകുന്നു. ക്ലയന്റ് ആദ്യത്തെ `200`ൽ തന്നെ നിർത്തുന്നു; ഒരിക്കലും
റൂട്ട് URL അഭ്യർത്ഥിക്കുന്നില്ല, കൂടാതെ `issuer` കൃത്യമായി
അന്വേഷിച്ച issuer-നോട് പൊരുത്തപ്പെടാത്ത ഒരു രേഖയും നിരസിക്കുന്നു. issuer-കൾ വ്യത്യസ്തമാണെങ്കിൽ,
“ക്ലയന്റ് **പാടില്ല** മെറ്റാഡാറ്റ ഉപയോഗിക്കാൻ”. MCP Python SDK-യും ഇതേ
പട്ടിക നിർമ്മിക്കുന്നു; ഒരു ടെസ്റ്റ് ഇവ രണ്ടും താരതമ്യം ചെയ്യുന്നു. കാണുക
[ട്രാൻസ്ക്രിപ്റ്റ് 05](transcripts/05-pathful-issuer-discovery.md), അതിൽ ആദ്യത്തെ രണ്ട്
URL-കൾ `404`.

## റിഫ്രഷ് ടോക്കൺ ഉറപ്പാണെന്ന് കരുതരുത്

ഇവ [റിഫ്രഷ് ടോക്കൺ നിയമങ്ങൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) ക്ലയന്റുകൾക്ക് അനുമതി നൽകുന്നതാണ്, ഉറപ്പുനൽകുന്നതല്ല. ഒരു ക്ലയന്റിന് "**ചെയ്യാം** ചേർക്കാൻ
`offline_access` എന്നത് `scope` പാരാമീറ്ററിൽ”, authorization server അത്
ൽ പട്ടികപ്പെടുത്തിയാൽ; എന്നാൽ അത് `scopes_supported`യും "**പാടില്ല** റിഫ്രഷ് ടോക്കണുകൾ നൽകുമെന്ന്
കരുതുക; തീരുമാനാധികാരം AS-നാണ്”. MCP സെർവറുകൾ "**ചെയ്യരുത്**" പട്ടികപ്പെടുത്താൻ
`offline_access` അവരുടെ സംരക്ഷിത റിസോഴ്‌സ് മെറ്റാഡാറ്റയിൽ.

Tenant 1 പട്ടികപ്പെടുത്തുന്നു `offline_access` യും `refresh_token` ഗ്രാന്റും; എന്നാൽ ഈ
സാഹചര്യത്തിൽ അത് ഒന്ന് നൽകാൻ വിസമ്മതിക്കുന്നു. അത് `notes:read` അനുവദിക്കുകയും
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

ക്ലയന്റ് അധിക സ്കോപ്പുകളോടെ വീണ്ടും ശ്രമിക്കുന്നില്ല; ടോക്കണില്ലാത്തതിനാൽ റിഫ്രഷ്
അഭ്യർത്ഥനയും അയയ്ക്കുന്നില്ല. ആക്സസ് ടോക്കൺ കാലഹരണപ്പെടുമ്പോൾ, ആദ്യം അഭ്യർത്ഥിച്ച അതേ സ്കോപ്പുകൾ മാത്രം ഉപയോഗിച്ച് വീണ്ടും ഓതറൈസ് ചെയ്യുന്നു. കാണുക
ട്രാൻസ്ക്രിപ്റ്റ് 06
[ട്രാൻസ്ക്രിപ്റ്റ് 06](transcripts/06-refresh-token-declined.md).

ലാബിലെങ്ങും രണ്ട് ബന്ധപ്പെട്ട നിയമങ്ങൾ ബാധകമാണ്:

- റിഫ്രഷ് ഒരിക്കലും സ്കോപ്പ് വിപുലീകരിക്കില്ല. യഥാർത്ഥ
  ഗ്രാന്റിനെക്കാൾ കൂടുതൽ ആവശ്യപ്പെടുന്ന റിഫ്രഷ് അഭ്യർത്ഥനയ്ക്ക് `invalid_scope`
  ([RFC 6749 വിഭാഗം 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  റിഫ്രഷ് ടോക്കൺ മറ്റൊരു റിസോഴ്‌സിലേക്ക് മാറ്റാനാവില്ല; ഓരോ റൊട്ടേറ്റ് ചെയ്ത റിഫ്രഷ് ടോക്കണും ഒരിക്കൽ മാത്രമേ പ്രവർത്തിക്കൂ. കൂടുതൽ സ്കോപ്പ് എപ്പോഴും ഉപയോക്താവിനോട് വീണ്ടും ചോദിക്കണമെന്നർത്ഥമാണ്.
  കൂടുതൽ സ്കോപ്പിന് ഉപയോക്താവിനോട് വീണ്ടും ചോദിക്കണം.
- EMA ആക്സസ് ടോക്കണുകൾക്കൊപ്പം റിഫ്രഷ് ടോക്കൺ ഉണ്ടാകില്ല. authorization server
  ID-JAG-നായി “റിഫ്രഷ് ടോക്കൺ തിരികെ നൽകാൻ പാടില്ല”; ആക്സസ് ടോക്കൺ കാലഹരണപ്പെടുമ്പോൾ ക്ലയന്റിന് പുതിയ
  ID-JAG ലഭിക്കും
  ([ID-JAG വിഭാഗം 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## മൂന്ന് വ്യത്യസ്ത issuer-കൾ പരിശോധിക്കുക

“Issuer” മൂന്ന് വേറിട്ട പരിശോധനകളിൽ വരുന്നു; ഓരോന്നും വ്യത്യസ്തമായൊരു
ആക്രമണം തടയുന്നു:

| പരിശോധന | താരതമ്യം ചെയ്യുന്നത് | ഇതുമായി | നിയമം | പൊരുത്തക്കേടുണ്ടെങ്കിൽ |
| --- | --- | --- | --- | --- |
| മെറ്റാഡാറ്റ issuer | `issuer` മെറ്റാഡാറ്റ രേഖയിലെ | URL നിർമ്മിക്കാൻ ഉപയോഗിച്ച issuer | [RFC 8414 വിഭാഗം 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | മെറ്റാഡാറ്റ ഉപയോഗിക്കരുത് |
| ഓതറൈസേഷൻ പ്രതികരണത്തിലെ issuer | `iss` നിങ്ങളുടെ ആപ്പിലേക്കുള്ള റീഡയറക്ടിൽ | ഉപയോക്താവിനെ അയച്ച issuer | [RFC 9207 വിഭാഗം 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | കോഡ് റിഡീം ചെയ്യരുത്; പിശകും കാണിക്കരുത് |
| ആക്സസ് ടോക്കൺ issuer | `iss` ടോക്കണിലെ claim | MCP സെർവറിന്റെ സ്വന്തം authorization server | [RFC 9068 വിഭാഗം 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

രണ്ടാമത്തെ പരിശോധന ഒരു കുഴപ്പത്തിലാക്കൽ ആക്രമണം തടയുന്നു: ദുഷ്ടമായ authorization server
നിങ്ങളുടെ ആപ്പിനെ വഞ്ചിച്ച് മറ്റൊരു സെർവറിന്റെ കോഡ് അതിന് അയപ്പിക്കുന്നു. MCP ക്ലയന്റുകൾ "**നിർബന്ധമായും**
അയയ്ക്കുന്നതിന് മുമ്പ് RFC9207 വിഭാഗം 2.4-ലെ സാധൂകരണം
ഏതെങ്കിലും ടോക്കൺ എൻഡ്‌പോയിന്റിലേക്ക് ഓതറൈസേഷൻ കോഡ് അയയ്ക്കണം”; ലളിതമായ സ്ട്രിംഗ്
താരതമ്യം ഉപയോഗിക്കണം; അക്ഷരവലുപ്പം ഏകീകരിക്കുകയോ അവസാന സ്ലാഷ് സാധാരണവൽക്കരിക്കുകയോ ചെയ്യരുത്
([ഓതറൈസേഷൻ പ്രതികരണ സാധൂകരണം](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` പ്രതികരണത്തിൽ | ക്ലയന്റിന്റെ നടപടി |
| --- | --- | --- |
| `true` | ഉണ്ട് | രേഖപ്പെടുത്തിയ issuer-നോട് താരതമ്യം ചെയ്യുക |
| `true` | ഇല്ല | പ്രതികരണം നിരസിക്കുക |
| `false` ഉണ്ട് അല്ലെങ്കിൽ ഇല്ല | ഉണ്ട് | രേഖപ്പെടുത്തിയ issuer-നോട് താരതമ്യം ചെയ്യുക |
| `false` ഉണ്ട് അല്ലെങ്കിൽ ഇല്ല | ഇല്ല | മുന്നോട്ടുപോകുക |

ലാബിലെ ടെസ്റ്റുകൾ ആ പട്ടികയിലെ ഓരോ വരിയും MCP Python SDK-ക്കെതിരെ പ്രവർത്തിപ്പിക്കുന്നു; അതിന്റെ
`validate_authorization_response_iss`ൽ പൊരുത്തക്കേട് ഉണ്ടായാൽ
ടോക്കൺ അഭ്യർത്ഥനയ്ക്ക് മുമ്പ് ക്ലയന്റ് നിർത്തുന്നുവെന്നും പരിശോധിക്കുന്നു. ഇതേ
[MCP സുരക്ഷാ](../../02-Security/samples/cimd-dcr-auth/README.md) പരിശോധനകൾ
ലുള്ള TypeScript മാതൃകയിലും ഉണ്ട്
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“issuer പൊരുത്തക്കേട് ടോക്കൺ കൈമാറ്റത്തിന് മുമ്പ് നിർത്തണം”.

> [!WARNING]
> ടോക്കണിന്റെ subject അത് ആരാണ് നൽകിയതെന്ന് പറയുന്നില്ല. ID-JAG-യും ആക്സസ്
> ടോക്കണും രണ്ടും `00u-alice`നെക്കുറിച്ചാണ്. എപ്പോഴും പരിശോധിക്കുക `iss`, `aud`യും `typ`
> ഒരുമിച്ച്; നിങ്ങൾ ക്രമീകരിച്ച issuer-കളെ മാത്രമേ വിശ്വസിക്കാവൂ.

## ഓരോ authorization server-നും ഒരിക്കൽ രജിസ്റ്റർ ചെയ്യുക

എല്ലാ ഓപ്ഷനുകളും പിന്തുണയ്ക്കുന്ന ക്ലയന്റുകൾ "**ചെയ്യണം**" ഈ ക്രമത്തിൽ രജിസ്റ്റർ ചെയ്യാൻ
([ക്ലയന്റ് രജിസ്ട്രേഷൻ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. ആ authorization server-നായി മുൻകൂട്ടി രജിസ്റ്റർ ചെയ്ത ക്ലയന്റ് വിവരങ്ങൾ.
2. ഒരു Client ID Metadata Document (CIMD)authorization server
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR)എന്ന് സജ്ജമാക്കിയാൽ; ഇത് ഒഴിവാക്കേണ്ടതാണെങ്കിലും
   പഴയ പതിപ്പുകളുമായുള്ള പൊരുത്തത്തിനായി നിലനിർത്തിയിരിക്കുന്നു.
4. ഉപയോക്താവിനോട് ചോദിക്കുക.

ക്രെഡൻഷ്യലുകൾ നൽകിയത് ഏത് authorization server ആണോ, അതിനാണ് അവയുടമസ്ഥത. ക്ലയന്റുകൾ
"**നിർബന്ധമായും** ആ ക്രെഡൻഷ്യലുകൾ അവ നൽകിയ നിർദ്ദിഷ്ട authorization server-നോട് ബന്ധിപ്പിക്കണം; അതിന്റെ
ഐഡന്റിഫയർ ഉപയോഗിച്ച് കീ ചെയ്തിരിക്കണം”; കൂടാതെ `issuer` ഇങ്ങനെ ബന്ധിപ്പിക്കണം
"**പാടില്ല** മറ്റൊരു authorization server-ൽ നിന്നുള്ള ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ വീണ്ടും ഉപയോഗിക്കാൻ”
(അതേ പേജ്, Authorization Server Binding).

ൽ [ട്രാൻസ്ക്രിപ്റ്റ് 07](transcripts/07-client-registration.md), notes സെർവർ
tenant 1-ൽ നിന്ന് tenant 2-ലേക്ക് മാറുന്നു. മൂന്ന് ഡെസ്ക്ടോപ്പ് ക്ലയന്റുകൾക്ക് tenant 1 നൽകിയ `notes-desktop`,
ഉണ്ട്; അതിനാൽ അവയൊന്നും അത് tenant 2-ലേക്ക് അയയ്ക്കുന്നില്ല:

- CIMD ക്ലയന്റ് ഏത് authorization server-ലും പ്രവർത്തിക്കുന്ന HTTPS client ID ഉപയോഗിക്കുന്നു
  CIMD പിന്തുണയ്ക്കുന്നു. അത് രജിസ്ട്രേഷൻ എൻഡ്‌പോയിന്റിനെ ഒരിക്കലും വിളിക്കുന്നില്ല.
- ഒഴിവാക്കുന്ന DCR ക്ലയന്റ് `application_type` നിരസിക്കപ്പെടുന്നു; കാരണം OIDC
  അതിനെ `web` ആയി കണക്കാക്കുന്നു; കൂടാതെ `web` ആപ്പിന് loopback redirect URI ഉപയോഗിക്കാനാവില്ല. DCR
  ക്ലയന്റുകൾ "**നിർബന്ധമായും** അനുയോജ്യമായൊരു `application_type`".
- അയയ്ക്കുന്ന DCR ക്ലയന്റ് `application_type: "native"` വിജയിക്കുകയും,
  പുതിയ client ID-യെ tenant 2-ന്റെ issuer-നു കീഴിൽ സൂക്ഷിക്കുകയും ചെയ്യുന്നു.

DCR-നും സേവന ഐഡന്റിറ്റി സൃഷ്ടിക്കാനാവില്ല. ഈ
ലാബിലെ authorization server, `authorization_code` ഗ്രാന്റുകൾ ഉപയോഗിക്കുന്ന പൊതുക്ലയന്റുകളെ മാത്രമേ രജിസ്റ്റർ ചെയ്യൂ; കൂടാതെ CIMD രേഖയ്ക്ക് സ്വയം
`refresh_token` നൽകാനാവില്ല
`client_credentials`.

## സെർവറിന് പരിശോധിക്കാവുന്ന അഭ്യർത്ഥന മെറ്റാഡാറ്റ അയയ്ക്കുക

ട്രാൻസ്ക്രിപ്റ്റുകളിലെ ഓരോ MCP അഭ്യർത്ഥനയിലും `Mcp-Method` യും `Mcp-Name`
JSON-RPC ബോഡിയോടൊപ്പം ഹെഡറുകളും ഉണ്ടാകും
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
ഫിക്ചർ MCP സെർവർ ആദ്യം ടോക്കൺ പരിശോധിക്കുന്നു; തുടർന്ന് ഹെഡറുകൾ ബോഡിയോട്
വിയോജിക്കുന്ന അഭ്യർത്ഥനയെ HTTP `400` യും JSON-RPC പിശകും ഉപയോഗിച്ച് നിരസിക്കുന്നു `-32020`, ഒരു ടൂൾ പോലും
പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്. കാരണം സെഷനൊന്നും ഇവ ഓർക്കുന്നില്ല,
ഓരോ `_meta` അഭ്യർത്ഥനയിലും ക്ലയന്റ് അതിന്റെ പ്രോട്ടോക്കോൾ പതിപ്പും ക്ലയന്റ് വിവരങ്ങളും
ൽ അയയ്ക്കുന്നു.

## ലാബ് പ്രവർത്തിപ്പിക്കുക

സജ്ജീകരിക്കാൻ [Python പരിഹാരം](solution/python/README.md) പിന്തുടർന്ന്
ൽ നിന്ന് ഡെമോ പ്രവർത്തിപ്പിക്കുക: `solution/python`:

```powershell
python -W error demo.py
```

ഡെമോ എട്ട് സാഹചര്യങ്ങൾ പ്രവർത്തിപ്പിച്ച് ഒരു JSON റിപ്പോർട്ട് അച്ചടിക്കുന്നു. കമ്മിറ്റ് ചെയ്ത HTTP
ട്രാൻസ്ക്രിപ്റ്റുകൾ വയറിൽ സഞ്ചരിക്കുന്ന അതേ അഭ്യർത്ഥനകൾ കാണിക്കുന്നു:

| ട്രാൻസ്ക്രിപ്റ്റ് | എന്താണ് ശ്രദ്ധിക്കേണ്ടത് |
| --- | --- |
| [01 ഉപയോക്തൃ ഡെലിഗേഷൻ](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` റീഡയറക്ടിൽ, `notes:read notes:write` |
| [ലേക്ക് സ്റ്റെപ്പ്-അപ്പ്](transcripts/02-client-credentials.md) | 02 ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ `sub` Client assertion, `client_id`, `403 user_delegation_required` |
| [എന്നത്](transcripts/03-enterprise-managed-authorization.md) | 03 എന്റർപ്രൈസ് നിയന്ത്രിത ഓതറൈസേഷൻ `audience`ടോക്കൺ കൈമാറ്റം |
| [04 എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തിയിട്ടില്ല](transcripts/04-extension-not-advertised.md) | IdP അഭ്യർത്ഥനയില്ല; ഓതറൈസേഷൻ കോഡ് ഫ്ലോയിലേക്ക് മടങ്ങുന്നു |
| [05 പാതയുള്ള issuer കണ്ടെത്തൽ](transcripts/05-pathful-issuer-discovery.md) | രണ്ട് `404` മറുപടികൾ; തുടർന്ന് മൂന്നാമത്തെ URL-ൽ മെറ്റാഡാറ്റ |
| [06 റിഫ്രഷ് ടോക്കൺ നിരസിച്ചു](transcripts/06-refresh-token-declined.md) | `offline_access` അഭ്യർത്ഥിച്ചത്, `notes:read` അനുവദിച്ചത്, വീണ്ടും അംഗീകാരം നേടൽ |
| [07 ക്ലയന്റ് രജിസ്ട്രേഷൻ](transcripts/07-client-registration.md) | CIMD, നിരസിച്ച DCR അഭ്യർത്ഥന, തുടർന്ന് `application_type` `native` |

### പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്

റിപ്പോർട്ട് ഇവിടെ ചുരുക്കിയിരിക്കുന്നു: ചില കീകൾ ഒഴിവാക്കിയിട്ടുണ്ട്, കാണിച്ചിരിക്കുന്ന ഓരോ മൂല്യവും
ഡെമോയുമായി കൃത്യമായി പൊരുത്തപ്പെടുന്നു. ഈ ബ്ലോക്ക് പരിശോധിക്കുന്നത് `demo.py`.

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

ഇതിൽ നിന്ന് `solution/python`പ്രവർത്തിപ്പിക്കുക:

```powershell
python -W error -m pytest -q
```

33 ടെസ്റ്റുകൾ വിജയിക്കുമെന്ന് പ്രതീക്ഷിക്കുക. ഓരോ ടെസ്റ്റും അഭ്യർത്ഥന വായിക്കുന്ന ഒരു ഓഡിറ്റോടെ അവസാനിക്കുന്നു
ലോഗ്, നൽകിയതോ സ്വീകരിച്ചതോ ആയ ഓരോ ടോക്കണും പരിശോധിച്ച് അതിനെ
കോൺഫിഗറേഷനിൽ നിന്നുള്ള പരിധികളുമായി താരതമ്യം ചെയ്യുന്നു: ഓരോ MCP സെർവറും നിർവചിക്കുന്ന സ്കോപ്പുകൾ, ഓരോ
സേവനത്തിന്റെയും അനുവദിച്ച പരിധി, ഓരോ ഗ്രൂപ്പിന്റെയും IdP നയം. റിഫ്രഷും അതിന്
അടിസ്ഥാനമായ ഗ്രാന്റുമായി താരതമ്യം ചെയ്ത് പരിശോധിക്കുന്നു. അതിനാൽ ഒരു ഫ്ലോയും രഹസ്യമായി
ആക്സസ് വിപുലീകരിക്കുമ്പോൾ ഒരു ടെസ്റ്റും വിജയിക്കില്ല; ഓരോ തരത്തിലുള്ള വിപുലീകരണവും ഓഡിറ്റ് കണ്ടെത്തുമെന്ന് ഒരു മെറ്റാ-ടെസ്റ്റ് തെളിയിക്കുന്നു.

| മാനദണ്ഡം | ടെസ്റ്റ് |
| --- | --- |
| ID-JAG എക്സ്ചേഞ്ച് ഡയഗ്രാമിലെ ഇഷ്യൂവറുകളും ഓഡിയൻസുകളും യഥാർഥ ടോക്കണുകളുമായി പൊരുത്തപ്പെടുന്നു | `test_c1_id_jag_exchange_issuers_and_audiences` |
| ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് കരാർ ഡയഗ്രാമിലെ ഇഷ്യൂവറുകളും ഓഡിയൻസുകളും യഥാർഥ ടോക്കണുകളുമായി പൊരുത്തപ്പെടുന്നു | `test_c1_client_credentials_contract_issuers_and_audiences` |
| സേവന ഐഡന്റിറ്റിയും ഉപയോക്തൃ ഡെലിഗേഷനും സംബന്ധിച്ച പട്ടിക ഫിക്‌ചറുകളുമായി പൊരുത്തപ്പെടുന്നു | `test_c2_service_identity_versus_user_delegation_table` |
| ലോക്കൽ മെറ്റാഡാറ്റ മാത്രം; സോക്കറ്റുകൾ പ്രവർത്തനരഹിതമാക്കിയിരിക്കുന്നു | `test_c3_all_metadata_comes_from_local_fixtures` |
| പാതയുള്ള ഇഷ്യൂവർ: ആദ്യം ചേർക്കൽ, തുടർന്ന് കൂട്ടിച്ചേർക്കൽ, SEP-2351 ക്രമത്തിൽ | `test_c4_pathful_issuer_insertion_then_appending_order` |
| ഓതറൈസേഷൻ സെർവർ ഒരു റിഫ്രഷ് ടോക്കൺ നിരസിക്കുന്നു; തുടർന്ന് ക്ലയന്റ് അതേ സ്കോപ്പുകളോടെ വീണ്ടും അംഗീകാരം നേടുന്നു | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE ഉപയോഗിച്ചുള്ള ഉപയോക്തൃ ഡെലിഗേഷനും `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| വ്യത്യസ്തമായ മൂന്ന് ഓഡിയൻസുകൾ; MCP സെർവർ ഒരിക്കലും ID-JAG സ്വീകരിക്കുന്നില്ല | `test_c1_id_jag_exchange_issuers_and_audiences` |
| തെറ്റായ ഓഡിയൻസുള്ള ടോക്കൺ നിരസിക്കുന്നു | `test_wrong_audience_token_rejected` |
| EMA പരസ്യപ്പെടുത്തിയിട്ടില്ലാത്തപ്പോഴുള്ള ഫാൾബാക്ക് | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ പിന്തുണയ്ക്കുന്നില്ല | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ടോക്കൺ അഭ്യർത്ഥനയ്ക്ക് മുമ്പ് പൊരുത്തക്കേട് നിരസിക്കുന്നു | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| മൂന്ന് ഇഷ്യൂവർ പരിശോധനകൾ വ്യത്യസ്തമാണ് | `test_three_issuer_checks_are_distinct` |
| റിഫ്രഷ് ഒരിക്കലും സ്കോപ്പ് വിപുലീകരിക്കുന്നില്ല | `test_refresh_never_broadens_scope` |
| EMA ഒരു റിഫ്രഷ് ടോക്കൺ ഉപയോഗിച്ചല്ല, പുതിയ ID-JAG ഉപയോഗിച്ചാണ് പുതുക്കുന്നത് | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| ഓതറൈസേഷൻ സെർവർ തെറ്റായ ID-JAG-കൾ നിരസിക്കുന്നു: തെറ്റായ `aud`, `resource`, `client_id`, `typ`, ഒപ്പ് കീ, കാലാവധി കഴിഞ്ഞത്, സബ്ജക്ട് ഇല്ലാത്തത്, അല്ലെങ്കിൽ ID-JAG-നെക്കാൾ വിശാലമായ സ്കോപ്പ് | `test_as_rejects_id_jag_claim_violations` |
| ടോക്കൺ എക്സ്ചേഞ്ചിൽ IdP ഗ്രൂപ്പ് നയവും ഓഡിയൻസ് നിയമങ്ങളും പ്രയോഗിക്കുന്നു | `test_idp_enforces_policy_on_token_exchange` |
| ഓരോ സേവനത്തിന്റെയും അനുവദിച്ച പരിധിക്കുള്ളിൽ തന്നെ ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ തുടരുന്നു | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| രണ്ട് ടോക്കൺ എൻഡ്‌പോയിന്റുകളും ഒന്നിലധികം ക്ലയന്റ് ഓതന്റിക്കേഷൻ രീതികൾ HTTP 400 ഉപയോഗിച്ച് നിരസിക്കുന്നു `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` യും `Mcp-Name` ബോഡിയുമായി പൊരുത്തപ്പെടണം | `test_mcp_request_headers_must_match_body` |
| ഇഷ്യൂവർ അനുസരിച്ച് കീ ചെയ്ത ക്രെഡൻഷ്യലുകൾ | `test_credentials_keyed_by_issuer_after_server_moves` |
| രജിസ്ട്രേഷൻ ക്രമം, CIMD, DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK പ്രൊവൈഡറുകൾ ഫിക്‌ചറുകൾക്കെതിരെ പ്രവർത്തിക്കുന്നു | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| വിപുലീകരണം ഓഡിറ്റ് കണ്ടെത്തുന്നു | `test_audit_detects_each_kind_of_broadening` |
| ട്രാൻസ്ക്രിപ്റ്റുകളും ഈ README-യും ഫിക്‌ചറുകളുമായി പൊരുത്തപ്പെടുന്നു | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

ന്റെ [TypeScript പോർട്ട്](solution/typescript/README.md) ടെസ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുന്നത്
അതേ ഓഡിറ്റോടെയാണ്. ഇതിൽ നിന്ന് `solution/typescript`പ്രവർത്തിപ്പിക്കുക `npm ci`, `npm run build`കൂടാതെ
`npm test`ഇവ മൂന്ന് ഓഡിയൻസുകൾ, തെറ്റായ ഓഡിയൻസ് നിരസിക്കൽ,
ഫാൾബാക്കും അതിന്റെ ശരിയായ പരാജയവും, RFC 9207 `iss` പൊരുത്തക്കേട്, നിരസിച്ച
റിഫ്രഷ് ടോക്കൺ, പാതയുള്ള ഡിസ്കവറി, ഇഷ്യൂവർ അനുസരിച്ച് കീ ചെയ്ത ക്രെഡൻഷ്യലുകൾ എന്നിവ ഉൾക്കൊള്ളുന്നു.

## യഥാർഥ ടെനന്റിൽ പരീക്ഷിക്കുക

ഒരു യഥാർഥ ഐഡന്റിറ്റി പ്രൊവൈഡറിനെതിരെ ലാബ് വീണ്ടും നടത്താൻ, അതിന്റെ പ്രസിദ്ധീകരിച്ച
മെറ്റാഡാറ്റ ആദ്യം പരിശോധിക്കുക. ഇതു നോക്കുക: `authorization_grant_profiles_supported` MCP-യിലെ
ഓതറൈസേഷൻ സെർവറിൽ, കൂടാതെ `identity_chaining_requested_token_types_supported`
IdP-യിൽ. ഇവയിൽ ഏതെങ്കിലും ഇല്ലെങ്കിൽ, പ്രൊവൈഡർ EMA പിന്തുണയ്ക്കുന്നില്ല; നിങ്ങളുടെ
ക്ലയന്റ് ട്രാൻസ്ക്രിപ്റ്റ് 04-ലെ രീതിയിൽ ഫാൾബാക്ക് ചെയ്യണം. തുടർന്ന് ഡീകോഡ് ചെയ്ത ടോക്കണുകൾ
ഇതിലെ പട്ടികയുമായി താരതമ്യം ചെയ്യുക: [ലാബിലെ ഓരോ ടോക്കണും](#every-token-in-the-lab).

> [!NOTE]
> ഈ ലാബ് Microsoft Entra ID, Okta, അല്ലെങ്കിൽ മറ്റേതെങ്കിലും
> ഹോസ്റ്റുചെയ്ത IdP-ക്കെതിരെ പ്രവർത്തിപ്പിച്ചിട്ടില്ല. ഒരു പ്രൊവൈഡർ ID-JAG-കൾ നൽകുന്നുണ്ടോ, അവയിൽ ഏതൊക്കെ ക്ലെയിമുകളോടെ നൽകുന്നു എന്നത്
> **സ്ഥിരീകരിച്ചിട്ടില്ല** ഇവിടെ. ഈ [Entra ID പാഠം](../mcp-security-entra/README.md)
> യഥാർഥ ടെനന്റിൽ പ്രവർത്തിക്കുന്ന ഉപയോക്തൃ ഡെലിഗേഷൻ സജ്ജീകരണം കാണിക്കുന്നു.

## ഈ ലാബ് സ്ഥിരീകരിക്കാത്ത കാര്യങ്ങൾ

ടെസ്റ്റുകൾ നടത്തിയ പരിധിക്ക് പുറത്തുള്ളവയാണ് ഇവ; ഓരോന്നും **സ്ഥിരീകരിച്ചിട്ടില്ല**:

- Microsoft Entra ID, Okta എന്നിവ ഉൾപ്പെടെയുള്ള യഥാർഥ ഐഡന്റിറ്റി പ്രൊവൈഡറുകളുടെ പെരുമാറ്റം.
- യഥാർഥ നെറ്റ്‌വർക്കിങ്ങും TLS-ഉം. എല്ലാ അഭ്യർത്ഥനകളും പ്രോസസിനുള്ളിലെ ഫംഗ്ഷൻ കോളുകളാണ്.
- TypeScript പോർട്ട് ആവർത്തിക്കാത്ത Python ലാബിന്റെ ഭാഗങ്ങൾ, ഉദാഹരണത്തിന്
  SDK പ്രൊവൈഡർ ടെസ്റ്റുകളും CIMD, DCR രജിസ്ട്രേഷനും. അവ README-യിൽ പട്ടികപ്പെടുത്തിയിട്ടുണ്ട്.
- ഈ README-യുടെ Markdown ലിന്റിങ്ങും Mermaid റെൻഡറിങ്ങും.
- പൂർണമായ MCP സെർവർ അനുസൃതത. ഫിക്‌ചർ സെർവർ മറുപടി നൽകുന്നത് `tools/call` മാത്രമാണ്.
  അതിന്റെ capabilities ഒബ്ജക്റ്റ്, ഒരു `server/discover` ഫലത്തിൽ ഉണ്ടായിരിക്കേണ്ടതുതന്നെയാണ്,
  എന്നാൽ അത് `server/discover` രീതി നൽകുന്നില്ല.
- ടോക്കൺ എക്സ്ചേഞ്ചിന്റെ സബ്ജക്ടായി SAML അസർഷനുകളോ IdP റിഫ്രഷ് ടോക്കണുകളോ.
- പ്രൊഡക്ഷൻ കീ മാനേജ്മെന്റ്. ഫിക്‌ചറുകൾ ആരംഭിക്കുമ്പോൾ താൽക്കാലിക കീകൾ സൃഷ്ടിക്കുന്നു.

## മറ്റ് പാഠങ്ങളുമായുള്ള ബന്ധം

- [MCP സുരക്ഷ](../../02-Security/README.md) MCP-യ്ക്കുള്ള OAuth പരിചയപ്പെടുത്തുകയും
  TypeScript CIMD, DCR സാമ്പിൾ നൽകുകയും ചെയ്യുന്നു.
- [Entra ID](../mcp-security-entra/README.md) ഉപയോക്തൃ ഡെലിഗേഷനായി പൊതുവായ Entra ആക്സസ്
  ടോക്കണുകൾ നൽകുന്നു. ഇത് ID-JAG എക്സ്ചേഞ്ച് കാണിക്കുന്നില്ല.
- [OAuth 2.0 ഡെമോ](../mcp-oauth2-demo/README.md) ഒരു Spring ഓതറൈസേഷൻ
  സെർവർ പ്രവർത്തിപ്പിക്കുന്നു; അതിൽ `client_credentials`ഉണ്ട്. ഇത് ക്ലയന്റ് ക്രെഡൻഷ്യൽസ്
  എക്സ്റ്റൻഷന്റെ കരാറിന്, ഉദാഹരണത്തിന് ക്ലയന്റ് അസർഷൻ ഓഡിയൻസിന്, മുമ്പുള്ളതാണ്.

## സ്രോതസ്സുകളുടെ ഉറവിടം

താഴെ പ്രസിദ്ധീകരിച്ച പേജുകളുമായി 2026-12-03-ന് പരിശോധിച്ചു. രണ്ട് ഓതറൈസേഷൻ
എക്സ്റ്റൻഷനുകളും **സ്ഥിരതയുള്ളത്** എന്ന നിലയിൽ
[എക്സ്റ്റൻഷനുകളുടെ അവലോകനത്തിൽ](https://modelcontextprotocol.io/extensions/overview).

### നിർണായക സ്രോതസ്സുകൾ

| വിഷയം | സ്രോതസ്സ് | നില |
| --- | --- | --- |
| EMA: ടോക്കൺ എക്സ്ചേഞ്ച് `audience` യും `resource` (നിർബന്ധമായും വേണം), ആക്സസ് ടോക്കൺ ഓഡിയൻസ് (നിർബന്ധമായും വേണം), ഇതുവഴിയുള്ള ഡിസ്കവറി `authorization_grant_profiles_supported` | [EMA അവലോകനം](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA സ്പെസിഫിക്കേഷൻ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) വിഭാഗങ്ങൾ 4, 5.1, 6 | SEP-990, സ്ഥിരതയുള്ളത് |
| ID-JAG ഫോർമാറ്റ്, `typ` `oauth-id-jag+jwt`, റിഫ്രഷ് ടോക്കൺ ഇല്ല (ചെയ്യരുത്), IdP മെറ്റാഡാറ്റ | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) വിഭാഗങ്ങൾ 4.4.1, 4.4.3, 7 | IETF ഇന്റർനെറ്റ്-ഡ്രാഫ്റ്റ് |
| ക്ലയന്റ് ക്രെഡൻഷ്യലുകൾ: അസർഷൻ `iss`, `sub`, കൂടാതെ `aud` (ഇഷ്യൂവർ മാത്രം), ക്ലയന്റ് ശേഷി `_meta`എന്നതിൽ, ഐച്ഛിക സെർവർ പരസ്യപ്പെടുത്തൽ | [OAuth ക്ലയന്റ് ക്രെഡൻഷ്യൽസ്](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [സ്പെസിഫിക്കേഷൻ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, സ്ഥിരതയുള്ളത് |
| എക്സ്റ്റൻഷനുകൾ ഓപ്റ്റ്-ഇൻ ആണ്; പിന്തുണയില്ലെങ്കിൽ ഫാൾബാക്ക് ചെയ്യുക അല്ലെങ്കിൽ നിരസിക്കുക | [എക്സ്റ്റൻഷനുകളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | നിലവിലുള്ളത് |
| പാതയുള്ള ഇഷ്യൂവർ ഡിസ്കവറി ക്രമം (നിർബന്ധമായും വേണം), കൃത്യമായ മെറ്റാഡാറ്റ ഇഷ്യൂവർ (നിർബന്ധമായും വേണം) | [ഓതറൈസേഷൻ സെർവർ ഡിസ്കവറി](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (ചെയ്യാം), റിഫ്രഷ് ടോക്കൺ ഉണ്ടെന്ന് കരുതരുത് (ചെയ്യാൻ പാടില്ല), റിസോഴ്സ് മെറ്റാഡാറ്റയിൽ ഇല്ല (ചെയ്യരുത്) | [റിഫ്രഷ് ടോക്കണുകൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| സ്റ്റെപ്പ്-അപ്പ് സ്കോപ്പുകളുടെ സംയുക്തം അഭ്യർത്ഥിക്കുന്നു | [സ്റ്റെപ്പ്-അപ്പ് ഓതറൈസേഷൻ ഫ്ലോ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| ഓതറൈസേഷൻ പ്രതികരണം `iss` സ്ഥിരീകരണം (നിർബന്ധമായും വേണം), നോർമലൈസേഷൻ പാടില്ല (ചെയ്യാൻ പാടില്ല) | [ഓതറൈസേഷൻ പ്രതികരണത്തിന്റെ സ്ഥിരീകരണം](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| രജിസ്ട്രേഷൻ ക്രമം (വേണം), `application_type` (നിർബന്ധമായും വേണം), ഇഷ്യൂവർ അനുസരിച്ച് കീ ചെയ്ത ക്രെഡൻഷ്യലുകൾ (നിർബന്ധമായും വേണം) | [ക്ലയന്റ് രജിസ്ട്രേഷൻ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR കാലഹരണപ്പെട്ടു |
| റിഫ്രഷിന് സ്കോപ്പ് വിപുലീകരിക്കാനാവില്ല | [RFC 6749 വിഭാഗം 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| മെറ്റാഡാറ്റ URL-കളും ഇഷ്യൂവറും പൊരുത്തപ്പെടുന്നു | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) വിഭാഗങ്ങൾ 3.1, 3.3 | RFC |
| ആക്സസ് ടോക്കൺ `typ` `at+jwt` യും `iss` യും `aud` പരിശോധനകളും | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) വിഭാഗം 4 | RFC |
| ടോക്കൺ എക്സ്ചേഞ്ച്, JWT ബെയറർ ഗ്രാന്റ്, ക്ലയന്റ് അസർഷനുകൾ, PKCE, റിസോഴ്സ് ഇൻഡിക്കേറ്ററുകൾ, സംരക്ഷിത റിസോഴ്സ് മെറ്റാഡാറ്റ | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### സ്പെസിഫിക്കേഷനല്ല, ലാബ് പ്രയോഗം

- ഈ `user_delegation_required` പിശകും സേവന ടോക്കണുകൾക്ക് ഉപയോക്തൃ ടൂളുകൾ
  വിളിക്കാനാവില്ലെന്ന നിയമവും ഈ ലാബിന്റെ സെർവർ നയമാണ്.
- IdP-യുടെ ഗ്രൂപ്പ് നയം, ഓരോ സേവനത്തിനുമുള്ള സ്കോപ്പ് അനുവദനീയതകൾ, കൂടാതെ
  ഓതറൈസേഷൻ സെർവർ ഒഴിവാക്കാനുള്ള തീരുമാനം `offline_access` എന്നിവ ഫിക്‌ചർ ക്രമീകരണങ്ങളാണ്.
- റിഫ്രഷ് ടോക്കൺ നിരസിച്ചതിന് ശേഷം അതേ സ്കോപ്പുകളോടെ വീണ്ടും അംഗീകാരം നേടുന്നത് സുരക്ഷിതമായ
  മുകളിലെ നിർബന്ധിത വിലക്കിൽ നിന്ന് പിന്തുടരുന്ന പ്രയോഗമാണ്. ക്ലയന്റ് അടുത്തതായി എന്തുചെയ്യണമെന്ന് സ്പെസിഫിക്കേഷൻ
  നിർദേശിക്കുന്നില്ല.
- ഉപയോക്തൃ സബ്ജക്ടുമായി പൊരുത്തപ്പെടുന്ന ക്ലയന്റ് ID നിരസിക്കൽ, വീണ്ടും ഉപയോഗിക്കുന്ന
  അസർഷനുകൾ നിരസിക്കൽ, അസർഷന്റെ കാലാവധി 300 സെക്കൻഡായി പരിമിതപ്പെടുത്തൽ എന്നിവ സുരക്ഷ ശക്തമാക്കാനുള്ള
  തിരഞ്ഞെടുപ്പുകളാണ്.
- `X-Fixture-User` ബ്രൗസർ സെഷനു പകരമായി പ്രവർത്തിക്കുന്നു. യഥാർഥ ഓതറൈസേഷൻ സെർവറുകൾ
  കുക്കികളും സൈൻ-ഇൻ പേജും ഉപയോഗിക്കുന്നു.

തിരികെ പോകുക: [വിപുലമായ വിഷയങ്ങൾ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
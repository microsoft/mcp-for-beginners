# ဤတိုကင်ကို မည်သူထုတ်ပေးခဲ့သနည်း၊ မည်သူ့အတွက်ဖြစ်သနည်း။

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

access token တိုင်းသည် မေးခွန်းနှစ်ခုကို ဖြေဆိုသည်။ ၎င်းကို မည်သူထုတ်ပေးခဲ့သနည်း၊ မည်သူ့အတွက်ဖြစ်သနည်း။
ဤလက်တွေ့ခန်းတွင် MCP server တစ်ခုအတွက် တိုကင်ရယူနည်း သုံးမျိုးကို ဘေးချင်းယှဉ်၍
စမ်းသပ်ဖိုင်များဖြင့် လုပ်ဆောင်သည်။ ထို့နောက် တိုကင်တစ်ခုစီ၏ issuer (`iss`), subject
(`sub`), နှင့် audience (`aud`)တို့ကို ဖတ်ရှုပြီး မေးခွန်းနှစ်ခုအနက် တစ်ခုခုကို မှားယွင်းစွာ
ဖြေဆိုထားသော တိုကင်များကို server များက ပယ်ချသည်ကို စောင့်ကြည့်ပါ။

ရုံးအဆောက်အအုံတစ်ခုကို စဉ်းစားကြည့်ပါ။ **ဧည့်သည်ကတ်** သည် အသုံးပြုသူကိုယ်စား ခွင့်ပြုချက်ပေးခြင်းဖြစ်သည်။ ဧည့်သည်က ဝင်ရောက်စာရင်းသွင်းပြီးနောက် ဧည့်ကြိုဌာနက
ဧည့်သည်တစ်ဦးအတွက်၊ အထပ်တစ်ထပ်အတွက် ကတ်ကို ထုတ်ပေးသည်။ **ပစ္စည်းပို့ဆောင်ရေး
ကားဝင်ခွင့်ကတ်** သည် client credentials ဖြစ်သည်။ ယာဉ်တစ်စီးကို ဝင်ခွင့်ပေးသော်လည်း နောက်ကွယ်တွင် လူတစ်ဦးမရှိသောကြောင့်
မည်သူ့ရုံးခန်းကိုမျှ ဖွင့်၍မရပါ။ **ဝန်ထမ်းကတ်** ကို ရုံးချုပ်က ထုတ်ပေးသည်။
သည် Enterprise-Managed Authorization (EMA)ဖြစ်သည်။ ရုံးချုပ်က
ဝန်ထမ်းအတွက် အာမခံပေးပြီး ဒေသခံဧည့်ကြိုဌာနက ထိုစာကို အထပ်ဝင်ခွင့်ကတ်အဖြစ် လဲလှယ်ပေးသည်။ မည်သူမျှ
တံခါးကို တိုက်ရိုက်ဖွင့်ရန် ရုံးချုပ်၏စာကို အသုံးမပြုပါ။

ဤလက်တွေ့ခန်းတွင် Stable authorization extension နှစ်ခု၊ client များက metadata ရှာဖွေပုံဆိုင်ရာ ပြောင်းလဲမှုတစ်ခု၊
နှင့် တိုကင်များကို အလွဲသုံးစားမပြုနိုင်စေရန် စစ်ဆေးချက်များ ပါဝင်သည်။

- [လုပ်ငန်းအဖွဲ့အစည်းစီမံခန့်ခွဲသော ခွင့်ပြုချက်ပေးခြင်း](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990၊ Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046၊ Stable)
- [Authorization server ရှာဖွေခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  path ပါဝင်သော issuer များအတွက် (SEP-2351)
- [Refresh token များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  authorization server က ထုတ်ပေးရန် ငြင်းဆိုနိုင်သည့် (SEP-2207)
- Authorization response issuer စစ်ဆေးချက်များ
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))နှင့် client
  credentials များကို issuer တစ်ခုချင်းစီအလိုက် သိမ်းဆည်းခြင်း

> [!IMPORTANT]
> ဤနေရာရှိ အရာအားလုံးသည် သင်ကြားရေးအတွက် စမ်းသပ်ပစ္စည်းများသာဖြစ်သည်။ Identity provider၊ authorization
> server များနှင့် MCP server များသည် စွန့်ပစ်သုံးရန် ES256 key များနှင့် သတ်မှတ်ထားသော နာရီကို အသုံးပြု၍ တိုကင်လက်မှတ်ထိုးပေးသော Python object များဖြစ်သည်။
> တောင်းဆိုချက်များသည် process အပြင်သို့ မထွက်ပါ။ ဤစမ်းသပ်ပစ္စည်းများကို
> ထုတ်လုပ်ရေးစနစ်တွင် မကူးယူပါနှင့်။ သင့် identity provider နှင့် MCP SDK ကိုသာ အသုံးပြုပါ။

## သင်ယူမှုရည်မှန်းချက်များ

- authorization code နှင့် PKCE ကိုသုံးသော အသုံးပြုသူကိုယ်စား ခွင့်ပြုချက်ပေးမှု၊
  စက်အချင်းချင်း (M2M) client credentials extension ကိုသုံးသော နည်းလမ်းနှင့် EMA
  identity assertion ကို access token အဖြစ် လဲလှယ်ခြင်းတို့အပါအဝင် လုပ်ငန်းစဉ်သုံးမျိုးကို ပုံဖော်ပါ။
- လုပ်ငန်းစဉ်တစ်ခုစီရှိ တိုကင်တိုင်း၏ issuer၊ subject နှင့် audience ကို ဖော်ပြပြီး
  ID token၊ ID-JAG နှင့် access token တို့တွင် မတူညီသော audience သုံးမျိုးရှိရသည့်
  အကြောင်းရင်းကို ရှင်းပြပါ။
- ဝန်ဆောင်မှုအထောက်အထားကို လုပ်ငန်းအဖွဲ့အစည်း၏
  identity provider (IdP).
- မှတစ်ဆင့် ကိုယ်စားပြုထားသော အသုံးပြုသူအထောက်အထားနှင့် နှိုင်းယှဉ်ပါ။ authorization server က extension တစ်ခုကို ကြော်ငြာမထားသည့်အခါ ရှာဖွေဖော်ထုတ်ပြီး
  အခြေခံလုပ်ငန်းစဉ်သို့ ပြောင်းသုံးပါ သို့မဟုတ် သင့်လျော်စွာ ရပ်တန့်ပါ။
- MCP သတ်မှတ်ထားသော အစီအစဉ်အတိုင်း path ပါဝင်သော issuer အတွက် metadata URL များကို တည်ဆောက်ပါ။
- authorization server က refresh token ထုတ်ပေးရန် ငြင်းဆိုသည့်အခါ
  ပိုမိုသော access ကို မတောင်းဘဲ ကိုင်တွယ်ပါ။
- issuer စစ်ဆေးချက်သုံးမျိုးဖြစ်သည့် metadata issuer၊ authorization response
  issuer နှင့် access token issuer တို့ကို ခွဲခြားသိမြင်ပါ။
- client credentials များကို authorization server issuer အလိုက် သိမ်းဆည်းပြီး
  အကြံပြုထားသော အစီအစဉ်အတိုင်း မှတ်ပုံတင်ပါ။

## ကြိုတင်လိုအပ်ချက်များ

OAuth အပိုင်းများကို [MCP လုံခြုံရေး](../../02-Security/README.md)တွင် ဖတ်ပါ။
[Entra ID သင်ခန်းစာ](../mcp-security-entra/README.md) နှင့်
[OAuth 2.0 ဒီမို](../mcp-oauth2-demo/README.md) တို့တွင် တကယ့် tenant တစ်ခုနှင့် Spring
authorization server တစ်ခုကို ပြသထားသည်။ ဤလက်တွေ့ခန်းအတွက် ၎င်းတို့ကို မလိုအပ်ပါ။

| ဘာသာစကား | လုပ်ဆောင်မှုပတ်ဝန်းကျင် | သတ်မှတ်ထားသော SDK | ညွှန်ကြားချက်များ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ဖြေရှင်းချက်](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | မရှိ၊ TypeScript `6.0.3` တည်ဆောက်မှုအတွက် | [TypeScript ဖြေရှင်းချက်](solution/typescript/README.md) |
| HTTP | မည်သည့် Markdown ကြည့်ရှုကိရိယာမဆို | မရှိ | [မှတ်တမ်းစာသားများ](#run-the-lab) |

Cloud အရင်းအမြစ်များ၊ အကောင့်များ သို့မဟုတ် ကွန်ရက်ဝင်ရောက်ခွင့် မလိုအပ်ပါ။ TypeScript
ဗားရှင်းသည် တူညီသော local issuer များဖြင့် အဓိက contract ကို လုပ်ဆောင်သည်။ ၎င်းတွင်
Python စမ်းသပ်ချက်အားလုံး မပါဝင်ပါ။ ၎င်း၏ README ကို ကြည့်ပါ။

မိနစ် ၆၀ မှ ၉၀ အထိ အချိန်ယူပါ။

## ပါဝင်သူများနှင့် မိတ်ဆက်ပါ

| ပါဝင်သူ | သတ်မှတ်အမည် | အခန်းကဏ္ဍ |
| --- | --- | --- |
| လုပ်ငန်းအဖွဲ့အစည်း IdP | `https://idp.example.com` | အသုံးပြုသူများကို ဝင်ရောက်ခွင့်ပြုပြီး ID token နှင့် ID-JAG များ ထုတ်ပေးသည် |
| MCP authorization server၊ tenant 1 | `https://auth.example.com/tenant1` | MCP server နှစ်ခုစလုံးအတွက် access token များ ထုတ်ပေးသည်။ ၎င်း၏ issuer တွင် path ပါဝင်သည်။ |
| MCP authorization server၊ tenant 2 | `https://auth.example.com/tenant2` | မှတ်စု server ကို ရွှေ့သည့်အခါမှသာ အသုံးပြုသည် |
| MCP server A | `https://mcp.example.com/notes` | မှတ်စုကိရိယာများ- `list_my_notes`, `create_note`, `index_stats` |
| MCP server B | `https://mcp.example.com/reports` | အစီရင်ခံစာကိရိယာ- `nightly_summary` |
| အသုံးပြုသူများ | `00u-alice` (ဘဏ္ဍာရေး), `00u-bob` (အရောင်း) | လုပ်ငန်းအဖွဲ့အစည်းမူဝါဒအရ ဘဏ္ဍာရေးအဖွဲ့သည် ဖတ်ရှု၊ ရေးသားနိုင်ပြီး အရောင်းအဖွဲ့သည် ဖတ်ရှုနိုင်သည်သာ |

Client များမှာ `notes-desktop` (အသုံးပြုသူက ဝင်ရောက်သုံးစွဲသည့် desktop app တစ်ခု၊),
`notes-agent` (လုပ်ငန်းအဖွဲ့အစည်း IdP က အာမခံပေးထားသော AI agent တစ်ခု)နှင့် ဝန်ဆောင်မှုနှစ်ခု
တို့ဖြစ်ပြီး ၎င်းတို့တွင် အသုံးပြုသူမရှိပါ- `notes-indexer` နှင့် `nightly-report-bot`.

## Access token ရယူရန် နည်းလမ်းသုံးမျိုး

### authorization code နှင့် PKCE ကိုသုံးသော အသုံးပြုသူကိုယ်စား ခွင့်ပြုချက်ပေးခြင်း

ဤသည် အခြေခံ MCP လုပ်ငန်းစဉ်ဖြစ်သည်။ Alice သည် desktop app ကို အသုံးပြုသည်။ App သည် သူမ၏ browser ကို
PKCE challenge တစ်ခုနှင့်အတူ MCP authorization server သို့ ပို့သည်။
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) နှင့် `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) တို့က
MCP server ကို အမည်သတ်မှတ်ပေးသည်။ ပြန်ရရှိလာသော access token သည် Alice နှင့် ထို server တစ်ခုတည်းအတွက် ဖြစ်သည်။
။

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

အခါ `create_note` ပြန်လာသည် `403 insufficient_scope`၊ app သည်
[ထပ်ဆင့်အဆင့် ခွင့်ပြုချက်ရယူမှု လုပ်ငန်းစဉ်](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ကို လုပ်ဆောင်ပြီး ယခင်က တောင်းဆိုထားသည့်အရာများနှင့် challenge က
အမည်သတ်မှတ်ထားသည့်အရာများ၏ ပေါင်းစည်းမှုကို တောင်းဆိုသည်။ (SEP-2350)။ [မှတ်တမ်း 01](transcripts/01-user-delegation.md).

### client credentials extension ဖြင့် စက်အချင်းချင်း ဆက်သွယ်ခြင်း

ညစဉ်အလုပ်တစ်ခုတွင် အသုံးပြုသူမရှိပါ။ ၎င်းသည် လက်မှတ်ထိုးထားသော client
assertion ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ကို အသုံးပြု၍ ကိုယ်ပိုင်အထောက်အထားကို သက်သေပြပြီး
ထို `client_credentials` grant ကို အသုံးပြုသည်။ Browser နှင့် သဘောတူညီချက်ပေးသည့်မျက်နှာပြင် မရှိပါ။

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

ကြည့်ရန် [မှတ်တမ်း 02](transcripts/02-client-credentials.md)။ ၎င်းတွင်လည်း ပြသထားသည်
`notes-indexer`၊ client secret ဖြင့် အထောက်အထားစစ်ဆေးသော ဒုတိယဝန်ဆောင်မှုတစ်ခု။

### လုပ်ငန်းအဖွဲ့အစည်းစီမံခန့်ခွဲသော ခွင့်ပြုချက်ပေးခြင်း

Alice သည် သူမ၏ကုမ္ပဏီ IdP မှတစ်ဆင့် AI agent ထဲသို့ ဝင်ရောက်ပြီးဖြစ်သောကြောင့် agent
တွင် သူမ၏ ID token ရှိသည်။ Agent သည် ထို ID token ကို
Identity Assertion JWT Authorization Grant (ID-JAG) အဖြစ် လဲလှယ်ရန် token exchange
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))ကို အသုံးပြု၍ IdP ကို တောင်းဆိုသည်။ ထို့နောက် ၎င်းသည်
JWT bearer grant ဖြင့် ID-JAG ကို MCP authorization server သို့ တင်ပြသည်။ Alice သည်
သဘောတူညီချက်ပေးသည့်မျက်နှာပြင်ကို မတွေ့ရဘဲ agent လုပ်ဆောင်နိုင်သည့်အရာကို IdP ၏မူဝါဒက ဆုံးဖြတ်သည်။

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

ကြည့်ရန် [မှတ်တမ်း 03](transcripts/03-enterprise-managed-authorization.md)။ ၎င်း၏
နောက်ဆုံးတောင်းဆိုချက်တွင် ID-JAG ကို MCP server သို့ တိုက်ရိုက်ပို့ပြီး server က ပယ်ချသည်။

## တိုကင်တစ်ခုစီ၏ issuer နှင့် audience ကို ဖတ်ပါ

### ID-JAG လဲလှယ်မှုရှိ issuer နှင့် audience များ

တိုကင်သုံးခု၊ issuer နှစ်ခု၊ audience သုံးခု။ တိုကင်တစ်ခုစီသည် နောက်တစ်ဆင့်တွင်သာ
အသုံးပြုနိုင်သည်။ အညွှန်းများသည် စမ်းသပ်ပစ္စည်းမှ တကယ့် claim တန်ဖိုးများဖြစ်ပြီး စမ်းသပ်ချက်က
၎င်းတို့ကို ကွန်ရက်ပေါ်ရှိ တိုကင်များနှင့် နှိုင်းယှဉ်စစ်ဆေးသည်။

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

- အဆိုပါ **ID token**'၏ audience သည် SSO client ဖြစ်သည်။ ၎င်း (`notes-agent-sso`)။ ၎င်းက သက်သေပြသည်
  Alice သည် agent ထဲသို့ ဝင်ရောက်ခဲ့ကြောင်း။ အခြားမည်သည့်နေရာတွင်မျှ အသုံးမဝင်ပါ။
- အဆိုပါ **ID-JAG**'၏ audience သည် MCP authorization server ၏ issuer ဖြစ်သည်။ EMA
  သတ်မှတ်ချက်အရ token exchange ၏ `audience` "**MUST** သည် issuer
  identifier of the Resource Authorization Server" ဖြစ်ရပြီး `resource`သတ်မှတ်ထားပါက
  "**MUST** သည် Resource Identifier of the MCP Server" ဖြစ်ရမည်။
  ([EMA အပိုင်း 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- အဆိုပါ **access token**'၏ audience သည် MCP server ဖြစ်သည်။ Authorization server သည်
  "**MUST**" ၎င်းကို " `resource` claim
  အတွင်း သတ်မှတ်ထားသော MCP Server အတွက်သာ ကန့်သတ်ရမည်"။ (EMA အပိုင်း 5.1).

MCP server သည် ၎င်း၏ကိုယ်ပိုင် `at+jwt` တိုကင်များကိုသာ လက်ခံသည်။
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) မှလာပြီး
၎င်း၏ audience သည်လည်း ထို server ကိုယ်တိုင်ဖြစ်ရမည်။ ထို့ကြောင့် Alice သည် နှစ်ခုစလုံး၏ subject ဖြစ်နေသော်လည်း
ID-JAG ကို မည်သည့်အခါမျှ လက်မခံပါ။

### client credentials contract ရှိ issuer နှင့် audience များ

M2M တွင် client က ကိုယ်ပိုင် assertion ကို ထုတ်ပေးပြီး မည်သည့်နေရာတွင်မျှ အသုံးပြုသူမရှိပါ။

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

Client credentials extension အရ assertion ၏ `iss` နှင့် `sub` တို့သည်
client ID ဖြစ်ပြီး ၎င်း၏ `aud` သည် authorization server ၏ issuer identifier ဖြစ်သည်၊ "
တစ်ခုတည်းသော တန်ဖိုးအဖြစ်" ဖြစ်ပြီး token endpoint URL မဟုတ်ပါ။
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
စမ်းသပ်ပစ္စည်းသည် token endpoint သို့ ပေးပို့ထားသော assertion ကို ပယ်ချပြီး
ထပ်မံပေးပို့ထားသော assertion ကိုလည်း ပယ်ချသည်။

### လက်တွေ့ခန်းရှိ တိုကင်အားလုံး

| တိုကင် | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | ကိုယ်စားပြုသူ | စစ်ဆေးသူ |
| --- | --- | --- | --- | --- | --- |
| အသုံးပြုသူကိုယ်စား ခွင့်ပြုချက်ပေးမှု access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice၊ ကိုယ်စားပြု၍ `notes-desktop` | MCP server A |
| Client assertion | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | မည်သူမျှမဟုတ်ပါ။ ၎င်းသည် client ၏အထောက်အထားကို သက်သေပြသည်။ | MCP authorization server |
| Client credentials access token | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | ဝန်ဆောင်မှုကိုယ်တိုင် | MCP server B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice၊ agent ထဲသို့ ဝင်ရောက်ခြင်း | Agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice၊ ကိုယ်စားပြု၍ `notes-agent` | MCP authorization server |
| EMA access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice၊ ကိုယ်စားပြု၍ `notes-agent` | MCP server A |

server B အတွက် တိုကင်ကို server A တွင် ပယ်ချသည်။ audience တွင် server
နှစ်ခုစလုံးပါဝင်သော တိုကင်၊ tenant 2 မှလာသော တိုကင်၊ root issuer ကို အမည်သတ်မှတ်ထားသော တိုကင်
`https://auth.example.com`နှင့် သက်တမ်းကုန်သွားသော တိုကင်တို့ကိုလည်း ပယ်ချသည်။ တစ်ခုစီအတွက်
`401 invalid_token`.

## ဝန်ဆောင်မှုအထောက်အထားနှင့် အသုံးပြုသူကိုယ်စား ခွင့်ပြုချက်ပေးခြင်း

Extension နှစ်ခုစလုံးသည် browser ကို မလိုအပ်သဖြင့် အလွယ်တကူ ရောထွေးနိုင်သည်။ ကွာခြားချက်မှာ
တိုကင်က မည်သူ့အကြောင်း ဖော်ပြသနည်းဆိုသည့်အချက်ဖြစ်သည်။ ဤနေရာတွင် `notes-indexer` client credentials ကို အသုံးပြုပြီး
`notes-agent` တူညီသော မှတ်စု server အတွက် EMA ကို အသုံးပြုသည်။

| မေးခွန်း | Client credentials (ဝန်ဆောင်မှုအထောက်အထား) | လုပ်ငန်းအဖွဲ့အစည်းစီမံခန့်ခွဲသော ခွင့်ပြုချက်ပေးခြင်း (အသုံးပြုသူကိုယ်စား ခွင့်ပြုချက်ပေးခြင်း) |
| --- | --- | --- |
| Extension | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| မည်သူက စတင်သနည်း | အသုံးပြုသူမရှိသော အချိန်ဇယားသတ်မှတ်ထားသည့် အလုပ်တစ်ခု | ဝင်ရောက်ထားသော AI agent မှတစ်ဆင့် Alice |
| ခေါ်ဆိုသူအတွက် မည်သူက အာမခံပေးသနည်း | လျှို့ဝှက်သော့ သို့မဟုတ် လက်မှတ်ထိုးထားသော assertion ဖြင့် client ကိုယ်တိုင် | Alice အကြောင်း ID-JAG ဖြင့် လုပ်ငန်းအဖွဲ့အစည်း IdP |
| MCP authorization server ရှိ Grant | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Browser လမ်းကြောင်းပြောင်းခြင်း | မရှိ | မရှိ။ Agent သည် MCP authorization server ၏ authorization endpoint သို့ မည်သည့်အခါမျှ မသွားပါ။ |
| Access token `sub` | `notes-indexer`၊ client | `00u-alice`၊ အသေး |
| Access token `client_id` | `notes-indexer` | `notes-agent` |
| Access token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Scope များကို မည်သူက ကန့်သတ်သနည်း | ထို client အတွက် authorization server က ခွင့်ပြုထားသည့်အတိုင်းအတာ (`notes:read`) | အသုံးပြုသူ၏အုပ်စုအတွက် IdP မူဝါဒ၊ ထို့နောက် authorization server |
| `list_my_notes` (အသုံးပြုသူတစ်ဦးကို ကိုယ်စားပြုသည်) | 403 `user_delegation_required` | 200၊ ကိုယ်စားပြုဆောင်ရွက်နေသည် `00u-alice` |
| `index_stats` (ဝန်ဆောင်မှုကိရိယာ) | 200၊ အသုံးပြုသူမရှိပါ: ဝန်ဆောင်မှုသည် ကိုယ်တိုင်အဖြစ် လုပ်ဆောင်သည် | ကိုယ်စားလုပ်ဆောင်သည့် `00u-alice` |
| ပြန်လည်ဆန်းသစ်တိုကင် | မရှိပါ။ တူညီသောအထောက်အထားများဖြင့် တိုကင်အသစ်တောင်းပါ။ | မရှိပါ။ IdP ထံမှ ID-JAG အသစ်ရယူပါ။ |

client credentials တိုကင်တွင် `sub` နှင့်ညီမျှသော `client_id`ရှိသည်။ မှတ်စုဆာဗာသည်
၎င်းကို “အသုံးပြုသူမရှိ” ဟု သတ်မှတ်ပြီး အသုံးပြုသူတစ်ဦးကိုယ်စား လုပ်ဆောင်သော ကိရိယာများကို ငြင်းပယ်သည်။ ဤသည်မှာ ဆာဗာ၏
ဤဓာတ်ခွဲခန်းရှိ မူဝါဒဖြစ်ပြီး extension ၏ စည်းမျဉ်းမဟုတ်ပါ။ ဝန်ဆောင်မှုက မည်သည့်
ကိရိယာများကို ခေါ်သုံးနိုင်သည်ကို သင့်ဆာဗာက ဆုံးဖြတ်သည်။ အသုံးပြုသူတစ်ဦး၏
subject နှင့် တိုက်ဆိုင်နေသော client ID ကို ထိုအသုံးပြုသူအဖြစ် မည်သည့်အခါမျှ
အသုံးမပြုပါနှင့်။ ဤဓာတ်ခွဲခန်းရှိ authorization server သည် ထို client ကို မှတ်ပုံတင်ရန် ငြင်းပယ်သည်။

EMA မှတစ်ဆင့်လည်း မူဝါဒသည် အလားတူပင်ဖြစ်သည်။ Bob သည် အရောင်းဌာနတွင်ရှိသောကြောင့် IdP က သူ့ကို
`notes:read` သာပေးသည်။ `create_note` တောင်းဆိုသောအခါ `notes:write`agent သည်
တက်သွားသော်လည်း IdP က ဖတ်ရှုရန်သာ ခွင့်ပြုထားကြောင်း ဆက်လက်ဖော်ပြပြီး agent သည်
`403 insufficient_scope` ပြန်လည်ကြိုးစားမည့်အစား ရပ်တန့်သွားသည်။

## extension ကို ညှိနှိုင်းပြီး မရှိပါက အစားထိုးနည်းသို့ ပြောင်းပါ

Extensions များသည် ရွေးချယ်အသုံးပြုနိုင်သည်: “Extensions များကို ရွေးချယ်အသုံးပြုနိုင်ပြီး မူလသတ်မှတ်ချက်အရ ဘယ်တော့မှ အသက်မဝင်ပါ” ဟုဆိုသည်
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
တစ်ဖက်စီက မိမိတို့ ပံ့ပိုးထားသည်များကို ဖော်ပြသည်:

- client သည် တောင်းဆိုမှုတစ်ခုစီ၏
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`တွင် extension ကို ထည့်သွင်းဖော်ပြသည်။
  မှတ်တမ်းများတွင် ၎င်းကို `tools/call`.
- တိုင်း၌ တွေ့ရသည်။ EMA အတွက် client သည် MCP authorization server ၏ metadata ထဲတွင်
  `urn:ietf:params:oauth:grant-profile:id-jag` ကို
  `authorization_grant_profiles_supported` (EMA အပိုင်း ၆)တွင်၊ IdP ၏
  metadata ထဲတွင် `urn:ietf:params:oauth:token-type:id-jag` ကို
  `identity_chaining_requested_token_types_supported`.
- တွင် စစ်ဆေးသည်။ client credentials အတွက် authorization server သည် `client_credentials`
  ကို `grant_types_supported`တွင် ဖော်ပြသည်။ MCP server သည်လည်း ၎င်း၏
  စွမ်းဆောင်ရည်များ `server/discover` တွင် extension ကို ကြော်ငြာနိုင်သည်။ extension က ၎င်းကို ရွေးချယ်နိုင်သော်လည်း
  အကြံပြုထားသည်ဟု ဆိုသည်။

တစ်ဖက်ဖက်က extension ကို မပံ့ပိုးသည့်အခါ “ပံ့ပိုးထားသောဘက်သည်
အဓိက protocol ၏ အပြုအမူသို့ ပြန်လည်ကျဆင်းသုံးစွဲရမည်၊ သို့မဟုတ် extension ကို မဖြစ်မနေလိုအပ်ပါက
သင့်လျော်သော အမှားတစ်ခုဖြင့် တောင်းဆိုမှုကို ငြင်းပယ်ရမည်”
([အဆင်ပြေစွာ လုပ်ဆောင်နိုင်မှုလျော့ချခြင်း](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
ဓာတ်ခွဲခန်းစမ်းသပ်မှုတွင် ရလဒ်နှစ်မျိုးလုံးကို စမ်းသပ်သည်:

| အခြေအနေ | client လုပ်ဆောင်ပုံ | ခွင့်ပြုချက်ရရှိမှု |
| --- | --- | --- |
| authorization server က ID-JAG profile ကို မကြော်ငြာထားဘဲ agent တွင် အစားထိုးနည်းရှိသည် | အခြေခံ authorization code flow ကို အသုံးပြုသည်။ IdP ကို ဘယ်တော့မှ မခေါ်ပါ။ | တူညီသော `notes:read` တောင်းမည့် |
| တူညီသော်လည်း agent က EMA ကို မဖြစ်မနေလိုအပ်သည် | မပို့မီ `ExtensionUnavailable` token တောင်းဆိုမှုတစ်ခုမျှ မပို့မီ | ဘာမျှမရှိပါ |
| authorization server က `client_credentials` | ကို မပံ့ပိုးပါက `ExtensionUnavailable`ဖြစ်သည်။ အထောက်အထားများ မပို့ပါ။ | ဘာမျှမရှိပါ |
| MCP server က client credentials extension ကို မကြော်ငြာပါက | ဆက်လက်အလုပ်လုပ်သည်: authorization server metadata က | `reports:read` သာ ဆုံးဖြတ်ပေးသည် |

အစားထိုးနည်းသို့ ပြောင်းခြင်းသည် ပိုမိုများပြားသော ခွင့်ပြုချက်တောင်းခြင်းကို ဘယ်တော့မှ မဆိုလိုပါ။ အစားထိုးနည်းသုံးသော client သည်
MCP server က အမည်ဖော်ပြထားသော scope များကိုသာ တောင်းဆိုပြီး extension က ခွင့်ပြုနိုင်သည့် အခြားအရာများကို မတောင်းပါ။ ကြည့်ရန်
[မှတ်တမ်း 04](transcripts/04-extension-not-advertised.md).

## လမ်းကြောင်းပါဝင်သော issuer ၏ metadata ကို ရှာဖွေပါ

Tenant 1 ၏ issuer တွင် လမ်းကြောင်းတစ်ခု ပါရှိသည်: `https://auth.example.com/tenant1`။ ၎င်းကို URL ထဲသို့ ထည့်သွင်းရန် နည်းလမ်း
နှစ်မျိုးရှိသည်: `/.well-known/` ထိုကဲ့သို့သော URL ထဲသို့ အမည်တစ်ခု ထည့်သွင်းရန် နည်းလမ်း

- **လမ်းကြောင်းအတွင်း ထည့်သွင်းခြင်း** well-known အမည်ကို host နှင့် လမ်းကြောင်းအကြား ထည့်သွင်းသည်။
- **လမ်းကြောင်းနောက်တွင် ထည့်သွင်းခြင်း** well-known အမည်ကို လမ်းကြောင်း၏ နောက်တွင် ပေါင်းထည့်သည်။

လမ်းကြောင်းအစိတ်အပိုင်းများပါသော issuer URL များအတွက် “client များသည် **မဖြစ်မနေ** အောက်ပါ ဦးစားပေးအစီအစဉ်အတိုင်း endpoint များကို
စမ်းသပ်ရမည်”
([Authorization server ရှာဖွေမှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. လမ်းကြောင်းအတွင်းထည့်သွင်းမှုပါသော OAuth 2.0 authorization server metadata:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. လမ်းကြောင်းအတွင်းထည့်သွင်းမှုပါသော OpenID Connect ရှာဖွေမှု:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. လမ်းကြောင်းနောက်တွင်ထည့်သွင်းမှုပါသော OpenID Connect ရှာဖွေမှု:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP ကဲ့သို့ လမ်းကြောင်းမပါသော issuer အတွက် client သည်
`/.well-known/oauth-authorization-server` ကို စမ်းသပ်ပြီးနောက်
`/.well-known/openid-configuration` root တွင် စမ်းသပ်သည်။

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

စမ်းသပ်ပတ်ဝန်းကျင်သည် tenant 1 ၏ metadata ကို URL သုံးခုစလုံးတွင် ပေးနိုင်သည်။ ထို့အပြင်
host root တွင် issuer ကို အမည်ဖော်ပြထားပြီး `https://auth.example.com`
scope တစ်ခုကို ကမ်းလှမ်းထားသော အယောင်ဆောင်တစ်ခုကိုလည်း ပေးထားသည်။ client သည် ပထမဆုံး `notes:admin` တွင် ရပ်တန့်ပြီး `200`ဘယ်တော့မှ
root URL ကို မတောင်းဆိုပါ။ ထို့အပြင် `issuer` အတိအကျ
မဟုတ်သော မည်သည့်စာတမ်းကိုမဆို ငြင်းပယ်သည်။ issuer များ မတူညီပါက
“client သည် **မဖြစ်မနေ မလုပ်ရ** metadata ကို အသုံးပြုခြင်း” ဟု သတ်မှတ်ချက်တွင် ဆိုထားသည်။ MCP Python SDK သည် အလားတူ
စာရင်းကို တည်ဆောက်ပြီး စမ်းသပ်မှုတစ်ခုက နှစ်ခုကို နှိုင်းယှဉ်သည်။ ကြည့်ရန်
[မှတ်တမ်း 05](transcripts/05-pathful-issuer-discovery.md)၊ ပထမနှစ်ခု
URL များက ပြန်ပေးသည့်နေရာ `404`.

## ပြန်လည်ဆန်းသစ်တိုကင်ကို အားမကိုးပါနှင့်

သတ်မှတ်ချက် [ပြန်လည်ဆန်းသစ်တိုကင် စည်းမျဉ်းများ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) သည် client များအား ခွင့်ပြုချက်ပေးခြင်းသာဖြစ်ပြီး အာမခံခြင်းမဟုတ်ပါ။ client တစ်ခုသည် "**လုပ်နိုင်သည်** ထည့်သွင်းရန်
`offline_access` ထဲသို့ `scope` authorization server က
တွင် ၎င်းကို ဖော်ပြထားသည့်အခါ parameter” `scopes_supported`၊ ၎င်းက "**မဖြစ်မနေ မလုပ်ရ** ပြန်လည်ဆန်းသစ်တိုကင်များကို ထုတ်ပေးမည်ဟု
ယူဆခြင်း၊ AS တွင် ဆုံးဖြတ်ပိုင်ခွင့် ကျန်ရှိသည်” ဟုဆိုသည်။ MCP server များသည် "**မသင့်ပါ**" ကို စာရင်းသွင်းခြင်း
`offline_access` ၎င်းတို့၏ protected resource metadata ထဲတွင်။

Tenant 1 က `offline_access` နှင့် `refresh_token` grant ကို စာရင်းသွင်းထားသော်လည်း ဤ
အခြေအနေတွင် ၎င်းက ထုတ်ပေးရန် ငြင်းပယ်သည်။ ၎င်းက `notes:read` ကို ခွင့်ပြုပေးပြီး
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

client သည် scope အပိုများဖြင့် ပြန်မကြိုးစားပါ၊ ပြန်လည်ဆန်းသစ်
တိုကင်မရှိဘဲ ၎င်းကို တောင်းဆိုခြင်းလည်း မလုပ်ပါ။ access token သက်တမ်းကုန်သည့်အခါ ပထမအကြိမ်တောင်းဆိုခဲ့သည့် scope များအတိုင်းသာ
ပြန်လည်ခွင့်ပြုချက်ရယူသည်။ ကြည့်ရန်
[မှတ်တမ်း 06](transcripts/06-refresh-token-declined.md).

ဓာတ်ခွဲခန်းတစ်ခုလုံးတွင် ဆက်စပ်စည်းမျဉ်းနှစ်ခု အကျုံးဝင်သည်:

- ပြန်လည်ဆန်းသစ်မှုသည် scope ကို ဘယ်တော့မှ မချဲ့ထွင်ပါ။ မူလ
  ခွင့်ပြုချက်ထက် ပိုမိုများပြားသော scope ကို တောင်းဆိုသည့် ပြန်လည်ဆန်းသစ်မှုတောင်းဆိုချက်သည် `invalid_scope`
  ([RFC 6749 အပိုင်း ၆](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  ပြန်လည်ဆန်းသစ်တိုကင်သည် အခြား resource တစ်ခုသို့ မပြောင်းရွှေ့နိုင်ပါ။ လှည့်ပြောင်းထုတ်ပေးသော ပြန်လည်ဆန်းသစ်
  တိုကင်တစ်ခုစီကို တစ်ကြိမ်သာ အသုံးပြုနိုင်သည်။ scope ပိုလိုပါက အသုံးပြုသူထံမှ ထပ်မံတောင်းဆိုရသည်။
- EMA access token များတွင် ပြန်လည်ဆန်းသစ်တိုကင် မပါဝင်ပါ။ authorization server သည်
  ID-JAG အတွက် “Refresh Token ကို မပေးသင့်” သလို access token သက်တမ်းကုန်သည့်အခါ client သည်
  ID-JAG အသစ်တစ်ခု ရယူသည်
  ([ID-JAG အပိုင်း ၄.၄.၃](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## မတူညီသော issuer သုံးခုကို စစ်ဆေးပါ

“Issuer” ကို သီးခြားစစ်ဆေးမှု သုံးခုတွင် တွေ့ရပြီး တစ်ခုစီက မတူညီသော
တိုက်ခိုက်မှုတစ်ခုကို တားဆီးသည်:

| စစ်ဆေးမှု | နှိုင်းယှဉ်ရမည့်အရာ | နှိုင်းယှဉ်ရာအခြေခံ | စည်းမျဉ်း | မကိုက်ညီလျှင် |
| --- | --- | --- | --- | --- |
| Metadata issuer | `issuer` metadata စာတမ်းအတွင်းရှိ | URL ကို တည်ဆောက်ရာတွင် အသုံးပြုထားသော issuer | [RFC 8414 အပိုင်း ၃.၃](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | metadata ကို အသုံးမပြုပါနှင့် |
| Authorization တုံ့ပြန်မှု issuer | `iss` သင့်အက်ပ်သို့ ပြန်ညွှန်းသည့် တုံ့ပြန်မှုအတွင်းရှိ | အသုံးပြုသူကို သင်ပို့ခဲ့သော issuer | [RFC 9207 အပိုင်း ၂.၄](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | code ကို လဲလှယ်ခြင်းမပြုပါနှင့်၊ အမှားကိုလည်း မပြပါနှင့် |
| Access token issuer | `iss` တိုကင်ရှိ claim | MCP server ၏ ကိုယ်ပိုင် authorization server | [RFC 9068 အပိုင်း ၄](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

ဒုတိယစစ်ဆေးမှုသည် အန္တရာယ်ရှိသော authorization server က
သင့်အက်ပ်ကို လှည့်စားပြီး အခြား server ၏ code ကို ၎င်းထံ ပို့စေသည့် ရောထွေးမှုတိုက်ခိုက်မှုကို တားဆီးသည်။ MCP client များသည် "**မဖြစ်မနေ**
ခွင့်ပြုချက်ကုဒ်ကို မည်သည့် token endpoint သို့မဆို မပို့မီ RFC9207 အပိုင်း ၂.၄ ရှိ အတည်ပြုမှုကို
ကျင့်သုံးရမည်” ဖြစ်ပြီး၊ စာလုံးအကြီးအသေး ပြောင်းလဲခြင်း သို့မဟုတ် နောက်ဆုံး slash ကို ပုံမှန်ပုံစံပြောင်းခြင်းမရှိဘဲ ရိုးရိုး string
နှိုင်းယှဉ်မှုဖြင့် နှိုင်းယှဉ်သည်
([Authorization တုံ့ပြန်မှု အတည်ပြုခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` တုံ့ပြန်မှုတွင် | Client လုပ်ဆောင်ချက် |
| --- | --- | --- |
| `true` | ရှိသည် | မှတ်တမ်းတင်ထားသော issuer နှင့် နှိုင်းယှဉ်ပါ |
| `true` | မရှိပါ | တုံ့ပြန်မှုကို ငြင်းပယ်ပါ |
| `false` သို့မဟုတ် မရှိပါ | ရှိသည် | မှတ်တမ်းတင်ထားသော issuer နှင့် နှိုင်းယှဉ်ပါ |
| `false` သို့မဟုတ် မရှိပါ | မရှိပါ | ဆက်လက်လုပ်ဆောင်ပါ |

ဓာတ်ခွဲခန်းစမ်းသပ်မှုများတွင် ထိုဇယား၏ အတန်းတိုင်းကို MCP Python SDK ၏
`validate_authorization_response_iss`နှင့် တိုက်စစ်ပြီး မကိုက်ညီမှုဖြစ်လျှင်
token တောင်းဆိုမှုမပြုမီ client ရပ်သွားကြောင်း စစ်ဆေးသည်။ TypeScript နမူနာ
[MCP လုံခြုံရေး](../../02-Security/samples/cimd-dcr-auth/README.md) တွင်လည်း အလားတူ
စစ်ဆေးမှုများကို
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“issuer မကိုက်ညီပါက token လဲလှယ်ခြင်းမပြုမီ ရပ်တန့်ရမည်”။

> [!WARNING]
> တိုကင်၏ subject သည် မည်သူက ထုတ်ပေးသည်ကို မပြောပြပါ။ ID-JAG နှင့် access
> token နှစ်ခုစလုံးသည် `00u-alice`အကြောင်းဖြစ်သည်။ အမြဲတမ်း စစ်ဆေးပါ `iss`, `aud`နှင့် `typ`
> နှစ်ခုစလုံးကို စစ်ဆေးပြီး သင်သတ်မှတ်ထားသော issuer များကိုသာ ယုံကြည်ပါ။

## authorization server တစ်ခုလျှင် တစ်ကြိမ်သာ မှတ်ပုံတင်ပါ

ရွေးချယ်စရာအားလုံးကို ပံ့ပိုးသော client များသည် "**လုပ်သင့်သည်**" ဤအစီအစဉ်အတိုင်း မှတ်ပုံတင်ရန်
([Client မှတ်ပုံတင်ခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. ထို authorization server အတွက် ကြိုတင်မှတ်ပုံတင်ထားသော client အချက်အလက်။
2. Client ID Metadata Document (CIMD)၊ authorization server က
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR)ကို သတ်မှတ်ထားသည့်အခါ၊ ယခုအခါ အသုံးမပြုရန် အကြံပြုထားသော်လည်း
   နောက်ပြန်လိုက်ဖက်မှုအတွက် ထိန်းသိမ်းထားသည်။
4. အသုံးပြုသူကို မေးမြန်းပါ။

အထောက်အထားများသည် ၎င်းတို့ကို ထုတ်ပေးခဲ့သော authorization server နှင့် သက်ဆိုင်သည်။ client များသည်
"**မဖြစ်မနေ** ထိုအထောက်အထားများကို သက်ဆိုင်ရာ authorization server နှင့် ချိတ်ဆက်ထားရမည်၊
ထုတ်ပေးခဲ့သော authorization server ၏ `issuer` identifier ကို သော့အဖြစ် အသုံးပြုပြီး၊
"**မဖြစ်မနေ မလုပ်ရ** အခြား authorization server တစ်ခုမှ client အထောက်အထားများကို ပြန်လည်အသုံးပြုခြင်း”
(တူညီသောစာမျက်နှာ၊ Authorization Server Binding).

တွင် [မှတ်တမ်း 07](transcripts/07-client-registration.md)မှတ်စုဆာဗာသည်
tenant 1 မှ tenant 2 သို့ ပြောင်းသွားသည်။ desktop client သုံးခုတွင် `notes-desktop`,
tenant 1 က ထုတ်ပေးခဲ့သည့် အထောက်အထားများရှိသဖြင့် မည်သည့် client ကမျှ ၎င်းတို့ကို tenant 2 ထံ မပို့ပါ:

- CIMD client သည် HTTPS client ID ကို အသ使用ပြုသည်။ ၎င်းသည် CIMD ကို ပံ့ပိုးသော မည်သည့် authorization
  server တွင်မဆို အလုပ်လုပ်သည်။ မှတ်ပုံတင် endpoint ကို ဘယ်တော့မှ မခေါ်ပါ။
- ချန်လှပ်ထားသော DCR client `application_type` ကို ငြင်းပယ်သည်၊ အကြောင်းမှာ OIDC
  က ၎င်းကို `web` အဖြစ် သတ်မှတ်ပြီး `web` အက်ပ်သည် loopback redirect URI ကို အသုံးမပြုနိုင်သောကြောင့်ဖြစ်သည်။ DCR
  client များသည် "**မဖြစ်မနေ** သင့်လျော်သောတစ်ခုကို သတ်မှတ်ရမည် `application_type`".
- ပို့သော DCR client `application_type: "native"` အောင်မြင်ပြီး၊
  client ID အသစ်ကို tenant 2 ၏ issuer အောက်တွင် သိမ်းဆည်းသည်။

DCR သည် ဝန်ဆောင်မှုအထောက်အထားကိုလည်း ဖန်တီးမပေးနိုင်ပါ။ ဤ
ဓာတ်ခွဲခန်းရှိ authorization server သည် public client များကိုသာ `authorization_code` နှင့်
`refresh_token` grant များဖြင့် မှတ်ပုံတင်ပြီး CIMD စာတမ်းသည် မိမိကိုယ်ကို
`client_credentials`.

## ဆာဗာက စစ်ဆေးနိုင်သည့် တောင်းဆိုမှု metadata ကို ပို့ပါ

မှတ်တမ်းများရှိ MCP တောင်းဆိုမှုတိုင်းတွင် `Mcp-Method` နှင့် `Mcp-Name`
ခေါင်းစီးများကို JSON-RPC body နှင့်အတူ ထည့်သွင်းထားသည်
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
စမ်းသပ်ပတ်ဝန်းကျင်ရှိ MCP server သည် တိုကင်ကို စစ်ဆေးပြီးနောက် ခေါင်းစီးများသည် body နှင့်
မကိုက်ညီသော တောင်းဆိုမှုကို HTTP `400` နှင့် JSON-RPC အမှားဖြင့် `-32020`ကိရိယာတစ်ခုခုကို မလုပ်ဆောင်မီ
ငြင်းပယ်သည်။
client သည် protocol ဗားရှင်းနှင့် client အချက်အလက်များကိုလည်း `_meta` တိုင်းတွင် ပို့သည်
တောင်းဆိုမှုတိုင်းအတွက်၊ အကြောင်းမှာ session က ၎င်းတို့ကို မှတ်မထားသောကြောင့်ဖြစ်သည်။

## ဓာတ်ခွဲခန်းကို လုပ်ဆောင်ပါ

အောက်ပါ [Python ဖြေရှင်းချက်](solution/python/README.md) ကို လိုက်နာ၍ စနစ်ထည့်သွင်းပြီးနောက်
မှ demo ကို လုပ်ဆောင်ပါ `solution/python`:

```powershell
python -W error demo.py
```

demo သည် အခြေအနေရှစ်ခုကို လုပ်ဆောင်ပြီး JSON အစီရင်ခံစာတစ်ခုကို ထုတ်ပြန်သည်။ commit လုပ်ထားသော HTTP
မှတ်တမ်းများတွင်လည်း တူညီသော တောင်းဆိုမှုများကို ကွန်ရက်ပေါ်တွင် မြင်နိုင်သည်:

| မှတ်တမ်း | စစ်ဆေးရမည့်အရာ |
| --- | --- |
| [01 အသုံးပြုသူကိုယ်စား လုပ်ဆောင်ခြင်း](transcripts/01-user-delegation.md) | PKCE၊ `resource`, `iss` ပြန်ညွှန်းမှုအပေါ်ရှိ၊ အဆင့်မြှင့်တင်ခွင့်တောင်းခြင်း `notes:read notes:write` |
| [02 Client credentials](transcripts/02-client-credentials.md) | Client assertion၊ `sub` နှင့်ညီမျှသည် `client_id`, `403 user_delegation_required` |
| [03 လုပ်ငန်းအဖွဲ့အစည်းက စီမံသော ခွင့်ပြုချက်](transcripts/03-enterprise-managed-authorization.md) | တိုကင်လဲလှယ်ခြင်း `audience`, JWT bearer grant၊ MCP server က ID-JAG ကို ငြင်းပယ်သည် |
| [04 Extension ကို မကြော်ငြာထား](transcripts/04-extension-not-advertised.md) | IdP တောင်းဆိုမှုမရှိ၊ authorization code flow သို့ အစားထိုးပြောင်းသုံးသည် |
| [05 လမ်းကြောင်းပါသော issuer ရှာဖွေမှု](transcripts/05-pathful-issuer-discovery.md) | အဖြေ `404` နှစ်ခု၊ ထို့နောက် တတိယ URL တွင် metadata |
| [06 Refresh token ကို ငြင်းပယ်ခြင်း](transcripts/06-refresh-token-declined.md) | `offline_access` တောင်းဆိုထားသော `notes:read` ခွင့်ပြုထားသော၊ ပြန်လည်ခွင့်ပြုခြင်း |
| [07 Client registration](transcripts/07-client-registration.md) | CIMD၊ ပယ်ချခံရသော DCR တောင်းဆိုချက်၊ ထို့နောက် `application_type` `native` |

### မျှော်မှန်းထားသောရလဒ်

အစီရင်ခံစာကို ဤနေရာတွင် အကျဉ်းချုံ့ထားသည်- အချို့သော key များကို ချန်လှပ်ထားပြီး ပြထားသော တန်ဖိုးတိုင်းသည်
ဒီမိုတွင် အတိအကျတူညီသည်။ စမ်းသပ်မှုတစ်ခုက ဤဘလောက်ကို `demo.py`.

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

## လုပ်ဆောင်ပုံကို စစ်ဆေးပါ

မှ `solution/python`ကို လုပ်ဆောင်ပါ-

```powershell
python -W error -m pytest -q
```

စမ်းသပ်မှု ၃၃ ခု အောင်မြင်မည်ဟု မျှော်လင့်ပါ။ စမ်းသပ်မှုတိုင်းသည် တောင်းဆိုချက်ကို ဖတ်ရှုသော audit ဖြင့် အဆုံးသတ်သည်
မှတ်တမ်းကို စစ်ဆေးပြီး ထုတ်ပေးခဲ့သည့် သို့မဟုတ် လက်ခံခဲ့သည့် token တစ်ခုစီကို အတည်ပြုကာ ၎င်းကို
ဖွဲ့စည်းပုံမှ ရယူထားသော ကန့်သတ်ချက်များနှင့် တိုက်ဆိုင်စစ်ဆေးသည်- MCP server တစ်ခုစီ သတ်မှတ်ထားသော scope များ၊ ဝန်ဆောင်မှုတစ်ခုစီ၏
ခွင့်ပြုချက်နှင့် အုပ်စုတစ်ခုစီ၏ IdP မူဝါဒတို့ဖြစ်သည်။ Refresh ကိုလည်း ၎င်းမှ ဆင်းသက်လာသည့် grant နှင့်
တိုက်ဆိုင်စစ်ဆေးသည်။ ထို့ကြောင့် မည်သည့် flow မဆို ဝင်ရောက်ခွင့်ကို တိတ်တဆိတ်
ချဲ့ထွင်နေသည့်အခါ စမ်းသပ်မှုတစ်ခုမှ အောင်မြင်နိုင်မည်မဟုတ်သကဲ့သို့၊ meta-test တစ်ခုကလည်း ချဲ့ထွင်မှုအမျိုးအစားတိုင်းကို audit က ဖမ်းမိကြောင်း သက်သေပြသည်။

| စံသတ်မှတ်ချက် | စမ်းသပ်မှု |
| --- | --- |
| ID-JAG exchange diagram ရှိ issuer များနှင့် audience များသည် အမှန်တကယ် token များနှင့် ကိုက်ညီသည် | `test_c1_id_jag_exchange_issuers_and_audiences` |
| client credentials contract diagram ရှိ issuer များနှင့် audience များသည် အမှန်တကယ် token များနှင့် ကိုက်ညီသည် | `test_c1_client_credentials_contract_issuers_and_audiences` |
| ဝန်ဆောင်မှုအထောက်အထားနှင့် အသုံးပြုသူကိုယ်စား လုပ်ဆောင်မှုဇယားသည် fixtures များနှင့် ကိုက်ညီသည် | `test_c2_service_identity_versus_user_delegation_table` |
| ဒေသတွင်း metadata သာဖြစ်ပြီး socket များကို ပိတ်ထားသည် | `test_c3_all_metadata_comes_from_local_fixtures` |
| Pathful issuer- SEP-2351 အစီအစဉ်အတိုင်း ထည့်သွင်းပြီးနောက် ဆက်ပေါင်းခြင်း | `test_c4_pathful_issuer_insertion_then_appending_order` |
| authorization server က refresh token ကို ငြင်းပယ်ပြီး client က တူညီသော scope များဖြင့် ပြန်လည်ခွင့်ပြုချက်ရယူသည် | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE နှင့်အတူ အသုံးပြုသူကိုယ်စား လုပ်ဆောင်မှုနှင့် `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| ကွဲပြားသော audience သုံးခုရှိပြီး MCP server သည် ID-JAG ကို ဘယ်တော့မှ လက်မခံပါ | `test_c1_id_jag_exchange_issuers_and_audiences` |
| မှားယွင်းသော audience ပါဝင်သည့် token ကို ပယ်ချသည် | `test_wrong_audience_token_rejected` |
| EMA ကို ကြော်ငြာထားခြင်းမရှိသည့်အခါ အစားထိုးနည်းလမ်း | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client credentials ကို မပံ့ပိုးပါ | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` မကိုက်ညီမှုကို token တောင်းဆိုမှုမပြုမီ ပယ်ချသည် | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| issuer စစ်ဆေးမှု သုံးမျိုးသည် သီးခြားဖြစ်သည် | `test_three_issuer_checks_are_distinct` |
| Refresh လုပ်ခြင်းသည် scope ကို ဘယ်တော့မှ ပိုမိုကျယ်ပြန့်စေမည်မဟုတ်ပါ | `test_refresh_never_broadens_scope` |
| EMA သည် refresh token မဟုတ်ဘဲ ID-JAG အသစ်ဖြင့် သက်တမ်းတိုးသည် | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| authorization server သည် မမှန်ကန်သော ID-JAG များကို ပယ်ချသည်- မှားယွင်းသော `aud`, `resource`, `client_id`, `typ`၊ သို့မဟုတ် signing key၊ သက်တမ်းကုန်နေခြင်း၊ subject မရှိခြင်း၊ သို့မဟုတ် ID-JAG ထက်ကျော်လွန်သော scope | `test_as_rejects_id_jag_claim_violations` |
| IdP သည် token exchange တွင် အုပ်စုမူဝါဒနှင့် audience စည်းမျဉ်းများကို အသုံးချသည် | `test_idp_enforces_policy_on_token_exchange` |
| Client credentials များသည် ဝန်ဆောင်မှုတစ်ခုစီ၏ ခွင့်ပြုချက်အတွင်းသာ ရှိသည် | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| token endpoint နှစ်ခုစလုံးသည် client authentication နည်းလမ်းများစွာကို HTTP 400 ဖြင့် ပယ်ချသည် `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` နှင့် `Mcp-Name` သည် body နှင့် ကိုက်ညီရမည် | `test_mcp_request_headers_must_match_body` |
| issuer အလိုက် သတ်မှတ်ထားသော အထောက်အထားများ | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registration အစီအစဉ်၊ CIMD နှင့် DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK provider များသည် fixtures များနှင့် အလုပ်လုပ်သည် | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| audit သည် ချဲ့ထွင်မှုကို ဖမ်းမိသည် | `test_audit_detects_each_kind_of_broadening` |
| transcript များနှင့် ဤ README သည် fixtures များနှင့် ကိုက်ညီသည် | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

ဤ [TypeScript port](solution/typescript/README.md) သည် စမ်းသပ်မှုများကို
တူညီသော audit ဖြင့် လုပ်ဆောင်သည်။ `solution/typescript`မှ စတင်၍ `npm ci`, `npm run build`၊ နှင့်
`npm test`။ ၎င်းတို့တွင် audience သုံးခု၊ မှားယွင်းသော audience ကို ပယ်ချခြင်း၊
အစားထိုးနည်းလမ်းနှင့် ၎င်း၏ သန့်ရှင်းသောပျက်ကွက်မှု၊ RFC 9207 `iss` မကိုက်ညီမှု၊ ပယ်ချခံရသော
refresh token၊ pathful discovery နှင့် issuer အလိုက် သတ်မှတ်ထားသော အထောက်အထားများ ပါဝင်သည်။

## တကယ့် tenant ဖြင့် စမ်းသုံးကြည့်ပါ

ဤလေ့ကျင့်ခန်းကို တကယ့် identity provider တစ်ခုနှင့် ထပ်လုပ်ရန် ၎င်း၏ ထုတ်ပြန်ထားသော
metadata ကို အရင်စစ်ဆေးပါ။ `authorization_grant_profiles_supported` MCP ရှိ
authorization server နှင့် `identity_chaining_requested_token_types_supported`
IdP ရှိ ကို ရှာပါ။ တစ်ခုခု ပျောက်နေပါက provider သည် EMA ကို မပံ့ပိုးသောကြောင့် သင့်
client သည် transcript 04 တွင် ဖော်ပြထားသည့်အတိုင်း အစားထိုးနည်းလမ်းကို အသုံးပြုသင့်သည်။ ထို့နောက် decode လုပ်ထားသော token များကို
ပါရှိသည့် ဇယားနှင့် နှိုင်းယှဉ်ပါ [လေ့ကျင့်ခန်းရှိ token တိုင်း](#every-token-in-the-lab).

> [!NOTE]
> ဤလေ့ကျင့်ခန်းကို Microsoft Entra ID၊ Okta သို့မဟုတ် အခြား
> hosted IdP တစ်ခုခုနှင့် မလုပ်ဆောင်ရသေးပါ။ သက်ဆိုင်ရာ provider က ID-JAG များကို ထုတ်ပေးခြင်းရှိမရှိနှင့် မည်သည့် claim များပါဝင်သည်ကို
> **အတည်မပြုရသေး** ဤနေရာတွင်ဖြစ်သည်။ [Entra ID သင်ခန်းစာ](../mcp-security-entra/README.md)
> တွင် တကယ့် tenant ဖြင့် အသုံးပြုသူကိုယ်စား လုပ်ဆောင်မှု စနစ်ထည့်သွင်းပုံကို အလုပ်လုပ်ပြထားသည်။

## ဤလေ့ကျင့်ခန်းက အတည်မပြုထားသည့်အရာများ

ဤအရာများသည် စမ်းသပ်မှုများ လုပ်ဆောင်ခဲ့သည့် အတိုင်းအတာပြင်ပဖြစ်ပြီး တစ်ခုစီကို **အတည်မပြုရသေး**:

- Microsoft Entra ID နှင့် Okta အပါအဝင် တကယ့် identity provider များ၏ အပြုအမူ။
- တကယ့်ကွန်ရက်ချိတ်ဆက်မှုနှင့် TLS။ တောင်းဆိုချက်အားလုံးသည် လုပ်ငန်းစဉ်အတွင်းရှိ function call များဖြစ်သည်။
- TypeScript port တွင် ထပ်မလုပ်ထားသည့် Python လေ့ကျင့်ခန်း၏ အစိတ်အပိုင်းများ၊ ဥပမာ
  SDK provider စမ်းသပ်မှုများနှင့် CIMD၊ DCR registration တို့ဖြစ်သည်။ README တွင် ၎င်းတို့ကို စာရင်းပြုထားသည်။
- ဤ README ၏ Markdown linting နှင့် Mermaid rendering။
- MCP server အပြည့်အဝကိုက်ညီမှု။ fixture server သည် `tools/call` သာ ပြန်ကြားသည်။
  ၎င်း၏ capabilities object သည် `server/discover` ရလဒ်တစ်ခုတွင် ပါဝင်မည့် object ဖြစ်သော်လည်း
  method ကို မပံ့ပိုးပါ။ `server/discover` method ကို မပံ့ပိုးပါ။
- token exchange subject အဖြစ် SAML assertion များ သို့မဟုတ် IdP refresh token များကို အသုံးပြုခြင်း။
- ထုတ်လုပ်ရေးတွင် key စီမံခန့်ခွဲမှု။ fixtures များသည် စတင်ချိန်တွင် ယာယီ key များကို ဖန်တီးသည်။

## အခြားသင်ခန်းစာများနှင့် ဆက်စပ်ပုံ

- [MCP လုံခြုံရေး](../../02-Security/README.md) တွင် MCP အတွက် OAuth ကို မိတ်ဆက်ထားပြီး
  TypeScript CIMD နှင့် DCR နမူနာ ပါဝင်သည်။
- [Entra ID](../mcp-security-entra/README.md) သည် အသုံးပြုသူကိုယ်စား လုပ်ဆောင်မှုအတွက် ယေဘုယျ Entra access
  token များကို ထုတ်ပေးသည်။ ID-JAG exchange ကို မပြထားပါ။
- [OAuth 2.0 ဒီမို](../mcp-oauth2-demo/README.md) သည် Spring authorization
  server တစ်ခုကို `client_credentials`ဖြင့် လုပ်ဆောင်သည်။ ၎င်းကို client credentials
  extension ၏ သတ်မှတ်ချက်များ၊ ဥပမာ client assertion audience မပါဝင်မီ ပြုလုပ်ခဲ့သည်။

## ရင်းမြစ်မူလအထောက်အထား

အောက်ပါထုတ်ပြန်ထားသော စာမျက်နှာများနှင့် 2026-12-03 တွင် တိုက်ဆိုင်စစ်ဆေးထားသည်။ authorization
extension နှစ်ခုစလုံးကို **တည်ငြိမ်** အဖြစ်
[extension များ၏ ခြုံငုံသုံးသပ်ချက်](https://modelcontextprotocol.io/extensions/overview).

### စံသတ်မှတ်ချက်ဆိုင်ရာ ရင်းမြစ်များ

| ခေါင်းစဉ် | ရင်းမြစ် | အခြေအနေ |
| --- | --- | --- |
| EMA- token exchange `audience` နှင့် `resource` (မဖြစ်မနေ)၊ access token audience (မဖြစ်မနေ)မှတစ်ဆင့် ရှာဖွေတွေ့ရှိမှု `authorization_grant_profiles_supported` | [EMA ခြုံငုံသုံးသပ်ချက်](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA သတ်မှတ်ချက် 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) အပိုင်း 4၊ 5.1၊ 6 | SEP-990၊ တည်ငြိမ် |
| ID-JAG ပုံစံ၊ `typ` `oauth-id-jag+jwt`၊ refresh token မရှိခြင်း (မပြုသင့်ပါ)၊ IdP metadata | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) အပိုင်း 4.4.1၊ 4.4.3၊ 7 | IETF Internet-Draft |
| Client credentials- assertion `iss`, `sub`၊ နှင့် `aud` (issuer သာ)၊ client စွမ်းရည်ကို `_meta`တွင် ကြော်ငြာနိုင်သည့် server ရွေးချယ်စရာ | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [သတ်မှတ်ချက် 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046၊ တည်ငြိမ် |
| Extension များကို ရွေးချယ်အသုံးပြုရသည်။ မပံ့ပိုးပါက အစားထိုးနည်းလမ်းသုံးပါ သို့မဟုတ် ပယ်ချပါ | [Extension များ၏ ခြုံငုံသုံးသပ်ချက်](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | လက်ရှိ |
| Pathful issuer ရှာဖွေတွေ့ရှိမှု အစီအစဉ် (မဖြစ်မနေ)၊ metadata issuer အတိအကျ (မဖြစ်မနေ) | [Authorization server ရှာဖွေတွေ့ရှိမှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351၊ 2026-07-28 |
| `offline_access` (ပြုလုပ်နိုင်သည်)၊ refresh token ရှိမည်ဟု မယူဆရ (မလုပ်ရပါ)၊ resource metadata တွင် မပါဝင်ပါ (မပြုသင့်ပါ) | [Refresh token များ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207၊ 2026-07-28 |
| Step-up သည် scope များ၏ ပေါင်းစည်းမှုကို တောင်းဆိုသည် | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350၊ 2026-07-28 |
| Authorization တုံ့ပြန်ချက် `iss` အတည်ပြုခြင်း (မဖြစ်မနေ)၊ ပုံစံညှိခြင်းမရှိရ (မလုပ်ရပါ) | [Authorization တုံ့ပြန်ချက် အတည်ပြုခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registration အစီအစဉ် (ပြုသင့်သည်), `application_type` (မဖြစ်မနေ)၊ issuer အလိုက် သတ်မှတ်ထားသော အထောက်အထားများ (မဖြစ်မနေ) | [Client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR ကို ဖယ်ရှားရန် သတ်မှတ်ထားသည် |
| Refresh လုပ်ခြင်းသည် scope ကို ပိုမိုကျယ်ပြန့်စေမည်မဟုတ်ပါ | [RFC 6749 အပိုင်း 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metadata URL များနှင့် issuer ကိုက်ညီမှု | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) အပိုင်း 3.1 နှင့် 3.3 | RFC |
| Access token `typ` `at+jwt` နှင့် `iss` နှင့် `aud` စစ်ဆေးမှုများ | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) အပိုင်း 4 | RFC |
| Token exchange၊ JWT bearer grant နှင့် client assertion များ၊ PKCE၊ resource indicator များ၊ ကာကွယ်ထားသော resource metadata | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### လေ့ကျင့်ခန်း၏ လုပ်ထုံးလုပ်နည်း၊ သတ်မှတ်ချက်မဟုတ်

- ဤ `user_delegation_required` error နှင့် service token များဖြင့် အသုံးပြုသူ၏ tool များကို ခေါ်၍မရသည့် စည်းမျဉ်းသည်
  ဤလေ့ကျင့်ခန်း၏ server မူဝါဒဖြစ်သည်။
- IdP ၏ အုပ်စုမူဝါဒ၊ ဝန်ဆောင်မှုတစ်ခုစီအတွက် scope ခွင့်ပြုချက်များနှင့်
  authorization server က `offline_access` ကို ဖယ်ရှားရန် ရွေးချယ်မှုတို့သည် fixture ဆက်တင်များဖြစ်သည်။
- refresh token ကို ငြင်းပယ်ခံရပြီးနောက် တူညီသော scope များဖြင့် ပြန်လည်ခွင့်ပြုချက်ရယူခြင်းသည် အထက်ပါ
  MUST NOT မှ ဆင်းသက်လာသော ဘေးကင်းသည့် လုပ်ထုံးလုပ်နည်းဖြစ်သည်။ သတ်မှတ်ချက်တွင် client က နောက်တစ်ဆင့် ဘာလုပ်ရမည်ကို
  သတ်မှတ်မထားပါ။
- အသုံးပြုသူ subject နှင့် ကိုက်ညီသော client ID ကို ငြင်းပယ်ခြင်း၊ ပြန်လည်အသုံးပြုထားသော assertion များကို ပယ်ချခြင်းနှင့်
  assertion သက်တမ်းကို ၃၀၀ စက္ကန့်အထိ ကန့်သတ်ခြင်းတို့သည် လုံခြုံရေးမြှင့်တင်ရေး
  ရွေးချယ်မှုများဖြစ်သည်။
- `X-Fixture-User` သည် browser session ကို ကိုယ်စားပြုသည်။ တကယ့် authorization server များသည်
  cookie များနှင့် sign-in စာမျက်နှာကို အသုံးပြုသည်။

ပြန်သွားရန် [အဆင့်မြင့်အကြောင်းအရာများ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
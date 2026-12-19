# Nani alitoa tokeni hii, na ilitolewa kwa ajili ya nani?

> Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kila tokeni ya ufikiaji hujibu maswali mawili: nani aliitoa, na ni ya nani. Katika
maabara hii unaendesha njia tatu za kupata tokeni ya seva ya MCP, kwa wakati mmoja,
kwa kutumia vifaa vya majaribio vya ndani. Kisha unasoma mtoaji (`iss`), mhusika
(`sub`), na hadhira (`aud`), na unaona seva zikikataa tokeni zinazojibu
mojawapo ya maswali hayo vibaya.

Fikiria jengo la ofisi. Beji ya **mgeni** ni uwakilishaji wa mtumiaji: mapokezi
huichapisha kwa ajili ya mgeni mmoja, kwa ghorofa moja, baada ya mgeni kuingia kwenye akaunti. Beji ya **gari la
usafirishaji** ni kitambulisho cha mteja: huruhusu gari kuingia, lakini hakuna mtu anayeliendesha
humo, kwa hiyo haliwezi kufungua ofisi ya mtu yeyote. Beji ya **mfanyakazi** iliyotolewa na makao
makuu ni Uidhinishaji Unaosimamiwa na Biashara (EMA): makao makuu humdhamini
mfanyakazi, na mapokezi ya eneo hilo hubadilisha barua hiyo kuwa beji ya ghorofa. Hakuna
anayetumia barua ya makao makuu kufungua mlango moja kwa moja.

Maabara hii inahusu viendelezi viwili vya uidhinishaji vilivyo Thabiti, mabadiliko moja ya jinsi wateja
wanavyopata metadata, na ukaguzi unaozuia matumizi mabaya ya tokeni:

- [Uidhinishaji Unaosimamiwa na Biashara](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Thabiti)
- [Vitambulisho vya Mteja vya OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Thabiti)
- [Ugunduzi wa seva ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  kwa watoaji walio na njia (SEP-2351)
- [Tokeni za kuonyesha upya](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ambazo seva ya uidhinishaji inaweza kukataa kutoa (SEP-2207)
- Ukaguzi wa mtoaji katika jibu la uidhinishaji
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), na vitambulisho vya mteja
  vinavyohifadhiwa kwa kila mtoaji

> [!IMPORTANT]
> Kila kitu hapa ni kifaa cha kufundishia. Mtoa huduma wa utambulisho, seva za
> uidhinishaji, na seva za MCP ni vitu vya Python vinavyotia saini tokeni kwa kutumia funguo za ES256 za matumizi ya muda mfupi
> na saa isiyobadilika. Maombi hayatoki nje ya mchakato. Usinakili vifaa hivi vya
> majaribio kwenye uzalishaji. Tumia mtoa huduma wako wa utambulisho na SDK ya MCP badala yake.

## Malengo ya kujifunza

- Chora mtiririko huo mitatu: uwakilishaji wa mtumiaji kwa kutumia msimbo wa uidhinishaji na PKCE,
  mawasiliano kati ya mashine (M2M) kwa kiendelezi cha vitambulisho vya mteja, na
  ubadilishanaji wa dai la utambulisho kwa tokeni ya ufikiaji.
- Taja mtoaji, mhusika, na hadhira ya kila tokeni katika kila mtiririko, na
  eleza kwa nini tokeni ya ID, ID-JAG, na tokeni ya ufikiaji vina hadhira
  tatu tofauti.
- Linganisha utambulisho wa huduma na mtumiaji anayewakilishwa kupitia mtoa huduma wa
  utambulisho wa biashara (IdP).
- Tambua seva ya uidhinishaji isipotangaza kiendelezi, na urudi
  kwenye mtiririko msingi au ushughulikie hitilafu kwa usafi.
- Unda URL za metadata za mtoaji aliye na njia, kwa mpangilio unaotakiwa na MCP.
- Shughulikia seva ya uidhinishaji inayokataa kutoa tokeni ya kuonyesha upya,
  bila kuomba ufikiaji zaidi.
- Tofautisha ukaguzi wa watoaji hao watatu: mtoaji wa metadata, mtoaji wa jibu la
  uidhinishaji, na mtoaji wa tokeni ya ufikiaji.
- Hifadhi vitambulisho vya mteja kwa kuzingatia mtoaji wa seva ya uidhinishaji, na uvisajili kwa
  mpangilio unaopendekezwa.

## Mahitaji ya awali

Soma sehemu za OAuth katika [Usalama wa MCP](../../02-Security/README.md).
[Somo la Entra ID](../mcp-security-entra/README.md) na
[onyesho la OAuth 2.0](../mcp-oauth2-demo/README.md) vinaonyesha mpangaji halisi na seva ya uidhinishaji ya Spring.
Maabara hii haihitaji mojawapo ya hivyo.

| Lugha | Mazingira ya utekelezaji | SDK iliyobainishwa | Maelekezo |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Suluhisho la Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Hakuna; TypeScript `6.0.3` kwa ajili ya ujenzi | [Suluhisho la TypeScript](solution/typescript/README.md) |
| HTTP | Kitazamaji chochote cha Markdown | Hakuna | [Nakala za mazungumzo](#run-the-lab) |

Hakuna rasilimali za wingu, akaunti, au ufikiaji wa mtandao unaohitajika. Toleo la TypeScript
hutekeleza mkataba msingi kwa kutumia watoaji wale wale wa ndani. Halirudii
kila jaribio la Python; tazama README yake.

Panga kutumia dakika 60 hadi 90.

## Wajue wahusika

| Mhusika | Kitambulisho | Jukumu |
| --- | --- | --- |
| IdP ya biashara | `https://idp.example.com` | Huingiza watumiaji kwenye akaunti na kutoa tokeni za ID na ID-JAG |
| Seva ya uidhinishaji ya MCP, mpangaji 1 | `https://auth.example.com/tenant1` | Hutoa tokeni za ufikiaji kwa seva zote mbili za MCP. Mtoaji wake ana njia. |
| Seva ya uidhinishaji ya MCP, mpangaji 2 | `https://auth.example.com/tenant2` | Hutumika tu wakati seva ya madokezo inapohamishwa |
| Seva ya MCP A | `https://mcp.example.com/notes` | Zana za madokezo: `list_my_notes`, `create_note`, `index_stats` |
| Seva ya MCP B | `https://mcp.example.com/reports` | Zana ya ripoti: `nightly_summary` |
| Watumiaji | `00u-alice` (fedha), `00u-bob` (mauzo) | Sera ya biashara huwapa wafanyakazi wa fedha ruhusa ya kusoma na kuandika, na mauzo ruhusa ya kusoma tu |

Wateja ni `notes-desktop` (programu ya kompyuta ya mezani ambayo mtumiaji huingia nayo kwenye akaunti),
`notes-agent` (wakala wa AI ambaye IdP ya biashara humdhamini), na huduma mbili
zisizo na mtumiaji: `notes-indexer` na `nightly-report-bot`.

## Njia tatu za kupata tokeni ya ufikiaji

### Uwakilishaji wa mtumiaji kwa kutumia msimbo wa uidhinishaji na PKCE

Huu ndio mtiririko msingi wa MCP. Alice hutumia programu ya kompyuta ya mezani. Programu humpeleka kivinjari chake
kwenye seva ya uidhinishaji ya MCP kikiwa na changamoto ya PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) na `resource`
kigezo ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) kinachotaja
seva ya MCP. Tokeni ya ufikiaji inayorejeshwa inamhusu Alice na imekusudiwa kwa seva hiyo moja
pekee.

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

Wakati `create_note` inaporejesha `403 insufficient_scope`, programu hutekeleza
[mtiririko wa uidhinishaji wa ziada](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
na kuomba muungano wa kile ilichoomba awali pamoja na kile ambacho changamoto
inataja (SEP-2350). Tazama [nakala ya mazungumzo 01](transcripts/01-user-delegation.md).

### Mawasiliano kati ya mashine kwa kiendelezi cha vitambulisho vya mteja

Kazi ya usiku haina mtumiaji. Huthibitisha utambulisho wake yenyewe kwa kutumia dai la mteja lililosainiwa
la mteja ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) na kutumia
ruhusa ya `client_credentials` utoaji. Hakuna kivinjari wala skrini ya kutoa idhini.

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

Tazama [nakala ya mazungumzo 02](transcripts/02-client-credentials.md). Pia inaonyesha
`notes-indexer`, huduma ya pili inayojithibitisha kwa kutumia siri ya mteja.

### Uidhinishaji unaosimamiwa na biashara

Alice tayari ameingia kwenye akaunti ya wakala wa AI kupitia IdP ya kampuni yake, kwa hiyo wakala
ana tokeni yake ya ID. Wakala huiomba IdP ibadilishe tokeni hiyo ya ID kuwa
Ruhusa ya Uidhinishaji ya JWT ya Dai la Utambulisho (ID-JAG) kwa kutumia ubadilishanaji wa tokeni
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Kisha huwasilisha
ID-JAG kwa seva ya uidhinishaji ya MCP kwa kutumia ruhusa ya JWT bearer. Alice haoni
skrini ya kutoa idhini, na sera ya IdP huamua kile ambacho wakala anaweza kufanya.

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

Tazama [nakala ya mazungumzo 03](transcripts/03-enterprise-managed-authorization.md). Ombi lake la
mwisho hutuma ID-JAG moja kwa moja kwa seva ya MCP, ambayo huikataa.

## Soma mtoaji na hadhira ya kila tokeni

### Watoaji na hadhira katika ubadilishanaji wa ID-JAG

Tokeni tatu, watoaji wawili, hadhira tatu. Kila tokeni inatumika katika hatua
inayofuata pekee. Lebo hizo ni thamani halisi za madai kutoka kwenye kifaa cha majaribio, na jaribio
huzilinganisha na tokeni zilizotumwa kupitia waya.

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

- Tokeni ya **ID**'ina hadhira ya mteja wa SSO (`notes-agent-sso`). Huthibitisha kuwa
  Alice aliingia kwenye akaunti ya wakala. Haifai popote pengine.
- ID-JAG **ya**'ina hadhira ya mtoaji wa seva ya uidhinishaji ya MCP. Vipimo vya EMA
  vinasema kwamba ubadilishanaji wa tokeni `audience` "**LAZIMA** uwe kitambulisho
  cha mtoaji wa Seva ya Uidhinishaji wa Rasilimali", na `resource`, ikiwa kimewekwa,
  "**LAZIMA** kiwe Kitambulisho cha Rasilimali cha Seva ya MCP"
  ([sehemu ya 4 ya EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Tokeni ya **ufikiaji**'ina hadhira ya seva ya MCP. Seva ya uidhinishaji
  "**LAZIMA**" iiweke kizuizi cha "Seva ya MCP iliyotambuliwa na dai la `resource` aud
  katika ID-JAG" (sehemu ya 5.1 ya EMA).

Seva ya MCP hukubali tu `at+jwt` tokeni
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) kutoka kwa seva yake yenyewe ya
uidhinishaji, ambapo seva yenyewe ndiyo hadhira. Ndiyo maana haikubali kamwe
ID-JAG, hata ingawa Alice ndiye mhusika wa zote mbili.

### Watoaji na hadhira katika mkataba wa vitambulisho vya mteja

Katika M2M, mteja hutoa dai lake mwenyewe, na hakuna mtumiaji popote.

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

Kiendelezi cha vitambulisho vya mteja kinasema kwamba `iss` na `sub` vya dai hilo ni
kitambulisho cha mteja, na `aud` yake ni kitambulisho cha mtoaji wa seva ya uidhinishaji "kama
thamani pekee", wala si URL ya sehemu ya mwisho ya tokeni
([Vitambulisho vya Mteja vya OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Kifaa cha majaribio hukataa dai linaloelekezwa kwenye sehemu ya mwisho ya tokeni, na
hukataa pia dai lililotumika tena.

### Kila tokeni katika maabara

| Tokeni | Mtoaji (`iss`) | Mhusika (`sub`) | Hadhira (`aud`) | Hufanya kazi kwa niaba ya | Hukaguliwa na |
| --- | --- | --- | --- | --- | --- |
| Tokeni ya ufikiaji ya uwakilishaji wa mtumiaji | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, kupitia `notes-desktop` | Seva ya MCP A |
| Dai la mteja | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Hakuna. Huthibitisha utambulisho wa mteja. | Seva ya uidhinishaji ya MCP |
| Tokeni ya ufikiaji ya vitambulisho vya mteja | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Huduma yenyewe | Seva ya MCP B |
| Tokeni ya ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, akiingia kwenye akaunti ya wakala | Wakala |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, kupitia `notes-agent` | Seva ya uidhinishaji ya MCP |
| Tokeni ya ufikiaji ya EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, kupitia `notes-agent` | Seva ya MCP A |

Tokeni ya seva B hukataliwa kwenye seva A; vivyo hivyo tokeni yenye seva zote mbili
katika hadhira yake, tokeni kutoka kwa mpangaji 2, tokeni inayotaja mtoaji mkuu
`https://auth.example.com`, na tokeni iliyoisha muda wake. Kila moja hupata
`401 invalid_token`.

## Utambulisho wa huduma dhidi ya uwakilishaji wa mtumiaji

Viendelezi vyote viwili huruka kivinjari, kwa hiyo ni rahisi kuvichanganya. Tofauti ni
tokeni inamhusu nani. Hapa, `notes-indexer` hutumia vitambulisho vya mteja na
`notes-agent` hutumia EMA dhidi ya seva ileile ya madokezo.

| Swali | Vitambulisho vya mteja (utambulisho wa huduma) | Uidhinishaji unaosimamiwa na biashara (uwakilishaji wa mtumiaji) |
| --- | --- | --- |
| Kiendelezi | `io.modelcontextprotocol/oauth-client-credentials` (Thabiti) | `io.modelcontextprotocol/enterprise-managed-authorization` (Thabiti) |
| Nani huanzisha | Kazi iliyopangwa, bila mtumiaji kuwepo | Alice, kupitia wakala wa AI ambao ameingia nao kwenye akaunti |
| Nani humdhamini anayeomba | Mteja mwenyewe, kwa kutumia siri au dai lililosainiwa | IdP ya biashara, yenye ID-JAG inayomhusu Alice |
| Ruhusa katika seva ya uidhinishaji ya MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Uelekezaji upya wa kivinjari | Hakuna | Hakuna. Wakala haendi kamwe kwenye sehemu ya mwisho ya uidhinishaji ya seva ya uidhinishaji ya MCP. |
| Tokeni ya ufikiaji `sub` | `notes-indexer`, mteja | `00u-alice`, mtumiaji |
| Tokeni ya ufikiaji `client_id` | `notes-indexer` | `notes-agent` |
| Tokeni ya ufikiaji `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Nani huwekea wigo ukomo | Kiasi cha ruhusa ambacho seva ya uidhinishaji imempa mteja huyo (`notes:read`) | Sera ya IdP kwa kundi la mtumiaji, kisha seva ya uidhinishaji |
| `list_my_notes` (hufanya kazi kwa niaba ya mtumiaji) | 403 `user_delegation_required` | 200, akifanya kazi kwa niaba `00u-alice` |
| `index_stats` (zana ya huduma) | 200, hakuna mtumiaji: huduma hutenda kama yenyewe | 200, ikitenda kwa niaba ya `00u-alice` |
| Tokeni ya kuonyesha upya | Hakuna. Omba tokeni mpya kwa kutumia vitambulisho vilevile. | Hakuna. Pata ID-JAG mpya kutoka kwa IdP. |

Tokeni ya client credentials ina `sub` sawa na `client_id`. Seva ya notes
huchukulia hilo kuwa “hakuna mtumiaji” na hukataa zana zinazotenda kwa niaba ya mtumiaji. Hilo ni
sera ya seva katika maabara hii, si sheria kutoka kwa kiendelezi. Seva yako huamua ni
zana zipi huduma inaweza kutumia. Usiruhusu kamwe client ID inayolingana tu na
subject ya mtumiaji kutenda kama mtumiaji huyo; seva ya uidhinishaji katika maabara hii hukataa
kusajili client kama huyo.

Sera hufanya kazi vivyo hivyo kupitia EMA. Bob yuko kwenye mauzo, kwa hiyo IdP humpa
`notes:read` kusoma pekee. Wakati `create_note` inapoomba `notes:write`, wakala hujaribu
tena, lakini IdP bado huruhusu kusoma pekee, na wakala husimama na
`403 insufficient_scope` badala ya kujaribu tena.

## Jadili kiendelezi, na utumie njia mbadala ikiwa hakipo

Viendelezi ni vya hiari: “Viendelezi ni vya hiari na havitumiki kamwe kwa chaguomsingi”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Kila upande hutangaza kile unachotumia:

- Mteja huorodhesha kiendelezi katika kila ombi la
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`.
  maandishi ya mawasiliano yanaonyesha kiendelezi katika kila `tools/call`.
- Kwa EMA, mteja hukagua metadata ya seva ya uidhinishaji ya MCP ili kutafuta
  `urn:ietf:params:oauth:grant-profile:id-jag` katika
  `authorization_grant_profiles_supported` (sehemu ya 6 ya EMA), na metadata ya IdP ili kutafuta
  metadata ya `urn:ietf:params:oauth:token-type:id-jag` katika
  `identity_chaining_requested_token_types_supported`.
- Kwa client credentials, seva ya uidhinishaji huorodhesha `client_credentials`
  katika `grant_types_supported`. Seva ya MCP pia inaweza kutangaza kiendelezi katika
  uwezo wake `server/discover` , ambacho kiendelezi hukitaja kuwa cha hiari lakini
  kinachopendekezwa.

Upande mmoja usipotumia kiendelezi, “upande unaokitumia unahitaji
ama kurejea kwenye tabia ya itifaki ya msingi au kukataa ombi kwa
hitilafu inayofaa ikiwa kiendelezi ni cha lazima”
([Kudhoofika kwa upole](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Maabara hujaribu matokeo yote mawili:

| Hali | Kitendo cha mteja | Ruhusa imetolewa |
| --- | --- | --- |
| Seva ya uidhinishaji haitangazi wasifu wa ID-JAG, na wakala ana njia mbadala | Hutumia mtiririko wa msingi wa authorization code. Haiwasiliani kamwe na IdP. | Hali hiyo hiyo `notes:read` ambacho kingeomba |
| Hali hiyo hiyo, lakini wakala anahitaji EMA | Hutoa `ExtensionUnavailable` kabla ya kutuma ombi lolote la tokeni | Hakuna |
| Seva ya uidhinishaji haitumii `client_credentials` | Hutoa `ExtensionUnavailable`. Hakuna vitambulisho vinavyotumwa. | Hakuna |
| Seva ya MCP haitangazi kiendelezi cha client credentials | Bado hufanya kazi: metadata ya seva ya uidhinishaji ndiyo huamua | `reports:read` pekee |

Kutumia njia mbadala hakumaanishi kamwe kuomba zaidi. Mteja wa njia mbadala huomba
scope ambazo seva ya MCP ilitaja, si chochote ambacho kiendelezi kingeruhusu. Tazama
[maandishi ya mawasiliano 04](transcripts/04-extension-not-advertised.md).

## Tafuta metadata ya mtoaji mwenye njia

Mtoaji wa Tenant 1 ana njia: `https://auth.example.com/tenant1`. Kuna njia mbili
za kuweka `/.well-known/` jina katika URL kama hiyo:

- **Kuweka kwenye njia** huweka jina linalojulikana kati ya host na njia.
- **Kuongeza kwenye njia** huongeza jina linalojulikana baada ya njia.

Kwa URL za mtoaji zilizo na vipengele vya njia, “wateja **LAZIMA** wajaribu endpoints kwa kufuata
mpangilio ufuatao wa kipaumbele”
([Ugunduzi wa seva ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadata ya seva ya uidhinishaji ya OAuth 2.0 kwa kuweka kwenye njia:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Ugunduzi wa OpenID Connect kwa kuweka kwenye njia:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Ugunduzi wa OpenID Connect kwa kuongeza kwenye njia:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Kwa mtoaji asiye na njia, kama vile IdP, mteja hujaribu
`/.well-known/oauth-authorization-server` kisha
`/.well-known/openid-configuration` kwenye mzizi.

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

Fixture inaweza kutoa metadata ya Tenant 1 katika URL yoyote kati ya hizo tatu. Pia
hutoa taarifa ya kupotosha kwenye mzizi wa host inayotaja mtoaji `https://auth.example.com`
na kutoa `notes:admin` scope. Mteja husimama kwenye ya kwanza `200`, na kamwe
huombi URL ya mzizi, na hukataa hati yoyote ambayo `issuer` si sawa kabisa na
mtoaji aliotafuta. Vipimo vinasema kwamba ikiwa watoaji hawalingani,
“mteja **HAPASWI** kutumia metadata hiyo”. MCP Python SDK huunda orodha hiyo hiyo,
na jaribio hulinganisha orodha hizo mbili. Tazama
[maandishi ya mawasiliano 05](transcripts/05-pathful-issuer-discovery.md), ambapo URL mbili za kwanza
hurejesha `404`.

## Usitarajie tokeni ya kuonyesha upya

Sheria za [tokeni ya kuonyesha upya](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(za SEP-2207) huwapa wateja ruhusa, si ahadi. Mteja "**ANAWEZA** kuongeza
`offline_access` kwenye `scope` kigezo” wakati seva ya uidhinishaji inapoorodhesha
kwenye `scopes_supported`, na "**HAPASWI** kudhani kwamba tokeni za kuonyesha upya zitatolewa; seva ya uidhinishaji huhifadhi uamuzi huo kwa hiari yake”. Seva za MCP
ZINAPASWA "**KUTO**" orodhesha
`offline_access` kwenye metadata ya rasilimali zao zilizolindwa.

Tenant 1 huorodhesha `offline_access` na ruhusa ya `refresh_token` , lakini katika
hali hii, seva inakataa kutoa tokeni hiyo. Hutoa `notes:read` na kuacha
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

Mteja hajaribu tena kwa kutumia scope za ziada, wala hatumi ombi la kuonyesha upya tokeni ambayo hana.
Tokeni ya ufikiaji inapoisha muda, mteja huidhinisha tena
kwa kutumia scope zilezile alizoomba mara ya kwanza. Tazama
[maandishi ya mawasiliano 06](transcripts/06-refresh-token-declined.md).

Sheria mbili zinazohusiana hutumika kila mahali katika maabara:

- Kuonyesha upya hakupanui scope kamwe. Ombi la kuonyesha upya linaloomba zaidi ya
  ruhusa ya awali hukataliwa kwa `invalid_scope`
  ([RFC 6749 sehemu ya 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  tokeni ya kuonyesha upya haiwezi kuhamishiwa kwenye rasilimali nyingine, na kila tokeni ya kuonyesha upya inayozungushwa
  hutumika mara moja tu. Kuomba scope zaidi kunahitaji kumwomba mtumiaji tena.
- Tokeni za ufikiaji za EMA haziji na tokeni ya kuonyesha upya. Seva ya uidhinishaji
  “INAPASWA KUTOA Tokeni ya Kuonyesha Upya” kwa ID-JAG, na mteja hupata
  ID-JAG mpya tokeni ya ufikiaji inapoisha muda
  ([ID-JAG sehemu ya 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Kagua watoaji watatu tofauti

“Mtoaji” hutajwa katika ukaguzi tatu tofauti, na kila mmoja huzuia aina tofauti ya
shambulio:

| Ukaguzi | Linganisha | Na | Kanuni | Ikiwa hailingani |
| --- | --- | --- | --- | --- |
| Mtoaji wa metadata | `issuer` katika hati ya metadata | Mtoaji uliyotumia kuunda URL | [RFC 8414 sehemu ya 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Usitumie metadata hiyo |
| Mtoaji wa jibu la uidhinishaji | `iss` kwenye uelekezaji upya kurudi kwenye programu yako | Mtoaji uliyompelekea mtumiaji | [RFC 9207 sehemu ya 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Usibadilishe code, wala usionyeshe hitilafu |
| Mtoaji wa tokeni ya ufikiaji | `iss` dai lililo kwenye tokeni | Seva ya uidhinishaji ya seva ya MCP yenyewe | [RFC 9068 sehemu ya 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Ukaguzi wa pili huzuia shambulio la kuchanganya, ambapo seva hasidi ya uidhinishaji
hudanganya programu yako itume code ya seva nyingine kwake. Wateja wa MCP "**LAZIMA**
watekeleze uthibitishaji katika RFC9207 Sehemu ya 2.4 kabla ya kutuma
code ya uidhinishaji kwenye endpoint yoyote ya tokeni”, na hulinganisha kwa kutumia ulinganisho wa mfuatano rahisi
bila kubadilisha ukubwa wa herufi wala kurekebisha alama ya kufyeka ya mwisho
([Uthibitishaji wa jibu la uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` katika jibu | Hatua ya mteja |
| --- | --- | --- |
| `true` | Ipo | Linganisha na mtoaji aliyorekodiwa |
| `true` | Haipo | Kataa jibu |
| `false` au haipo | Ipo | Linganisha na mtoaji aliyorekodiwa |
| `false` au haipo | Haipo | Endelea |

Majaribio ya maabara hutekeleza kila mstari wa jedwali hilo dhidi ya MCP Python SDK
`validate_authorization_response_iss`, na hukagua kwamba kutolingana kunasimamisha
mteja kabla ya ombi lolote la tokeni. Sampuli ya TypeScript katika
[Usalama wa MCP](../../02-Security/samples/cimd-dcr-auth/README.md) ina
ukaguzi huohuo katika
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“kutolingana kwa mtoaji lazima kusimamishe kabla ya ubadilishaji wa tokeni”.

> [!WARNING]
> Subject ya tokeni haikuambii ni nani aliyeitoa. ID-JAG na tokeni ya ufikiaji zote zinahusu
> mtumiaji. Kagua kila mara `00u-alice`, na `iss`, `aud`, na uzitumaini tu `typ`
> pamoja; amini watoaji uliowasanidi pekee.

## Jisajili mara moja kwa kila seva ya uidhinishaji

Wateja wanaotumia kila chaguo "**WANAPASWA**" kuj register kwa mpangilio huu
([Usajili wa mteja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Taarifa za mteja zilizosajiliwa awali kwa seva hiyo ya uidhinishaji.
2. Hati ya Metadata ya Client (CIMD), seva ya uidhinishaji ikiweka
   `client_id_metadata_document_supported`.
3. Usajili wa Mteja Unaobadilika (DCR), ambao umepitwa na wakati na umehifadhiwa kwa ajili ya
   utangamano wa nyuma.
4. Muulize mtumiaji.

Vitambulisho ni mali ya seva ya uidhinishaji iliyovitoa. Wateja
"**LAZIMA** wahusishe vitambulisho hivyo na seva maalum ya uidhinishaji
iliyozitoa, kwa kutumia `issuer` kitambulisho cha seva ya uidhinishaji”, na
"**HAWAPASWI** kutumia tena vitambulisho vya mteja kutoka kwa seva tofauti ya uidhinishaji”
(ukurasa huohuo, Ufungamanisho wa Seva ya Uidhinishaji).

Katika [maandishi ya mawasiliano 07](transcripts/07-client-registration.md), seva ya notes
inahama kutoka Tenant 1 kwenda Tenant 2. Wateja watatu wa kompyuta wana `notes-desktop`,
ambazo zilitolewa na Tenant 1, kwa hiyo hakuna anayetuma mojawapo kwa Tenant 2:

- Mteja wa CIMD hutumia client ID yake ya HTTPS, inayofanya kazi kwenye seva yoyote ya uidhinishaji
  inayotumia CIMD. Huwasiliani kamwe na endpoint ya usajili.
- Mteja wa DCR asiyejumuisha `application_type` hukatalia, kwa sababu OIDC
  huihesabu kuwa `web` na programu ya `web` haiwezi kutumia URI ya uelekezaji upya ya loopback. Wateja wa DCR
  hao "**LAZIMA** waainishe `application_type`".
- Mteja wa DCR anayetuma `application_type: "native"` hufaulu, na huhifadhi
  client ID mpya chini ya mtoaji wa Tenant 2.

DCR haiwezi kuunda utambulisho wa huduma pia. Seva ya uidhinishaji katika
maabara hii husajili wateja wa umma pekee wenye ruhusa za `authorization_code` na
`refresh_token` , na hati ya CIMD haiwezi kujipa
`client_credentials`.

## Tuma metadata ya ombi ambayo seva inaweza kukagua

Kila ombi la MCP katika maandishi ya mawasiliano hubeba `Mcp-Method` na `Mcp-Name`
vichwa pamoja na mwili wa JSON-RPC
([HTTP Inayotiririka](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Seva ya MCP ya fixture hukagua tokeni, kisha hukataa ombi ambalo vichwa vyake
havipatani na mwili wake kwa HTTP `400` na hitilafu ya JSON-RPC `-32020`, kabla ya
kutekeleza zana yoyote. Mteja
pia hutuma toleo la itifaki na taarifa za mteja katika `_meta` kwenye kila
ombi, kwa sababu hakuna kipindi kinachozikumbuka.

## Endesha maabara

Fuata [suluhisho la Python](solution/python/README.md) ili kusanidi, kisha endesha
onyesho kutoka kwa `solution/python`:

```powershell
python -W error demo.py
```

Onyesho huendesha hali nane na kuchapisha ripoti moja ya JSON. Maandishi ya HTTP
yaliyowekwa kwenye hazina yanaonyesha maombi yaleyale kwenye mtandao:

| Maandishi ya mawasiliano | Cha kuangalia |
| --- | --- |
| [01 Uwakilishaji wa mtumiaji](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` kwenye uelekezaji upya, kuongezewa ruhusa hadi `notes:read notes:write` |
| [02 Vitambulisho vya mteja](transcripts/02-client-credentials.md) | Dai la mteja, `sub` ni sawa na `client_id`, `403 user_delegation_required` |
| [03 Uidhinishaji unaosimamiwa na kampuni](transcripts/03-enterprise-managed-authorization.md) | Ubadilishaji wa tokeni `audience`, ruzuku ya JWT bearer, ID-JAG imekataliwa na seva ya MCP |
| [04 Kiendelezi hakikutangazwa](transcripts/04-extension-not-advertised.md) | Hakuna ombi kwa IdP, njia mbadala ya mtiririko wa authorization code |
| [05 Ugunduzi wa mtoaji mwenye njia](transcripts/05-pathful-issuer-discovery.md) | Majibu mawili ya `404` kwanza, kisha metadata kwenye URL ya tatu |
| [06 Tokeni ya kuonyesha upya imekataliwa](transcripts/06-refresh-token-declined.md) | `offline_access` iliyoombwa, `notes:read` iliyoidhinishwa, kuidhinishwa upya |
| [07 Usajili wa mteja](transcripts/07-client-registration.md) | CIMD, ombi la DCR lililokataliwa, kisha `application_type` `native` |

### Matokeo yanayotarajiwa

Ripoti imefupishwa hapa: baadhi ya funguo zimeachwa, na kila thamani iliyoonyeshwa
inalingana kabisa na onyesho. Jaribio hukagua kizuizi hiki dhidi ya `demo.py`.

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

## Thibitisha tabia

Kutoka `solution/python`, endesha:

```powershell
python -W error -m pytest -q
```

Tarajia majaribio 33 kufaulu. Kila jaribio huishia kwa ukaguzi unaosoma kumbukumbu ya
maombi, kuthibitisha kila tokeni iliyotolewa au kukubaliwa, na kuikagua dhidi ya
vikomo vilivyochukuliwa kutoka kwenye usanidi: scopes ambazo kila seva ya MCP hufafanua, posho ya
kila huduma, na sera ya IdP ya kila kikundi. Tokeni ya kuonyesha upya pia hukaguliwa
dhidi ya ruhusa iliyotokana nayo. Kwa hiyo hakuna jaribio linaloweza kufaulu huku mtiririko fulani
ukipanua ufikiaji kimyakimya, na jaribio-meta huthibitisha kuwa ukaguzi hutambua kila aina ya upanuzi.

| Kigezo | Jaribio |
| --- | --- |
| Watoaji na hadhira katika mchoro wa ubadilishanaji wa ID-JAG zinalingana na tokeni halisi | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Watoaji na hadhira katika mchoro wa mkataba wa vitambulisho vya mteja zinalingana na tokeni halisi | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Jedwali la utambulisho wa huduma dhidi ya uwakilishi wa mtumiaji linalingana na data za majaribio | `test_c2_service_identity_versus_user_delegation_table` |
| Metadata ya ndani pekee, huku soketi zikiwa zimezimwa | `test_c3_all_metadata_comes_from_local_fixtures` |
| Mtoaji mwenye njia: kuingiza, kisha kuongeza, kwa mpangilio wa SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Seva ya uidhinishaji hukataa tokeni ya kuonyesha upya, na mteja huomba uidhinishaji upya kwa scopes zilezile | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Uwakilishi wa mtumiaji wenye PKCE na `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Hadhira tatu tofauti, na seva ya MCP haikubali kamwe ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Tokeni yenye hadhira isiyo sahihi inakataliwa | `test_wrong_audience_token_rejected` |
| Njia mbadala pale EMA haijatangazwa | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Vitambulisho vya mteja havitumiki | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` kutolingana hukataliwa kabla ya ombi la tokeni | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Ukaguzi wa watoaji ni tofauti | `test_three_issuer_checks_are_distinct` |
| Tokeni ya kuonyesha upya haipanui scope kamwe | `test_refresh_never_broadens_scope` |
| EMA hufanya upya kwa ID-JAG mpya, si tokeni ya kuonyesha upya | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Seva ya uidhinishaji hukataa ID-JAG zisizofaa: mtoaji `aud`, `resource`, `client_id`, `typ`, au ufunguo wa kusaini, muda wake kuisha, kutokuwa na subject, au scope inayozidi ya ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP hutekeleza sera ya kikundi na kanuni za hadhira wakati wa ubadilishanaji wa tokeni | `test_idp_enforces_policy_on_token_exchange` |
| Vitambulisho vya mteja hubaki ndani ya posho ya kila huduma | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Ncha zote mbili za tokeni hukataa mbinu nyingi za uthibitishaji wa mteja kwa HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` na `Mcp-Name` lazima zilingane na sehemu kuu ya ujumbe | `test_mcp_request_headers_must_match_body` |
| Vitambulisho vinavyohusishwa na mtoaji | `test_credentials_keyed_by_issuer_after_server_moves` |
| Mpangilio wa usajili, CIMD, na DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Watoa huduma wa MCP Python SDK hufanya kazi dhidi ya data za majaribio | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Ukaguzi hutambua upanuzi | `test_audit_detects_each_kind_of_broadening` |
| Nakala za mazungumzo na README hii zinalingana na data za majaribio | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Toleo la [TypeScript](solution/typescript/README.md) huendesha majaribio kwa kutumia ukaguzi uleule. Kutoka
Vilevile, kutoka `solution/typescript`, endesha `npm ci`, `npm run build`, na
`npm test`. Hufunika hadhira tatu, kukataliwa kwa hadhira isiyo sahihi,
njia mbadala na kushindwa kwake kwa usahihi, kutolingana kwa RFC 9207 `iss` na tokeni ya kuonyesha upya
iliyokataliwa, ugunduzi wa mtoaji mwenye njia, na vitambulisho vinavyohusishwa na mtoaji.

## Ijaribu kwa kutumia mpangaji halisi

Ili kurudia maabara dhidi ya mtoa huduma halisi wa utambulisho, kwanza kagua metadata yake iliyochapishwa.
Tafuta `authorization_grant_profiles_supported` kwenye seva ya uidhinishaji ya MCP na
kwenye IdP. Ikiwa mojawapo haipo, mtoa huduma haungi mkono EMA na `identity_chaining_requested_token_types_supported`
mteja wako anapaswa kutumia njia mbadala kama ilivyo katika nakala ya mazungumzo 04. Kisha linganisha tokeni zilizofumbuliwa
na jedwali lililo katika
Kila tokeni kwenye maabara [Kila tokeni kwenye maabara](#every-token-in-the-lab).

> [!NOTE]
> Maabara hii haijajaribiwa dhidi ya Microsoft Entra ID, Okta, au IdP nyingine yoyote
> inayopangishwa. Ikiwa mtoa huduma fulani hutoa ID-JAG, na madai gani hujumuishwa,
> **HAIJATHIBITISHWA** hapa. Somo la [Entra ID](../mcp-security-entra/README.md)
> linaonyesha usanidi unaofanya kazi wa uwakilishi wa mtumiaji kwa kutumia mpangaji halisi.

## Mambo ambayo maabara hii haithibitishi

Mambo haya hayakujumuishwa kwenye majaribio, na kila moja limewekewa alama ya **HAIJATHIBITISHWA**:

- Tabia ya watoa huduma halisi wa utambulisho, wakiwemo Microsoft Entra ID na Okta.
- Mawasiliano halisi ya mtandao na TLS. Maombi yote ni miito ya vitendaji ndani ya mchakato.
- Sehemu za maabara ya Python ambazo toleo la TypeScript halirudii, kama vile
  majaribio ya watoa huduma wa SDK na usajili wa CIMD na DCR. README yake huziorodhesha.
- Ukaguzi wa sintaksia ya Markdown na uwasilishaji wa Mermaid katika README hii.
- Ulinganifu kamili wa seva ya MCP. Seva ya data ya majaribio hujibu `tools/call` pekee.
  Kitu chake cha capabilities ni kile ambacho matokeo ya `server/discover` yangebeba,
  lakini haihudumii mbinu ya `server/discover` .
- Madai ya SAML au tokeni za kuonyesha upya za IdP kama subject ya ubadilishanaji wa tokeni.
- Usimamizi wa funguo wa uzalishaji. Data za majaribio hutengeneza funguo za muda wakati wa kuanza.

## Uhusiano wake na masomo mengine

- [Usalama wa MCP](../../02-Security/README.md) huanzisha OAuth kwa MCP na ina
  mfano wa TypeScript wa CIMD na DCR.
- [Entra ID](../mcp-security-entra/README.md) hutoa tokeni za jumla za ufikiaji za Entra
  kwa uwakilishi wa mtumiaji. Haionyeshi ubadilishanaji wa ID-JAG.
- [Onyesho la OAuth 2.0](../mcp-oauth2-demo/README.md) huendesha seva ya uidhinishaji ya Spring
  yenye `client_credentials`. Lilitangulia mkataba wa kiendelezi cha
  vitambulisho vya mteja, kama vile hadhira ya client assertion.

## Asili ya vyanzo

Imekaguliwa tarehe 2026-12-03 dhidi ya kurasa zilizochapishwa hapa chini. Viendelezi vyote viwili vya uidhinishaji
vimeorodheshwa kama **Thabiti** katika
[muhtasari wa viendelezi](https://modelcontextprotocol.io/extensions/overview).

### Vyanzo vya kikanuni

| Mada | Chanzo | Hali |
| --- | --- | --- |
| EMA: ubadilishanaji wa tokeni `audience` na `resource` (LAZIMA), hadhira ya tokeni ya ufikiaji (LAZIMA), ugunduzi kupitia `authorization_grant_profiles_supported` | [Muhtasari wa EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Vipimo vya EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) sehemu za 4, 5.1, 6 | SEP-990, Thabiti |
| Muundo wa ID-JAG, `typ` `oauth-id-jag+jwt`, hakuna tokeni ya kuonyesha upya (HAIPASWI), metadata ya IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) sehemu za 4.4.1, 4.4.3, 7 | Rasimu ya Mtandao ya IETF |
| Vitambulisho vya mteja: assertion `iss`, `sub`, na `aud` (mtoaji pekee), uwezo wa mteja katika `_meta`, tangazo la hiari la seva | [Vitambulisho vya Mteja vya OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [vipimo 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Thabiti |
| Viendelezi huwashwa kwa hiari; tumia njia mbadala au kataa visipoungwa mkono | [Muhtasari wa viendelezi](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Ya sasa |
| Mpangilio wa ugunduzi wa mtoaji mwenye njia (LAZIMA), mtoaji halisi wa metadata (LAZIMA) | [Ugunduzi wa seva ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (INAWEZA), hakuna kudhani kuwa tokeni ya kuonyesha upya ipo (HAIRUHUSIWI), haipo kwenye metadata ya rasilimali (HAIPASWI) | [Tokeni za kuonyesha upya](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Ombi la hatua ya ziada huomba muungano wa scopes | [Mtiririko wa uidhinishaji wa hatua ya ziada](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Jibu la uidhinishaji `iss` uthibitishaji (LAZIMA), hakuna usanifishaji (HAIRUHUSIWI) | [Uthibitishaji wa jibu la uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Mpangilio wa usajili (INAPASWA), `application_type` (LAZIMA), vitambulisho vinavyohusishwa na mtoaji (LAZIMA) | [Usajili wa mteja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR imeacha kutumika |
| Kuonyesha upya hakuwezi kupanua scope | [RFC 6749 sehemu ya 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL za metadata na mtoaji zinalingana | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) sehemu za 3.1 na 3.3 | RFC |
| Tokeni ya ufikiaji `typ` `at+jwt` na `iss` na `aud` ukaguzi | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) sehemu ya 4 | RFC |
| Ubadilishanaji wa tokeni, ruhusa ya JWT bearer na client assertions, PKCE, viashiria vya rasilimali, metadata ya rasilimali iliyolindwa | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Mbinu za maabara, si vipimo

- Hitilafu ya `user_delegation_required` na kanuni inayosema tokeni za huduma haziwezi
  kuita zana za mtumiaji ni sera ya seva ya maabara hii.
- Sera ya kikundi ya IdP, posho za scope kwa kila huduma, na
  uamuzi wa seva ya uidhinishaji wa kuondoa `offline_access` ni mipangilio ya data za majaribio.
- Kuomba uidhinishaji upya kwa scopes zilezile baada ya tokeni ya kuonyesha upya kukataliwa ni
  mbinu salama inayotokana na sharti la HAIRUHUSIWI lililotajwa hapo juu. Vipimo havielekezi
  mteja anachopaswa kufanya baadaye.
- Kukataa kitambulisho cha mteja kinacholingana na subject ya mtumiaji, kukataa assertions
  zilizotumika tena, na kuweka muda wa assertion kuwa sekunde 300 ni chaguo za
  kuimarisha usalama.
- `X-Fixture-User` husimama badala ya kipindi cha kivinjari. Seva halisi za uidhinishaji
  hutumia vidakuzi na ukurasa wa kuingia.

Rudi kwenye [Mada za kina](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Kes selle loa väljastas ja kellele see on mõeldud?

> See õppetund keskendub [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Iga pääsutõend vastab kahele küsimusele: kes selle väljastas ja kellele see on mõeldud. Selles
laboris katsetad kõrvuti kolme viisi MCP-serveri jaoks pääsutõendi hankimiseks
kohalike näidisandmete põhjal. Seejärel vaatad iga pääsutõendi väljastajat (`iss`), subjekti
(`sub`)ja sihtrühma (`aud`)ning jälgid, kuidas serverid tõrjuvad tagasi pääsutõendid, mis vastavad kummalegi küsimusele
valesti.

Kujutle büroohoonet. A **külastaja märk** on kasutaja volitus: vastuvõtt
väljastab selle ühele külalisele, ühele korrusele, pärast külalise sisselogimist. A **kohaletoimetamise
sõidukimärk** on kliendi mandaadid: see lubab sõiduki sisse, kuid selle taga pole ühtegi inimest,
seega ei saa see avada kellegi kontoriust. Töötaja **töötajamärgi** väljastab peakontor. See on ettevõtte hallatav autoriseerimine
(Enterprise-Managed Authorization) (EMA): peakontor kinnitab
töötaja isikut ja kohalik vastuvõtt vahetab selle kirja korrusemärgi vastu. Keegi
ei kasuta peakontori kirja otse ukse avamiseks.

Labor käsitleb kaht stabiilset autoriseerimislaiendust, üht muudatust selles, kuidas kliendid
metaandmeid leiavad, ning kontrolle, mis takistavad pääsutõendite väärkasutamist:

- [Ettevõtte hallatav autoriseerimine](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabiilne)
- [OAuthi kliendi mandaadid](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabiilne)
- [Autoriseerimisserveri tuvastamine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  teega väljastajate jaoks (SEP-2351)
- [Värskendustõendid](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  mida autoriseerimisserver võib keelduda väljastamast (SEP-2207)
- Autoriseerimisvastuse väljastaja kontrollid
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))ja kliendi
  mandaadid, mida hoitakse väljastaja kaupa

> [!IMPORTANT]
> Kõik siin on õppeotstarbelised näidisandmed. Identiteedipakkuja, autoriseerimisserverid
> ja MCP-serverid on Pythoni objektid, mis allkirjastavad tõendeid ühekordseks kasutuseks loodud
> ES256 võtmetega ja fikseeritud kellaga. Päringud ei lahku protsessist. Ära kopeeri näidisandmeid
> tootmiskeskkonda. Kasuta selle asemel oma identiteedipakkujat ja MCP SDK-d.

## Õpieesmärgid

- Joonista kolm voogu: kasutaja volitamine autoriseerimiskoodi ja PKCE-ga,
  masinalt masinale (M2M) kliendi mandaatide laiendusega ning EMA
  identiteedikinnituse vahetamine pääsutõendi vastu.
- Nimeta igas voo etapis iga tõendi väljastaja, subjekt ja sihtrühm ning
  selgita, miks ID-tokenil, ID-JAG-il ja pääsutõendil on kolm
  eri sihtrühma.
- Võrdle teenuse identiteeti ettevõtte
  identiteedipakkuja kaudu volitatud kasutajaga (IdP).
- Tuvasta, kui autoriseerimisserver laiendust ei reklaami, ja vali
  tagavaraks põhivoog või lõpeta toiming korrektselt.
- Koosta teega väljastaja metaandmete URL-id MCP nõutud järjestuses.
- Käsitle olukorda, kus autoriseerimisserver keeldub värskendustõendi väljastamisest,
  küsimata suuremat juurdepääsu.
- Erista kolme väljastaja kontrolli: metaandmete väljastaja, autoriseerimisvastuse
  väljastaja ja pääsutõendi väljastaja.
- Seo kliendi mandaadid autoriseerimisserveri väljastajaga ning registreeri need
  soovitatud järjestuses.

## Eeldused

Loe OAuthi jaotisi dokumendist [MCP turvalisus](../../02-Security/README.md).
[Entra ID õppetund](../mcp-security-entra/README.md) ja
[OAuth 2.0 demo](../mcp-oauth2-demo/README.md) tutvustavad päris rentnikku ja Springi
autoriseerimisserverit. See labor ei vaja kumbagi.

| Keel | Käituskeskkond | Fikseeritud SDK | Juhised |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythoni lahendus](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Puudub; TypeScript `6.0.3` ehitamiseks | [TypeScripti lahendus](solution/typescript/README.md) |
| HTTP | Mis tahes Markdowni vaatur | Puudub | [Transkriptsioonid](#run-the-lab) |

Pilveressursse, kontosid ega võrguühendust pole vaja. TypeScripti
teisendus rakendab põhilepingut samade kohalike väljastajatega. See ei korda
kõiki Pythoni teste; vaata selle README-faili.

Arvesta 60–90 minutiga.

## Tutvu osapooltega

| Osapool | Identifikaator | Roll |
| --- | --- | --- |
| Ettevõtte IdP | `https://idp.example.com` | Autendib kasutajad ning väljastab ID-tokeneid ja ID-JAG-e |
| MCP autoriseerimisserver, rentnik 1 | `https://auth.example.com/tenant1` | Väljastab pääsutõendeid mõlema MCP-serveri jaoks. Selle väljastaja sisaldab teed. |
| MCP autoriseerimisserver, rentnik 2 | `https://auth.example.com/tenant2` | Kasutatakse ainult siis, kui märkmete server teisaldatakse |
| MCP-server A | `https://mcp.example.com/notes` | Märkmete tööriistad: `list_my_notes`, `create_note`, `index_stats` |
| MCP-server B | `https://mcp.example.com/reports` | Aruannete tööriist: `nightly_summary` |
| Kasutajad | `00u-alice` (finantsosakond), `00u-bob` (müügiosakond) | Ettevõtte eeskirjad lubavad finantsosakonnal lugeda ja kirjutada, müügiosakonnal ainult lugeda |

Kliendid on `notes-desktop` (töölauarakendus, kuhu kasutaja sisse logib),
`notes-agent` (tehisintellekti agent, kelle eest ettevõtte IdP kinnitab)ning kaks teenust
ilma kasutajata: `notes-indexer` ja `nightly-report-bot`.

## Kolm viisi pääsutõendi hankimiseks

### Kasutaja volitamine autoriseerimiskoodi ja PKCE-ga

See on MCP põhivoog. Alice kasutab töölauarakendust. Rakendus suunab tema brauseri
PKCE väljakutsega MCP autoriseerimisserverisse
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) ja `resource`
parameetriga ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) mis nimetab
MCP-serveri. Tagastatav pääsutõend käib Alice'i kohta ja on mõeldud just sellele
serverile.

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

Kui `create_note` tagastab `403 insufficient_scope`, käivitab rakendus
[juurdepääsu suurendamise voo](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ning küsib korraga nii varem küsitud kui ka väljakutses
nimetatud õigusi (SEP-2350). Vaata [transkriptsiooni 01](transcripts/01-user-delegation.md).

### Masinalt masinale kliendi mandaatide laiendusega

Öisel ajastatud tööl pole kasutajat. See tõendab oma identiteeti allkirjastatud kliendi
kinnitusega ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ja kasutab
seda `client_credentials` grant'i. Brauserit ega nõusoleku kuva pole.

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

Vaata [transkriptsiooni 02](transcripts/02-client-credentials.md). See näitab ka
`notes-indexer`, teist teenust, mis autendib end kliendisaladusega.

### Ettevõtte hallatav autoriseerimine

Alice logis juba oma ettevõtte IdP kaudu tehisintellekti agenti sisse, seega on agendil
tema ID-token. Agent palub IdP-l vahetada selle ID-tõendi
identiteedikinnituse JWT autoriseerimisgrant'i (ID-JAG-i) vastu tokenivahetusega
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Seejärel esitab ta
ID-JAG-i MCP autoriseerimisserverile JWT kandja grant'iga. Alice ei näe
nõusoleku kuva ning IdP eeskirjad määravad, mida agent teha võib.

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

Vaata [transkriptsiooni 03](transcripts/03-enterprise-managed-authorization.md). Selle
viimane päring saadab ID-JAG-i otse MCP-serverile, mis lükkab selle tagasi.

## Loe iga tõendi väljastajat ja sihtrühma

### ID-JAG-i vahetuse väljastajad ja sihtrühmad

Kolm tõendit, kaks väljastajat, kolm sihtrühma. Iga tõend kehtib ainult
järgmises hüppes. Sildid on näidisandmete tegelikud väiteväärtused ning test
võrdleb neid edastatavate tõenditega.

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

- ID-tokeni **sihtrühm**'on SSO klient (`notes-agent-sso`). See tõendab, et
  Alice logis agenti sisse. Mujal pole sellest kasu.
- ID-JAG-i **sihtrühm**'on MCP autoriseerimisserveri väljastaja. EMA
  spetsifikatsioon ütleb, et tokenivahetuse `audience` "**PEAB** olema ressursi autoriseerimisserveri
  identifikaator ja `resource`, kui see on määratud,
  "**PEAB** olema MCP-serveri ressursiidentifikaator
  ([EMA jaotis 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Pääsutõendi **sihtrühm**'on MCP-server. Autoriseerimisserver
  "**PEAB**" piirama selle MCP-serveriga, mis on tuvastatud ID-JAG-is oleva `resource` väitega
  " (EMA jaotis 5.1).

MCP-server aktsepteerib ainult oma `at+jwt` autoriseerimisserveri
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) tõendeid, mille sihtrühmaks on server ise. Seetõttu ei aktsepteeri see kunagi
ID-JAG-i, kuigi Alice on mõlema subjekti.
ID-JAG-i vahetuse väljastajad ja sihtrühmad kliendi mandaatide lepingu puhul

### M2M-is väljastab klient oma kinnituse ja kasutajat pole üldse.

Kliendi mandaatide laiendus ütleb, et kinnituse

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

ja `iss` on `sub` kliendi ID ning selle
on autoriseerimisserveri väljastaja identifikaator "ainukese väärtusena", mitte `aud` tokeni lõpp-punkti URL
OAuthi kliendi mandaadid
([Näidisandmed lükkavad tagasi tokeni lõpp-punktile adresseeritud kinnituse ning](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
lükatakse tagasi ka taasesitatud kinnitus.
Kõik labori tõendid

### Tõend

| Väljastaja | Subjekt (`iss`) | Sihtrühm (`sub`) | Tegutseb kelle nimel (`aud`) | Kontrollija | Kasutaja volituse pääsutõend |
| --- | --- | --- | --- | --- | --- |
| Alice, kasutades | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | MCP-server A `notes-desktop` | Kliendi kinnitus |
| Mitte keegi. See tõendab kliendi identiteeti. | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | MCP autoriseerimisserver | Kliendi mandaatide pääsutõend |
| Teenuse enda nimel | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | MCP-server B | ID-token |
| Alice, agenti sisse logides | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Agent | ID-JAG |
| Alice, kasutades | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | MCP autoriseerimisserver `notes-agent` | EMA pääsutõend |
| Alice, kasutades | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | MCP-server A `notes-agent` | Serveri B jaoks mõeldud tõend lükatakse serveris A tagasi. Samuti lükatakse tagasi tõend, mille sihtrühmas on mõlemad |

serverid, rentniku 2 tõend, juurväljastajat nimetav tõend
ning aegunud tõend. Igaüks neist saab
`https://auth.example.com`Teenuse identiteet ja kasutaja volitamine
`401 invalid_token`.

## Mõlemad laiendused jätavad brauseri vahele, mistõttu on neid lihtne segi ajada. Erinevus seisneb selles,

kelle kohta tõend käib. Siin kasutab
kliendi mandaate ja `notes-indexer` kasutab EMA-t sama märkmete serveri jaoks.
`notes-agent` Küsimus

| Kliendi mandaadid | teenuse identiteet (Ettevõtte hallatav autoriseerimine) | kasutaja volitamine (Laiendus) |
| --- | --- | --- |
| Stabiilne | `io.modelcontextprotocol/oauth-client-credentials` (Stabiilne) | `io.modelcontextprotocol/enterprise-managed-authorization` (Kes selle käivitab) |
| Ajastatud töö, ilma kasutajata | Alice tehisintellekti agendi kaudu, kuhu ta on sisse loginud | Kes helistaja eest kinnitab |
| Klient ise, saladuse või allkirjastatud kinnitusega | Ettevõtte IdP Alice'i kohta käiva ID-JAG-iga | Grant MCP autoriseerimisserveris |
| Brauseri ümbersuunamine | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Puudub | Puudub. Agent ei külasta kunagi MCP autoriseerimisserveri autoriseerimise lõpp-punkti. | Pääsutõend |
| , klient `sub` | `notes-indexer`, kasutaja | `00u-alice`Pääsutõend |
| Pääsutõend `client_id` | `notes-indexer` | `notes-agent` |
| Kes piirab skoobid `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Autoriseerimisserveri poolt sellele kliendile lubatu | IdP eeskirjad kasutaja rühma jaoks, seejärel autoriseerimisserver (`notes:read`) | tegutseb kasutaja nimel |
| `list_my_notes` (200, tegutsedes nimel) | 403 `user_delegation_required` | 200, tegutsedes nimel `00u-alice` |
| `index_stats` (teenuse tööriist) | 200, kasutajata: teenus tegutseb iseenda nimel | 200, tegutsedes `00u-alice` |
| Värskendustõend | Puudub. Taotle uus tõend samade mandaatidega. | Puudub. Hangi IdP-lt uus ID-JAG. |

Kliendi mandaatidega väljastatud tõendi `sub` väärtus on `client_id`. Märkmeserver
käsitleb seda kui „kasutajat pole“ ja keeldub tööriistadest, mis tegutsevad kellegi nimel. See on serveri
poliitika selles õppelaboris, mitte laienduse reegel. Server otsustab, milliseid
tööriistu teenus võib kasutada. Ära lase kasutaja omaga juhuslikult kokku langeval kliendi ID-l tegutseda selle kasutaja
nimel; selle labori autoriseerimisserver keeldub sellist klienti
registreerimast.

EMA puhul toimib poliitika samamoodi. Bob töötab müügis, seega annab IdP talle
`notes:read` ainult lugemisõiguse. Kui `create_note` taotleb `notes:write`, suurendab agent õigusi,
kuid IdP lubab endiselt ainult lugemist ja agent peatub teatega
`403 insufficient_scope` selle asemel, et uuesti proovida.

## Lepi laienduse kasutamises kokku ja kasuta selle puudumisel varuvarianti

Laiendused on valikulised: „Laiendused on valikulised ega ole vaikimisi kunagi aktiivsed“
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Kumbki pool annab teada, mida ta toetab:

- Klient lisab laienduse iga päringu
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`päisesse. Seda
  näitavad jäljed iga `tools/call`.
- EMA jaoks kontrollib klient MCP autoriseerimisserveri metaandmetest, kas olemas on
  `urn:ietf:params:oauth:grant-profile:id-jag` kirje
  `authorization_grant_profiles_supported` (EMA jaotises 6), ning IdP
  metaandmetest, kas olemas on `urn:ietf:params:oauth:token-type:id-jag` kirje
  `identity_chaining_requested_token_types_supported`.
- Kliendi mandaatide puhul loetleb autoriseerimisserver `client_credentials`
  kirje `grant_types_supported`. MCP server võib laienduse reklaamida ka oma
  võimekustes, mida laiendus nimetab valikuliseks, kuid `server/discover` soovitatavaks
  .

Kui üks pool laiendust ei toeta, „peab seda toetav pool
kas jätkama põhikirjelduses määratletud käitumisega või kohustusliku laienduse korral päringu sobiva veaga tagasi lükkama“
Sobiv tagasivõtmine
([Labor katsetab mõlemat tulemust:](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Olukord

| Kliendi käitumine | Juurdepääsu tulemus | Autoriseerimisserver ei reklaami ID-JAG-profiili ja agendil on varuvariant |
| --- | --- | --- |
| Kasutab põhikirjelduses määratletud autoriseerimiskoodi voogu. See ei pöördu kunagi IdP poole. | Sama | mida ta oleks taotlenud `notes:read` Sama, kuid agent nõuab EMA-t |
| Teatab veast | enne mis tahes tõendipäringu saatmist `ExtensionUnavailable` Mitte midagi | Autoriseerimisserver ei toeta |
| Teatab veast `client_credentials` | . Mandaate ei saadeta. `ExtensionUnavailable`Mitte midagi | MCP server ei reklaami kliendi mandaatide laiendust |
| Toimib siiski: otsuse teeb autoriseerimisserveri metaandmestik | ainult | `reports:read` Varuvariandi kasutamine ei tähenda kunagi millegi enama küsimist. Varuvarianti kasutav klient taotleb |

MCP serveri nimetatud õigusi, mitte midagi, mida laiendus lubada võinuks. Vaata
jälge 04
[Leia rajaga väljaandja metaandmed](transcripts/04-extension-not-advertised.md).

## Rentniku 1 väljaandjal on rada:

. Selle lisamiseks URL-i on kaks `https://auth.example.com/tenant1`võimalust:
Raja vahele lisamine `/.well-known/` paigutab tuntud nime hosti ja raja vahele.

- **Raja järele lisamine** lisab tuntud nime raja järele.
- **Rajakomponentidega väljaandja URL-ide puhul „peavad kliendid** MUST

proovima lõpp-punkte järgmises **prioriteetsuse järjekorras“** Autoriseerimisserveri leidmine
SEP-2351
([OAuth 2.0 autoriseerimisserveri metaandmed raja vahele lisamisega:](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
OpenID Connecti avastamine raja vahele lisamisega:):

1. OpenID Connecti avastamine raja järele lisamisega:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Radata väljaandja, näiteks IdP, puhul proovib klient
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. ja seejärel
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

juurutasemel.
`/.well-known/oauth-authorization-server` Testseade võib esitada rentniku 1 metaandmed kõigil kolmel URL-il. Samuti
`/.well-known/openid-configuration` esitab see hosti juures asuvas juurkaustas peibutise, mis nimetab väljaandjaks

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

ja pakub
õigust. Klient peatub esimesel `https://auth.example.com`
tulemusel ega `notes:admin` taotle kunagi juur-URL-i ning keeldub igast dokumendist, mille `200`pole täpselt sama kui
otsitud väljaandja. Spetsifikatsioon ütleb, et kui väljaandjad erinevad, siis `issuer` „klient
MUST NOT
kasutada metaandmeid“. MCP Pythoni SDK koostab sama **loendi ja test võrdleb neid kahte. Vaata** jälge 05
, kus kaks esimest
[URL-i tagastavad](transcripts/05-pathful-issuer-discovery.md)Ära looda värskendustõendile
Reeglid `404`.

## värskendustõendite kohta

SEP-2207 [annavad klientidele loa, mitte lubaduse. Klient](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(MAY) lisada "**parameetrile** kirje
`offline_access` , kui autoriseerimisserver loetleb selle `scope` metaandmetes
ning see `scopes_supported`MUST NOT "**eeldada, et värskendustõendeid** väljastatakse; autoriseerimisserveril säilib otsustusõigus“. MCP serverid
SHOULD NOT "**loetleda**" kaitstud ressursi metaandmetes.
`offline_access` Rentnik 1 loetleb

ja `offline_access` loa, kuid selles `refresh_token` stsenaariumis keeldub värskendustõendit väljastamast. See annab
ning jätab väljastamata `notes:read` Klient ei proovi uuesti lisanduvate õigustega ega saada värskenduspäringut, mille jaoks tal tõendit pole. Kui juurdepääsutõend aegub, autoriseerib klient end uuesti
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

täpselt samade õigustega, mida ta algselt taotles. Vaata
jälge 06
Kaks seotud reeglit kehtivad kõikjal selles laboris:
[Värskendamine ei laienda kunagi õiguste ulatust. Värskenduspäring, milles küsitakse rohkem kui](transcripts/06-refresh-token-declined.md).

algses loas antud, saab

- RFC 6749 jaotis 6
  värskendustõendit ei saa kasutada teise ressursi jaoks ning iga pööratud värskendustõendit saab kasutada ühe korra. Rohkemate õiguste saamiseks tuleb alati kasutajalt uuesti küsida. `invalid_scope`
  ([EMA juurdepääsutõenditega ei kaasne värskendustõendit. Autoriseerimisserver](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  „SHOULD NOT väljastada ID-JAG-i jaoks värskendustõendit“ ja klient hangib juurdepääsutõendi aegumisel uue
  ID-JAG-i jaotis 4.4.3
- Kontrolli kolme eri väljaandjat
  „Väljaandjat“ kontrollitakse kolmes eri kohas ning iga kontroll peatab eri
  rünnaku:
  ([Kontroll](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Võrdle

Vastu
Reegel

| Sobimatu väärtuse korral | Metaandmete väljaandja | metaandmete dokumendis | väljaandjaga, mille põhjal URL koostati | RFC 8414 jaotis 3.3 |
| --- | --- | --- | --- | --- |
| Ära kasuta metaandmeid | `issuer` Autoriseerimisvastuse väljaandja | rakendusse tagasi suunamisel | [väljaandjaga, kelle juurde kasutaja suunati](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | RFC 9207 jaotis 2.4 |
| Ära lunasta koodi ega kuva viga | `iss` Juurdepääsutõendi väljaandja | tõendis oleva väitega | [MCP serveri enda autoriseerimisserveriga](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | RFC 9068 jaotis 4 |
| Teine kontroll peatab segiajamisrünnaku, mille korral pahatahtlik autoriseerimisserver | `iss` meelitab sinu rakendust saatma sellele teise serveri koodi. MCP kliendid | MUST | [rakendama enne autoriseerimiskoodi saatmist RFC 9207 jaotise 2.4 valideerimist](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

mis tahes tõendipunkti“ ning võrdlema lihtsa stringivõrdlusega, ilma tõstutundlikkuse muutmise või lõpus oleva kaldkriipsu normaliseerimiseta
Autoriseerimisvastuse valideerimine "**vastuses olemas**
Kliendi tegevus
Olemas
Võrdle registreeritud väljaandjaga
([Puudub](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` Lükka vastus tagasi | olemas või puudub |
| --- | --- | --- |
| `true` | Olemas | Võrdle registreeritud väljaandjaga |
| `true` | olemas või puudub | Puudub |
| `false` Jätka | Labori testid kontrollivad tabeli iga rida MCP Pythoni SDK vastu | ning veenduvad, et mittevastavuse korral peatatakse |
| `false` klient enne mis tahes tõendipäringut. TypeScripti näidis | MCP turvalisuse | jaotises sisaldab samu |

kontrolle kohas
`validate_authorization_response_iss`„väljaandja mittevastavus peab peatama töö enne tõendivahetust“.
Tõendi subjekt ei ütle, kes selle väljastas. Nii ID-JAG kui ka juurdepääsu
[tõend käivad](../../02-Security/samples/cimd-dcr-auth/README.md) kohta. Kontrolli alati
ja
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
ning usalda ainult enda seadistatud väljaandjaid.

> [!WARNING]
> Registreeru iga autoriseerimisserveri juures vaid korra
> Kõiki valikuid toetavad kliendid `00u-alice`SHOULD `iss`, `aud`registreeruma selles järjekorras `typ`
> Kliendi registreerimine

## Selle autoriseerimisserveri jaoks eelregistreeritud kliendiandmed.

Kliendi ID metaandmete dokument "**CIMD**" , kui autoriseerimisserver on seadistanud
([dünaamilise kliendiregistreerimise](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. DCR
2. , mis on iganenud ja mida säilitatakse (tagasiühilduvuse tagamiseks.)Küsi kasutajalt.
   `client_id_metadata_document_supported`.
3. Mandaadid kuuluvad neid väljastanud autoriseerimisserverile. Kliendid (MUST)siduma need mandaadid konkreetse autoriseerimisserveriga,
   mis need väljastas, kasutades võtmena autoriseerimisserveri
4. identifikaatorit“, ning

MUST NOT
"**kasutama uuesti teise autoriseerimisserveri mandaate“** sama leht, autoriseerimisserveriga sidumine
Jäljes `issuer` 07
"**, liigub märkmeserver rentnikult 1 rentnikule 2. Kolmel töölauakliendil on** rentniku 1 väljastatud mandaadid, seega ei saada neist ükski neid rentnikule 2:
(CIMD klient kasutab oma HTTPS-kliendi ID-d, mis töötab iga CIMD-d toetava autoriseerimisserveri juures. See ei kutsu kunagi registreerimise lõpp-punkti.).

DCR klient, mis jätab välja [lükatakse tagasi, sest OIDC](transcripts/07-client-registration.md)käsitleb seda kui
ning `notes-desktop`,
rakendus ei saa kasutada loopback-suunamise URI-t. DCR

- kliendid
  MUST
- määrama sobiva `application_type` DCR klient, mis saadab
  registreeritakse edukalt ja talletab `web` uue kliendi ID rentniku 2 väljaandja alla. `web` DCR ei saa luua ka teenuseidentiteeti. Selle labori autoriseerimisserver
  registreerib ainult avalikke kliente, kellel on "**ja** õigused, ning CIMD dokument ei saa endale määrata `application_type`".
- Saada päringu metaandmed, mida server saab kontrollida `application_type: "native"` Iga MCP päring jälgedes sisaldab päiseid
  ja

koos JSON-RPC sisuga
Voogedastusega HTTP `authorization_code` Testseadme MCP server kontrollib tõendit ja lükkab seejärel tagasi päringu, mille päised
`refresh_token` ei ühti sisuga; vastuseks on HTTP
`client_credentials`.

## ja JSON-RPC viga

, enne kui see `Mcp-Method` käivitab ühegi tööriista. Klient `Mcp-Name`
saadab igas päringus päistes ka protokolli versiooni ja kliendi teabe,
([sest ükski seanss neid ei säilita.](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Käivita labor
Järgi `400` Pythoni lahendust `-32020`seadistamiseks ja käivita seejärel
demo käsuga
Demo käivitab kaheksa stsenaariumi ja väljastab ühe JSON-aruande. Lisatud HTTP `_meta` jäljed näitavad samu päringuid juhtmes:
Jälg

## Mida jälgida

01 Kasutaja nimel tegutsemine [PKCE,](solution/python/README.md) suunamisel, õiguste laiendamine kuni
02 Kliendi mandaadid `solution/python`:

```powershell
python -W error demo.py
```

Kliendi kinnitus,
võrdub

| 03 Ettevõtte hallatav autoriseerimine | Tõendivahetus |
| --- | --- |
| [, JWT kandjaõiguse andmine, MCP server lükkab ID-JAG-i tagasi](transcripts/01-user-delegation.md) | 04 Laiendust pole reklaamitud `resource`, `iss` IdP päringut pole; tagasivõtmine autoriseerimiskoodi voogu `notes:read notes:write` |
| [05 Rajaga väljaandja avastamine](transcripts/02-client-credentials.md) | Kaks `sub` vastust, seejärel metaandmed kolmandal URL-il `client_id`, `403 user_delegation_required` |
| [06 Kasutaja nimel tegutsemine](transcripts/03-enterprise-managed-authorization.md) | 07 Kliendi mandaadid `audience`08 Ettevõtte hallatav autoriseerimine |
| [09 Laiendust pole reklaamitud](transcripts/04-extension-not-advertised.md) | 10 Rajaga väljaandja avastamine |
| [11 Värskendustõendit pole](transcripts/05-pathful-issuer-discovery.md) | 12 Väljaandja valideerimine `404` 13 Kliendi registreerimine |
| [06 Värskendusluba lükati tagasi](transcripts/06-refresh-token-declined.md) | `offline_access` taotletud, `notes:read` antud, uuesti autoriseerimine |
| [07 Kliendi registreerimine](transcripts/07-client-registration.md) | CIMD, tagasilükatud DCR-päring, seejärel `application_type` `native` |

### Oodatav väljund

Aruanne on siin lühendatud: mõned võtmed on välja jäetud ja kõik kuvatud väärtused
vastavad täpselt demole. Test võrdleb seda plokki `demo.py`.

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

## Käitumise kontrollimine

Käivita `solution/python`, käivita:

```powershell
python -W error -m pytest -q
```

Oodata on 33 edukat testi. Iga testi lõpus tehakse audit, mis loeb päringute
logi, kontrollib kõiki väljastatud või aktsepteeritud tokeneid ning võrdleb neid
konfiguratsioonis määratud piirangutega: iga MCP-serveri määratletud ulatustega, iga
teenuse lubatud ulatustega ja iga rühma IdP-poliitikaga. Värskendust kontrollitakse samuti
selle loa alusel, millest see pärineb. Seega ei saa ükski test läbida nii, et mõni voog vaikselt
juurdepääsu laiendab, ning metatest tõestab, et audit tuvastab igasuguse laiendamise.

| Kriteerium | Test |
| --- | --- |
| ID-JAG-i vahetusskeemi väljastajad ja sihtrühmad vastavad tegelikele tokenitele | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Kliendi mandaatide lepinguskeemi väljastajad ja sihtrühmad vastavad tegelikele tokenitele | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Teenuse identiteedi ja kasutaja delegeerimise tabel vastab testandmetele | `test_c2_service_identity_versus_user_delegation_table` |
| Ainult kohalikud metaandmed, soklid on keelatud | `test_c3_all_metadata_comes_from_local_fixtures` |
| Teerajaga väljastaja: lisamine ja seejärel ühendamine SEP-2351 järjekorras | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Autoriseerimisserver lükkab värskendusloa tagasi ja klient autoriseerib end uuesti samade ulatustega | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Kasutaja delegeerimine PKCE-ga ja `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Kolm eri sihtrühma ning MCP-server ei aktsepteeri kunagi ID-JAG-i | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Vale sihtrühmaga token lükatakse tagasi | `test_wrong_audience_token_rejected` |
| Varulahendus, kui EMA-st pole teada antud | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Kliendi mandaate ei toetata | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` sobimatus lükatakse tagasi enne tokenipäringut | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Kolm väljastaja kontrolli on eraldiseisvad | `test_three_issuer_checks_are_distinct` |
| Värskendamine ei laienda kunagi ulatust | `test_refresh_never_broadens_scope` |
| EMA uuendab uue ID-JAG-iga, mitte värskendusloaga | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Autoriseerimisserver lükkab tagasi vigased ID-JAG-id: vale `aud`, `resource`, `client_id`, `typ`, allkirjastamisvõti, aegunud, subjekt puudub või ulatus ületab ID-JAG-i | `test_as_rejects_id_jag_claim_violations` |
| IdP rakendab tokenivahetusel rühmapoliitikat ja sihtrühma reegleid | `test_idp_enforces_policy_on_token_exchange` |
| Kliendi mandaadid jäävad iga teenuse lubatud ulatuse piiresse | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Mõlemad tokeni lõpp-punktid lükkavad mitu kliendi autentimismeetodit tagasi HTTP 400-ga `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` ja `Mcp-Name` peavad vastama sisule | `test_mcp_request_headers_must_match_body` |
| Väljastaja järgi võtmega seotud mandaadid | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registreerimise järjekord, CIMD ja DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Pythoni SDK pakkujad töötavad testandmetega | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Audit tuvastab ulatuse laiendamise | `test_audit_detects_each_kind_of_broadening` |
| Transkriptsioonid ja see README vastavad testandmetele | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

TypeScripti [port](solution/typescript/README.md) käivitab teste, kasutades
sama auditit. Käivita `solution/typescript`, käivita `npm ci`, `npm run build`ja
`npm test`. Need katavad kolm sihtrühma, vale sihtrühmaga tokeni tagasilükkamise,
varulahenduse ja selle korrektse nurjumise, RFC 9207 `iss` sobimatuse, tagasilükatud
värskendusloa, teerajaga avastamise ja väljastaja järgi võtmega seotud mandaadid.

## Proovi päris rentnikuga

Labori kordamiseks päris identiteedipakkuja abil kontrolli esmalt selle avaldatud
metaandmeid. Otsi järgmist: `authorization_grant_profiles_supported` MCP
autoriseerimisserverist ja `identity_chaining_requested_token_types_supported`
IdP-st. Kui kumbki puudub, ei toeta pakkuja EMA-t ning sinu
klient peaks kasutama transkriptsioonis 04 näidatud varulahendust. Seejärel võrdle dekodeeritud tokeneid
tabeliga jaotises [Kõik laboris kasutatavad tokenid](#every-token-in-the-lab).

> [!NOTE]
> Seda laborit pole katsetatud Microsoft Entra ID, Okta ega ühegi muu
> majutatud IdP-ga. Kas konkreetne pakkuja väljastab ID-JAG-e ja milliste väidetega, on
> **KONTROLLIMATA** siin. Õppetund [Entra ID kohta](../mcp-security-entra/README.md)
> näitab toimivat kasutaja delegeerimise seadistust päris rentnikuga.

## Mida see labor ei kontrolli

Need jäävad testide ulatusest välja ja igaühe juures on märgitud **KONTROLLIMATA**:

- Päris identiteedipakkujate, sealhulgas Microsoft Entra ID ja Okta käitumine.
- Päris võrgusuhtlus ja TLS. Kõik päringud on samas protsessis tehtavad funktsioonikutsed.
- Pythoni labori osad, mida TypeScripti port ei korda, näiteks
  SDK pakkuja testid ning CIMD ja DCR registreerimine. Need on loetletud selle README-s.
- Selle README Markdowni lintimine ja Mermaid-diagrammide renderdamine.
- MCP-serveri täielik vastavus nõuetele. Testserver vastab `tools/call` ainult.
  Selle võimekuse objekt on selline, mida kannaks `server/discover` tulemus,
  kuid see ei paku `server/discover` meetodit.
- SAML-i väited ega IdP värskendustokenid tokenivahetuse subjektina.
- Tootmiskeskkonna võtmehaldus. Testandmed loovad käivitamisel ühekordselt kasutatavad võtmed.

## Seos teiste õppetundidega

- [MCP turve](../../02-Security/README.md) tutvustab MCP OAuthi ning sisaldab
  TypeScripti CIMD ja DCR näidet.
- [Entra ID](../mcp-security-entra/README.md) väljastab kasutaja delegeerimiseks üldotstarbelisi Entra juurdepääsutokeneid.
  See ei näita ID-JAG-i vahetust.
- [OAuth 2.0 demo](../mcp-oauth2-demo/README.md) käivitab Springi autoriseerimis-
  serveri, millel on `client_credentials`. See on varasem kui kliendi mandaatide
  laienduse leping, näiteks kliendi väite sihtrühma nõue.

## Allikate päritolu

Kontrollitud 2026-12-03 allpool loetletud avaldatud lehtede põhjal. Mõlemad autoriseerimise
laiendused on märgitud kui **stabiilsed** jaotises
[Laienduste ülevaade](https://modelcontextprotocol.io/extensions/overview).

### Normatiivsed allikad

| Teema | Allikas | Olek |
| --- | --- | --- |
| EMA: tokenivahetus `audience` ja `resource` (PEAB), juurdepääsutokeni sihtrühm (PEAB), avastamine `authorization_grant_profiles_supported` | [EMA ülevaade](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA spetsifikatsioon 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) jaotised 4, 5.1, 6 | SEP-990, stabiilne |
| ID-JAG-i vorming, `typ` `oauth-id-jag+jwt`, värskendustoken puudub (EI PEAKS), IdP metaandmed | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) jaotised 4.4.1, 4.4.3, 7 | IETF-i Interneti-mustand |
| Kliendi mandaadid: väide `iss`, `sub`ja `aud` (ainult väljastaja), kliendi võimekus dokumendis `_meta`, serveri valikuline teadaanne | [OAuthi kliendi mandaatide](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [spetsifikatsioon 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabiilne |
| Laienduste kasutamine on vabatahtlik; toe puudumisel kasuta varulahendust või lükka päring tagasi | [Laienduste ülevaade](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Kehtiv |
| Teerajaga väljastaja avastamise järjekord (PEAB), metaandmete täpne väljastaja (PEAB) | [Autoriseerimisserveri avastamine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (VÕIB), värskendustokenit ei eeldata (EI TOHI), ressursi metaandmetes puudub (EI PEAKS) | [Värskendustokenid](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Eskalatsioonitaotlus küsib ulatuste ühendit | [Eskalatsiooni autoriseerimisvoog](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Autoriseerimisvastuse `iss` valideerimine (PEAB), normaliseerimine puudub (EI TOHI) | [Autoriseerimisvastuse valideerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registreerimise järjekord (PEAKS), `application_type` (PEAB), mandaadid on väljastaja järgi võtmega seotud (PEAB) | [Kliendi registreerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR on aegunud |
| Värskendamine ei saa ulatust laiendada | [RFC 6749 jaotis 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metaandmete URL-id ja väljastaja peavad kattuma | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) jaotised 3.1 ja 3.3 | RFC |
| Juurdepääsutokeni `typ` `at+jwt` ja `iss` ja `aud` kontrollid | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) jaotis 4 | RFC |
| Tokenivahetus, JWT kandja luba ja kliendi väited, PKCE, ressursiindikaatorid, kaitstud ressursi metaandmed | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Labori praktika, mitte spetsifikatsioon

- Viga `user_delegation_required` ja reegel, mille järgi teenusetokenid ei saa
  kasutaja tööriistu käivitada, on selle labori serveripoliitika.
- IdP rühmapoliitika, teenusepõhised ulatusepiirangud ja
  autoriseerimisserveri valik jätta `offline_access` väljastamata on testandmete seaded.
- Pärast värskendusloa tagasilükkamist samade ulatustega uuesti autoriseerimine on ohutu
  praktika, mis tuleneb eeltoodud nõudest EI TOHI. Spetsifikatsioon ei
  kirjuta ette, mida klient järgmisena teeb.
- Kasutaja subjektiga kattuva kliendi ID tagasilükkamine, korduskasutatud
  väidete tagasilükkamine ja väite eluea piiramine 300 sekundiga on turvalisuse tugevdamise
  valikud.
- `X-Fixture-User` tähistab brauseriseanssi. Päris autoriseerimisserverid
  kasutavad küpsiseid ja sisselogimislehte.

Tagasi jaotise [Täpsemad teemad](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
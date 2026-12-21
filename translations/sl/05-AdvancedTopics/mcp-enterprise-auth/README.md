# Kdo je izdal ta žeton in komu je namenjen?

> Ta lekcija obravnava [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vsak dostopni žeton odgovarja na dve vprašanji: kdo ga je izdal in komu je namenjen. V
tem laboratoriju vzporedno preizkusite tri načine pridobivanja žetona za strežnik MCP
z lokalnimi testnimi podatki. Nato preverite izdajatelja vsakega žetona (`iss`), zadevo
(`sub`), občinstvo (`aud`), in opazujete, kako strežniki zavračajo žetone, ki
napačno odgovorijo na katero koli od teh vprašanj.

Predstavljajte si poslovno stavbo. A **izkaznica za obiskovalce** pomeni delegiranje uporabnika: na recepciji jo
natisnejo za enega gosta, za eno nadstropje, potem ko se gost prijavi. A **dostavno
dovolilnico za vozilo** pomeni poverilnice odjemalca: vozilu omogoči vstop, vendar za njim ne stoji nobena oseba,
zato z njo ni mogoče odpreti nobene pisarne. A **službeno izkaznico** ki jo izda centrala
je avtorizacija, ki jo upravlja podjetje (EMA): centrala jamči za
zaposlenega, lokalna recepcija pa to pismo zamenja za dovolilnico za nadstropje. Nihče
ne uporablja pisma centrale za neposredno odpiranje vrat.

Laboratorij obravnava dve stabilni razširitvi avtorizacije, eno spremembo načina, kako odjemalci
najdejo metapodatke, in preverjanja, ki preprečujejo zlorabo žetonov:

- [Avtorizacija, ki jo upravlja podjetje](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabilno)
- [Poverilnice odjemalca OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabilno)
- [Odkrivanje avtorizacijskega strežnika](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  za izdajatelje s potjo (SEP-2351)
- [Žetoni za osvežitev](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ki jih avtorizacijski strežnik lahko zavrne izdati (SEP-2207)
- Preverjanja izdajatelja v avtorizacijskem odzivu
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), in poverilnice odjemalca
  shranjene za vsakega izdajatelja

> [!IMPORTANT]
> Vse tukaj je učni primer. Ponudnik identitete, avtorizacijski
> strežniki in strežniki MCP so objekti Python, ki podpisujejo žetone z začasnimi
> ključi ES256 in fiksno uro. Zahteve nikoli ne zapustijo procesa. Primerov ne kopirajte
> v produkcijo. Namesto tega uporabite svojega ponudnika identitete in SDK MCP.

## Cilji učenja

- Narišite tri poteke: delegiranje uporabnika s kodo za avtorizacijo in PKCE,
  komunikacijo med računalniki (M2M) z razširitvijo poverilnic odjemalca ter
  izmenjavo trditve o identiteti za dostopni žeton.
- Navedite izdajatelja, zadevo in občinstvo vsakega žetona v vsakem poteku ter
  pojasnite, zakaj imajo žeton ID, ID-JAG in dostopni žeton tri
  različna občinstva.
- Primerjajte identiteto storitve z uporabnikom, ki ga delegira ponudnik identitete
  podjetja (IdP).
- Ugotovite, kdaj avtorizacijski strežnik ne oglašuje razširitve, in preidite
  na osnovni potek ali varno odpovejte.
- Sestavite URL-je metapodatkov za izdajatelja s potjo v vrstnem redu, ki ga zahteva MCP.
- Obravnavajte avtorizacijski strežnik, ki zavrne izdajo žetona za osvežitev,
  ne da bi zahtevali širši dostop.
- Razlikujte tri preverjanja izdajatelja: izdajatelja metapodatkov, izdajatelja v avtorizacijskem odzivu
  in izdajatelja dostopnega žetona.
- Poverilnice odjemalca hranite ločeno za vsakega izdajatelja avtorizacijskega strežnika in jih registrirajte v
  priporočenem vrstnem redu.

## Predpogoji

Preberite razdelke o OAuth v [Varnosti MCP](../../02-Security/README.md). Lekcija o
[Entra ID](../mcp-security-entra/README.md) in
[predstavitveni primer OAuth 2.0](../mcp-oauth2-demo/README.md) prikazujeta pravega najemnika in avtorizacijski strežnik Spring
. Ta laboratorij ne potrebuje ne enega ne drugega.

| Jezik | Okolje izvajanja | Zaklenjena različica SDK-ja | Navodila |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rešitev za Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Brez; TypeScript `6.0.3` za gradnjo | [Rešitev za TypeScript](solution/typescript/README.md) |
| HTTP | Poljuben pregledovalnik Markdown | Brez | [Prepisi](#run-the-lab) |

Ne potrebujete virov v oblaku, računov ali dostopa do omrežja. Vrata TypeScript
izvajajo osnovno pogodbo z istimi lokalnimi izdajatelji. Ne ponavljajo
vseh testov Python; glejte README.

Načrtujte 60 do 90 minut.

## Spoznajte udeležence

| Udeleženec | Identifikator | Vloga |
| --- | --- | --- |
| IdP podjetja | `https://idp.example.com` | Prijavlja uporabnike in izdaja žetone ID in ID-JAG |
| Avtorizacijski strežnik MCP, najemnik 1 | `https://auth.example.com/tenant1` | Izdaja dostopne žetone za oba strežnika MCP. Njegov izdajatelj ima pot. |
| Avtorizacijski strežnik MCP, najemnik 2 | `https://auth.example.com/tenant2` | Uporablja se samo, ko se strežnik za zapiske premakne |
| Strežnik MCP A | `https://mcp.example.com/notes` | Orodja za zapiske: `list_my_notes`, `create_note`, `index_stats` |
| Strežnik MCP B | `https://mcp.example.com/reports` | Orodje za poročila: `nightly_summary` |
| Uporabniki | `00u-alice` (finance), `00u-bob` (sales) | Pravilnik podjetja skupini finance omogoča branje in pisanje, skupini sales pa samo branje |

Odjemalci so `notes-desktop` (namizna aplikacija, v katero se prijavi uporabnik),
`notes-agent` (agent z umetno inteligenco, za katerega jamči IdP podjetja), in dve storitvi
brez uporabnika: `notes-indexer` in `nightly-report-bot`.

## Trije načini pridobivanja dostopnega žetona

### Delegiranje uporabnika s kodo za avtorizacijo in PKCE

To je osnovni potek MCP. Alice uporablja namizno aplikacijo. Aplikacija usmeri njen brskalnik
na avtorizacijski strežnik MCP z izzivom PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) in `resource`
parametrom ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ki poimenuje
strežnik MCP. Vrnjeni dostopni žeton se nanaša na Alice in je namenjen temu enemu
strežniku.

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

Ko `create_note` vrne `403 insufficient_scope`, aplikacija izvede
[potek nadgradnje](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
in zahteva združitev tega, kar je zahtevala prej, in tega, kar izziv
poimenuje (SEP-2350). Glejte [prepis 01](transcripts/01-user-delegation.md).

### Komunikacija med računalniki z razširitvijo poverilnic odjemalca

Nočno opravilo nima uporabnika. Svojo identiteto dokazuje s podpisano trditvijo odjemalca
trditvijo ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) in uporabi
odobritev `client_credentials` . Ni brskalnika in ni zaslona za soglasje.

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

Glejte [prepis 02](transcripts/02-client-credentials.md). Prikazan je tudi
`notes-indexer`, druga storitev, ki se avtenticira z geslom odjemalca.

### Avtorizacija, ki jo upravlja podjetje

Alice se je že prijavila v agenta z umetno inteligenco prek IdP svojega podjetja, zato agent
ima njen žeton ID. Agent prosi IdP, naj ta žeton ID zamenja za
odobritev JWT s trditvijo o identiteti (ID-JAG) z izmenjavo žetonov
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Nato predloži
ID-JAG avtorizacijskemu strežniku MCP z odobritvijo nosilca JWT. Alice ne vidi
zaslona za soglasje, pravilnik IdP pa določa, kaj agent sme početi.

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

Glejte [prepis 03](transcripts/03-enterprise-managed-authorization.md). Njegova
zadnja zahteva pošlje ID-JAG neposredno strežniku MCP, ki ga zavrne.

## Preberite izdajatelja in občinstvo vsakega žetona

### Izdajatelji in občinstva pri izmenjavi ID-JAG

Trije žetoni, dva izdajatelja, tri občinstva. Vsak žeton velja samo za
naslednji korak. Oznake so dejanske vrednosti zahtevkov iz testnega okolja, test pa
jih primerja z žetoni v prenosu.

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

- Žeton **ID**'ima za občinstvo odjemalca SSO (`notes-agent-sso`). Dokazuje, da se je
  Alice prijavila v agenta. Drugje ni uporaben.
- Žeton **ID-JAG**'ima za občinstvo izdajatelja avtorizacijskega strežnika MCP. Specifikacija EMA
  določa, da mora biti pri izmenjavi žetonov vrednost `audience` "**MUST** identifikator izdajatelja
  Resource Authorization Server«, in vrednost `resource`, če je nastavljena,
  "**MUST** identifikator vira strežnika MCP«
  ([razdelek 4 EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Dostopni **žeton**'ima za občinstvo strežnik MCP. Avtorizacijski strežnik
  "**MUST**" ga mora omejiti »na strežnik MCP, določen z zahtevkom `resource` aud
  v ID-JAG« (razdelek 5.1 EMA).

Strežnik MCP sprejema samo `at+jwt` žetone
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) svojega
avtorizacijskega strežnika, pri čemer je sam občinstvo. Zato nikoli ne sprejme
ID-JAG, čeprav je Alice zadeva obeh.

### Izdajatelji in občinstva v pogodbi poverilnic odjemalca

Pri M2M odjemalec izda lastno trditev in nikjer ni uporabnika.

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

Razširitev poverilnic odjemalca določa, da sta zadeva trditve `iss` in `sub` občinstvo
ID odjemalca, njen izdajatelj `aud` pa je identifikator izdajatelja avtorizacijskega strežnika »kot
edina vrednost«, ne URL končne točke žetonov
([Poverilnice odjemalca OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Testno okolje zavrne trditev, naslovljeno na končno točko žetonov, in
zavrne ponovno predloženo trditev.

### Vsak žeton v laboratoriju

| Žeton | Izdajatelj (`iss`) | Zadeva (`sub`) | Občinstvo (`aud`) | Deluje v imenu | Preverja ga |
| --- | --- | --- | --- | --- | --- |
| Dostopni žeton za delegiranje uporabnika | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice prek `notes-desktop` | strežnika MCP A |
| Trditev odjemalca | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Nihče. Dokazuje identiteto odjemalca. | Avtorizacijski strežnik MCP |
| Dostopni žeton poverilnic odjemalca | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Storitev sama | Strežnik MCP B |
| Žeton ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, ki se prijavlja v agenta | Agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice prek `notes-agent` | avtorizacijskega strežnika MCP |
| Dostopni žeton EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice prek `notes-agent` | strežnika MCP A |

Žeton za strežnik B je zavrnjen pri strežniku A, prav tako pa tudi žeton z obema
strežnikoma v občinstvu, žeton iz najemnika 2, žeton z imenom korenskega izdajatelja
`https://auth.example.com`, in potekel žeton. Vsak prejme
`401 invalid_token`.

## Identiteta storitve ali delegiranje uporabnika

Obe razširitvi zaobideta brskalnik, zato ju je lahko zamenjati. Razlika je v tem,
na koga se žeton nanaša. Tukaj `notes-indexer` uporablja poverilnice odjemalca, medtem ko
`notes-agent` uporablja EMA na istem strežniku za zapiske.

| Vprašanje | Poverilnice odjemalca (identiteta storitve) | Avtorizacija, ki jo upravlja podjetje (delegiranje uporabnika) |
| --- | --- | --- |
| Razširitev | `io.modelcontextprotocol/oauth-client-credentials` (Stabilno) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabilno) |
| Kdo jo začne | Načrtovano opravilo, brez prisotnega uporabnika | Alice prek agenta z umetno inteligenco, v katerega se je prijavila |
| Kdo jamči za klicatelja | Sam odjemalec z geslom ali podpisano trditvijo | IdP podjetja s trditvijo ID-JAG o Alice |
| Odobritev pri avtorizacijskem strežniku MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Preusmeritev brskalnika | Nobena | Nobena. Agent nikoli ne obišče končne točke za avtorizacijo avtorizacijskega strežnika MCP. |
| Dostopni žeton `sub` | `notes-indexer`, odjemalec | `00u-alice`, uporabnik |
| Dostopni žeton `client_id` | `notes-indexer` | `notes-agent` |
| Dostopni žeton `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Kdo omeji obsege | Dovoljenje avtorizacijskega strežnika za tega odjemalca (`notes:read`) | Pravilnik IdP za uporabnikovo skupino, nato avtorizacijski strežnik |
| `list_my_notes` (deluje v imenu uporabnika) | 403 `user_delegation_required` | 200, deluje v imenu `00u-alice` |
| `index_stats` (orodje storitve) | 200, brez uporabnika: storitev deluje sama zase | 200, ki deluje v imenu `00u-alice` |
| Osvežitveni žeton | Nič. Zahtevajte nov žeton z istimi poverilnicami. | Nič. Pridobite nov ID-JAG od IdP-ja. |

Žeton s poverilnicami odjemalca ima `sub` enako `client_id`. Strežnik z beležkami
to obravnava kot »brez uporabnika« in zavrne orodja, ki delujejo v njegovem imenu. To je strežniški
pravilnik v tem laboratoriju, ne pravilo razširitve. Vaš strežnik določa, katera
orodja lahko uporablja storitev. Nikoli ne dovolite, da bi ID odjemalca, ki po naključju ustreza uporabnikovemu
subject, deloval kot ta uporabnik; avtorizacijski strežnik v tem laboratoriju takšnega odjemalca
ne dovoli registrirati.

Pravilnik deluje enako tudi prek EMA. Bob je v prodaji, zato mu IdP da samo
`notes:read` branje. Ko `create_note` zahteva `notes:write`, agent poskusi
znova, vendar IdP še vedno dovoljuje samo branje, zato agent prekine z
`403 insufficient_scope` namesto da bi poskusil znova.

## Dogovorite se o razširitvi in uporabite nadomestno možnost, če je ni

Razširitve so neobvezne: »Razširitve so neobvezne in privzeto nikoli niso aktivne«
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Vsaka stran navede, kaj podpira:

- Odjemalec navede razširitev v polju
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`.
  transkripti kažejo, da je navedena v vsaki `tools/call`.
- Za EMA odjemalec v metapodatkih avtorizacijskega strežnika MCP preveri
  `urn:ietf:params:oauth:grant-profile:id-jag` v
  `authorization_grant_profiles_supported` (razdelku 6 EMA), v IdP-jevih metapodatkih pa
  za `urn:ietf:params:oauth:token-type:id-jag` v
  `identity_chaining_requested_token_types_supported`.
- Za poverilnice odjemalca avtorizacijski strežnik navede `client_credentials`
  v `grant_types_supported`. Strežnik MCP lahko razširitev oglašuje tudi v svojih
  zmožnostih `server/discover` , kar razširitev označuje kot neobvezno, vendar
  priporočeno.

Kadar ena stran ne podpira razširitve, »mora stran, ki jo podpira,
bodisi uporabiti nadomestno vedenje osnovnega protokola bodisi zavrniti zahtevo z
ustrezno napako, če je razširitev obvezna«
([Postopno omejevanje funkcionalnosti](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratorij preizkuša oba izida:

| Primer | Kaj stori odjemalec | Dodeljen dostop |
| --- | --- | --- |
| Avtorizacijski strežnik ne oglašuje profila ID-JAG, agent pa ima nadomestno možnost | Uporabi osnovni tok avtorizacijske kode. Nikoli ne pokliče IdP-ja. | Enako `notes:read` bi zahteval |
| Enako, vendar agent zahteva EMA | Sproži `ExtensionUnavailable` pred pošiljanjem katere koli zahteve za žeton | Nič |
| Avtorizacijski strežnik ne podpira `client_credentials` | Sproži `ExtensionUnavailable`. Poverilnice niso poslane. | Nič |
| Strežnik MCP ne oglašuje razširitve poverilnic odjemalca | Še vedno deluje: odločilni so metapodatki avtorizacijskega strežnika | `reports:read` samo za branje |

Uporaba nadomestne možnosti nikoli ne pomeni, da zahtevate več. Nadomestni odjemalec zahteva
obsege, ki jih je navedel strežnik MCP, ne pa česar koli, kar bi morda dovolila razširitev. Glejte
[transkript 04](transcripts/04-extension-not-advertised.md).

## Poiščite metapodatke izdajatelja s potjo

Izdajatelj najemnika 1 ima pot: `https://auth.example.com/tenant1`. Obstajata dva
načina za umestitev `/.well-known/` imena v tak URL:

- **Vstavitev poti** umesti znano ime med gostitelja in pot.
- **Dodajanje na konec poti** doda znano ime za potjo.

Za URL-je izdajateljev s komponentami poti »morajo odjemalci **POSKUSITI** končne točke v naslednjem
vrstnem redu prednosti«
([Odkrivanje avtorizacijskega strežnika](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metapodatki avtorizacijskega strežnika OAuth 2.0 z vstavljeno potjo:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Odkrivanje OpenID Connect z vstavljeno potjo:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Odkrivanje OpenID Connect z dodano potjo:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Za izdajatelja brez poti, kot je IdP, odjemalec poskusi
`/.well-known/oauth-authorization-server` in nato
`/.well-known/openid-configuration` v korenski poti.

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

Testno okolje lahko metapodatke najemnika 1 ponudi na katerem koli od treh URL-jev. Na korenskem URL-ju gostitelja ponuja tudi zavajajoč dokument, ki navaja izdajatelja
in ponuja `https://auth.example.com`
obseg. Odjemalec se ustavi pri prvi `notes:admin` najdeni možnosti `200`, nikoli ne
zahteva korenskega URL-ja in zavrne vsak dokument, katerega `issuer` ni povsem enak
izdajatelju, ki ga je poiskal. Specifikacija določa, da se ob neujemajočih se izdajateljih
»odjemalec **NE SME** uporabiti metapodatkov«. SDK MCP za Python sestavi enak
seznam, test pa primerja oba. Glejte
[transkript 05](transcripts/05-pathful-issuer-discovery.md), kjer prva dva
URL-ja vrneta `404`.

## Ne računajte na osvežitveni žeton

Pravila za [osvežitvene žetone](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) odjemalcem dajejo dovoljenje, ne pa obljube. Odjemalec "**LAHKO** doda
`offline_access` v parameter `scope` parameter«, kadar ga avtorizacijski strežnik navede
v svojih metapodatkih `scopes_supported`, vendar "**NE SME** predpostavljati, da bodo osvežitveni žetoni
izdani; AS o tem odloča po lastni presoji«. Strežniki MCP "**NAJ NE**" navajajo
`offline_access` v metapodatkih zaščitenega vira.

Najemnik 1 navaja `offline_access` in dovoljenje `refresh_token` grant, vendar v tem
scenariju se odloči, da ga ne bo izdal. Dodeli `notes:read` in zavrže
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

Odjemalec ne poskusi znova z dodatnimi obsegi in ne pošlje zahteve za osvežitev, za katero nima žetona.
Ko dostopni žeton poteče, se znova avtorizira
točno z obsegi, ki jih je zahteval prvič. Glejte
[transkript 06](transcripts/06-refresh-token-declined.md).

V celotnem laboratoriju veljata še dve povezani pravili:

- Osvežitev nikoli ne razširi obsega. Zahteva za osvežitev, ki zahteva več kot
  prvotno odobritev, prejme napako `invalid_scope`
  ([RFC 6749, razdelek 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  osvežitvenega žetona ni mogoče prenesti na drug vir, vsak zamenjani osvežitveni
  žeton pa je mogoče uporabiti samo enkrat. Večji obseg vedno zahteva ponovno prošnjo uporabniku.
- Dostopni žetoni EMA nimajo osvežitvenega žetona. Avtorizacijski strežnik
  »NAJ NE vrne osvežitvenega žetona« za ID-JAG, odjemalec pa ob poteku dostopnega žetona pridobi nov
  ID-JAG
  ([ID-JAG, razdelek 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Preverite tri različne izdajatelje

»Izdajatelj« se pojavi v treh ločenih preverjanjih, od katerih vsako preprečuje drugačen
napad:

| Preverjanje | Primerjava | S čim se primerja | Pravilo | Ob neujemanjih |
| --- | --- | --- | --- | --- |
| Izdajatelj metapodatkov | `issuer` v dokumentu z metapodatki | Izdajatelj, iz katerega ste sestavili URL | [RFC 8414, razdelek 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Ne uporabite metapodatkov |
| Izdajatelj avtorizacijskega odgovora | `iss` v preusmeritvi nazaj v vašo aplikacijo | Izdajatelj, h kateremu ste poslali uporabnika | [RFC 9207, razdelek 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Ne unovčite kode in ne prikažite napake |
| Izdajatelj dostopnega žetona | `iss` trditev v žetonu | Lastni avtorizacijski strežnik strežnika MCP | [RFC 9068, razdelek 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Drugo preverjanje preprečuje napad z zamenjavo, pri katerem zlonamerni avtorizacijski strežnik
pretenta vašo aplikacijo, da mu pošlje kodo drugega strežnika. Odjemalci MCP "**MORAJO**
uporabiti preverjanje iz razdelka 2.4 RFC 9207, preden pošljejo
avtorizacijsko kodo kateri koli končni točki za žetone«, primerjavo pa opravijo z navadno
primerjavo nizov, brez pretvorbe velikosti črk ali normalizacije končne poševnice
([Preverjanje avtorizacijskega odgovora](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` v odgovoru | Dejanje odjemalca |
| --- | --- | --- |
| `true` | Prisoten | Primerjaj z zabeleženim izdajateljem |
| `true` | Manjka | Zavrni odgovor |
| `false` ali manjka | Prisoten | Primerjaj z zabeleženim izdajateljem |
| `false` ali manjka | Manjka | Nadaljuj |

Testi v laboratoriju preverijo vsako vrstico te tabele v primerjavi z
`validate_authorization_response_iss`SDK-jem MCP za Python
. Preverijo tudi, da neujemanje ustavi
[Varnost MCP](../../02-Security/samples/cimd-dcr-auth/README.md) vsebuje enaka
preverjanja v
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
»neujemanje izdajatelja mora ustaviti postopek pred izmenjavo žetonov«.

> [!WARNING]
> Zadeva žetona ne pove, kdo ga je izdal. ID-JAG in dostopni žeton se oba nanašata na
> uporabnika `00u-alice`. Vedno preverite `iss`, `aud`izdajatelja `typ`
> in zadevo skupaj ter zaupajte samo izdajateljem, ki ste jih konfigurirali.

## Registrirajte se enkrat za vsak avtorizacijski strežnik

Odjemalci, ki podpirajo vse možnosti, "**NAJ**" se registrirajo v tem vrstnem redu
([Registracija odjemalca](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Vnaprej registrirani podatki o odjemalcu za ta avtorizacijski strežnik.
2. Dokument metapodatkov odjemalca (CIMD), kadar avtorizacijski strežnik nastavi
   `client_id_metadata_document_supported`.
3. Dinamična registracija odjemalca (DCR), ki je opuščena in ohranjena zaradi
   združljivosti s starejšimi različicami.
4. Vprašajte uporabnika.

Poverilnice pripadajo avtorizacijskemu strežniku, ki jih je izdal. Odjemalci
"**MORAJO** te poverilnice povezati z določenim avtorizacijskim strežnikom, ki jih je
izdal, in jih shraniti pod identifikatorjem avtorizacijskega strežnika,« ter `issuer` jih tako ločiti
"**NE SMEJO** ponovno uporabiti poverilnic odjemalca drugega avtorizacijskega strežnika«
(ista stran, »Povezava z avtorizacijskim strežnikom«).

V [transkriptu 07](transcripts/07-client-registration.md), strežnik z beležkami
preide z najemnika 1 na najemnika 2. Trije namizni odjemalci imajo `notes-desktop`,
poverilnice, ki jih je izdal najemnik 1, zato jih nobeden ne pošlje najemniku 2:

- Odjemalec CIMD uporabi svoj ID odjemalca HTTPS, ki deluje pri katerem koli avtorizacijskem
  strežniku, ki podpira CIMD. Nikoli ne pokliče končne točke za registracijo.
- Odjemalec DCR, ki izpusti `application_type` , je zavrnjen, ker ga OIDC
  obravnava kot `web` in aplikacija `web` ne more uporabiti URI-ja za preusmeritev prek povratne zanke. Odjemalci DCR
  morajo "**MORATI** navesti ustrezen URI za preusmeritev `application_type`".
- Odjemalec DCR, ki pošlje `application_type: "native"` , uspešno opravi registracijo in shrani
  novi ID odjemalca pod izdajateljem najemnika 2.

Tudi z DCR ni mogoče ustvariti identitete storitve. Avtorizacijski strežnik v tem
laboratoriju registrira samo javne odjemalce z dovoljenji `authorization_code` in
`refresh_token` , dokument CIMD pa si sam ne more podeliti
`client_credentials`.

## Pošljite metapodatke zahteve, ki jih strežnik lahko preveri

Vsaka zahteva MCP v transkriptih vsebuje glavi `Mcp-Method` in `Mcp-Name`
poleg telesa JSON-RPC
([HTTP s pretakanjem](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Testni strežnik MCP preveri žeton, nato pa zavrne zahtevo, katere glave
se ne ujemajo s telesom, z odgovorom HTTP `400` in napako JSON-RPC `-32020`, še preden
zažene katero koli orodje. Odjemalec
v vsaki zahtevi pošlje tudi svojo različico protokola in podatke o odjemalcu v `_meta` glavah
, ker si jih nobena seja ne zapomni.

## Zaženite laboratorij

Upoštevajte navodila za [rešitev v Pythonu](solution/python/README.md) za nastavitev, nato zaženite
predstavitev z ukazom `solution/python`:

```powershell
python -W error demo.py
```

Predstavitev izvede osem scenarijev in izpiše eno poročilo JSON. Shranjeni transkripti HTTP prikazujejo enake zahteve na žici:
shranjeni transkripti HTTP prikazujejo enake zahteve, poslane po omrežju:

| Transkript | Kaj opazovati |
| --- | --- |
| [01 Delegiranje uporabnika](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` v preusmeritvi, prehod na višjo raven do `notes:read notes:write` |
| [02 Poverilnice odjemalca](transcripts/02-client-credentials.md) | Trditev odjemalca, `sub` je enako `client_id`, `403 user_delegation_required` |
| [03 Avtorizacija, upravljana v podjetju](transcripts/03-enterprise-managed-authorization.md) | Izmenjava žetonov `audience`, dodelitev JWT bearer, ID-JAG zavrne strežnik MCP |
| [04 Razširitev ni oglaševana](transcripts/04-extension-not-advertised.md) | Brez zahteve IdP-ju, nadomestni tok avtorizacijske kode |
| [05 Odkrivanje izdajatelja s potjo](transcripts/05-pathful-issuer-discovery.md) | Dva `404` odgovora, nato metapodatki na tretjem URL-ju |
| [06 Zavrnjeni žeton za osvežitev](transcripts/06-refresh-token-declined.md) | `offline_access` zahtevani, `notes:read` odobreni, ponovna avtorizacija |
| [07 Registracija odjemalca](transcripts/07-client-registration.md) | CIMD, zavrnjena zahteva DCR, nato `application_type` `native` |

### Pričakovani rezultat

Poročilo je tukaj skrajšano: nekateri ključi so izpuščeni, vsaka prikazana vrednost pa
se natančno ujema z demonstracijo. Preizkus preveri ta blok glede na `demo.py`.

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

## Preverjanje delovanja

V `solution/python`, zaženite:

```powershell
python -W error -m pytest -q
```

Pričakujte 33 uspešnih preizkusov. Vsak preizkus se konča z revizijo, ki prebere dnevnik
zahtev, preveri vsak izdani ali sprejeti žeton in ga primerja z
omejitvami iz konfiguracije: obsegi, ki jih določa vsak strežnik MCP, dovoljenji posameznih
storitev in pravilnikom IdP za posamezne skupine. Preveri se tudi, ali osvežitev ustreza
dodelitvi, iz katere izhaja. Tako noben preizkus ne more uspeti, če kateri koli tok potiho
razširi dostop, metapreizkus pa dokazuje, da revizija zazna vsako vrsto razširitve.

| Merilo | Preizkus |
| --- | --- |
| Izdajatelji in ciljne skupine v diagramu izmenjave ID-JAG se ujemajo z dejanskimi žetoni | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Izdajatelji in ciljne skupine v pogodbenem diagramu poverilnic odjemalca se ujemajo z dejanskimi žetoni | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabela identitete storitve in delegiranja uporabnika se ujema s testnimi podatki | `test_c2_service_identity_versus_user_delegation_table` |
| Samo lokalni metapodatki, vtičnice so onemogočene | `test_c3_all_metadata_comes_from_local_fixtures` |
| Izdajatelj s potjo: vstavljanje in nato dodajanje po vrstnem redu SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Avtorizacijski strežnik zavrne žeton za osvežitev, odjemalec pa se znova avtorizira z enakimi obsegi | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegiranje uporabnika s PKCE in `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tri različne ciljne skupine; strežnik MCP nikoli ne sprejme ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Žeton z napačno ciljno skupino je zavrnjen | `test_wrong_audience_token_rejected` |
| Rezervna možnost, kadar EMA ni oglaševan | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Poverilnice odjemalca niso podprte | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` neujemanje je zavrnjeno pred zahtevo za žeton | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Tri preverjanja izdajatelja so različna | `test_three_issuer_checks_are_distinct` |
| Osvežitev nikoli ne razširi obsega | `test_refresh_never_broadens_scope` |
| EMA obnovi z novim ID-JAG, ne pa z žetonom za osvežitev | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Avtorizacijski strežnik zavrne neveljavne ID-JAG: napačen `aud`, `resource`, `client_id`, `typ`, podpisni ključ, potek veljavnosti, manjkajoči subjekt ali obseg, ki presega ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP pri izmenjavi žetonov uveljavi pravilnik skupin in pravila za ciljne skupine | `test_idp_enforces_policy_on_token_exchange` |
| Poverilnice odjemalca ostanejo znotraj dovoljenj posamezne storitve | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Obe končni točki za žetone zavrneta več načinov preverjanja pristnosti odjemalca s HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` in `Mcp-Name` se mora ujemati s telesom | `test_mcp_request_headers_must_match_body` |
| Poverilnice, razvrščene po izdajatelju | `test_credentials_keyed_by_issuer_after_server_moves` |
| Vrstni red registracije, CIMD in DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Ponudniki SDK-ja MCP za Python delujejo s testnimi podatki | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Revizija zazna razširitev | `test_audit_detects_each_kind_of_broadening` |
| Prepis in ta README se ujemata s testnimi podatki | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Vrata [TypeScript](solution/typescript/README.md) izvajajo preizkuse z
enako revizijo. V `solution/typescript`, zaženite `npm ci`, `npm run build`, in
`npm test`. Pokrivajo tri ciljne skupine, zavrnitev napačne ciljne skupine,
rezervno možnost in njeno pravilno neuspešno delovanje, `iss` neujemanje RFC 9207, zavrnjeni
žeton za osvežitev, odkrivanje izdajatelja s potjo in poverilnice, razvrščene po izdajatelju.

## Preizkusite ga z dejanskim najemnikom

Če želite laboratorijsko vajo ponoviti z dejanskim ponudnikom identitete, najprej preverite njegove objavljene
metapodatke. Poiščite `authorization_grant_profiles_supported` na strežniku za avtorizacijo MCP in
pri IdP. Če katerega od teh podatkov ni, ponudnik ne podpira EMA, zato bi se moral vaš `identity_chaining_requested_token_types_supported`
odjemalec vrniti na rezervno možnost, kot v prepisu 04. Nato primerjajte dekodirane žetone
s tabelo v
Vsak žeton v laboratorijski vaji [V tej laboratorijski vaji ni bilo preizkusa z Microsoft Entra ID, Okta ali katerim koli drugim](#every-token-in-the-lab).

> [!NOTE]
> gostovanim IdP. Ali določen ponudnik izdaja ID-JAG in katere zahtevke vključuje, je
> tukaj
> **NEPREVERJENO** . V [lekciji o Entra ID](../mcp-security-entra/README.md)
> je prikazana delujoča nastavitev delegiranja uporabnika z dejanskim najemnikom.

## Česa ta laboratorijska vaja ne preverja

Te stvari niso bile preizkušene, vsaka pa je označena kot **NEPREVERJENO**:

- Delovanje dejanskih ponudnikov identitete, vključno z Microsoft Entra ID in Okta.
- Dejansko omrežno delovanje in TLS. Vse zahteve so klici funkcij znotraj procesa.
- Deli laboratorijske vaje za Python, ki jih vrata TypeScript ne ponavljajo, na primer
  preizkusi ponudnikov SDK-ja ter registracija CIMD in DCR. Navedeni so v njenem README-ju.
- Preverjanje sloga Markdowna in izris Mermaid v tem README-ju.
- Polna skladnost strežnika MCP. Strežnik s testnimi podatki odgovarja `tools/call` samo.
  Njegov predmet capabilities je tisti, ki bi ga vseboval rezultat `server/discover` , vendar ne ponuja metode
  . `server/discover` Afirmacije SAML ali žetoni IdP za osvežitev kot subjekt izmenjave žetonov.
- Upravljanje produkcijskih ključev. Testni podatki ob zagonu ustvarijo začasne ključe.
- Kako je to povezano z drugimi lekcijami

## Varnost MCP

- [predstavlja OAuth za MCP in vsebuje](../../02-Security/README.md) primer CIMD in DCR za TypeScript.
  Entra ID
- [izdaja splošne dostopne žetone Entra](../mcp-security-entra/README.md) za delegiranje uporabnika. Ne prikazuje izmenjave ID-JAG.
  Demonstracija OAuth 2.0
- [zažene avtorizacijski strežnik Spring](../mcp-oauth2-demo/README.md) z
  . Predhaja pogodbi razširitve `client_credentials`poverilnic odjemalca, na primer ciljni skupini trditve odjemalca.
  Izvor in preverjanje virov

## Preverjeno 2026-12-03 glede na spodaj navedene objavljene strani. Obe avtorizacijski

razširitvi sta navedeni kot
stabilni **v** pregledu razširitev
[.](https://modelcontextprotocol.io/extensions/overview).

### Normativni viri

| Tema | Vir | Stanje |
| --- | --- | --- |
| EMA: izmenjava žetonov `audience` in `resource` (MORA), ciljna skupina dostopnega žetona (MORA), odkrivanje prek `authorization_grant_profiles_supported` | [Pregled EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Specifikacija EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) razdelki 4, 5.1, 6 | SEP-990, stabilno |
| Oblika ID-JAG, `typ` `oauth-id-jag+jwt`, brez žetona za osvežitev (NE BI SMEL), metapodatki IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) razdelki 4.4.1, 4.4.3, 7 | osnutek IETF |
| Poverilnice odjemalca: trditev `iss`, `sub`, in `aud` (samo izdajatelj), zmogljivost odjemalca v `_meta`, neobvezno oglaševanje strežnika | [Poverilnice odjemalca OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specifikacija 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabilno |
| Razširitve so neobvezne; pri nepodprti razširitvi uporabite rezervno možnost ali zahtevo zavrnite | [Pregled razširitev](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Trenutno |
| Vrstni red odkrivanja izdajatelja s potjo (MORA), natančen izdajatelj metapodatkov (MORA) | [Odkrivanje avtorizacijskega strežnika](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (LAHKO), brez predpostavke o žetonu za osvežitev (NE SME), ne v metapodatkih vira (NE BI SMEL) | [Žetoni za osvežitev](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Postopek za zvišanje ravni zahteva unijo obsegov | [Tok avtorizacije za zvišanje ravni](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Preverjanje `iss` avtorizacijskega odgovora (MORA), brez normalizacije (NE SME) | [Preverjanje avtorizacijskega odgovora](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Vrstni red registracije (BI MORAL), `application_type` (MORA), poverilnice, razvrščene po izdajatelju (MORA) | [Registracija odjemalca](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR je opuščen |
| Osvežitev ne more razširiti obsega | [RFC 6749, razdelek 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL-ji metapodatkov in ujemanje izdajatelja | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) razdelka 3.1 in 3.3 | RFC |
| Dostopni žeton `typ` `at+jwt` in `iss` in `aud` preverjanja | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) razdelek 4 | RFC |
| Izmenjava žetonov, podelitev JWT bearer in trditve odjemalca, PKCE, kazalniki virov, metapodatki zaščitenih virov | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Praksa laboratorijske vaje, ne specifikacija

- Napaka `user_delegation_required` in pravilo, da žetoni storitev ne morejo
  klicati uporabniških orodij, sta pravilnika strežnika v tej laboratorijski vaji.
- Pravilnik skupin IdP, dovoljenja za obsege posameznih storitev in
  odločitev avtorizacijskega strežnika, da izpusti `offline_access` so nastavitve testnih podatkov.
- Ponovna avtorizacija z enakimi obsegi po zavrnitvi žetona za osvežitev je varna
  praksa, ki izhaja iz zgornje zahteve NE SME. Specifikacija ne določa, kaj naj odjemalec
  stori nato.
- Zavrnitev ID-ja odjemalca, ki se ujema s subjektom uporabnika, zavrnitev ponovno uporabljenih
  trditev in omejitev njihove veljavnosti na 300 sekund so ukrepi za utrditev varnosti.
  Nadomešča sejo brskalnika.
- `X-Fixture-User` Dejanski avtorizacijski strežniki
  uporabljajo piškotke in prijavno stran.

Nazaj na [Napredne teme](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
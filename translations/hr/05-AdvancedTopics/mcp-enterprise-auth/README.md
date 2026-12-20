# Tko je izdao ovaj token i za koga je?

> Ova lekcija prati [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Svaki pristupni token odgovara na dva pitanja: tko ga je izdao i za koga je. U
ovoj laboratorijskoj vježbi isprobavate tri načina dobivanja tokena za MCP poslužitelj, usporedno,
s lokalnim testnim podacima. Zatim čitate izdavatelja (`iss`), subjekta
(`sub`)i publiku (`aud`)svakog tokena te promatrate kako poslužitelji odbijaju tokene koji
pogrešno odgovaraju na bilo koje od tih pitanja.

Zamislite poslovnu zgradu. Propusnica za **posjetitelja** predstavlja delegiranje korisnika: recepcija je
izdaje jednom gostu za jedan kat, nakon što se gost prijavi. Propusnica za **dostavno
vozilo** predstavlja vjerodajnice klijenta: omogućuje vozilu ulazak, ali iza njega ne stoji nijedna osoba,
pa ne može otvoriti ničiji ured. Značka **zaposlenika** koju izdaje središnji
ured jest Enterprise-Managed Authorization (EMA): središnji ured jamči za
zaposlenika, a lokalna recepcija zamjenjuje to pismo propusnicom za kat. Nitko
ne koristi pismo središnjeg ureda za izravno otvaranje vrata.

Vježba obuhvaća dva stabilna proširenja autorizacije, jednu promjenu načina na koji klijenti
pronalaze metapodatke i provjere kojima se sprječava zloupotreba tokena:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabilno)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabilno)
- [Otkrivanje autorizacijskog poslužitelja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  za izdavatelje s putanjom (SEP-2351)
- [Tokeni za osvježavanje](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  koje autorizacijski poslužitelj može odbiti izdati (SEP-2207)
- Provjere izdavatelja u odgovoru autorizacije
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), i vjerodajnice klijenta
  pohranjene za svakog izdavatelja

> [!IMPORTANT]
> Sve je ovdje namijenjeno podučavanju. Pružatelj identiteta, autorizacijski
> poslužitelji i MCP poslužitelji Pythonovi su objekti koji potpisuju tokene jednokratnim
> ključevima ES256 i fiksnim satom. Zahtjevi nikad ne napuštaju proces. Nemojte kopirati
> testne podatke u produkciju. Umjesto toga upotrijebite svojeg pružatelja identiteta i MCP SDK.

## Ciljevi učenja

- Prikazati tri tijeka: delegiranje korisnika pomoću autorizacijskog koda i PKCE-a,
  komunikacija između strojeva (M2M) s proširenjem vjerodajnica klijenta te EMA
  razmjena tvrdnje o identitetu za pristupni token.
- Navesti izdavatelja, subjekt i publiku svakog tokena u svakom tijeku te
  objasniti zašto ID token, ID-JAG i pristupni token imaju tri
  različite publike.
- Usporediti identitet servisa s korisnikom delegiranim putem korporativnog
  pružatelja identiteta (IdP-a).
- Uočiti kada autorizacijski poslužitelj ne oglašava proširenje i prijeći
  na osnovni tijek ili uredno prekinuti postupak.
- Sastaviti URL-ove metapodataka za izdavatelja s putanjom, redoslijedom koji zahtijeva MCP.
- Obraditi slučaj kada autorizacijski poslužitelj odbije izdati token za osvježavanje,
  bez traženja šireg pristupa.
- Razlikovati tri provjere izdavatelja: izdavatelja metapodataka, izdavatelja u odgovoru
  autorizacije i izdavatelja pristupnog tokena.
- Pohraniti vjerodajnice klijenta prema izdavatelju autorizacijskog poslužitelja i registrirati ih
  preporučenim redoslijedom.

## Preduvjeti

Pročitajte odjeljke o OAuthu u dokumentaciji [MCP security](../../02-Security/README.md). Lekcija o
[Entra ID-u](../mcp-security-entra/README.md) i
[demonstracija OAutha 2.0](../mcp-oauth2-demo/README.md) prikazuju stvarni klijentski prostor i Spring
autorizacijski poslužitelj. Ova vježba ne zahtijeva ni jedno ni drugo.

| Jezik | Okruženje izvršavanja | Fiksirana verzija SDK-a | Upute |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonovo rješenje](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Nema; TypeScript `6.0.3` za izgradnju | [TypeScriptovo rješenje](solution/typescript/README.md) |
| HTTP | Bilo koji preglednik Markdowna | Nema | [Transkripti](#run-the-lab) |

Nisu potrebni resursi u oblaku, računi ni pristup mreži. TypeScriptova
inačica pokriva osnovni ugovor s istim lokalnim izdavateljima. Ne ponavlja
svaki Pythonov test; pogledajte README.

Odvojite 60 do 90 minuta.

## Upoznajte sudionike

| Sudionik | Identifikator | Uloga |
| --- | --- | --- |
| Korporativni IdP | `https://idp.example.com` | Prijavljuje korisnike i izdaje ID tokene i ID-JAG-ove |
| MCP autorizacijski poslužitelj, klijent 1 | `https://auth.example.com/tenant1` | Izdaje pristupne tokene za oba MCP poslužitelja. Njegov izdavatelj sadrži putanju. |
| MCP autorizacijski poslužitelj, klijent 2 | `https://auth.example.com/tenant2` | Upotrebljava se samo kada se poslužitelj bilježaka premjesti |
| MCP poslužitelj A | `https://mcp.example.com/notes` | Alati za bilješke: `list_my_notes`, `create_note`, `index_stats` |
| MCP poslužitelj B | `https://mcp.example.com/reports` | Alat za izvješća: `nightly_summary` |
| Korisnici | `00u-alice` (financije), `00u-bob` (prodaja) | Korporativna pravila dopuštaju financijama čitanje i pisanje, a prodaji samo čitanje |

Klijenti su `notes-desktop` (aplikacija za stolno računalo u koju se korisnik prijavljuje),
`notes-agent` (agent umjetne inteligencije za koji jamči korporativni IdP), i dvije usluge
bez korisnika: `notes-indexer` i `nightly-report-bot`.

## Tri načina dobivanja pristupnog tokena

### Delegiranje korisnika pomoću autorizacijskog koda i PKCE-a

Ovo je osnovni MCP tijek. Alice koristi aplikaciju za stolno računalo. Aplikacija šalje njezin preglednik
na MCP autorizacijski poslužitelj s PKCE izazovom
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) i `resource`
parametrom ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) koji navodi
MCP poslužitelj. Dobiveni pristupni token odnosi se na Alice i namijenjen je tom jednom
poslužitelju.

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

Kada `create_note` vrati `403 insufficient_scope`, aplikacija pokreće tijek
[povišenja razine pristupa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
i traži uniju onoga što je prethodno zatražila i onoga što navodi izazov
naziva (SEP-2350). Pogledajte [transkript 01](transcripts/01-user-delegation.md).

### Komunikacija između strojeva s proširenjem vjerodajnica klijenta

Noćni posao nema korisnika. Dokazuje vlastiti identitet potpisanom tvrdnjom klijenta
klijenta ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) i upotrebljava
odobrenje `client_credentials` . Nema preglednika ni zaslona za davanje privole.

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

Pogledajte [transkript 02](transcripts/02-client-credentials.md). Prikazuje i
`notes-indexer`, drugi servis koji se autentificira tajnom klijenta.

### Autorizacija kojom upravlja poduzeće

Alice se već prijavila u agenta umjetne inteligencije putem IdP-a svoje tvrtke pa agent
ima njezin ID token. Agent traži od IdP-a da taj ID token zamijeni za
JWT autorizacijsku dodjelu tvrdnje o identitetu (ID-JAG) razmjenom tokena
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Zatim predaje
ID-JAG MCP autorizacijskom poslužitelju uz dodjelu nositelja JWT-a. Alice ne vidi
zaslon za davanje privole, a pravila IdP-a određuju što agent smije učiniti.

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

Pogledajte [transkript 03](transcripts/03-enterprise-managed-authorization.md). Njegov
posljednji zahtjev šalje ID-JAG izravno MCP poslužitelju, koji ga odbija.

## Pročitajte izdavatelja i publiku svakog tokena

### Izdavatelji i publike u razmjeni ID-JAG-a

Tri tokena, dva izdavatelja, tri publike. Svaki token vrijedi samo na
sljedećem koraku. Oznake su stvarne vrijednosti zahtjeva iz testnih podataka, a test ih
uspoređuje s tokenima prenesenima putem mreže.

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

- ID token **za**'ima publiku SSO klijenta (`notes-agent-sso`). Dokazuje da se
  Alice prijavila u agenta. Nigdje drugdje nije valjan.
- ID-JAG **tokena**'ima za publiku izdavatelja MCP autorizacijskog poslužitelja. EMA
  specifikacija navodi da razmjena tokena `audience` "**MORA** biti identifikator izdavatelja
  poslužitelja za autorizaciju resursa”, a `resource`, ako je postavljen,
  "**MORA** biti identifikator resursa MCP poslužitelja”
  ([odjeljak 4 EMA-e](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Pristupni **token**'ima za publiku MCP poslužitelj. Autorizacijski poslužitelj
  "**MORA**" ga ograničiti „na MCP poslužitelj koji je identificiran `resource` zahtjevom
  u ID-JAG-u” (odjeljak 5.1 EMA-e).

MCP poslužitelj prihvaća samo `at+jwt` tokene
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) vlastitog
autorizacijskog poslužitelja, kojima je on sam publika. Zato nikad ne prihvaća
ID-JAG, iako je Alice subjekt obaju tokena.

### Izdavatelji i publike u ugovoru za vjerodajnice klijenta

U M2M-u klijent izdaje vlastitu tvrdnju, a korisnika uopće nema.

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

Proširenje vjerodajnica klijenta navodi da tvrdnjini zahtjevi `iss` i `sub` odgovaraju
ID-u klijenta, a njezin `aud` označava identifikator izdavatelja autorizacijskog poslužitelja „kao
jedinu vrijednost”, a ne URL krajnje točke tokena
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Testni sustav odbija tvrdnju namijenjenu krajnjoj točki tokena, a odbija i
ponovno upotrijebljenu tvrdnju.

### Svi tokeni u vježbi

| Token | Izdavatelj (`iss`) | Subjekt (`sub`) | Publika (`aud`) | Djeluje u ime | Provjerava |
| --- | --- | --- | --- | --- | --- |
| Pristupni token za delegiranje korisnika | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, putem `notes-desktop` | MCP poslužitelja A |
| Tvrdnja klijenta | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Nitko. Dokazuje identitet klijenta. | MCP autorizacijski poslužitelj |
| Pristupni token za vjerodajnice klijenta | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Sam servis | MCP poslužitelj B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, prijavljuje se u agenta | Agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, putem `notes-agent` | MCP autorizacijskog poslužitelja |
| EMA pristupni token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, putem `notes-agent` | MCP poslužitelja A |

Token za poslužitelj B odbija se na poslužitelju A, kao i token kojem su oba
poslužitelja publika, token klijenta 2, token koji navodi korijenskog izdavatelja
`https://auth.example.com`te istekli token. Svaki se odbija
`401 invalid_token`.

## Identitet servisa nasuprot delegiranju korisnika

Oba proširenja preskaču preglednik pa ih je lako zamijeniti. Razlika je u tome
na koga se token odnosi. Ovdje `notes-indexer` koristi vjerodajnice klijenta, a
`notes-agent` koristi EMA-u za isti poslužitelj bilježaka.

| Pitanje | Vjerodajnice klijenta (identitet servisa) | Autorizacija kojom upravlja poduzeće (delegiranje korisnika) |
| --- | --- | --- |
| Proširenje | `io.modelcontextprotocol/oauth-client-credentials` (Stabilno) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabilno) |
| Tko ga pokreće | Zakazani posao, bez prisutnog korisnika | Alice putem agenta umjetne inteligencije u koji se prijavila |
| Tko jamči za pozivatelja | Sam klijent, tajnom ili potpisanom tvrdnjom | Korporativni IdP, ID-JAG-om koji se odnosi na Alice |
| Dodjela na MCP autorizacijskom poslužitelju | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Preusmjeravanje preglednika | Nema | Nema. Agent nikad ne posjećuje krajnju točku autorizacije MCP autorizacijskog poslužitelja. |
| Pristupni token `sub` | `notes-indexer`, klijent | `00u-alice`, korisnik |
| Pristupni token `client_id` | `notes-indexer` | `notes-agent` |
| Pristupni token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Tko ograničava opsege | Odobrenje autorizacijskog poslužitelja za tog klijenta (`notes:read`) | Pravila IdP-a za korisnikovu grupu, zatim autorizacijski poslužitelj |
| `list_my_notes` (djeluje u ime korisnika) | 403 `user_delegation_required` | 200, djeluje u ime `00u-alice` |
| `index_stats` (alat usluge) | 200, bez korisnika: usluga djeluje kao sama sebe | 200, djelujući u ime `00u-alice` |
| Osvježni token | Nema. Zatražite novi token s istim vjerodajnicama. | Nema. Dohvatite novi ID-JAG od IdP-a. |

Token vjerodajnica klijenta ima `sub` jednako `client_id`. Poslužitelj bilješki
to smatra slučajem »bez korisnika« i odbija alate koji djeluju u nečije ime. To je
pravilo poslužitelja u ovom laboratoriju, a ne pravilo proširenja. Vaš poslužitelj odlučuje koje
alate usluga smije pozivati. Nikad nemojte dopustiti da ID klijenta koji slučajno odgovara korisnikovu
subjektu djeluje kao taj korisnik; autorizacijski poslužitelj u ovom laboratoriju odbija
registrirati takvog klijenta.

Pravila funkcioniraju jednako i putem EMA-e. Bob je u prodaji, pa mu IdP daje
`notes:read` samo. Kada `create_note` zatraži `notes:write`, agent napravi
korak prema višim ovlastima, ali IdP i dalje dopušta samo čitanje pa agent zaustavlja postupak uz
`403 insufficient_scope` umjesto da pokuša ponovno.

## Dogovorite proširenje i prijeđite na zamjenski postupak ako nedostaje

Proširenja su uključiva po izboru: »Proširenja su uključiva po izboru i nikad nisu aktivna prema zadanim postavkama«
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Svaka strana navodi što podržava:

- Klijent navodi proširenje u svakom zahtjevu, u polju
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`.
  U transkriptima je vidljivo u svakom `tools/call`.
- Za EMA klijent provjerava metapodatke MCP autorizacijskog poslužitelja tražeći
  `urn:ietf:params:oauth:grant-profile:id-jag` u
  `authorization_grant_profiles_supported` (odjeljku 6 EMA-e), a u metapodacima IdP-a traži
  metapodatke za `urn:ietf:params:oauth:token-type:id-jag` u
  `identity_chaining_requested_token_types_supported`.
- Za vjerodajnice klijenta autorizacijski poslužitelj navodi `client_credentials`
  u `grant_types_supported`. MCP poslužitelj može oglašavati proširenje i u
  svojim `server/discover` mogućnostima, što proširenje naziva neobveznim, ali
  preporučenim.

Kad jedna strana ne podržava proširenje, »strana koja ga podržava mora
ili se vratiti na ponašanje osnovnog protokola ili odbiti zahtjev odgovarajućom
pogreškom ako je proširenje obvezno«
([Postupno smanjenje funkcionalnosti](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratorij ispituje oba ishoda:

| Situacija | Postupak klijenta | Dodijeljen pristup |
| --- | --- | --- |
| Autorizacijski poslužitelj ne oglašava profil ID-JAG, a agent ima zamjenski postupak | Koristi osnovni tijek autorizacijskog koda. Nikad ne poziva IdP. | Isti `notes:read` koji bi zatražio |
| Isto, ali agent zahtijeva EMA-u | Podiže `ExtensionUnavailable` prije slanja bilo kakvog zahtjeva za token | Ništa |
| Autorizacijski poslužitelj ne podržava `client_credentials` | Podiže `ExtensionUnavailable`. Ne šalju se vjerodajnice. | Ništa |
| MCP poslužitelj ne oglašava proširenje vjerodajnica klijenta | I dalje funkcionira: odluku donose metapodaci autorizacijskog poslužitelja | `reports:read` samo |

Povratak na zamjenski postupak nikad ne znači tražiti više. Klijent koji koristi zamjenski postupak traži
opsege koje je naveo MCP poslužitelj, a ne bilo što što bi proširenje moglo dopustiti. Pogledajte
[transkript 04](transcripts/04-extension-not-advertised.md).

## Pronađite metapodatke izdavatelja s putanjom

Izdavatelj najmoprimca 1 ima putanju: `https://auth.example.com/tenant1`. Postoje dva
načina umetanja `/.well-known/` naziva u takav URL:

- **Umetanje u putanju** stavlja poznati naziv između glavnog računala i putanje.
- **Dodavanje putanji** dodaje poznati naziv nakon putanje.

Za URL-ove izdavatelja s komponentama putanje, »klijenti **MORAJU** isprobati krajnje točke sljedećim
redoslijedom prioriteta«
([Otkrivanje autorizacijskog poslužitelja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metapodaci autorizacijskog poslužitelja OAuth 2.0 s umetanjem u putanju:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Otkrivanje OpenID Connecta s umetanjem u putanju:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Otkrivanje OpenID Connecta s dodavanjem putanji:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Za izdavatelja bez putanje, kao što je IdP, klijent najprije pokušava
`/.well-known/oauth-authorization-server` a zatim
`/.well-known/openid-configuration` u korijenu.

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

Testno okruženje može posluživati metapodatke najmoprimca 1 na bilo kojem od ta tri URL-a. Poslužuje i
lažne metapodatke u korijenu glavnog računala koji navode izdavatelja `https://auth.example.com`
i nude `notes:admin` opseg. Klijent se zaustavlja na prvom `200`, nikad ne
zahtijeva URL korijena i odbija svaki dokument čiji `issuer` nije točno
onaj izdavatelja kojeg je tražio. Specifikacija kaže da se, ako se izdavatelji razlikuju,
klijent **NE SMIJE** koristiti metapodacima«. MCP Python SDK izrađuje isti
popis, a test uspoređuje ta dva. Pogledajte
[transkript 05](transcripts/05-pathful-issuer-discovery.md), u kojem prva dva
URL-a vraćaju `404`.

## Nemojte računati na osvježni token

Pravila za [osvježne tokene](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) daju klijentima dopuštenje, a ne jamstvo. Klijent "**MOŽE** dodati
`offline_access` u parametar `scope` kad ga autorizacijski poslužitelj navede
u `scopes_supported`, ali "**NE SMIJE** pretpostaviti da će osvježni tokeni biti
izdani; AS zadržava pravo odluke«. MCP poslužitelji "**NE BI TREBALI**" navoditi
`offline_access` u metapodacima zaštićenog resursa.

Najmoprimac 1 navodi `offline_access` i `refresh_token` odobrenje, ali u ovom
scenariju odbija izdati osvježni token. Odobrava `notes:read` i izostavlja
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

Klijent ne pokušava ponovno s dodatnim opsezima i ne šalje zahtjev za osvježavanje
za koji nema token. Kad pristupni token istekne, ponovno se autorizira
s točno onim opsezima koje je zatražio prvi put. Pogledajte
[transkript 06](transcripts/06-refresh-token-declined.md).

U cijelom laboratoriju vrijede još dva povezana pravila:

- Osvježavanje nikad ne proširuje opseg. Zahtjev za osvježavanje kojim se traži više od
  izvorno odobrenog opsega dobiva `invalid_scope`
  ([odjeljak 6. RFC-a 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  osvježni token ne može se prenijeti na drugi resurs, a svaki rotirani osvježni
  token može se upotrijebiti samo jednom. Za veći opseg uvijek je potrebno ponovno pitati korisnika.
- Pristupni tokeni EMA-e ne dolaze s osvježnim tokenom. Autorizacijski poslužitelj
  »NE BI TREBAO vratiti osvježni token« za ID-JAG, a klijent dobiva novi
  ID-JAG kad pristupni token istekne
  ([odjeljak 4.4.3 za ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Provjerite tri različita izdavatelja

»Izdavatelj« se pojavljuje u tri zasebne provjere, a svaka zaustavlja drukčiji
napad:

| Provjera | Uspoređuje se | S | Pravilo | U slučaju nepodudaranja |
| --- | --- | --- | --- | --- |
| Izdavatelj metapodataka | `issuer` u dokumentu metapodataka | Izdavatelj od kojeg ste sastavili URL | [odjeljak 3. RFC-a 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Nemojte koristiti metapodatke |
| Izdavatelj odgovora autorizacije | `iss` u odgovoru preusmjeravanja natrag u aplikaciju | Izdavatelj kojemu ste poslali korisnika | [odjeljak 2.4. RFC-a 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Nemojte iskoristiti kod niti prikazati pogrešku |
| Izdavatelj pristupnog tokena | `iss` tvrdnja u tokenu | Vlastiti autorizacijski poslužitelj MCP poslužitelja | [odjeljak 4. RFC-a 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Druga provjera zaustavlja napad zamjene, u kojem zlonamjerni autorizacijski poslužitelj
navede vašu aplikaciju da mu pošalje kod drugog poslužitelja. MCP klijenti "**MORAJU**
primijeniti provjeru valjanosti iz odjeljka 2.4. RFC-a 9207 prije slanja
autorizacijskog koda bilo kojoj krajnjoj točki tokena« te usporediti jednostavnim nizovima
znakova, bez pretvaranja velikih i malih slova ili normalizacije završne kose crte
([Provjera valjanosti odgovora autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` u odgovoru | Postupak klijenta |
| --- | --- | --- |
| `true` | Prisutan | Usporedi s pohranjenim izdavateljem |
| `true` | Nedostaje | Odbij odgovor |
| `false` ili nedostaje | Prisutan | Usporedi s pohranjenim izdavateljem |
| `false` ili nedostaje | Nedostaje | Nastavi |

Testovi laboratorija provode se za svaki redak te tablice u odnosu na MCP Python SDK-ov
`validate_authorization_response_iss`, a provjeravaju i da nepodudaranje zaustavi
klijenta prije bilo kakvog zahtjeva za token. Primjer TypeScripta u
[Sigurnost MCP-a](../../02-Security/samples/cimd-dcr-auth/README.md) sadrži iste
provjere u
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
»nepodudaranje izdavatelja mora zaustaviti postupak prije razmjene tokena«.

> [!WARNING]
> Subjekt tokena ne govori tko ga je izdao. ID-JAG i pristupni token oba se odnose na
> istu osobu `00u-alice`. Uvijek provjerite `iss`, `aud`, kao i `typ`
> zajedno, i vjerujte samo izdavateljima koje ste konfigurirali.

## Registrirajte se jednom po autorizacijskom poslužitelju

Klijenti koji podržavaju sve mogućnosti "**TREBALI BI**" registrirati se ovim redoslijedom
([Registracija klijenta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Unaprijed registrirane informacije o klijentu za taj autorizacijski poslužitelj.
2. Dokument metapodataka ID-a klijenta (CIMD), ako autorizacijski poslužitelj postavi
   `client_id_metadata_document_supported`.
3. Dinamička registracija klijenta (DCR), koja je zastarjela, ali se zadržava radi
   kompatibilnosti sa starijim verzijama.
4. Pitajte korisnika.

Vjerodajnice pripadaju autorizacijskom poslužitelju koji ih je izdao. Klijenti
"**MORAJU** povezati te vjerodajnice s određenim autorizacijskim poslužiteljem
koji ih je izdao, koristeći identifikator autorizacijskog poslužitelja kao ključ«, te `issuer` »
"**NE SMIJU** ponovno upotrijebiti vjerodajnice klijenta s drugog autorizacijskog poslužitelja«
(ista stranica, Povezivanje s autorizacijskim poslužiteljem).

U [transkriptu 07](transcripts/07-client-registration.md), poslužitelj bilješki
prelazi s najmoprimca 1 na najmoprimca 2. Tri stolna klijenta imaju `notes-desktop`,
koje je izdao najmoprimac 1 pa ih nijedan ne šalje najmoprimcu 2:

- Klijent CIMD upotrebljava HTTPS ID klijenta, koji funkcionira na svakom autorizacijskom
  poslužitelju koji podržava CIMD. Nikad ne poziva krajnju točku za registraciju.
- Klijent DCR koji izostavi `application_type` biva odbijen jer OIDC
  to smatra `web` pa aplikacija `web` ne može upotrijebiti URI za preusmjeravanje povratne petlje. Klijenti DCR
  klijenti "**MORAJU** navesti odgovarajući `application_type`".
- Klijent DCR koji šalje `application_type: "native"` uspijeva i pohranjuje
  novi ID klijenta pod izdavateljem najmoprimca 2.

DCR-om se ne može stvoriti ni identitet usluge. Autorizacijski poslužitelj u ovom
laboratoriju registrira samo javne klijente s odobrenjima `authorization_code` i
`refresh_token` , a CIMD dokument ne može sam sebi dodijeliti
`client_credentials`.

## Pošaljite metapodatke zahtjeva koje poslužitelj može provjeriti

Svaki MCP zahtjev u transkriptima sadrži `Mcp-Method` i `Mcp-Name`
zaglavlja uz tijelo JSON-RPC-a
([HTTP koji podržava prijenos toka](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Testni MCP poslužitelj provjerava token, a zatim odbija zahtjev čija se zaglavlja
ne podudaraju s tijelom, uz HTTP status `400` i pogrešku JSON-RPC-a `-32020`, prije nego što
pokrene bilo koji alat. Klijent
također šalje verziju protokola i informacije o klijentu u `_meta` u svakom
zahtjevu jer nijedna sesija ne pamti te podatke.

## Pokrenite laboratorij

Slijedite [rješenje u Pythonu](solution/python/README.md) za postavljanje, a zatim pokrenite
demonstraciju iz `solution/python`:

```powershell
python -W error demo.py
```

Demonstracija pokreće osam scenarija i ispisuje jedno JSON izvješće. Predani HTTP
transkripti prikazuju iste zahtjeve na žici:

| Transkript | Na što obratiti pozornost |
| --- | --- |
| [01 Delegiranje korisnika](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` u preusmjeravanju, podizanje ovlasti na `notes:read notes:write` |
| [02 Vjerodajnice klijenta](transcripts/02-client-credentials.md) | Asertacija klijenta, `sub` jednako `client_id`, `403 user_delegation_required` |
| [03 Autorizacija kojom upravlja poduzeće](transcripts/03-enterprise-managed-authorization.md) | Razmjena tokena `audience`, dodjela JWT bearer, MCP poslužitelj odbija ID-JAG |
| [04 Proširenje nije oglašeno](transcripts/04-extension-not-advertised.md) | Bez zahtjeva IdP-u, povratak na tijek autorizacijskog koda |
| [05 Otkrivanje izdavatelja s putanjom](transcripts/05-pathful-issuer-discovery.md) | Dva `404` odgovora, a zatim metapodaci na trećem URL-u |
| [06 Odbijeni token za osvježavanje](transcripts/06-refresh-token-declined.md) | `offline_access` zatraženi, `notes:read` odobreni, ponovna autorizacija |
| [07 Registracija klijenta](transcripts/07-client-registration.md) | CIMD, odbijeni DCR zahtjev, a zatim `application_type` `native` |

### Očekivani izlaz

Izvješće je ovdje skraćeno: izostavljeni su neki ključevi, a svaka prikazana vrijednost
točno odgovara demonstraciji. Test provjerava ovaj blok uspoređujući ga s `demo.py`.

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

## Provjera ponašanja

Pokrenite `solution/python`, pokrenite:

```powershell
python -W error -m pytest -q
```

Očekujte 33 uspješna testa. Svaki test završava revizijom koja čita zapisnik
zahtjeva, provjerava svaki izdani ili prihvaćeni token i uspoređuje ga s
ograničenjima preuzetima iz konfiguracije: opsezima koje definira svaki MCP poslužitelj, dopuštenjima svake
usluge i pravilima IdP-a za svaku grupu. Osvježavanje se također provjerava
u odnosu na odobrenje iz kojeg je proizašlo. Zato nijedan test ne može proći dok neki tijek neprimjetno
proširuje pristup, a metatest dokazuje da revizija otkriva svaku vrstu proširenja.

| Kriterij | Test |
| --- | --- |
| Izdavatelji i publika na dijagramu razmjene ID-JAG-a odgovaraju stvarnim tokenima | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Izdavatelji i publika na dijagramu ugovora za vjerodajnice klijenta odgovaraju stvarnim tokenima | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tablica identiteta usluge i delegiranja korisnika odgovara testnim podacima | `test_c2_service_identity_versus_user_delegation_table` |
| Samo lokalni metapodaci, s onemogućenim utičnicama | `test_c3_all_metadata_comes_from_local_fixtures` |
| Izdavatelj s putanjom: umetanje, pa dodavanje na kraj, redoslijedom SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Autorizacijski poslužitelj odbija token za osvježavanje, a klijent se ponovno autorizira s istim opsezima | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegiranje korisnika s PKCE-om i `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tri različite publike, a MCP poslužitelj nikad ne prihvaća ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Token namijenjen pogrešnoj publici biva odbijen | `test_wrong_audience_token_rejected` |
| Rezervni postupak kada EMA nije oglašen | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Vjerodajnice klijenta nisu podržane | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` nepodudaranje se odbija prije zahtjeva za token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Tri su provjere izdavatelja različite | `test_three_issuer_checks_are_distinct` |
| Osvježavanje nikad ne proširuje opseg | `test_refresh_never_broadens_scope` |
| EMA obnavlja ID-JAG, a ne token za osvježavanje | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Autorizacijski poslužitelj odbija neispravne ID-JAG-ove: pogrešan `aud`, `resource`, `client_id`, `typ`, ključ za potpisivanje ili istekao; bez subjekta; ili s opsegom izvan ID-JAG-a | `test_as_rejects_id_jag_claim_violations` |
| IdP primjenjuje pravila grupa i pravila publike tijekom razmjene tokena | `test_idp_enforces_policy_on_token_exchange` |
| Vjerodajnice klijenta ostaju unutar dopuštenja svake usluge | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Obje krajnje točke tokena odbijaju više načina autentifikacije klijenta s HTTP statusom 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` i `Mcp-Name` moraju odgovarati tijelu zahtjeva | `test_mcp_request_headers_must_match_body` |
| Vjerodajnice su vezane uz izdavatelja | `test_credentials_keyed_by_issuer_after_server_moves` |
| Redoslijed registracije, CIMD i DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Pružatelji MCP Python SDK-a rade s testnim podacima | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Revizija otkriva proširenje | `test_audit_detects_each_kind_of_broadening` |
| Transkripti i ovaj README odgovaraju testnim podacima | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Priključak za [TypeScript](solution/typescript/README.md) pokreće testove s istom
revizijom. Pokrenite `solution/typescript`, pokrenite `npm ci`, `npm run build`, kao i
`npm test`. Obuhvaćaju tri publike, odbijanje publike koja nije odgovarajuća,
rezervni postupak i njegovo uredno neuspješno završavanje, nepodudaranje `iss` RFC-a 9207, odbijeni
token za osvježavanje, otkrivanje izdavatelja s putanjom i vjerodajnice vezane uz izdavatelja.

## Isprobajte s pravim klijentom

Da biste ponovili laboratorijsku vježbu s pravim pružateljem identiteta, najprije provjerite njegove objavljene
metapodatke. Potražite `authorization_grant_profiles_supported` na autorizacijskom poslužitelju MCP-a i
na IdP-u. Ako bilo što od toga nedostaje, pružatelj ne podržava EMA i vaš `identity_chaining_requested_token_types_supported`
klijent treba prijeći na rezervni postupak kao u transkriptu 04. Zatim usporedite dekodirane tokene
s tablicom u odjeljku
Svaki token u vježbi [Svaki token u vježbi](#every-token-in-the-lab).

> [!NOTE]
> Ova laboratorijska vježba nije isprobana s Microsoft Entra ID-om, Oktaom ni bilo kojim drugim
> hostiranim IdP-om. Hoće li određeni pružatelj izdavati ID-JAG-ove i s kojim zahtjevima, ovdje nije
> **POTVRĐENO** . Lekcija o [Entra ID-u](../mcp-security-entra/README.md)
> prikazuje funkcionalnu postavku delegiranja korisnika s pravim klijentom.

## Što ova laboratorijska vježba ne provjerava

Ovo nije obuhvaćeno provedenim testovima, a svaka je stavka označena kao **POTVRĐENO**:

- Ponašanje stvarnih pružatelja identiteta, uključujući Microsoft Entra ID i Okta.
- Stvarno umrežavanje i TLS. Svi su zahtjevi pozivi funkcija unutar istog procesa.
- Dijelovi laboratorijske vježbe u Pythonu koje priključak za TypeScript ne ponavlja, kao što su
  testovi pružatelja SDK-a te registracija CIMD-om i DCR-om. Navedeni su u njegovu README-u.
- Provjera sintakse Markdowna i iscrtavanje dijagrama Mermaid u ovom README-u.
- Potpuna sukladnost MCP poslužitelja. Testni poslužitelj odgovara `tools/call` samo.
  Njegov objekt mogućnosti isti je kao onaj koji bi nosio rezultat `server/discover` zahtjeva
  , ali ne poslužuje metodu `server/discover` .
- SAML tvrdnje ni tokene za osvježavanje IdP-a kao subjekt razmjene tokena.
- Upravljanje produkcijskim ključevima. Testni podaci pri pokretanju generiraju jednokratne ključeve.

## Kako se ovo odnosi na druge lekcije

- [Sigurnost MCP-a](../../02-Security/README.md) uvodi OAuth za MCP i sadrži
  primjer CIMD-a i DCR-a u TypeScriptu.
- [Entra ID](../mcp-security-entra/README.md) izdaje uobičajene Entra pristupne
  tokene za delegiranje korisnika. Ne prikazuje razmjenu ID-JAG-a.
- [Demonstracija OAuth 2.0](../mcp-oauth2-demo/README.md) pokreće Springov autorizacijski
  poslužitelj s `client_credentials`. Prethodi ugovoru proširenja za vjerodajnice klijenta,
  primjerice publici tvrdnje klijenta.

## Podrijetlo izvora

Provjereno 2026-12-03 prema objavljenim stranicama u nastavku. Oba autorizacijska
proširenja navedena su kao **stabilna** u
[pregledu proširenja](https://modelcontextprotocol.io/extensions/overview).

### Normativni izvori

| Tema | Izvor | Status |
| --- | --- | --- |
| EMA: razmjena tokena `audience` i `resource` (MUST), publika pristupnog tokena (MUST), otkrivanje putem `authorization_grant_profiles_supported` | [pregleda EMA-e](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [specifikacije EMA-e 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) odjeljci 4, 5.1, 6 | SEP-990, stabilno |
| Format ID-JAG-a, `typ` `oauth-id-jag+jwt`, bez tokena za osvježavanje (SHOULD NOT), metapodaci IdP-a | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) odjeljci 4.4.1, 4.4.3, 7 | internetski nacrt IETF-a |
| Vjerodajnice klijenta: tvrdnja `iss`, `sub`, i `aud` (samo izdavatelj), mogućnost klijenta u `_meta`, neobvezno oglašavanje poslužitelja | [Vjerodajnice klijenta OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specifikacije 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabilno |
| Proširenja su neobvezna; prijeđite na rezervni postupak ili odbijte ako nisu podržana | [pregleda proširenja](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Trenutačno |
| Redoslijed otkrivanja izdavatelja s putanjom (MUST), točan izdavatelj u metapodacima (MUST) | [otkrivanja autorizacijskog poslužitelja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), bez pretpostavke o tokenu za osvježavanje (MUST NOT), nije u metapodacima resursa (SHOULD NOT) | [tokena za osvježavanje](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Postupak pojačane autorizacije traži uniju opsega | [tijeka autorizacije pojačane razine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Provjera valjanosti `iss` odgovora autorizacije (MUST), bez normalizacije (MUST NOT) | [provjere valjanosti odgovora autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Redoslijed registracije (SHOULD), `application_type` (MUST), vjerodajnice vezane uz izdavatelja (MUST) | [registracije klijenta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR je zastario |
| Osvježavanje ne može proširiti opseg | [odjeljka 6 RFC-a 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL-ovi metapodataka i podudaranje izdavatelja | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) odjeljci 3.1 i 3.3 | RFC |
| Pristupni token `typ` `at+jwt` i `iss` i `aud` provjere | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) odjeljak 4 | RFC |
| Razmjena tokena, dodjela JWT bearer i tvrdnje klijenta, PKCE, indikatori resursa, metapodaci zaštićenih resursa | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Praksa laboratorijske vježbe, a ne specifikacija

- Pogreška `user_delegation_required` i pravilo prema kojem tokeni usluga ne mogu
  pozivati korisničke alate dio su pravila ovog laboratorijskog poslužitelja.
- Pravila IdP-a za grupe, dopušteni opsezi po usluzi i
  odluka autorizacijskog poslužitelja da izostavi `offline_access` postavke su testnih podataka.
- Ponovna autorizacija s istim opsezima nakon odbijenog tokena za osvježavanje sigurna je
  praksa koja proizlazi iz prethodnog zahtjeva MUST NOT. Specifikacija ne
  propisuje što klijent treba učiniti nakon toga.
- Odbijanje ID-a klijenta koji odgovara subjektu korisnika, odbijanje ponovno upotrijebljenih
  tvrdnji i ograničavanje valjanosti tvrdnje na 300 sekundi odluke su za ojačavanje sigurnosti.
  Tvrdnja
- `X-Fixture-User` služi kao zamjena za sesiju preglednika. Pravi autorizacijski poslužitelji
  upotrebljavaju kolačiće i stranicu za prijavu.

Povratak na [napredne teme](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
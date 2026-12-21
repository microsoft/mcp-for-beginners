# Ki bocsátotta ki ezt a tokent, és kinek szól?

> Ez a lecke a következő célközönségnek szól: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Minden hozzáférési token két kérdésre ad választ: ki bocsátotta ki, és kinek szól. Ebben a
laborban háromféleképpen szerezhet tokent egy MCP-szerverhez, egymás mellett,
helyi tesztadatokon. Ezután elolvassa az egyes tokenek kibocsátóját (`iss`), alanyát
(`sub`), célközönségét (`aud`), és megnézi, hogyan utasítják el a szerverek azokat a tokeneket, amelyek
bármelyik kérdésre rossz választ adnak.

Képzeljen el egy irodaházat. A **látogatói jelvény** felhasználói delegálást jelent: a recepción
kinyomtatják egy vendégnek, egy adott emeletre, miután a vendég bejelentkezett. A **kézbesítő
furgonengedélye** ügyfél-hitelesítő adatokon alapuló hitelesítést jelent: beengedi a járművet, de mögötte nem áll személy,
így senki irodáját sem tudja kinyitni. A **alkalmazotti jelvényt** a központi
iroda bocsátja ki; ez az Enterprise-Managed Authorization (EMA): a központi iroda kezeskedik az
alkalmazottért, a helyi recepció pedig ezt a levelet emeletre szóló belépőkártyára cseréli. Senki
nem használja a központi iroda levelét közvetlenül ajtónyitásra.

A labor két stabil engedélyezési kiterjesztést, az ügyfelek metaadat-keresésének egy módosítását, valamint a tokenek
visszaélésszerű használatát megakadályozó ellenőrzéseket mutatja be:

- [Vállalati felügyelt engedélyezés](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stabil)
- [OAuth-ügyfélhitelesítő adatok](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stabil)
- [Engedélyezési kiszolgáló felderítése](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  útvonallal rendelkező kibocsátókhoz (SEP-2351)
- [Frissítési tokenek](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  amelyek kibocsátását az engedélyezési kiszolgáló megtagadhatja (SEP-2207)
- Az engedélyezési válasz kibocsátójának ellenőrzése
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), valamint az ügyfél
  kibocsátónként tárolt hitelesítő adatai

> [!IMPORTANT]
> Az itt szereplő elemek mindegyike oktatási célú tesztadat. A személyazonosság-szolgáltató, az engedélyezési
> kiszolgálók és az MCP-szerverek Python-objektumok, amelyek eldobható
> ES256-kulcsokkal és rögzített órával írnak alá tokeneket. A kérések soha nem hagyják el a folyamatot. Ne másolja át a
> tesztadatokat éles környezetbe. Ehelyett használja a saját személyazonosság-szolgáltatóját és az MCP SDK-t.

## Tanulási célok

- Rajzolja fel a három folyamatot: felhasználói delegálás engedélyezési kóddal és PKCE-vel,
  gépek közötti (M2M) folyamat az ügyfélhitelesítő adatok kiterjesztésével, valamint az EMA
  folyamata, amelyben egy személyazonosság-állítás hozzáférési tokenre cserélődik.
- Nevezze meg az egyes tokenek kibocsátóját, alanyát és célközönségét minden folyamatban, és
  magyarázza el, miért van az ID-tokennek, az ID-JAG-nek és a hozzáférési tokennek három
  különböző célközönsége.
- Hasonlítsa össze a szolgáltatás-személyazonosságot a vállalati
  személyazonosság-szolgáltatón keresztül delegált felhasználóval (IdP).
- Ismerje fel, ha egy engedélyezési kiszolgáló nem hirdet meg egy kiterjesztést, és térjen
  vissza az alapfolyamathoz, vagy álljon le szabályosan.
- Állítsa össze a metaadat-URL-eket útvonallal rendelkező kibocsátóhoz, az MCP által előírt sorrendben.
- Kezelje azt az esetet, amikor az engedélyezési kiszolgáló megtagadja a frissítési token kibocsátását,
  anélkül, hogy nagyobb hozzáférést kérne.
- Különböztesse meg a három kibocsátó-ellenőrzést: a metaadatok kibocsátóját, az engedélyezési válasz
  kibocsátóját és a hozzáférési token kibocsátóját.
- Az ügyfélhitelesítő adatokat az engedélyezési kiszolgáló kibocsítója szerint tárolja, és a javasolt sorrendben
  regisztráljon.

## Előfeltételek

Olvassa el az OAuth-részeket az [MCP-biztonság](../../02-Security/README.md)dokumentumban. Az
[Entra ID-lecke](../mcp-security-entra/README.md) és az
[OAuth 2.0-bemutató](../mcp-oauth2-demo/README.md) valódi bérlőt és egy Spring
engedélyezési kiszolgálót mutat be. Ehhez a laborhoz egyikre sincs szükség.

| Nyelv | Futtatókörnyezet | Rögzített SDK | Útmutató |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-megoldás](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Nincs; TypeScript `6.0.3` a buildhez | [TypeScript-megoldás](solution/typescript/README.md) |
| HTTP | Bármely Markdown-megjelenítő | Nincs | [Átiratok](#run-the-lab) |

Nincs szükség felhő-erőforrásokra, fiókokra vagy hálózati hozzáférésre. A TypeScript-
port ugyanazt az alapvető szerződést futtatja helyi kibocsátókkal. Nem ismétli meg
az összes Python-tesztet; lásd a README-fájlt.

Szánjon rá 60–90 percet.

## A résztvevők

| Résztvevő | Azonosító | Szerep |
| --- | --- | --- |
| Vállalati IdP | `https://idp.example.com` | Bejelentkezteti a felhasználókat, és ID-tokeneket, valamint ID-JAG-eket bocsát ki |
| MCP-engedélyezési kiszolgáló, 1. bérlő | `https://auth.example.com/tenant1` | Mindkét MCP-szerverhez hozzáférési tokeneket bocsát ki. A kibocsítója útvonalat tartalmaz. |
| MCP-engedélyezési kiszolgáló, 2. bérlő | `https://auth.example.com/tenant2` | Csak akkor használatos, ha a jegyzeteket kezelő szerver átkerül |
| A MCP-szerver | `https://mcp.example.com/notes` | Jegyzetkezelő eszközök: `list_my_notes`, `create_note`, `index_stats` |
| B MCP-szerver | `https://mcp.example.com/reports` | Jelentéskészítő eszköz: `nightly_summary` |
| Felhasználók | `00u-alice` (pénzügy), `00u-bob` (értékesítés) | A vállalati szabályzat olvasási és írási jogot ad a pénzügynek, az értékesítésnek pedig csak olvasási jogot |

Az ügyfelek `notes-desktop` (egy asztali alkalmazás, amelybe egy felhasználó bejelentkezik),
`notes-agent` (egy AI-ügynök, akiért a vállalati IdP kezeskedik), valamint két szolgáltatás
felhasználó nélkül: `notes-indexer` és `nightly-report-bot`.

## Háromféleképpen szerezhet hozzáférési tokent

### Felhasználói delegálás engedélyezési kóddal és PKCE-vel

Ez az alapvető MCP-folyamat. Alice egy asztali alkalmazást használ. Az alkalmazás a böngészőjét
az MCP-engedélyezési kiszolgálóhoz irányítja egy PKCE-challenge-dzsel
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) és egy `resource`
paraméterrel ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) amely megnevezi az
MCP-szervert. A visszakapott hozzáférési token Alice-ről szól, és kizárólag annak az egy
szervernek szól.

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

Amikor a `create_note` visszatér `403 insufficient_scope`, az alkalmazás elindítja a
[jogosultságbővítési folyamatot](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
és a korábban kért jogosultságok, valamint a kihívás által megnevezett jogosultságok
unióját kéri (SEP-2350). Lásd a [01. átiratot](transcripts/01-user-delegation.md).

### Gépek közötti hitelesítés az ügyfélhitelesítő adatok kiterjesztésével

Egy éjszakai feladatnak nincs felhasználója. Saját személyazonosságát egy aláírt ügyfél-
állítással igazolja ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) és a
kérelmet használja. Nincs böngésző és nincs jóváhagyási képernyő. `client_credentials` folyamatot. Nincs böngésző és nincs jóváhagyási képernyő.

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

Lásd a [02. átiratot](transcripts/02-client-credentials.md). Ez azt is bemutatja, hogyan hitelesít egy második szolgáltatás
`notes-indexer`ügyféltitokkal.

### Vállalati felügyelt engedélyezés

Alice már bejelentkezett egy AI-ügynökbe a vállalata IdP-jén keresztül, így az ügynök
birtokában van az ID-tokenje. Az ügynök arra kéri az IdP-t, hogy cserélje le ezt az ID-tokent egy
Identity Assertion JWT Authorization Grant (ID-JAG) tokenváltással
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))Ezután bemutatja
az ID-JAG-et az MCP-engedélyezési kiszolgálónak a JWT-bearer grant használatával. Alice nem lát
jóváhagyási képernyőt, és az IdP szabályzata dönti el, mit tehet az ügynök.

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

Lásd a [03. átiratot](transcripts/03-enterprise-managed-authorization.md). Az
utolsó kérése közvetlenül az MCP-szervernek küldi az ID-JAG-et, amely elutasítja azt.

## Olvassa el az egyes tokenek kibocsátóját és célközönségét

### Kibocsátók és célközönségek az ID-JAG-váltásban

Három token, két kibocsátó, három célközönség. Minden token csak a
következő ugrásnál használható. A címkék a tesztadatok valós claim-értékei, és egy teszt
összehasonlítja őket a továbbított tokenekkel.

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

- Az **ID-token**'célközönsége az SSO-ügyfél (`notes-agent-sso`). Ez bizonyítja, hogy
  Alice bejelentkezett az ügynökbe. Sehol máshol nem használható.
- Az **ID-JAG**'célközönsége az MCP-engedélyezési kiszolgáló kibocsítója. Az EMA
  specifikációja szerint a tokenváltás `audience` "**KÖTELEZŐ** értéke az Erőforrás-engedélyezési kiszolgáló
  azonosítója legyen, és a `resource`(ha be van állítva)
  "**KÖTELEZŐ** értéke az MCP-szerver erőforrás-azonosítója legyen
  ([EMA 4. szakasz](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- A **hozzáférési token**'célközönsége az MCP-szerver. Az engedélyezési kiszolgáló
  "**KÖTELES**" „az MCP-szerverre korlátozni, amelyet az ID-JAG-ben szereplő `resource` claim
  azonosít” (EMA 5.1. szakasz).

Az MCP-szerver csak azokat a `at+jwt` tokeneket fogadja el
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) amelyeket a saját
engedélyezési kiszolgálója bocsátott ki, és amelyeknek ő maga a célközönsége. Ezért soha nem fogad el
ID-JAG-et, pedig mindkettő alanya Alice.

### Kibocsátók és célközönségek az ügyfélhitelesítő adatok szerződésében

M2M esetén az ügyfél maga bocsátja ki az állítását, és sehol nincs felhasználó.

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

Az ügyfélhitelesítő adatok kiterjesztése szerint az állítás `iss` és `sub` értéke az
ügyfél-azonosító, a `aud` pedig az engedélyezési kiszolgáló kibocsítójának azonosítója legyen, „
egyetlen értékként”, ne pedig a tokenvégpont URL-je
([OAuth-ügyfélhitelesítő adatok](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
A tesztkörnyezet elutasítja a tokenvégponthoz címzett állítást, és
az újrajátszott állítást is elutasítja.

### A laborban szereplő összes token

| Token | Kibocsátó (`iss`) | Alany (`sub`) | Célközönség (`aud`) | Kinek a nevében jár el | Ellenőrzi |
| --- | --- | --- | --- | --- | --- |
| Felhasználói delegálás hozzáférési tokenje | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, a következőn keresztül: `notes-desktop` | A MCP-szerver |
| Ügyfélállítás | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Senkié. Az ügyfél személyazonosságát igazolja. | MCP-engedélyezési kiszolgáló |
| Ügyfélhitelesítő adatok hozzáférési tokenje | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Maga a szolgáltatás | B MCP-szerver |
| ID-token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, aki bejelentkezik az ügynökbe | Az ügynök |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, a következőn keresztül: `notes-agent` | MCP-engedélyezési kiszolgáló |
| EMA-hozzáférési token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, a következőn keresztül: `notes-agent` | A MCP-szerver |

A B szerverhez szóló tokent az A szerver elutasítja, ahogy azt a tokent is, amelynek mindkét
szerver szerepel a célközönségében, a 2. bérlőtől származó tokent, a gyökérkibocsítót megnevező tokent
`https://auth.example.com`és a lejárt tokent. Mindegyik elutasítást kap
`401 invalid_token`.

## Szolgáltatás-személyazonosság és felhasználói delegálás

Mindkét kiterjesztés kihagyja a böngészőt, ezért könnyű összekeverni őket. A különbség abban van,
hogy kiről szól a token. Itt a `notes-indexer` az ügyfélhitelesítő adatokat használja, a
`notes-agent` pedig EMA-t használ ugyanahhoz a jegyzetkezelő szerverhez.

| Kérdés | Ügyfélhitelesítő adatok (szolgáltatás-személyazonosság) | Vállalati felügyelt engedélyezés (felhasználói delegálás) |
| --- | --- | --- |
| Kiterjesztés | `io.modelcontextprotocol/oauth-client-credentials` (Stabil) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabil) |
| Ki indítja | Egy ütemezett feladat, felhasználó nélkül | Alice egy AI-ügynökön keresztül, amelybe bejelentkezett |
| Ki kezeskedik a hívóért | Maga az ügyfél, titokkal vagy aláírt állítással | A vállalati IdP, Alice-ről szóló ID-JAG-gel |
| Grant az MCP-engedélyezési kiszolgálónál | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Böngészős átirányítás | Nincs | Nincs. Az ügynök soha nem látogatja meg az MCP-engedélyezési kiszolgáló engedélyezési végpontját. |
| Hozzáférési token `sub` | `notes-indexer`, az ügyfél | `00u-alice`, a felhasználó |
| Hozzáférési token `client_id` | `notes-indexer` | `notes-agent` |
| Hozzáférési token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Ki korlátozza a hatóköröket | Az engedélyezési kiszolgáló által az ügyfélnek engedélyezett jogosultságok (`notes:read`) | Az IdP szabályzata a felhasználó csoportjára, majd az engedélyezési kiszolgáló |
| `list_my_notes` (egy felhasználó nevében jár el) | 403 `user_delegation_required` | 200, a nevében eljárva `00u-alice` |
| `index_stats` (szolgáltatási eszköz) | 200, nincs felhasználó: a szolgáltatás saját nevében jár el | 200, valaki nevében eljárva `00u-alice` |
| Frissítési token | Semmi. Kérj új tokent ugyanazokkal a hitelesítő adatokkal. | Semmi. Kérj friss ID-JAG-et az IdP-től. |

Az ügyfél-hitelesítő adatokkal használt token alanya `sub` értéke `client_id`. A jegyzeteket kezelő szerver
ezt úgy értelmezi, hogy „nincs felhasználó”, és elutasítja az olyan eszközöket, amelyek valaki nevében járnak el. Ez a szerver
szabálya ebben a laborban, nem pedig a kiterjesztés előírása. A szervered dönti el, hogy mely
eszközöket hívhatja meg egy szolgáltatás. Soha ne hagyd, hogy egy felhasználó
azonosítójával véletlenül megegyező ügyfél-azonosító az adott felhasználóként járjon el; a laborban használt engedélyezési szerver megtagadja az ilyen ügyfél
regisztrálását.

A szabályzat az EMA-n keresztül is ugyanígy működik. Bob az értékesítésen dolgozik, ezért az IdP csak ezt adja meg neki:
`notes:read` csak. Amikor `create_note` ezt kéri: `notes:write`, az ügynök
magasabb hozzáférési szintet próbál elérni, de az IdP továbbra is csak olvasási hozzáférést engedélyez, az ügynök pedig ezzel áll le:
`403 insufficient_scope` újrapróbálkozás helyett.

## Egyeztess a kiterjesztésről, és térj vissza az alapműködéshez, ha hiányzik

A kiterjesztések használata külön engedélyezendő: „A kiterjesztések használata külön engedélyezendő, alapértelmezés szerint soha nem aktívak”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Mindkét fél jelzi, mit támogat:

- Az ügyfél minden kérés
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`mezőjében felsorolja a kiterjesztést. Az
  átiratok minden egyes `tools/call`.
- kérésben megmutatják. Az EMA esetében az ügyfél ellenőrzi az MCP engedélyezési szerverének metaadataiban, hogy szerepel-e
  `urn:ietf:params:oauth:grant-profile:id-jag` a
  `authorization_grant_profiles_supported` (EMA 6. szakaszában), valamint az IdP
  metaadataiban, hogy szerepel-e `urn:ietf:params:oauth:token-type:id-jag` a
  `identity_chaining_requested_token_types_supported`.
- Ügyfél-hitelesítő adatok használatakor az engedélyezési szerver felsorolja a `client_credentials`
  a `grant_types_supported`mezőben. Az MCP-szerver a kiterjesztést a
  képességei között is meghirdetheti; a kiterjesztés ezt választhatónak, de `server/discover` ajánlottnak
  nevezi.

Ha valamelyik fél nem támogat egy kiterjesztést, „a támogatást nyújtó félnek
vagy vissza kell térnie az alapvető protokoll működéséhez, vagy megfelelő hibával el kell utasítania a kérést,
ha a kiterjesztés kötelező”
([Fokozatos működésromlás](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
A labor mindkét esetet teszteli:

| Helyzet | Az ügyfél művelete | Hozzáférés megadva |
| --- | --- | --- |
| Az engedélyezési szerver nem hirdeti meg az ID-JAG-profilt, az ügynöknek pedig van tartalék megoldása | Az alapvető engedélyezési kód folyamatát használja. Egyáltalán nem hívja meg az IdP-t. | Ugyanazt `notes:read` amit kért volna |
| Ugyanez, de az ügynök EMA-t követel meg | Hibát jelez `ExtensionUnavailable` mielőtt bármilyen tokenkérést küldene | Semmi |
| Az engedélyezési szerver nem támogatja a `client_credentials` | Hibát jelez `ExtensionUnavailable`. Nem küld hitelesítő adatokat. | Semmi |
| Az MCP-szerver nem hirdeti meg az ügyfél-hitelesítő adatok kiterjesztését | Továbbra is működik: az engedélyezési szerver metaadatai határozzák meg | `reports:read` csak ezt |

A visszaesés soha nem jelenti azt, hogy többet kérünk. A tartalékmegoldást használó ügyfél az
MCP-szerver által megadott hatóköröket kéri, nem pedig bármit, amit a kiterjesztés engedélyezhetett volna. Lásd a
[04-es átiratot](transcripts/04-extension-not-advertised.md).

## Keress metaadatokat útvonalat tartalmazó kibocsátóhoz

Az 1. bérlő kibocsátójának URL-je útvonalat tartalmaz: `https://auth.example.com/tenant1`. Kétféleképpen lehet egy
nevet elhelyezni egy ilyen URL-ben: `/.well-known/` ilyen

- **Útvonalba illesztés** a jól ismert nevet a gazdagép és az útvonal közé helyezi.
- **Útvonalhoz fűzés** a jól ismert nevet az útvonal után illeszti.

Útvonal-összetevőket tartalmazó kibocsátói URL-ek esetén az ügyfeleknek **KELL** az alábbi prioritási sorrendben
próbálkozniuk a végpontokkal”
([Engedélyezési szerver felderítése](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. OAuth 2.0 engedélyezési szerver metaadatai útvonalba illesztéssel:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID Connect felderítés útvonalba illesztéssel:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID Connect felderítés útvonalhoz fűzéssel:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Útvonal nélküli kibocsátó esetén, például az IdP-nél, az ügyfél először ezt próbálja:
`/.well-known/oauth-authorization-server` majd ezt:
`/.well-known/openid-configuration` a gyökérútvonalon.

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

A tesztkörnyezet mindhárom URL-en elérhetővé tudja tenni az 1. bérlő metaadatait. Emellett
a gazdagép gyökérútvonalán egy megtévesztő dokumentumot is kiszolgál, amely ezt nevezi meg kibocsátóként: `https://auth.example.com`
és egy `notes:admin` hatókört kínál. Az ügyfél az első `200`találatnál megáll, és soha nem
kéri le a gyökér-URL-t; továbbá elutasít minden olyan dokumentumot, amelynek `issuer` értéke nem pontosan
az általa felderített kibocsátó. A specifikáció szerint ha a kibocsátók eltérnek,
„az ügyfél **NEM** használhatja a metaadatokat”. Az MCP Python SDK ugyanígy állítja össze a
listát, és egy teszt összehasonlítja a kettőt. Lásd az
[05-ös átiratot](transcripts/05-pathful-issuer-discovery.md), ahol az első két
URL a következőt adja vissza: `404`.

## Ne számíts frissítési tokenre

A [frissítési tokenekre vonatkozó szabályok](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(a SEP-2207-ben) engedélyt adnak az ügyfeleknek, nem ígéretet tesznek. Az ügyfél "**HOZZÁADHAT** egy
`offline_access` paramétert a `scope` paraméterhez”, ha az engedélyezési szerver felsorolja
azt a `scopes_supported`mezőben, de "**NEM** feltételezheti, hogy frissítési tokeneket
adnak ki; az AS fenntartja a mérlegelés jogát”. Az MCP-szervereknek "**NEM KELLENE**" felsorolniuk ezt a
`offline_access` védett erőforrások metaadataiban.

Az 1. bérlő felsorolja a `offline_access` értéket és a `refresh_token` grantet, de ebben a
forgatókönyvben nem ad ki ilyet. Engedélyezi a `notes:read` értéket, a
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

ügyfél pedig nem próbálkozik újra további hatókörökkel, és nem küld olyan frissítési
kérést, amelyhez nincs tokenje. A hozzáférési token lejártakor újra engedélyezteti magát,
pontosan azokkal a hatókörökkel, amelyeket első alkalommal kért. Lásd a
[06-os átiratot](transcripts/06-refresh-token-declined.md).

A laborban mindenütt érvényes két kapcsolódó szabály:

- A frissítés soha nem bővíti a hatókört. Ha egy frissítési kérés az eredeti engedélyezésnél nagyobb hatókört kér, akkor
  a kérés elutasítást kap `invalid_scope`
  ([az RFC 6749 6. szakasza szerint](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  a frissítési token nem használható másik erőforráshoz, és minden cserélt frissítési token csak egyszer használható. Nagyobb hatókörhöz mindig újra meg kell kérni a felhasználó hozzájárulását.
  Mindig újra meg kell kérni a felhasználó hozzájárulását.
- Az EMA hozzáférési tokenjeihez nem jár frissítési token. Az engedélyezési szervernek
  „NEM KELLENE frissítési tokent visszaadnia” ID-JAG esetén, az ügyfél pedig új
  ID-JAG-et kap, amikor lejár a hozzáférési token
  ([ID-JAG 4.4.3. szakasz](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Ellenőrizz három különböző kibocsátót

A „kibocsátó” három külön ellenőrzésben is előfordul, és mindegyik más-más
támadást állít meg:

| Ellenőrzés | Összehasonlítás | Ezzel | Szabály | Eltérés esetén |
| --- | --- | --- | --- | --- |
| Metaadatokban szereplő kibocsátó | `issuer` a metaadat-dokumentumban | Az a kibocsátó, amelyből az URL-t összeállítottad | [RFC 8414, 3.3. szakasz](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Ne használd a metaadatokat |
| Az engedélyezési válasz kibocsátója | `iss` az alkalmazásodhoz visszairányított válaszban | Az a kibocsátó, ahová a felhasználót küldted | [RFC 9207, 2.4. szakasz](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Ne váltsd be a kódot, és ne jelenítsd meg a hibát |
| A hozzáférési token kibocsátója | `iss` a tokenben szereplő claim | Az MCP-szerver saját engedélyezési szervere | [RFC 9068, 4. szakasz](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

A második ellenőrzés egy keverési támadást állít meg, amelyben egy rosszindulatú engedélyezési szerver
ráveszi az alkalmazásodat, hogy egy másik szerver kódját küldje el neki. Az MCP-ügyfeleknek "**KÖTELEZŐ**
alkalmazniuk az RFC 9207 2.4. szakaszában előírt ellenőrzést, mielőtt továbbítanák az
engedélyezési kódot bármely tokenvégpontnak”, és egyszerű karakterlánc-összehasonlítást kell használniuk,
kis- és nagybetűk egységesítése, illetve záró perjel normalizálása nélkül
([Az engedélyezési válasz ellenőrzése](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` a válaszban | Az ügyfél művelete |
| --- | --- | --- |
| `true` | Jelen van | Összehasonlítás a rögzített kibocsátóval |
| `true` | Hiányzik | A válasz elutasítása |
| `false` vagy hiányzik | Jelen van | Összehasonlítás a rögzített kibocsátóval |
| `false` vagy hiányzik | Hiányzik | Folytatás |

A labor tesztjei a táblázat minden sorát ellenőrzik az MCP Python SDK-val
`validate_authorization_response_iss`szemben, és igazolják, hogy eltérés esetén leáll
az ügyfél, mielőtt bármilyen tokenkérést küldene. Az
[MCP-biztonság](../../02-Security/samples/cimd-dcr-auth/README.md) TypeScript-példában ugyanezek az
ellenőrzések szerepelnek:
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„a kibocsátó eltérése esetén a tokenváltás előtt le kell állni”.

> [!WARNING]
> A token alanya nem árulja el, hogy ki bocsátotta ki. Az ID-JAG és a hozzáférési
> token is egyaránt `00u-alice`valakiről szól. Mindig ellenőrizd `iss`, `aud`az alanyt és a kibocsátót `typ`
> együtt, és csak az általad beállított kibocsátókban bízz.

## Regisztrálj egyszer minden engedélyezési szerverhez

Azoknak az ügyfeleknek, amelyek minden lehetőséget támogatnak, "**KELLENE**" ebben a sorrendben regisztrálniuk:
([Ügyfélregisztráció](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Az adott engedélyezési szerverhez előre regisztrált ügyféladatok.
2. Ügyfélazonosító-metaadatdokumentum (CIMD), ha az engedélyezési szerver beállította
   `client_id_metadata_document_supported`.
3. Dinamikus ügyfélregisztráció (DCR), amely elavult, de a
   visszamenőleges kompatibilitás érdekében megmaradt.
4. Kérdezd meg a felhasználót.

A hitelesítő adatok ahhoz az engedélyezési szerverhez tartoznak, amely kiadta őket. Az ügyfeleknek
"**KÖTELEZŐ** ezeket a hitelesítő adatokat ahhoz a konkrét engedélyezési szerverhez társítaniuk,
amely kiadta őket, az engedélyezési szerver `issuer` azonosítója” alapján, és
"**TILOS** másik engedélyezési szervertől származó ügyfél-hitelesítő adatokat újra felhasználniuk”
(ugyanazon az oldalon, az Authorization Server Binding résznél).

A [07-es átiratban](transcripts/07-client-registration.md), a jegyzeteket kezelő szerver
az 1. bérlőről a 2. bérlőre vált. Három asztali ügyfél rendelkezik olyan `notes-desktop`,
adatokkal, amelyeket az 1. bérlő adott ki, ezért egyik sem küldi el azokat a 2. bérlőnek:

- A CIMD-ügyfél a HTTPS-alapú ügyfél-azonosítóját használja, amely bármely, CIMD-t támogató engedélyezési szerveren működik. Soha nem hívja meg a regisztrációs végpontot.
  A DCR-ügyfél, amely kihagyja a
- mezőt, elutasításra kerül, mert az OIDC `application_type` ezt úgy kezeli, mint
  egy `web` alkalmazás pedig nem használhat loopback átirányítási URI-t. A DCR `web` ügyfeleknek
  KÖTELEZŐ "**megfelelő** értéket megadniuk. `application_type`".
- Az a DCR-ügyfél, amely elküldi a `application_type: "native"` mezőt, sikerrel jár, és elmenti az
  új ügyfél-azonosítót a 2. bérlő kibocsátójához.

A DCR sem tud szolgáltatási identitást létrehozni. A laborban használt engedélyezési szerver csak nyilvános ügyfeleket regisztrál, amelyek a
és `authorization_code` grant típusokat használják; egy CIMD-dokumentum pedig nem adhat magának
`refresh_token` ilyen jogosultságot.
`client_credentials`.

## Küldj olyan kérésmetaadatokat, amelyeket a szerver ellenőrizni tud

Az átiratok minden MCP-kérése tartalmazza a `Mcp-Method` és `Mcp-Name`
fejléceket a JSON-RPC törzse mellett
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
A tesztkörnyezet MCP-szervere ellenőrzi a tokent, majd elutasítja azt a kérést, amelynek fejlécei
ellentmondanak a törzsnek: HTTP `400` és JSON-RPC-hibával, `-32020`mielőtt
bármilyen eszközt futtatna. Az
ügyfél minden `_meta` kérésben elküldi a protokoll verzióját és az ügyfél adatait a
mezőben, mert ezeket egyetlen munkamenet sem őrzi meg.

## Futtasd a labort

Kövesd a [Python-megoldást](solution/python/README.md) a beállításhoz, majd futtasd a
demót innen: `solution/python`:

```powershell
python -W error demo.py
```

A demó nyolc forgatókönyvet futtat, és egyetlen JSON-jelentést ír ki. A véglegesített HTTP-
átiratok ugyanazokat a kéréseket mutatják be a hálózaton:

| Átirat | Mire figyelj |
| --- | --- |
| [01 Felhasználó nevében történő delegálás](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` a visszairányításkor, magasabb hozzáférési szintre lépés a `notes:read notes:write` |
| [02 Ügyfél-hitelesítő adatok](transcripts/02-client-credentials.md) | Ügyfélállítás, `sub` értéke megegyezik `client_id`, `403 user_delegation_required` |
| [03 Vállalati felügyeletű engedélyezés](transcripts/03-enterprise-managed-authorization.md) | Tokenváltás `audience`, JWT bearer grant, az MCP-szerver elutasítja az ID-JAG-et |
| [04 Nincs meghirdetve a kiterjesztés](transcripts/04-extension-not-advertised.md) | Nincs IdP-kérés, visszaesés az engedélyezési kód folyamatára |
| [05 Útvonalat tartalmazó kibocsátó felderítése](transcripts/05-pathful-issuer-discovery.md) | Két `404` válasz, majd metaadatok a harmadik URL-en |
| [06 A frissítési token elutasítva](transcripts/06-refresh-token-declined.md) | `offline_access` kért, `notes:read` engedélyezett, újraengedélyezés |
| [07 Ügyfélregisztráció](transcripts/07-client-registration.md) | CIMD, egy elutasított DCR-kérelem, majd `application_type` `native` |

### Várt kimenet

A jelentés itt rövidítve van: egyes kulcsok kimaradtak, és minden megjelenített érték
pontosan megegyezik a demóéval. Egy teszt ezt a blokkot összeveti a következővel: `demo.py`.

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

## A működés ellenőrzése

A következőből: `solution/python`, futtasd:

```powershell
python -W error -m pytest -q
```

33 sikeres tesztet várj. Minden teszt egy auditálással zárul, amely beolvassa a kérés
naplóját, ellenőrzi az összes kiadott vagy elfogadott tokent, és összeveti azokat a
konfigurációból származó korlátozásokkal: az egyes MCP-szerverek által meghatározott hatókörökkel, minden
szolgáltatás engedélyezett hatóköreivel és az egyes csoportok IdP-szabályzatával. A frissítést is ellenőrzi
az alapjául szolgáló engedélyezés szerint. Így egyetlen teszt sem mehet át úgy, hogy valamelyik folyamat észrevétlenül
kiterjeszti a hozzáférést, egy metateszt pedig bizonyítja, hogy az audit az ilyen kiterjesztések minden típusát észleli.

| Kritérium | Teszt |
| --- | --- |
| Az ID-JAG-váltási diagram kibocsátói és közönségértékei megfelelnek a valódi tokeneknek | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Az ügyfél-hitelesítő adatok szerződésdiagramjának kibocsátói és közönségértékei megfelelnek a valódi tokeneknek | `test_c1_client_credentials_contract_issuers_and_audiences` |
| A szolgáltatásazonosság és a felhasználói delegálás táblázata megfelel a tesztadatoknak | `test_c2_service_identity_versus_user_delegation_table` |
| Csak helyi metaadatok, letiltott socketekkel | `test_c3_all_metadata_comes_from_local_fixtures` |
| Elérési útvonalat tartalmazó kibocsátó: beszúrás, majd hozzáfűzés, a SEP-2351 sorrendjében | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Az engedélyezési kiszolgáló elutasít egy frissítési tokent, az ügyfél pedig ugyanazokkal a hatókörökkel újraengedélyeztet | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Felhasználói delegálás PKCE-vel és `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Három különböző közönség, és az MCP-szerver soha nem fogad el ID-JAG-t | `test_c1_id_jag_exchange_issuers_and_audiences` |
| A nem megfelelő közönségnek szóló tokent elutasítja | `test_wrong_audience_token_rejected` |
| Visszaesés, ha az EMA nincs meghirdetve | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Az ügyfél-hitelesítő adatok nem támogatottak | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` az eltérést elutasítja a tokencsere-kérés előtt | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Három különálló kibocsátóellenőrzés | `test_three_issuer_checks_are_distinct` |
| A frissítés soha nem bővíti a hatókört | `test_refresh_never_broadens_scope` |
| Az EMA új ID-JAG-gel újít meg, nem frissítési tokennel | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Az engedélyezési kiszolgáló elutasítja a hibás ID-JAG-ket: nem megfelelő `aud`, `resource`, `client_id`, `typ`, vagy aláírókulcs, lejárt, nincs alanya, illetve a hatóköre túlterjed az ID-JAG hatókörén | `test_as_rejects_id_jag_claim_violations` |
| Az IdP a csoportszabályzatot és a közönségre vonatkozó szabályokat alkalmazza a tokenváltáskor | `test_idp_enforces_policy_on_token_exchange` |
| Az ügyfél-hitelesítő adatok az egyes szolgáltatások engedélyezett hatókörén belül maradnak | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Mindkét tokenvégpont HTTP 400-at ad vissza, ha több ügyfél-hitelesítési módszert használnak `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` és `Mcp-Name` meg kell egyeznie a törzzsel | `test_mcp_request_headers_must_match_body` |
| Kibocsátóhoz kötött hitelesítő adatok | `test_credentials_keyed_by_issuer_after_server_moves` |
| Regisztrációs sorrend, CIMD és DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Az MCP Python SDK-szolgáltatói a tesztadatokkal működnek | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Az audit észleli a kiterjesztést | `test_audit_detects_each_kind_of_broadening` |
| Az átiratok és ez a README megfelelnek a tesztadatoknak | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

A [TypeScript-port](solution/typescript/README.md) teszteket futtat a
ugyanazzal az audittal. A következőből: `solution/typescript`, futtasd `npm ci`, `npm run build`és
`npm test`. Lefedik a három közönséget, a nem megfelelő közönség elutasítását, a
visszaesést és annak szabályos hibakezelését, az RFC 9207 szerinti `iss` eltérést, az elutasított
frissítési tokent, az elérési útvonalat tartalmazó felderítést és a kibocsátóhoz kötött hitelesítő adatokat.

## Próbáld ki valódi bérlővel

Ha valódi identitásszolgáltatóval szeretnéd megismételni a laborfeladatot, először ellenőrizd a közzétett
metaadatait. Keresd a következőt: `authorization_grant_profiles_supported` az MCP
engedélyezési kiszolgálóján és `identity_chaining_requested_token_types_supported`
az IdP-n. Ha valamelyik hiányzik, a szolgáltató nem támogatja az EMA-t, ezért az ügyfélnek
vissza kell állnia a 04-es átiratban bemutatott megoldásra. Ezután hasonlítsd össze a dekódolt tokeneket
a következő táblázattal: [A laborfeladat összes tokenje](#every-token-in-the-lab).

> [!NOTE]
> Ezt a laborfeladatot nem futtattuk Microsoft Entra ID-val, Okta-val vagy más
> hostolt IdP-vel. Nem ellenőrzött, hogy egy adott szolgáltató ad-e ki ID-JAG-ket, illetve milyen állításokkal.
> **NEM ELLENŐRZÖTT** itt. Az [Entra ID-ról szóló lecke](../mcp-security-entra/README.md)
> bemutat egy valódi bérlővel működő felhasználói delegálási beállítást.

## Amit ez a laborfeladat nem ellenőriz

Ezek kívül esnek a tesztek hatókörén, és mindegyik **NEM ELLENŐRZÖTT**:

- A valódi identitásszolgáltatók működése, beleértve a Microsoft Entra ID-t és az Okta-t.
- Valódi hálózati kommunikáció és TLS. Minden kérés folyamaton belüli függvényhívás.
- A Python-laborfeladatnak azok a részei, amelyeket a TypeScript-port nem ismétel meg, például
  az SDK-szolgáltatói tesztek, valamint a CIMD- és DCR-regisztráció. Ezeket a README sorolja fel.
- A README Markdown-ellenőrzése és Mermaid-megjelenítése.
- Teljes MCP-szervermegfelelőség. A tesztadatokat használó szerver csak a következőre válaszol: `tools/call` kizárólag.
  A képességobjektuma megegyezik azzal, amit egy `server/discover` eredmény tartalmazna,
  de nem szolgálja ki a `server/discover` metódust.
- SAML-állítások vagy IdP-frissítési tokenek tokenváltási alanyként való használata.
- Éles környezethez szükséges kulcskezelés. A tesztadatok futáskor eldobható kulcsokat hoznak létre.

## Kapcsolódás más leckékhez

- [MCP-biztonság](../../02-Security/README.md) bemutatja az MCP OAuthját, és tartalmazza a
  TypeScript CIMD- és DCR-példát.
- [Az Entra ID](../mcp-security-entra/README.md) általános Entra hozzáférési
  tokeneket ad ki felhasználói delegáláshoz. Az ID-JAG-váltást nem mutatja be.
- [OAuth 2.0 demó](../mcp-oauth2-demo/README.md) egy Spring-alapú engedélyezési
  kiszolgálót futtat a következővel: `client_credentials`. Ez megelőzi az ügyfél-hitelesítő adatok
  kiterjesztésének szerződését, például az ügyfélállítás közönségértékét.

## Források eredete

Ellenőrizve: 2026-12-03, az alábbi közzétett oldalak alapján. Mindkét engedélyezési
kiterjesztés a következőként szerepel: **Stabil** a
[kiterjesztések áttekintésében](https://modelcontextprotocol.io/extensions/overview).

### Normatív források

| Téma | Forrás | Állapot |
| --- | --- | --- |
| EMA: tokenváltás `audience` és `resource` (KÖTELEZŐ), a hozzáférési token közönségértéke (KÖTELEZŐ), felderítés a következőn keresztül: `authorization_grant_profiles_supported` | [EMA-áttekintés](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA-specifikáció, 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 4., 5.1. és 6. szakasz | SEP-990, stabil |
| ID-JAG-formátum, `typ` `oauth-id-jag+jwt`, nincs frissítési token (NEM KELLENE), IdP-metaadatok | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 4.4.1., 4.4.3. és 7. szakasz | IETF Internet-Draft |
| Ügyfél-hitelesítő adatok: állítás `iss`, `sub`és `aud` (csak a kibocsátó), ügyfélképesség a következőben: `_meta`, opcionális szerverhirdetés | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specifikáció, 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabil |
| A kiterjesztések használata opcionális; nem támogatott esetben állj vissza vagy utasítsd el | [Kiterjesztések áttekintése](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Aktuális |
| Az elérési útvonalat tartalmazó kibocsátó felderítési sorrendje (KÖTELEZŐ), pontos metaadat-kibocsátó (KÖTELEZŐ) | [Engedélyezési kiszolgáló felderítése](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (LEHET), ne feltételezz frissítési tokent (TILOS), nem szerepelhet az erőforrás-metaadatokban (NEM KELLENE) | [Frissítési tokenek](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| A magasabb jogosultságú kérés a hatókörök unióját kéri | [Magasabb jogosultságú engedélyezési folyamat](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Engedélyezési válasz `iss` érvényesítése (KÖTELEZŐ), normalizálás nélkül (TILOS) | [Engedélyezési válasz érvényesítése](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Regisztrációs sorrend (KELLENE), `application_type` (KÖTELEZŐ), kibocsátóhoz kötött hitelesítő adatok (KÖTELEZŐ) | [Ügyfélregisztráció](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; a DCR elavult |
| A frissítés nem bővítheti a hatókört | [RFC 6749, 6. szakasz](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| A metaadat-URL-eknek és a kibocsátónak egyezniük kell | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 3.1. és 3.3. szakasz | RFC |
| Hozzáférési token `typ` `at+jwt` és `iss` és `aud` ellenőrzések | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 4. szakasz | RFC |
| Tokenváltás, JWT bearer engedélyezési típus és ügyfélállítások, PKCE, erőforrás-azonosítók, védett erőforrások metaadatai | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Laborfeladat gyakorlata, nem specifikáció

- A `user_delegation_required` hiba és az a szabály, hogy a szolgáltatástokenek nem
  hívhatnak felhasználói eszközöket, a laborfeladat szerverházirendjének részei.
- Az IdP csoportszabályzata, a szolgáltatásonkénti engedélyezett hatókörök és az
  engedélyezési kiszolgáló döntése a következő elhagyásáról: `offline_access` a tesztadatok beállításai.
- Biztonságos gyakorlat, ha az elutasított frissítési token után ugyanazokkal a hatókörökkel engedélyeztetünk újra; ez a fenti TILOS szabályból
  következik. A specifikáció nem írja elő, hogy az ügyfélnek mit kell tennie ezután.
  A specifikáció nem írja elő, hogy az ügyfélnek mit kell tennie ezután.
- A felhasználói alannyal egyező ügyfél-azonosító elutasítása, az újrajátszott
  állítások elutasítása, valamint az állítások élettartamának 300 másodpercre korlátozása megerősítési
  intézkedések.
- `X-Fixture-User` böngésző-munkamenetet helyettesít. A valódi engedélyezési kiszolgálók
  sütiket és bejelentkezési oldalt használnak.

Vissza a következőhöz: [Haladó témák](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Kto vydal tento token a pre koho je určený?

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Každý prístupový token odpovedá na dve otázky: kto ho vydal a pre koho je určený. V
tomto laboratórnom cvičení spustíte vedľa seba tri spôsoby získania tokenu pre server MCP,
na lokálnych testovacích dátach. Potom si prečítate vydavateľa (`iss`), subjekt
(`sub`), a publikum (`aud`), a uvidíte, ako servery odmietnu tokeny, ktoré
nesprávne odpovedajú na ktorúkoľvek z týchto otázok.

Predstavte si kancelársku budovu. A **návštevnícka karta** predstavuje delegovanie používateľa: recepcia
ju vytlačí pre jedného hosťa na jedno poschodie, keď sa hosť prihlási. A **dodávkové
povolenie na vjazd** predstavuje prihlasovacie údaje klienta: vpustí vozidlo, ale nestojí za ním žiadna osoba,
takže nemôže otvoriť kanceláriu nikoho iného. An **zamestnanecký preukaz** vydaný centrálou
je autorizácia spravovaná podnikom (EMA): centrála sa zaručuje za
zamestnanca a miestna recepcia vymení tento list za preukaz na poschodie. Nikto
nepoužíva list z centrály na priame otváranie dverí.

Toto laboratórne cvičenie pokrýva dve stabilné rozšírenia autorizácie, jednu zmenu v spôsobe, akým klienti
vyhľadávajú metadáta, a kontroly zabraňujúce zneužitiu tokenov:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabilné)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabilné)
- [zisťovanie autorizačného servera](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  pre vydavateľov s cestou (SEP-2351)
- [obnovovacie tokeny](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ktoré autorizačný server môže odmietnuť vydať (SEP-2207)
- kontroly vydavateľa v autorizačnej odpovedi
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), a poverenia klienta
  uchovávané pre každého vydavateľa osobitne

> [!IMPORTANT]
> Všetko v tomto cvičení slúži na výučbu. Poskytovateľ identity, autorizačné
> servery a servery MCP sú objekty Python, ktoré podpisujú tokeny jednorazovými
> kľúčmi ES256 a používajú pevne nastavené hodiny. Požiadavky nikdy neopustia proces. Nekopírujte
> testovacie dáta do produkcie. Namiesto toho použite svojho poskytovateľa identity a súpravu SDK MCP.

## Ciele vzdelávania

- Znázorniť tri postupy: delegovanie používateľa pomocou autorizačného kódu a PKCE,
  komunikáciu medzi strojmi (M2M) pomocou rozšírenia prihlasovacích údajov klienta a
  výmenu identity za prístupový token v rámci EMA.
- Určiť vydavateľa, subjekt a publikum každého tokenu v jednotlivých postupoch a
  vysvetliť, prečo majú token ID, ID-JAG a prístupový token tri
  rôzne publiká.
- Rozlíšiť identitu služby od používateľa delegovaného prostredníctvom podnikového
  poskytovateľa identity (IdP).
- Zistiť, keď autorizačný server neoznamuje rozšírenie, a vrátiť sa
  k základnému postupu alebo bezpečne zlyhať.
- Vytvárať adresy URL metadát pre vydavateľa s cestou v poradí, ktoré vyžaduje MCP.
- Spracovať situáciu, keď autorizačný server odmietne vydať obnovovací token,
  bez žiadania o širší prístup.
- Rozlíšiť tri kontroly vydavateľa: vydavateľa v metadátach, vydavateľa v autorizačnej odpovedi
  a vydavateľa prístupového tokenu.
- Uchovávať prihlasovacie údaje klienta podľa vydavateľa autorizačného servera a registrovať ich v
  odporúčanom poradí.

## Predpoklady

Prečítajte si časti o OAuth v [zabezpečení MCP](../../02-Security/README.md). Lekcia o
[Entra ID](../mcp-security-entra/README.md) a
[ukážka OAuth 2.0](../mcp-oauth2-demo/README.md) predstavujú skutočného tenanta a autorizačný server Spring.
Toto laboratórne cvičenie nepotrebuje ani jedno z nich.

| Jazyk | Prostredie | Verzia SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v jazyku Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Žiadne; TypeScript `6.0.3` na zostavenie | [Riešenie v jazyku TypeScript](solution/typescript/README.md) |
| HTTP | Ľubovoľný prehliadač Markdown | Žiadne | [Prepisy](#run-the-lab) |

Nie sú potrebné cloudové zdroje, účty ani prístup k sieti. Port TypeScript
spúšťa základný kontrakt s rovnakými lokálnymi vydavateľmi. Neopakuje
každý test v Pythone; pozrite si jeho súbor README.

Vyhraďte si 60 až 90 minút.

## Zoznámte sa so stranami

| Strana | Identifikátor | Úloha |
| --- | --- | --- |
| Podnikový IdP | `https://idp.example.com` | Prihlasuje používateľov a vydáva tokeny ID a ID-JAG |
| Autorizačný server MCP, tenant 1 | `https://auth.example.com/tenant1` | Vydáva prístupové tokeny pre oba servery MCP. Jeho vydavateľ obsahuje cestu. |
| Autorizačný server MCP, tenant 2 | `https://auth.example.com/tenant2` | Používa sa iba pri presune servera poznámok |
| Server MCP A | `https://mcp.example.com/notes` | Nástroje na prácu s poznámkami: `list_my_notes`, `create_note`, `index_stats` |
| Server MCP B | `https://mcp.example.com/reports` | Nástroj na tvorbu správ: `nightly_summary` |
| Používatelia | `00u-alice` (financie), `00u-bob` (predaj) | Podnikové pravidlá povoľujú finančnému oddeleniu čítanie aj zápis, predaju iba čítanie |

Klientmi sú `notes-desktop` (desktopová aplikácia, do ktorej sa prihlasuje používateľ),
`notes-agent` (agent AI, za ktorého sa zaručuje podnikový IdP), a dve služby
bez používateľa: `notes-indexer` a `nightly-report-bot`.

## Tri spôsoby získania prístupového tokenu

### Delegovanie používateľa pomocou autorizačného kódu a PKCE

Toto je základný postup MCP. Alice používa desktopovú aplikáciu. Aplikácia odošle jej prehliadač
na autorizačný server MCP s výzvou PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) a `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) označujúci
server MCP. Vrátený prístupový token sa vzťahuje na Alicu a je určený pre tento konkrétny
server.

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

Keď `create_note` vráti `403 insufficient_scope`, aplikácia spustí postup
[zvýšenia oprávnení](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
a požiada o zjednotenie predtým požadovaných oprávnení a oprávnení, ktoré výzva
uvádza (SEP-2350). Pozrite si [prepis 01](transcripts/01-user-delegation.md).

### Komunikácia medzi strojmi pomocou rozšírenia prihlasovacích údajov klienta

Nočná úloha nemá používateľa. Svoju identitu preukazuje podpísaným tvrdením klienta
o identite ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) a používa
grant `client_credentials` . Nepoužíva sa prehliadač ani obrazovka súhlasu.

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

Pozrite si [prepis 02](transcripts/02-client-credentials.md). Ukazuje aj
`notes-indexer`, druhú službu, ktorá sa overuje pomocou tajného kľúča klienta.

### Autorizácia spravovaná podnikom

Alice sa už prihlásila do agenta AI prostredníctvom IdP svojej spoločnosti, takže agent
má jej token ID. Agent požiada IdP o výmenu tohto tokenu ID za
grant JWT autorizácie pomocou tvrdenia identity (ID-JAG) pomocou výmeny tokenov
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Potom predloží
ID-JAG autorizačnému serveru MCP pomocou grantu nosiča JWT. Alice neuvidí
obrazovku súhlasu a pravidlá IdP rozhodnú o tom, čo agent môže robiť.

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

Pozrite si [prepis 03](transcripts/03-enterprise-managed-authorization.md). Jeho
posledná požiadavka odošle ID-JAG priamo serveru MCP, ktorý ho odmietne.

## Prečítajte si vydavateľa a publikum každého tokenu

### Vydavatelia a publiká pri výmene ID-JAG

Tri tokeny, dvaja vydavatelia, tri publiká. Každý token je platný iba pre
nasledujúci krok. Označenia sú skutočné hodnoty tvrdení z testovacieho prostredia a test
ich porovnáva s tokenmi prenášanými v požiadavkách.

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

- Token **ID**'má ako publikum klienta SSO (`notes-agent-sso`). Dokazuje, že sa
  Alice prihlásila do agenta. Nikde inde sa nedá použiť.
- Token **ID-JAG**'má ako publikum vydavateľa autorizačného servera MCP. Špecifikácia EMA
  uvádza, že pri výmene tokenov `audience` "**MUST** ide o identifikátor vydavateľa
  Resource Authorization Server" a `resource`, ak je nastavené,
  "**MUST** ide o identifikátor zdroja servera MCP"
  ([časť 4 špecifikácie EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Prístupový **token**'má ako publikum server MCP. Autorizačný server
  "**MUST**" obmedziť ho „na server MCP určený tvrdením `resource` v ID-JAG“
  v ID-JAG“ (časť 5.1 špecifikácie EMA).

Server MCP prijíma iba `at+jwt` tokeny
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) od vlastného
autorizačného servera, pričom sám server je ich publikom. Preto nikdy neprijme
ID-JAG, hoci je Alice subjektom oboch tokenov.

### Vydavatelia a publiká v kontrakte prihlasovacích údajov klienta

V M2M klient vydáva vlastné tvrdenie a nikde sa nevyskytuje používateľ.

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

Rozšírenie prihlasovacích údajov klienta uvádza, že tvrdenie má ako `iss` a `sub` hodnoty
ID klienta a jeho `aud` je identifikátor vydavateľa autorizačného servera „ako
jedinú hodnotu“, nie adresu URL koncového bodu tokenu
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Testovacie prostredie odmietne tvrdenie adresované koncovému bodu tokenu a tiež
odmietne opätovne prehrané tvrdenie.

### Všetky tokeny v laboratórnom cvičení

| Token | Vydavateľ (`iss`) | Subjekt (`sub`) | Publikum (`aud`) | Koná v mene | Overuje |
| --- | --- | --- | --- | --- | --- |
| Prístupový token delegovania používateľa | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice prostredníctvom `notes-desktop` | servera MCP A |
| Tvrdenie klienta | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Nikoho. Dokazuje identitu klienta. | autorizačný server MCP |
| Prístupový token prihlasovacích údajov klienta | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Samotná služba | servera MCP B |
| Token ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, ktorá sa prihlasuje do agenta | agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice prostredníctvom `notes-agent` | autorizačného servera MCP |
| Prístupový token EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice prostredníctvom `notes-agent` | servera MCP A |

Token určený pre server B sa odmietne na serveri A. Rovnako sa odmietne token s oboma
servermi vo svojom publiku, token z tenanta 2, token označujúci koreňového vydavateľa
`https://auth.example.com`, ako aj token, ktorého platnosť vypršala. Každý z nich dostane
`401 invalid_token`.

## Identita služby verzus delegovanie používateľa

Obe rozšírenia obchádzajú prehliadač, takže sa dajú ľahko zameniť. Rozdiel je v tom,
koho sa token týka. Tu `notes-indexer` používa prihlasovacie údaje klienta a
`notes-agent` používa EMA pre ten istý server poznámok.

| Otázka | Prihlasovacie údaje klienta (identita služby) | Autorizácia spravovaná podnikom (delegovanie používateľa) |
| --- | --- | --- |
| Rozšírenie | `io.modelcontextprotocol/oauth-client-credentials` (Stabilné) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabilné) |
| Kto ho spúšťa | Naplánovaná úloha bez prítomného používateľa | Alice prostredníctvom agenta AI, do ktorého sa prihlásila |
| Kto sa zaručuje za volajúceho | Samotný klient pomocou tajného kľúča alebo podpísaného tvrdenia | Podnikový IdP pomocou ID-JAG o Alici |
| Grant na autorizačnom serveri MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Presmerovanie prehliadača | Žiadne | Žiadne. Agent nikdy nenavštívi autorizačný koncový bod autorizačného servera MCP. |
| Prístupový token `sub` | `notes-indexer`, klient | `00u-alice`, používateľ |
| Prístupový token `client_id` | `notes-indexer` | `notes-agent` |
| Prístupový token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Kto obmedzuje rozsahy oprávnení | Povolený rozsah autorizačného servera pre daného klienta (`notes:read`) | Pravidlá IdP pre skupinu používateľa a potom autorizačný server |
| `list_my_notes` (koná v mene používateľa) | 403 `user_delegation_required` | 200, koná v mene `00u-alice` |
| `index_stats` (nástroj služby) | 200, bez používateľa: služba koná sama za seba | 200, konajúci v mene `00u-alice` |
| Obnovovací token | Žiadny. Vyžiadajte si nový token s rovnakými prihlasovacími údajmi. | Žiadny. Získajte nový ID-JAG od IdP. |

Token s povereniami klienta má `sub` rovné `client_id`. Server notes
to považuje za „žiadneho používateľa“ a odmieta nástroje, ktoré konajú v jeho mene. Ide o
pravidlo servera v tomto laboratórnom prostredí, nie o pravidlo rozšírenia. Váš server rozhoduje, ktoré
nástroje môže služba volať. Nikdy nedovoľte, aby ID klienta, ktoré náhodou zodpovedá používateľovmu
subjektu, konalo ako tento používateľ; autorizačný server v tomto laboratórnom prostredí odmieta
zaregistrovať takého klienta.

Pravidlá fungujú rovnako aj cez EMA. Bob pracuje v obchodnom oddelení, preto mu IdP poskytne
`notes:read` iba na čítanie. Keď `create_note` požiada o `notes:write`, agent podnikne ďalší
krok, IdP však stále povoľuje iba čítanie a agent skončí s chybou
`403 insufficient_scope` namiesto opakovania pokusu.

## Vyjednávanie o rozšírení a náhradný postup, keď chýba

Rozšírenia sa aktivujú na základe voľby: „Rozšírenia sa aktivujú na základe voľby a nikdy nie sú predvolene aktívne“
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Každá strana uvedie, čo podporuje:

- Klient uvádza rozšírenie v poli
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`.
  Prepisy ho zobrazujú v každom `tools/call`.
- V prípade EMA klient kontroluje metadáta autorizačného servera MCP, či obsahujú
  `urn:ietf:params:oauth:grant-profile:id-jag` v
  `authorization_grant_profiles_supported` (časti 6 EMA), a v metadátach IdP hľadá
  metadáta pre `urn:ietf:params:oauth:token-type:id-jag` v
  `identity_chaining_requested_token_types_supported`.
- V prípade poverení klienta autorizačný server uvádza `client_credentials`
  v `grant_types_supported`. Server MCP môže toto rozšírenie uviesť aj vo svojich
  schopnostiach, ktoré rozšírenie označuje za voliteľné, ale `server/discover` odporúčané
  .

Ak jedna strana rozšírenie nepodporuje, „strana, ktorá ho podporuje, musí buď
prejsť na správanie základného protokolu, alebo odmietnuť požiadavku s
príslušnou chybou, ak je rozšírenie povinné“
([Šetrné zníženie úrovne](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratórne prostredie testuje oba výsledky:

| Situácia | Čo urobí klient | Udelený prístup |
| --- | --- | --- |
| Autorizačný server neuvádza profil ID-JAG a agent má náhradný postup | Použije základný tok autorizačného kódu. IdP vôbec nekontaktuje. | Rovnaké `notes:read` o ktoré by požiadal |
| Rovnaké, ale agent vyžaduje EMA | Vyvolá chybu `ExtensionUnavailable` skôr, než odošle akúkoľvek požiadavku na token | Nič |
| Autorizačný server nepodporuje `client_credentials` | Vyvolá chybu `ExtensionUnavailable`. Nepošlú sa žiadne poverenia. | Nič |
| Server MCP neuvádza rozšírenie poverení klienta | Stále funguje: rozhodujú metadáta autorizačného servera | `reports:read` iba |

Náhradný postup nikdy neznamená žiadosť o viac. Klient pri náhradnom postupe žiada o
rozsahy, ktoré pomenoval server MCP, nie o čokoľvek, čo by mohlo povoliť rozšírenie. Pozrite si
[prepis 04](transcripts/04-extension-not-advertised.md).

## Vyhľadanie metadát vydavateľa s cestou

Vydavateľ nájomníka 1 má cestu: `https://auth.example.com/tenant1`. Existujú dva
spôsoby, ako vložiť `/.well-known/` názov do takejto adresy URL:

- **Vloženie do cesty** umiestni známy názov medzi hostiteľa a cestu.
- **Pripojenie k ceste** pridá známy názov za cestu.

V prípade adries URL vydavateľa s komponentmi cesty „klienti **MUST** vyskúšať koncové body v tomto
poradí“
([Vyhľadávanie autorizačného servera](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadáta autorizačného servera OAuth 2.0 s vložením do cesty:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Vyhľadávanie OpenID Connect s vložením do cesty:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Vyhľadávanie OpenID Connect s pripojením k ceste:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

V prípade vydavateľa bez cesty, ako je IdP, klient skúsi
`/.well-known/oauth-authorization-server` a potom
`/.well-known/openid-configuration` v koreňovom adresári.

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

Testovacie prostredie môže poskytovať metadáta nájomníka 1 na ktorejkoľvek z troch adries URL. Poskytuje aj
falošné údaje v koreňovom adresári hostiteľa, ktoré uvádzajú vydavateľa `https://auth.example.com`
a ponúkajú `notes:admin` rozsah. Klient sa zastaví pri prvom `200`, nikdy
nepožaduje koreňovú adresu URL a odmieta každý dokument, ktorého `issuer` nie je presne
vydavateľ, ktorého vyhľadal. Špecifikácia hovorí, že ak sa vydavatelia líšia,
„klient **MUST NOT** použiť metadáta“. MCP Python SDK zostavuje rovnaký
zoznam a test tieto dva porovnáva. Pozrite si
[prepis 05](transcripts/05-pathful-issuer-discovery.md), kde prvé dve
adresy URL vracajú `404`.

## Nespoliehajte sa na obnovovací token

Pravidlá pre [obnovovacie tokeny](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) udeľujú klientom oprávnenie, nie prísľub. Klient "**MAY** pridať
`offline_access` do parametra `scope` keď autorizačný server uvádza
v `scopes_supported`, a "**MUST NOT** predpokladať, že obnovovacie tokeny budú
vydané; AS si ponecháva právo rozhodnúť“. Servery MCP "**SHOULD NOT**" uvádzať
`offline_access` vo svojich metadátach chráneného prostriedku.

Nájomník 1 uvádza `offline_access` a `refresh_token` grant, no v tomto
scenári sa rozhodne token vydať nie. Udelí `notes:read` a vynechá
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

Klient neopakuje požiadavku s ďalšími rozsahmi a neposiela požiadavku na obnovu,
keď nemá žiadny obnovovací token. Po vypršaní platnosti prístupového tokenu sa znova autorizuje
presne s rozsahmi, o ktoré požiadal prvýkrát. Pozrite si
[prepis 06](transcripts/06-refresh-token-declined.md).

V celom laboratórnom prostredí platia dve súvisiace pravidlá:

- Obnova nikdy nerozširuje rozsah. Požiadavka na obnovu, ktorá žiada viac než
  pôvodné udelené oprávnenie, bude odmietnutá `invalid_scope`
  ([časť 6 RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  obnovovací token nemožno presunúť na iný prostriedok a každý rotovaný obnovovací
  token možno použiť iba raz. Žiadosť o väčší rozsah vždy vyžaduje opätovné oslovenie používateľa.
- Prístupové tokeny EMA sa nevydávajú s obnovovacím tokenom. Autorizačný server
  „SHOULD NOT vrátiť obnovovací token“ pre ID-JAG a klient získa nový
  ID-JAG po vypršaní platnosti prístupového tokenu
  ([časť 4.4.3 ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Kontrola troch rôznych vydavateľov

„Vydavateľ“ sa objavuje v troch samostatných kontrolách a každá z nich zastavuje iný
útok:

| Kontrola | Porovnať | S | Pravidlo | Pri nezhode |
| --- | --- | --- | --- | --- |
| Vydavateľ metadát | `issuer` v dokumente s metadátami | Vydavateľ, z ktorého ste zostavili adresu URL | [časť 3 RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Nepoužiť metadáta |
| Vydavateľ autorizačnej odpovede | `iss` v presmerovaní späť do aplikácie | Vydavateľ, na ktorého ste presmerovali používateľa | [časť 2.4 RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Nevymieňať kód a nezobrazovať chybu |
| Vydavateľ prístupového tokenu | `iss` tvrdenie v tokene | Vlastný autorizačný server servera MCP | [časť 4 RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Druhá kontrola zastavuje útok zámenou, pri ktorom škodlivý autorizačný server
oklame vašu aplikáciu a prinúti ju odoslať mu kód určený inému serveru. Klienti MCP "**MUST**
uplatniť overenie podľa časti 2.4 RFC 9207 pred odoslaním
autorizačného kódu na akýkoľvek koncový bod tokenu“ a porovnať hodnoty jednoduchým reťazcovým
porovnaním, bez zmeny veľkosti písmen a normalizácie koncovej lomky
([Overenie autorizačnej odpovede](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` v odpovedi | Akcia klienta |
| --- | --- | --- |
| `true` | Prítomný | Porovnať so zaznamenaným vydavateľom |
| `true` | Neprítomný | Odmietnuť odpoveď |
| `false` alebo neprítomný | Prítomný | Porovnať so zaznamenaným vydavateľom |
| `false` alebo neprítomný | Neprítomný | Pokračovať |

Testy laboratórneho prostredia spúšťajú každý riadok tejto tabuľky voči MCP Python SDK
`validate_authorization_response_iss`, a kontrolujú, či nezhoda zastaví
klienta pred každou požiadavkou na token. Ukážka v TypeScripte v
[Zabezpečenie MCP](../../02-Security/samples/cimd-dcr-auth/README.md) obsahuje rovnaké
kontroly v
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„nezhoda vydavateľa musí zastaviť výmenu tokenu“

> [!WARNING]
> Predmet tokenu neprezrádza, kto ho vydal. ID-JAG aj prístupový
> token sa týkajú `00u-alice`. Vždy kontrolujte `iss`, `aud`, a `typ`
> spoločne a dôverujte iba vydavateľom, ktorých ste nakonfigurovali.

## Registrácia raz pre každý autorizačný server

Klienti podporujúci všetky možnosti "**SHOULD**" sa registrovať v tomto poradí
([Registrácia klienta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Vopred zaregistrované informácie o klientovi pre daný autorizačný server.
2. Dokument metadát ID klienta (CIMD), keď autorizačný server nastaví
   `client_id_metadata_document_supported`.
3. Dynamická registrácia klienta (DCR), ktorá je zastaraná a zachováva sa kvôli
   spätnej kompatibilite.
4. Opýtajte sa používateľa.

Poverenia patria autorizačnému serveru, ktorý ich vydal. Klienti
"**MUST** priradiť tieto poverenia ku konkrétnemu autorizačnému serveru, ktorý ich
vydal, a identifikovať ho podľa jeho `issuer` identifikátora“, a
"**MUST NOT** opätovne použiť poverenia klienta z iného autorizačného servera“
(tá istá strana, Väzba na autorizačný server).

V [prepise 07](transcripts/07-client-registration.md), server notes
prechádza z nájomníka 1 na nájomníka 2. Traja desktopoví klienti majú `notes-desktop`,
poverenia vydané nájomníkom 1, takže ich žiadny z nich neodošle nájomníkovi 2:

- Klient CIMD používa HTTPS ID klienta, ktoré funguje na každom autorizačnom
  serveri podporujúcom CIMD. Nikdy nevolá koncový bod registrácie.
- Klient DCR, ktorý vynechá `application_type` , je odmietnutý, pretože OIDC
  ho považuje za `web` a aplikácia `web` nemôže použiť URI presmerovania so spätnou slučkou. Klienti DCR
  klienti "**MUST** uviesť vhodné `application_type`".
- Klient DCR, ktorý odošle `application_type: "native"` uspeje a uloží
  nové ID klienta pod vydavateľa nájomníka 2.

Pomocou DCR nemožno vytvoriť ani identitu služby. Autorizačný server v tomto
laboratórnom prostredí registruje iba verejných klientov s grantmi `authorization_code` a
`refresh_token` dokument CIMD si nemôže sám udeliť
`client_credentials`.

## Odosielajte metadáta požiadavky, ktoré môže server skontrolovať

Každá požiadavka MCP v prepisoch obsahuje `Mcp-Method` a `Mcp-Name`
hlavičky spolu s telom JSON-RPC
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Testovací server MCP overí token a potom odmietne požiadavku, ktorej hlavičky
nesúhlasia s telom, a vráti HTTP `400` a chybu JSON-RPC `-32020`, skôr než
spustí akýkoľvek nástroj. Klient
v každej požiadavke odosiela aj verziu protokolu a informácie o klientovi v `_meta` pri každej
požiadavke, pretože si ich žiadna relácia nepamätá.

## Spustenie laboratórneho prostredia

Postupujte podľa [riešenia v Pythone](solution/python/README.md) na nastavenie a potom spustite
ukážku pomocou `solution/python`:

```powershell
python -W error demo.py
```

Ukážka spustí osem scenárov a vypíše jeden JSON report. Potvrdené HTTP
prepisy zobrazujú rovnaké požiadavky prenášané po sieti:

| Prepis | Čo si všímať |
| --- | --- |
| [01 Delegovanie používateľa](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` v presmerovaní, zvýšenie úrovne na `notes:read notes:write` |
| [02 Poverenia klienta](transcripts/02-client-credentials.md) | Potvrdenie klienta, `sub` sa rovná `client_id`, `403 user_delegation_required` |
| [03 Autorizácia spravovaná podnikom](transcripts/03-enterprise-managed-authorization.md) | Výmena tokenu `audience`, grant JWT bearer, server MCP odmieta ID-JAG |
| [04 Rozšírenie nie je uvedené](transcripts/04-extension-not-advertised.md) | Žiadna požiadavka na IdP, náhradný postup cez tok autorizačného kódu |
| [05 Vyhľadanie vydavateľa s cestou](transcripts/05-pathful-issuer-discovery.md) | Dve `404` odpovede, potom metadáta na tretej adrese URL |
| [06 Obnovovací token odmietnutý](transcripts/06-refresh-token-declined.md) | `offline_access` vyžiadaný, `notes:read` udelený, opätovná autorizácia |
| [07 Registrácia klienta](transcripts/07-client-registration.md) | CIMD, zamietnutá požiadavka DCR, potom `application_type` `native` |

### Očakávaný výstup

Správa je tu skrátená: niektoré kľúče sú vynechané a každá zobrazená hodnota
presne zodpovedá ukážke. Test kontroluje tento blok oproti `demo.py`.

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

## Overenie správania

V `solution/python`spustite:

```powershell
python -W error -m pytest -q
```

Očakáva sa 33 úspešných testov. Každý test končí auditom, ktorý načíta denník
požiadaviek, overí každý vydaný alebo prijatý token a porovná ho s
limitmi z konfigurácie: rozsahmi definovanými jednotlivými servermi MCP, limitmi
každej služby a politikou IdP pre každú skupinu. Obnovovací token sa tiež kontroluje
voči oprávneniu, z ktorého pochádza. Žiadny test teda nemôže uspieť, ak niektorý tok potichu
rozšíri prístup, a metatest dokazuje, že audit zachytí každý druh rozšírenia.

| Kritérium | Test |
| --- | --- |
| Vydavatelia a publiká v diagrame výmeny ID-JAG zodpovedajú skutočným tokenom | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Vydavatelia a publiká v diagrame zmluvy o povereniach klienta zodpovedajú skutočným tokenom | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabuľka identity služby a delegovania používateľa zodpovedá testovacím údajom | `test_c2_service_identity_versus_user_delegation_table` |
| Iba lokálne metadáta, sockety sú vypnuté | `test_c3_all_metadata_comes_from_local_fixtures` |
| Vydavateľ s cestou: vloženie a potom pridanie v poradí SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Autorizačný server odmietne obnovovací token a klient sa znova autorizuje s rovnakými rozsahmi | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegovanie používateľa s PKCE a `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tri odlišné publiká a server MCP nikdy neprijme ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Token s nesprávnym publikom sa odmietne | `test_wrong_audience_token_rejected` |
| Náhradné riešenie, keď EMA nie je oznámené | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Poverenia klienta nie sú podporované | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` nesúlad sa odmietne ešte pred požiadavkou na token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Tri kontroly vydavateľa sú odlišné | `test_three_issuer_checks_are_distinct` |
| Obnovenie nikdy nerozšíri rozsah | `test_refresh_never_broadens_scope` |
| EMA obnovuje pomocou nového ID-JAG, nie obnovovacieho tokenu | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Autorizačný server odmietne chybné ID-JAG: nesprávne `aud`, `resource`, `client_id`, `typ`, alebo kľúč na podpisovanie, expirovaný, bez predmetu alebo s rozsahom presahujúcim ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP pri výmene tokenu uplatňuje politiku skupín a pravidlá publika | `test_idp_enforces_policy_on_token_exchange` |
| Poverenia klienta zostávajú v rámci limitu každej služby | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Oba koncové body tokenov odmietajú viacero metód autentifikácie klienta s HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` a `Mcp-Name` sa musí zhodovať s telom | `test_mcp_request_headers_must_match_body` |
| Poverenia priradené podľa vydavateľa | `test_credentials_keyed_by_issuer_after_server_moves` |
| Poradie registrácie, CIMD a DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Poskytovatelia Python SDK pre MCP fungujú s testovacími údajmi | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Audit zachytí rozšírenie oprávnení | `test_audit_detects_each_kind_of_broadening` |
| Prepisy a tento súbor README zodpovedajú testovacím údajom | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Port [TypeScript](solution/typescript/README.md) spúšťa testy s
rovnakým auditom. V `solution/typescript`spustite `npm ci`, `npm run build`a
`npm test`. Pokrývajú tri publiká, odmietnutie nesprávneho publika,
náhradné riešenie a jeho správne zlyhanie, nesúlad RFC 9207 `iss` odmietnutý
obnovovací token, zisťovanie vydavateľa s cestou a poverenia priradené podľa vydavateľa.

## Vyskúšajte to so skutočným tenantom

Ak chcete zopakovať toto laboratórne cvičenie so skutočným poskytovateľom identity, najprv skontrolujte jeho zverejnené
metadáta. Vyhľadajte `authorization_grant_profiles_supported` na autorizačnom serveri MCP a
na IdP. Ak niektorý z nich chýba, poskytovateľ nepodporuje EMA a váš `identity_chaining_requested_token_types_supported`
klient by mal použiť náhradné riešenie ako v prepise 04. Potom porovnajte dekódované tokeny
s tabuľkou v
Každý token v laboratórnom cvičení [Toto laboratórne cvičenie nebolo spustené s Microsoft Entra ID, Okta ani žiadnym iným](#every-token-in-the-lab).

> [!NOTE]
> hosťovaným IdP. To, či daný poskytovateľ vydáva ID-JAG a s akými nárokmi, je
> tu
> **NEOVERENÉ** . Lekcia [Entra ID](../mcp-security-entra/README.md)
> ukazuje funkčné nastavenie delegovania používateľa so skutočným tenantom.

## Čo toto laboratórne cvičenie neoveruje

Tieto veci neboli súčasťou spustených testov a každá je označená ako **NEOVERENÉ**:

- Správanie skutočných poskytovateľov identity vrátane Microsoft Entra ID a Okta.
- Skutočná sieťová komunikácia a TLS. Všetky požiadavky sú volaniami funkcií v rámci procesu.
- Časti laboratórneho cvičenia v Pythone, ktoré port TypeScript nezopakuje, napríklad
  testy poskytovateľov SDK a registrácia CIMD a DCR. Sú uvedené v jeho súbore README.
- Kontrola syntaxe Markdownu a vykreslenie Mermaid v tomto súbore README.
- Úplná zhoda servera MCP. Testovací server odpovedá `tools/call` iba.
  Jeho objekt capabilities je taký, aký by obsahoval výsledok `server/discover` ,
  no neposkytuje metódu `server/discover` .
- Tvrdenia SAML ani obnovovacie tokeny IdP ako predmet výmeny tokenov.
- Správa kľúčov v produkčnom prostredí. Testovacie údaje pri spustení generujú jednorazové kľúče.

## Súvis s ostatnými lekciami

- [Zabezpečenie MCP](../../02-Security/README.md) predstavuje OAuth pre MCP a obsahuje
  ukážku CIMD a DCR v TypeScripte.
- [Entra ID](../mcp-security-entra/README.md) vydáva všeobecné prístupové tokeny Entra
  na delegovanie používateľa. Nezobrazuje výmenu ID-JAG.
- [Ukážka OAuth 2.0](../mcp-oauth2-demo/README.md) spúšťa autorizačný server Spring
  s `client_credentials`. Predchádza zmluve rozšírenia
  o povereniach klienta, napríklad publiku tvrdenia klienta.

## Pôvod zdrojov

Overené 2026-12-03 podľa nižšie uvedených zverejnených stránok. Obe autorizačné
rozšírenia sú uvedené ako **Stabilné** v
[prehľade rozšírení](https://modelcontextprotocol.io/extensions/overview).

### Normatívne zdroje

| Téma | Zdroj | Stav |
| --- | --- | --- |
| EMA: výmena tokenov `audience` a `resource` (MUST), publikum prístupového tokenu (MUST), zisťovanie prostredníctvom `authorization_grant_profiles_supported` | [Prehľad EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Špecifikácia EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) časti 4, 5.1, 6 | SEP-990, stabilné |
| Formát ID-JAG, `typ` `oauth-id-jag+jwt`, bez obnovovacieho tokenu (SHOULD NOT), metadáta IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) časti 4.4.1, 4.4.3, 7 | Internetový návrh IETF |
| Poverenia klienta: tvrdenie `iss`, `sub`, a `aud` (iba vydavateľ), schopnosť klienta v `_meta`, voliteľné oznámenie servera | [Poverenia klienta OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [špecifikácia 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabilné |
| Rozšírenia sú voliteľné; pri nepodporovaných rozšíreniach použite náhradné riešenie alebo požiadavku odmietnite | [Prehľad rozšírení](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Aktuálne |
| Poradie zisťovania vydavateľa s cestou (MUST), presná zhoda vydavateľa metadát (MUST) | [Zisťovanie autorizačného servera](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), bez predpokladu obnovovacieho tokenu (MUST NOT), nie v metadátach zdroja (SHOULD NOT) | [Obnovovacie tokeny](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Požiadavka na zvýšenie oprávnení žiada zjednotenie rozsahov | [Tok autorizácie na zvýšenie oprávnení](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Odpoveď autorizácie `iss` overenie (MUST), bez normalizácie (MUST NOT) | [Overenie odpovede autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Poradie registrácie (SHOULD), `application_type` (MUST), poverenia priradené podľa vydavateľa (MUST) | [Registrácia klienta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR je zastarané |
| Obnovenie nemôže rozšíriť rozsah | [RFC 6749, časť 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Adresy URL metadát a vydavateľ sa zhodujú | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) časti 3.1 a 3.3 | RFC |
| Prístupový token `typ` `at+jwt` a `iss` a `aud` kontroly | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) časť 4 | RFC |
| Výmena tokenov, grant JWT bearer a tvrdenia klienta, PKCE, indikátory zdrojov, metadáta chránených zdrojov | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Postupy laboratórneho cvičenia, nie špecifikácia

- Chyba `user_delegation_required` a pravidlo, podľa ktorého tokeny služieb nemôžu
  volať používateľské nástroje, predstavujú politiku servera tohto laboratórneho cvičenia.
- Politika skupín IdP, povolené rozsahy pre jednotlivé služby a voľba
  autorizačného servera vypustiť `offline_access` sú nastavenia testovacích údajov.
- Opätovná autorizácia s rovnakými rozsahmi po odmietnutí obnovovacieho tokenu je bezpečný
  postup vyplývajúci z vyššie uvedeného MUST NOT. Špecifikácia nepredpisuje,
  čo má klient urobiť ďalej.
- Odmietnutie ID klienta zhodného s predmetom používateľa, odmietnutie opakovane použitých
  tvrdení a obmedzenie platnosti tvrdenia na 300 sekúnd sú opatrenia na zvýšenie bezpečnosti
  .
- `X-Fixture-User` nahrádza reláciu prehliadača. Skutočné autorizačné servery
  používajú súbory cookie a prihlasovaciu stránku.

Návrat na [Pokročilé témy](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
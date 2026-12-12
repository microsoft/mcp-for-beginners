# Kto vydal tento token a pre koho je určený?

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Každý prístupový token odpovedá na dve otázky: kto ho vydal a pre koho je určený. V
tomto laboratórnom cvičení si vedľa seba vyskúšate tri spôsoby získania tokenu pre server MCP,
pomocou lokálnych testovacích objektov. Potom si prečítate vydavateľa každého tokenu (`iss`), subjekt
(`sub`)a audienciu (`aud`)a uvidíte, ako servery odmietnu tokeny, ktoré na
niektorú z týchto otázok odpovedajú nesprávne.

Predstavte si kancelársku budovu. ** **Odznak návštevníka** ** predstavuje delegovanie používateľa: recepcia
ho vytlačí pre jedného hosťa na jedno poschodie po tom, čo sa hosť prihlási. ** **Dodávková
dodávka** ** predstavuje poverenia klienta: vozidlu umožní vstup, ale nestojí za ním žiadna osoba,
takže nemôže otvoriť kanceláriu nikoho iného. ** **Zamestnanecký odznak** ** vydaný centrálou
predstavuje autorizáciu spravovanú podnikom (EMA): centrála sa zaručuje za
zamestnanca a miestna recepcia vymení tento list za odznak na konkrétne poschodie. Nikto
nepoužíva list centrály na priame otvorenie dverí.

Cvičenie pokrýva dve stabilné rozšírenia autorizácie, jednu zmenu v spôsobe, akým klienti
vyhľadávajú metadáta, a kontroly, ktoré bránia zneužitiu tokenov:

- [Autorizácia spravovaná podnikom](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabilné)
- [Poverenia klienta OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabilné)
- [Vyhľadávanie autorizačného servera](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  pre vydavateľov s cestou (SEP-2351)
- [Obnovovacie tokeny](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ktoré autorizačný server môže odmietnuť vydať (SEP-2207)
- Kontroly vydavateľa v autorizačnej odpovedi
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), a poverenia klienta
  uložené pre každého vydavateľa

> [!IMPORTANT]
> Všetko tu slúži ako ukážkový príklad. Poskytovateľ identity, autorizačné
> servery a servery MCP sú objekty Pythonu, ktoré podpisujú tokeny pomocou jednorazových
> kľúčov ES256 a pevne nastavených hodín. Požiadavky nikdy neopustia proces. Nekopírujte
> ukážkové objekty do produkcie. Namiesto toho použite svojho poskytovateľa identity a SDK MCP.

## Ciele výučby

- Znázorniť tri postupy: delegovanie používateľa pomocou autorizačného kódu a PKCE,
  komunikáciu medzi systémami (M2M) s rozšírením poverení klienta a výmenu
  tvrdenia identity za prístupový token v rámci EMA.
- Určiť vydavateľa, subjekt a audienciu každého tokenu v jednotlivých postupoch a
  vysvetliť, prečo majú ID token, ID-JAG a prístupový token tri
  odlišné audiencie.
- Porovnať identitu služby s používateľom delegovaným prostredníctvom podnikového
  poskytovateľa identity (IdP).
- Zistiť, keď autorizačný server neoznamuje podporu rozšírenia, a prejsť
  na základný postup alebo bezpečne zlyhať.
- Vytvoriť adresy URL metadát pre vydavateľa s cestou v poradí, ktoré vyžaduje MCP.
- Ošetriť prípad, keď autorizačný server odmietne vydať obnovovací token,
  bez žiadosti o širší prístup.
- Rozlíšiť tri kontroly vydavateľa: vydavateľa v metadátach, vydavateľa v autorizačnej odpovedi
  a vydavateľa prístupového tokenu.
- Uchovávať poverenia klienta priradené k vydavateľovi autorizačného servera a zaregistrovať ich v
  odporúčanom poradí.

## Predpoklady

Prečítajte si časti o OAuth v dokumentácii [Zabezpečenie MCP](../../02-Security/README.md). Lekcia o
[Entra ID](../mcp-security-entra/README.md) a
[ukážka OAuth 2.0](../mcp-oauth2-demo/README.md) predstavujú skutočného tenanta a autorizačný server Spring.
Toto cvičenie nevyžaduje ani jedno z nich.

| Jazyk | Behové prostredie | Uzamknutá verzia SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v Pythone](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Žiadne; TypeScript `6.0.3` pre zostavenie | [Riešenie v TypeScripte](solution/typescript/README.md) |
| HTTP | Ľubovoľný prehliadač Markdown | Žiadne | [Prepisy](#run-the-lab) |

Nie sú potrebné cloudové zdroje, účty ani sieťový prístup. Port TypeScriptu
implementuje základnú zmluvu s rovnakými lokálnymi vydavateľmi. Neopakuje
všetky testy v Pythone; pozrite si súbor README.

Vyhraďte si 60 až 90 minút.

## Zoznámte sa so zúčastnenými stranami

| Strana | Identifikátor | Rola |
| --- | --- | --- |
| Podnikový IdP | `https://idp.example.com` | Prihlasuje používateľov a vydáva ID tokeny a ID-JAG |
| Autorizačný server MCP, tenant 1 | `https://auth.example.com/tenant1` | Vydáva prístupové tokeny pre oba servery MCP. Jeho vydavateľ obsahuje cestu. |
| Autorizačný server MCP, tenant 2 | `https://auth.example.com/tenant2` | Používa sa len vtedy, keď sa server poznámok presunie |
| Server MCP A | `https://mcp.example.com/notes` | Nástroje na prácu s poznámkami: `list_my_notes`, `create_note`, `index_stats` |
| Server MCP B | `https://mcp.example.com/reports` | Nástroj na vytváranie zostáv: `nightly_summary` |
| Používatelia | `00u-alice` (financie), `00u-bob` (predaj) | Podniková politika povoľuje financiám čítanie aj zápis a predaju len čítanie |

Klientmi sú `notes-desktop` (aplikácia pre počítač, do ktorej sa prihlasuje používateľ),
`notes-agent` (agent AI, za ktorého sa zaručuje podnikový IdP), a dve služby
bez používateľa: `notes-indexer` a `nightly-report-bot`.

## Tri spôsoby získania prístupového tokenu

### Delegovanie používateľa pomocou autorizačného kódu a PKCE

Toto je základný postup MCP. Alice používa aplikáciu pre počítač. Aplikácia odošle jej prehliadač
na autorizačný server MCP spolu s výzvou PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) a `resource`
parametrom ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) označujúcim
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

Keď sa `create_note` vráti `403 insufficient_scope`, aplikácia spustí postup
[zvýšenia oprávnení](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
a požiada o zjednotenie toho, o čo žiadala predtým, s tým, čo výzva
určuje (SEP-2350). Pozrite si [prepis 01](transcripts/01-user-delegation.md).

### Komunikácia medzi systémami pomocou rozšírenia poverení klienta

Nočná úloha nemá používateľa. Svoju identitu preukazuje podpísaným tvrdením klienta
tvrdením ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) a používa
grant `client_credentials` . Nie je tu žiadny prehliadač ani obrazovka súhlasu.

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
má jej ID token. Agent požiada IdP o výmenu tohto ID tokenu za
grant JWT s tvrdením identity (ID-JAG) pomocou výmeny tokenu
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Potom predloží
ID-JAG autorizačnému serveru MCP pomocou grantu JWT bearer. Alice nevidí
žiadnu obrazovku súhlasu a politika IdP určuje, čo môže agent robiť.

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

## Prečítajte si vydavateľa a audienciu každého tokenu

### Vydavatelia a audiencie pri výmene ID-JAG

Tri tokeny, dvaja vydavatelia, tri audiencie. Každý token platí len pre
nasledujúci uzol. Označenia sú skutočné hodnoty tvrdení z testovacieho objektu a test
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

- Token **ID**'má ako audienciu klienta SSO (`notes-agent-sso`). Dokazuje, že sa
  Alice prihlásila do agenta. Nikde inde sa nedá použiť.
- Token **ID-JAG**'má ako audienciu vydavateľa autorizačného servera MCP. Špecifikácia EMA
  stanovuje, že pri výmene tokenu musí byť `audience` "**MUST** identifikátorom vydavateľa
  Resource Authorization Server“ a `resource`, ak je nastavený,
  "**MUST** identifikátorom prostriedku servera MCP“
  ([časť 4 špecifikácie EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Prístupový **token**'má ako audienciu server MCP. Autorizačný server
  "**MUST**" ho obmedziť „na server MCP určený `resource` tvrdením
  v ID-JAG“ (časť 5.1 špecifikácie EMA).

Server MCP prijíma iba `at+jwt` tokeny
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) od svojho vlastného
autorizačného servera, pričom jeho vlastná audiencia musí byť uvedená. Preto nikdy neprijme
ID-JAG, hoci Alice je subjektom oboch tokenov.

### Vydavatelia a audiencie v zmluve pre poverenia klienta

Pri M2M vydáva klient vlastné tvrdenie a nikde v procese nie je používateľ.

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

Rozšírenie poverení klienta stanovuje, že tvrdenie musí mať `iss` a `sub` nastavené na
ID klienta a jeho `aud` musí byť identifikátorom vydavateľa autorizačného servera „ako
jediná hodnota“, nie adresa URL koncového bodu tokenu
([Poverenia klienta OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Testovací objekt odmietne tvrdenie adresované koncovému bodu tokenu a zároveň
odmietne opätovne použitý token.

### Všetky tokeny v cvičení

| Token | Vydavateľ (`iss`) | Subjekt (`sub`) | Audiencia (`aud`) | Koná v mene | Kontroluje ho |
| --- | --- | --- | --- | --- | --- |
| Prístupový token delegovaného používateľa | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, prostredníctvom `notes-desktop` | servera MCP A |
| Tvrdenie klienta | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Nikoho. Dokazuje identitu klienta. | Autorizačný server MCP |
| Prístupový token s povereniami klienta | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Samotná služba | server MCP B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, ktorá sa prihlasuje do agenta | Agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, prostredníctvom `notes-agent` | autorizačného servera MCP |
| Prístupový token EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, prostredníctvom `notes-agent` | servera MCP A |

Token určený pre server B sa odmietne na serveri A; odmietne sa aj token, ktorého
audiencia zahŕňa oba servery, token z tenanta 2, token označujúci koreňového vydavateľa
`https://auth.example.com`aj expirovaný token. Každý z nich dostane
`401 invalid_token`.

## Identita služby verzus delegovanie používateľa

Obe rozšírenia preskočia prehliadač, preto si ich možno ľahko pomýliť. Rozdiel spočíva v tom,
koho sa token týka. Tu `notes-indexer` používa poverenia klienta a
`notes-agent` používa EMA na prístup k tomu istému serveru poznámok.

| Otázka | Poverenia klienta (identita služby) | Autorizácia spravovaná podnikom (delegovanie používateľa) |
| --- | --- | --- |
| Rozšírenie | `io.modelcontextprotocol/oauth-client-credentials` (Stabilné) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabilné) |
| Kto ho spúšťa | Naplánovaná úloha bez prítomného používateľa | Alice prostredníctvom agenta AI, do ktorého sa prihlásila |
| Kto sa zaručuje za volajúceho | Samotný klient, pomocou tajného kľúča alebo podpísaného tvrdenia | Podnikový IdP pomocou ID-JAG o Alici |
| Grant na autorizačnom serveri MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Presmerovanie prehliadača | Žiadne | Žiadne. Agent nikdy nenavštívi koncový bod autorizácie autorizačného servera MCP. |
| Prístupový token `sub` | `notes-indexer`, klient | `00u-alice`, používateľ |
| Prístupový token `client_id` | `notes-indexer` | `notes-agent` |
| Prístupový token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Kto obmedzuje rozsahy oprávnení | Povolenia autorizačného servera pre daného klienta (`notes:read`) | Politika IdP pre skupinu používateľa a potom autorizačný server |
| `list_my_notes` (koná v mene používateľa) | 403 `user_delegation_required` | 200, koná v mene `00u-alice` |
| `index_stats` (servisný nástroj) | 200, bez používateľa: služba koná sama za seba | 200, konajúc v mene `00u-alice` |
| Obnovovací token | Žiadny. Vyžiadajte nový token s rovnakými prihlasovacími údajmi. | Žiadny. Získajte od poskytovateľa identity nový ID-JAG. |

Token s povereniami klienta má `sub` rovné `client_id`. Server poznámok
to považuje za „bez používateľa“ a odmieta nástroje, ktoré konajú v jeho mene. Ide o pravidlo servera
v tomto laboratórnom prostredí, nie o pravidlo rozšírenia. O tom, ktoré
nástroje môže služba volať, rozhoduje váš server. Nikdy nedovoľte, aby ID klienta, ktoré sa náhodou zhoduje s predmetom používateľa, konalo ako tento používateľ; autorizačný server v tomto laboratórnom prostredí odmieta
takého klienta
zaregistrovať.

Pravidlá fungujú rovnako aj cez EMA. Bob pracuje v oddelení predaja, preto mu poskytovateľ identity udeľuje
`notes:read` iba. Keď `create_note` požiada o `notes:write`, agent vykoná
ďalší krok, ale poskytovateľ identity stále povoľuje iba čítanie, a agent skončí s chybou
`403 insufficient_scope` namiesto opakovania pokusu.

## Dohodnite sa na rozšírení a pri jeho absencii použite náhradný postup

Rozšírenia sú voliteľné: „Rozšírenia sú voliteľné a nikdy nie sú predvolene aktívne“
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Každá strana uvádza, čo podporuje:

- Klient uvádza rozšírenie v každej požiadavke v časti
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. V
  prepisov je uvedené v každej `tools/call`.
- V prípade EMA klient kontroluje metadáta autorizačného servera MCP a hľadá v nich
  `urn:ietf:params:oauth:grant-profile:id-jag` v časti
  `authorization_grant_profiles_supported` (časti 6 EMA), ako aj metadáta poskytovateľa identity
  a hľadá v nich `urn:ietf:params:oauth:token-type:id-jag` v časti
  `identity_chaining_requested_token_types_supported`.
- V prípade poverení klienta autorizačný server uvádza `client_credentials`
  v časti `grant_types_supported`. Server MCP môže rozšírenie uviesť aj v
  svojich `server/discover` schopnostiach, ktoré rozšírenie označuje za voliteľné, ale
  odporúčané.

Keď jedna zo strán nepodporuje rozšírenie, „strana, ktorá ho podporuje, musí
buď prejsť späť na správanie základného protokolu, alebo odmietnuť požiadavku s
príslušnou chybou, ak je rozšírenie povinné“
([Plynulé zníženie funkčnosti](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratórne prostredie testuje oba výsledky:

| Situácia | Činnosť klienta | Prístup udelený |
| --- | --- | --- |
| Autorizačný server neuvádza profil ID-JAG a agent má náhradný postup | Použije základný tok autorizačného kódu. Nikdy nevolá poskytovateľa identity. | Rovnaké `notes:read` o čo by inak požiadal |
| To isté, ale agent vyžaduje EMA | Vyvolá chybu `ExtensionUnavailable` ešte pred odoslaním akejkoľvek požiadavky na token | Nič |
| Autorizačný server nepodporuje `client_credentials` | Vyvolá chybu `ExtensionUnavailable`. Neodošlú sa žiadne prihlasovacie údaje. | Nič |
| Server MCP neuvádza rozšírenie poverení klienta | Stále funguje: rozhodujú metadáta autorizačného servera | `reports:read` iba |

Návrat k náhradnému postupu nikdy neznamená žiadať o viac. Klient používajúci náhradný postup požaduje
rozsahy, ktoré uviedol server MCP, nie nič, čo by mohlo povoliť rozšírenie. Pozrite si
[prepis 04](transcripts/04-extension-not-advertised.md).

## Nájdite metadáta vydavateľa s cestou

Vydavateľ nájomníka 1 má cestu: `https://auth.example.com/tenant1`. Existujú dva
spôsoby, ako vložiť `/.well-known/` názov do takejto URL:

- **Vloženie cesty** umiestni známy názov medzi hostiteľa a cestu.
- **Pripojenie cesty** pridá známy názov za cestu.

V prípade URL vydavateľa s časťami cesty „klienti **MUSIA** skúšať koncové body v tomto
poradí“
([Zisťovanie autorizačného servera](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadáta autorizačného servera OAuth 2.0 s vložením cesty:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Zisťovanie OpenID Connect s vložením cesty:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Zisťovanie OpenID Connect s pripojením cesty:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

V prípade vydavateľa bez cesty, napríklad poskytovateľa identity, klient skúsi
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

Testovacie prostredie môže poskytovať metadáta nájomníka 1 na každej z troch URL. Zároveň
poskytuje falošný dokument v koreňovom adresári hostiteľa, ktorý uvádza vydavateľa `https://auth.example.com`
a ponúka rozsah `notes:admin` . Klient použije prvý `200`, nikdy
nepožaduje koreňovú URL a odmietne každý dokument, ktorého `issuer` sa presne nezhoduje s
vydavateľom, ktorého hľadal. Špecifikácia uvádza, že ak sa vydavatelia líšia,
„klient **NESMIE** použiť metadáta“. Súprava MCP SDK pre Python vytvára rovnaký
zoznam a test tieto dva zoznamy porovnáva. Pozrite si
[prepis 05](transcripts/05-pathful-issuer-discovery.md), v ktorom prvé dve
URL vracajú `404`.

## Nespoliehajte sa na obnovovací token

Pravidlá pre [obnovovacie tokeny](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(v SEP-2207) dávajú klientom povolenie, nie záruku. Klient "**MÔŽE** pridať
`offline_access` do parametra `scope` „“, keď autorizačný server uvádza
v časti `scopes_supported`, a "**NESMIE** predpokladať, že sa obnovovacie tokeny vydajú; AS si ponecháva voľnosť rozhodovania“. Servery MCP
NEMALI BY "**uvádzať**" v metadátach chráneného prostriedku.
`offline_access` v metadátach chráneného prostriedku.

Nájomník 1 uvádza `offline_access` a grant `refresh_token` , ale v tomto
scenári odmietne vydať obnovovací token. Udelí `notes:read` a zahodí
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

Klient neopakuje požiadavku s ďalšími rozsahmi a neodošle požiadavku na obnovu, na ktorú nemá token.
Keď prístupový token vyprší, znova vykoná autorizáciu presne s tými rozsahmi, o ktoré požiadal prvýkrát. Pozrite si
prepis 06
[prepis 06](transcripts/06-refresh-token-declined.md).

V celom laboratórnom prostredí platia dve súvisiace pravidlá:

- Obnova nikdy nerozširuje rozsah. Požiadavka na obnovu, ktorá žiada o viac než
  pôvodný grant, vyvolá chybu `invalid_scope`
  ([časť 6 RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  obnovovací token nemožno preniesť na iný prostriedok a každý rotovaný obnovovací token možno použiť iba raz. Väčší rozsah vždy vyžaduje opätovnú žiadosť používateľovi.
  Väčší rozsah vždy vyžaduje opätovnú žiadosť používateľovi.
- Prístupové tokeny EMA sa nevydávajú spolu s obnovovacím tokenom. Autorizačný server
  „NEMAL BY vracať obnovovací token“ pre ID-JAG a klient získa nový
  ID-JAG po vypršaní prístupového tokenu
  ([časť 4.4.3 ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Skontrolujte troch rôznych vydavateľov

„Vydavateľ“ sa overuje v troch samostatných kontrolách a každá z nich zastavuje iný
útok:

| Kontrola | Čo sa porovnáva | S čím | Pravidlo | Pri nezhode |
| --- | --- | --- | --- | --- |
| Vydavateľ metadát | `issuer` v dokumente metadát | Vydavateľ, z ktorého ste zostavili URL | [časť 3 RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Nepoužívajte metadáta |
| Vydavateľ v autorizačnej odpovedi | `iss` pri presmerovaní späť do vašej aplikácie | Vydavateľ, ku ktorému ste používateľa presmerovali | [časť 2.4 RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Nezamieňajte autorizačný kód a nezobrazujte chybu |
| Vydavateľ prístupového tokenu | `iss` nárok v tokene | Vlastný autorizačný server servera MCP | [časť 4 RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Druhá kontrola zastavuje útok zámenou, pri ktorom škodlivý autorizačný server
oklame vašu aplikáciu, aby mu odoslala kód určený inému serveru. Klienti MCP "**MUSIA**
pred odoslaním autorizačného kódu na ľubovoľný koncový bod tokenu uplatniť
overenie podľa časti 2.4 RFC 9207“ a vykonať jednoduché porovnanie reťazcov
bez zmeny veľkosti písmen či normalizácie koncovej lomky
([Overenie autorizačnej odpovede](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` v odpovedi | Činnosť klienta |
| --- | --- | --- |
| `true` | Prítomný | Porovná sa so zaznamenaným vydavateľom |
| `true` | Chýba | Odmietne odpoveď |
| `false` alebo chýba | Prítomný | Porovná sa so zaznamenaným vydavateľom |
| `false` alebo chýba | Chýba | Pokračuje |

Testy laboratórneho prostredia overujú každý riadok tejto tabuľky voči
`validate_authorization_response_iss`súprave MCP SDK pre Python a kontrolujú, či nezhoda zastaví
klienta pred akoukoľvek požiadavkou na token. Ukážka v TypeScripte v
[zabezpečení MCP](../../02-Security/samples/cimd-dcr-auth/README.md) obsahuje rovnaké
kontroly v podobe
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„nezhoda vydavateľov musí zastaviť výmenu tokenov“

> [!WARNING]
> Predmet tokenu nehovorí, kto ho vydal. ID-JAG aj prístupový token sa týkajú
> toho istého `00u-alice`. Vždy skontrolujte `iss`, `aud`aj `typ`
> a dôverujte iba vydavateľom, ktorých ste nakonfigurovali.

## Zaregistrujte sa raz pre každý autorizačný server

Klienti, ktorí podporujú všetky možnosti, "**BY MALI**" registrovať sa v tomto poradí
([Registrácia klienta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Vopred zaregistrované informácie o klientovi pre daný autorizačný server.
2. Dokument metadát ID klienta (CIMD), ak autorizačný server nastaví
   `client_id_metadata_document_supported`.
3. Dynamická registrácia klienta (DCR), ktorá je zastaraná a zachováva sa pre
   spätnú kompatibilitu.
4. Opýtajte sa používateľa.

Prihlasovacie údaje patria autorizačnému serveru, ktorý ich vydal. Klienti
"**MUSIA** priradiť tieto prihlasovacie údaje ku konkrétnemu autorizačnému serveru,
ktorý ich vydal, a identifikovať ich pomocou `issuer` identifikátora autorizačného servera“ a
"**NESMÚ** opätovne použiť prihlasovacie údaje klienta z iného autorizačného servera“
(tá istá stránka, Väzba na autorizačný server).

V [prepise 07](transcripts/07-client-registration.md), server poznámok
prechádza z nájomníka 1 na nájomníka 2. Tri desktopové klienty majú `notes-desktop`,
prihlasovacie údaje vydané nájomníkom 1, preto ich žiadny z nich neodošle nájomníkovi 2:

- Klient CIMD používa HTTPS ID klienta, ktoré funguje na každom autorizačnom serveri
  podporujúcom CIMD. Nikdy nevolá koncový bod registrácie.
- Klient DCR, ktorý vynechá `application_type` , je odmietnutý, pretože OIDC
  ho považuje za `web` a aplikácia `web` nemôže používať URI presmerovania na loopback. Klienti DCR
  musia "**MUSIA** uviesť vhodné `application_type`".
- Klient DCR, ktorý odošle `application_type: "native"` uspeje a uloží
  nové ID klienta pod vydavateľom nájomníka 2.

DCR nemôže vytvoriť ani identitu služby. Autorizačný server v tomto
laboratórnom prostredí registruje iba verejných klientov s grantmi `authorization_code` a
`refresh_token` a dokument CIMD si nemôže sám udeliť
`client_credentials`.

## Odošlite metadáta požiadavky, ktoré môže server overiť

Každá požiadavka MCP v prepisoch obsahuje `Mcp-Method` a `Mcp-Name`
hlavičky spolu s telom JSON-RPC
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Testovací server MCP najprv skontroluje token a potom odmietne požiadavku, ktorej hlavičky
sa nezhodujú s telom, pomocou HTTP `400` a chyby JSON-RPC `-32020`, skôr než
spustí akýkoľvek nástroj. Klient
v každej požiadavke odosiela aj verziu protokolu a informácie o klientovi v `_meta` v každej
požiadavke, pretože žiadna relácia si ich nepamätá.

## Spustenie laboratórneho prostredia

Postupujte podľa [riešenia v Pythone](solution/python/README.md) na nastavenie a potom spustite
ukážku pomocou `solution/python`:

```powershell
python -W error demo.py
```

Ukážka spustí osem scenárov a vypíše jeden prehľad vo formáte JSON. Uložené HTTP
prepisy zobrazujú rovnaké požiadavky odoslané cez sieť:

| Prepis | Čo treba sledovať |
| --- | --- |
| [01 Delegovanie používateľa](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` v presmerovaní, zvýšenie úrovne zabezpečenia na `notes:read notes:write` |
| [02 Poverenia klienta](transcripts/02-client-credentials.md) | Asertívne tvrdenie klienta, `sub` sa rovná `client_id`, `403 user_delegation_required` |
| [03 Autorizácia spravovaná podnikom](transcripts/03-enterprise-managed-authorization.md) | Výmena tokenov `audience`, grant JWT bearer, ID-JAG odmietnutý serverom MCP |
| [04 Rozšírenie nie je uvedené](transcripts/04-extension-not-advertised.md) | Žiadna požiadavka poskytovateľovi identity, návrat k toku autorizačného kódu |
| [05 Zisťovanie vydavateľa s cestou](transcripts/05-pathful-issuer-discovery.md) | Dve `404` odpovede a potom metadáta na tretej URL |
| [06 Obnovenie tokenu zamietnuté](transcripts/06-refresh-token-declined.md) | `offline_access` vyžiadané, `notes:read` udelené, opätovná autorizácia |
| [Registrácia klienta](transcripts/07-client-registration.md) | CIMD, zamietnutá požiadavka DCR, potom `application_type` `native` |

### Očakávaný výstup

Správa je tu skrátená: niektoré kľúče sú vynechané a každá zobrazená hodnota
presne zodpovedá ukážke. Test porovnáva tento blok s `demo.py`.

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

Z `solution/python`spustite:

```powershell
python -W error -m pytest -q
```

Očakáva sa 33 úspešných testov. Každý test sa končí auditom, ktorý načíta denník
požiadaviek, overí každý vydaný alebo prijatý token a porovná ho s
limitmi z konfigurácie: rozsahmi, ktoré definuje každý server MCP, limitom každej
služby a politikou IdP každej skupiny. Obnovenie sa tiež kontroluje
voči oprávneniu, z ktorého pochádza. Žiadny test teda nemôže prejsť, ak nejaký tok potichu
nerozšíri prístup, a metatest dokazuje, že audit zachytí každý druh rozšírenia.

| Kritérium | Test |
| --- | --- |
| Vydavatelia a publiká v diagrame výmeny ID-JAG zodpovedajú skutočným tokenom | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Vydavatelia a publiká v diagrame zmluvy o povereniach klienta zodpovedajú skutočným tokenom | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabuľka delegovania identity služby a používateľa zodpovedá testovacím údajom | `test_c2_service_identity_versus_user_delegation_table` |
| Iba lokálne metadáta, so zakázanými soketmi | `test_c3_all_metadata_comes_from_local_fixtures` |
| Vydavateľ s cestou: vloženie a potom pridanie na koniec v poradí SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Autorizačný server odmietne obnovovací token a klient znova vykoná autorizáciu s rovnakými rozsahmi | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegovanie používateľa s PKCE a `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tri odlišné publiká a server MCP nikdy neprijme ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Token s nesprávnym publikom sa odmietne | `test_wrong_audience_token_rejected` |
| Záložný postup, keď EMA nie je inzerované | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Poverenia klienta nie sú podporované | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` nesúlad sa odmietne ešte pred požiadavkou na token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Tri kontroly vydavateľa sú odlišné | `test_three_issuer_checks_are_distinct` |
| Obnovenie nikdy nerozšíri rozsah | `test_refresh_never_broadens_scope` |
| EMA obnovuje pomocou nového ID-JAG, nie obnovovacieho tokenu | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Autorizačný server odmieta chybné ID-JAG: nesprávne `aud`, `resource`, `client_id`, `typ`, podpisový kľúč, expirované, bez predmetu alebo rozsah presahujúci ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP uplatňuje politiku skupín a pravidlá publika pri výmene tokenov | `test_idp_enforces_policy_on_token_exchange` |
| Poverenia klienta zostávajú v rámci limitu každej služby | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Oba koncové body tokenov odmietnu viacero metód autentifikácie klienta s HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` a `Mcp-Name` sa musia zhodovať s telom požiadavky | `test_mcp_request_headers_must_match_body` |
| Poverenia priradené ku kľúču vydavateľa | `test_credentials_keyed_by_issuer_after_server_moves` |
| Poradie registrácie, CIMD a DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Poskytovatelia Python SDK pre MCP fungujú s testovacími údajmi | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Audit zachytí rozšírenie rozsahu | `test_audit_detects_each_kind_of_broadening` |
| Prepisy a tento súbor README zodpovedajú testovacím údajom | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Port [TypeScript](solution/typescript/README.md) spúšťa testy s
rovnakým auditom. Z `solution/typescript`spustite `npm ci`, `npm run build`a
`npm test`. Pokrývajú tri publiká, odmietnutie nesprávneho publika,
záložný postup a jeho riadne zlyhanie, `iss` nesúlad RFC 9207, zamietnutý
obnovovací token, objavovanie vydavateľa s cestou a poverenia priradené ku kľúču vydavateľa.

## Vyskúšajte to so skutočným nájomníkom

Ak chcete zopakovať laboratórne cvičenie so skutočným poskytovateľom identity, najprv skontrolujte jeho zverejnené
metadáta. Vyhľadajte `authorization_grant_profiles_supported` na autorizačnom serveri MCP a
na IdP. Ak niektoré z nich chýba, poskytovateľ nepodporuje EMA a váš `identity_chaining_requested_token_types_supported`
klient by mal použiť záložný postup ako v prepise 04. Potom porovnajte dekódované tokeny
s tabuľkou v
Každý token v laboratórnom cvičení [Každý token v laboratórnom cvičení](#every-token-in-the-lab).

> [!NOTE]
> Toto laboratórne cvičenie nebolo spustené s Microsoft Entra ID, Okta ani žiadnym iným
> hostovaným IdP. To, či daný poskytovateľ vydáva ID-JAG a s akými deklaráciami, je
> **NEOVERENÉ** tu. Lekcia [Entra ID](../mcp-security-entra/README.md)
> ukazuje funkčné nastavenie delegovania používateľa so skutočným nájomníkom.

## Čo toto laboratórne cvičenie neoveruje

Tieto oblasti neboli súčasťou testov a každá je označená ako **NEOVERENÉ**:

- Správanie skutočných poskytovateľov identity vrátane Microsoft Entra ID a Okta.
- Skutočná sieťová komunikácia a TLS. Všetky požiadavky sú volaniami funkcií v rámci procesu.
- Časti laboratórneho cvičenia v Pythone, ktoré port TypeScript neopakuje, napríklad
  testy poskytovateľov SDK a registrácia CIMD a DCR. Sú uvedené v súbore README.
- Kontrola syntaxe Markdownu a vykresľovanie Mermaid v tomto súbore README.
- Úplná zhoda servera MCP. Testovací server odpovedá `tools/call` iba.
  Jeho objekt capabilities je taký, aký by obsahoval výsledok `server/discover` ,
  no neposkytuje metódu `server/discover` .
- Asercie SAML ani obnovovacie tokeny IdP ako predmet výmeny tokenov.
- Správa produkčných kľúčov. Testovacie údaje pri spustení generujú jednorazové kľúče.

## Súvislosť s ostatnými lekciami

- [Zabezpečenie MCP](../../02-Security/README.md) predstavuje OAuth pre MCP a obsahuje
  ukážku CIMD a DCR v TypeScripte.
- [Entra ID](../mcp-security-entra/README.md) vydáva všeobecné prístupové tokeny Entra
  na delegovanie používateľa. Výmenu ID-JAG však neukazuje.
- [Ukážka OAuth 2.0](../mcp-oauth2-demo/README.md) spúšťa autorizačný server Spring
  s `client_credentials`. Predchádza zmluve rozšírenia
  poverení klienta, napríklad požiadavke na publikum asercie klienta.

## Pôvod zdrojov

Overené 2026-12-03 podľa zverejnených stránok uvedených nižšie. Obe autorizačné
rozšírenia sú uvedené ako **stabilné** v
[prehľade rozšírení](https://modelcontextprotocol.io/extensions/overview).

### Normatívne zdroje

| Téma | Zdroj | Stav |
| --- | --- | --- |
| EMA: výmena tokenov `audience` a `resource` (MUSÍ), publikum prístupového tokenu (MUSÍ), objavovanie prostredníctvom `authorization_grant_profiles_supported` | [Prehľad EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Špecifikácia EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) časti 4, 5.1, 6 | SEP-990, stabilné |
| Formát ID-JAG, `typ` `oauth-id-jag+jwt`, bez obnovovacieho tokenu (NEMALO BY), metadáta IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) časti 4.4.1, 4.4.3, 7 | Internetový koncept IETF |
| Poverenia klienta: asercia `iss`, `sub`, a `aud` (iba vydavateľ), schopnosť klienta v `_meta`, voliteľné oznámenie servera | [Poverenia klienta OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [špecifikácia 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabilné |
| Rozšírenia sú voliteľné; pri nepodporovaní použite záložný postup alebo odmietnite | [Prehľad rozšírení](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Aktuálne |
| Poradie objavovania vydavateľa s cestou (MUSÍ), presný vydavateľ metadát (MUSÍ) | [Objavovanie autorizačného servera](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MÔŽE), nepredpokladá sa obnovovací token (NESMIE), nie v metadátach zdroja (NEMALO BY) | [Obnovovacie tokeny](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Požiadavka na zvýšenie úrovne žiada zjednotenie rozsahov | [Tok autorizácie na zvýšenie úrovne](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Odpoveď autorizácie `iss` overenie (MUSÍ), bez normalizácie (NESMIE) | [Overenie odpovede autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Poradie registrácie (MALO BY), `application_type` (MUSÍ), poverenia priradené ku kľúču vydavateľa (MUSÍ) | [Registrácia klienta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR je zastarané |
| Obnovenie nesmie rozšíriť rozsah | [RFC 6749, časť 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Adresy URL metadát a vydavateľ sa zhodujú | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) časti 3.1 a 3.3 | RFC |
| Prístupový token `typ` `at+jwt` a `iss` a `aud` kontroly | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) časť 4 | RFC |
| Výmena tokenov, udelenie JWT bearer a asercie klienta, PKCE, indikátory zdrojov, metadáta chráneného zdroja | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Postupy laboratórneho cvičenia, nie špecifikácia

- Chyba `user_delegation_required` a pravidlo, že tokeny služieb nemôžu
  volať používateľské nástroje, sú politikou servera v tomto laboratórnom cvičení.
- Politika skupín IdP, povolené rozsahy pre jednotlivé služby a voľba
  autorizačného servera vypustiť `offline_access` sú nastavenia testovacích údajov.
- Opätovná autorizácia s rovnakými rozsahmi po zamietnutí obnovovacieho tokenu je bezpečný
  postup vyplývajúci z vyššie uvedeného MUSÍ. Špecifikácia nepredpisuje,
  čo má klient urobiť ďalej.
- Odmietnutie ID klienta, ktoré sa zhoduje s predmetom používateľa, odmietnutie opakovane použitých
  asertcií a obmedzenie platnosti asercie na 300 sekúnd sú opatrenia na zvýšenie
  zabezpečenia.
- `X-Fixture-User` zastupuje reláciu prehliadača. Skutočné autorizačné servery
  používajú súbory cookie a prihlasovaciu stránku.

Späť na [Pokročilé témy](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Wie heeft dit token uitgegeven en voor wie is het bedoeld?

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Elk toegangstoken beantwoordt twee vragen: wie heeft het uitgegeven en voor wie is het bedoeld. In
dit lab voer je drie manieren uit om een token voor een MCP-server te verkrijgen, naast elkaar,
met lokale fixtures. Daarna lees je de issuer van elk token (`iss`), het onderwerp
(`sub`), en de doelgroep (`aud`), en zie je hoe de servers tokens afwijzen die
een van beide vragen verkeerd beantwoorden.

Denk aan een kantoorgebouw. Een **bezoekersbadge** is gebruikersdelegatie: de receptie
drukt die af voor één gast, voor één verdieping, nadat de gast zich heeft aangemeld. Een **bestelwagen
doorrijpas** is client credentials: daarmee mag een voertuig naar binnen, maar er zit niemand achter het stuur
en kan dus geen kantoor openen. Een **personeelsbadge** uitgegeven door het hoofdkantoor
is Enterprise-Managed Authorization (EMA): het hoofdkantoor staat in voor de
werknemer en de plaatselijke receptie wisselt die brief in voor een verdiepingsbadge. Niemand
gebruikt de brief van het hoofdkantoor om rechtstreeks een deur te openen.

Het lab behandelt twee Stable-autorisatie-extensies, één wijziging in de manier waarop clients
metadata vinden en de controles die misbruik van tokens tegengaan:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [Ontdekking van de autorisatieserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  voor issuers met een pad (SEP-2351)
- [Vernieuwingstokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  die een autorisatieserver mogelijk niet uitgeeft (SEP-2207)
- Controles van de issuer in het autorisatieantwoord
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), en client
  credentials bijgehouden per issuer

> [!IMPORTANT]
> Alles hier is een onderwijsfixture. De identiteitsprovider, autorisatie
> servers en MCP-servers zijn Python-objecten die tokens ondertekenen met tijdelijke
> ES256-sleutels en een vaste klok. Verzoeken verlaten het proces nooit. Kopieer de
> fixtures niet naar productie. Gebruik in plaats daarvan je identiteitsprovider en de MCP SDK.

## Leerdoelen

- Teken de drie flows: gebruikersdelegatie met autorisatiecode en PKCE,
  machine-naar-machine (M2M) met de client credentials-extensie, en de EMA
  uitwisseling van een identiteitsassertie voor een toegangstoken.
- Noem de issuer, het onderwerp en de doelgroep van elk token in elke flow en
  leg uit waarom het ID-token, de ID-JAG en het toegangstoken drie
  verschillende doelgroepen hebben.
- Vergelijk een service-identiteit met een gebruiker die via de bedrijfs-
  identiteitsprovider (IdP).
- Stel vast wanneer een autorisatieserver een extensie niet aankondigt en val
  terug op de core-flow of stop op een nette manier.
- Stel de metadata-URL's samen voor een issuer met een pad, in de volgorde die MCP vereist.
- Verwerk een autorisatieserver die weigert een vernieuwingstoken uit te geven,
  zonder om meer toegang te vragen.
- Onderscheid de drie issuer-controles: de metadata-issuer, de issuer in het autorisatieantwoord
  en de issuer van het toegangstoken.
- Koppel client credentials aan de issuer van de autorisatieserver en registreer in
  de aanbevolen volgorde.

## Vereisten

Lees de OAuth-secties van [MCP-beveiliging](../../02-Security/README.md). De
[Entra ID-les](../mcp-security-entra/README.md) en de
[OAuth 2.0-demo](../mcp-oauth2-demo/README.md) tonen een echte tenant en een Spring
autorisatieserver. Voor dit lab heb je die allebei niet nodig.

| Taal | Runtime | Vastgepinde SDK | Instructies |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-oplossing](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Geen; TypeScript `6.0.3` voor de build | [TypeScript-oplossing](solution/typescript/README.md) |
| HTTP | Elke Markdown-viewer | Geen | [Transcripten](#run-the-lab) |

Er zijn geen cloudresources, accounts of netwerktoegang nodig. De TypeScript-
port voert het core-contract uit met dezelfde lokale issuers. Niet
elke Python-test wordt herhaald; zie de README.

Trek 60 tot 90 minuten uit.

## De partijen leren kennen

| Partij | Identifier | Rol |
| --- | --- | --- |
| Enterprise IdP | `https://idp.example.com` | Meldt gebruikers aan en geeft ID-tokens en ID-JAG's uit |
| MCP-autorisatieserver, tenant 1 | `https://auth.example.com/tenant1` | Geeft toegangstokens uit voor beide MCP-servers. De issuer heeft een pad. |
| MCP-autorisatieserver, tenant 2 | `https://auth.example.com/tenant2` | Wordt alleen gebruikt wanneer de notes-server wordt verplaatst |
| MCP-server A | `https://mcp.example.com/notes` | Notitietools: `list_my_notes`, `create_note`, `index_stats` |
| MCP-server B | `https://mcp.example.com/reports` | Rapportagetool: `nightly_summary` |
| Gebruikers | `00u-alice` (financiën), `00u-bob` (verkoop) | Het bedrijfsbeleid geeft financiën lees- en schrijfrechten en verkoop alleen-lezenrechten |

De clients zijn `notes-desktop` (een desktopapp waarbij een gebruiker zich aanmeldt),
`notes-agent` (een AI-agent waarvoor de bedrijfs-IdP instaat), en twee services
zonder gebruiker: `notes-indexer` en `nightly-report-bot`.

## Drie manieren om een toegangstoken te verkrijgen

### Gebruikersdelegatie met autorisatiecode en PKCE

Dit is de core-flow van MCP. Alice gebruikt een desktopapp. De app stuurt haar browser
naar de MCP-autorisatieserver met een PKCE-challenge
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) en een `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) waarin de
MCP-server wordt genoemd. Het toegangstoken dat terugkomt, gaat over Alice en is bedoeld voor die ene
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

Wanneer `create_note` teruggeeft `403 insufficient_scope`, voert de app de
[step-up-flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
uit en vraagt om de combinatie van wat eerder is aangevraagd en wat de challenge
vermeldt (SEP-2350). Zie [transcript 01](transcripts/01-user-delegation.md).

### Machine-naar-machine met de client credentials-extensie

Een nachtelijke taak heeft geen gebruiker. De taak bewijst haar eigen identiteit met een ondertekende client-
assertie ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) en gebruikt de
grant `client_credentials` . Er is geen browser en geen toestemmingsscherm.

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

Zie [transcript 02](transcripts/02-client-credentials.md). Het toont ook
`notes-indexer`, een tweede service die zich met een client secret authenticeert.

### Enterprise-managed authorization

Alice heeft zich al via de IdP van haar bedrijf aangemeld bij een AI-agent, dus de agent
heeft haar ID-token. De agent vraagt de IdP om dat ID-token om te wisselen voor een
Identity Assertion JWT Authorization Grant (ID-JAG) met tokenuitwisseling
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Vervolgens biedt de agent
de ID-JAG aan bij de MCP-autorisatieserver met de JWT bearer-grant. Alice ziet
geen toestemmingsscherm; het beleid van de IdP bepaalt wat de agent mag doen.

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

Zie [transcript 03](transcripts/03-enterprise-managed-authorization.md). Het
laatste verzoek stuurt de ID-JAG rechtstreeks naar de MCP-server, die deze afwijst.

## Lees de issuer en doelgroep van elk token

### Issuers en doelgroepen in de ID-JAG-uitwisseling

Drie tokens, twee issuers, drie doelgroepen. Elk token is alleen geldig bij de
volgende stap. De labels zijn de echte claimwaarden uit de fixture, en een test
vergelijkt ze met de tokens die over de lijn worden verstuurd.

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

- Het **ID-token**'heeft als doelgroep de SSO-client (`notes-agent-sso`). Het bewijst
  dat Alice zich heeft aangemeld bij de agent. Het is nergens anders bruikbaar.
- De **ID-JAG**'heeft als doelgroep de issuer van de MCP-autorisatieserver. De EMA-
  specificatie zegt dat de tokenuitwisseling `audience` "**MUST** de issuer
  identifier van de Resource Authorization Server" moet zijn, en dat de `resource`, indien ingesteld,
  "**MUST** Resource Identifier van de MCP Server" moet zijn
  ([EMA-sectie 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Het **toegangstoken**'heeft als doelgroep de MCP-server. De autorisatieserver
  "**MUST**" het "beperken tot de MCP Server die wordt geïdentificeerd door de `resource` claim
  in de ID-JAG" (EMA-sectie 5.1).

De MCP-server accepteert alleen `at+jwt` tokens
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) van zijn eigen
autorisatieserver, met zichzelf als doelgroep. Daarom accepteert deze nooit
een ID-JAG, hoewel Alice het onderwerp van beide tokens is.

### Issuers en doelgroepen in het client credentials-contract

Bij M2M geeft de client zijn eigen assertie uit en is er nergens een gebruiker.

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

De client credentials-extensie zegt dat de assertie de `iss` en `sub` als
client-ID heeft, en dat de `aud` de issuer-identifier van de autorisatieserver als enige waarde heeft, niet de URL van het tokenendpoint
als enige waarde", niet de URL van het tokenendpoint
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
De fixture wijst een assertie af die aan het tokenendpoint is gericht, en
wijst ook een opnieuw afgespeelde assertie af.

### Elk token in het lab

| Token | Issuer (`iss`) | Onderwerp (`sub`) | Doelgroep (`aud`) | Handelt namens | Gecontroleerd door |
| --- | --- | --- | --- | --- | --- |
| Toegangstoken voor gebruikersdelegatie | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, via `notes-desktop` | MCP-server A |
| Clientassertie | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Niemand. Deze bewijst de identiteit van de client. | MCP-autorisatieserver |
| Toegangstoken voor client credentials | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | De service zelf | MCP-server B |
| ID-token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, die zich aanmeldt bij de agent | De agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, via `notes-agent` | MCP-autorisatieserver |
| EMA-toegangstoken | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, via `notes-agent` | MCP-server A |

Een token voor server B wordt afgewezen door server A. Dat geldt ook voor een token met beide
servers in de doelgroep, een token van tenant 2 en een token dat de root-issuer noemt
`https://auth.example.com`, en voor een verlopen token. Elk daarvan krijgt
`401 invalid_token`.

## Service-identiteit versus gebruikersdelegatie

Beide extensies slaan de browser over, dus ze zijn makkelijk te verwarren. Het verschil zit in
waar het token over gaat. Hier `notes-indexer` gebruikt client credentials en
`notes-agent` gebruikt EMA voor dezelfde notes-server.

| Vraag | Client credentials (service-identiteit) | Enterprise-managed authorization (gebruikersdelegatie) |
| --- | --- | --- |
| Extensie | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| Wie start deze? | Een geplande taak, zonder aanwezige gebruiker | Alice, via een AI-agent waarbij ze is aangemeld |
| Wie staat in voor de aanroeper? | De client zelf, met een secret of een ondertekende assertie | De bedrijfs-IdP, met een ID-JAG over Alice |
| Grant bij de MCP-autorisatieserver | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Browseromleiding | Geen | Geen. De agent bezoekt nooit het autorisatieendpoint van de MCP-autorisatieserver. |
| Toegangstoken `sub` | `notes-indexer`, de client | `00u-alice`, de gebruiker |
| Toegangstoken `client_id` | `notes-indexer` | `notes-agent` |
| Toegangstoken `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Wie stelt de scopes vast? | De toestemming van de autorisatieserver voor die client (`notes:read`) | Het IdP-beleid voor de groep van de gebruiker, gevolgd door de autorisatieserver |
| `list_my_notes` (handelt namens een gebruiker) | 403 `user_delegation_required` | 200, handelt namens `00u-alice` |
| `index_stats` (servicetool) | 200, geen gebruiker: de service handelt als zichzelf | 200, handelend namens `00u-alice` |
| Vernieuwingstoken | Geen. Vraag een nieuw token aan met dezelfde inloggegevens. | Geen. Haal een verse ID-JAG op bij de IdP. |

Een client credentials-token heeft `sub` gelijk aan `client_id`. De notes-server
behandelt dat als "geen gebruiker" en weigert tools die namens een gebruiker handelen. Dat is server
beleid in dit lab, geen regel uit de extensie. Uw server bepaalt welke
tools een service mag aanroepen. Laat een client-ID die toevallig overeenkomt met de
subject van een gebruiker nooit als die gebruiker handelen; de autorisatieserver in dit lab weigert
zo'n client te registreren.

Beleid werkt via EMA op dezelfde manier. Bob zit in sales, dus de IdP geeft hem
`notes:read` uitsluitend. Wanneer `create_note` om `notes:write`, gaat de agent een stap
verder, maar de IdP blijft alleen-lezen aangeven en de agent stopt met
`403 insufficient_scope` in plaats van het opnieuw te proberen.

## Onderhandel over de extensie en val terug als die ontbreekt

Extensies zijn opt-in: "Extensies zijn opt-in en nooit standaard actief"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Elke partij geeft aan wat zij ondersteunt:

- De client vermeldt de extensie in elke aanvraag in
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. De
  transcripten tonen die in elke `tools/call`.
- Voor EMA controleert de client de metadata van de MCP-autorisatieserver op
  `urn:ietf:params:oauth:grant-profile:id-jag` in
  `authorization_grant_profiles_supported` (EMA-sectie 6), en de metadata van de IdP op
  metadata op `urn:ietf:params:oauth:token-type:id-jag` in
  `identity_chaining_requested_token_types_supported`.
- Voor client credentials vermeldt de autorisatieserver `client_credentials`
  in `grant_types_supported`. Een MCP-server kan de extensie ook adverteren in
  zijn `server/discover` mogelijkheden, wat de extensie optioneel maar
  aanbevolen noemt.

Wanneer een partij een extensie niet ondersteunt, "moet de ondersteunende partij
ofwel terugvallen op het gedrag van het kernprotocol, of de aanvraag weigeren met een
passende fout als de extensie verplicht is"
([Geleidelijke terugval](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Het lab test beide uitkomsten:

| Situatie | Wat de client doet | Toegang verleend |
| --- | --- | --- |
| De autorisatieserver adverteert het ID-JAG-profiel niet en de agent heeft een terugvaloptie | Gebruikt de kernstroom voor autorisatiecodes. De agent roept de IdP nooit aan. | Hetzelfde `notes:read` waarom het zou hebben gevraagd |
| Hetzelfde, maar de agent vereist EMA | Geeft `ExtensionUnavailable` voordat er een tokenaanvraag wordt verstuurd | Niets |
| De autorisatieserver ondersteunt `client_credentials` | Geeft `ExtensionUnavailable`. Er worden geen inloggegevens verstuurd. | Niets |
| De MCP-server adverteert de client credentials-extensie niet | Werkt nog steeds: de metadata van de autorisatieserver bepaalt | `reports:read` uitsluitend |

Terugvallen betekent nooit om meer vragen. De terugvallende client vraagt de
scopes aan die de MCP-server heeft opgegeven, niet iets wat de extensie mogelijk had toegestaan. Zie
[transcript 04](transcripts/04-extension-not-advertised.md).

## Metadata van een issuer met een pad ophalen

De issuer van tenant 1 heeft een pad: `https://auth.example.com/tenant1`. Er zijn twee
manieren om een `/.well-known/` naam in zo'n URL te plaatsen:

- **Invoegen in het pad** plaatst de well-known-naam tussen de host en het pad.
- **Toevoegen aan het pad** plaatst de well-known-naam achter het pad.

Voor issuer-URL's met padcomponenten moeten "clients **MOETEN** eindpunten in deze
voorrangsvolgorde proberen"
([Ontdekking van autorisatieservers](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. OAuth 2.0-metadata van de autorisatieserver met invoeging in het pad:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID Connect-discovery met invoeging in het pad:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID Connect-discovery met toevoeging aan het pad:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Voor een issuer zonder pad, zoals de IdP, probeert de client
`/.well-known/oauth-authorization-server` en vervolgens
`/.well-known/openid-configuration` op de hoofdmap.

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

De fixture kan de metadata van tenant 1 op alle drie de URL's aanbieden. Hij
biedt ook een lokdocument aan op de hoofdmap van de host, met als issuer `https://auth.example.com`
en met een `notes:admin` scope. De client stopt bij de eerste `200`, vraagt nooit
de URL van de hoofdmap op en weigert elk document waarvan de `issuer` niet exact overeenkomt met
de issuer die is opgezocht. De specificatie zegt dat als de issuers verschillen,
"de client **MAG NIET** de metadata gebruiken". De MCP Python SDK bouwt dezelfde
lijst op, en een test vergelijkt de twee. Zie
[transcript 05](transcripts/05-pathful-issuer-discovery.md), waarin de eerste twee
URL's antwoord geven met `404`.

## Reken niet op een vernieuwingstoken

De [regels voor vernieuwingstokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) geven clients toestemming, geen belofte. Een client "**MAG** toevoegen
`offline_access` aan de `scope` parameter" wanneer de autorisatieserver
het vermeldt in `scopes_supported`, en de client "**MAG NIET** ervan uitgaan dat vernieuwingstokens worden
uitgegeven; de AS behoudt zich de vrijheid voor". MCP-servers "**ZOU**" niet
`offline_access` moeten vermelden in hun metadata voor beveiligde resources.

Tenant 1 vermeldt `offline_access` en de `refresh_token` grant, maar in dit
scenario weigert de tenant er een uit te geven. De tenant verleent `notes:read` en laat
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

De client probeert het niet opnieuw met extra scopes en verstuurt geen vernieuwing
waarvoor hij geen token heeft. Wanneer het toegangstoken verloopt, voert hij opnieuw autorisatie uit
met exact dezelfde scopes als de eerste keer. Zie
[transcript 06](transcripts/06-refresh-token-declined.md).

Twee verwante regels gelden overal in het lab:

- Vernieuwing verruimt de scope nooit. Een vernieuwingsaanvraag die om meer vraagt dan de
  oorspronkelijke toekenning krijgt `invalid_scope`
  ([RFC 6749 sectie 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  een vernieuwingstoken kan niet naar een andere resource worden overgezet en elk geroteerd vernieuwingstoken
  kan maar één keer worden gebruikt. Voor meer scope moet de gebruiker altijd opnieuw worden gevraagd.
- EMA-toegangstokens worden zonder vernieuwingstoken geleverd. De autorisatieserver
  "ZOU geen Refresh Token moeten retourneren" voor een ID-JAG, en de client krijgt een nieuwe
  ID-JAG wanneer het toegangstoken verloopt
  ([ID-JAG-sectie 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Controleer drie verschillende issuers

"Issuer" komt aan bod in drie afzonderlijke controles, die elk een andere
aanval tegengaan:

| Controle | Vergelijk | Met | Regel | Bij afwijking |
| --- | --- | --- | --- | --- |
| Issuer van metadata | `issuer` in het metadatadocument | De issuer waarmee u de URL hebt opgebouwd | [RFC 8414 sectie 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Gebruik de metadata niet |
| Issuer van autorisatierespons | `iss` in de omleiding terug naar uw app | De issuer waarnaar u de gebruiker hebt gestuurd | [RFC 9207 sectie 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Wissel de code niet in en toon de fout niet |
| Issuer van toegangstoken | `iss` claim in het token | De eigen autorisatieserver van de MCP-server | [RFC 9068 sectie 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

De tweede controle voorkomt een verwisselingsaanval, waarbij een kwaadwillende autorisatieserver
uw app ertoe brengt de code van een andere server naar die server te sturen. MCP-clients "**MOETEN**
de validatie van RFC 9207 sectie 2.4 uitvoeren voordat ze de
autorisatiecode naar een tokenendpoint versturen" en vergelijken met een eenvoudige tekenreeksvergelijking,
zonder omzetting van hoofdletters of kleine letters en zonder normalisatie van afsluitende schuine strepen
([Validatie van autorisatierespons](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` in de respons | Actie van de client |
| --- | --- | --- |
| `true` | Aanwezig | Vergelijk met de vastgelegde issuer |
| `true` | Ontbreekt | Wijs de respons af |
| `false` of ontbreekt | Aanwezig | Vergelijk met de vastgelegde issuer |
| `false` of ontbreekt | Ontbreekt | Ga verder |

De tests van het lab doorlopen elke rij van die tabel met de MCP Python SDK
`validate_authorization_response_iss`, en controleren dat een afwijking de
client stopt voordat er een tokenaanvraag wordt verstuurd. Het TypeScript-voorbeeld in
[MCP-beveiliging](../../02-Security/samples/cimd-dcr-auth/README.md) bevat dezelfde
controles in
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"een issuer-afwijking moet vóór de tokenuitwisseling tot stoppen leiden".

> [!WARNING]
> De subject van een token vertelt niet wie het heeft uitgegeven. Zowel het ID-JAG als het toegangstoken hebben betrekking op
> een `00u-alice`. Controleer altijd `iss`, `aud`, en `typ`
> samen, en vertrouw alleen issuers die u hebt geconfigureerd.

## Registreer één keer per autorisatieserver

Clients die elke optie ondersteunen "**ZOU**" in deze volgorde moeten registreren
([Clientregistratie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Vooraf geregistreerde clientinformatie voor die autorisatieserver.
2. Een Client ID Metadata Document (CIMD), wanneer de autorisatieserver
   `client_id_metadata_document_supported`.
3. Dynamische clientregistratie (DCR), die is verouderd en wordt gehandhaafd voor
   achterwaartse compatibiliteit.
4. Vraag het de gebruiker.

Inloggegevens horen bij de autorisatieserver die ze heeft uitgegeven. Clients
"**MOETEN** die inloggegevens koppelen aan de specifieke autorisatieserver
die ze heeft uitgegeven, op basis van de `issuer` identifier van de autorisatieserver", en
"**MOGEN NIET** clientinloggegevens van een andere autorisatieserver hergebruiken"
(dezelfde pagina, Binding aan autorisatieserver).

In [transcript 07](transcripts/07-client-registration.md), schakelt de notes-server
over van tenant 1 naar tenant 2. Drie desktopclients beschikken over `notes-desktop`,
uitgegeven door tenant 1, dus geen enkele stuurt die naar tenant 2:

- De CIMD-client gebruikt zijn HTTPS-client-ID, die werkt bij elke autorisatieserver
  die CIMD ondersteunt. De client roept het registratie-eindpunt nooit aan.
- Een DCR-client die `application_type` weglaat, wordt afgewezen, omdat OIDC
  het behandelt als `web` en een `web` app geen loopback-omleidings-URI kan gebruiken. DCR-
  clients "**MOETEN** een geschikte `application_type`".
- Een DCR-client die `application_type: "native"` verstuurt, slaagt en slaat de
  nieuwe client-ID op onder de issuer van tenant 2.

DCR kan ook geen service-identiteit aanmaken. De autorisatieserver in dit
lab registreert alleen openbare clients met de `authorization_code` en
`refresh_token` grants, en een CIMD-document kan zichzelf geen
`client_credentials`.

## Verstuur aanvraagmetadata die de server kan controleren

Elke MCP-aanvraag in de transcripten bevat `Mcp-Method` en `Mcp-Name`
headers naast de JSON-RPC-body
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
De fixture-MCP-server controleert het token en weigert vervolgens een aanvraag waarvan de headers
niet overeenkomen met de body, met HTTP-statuscode `400` en een JSON-RPC-fout `-32020`, voordat de server
een tool uitvoert. De
client stuurt ook de protocolversie en clientinformatie mee in `_meta` bij elke
aanvraag, omdat geen sessie die onthoudt.

## Voer het lab uit

Volg de [Python-oplossing](solution/python/README.md) om alles in te stellen en voer daarna de
demo uit met `solution/python`:

```powershell
python -W error demo.py
```

De demo voert acht scenario's uit en drukt één JSON-rapport af. De vastgelegde HTTP-
transcripten tonen dezelfde aanvragen op de draad:

| Transcript | Waar u op moet letten |
| --- | --- |
| [01 Gebruikersdelegatie](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` in de omleiding, opschaling naar `notes:read notes:write` |
| [02 Client credentials](transcripts/02-client-credentials.md) | Client assertion, `sub` is gelijk aan `client_id`, `403 user_delegation_required` |
| [03 Door de onderneming beheerde autorisatie](transcripts/03-enterprise-managed-authorization.md) | Tokenuitwisseling `audience`, JWT bearer grant, ID-JAG afgewezen door de MCP-server |
| [04 Extensie niet geadverteerd](transcripts/04-extension-not-advertised.md) | Geen IdP-aanvraag, terugval op de autorisatiecodestroom |
| [05 Ontdekking van issuer met pad](transcripts/05-pathful-issuer-discovery.md) | Twee `404` antwoorden, daarna metadata op de derde URL |
| [06 Vernieuwingstoken geweigerd](transcripts/06-refresh-token-declined.md) | `offline_access` aangevraagd, `notes:read` verleend, opnieuw autoriseren |
| [07 Clientregistratie](transcripts/07-client-registration.md) | CIMD, een afgewezen DCR-verzoek, en daarna `application_type` `native` |

### Verwachte uitvoer

Het rapport is hier ingekort: sommige sleutels zijn weggelaten en elke weergegeven waarde
komt exact overeen met de demo. Een test controleert dit blok aan de hand van `demo.py`.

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

## Het gedrag verifiëren

Voer vanuit `solution/python`, het volgende uit:

```powershell
python -W error -m pytest -q
```

Verwacht 33 geslaagde tests. Elke test eindigt met een audit die het verzoeken
logboek leest, elk uitgegeven of geaccepteerd token controleert en het vergelijkt met
limieten uit de configuratie: de scopes die elke MCP-server definieert, de limieten van elke
service en het IdP-beleid van elke groep. Ook een vernieuwing wordt gecontroleerd
aan de hand van de grant waaruit deze is voortgekomen. Geen enkele test kan dus slagen terwijl een flow ongemerkt
de toegang uitbreidt; een meta-test bewijst dat de audit elke vorm van uitbreiding detecteert.

| Criterium | Test |
| --- | --- |
| Issuers en audiences in het ID-JAG-uitwisselingsdiagram komen overeen met echte tokens | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Issuers en audiences in het diagram van het client credentials-contract komen overeen met echte tokens | `test_c1_client_credentials_contract_issuers_and_audiences` |
| De tabel met service-identiteit versus gebruikersdelegatie komt overeen met de fixtures | `test_c2_service_identity_versus_user_delegation_table` |
| Alleen lokale metadata, met sockets uitgeschakeld | `test_c3_all_metadata_comes_from_local_fixtures` |
| Issuer met pad: invoegen en daarna toevoegen, in SEP-2351-volgorde | `test_c4_pathful_issuer_insertion_then_appending_order` |
| De autorisatieserver weigert een vernieuwingstoken en de client autoriseert opnieuw met dezelfde scopes | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Gebruikersdelegatie met PKCE en `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Drie verschillende audiences, en de MCP-server accepteert nooit een ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Een token met de verkeerde audience wordt geweigerd | `test_wrong_audience_token_rejected` |
| Terugval wanneer EMA niet wordt aangekondigd | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client credentials worden niet ondersteund | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` mismatch wordt afgewezen vóór het tokenverzoek | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Drie issuer-controles zijn verschillend | `test_three_issuer_checks_are_distinct` |
| Een vernieuwing verruimt de scope nooit | `test_refresh_never_broadens_scope` |
| EMA vernieuwt met een nieuwe ID-JAG, niet met een vernieuwingstoken | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| De autorisatieserver weigert ongeldige ID-JAG's: verkeerde `aud`, `resource`, `client_id`, `typ`, of ondertekeningssleutel, verlopen, geen subject of een scope buiten de ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| De IdP past groepsbeleid en de audience-regels toe bij de tokenuitwisseling | `test_idp_enforces_policy_on_token_exchange` |
| Client credentials blijven binnen de limiet van elke service | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Beide token-endpoints weigeren meerdere clientauthenticatiemethoden met HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` en `Mcp-Name` moeten overeenkomen met de body | `test_mcp_request_headers_must_match_body` |
| Credentials gekoppeld aan issuer | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registratievolgorde, CIMD en DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| De providers van de MCP Python SDK werken met de fixtures | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| De audit detecteert uitbreiding | `test_audit_detects_each_kind_of_broadening` |
| De transcripts en deze README komen overeen met de fixtures | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

De [TypeScript-port](solution/typescript/README.md) voert tests uit met dezelfde
audit. Voer vanuit `solution/typescript`, uit `npm ci`, `npm run build`en
`npm test`. Ze omvatten de drie audiences, de afwijzing van de verkeerde audience, de
terugval en de correcte foutafhandeling daarvan, de RFC 9207 `iss` mismatch, het geweigerde
vernieuwingstoken, ontdekking van issuers met paden en credentials gekoppeld aan issuer.

## Probeer het met een echte tenant

Als je het lab opnieuw wilt uitvoeren met een echte identiteitsprovider, controleer dan eerst de gepubliceerde
metadata. Zoek naar `authorization_grant_profiles_supported` op de MCP-
autorisatieserver en `identity_chaining_requested_token_types_supported`
op de IdP. Als een van beide ontbreekt, ondersteunt de provider EMA niet en moet je
client terugvallen zoals in transcript 04. Vergelijk daarna de gedecodeerde tokens
met de tabel in [Elk token in het lab](#every-token-in-the-lab).

> [!NOTE]
> Dit lab is niet uitgevoerd met Microsoft Entra ID, Okta of een andere
> gehoste IdP. Of een bepaalde provider ID-JAG's uitgeeft, en met welke claims, is
> **NIET GEVERIFIEERD** in dit lab. De [les over Entra ID](../mcp-security-entra/README.md)
> laat een werkende configuratie voor gebruikersdelegatie met een echte tenant zien.

## Wat dit lab niet verifieert

Deze zaken vielen buiten de uitgevoerde tests en zijn elk gemarkeerd als **NIET GEVERIFIEERD**:

- Het gedrag van echte identiteitsproviders, waaronder Microsoft Entra ID en Okta.
- Echte netwerkinfrastructuur en TLS. Alle verzoeken zijn functieaanroepen binnen hetzelfde proces.
- Onderdelen van het Python-lab die de TypeScript-port niet herhaalt, zoals
  de SDK-providertests en registratie via CIMD en DCR. De README vermeldt ze.
- Markdown-linting en het renderen van Mermaid in deze README.
- Volledige MCP-serverconformiteit. De fixture-server geeft alleen `tools/call` terug.
  Het object capabilities is het object dat een `server/discover` resultaat zou bevatten,
  maar de server biedt de methode `server/discover` niet aan.
- SAML-assertions of vernieuwingstokens van de IdP als subject voor de tokenuitwisseling.
- Sleutelbeheer in productie. De fixtures genereren tijdelijke sleutels bij het opstarten.

## Verband met andere lessen

- [MCP-beveiliging](../../02-Security/README.md) introduceert OAuth voor MCP en bevat het
  TypeScript-voorbeeld voor CIMD en DCR.
- [Entra ID](../mcp-security-entra/README.md) geeft generieke Entra-toegangstokens uit
  voor gebruikersdelegatie. De ID-JAG-uitwisseling komt er niet in aan bod.
- [OAuth 2.0-demo](../mcp-oauth2-demo/README.md) draait een Spring-autorisatie-
  server met `client_credentials`. Deze demo dateert van vóór het contract voor de uitbreiding met client credentials,
  zoals de audience van de clientassertion.

## Herkomst van de bronnen

Gecontroleerd op 2026-12-03 aan de hand van de gepubliceerde pagina's hieronder. Beide autorisatie-
uitbreidingen staan vermeld als **Stabiel** in het
[overzicht van uitbreidingen](https://modelcontextprotocol.io/extensions/overview).

### Normatieve bronnen

| Onderwerp | Bron | Status |
| --- | --- | --- |
| EMA: tokenuitwisseling `audience` en `resource` (MOET), audience van toegangstoken (MOET), ontdekking via `authorization_grant_profiles_supported` | [EMA-overzicht](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA-specificatie 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) secties 4, 5.1, 6 | SEP-990, stabiel |
| ID-JAG-indeling, `typ` `oauth-id-jag+jwt`, geen vernieuwingstoken (MAG NIET), IdP-metadata | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) secties 4.4.1, 4.4.3, 7 | IETF-internetconcept |
| Client credentials: assertion `iss`, `sub`, en `aud` (alleen issuer), clientmogelijkheid in `_meta`, optionele aankondiging door server | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specificatie 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabiel |
| Uitbreidingen zijn opt-in; val terug of wijs af wanneer ze niet worden ondersteund | [Overzicht van uitbreidingen](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Actueel |
| Ontdekkingsvolgorde voor issuers met paden (MOET), exacte metadata-issuer (MOET) | [Ontdekking van autorisatieserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAG), geen vernieuwingstoken veronderstellen (MAG NIET), niet in resourcemetadata (MAG NIET) | [Vernieuwingstokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Bij een step-up-verzoek wordt de unie van scopes aangevraagd | [Autorisatieflow voor step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Validatie van autorisatieantwoord `iss` validatie (MOET), geen normalisatie (MAG NIET) | [Validatie van autorisatieantwoord](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registratievolgorde (ZOU MOETEN), `application_type` (MOET), credentials gekoppeld aan issuer (MOET) | [Clientregistratie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR verouderd |
| Vernieuwing kan de scope niet verruimen | [RFC 6749 sectie 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metadata-URL's en issuer komen overeen | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) secties 3.1 en 3.3 | RFC |
| Toegangstoken `typ` `at+jwt` en `iss` en `aud` controles | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) sectie 4 | RFC |
| Tokenuitwisseling, JWT-bearer-grant en clientassertions, PKCE, resource indicators, metadata van beschermde resources | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Labpraktijk, geen specificatie

- De `user_delegation_required` fout en de regel dat servicetokens geen
  gebruikershulpmiddelen mogen aanroepen, zijn serverbeleid van dit lab.
- Het groepsbeleid van de IdP, de scope-limieten per service en de keuze van de
  autorisatieserver om `offline_access` te laten vallen, zijn fixture-instellingen.
- Opnieuw autoriseren met dezelfde scopes nadat een vernieuwingstoken is geweigerd, is een veilige
  praktijk die voortvloeit uit het bovenstaande MOET NIET. De specificatie schrijft niet
  voor wat de client daarna doet.
- Een client-ID weigeren die overeenkomt met een gebruikerssubject, opnieuw afgespeelde
  assertions afwijzen en de geldigheidsduur van assertions beperken tot 300 seconden zijn beveiligings-
  keuzes.
- `X-Fixture-User` staat voor een browsersessie. Echte autorisatieservers
  gebruiken cookies en een aanmeldpagina.

Terug naar [Geavanceerde onderwerpen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
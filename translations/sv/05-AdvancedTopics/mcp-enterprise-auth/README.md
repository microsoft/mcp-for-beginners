# Vem utfärdade den här tokenen, och vem är den avsedd för?

> Den här lektionen är inriktad på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Varje åtkomsttoken besvarar två frågor: vem som utfärdade den och vem den är avsedd för. I
den här övningen kör du tre sätt att hämta en token för en MCP-server, sida vid sida,
mot lokala testdata. Sedan läser du varje tokens utfärdare (`iss`), subjekt
(`sub`)och målgrupp (`aud`), och ser servrarna avvisa token som
besvarar någon av frågorna felaktigt.

Tänk dig en kontorsbyggnad. Ett **besökskort** innebär delegering av användarbehörighet: receptionen
skriver ut det åt en gäst, för ett våningsplan, efter att gästen har loggat in. En **leverans
biljetts** ger tillträde åt ett fordon, men ingen person står bakom det,
så det kan inte öppna någons kontor. Ett **anställningskort** utfärdat av huvudkontoret
är auktorisering som hanteras av företaget (EMA): huvudkontoret går i god för den
anställda, och den lokala receptionen byter ut det brevet mot ett våningskort. Ingen
använder huvudkontorets brev för att öppna en dörr direkt.

Övningen omfattar två stabila auktoriseringstillägg, en ändring av hur klienter
hittar metadata och de kontroller som hindrar att token missbrukas:

- [Auktorisering som hanteras av företaget](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabil)
- [OAuth-klientautentiseringsuppgifter](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabil)
- [Identifiering av auktoriseringsserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  för utfärdare med en sökväg (SEP-2351)
- [Uppdateringstoken](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  som en auktoriseringsserver kan välja att inte utfärda (SEP-2207)
- Kontroller av utfärdare i auktoriseringssvar
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), samt klient-
  autentiseringsuppgifter sparade per utfärdare

> [!IMPORTANT]
> Allt här är pedagogiska testdata. Identitetsleverantören, auktoriserings-
> servrarna och MCP-servrarna är Python-objekt som signerar token med tillfälliga
> ES256-nycklar och en fast klocka. Förfrågningar lämnar aldrig processen. Kopiera inte
> testdata till produktion. Använd i stället din identitetsleverantör och MCP SDK.

## Lärandemål

- Rita upp de tre flödena: delegering av användarbehörighet med auktoriseringskod och PKCE,
  maskin-till-maskin (M2M) med klientautentiseringstillägget och EMA
  utbyte av en identitetsförsäkran mot en åtkomsttoken.
- Ange utfärdare, subjekt och målgrupp för varje token i varje flöde och
  förklara varför ID-tokenen, ID-JAG-tokenen och åtkomsttokenen har tre
  olika målgrupper.
- Jämför en tjänsteidentitet med en användare som delegerats via företagets
  identitetsleverantör (IdP).
- Upptäck när en auktoriseringsserver inte annonserar ett tillägg och gå
  tillbaka till kärnflödet eller misslyckas på ett kontrollerat sätt.
- Skapa metadatasökvägarna för en utfärdare med en sökväg, i den ordning MCP kräver.
- Hantera en auktoriseringsserver som väljer att inte utfärda en uppdateringstoken,
  utan att begära mer åtkomst.
- Skilj mellan de tre utfärdarkontrollerna: metadatautfärdare, utfärdare i
  auktoriseringssvaret och åtkomsttokenens utfärdare.
- Lagra klientautentiseringsuppgifter per auktoriseringsserverutfärdare och registrera i
  rekommenderad ordning.

## Förkunskaper

Läs OAuth-avsnitten i [MCP-säkerhet](../../02-Security/README.md).
[Lektion om Entra ID](../mcp-security-entra/README.md) och
[OAuth 2.0-demot](../mcp-oauth2-demo/README.md) visar en verklig klientorganisation och en Spring-
auktoriseringsserver. Den här övningen behöver ingetdera.

| Språk | Körmiljö | Fastlåst SDK | Instruktioner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-lösning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Ingen; TypeScript `6.0.3` för bygget | [TypeScript-lösning](solution/typescript/README.md) |
| HTTP | Valfri Markdown-visare | Ingen | [Transkriptioner](#run-the-lab) |

Inga molnresurser, konton eller nätverksåtkomst behövs. TypeScript-
porteringen kör kärnkontraktet med samma lokala utfärdare. Den upprepar inte
varje Python-test; se dess README.

Räkna med 60 till 90 minuter.

## Träffa parterna

| Part | Identifierare | Roll |
| --- | --- | --- |
| Företagets identitetsleverantör | `https://idp.example.com` | Loggar in användare och utfärdar ID-token och ID-JAG-token |
| MCP-auktoriseringsserver, klientorganisation 1 | `https://auth.example.com/tenant1` | Utfärdar åtkomsttoken för båda MCP-servrarna. Dess utfärdare har en sökväg. |
| MCP-auktoriseringsserver, klientorganisation 2 | `https://auth.example.com/tenant2` | Används endast när anteckningsservern flyttas |
| MCP-server A | `https://mcp.example.com/notes` | Anteckningsverktyg: `list_my_notes`, `create_note`, `index_stats` |
| MCP-server B | `https://mcp.example.com/reports` | Rapportverktyg: `nightly_summary` |
| Användare | `00u-alice` (ekonomi), `00u-bob` (försäljning) | Företagets policy ger ekonomi läs- och skrivbehörighet, försäljning endast läsbehörighet |

Klienterna är `notes-desktop` (en skrivbordsapp som en användare loggar in i),
`notes-agent` (en AI-agent som företagets identitetsleverantör går i god för), och två tjänster
utan användare: `notes-indexer` och `nightly-report-bot`.

## Tre sätt att hämta en åtkomsttoken

### Delegering av användarbehörighet med auktoriseringskod och PKCE

Det här är MCP:s kärnflöde. Alice använder en skrivbordsapp. Appen skickar hennes webbläsare
till MCP-auktoriseringsservern med en PKCE-utmaning
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) och en `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) som anger
MCP-servern. Den åtkomsttoken som kommer tillbaka gäller Alice och är avsedd för just den
servern.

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

När `create_note` returnerar `403 insufficient_scope`, kör appen
[flödet för utökad behörighet](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
och begär en sammanslagning av det som den tidigare begärde och det som utmaningen
anger (SEP-2350). Se [transkription 01](transcripts/01-user-delegation.md).

### Maskin-till-maskin med klientautentiseringstillägget

Ett nattligt jobb har ingen användare. Det bevisar sin egen identitet med en signerad klient-
försäkran ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) och använder
beviljandet `client_credentials` . Ingen webbläsare eller samtyckessida behövs.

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

Se [transkription 02](transcripts/02-client-credentials.md). Den visar också
`notes-indexer`, en andra tjänst som autentiserar med en klienthemlighet.

### Auktorisering som hanteras av företaget

Alice har redan loggat in i en AI-agent via företagets identitetsleverantör, så agenten
har hennes ID-token. Agenten ber identitetsleverantören att växla ID-tokenen mot en
JWT-auktoriseringsgrant med identitetsförsäkran (ID-JAG) med hjälp av tokenutbyte
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Därefter skickar den
ID-JAG-tokenen till MCP-auktoriseringsservern med JWT-bärarbeviljandet. Alice ser
ingen samtyckessida, och identitetsleverantörens policy avgör vad agenten får göra.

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

Se [transkription 03](transcripts/03-enterprise-managed-authorization.md). Dess
sista förfrågan skickar ID-JAG-tokenen direkt till MCP-servern, som avvisar den.

## Läs varje tokens utfärdare och målgrupp

### Utfärdare och målgrupper i ID-JAG-utbytet

Tre token, två utfärdare, tre målgrupper. Varje token fungerar bara vid
nästa steg. Etiketterna är de verkliga anspråksvärdena från testdata, och ett test
jämför dem med tokenen som skickas över nätet.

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

- ID- **tokenen**'s målgrupp är SSO-klienten (`notes-agent-sso`). Den visar att
  Alice loggade in i agenten. Den duger inte någon annanstans.
- ID- **JAG-tokenen**'s målgrupp är MCP-auktoriseringsserverns utfärdare. EMA-
  specifikationen säger att tokenutbytet `audience` "**MÅSTE** vara resursauktoriseringsserverns
  identifierare, och att `resource`, om den anges,
  "**MÅSTE** vara MCP-serverns resursidentifierare
  ([EMA avsnitt 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Åtkomst- **tokenen**'s målgrupp är MCP-servern. Auktoriseringsservern
  "**MÅSTE**" begränsa den "till den MCP-server som identifieras av `resource` anspråket
  i ID-JAG-tokenen" (EMA avsnitt 5.1).

MCP-servern godtar endast `at+jwt` token
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) från sin egen
auktoriseringsserver, med sig själv som målgrupp. Därför godtar den aldrig
en ID-JAG-token, trots att Alice är subjekt för båda.

### Utfärdare och målgrupper i klientautentiseringskontraktet

I M2M utfärdar klienten sin egen försäkran, och det finns ingen användare alls.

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

Klientautentiseringstillägget anger att försäkrans `iss` och `sub` är
klient-ID:t, och att dess `aud` är auktoriseringsserverns utfärdaridentifierare "som
enda värde", inte tokenändpunktens URL
([OAuth-klientautentiseringsuppgifter](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Testdata avvisar en försäkran adresserad till tokenändpunkten och
avvisar en återuppspelad försäkran.

### Varje token i övningen

| Token | Utfärdare (`iss`) | Subjekt (`sub`) | Målgrupp (`aud`) | Agerar för | Kontrolleras av |
| --- | --- | --- | --- | --- | --- |
| Åtkomsttoken för delegerad användarbehörighet | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, via `notes-desktop` | MCP-server A |
| Klientförsäkran | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Ingen. Den bevisar klientens identitet. | MCP-auktoriseringsserver |
| Åtkomsttoken för klientautentisering | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Tjänsten själv | MCP-server B |
| ID-token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, som loggar in i agenten | Agenten |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, via `notes-agent` | MCP-auktoriseringsserver |
| EMA-åtkomsttoken | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, via `notes-agent` | MCP-server A |

En token för server B avvisas av server A, liksom en token vars målgrupp innehåller båda
servrarna, en token från klientorganisation 2, en token som anger rotutfärdaren
`https://auth.example.com`och en utgången token. Var och en avvisas
`401 invalid_token`.

## Tjänsteidentitet jämfört med delegerad användarbehörighet

Båda tilläggen hoppar över webbläsaren, så de är lätta att blanda ihop. Skillnaden är
vem tokenen gäller. Här `notes-indexer` använder klientautentisering och
`notes-agent` använder EMA mot samma anteckningsserver.

| Fråga | Klientautentisering (tjänsteidentitet) | Auktorisering som hanteras av företaget (delegerad användarbehörighet) |
| --- | --- | --- |
| Tillägg | `io.modelcontextprotocol/oauth-client-credentials` (Stabil) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabil) |
| Vem startar det | Ett schemalagt jobb, utan någon användare närvarande | Alice, via en AI-agent som hon har loggat in i |
| Vem går i god för anroparen | Klienten själv, med en hemlighet eller en signerad försäkran | Företagets identitetsleverantör, med en ID-JAG-token som gäller Alice |
| Beviljande hos MCP-auktoriseringsservern | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Webbläsaromdirigering | Ingen | Ingen. Agenten besöker aldrig MCP-auktoriseringsserverns auktoriseringsändpunkt. |
| Åtkomsttoken `sub` | `notes-indexer`, klienten | `00u-alice`, användaren |
| Åtkomsttoken `client_id` | `notes-indexer` | `notes-agent` |
| Åtkomsttoken `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Vem begränsar omfattningarna | Auktoriseringsserverns tilldelning till den klienten (`notes:read`) | Identitetsleverantörens policy för användarens grupp, därefter auktoriseringsservern |
| `list_my_notes` (agerar för en användare) | 403 `user_delegation_required` | 200, agerar för `00u-alice` |
| `index_stats` (verktyg för tjänsten) | 200, ingen användare: tjänsten agerar som sig själv | 200, agerar för `00u-alice` |
| Uppdateringstoken | Ingen. Begär en ny token med samma autentiseringsuppgifter. | Ingen. Hämta en ny ID-JAG från IdP:n. |

En token med klientautentiseringsuppgifter har `sub` lika med `client_id`. Anteckningsservern
behandlar det som ”ingen användare” och nekar verktyg som agerar för en sådan. Det är en server-
policy i det här labbet, inte en regel från tillägget. Servern avgör vilka
verktyg en tjänst får anropa. Låt aldrig ett klient-ID som råkar matcha en användares
subject agera som den användaren; auktoriseringsservern i det här labbet vägrar att
registrera en sådan klient.

Policy fungerar likadant via EMA. Bob arbetar med försäljning, så IdP:n ger honom
`notes:read` endast. När `create_note` begär `notes:write`, kliver agenten
upp, men IdP:n säger fortfarande skrivskyddad, och agenten avbryter med
`403 insufficient_scope` i stället för att försöka igen.

## Förhandla om tillägget och använd reservlösning när det saknas

Tillägg är valfria: ”Tillägg är valfria och aldrig aktiva som standard”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Varje sida anger vad den stöder:

- Klienten listar tillägget i varje begärans
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. De
  transkripten visar det i varje `tools/call`.
- För EMA kontrollerar klienten MCP-auktoriseringsserverns metadata efter
  `urn:ietf:params:oauth:grant-profile:id-jag` i
  `authorization_grant_profiles_supported` (avsnitt 6 i EMA), och IdP:ns
  metadata efter `urn:ietf:params:oauth:token-type:id-jag` i
  `identity_chaining_requested_token_types_supported`.
- För klientautentiseringsuppgifter listar auktoriseringsservern `client_credentials`
  i `grant_types_supported`. En MCP-server kan också annonsera tillägget i
  sina `server/discover` funktioner, vilket tillägget kallar valfritt men
  rekommenderas.

När en sida inte stöder ett tillägg behöver ”den sida som stöder det antingen
återgå till protokollets grundläggande beteende eller avvisa begäran med ett
lämpligt fel om tillägget är obligatoriskt”
([Graciös degradering](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Labbet testar båda utfallen:

| Situation | Vad klienten gör | Åtkomst beviljad |
| --- | --- | --- |
| Auktoriseringsservern annonserar inte ID-JAG-profilen, och agenten har en reservlösning | Använder det grundläggande auktoriseringskodflödet. Den anropar aldrig IdP:n. | Detsamma `notes:read` den skulle ha begärt |
| Detsamma, men agenten kräver EMA | Utlöser `ExtensionUnavailable` innan någon tokenbegäran skickas | Ingenting |
| Auktoriseringsservern stöder inte `client_credentials` | Utlöser `ExtensionUnavailable`. Inga autentiseringsuppgifter skickas. | Ingenting |
| MCP-servern annonserar inte tillägget för klientautentiseringsuppgifter | Fungerar ändå: auktoriseringsserverns metadata avgör | `reports:read` endast |

Att använda reservlösning innebär aldrig att begära mer. Reservklienten begär de
scope som MCP-servern angav, inte något som tillägget eventuellt skulle ha tillåtit. Se
[transkript 04](transcripts/04-extension-not-advertised.md).

## Hitta metadata för en issuer med sökväg

Tenant 1:s issuer har en sökväg: `https://auth.example.com/tenant1`. Det finns två
sätt att placera ett `/.well-known/` namn i en URL som den här:

- **Infogning av sökväg** placerar det välkända namnet mellan värden och sökvägen.
- **Tillägg efter sökväg** lägger till det välkända namnet efter sökvägen.

För issuer-URL:er med sökvägskomponenter ”måste klienter **MUST** prova slutpunkter i följande
prioritetsordning”
([Upptäckt av auktoriseringsserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. OAuth 2.0-auktoriseringsservermetadata med infogning av sökväg:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID Connect-upptäckt med infogning av sökväg:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID Connect-upptäckt med tillägg efter sökväg:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

För en issuer utan sökväg, till exempel IdP:n, provar klienten
`/.well-known/oauth-authorization-server` och sedan
`/.well-known/openid-configuration` vid roten.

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

Fixturen kan tillhandahålla tenant 1:s metadata på någon av de tre URL:erna. Den
tillhandahåller också en vilseledande metadatafil på värdens rot som anger issuer `https://auth.example.com`
och erbjuder ett `notes:admin` scope. Klienten stannar vid den första `200`, begär aldrig
rot-URL:en och avvisar alla dokument vars `issuer` inte är exakt
den issuer den slog upp. Specifikationen säger att om issuers skiljer sig åt,
”får klienten **MUST NOT** använda metadata”. MCP Python SDK bygger samma
lista, och ett test jämför de två. Se
[transkript 05](transcripts/05-pathful-issuer-discovery.md), där de två första
URL:erna returnerar `404`.

## Förlita dig inte på en uppdateringstoken

Reglerna för [uppdateringstoken](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(i SEP-2207) ger klienterna tillåtelse, inte ett löfte. En klient "**MAY** lägga till
`offline_access` i `scope` parametern” när auktoriseringsservern listar
det i `scopes_supported`, och den "**MUST NOT** anta att uppdateringstoken kommer att
utfärdas; AS behåller rätten att avgöra”. MCP-servrar "**SHOULD NOT**" lista
`offline_access` i sin metadata för skyddade resurser.

Tenant 1 listar `offline_access` och beviljandet `refresh_token` , men i det här
scenariot väljer den att inte utfärda någon. Den beviljar `notes:read` och utelämnar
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

Klienten försöker inte igen med extra scope och skickar ingen uppdateringsbegäran
som den saknar token för. När åtkomsttokenen löper ut auktoriserar den igen
med exakt samma scope som den begärde första gången. Se
[transkript 06](transcripts/06-refresh-token-declined.md).

Två relaterade regler gäller överallt i labbet:

- En uppdatering utökar aldrig scope. En uppdateringsbegäran som begär mer än det
  ursprungliga beviljandet får `invalid_scope`
  ([RFC 6749 avsnitt 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  en uppdateringstoken kan inte flyttas till en annan resurs, och varje roterad uppdateringstoken
  kan bara användas en gång. Mer scope innebär alltid att användaren måste tillfrågas igen.
- EMA-åtkomsttokenar kommer utan uppdateringstoken. Auktoriseringsservern
  ”SHOULD NOT return a Refresh Token” för en ID-JAG, och klienten får en ny
  ID-JAG när åtkomsttokenen löper ut
  ([ID-JAG avsnitt 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Kontrollera tre olika issuers

”Issuer” förekommer i tre separata kontroller, och var och en stoppar en annan
attack:

| Kontroll | Jämför | Med | Regel | Vid avvikelse |
| --- | --- | --- | --- | --- |
| Issuer i metadata | `issuer` i metadatadokumentet | Issuern som URL:en byggdes från | [RFC 8414 avsnitt 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Använd inte metadata |
| Issuer i auktoriseringssvaret | `iss` i omdirigeringen tillbaka till din app | Issuern som användaren skickades till | [RFC 9207 avsnitt 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Lös inte in koden och visa inte felet |
| Issuer för åtkomsttoken | `iss` claim i tokenen | MCP-serverns egen auktoriseringsserver | [RFC 9068 avsnitt 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Den andra kontrollen stoppar en förväxlingsattack, där en skadlig auktoriseringsserver
lurar appen att skicka en annan servers kod till den. MCP-klienter "**MUST**
tillämpa valideringen i RFC9207 avsnitt 2.4 innan de skickar
auktoriseringskoden till någon token-endpoint”, och de jämför med enkel sträng-
jämförelse, utan skiftlägesnormalisering eller normalisering av avslutande snedstreck
([Validering av auktoriseringssvar](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` i svaret | Klientåtgärd |
| --- | --- | --- |
| `true` | Finns | Jämför med den registrerade issuern |
| `true` | Saknas | Avvisa svaret |
| `false` eller saknas | Finns | Jämför med den registrerade issuern |
| `false` eller saknas | Saknas | Fortsätt |

Labbet kör tester för varje rad i tabellen mot MCP Python SDK:s
`validate_authorization_response_iss`och kontrollerar att en avvikelse stoppar
klienten innan någon tokenbegäran görs. TypeScript-exemplet i
[MCP-säkerhet](../../02-Security/samples/cimd-dcr-auth/README.md) har samma
kontroller i
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
”issuer-avvikelse måste stoppa innan tokenutbyte”.

> [!WARNING]
> En tokens subject talar inte om vem som utfärdade den. ID-JAG och åtkomst-
> tokenen gäller båda `00u-alice`. Kontrollera alltid `iss`, `aud`och `typ`
> tillsammans, och lita bara på de issuers du har konfigurerat.

## Registrera en gång per auktoriseringsserver

Klienter som stöder alla alternativ "**SHOULD**" registrera i den här ordningen
([Klientregistrering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Förregistrerad klientinformation för den auktoriseringsservern.
2. Ett Client ID Metadata Document (CIMD), när auktoriseringsservern anger
   `client_id_metadata_document_supported`.
3. Dynamisk klientregistrering (DCR), vilket är föråldrat och behålls för
   bakåtkompatibilitet.
4. Fråga användaren.

Autentiseringsuppgifter tillhör den auktoriseringsserver som utfärdade dem. Klienter
"**MUST** koppla dessa autentiseringsuppgifter till den specifika auktoriseringsserver
som utfärdade dem, med auktoriseringsserverns `issuer` identifierare som nyckel”, och
"**MUST NOT** återanvända klientautentiseringsuppgifter från en annan auktoriseringsserver”
(samma sida, Bindning till auktoriseringsserver).

I [transkript 07](transcripts/07-client-registration.md), byter anteckningsservern
från tenant 1 till tenant 2. Tre skrivbordsklienter har `notes-desktop`,
som tenant 1 utfärdade, så ingen skickar den till tenant 2:

- CIMD-klienten använder sitt HTTPS-klient-ID, som fungerar på alla auktoriserings-
  servrar som stöder CIMD. Den anropar aldrig registreringsslutpunkten.
- En DCR-klient som utelämnar `application_type` avvisas, eftersom OIDC
  behandlar det som `web` och en `web` app kan inte använda en loopback-omdirigerings-URI. DCR-
  klienter "**MUST** ange en lämplig `application_type`".
- En DCR-klient som skickar `application_type: "native"` lyckas och lagrar det
  nya klient-ID:t under tenant 2:s issuer.

DCR kan inte heller skapa en tjänsteidentitet. Auktoriseringsservern i det här
labbet registrerar bara offentliga klienter med `authorization_code` och
`refresh_token` beviljanden, och ett CIMD-dokument kan inte ge sig självt
`client_credentials`.

## Skicka begärandemetadata som servern kan kontrollera

Varje MCP-begäran i transkripten innehåller `Mcp-Method` och `Mcp-Name`
headers tillsammans med JSON-RPC-innehållet
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Fixturens MCP-server kontrollerar tokenen och avvisar sedan en begäran vars headers
inte stämmer överens med innehållet, med HTTP `400` och JSON-RPC-felet `-32020`, innan den
kör något verktyg. Klienten
skickar också sin protokollversion och klientinformation i `_meta` vid varje
begäran, eftersom ingen session kommer ihåg dem.

## Kör labbet

Följ [Python-lösningen](solution/python/README.md) för att konfigurera, och kör sedan
demon från `solution/python`:

```powershell
python -W error demo.py
```

Demon kör åtta scenarier och skriver ut en JSON-rapport. De incheckade HTTP-
transkripten visar samma begäranden på tråden:

| Transkript | Vad du ska leta efter |
| --- | --- |
| [01 Användardelegering](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` i omdirigeringen, upptrappning till `notes:read notes:write` |
| [02 Klientautentiseringsuppgifter](transcripts/02-client-credentials.md) | Klientpåstående, `sub` är lika med `client_id`, `403 user_delegation_required` |
| [03 Företagshanterad auktorisering](transcripts/03-enterprise-managed-authorization.md) | Tokenutbyte `audience`, JWT bearer-grant, ID-JAG avvisas av MCP-servern |
| [04 Tillägg annonseras inte](transcripts/04-extension-not-advertised.md) | Ingen IdP-begäran, reservlösning med auktoriseringskodflödet |
| [05 Upptäckt av issuer med sökväg](transcripts/05-pathful-issuer-discovery.md) | Två `404` svar, sedan metadata på den tredje URL:en |
| [06 Uppdateringstoken avvisad](transcripts/06-refresh-token-declined.md) | `offline_access` begärda, `notes:read` beviljade, ny auktorisering |
| [07 Klientregistrering](transcripts/07-client-registration.md) | CIMD, en avvisad DCR-begäran, sedan `application_type` `native` |

### Förväntat resultat

Rapporten är förkortad här: vissa nycklar har utelämnats, och varje visat värde
stämmer exakt med demon. Ett test jämför det här blocket med `demo.py`.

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

## Verifiera beteendet

Från `solution/python`, kör:

```powershell
python -W error -m pytest -q
```

Förvänta dig 33 godkända tester. Varje test avslutas med en granskning som läser begärandeloggen, verifierar varje utfärdad eller accepterad token och kontrollerar den mot
gränser från konfigurationen: omfången som varje MCP-server definierar, varje
tjänsts tillåtna omfång och varje grupps IdP-policy. En uppdatering kontrolleras också
mot det beviljande som den härrör från. Därför kan inget test godkännas medan något flöde i tysthet
utökar åtkomsten, och ett metatest bevisar att granskningen upptäcker varje typ av utökning.
Ett metatest bevisar att granskningen upptäcker varje typ av utökning.

| Kriterium | Test |
| --- | --- |
| Utfärdare och målgrupper i ID-JAG-utbytesdiagrammet stämmer med verkliga token | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Utfärdare och målgrupper i diagrammet över klientautentiseringskontraktet stämmer med verkliga token | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabellen över tjänsteidentitet kontra användardelegering stämmer med testfixturerna | `test_c2_service_identity_versus_user_delegation_table` |
| Endast lokala metadata, med uttag inaktiverade | `test_c3_all_metadata_comes_from_local_fixtures` |
| Utfärdare med sökväg: infogning och sedan tillägg, i SEP-2351-ordning | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Auktoriseringsservern avvisar en uppdateringstoken, och klienten auktoriserar på nytt med samma omfång | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Användardelegering med PKCE och `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tre separata målgrupper, och MCP-servern accepterar aldrig en ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| En token med fel målgrupp avvisas | `test_wrong_audience_token_rejected` |
| Reservlösning när EMA inte annonseras | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Klientautentisering stöds inte | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` felaktig matchning avvisas före tokenbegäran | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Tre utfärdarkontroller är separata | `test_three_issuer_checks_are_distinct` |
| En uppdatering utökar aldrig omfånget | `test_refresh_never_broadens_scope` |
| EMA förnyar med en ny ID-JAG, inte med en uppdateringstoken | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Auktoriseringsservern avvisar felaktiga ID-JAG:ar: fel `aud`, `resource`, `client_id`, `typ`, eller signeringsnyckel, utgången, utan ämne eller ett omfång utanför ID-JAG:ens | `test_as_rejects_id_jag_claim_violations` |
| IdP tillämpar grupppolicy och målgruppsregler vid tokenutbyte | `test_idp_enforces_policy_on_token_exchange` |
| Klientautentisering håller sig inom varje tjänsts tillåtna omfång | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Båda tokenändpunkterna avvisar flera klientautentiseringsmetoder med HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` och `Mcp-Name` måste stämma med brödtexten | `test_mcp_request_headers_must_match_body` |
| Autentiseringsuppgifter nycklade efter utfärdare | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registreringsordning, CIMD och DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Python-SDK-providrarna för MCP fungerar med testfixturerna | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Granskningen upptäcker utökningar | `test_audit_detects_each_kind_of_broadening` |
| Transkriptionerna och den här README-filen stämmer med testfixturerna | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Den [TypeScript-porten](solution/typescript/README.md) kör tester med samma
granskning. Från `solution/typescript`, kör `npm ci`, `npm run build`, och
`npm test`. De täcker de tre målgrupperna, avvisningen av fel målgrupp,
reservlösningen och dess korrekta misslyckande, RFC 9207 `iss` felaktiga matchning, den avvisade
uppdateringstoken, identifiering med sökvägsbaserad utfärdare och autentiseringsuppgifter nycklade efter utfärdare.

## Prova med en verklig klientorganisation

Om du vill upprepa labben mot en verklig identitetsleverantör kontrollerar du först dess publicerade
metadata. Leta efter `authorization_grant_profiles_supported` på MCP:ns
auktoriseringsserver och `identity_chaining_requested_token_types_supported`
på IdP:n. Om någon av dem saknas stöder providern inte EMA, och klienten
bör använda reservlösningen som i transkription 04. Jämför sedan de avkodade tokenen
med tabellen i [Varje token i labben](#every-token-in-the-lab).

> [!NOTE]
> Den här labben har inte körts mot Microsoft Entra ID, Okta eller någon annan
> värdbaserad IdP. Om en viss provider utfärdar ID-JAG:ar och med vilka anspråk är
> **OBEKRÄFTAT** här. Lektionen om [Entra ID](../mcp-security-entra/README.md)
> visar en fungerande konfiguration för användardelegering med en verklig klientorganisation.

## Vad den här labben inte verifierar

Det här ligger utanför vad testerna körde, och allt är markerat som **OBEKRÄFTAT**:

- Verkliga identitetsleverantörers beteende, inklusive Microsoft Entra ID och Okta.
- Verklig nätverkskommunikation och TLS. Alla begäranden är funktionsanrop inom processen.
- Delar av Python-labben som TypeScript-porten inte upprepar, till exempel
  SDK-provider-testerna samt registrering med CIMD och DCR. README-filen listar dem.
- Lintning av Markdown och rendering av Mermaid i den här README-filen.
- Fullständig MCP-serverkonformitet. Testfixturservern svarar `tools/call` endast.
  Dess capabilities-objekt är det som ett `server/discover` resultat skulle innehålla,
  men den hanterar inte metoden `server/discover` .
- SAML-påståenden eller IdP-uppdateringstoken som ämne för tokenutbytet.
- Nyckelhantering för produktion. Testfixturerna genererar tillfälliga nycklar vid start.

## Hur detta förhåller sig till andra lektioner

- [MCP-säkerhet](../../02-Security/README.md) introducerar OAuth för MCP och innehåller
  TypeScript-exemplet för CIMD och DCR.
- [Entra ID](../mcp-security-entra/README.md) utfärdar generiska Entra-åtkomsttoken för
  användardelegering. Det visar inte ID-JAG-utbytet.
- [OAuth 2.0-demon](../mcp-oauth2-demo/README.md) kör en Spring-auktoriseringsserver
  med `client_credentials`. Den föregår kontraktet för klientautentiseringstillägget,
  till exempel målgruppen för klientpåståendet.

## Källproveniens

Kontrollerat 2026-12-03 mot de publicerade sidorna nedan. Båda auktoriseringstilläggen
listas som **stabila** i
[översikten över tillägg](https://modelcontextprotocol.io/extensions/overview).

### Normativa källor

| Ämne | Källa | Status |
| --- | --- | --- |
| EMA: tokenutbyte `audience` och `resource` (MÅSTE), målgrupp för åtkomsttoken (MÅSTE), identifiering via `authorization_grant_profiles_supported` | [EMA-översikt](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA-specifikation 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) avsnitt 4, 5.1, 6 | SEP-990, stabil |
| ID-JAG-format, `typ` `oauth-id-jag+jwt`, ingen uppdateringstoken (BÖR INTE), IdP-metadata | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) avsnitt 4.4.1, 4.4.3, 7 | IETF Internet-Draft |
| Klientautentisering: påstående `iss`, `sub`, och `aud` (endast utfärdare), klientens förmåga i `_meta`, valfri annonsering från servern | [OAuth-klientautentisering](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specifikation 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabil |
| Tillägg är valfria; använd reservlösning eller avvisa om de inte stöds | [Översikt över tillägg](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Aktuell |
| Identifieringsordning för utfärdare med sökväg (MÅSTE), exakt utfärdare i metadata (MÅSTE) | [Identifiering av auktoriseringsserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (KAN), ingen uppdateringstoken förutsätts (FÅR INTE), inte i resursmetadata (BÖR INTE) | [Uppdateringstoken](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Begäran om utökad åtkomst omfattar föreningen av omfången | [Auktoriseringsflöde för utökad åtkomst](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Validering av auktoriseringssvar `iss` validering (MÅSTE), ingen normalisering (FÅR INTE) | [Validering av auktoriseringssvar](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registreringsordning (BÖR), `application_type` (MÅSTE), autentiseringsuppgifter nycklade efter utfärdare (MÅSTE) | [Klientregistrering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR föråldrat |
| Uppdatering får inte utöka omfånget | [RFC 6749 avsnitt 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metadata-URL:er och utfärdare måste stämma överens | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) avsnitt 3.1 och 3.3 | RFC |
| Åtkomsttoken `typ` `at+jwt` och `iss` och `aud` kontroller | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) avsnitt 4 | RFC |
| Tokenutbyte, JWT bearer grant och klientpåståenden, PKCE, resursindikatorer, metadata för skyddade resurser | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Labbpraxis, inte specifikation

- Felet `user_delegation_required` och regeln att tjänstetoken inte kan
  anropa användarverktyg är denna labbs serverpolicy.
- IdP:ns grupppolicy, omfångsgränserna per tjänst och
  auktoriseringsserverns beslut att utelämna `offline_access` är inställningar i testfixturerna.
- Att auktorisera på nytt med samma omfång efter en avvisad uppdateringstoken är en säker
  praxis som följer av ovanstående MÅSTE INTE. Specifikationen föreskriver inte
  vad klienten gör härnäst.
- Att avvisa ett klient-ID som matchar ett användarämne, avvisa återspelade
  påståenden och begränsa påståendets giltighetstid till 300 sekunder är härdnings-
  val.
- `X-Fixture-User` ersätter en webbläsarsession. Verkliga auktoriseringsservrar
  använder cookies och en inloggningssida.

Tillbaka till [Avancerade ämnen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
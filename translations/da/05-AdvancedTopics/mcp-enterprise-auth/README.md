# Hvem har udstedt dette token, og hvem er det til?

> Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hvert adgangstoken besvarer to spørgsmål: hvem har udstedt det, og hvem er det til? I
dette laboratorium afprøver du tre måder at hente et token til en MCP-server på, side om side,
mod lokale testdata. Derefter læser du hvert tokens udsteder (`iss`), subjekt
(`sub`)og målgruppe (`aud`), og du ser serverne afvise tokens, der
besvarer et af spørgsmålene forkert.

Forestil dig en kontorbygning. Et **besøgskort** er delegering fra en bruger: receptionen
udsteder det til én gæst, til én etage, efter at gæsten er logget ind. En **vareleverings
billet** er klientlegitimationsoplysninger: den giver et køretøj adgang, men der er ingen person bag
den, så den kan ikke åbne nogens kontor. Et **medarbejderkort** udstedt af hoved
kontoret er Enterprise-Managed Authorization (EMA): hovedkontoret står inde for
medarbejderen, og den lokale reception bytter brevet ud med et etagekort. Ingen
bruger hovedkontorets brev til at åbne en dør direkte.

Laboratoriet dækker to stabile autorisationsudvidelser, en ændring af, hvordan klienter
finder metadata, samt kontrollerne, der forhindrer misbrug af tokens:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabil)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabil)
- [Opdagelse af autorisationsserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  for udstedere med en sti (SEP-2351)
- [Opdateringstokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  som en autorisationsserver kan vælge ikke at udstede (SEP-2207)
- Kontrol af udsteder i autorisationssvar
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), og klient
  legitimationsoplysninger, der gemmes pr. udsteder

> [!IMPORTANT]
> Alt her er testdata til undervisningsbrug. Identitetsudbyderen, autorisations
> serverne og MCP-serverne er Python-objekter, der underskriver tokens med midlertidige
> ES256-nøgler og et fast ur. Forespørgsler forlader aldrig processen. Kopiér ikke
> testdataene til produktion. Brug i stedet din identitetsudbyder og MCP SDK.

## Læringsmål

- Tegn de tre forløb: brugerdelegering med autorisationskode og PKCE,
  maskine til maskine (M2M) med klientlegitimationsudvidelsen samt EMA
  udveksling af en identitetsattest med et adgangstoken.
- Angiv udsteder, subjekt og målgruppe for hvert token i hvert forløb, og
  forklar, hvorfor ID-tokenet, ID-JAG og adgangstokenet har tre
  forskellige målgrupper.
- Sammenlign en tjenesteidentitet med en bruger, der er delegeret gennem virksomhedens
  identitetsudbyder (IdP).
- Opdag, når en autorisationsserver ikke annoncerer en udvidelse, og gå
  tilbage til grundforløbet, eller afslut på en veldefineret måde.
- Sammensæt metadata-URL'erne for en udsteder med en sti i den rækkefølge, MCP kræver.
- Håndter en autorisationsserver, der vælger ikke at udstede et opdateringstoken,
  uden at anmode om mere adgang.
- Skeln mellem de tre udstederkontroller: metadataudsteder, udsteder i autorisationssvaret
  og udsteder af adgangstokenet.
- Knyt klientlegitimationsoplysninger til autorisationsserverens udsteder, og registrér i
  den anbefalede rækkefølge.

## Forudsætninger

Læs OAuth-afsnittene i [MCP-sikkerhed](../../02-Security/README.md).
[Lektion om Entra ID](../mcp-security-entra/README.md) og
[OAuth 2.0-demoen](../mcp-oauth2-demo/README.md) viser en rigtig lejer og en Spring
autorisationsserver. Dette laboratorium kræver ingen af delene.

| Sprog | Kørselsmiljø | Fastlåst SDK | Vejledning |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Ingen; TypeScript `6.0.3` til bygningen | [TypeScript-løsning](solution/typescript/README.md) |
| HTTP | Enhver Markdown-fremviser | Ingen | [Transskriptioner](#run-the-lab) |

Der kræves ingen cloudressourcer, konti eller netværksadgang. TypeScript-
porteringen kører kernekontrakten med de samme lokale udstedere. Den gentager ikke
alle Python-testene; se dens README.

Afsæt 60 til 90 minutter.

## Mød parterne

| Part | Identifikator | Rolle |
| --- | --- | --- |
| Virksomheds-IdP | `https://idp.example.com` | Logger brugere ind og udsteder ID-tokens og ID-JAG'er |
| MCP-autorisationsserver, lejer 1 | `https://auth.example.com/tenant1` | Udsteder adgangstokens til begge MCP-servere. Dens udsteder har en sti. |
| MCP-autorisationsserver, lejer 2 | `https://auth.example.com/tenant2` | Bruges kun, når noteserveren flyttes |
| MCP-server A | `https://mcp.example.com/notes` | Noteringsværktøjer: `list_my_notes`, `create_note`, `index_stats` |
| MCP-server B | `https://mcp.example.com/reports` | Rapportværktøj: `nightly_summary` |
| Brugere | `00u-alice` (økonomi), `00u-bob` (salg) | Virksomhedens politik giver økonomi læse- og skriverettigheder og salg skrivebeskyttet adgang |

Klienterne er `notes-desktop` (en desktopapp, som en bruger logger ind på),
`notes-agent` (en AI-agent, som virksomhedens IdP står inde for), og to tjenester
uden bruger: `notes-indexer` og `nightly-report-bot`.

## Tre måder at hente et adgangstoken på

### Brugerdelegering med autorisationskode og PKCE

Dette er MCP's grundforløb. Alice bruger en desktopapp. Appen sender hendes browser
til MCP-autorisationsserveren med en PKCE-udfordring
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) og en `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) med navnet på
MCP-serveren. Det adgangstoken, der kommer tilbage, handler om Alice og er til den ene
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

Når `create_note` returnerer `403 insufficient_scope`, kører appen
[forløbet med trinvis adgang](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
og anmoder om foreningen af det, den tidligere anmodede om, og det, udfordringen
angiver (SEP-2350). Se [transskription 01](transcripts/01-user-delegation.md).

### Maskine til maskine med klientlegitimationsudvidelsen

Et natligt job har ingen bruger. Det beviser sin egen identitet med en underskrevet klient
attest ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) og bruger
den `client_credentials` grant. Der er ingen browser og ingen samtykkeskærm.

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

Se [transskription 02](transcripts/02-client-credentials.md). Den viser også
`notes-indexer`, en anden tjeneste, der godkender sig med en klienthemmelighed.

### Virksomhedsadministreret autorisation

Alice er allerede logget ind på en AI-agent via sin virksomheds IdP, så agenten
har hendes ID-token. Agenten beder IdP'en om at udveksle ID-tokenet med en
Identity Assertion JWT Authorization Grant (ID-JAG) ved hjælp af tokenudveksling
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Derefter præsenterer den
ID-JAG'et for MCP-autorisationsserveren med JWT-bærer-grant. Alice ser
ingen samtykkeskærm, og IdP'ens politik afgør, hvad agenten må gøre.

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

Se [transskription 03](transcripts/03-enterprise-managed-authorization.md). Dens
sidste forespørgsel sender ID-JAG'et direkte til MCP-serveren, som afviser det.

## Læs hvert tokens udsteder og målgruppe

### Udstedere og målgrupper i ID-JAG-udvekslingen

Tre tokens, to udstedere, tre målgrupper. Hvert token er kun gyldigt ved det
næste led. Etiketterne er de faktiske claim-værdier fra testdataene, og en test
sammenligner dem med tokens på forbindelsen.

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

- ID-tokenets **ID-token**'målgruppe er SSO-klienten (`notes-agent-sso`). Det beviser, at
  Alice loggede ind på agenten. Det kan ikke bruges andre steder.
- ID-JAG'ets **ID-JAG**'målgruppe er MCP-autorisationsserverens udsteder. EMA-
  specifikationen siger, at tokenudvekslingens `audience` "**SKAL** være Resource Authorization Servers
  identifikator for udstederen", og at `resource`, hvis den er angivet,
  "**SKAL** være MCP-serverens ressourceidentifikator"
  ([EMA afsnit 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Adgangstokenets **adgangstoken**'målgruppe er MCP-serveren. Autorisationsserveren
  "**SKAL**" begrænse det "til MCP-serveren, der er identificeret af `resource` claimet
  i ID-JAG'et" (EMA afsnit 5.1).

MCP-serveren accepterer kun `at+jwt` tokens
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) fra sin egen
autorisationsserver med sig selv som målgruppe. Derfor accepterer den aldrig
et ID-JAG, selvom Alice er subjekt for begge.

### Udstedere og målgrupper i klientlegitimationskontrakten

I M2M udsteder klienten sin egen attest, og der er ingen bruger involveret.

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

Klientlegitimationsudvidelsen siger, at attestens `iss` og `sub` er
klient-id'et, og at dens `aud` er autorisationsserverens udstederidentifikator "som
den eneste værdi", ikke tokenendepunktets URL
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Testdataene afviser en attest, der er adresseret til tokenendepunktet, og de
afviser en genbrugt attest.

### Alle tokens i laboratoriet

| Token | Udsteder (`iss`) | Subjekt (`sub`) | Målgruppe (`aud`) | Handler på vegne af | Kontrolleret af |
| --- | --- | --- | --- | --- | --- |
| Adgangstoken til brugerdelegering | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, gennem `notes-desktop` | MCP-server A |
| Klientattest | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Ingen. Den beviser klientens identitet. | MCP-autorisationsserver |
| Adgangstoken til klientlegitimationsoplysninger | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Selve tjenesten | MCP-server B |
| ID-token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, der logger ind på agenten | Agenten |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, gennem `notes-agent` | MCP-autorisationsserver |
| EMA-adgangstoken | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, gennem `notes-agent` | MCP-server A |

Et token til server B afvises af server A, og det samme gælder et token med begge
servere i sin målgruppe, et token fra lejer 2, et token med rodudstederen som mål
`https://auth.example.com`, og et udløbet token. Hvert token får
`401 invalid_token`.

## Tjenesteidentitet kontra brugerdelegering

Begge udvidelser springer browseren over, så de er lette at forveksle. Forskellen er,
hvem tokenet handler om. Her bruger `notes-indexer` klientlegitimationsoplysninger, mens
`notes-agent` bruger EMA mod den samme noteserver.

| Spørgsmål | Klientlegitimationsoplysninger (tjenesteidentitet) | Virksomhedsadministreret autorisation (brugerdelegering) |
| --- | --- | --- |
| Udvidelse | `io.modelcontextprotocol/oauth-client-credentials` (Stabil) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabil) |
| Hvem starter det | Et planlagt job uden en bruger til stede | Alice via en AI-agent, hun er logget ind på |
| Hvem står inde for afsenderen | Klienten selv med en hemmelighed eller en underskrevet attest | Virksomhedens IdP med et ID-JAG om Alice |
| Grant hos MCP-autorisationsserveren | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Browseromdirigering | Ingen | Ingen. Agenten besøger aldrig MCP-autorisationsserverens autorisationsendepunkt. |
| Adgangstoken `sub` | `notes-indexer`, klienten | `00u-alice`, brugeren |
| Adgangstoken `client_id` | `notes-indexer` | `notes-agent` |
| Adgangstoken `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Hvem begrænser scopes | Autorisationsserverens tilladelse til den pågældende klient (`notes:read`) | IdP-politikken for brugerens gruppe, derefter autorisationsserveren |
| `list_my_notes` (handler på vegne af en bruger) | 403 `user_delegation_required` | 200, handler på vegne af `00u-alice` |
| `index_stats` (serviceværktøj) | 200, ingen bruger: tjenesten optræder som sig selv | 200, på vegne af `00u-alice` |
| Opdateringstoken | Ingen. Anmod om et nyt token med de samme legitimationsoplysninger. | Ingen. Hent en ny ID-JAG fra IdP'en. |

Et client credentials-token har `sub` lig med `client_id`. Noteserveren
behandler det som "ingen bruger" og afviser værktøjer, der handler på vegne af en. Det er en server
politik i dette laboratorium, ikke en regel fra udvidelsen. Din server bestemmer, hvilke
værktøjer en tjeneste må kalde. Lad aldrig et klient-id, der tilfældigvis matcher en brugers
subject, optræde som den bruger; autorisationsserveren i dette laboratorium nægter at
registrere en sådan klient.

Politik fungerer på samme måde via EMA. Bob arbejder i salg, så IdP'en giver ham
`notes:read` kun. Når `create_note` anmoder om `notes:write`, fortsætter agenten
, IdP'en siger stadig kun læseadgang, og agenten stopper med
`403 insufficient_scope` i stedet for at prøve igen.

## Forhandl udvidelsen, og brug fallback, når den mangler

Udvidelser er opt-in: "Udvidelser er opt-in og aldrig aktive som standard"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Hver side angiver, hvad den understøtter:

- Klienten angiver udvidelsen i hver anmodnings
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. De
  udskrifter viser den på hver `tools/call`.
- For EMA kontrollerer klienten MCP-autorisationsserverens metadata for
  `urn:ietf:params:oauth:grant-profile:id-jag` i
  `authorization_grant_profiles_supported` (EMA afsnit 6), og IdP'ens
  metadata for `urn:ietf:params:oauth:token-type:id-jag` i
  `identity_chaining_requested_token_types_supported`.
- For client credentials angiver autorisationsserveren `client_credentials`
  i `grant_types_supported`. En MCP-server kan også annoncere udvidelsen i
  dens `server/discover` funktioner, hvilket udvidelsen kalder valgfrit, men
  anbefalet.

Når den ene side ikke understøtter en udvidelse, "skal den understøttende side
enten falde tilbage til kerneprotokollens adfærd eller afvise anmodningen med en
passende fejl, hvis udvidelsen er obligatorisk"
([Elegant degradering](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratoriet tester begge udfald:

| Situation | Hvad klienten gør | Adgang givet |
| --- | --- | --- |
| Autorisationsserveren annoncerer ikke ID-JAG-profilen, og agenten har en fallback | Bruger det grundlæggende autorisationskodeflow. Den kalder aldrig IdP'en. | Det samme `notes:read` som den ville have anmodet om |
| Det samme, men agenten kræver EMA | Udløser `ExtensionUnavailable` før nogen tokenanmodning sendes | Intet |
| Autorisationsserveren understøtter ikke `client_credentials` | Udløser `ExtensionUnavailable`. Ingen legitimationsoplysninger sendes. | Intet |
| MCP-serveren annoncerer ikke client credentials-udvidelsen | Fungerer stadig: autorisationsserverens metadata afgør | `reports:read` kun |

Fallback betyder aldrig at anmode om mere. Fallback-klienten anmoder om de
scopes, som MCP-serveren angav, ikke noget, udvidelsen eventuelt ville have tilladt. Se
[udskrift 04](transcripts/04-extension-not-advertised.md).

## Find metadata for en issuer med sti

Tenant 1's issuer har en sti: `https://auth.example.com/tenant1`. Der er to
måder at indsætte et `/.well-known/` navn i en URL som denne:

- **Stiindsættelse** placerer det velkendte navn mellem værten og stien.
- **Stitilføjelse** føjer det velkendte navn til efter stien.

For issuer-URL'er med sti-komponenter "skal klienter **SKAL** afprøve endepunkter i følgende
prioritetsrækkefølge"
([Opdagelse af autorisationsserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. OAuth 2.0-metadata for autorisationsserver med stiindsættelse:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID Connect-opdagelse med stiindsættelse:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID Connect-opdagelse med stitilføjelse:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

For en issuer uden sti, såsom IdP'en, prøver klienten
`/.well-known/oauth-authorization-server` og derefter
`/.well-known/openid-configuration` ved roden.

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

Fixturet kan levere tenant 1's metadata på alle tre URL'er. Det leverer også
en lokkedue ved værtsroden, som angiver issuer `https://auth.example.com`
og tilbyder et `notes:admin` scope. Klienten stopper ved den første `200`, anmoder aldrig
om rod-URL'en og afviser ethvert dokument, hvis `issuer` ikke er nøjagtigt
den issuer, den slog op. Specifikationen siger, at hvis issuerne er forskellige,
"må klienten **IKKE** bruge metadataene". MCP Python SDK opbygger den samme
liste, og en test sammenligner de to. Se
[udskrift 05](transcripts/05-pathful-issuer-discovery.md), hvor de første to
URL'er returnerer `404`.

## Regn ikke med et opdateringstoken

De [regler for opdateringstokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) giver klienter tilladelse, ikke et løfte. En klient "**MÅ** tilføje
`offline_access` til `scope` parameteren", når autorisationsserveren angiver
det i `scopes_supported`, og den "**MÅ IKKE** antage, at der vil blive
udstedt opdateringstokens; AS bevarer skønnet". MCP-servere "**BØR IKKE**" angive
`offline_access` i deres metadata for beskyttede ressourcer.

Tenant 1 angiver `offline_access` og `refresh_token` grantet, men i dette
scenarie afstår den fra at udstede et. Den tildeler `notes:read` og udelader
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

Klienten prøver ikke igen med ekstra scopes, og den sender ikke en opdateringsanmodning
uden et token. Når adgangstokenet udløber, autoriserer den igen
med præcis de scopes, den anmodede om første gang. Se
[udskrift 06](transcripts/06-refresh-token-declined.md).

To relaterede regler gælder overalt i laboratoriet:

- En opdatering udvider aldrig scope. En opdateringsanmodning, der beder om mere end det
  oprindelige grant, får `invalid_scope`
  ([RFC 6749 afsnit 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  et opdateringstoken kan ikke flyttes til en anden ressource, og hvert roteret opdaterings-
  token kan kun bruges én gang. Mere scope betyder altid, at brugeren skal spørges igen.
- EMA-adgangstokens leveres uden opdateringstoken. Autorisationsserveren
  "BØR IKKE returnere et Refresh Token" for en ID-JAG, og klienten får en ny
  ID-JAG, når adgangstokenet udløber
  ([ID-JAG afsnit 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Kontrollér tre forskellige issuers

"Issuer" indgår i tre separate kontroller, og hver af dem stopper et forskelligt
angreb:

| Kontrol | Sammenlign | Med | Regel | Ved uoverensstemmelse |
| --- | --- | --- | --- | --- |
| Metadata-issuer | `issuer` i metadatadokumentet | Den issuer, du byggede URL'en ud fra | [RFC 8414 afsnit 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Brug ikke metadataene |
| Issuer i autorisationssvaret | `iss` i svaret ved omdirigering tilbage til din app | Den issuer, du sendte brugeren til | [RFC 9207 afsnit 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Indløs ikke koden, og vis ikke fejlen |
| Adgangstokenets issuer | `iss` claim i tokenet | MCP-serverens egen autorisationsserver | [RFC 9068 afsnit 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Den anden kontrol stopper et forvekslingsangreb, hvor en ondsindet autorisationsserver
narrer din app til at sende en anden servers kode til den. MCP-klienter "**SKAL**
anvende valideringen i RFC9207 afsnit 2.4, før de overfører
autorisationskoden til et token-endpoint", og de sammenligner med en simpel strengsammenligning
uden forskel på store og små bogstaver eller normalisering af skråstreg til sidst
([Validering af autorisationssvar](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` i svaret | Klienthandling |
| --- | --- | --- |
| `true` | Tilstede | Sammenlign med den registrerede issuer |
| `true` | Fraværende | Afvis svaret |
| `false` eller fraværende | Tilstede | Sammenlign med den registrerede issuer |
| `false` eller fraværende | Fraværende | Fortsæt |

Laboratoriets tests afprøver hver række i tabellen mod MCP Python SDK'ens
`validate_authorization_response_iss`, og kontrollerer, at en uoverensstemmelse stopper
klienten, før nogen tokenanmodning sendes. TypeScript-eksemplet i
[MCP-sikkerhed](../../02-Security/samples/cimd-dcr-auth/README.md) har de samme
kontroller i
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"uoverensstemmelse mellem issuers skal stoppe før tokenudveksling".

> [!WARNING]
> Et tokens subject fortæller dig ikke, hvem der udstedte det. ID-JAG'en og adgangs-
> tokenet vedrører begge `00u-alice`. Kontrollér altid `iss`, `aud`, og `typ`
> samlet, og stol kun på de issuers, du har konfigureret.

## Registrér én gang pr. autorisationsserver

Klienter, der understøtter alle muligheder, "**BØR**" registrere i denne rækkefølge
([Klientregistrering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Forhåndsregistrerede klientoplysninger for den autorisationsserver.
2. Et Client ID Metadata Document (CIMD), når autorisationsserveren angiver
   `client_id_metadata_document_supported`.
3. Dynamisk klientregistrering (DCR), som er udfaset og bibeholdt for
   bagudkompatibilitet.
4. Spørg brugeren.

Legitimationsoplysninger hører til den autorisationsserver, der udstedte dem. Klienter
"**SKAL** knytte disse legitimationsoplysninger til den specifikke autorisationsserver,
der udstedte dem, med autorisationsserverens `issuer` identifier" som nøgle, og
"**MÅ IKKE** genbruge klientlegitimationsoplysninger fra en anden autorisationsserver"
(samme side, Binding af autorisationsserver).

I [udskrift 07](transcripts/07-client-registration.md)flytter noteserveren
fra tenant 1 til tenant 2. Tre desktopklienter har `notes-desktop`,
som tenant 1 udstedte, så ingen sender dem til tenant 2:

- CIMD-klienten bruger sit HTTPS-klient-id, som fungerer på enhver autorisationsserver,
  der understøtter CIMD. Den kalder aldrig registreringsendepunktet.
- En DCR-klient, der udelader `application_type` afvises, fordi OIDC
  behandler det som `web` og en `web` app kan ikke bruge en loopback-omdirigerings-URI. DCR-
  klienter "**SKAL** angive en passende `application_type`".
- En DCR-klient, der sender `application_type: "native"` lykkes og gemmer det
  nye klient-id under issuer for tenant 2.

DCR kan heller ikke oprette en tjenesteidentitet. Autorisationsserveren i dette
laboratorium registrerer kun offentlige klienter med `authorization_code` og
`refresh_token` grants, og et CIMD-dokument kan ikke give sig selv
`client_credentials`.

## Send anmodningsmetadata, som serveren kan kontrollere

Hver MCP-anmodning i udskrifterne indeholder `Mcp-Method` og `Mcp-Name`
headere sammen med JSON-RPC-brødteksten
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Fixture-MCP-serveren kontrollerer tokenet og afviser derefter en anmodning, hvis dens headere
ikke stemmer overens med brødteksten, med HTTP `400` og JSON-RPC-fejlen `-32020`, før den
kører noget værktøj. Klienten
sender også sin protokolversion og klientoplysninger i `_meta` ved hver
anmodning, fordi ingen session husker dem.

## Kør laboratoriet

Følg [Python-løsningen](solution/python/README.md) for at konfigurere, og kør derefter
demoen fra `solution/python`:

```powershell
python -W error demo.py
```

Demoen kører otte scenarier og udskriver én JSON-rapport. De indcheckede HTTP-
udskrifter viser de samme anmodninger på ledningen:

| Udskrift | Hvad du skal se efter |
| --- | --- |
| [01 Brugerdelegering](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` i omdirigeringen, step-up til `notes:read notes:write` |
| [02 Client credentials](transcripts/02-client-credentials.md) | Klientassertion, `sub` er lig med `client_id`, `403 user_delegation_required` |
| [03 Virksomhedsadministreret autorisation](transcripts/03-enterprise-managed-authorization.md) | Tokenudveksling `audience`, JWT bearer grant, ID-JAG afvist af MCP-serveren |
| [04 Udvidelse ikke annonceret](transcripts/04-extension-not-advertised.md) | Ingen anmodning til IdP, fallback til autorisationskodeflowet |
| [05 Opdagelse af issuer med sti](transcripts/05-pathful-issuer-discovery.md) | To `404` svar, derefter metadata på den tredje URL |
| [06 Afvist refresh-token](transcripts/06-refresh-token-declined.md) | `offline_access` anmodet, `notes:read` tildelt, genautorisation |
| [07 Klientregistrering](transcripts/07-client-registration.md) | CIMD, en afvist DCR-anmodning og derefter `application_type` `native` |

### Forventet resultat

Rapporten er forkortet her: nogle nøgler er udeladt, og hver vist værdi
svarer præcis til demoen. En test kontrollerer denne blok mod `demo.py`.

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

## Kontrollér funktionsmåden

Kør `solution/python`:

```powershell
python -W error -m pytest -q
```

Forvent 33 beståede tests. Hver test afsluttes med en audit, der læser anmodningsloggen,
kontrollerer hvert udstedt eller accepteret token og sammenholder det med
grænserne fra konfigurationen: de scopes, som hver MCP-server definerer, hver
tjenestes tilladelse og hver gruppes IdP-politik. Et refresh kontrolleres også
mod den grant, det stammer fra. Derfor kan ingen test bestå, mens et flow ubemærket
udvider adgangen, og en metatest beviser, at auditen opdager hver type udvidelse.

| Kriterium | Test |
| --- | --- |
| Issuers og audiences i ID-JAG-udvekslingsdiagrammet stemmer overens med de faktiske tokens | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Issuers og audiences i diagrammet over klientcredentials-kontrakten stemmer overens med de faktiske tokens | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabellen over tjenesteidentitet kontra brugerdelegering stemmer overens med fixtures | `test_c2_service_identity_versus_user_delegation_table` |
| Kun lokale metadata, med sockets deaktiveret | `test_c3_all_metadata_comes_from_local_fixtures` |
| Issuer med sti: indsættelse og derefter tilføjelse i SEP-2351-rækkefølge | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Autoriseringsserveren afviser et refresh-token, og klienten genautoriserer med de samme scopes | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Brugerdelegering med PKCE og `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tre forskellige audiences, og MCP-serveren accepterer aldrig en ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Et token med forkert audience afvises | `test_wrong_audience_token_rejected` |
| Fallback, når EMA ikke annonceres | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Klientcredentials understøttes ikke | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` mismatch afvises før tokenanmodningen | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Tre forskellige issuer-kontroller | `test_three_issuer_checks_are_distinct` |
| Et refresh udvider aldrig scope | `test_refresh_never_broadens_scope` |
| EMA fornyes med en ny ID-JAG, ikke et refresh-token | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Autoriseringsserveren afviser ugyldige ID-JAGs: forkert `aud`, `resource`, `client_id`, `typ`, eller signeringsnøgle, udløbet, intet subject eller et scope ud over ID-JAG'en | `test_as_rejects_id_jag_claim_violations` |
| IdP'en anvender gruppepolitik og audience-reglerne ved tokenudveksling | `test_idp_enforces_policy_on_token_exchange` |
| Klientcredentials holder sig inden for hver tjenestes tilladelse | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Begge tokenendpoints afviser flere klientautentificeringsmetoder med HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` og `Mcp-Name` skal stemme overens med brødteksten | `test_mcp_request_headers_must_match_body` |
| Credentials knyttet til issuer | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registreringsrækkefølge, CIMD og DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK-udbyderne fungerer med fixtures | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Auditen opdager udvidelser | `test_audit_detects_each_kind_of_broadening` |
| Transskripterne og denne README stemmer overens med fixtures | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Porteringen til [TypeScript](solution/typescript/README.md) kører tests med den
samme audit. Kør `solution/typescript`for at `npm ci`, `npm run build`og
`npm test`dække de tre audiences, afvisningen af forkert audience,
fallbacken og dens korrekte fejl, RFC 9207 `iss` mismatchen, det afviste
refresh-token, discovery med sti og credentials knyttet til issuer.

## Afprøv det med en rigtig tenant

Hvis du vil gentage laboratoriet mod en rigtig identitetsudbyder, skal du først kontrollere dens offentliggjorte
metadata. Se efter `authorization_grant_profiles_supported` på MCP-
autoriseringsserveren og `identity_chaining_requested_token_types_supported`
hos IdP'en. Hvis en af dem mangler, understøtter udbyderen ikke EMA, og din
klient bør bruge fallback som i transskript 04. Sammenlign derefter de afkodede tokens
med tabellen i [Hvert token i laboratoriet](#every-token-in-the-lab).

> [!NOTE]
> Dette laboratorium er ikke blevet kørt mod Microsoft Entra ID, Okta eller nogen anden
> hostet IdP. Om en given udbyder udsteder ID-JAGs, og med hvilke claims, er
> **IKKE VERIFICERET** her. Lektionen om [Entra ID](../mcp-security-entra/README.md)
> viser en fungerende opsætning af brugerdelegering med en rigtig tenant.

## Hvad dette laboratorium ikke verificerer

Dette ligger uden for det, testene har kørt, og hvert punkt er markeret **IKKE VERIFICERET**:

- Adfærden hos rigtige identitetsudbydere, herunder Microsoft Entra ID og Okta.
- Rigtig netværkskommunikation og TLS. Alle anmodninger er funktionskald i processen.
- Dele af Python-laboratoriet, som TypeScript-porteringen ikke gentager, såsom
  SDK-udbydertestene og CIMD- og DCR-registreringen. README-filen oplister dem.
- Markdown-linting og Mermaid-rendering af denne README.
- Fuld overensstemmelse med MCP-serveren. Fixture-serveren besvarer `tools/call` kun.
  Dens capabilities-objekt er det, som et resultat af `server/discover` ville indeholde,
  men den betjener ikke metoden `server/discover` .
- SAML-assertions eller IdP-refresh-tokens som emne for tokenudvekslingen.
- Produktionsmæssig nøglehåndtering. Fixtures genererer midlertidige nøgler ved opstart.

## Hvordan dette hænger sammen med andre lektioner

- [MCP-sikkerhed](../../02-Security/README.md) introducerer OAuth til MCP og indeholder
  TypeScript-eksemplet på CIMD og DCR.
- [Entra ID](../mcp-security-entra/README.md) udsteder generiske Entra-adgangs-
  tokens til brugerdelegering. Den viser ikke ID-JAG-udvekslingen.
- [OAuth 2.0-demoen](../mcp-oauth2-demo/README.md) kører en Spring-autoriserings-
  server med `client_credentials`. Den er ældre end kontrakten for klientcredentials-
  udvidelsen, f.eks. audience for klientassertionen.

## Kildeproveniens

Kontrolleret 2026-12-03 mod de offentliggjorte sider nedenfor. Begge autoriserings-
udvidelser er angivet som **Stabile** i oversigten over
[udvidelser](https://modelcontextprotocol.io/extensions/overview).

### Normative kilder

| Emne | Kilde | Status |
| --- | --- | --- |
| EMA: tokenudveksling `audience` og `resource` (SKAL), audience for adgangstoken (SKAL), discovery via `authorization_grant_profiles_supported` | [EMA-oversigt](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA-specifikation 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) afsnit 4, 5.1, 6 | SEP-990, stabil |
| ID-JAG-format, `typ` `oauth-id-jag+jwt`, intet refresh-token (BØR IKKE), IdP-metadata | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) afsnit 4.4.1, 4.4.3, 7 | IETF-internetkladde |
| Klientcredentials: assertion `iss`, `sub`, og `aud` (kun issuer), klientfunktion i `_meta`, valgfri serverannoncering | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specifikation 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabil |
| Udvidelser kræver tilvalg; brug fallback eller afvis, hvis de ikke understøttes | [Oversigt over udvidelser](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Aktuel |
| Discovery-rækkefølge for issuer med sti (SKAL), præcis metadata-issuer (SKAL) | [Discovery af autoriseringsserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (KAN), intet antaget refresh-token (MÅ IKKE), ikke i resourcemetadata (BØR IKKE) | [Refresh-tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Step-up anmoder om foreningen af scopes | [Autoriseringsflow for step-up](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Validering af autoriseringssvar `iss` validering (SKAL), ingen normalisering (MÅ IKKE) | [Validering af autoriseringssvar](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registreringsrækkefølge (BØR), `application_type` (SKAL), credentials knyttet til issuer (SKAL) | [Klientregistrering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR forældet |
| Refresh kan ikke udvide scope | [RFC 6749, afsnit 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metadata-URL'er og issuer skal stemme overens | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) afsnit 3.1 og 3.3 | RFC |
| Adgangstoken `typ` `at+jwt` og `iss` og `aud` kontroller | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) afsnit 4 | RFC |
| Tokenudveksling, JWT bearer grant og klientassertions, PKCE, ressourceindikatorer, beskyttede ressource-metadata | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Laboratoriepraksis, ikke specifikation

- Fejlen `user_delegation_required` og reglen om, at tjenestetokens ikke kan
  kalde brugerværktøjer, er denne laboratories serverpolitik.
- IdP'ens gruppepolitik, scope-tilladelserne pr. tjeneste og
  autoriseringsserverens valg om at udelade `offline_access` er fixture-indstillinger.
- Genautorisering med de samme scopes efter et afvist refresh-token er en sikker
  praksis, der følger af SKAL IKKE ovenfor. Specifikationen foreskriver ikke,
  hvad klienten gør derefter.
- Afvisning af et klient-id, der matcher et bruger-subject, afvisning af genafspillede
  assertions og begrænsning af assertionens levetid til 300 sekunder er valg af
  sikkerhedsforstærkning.
- `X-Fixture-User` fungerer som erstatning for en browsersession. Rigtige autoriseringsservere
  bruger cookies og en login-side.

Tilbage til [Avancerede emner](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
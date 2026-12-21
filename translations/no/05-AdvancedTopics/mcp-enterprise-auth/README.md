# Hvem utstedte dette tokenet, og hvem er det ment for?

> Denne leksjonen tar for seg [MCP-spesifikasjon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hvert tilgangstoken besvarer to spørsmål: hvem utstedte det, og hvem er det ment for. I
dette laboratoriet prøver du tre måter å hente et token for en MCP-server på, side om side,
mot lokale testdata. Deretter leser du hvert tokens utsteder (`iss`), subjekt
(`sub`)og målgruppe (`aud`), og ser hvordan serverne avviser token som
besvarer et av spørsmålene feil.

Tenk deg en kontorbygning. Et **besøkskort** er delegering av brukertilgang: resepsjonen
skriver det ut til én gjest, for én etasje, etter at gjesten har logget inn. En **leverings-
bilbrikke** er klientlegitimasjon: den slipper inn et kjøretøy, men ingen person står bak
den, så den kan ikke åpne noens kontor. Et **ansattkort** utstedt av hoved-
kontoret er Enterprise-Managed Authorization (EMA): hovedkontoret går god for
den ansatte, og den lokale resepsjonen bytter ut dette brevet med et etasjekort. Ingen
bruker brevet fra hovedkontoret til å åpne en dør direkte.

Laboratoriet dekker to stabile utvidelser for autorisasjon, én endring i hvordan klienter
finner metadata, og kontrollene som hindrer misbruk av token:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabil)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabil)
- [Oppdagelse av autorisasjonsserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  for utstedere med en bane (SEP-2351)
- [Oppdateringstokener](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  som en autorisasjonsserver kan velge å ikke utstede (SEP-2207)
- Kontroller av utsteder i autorisasjonssvar
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), og klient-
  legitimasjon lagret per utsteder

> [!IMPORTANT]
> Alt her er testdata for opplæring. Identitetsleverandøren, autorisasjons-
> serverne og MCP-serverne er Python-objekter som signerer token med midlertidige
> ES256-nøkler og en fast klokke. Forespørsler forlater aldri prosessen. Ikke kopier
> testdataene til produksjon. Bruk identitetsleverandøren din og MCP SDK i stedet.

## Læringsmål

- Tegn opp de tre flytene: delegering av brukertilgang med autorisasjonskode og PKCE,
  maskin-til-maskin (M2M) med utvidelsen for klientlegitimasjon, og EMA
  utveksling av en identitetspåstand mot et tilgangstoken.
- Oppgi utsteder, subjekt og målgruppe for hvert token i hver flyt, og
  forklar hvorfor ID-tokenet, ID-JAG-en og tilgangstokenet har tre
  forskjellige målgrupper.
- Sammenlign en tjenesteidentitet med en bruker som er delegert via bedriftens
  identitetsleverandør (IdP).
- Oppdag når en autorisasjonsserver ikke annonserer en utvidelse, og gå
  tilbake til kjerneflyten eller avslutt på en ryddig måte.
- Bygg metadata-URL-ene for en utsteder med en bane, i rekkefølgen MCP krever.
- Håndter en autorisasjonsserver som velger å ikke utstede et oppdateringstoken,
  uten å be om mer tilgang.
- Skill mellom de tre kontrollene av utsteder: metadatautsteder, utsteder i autorisasjonssvaret
  og utsteder av tilgangstokenet.
- Knytt klientlegitimasjon til autorisasjonsserverens utsteder, og registrer i
  anbefalt rekkefølge.

## Forutsetninger

Les OAuth-delene i [MCP-sikkerhet](../../02-Security/README.md).
[Leksjonen om Entra ID](../mcp-security-entra/README.md) og
[OAuth 2.0-demoen](../mcp-oauth2-demo/README.md) viser en ekte tenant og en Spring-
autorisasjonsserver. Dette laboratoriet trenger ingen av delene.

| Språk | Kjøretid | Fastlåst SDK | Instruksjoner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Ingen; TypeScript `6.0.3` for byggingen | [TypeScript-løsning](solution/typescript/README.md) |
| HTTP | En hvilken som helst Markdown-viser | Ingen | [Transkripsjoner](#run-the-lab) |

Du trenger ingen skyressurser, kontoer eller nettverkstilgang. TypeScript-
porteringen kjører kjerneavtalen med de samme lokale utstederne. Den gjentar ikke
alle Python-testene; se README-filen.

Beregn 60 til 90 minutter.

## Møt partene

| Part | Identifikator | Rolle |
| --- | --- | --- |
| Bedriftens IdP | `https://idp.example.com` | Logger brukere inn og utsteder ID-token og ID-JAG-er |
| MCP-autorisasjonsserver, tenant 1 | `https://auth.example.com/tenant1` | Utsteder tilgangstokener for begge MCP-serverne. Utstederen har en bane. |
| MCP-autorisasjonsserver, tenant 2 | `https://auth.example.com/tenant2` | Brukes bare når notes-serveren flyttes |
| MCP-server A | `https://mcp.example.com/notes` | Notatverktøy: `list_my_notes`, `create_note`, `index_stats` |
| MCP-server B | `https://mcp.example.com/reports` | Rapportverktøy: `nightly_summary` |
| Brukere | `00u-alice` (finans), `00u-bob` (salg) | Bedriftens policy gir finans lese- og skrivetilgang, og salg lesetilgang |

Klientene er `notes-desktop` (en skrivebordsapp som en bruker logger inn på),
`notes-agent` (en AI-agent som bedriftens IdP går god for)og to tjenester
uten bruker: `notes-indexer` og `nightly-report-bot`.

## Tre måter å hente et tilgangstoken på

### Delegering av brukertilgang med autorisasjonskode og PKCE

Dette er MCP-kjerneflyten. Alice bruker en skrivebordsapp. Appen sender nettleseren hennes
til MCP-autorisasjonsserveren med en PKCE-utfordring
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) og en `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) som angir
MCP-serveren. Tilgangstokenet som kommer tilbake, gjelder Alice og er ment for denne ene
serveren.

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

Når `create_note` returnerer `403 insufficient_scope`, kjører appen
[flyten for økt tilgang](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
og ber om en sammenslåing av det den ba om tidligere og det utfordringen
angir (SEP-2350). Se [transkripsjon 01](transcripts/01-user-delegation.md).

### Maskin-til-maskin med utvidelsen for klientlegitimasjon

En nattlig jobb har ingen bruker. Den beviser sin egen identitet med en signert klient-
påstand ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) og bruker
granten `client_credentials` . Det finnes ingen nettleser og ingen samtykkeskjerm.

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

Se [transkripsjon 02](transcripts/02-client-credentials.md). Den viser også
`notes-indexer`, en annen tjeneste som autentiserer med en klienthemmelighet.

### Bedriftsstyrt autorisasjon

Alice har allerede logget inn på en AI-agent via bedriftens IdP, så agenten
har ID-tokenet hennes. Agenten ber IdP-en om å bytte dette ID-tokenet mot en
Identity Assertion JWT Authorization Grant (ID-JAG) ved hjelp av tokenutveksling
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Deretter presenterer den
ID-JAG-en for MCP-autorisasjonsserveren med JWT-bærer-granten. Alice ser
ingen samtykkeskjerm, og IdP-ens policy avgjør hva agenten kan gjøre.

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

Se [transkripsjon 03](transcripts/03-enterprise-managed-authorization.md). Den
siste forespørselen sender ID-JAG-en rett til MCP-serveren, som avviser den.

## Les utstederen og målgruppen til hvert token

### Utstedere og målgrupper i ID-JAG-utvekslingen

Tre token, to utstedere, tre målgrupper. Hvert token er bare gyldig på
neste hopp. Etikettene er de faktiske claim-verdiene fra testdataene, og en test
sammenligner dem med tokenene som sendes over nettet.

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

- ID- **tokenets**'målgruppe er SSO-klienten (`notes-agent-sso`). Det beviser at
  Alice logget inn på agenten. Det duger ikke noe annet sted.
- ID- **JAG-ens**'målgruppe er MCP-autorisasjonsserverens utsteder. EMA-
  spesifikasjonen sier at tokenutvekslingens `audience` "**MÅ** være «utsteder-
  identifikatoren til ressursautorisasjonsserveren», og at `resource`, hvis den er angitt,
  "**MÅ** være ressursidentifikatoren til MCP-serveren»
  ([EMA-avsnitt 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Tilgangs- **tokenets**'målgruppe er MCP-serveren. Autorisasjonsserveren
  "**MÅ**" begrense det «til MCP-serveren som er identifisert av `resource` claimen
  i ID-JAG-en» (EMA-avsnitt 5.1).

MCP-serveren godtar bare `at+jwt` token
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) fra sin egen
autorisasjonsserver, med seg selv som målgruppe. Derfor godtar den aldri
en ID-JAG, selv om Alice er subjektet for begge.

### Utstedere og målgrupper i avtalen for klientlegitimasjon

I M2M utsteder klienten sin egen påstand, og det finnes ingen bruker.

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

Utvidelsen for klientlegitimasjon sier at påstandens `iss` og `sub` er
klient-ID-en, og at dens `aud` er autorisasjonsserverens utstederidentifikator «som
eneste verdi», ikke URL-en til tokenendepunktet
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Testdataene avviser en påstand som er adressert til tokenendepunktet, og
avviser en gjenbrukt påstand.

### Alle tokenene i laboratoriet

| Token | Utsteder (`iss`) | Subjekt (`sub`) | Målgruppe (`aud`) | Handler på vegne av | Kontrolleres av |
| --- | --- | --- | --- | --- | --- |
| Tilgangstoken for delegering av brukertilgang | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, via `notes-desktop` | MCP-server A |
| Klientpåstand | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Ingen. Den beviser klientens identitet. | MCP-autorisasjonsserver |
| Tilgangstoken for klientlegitimasjon | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Selve tjenesten | MCP-server B |
| ID-token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, som logger inn på agenten | Agenten |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, via `notes-agent` | MCP-autorisasjonsserver |
| EMA-tilgangstoken | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, via `notes-agent` | MCP-server A |

Et token for server B avvises av server A, og det samme gjelder et token med begge
serverne i målgruppen, et token fra tenant 2, et token som angir rotutstederen
`https://auth.example.com`, og et utløpt token. Alle blir
`401 invalid_token`.

## Tjenesteidentitet kontra delegering av brukertilgang

Begge utvidelsene hopper over nettleseren, så det er lett å forveksle dem. Forskjellen er
hvem tokenet gjelder. Her bruker `notes-indexer` klientlegitimasjon, mens
`notes-agent` bruker EMA mot den samme notes-serveren.

| Spørsmål | Klientlegitimasjon (tjenesteidentitet) | Bedriftsstyrt autorisasjon (delegering av brukertilgang) |
| --- | --- | --- |
| Utvidelse | `io.modelcontextprotocol/oauth-client-credentials` (Stabil) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabil) |
| Hvem starter den | En planlagt jobb, uten en bruker til stede | Alice, via en AI-agent hun har logget inn på |
| Hvem går god for den som ringer | Klienten selv, med en hemmelighet eller en signert påstand | Bedriftens IdP, med en ID-JAG som gjelder Alice |
| Grant ved MCP-autorisasjonsserveren | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Omdirigering fra nettleser | Ingen | Ingen. Agenten besøker aldri autorisasjonsendepunktet til MCP-autorisasjonsserveren. |
| Tilgangstoken `sub` | `notes-indexer`, klienten | `00u-alice`, brukeren |
| Tilgangstoken `client_id` | `notes-indexer` | `notes-agent` |
| Tilgangstoken `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Hvem setter grensene for omfangene | Autorisasjonsserverens tillatelse for den klienten (`notes:read`) | IdP-policy for brukerens gruppe, deretter autorisasjonsserveren |
| `list_my_notes` (handler på vegne av en bruker) | 403 `user_delegation_required` | 200, handler på vegne av `00u-alice` |
| `index_stats` (tjenesteverktøy) | 200, ingen bruker: tjenesten opptrer som seg selv | 200, opptrer på vegne av `00u-alice` |
| Oppdateringstoken | Ingen. Be om et nytt token med samme legitimasjon. | Ingen. Hent en ny ID-JAG fra IdP-en. |

Et token for klientlegitimasjon har `sub` lik `client_id`. Notes-serveren
behandler dette som «ingen bruker» og nekter verktøy som opptrer på vegne av en. Dette er en server-
policy i dette laboratoriet, ikke en regel fra utvidelsen. Serveren avgjør hvilke
verktøy en tjeneste kan kalle. La aldri en klient-ID som tilfeldigvis samsvarer med en brukers
subjekt opptre som denne brukeren; autorisasjonsserveren i dette laboratoriet nekter å
registrere en slik klient.

Policyen fungerer på samme måte gjennom EMA. Bob jobber med salg, så IdP-en gir ham
`notes:read` bare. Når `create_note` ber om `notes:write`, trår agenten
til, IdP-en sier fortsatt skrivebeskyttet, og agenten stopper med
`403 insufficient_scope` i stedet for å prøve på nytt.

## Forhandle om utvidelsen, og bruk reservealternativet når den mangler

Utvidelser er valgfrie: «Utvidelser er valgfrie og aldri aktive som standard»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Hver side oppgir hva den støtter:

- Klienten oppgir utvidelsen i hver forespørsels
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. Utskriftene
  viser den i hver `tools/call`.
- For EMA sjekker klienten metadataene til MCP-autorisasjonsserveren for
  `urn:ietf:params:oauth:grant-profile:id-jag` i
  `authorization_grant_profiles_supported` (EMA-avsnitt 6), og IdP-ens
  metadata for `urn:ietf:params:oauth:token-type:id-jag` i
  `identity_chaining_requested_token_types_supported`.
- For klientlegitimasjon oppgir autorisasjonsserveren `client_credentials`
  i `grant_types_supported`. En MCP-server kan også annonsere utvidelsen i
  sine `server/discover` funksjoner, noe utvidelsen kaller valgfritt, men
  anbefalt.

Når en side ikke støtter en utvidelse, må «siden som støtter den enten
gå tilbake til kjerneprotokollens oppførsel eller avvise forespørselen med en
passende feil hvis utvidelsen er obligatorisk»
([Gradvis degradering](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratoriet tester begge utfallene:

| Situasjon | Hva klienten gjør | Tilgang gitt |
| --- | --- | --- |
| Autorisasjonsserveren annonserer ikke ID-JAG-profilen, og agenten har et reservealternativ | Bruker den grunnleggende autorisasjonskodeflyten. Den kaller aldri IdP-en. | Det samme `notes:read` den ville ha bedt om |
| Det samme, men agenten krever EMA | Gir feilen `ExtensionUnavailable` før den sender noen tokenforespørsel | Ingenting |
| Autorisasjonsserveren støtter ikke `client_credentials` | Gir feilen `ExtensionUnavailable`. Ingen legitimasjon sendes. | Ingenting |
| MCP-serveren annonserer ikke utvidelsen for klientlegitimasjon | Fungerer likevel: metadataene til autorisasjonsserveren avgjør | `reports:read` bare |

Å gå tilbake til reservealternativet betyr aldri å be om mer. Reserveklienten ber om
omfangene MCP-serveren oppga, ikke noe utvidelsen måtte ha tillatt. Se
[utskrift 04](transcripts/04-extension-not-advertised.md).

## Finn metadataene til en utsteder med bane

Utstederen til leietaker 1 har en bane: `https://auth.example.com/tenant1`. Det finnes to
måter å sette et `/.well-known/` navn inn i en URL som dette:

- **Innsetting i bane** plasserer det velkjente navnet mellom verten og banen.
- **Tilføyelse til bane** legger det velkjente navnet etter banen.

For utsteder-URL-er med baneelementer «MÅ klienter **«** prøve endepunktene i følgende
prioritetsrekkefølge»
([Oppdagelse av autorisasjonsserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadata for OAuth 2.0-autorisasjonsserver med innsetting i bane:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID Connect-oppdagelse med innsetting i bane:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID Connect-oppdagelse med tilføyelse til bane:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

For en utsteder uten bane, for eksempel IdP-en, prøver klienten
`/.well-known/oauth-authorization-server` og deretter
`/.well-known/openid-configuration` ved roten.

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

Testoppsettet kan levere metadataene til leietaker 1 på alle de tre URL-ene. Det
leverer også en lokkedokumentasjon ved vertens rot, som oppgir utstederen `https://auth.example.com`
og tilbyr et `notes:admin` omfang. Klienten stopper ved den første `200`, ber aldri om
rot-URL-en og avviser alle dokumenter der `issuer` ikke er nøyaktig
utstederen den slo opp. Spesifikasjonen sier at hvis utstederne er ulike,
«MÅ klienten **IKKE** bruke metadataene». MCP Python SDK bygger den samme
listen, og en test sammenligner de to. Se
[utskrift 05](transcripts/05-pathful-issuer-discovery.md), der de to første
URL-ene returnerer `404`.

## Ikke regn med et oppdateringstoken

Reglene for [oppdateringstokener](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(i SEP-2207) gir klienter tillatelse, ikke et løfte. En klient "**KAN** legge til
`offline_access` i `scope` parameteren» når autorisasjonsserveren oppgir
den i `scopes_supported`, og den "**MÅ IKKE** anta at oppdateringstokener blir
utstedt; AS-en beholder skjønnsfriheten». MCP-servere "**BØR IKKE**" oppgi
`offline_access` i metadataene for beskyttede ressurser.

Leietaker 1 oppgir `offline_access` og `refresh_token` grant-typen, men i dette
scenarioet velger den å ikke utstede et. Den gir `notes:read` og utelater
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

Klienten prøver ikke på nytt med ekstra omfang, og den sender ikke en oppdateringsforespørsel
når den ikke har noe token å bruke. Når tilgangstokenet utløper, autoriserer den på nytt
med nøyaktig de omfangene den ba om første gang. Se
[utskrift 06](transcripts/06-refresh-token-declined.md).

To relaterte regler gjelder overalt i laboratoriet:

- En oppdatering utvider aldri omfanget. En oppdateringsforespørsel som ber om mer enn den
  opprinnelige tilskuddsrettigheten, får feilen `invalid_scope`
  ([RFC 6749, avsnitt 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  Et oppdateringstoken kan ikke flyttes til en annen ressurs, og hvert rotert oppdaterings-
  token kan brukes én gang. Større omfang betyr alltid at brukeren må spørres på nytt.
- EMA-tilgangstokener leveres uten oppdateringstoken. Autorisasjonsserveren
  «BØR IKKE returnere et oppdateringstoken» for en ID-JAG, og klienten får en ny
  ID-JAG når tilgangstokenet utløper
  ([ID-JAG, avsnitt 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Kontroller tre ulike utstedere

«Utsteder» dukker opp i tre separate kontroller, og hver av dem stopper et eget
angrep:

| Kontroll | Sammenlign | Med | Regel | Ved avvik |
| --- | --- | --- | --- | --- |
| Metadatautsteder | `issuer` i metadatadokumentet | Utstederen du bygde URL-en ut fra | [RFC 8414, avsnitt 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Ikke bruk metadataene |
| Utsteder i autorisasjonssvaret | `iss` i omdirigeringen tilbake til appen din | Utstederen du sendte brukeren til | [RFC 9207, avsnitt 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Ikke innløs koden, og ikke vis feilen |
| Utsteder av tilgangstoken | `iss` claim i tokenet | MCP-serverens egen autorisasjonsserver | [RFC 9068, avsnitt 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Den andre kontrollen stopper et forvekslingsangrep, der en ondsinnet autorisasjonsserver
lurer appen din til å sende en annen servers kode til den. MCP-klienter "**MÅ**
utføre valideringen i RFC 9207, avsnitt 2.4, før de overfører
autorisasjonskoden til et tokenendepunkt», og de sammenligner med en enkel strengsammenligning
uten å ignorere store og små bokstaver eller normalisere avsluttende skråstreker
([Validering av autorisasjonssvar](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` i svaret | Klienthandling |
| --- | --- | --- |
| `true` | Tilstede | Sammenlign med den registrerte utstederen |
| `true` | Fraværende | Avvis svaret |
| `false` eller fraværende | Tilstede | Sammenlign med den registrerte utstederen |
| `false` eller fraværende | Fraværende | Fortsett |

Testene i laboratoriet prøver hver rad i tabellen mot MCP Python SDK-ens
`validate_authorization_response_iss`, og kontrollerer at et avvik stopper
klienten før noen tokenforespørsel. TypeScript-eksempelet i
[MCP-sikkerhet](../../02-Security/samples/cimd-dcr-auth/README.md) har de samme
kontrollene i
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«avvik i utsteder må stoppe før tokenutveksling».

> [!WARNING]
> Emnet i et token forteller deg ikke hvem som utstedte det. ID-JAG-en og tilgangs-
> tokenet gjelder begge `00u-alice`. Kontroller alltid `iss`, `aud`, og `typ`
> sammen, og stol bare på utstederne du har konfigurert.

## Registrer én gang per autorisasjonsserver

Klienter som støtter alle alternativene, "**BØR**" registrere seg i denne rekkefølgen
([Klientregistrering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Forhåndsregistrert klientinformasjon for den autorisasjonsserveren.
2. Et dokument med klient-ID-metadata (CIMD), når autorisasjonsserveren konfigurerer
   `client_id_metadata_document_supported`.
3. dynamisk klientregistrering (DCR), som er foreldet og beholdes for
   bakoverkompatibilitet.
4. Spør brukeren.

Legitimasjon tilhører autorisasjonsserveren som utstedte den. Klienter
"**MÅ** knytte denne legitimasjonen til den bestemte autorisasjonsserveren
som utstedte den, med autorisasjonsserverens `issuer` identifikator som nøkkel», og
"**MÅ IKKE** bruke om igjen klientlegitimasjon fra en annen autorisasjonsserver»
(samme side, binding til autorisasjonsserver).

I [utskrift 07](transcripts/07-client-registration.md), bytter notes-serveren
fra leietaker 1 til leietaker 2. Tre skrivebordsklienter har `notes-desktop`,
som leietaker 1 utstedte, så ingen av dem sender det til leietaker 2:

- CIMD-klienten bruker HTTPS-klient-ID-en sin, som fungerer hos enhver autorisasjons-
  server som støtter CIMD. Den kaller aldri registreringsendepunktet.
- En DCR-klient som utelater `application_type` avvises, fordi OIDC
  behandler den som `web` og en app `web` kan ikke bruke en loopback-omdirigerings-URI. DCR-klienter
  klienter "**MÅ** angi en passende `application_type`".
- En DCR-klient som sender `application_type: "native"` lykkes og lagrer den
  nye klient-ID-en under utstederen til leietaker 2.

DCR kan heller ikke opprette en tjenesteidentitet. Autorisasjonsserveren i dette
laboratoriet registrerer bare offentlige klienter med `authorization_code` og
`refresh_token` grant-typer, og et CIMD-dokument kan ikke gi seg selv
`client_credentials`.

## Send forespørselsmetadata som serveren kan kontrollere

Hver MCP-forespørsel i utskriftene inneholder `Mcp-Method` og `Mcp-Name`
headere ved siden av JSON-RPC-innholdet
([HTTP med strømming](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
MCP-testserveren kontrollerer tokenet og avviser deretter en forespørsel der headerne
ikke stemmer overens med innholdet, med HTTP-status `400` og JSON-RPC-feilkode `-32020`, før den
kjører noen verktøy. Klienten
sender også protokollversjonen og klientinformasjonen sin i `_meta` i hver
forespørsel, fordi ingen sesjon husker dem.

## Kjør laboratoriet

Følg [Python-løsningen](solution/python/README.md) for å sette opp, og kjør deretter
demoen fra `solution/python`:

```powershell
python -W error demo.py
```

Demoen kjører åtte scenarioer og skriver ut én JSON-rapport. De innsendte HTTP-
utskriftene viser de samme forespørslene på ledningen:

| Utskrift | Dette bør du se etter |
| --- | --- |
| [01 Brukerdelegering](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` i omdirigeringen, opptrapping av tilgang til `notes:read notes:write` |
| [02 Klientlegitimasjon](transcripts/02-client-credentials.md) | Klientpåstand, `sub` er lik `client_id`, `403 user_delegation_required` |
| [03 Virksomhetsstyrt autorisasjon](transcripts/03-enterprise-managed-authorization.md) | Tokenutveksling `audience`, JWT-bearer-grant, ID-JAG avvist av MCP-serveren |
| [04 Utvidelse ikke annonsert](transcripts/04-extension-not-advertised.md) | Ingen forespørsel til IdP-en, reservealternativet autorisasjonskodeflyten |
| [05 Oppdagelse av utsteder med bane](transcripts/05-pathful-issuer-discovery.md) | To `404` svar, deretter metadata på den tredje URL-en |
| [06 Fornyingstoken avslått](transcripts/06-refresh-token-declined.md) | `offline_access` forespurt, `notes:read` innvilget, ny autorisasjon |
| [07 Klientregistrering](transcripts/07-client-registration.md) | CIMD, en avvist DCR-forespørsel, deretter `application_type` `native` |

### Forventet resultat

Rapporten er forkortet her: noen nøkler er utelatt, og hver verdi som vises
stemmer nøyaktig med demoen. En test kontrollerer denne blokken mot `demo.py`.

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

## Bekreft oppførselen

Fra `solution/python`, kjør:

```powershell
python -W error -m pytest -q
```

Forvent 33 beståtte tester. Hver test avsluttes med en revisjon som leser forespørsels
loggen, bekrefter hvert token som ble utstedt eller godtatt, og kontrollerer det mot
grensene fra konfigurasjonen: omfangene som hver MCP-server definerer, hver
tjenestes tillatte omfang og hver gruppes IdP-policy. En fornying kontrolleres også
mot tilskuddet den stammer fra. Dermed kan ingen test bestå mens en flyt i det stille
utvider tilgangen, og en metatest beviser at revisjonen fanger opp hver type utvidelse.

| Kriterium | Test |
| --- | --- |
| Utstedere og målgrupper i ID-JAG-utvekslingsdiagrammet samsvarer med ekte token | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Utstedere og målgrupper i diagrammet for klientlegitimasjonskontrakten samsvarer med ekte token | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabellen over tjenesteidentitet kontra brukerdelegering samsvarer med testdataene | `test_c2_service_identity_versus_user_delegation_table` |
| Bare lokale metadata, med sokler deaktivert | `test_c3_all_metadata_comes_from_local_fixtures` |
| Utsteder med bane: innsetting, deretter tilføyelse, i SEP-2351-rekkefølge | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Autorisasjonsserveren avslår et fornyingstoken, og klienten godkjenner på nytt med samme omfang | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Brukerdelegering med PKCE og `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tre forskjellige målgrupper, og MCP-serveren godtar aldri en ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Et token med feil målgruppe avvises | `test_wrong_audience_token_rejected` |
| Reservealternativ når EMA ikke er annonsert | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Klientlegitimasjon støttes ikke | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` avvik avvises før tokenforespørselen | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Tre kontroller av utstederen er forskjellige | `test_three_issuer_checks_are_distinct` |
| En fornying utvider aldri omfanget | `test_refresh_never_broadens_scope` |
| EMA fornyer med en ny ID-JAG, ikke et fornyingstoken | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Autorisasjonsserveren avviser ugyldige ID-JAG-er: feil `aud`, `resource`, `client_id`, `typ`, eller signeringsnøkkel, utløpt, uten emne eller med et omfang som overskrider ID-JAG-en | `test_as_rejects_id_jag_claim_violations` |
| IdP-en håndhever gruppepolicyen og målgruppereglene ved tokenutveksling | `test_idp_enforces_policy_on_token_exchange` |
| Klientlegitimasjon holder seg innenfor det tillatte omfanget for hver tjeneste | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Begge tokenendepunktene avviser flere autentiseringsmetoder for klienten med HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` og `Mcp-Name` må samsvare med brødteksten | `test_mcp_request_headers_must_match_body` |
| Legitimasjon knyttet til utsteder | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registreringsrekkefølge, CIMD og DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Leverandørene i MCP Python SDK fungerer med testdataene | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Revisjonen fanger opp utvidelser | `test_audit_detects_each_kind_of_broadening` |
| Transkripsjonene og denne README-filen samsvarer med testdataene | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Den [TypeScript-porteringen](solution/typescript/README.md) kjører tester med den
samme revisjonen. Fra `solution/typescript`, kjør `npm ci`, `npm run build`, og
`npm test`. De dekker de tre målgruppene, avvisning av feil målgruppe,
reservealternativet og den korrekte feilhåndteringen, RFC 9207 `iss` avviket, det avslåtte
fornyingstokenet, oppdagelse med bane og legitimasjon knyttet til utsteder.

## Prøv det med en ekte leier

Hvis du vil gjenta laboratorieøvelsen mot en ekte identitetsleverandør, må du først kontrollere de publiserte
metadataene. Se etter `authorization_grant_profiles_supported` på MCP-ens
autorisasjonsserver og `identity_chaining_requested_token_types_supported`
på IdP-en. Hvis en av dem mangler, støtter ikke leverandøren EMA, og klienten
bør bruke reservealternativet som i transkripsjon 04. Sammenlign deretter de dekodede tokenene
med tabellen i [Hvert token i laboratorieøvelsen](#every-token-in-the-lab).

> [!NOTE]
> Denne laboratorieøvelsen er ikke kjørt mot Microsoft Entra ID, Okta eller noen annen
> vertsbasert IdP. Om en bestemt leverandør utsteder ID-JAG-er, og med hvilke krav, er
> **IKKE VERIFISERT** her. Leksjonen om [Entra ID](../mcp-security-entra/README.md)
> viser et fungerende oppsett for brukerdelegering med en ekte leier.

## Dette verifiserer ikke laboratorieøvelsen

Dette ligger utenfor det testene dekket, og hvert punkt er merket **IKKE VERIFISERT**:

- Oppførselen til ekte identitetsleverandører, inkludert Microsoft Entra ID og Okta.
- Ekte nettverk og TLS. Alle forespørsler er funksjonskall i samme prosess.
- Deler av Python-laboratorieøvelsen som TypeScript-porteringen ikke gjentar, for eksempel
  SDK-leverandørtestene og CIMD- og DCR-registreringen. README-filen lister dem opp.
- Markdown-linting og Mermaid-gjengivelse av denne README-filen.
- Full samsvar med MCP-serveren. Testserveren svarer `tools/call` bare.
  Objektet capabilities er det et `server/discover` resultat ville inneholde,
  men den tilbyr ikke metoden `server/discover` .
- SAML-påstander eller IdP-fornyingstokener som emne for tokenutvekslingen.
- Håndtering av produksjonsnøkler. Testdataene genererer engangsnøkler ved oppstart.

## Sammenhengen med andre leksjoner

- [MCP-sikkerhet](../../02-Security/README.md) introduserer OAuth for MCP og inneholder
  TypeScript-eksempelet på CIMD og DCR.
- [Entra ID](../mcp-security-entra/README.md) utsteder generiske Entra-tilgangs
  token for brukerdelegering. Den viser ikke ID-JAG-utvekslingen.
- [OAuth 2.0-demoen](../mcp-oauth2-demo/README.md) kjører en Spring-autorisasjons
  server med `client_credentials`. Den ble laget før kontrakten for utvidelsen av
  klientlegitimasjon, som for eksempel målgruppen for klientpåstanden.

## Kildeopprinnelse

Kontrollert 2026-12-03 mot de publiserte sidene nedenfor. Begge autorisasjons
utvidelsene er oppført som **stabile** i oversikten over
[utvidelser](https://modelcontextprotocol.io/extensions/overview).

### Normative kilder

| Emne | Kilde | Status |
| --- | --- | --- |
| EMA: tokenutveksling `audience` og `resource` (MÅ), tilgangstokenets målgruppe (MÅ), oppdagelse via `authorization_grant_profiles_supported` | [EMA-oversikt](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA-spesifikasjon 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) avsnitt 4, 5.1, 6 | SEP-990, stabil |
| ID-JAG-format, `typ` `oauth-id-jag+jwt`, intet fornyingstoken (BØR IKKE), IdP-metadata | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) avsnitt 4.4.1, 4.4.3, 7 | IETF-utkast til Internett-standard |
| Klientlegitimasjon: påstand `iss`, `sub`, og `aud` (bare utsteder), klientfunksjon i `_meta`, valgfri annonsering fra serveren | [OAuth-spesifikasjon for klientlegitimasjon](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [spesifikasjon 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabil |
| Utvidelser er valgfrie; bruk reservealternativet eller avvis når de ikke støttes | [Oversikt over utvidelser](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Gjeldende |
| Oppdagelsesrekkefølge for utsteder med bane (MÅ), nøyaktig metadatautsteder (MÅ) | [Oppdagelse av autorisasjonsserver](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (KAN), ikke anta at det finnes et fornyingstoken (MÅ IKKE), ikke i ressursmetadata (BØR IKKE) | [Fornyingstokener](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Trinnvis opptrapping ber om foreningen av omfangene | [Autorisasjonsflyt for trinnvis opptrapping](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Validering av autorisasjonssvar `iss` validering (MÅ), ingen normalisering (MÅ IKKE) | [Validering av autorisasjonssvar](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registreringsrekkefølge (BØR), `application_type` (MÅ), legitimasjon knyttet til utsteder (MÅ) | [Klientregistrering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR er foreldet |
| Fornying kan ikke utvide omfanget | [RFC 6749 avsnitt 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metadata-URL-er og utsteder samsvarer | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) avsnitt 3.1 og 3.3 | RFC |
| Tilgangstoken `typ` `at+jwt` og `iss` og `aud` kontroller | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) avsnitt 4 | RFC |
| Tokenutveksling, JWT-bærergrant og klientpåstander, PKCE, ressursindikatorer, metadata for beskyttede ressurser | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Praksis i laboratorieøvelsen, ikke spesifikasjon

- Feilen `user_delegation_required` og regelen om at tjenestetoken ikke kan
  kalle brukerens verktøy, er denne laboratorieøvelsens serverpolicy.
- IdP-ens gruppepolicy, tillatt omfang per tjeneste og
  autorisasjonsserverens beslutning om å utelate `offline_access` er innstillinger for testdataene.
- Å godkjenne på nytt med samme omfang etter et avslått fornyingstoken er en trygg
  praksis som følger av MÅ IKKE-regelen ovenfor. Spesifikasjonen foreskriver ikke
  hva klienten gjør videre.
- Å avvise en klient-ID som samsvarer med et brukeremne, avvise gjenbrukte
  påstander og begrense levetiden til påstander til 300 sekunder er
  sikkerhetstiltak.
- `X-Fixture-User` simulerer en nettleserøkt. Ekte autorisasjonsservere
  bruker informasjonskapsler og en påloggingsside.

Gå tilbake til [Avanserte emner](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
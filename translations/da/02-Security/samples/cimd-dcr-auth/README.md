# Eksempel på CIMD-godkendelse

Denne lektion er baseret på [MCP-specifikationen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Valgfrit avanceret lab. Anslået tid:** 60–120 minutter, eksklusive opsætning,
downloads, providerkonfiguration og klargøring af cloudressourcer. Gennemfør
[sikkerhedslektionen](../../README.md), [lektionen om simpel godkendelse](../../../03-GettingStarted/11-simple-auth/README.md),
og [OAuth-lektionen](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) først.
Dette lab kræver en kompatibel ekstern godkendelsesprovider og et offentligt
HTTPS-endpoint; de lokale tests gør ikke.
De [avancerede begreber](../../README.md#terms-for-the-advanced-references)
definerer JWT, PKCE og relaterede godkendelseskoncepter.

Dette TypeScript-eksempel sammenligner to måder, hvorpå en OAuth-klient kan få en identitet
før adgang til en beskyttet MCP-server:

- **Client ID Metadata Documents (CIMD)** bruger en stabil HTTPS-URL som
  `client_id`. Dette er den foretrukne mekanisme for klienter og godkendelses
  servere, der ikke har nogen forudgående relation.
- **Dynamic Client Registration (DCR)** beder godkendelsesserveren om at oprette
  et uigennemsigtigt klient-id ved kørsel. MCP `2026-07-28` beholder kun DCR af hensyn til bagud
  kompatibilitet.

Eksemplet bruger den stabile MCP TypeScript SDK v2 og den tilstandsløse
MCP `2026-07-28` anmodningsmodel. Det er designet til en ekstern OAuth 2.1/OpenID
Connect-godkendelsesserver som Auth0. MCP-serveren er en ressource
server: den validerer adgangstokens, men godkender ikke brugere eller udsteder
tokens.

**Mål:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript-server/klient/kerne **2.4.0**, Node-adapter **2.1.2**, og Express
adapter **2.0.2**. Serveren afviser ældre trafik; testklienterne fastlåser
revisionen i stedet for at aktivere automatisk tilbagefald til ældre versioner. Følg
[godkendelseskravene](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [sikkerhedsanbefalingerne](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Læringsmål

Når du har gennemført dette eksempel, kan du:

- Forklare, hvorfor CIMD foretrækkes frem for DCR for nye MCP-klienter.
- Udgive et gyldigt CIMD-dokument til en offentlig native-klient.
- Konfigurere en MCP-ressourceserver til OAuth-opdagelse og JWT-validering.
- Afprøve CIMD og DCR med den samme MCP-server og godkendelsesserver.
- Håndhæve et OAuth-scope i et MCP-værktøj.
- Identificere, hvilke ansvarsområder der tilhører klienten, ressourceserveren og
  godkendelsesserveren.

## Arkitektur

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Godkendelsesserveren vælger og validerer registreringsmekanismen.
MCP-serveren ser kun det resulterende verificerede `client_id` claim. En HTTPS-URL
med en sti har CIMD-identifikatorens format; det beviser ikke, at provideren
har valideret et metadatadokument. Et uigennemsigtigt id beviser ikke i sig selv DCR, da en
forhåndsregistreret klient også kan bruge et uigennemsigtigt id; den valgfrie
`DCR_CLIENT_ID_PREFIX` indstilling giver et providerspecifikt tip til demonstrationen.

## Prioritet for registrering

MCP-klienter, der understøtter alle mekanismer, bør bruge denne rækkefølge:

1. Brug forhåndsregistrerede klientoplysninger, hvis de allerede er tilgængelige.
2. Brug CIMD, når godkendelsesserveren annoncerer
   `client_id_metadata_document_supported: true`.
3. Brug kun DCR som reserve, når serveren annoncerer en
   `registration_endpoint`.
4. Bed brugeren om forhåndsregistrerede klientoplysninger, hvis ingen af ovenstående er
   tilgængelige.

## Projektstruktur

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Forudsætninger

- Node.js **26.14.0 LTS** eller nyere. Scripts bruger `--env-file` og `--import`.
- En OAuth 2.1/OpenID Connect-godkendelsesserver, der understøtter:
  - Authorization Code Flow med S256 PKCE.
  - OAuth Protected Resource Metadata og Resource Indicators.
  - JWT-adgangstokens og et JWKS-endpoint.
  - CIMD samt DCR, hvis du vil sammenligne med det ældre reservevalg.
- MCP Inspector **2.18.0** eller en anden udtrykkeligt moderne MCP `2026-07-28` klient.
- En offentlig HTTPS-URL til CIMD-dokumentet. En udviklingstunnel er velegnet
  til labbet; brug et stabilt domæne i produktion.

## Installation og test

Gå fra roden af repositoriet til eksempelbiblioteket:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Brug i PowerShell `cd 02-Security\samples\cimd-dcr-auth` i stedet. Kør derefter:

```bash
npm ci
npm run build
npm test
```

Testene bruger midlertidige lokale signeringsnøgler, en testudsteder på loopback-adressen og den
samme HTTP-applikation og JWT-verifikator, som bruges af `npm start`. De kræver ikke en konto hos en
godkendelsesserver. En vellykket kørsel afsluttes uden fejlslagne tests.
Testene dækker:

- CIMD-dokumentets format og URL-begrænsninger.
- Korrekt klassificering af URL'er og uigennemsigtige klient-id'er.
- Håndtering af DCR-anmodninger og -svar.
- Afvisning af usikre DCR-endpoints, der ikke bruger loopback.
- Validering af JWT-signatur, udsteder, målgruppe, udløb, klient-id og scope.
- Opdagelse og begge værktøjer over rigtig HTTP uden handshakes eller sessionsheaders.
- `resultType`, private cachehint, påkrævede HTTP-headere og `-32022` fejl.
- Host- og/Origin-kontrol, Bearer-parsing, afvisning af tokens og HTTP `403` opgradering af scope.
- S256-udveksling af authorization code med RFC 8707 `resource` og udstederbaserede
  legitimationsoplysninger ved hjælp af den officielle SDK-klient. Fixturet simulerer brugersamtykke;
  dette er ikke en test af interaktiv browsergodkendelse eller login hos en rigtig provider.
- RFC 9207-kontroller før udveksling af koden, herunder en tilstedeværende `iss` uden
  annoncering og en manglende `iss` når understøttelse annonceres.
- Ny registrering efter valg af en anden godkendelsesserver.

Fixturet henter ikke en offentlig CIMD-URL og implementerer ikke en produktionsklar
godkendelsesserver. Offentlig HTTPS-hosting af dokumentet og din providers samtykke,
CIMD-validering, politik for refresh-tokens og dashboardkonfiguration skal stadig
verificeres manuelt.

### Inspector-integration

Angiv `INSPECTOR_CLI` som den absolutte sti til et installeret eller kildebygget Inspector
2.18.0 CLI-indgangspunkt, og kør derefter:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Dette starter isolerede loopback-tjenester, kører den faktiske Inspector med
`--transport http --protocol-era modern --connect-timeout 15000`, viser
værktøjerne, kalder begge værktøjer med et verificeret test-JWT og lukker det hele ned.
Den bruger ikke din gemte OAuth-tilstand.

## Konfigurer godkendelsesserveren

De præcise navne på indstillingerne varierer fra provider til provider. Konfigurer disse funktioner:

1. Opret en API eller ressourceserver, hvis identifikator præcist svarer til din MCP
   URL, inklusive `/mcp`, for eksempel `http://127.0.0.1:3001/mcp`.
2. Brug RS256-adgangstokens, og inkludér et `client_id` eller `azp` claim.
3. Tilføj `tool:greet` tilladelsen eller scopet.
4. Aktivér Authorization Code Flow med S256 PKCE for offentlige native-klienter.
5. Aktivér Client ID Metadata Documents.
6. Aktivér Dynamic Client Registration kun til sammenligningen.
7. Sørg for, at godkendelsesserverens metadata annoncerer:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` når DCR er aktiveret
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` når svar
     omfatter RFC 9207 `iss`

### Auth0-eksempel

For Auth0 skal du aktivere Client ID Metadata Document Registration, OIDC Dynamic
Application Registration og kompatibilitet med Resource Parameter. Opret en API,
hvis identifikator er den præcise MCP-URL, og tilføj `tool:greet` tilladelsen.
Giv testbrugeren og tredjepartsklienter tilladelse til at anmode om denne tilladelse.

Providerdashboards og tilgængelige funktioner ændrer sig over tid. Se
providerens dokumentation, før du bruger disse indstillinger uden for dette lab.

## Konfigurer eksemplet

Opret `.env` ud fra eksemplet:

```powershell
Copy-Item .env.example .env
```

I bash-kompatible shells:

```bash
cp .env.example .env
```

Angiv disse værdier:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Vigtige detaljer:

- `AUTHORIZATION_SERVER_ISSUER` skal præcist svare til `issuer` i de opdagede
  godkendelsesservermetadata, inklusive eventuel afsluttende skråstreg.
- `MCP_SERVER_URL` skal svare til adgangstokens målgruppe.
- `CLIENT_METADATA_URL` skal bruge HTTPS, indeholde en sti, der ikke er roden, og være den
  offentlige URL, der betjener metadataruten. Forespørgselsstrenge og fragmenter
  afvises, så ruten og `client_id` forbliver identiske.
- `OAUTH_REDIRECT_URIS` er en kommasepareret tilladelsesliste. Standardværdien er MCP
  Inspectors loopback-callback.
- `DCR_CLIENT_ID_PREFIX` er valgfri og providerspecifik. Lad den være tom, hvis
  din provider ikke har et pålideligt DCR-præfiks.

## Udgiv CIMD-dokumentet

Start en tunnel, der videresender dens offentlige HTTPS-origin til `127.0.0.1:3001`.
Angiv `CLIENT_METADATA_URL` til denne origin plus `/client-metadata.json`, og kør derefter:

```bash
npm run build
npm start
```

Kontrollér begge opdagelsesdokumenter:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Sundhedsendpointet returnerer `{"status":"ok"}`; metadataendpoints returnerer
JSON. Kontrollér `client_id` i klientmetadataene og ressourceidentifikatoren
i metadataene for den beskyttede ressource i forhold til dine konfigurerede URL'er.

Den `client_id` værdi, som den offentlige HTTPS-metadata-URL returnerer, skal være byte-for-byte
identisk med den URL. Godkendelsesserveren skal validere dokumentet og
dets redirect-URI, før den udsteder et token.

> [!NOTE]
> Eksemplet hoster klientdokumentet og MCP-ressourceserveren i én proces
> for at holde labbet enkelt. I produktion ejer og hoster MCP-klienten sit CIMD
> dokument uafhængigt af ressourceserveren.

## Sammenlign CIMD og DCR

Start MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Brug Streamable HTTP, og opret forbindelse til `http://127.0.0.1:3001/mcp`.
Brug Inspector 2.18.0 i **moderne** protokoltilstand; vælg ikke automatisk
tilbagefald til ældre versioner. Hvis registreringsdatabasen ikke har udgivet 2.18.0, skal du bruge
[den officielle udgivelseskilde](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
i stedet for at erstatte Inspector med en ældre version.

### CIMD (Foretrukken)

1. Indtast den offentlige `CLIENT_METADATA_URL` som OAuth Client ID.
2. Anmod om `tool:greet` plus eventuelle identitetsscopes, som din provider kræver.
3. Gennemfør login og giv samtykke.
4. Kald `registration-info`. Den rapporterer `mechanism: "cimd"`.
5. Kald `greet` med `{"name":"Ada"}`. Med `tool:greet`er tekstresultatet
   `Hello, Ada.` Uden dette scope udfordrer serveren i stedet anmodningen.

### DCR (Reserve for kompatibilitet)

1. Ryd Inspectors gemte OAuth-tilstand.
2. Lad OAuth Client ID være tomt, så Inspector kan bruge den annoncerede
   `registration_endpoint`.
3. Gennemfør login og giv samtykke.
4. Kald `registration-info`.
5. Hvis `DCR_CLIENT_ID_PREFIX` svarer til providerens genererede id'er,
   rapporterer værktøjet `mechanism: "dcr"`; ellers rapporterer det korrekt
   `opaque-client-id`.

Du kan også demonstrere registreringsanmodningen direkte:

```bash
npm run build
npm run register:dcr
```

Hjælpeprogrammet udskriver det returnerede klient-id, men aldrig en klienthemmelighed.
Behandl alle returnerede hemmeligheder som følsomme oplysninger, og opbevar dem i et egnet hemmelighedslager.

## Fejlfinding

- **Manglende miljøvariabel:** Kontrollér `.env` i forhold til `.env.example` og genstart serveren. Del ikke tokens eller hemmeligheder, når du beder om hjælp.
  Uoverensstemmelse mellem udsteder eller målgruppe
- **Sammenlign den konfigurerede udsteder nøjagtigt,:** inklusive den afsluttende skråstreg, med providerens metadata. Tokenets målgruppe
  skal svare til
  , inklusive `MCP_SERVER_URL`Utilstrækkeligt scope `/mcp`.
- **Anmod om:** fra provideren, og få et `tool:greet` nyt token, før du kalder
  CIMD hentes ikke `greet`.
- **Kontrollér, at den offentlige HTTPS-metadata-URL er:** tilgængelig for provideren og præcist svarer til dens returnerede
  Understøttelse og samtykkeindstillinger varierer fra provider til provider. `client_id`.
  Inspector-pakken er ikke tilgængelig
- **Brug den officielle kildeudgivelse, der er linket til:** ovenfor; den lokale testpakke kræver ikke Inspector.
  Stop serveren med Ctrl+C, og stop udviklingstunnelen, når du er færdig.

Værktøjer

## Værktøj

| Påkrævet scope | Formål | Verificeret klient |
| --- | --- | --- |
| `registration-info` | Rapportér klient-id'ets type | Demonstrér godkendelse pr. værktøj |
| `greet` | `tool:greet` | Sikkerhedsnoter |

## Validér JWT-signaturer via godkendelsesserverens JWKS-endpoint.

- Kræv præcise match for udsteder og målgruppe.
- Kræv claims for udløb og klient-id.
- Acceptér aldrig et token udstedt til en anden ressource.
- Videregiv aldrig MCP-tokenet til et downstream-API.
- Bind DCR-legitimationsoplysninger til den udsteder, der oprettede dem.
- Indekser tokens og registreringer efter udsteder; registrér igen, når du skifter
- godkendelsesserver. Før udveksling af en kode skal enhver tilstedeværende
  sammenlignes nøjagtigt med den udsteder, der blev registreret før omdirigering, også selvom den ikke var
  `iss` annonceret. Afvis en manglende
  når metadata annoncerer understøttelse. `iss` Når metadata annoncerer understøttelse, skal en manglende værdi afvises.
- Validér CIMD-redirect-URI'er med eksakt matchning.
- Anvend SSRF-kontroller, når en autorisationsserver henter CIMD-URL'er.
- Håndhæv politik for løste adresser og omdirigeringer for OAuth/CIMD-hentninger med begrænsede
  svarstørrelser/timeouter og begrænset udgående netværkstrafik. Dette lokale laboratorium kontrollerer
  konfigurerede endpoint-skemaer og issuer-identitet, ikke en generel SSRF-
  politik for vilkårlige offentlige metadata.
- Brug HTTPS til autorisations- og metadataendpoints uden for loopback-
  udvikling.
- Udled ikke DCR fra et uigennemsigtigt klient-id, medmindre udbyderen dokumenterer en
  pålidelig identifikatorkonvention.

## Aktuel wire-adfærd

Hver anmodning indeholder den reserverede protokolversion, klientoplysninger og funktioner
i `_meta`. HTTP kræver desuden `MCP-Protocol-Version`, `Mcp-Method`,
og `Mcp-Name` for `tools/call`. SDK'et leverer og validerer disse felter.
Brug `server/discover`, ikke `initialize`; GET og DELETE returnerer `405`.
Serveren validerer `Host` og en eventuel `Origin`, verificerer hver JWT og
udfordrer `greet` med `403 insufficient_scope` før kaldet, når det er nødvendigt.
`registration-info` fungerer stadig med et verificeret token, der mangler `tool:greet`.

SDK'et udsender `resultType: "complete"` og angiver som standard cachelagring for opdagelses-//liste
resultater til `ttlMs: 0`, `cacheScope: "private"`. Dette eksempel annoncerer kun værktøjer
ingen ressourcer, prompts, abonnementer eller MRTR-interaktioner er implementeret.
Se vejledningen om eksplicitte tilstandshåndtag, filsystemisolering og logføring pr. anmodning
for MRTR i [modultjeklisten](../../README.md#secure-the-current-request-model).

### Ældre noter

[Roots, Sampling, Logging og DCR er forældede, ikke fjernet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Den valgfrie DCR-hjælper sammenligner registreringsmekanismer; den aktiverer ikke
betjening af den ældre MCP-protokol. Foretræk CIMD eller forhåndsregistrering for nye klienter.

## Referencer

- [MCP-autoriseringsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-klientregistrering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP's bedste praksis for sikkerhed](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2-vejledning om autorisation](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Udkast til OAuth Client ID Metadata Document](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Anerkendelse

Den sideordnede undervisningstilgang var inspireret af
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Denne
prøve er en original, udbyderneutral implementering, der er bygget med det officielle
MCP TypeScript SDK v2 til dette undervisningsforløb.

## Det har du lært

Den lokale server validerer tokens ved hver anmodning og kræver `tool:greet`
for `greet`. CIMD og DCR er måder at identificere eller registrere en klient på; ingen af dem
erstatter tokenvalidering eller autorisation udført af ressourceserveren.

## Fortsæt din rejse

**Forrige:** [Sikkerhedslektion](../../README.md) og
[OAuth-lektion](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Næste:** [Microsoft Entra-sikkerhed](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Eksempel på CIMD-autorisasjon

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Valgfritt avansert labarbeid. Beregnet tid:** 60–120 minutter, utenom oppsett,
nedlastinger, leverandørkonfigurasjon og klargjøring av skytjenester. Fullfør
[sikkerhetsleksjonen](../../README.md), [enkel autentisering](../../../03-GettingStarted/11-simple-auth/README.md),
og [OAuth-leksjonen](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) først.
Denne labøvelsen krever en kompatibel ekstern autorisasjonsleverandør og et offentlig
HTTPS-endepunkt; de lokale testene gjør ikke det.
De [avanserte begrepene](../../README.md#terms-for-the-advanced-references)
definerer JWT, PKCE og relaterte autorisasjonsbegreper.

Dette TypeScript-eksemplet sammenligner to måter en OAuth-klient kan skaffe seg en identitet
før den får tilgang til en beskyttet MCP-server:

- **Client ID Metadata Documents (CIMD)** bruker en stabil HTTPS-URL som
  `client_id`. Dette er den foretrukne mekanismen for klienter og autorisasjons
  servere som ikke har noen eksisterende relasjon.
- **Dynamic Client Registration (DCR)** ber autorisasjonsserveren om å utstede
  en ugjennomsiktig klient-ID under kjøring. MCP `2026-07-28` beholder DCR bare for bakover
  kompatibilitet.

Eksemplet bruker det stabile MCP TypeScript SDK v2 og den tilstandsløse
MCP `2026-07-28` forespørselsmodellen. Det er utformet for en ekstern OAuth 2.1/OpenID
Connect-autorisasjonsserver, for eksempel Auth0. MCP-serveren er en ressurs
server: den validerer tilgangstokener, men autentiserer ikke brukere eller utsteder
tokener.

**Mål:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript-server/klient/core **2.4.0**, Node-adapter **2.1.2**, og Express
adapter **2.0.2**. Serveren avviser eldre trafikk; testklientene låser
revisjonen i stedet for å aktivere automatisk reservefunksjon for eldre versjoner. Følg
[autorisasjonskravene](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og [sikkerhetens beste praksis](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Læringsmål

Når du har fullført dette eksemplet, vil du kunne:

- Forklare hvorfor CIMD foretrekkes fremfor DCR for nye MCP-klienter.
- Publisere et gyldig CIMD-dokument for en offentlig innebygd klient.
- Konfigurere en MCP-ressursserver for OAuth-oppdagelse og JWT-validering.
- Teste CIMD og DCR med samme MCP-server og autorisasjonsserver.
- Kreve et OAuth-omfang i et MCP-verktøy.
- Identifisere hvilke ansvarsområder som tilhører klienten, ressursserveren og
  autorisasjonsserveren.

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

Autorisasjonsserveren velger og validerer registreringsmekanismen.
MCP-serveren ser bare den resulterende verifiserte `client_id` claimen. En HTTPS-URL
med en bane har CIMD-identifikatorens format; den beviser ikke at leverandøren
validerte et metadata-dokument. En ugjennomsiktig ID er ikke nok til å bevise DCR, fordi en
forhåndsregistrert klient også kan bruke en ugjennomsiktig ID; den valgfrie
`DCR_CLIENT_ID_PREFIX` innstillingen gir et leverandørspesifikt demonstrasjonshint.

## Prioritering av registrering

MCP-klienter som støtter alle mekanismene, bør bruke denne rekkefølgen:

1. Bruk forhåndsregistrert klientinformasjon når den allerede er tilgjengelig.
2. Bruk CIMD når autorisasjonsserveren annonserer
   `client_id_metadata_document_supported: true`.
3. Bruk DCR bare som reserve når serveren annonserer en
   `registration_endpoint`.
4. Be brukeren om forhåndsregistrert klientinformasjon når ingen av alternativene ovenfor er
   tilgjengelige.

## Prosjektstruktur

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

## Forutsetninger

- Node.js **26.14.0 LTS** eller nyere. Skriptene bruker `--env-file` og `--import`.
- En OAuth 2.1-/OpenID Connect-autorisasjonsserver som støtter:
  - Autorisasjonskodeflyt med S256 PKCE.
  - OAuth Protected Resource Metadata og Resource Indicators.
  - JWT-tilgangstokener og et JWKS-endepunkt.
  - CIMD, samt DCR hvis du vil sammenligne den eldre reservefunksjonen.
- MCP Inspector **2.18.0** eller en annen uttrykkelig moderne MCP `2026-07-28` klient.
- En offentlig HTTPS-URL for CIMD-dokumentet. En utviklingstunnel egner seg
  for labøvelsen; bruk et stabilt domene i produksjon.

## Installer og test

Gå til eksempelkatalogen fra roten av repositoriet:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

I PowerShell bruker du `cd 02-Security\samples\cimd-dcr-auth` i stedet. Kjør deretter:

```bash
npm ci
npm run build
npm test
```

Testene bruker midlertidige lokale signeringsnøkler, en loopback-testutsteder og det
samme HTTP-programmet og den samme JWT-verifikatoren som brukes av `npm start`. De trenger ikke en
konto hos en autorisasjonsserver. En vellykket kjøring avsluttes uten mislykkede tester.
Testene dekker:

- CIMD-dokumentets format og URL-begrensninger.
- Korrekt klassifisering av URL-er og ugjennomsiktige klient-ID-er.
- Håndtering av DCR-forespørsel og -svar.
- Avvisning av usikre DCR-endepunkter som ikke er loopback.
- Validering av JWT-signatur, utsteder, målgruppe, utløp, klient-ID og omfang.
- Oppdagelse og begge verktøyene over ekte HTTP, uten håndtrykk- eller øktheadere.
- `resultType`, private hurtigbufferhint, obligatoriske HTTP-headere og `-32022` feil.
- Vert/Origin-kontroller, Bearer-parsing, tokenavvisning og HTTP- `403` opptrapping av omfang.
- Utveksling av autorisasjonskode med S256 i henhold til RFC 8707 `resource` og legitimasjon knyttet til utsteder
  ved hjelp av den offisielle SDK-klienten. Testoppsettet simulerer brukersamtykke;
  dette er ikke en interaktiv nettleser- eller innloggingstest hos en ekte leverandør.
- Kontroller i henhold til RFC 9207 før kodeutveksling, inkludert at en `iss` mangler
  annonsering og at en `iss` mangler når støtte er annonsert.
- Ny registrering etter valg av en annen autorisasjonsserver.

Testoppsettet henter ikke en offentlig CIMD-URL og implementerer ikke en autorisasjonsserver for produksjon. Offentlig HTTPS-hosting av dokumentet og leverandørens samtykke,
CIMD-validering, policy for oppdateringstokener og konfigurasjon av kontrollpanelet må fortsatt
verifiseres manuelt.
manuelt.

### Inspector-integrasjon

Angi `INSPECTOR_CLI` til den absolutte banen til et installert eller kildekodebygd Inspector-
CLI-startpunkt for versjon 2.18.0, og kjør deretter:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Dette starter isolerte loopback-tjenester, kjører den faktiske Inspector med
`--transport http --protocol-era modern --connect-timeout 15000`, viser
verktøyene, kaller begge verktøyene med et verifisert test-JWT og avslutter alt.
Den bruker ikke den lagrede OAuth-tilstanden din.

## Konfigurer autorisasjonsserveren

De nøyaktige navnene på kontrollene varierer mellom leverandører. Konfigurer disse funksjonene:

1. Opprett en API- eller ressursserver der identifikatoren samsvarer nøyaktig med MCP-
   URL-en, inkludert `/mcp`, for eksempel `http://127.0.0.1:3001/mcp`.
2. Bruk RS256-tilgangstokener og inkluder en `client_id` eller `azp` claim.
3. Legg til `tool:greet` tillatelsen eller omfanget.
4. Aktiver autorisasjonskodeflyt med S256 PKCE for offentlige innebygde klienter.
5. Aktiver Client ID Metadata Documents.
6. Aktiver Dynamic Client Registration kun for sammenligningen.
7. Sørg for at autorisasjonsserverens metadata annonserer:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` når DCR er aktivert
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` når svar
     inkluderer RFC 9207 `iss`

### Auth0-eksempel

For Auth0 aktiverer du Client ID Metadata Document Registration, OIDC Dynamic
Application Registration og kompatibilitet med Resource Parameter. Opprett en API
der identifikatoren er den nøyaktige MCP-URL-en, og legg til `tool:greet` tillatelsen.
Gi testbrukeren og tredjepartsklienter tillatelse til å be om denne tillatelsen.

Leverandørens kontrollpaneler og tilgjengelige funksjoner endres over tid. Sjekk
leverandørens dokumentasjon før du bruker disse innstillingene utenfor denne labøvelsen.

## Konfigurer eksemplet

Opprett `.env` fra eksemplet:

```powershell
Copy-Item .env.example .env
```

I skall som er kompatible med bash:

```bash
cp .env.example .env
```

Angi disse verdiene:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Viktige detaljer:

- `AUTHORIZATION_SERVER_ISSUER` må samsvare nøyaktig med `issuer` i de oppdagede
  autorisasjonsservermetadataene, inkludert eventuell avsluttende skråstrek.
- `MCP_SERVER_URL` må samsvare med målgruppen for tilgangstokenet.
- `CLIENT_METADATA_URL` må bruke HTTPS, inneholde en bane som ikke er roten, og være den
  offentlige URL-en som viser metadataruten. Spørringsstrenger og fragmenter
  avvises, slik at ruten og `client_id` forblir identiske.
- `OAUTH_REDIRECT_URIS` er en kommaseparert tillatelsesliste. Standardverdien er MCP-
  Inspectorens loopback-tilbakeringingsadresse.
- `DCR_CLIENT_ID_PREFIX` er valgfri og leverandørspesifikk. La den stå tom hvis
  leverandøren ikke har et pålitelig DCR-prefiks.

## Publiser CIMD-dokumentet

Start en tunnel som videresender den offentlige HTTPS-opprinnelsen til `127.0.0.1:3001`.
Angi `CLIENT_METADATA_URL` til denne opprinnelsen pluss `/client-metadata.json`, og kjør deretter:

```bash
npm run build
npm start
```

Kontroller begge oppdagelsesdokumentene:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Helsetilstandsendepunktet returnerer `{"status":"ok"}`; metadataendepunktene returnerer
JSON. Kontroller `client_id` i klientmetadataene og ressursidentifikatoren
i metadataene for den beskyttede ressursen mot de konfigurerte URL-ene.

Verdien `client_id` som returneres av den offentlige HTTPS-metadata-URL-en, må være byte for byte
identisk med denne URL-en. Autorisasjonsserveren må validere dokumentet og
omdirigerings-URI-en før et token utstedes.

> [!NOTE]
> Eksemplet serverer klientdokumentet og MCP-ressursserveren i én prosess
> for å holde labøvelsen enkel. I produksjon eier og serverer MCP-klienten sitt CIMD-
> dokument uavhengig av ressursserveren.

## Sammenlign CIMD og DCR

Start MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Bruk Streamable HTTP og koble til `http://127.0.0.1:3001/mcp`.
Bruk Inspector 2.18.0 i **moderne** protokollmodus; ikke velg automatisk
reservefunksjon for eldre versjoner. Hvis registeret ikke har publisert 2.18.0, bruker du den
[offisielle utgivelseskilden](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
i stedet for å bruke en eldre Inspector.

### CIMD (Foretrukket)

1. Skriv inn den offentlige `CLIENT_METADATA_URL` som OAuth Client ID.
2. Be om `tool:greet` pluss eventuelle identitetsomfang som leverandøren krever.
3. Fullfør innlogging og samtykke.
4. Kall `registration-info`. Den rapporterer `mechanism: "cimd"`.
5. Kall `greet` med `{"name":"Ada"}`. Med `tool:greet`, er tekstresultatet
   `Hello, Ada.` Uten dette omfanget utfordrer serveren forespørselen i stedet.

### DCR (Reserve for kompatibilitet)

1. Tøm Inspectors lagrede OAuth-tilstand.
2. La OAuth Client ID stå tom, slik at Inspector kan bruke den annonserte
   `registration_endpoint`.
3. Fullfør innlogging og samtykke.
4. Kall `registration-info`.
5. Hvis `DCR_CLIENT_ID_PREFIX` samsvarer med leverandørens genererte ID-er,
   rapporterer verktøyet `mechanism: "dcr"`; ellers rapporterer det korrekt
   `opaque-client-id`.

Du kan også demonstrere registreringsforespørselen direkte:

```bash
npm run build
npm run register:dcr
```

Hjelpeprogrammet skriver ut den returnerte klient-ID-en, men skriver aldri ut en klienthemmelighet.
Behandle eventuelle returnerte hemmeligheter som sensitive, og lagre dem i et egnet hemmelighetslager.

## Feilsøking

- **Manglende miljøvariabel:** Kontroller `.env` mot `.env.example` og
  start serveren på nytt. Ikke del tokener eller hemmeligheter når du ber om hjelp.
- **Uoverensstemmelse i utsteder eller målgruppe:** Sammenlign den konfigurerte utstederen nøyaktig,
  inkludert den avsluttende skråstreken, med leverandørmetadataene. Tokenets målgruppe
  må samsvare med `MCP_SERVER_URL`, inkludert `/mcp`.
- **Utilstrekkelig omfang:** Be om `tool:greet` fra leverandøren, og skaff et
  nytt token før du kaller `greet`.
- **CIMD hentes ikke:** Kontroller at den offentlige HTTPS-metadata-URL-en er
  tilgjengelig for leverandøren og samsvarer nøyaktig med verdien den returnerer `client_id`.
  Støtte og samtykkeinnstillinger varierer mellom leverandører.
- **Inspector-pakken er ikke tilgjengelig:** Bruk den offisielle kildekodeutgivelsen som lenkes til
  ovenfor; den lokale testserien krever ikke Inspector.

Stopp serveren med Ctrl+C, og stopp utviklingstunnelen når du er ferdig.

## Verktøy

| Verktøy | Påkrevd omfang | Formål |
| --- | --- | --- |
| `registration-info` | Verifisert klient | Rapporter klient-ID-typen |
| `greet` | `tool:greet` | Demonstrer autorisasjon per verktøy |

## Sikkerhetsmerknader

- Valider JWT-signaturer via autorisasjonsserverens JWKS-endepunkt.
- Krev nøyaktig samsvar mellom utsteder og målgruppe.
- Krev utløps- og klient-ID-claims.
- Godta aldri et token som er utstedt for en annen ressurs.
- Send aldri MCP-tokenet videre til et nedstrøms-API.
- Knytt DCR-legitimasjon til utstederen som opprettet den.
- Nøkkelsett tokener og registreringer etter utsteder; registrer på nytt når du bytter
  autorisasjonsserver. Før du utveksler en kode, sammenligner du eventuell tilstedeværende
  `iss` nøyaktig med utstederen som ble registrert før omdirigeringen, selv om den ikke var
  annonsert. Avvis en manglende `iss` når metadataene annonserer støtte.
- Valider CIMD-videreadresserings-URI-er med eksakt samsvar.
- Bruk SSRF-kontroller når en autorisasjonsserver henter CIMD-URL-er.
- Håndhev policy for oppløste adresser og omadresseringer for OAuth/CIMD-hentinger, med begrensede
  svarstørrelser/tidsavbrudd og begrenset utgående nettverkstrafikk. Dette lokale laboratoriet kontrollerer
  konfigurerte endepunktskjemaer og utstederidentitet, ikke en generell SSRF-
  policy for vilkårlige offentlige metadata.
- Bruk HTTPS for autorisasjons- og metadataendepunkter utenfor loopback-
  utviklingsmiljøer.
- Ikke utled DCR fra en ugjennomsiktig klient-ID med mindre leverandøren dokumenterer en
  pålitelig identifikatorkonvensjon.

## Gjeldende wire-atferd

Hver forespørsel inneholder den reserverte protokollversjonen, klientinformasjon og funksjoner
i `_meta`. HTTP krever i tillegg `MCP-Protocol-Version`, `Mcp-Method`,
og `Mcp-Name` for `tools/call`. SDK-et angir og validerer disse feltene.
Bruk `server/discover`, ikke `initialize`; GET og DELETE returnerer `405`.
Serveren validerer `Host` og en eventuell `Origin`, verifiserer hver JWT og
utfordrer `greet` med `403 insufficient_scope` før kall ved behov.
`registration-info` fungerer fortsatt med et verifisert token som mangler `tool:greet`.

SDK-et sender ut `resultType: "complete"` og angir som standard at mellomlagringsbare oppdagelses/liste
resultater skal `ttlMs: 0`, `cacheScope: "private"`. Dette eksemplet annonserer bare verktøy
: det er ikke implementert ressurser, prompter, abonnementer eller MRTR-interaksjoner.
For veiledning om MRTR, eksplisitte tilstandshåndtak, filsystemisolering og logging per forespørsel, se
modulsjekklisten [sjekklisten for modulen](../../README.md#secure-the-current-request-model).

### Eldre merknader

[Roots, Sampling, Logging og DCR er avviklet, men ikke fjernet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Den valgfrie DCR-hjelperen sammenligner registreringsmekanismer; den aktiverer ikke
servering av eldre MCP-protokoller. Foretrekk CIMD eller forhåndsregistrering for nye klienter.

## Referanser

- [MCP-autorisasjonsspesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-klientregistrering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCPs anbefalte sikkerhetspraksis](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2-veiledning for autorisasjon](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Dynamisk OAuth-klientregistrering (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Utkast til OAuth Client ID Metadata Document](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Anerkjennelse

Den parallelle undervisningstilnærmingen var inspirert av
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Denne
eksempelløsningen er en original, leverandøruavhengig implementering bygget med den offisielle
MCP TypeScript SDK v2 for dette pensumet.

## Dette har du lært

Den lokale serveren validerer tokener for hver forespørsel og krever `tool:greet`
for `greet`. CIMD og DCR er måter å identifisere eller registrere en klient på; ingen av dem
erstatter tokenvalidering eller autorisasjon utført av ressursserveren.

## Fortsett reisen

**Forrige:** [sikkerhetsleksjon](../../README.md) og
[OAuth-leksjon](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Neste:** [Microsoft Entra-sikkerhet](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
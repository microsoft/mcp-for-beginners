# Voorbeeld van CIMD-autorisatie

Deze les is gericht op [MCP-specificatie 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Optioneel geavanceerd lab. Geschatte tijd:** 60–120 minuten, exclusief installatie,
downloads, providerconfiguratie en cloudprovisioning. Voltooi de
[beveiligingsles](../../README.md), [eenvoudige authenticatie](../../../03-GettingStarted/11-simple-auth/README.md),
en [OAuth-les](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) eerst.
Voor dit lab zijn een compatibele externe autorisatieprovider en een openbaar
HTTPS-eindpunt vereist; voor de lokale tests geldt dat niet.
De [geavanceerde termen](../../README.md#terms-for-the-advanced-references)
definiëren JWT, PKCE en verwante autorisatieconcepten.

Deze TypeScript-voorbeeld vergelijkt twee manieren waarop een OAuth-client een identiteit kan verkrijgen
voordat deze toegang krijgt tot een beveiligde MCP-server:

- **Client ID Metadata Documents (CIMD)** gebruiken een stabiele HTTPS-URL als
  `client_id`. Dit is de voorkeursmethode voor clients en autorisatieservers
  die geen vooraf bestaande relatie hebben.
- **Dynamic Client Registration (DCR)** vraagt de autorisatieserver om
  een ondoorzichtige client-ID tijdens runtime aan te maken. MCP `2026-07-28`
  behoudt DCR alleen voor achterwaartse compatibiliteit.

Het voorbeeld gebruikt de stabiele MCP TypeScript SDK v2 en het staatloze
MCP `2026-07-28` aanvraagmodel. Het is ontworpen voor een externe OAuth 2.1/OpenID
Connect-autorisatieserver zoals Auth0. De MCP-server is een resource
server: deze valideert toegangstokens, maar authenticeert geen gebruikers en geeft geen
tokens.

**Doel:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript-server/client/core **2.4.0**, Node-adapter **2.1.2**, en Express
adapter **2.0.2**. De server weigert legacyverkeer; testclients zetten de
revisie vast in plaats van automatische terugval op legacy in te schakelen. Volg de
[autorisatievereisten](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
en [best practices voor beveiliging](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Leerdoelen

Door dit voorbeeld te voltooien, kun je:

- Uitleggen waarom CIMD de voorkeur heeft boven DCR voor nieuwe MCP-clients.
- Een geldig CIMD-document publiceren voor een publieke native client.
- Een MCP resource server configureren voor OAuth discovery en JWT-validatie.
- CIMD en DCR uitproberen met dezelfde MCP-server en autorisatieserver.
- Een OAuth scope afdwingen binnen een MCP-tool.
- Identificeren welke verantwoordelijkheden bij de client, resource server en
  autorisatieserver horen.

## Architectuur

```mermaid
flowchart LR
    Client[MCP-inspecteur of client]
    CIMD[HTTPS-clientmetadata-document]
    AS[OAuth-autorisatieserver]
    MCP[MCP-bronserver]

    Client -->|CIMD: URL client_id| AS
    AS -->|ophalen en valideren| CIMD
    Client -->|DCR fallback: POST registratie_endpoint| AS
    AS -->|toegangstoken| Client
    Client -->|Bearer-token en MCP-verzoek| MCP
    MCP -->|vind sleutels en valideer token| AS
```

De autorisatieserver kiest en valideert het registratiemechanisme.
De MCP-server ziet alleen de resulterende geverifieerde `client_id` claim. Een HTTPS-URL
met een pad heeft de vorm van een CIMD-identifier; dit bewijst niet dat de provider
een metadatadocument heeft gevalideerd. Een ondoorzichtige ID is niet voldoende om DCR te bewijzen, omdat een
vooraf geregistreerde client ook een ondoorzichtige ID kan gebruiken; de optionele
`DCR_CLIENT_ID_PREFIX` instelling geeft een providerspecifieke demohint.

## Registratieprioriteit

MCP-clients die elk mechanisme ondersteunen, moeten deze volgorde aanhouden:

1. Gebruik voorregistreerde clientinformatie als die al beschikbaar is.
2. Gebruik CIMD wanneer de autorisatieserver `client_id_metadata_document_supported: true` adverteert.
3. Gebruik DCR alleen als fallback wanneer de server een `registration_endpoint` adverteert.
4. Vraag de gebruiker om voorregistreerde clientinformatie als geen van bovenstaande beschikbaar is.

## Projectindeling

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

## Vereisten

- Node.js **26.14.0 LTS** of nieuwer. De scripts gebruiken `--env-file` en `--import`.
- Een OAuth 2.1/OpenID Connect-autorisatieserver die het volgende ondersteunt:
  - Authorization Code Flow met S256 PKCE.
  - OAuth Protected Resource Metadata en Resource Indicators.
  - JWT-toegangstokens en een JWKS-eindpunt.
  - CIMD, plus DCR als je de verouderde terugvaloptie wilt vergelijken.
- MCP Inspector **2.18.0** of een andere expliciet moderne MCP `2026-07-28` client.
- Een openbare HTTPS-URL voor het CIMD-document. Een ontwikkeltunnel is geschikt
  voor het lab; gebruik in productie een stabiel domein.

## Installatie en testen

Ga vanuit de hoofdmap van de repository naar de voorbeeldmap:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Gebruik in PowerShell `cd 02-Security\samples\cimd-dcr-auth` in plaats daarvan. Voer vervolgens uit:

```bash
npm ci
npm run build
npm test
```

De tests gebruiken tijdelijke lokale ondertekeningssleutels, een loopback-testuitgever en de
zelfde HTTP-applicatie en JWT-verifier die ook worden gebruikt door `npm start`. Ze hebben geen
account bij een autorisatieserver nodig. Een geslaagde uitvoering eindigt zonder mislukte tests.
De tests omvatten:

- Vorm van CIMD-documenten en URL-beperkingen.
- Eerlijke classificatie van URL's en ondoorzichtige client-ID's.
- Afhandeling van DCR-verzoeken en -antwoorden.
- Afwijzing van onveilige DCR-eindpunten buiten de loopback-interface.
- Validatie van JWT-handtekening, issuer, audience, vervaldatum, client-ID en scope.
- Discovery en beide tools via echte HTTP, zonder handshake- of sessieheaders.
- `resultType`, private cache-instructies, vereiste HTTP-headers en `-32022` fouten.
- Host//Origin-controles, Bearer-parsing, tokenafwijzing en HTTP `403` scope-escalatie.
- S256-uitwisseling van autorisatiecodes met RFC 8707 `resource` en op de issuer gebaseerde
  referenties met de officiële SDK-client. De testfixture simuleert toestemming van de gebruiker;
  dit is geen test van aanmelding via een interactieve browser of bij een echte provider.
- RFC 9207-controles vóór de code-uitwisseling, waaronder een aanwezige `iss` zonder
  aankondiging en een ontbrekende `iss` wanneer ondersteuning wordt aangekondigd.
- Nieuwe registratie nadat een andere autorisatieserver is geselecteerd.

De fixture haalt geen openbare CIMD-URL op en implementeert geen productie-
autorisatieserver. Openbare HTTPS-documenthosting en de toestemming van uw provider,
CIMD-validatie, het beleid voor refresh-tokens en de dashboardconfiguratie moeten nog
handmatig worden gecontroleerd.

### Integratie van Inspector

Stel `INSPECTOR_CLI` in op het absolute pad van een geïnstalleerde of vanuit broncode gebouwde Inspector
CLI-entrypoint van versie 2.18.0 en voer vervolgens uit:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Dit start geïsoleerde loopbackservices, voert de daadwerkelijke Inspector uit met
`--transport http --protocol-era modern --connect-timeout 15000`, somt de
tools op, roept beide tools aan met een geverifieerde test-JWT en sluit alles af.
Het gebruikt je opgeslagen OAuth-status niet.

## Configureer de Autorisatieserver

De exacte controletitels variëren per provider. Configureer deze mogelijkheden:

1. Maak een API- of resourceserver waarvan de identifier exact overeenkomt met je MCP
   URL, inclusief `/mcp`, bijvoorbeeld `http://127.0.0.1:3001/mcp`.
2. Gebruik RS256-toegangstokens en neem een `client_id` of `azp` claim op.
3. Voeg de `tool:greet` machtiging of scope toe.
4. Schakel de autorisatiecodestroom met S256 PKCE in voor openbare native clients.
5. Schakel Client ID Metadata Documents in.
6. Schakel alleen ter vergelijking Dynamic Client Registration in.
7. Zorg ervoor dat de metadata van de autorisatieserver het volgende vermeldt:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` wanneer DCR is ingeschakeld
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` wanneer antwoorden
     RFC 9207 bevatten `iss`

### Auth0 Voorbeeld

Voor Auth0, schakel Client ID Metadata Document Registratie, OIDC Dynamic
Application Registration, en Resource Parameter compatibiliteit in. Maak een API
aan waarvan de identifier exact de MCP URL is en voeg de `tool:greet` toestemming toe.
Sta toe dat de testgebruiker en derde partij clients die toestemming kunnen aanvragen.

Providerdashboards en functiebeschikbaarheid veranderen in de loop van de tijd. Controleer de
providerdocumentatie voordat je deze instellingen buiten dit lab gebruikt.

## Configureer het Voorbeeld

Maak `.env` aan op basis van het voorbeeld:

```powershell
Copy-Item .env.example .env
```

In bash-compatibele shells:

```bash
cp .env.example .env
```

Stel deze waarden in:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Belangrijke details:

- `AUTHORIZATION_SERVER_ISSUER` moet exact overeenkomen met `issuer` in de ontdekte
  autorisatieservermetadata, inclusief eventuele afsluitende slash.
- `MCP_SERVER_URL` moet overeenkomen met de audience van het access token.
- `CLIENT_METADATA_URL` moet HTTPS gebruiken, een niet-root pad bevatten, en de
  publieke URL zijn die de metadata route serveert. Query strings en fragments worden
  afgewezen zodat de route en `client_id` identiek blijven.
- `OAUTH_REDIRECT_URIS` is een door komma's gescheiden allowlist. Standaard is het de MCP
  Inspector loopback callback.
- `DCR_CLIENT_ID_PREFIX` is optioneel en providerspecifiek. Laat leeg wanneer
  je provider geen betrouwbare DCR-prefix heeft.

## Publiceer het CIMD Document

Start een tunnel die zijn publieke HTTPS-origin doorstuurt naar `127.0.0.1:3001`.
Stel `CLIENT_METADATA_URL` in op die origin plus `/client-metadata.json`, en voer dan uit:

```bash
npm run build
npm start
```

Verifieer beide discovery-documenten:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Het health-endpoint retourneert `{"status":"ok"}`; de metadata-eindpunten retourneren
JSON. Controleer de `client_id` in de clientmetadata en de resource-identificatie
in de metadata van de beveiligde resource met uw geconfigureerde URL's.

De `client_id` die door de publieke HTTPS metadata URL wordt teruggegeven, moet byte-for-byte
identiek zijn aan die URL. De autorisatieserver moet het document en
de redirect URI valideren voordat een token wordt uitgegeven.

> [!NOTE]
> Het voorbeeld host het clientdocument en de MCP resource server in één proces
> om het lab klein te houden. In productie bezit en host de MCP client zijn CIMD
> document onafhankelijk van de resource server.

## Vergelijk CIMD en DCR

Start MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Gebruik Streamable HTTP en maak verbinding met `http://127.0.0.1:3001/mcp`.
Gebruik Inspector 2.18.0 in **moderne** protocolmodus; selecteer niet automatisch de
terugvaloptie voor oudere versies. Als het register 2.18.0 nog niet heeft gepubliceerd, gebruik dan de
[officiële releasebron](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
in plaats van een oudere Inspector te gebruiken.

### CIMD (Voorkeur)

1. Voer de openbare `CLIENT_METADATA_URL` in als de OAuth-client-ID.
2. Vraag `tool:greet` plus eventuele identiteitsbereiken die je provider vereist.
3. Rond het aanmelden en de toestemming af.
4. Roep `registration-info`. Dit rapporteert `mechanism: "cimd"`.
5. Roep `greet` met `{"name":"Ada"}`. Met `tool:greet`is het tekstresultaat
   `Hello, Ada.` Zonder die scope stuurt de server in plaats daarvan een challenge voor het verzoek terug.

### DCR (Compatibiliteitsfallback)

1. Maak de opgeslagen OAuth-status van Inspector leeg.
2. Laat OAuth Client ID leeg zodat Inspector mogelijk de geadverteerde
   `registration_endpoint` gebruikt.
3. Rond inloggen en toestemming af.
4. Roep `registration-info` aan.
5. Als `DCR_CLIENT_ID_PREFIX` overeenkomt met door de provider gegenereerde ID's, rapporteert het gereedschap
   `mechanism: "dcr"`; anders rapporteert het correct
   `opaque-client-id`.

Je kunt ook direct de registratieaanvraag demonstreren:

```bash
npm run build
npm run register:dcr
```

De helper print de teruggegeven client ID, maar print nooit een client secret.
Behandel elke teruggegeven secret als vertrouwelijk en sla deze op in een geschikte geheime opslag.

## Probleemoplossing

- **Omgevingsvariabele ontbreekt:** Controleer `.env` aan de hand van `.env.example` en
  en start de server opnieuw. Deel geen tokens of geheimen wanneer je om hulp vraagt.
- **Uitgever- of doelgroepsmismatch:** Vergelijk de geconfigureerde uitgever exact,
  inclusief de afsluitende schuine streep, met de providermetadata. De tokendoelgroep
  moet overeenkomen met `MCP_SERVER_URL`, inclusief `/mcp`.
- **Onvoldoende scope:** Vraag `tool:greet` op bij de provider en verkrijg een
  nieuw token voordat je `greet`.
- **CIMD wordt niet opgehaald:** Controleer of de openbare HTTPS-metadata-URL
  bereikbaar is voor de provider en exact overeenkomt met de door de provider geretourneerde `client_id`.
  Ondersteuning en toestemmingsinstellingen van providers verschillen.
- **Inspector-pakket niet beschikbaar:** Gebruik de officiële bronrelease waarnaar wordt gelinkt
  hierboven; de lokale testsuite heeft Inspector niet nodig.

Stop de server met Ctrl+C en beëindig de ontwikkeltunnel wanneer je klaar bent.

## Tools

| Tool | Vereiste scope | Doel |
| --- | --- | --- |
| `registration-info` | Geverifieerde client | Rapporteren van het client ID type |
| `greet` | `tool:greet` | Demonstreren van per-tool autorisatie |

## Beveiligingsnotities

- Valideer JWT-handtekeningen via het JWKS-eindpunt van de autorisatieserver.
- Vereis exacte overeenkomsten voor issuer en audience.
- Vereis claims voor verlooptijd en client-ID.
- Accepteer nooit een token dat voor een andere resource is uitgegeven.
- Geef het MCP-token nooit door aan een downstream-API.
- Houd DCR-inloggegevens gebonden aan de issuer die ze heeft aangemaakt.
- Gebruik de issuer als sleutel voor tokens en registraties; registreer opnieuw wanneer je van
  autorisatieserver verandert. Vergelijk vóór het uitwisselen van een code elke aanwezige
  `iss` exact met de issuer die vóór de omleiding is vastgelegd, zelfs als deze niet werd
  geadverteerd. Wijs een ontbrekende `iss` af wanneer metadata ondersteuning adverteert.
- Valideer CIMD-omleidings-URI's met exacte overeenkomsten.
- Pas SSRF-beveiligingen toe wanneer een autorisatieserver CIMD-URL's ophaalt.
- Handhaaf beleid voor opgeloste adressen en omleidingen voor OAuth-/CIMD-ophaalverzoeken, begrensde
  antwoordgroottes/time-outs en beperkte uitgaande netwerktoegang. Dit lokale lab controleert
  geconfigureerde eindpuntschema's en de identiteit van de issuer, niet een algemeen SSRF-
  beleid voor willekeurige openbare metadata.
- Gebruik HTTPS voor autorisatie- en metadata-eindpunten buiten loopback-
  ontwikkelomgevingen.
- Leid DCR niet af uit een ondoorzichtige client-ID, tenzij de provider een
  betrouwbare conventie voor identifiers documenteert.

## Huidig draadgedrag

Elk verzoek bevat de gereserveerde protocolversie, clientinformatie en mogelijkheden
in `_meta`. HTTP vereist daarnaast `MCP-Protocol-Version`, `Mcp-Method`,
en `Mcp-Name` voor `tools/call`. De SDK levert deze velden aan en valideert ze.
Gebruik `server/discover`, niet `initialize`; GET en DELETE retourneren `405`.
De server valideert `Host` en een aanwezige `Origin`, verifieert elke JWT en
daagt `greet` uit met `403 insufficient_scope` voordat de aanroep wordt uitgevoerd, indien nodig.
`registration-info` werkt nog steeds met een geverifieerd token zonder `tool:greet`.

De SDK genereert `resultType: "complete"` en stelt cachebare detectie/lijst
resultaten standaard in op `ttlMs: 0`, `cacheScope: "private"`. Dit voorbeeld biedt tools aan
uitsluitend: er zijn geen resources, prompts, abonnementen of MRTR-interacties geïmplementeerd.
Voor MRTR: expliciete statushandles, bestandssysteemisolatie en logging per aanvraag
richtlijnen, zie de [modulechecklist](../../README.md#secure-the-current-request-model).

### Oude notities

[Roots, Sampling, Logging en DCR zijn verouderd, niet verwijderd](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
De optionele DCR-helper vergelijkt registratiemechanismen; deze schakelt het aanbieden van
het verouderde MCP-protocol niet in. Geef voor nieuwe clients de voorkeur aan CIMD of voorafgaande registratie.

## Referenties

- [MCP authorisatiespecificatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP clientregistratie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP beste beveiligingspraktijken](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 autorisatiehandleiding](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document concept](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Erkenning

De side-by-side leermethode is geïnspireerd door
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Dit
voorbeeld is een originele, provider-neutrale implementatie gebouwd met de officiële
MCP TypeScript SDK v2 voor dit curriculum.

## Wat je hebt geleerd

De lokale server valideert tokens bij elk verzoek en vereist `tool:greet`
voor `greet`. CIMD en DCR zijn manieren om een client te identificeren of te registreren; geen van beide
vervangt tokenvalidatie of autorisatie door de resource-server.

## Vervolg je reis

**Vorige:** [Beveiligingsles](../../README.md) en
[OAuth-les](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Volgende:** [Beveiliging van Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
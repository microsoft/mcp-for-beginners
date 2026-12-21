# Exempel på CIMD-auktorisering

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Valfri avancerad laboration. Beräknad tid:** 60–120 minuter, exklusive installation,
nedladdningar, leverantörskonfiguration och molnprovisionering. Gå först igenom
[säkerhetslektionen](../../README.md), [enkel autentisering](../../../03-GettingStarted/11-simple-auth/README.md),
och [OAuth-lektionen](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) först.
Den här laborationen kräver en kompatibel extern auktoriseringsleverantör och en offentlig
HTTPS-slutpunkt; de lokala testerna gör det inte.
De [avancerade termerna](../../README.md#terms-for-the-advanced-references)
definierar JWT, PKCE och relaterade auktoriseringsbegrepp.

Det här TypeScript-exemplet jämför två sätt som en OAuth-klient kan använda för att få en identitet
innan åtkomst till en skyddad MCP-server:

- **Client ID Metadata Documents (CIMD)** använder en stabil HTTPS-URL som
  `client_id`. Det här är den föredragna mekanismen för klienter och auktoriserings
  servrar som inte har någon befintlig relation.
- **Dynamisk klientregistrering (DCR)** ber auktoriseringsservern att utfärda
  ett ogenomskinligt klient-ID vid körning. MCP `2026-07-28` behåller DCR enbart för bakåt
  kompatibilitet.

Exemplet använder den stabila MCP TypeScript SDK v2 och den tillståndslösa
MCP `2026-07-28` begärandemodellen. Det är utformat för en extern OAuth 2.1/OpenID
Connect-auktoriseringsserver, till exempel Auth0. MCP-servern är en resurs
server: den validerar åtkomsttoken men autentiserar inte användare och utfärdar inte
token.

**Målversioner:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript-server/klient/kärna **2.4.0**, Node-adapter **2.1.2**, och Express
adapter **2.0.2**. Servern avvisar äldre trafik; testklienterna låser fast
revisionen i stället för att aktivera automatisk återgång till äldre läge. Följ
[auktoriseringskraven](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
och [säkerhetsrekommendationerna](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Lärandemål

När du har slutfört det här exemplet kan du:

- Förklara varför CIMD föredras framför DCR för nya MCP-klienter.
- Publicera ett giltigt CIMD-dokument för en offentlig inbyggd klient.
- Konfigurera en MCP-resursserver för OAuth-identifiering och JWT-validering.
- Testa CIMD och DCR med samma MCP-server och auktoriseringsserver.
- Tillämpa ett OAuth-scope i ett MCP-verktyg.
- Identifiera vilket ansvar som tillhör klienten, resursservern och
  auktoriseringsservern.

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

Auktoriseringsservern väljer och validerar registreringsmekanismen.
MCP-servern ser endast det resulterande verifierade `client_id` anspråket. En HTTPS-URL
med en sökväg har CIMD-identifierarens format; det bevisar inte att leverantören
validerade ett metadatadokument. Ett ogenomskinligt ID räcker inte för att bevisa DCR eftersom en
förregistrerad klient också kan använda ett ogenomskinligt ID; den valfria
`DCR_CLIENT_ID_PREFIX` inställningen ger en leverantörsspecifik demohint.

## Registreringsprioritet

MCP-klienter som stöder alla mekanismer bör använda följande ordning:

1. Använd förregistrerad klientinformation om sådan redan finns tillgänglig.
2. Använd CIMD när auktoriseringsservern annonserar
   `client_id_metadata_document_supported: true`.
3. Använd DCR endast som reservlösning när servern annonserar en
   `registration_endpoint`.
4. Be användaren om förregistrerad klientinformation när inget av ovanstående är
   tillgängligt.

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

## Förutsättningar

- Node.js **26.14.0 LTS** eller senare. Skripten använder `--env-file` och `--import`.
- En OAuth 2.1/OpenID Connect-auktoriseringsserver som stöder:
  - Auktoriseringskodflöde med S256 PKCE.
  - OAuth Protected Resource Metadata och Resource Indicators.
  - JWT-åtkomsttoken och en JWKS-slutpunkt.
  - CIMD, samt DCR om du vill jämföra den äldre reservlösningen.
- MCP Inspector **2.18.0** eller en annan uttryckligen modern MCP `2026-07-28` klient.
- En offentlig HTTPS-URL för CIMD-dokumentet. En utvecklingstunnel passar
  för laborationen; använd en stabil domän i produktion.

## Installera och testa

Gå från databasens rotkatalog till exempelkatalogen:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

I PowerShell använder du `cd 02-Security\samples\cimd-dcr-auth` i stället. Kör sedan:

```bash
npm ci
npm run build
npm test
```

Testerna använder tillfälliga lokala signeringsnycklar, en loopback-testutfärdare och samma
HTTP-applikation och JWT-verifierare som används av `npm start`. De behöver inget konto hos en
auktoriseringsserver. En lyckad körning avslutas utan misslyckade tester.
Testerna omfattar:

- CIMD-dokumentets format och URL-begränsningar.
- Korrekt klassificering av URL-baserade och ogenomskinliga klient-ID:n.
- Hantering av DCR-begäran och -svar.
- Avvisning av osäkra DCR-slutpunkter som inte använder loopback.
- Validering av JWT-signatur, utfärdare, målgrupp, utgångstid, klient-ID och scope.
- Identifiering och båda verktygen över riktig HTTP, utan handskaknings- eller sessionshuvuden.
- `resultType`privata cacheanvisningar, obligatoriska HTTP-huvuden och `-32022` fel.
- Kontroller av värd/och Origin, tolkning av Bearer, avvisning av token och HTTP `403` upptrappning av scope.
- S256-utbyte av auktoriseringskod med RFC 8707 `resource` och utfärdarbaserade
  autentiseringsuppgifter med den officiella SDK-klienten. Testfixturen simulerar användarsamtycke;
  det här är inte ett interaktivt webbläsar- eller inloggningstest mot en riktig leverantör.
- RFC 9207-kontroller före kodutbyte, inklusive en befintlig `iss` utan
  annonsering och en saknad `iss` när stöd annonseras.
- Ny registrering efter val av en annan auktoriseringsserver.

Testfixturen hämtar inte en offentlig CIMD-URL och implementerar inte en produktionsklar
auktoriseringsserver. Offentlig HTTPS-värd för dokumentet samt leverantörens samtycke,
CIMD-validering, policy för uppdateringstoken och konfiguration av kontrollpanelen behöver fortfarande
verifieras manuellt.

### Inspector-integration

Ange `INSPECTOR_CLI` den absoluta sökvägen till en installerad eller källkodskompilerad Inspector
2.18.0 CLI-startpunkt och kör sedan:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Detta startar isolerade loopback-tjänster, kör den faktiska Inspector med
`--transport http --protocol-era modern --connect-timeout 15000`, listar
verktygen, anropar båda verktygen med ett verifierat test-JWT och stänger sedan ned allt.
Dina sparade OAuth-tillstånd används inte.

## Konfigurera auktoriseringsservern

De exakta kontrollnamnen varierar mellan leverantörer. Konfigurera följande funktioner:

1. Skapa en API- eller resursserver vars identifierare exakt motsvarar MCP-
   URL:en, inklusive `/mcp`, till exempel `http://127.0.0.1:3001/mcp`.
2. Använd RS256-åtkomsttoken och inkludera ett `client_id` eller `azp` anspråk.
3. Lägg till `tool:greet` behörigheten eller scopet.
4. Aktivera auktoriseringskodflöde med S256 PKCE för offentliga inbyggda klienter.
5. Aktivera Client ID Metadata Documents.
6. Aktivera Dynamic Client Registration endast för jämförelsen.
7. Se till att auktoriseringsserverns metadata annonserar:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` när DCR är aktiverat
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` när svar
     innehåller RFC 9207 `iss`

### Auth0-exempel

För Auth0 aktiverar du Client ID Metadata Document Registration, OIDC Dynamic
Application Registration och Resource Parameter-kompatibilitet. Skapa ett API
vars identifierare är den exakta MCP-URL:en och lägg till `tool:greet` behörigheten.
Tillåt testanvändaren och tredjepartsklienter att begära behörigheten.

Leverantörernas kontrollpaneler och tillgängliga funktioner ändras över tid. Kontrollera
leverantörsdokumentationen innan du använder dessa inställningar utanför den här laborationen.

## Konfigurera exemplet

Skapa `.env` från exemplet:

```powershell
Copy-Item .env.example .env
```

I bash-kompatibla skal:

```bash
cp .env.example .env
```

Ange dessa värden:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Viktiga detaljer:

- `AUTHORIZATION_SERVER_ISSUER` måste exakt motsvara `issuer` i den identifierade
  auktoriseringsserverns metadata, inklusive eventuellt avslutande snedstreck.
- `MCP_SERVER_URL` måste motsvara åtkomsttokenens målgrupp.
- `CLIENT_METADATA_URL` måste använda HTTPS, innehålla en sökväg som inte är rotkatalogen och vara den
  offentliga URL som tillhandahåller metadatarouten. Frågesträngar och fragment
  avvisas så att routen och `client_id` förblir identiska.
- `OAUTH_REDIRECT_URIS` är en kommaseparerad tillåtelselista. Standardvärdet är MCP
  Inspectors loopback-återanrop.
- `DCR_CLIENT_ID_PREFIX` är valfritt och leverantörsspecifikt. Lämna det tomt om
  din leverantör inte har något tillförlitligt DCR-prefix.

## Publicera CIMD-dokumentet

Starta en tunnel som vidarebefordrar dess offentliga HTTPS-ursprung till `127.0.0.1:3001`.
Ange `CLIENT_METADATA_URL` till det ursprunget plus `/client-metadata.json`och kör sedan:

```bash
npm run build
npm start
```

Verifiera båda identifieringsdokumenten:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Hälsoslutpunkten returnerar `{"status":"ok"}`; slutpunkterna för metadata returnerar
JSON. Kontrollera `client_id` i klientmetadata och resursidentifieraren
i metadata för skyddade resurser mot dina konfigurerade URL:er.

som `client_id` returneras av den offentliga HTTPS-metadatas-URL:en måste vara byte för byte
identisk med den URL:en. Auktoriseringsservern måste validera dokumentet och
dess omdirigerings-URI innan den utfärdar en token.

> [!NOTE]
> Exemplet är värd för klientdokumentet och MCP-resursservern i samma process
> för att hålla laborationen liten. I produktion äger och är MCP-klienten värd för sitt CIMD-
> dokument oberoende av resursservern.

## Jämför CIMD och DCR

Starta MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Använd Streamable HTTP och anslut till `http://127.0.0.1:3001/mcp`.
Använd Inspector 2.18.0 i **modernt** protokolläge; välj inte automatisk
återgång till äldre läge. Om registret inte har publicerat 2.18.0 använder du
[den officiella källkodsutgåvan](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
i stället för att ersätta den med en äldre Inspector-version.

### CIMD (Föredragen metod)

1. Ange den offentliga `CLIENT_METADATA_URL` som OAuth-klient-ID.
2. Begär `tool:greet` plus eventuella identitetsscopar som leverantören kräver.
3. Slutför inloggning och samtycke.
4. Anropa `registration-info`. Den rapporterar `mechanism: "cimd"`.
5. Anropa `greet` med `{"name":"Ada"}`. Med `tool:greet`, blir textresultatet
   `Hello, Ada.` Utan det scopet utmanar servern begäran i stället.

### DCR (Reservlösning för kompatibilitet)

1. Rensa Inspectors sparade OAuth-tillstånd.
2. Lämna OAuth-klient-ID tomt så att Inspector kan använda den annonserade
   `registration_endpoint`.
3. Slutför inloggning och samtycke.
4. Anropa `registration-info`.
5. Om `DCR_CLIENT_ID_PREFIX` motsvarar leverantörens genererade ID:n
   rapporterar verktyget `mechanism: "dcr"`; annars rapporterar det korrekt
   `opaque-client-id`.

Du kan också demonstrera registreringsbegäran direkt:

```bash
npm run build
npm run register:dcr
```

Hjälpprogrammet skriver ut det returnerade klient-ID:t men skriver aldrig ut någon klienthemlighet.
Behandla alla returnerade hemligheter som känsliga och lagra dem i ett lämpligt hemlighetsvalv.

## Felsökning

- **Miljövariabel saknas:** Kontrollera `.env` mot `.env.example` och
  starta om servern. Dela inte token eller hemligheter när du ber om hjälp.
- **Felaktig utfärdare eller målgrupp:** Jämför den konfigurerade utfärdaren exakt,
  inklusive avslutande snedstreck, med leverantörens metadata. Tokenens målgrupp
  måste motsvara `MCP_SERVER_URL`, inklusive `/mcp`.
- **Otillräckligt scope:** Begär `tool:greet` från leverantören och skaffa en
  ny token innan du anropar `greet`.
- **CIMD hämtas inte:** Kontrollera att den offentliga HTTPS-metadatas-URL:en är
  tillgänglig för leverantören och exakt motsvarar det returnerade `client_id`.
  Stöd och samtyckesinställningar varierar mellan leverantörer.
- **Inspector-paketet är inte tillgängligt:** Använd den officiella källkodsutgåvan som länkas
  ovan; den lokala testsviten kräver inte Inspector.

Stoppa servern med Ctrl+C och stoppa utvecklingstunneln när du är klar.

## Verktyg

| Verktyg | Obligatoriskt scope | Syfte |
| --- | --- | --- |
| `registration-info` | Verifierad klient | Rapportera klient-ID-typen |
| `greet` | `tool:greet` | Demonstrera behörighetskontroll per verktyg |

## Säkerhetsinformation

- Validera JWT-signaturer via auktoriseringsserverns JWKS-slutpunkt.
- Kräv exakt överensstämmelse för utfärdare och målgrupp.
- Kräv anspråk för utgångstid och klient-ID.
- Acceptera aldrig en token som utfärdats för en annan resurs.
- Vidarebefordra aldrig MCP-tokenen till ett nedströms-API.
- Bind DCR-autentiseringsuppgifter till utfärdaren som skapade dem.
- Nyckla token och registreringar efter utfärdare; registrera på nytt när du byter
  auktoriseringsserver. Innan du växlar en kod ska du jämföra eventuell befintlig
  `iss` exakt med utfärdaren som registrerades före omdirigeringen, även om den inte
  annonserades. Avvisa om `iss` saknas när metadata annonserar stöd.
- Validera CIMD-omdirigerings-URI:er med exakt matchning.
- Tillämpa SSRF-kontroller när en auktoriseringsserver hämtar CIMD-URL:er.
- Tillämpa policy för upplösta adresser och omdirigeringar för OAuth/CIMD-hämtningar med begränsade
  svarsstorlekar/tidsgränser och begränsad utgående nätverkstrafik. Det här lokala labbet kontrollerar
  konfigurerade slutpunktsscheman och utfärdarens identitet, inte en generell SSRF-
  policy för godtyckliga offentliga metadata.
- Använd HTTPS för auktoriserings- och metadataslutpunkter utanför loopback
  utvecklingsmiljöer.
- Dra inte slutsatsen att DCR används utifrån ett ogenomskinligt klient-ID om inte leverantören dokumenterar en
  tillförlitlig identifierarkonvention.

## Aktuellt protokollbeteende

Varje begäran innehåller den reserverade protokollversionen, klientinformationen och funktionerna
i `_meta`. HTTP kräver dessutom `MCP-Protocol-Version`, `Mcp-Method`,
och `Mcp-Name` för `tools/call`. SDK:t tillhandahåller och validerar dessa fält.
Använd `server/discover`, inte `initialize`; GET och DELETE returnerar `405`.
Servern validerar `Host` och ett eventuellt `Origin`, verifierar varje JWT och
utmanar `greet` med `403 insufficient_scope` före anropet när det behövs.
`registration-info` fungerar fortfarande med en verifierad token som saknar `tool:greet`.

SDK:t skickar ut `resultType: "complete"` och anger som standard cachelagringsbara upptäckts/list
resultat till `ttlMs: 0`, `cacheScope: "private"`. Det här exemplet annonserar endast verktyg
: inga resurser, prompter, prenumerationer eller MRTR-interaktioner har implementerats.
Vägledning om MRTR, explicita tillståndshandtag, filsystemsisolering och loggning per begäran
finns i [modulens checklista](../../README.md#secure-the-current-request-model).

### Äldre information

[Roots, Sampling, Logging och DCR är föråldrade, inte borttagna](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Den valfria DCR-hjälpfunktionen jämför registreringsmekanismer; den aktiverar inte
servering av det äldre MCP-protokollet. Föredra CIMD eller förregistrering för nya klienter.

## Referenser

- [MCP-auktoriseringsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-klientregistrering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP:s säkerhetsrekommendationer](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2:s guide till auktorisering](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Dynamisk OAuth-klientregistrering (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Utkast till OAuth Client ID Metadata Document](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Tack

Det parallella pedagogiska upplägget inspirerades av
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Det här
exemplet är en fristående leverantörsneutral implementation, byggd med det officiella
MCP TypeScript SDK v2 för den här läroplanen.

## Det här har du lärt dig

Den lokala servern validerar token vid varje begäran och kräver `tool:greet`
för `greet`. CIMD och DCR är sätt att identifiera eller registrera en klient; inget av dem
ersätter tokenvalidering eller auktorisering av resursservern.

## Fortsätt din resa

**Föregående:** [Säkerhetslektion](../../README.md) och
[OAuth-lektion](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Nästa:** [Microsoft Entra-säkerhet](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
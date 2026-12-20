# Övning med äldre peer i Java

> Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här är Java-versionen av lektionens övning med äldre peer//modern peer. Du
ansluter den officiella
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
till samma frysta peers som [Python-lösningen](../python/README.md) använder,
och bevisar sedan med hjälp av kommunikationen vilken protokollversion som kördes. Den tar bara upp grundläggande funktioner
Det finns inga tilläggsövningar för Java.

Java SDK 2.2.0 har ingen automatisk reservlösning. Den moderna klienten
(`io.modelcontextprotocol.modern.client`) kommunicerar endast med 2026-07-28 och skickar aldrig
meddelanden för `initialize`. Den äldre klienten (`io.modelcontextprotocol.client`)
kommunicerar med 2025-versionerna och börjar alltid med `initialize`. Ingen av dem
byter till den andra. Därför gör den här lösningen nedgraderingen till ett uttryckligt,
valfritt val, och testerna visar att en klient som kräver 2026-07-28
misslyckas tydligt med en äldre peer i stället för att tyst köra 2025-11-25.

Läs först [lektionen](../../README.md) och
[migreringskortet för Java](../../cards/java.md) . De förklarar reglerna som den här
testsviten kontrollerar.

## Förkunskaper

- Temurin JDK 25 (kontrollerad med 25.0.5.1+2) och Maven 3.9.x (kontrollerad med
  3.9.11).
- Python 3.10 eller senare på din `PATH` som `python`. Peers använder endast
  Pythons standardbibliotek, så du behöver inte installera något för dem. Om din
  tolk har ett annat namn anger du `PYTHON` miljövariabeln, till exempel
  exempelvis `$env:PYTHON = "python3"`.

Projektet låser `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 för loggar och JUnit 6.1.3.

## Kör testerna

Från den här mappen:

```powershell
mvn -B -ntp verify
```

Räkna med `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` och
`BUILD SUCCESS` på ungefär 20 sekunder. Varje test startar sin egen peer-process
och stoppar den när testet avslutas. Lägg till följande för att köra en klass:
`-Dtest=SilentDowngradeTest`.

Körningen skriver också ut några SDK-loggrader avsiktligt. Dessa är förväntade:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: en äldre peer svarade på sonderingen med `{}`.
- `Ignoring a malformed message from the server` och
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  skräp-peer, så som den moderna och sedan den äldre transporten såg den.
- `Tool call result validation failed`: den äldre klienten avvisar
  `--bad-output`.
- `MCP server process failed with code 1`: Windows rapporterar den här avslutningskoden
  när den äldre klienten stoppar en peer.

## Så fungerar testsviten

Testsviten innehåller ingen MCP-server. Testerna startar Python-peers
från `../python` med `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Vad den är |
| --- | --- |
| `auth_error_peer.py` | En strikt stdio-server för 2026-07-28. `get_forecast` kräver `WEATHER_TOKEN=let-me-in`, annars returnerar den `-32010`. Den svarar `initialize` med `-32022`. Med token är det den moderna peern. |
| `legacy_peer.py` | En fryst stdio-server för 2025-11-25. `--discover-error` väljer hur den svarar `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, eller inte svarar alls. |
| `broken_peer.py` | En död peer som är tyst eller skriver skräp. |
| `http_peer.py` | En fryst Streamable HTTP-server för 2025-11-25 som svarar `server/discover` med 400, 401 eller 403. |
<!-- markdownlint-enable MD013 -->

Klasserna i `src/main/java/com/microsoft/mcp/sample/migration` utför
laboratoriets arbete:

- `Negotiator` är anslutningspolicyn. Den sonderar med `server/discover`
  via den moderna klienten och avgör protokollversionen utifrån svaret. Den går
  över till den äldre klienten endast när `Options.allowLegacy()` är true.
  `Options.strict()` går aldrig över till reservlösningen.
- `RecordingTransport` och `RecordingLegacyTransport` omsluter SDK:ns egna
  transporter och registrerar varje JSON-RPC-meddelande i en `WireTrace`.
- `RevisionProof.prove()` avgör enbart utifrån spårningen vilken version som kördes.
  `requireModern()` kastar `SilentDowngrade` om inte spårningen visar en
  lyckad `server/discover` och att varje senare begäran innehöll `2026-07-28`
  i `_meta`. Använd den som en CI-kontroll.
- `Exercise.tryTool()` och `tryResources()` returnerar en `Outcome`:
  `unsupported` när peern inte annonserar någon funktion eller listar något verktyg
  (inget skickas), `failed` när en begäran skickades och misslyckades, eller `ok`.
- `NegotiationException` har en underklass för varje utfall av policyn:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, och `SilentDowngrade`. Tester kontrollerar typen, inte bara
  att något misslyckades.

### Så registreras kommunikationen

Båda SDK-klienterna tar emot en transport som du skapar och skickar in. Den moderna
`McpClientTransport` har en metod, `exchange()`, så `RecordingTransport`
registrerar varje begäran innan den skickar den vidare till den riktiga transporten, och
registrerar varje meddelande som kommer tillbaka. `RecordingLegacyTransport` gör
samma sak för den äldre klientens `sendMessage()` och `connect()` metoder.

Varje meddelande som en klient skickar passerar genom omslaget, så listan över skickade
metoder är fullständig. När ett test kontrollerar att klienten skickade exakt
`server/discover`, `tools/list`, och `tools/call`, bevisar det att ingen
`initialize` skickades. Peern behöver inte samarbeta.

## Vad varje test bevisar

Testnamn visas som `Class.method`. Varje klass motsvarar Python-klassen
i [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) vars namn slutar på
`Tests` i stället för `Test`. Till exempel motsvarar `StdioCompatibilityTest` den
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Vad det bevisar | Regel |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Mot den moderna peern förhandlar en strikt klient fram `2026-07-28`. Klienten skickar exakt `server/discover`, `tools/list`, `tools/call`, alltså ingen `initialize`. `structuredContent` motsvarar `outputSchema`, och `requireModern()` godkänns. | En klient för båda protokollversionerna "**BÖR** sondera med `server/discover` innan någon annan begäran skickas" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | En `-32022` som listar `2026-07-28` får SDK:n att försöka igen `server/discover` en gång. Resultatet blir modernt, utan reservlösning, även när äldre versioner är tillåtna. Använder en transportstub. | "Klienten **BÖR** välja en version som stöds av båda från `supported` listan och försöka igen med begäran" ([versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | En `-32022` som endast listar `2099-01-01` kastar `NoMutualVersion`, även när äldre versioner är tillåtna. Använder en stub. | Versionshantering: "eller visa användaren ett fel om det inte finns någon kompatibel version"; stdio: "Gör **inte** en reservväg till `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` och `-32021` kasta `ModernPeer`. Använder en stub. | "ett igenkänt modernt JSON-RPC-fel ... identifierar en modern server" ([versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, och `{}` går alla över till `initialize` vid `2025-11-25` när äldre versioner är tillåtna. Spårningen är `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, och `requireModern()` avvisar det som `legacy`. | "Reservvägen **FÅR INTE** vara knuten till en enda specifik felkod" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Uteblivet svar inom sonderingens tidsgräns på 1 sekund leder till reservväg när det är tillåtet. En strikt klient kastar `DowngradeRefused` ("inget svar på serverns/upptäckt inom 1 s") i stället. | "svarar inte inom en rimlig tidsgräns: servern är äldre" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | En tyst peer eller en peer som skickar skräp leder till att `PeerUnavailable` kastas inom 7 sekunder, även efter en reservväg. Spårningen förblir `unproven`. | Praxis: begränsa alla väntetider |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | En strikt klient mot `legacy_peer` (`-32601` och `-32000`) kastar `DowngradeRefused` med meddelandet "serverns/upptäckt misslyckades med -32601 (Metoden hittades inte). Peern kan vara en server för 2025-11-25, men den här klienten kräver 2026-07-28 och går inte över till initialize." Endast `server/discover` skickades. | Modern klient mot äldre server: "På stdio **BÖR** klienter skicka `server/discover` först för att misslyckas deterministiskt; klienten visar sedan användaren ett användbart fel" ([versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | En grundläggande modern klient, utan sondering, skickar `tools/call` till `legacy_peer`. Peern kör den enligt 2025-reglerna och SDK:n returnerar prognosen utan fel. Endast `requireModern()` noterar: "spårningen visar obekräftat: begäranden besvarades, men ingen handskakning eller upptäckt lyckades". | "sondering är fortfarande **REKOMMENDERAT**: vissa äldre servrar ... skulle behandla en metod vars protokollversion är tvetydig (såsom `tools/call`) enligt äldre semantik" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK:ns äldre klient skickar `initialize` och `notifications/initialized` och får `2025-11-25`. Du får endast 2025 genom att välja det paketet. `requireModern()` avvisar fortfarande spårningen som `legacy`. | Praxis: gör nedgraderingen till ett synligt val |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | En spårning där både `server/discover` och `initialize` lyckades bevisar `conflict`, och `requireModern()` avvisar den. | Praxis: laboratoriets spårningskontroll |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` vid sonderingen (`--guard-discover`) kastar `PermissionDenied`, även när äldre versioner är tillåtna. | Laboratoriets avsiktliga avvikelse från specifikationens ordalydelse; se [Avgör när reservvägen ska användas](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Utan token förblir protokollversionen modern och `get_forecast` är `failed` med "JSON-RPC-fel -32010: Åtkomst nekad: ange WEATHER_TOKEN". `requireModern()` godkänns fortfarande. | Praxis: åtgärda autentiseringsuppgifter, nedgradera aldrig |
| `PermissionTest.http401And403NeverTriggerDowngrade` | HTTP 401 och 403 vid sonderingen kastar `PermissionDenied`, och endast `server/discover` skickades. SDK:ns `McpHttpStatusException` behåller `WWW-Authenticate` utmaningen (`resource_metadata=` eller `insufficient_scope`). | Praxis: 401 och 403 beror på [auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), inte versionshantering |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Ett tomt 400-svar får en strikt klient att kasta ett undantag `DowngradeRefused`När det äldre protokollet tillåts växlar den äldre HTTP-klienten över vid samma URL, och `get_forecast` fungerar helt utan autentiseringsuppgifter. Därför måste reservlösningen aktiveras uttryckligen. | ”På `400 Bad Request`, klienten **BÖR** granska svarstexten innan den växlar över”; ”Om svarstexten är tom eller inte är ett igenkänt modernt JSON-RPC-fel, växla över till `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Giltig `structuredContent` är `ok` i båda protokollgenerationerna. | ”Servrar **MÅSTE** tillhandahålla strukturerade resultat som följer det här schemat” ([verktyg](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Med `--bad-output`returnerar den moderna klienten det felaktiga innehållet okontrollerat, så `Exercise` validerar det och rapporterar `failed` (”Ogiltigt strukturerat innehåll: ...”). Den äldre klienten avvisar det själv (”Valideringen av verktygsanropsresultatet misslyckades”). Det felaktiga innehållet finns på tråden, så verktyget kördes. | ”Klienter **BÖR** validera strukturerade resultat mot det här schemat” (verktyg) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | I båda protokollgenerationerna är `resources` och `get_alerts` verktyget `unsupported`. Efter anslutningen skickas bara begäran `tools/list`; varken `resources/list` eller `tools/call` skickas iväg. | Praktiskt råd: olika problem kräver olika åtgärder för unsupported och failed; se [Unsupported betyder inte failed](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Javas spårningsskydd stämmer överens med Pythons för transkriptionerna i `../python/traces`: `before` är `legacy` vid `2025-11-25`, `after` klarar sig `requireModern()` utan `initialize`och `fallback` är `legacy` efter ett sondningssvar. `-32601` Praktiskt råd: kontrollera varje språk mot samma transkription | Praktiskt råd: kontrollera varje språk mot samma transkription |
<!-- markdownlint-enable MD013 -->

## Observerat SDK-beteende

Det här bygger på testkörningar den 2026-12-05 med Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 och Python 3.13.14 på Windows.

- **Ingen automatisk reservväxling.** Den moderna klienten skickar aldrig `initialize`, och
  du kan inte ändra dess versionslista: metoden `protocolVersions()` i byggaren
  är package-private (`McpClient.java` L165), och listan har som standardvärde
  `[2026-07-28]` (L91). Den äldre klienten skickar alltid `initialize`. För att
  stödja båda protokollgenerationerna väljer koden klient, precis som `Negotiator` gör.
- **Ingen automatisk sondering.** Den moderna klienten anropar `server/discover` bara när
  du anropar `discover()`Utan det kan ett anrop till en gammal motpart lyckas
  i tysthet, vilket `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` visar.
- **Ett frånvarande `resultType` räknas som `complete`.** Svaret från 2025 saknar
  `resultType`, och den moderna klienten godtar det.
  [Java README för lektion 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  beskriver samma lucka.
- **Ett `{}` svar avkodas som en `DiscoverResult`.** SDK:n fyller i standardvärden
  och loggar en varning. `Negotiator` kontrollerar råsvaret efter
  `supportedVersions`, så `{}` räknas som äldre protokoll.
- **Den moderna klienten kontrollerar inte `outputSchema`.** `Exercise` validerar
  `structuredContent` med SDK:ns egen `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Den äldre klienten kontrollerar `outputSchema`** när du aktiverar
  `enableCallToolSchemaCaching(true)`. Därefter kastar den
  `IllegalArgumentException` (”Tool call result validation failed”). Med
  cachning aktiverad skickar den också `tools/list` inuti `initialize()`, vilket är anledningen till att
  reservväxlingsspåret slutar med `tools/list`.
- **`-32022` försöks igen en gång** med den första av klientens versioner som
  fellistan `supported` innehåller. Annars kastar klienten
  `McpException`. `-32021` kommer som `McpMissingClientCapabilityException`,
  en underklass till `McpException`.
- **HTTP-fel behåller sina detaljer.** `McpHttpStatusException` har
  `statusCode()`, `headers()`, och `body()`, så att du kan läsa
  `WWW-Authenticate` utmaningen och starta autentiseringsflödet.
- **Den moderna stdio-transporten kastar bort rader som inte är JSON-RPC**, så en
  felaktig motpart ser ut att vara tyst: sonderingen slutar med
  `McpTimeoutException`.
- **En stdio-reservväxling startar om motparten.** De två klienterna delar inte
  transport, så den äldre klienten startar en ny process. Över HTTP
  återanvänder den URL:en.

## Förväntat unsupported

Det här är sådant som Java SDK 2.2.0 inte erbjuder. Testerna räknar det som
förväntat, inte som fel:

- **Ett automatiskt läge för båda protokollgenerationerna.** Pythons `mode="auto"` och TypeScripts
  `versionNegotiation: { mode: 'auto' }` saknar motsvarighet i Java;
  beläggen finns i [Observerat SDK-beteende](#observed-sdk-behavior). Därför
  har Pythons `test_sdk_auto_mode_downgrades_on_a_bare_401` ingen Java-motsvarighet:
  det finns inget automatiskt läge att växla ned till.
- **Välja protokollversion i den moderna klienten.**
- **Validering av utdataschema i den moderna klienten.** `Exercise` gör det.
- **Avvisa ett frånvarande `resultType`.** Det avkodade resultatet visar inte
  om fältet saknades, så spårningsskyddet är den enda kontrollen.
- **Tillägg, inklusive Tasks.** Se
  [kortet](../../cards/java.md#tier-and-extensions).

## Det officiella SDK:t, inte LangChain4j

Den här testsviten använder `io.modelcontextprotocol.sdk:mcp`, det officiella Java-SDK:t, på
SDK:ts [lista](https://modelcontextprotocol.io/docs/sdk). LangChain4j är inte
det officiella MCP-SDK:t, och ett LangChain4j-exempel visar inte att det följer standarden från 2026-07-28
. Spring AI 2.1.0 bygger på det officiella SDK:t, men använder fortfarande det
äldre protokollet om du inte anger `protocol: MODERN`; se
[kortet](../../cards/java.md#choose-the-library).

## OVERIFIERAT

- **Exempel på CI.** Mappen är registrerad i `.github/samples.json`, och
  `python .github/scripts/samples_ci.py --run` klarade sig lokalt (19 tester).
  Det har ännu inte körts i GitHub Actions. Maven-jobbet behöver Python på
  körmiljön för att starta motparterna.
- **macOS och Linux.** Endast Windows har testats. Motparterna och tidsgränserna
  är inte operativsystemberoende, men loggraderna kan skilja sig åt.
- **Spring AI `protocol: MODERN`.** Testsviten använder SDK:t direkt.
- **`-32022`, `-32020`, och `-32021` från en verklig motpart.** Ingen fryst motpart skickar
  dem, så de här testerna använder en transportstub.
- **HTTP 5xx, 405, 3xx och HTTP-tidsgränser.** `Negotiator` behandlar dem som ett
  avbrott (`PeerUnavailable`), men ingen fryst motpart skickar dem, så inget test
  täcker dem.
- **Den felaktiga raden i spåret.** kastas bort av den moderna stdio-transporten
  innan `RecordingTransport` ser den, så spåret kan inte visa den.
- **`modern_peer.py`.** Det kräver Python-SDK:t. Den här testsviten använder
  standardbiblioteket `auth_error_peer.py` med token som den moderna motparten, så
  du behöver inte installera något för Python.
- **Pythons övriga kontroller.** `RegistrationTests` kontrollerar en Python-servers
  `x-mcp-header` registrering och
  `test_fresh_captures_match_the_committed_traces` spelar in transkriptionerna på nytt
  med Python-SDK:t. Den här testsviten är endast för klienter och innehåller ingetdera.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
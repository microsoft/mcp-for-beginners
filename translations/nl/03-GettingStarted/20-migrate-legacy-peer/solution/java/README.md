# Oefening met een oude peer in Java

> Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit is de Java-versie van de oefening met een oude peer voor/en een moderne peer. Je
verbindt de officiële
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
met dezelfde vastgezette peers die de [Python-oplossing](../python/README.md) gebruikt,
en bewijst vervolgens aan de hand van de berichten op de lijn welke protocolrevisie is gebruikt. De oefening behandelt alleen de kernfuncties
Er zijn geen uitbreidingsoefeningen voor Java.

De Java SDK 2.2.0 schakelt niet automatisch terug. De moderne client
(`io.modelcontextprotocol.modern.client`) spreekt alleen 2026-07-28 en verstuurt nooit
een `initialize`. De legacy-client (`io.modelcontextprotocol.client`)
spreekt de revisies uit 2025 en begint altijd met `initialize`. Geen van beide
schakelt over naar de andere. Daarom maakt deze oplossing de downgrade expliciet, een
keuze die je zelf moet inschakelen; de tests laten zien dat een client die 2026-07-28 vereist
duidelijk faalt bij een oude peer in plaats van stilzwijgend 2025-11-25 te gebruiken.

Lees eerst de [les](../../README.md) en de
[Java-migratiekaart](../../cards/java.md) . Daarin worden de regels uitgelegd die deze
testsuite controleert.

## Vereisten

- Temurin JDK 25 (getest met 25.0.5.1+2) en Maven 3.9.x (getest met
  3.9.11).
- Python 3.10 of hoger, met je `PATH` als `python`. De peers gebruiken alleen de
  standaardbibliotheek van Python, dus je hoeft er niets voor te installeren. Als je
  interpreter een andere naam heeft, stel dan de `PYTHON` omgevingsvariabele in, bijvoorbeeld
  bijvoorbeeld `$env:PYTHON = "python3"`.

Het project legt `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 voor logging en JUnit 6.1.3 vast.

## De tests uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
mvn -B -ntp verify
```

Verwacht `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` en
`BUILD SUCCESS` na ongeveer 20 seconden. Elke test start een eigen peerproces
en stopt dit wanneer de test eindigt. Voeg het volgende toe om één klasse uit te voeren:
`-Dtest=SilentDowngradeTest`.

De uitvoering toont ook bewust enkele SDK-logregels. Deze zijn te verwachten:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: een legacy-peer beantwoordde de probe met `{}`.
- `Ignoring a malformed message from the server` en
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  de ongeldige peer, eerst gezien door het moderne en daarna door het legacy-transport.
- `Tool call result validation failed`: de legacy-client wijst
  `--bad-output`.
- `MCP server process failed with code 1`af: Windows geeft deze afsluitcode
  wanneer de legacy-client een peer stopt.

## Hoe de testsuite werkt

De testsuite bevat geen MCP-server. De tests starten de Python-peers
vanuit `../python` met `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Beschrijving |
| --- | --- |
| `auth_error_peer.py` | Een strikte stdio-server voor 2026-07-28. `get_forecast` vereist `WEATHER_TOKEN=let-me-in`, anders retourneert de server `-32010`. De server antwoordt `initialize` met `-32022`. Met het token is dit de moderne peer. |
| `legacy_peer.py` | Een vastgezette stdio-server voor 2025-11-25. `--discover-error` bepaalt hoe deze antwoordt `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, of dat de server stil blijft. |
| `broken_peer.py` | Een inactieve peer die stil blijft of ongeldige gegevens verstuurt. |
| `http_peer.py` | Een vastgezette Streamable HTTP-server voor 2025-11-25 die antwoordt `server/discover` met 400, 401 of 403. |
<!-- markdownlint-enable MD013 -->

De klassen in `src/main/java/com/microsoft/mcp/sample/migration` doen het werk van het
practicum:

- `Negotiator` bepaalt het verbindingsbeleid. Deze voert via de moderne client een probe uit `server/discover`
  en bepaalt op basis van het antwoord uit welk tijdperk de server stamt. Er wordt alleen
  teruggeschakeld naar de legacy-client wanneer `Options.allowLegacy()` waar is.
  `Options.strict()` schakelt nooit terug.
- `RecordingTransport` en `RecordingLegacyTransport` wikkelen de eigen
  transports van de SDK in en leggen elk JSON-RPC-bericht vast in één `WireTrace`.
- `RevisionProof.prove()` bepaalt uitsluitend op basis van de trace welke revisie is gebruikt.
  `requireModern()` werpt een uitzondering `SilentDowngrade` tenzij de trace een
  geslaagde `server/discover` en elk later verzoek met `2026-07-28`
  bevat `_meta`. Gebruik dit als controle in CI.
- `Exercise.tryTool()` en `tryResources()` retourneren een `Outcome`:
  `unsupported` wanneer de peer geen mogelijkheid aankondigt of geen tool vermeldt
  (wordt er niets verstuurd), `failed` wanneer er wel een verzoek is verstuurd en dit is mislukt, of `ok`.
- `NegotiationException` heeft één subklasse voor elke uitkomst van het beleid:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, en `SilentDowngrade`. Tests controleren het type, niet alleen
  of er iets is mislukt.

### Hoe de berichten op de lijn worden vastgelegd

Beide SDK-clients accepteren een transport dat je zelf bouwt en meegeeft. De moderne
`McpClientTransport` heeft één methode, `exchange()`dus `RecordingTransport`
legt elk verzoek vast voordat het aan het echte transport wordt doorgegeven, en
legt elk binnenkomend bericht vast. `RecordingLegacyTransport` doet hetzelfde
voor de legacy-client `sendMessage()` en de `connect()` methoden.

Elk bericht dat een client verstuurt, gaat door de wrapper. De lijst met verstuurde
methoden is dus volledig. Wanneer een test controleert dat de client precies
`server/discover`, `tools/list`heeft verstuurd, en `tools/call`, bewijst dat dat er geen
`initialize` is verstuurd. De peer hoeft niet mee te werken.

## Wat elke test aantoont

De testnamen worden weergegeven als `Class.method`. Elke klasse komt overeen met de Python-klasse
in [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) waarvan de naam eindigt op
`Tests` in plaats van op `Test`. Bijvoorbeeld: `StdioCompatibilityTest` komt overeen met
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Wat de test aantoont | Regel |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Tegen de moderne peer onderhandelt een strikte client `2026-07-28`. De client verstuurt precies `server/discover`, `tools/list`, `tools/call`, dus geen `initialize`. `structuredContent` komt overeen met de `outputSchema`, en de test `requireModern()` slaagt. | Een client voor beide tijdperken "**MOET** eerst een probe versturen met `server/discover` voordat een ander verzoek wordt verstuurd" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Een `-32022` die `2026-07-28` vermeldt, zorgt ervoor dat de SDK het opnieuw probeert `server/discover` eenmaal. Het resultaat is modern, zonder terugschakeling, zelfs wanneer legacy is toegestaan. Gebruikt een stubtransport. | "De client **MOET** een gezamenlijk ondersteunde versie kiezen uit de `supported` lijst en het verzoek opnieuw proberen" ([versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Een `-32022` die alleen `2099-01-01` vermeldt, veroorzaakt een uitzondering `NoMutualVersion`, zelfs wanneer legacy is toegestaan. Gebruikt een stub. | Versiebeheer: "of geef de gebruiker een foutmelding als er geen compatibele versie bestaat"; stdio: "Schakel **niet** terug naar `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` en `-32021` werp `ModernPeer`een uitzondering". Gebruikt een stub. | "een herkende moderne JSON-RPC-fout ... duidt op een moderne server" ([versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, en `{}` schakelen allemaal terug naar `initialize` bij `2025-11-25` wanneer legacy is toegestaan. De trace is `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, en `requireModern()` wijst deze af als `legacy`. | "Terugschakelen **MAG NIET** afhangen van één specifieke foutcode" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Als er binnen de probe-time-out van 1 seconde geen antwoord komt, wordt er teruggeschakeld wanneer dat is toegestaan. Een strikte client werpt een uitzondering met `DowngradeRefused` ("geen antwoord op server/discover binnen 1 s") in plaats daarvan. | "reageert niet binnen een redelijke time-out: de server is legacy" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Bij een stille peer of een peer die ongeldige gegevens verstuurt, wordt binnen 7 seconden een uitzondering geworpen `PeerUnavailable` zelfs na het terugschakelen. De trace blijft `unproven`. | Praktijktip: begrens elke wachttijd |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Een strikte client tegen `legacy_peer` (`-32601` en `-32000`) werpt een uitzondering `DowngradeRefused` met het bericht "server/discover is mislukt met -32601 (Methode niet gevonden). De peer is mogelijk een server voor 2025-11-25, maar deze client vereist 2026-07-28 en schakelt niet terug naar initialize." Alleen `server/discover` is verstuurd. | Moderne client tegen legacy-server: "Bij stdio **MOETEN** clients eerst `server/discover` versturen om deterministisch te falen; daarna geeft de client de gebruiker een bruikbare foutmelding" ([versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Een kale moderne client, zonder probe, verstuurt `tools/call` naar `legacy_peer`. De peer voert dit uit volgens de regels van 2025 en de SDK retourneert de weersvoorspelling zonder fout. Alleen `requireModern()` merkt op: "de trace toont niet bewezen: verzoeken zijn beantwoord, maar er is geen handshake of ontdekking geslaagd". | "een probe wordt nog steeds **AANBEVOLEN**: sommige legacy-servers ... zouden een methode verwerken waarvan het tijdperk onduidelijk is (zoals `tools/call`) volgens legacy-semantiek" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | De legacy-client van de SDK verstuurt `initialize` en `notifications/initialized` en ontvangt `2025-11-25`. Je krijgt alleen 2025 door dat pakket te kiezen. `requireModern()` wijst de trace nog steeds af als `legacy`. | Praktijktip: maak de downgrade een expliciete keuze |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Een trace waarin zowel `server/discover` als `initialize` zijn geslaagd, bewijst `conflict`, en `requireModern()` wijst deze af. | Praktijktip: de tracecontrole van het practicum |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` op de probe (`--guard-discover`) werpt een uitzondering `PermissionDenied`, zelfs wanneer legacy is toegestaan. | Dit wijkt bewust af van de letter van de specificatie; zie [Bepalen wanneer je terugschakelt](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Zonder het token blijft het tijdperk modern en `get_forecast` is `failed` met "JSON-RPC-fout -32010: Toegang geweigerd: stel WEATHER_TOKEN". `requireModern()` in slaagt de test nog steeds. | Praktijktip: herstel de inloggegevens, schakel nooit terug |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Bij HTTP 401 en 403 op de probe wordt een uitzondering geworpen `PermissionDenied`, en alleen `server/discover` is verstuurd. De `McpHttpStatusException` van de SDK behoudt de `WWW-Authenticate` uitdaging (`resource_metadata=` of `insufficient_scope`). | Praktijktip: 401 en 403 komen van [autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), niet van versiebeheer |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Een lege 400 zorgt ervoor dat een strikte client een uitzondering genereert `DowngradeRefused`. Wanneer de legacy-client is toegestaan, valt de legacy-HTTP-client terug op dezelfde URL, en `get_forecast` werkt zonder enige referenties. Daarom is de fallback opt-in. | "Bij `400 Bad Request`, moet de client **MOET** de responsbody inspecteren voordat hij terugvalt"; "Als de body leeg is of geen herkende moderne JSON-RPC-fout bevat, val dan terug op `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Geldig `structuredContent` is `ok` in beide tijdperken. | "Servers **MOETEN** gestructureerde resultaten leveren die aan dit schema voldoen" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Met `--bad-output`, retourneert de moderne client de ongeldige inhoud ongecontroleerd, dus `Exercise` valideert die en meldt `failed` ("Ongeldige gestructureerde inhoud: ..."). De legacy-client wijst die zelf af ("Validatie van het resultaat van de toolaanroep is mislukt"). De ongeldige inhoud staat op de wire, dus de tool is uitgevoerd. | "Clients **MOETEN** gestructureerde resultaten aan dit schema valideren" (tools) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | In beide tijdperken, `resources` en de `get_alerts` tool zijn `unsupported`. Na het verbinden is het enige verzonden verzoek `tools/list`; noch `resources/list` noch `tools/call` wordt verzonden. | Praktijk: niet-ondersteund en mislukt vereisen verschillende oplossingen; zie [Niet-ondersteund is niet mislukt](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | De Java-traceguard komt overeen met de Python-versie voor de transcripties in `../python/traces`: `before` is `legacy` bij `2025-11-25`, `after` slaagt `requireModern()` zonder `initialize`, en `fallback` is `legacy` na een `-32601` probeantwoord. | Praktijk: controleer elke taal aan de hand van één transcript |
<!-- markdownlint-enable MD013 -->

## Waargenomen SDK-gedrag

Deze zijn afkomstig van testruns op 2026-12-05 met Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 en Python 3.13.14 op Windows.

- **Geen automatische fallback.** De moderne client verzendt nooit `initialize`, en
  je kunt de versielijst niet wijzigen: de `protocolVersions()` builder-methode
  is package-private (`McpClient.java` L165), en de lijst is standaard ingesteld op
  `[2026-07-28]` (L91). De legacy-client verzendt altijd `initialize`. Om
  beide tijdperken te ondersteunen, kiest je code de client, zoals `Negotiator` ook doet.
- **Geen automatische probe.** De moderne client roept `server/discover` alleen aan wanneer
  je `discover()`aanroept. Zonder dit kan een aanroep naar een oude peer stilzwijgend slagen
  , zoals `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` laat zien.
- **Een ontbrekende `resultType` geldt als `complete`.** Het antwoord uit 2025 bevat geen
  `resultType`, en de moderne client accepteert het. De
  [Java-README van les 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  beschrijft dezelfde lacune.
- **Een `{}` antwoord wordt gedecodeerd als een `DiscoverResult`.** De SDK vult standaardwaarden in
  en registreert een waarschuwing. `Negotiator` controleert het ruwe antwoord op
  `supportedVersions`, dus `{}` geldt als legacy.
- **De moderne client controleert niet `outputSchema`.** `Exercise` valideert
  `structuredContent` met de eigen SDK- `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **De legacy-client controleert `outputSchema`** wanneer je inschakelt
  `enableCallToolSchemaCaching(true)`. Daarna genereert die
  `IllegalArgumentException` ("Validatie van het resultaat van de toolaanroep is mislukt"). Als caching is ingeschakeld, verzendt die ook
  binnen `tools/list` , daarom `initialize()`eindigt de fallback-trace met
  de `tools/list`.
- **`-32022` wordt één keer opnieuw geprobeerd** met de eerste versie van de client die
  de lijst van de foutmelding `supported` bevat. Anders genereert de client
  `McpException`. `-32021` binnenkomt als `McpMissingClientCapabilityException`,
  een subklasse van `McpException`.
- **HTTP-fouten behouden hun details.** `McpHttpStatusException` bevat
  `statusCode()`, `headers()`, en `body()`, zodat je de
  `WWW-Authenticate` challenge kunt uitlezen en de auth-flow kunt starten.
- **Het moderne stdio-transport laat regels vallen die geen JSON-RPC zijn**, zodat een
  defecte peer eruitziet als een stille peer: de probe eindigt met
  `McpTimeoutException`.
- **Een stdio-fallback start de peer opnieuw.** De twee clients delen geen
  transport, dus de legacy-client start een nieuw proces. Via HTTP
  gebruikt die dezelfde URL opnieuw.

## Verwacht niet-ondersteund

Dit zijn mogelijkheden die Java SDK 2.2.0 niet biedt. De tests beschouwen ze als
verwacht, niet als mislukkingen:

- **Een automatische modus voor beide tijdperken.** De `mode="auto"` en die van TypeScript
  `versionNegotiation: { mode: 'auto' }` hebben geen equivalent in Java; het
  bewijs staat bij [Waargenomen SDK-gedrag](#observed-sdk-behavior). Dus
  die van Python `test_sdk_auto_mode_downgrades_on_a_bare_401` heeft geen Java-
  equivalent: er is geen automatische modus om terug te schakelen.
- **Een protocolversie kiezen in de moderne client.**
- **Uitvoerschemavalidatie in de moderne client.** `Exercise` doet dat.
- **Een ontbrekende `resultType`.** Het gedecodeerde resultaat geeft niet aan
  of het veld ontbrak, dus de traceguard is de enige controle.
- **Uitbreidingen, waaronder Tasks.** Zie de
  [kaart](../../cards/java.md#tier-and-extensions).

## De officiële SDK, niet LangChain4j

Deze testsuite gebruikt `io.modelcontextprotocol.sdk:mcp`, de officiële Java-SDK op
de [SDK-lijst](https://modelcontextprotocol.io/docs/sdk). LangChain4j is niet
de officiële MCP-SDK, en een LangChain4j-voorbeeld toont geen conformiteit met 2026-07-28
. Spring AI 2.1.0 bouwt voort op de officiële SDK, maar blijft bij het
legacy-protocol tenzij je instelt `protocol: MODERN`; zie de
[kaart](../../cards/java.md#choose-the-library).

## NIET GEVERIFIEERD

- **Voorbeeld-CI.** De map is geregistreerd in `.github/samples.json`, en
  `python .github/scripts/samples_ci.py --run` is lokaal geslaagd (19 tests).
  Het is nog niet uitgevoerd in GitHub Actions. De Maven-taak heeft Python nodig op de
  runner om de peers te starten.
- **macOS en Linux.** Alleen Windows is getest. De peers en time-outs zijn niet
  OS-afhankelijk, maar de logregels kunnen verschillen.
- **Spring AI `protocol: MODERN`.** De suite gebruikt de SDK rechtstreeks.
- **`-32022`, `-32020`, en `-32021` van een echte peer.** Geen vooraf vastgelegde peer verstuurt
  ze, dus gebruiken deze tests een stub-transport.
- **HTTP 5xx, 405, 3xx en HTTP-time-outs.** `Negotiator` behandelt ze als een
  storing (`PeerUnavailable`), maar geen vooraf vastgelegde peer verstuurt ze, dus geen test
  behandelt ze.
- **De ongeldige regel in de trace.** Het moderne stdio-transport laat die vallen
  voordat `RecordingTransport` die wordt gezien, dus de trace kan die niet laten zien.
- **`modern_peer.py`.** Hiervoor is de Python-SDK nodig. Deze suite gebruikt de
  standaardbibliotheek `auth_error_peer.py` met het token als moderne peer, dus
  hoef je niets voor Python te installeren.
- **Andere controles van Python.** `RegistrationTests` controleert de registratie van een Python-server, en
  `x-mcp-header` neemt de transcripties opnieuw op
  `test_fresh_captures_match_the_committed_traces` met de Python-SDK. Deze suite is alleen client-side en heeft geen van beide.
  met de Python-SDK. Deze suite is alleen client-side en heeft geen van beide.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
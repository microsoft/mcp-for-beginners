# Øvelse med gammel peer i Java

> Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er Java-versionen af lektionens øvelse med gammel peer//moderne peer. Du
forbinder den officielle
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
med de samme fastlåste peers, som [Python-løsningen](../python/README.md) bruger,
og beviser derefter ud fra trafikken, hvilken protokolrevision der blev brugt. Den dækker kun kernefunktionerne
Der er ingen øvelser med udvidelser til Java.

Java SDK 2.2.0 har ingen automatisk fallback. Dens moderne klient
(`io.modelcontextprotocol.modern.client`) taler kun 2026-07-28 og sender aldrig
med `initialize`. Dens ældre klient (`io.modelcontextprotocol.client`)
taler 2025-revisionerne og starter altid med `initialize`. Ingen af dem
skifter til den anden. Derfor gør denne løsning nedgraderingen til et eksplicit,
tilvalgsbaseret valg, og testene viser, at en klient, der kræver 2026-07-28,
fejler tydeligt på en gammel peer i stedet for ubemærket at køre 2025-11-25.

Læs først [lektionen](../../README.md) og
[Java-migrationskortet](../../cards/java.md) . De forklarer reglerne, som denne
testpakke kontrollerer.

## Forudsætninger

- Temurin JDK 25 (kontrolleret med 25.0.5.1+2) og Maven 3.9.x (kontrolleret med
  3.9.11).
- Python 3.10 eller nyere på din `PATH` som `python`. Peers bruger kun
  Pythons standardbibliotek, så du skal ikke installere noget til dem. Hvis din
  fortolker har et andet navn, skal du angive `PYTHON` miljøvariablen, for
  eksempel `$env:PYTHON = "python3"`.

Projektet fastlåser `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 til logning og JUnit 6.1.3.

## Kør testene

Fra denne mappe:

```powershell
mvn -B -ntp verify
```

Forvent `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` og
`BUILD SUCCESS` på omkring 20 sekunder. Hver test starter sin egen peer-proces
og stopper den, når testen afsluttes. Hvis du vil køre én klasse, skal du tilføje
`-Dtest=SilentDowngradeTest`.

Kørslen udskriver også med vilje nogle SDK-loglinjer. Det er forventet:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: en gammel peer svarede på undersøgelsen med `{}`.
- `Ignoring a malformed message from the server` og
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  den defekte peer, først set af den moderne og derefter af den ældre transport.
- `Tool call result validation failed`: den ældre klient afviser
  `--bad-output`.
- `MCP server process failed with code 1`: Windows rapporterer denne afslutningskode
  når den ældre klient stopper en peer.

## Sådan fungerer testpakken

Testpakken indeholder ikke en MCP-server. Testene starter Python-peers
fra `../python` med `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Beskrivelse |
| --- | --- |
| `auth_error_peer.py` | En streng 2026-07-28 stdio-server. `get_forecast` kræver `WEATHER_TOKEN=let-me-in`, ellers returnerer den `-32010`. Den svarer `initialize` med `-32022`. Med tokenet er det den moderne peer. |
| `legacy_peer.py` | En fastlåst 2025-11-25 stdio-server. `--discover-error` vælger, hvordan den svarer `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, eller forholder sig tavs. |
| `broken_peer.py` | En død peer, der er tavs eller skriver ubrugelige data. |
| `http_peer.py` | En fastlåst 2025-11-25 Streamable HTTP-server, der svarer `server/discover` med 400, 401 eller 403. |
<!-- markdownlint-enable MD013 -->

Klasserne i `src/main/java/com/microsoft/mcp/sample/migration` udfører
laboratoriets arbejde:

- `Negotiator` er forbindelsespolitikken. Den undersøger med `server/discover`
  via den moderne klient og afgør ud fra svaret, hvilken æra der gælder. Den falder
  tilbage til den ældre klient kun, når `Options.allowLegacy()` er sand.
  `Options.strict()` falder aldrig tilbage.
- `RecordingTransport` og `RecordingLegacyTransport` indpakker SDK'ets egne
  transporter og registrerer alle JSON-RPC-meddelelser i én `WireTrace`.
- `RevisionProof.prove()` afgør udelukkende ud fra sporet, hvilken revision der blev brugt.
  `requireModern()` kaster en undtagelse `SilentDowngrade` medmindre sporet viser en
  vellykket `server/discover` og hver senere anmodning indeholdt `2026-07-28`
  i `_meta`. Brug den som CI-kontrol.
- `Exercise.tryTool()` og `tryResources()` returnerer en `Outcome`:
  `unsupported` når peeren ikke annoncerer en funktion eller oplister et værktøj
  (sendes der intet), `failed` når en anmodning blev sendt og fejlede, eller `ok`.
- `NegotiationException` har én underklasse for hvert udfald af politikken:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, og `SilentDowngrade`. Testene kontrollerer typen, ikke kun
  at noget fejlede.

### Sådan registreres trafikken

Begge SDK-klienter tager en transport, som du opretter og videregiver. Den moderne
`McpClientTransport` har én metode, `exchange()`så `RecordingTransport`
registrerer hver anmodning, før den overleverer den til den faktiske transport, og
registrerer hver meddelelse, der kommer tilbage. `RecordingLegacyTransport` gør det
samme for den ældre klients `sendMessage()` og `connect()` metoder.

Alle meddelelser, en klient sender, passerer gennem wrapperen, så listen over afsendte
metoder er komplet. Når en test kontrollerer, at klienten kun sendte
`server/discover`, `tools/list`og `tools/call`, beviser det, at ingen
`initialize` blev sendt. Peeren behøver ikke at samarbejde.

## Hvad hver test beviser

Testnavne vises som `Class.method`. Hver klasse afspejler Python-klassen
i [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) , hvis navn slutter med
`Tests` i stedet for `Test`. For eksempel `StdioCompatibilityTest` afspejler
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Hvad den beviser | Regel |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Over for den moderne peer forhandler en streng klient `2026-07-28`. Klienten sender præcis `server/discover`, `tools/list`, `tools/call`, så ingen `initialize`. `structuredContent` matcher `outputSchema`, og `requireModern()` består. | En klient, der understøtter begge æraer, "**BØR** undersøge med `server/discover` før den sender en anden anmodning" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Et `-32022` der oplister `2026-07-28` får SDK'et til at prøve igen `server/discover` én gang. Resultatet er moderne uden fallback, selv når ældre versioner er tilladt. Bruger en stubtransport. | "Klienten **BØR** vælge en version, der understøttes af begge parter, fra `supported` listen og prøve anmodningen igen" ([versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Et `-32022` der kun oplister `2099-01-01` kaster en undtagelse `NoMutualVersion`, selv når ældre versioner er tilladt. Bruger en stub. | Versionering: "eller vise brugeren en fejl, hvis der ikke findes en kompatibel version"; stdio: "Må **ikke** falde tilbage til `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` og `-32021` kaste en undtagelse `ModernPeer`. Bruger en stub. | "en genkendt moderne JSON-RPC-fejl ... identificerer en moderne server" ([versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, og `{}` falder alle tilbage til `initialize` ved `2025-11-25` når ældre versioner er tilladt. Sporet er `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, og `requireModern()` afviser den som `legacy`. | "Fallbacken **MÅ IKKE** være knyttet til én bestemt fejlkode" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Intet svar inden for undersøgelsens timeout på 1 sekund medfører fallback, når det er tilladt. En streng klient kaster `DowngradeRefused` ("intet svar på serverens/opdagelse inden for 1 s") i stedet. | "svarer ikke inden for en rimelig timeout: serveren er gammel" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | En tavs peer eller en peer, der sender ubrugelige data, udløser en undtagelse `PeerUnavailable` inden for 7 sekunder, også efter en fallback. Sporet forbliver `unproven`. | Praksis: sæt en grænse for alle ventetider |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | En streng klient over for `legacy_peer` (`-32601` og `-32000`) kaster en undtagelse `DowngradeRefused` med meddelelsen "serverens/opdagelse mislykkedes med -32601 (Metoden blev ikke fundet). Peeren kan være en 2025-11-25-server, men denne klient kræver 2026-07-28 og falder ikke tilbage til initialize." Kun `server/discover` blev sendt. | Moderne klient over for gammel server: "På stdio **BØR** klienter sende `server/discover` først for at fejle deterministisk; klienten viser derefter brugeren en fejl, der kan handles på" ([versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | En simpel moderne klient uden undersøgelse sender `tools/call` til `legacy_peer`. Peeren behandler den efter 2025-reglerne, og SDK'et returnerer vejrudsigten uden fejl. Kun `requireModern()` bemærker: "sporet viser ikke bevist: anmodninger blev besvaret, men ingen håndtryk eller opdagelse lykkedes". | "undersøgelse er stadig **ANBEFALET**: nogle ældre servere ... ville behandle en metode, hvis æra er tvetydig, (som `tools/call`) efter ældre semantik" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK'ets ældre klient sender `initialize` og `notifications/initialized` og modtager `2025-11-25`. Du får kun 2025 ved at vælge den pakke. `requireModern()` afviser stadig sporet som `legacy`. | Praksis: gør nedgraderingen til et synligt valg |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Et spor, hvor både `server/discover` og `initialize` lykkedes, beviser `conflict`, og `requireModern()` afviser det. | Praksis: laboratoriets sporkontrol |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` ved undersøgelsen (`--guard-discover`) kaster en undtagelse `PermissionDenied`, selv når ældre versioner er tilladt. | Laboratoriets bevidste afvigelse fra specifikationens ordlyd; se [Beslut, hvornår der skal faldes tilbage](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Uden tokenet forbliver æraen moderne, og `get_forecast` er `failed` med "JSON-RPC-fejl -32010: Adgang nægtet: angiv WEATHER_TOKEN". `requireModern()` består stadig. | Praksis: ret legitimationsoplysningerne, nedgrader aldrig |
| `PermissionTest.http401And403NeverTriggerDowngrade` | HTTP 401 og 403 ved undersøgelsen udløser `PermissionDenied`, og kun `server/discover` blev sendt. SDK'ets `McpHttpStatusException` bevarer `WWW-Authenticate` udfordringen (`resource_metadata=` eller `insufficient_scope`). | Praksis: 401 og 403 skyldes [autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ikke versionering |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | En tom 400-fejl får en strict-klient til at kaste en fejl `DowngradeRefused`. Når legacy er tilladt, falder den ældre HTTP-klient tilbage på samme URL, og `get_forecast` fungerer helt uden legitimationsoplysninger. Derfor er fallback-valget opt-in. | "Ved `400 Bad Request`, bør klienten **UNDERSØGE** svarteksten, før den falder tilbage"; "Hvis teksten er tom eller ikke er en genkendt moderne JSON-RPC-fejl, skal der faldes tilbage til `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Gyldig `structuredContent` er `ok` i begge epoker. | "Servere **SKAL** levere strukturerede resultater, der overholder dette skema" ([værktøjer](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Med `--bad-output`returnerer den moderne klient det ugyldige indhold uden kontrol, så `Exercise` validerer det og rapporterer `failed` ("Ugyldigt struktureret indhold: ..."). Den ældre klient afviser det selv ("Validering af værktøjskaldets resultat mislykkedes"). Det ugyldige indhold er på wire, så værktøjet blev kørt. | "Klienter **BØR** validere strukturerede resultater i forhold til dette skema" (værktøjer) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | I begge epoker er `resources` og `get_alerts` værktøjet `unsupported`. Efter forbindelsen er etableret, er den eneste anmodning, der sendes, `tools/list`; hverken `resources/list` eller `tools/call` sendes af sted. | I praksis: ikke-understøttet og mislykket kræver forskellige løsninger; se [Ikke-understøttet er ikke mislykket](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java-sporvagten stemmer overens med Python-versionen for transskripterne i `../python/traces`: `before` er `legacy` ved `2025-11-25`, `after` passerer `requireModern()` uden `initialize`, og `fallback` er `legacy` efter et `-32601` probesvar. | I praksis: kontrollér hvert sprog mod ét transkript |
<!-- markdownlint-enable MD013 -->

## Observeret SDK-adfærd

Disse resultater stammer fra testkørsler den 2026-12-05 med Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 og Python 3.13.14 på Windows.

- **Ingen automatisk fallback.** Den moderne klient sender aldrig `initialize`, og
  du kan ikke ændre dens versionsliste: metoden `protocolVersions()` til builderen
  er package-private (`McpClient.java` L165), og listen har som standard værdien
  `[2026-07-28]` (L91). Den ældre klient sender altid `initialize`. For at
  understøtte begge epoker vælger din kode klienten, som `Negotiator` også gør.
- **Ingen automatisk probe.** Den moderne klient kalder `server/discover` kun når
  du kalder `discover()`. Uden den kan et kald til en gammel peer lykkes
  ubemærket, som `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` viser.
- **En manglende `resultType` tæller som `complete`.** Svaret fra 2025 har ingen
  `resultType`, og den moderne klient accepterer det. Den
  [Java-README til lektion 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  beskriver samme mangel.
- **Et `{}` svar afkodes som en `DiscoverResult`.** SDK'et udfylder standardværdier
  og logger en advarsel. `Negotiator` kontrollerer det rå svar for
  `supportedVersions`, så `{}` tæller som legacy.
- **Den moderne klient kontrollerer ikke `outputSchema`.** `Exercise` validerer
  `structuredContent` med SDK'ets egen `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Den ældre klient kontrollerer `outputSchema`** når du aktiverer
  `enableCallToolSchemaCaching(true)`. Derefter kaster den
  `IllegalArgumentException` ("Validering af værktøjskaldets resultat mislykkedes"). Med
  caching aktiveret sender den også `tools/list` inde i `initialize()`, hvilket er grunden til, at
  fallback-sporet slutter med `tools/list`.
- **`-32022` forsøges igen én gang** med den første af klientens versioner, som
  fejlens `supported` liste indeholder. Ellers kaster klienten
  `McpException`. `-32021` ankommer som `McpMissingClientCapabilityException`,
  en underklasse af `McpException`.
- **HTTP-fejl bevarer deres detaljer.** `McpHttpStatusException` har
  `statusCode()`, `headers()`, og `body()`, så du kan læse
  `WWW-Authenticate` udfordringen og starte godkendelsesflowet.
- **Den moderne stdio-transport kasserer linjer, der ikke er JSON-RPC**, så en
  defekt peer ser ud til at være tavs: proben slutter med
  `McpTimeoutException`.
- **En stdio-fallback genstarter peer'en.** De to klienter deler ikke en
  transport, så den ældre klient starter en ny proces. Over HTTP
  genbruger den URL'en.

## Forventet ikke-understøttet funktionalitet

Dette er funktioner, som Java SDK 2.2.0 ikke tilbyder. Testene betragter dem som
forventede, ikke som fejl:

- **En automatisk tilstand til begge epoker.** Pythons `mode="auto"` og TypeScripts
  `versionNegotiation: { mode: 'auto' }` har ingen Java-ækvivalent; dokumentationen
  findes i [Observeret SDK-adfærd](#observed-sdk-behavior). Derfor har
  Pythons `test_sdk_auto_mode_downgrades_on_a_bare_401` ingen Java-modpart
  : der findes ingen automatisk tilstand, der kan gå tilbage til en ældre protokol.
- **Valg af en protokolversion i den moderne klient.**
- **Validering af outputskema i den moderne klient.** `Exercise` gør det.
- **Afvisning af et manglende `resultType`.** Det afkodede resultat angiver ikke
  om feltet manglede, så sporvagten er den eneste kontrol.
- **Udvidelser, herunder Tasks.** Se
  [kortet](../../cards/java.md#tier-and-extensions).

## Det officielle SDK, ikke LangChain4j

Denne suite bruger `io.modelcontextprotocol.sdk:mcp`, det officielle Java-SDK på
den [SDK-listen](https://modelcontextprotocol.io/docs/sdk). LangChain4j er ikke
det officielle MCP-SDK, og et LangChain4j-eksempel demonstrerer ikke overensstemmelse med 2026-07-28
. Spring AI 2.1.0 bygger på det officielle SDK, men bruger stadig den
ældre protokol, medmindre du angiver `protocol: MODERN`; se
[kortet](../../cards/java.md#choose-the-library).

## IKKE VERIFICERET

- **Eksempel-CI.** Mappen er registreret i `.github/samples.json`, og
  `python .github/scripts/samples_ci.py --run` bestod lokalt (19 tests).
  Den er endnu ikke kørt i GitHub Actions. Maven-jobbet skal have Python på
  runneren for at starte peer'erne.
- **macOS og Linux.** Der blev kun kørt på Windows. Peer'erne og timeoutene
  afhænger ikke af operativsystemet, men loglinjerne kan være forskellige.
- **Spring AI `protocol: MODERN`.** Suiten bruger SDK'et direkte.
- **`-32022`, `-32020`, og `-32021` fra en rigtig peer.** Ingen fastfrosset peer sender
  dem, så disse tests bruger en stub-transport.
- **HTTP 5xx, 405, 3xx og HTTP-timeouts.** `Negotiator` behandler dem som et
  nedbrud (`PeerUnavailable`), men ingen fastfrosset peer sender dem, så ingen test
  dækker dem.
- **Den ugyldige linje i sporet.** Den moderne stdio-transport kasserer den
  før `RecordingTransport` ser den, så sporet kan ikke vise den.
- **`modern_peer.py`.** Det kræver Python-SDK'et. Denne suite bruger
  standardbiblioteket `auth_error_peer.py` med tokenet som den moderne peer, så
  du behøver ikke installere noget til Python.
- **Pythons øvrige kontroller.** `RegistrationTests` kontrollerer en Python-servers
  `x-mcp-header` registrering, og
  `test_fresh_captures_match_the_committed_traces` optager transskripterne igen
  med Python-SDK'et. Denne suite er kun klientbaseret og har ingen af delene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
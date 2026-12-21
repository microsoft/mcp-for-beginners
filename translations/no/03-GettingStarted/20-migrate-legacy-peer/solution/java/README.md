# Øvelse med gamle peers i Java

> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er Java-versjonen av leksjonens øvelse med gammel peer//moderne peer. Du
kobler den offisielle
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
til de samme frosne peerene som [Python-løsningen](../python/README.md) bruker,
og beviser deretter ut fra trafikken hvilken protokollrevisjon som ble kjørt. Den dekker bare kjernefunksjoner
Det finnes ingen øvelser med utvidelser for Java.

Java SDK 2.2.0 har ingen automatisk reservemekanisme. Den moderne klienten
(`io.modelcontextprotocol.modern.client`) snakker bare 2026-07-28 og sender aldri
sender `initialize`. Den eldre klienten (`io.modelcontextprotocol.client`)
snakker 2025-revisjonene og starter alltid med `initialize`. Ingen av dem
bytter til den andre. Derfor gjør denne løsningen nedgraderingen til et eksplisitt,
valgfritt valg, og testene viser at en klient som krever 2026-07-28
feiler tydelig med en gammel peer i stedet for å kjøre 2025-11-25 i det stille.

Les [leksjonen](../../README.md) og
[migreringskortet for Java](../../cards/java.md) først. De forklarer reglene som denne
testpakken kontrollerer.

## Forutsetninger

- Temurin JDK 25 (testet med 25.0.5.1+2) og Maven 3.9.x (testet med
  3.9.11).
- Python 3.10 eller nyere på maskinen din `PATH` som `python`. Peerene bruker bare
  Pythons standardbibliotek, så du trenger ikke å installere noe for dem. Hvis
  tolken din har et annet navn, angir du `PYTHON` miljøvariabelen, for
  eksempel `$env:PYTHON = "python3"`.

Prosjektet låser `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 for logging, og JUnit 6.1.3.

## Kjør testene

Fra denne mappen:

```powershell
mvn -B -ntp verify
```

Forvent `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` og
`BUILD SUCCESS` på omtrent 20 sekunder. Hver test starter sin egen peer-prosess
og stopper den når testen er ferdig. Hvis du vil kjøre én klasse, legger du til
`-Dtest=SilentDowngradeTest`.

Kjøringen skriver også ut noen SDK-logglinjer med vilje. Dette er forventet:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: en eldre peer svarte på sonderingen med `{}`.
- `Ignoring a malformed message from the server` og
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  den ugyldige peeren, slik den moderne og deretter den eldre transporten så den.
- `Tool call result validation failed`: den eldre klienten avviser
  `--bad-output`.
- `MCP server process failed with code 1`: Windows rapporterer denne avslutningskoden
  når den eldre klienten stopper en peer.

## Slik fungerer testpakken

Testpakken inneholder ingen MCP-server. Testene starter Python-peerene
fra `../python` med `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Hva den er |
| --- | --- |
| `auth_error_peer.py` | En streng stdio-server for 2026-07-28. `get_forecast` krever `WEATHER_TOKEN=let-me-in`, ellers returnerer den `-32010`. Den svarer `initialize` med `-32022`. Med tokenet er den den moderne peeren. |
| `legacy_peer.py` | En frosset stdio-server for 2025-11-25. `--discover-error` velger hvordan den svarer `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, eller forblir taus. |
| `broken_peer.py` | En død peer som er taus eller skriver ut søppel. |
| `http_peer.py` | En frosset Streamable HTTP-server for 2025-11-25 som svarer `server/discover` med 400, 401 eller 403. |
<!-- markdownlint-enable MD013 -->

Klassene i `src/main/java/com/microsoft/mcp/sample/migration` utfører
laboratoriearbeidet:

- `Negotiator` er tilkoblingspolicyen. Den sonderer med `server/discover`
  gjennom den moderne klienten og avgjør hvilken epoke det er, basert på svaret. Den går
  tilbake til den eldre klienten bare når `Options.allowLegacy()` er true.
  `Options.strict()` går aldri tilbake.
- `RecordingTransport` og `RecordingLegacyTransport` pakker inn SDK-ets egne
  transporter og registrerer hver JSON-RPC-melding i én `WireTrace`.
- `RevisionProof.prove()` avgjør utelukkende fra sporingen hvilken revisjon som ble kjørt.
  `requireModern()` kaster `SilentDowngrade` med mindre sporingen viser en
  vellykket `server/discover` og at hver senere forespørsel inneholdt `2026-07-28`
  i `_meta`. Bruk den som en CI-kontroll.
- `Exercise.tryTool()` og `tryResources()` returnerer en `Outcome`:
  `unsupported` når peeren ikke oppgir en funksjon eller viser et verktøy i listen
  (ingenting sendes), `failed` når en forespørsel ble sendt og feilet, eller `ok`.
- `NegotiationException` har én underklasse for hvert utfall av policyen:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, og `SilentDowngrade`. Testene kontrollerer typen, ikke bare
  at noe feilet.

### Slik registreres trafikken

Begge SDK-klientene tar imot en transport som du bygger og sender inn. Den moderne
`McpClientTransport` har én metode, `exchange()`, så `RecordingTransport`
registrerer hver forespørsel før den sender forespørselen videre til den faktiske transporten, og
registrerer hver melding som kommer tilbake. `RecordingLegacyTransport` gjør det
samme for den eldre `sendMessage()` og `connect()` metodene.

Hver melding en klient sender, går gjennom innpakningen, så listen over sendte
metoder er komplett. Når en test bekrefter at klienten sendte nøyaktig
`server/discover`, `tools/list`, og `tools/call`, beviser det at ingen
`initialize` ble sendt. Peeren trenger ikke å samarbeide.

## Hva hver test beviser

Testnavnene vises som `Class.method`. Hver klasse speiler Python-klassen
i [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) med navn som slutter på
`Tests` i stedet for `Test`. For eksempel `StdioCompatibilityTest` speiler
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Hva den beviser | Regel |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Mot den moderne peeren forhandler en streng klient `2026-07-28`. Klienten sender nøyaktig `server/discover`, `tools/list`, `tools/call`, så ingen `initialize`. `structuredContent` samsvarer med `outputSchema`, og `requireModern()` består. | En klient for begge epoker "**SHOULD** sondere med `server/discover` før den sender en annen forespørsel» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | En `-32022` som viser `2026-07-28` får SDK-et til å prøve på nytt `server/discover` én gang. Resultatet er moderne, uten reservemekanisme, selv når eldre versjoner er tillatt. Bruker en stubbtransport. | «Klienten **SHOULD** velge en versjon som begge støtter fra `supported` listen og prøve forespørselen på nytt» ([versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | En `-32022` som bare viser `2099-01-01` kaster `NoMutualVersion`, selv når eldre versjoner er tillatt. Bruker en stubb. | Versjonering: «eller vis en feil for brukeren hvis ingen kompatibel versjon finnes»; stdio: «Ikke **gå** tilbake til `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` og `-32021` kast `ModernPeer`. Bruker en stubb. | «en gjenkjent moderne JSON-RPC-feil ... identifiserer en moderne server» ([versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, og `{}` går alle tilbake til `initialize` ved `2025-11-25` når eldre versjoner er tillatt. Sporingen er `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, og `requireModern()` avviser den som `legacy`. | «Reservemekanismen **MUST NOT** være knyttet til én bestemt feilkode» (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Hvis det ikke kommer noe svar innen tidsavbruddet på 1 sekund for sonderingen, går klienten tilbake når det er tillatt. En streng klient kaster `DowngradeRefused` («intet svar på server/discover innen 1 s») i stedet. | «svarer ikke innen rimelig tid: serveren er gammel» (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | En taus peer eller en peer som sender søppel, fører til at `PeerUnavailable` kastes innen 7 sekunder, selv etter en reservemekanisme. Sporingen forblir `unproven`. | Praksis: sett en øvre grense for all venting |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | En streng klient mot `legacy_peer` (`-32601` og `-32000`) kaster `DowngradeRefused` med meldingen «server/discover mislyktes med -32601 (Metoden finnes ikke). Peeren kan være en 2025-11-25-server, men denne klienten krever 2026-07-28 og går ikke tilbake til initialize.» Bare `server/discover` ble sendt. | Moderne klient mot eldre server: «På stdio **SHOULD** sende `server/discover` først for å feile deterministisk; klienten viser deretter brukeren en konkret feil som kan løses» ([versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | En enkel moderne klient uten sondering sender `tools/call` til `legacy_peer`. Peeren kjører den etter 2025-reglene, og SDK-et returnerer prognosen uten feil. Bare `requireModern()` merker: «sporingen viser ubevist: forespørsler fikk svar, men ingen håndtrykk eller oppdagelse lyktes». | sondering er fortsatt **RECOMMENDED**: noen eldre servere ... ville behandlet en epoke-uklar metode (som `tools/call`) med semantikk for eldre versjoner» (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK-ets eldre klient sender `initialize` og `notifications/initialized` og får `2025-11-25`. Du får bare 2025 ved å velge den pakken. `requireModern()` avviser fortsatt sporingen som `legacy`. | Praksis: gjør nedgraderingen til et synlig valg |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | En sporing der både `server/discover` og `initialize` lyktes, beviser `conflict`, og `requireModern()` avviser den. | Praksis: laboratoriets sporingskontroll |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` ved sonderingen (`--guard-discover`) kaster `PermissionDenied`, selv når eldre versjoner er tillatt. | Laboratoriets bevisste avvik fra spesifikasjonens ordlyd; se [Bestem når du skal gå tilbake](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Uten tokenet forblir epoken moderne, og `get_forecast` er `failed` med «JSON-RPC-feil -32010: Tillatelse avslått: angi WEATHER_TOKEN". `requireModern()` består fortsatt. | Praksis: rett opp legitimasjonen, ikke gå ned i versjon |
| `PermissionTest.http401And403NeverTriggerDowngrade` | HTTP 401 og 403 ved sonderingen fører til at `PermissionDenied`kastes, og bare `server/discover` ble sendt. SDK-ets `McpHttpStatusException` beholder `WWW-Authenticate` utfordringen (`resource_metadata=` eller `insufficient_scope`). | Praksis: 401 og 403 kommer fra [autorisasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ikke versjonering |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | En tom 400 får en streng klient til å kaste et unntak `DowngradeRefused`. Når legacy er tillatt, faller legacy HTTP-klienten tilbake til samme URL, og `get_forecast` fungerer helt uten legitimasjon. Derfor er tilbakefallet valgfritt. | «For `400 Bad Request`, bør klienten **BØR** undersøke svarinnholdet før den faller tilbake»; «Hvis innholdet er tomt eller ikke er en gjenkjent moderne JSON-RPC-feil, fall tilbake til `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Gyldig `structuredContent` er `ok` gyldig i begge epoker. | «Servere **MÅ** levere strukturerte resultater som samsvarer med dette skjemaet» ([verktøy](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Med `--bad-output`returnerer den moderne klienten det ugyldige innholdet ukontrollert, slik at `Exercise` validerer det og rapporterer `failed` («Ugyldig strukturert innhold: ...»). Legacy-klienten avviser det selv («Validering av verktøykallresultat mislyktes»). Det ugyldige innholdet ble sendt over nettet, så verktøyet ble kjørt. | «Klienter **BØR** validere strukturerte resultater mot dette skjemaet» (verktøy) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | I begge epoker `resources` og `get_alerts` verktøyet er `unsupported`. Etter tilkobling er den eneste forespørselen som sendes `tools/list`; verken `resources/list` eller `tools/call` sendes. | I praksis: manglende støtte og feil krever ulike løsninger; se [Mangler støtte betyr ikke at det har oppstått en feil](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Javas sporingsvakt er enig med Pythons for transkripsjonene i `../python/traces`: `before` er `legacy` ved `2025-11-25`, `after` består `requireModern()` uten `initialize`, og `fallback` er `legacy` etter et `-32601` probesvar. | I praksis: test hvert språk mot én transkripsjon |
<!-- markdownlint-enable MD013 -->

## Observert SDK-atferd

Disse resultatene kommer fra testkjøringer 2026-12-05 med Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 og Python 3.13.14 på Windows.

- **Ingen automatisk tilbakefall.** Den moderne klienten sender aldri `initialize`, og
  du kan ikke endre versjonslisten: builder-metoden `protocolVersions()` builder-metoden
  er package-private (`McpClient.java` L165), og listen har som standard
  `[2026-07-28]` (L91). Legacy-klienten sender alltid `initialize`. For å
  støtte begge epoker velger koden din klienten, slik `Negotiator` også gjør.
- **Ingen automatisk probe.** Den moderne klienten kaller `server/discover` bare når
  du kaller `discover()`. Uten dette kan et kall til en gammel motpart lykkes
  i det stille, slik `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` viser.
- **En manglende `resultType` regnes som `complete`.** Svaret fra 2025 har ingen
  `resultType`, og den moderne klienten godtar det. Den
  [Java README-en for leksjon 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  beskriver det samme gapet.
- **Et `{}` svar dekodes som et `DiscoverResult`.** SDK-et fyller inn standardverdier
  og logger en advarsel. `Negotiator` kontrollerer råsvaret for
  `supportedVersions`, så `{}` regnes som legacy.
- **Den moderne klienten kontrollerer ikke `outputSchema`.** `Exercise` validerer
  `structuredContent` med SDK-ets egen `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Legacy-klienten kontrollerer `outputSchema`** når du aktiverer
  `enableCallToolSchemaCaching(true)`. Deretter kaster den
  `IllegalArgumentException` («Validering av verktøykallresultat mislyktes»). Når
  bufring er slått på, sender den også `tools/list` inni `initialize()`, og derfor
  ender sporet for tilbakefallet med `tools/list`.
- **`-32022` prøves på nytt én gang** med den første av klientens versjoner som
  feilens `supported` liste inneholder. Ellers kaster klienten
  `McpException`. `-32021` kommer som `McpMissingClientCapabilityException`,
  en underklasse av `McpException`.
- **HTTP-feil beholder detaljene sine.** `McpHttpStatusException` har
  `statusCode()`, `headers()`, og `body()`, slik at du kan lese
  `WWW-Authenticate` utfordringen og starte autentiseringsflyten.
- **Den moderne stdio-transporten forkaster linjer som ikke er JSON-RPC**, slik at en
  motpart med ugyldige data ser ut som en som er taus: proben ender med
  `McpTimeoutException`.
- **Et stdio-tilbakefall starter motparten på nytt.** De to klientene deler ikke en
  transport, så legacy-klienten starter en ny prosess. Over HTTP
  bruker den samme URL på nytt.

## Forventet manglende støtte

Dette er funksjoner Java SDK 2.2.0 ikke tilbyr. Testene behandler dem som
forventet, ikke som feil:

- **En automatisk modus for begge epokene.** Pythons `mode="auto"` og TypeScripts
  `versionNegotiation: { mode: 'auto' }` har ingen tilsvarende funksjon i Java;
  dokumentasjonen finnes under [Observert SDK-atferd](#observed-sdk-behavior). Derfor
  har Pythons `test_sdk_auto_mode_downgrades_on_a_bare_401` ingen Java-motpart: det finnes ingen automatisk modus som kan gå tilbake.
  motstykke: det finnes ingen automatisk modus som kan gå tilbake.
- **Valg av protokollversjon i den moderne klienten.**
- **Validering av utdataskjema i den moderne klienten.** `Exercise` gjør dette.
- **Avvisning av en manglende `resultType`.** Det dekodede resultatet angir ikke
  om feltet manglet, så sporingsvakten er den eneste kontrollen.
- **Utvidelser, inkludert Tasks.** Se
  [kortet](../../cards/java.md#tier-and-extensions).

## Det offisielle SDK-et, ikke LangChain4j

Denne testpakken bruker `io.modelcontextprotocol.sdk:mcp`, det offisielle Java SDK-et på
den [SDK-listen](https://modelcontextprotocol.io/docs/sdk). LangChain4j er ikke
det offisielle MCP-SDK-et, og et LangChain4j-eksempel viser ikke samsvar med spesifikasjonen per 2026-07-28
Spring AI 2.1.0 bygger på det offisielle SDK-et, men bruker fortsatt den
legacy-protokollen med mindre du angir `protocol: MODERN`; se
[kortet](../../cards/java.md#choose-the-library).

## IKKE VERIFISERT

- **Eksempel-CI.** Mappen er registrert i `.github/samples.json`, og
  `python .github/scripts/samples_ci.py --run` bestod lokalt (19 tester).
  Den har ennå ikke kjørt i GitHub Actions. Maven-jobben trenger Python på
  runneren for å starte motpartene.
- **macOS og Linux.** Bare Windows er testet. Motpartene og tidsavbruddene er ikke
  OS-avhengige, men logglinjene kan være forskjellige.
- **Spring AI `protocol: MODERN`.** Testpakken bruker SDK-et direkte.
- **`-32022`, `-32020`, og `-32021` fra en ekte motpart.** Ingen fastfrosset motpart sender
  dem, så disse testene bruker en transportstub.
- **HTTP 5xx, 405, 3xx og HTTP-tidsavbrudd.** `Negotiator` behandler dem som et
  avbrudd (`PeerUnavailable`), men ingen fastfrosset motpart sender dem, så ingen test
  dekker dem.
- **Den ugyldige linjen i sporet.** Den moderne stdio-transporten forkaster den
  før `RecordingTransport` ser den, så sporet kan ikke vise den.
- **`modern_peer.py`.** Den krever Python SDK-et. Denne testpakken bruker
  standardbiblioteket `auth_error_peer.py` med tokenet som den moderne motparten, så
  trenger du ikke å installere noe for Python.
- **Pythons øvrige kontroller.** `RegistrationTests` kontrollerer en Python-servers
  `x-mcp-header` registrering, og
  `test_fresh_captures_match_the_committed_traces` tar opp transkripsjonene på nytt
  med Python SDK-et. Denne testpakken er bare for klienter og har ingen av delene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
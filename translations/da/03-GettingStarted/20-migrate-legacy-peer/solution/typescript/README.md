# Øvelse med peers fra en ældre version i TypeScript

> Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er TypeScript-versionen af lektionens øvelse med peers fra en ældre version og/en nyere version.
Du forbinder den officielle TypeScript-klient med de samme fastlåste peers, som
[Python-løsningen](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) bruger, og beviser derefter ud fra netværkstrafikken, hvilken protokolrevision der
blev brugt. Testene viser, hvornår SDK 2.4.0 falder tilbage til 2025-11-25, hvornår
det afviser forbindelsen, og hvordan du får en lydløs nedgradering til at fejle.

Læs [lektionen](../../README.md) og
[migrationskortet til TypeScript](../../cards/typescript.md) først. De forklarer de
regler, som denne testsuite kontrollerer.

## Det skal du bruge

- Node.js 26.14.0.
- Python 3.10 eller nyere på din `PATH` som `python`. Peers bruger kun
  Pythons standardbibliotek, så du behøver ikke installere noget til dem. Hvis din
  fortolker hedder `python3`, skal du angive `PYTHON=python3` før du kører
  testene.

Klienten er `@modelcontextprotocol/client` fastlåst til 2.4.0. TypeScript er
fastlåst til 6.0.3 og `@types/node` til 26.0.0. Den `cross-spawn` overstyrer
den upstream-udgivelses-commit, 7.1.1, med `f408280b07671b1c24d22c7282259016da80403a`,
den samme konvention for repositories, som [løsningen med en tilstandsløs kerne](../../../17-stateless-core/solution/typescript/README.md)
bruger. npm kontrollerer arkivintegriteten i lockfilen.

## Kør testene

Fra denne mappe:

```powershell
npm ci
npm run build
npm test
```

Forvent `tests 30`, `pass 30` og `fail 0` på under 15 sekunder. Hver test
starter sin egen peer-proces og stopper den, når testen slutter.

## Sådan fungerer testsuiten

Testene indeholder ikke en MCP-server. De starter Python-peers fra
`../python` med `python <peer>.py`:

| Peer | Hvad den er |
| --- | --- |
| `auth_error_peer.py` | En streng stdio-server fra 2026-07-28. `get_forecast` kræver `WEATHER_TOKEN=let-me-in`, ellers returnerer den `-32010`. Den svarer `initialize` med `-32022`. |
| `legacy_peer.py` | En fastlåst stdio-server fra 2025-11-25. `--discover-error` vælger, hvordan den svarer `server/discover`. |
| `broken_peer.py` | En død peer, der er tavs eller skriver vrøvl. |
| `http_peer.py` | En fastlåst Streamable HTTP-server fra 2025-11-25, der svarer `server/discover` med 400, 401 eller 403. |

Hjælpefunktionerne i `src` udfører laboratoriets arbejde:

- `trace.ts` registrerer alle JSON-RPC-meddelelser via stdio (`recordTransport`) eller
  HTTP (`recordingFetch`). `proveRevision()` afgør alene ud fra sporingen
  hvilken revision der blev brugt. `requireModern()` kaster en fejl `SilentDowngradeError` medmindre
  sporingen viser en vellykket `server/discover` og alle efterfølgende anmodninger
  indeholdt `2026-07-28` i `_meta`. Brug den som en CI-vagt.
- `peers.ts` starter peers. `InPlaceStdioClientTransport` er en tom
  underklasse af `StdioClientTransport`. SDK 2.4.0 kører stdio-proben på en
  kortlivet søskendeproces kun for basisklassen, så underklassen holder
  proben på sessionens proces, hvor sporingen kan se den.
- `outcomes.ts` rapporterer `unsupported` når peer'en ikke annoncerer en
  kapabilitet eller viser et værktøj på listen, uden at sende anmodningen. Den rapporterer
  `failed` når en anmodning blev sendt og fejlede.
- `policy.ts` indeholder laboratoriets tilladelsesregel, beskrevet i
  [SDK-adfærd observeret i praksis](#observed-sdk-behavior).

## Hvad hver test beviser

Testnavne vises som `suite > test`.

| Test | Hvad den beviser | Regel |
| --- | --- | --- |
| en peer fra 2026-07-28 i automatisk tilstand > finder 2026-07-28, sender aldrig initialize og modtager skemavalideret struktureret indhold | `mode: 'auto'` giver `getProtocolEra() === 'modern'` og `2026-07-28`. Sporingen er `server/discover`, `tools/list`, `tools/call`, hver anmodning indeholder `2026-07-28` i `_meta`, og `requireModern()` består. | stdio: en klient med understøttelse af to epoker "**BØR** undersøge med `server/discover` før nogen anden anmodning sendes" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| en peer fra 2026-07-28 i automatisk tilstand > undersøger på en søskendeproces med basisklassens StdioClientTransport, så sessionens sporing ikke kan bevise epoken | Med basisklassens `StdioClientTransport`begynder sessionens sporing ved `tools/list`, så `proveRevision()` siger `unproven` og `requireModern()` kaster en fejl, selvom `getProtocolEra()` siger `modern`. | Øvelse: Bevis epoken ud fra en optaget netværkstrafik |
| en peer fra 2025-11-25 i automatisk tilstand > falder tilbage til initialize, når serverens/discover giver method-not-found, invalid-params, en implementeringsdefineret fejl eller et tomt resultat (4 test) | `-32601`, `-32602`, `-32000` og et tomt resultat falder alle tilbage til `initialize` ved `2025-11-25`. Kaldet fungerer stadig, og `requireModern()` kaster en fejl. | stdio: "Tilbagefaldet **MÅ IKKE** være knyttet til én bestemt fejlkode" |
| en peer fra 2025-11-25 i automatisk tilstand > viser initialize, men ikke proben, når basisklassens StdioClientTransport undersøger på en søskendeproces | Med søskendeproben viser sessionens sporing `initialize` og `notifications/initialized` og ingen `server/discover`. | Øvelse, som ovenfor |
| en lydløs nedgradering fejler > fastlåst tilstand afviser en peer fra 2025-11-25 før initialize | `{ pin: '2026-07-28' }` afviser med `SdkError` kode `EraNegotiationFailed`. Kun `server/discover` blev sendt. | [Versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): moderne klient mod gammel server: "På stdio **BØR** sende `server/discover` først for at fejle deterministisk" |
| en lydløs nedgradering fejler > fastlåst tilstand med en søskendeprobe starter aldrig sessionens egen proces | Med søskendeproben fejler fastlåst tilstand, før sessionens proces sender noget. | Versionering, som ovenfor |
| en lydløs nedgradering fejler > standardtilstanden bruger 2025-11-25 uden probe, og sporingsvagten fanger det | Standardtilstanden (`'legacy'`) sender `initialize` først, opretter forbindelse med `2025-11-25`, og kaldet fungerer. Kun `requireModern()` opdager det. | Øvelse: laboratoriets sporingsvagt |
| en lydløs nedgradering fejler > standardtilstanden fejler tydeligt over for en peer, der kun understøtter 2026-07-28 | Den strenge peer afviser `initialize` med `UnsupportedProtocolVersionError` (`-32022`) og `supported: ['2026-07-28']`, så `connect()` afviser forbindelsen. | [Versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): en gammel klient mod en moderne server fejler, og fejlkoden er implementeringsdefineret. En server, der kun understøtter moderne versioner, "**BØR** angive de protokolversioner, den understøtter, i enhver fejl, den returnerer til en `initialize` anmodning" |
| en peer, der aldrig besvarer proben > betragtes som gammel på stdio efter probe-timeout på 500 ms i automatisk tilstand | Intet svar inden for `probe.timeoutMs` falder tilbage til `initialize`. | stdio: "svarer ikke inden for en rimelig timeout: serveren er gammel" |
| en peer, der aldrig besvarer proben > fejler i fastlåst tilstand i stedet for at falde tilbage | Den samme tavshed afvises med `EraNegotiationFailed` i fastlåst tilstand. | Versionering, som ovenfor: fejl deterministisk |
| en peer, der aldrig besvarer proben > fejler inden for tidsgrænsen, når peer'en er (tavs eller sender vrøvl) | En død peer afvises med `SdkError` kode `RequestTimeout` inden for tidsgrænserne for probe og anmodning. Sporingen forbliver `unproven`. | Øvelse: sæt en tidsgrænse for alle ventetider |
| godkendelse vælger aldrig en epoke over Streamable HTTP > en 401 på proben afviser forbindelsen() og sender aldrig initialize | En 401 afvises med `SdkHttpError` kode `ClientHttpAuthentication`, status 401. Den eneste HTTP-udveksling er proben. | Øvelse: 401 og 403 skyldes [godkendelse](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ikke versionering |
| godkendelse vælger aldrig en epoke over Streamable HTTP > en 403 med insufficient_scope udløses som InsufficientScopeError og sender aldrig initialize | En 403 med `WWW-Authenticate: Bearer error="insufficient_scope"` afvises med `InsufficientScopeError`, hvilket ikke er en `SdkError`. Ingen `initialize`. | Som ovenfor |
| godkendelse vælger aldrig en epoke over Streamable HTTP > en 403 uden yderligere oplysninger på proben afvises med ClientHttpForbidden | En 403 uden denne header afvises med `SdkHttpError` kode `ClientHttpForbidden`. Testen besvarer proben med en lokal `fetch` stub. | Som ovenfor |
| et nedbrud er ikke evidens for en epoke over Streamable HTTP > en 500 på proben afvises med EraNegotiationFailed | En 500 afvises med `SdkHttpError` kode `EraNegotiationFailed`, status 500. Bruger en stub. | Øvelse: et nedbrud er ikke evidens for en epoke |
| et nedbrud er ikke evidens for en epoke over Streamable HTTP > intet svar inden for probe-timeout afvises med RequestTimeout | En probe, der hænger, afvises med `SdkError` kode `RequestTimeout` over HTTP. Den falder ikke tilbage. Bruger en stub. | Som ovenfor |
| en tom 400 på proben > falder tilbage til 2025-11-25 i automatisk tilstand | En tom 400 falder tilbage til `initialize`, hvorefter `tools/list` og `tools/call` fungerer. | Streamable HTTP: ved 400 bør klienten "**BØR** undersøge svarteksten"; en tom svartekst betyder "fald tilbage til `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| en tom 400 på proben > fejler i fastlåst tilstand i stedet for at falde tilbage | Den samme 400 afvises med `EraNegotiationFailed` i fastlåst tilstand. | Som ovenfor |
| ikke-understøttet er ikke det samme som fejlet > rapporterer en manglende kapabilitet og et manglende værktøj som ikke-understøttet uden at sende dem | `resources` og `get_alerts` er `unsupported`. Hverken `resources/list` eller `tools/call` sendes. | Øvelse: ikke-understøttet og fejlet kræver forskellige løsninger |
| en tilladelsesfejl er en fejl, aldrig en grund til at nedgradere > et afvist tools/kald markeres som fejlet, og sessionen forbliver på 2026-07-28 | `-32010` ved `tools/call` er `failed`, epoken forbliver `modern`, og ingen `initialize` sendes. Med tokenet bliver kaldet `ok`. | Øvelse: ret legitimationsoplysningerne, nedgrader aldrig |
| en tilladelsesfejl er en fejl, aldrig en grund til at nedgradere > SDK 2.4.0's automatiske tilstand læser en afvist stdio-probe som en gammel version og sender initialize | Med `--guard-discover`får proben `-32010`, og `'auto'` sender `initialize` alligevel. Registrerer SDK-adfærd. | stdio, efter ordlyden: "enhver anden fejl ... serveren er gammel" |
| en tilladelsesfejl er en fejl, aldrig en grund til at nedgradere > laboratoriets vagt stopper en afvist stdio-probe før initialize | `refusePermissionFallback()` afviser `connect()` med `PermissionDeniedError` før `initialize` sendes. | Øvelse: laboratoriets bevidste afvigelse fra ordlyden |
| en tilladelsesfejl er en fejl, aldrig en grund til at nedgradere > fastlåst tilstand stopper også en afvist stdio-probe før initialize | Fastlåst tilstand afviser med `EraNegotiationFailed`, og kun `server/discover` blev sendt. | Versionering, som ovenfor: fejl deterministisk |
| struktureret indhold, der bryder outputskemaet > afvises af klienten og rapporteres som mislykket (moderne, ældre) | Med `--bad-output`, `callTool()` kaster `ProtocolError` `-32602` "Struktureret indhold stemmer ikke overens med værktøjets outputskema", i begge epoker. Det ugyldige indhold er på ledningen, så værktøjet blev kørt. | [Værktøjer](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Servere **SKAL** levere strukturerede resultater, der overholder dette skema" og "Klienter **BØR** validere strukturerede resultater i forhold til dette skema" |
| struktureret indhold, der bryder outputskemaet > kontrolleres ikke af SDK 2.4.0, når callTool() kører før listTools() | Uden et tidligere `listTools()`, `callTool()` returnerer det det ugyldige indhold uden fejl. Dokumenterer SDK-adfærd. | Samme som ovenfor |

## Observeret SDK-adfærd

Disse resultater stammer fra testkørslerne den 2026-12-05 med SDK 2.4.0, Node.js 26.14.0
og Python 3.13.14 på Windows.

- **stdio-proben kører i en søsterproces.** Grundklassen
  `StdioClientTransport` undersøger i en kortlivet anden proces, så din
  sessions sporing viser aldrig `server/discover`. Brug en underklasse, såsom
  `InPlaceStdioClientTransport`, hvis du har brug for proben i samme sporing.
- **Godkendelse over HTTP vælger aldrig en epoke.** En 401 giver
  `SdkHttpError(ClientHttpAuthentication)` og en nøgen 403 giver
  `SdkHttpError(ClientHttpForbidden)`. En 403 med
  `error="insufficient_scope"` giver `InsufficientScopeError` i stedet: transportens
  sti til opgradering af scope kaster den, når du ikke har konfigureret en
  OAuth-udbyder, og fejlen når `connect()` uændret. Håndter begge, hvis
  du håndterer 403. Python SDK 2.3.0 falder tilbage ved en nøgen 401; TypeScript SDK
  2.4.0 gør ikke.
- **En tilladelsesfejl på stdio-proben vælger en epoke.** `'auto'`
  behandler `-32010` som enhver anden ukendt fejl og sender `initialize`.
  Det følger ordlyden af stdio-reglen, men skjuler det egentlige problem.
  Brug pin-tilstand eller en vagt såsom `refusePermissionFallback()`.
- **Outputvalidering kræver en varm cache.** `callTool()` kontrollerer
  `structuredContent` i forhold til den `outputSchema` der blev cachet af et tidligere
  `listTools()`, i begge epoker. Uden det kald validerer den ikke. Det er
  derfor `tryTool()` opremser værktøjer først.
- **En død stdio-modpart når frem til `initialize`.** Stilhed på stdio-proben
  betyder ældre, så `'auto'` sender `initialize` og får derefter timeout med
  `RequestTimeout`. Send `{ timeout }` til `connect()` for at sætte en grænse for ventetiden.

## Ikke dækket

**IKKE VERIFICERET:**

- **Linux og macOS.** Pakken blev kun kørt på Windows. Eksempelvis kører CI den på
  Linux, men ingen CI-kørsel har udført den endnu.
- **Den `-32022` korrigerende gentagelse.** kontrollerer, at en klient
  prøver én gang til med en fælles version efter `-32022`. Denne port gør ikke dette, fordi
  den ville kræve en klient, der først tilbyder en ukendt version. SDK'ets
  `supportedProtocolVersions` mulighed kunne måske tillade det, men det blev ikke afprøvet.
- **`-32020` og `-32021` på proben.** Ingen fastfrossen modpart sender dem, så
  SDK'ets håndtering af dem blev ikke kørt.
- **Offentlig `npm ci`.** lockfilen registrerer den interne npm-proxy, som de
  andre indsendte lockfiler bruger. `npm ci` fra det offentlige register blev ikke
  kørt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
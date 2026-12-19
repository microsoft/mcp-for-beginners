# Øvelse med eldre peers i TypeScript

> Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er TypeScript-versjonen av leksjonens øvelse med eldre peers og/moderne peers.
Du kobler den offisielle TypeScript-klienten til de samme fastlåste peer-ene som
[Python-løsningen](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) bruker, og beviser deretter ut fra trafikken hvilken protokoll
revisjon som ble kjørt. Testene viser hvor SDK 2.4.0 faller tilbake til 2025-11-25, hvor
den avviser, og hvordan du får en stille nedgradering til å feile.

Les [leksjonen](../../README.md) og
[TypeScript-migreringskortet](../../cards/typescript.md) først. De forklarer
reglene denne testserien kontrollerer.

## Dette trenger du

- Node.js 26.14.0.
- Python 3.10 eller nyere på din `PATH` som `python`. Peer-ene bruker bare
  standardbiblioteket i Python, så du trenger ikke å installere noe for dem. Hvis
  tolkeren din heter `python3`, angi `PYTHON=python3` før du kjører
  testene.

Klienten er `@modelcontextprotocol/client` låst til 2.4.0. TypeScript er
låst til 6.0.3 og `@types/node` til 26.0.0. Overstyringen `cross-spawn` låser
den oppstrømsutgitte commit-en 7.1.1 i `f408280b07671b1c24d22c7282259016da80403a`,
samme repository-konvensjon som [den tilstandsløse kjerneløsningen](../../../17-stateless-core/solution/typescript/README.md)
bruker. npm kontrollerer arkivintegriteten i lockfilen.

## Kjør testene

Fra denne mappen:

```powershell
npm ci
npm run build
npm test
```

Forvent `tests 30`, `pass 30` og `fail 0` på under 15 sekunder. Hver test
starter sin egen peer-prosess og stopper den når testen er ferdig.

## Slik fungerer testserien

Testene inkluderer ikke en MCP-server. De starter Python-peer-ene fra
`../python` med `python <peer>.py`:

| Peer | Hva den er |
| --- | --- |
| `auth_error_peer.py` | En streng stdio-server for 2026-07-28. `get_forecast` krever `WEATHER_TOKEN=let-me-in`, ellers returnerer den `-32010`. Den svarer `initialize` med `-32022`. |
| `legacy_peer.py` | En fastlåst stdio-server for 2025-11-25. `--discover-error` velger hvordan den svarer `server/discover`. |
| `broken_peer.py` | En død peer som er stille eller skriver søppel. |
| `http_peer.py` | En fastlåst Streamable HTTP-server for 2025-11-25 som svarer `server/discover` med 400, 401 eller 403. |

Hjelperne i `src` utfører arbeidet i laben:

- `trace.ts` registrerer hver JSON-RPC-melding, over stdio (`recordTransport`) eller
  HTTP (`recordingFetch`). `proveRevision()` avgjør ut fra sporet alene
  hvilken revisjon som ble kjørt. `requireModern()` kaster et unntak `SilentDowngradeError` med mindre
  sporet viser en vellykket `server/discover` og hver senere forespørsel
  inneholdt `2026-07-28` i `_meta`. Bruk den som en CI-kontroll.
- `peers.ts` starter peer-ene. `InPlaceStdioClientTransport` er en tom
  underklasse av `StdioClientTransport`. SDK 2.4.0 kjører stdio-proben i en
  kortlivet søsterprosess bare for basisklassen, så underklassen holder
  proben i sesjonens prosess, der sporet kan fange den opp.
- `outcomes.ts` rapporterer `unsupported` når peer-en ikke annonserer en
  funksjon eller lister opp et verktøy, uten å sende forespørselen. Den rapporterer
  `failed` når en forespørsel ble sendt og feilet.
- `policy.ts` inneholder labens tillatelsesregel, beskrevet i
  [Observert SDK-atferd](#observed-sdk-behavior).

## Hva hver test beviser

Testnavnene vises som `suite > test`.

| Test | Hva den beviser | Regel |
| --- | --- | --- |
| en peer for 2026-07-28 i auto-modus > oppdager 2026-07-28, sender aldri initialize og får skjemagyldig strukturert innhold | `mode: 'auto'` gir `getProtocolEra() === 'modern'` og `2026-07-28`. Sporet er `server/discover`, `tools/list`, `tools/call`, hver forespørsel inneholder `2026-07-28` i `_meta`, og `requireModern()` består. | stdio: en klient for begge epoker "**BØR** sende probe med `server/discover` før den sender andre forespørsler" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| en peer for 2026-07-28 i auto-modus > kjører proben i en søsterprosess med base StdioClientTransport, så sesjonssporet kan ikke bevise epoken | Med base `StdioClientTransport`, starter sesjonssporet ved `tools/list`, så `proveRevision()` sier `unproven` og `requireModern()` kaster et unntak, selv om `getProtocolEra()` sier `modern`. | Praksis: bevis epoken ut fra trafikk du har registrert |
| en peer for 2025-11-25 i auto-modus > faller tilbake til initialize når serverens/discover får method-not-found, invalid-params, implementasjonsdefinert eller tomt resultat (4 tester) | `-32601`, `-32602`, `-32000` og et tomt resultat faller alle tilbake til `initialize` ved `2025-11-25`. Kallet fungerer fortsatt, og `requireModern()` kaster et unntak. | stdio: «Tilbakefallet **MÅ IKKE** være knyttet til én bestemt feilkode» |
| en peer for 2025-11-25 i auto-modus > viser initialize, men ikke proben, når base StdioClientTransport kjører proben i en søsterprosess | Med søsterproben viser sesjonssporet `initialize` og `notifications/initialized` og ingen `server/discover`. | Praksis, som ovenfor |
| en stille nedgradering feiler > pin-modus avviser en peer for 2025-11-25 før initialize | `{ pin: '2026-07-28' }` avviser med `SdkError` kode `EraNegotiationFailed`. Bare `server/discover` ble sendt. | [Versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): moderne klient mot eldre server: «På stdio BØR klienter **BØR** sende `server/discover` først for å feile på en forutsigbar måte» |
| en stille nedgradering feiler > pin-modus med en søsterprobe starter aldri sesjonens egen prosess | Med søsterproben feiler pin-modus før sesjonsprosessen sender noe. | Versjonering, som ovenfor |
| en stille nedgradering feiler > standardmodusen bruker 2025-11-25 uten probe, og sporkontrollen fanger det opp | Standardmodusen (`'legacy'`) sender `initialize` først, kobler til med `2025-11-25`, og kallet fungerer. Bare `requireModern()` legger merke til det. | Praksis: labens sporkontroll |
| en stille nedgradering feiler > standardmodusen feiler tydelig mot en peer som bare støtter 2026-07-28 | Den strenge peer-en avviser `initialize` med `UnsupportedProtocolVersionError` (`-32022`) og `supported: ['2026-07-28']`, så `connect()` avviser. | [Versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): en eldre klient mot en moderne server feiler, og feilkoden er implementasjonsdefinert. En server som bare støtter moderne versjoner "**BØR** oppgi protokollversjonene den støtter i eventuelle feilmeldinger den returnerer til en `initialize` forespørsel» |
| en peer som aldri svarer på proben > regnes som eldre på stdio etter tidsavbruddet på 500 ms for proben i auto-modus | Ingen svar innen `probe.timeoutMs` faller tilbake til `initialize`. | stdio: «svarer ikke innen rimelig tid: serveren er eldre» |
| en peer som aldri svarer på proben > feiler i pin-modus i stedet for å falle tilbake | Den samme stillheten avvises med `EraNegotiationFailed` i pin-modus. | Versjonering, som ovenfor: feile på en forutsigbar måte |
| en peer som aldri svarer på proben > feiler innen tidsgrensen når peer-en er død (stille, søppel) | En død peer avvises med `SdkError` kode `RequestTimeout` innen tidsavbruddene for probe og forespørsel. Sporet forblir `unproven`. | Praksis: sett en grense for all venting |
| autentisering velger aldri en epoke over Streamable HTTP > en 401 på proben avviser tilkoblingen() og sender aldri initialize | En 401 avvises med `SdkHttpError` kode `ClientHttpAuthentication`, status 401. Den eneste HTTP-utvekslingen er proben. | Praksis: 401 og 403 skyldes [autorisasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ikke versjonering |
| autentisering velger aldri en epoke over Streamable HTTP > en 403 med insufficient_scope utløser InsufficientScopeError og sender aldri initialize | En 403 med `WWW-Authenticate: Bearer error="insufficient_scope"` avvises med `InsufficientScopeError`, som ikke er en `SdkError`. Ingen `initialize`. | Samme som ovenfor |
| autentisering velger aldri en epoke over Streamable HTTP > en naken 403 på proben avvises med ClientHttpForbidden | En 403 uten den overskriften avvises med `SdkHttpError` kode `ClientHttpForbidden`. Testen svarer på proben med en lokal `fetch` stub. | Samme som ovenfor |
| et avbrudd er ikke bevis på epoke over Streamable HTTP > en 500 på proben avvises med EraNegotiationFailed | En 500 avvises med `SdkHttpError` kode `EraNegotiationFailed`, status 500. Bruker en stub. | Praksis: et avbrudd er ikke bevis på epoke |
| et avbrudd er ikke bevis på epoke over Streamable HTTP > manglende svar innen probens tidsavbrudd avvises med RequestTimeout | En probe som henger, avvises med `SdkError` kode `RequestTimeout` over HTTP. Den faller ikke tilbake. Bruker en stub. | Samme som ovenfor |
| en tom 400 på proben > faller tilbake til 2025-11-25 i auto-modus | En tom 400 faller tilbake til `initialize`, deretter `tools/list` og `tools/call` fungerer. | Streamable HTTP: ved 400 "**BØR** klienten undersøke svarteksten»; en tom tekst betyr «fall tilbake til `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| en tom 400 på proben > feiler i pin-modus i stedet for å falle tilbake | Den samme 400 avvises med `EraNegotiationFailed` i pin-modus. | Samme som ovenfor |
| unsupported betyr ikke failed > rapporterer en manglende funksjon og et manglende verktøy som unsupported uten å sende dem | `resources` og `get_alerts` er `unsupported`. Verken `resources/list` eller `tools/call` sendes. | Praksis: unsupported og failed krever ulike løsninger |
| en tillatelsesfeil er en feil, aldri en nedgradering > et avvist tools/kall er failed, og sesjonen forblir på 2026-07-28 | `-32010` på `tools/call` er `failed`, epoken forblir `modern`, og ingen `initialize` sendes. Med tokenet blir kallet `ok`. | Praksis: fiks legitimasjonen, aldri nedgrader |
| en tillatelsesfeil er en feil, aldri en nedgradering > SDK 2.4.0 auto-modus tolker en avvist stdio-probe som eldre og sender initialize | Med `--guard-discover`, får proben `-32010`, og `'auto'` sender `initialize` likevel. Registrerer SDK-atferd. | stdio, ordrett: «enhver annen feil ... serveren er eldre» |
| en tillatelsesfeil er en feil, aldri en nedgradering > labens kontroll stopper en avvist stdio-probe før initialize | `refusePermissionFallback()` avviser `connect()` med `PermissionDeniedError` før `initialize` sendes. | Praksis: labens bevisste avvik fra ordlyden |
| en tillatelsesfeil er en feil, aldri en nedgradering > pin-modus stopper også en avvist stdio-probe før initialize | Pin-modus avviser med `EraNegotiationFailed`, og bare `server/discover` ble sendt. | Versjonering, som ovenfor: feile på en forutsigbar måte |
| strukturert innhold som bryter utdataenes skjema > avvises av klienten og rapporteres som mislykket (moderne, eldre) | Med `--bad-output`, `callTool()` utløser `ProtocolError` `-32602` «Strukturert innhold samsvarer ikke med verktøyets utdatakanjema», i begge generasjoner. Det ugyldige innholdet sendes over forbindelsen, så verktøyet ble faktisk kjørt. | [Verktøy](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): «Tjenere **MÅ** levere strukturerte resultater som samsvarer med dette skjemaet» og «Klienter **BØR** validere strukturerte resultater mot dette skjemaet» |
| strukturert innhold som bryter utdataenes skjema > kontrolleres ikke av SDK 2.4.0 når callTool() kjøres før listTools() | Uten et tidligere `listTools()`, `callTool()` returnerer det ugyldige innholdet uten feil. Dokumenterer SDK-atferd. | Samme som ovenfor |

## Observert SDK-atferd

Disse resultatene kommer fra testkjøringene 2026-12-05 med SDK 2.4.0, Node.js 26.14.0
og Python 3.13.14 på Windows.

- **stdio-proben kjører i en søsterprosess.** Basisklassen
  `StdioClientTransport` sonderer i en kortlivet sekundærprosess, så
  sporingen i økten din viser aldri `server/discover`. Bruk en underklasse, for eksempel
  `InPlaceStdioClientTransport`, hvis du trenger proben i samme sporing.
- **Autentisering over HTTP velger aldri en generasjon.** En 401 gir
  `SdkHttpError(ClientHttpAuthentication)` og en ren 403 gir
  `SdkHttpError(ClientHttpForbidden)`. En 403 med
  `error="insufficient_scope"` gir `InsufficientScopeError` i stedet: transportens
  bane for opptrapping av scope utløser den når du ikke har konfigurert en
  OAuth-leverandør, og feilen når fram til `connect()` uendret. Fang begge hvis
  du håndterer 403. Python SDK 2.3.0 faller tilbake ved en ren 401; TypeScript SDK
  2.4.0 gjør ikke det.
- **En tillatelsesfeil på stdio-proben velger en generasjon.** `'auto'`
  behandler `-32010` som enhver annen ukjent feil og sender `initialize`.
  Det følger ordlyden i stdio-regelen, men skjuler det egentlige problemet.
  Bruk pin-modus eller en vakt som `refusePermissionFallback()`.
- **Validering av utdata krever en varm hurtigbuffer.** `callTool()` kontrollerer
  `structuredContent` mot `outputSchema` som er lagt i hurtigbufferen av en tidligere
  `listTools()`, i begge generasjoner. Uten det kallet utføres ingen validering. Det er
  derfor `tryTool()` lister opp verktøy først.
- **En død stdio-motpart fører til `initialize`.** Stillhet på stdio-proben
  betyr eldre, så `'auto'` sender `initialize` og får deretter tidsavbrudd med
  `RequestTimeout`. Send `{ timeout }` til `connect()` for å begrense ventetiden.

## Ikke dekket

**UBEKREFTET:**

- **Linux og macOS.** Testpakken ble bare kjørt på Windows. Eksempel-CI kjører den på
  Linux, og ingen CI-kjøring har utført den ennå.
- **Det `-32022` korrigerende nye forsøket..** Python-testpakken kontrollerer at en klient
  prøver på nytt én gang med en felles versjon etter `-32022`. Denne porteringen gjør ikke det, fordi
  den ville kreve en klient som først tilbyr en ukjent versjon. SDK-ens
  `supportedProtocolVersions` alternativ kan kanskje tillate det, men det ble ikke prøvd.
- **`-32020` og `-32021` på proben.** Ingen fastlåst motpart sender dem, så
  SDK-ens håndtering av dem ble ikke kjørt.
- **Offentlig `npm ci`.** lockfile-filen registrerer den interne npm-proxyen som de
  andre innsendte lockfile-filene bruker. `npm ci` fra det offentlige registeret ble ikke
  kjørt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
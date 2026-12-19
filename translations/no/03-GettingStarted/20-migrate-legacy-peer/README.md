# Migrer en november-peer og dokumenter hvilken protokoll som ble brukt

> Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

En SDK-oppgradering forteller deg ikke hvilken protokoll forbindelsen bruker. En
klient bygget for 2026-07-28 kan fortsatt ende opp med å snakke 2025-11-25 med en gammel
server uten at noe feiler. I denne laben undersøker du gamle og nye peers, går tilbake
til novemberrevisjonen bare når du har tillatt det, og registrerer et wire-spor
som dokumenterer hvilken revisjon som ble brukt.

Tenk på det som en telefonsamtale der du åpner med å spørre: «Snakker du den nye
dialekten?» Hvis de svarer på den, fortsetter du. Hvis de sier: «Ja, men bare
disse versjonene», velger du en av dem og fortsetter med den nye dialekten. Hvis de er
forvirret eller ikke svarer, bytter du til den gamle dialekten, men bare hvis du har
lov til det. Og hvis de sier: «Du har ikke lov til å ringe dette nummeret»,
bytter du ikke dialekt. Du skaffer deg tillatelse.

## Læringsmål

- Sammenlign en forbindelse med 2025-11-25 med en forbindelse med 2026-07-28 på wire-nivå.
- Undersøk med `server/discover` og håndter alle utfallene spesifikasjonen definerer.
- Lag en klient som krever 2026-07-28, og som feiler tydelig i stedet for å gå ned i versjon.
- Hold tillatelsesfeil utenfor fallback-logikken.
- Rapporter en funksjon som ikke støttes annerledes enn en som har feilet.
- Finn migreringsforskjellene for Python, TypeScript, C#, Java og Rust, og
  kontroller hver av dem mot ett felles wire-transkript.

## Forutsetninger

Fullfør [tilstandsløse forespørsler og eksplisitte håndtak](../17-stateless-core/README.md)
først. Den introduserer `server/discover`, per forespørsel `_meta`og det delte
wire-transkriptet som denne laben bruker på nytt.

| Språk | Kjøretid | Fastlåst SDK | Instruksjoner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript-løsning](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# løsning](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust-løsning](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java-løsning](solution/java/README.md) |

Laben kjøres frakoblet. Hver peer er en lokal prosess, og du trenger ingen skytjenester eller
legitimasjon. Python er hovedsporet, og de frosne Python-peerne
i [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) betjener alle språk. TypeScript-,
C#, Rust- og Java-løsningene driver de samme peerne med sine egne SDK-er og
registrerer sine egne spor. Java SDK 2.2.0 har ingen automatisk fallback, så Java-
løsningen gjør nedgraderingen til et eksplisitt valg. Hvert språk får også et
[migreringskort](#language-deltas). Go er bare et referansenotat.

## Hva endret seg mellom revisjonene

Endringsloggen for [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
fjerner `initialize` håndtrykk og økter (SEP-2575, SEP-2567). Disse
radene viser endringene du kan se på wire-nivå:

| | 2025-11-25 (før) | 2026-07-28 (etter) |
| --- | --- | --- |
| Åpning | `initialize`, deretter `notifications/initialized` | Valgfri `server/discover` undersøkelse |
| Hvor versjonen er angitt | I håndtrykket, én gang per forbindelse | I `_meta` på hver forespørsel |
| Serveridentitet | `serverInfo` i `initialize` resultatet | `io.modelcontextprotocol/serverInfo` i resultatet `_meta` |
| Tilstand | En økt per forbindelse (`Mcp-Session-Id` på HTTP) | Ingen; hver forespørsel står alene ([livssyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Resultater | Enkle resultatobjekter | Inneholder `resultType`, for eksempel `"complete"` (SEP-2322); listeresultater inneholder også `ttlMs` og `cacheScope` (SEP-2549) |
| Versjonskonflikt | Serveren velger en versjon i svaret sitt | `-32022` `UnsupportedProtocolVersionError` med `data.supported` ([versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

I Python er serverendringen liten. `MCPServer` erstatter `FastMCP`, og den
samme prosessen godtar fortsatt håndtrykket fra en gammel klient. Derfor gir én server
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), både sporene fra før
og etter nedenfor:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Klientendringen er stedet der nedgraderinger kan skjule seg. Håndbygde lag snakker fortsatt
2025-11-25 på SDK 2.3.0. `Client` undersøker som standard:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Det [norske Python-kortet](cards/python.md) inneholder hele før- og etterforløpet, med
modusoversikten og de innsamlede sporene.

## Les wire-trafikken: før, etter og fallback

Dette er labens kommenterte transkript. Det er bygget fra de tre innsendte
sporene i [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Hver `→` eller `←`
linje er én JSON-RPC-melding, komprimert, med `…` der felt er utelatt.
`→` er fra klient til server, og `←` er fra server til klient.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Sporfilene inneholder også `event` oppføringer som `probe` og `negotiated`.
Dette er klientens notater, ikke wire-meldinger. `prove_revision()` ignorerer
dem og avgjør epoken ut fra meldingene alene.

> [!TIP]
> Dette transkriptet er til lesing. Det maskinkontrollerte transkriptet er
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) i
> leksjonen om den tilstandsløse kjernen. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> spiller det av mot serveren til et hvilket som helst språk, som vist i
> [Kontroller hvert språk mot ett transkript](#check-every-language-against-one-transcript).

## Avgjør når du skal bruke fallback

Reglene for bakoverkompatibilitet med [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
sier at en klient som støtter begge epokene **BØR** undersøke med `server/discover`
før noen annen forespørsel. Utfallet avgjør epoken:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Fallbacken **MÅ IKKE** være knyttet til én bestemt feilkode, fordi eldre
servere svarer på en ukjent forespørsel før`initialize` med «implementasjonsdefinerte
feil (vanligvis `-32601` eller `-32602`) eller ikke i det hele tatt»
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio-utfall

| Undersøkelsesutfall | Spesifikasjonens avgjørelse | Denne labens `negotiate()` | SDK 2.3.0 `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderne. Velg en versjon fra `supportedVersions`. | Moderne | Moderne | `test_discover_success_runs_modern` |
| (b) `-32022` med en gjensidig støttet versjon | Moderne. Bruk en oppført versjon; ikke bruk fallback. | Prøver på nytt én gang med den versjonen | Prøver på nytt én gang | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, ingen gjensidig støttet versjon | Moderne. Ikke bruk fallback. | `NoMutualVersionError` | Kaster feil hvis `supported` bare oppfører moderne versjoner; ellers bruker fallback | `test_no_mutual_version_never_falls_back` |
| `-32020` eller `-32021` | Gjenkjente moderne feil identifiserer en moderne server | `ModernPeerError` | Bruker fallback | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, en annen feil eller et resultat som ikke er en `DiscoverResult` | Eldre. Bruk fallback. | Bruker fallback bare hvis det er tillatt | Bruker fallback | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Ikke noe svar innen tidsavbruddet | Eldre. Bruk fallback. | Bruker fallback bare hvis det er tillatt; tidsavbruddet kan injiseres | Bruker fallback etter 10 sekunder | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Tillatelsesfeil (`-32010`, en implementasjonsdefinert kode denne laben bruker) | Etter ordlyden «enhver annen feil», altså eldre | `PermissionDeniedError`; bruker aldri fallback | Bruker fallback | `test_permission_error_on_the_probe_never_falls_back` |

SDK-kolonnen er hentet fra `negotiate_auto` i
`mcp/client/_probe.py` (L52-114). SDK-en prøver på nytt ved en gjensidig støttet `-32022` (L72-77)
og sender `initialize` for alle andre JSON-RPC-feil (L80-81). Undersøkelsens
tidsavbrudd er `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Tillatelsesraden er labens ene bevisste avvik fra ordlyden i
spesifikasjonen. Siden for
[versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
sier at alt annet enn en gjenkjent moderne feil «identifiserer en eldre
server». Laben behandler en tillatelsesfeil som manglende bevis i begge retninger og
stopper. En klient kan alltid gjøre det: En klient som bare støtter moderne versjoner, feiler uansett her,
og en `initialize` sendt uten tillatelse løser ikke
tillatelsesproblemet.

### Streamable HTTP-utfall

Over HTTP KAN en klient som støtter begge epokene **PRØVE** en moderne forespørsel først. På
`400 Bad Request`bør den **UNDERSØKE** innholdet: en gjenkjent moderne feil
betyr at forespørselen bør prøves på nytt eller korrigeres, mens et tomt eller ukjent innhold betyr
fallback
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Svar | Denne laben | Test |
| --- | --- | --- |
| 400 med tomt innhold | Kandidat for eldre versjon. Bruker fallback bare hvis det er tillatt. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 eller 403 | `PermissionDeniedError`, også når fallback er tillatt | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx eller et tidsavbrudd | `PeerUnavailableError`. Et driftsavbrudd er ikke bevis på hvilken epoke det gjelder. | Dekkes av policykoden; ingen frosne peers |

HTTP-regelen handler om `400` innhold. En `401` eller `403` kommer fra
[autorisasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, ikke versjonering, så laben tolker det aldri som en epoke. TypeScript-SDK-ens
undersøkelsespolicy gjør samme vurdering. SDK 2.3.0s `mode="auto"` gjør ikke det: over HTTP blir
en naken 401 til en JSON-RPC-feil, og klienten nedgraderer.
`test_sdk_auto_mode_downgrades_on_a_bare_401` registrerer denne oppførselen, slik at du
kan se hvorfor laben pakker den inn.

> [!IMPORTANT]
> En nedgradering som skyldes et manglende token, skjuler det egentlige problemet. Klienten
> kobler til med 2025-11-25, og feiler deretter senere, eller fungerer med færre funksjoner, uten at
> noen undersøker legitimasjonen. Håndter tillatelsesfeil før du vurderer
> epoken.

## Få en stille nedgradering til å feile

Spesifikasjonens kompatibilitetsmatrise sier at en klient som bare støtter moderne versjoner, feiler mot en eldre
server, og klienten **BØR** undersøke først, slik at den feiler
forutsigbart og «viser brukeren en feil som kan følges opp»
([versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Laben håndhever dette på to måter:

1. **Ved tilkobling.** `negotiate(allow_legacy=False)` kaster feil
   `DowngradeRefusedError` når undersøkelsen viser en eldre versjon.
2. **Fra sporet.** `require_modern(records)` kaster feil `SilentDowngradeError`
   med mindre wire-sporet viser en vellykket `server/discover` og alle senere
   forespørsler inneholdt `2026-07-28` i `_meta`. Bruk dette som en CI-kontroll.

`test_client_requiring_modern_fails_loudly_on_old_peer` dekker begge deler.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` viser
hvorfor den andre kontrollen er viktig: `Client(mode="2026-07-28")` sender ingen undersøkelse, så
den gamle peeren kjører `tools/call` før SDK-en avviser svaret. Sporet
viser at kallet ble kjørt, og `require_modern` markerer det.

## Ikke støttet er ikke det samme som mislykket

Når en peer ikke annonserer en funksjon, eller ikke oppfører et verktøy
rapporterer `unsupported` og sender ingenting. Et `failed` utfall betyr at forespørselen
ble sendt, og at noe gikk galt: en JSON-RPC-feil, `isError`, eller et resultat som
bryter med verktøyets `outputSchema`. De to krever ulike løsninger. Ustøttet
betyr at du velger en annen fremgangsmåte. Mislykket betyr at du undersøker saken.

Spesifikasjonen for [verktøy](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
sier at servere **MÅ** returnere strukturerte resultater som samsvarer med utdata-
skjemaet, og klienter **BØR** validere dem. SDK 2.3.0 validerer ved
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) og utløser «Invalid structured content returned by tool» (L1154).
Laboratorierapporten registrerer dette som `failed`, i begge epoker.

| Tilfelle | Utfall | Test |
| --- | --- | --- |
| `structuredContent` samsvarer `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` bryter med `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Eldre motpart uten resources-funksjonaliteten | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Språkforskjeller

Hvert SDK beholder 2025-11-25 som standard et eller annet sted, så en oppgradering alene kan
føre til at du blir værende på den gamle revisjonen. Denne tabellen viser hva du må endre. Hvert kort inneholder
detaljene og kildehenvisningene.

| Språk | Før (2025-11-25-stil) | Etter (2026-07-28) | Fallgruve ved nedgradering | Kilde | Kort |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` med `mode="auto"` eller `mode="2026-07-28"` | Over HTTP `mode="auto"` går tilbake ved en ren 401; en fastlåsing sender ingen probe | [Migrering til v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Klient, server og kjerne 2.4.0 pluss `@modelcontextprotocol/node` 2.1.2; `serveStdio()` eller `createMcpHandler()` med `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | En standardverdi `connect()` bruker fortsatt 2025-håndtrykket | [Støtte for 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Tilstandsbasert HTTP; `ProtocolVersion` ble stående på en tidligere revisjon | `ProtocolVersion = "2026-07-28"` for server- og klientalternativer; `WithHttpTransport(o => o.Stateless = true)` | En klient uten fastlåst revisjon faller tilbake etter fem sekunder `DiscoverProbeTimeout`, noe en kaldstart kan gå glipp av | [v2.0.0-utgivelse](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` og `.client`, inkludert den eldre tilstandsløse serveren | `io.modelcontextprotocol.modern.server.McpServer` og `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Den eldre tilstandsløse varianten er ikke 2026-07-28; Spring AI forblir på den eldre varianten uten innstillingen | [v2.2.0-utgivelse](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` med `ClientLifecycleMode::Discover` eller `Auto`; `with_legacy_session_mode(false)` | `serve()` kjører fortsatt `initialize` | [rmcp-v3.0.0-utgivelse](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go og Ruby inngår ikke i dette kurset. Referansemerknadene for
[Go og Ruby](cards/reference-go-ruby.md) dekker Go 1.9.0s
`StreamableHTTPOptions.Stateless` og Ruby 1.13.0s abonnementsbuss.

> [!NOTE]
> Forskjellene i radene er hentet fra hvert SDKs versjonsmerkede utgivelsesmerknader og kildekode. Den
> delte transkripsjonen nedenfor ble kjørt i alle språkene 2026-12-04. Hvert kort
> oppgir hvilke av de andre kodeeksemplene forfatteren har kjørt.

### Kontroller hvert språk mot én transkripsjon

Hver tilstandsløse kjerneserver for hvert språk spiller av den samme transkripsjonen med ni trinn
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) med
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Kjør hver av dem fra
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Språk | Mappe | Bygg | Transkripsjonstest | Kjør her |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ja: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` deretter `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ja, med en løsning for stdio (se nedenfor) |
| C# | `dotnet` | `dotnet restore` deretter `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ja: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ja: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ja: `Ran 1 test`, `OK` |

Kommandoene bruker Windows-baner. På macOS eller Linux bruker du skråstreker fremover.
Eksempelkjøringer i CI bruker den samme transkripsjonen for alle fem språkene.

Transkripsjonen avdekket ett avvik i SDK-et. TypeScript SDK 2.4.0s `serveStdio`
slutter å kontrollere protokollversjonen etter den første moderne forespørselen, slik at en
ustøttet versjon nådde serveren i stedet for å returnere `-32022`. Løsningen for
TypeScript legger til en merket kontroll for hver forespørsel. Kortet for
[TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
forklarer dette.

Matrisen over [funksjonalitet](capability-matrix.md) viser for hver funksjon og hvert
språk hvilken test som dokumenterer den, hvilke tilfeller som forventes å være
ustøttet, og hvorfor en celle er UNVERIFIED.

Den valgfrie [daterte observasjonen fra en ekstern tjeneste](remote-observations/README.md) viser
hvorfor dette skillet er viktig: 5. desember avviste Microsoft Learn moderne
oppdagelse, mens en separat valgt eldre tilkobling forhandlet fram 2025-06-18.
Opptakene endrer ikke kursets mål fra juli. Det vanlige laboratoriet kjøres fortsatt uten nett.

## Nivåer og verktøy besvarer ulike spørsmål

- **SDK-nivåer.** I [SDK-listen](https://modelcontextprotocol.io/docs/sdk),
  er Rust og Ruby på nivå 1, og Java på nivå 2. Et nivå garanterer ikke
  støtte for utvidelser: siden om [SDK-nivåer](https://modelcontextprotocol.io/community/sdk-tiers)
  sier at utvidelser som Tasks «ikke er påkrevd for noe nivå».
- **Tre kontroller, tre spørsmål.** En pakkegjenoppretting besvarer spørsmålet «Kan de fastlåste
  versjonene løses?» Et vellykket svar fra [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  besvarer spørsmålet «Svarte denne serveren denne ene klienten?» Et bestått
  [samsvarsscenario fra oppstrømsprosjektet](https://github.com/modelcontextprotocol/conformance)
  besvarer spørsmålet «Oppfører serveren seg slik scenarioet forventer?»
  Conformance v0.1.16 ble publisert 2026-03-27, før revisjonen 2026-07-28,
  så kontroller at et scenario dekker revisjonen du sikter mot. Ingen av
  de tre forteller deg hvilken revisjon en bestemt tilkobling brukte. Sporet
  gjør det.

## Kjør laboratoriet

Fra [`solution/python`](solution/python/README.md), installer den fastlåste SDK-versjonen
og prøv først en moderne motpart, deretter en eldre:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Forventet utdata:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Den andre kommandoen avsluttes med kode 1, med vilje. Løsningen for
[Python](solution/python/README.md) viser de andre motpartene: én som er stille,
én som sender søppel, og én som avviser forespørselen med en tillatelsesfeil.

## Bekreft

Fra `solution/python`, kjør:

```powershell
python -W error -m unittest -v test_migration
```

Forvent `Ran 25 tests` og `OK`. Testpakken trenger ikke nettverk, og tester
som venter på en stille motpart består etter et tidsavbrudd på 0,5 sekunder i stedet for å vente. Den
kontrollerer også at:

- De innsendte sporene for før, etter og reservevalg viser 2025-11-25,
  2026-07-28 og et tilsiktet reservevalg, og et nytt opptak samsvarer med dem
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 avviser en `x-mcp-header` merknad på en `float` parameter når
  du registrerer verktøyet (`test_x_mcp_header_is_validated_at_registration`).
  Spesifikasjonen for [verktøy](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  tillater merknaden bare på parametere av typen heltall, streng og boolsk verdi.

README-filen for [Python-løsningen](solution/python/README.md#verify) kobler alle de 25
testene til det de dokumenterer.

## Kildeopprinnelse

- Spesifikasjon 2026-07-28:
  [bakoverkompatibilitet for stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [bakoverkompatibilitet for Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [livssyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [verktøy](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  og [endringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, samt
  `src/mcp/server/mcpserver/tools/base.py`. Utgivelsesmerknadene for
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  beskriver validering ved `x-mcp-header` registrering (#3620).
- TypeScript-, C-#, Java-, Rust-, Go- og Ruby-kildene er oppført i hvert
  [kort](#language-deltas).
- De fastlåste motpartene i `solution/python` bruker bare standardbiblioteket til å lage
  byteinnholdet på ledningen, så en SDK-oppgradering kan ikke endre hva de sender.

Gå tilbake til [modulens læringssti](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
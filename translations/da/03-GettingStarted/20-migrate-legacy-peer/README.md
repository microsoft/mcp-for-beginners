# Migrér en peer fra november, og bevis, hvilken protokol der blev brugt

> Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

At opgradere et SDK fortæller dig ikke, hvilken protokol din forbindelse bruger. En
klient bygget til 2026-07-28 kan stadig ende med at tale 2025-11-25 med en gammel
server, uden at noget går galt. I denne øvelse undersøger du gamle og nye peers og falder kun tilbage
til novemberrevisionen, når du har tilladt det, og registrerer et wire-trace
der beviser, hvilken revision der blev brugt.

Forestil dig et telefonopkald, hvor du indleder med at spørge: "Taler du den nye
dialekt?" Hvis de svarer på den, fortsætter du. Hvis de siger: "Ja, men kun
disse versioner," vælger du en af dem og beholder den nye dialekt. Hvis de er
forvirrede eller ikke svarer, skifter du til den gamle dialekt, men kun hvis du har
lov til det. Og hvis de siger: "Du må ikke ringe til dette nummer,"
skifter du ikke dialekt. Du går ud og får tilladelse.

## Læringsmål

- Sammenlign en 2025-11-25-forbindelse med en 2026-07-28-forbindelse på wire-niveau.
- Undersøg med `server/discover` og håndter alle udfald, som specifikationen definerer.
- Lav en klient, der kræver 2026-07-28, og som fejler tydeligt i stedet for at nedgradere.
- Hold tilladelsesfejl ude af din fallback-logik.
- Rapportér en ikke-understøttet funktion anderledes end en fejlet funktion.
- Find migrationsforskellene for Python, TypeScript, C#, Java og Rust, og
  kontrollér hver af dem mod ét fælles wire-transcript.

## Forudsætninger

Gennemfør [tilstandsløse anmodninger og eksplicitte handles](../17-stateless-core/README.md)
først. Den introducerer `server/discover`, pr. anmodning `_meta`og det fælles
wire-transcript, som denne øvelse genbruger.

| Sprog | Kørselstid | Fastlåst SDK | Vejledning |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript-løsning](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# løsning](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust-løsning](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java-løsning](solution/java/README.md) |

Øvelsen foregår offline. Alle peers er lokale processer, og der kræves hverken cloudressourcer eller
legitimationsoplysninger. Python er hovedsporet, og de fastfrosne Python-peers
i [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) betjener alle sprog. TypeScript-,
C#-, Rust- og Java-løsningerne bruger de samme peers med deres egne SDK'er og
registrerer deres egne traces. Java SDK 2.2.0 har ingen automatisk fallback, så Java-
løsningen gør nedgraderingen til et eksplicit valg. Hvert sprog får også et
[migrationskort](#language-deltas). Go er kun en referencenote.

## Hvad ændrede sig mellem revisionerne

Den [ændringslog for 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
fjerner `initialize` handshake og sessioner (SEP-2575, SEP-2567). Disse
rækker viser de ændringer, du kan se på wire-niveau:

| | 2025-11-25 (før) | 2026-07-28 (efter) |
| --- | --- | --- |
| Åbning | `initialize`, derefter `notifications/initialized` | Valgfri `server/discover` undersøgelse |
| Hvor versionen angives | I handshaken, én gang pr. forbindelse | I `_meta` på hver anmodning |
| Serveridentitet | `serverInfo` i `initialize` resultatet | `io.modelcontextprotocol/serverInfo` i resultatet `_meta` |
| Tilstand | En session pr. forbindelse (`Mcp-Session-Id` på HTTP) | Ingen; hver anmodning står alene ([livscyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Resultater | Almindelige resultatobjekter | Indeholder `resultType`, f.eks. `"complete"` (SEP-2322); listeresultater indeholder også `ttlMs` og `cacheScope` (SEP-2549) |
| Versionsuoverensstemmelse | Serveren vælger en version i sit svar | `-32022` `UnsupportedProtocolVersionError` med `data.supported` ([versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

I Python er serverændringen lille. `MCPServer` erstatter `FastMCP`, og den
samme proces accepterer stadig en gammel klients handshake. Derfor viser én server
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), både før-
og efter-traces nedenfor:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Klientændringen er dér, hvor nedgraderinger gemmer sig. Håndbyggede lag taler stadig
2025-11-25 på SDK 2.3.0. `Client` undersøger som standard:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Det [Python-kort](cards/python.md) indeholder hele før og efter samt
tilstandstabellen og de optagede traces.

## Læs wire-dataene: før, efter og fallback

Dette er øvelsens kommenterede transcript. Det er bygget ud fra de tre fastlagte
traces i [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Hver `→` eller `←`
linje er én JSON-RPC-meddelelse, komprimeret, med `…` der, hvor felter blev fjernet.
`→` er klient til server, og `←` er server til klient.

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

Tracefilerne indeholder også `event` poster som `probe` og `negotiated`.
Det er klientens noter, ikke wire-meddelelser. `prove_revision()` ignorerer
dem og afgør tidsperioden ud fra meddelelserne alene.

> [!TIP]
> Dette transcript er til læsning. Det maskinkontrollerede transcript findes
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) i
> lektionen om den tilstandsløse kerne. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> afspiller det mod enhver sprogs server, som vist i
> [Kontrollér alle sprog mod ét transcript](#check-every-language-against-one-transcript).

## Beslut, hvornår der skal faldes tilbage

De [regler for bagudkompatibilitet over stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
siger, at en klient, der understøtter begge tidsperioder, **BØR** undersøge med `server/discover`
før enhver anden anmodning. Udfaldet afgør tidsperioden:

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

Fallbacken **MÅ IKKE** afhænge af én bestemt fejlkode, fordi ældre
servere svarer på en ukendt pre-`initialize` anmodning med "implementeringsdefinerede
fejl (ofte `-32601` eller `-32602`) eller slet ikke"
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio-udfald

| Udfald af undersøgelsen | Specifikationens afgørelse | Dette labs `negotiate()` | SDK 2.3.0 `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderne. Vælg en version fra `supportedVersions`. | Moderne | Moderne | `test_discover_success_runs_modern` |
| (b) `-32022` med en fælles version | Moderne. Brug en angivet version; fald ikke tilbage. | Prøver igen én gang med den version | Prøver igen én gang | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, ingen fælles version | Moderne. Fald ikke tilbage. | `NoMutualVersionError` | Kaster en fejl, hvis `supported` kun angiver moderne versioner; ellers falder tilbage | `test_no_mutual_version_never_falls_back` |
| `-32020` eller `-32021` | Genkendte moderne fejl identificerer en moderne server | `ModernPeerError` | Falder tilbage | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, en anden fejl eller et resultat, der ikke er en `DiscoverResult` | Ældre. Fald tilbage. | Falder kun tilbage, hvis det er tilladt | Falder tilbage | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Intet svar inden for en timeout | Ældre. Fald tilbage. | Falder kun tilbage, hvis det er tilladt; timeouten kan indstilles | Falder tilbage efter 10 sekunder | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Tilladelsesfejl (`-32010`, en implementeringsdefineret kode, som denne øvelse bruger) | Bogstaveligt talt "enhver anden fejl", altså ældre | `PermissionDeniedError`; falder aldrig tilbage | Falder tilbage | `test_permission_error_on_the_probe_never_falls_back` |

SDK-kolonnen stammer fra `negotiate_auto` i
`mcp/client/_probe.py` (L52-114). SDK'et prøver igen ved en fælles `-32022` (L72-77)
og sender `initialize` ved enhver anden JSON-RPC-fejl (L80-81). Dets timeout for undersøgelsen
er `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Tilladelsesrækken er øvelsens ene bevidste afvigelse fra specifikationens ordlyd.
Siden om
[versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
siger, at alt andet end en genkendt moderne fejl "identificerer en ældre
server." Øvelsen behandler en tilladelsesfejl som tegn, der ikke afgør noget, og
stopper. Det står altid en klient frit for: En klient, der kun understøtter moderne versioner, fejler her
alligevel, og en `initialize` sendt uden tilladelse løser ikke
tilladelsesproblemet.

### Streamable HTTP-udfald

Over HTTP **KAN** en klient for begge tidsperioder prøve en moderne anmodning først. På
`400 Bad Request`, **BØR** den undersøge indholdet: En genkendt moderne fejl
betyder, at anmodningen skal prøves igen eller rettes, og et tomt eller ukendt svar betyder, at der skal
falde tilbage
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Svar | Denne øvelse | Test |
| --- | --- | --- |
| 400 med tomt indhold | Mulig ældre server. Falder kun tilbage, hvis det er tilladt. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 eller 403 | `PermissionDeniedError`, selv når fallback til ældre servere er tilladt | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx eller timeout | `PeerUnavailableError`. Et nedbrud er ikke tegn på en bestemt tidsperiode. | Dækket af politik-koden; ingen fastfrosset peer |

HTTP-reglen handler om `400` indhold. En `401` eller `403` kommer fra
[autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ikke versionering, så øvelsen læser det aldrig som tegn på en tidsperiode. TypeScript-SDK'ets
undersøgelsespolitik når frem til samme konklusion. SDK 2.3.0's `mode="auto"` gør ikke: Over HTTP bliver
en nøgen 401 til en JSON-RPC-fejl, og klienten nedgraderer.
`test_sdk_auto_mode_downgrades_on_a_bare_401` registrerer den adfærd, så du
kan se, hvorfor øvelsen lægger et lag omkring den.

> [!IMPORTANT]
> En nedgradering på grund af et manglende token skjuler det egentlige problem. Klienten
> opretter forbindelse med 2025-11-25 og fejler senere, eller fungerer med færre funktioner, og
> ingen undersøger legitimationsoplysningerne. Rapportér tilladelsesfejl, før du overvejer
> tidsperioden.

## Få en lydløs nedgradering til at fejle

Specifikationens kompatibilitetsmatrix siger, at en moderne klient mod en ældre
server fejler, og at klienten **BØR** undersøge først, så den fejler
deterministisk og "viser brugeren en fejl, der kan handles på"
([versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Øvelsen håndhæver dette på to måder:

1. **Ved forbindelsestidspunktet.** `negotiate(allow_legacy=False)` kaster en fejl
   `DowngradeRefusedError` når undersøgelsen angiver en ældre server.
2. **Ud fra tracen.** `require_modern(records)` kaster en fejl `SilentDowngradeError`
   medmindre wire-dataene viser en vellykket `server/discover` og alle efterfølgende
   anmodninger indeholdt `2026-07-28` i `_meta`. Brug det som en CI-kontrol.

`test_client_requiring_modern_fails_loudly_on_old_peer` dækker begge dele.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` viser
hvorfor den anden kontrol er vigtig: `Client(mode="2026-07-28")` sender ingen undersøgelse, så
den gamle peer udfører `tools/call` før SDK'et afviser svaret. Tracen
viser, at kaldet blev udført, og `require_modern` markerer det.

## Ikke-understøttet er ikke det samme som fejlet

Når en peer ikke annoncerer en funktion eller ikke angiver et værktøj, øvelsen
rapporterer `unsupported` og sender intet. Et `failed` resultat betyder, at anmodningen
blev sendt, og at noget gik galt: en JSON-RPC-fejl, `isError`, eller et resultat, der
overtræder værktøjets `outputSchema`. De to kræver forskellige løsninger. Ikke understøttet
betyder, at du vælger en anden vej. Fejl betyder, at du undersøger sagen.

Værktøjs- [specifikationen](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
siger, at servere **SKAL** returnere strukturerede resultater, der overholder output-
skemaet, og klienter **BØR** validere dem. SDK 2.3.0 validerer ved
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) og udløser "Invalid structured content returned by tool" (L1154). Laboratoriet
rapporterer det som `failed`i begge versioner.

| Tilfælde | Resultat | Test |
| --- | --- | --- |
| `structuredContent` stemmer overens `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` overtrædes `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Ældre peer uden ressourcer-funktionen | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Forskelle mellem sprog

Hvert SDK har stadig 2025-11-25 som standard et eller andet sted, så en opgradering alene kan
efterlade dig på den gamle revision. Denne tabel viser, hvad du skal ændre. Hvert kort indeholder
detaljerne og kildelinjerne.

| Sprog | Før (stilen fra 2025-11-25) | Efter (2026-07-28) | Faldgrube ved nedgradering | Kilde | Kort |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` med `mode="auto"` eller `mode="2026-07-28"` | Via HTTP `mode="auto"` nedgraderer ved et rent 401-svar; en fastlåsning sender ingen probe | [Migrering til v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Klient, server og core 2.4.0 plus `@modelcontextprotocol/node` 2.1.2; `serveStdio()` eller `createMcpHandler()` med `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | En standard `connect()` bruger stadig 2025-håndtrykket | [Understøttelse af 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Tilstandsfuld HTTP; `ProtocolVersion` efterladt på en tidligere revision | `ProtocolVersion = "2026-07-28"` i server- og klientindstillingerne; `WithHttpTransport(o => o.Stateless = true)` | En klient uden fastlåsning falder tilbage efter 5 sekunder `DiscoverProbeTimeout`, hvilket en koldstart kan overse | [v2.0.0-udgivelse](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` og `.client`, herunder den ældre tilstandsløse server | `io.modelcontextprotocol.modern.server.McpServer` og `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Tilstandsløs ældre version er ikke 2026-07-28; Spring AI forbliver på den ældre version uden indstillingen | [v2.2.0-udgivelse](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` med `ClientLifecycleMode::Discover` eller `Auto`; `with_legacy_session_mode(false)` | `serve()` kører stadig `initialize` | [rmcp-v3.0.0-udgivelse](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go og Ruby indgår ikke i dette kursus. De
[referencenoter for Go og Ruby](cards/reference-go-ruby.md) dækker Go 1.9.0's
`StreamableHTTPOptions.Stateless` og Ruby 1.13.0's abonnementsbus.

> [!NOTE]
> Rækkerne med forskelle stammer fra hvert SDK's versionsmærkede udgivelsesnoter og kildekode. Den
> fælles transskription nedenfor blev kørt i alle sprog den 2026-12-04. Hvert kort
> angiver, hvilke af dets øvrige kodestykker forfatteren har kørt.

### Kontrollér hvert sprog mod én transskription

Hvert sprogs tilstandsløse core-server afspiller den samme sekvens på ni trin
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) med
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Kør hver af dem fra
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Sprog | Mappe | Byg | Transskriptionstest | Kør her |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ja: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` derefter `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ja, med en stdio-løsning (se nedenfor) |
| C# | `dotnet` | `dotnet restore` derefter `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ja: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ja: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ja: `Ran 1 test`, `OK` |

Kommandoerne bruger Windows-stier. På macOS eller Linux skal du bruge skråstreger.
Eksempel på CI-kørsler afprøver den samme transskription for alle fem sprog.

Transskriptionen afslørede én afvigelse i et SDK. TypeScript SDK 2.4.0's `serveStdio`
holder op med at kontrollere protokolversionen efter den første moderne anmodning, så en
ikke-understøttet version nåede serveren i stedet for at returnere `-32022`. TypeScript-løsningen tilføjer en mærket kontrol for hver anmodning. Det
TypeScript-kort
[forklarer det.](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
Det

kapabilitetsmatrixen [angiver](capability-matrix.md) for hvert sprog den test, der beviser det, de tilfælde, der forventes at være
ikke understøttet, og årsagen til, at en celle er UVERIFICERET.
Den valgfri

daterede eksterne observation [viser](remote-observations/README.md) hvorfor denne forskel er vigtig: Den 5. december afviste Microsoft Learn moderne
opdagelse, mens en separat valgt ældre forbindelse forhandlede 2025-06-18.
Optagelserne ændrer ikke kursets mål for juli. Det almindelige laboratorieforløb forbliver offline.
Niveauer og værktøjer besvarer forskellige spørgsmål

## Niveauer og værktøjer besvarer forskellige spørgsmål

- **SDK-niveauer.** På [SDK-listen](https://modelcontextprotocol.io/docs/sdk),
  er Rust og Ruby på niveau 1, og Java er på niveau 2. Et niveau garanterer ikke
  understøttelse af udvidelser: Siden om [SDK-niveauer](https://modelcontextprotocol.io/community/sdk-tiers)
  siger, at udvidelser som Tasks "ikke er påkrævet for noget niveau."
- **Tre kontroller, tre spørgsmål.** En pakkeindlæsning besvarer spørgsmålet: "Kan de fastlåste
  versioner opløses?" Et vellykket [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  svar besvarer spørgsmålet: "Svarede denne server denne ene klient?" Et bestået
  [overensstemmelsesscenarie fra upstream](https://github.com/modelcontextprotocol/conformance)
  besvarer spørgsmålet: "Opfører serveren sig, som scenariet forventer?"
  Conformance v0.1.16 blev udgivet den 2026-03-27, før revisionen 2026-07-28,
  så kontrollér, at et scenarie dækker den revision, du sigter mod. Ingen af
  de tre fortæller dig, hvilken revision en bestemt forbindelse brugte. Sporet gør.
  Kør laboratoriet

## Kør laboratoriet

Fra [`solution/python`](solution/python/README.md), installér det fastlåste SDK
og prøv først en moderne peer og derefter en ældre:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Forventet output:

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

Den anden kommando afsluttes med kode 1 med vilje. Den
[Python-løsning](solution/python/README.md) viser de andre peers: en tavs
, en med ugyldige data og en, der afviser forbindelsen med en tilladelsesfejl.

## Verificér

Fra `solution/python`, kør:

```powershell
python -W error -m unittest -v test_migration
```

Forvent `Ran 25 tests` og `OK`. Testpakken kræver ikke netværk, og test
der venter på en tavs peer, består efter en timeout på 0,5 sekunder i stedet for at sove. Den
kontrollerer også, at:

- De gemte spor for før, efter og reserveforløb beviser 2025-11-25,
  2026-07-28 og et tilsigtet reserveforløb, og en ny optagelse matcher dem
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 afviser en `x-mcp-header` annotering på en `float` parameter, når
  du registrerer værktøjet (`test_x_mcp_header_is_validated_at_registration`).
  Værktøjs- [specifikationen](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  tillader kun annoteringen på parametre af typen heltal, streng og boolesk.

Det [README-filen til Python-løsningen](solution/python/README.md#verify) knytter alle 25
test til det, de beviser.

## Kildeoprindelse

- Specifikation 2026-07-28:
  [bagudkompatibilitet for stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [bagudkompatibilitet for Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [livscyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [værktøjer](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  og [ændringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, samt
  `src/mcp/server/mcpserver/tools/base.py`.
  [Udgivelsesnoterne for v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  beskriver validering `x-mcp-header` ved registrering (#3620).
- TypeScript-, C-#-, Java-, Rust-, Go- og Ruby-kilderne er angivet på hvert
  [kort](#language-deltas).
- De fastfrosne peers i `solution/python` bruger kun standardbiblioteket til
  deres wire-bytes, så en SDK-opgradering kan ikke ændre, hvad de sender.

Vend tilbage til [modulets læringssti](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
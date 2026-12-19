# Migreer een peer van november en bewijs welk protocol is gebruikt

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Een SDK upgraden vertelt je niet welk protocol je verbinding gebruikt. Een
client die is gebouwd voor 2026-07-28 kan nog steeds met een oude
server communiceren via 2025-11-25, zonder dat er iets misgaat. In dit lab test je oude en nieuwe peers, val je alleen terug
op de revisie van november als je dat hebt toegestaan, en leg je een wire-trace vast
die bewijst welke revisie is gebruikt.

Zie het als een telefoongesprek dat je begint met de vraag: "Spreek je het nieuwe
dialect?" Als ze daarin antwoorden, ga je verder. Als ze zeggen: "Ja, maar alleen
deze versies," kies je er een en houd je het nieuwe dialect aan. Als ze
in de war zijn of niet antwoorden, schakel je over op het oude dialect, maar alleen als je
daar toestemming voor hebt. En als ze zeggen: "Je mag dit nummer niet bellen,"
schakel je niet over op een ander dialect. Je gaat toestemming vragen.

## Leerdoelen

- Vergelijk op de wire een verbinding van 2025-11-25 met een verbinding van 2026-07-28.
- Test met `server/discover` en handel elke uitkomst af die de specificatie definieert.
- Zorg dat een client die 2026-07-28 vereist duidelijk faalt in plaats van terug te vallen.
- Laat toestemmingsfouten buiten je fallbacklogica.
- Rapporteer een niet-ondersteunde functie anders dan een mislukte functie.
- Zoek de migratieverschillen op voor Python, TypeScript, C#, Java en Rust, en
  controleer elk ervan aan de hand van één gedeeld wire-transcript.

## Vereisten

Voltooi eerst [stateless-verzoeken en expliciete handles](../17-stateless-core/README.md)
. Dit introduceert `server/discover`, per verzoek `_meta`, en het gedeelde
wire-transcript dat dit lab opnieuw gebruikt.

| Taal | Runtime | Vastgezette SDK | Instructies |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-oplossing](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript-oplossing](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# oplossing](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust-oplossing](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java-oplossing](solution/java/README.md) |

Het lab werkt offline. Elke peer is een lokaal proces; er zijn geen cloudresources of
referenties nodig. Python is het hoofdspoor en de bevroren Python-peers
in [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) bedienen elke taal. De TypeScript-,
C#, Rust- en Java-oplossingen sturen diezelfde peers aan met hun eigen SDK en
leggen hun eigen trace vast. Java SDK 2.2.0 heeft geen automatische fallback, dus maakt de Java
oplossing de downgrade een expliciete keuze. Elke taal krijgt ook een
[migratiekaart](#language-deltas). Go is alleen een referentienotitie.

## Wat er tussen de revisies is veranderd

De [wijzigingsgeschiedenis van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
verwijdert de `initialize` handshake en sessies (SEP-2575, SEP-2567). Dit zijn de
wijzigingen die je op de wire kunt zien:

| | 2025-11-25 (ervoor) | 2026-07-28 (erna) |
| --- | --- | --- |
| Openen | `initialize`, daarna `notifications/initialized` | Optionele `server/discover` test |
| Waar de versie staat | In de handshake, eenmaal per verbinding | In `_meta` bij elk verzoek |
| Serveridentiteit | `serverInfo` in het `initialize` resultaat | `io.modelcontextprotocol/serverInfo` in het resultaat `_meta` |
| Status | Een sessie per verbinding (`Mcp-Session-Id` bij HTTP) | Geen; elk verzoek staat op zichzelf ([levenscyclus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Resultaten | Eenvoudige resultaatobjecten | Bevatten `resultType`, zoals `"complete"` (SEP-2322); lijstresultaten bevatten ook `ttlMs` en `cacheScope` (SEP-2549) |
| Versiemismatch | De server kiest een versie in zijn antwoord | `-32022` `UnsupportedProtocolVersionError` met `data.supported` ([versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

In Python is de serverwijziging klein. `MCPServer` vervangt `FastMCP`, en hetzelfde
proces accepteert nog steeds de handshake van een oude client. Daarom produceert één server
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), zowel de trace van voor
als die van na de wijziging hieronder:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

In de clientwijziging zitten de verborgen downgrades. Zelfgebouwde lagen spreken op SDK 2.3.0 nog steeds
2025-11-25. `Client` test standaard met

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

De [Python-kaart](cards/python.md) bevat het volledige voor-en-na-verhaal, met de
modustabel en de vastgelegde traces.

## Lees de wire: ervoor, erna en fallback

Dit is het geannoteerde transcript van het lab. Het is samengesteld uit de drie vastgelegde
traces in [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Elke `→` of `←`
regel is één JSON-RPC-bericht, verkort, met `…` waar velden zijn weggelaten.
`→` is van client naar server en `←` is van server naar client.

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

De tracebestanden bevatten ook `event` records zoals `probe` en `negotiated`.
. Dat zijn notities van de client, geen wire-berichten. `prove_revision()` negeert
ze en bepaalt de generatie uitsluitend aan de hand van de berichten.

> [!TIP]
> Dit transcript is bedoeld om te lezen. De automatisch gecontroleerde versie staat
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) in de
> les over de stateless-kern. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> speelt het opnieuw af tegen de server van elke taal, zoals te zien is in
> [Controleer elke taal aan de hand van één transcript](#check-every-language-against-one-transcript).

## Bepaal wanneer je terugvalt

De [stdio-regels voor achterwaartse compatibiliteit](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
zeggen dat een client die beide generaties ondersteunt **MOET** testen met `server/discover`
voordat er een ander verzoek wordt verstuurd. De uitkomst bepaalt de generatie:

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

De fallback **MAG NIET** afhankelijk zijn van één specifieke foutcode, omdat oude
servers op een onbekende pre-`initialize` aanvraag kunnen reageren met "implementatiegedefinieerde
fouten (vaak `-32601` of `-32602`) of helemaal niet"
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio-uitkomsten

| Testuitkomst | Uitspraak van de specificatie | De `negotiate()` | SDK 2.3.0 van dit lab `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Modern. Selecteer een versie uit `supportedVersions`. | Modern | Modern | `test_discover_success_runs_modern` |
| (b) `-32022` met een wederzijdse versie | Modern. Gebruik een vermelde versie; val niet terug. | Probeert eenmaal opnieuw met die versie | Probeert eenmaal opnieuw | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, geen wederzijdse versie | Modern. Val niet terug. | `NoMutualVersionError` | Geeft een fout als `supported` alleen moderne versies vermeldt; anders valt hij terug | `test_no_mutual_version_never_falls_back` |
| `-32020` of `-32021` | Herkenbare moderne fouten duiden op een moderne server | `ModernPeerError` | Valt terug | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, een andere fout of een resultaat dat geen `DiscoverResult` | Oud. Val terug. | Valt alleen terug als dat is toegestaan | Valt terug | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Geen antwoord binnen de time-out | Oud. Val terug. | Valt alleen terug als dat is toegestaan; de time-out kan worden geïnjecteerd | Valt na 10 seconden terug | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Toestemmingsfout (`-32010`, een implementatiegedefinieerde code die dit lab gebruikt) | Letterlijk genomen: "elke andere fout", dus oud | `PermissionDeniedError`; valt nooit terug | Valt terug | `test_permission_error_on_the_probe_never_falls_back` |

De SDK-kolom is gebaseerd op `negotiate_auto` in
`mcp/client/_probe.py` (L52-114). De SDK probeert het opnieuw bij een wederzijdse `-32022` (L72-77)
en verzendt `initialize` bij elke andere JSON-RPC-fout (L80-81). De time-out van de test is
voor de test `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

De rij over toestemming is de enige bewuste afwijking van de letter van
de specificatie in dit lab. De pagina over
[versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
zegt dat alles behalve een herkenbare moderne fout "een oude server
aanduidt." Het lab beschouwt een toestemmingsfout als bewijs in geen van beide richtingen en
stopt. Een client mag dat altijd doen: een client die alleen modern ondersteunt, faalt hier
toch, en een `initialize` die zonder toestemming wordt verzonden, lost het
toestemmingsprobleem niet op.

### Uitkomsten voor Streamable HTTP

Bij HTTP **MAG** een client die beide generaties ondersteunt eerst een moderne aanvraag proberen. Bij
`400 Bad Request`hoort hij **MOET** de body inspecteren: een herkenbare moderne fout
betekent dat de aanvraag opnieuw moet worden geprobeerd of gecorrigeerd; een lege of niet-herkende body betekent
terugvallen
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Antwoord | Dit lab | Test |
| --- | --- | --- |
| 400 met een lege body | Kandidaat voor oude generatie. Valt alleen terug als dat is toegestaan. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 of 403 | `PermissionDeniedError`, zelfs als terugvallen is toegestaan | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx of een time-out | `PeerUnavailableError`. Een storing is geen bewijs voor een generatie. | Afgedekt door de beleidscode; geen bevroren peer |

De HTTP-regel gaat over `400` bodies. Een `401` of `403` is afkomstig van
[autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, niet van versiebeheer, dus leest het lab dit nooit als een generatie. Het
testbeleid van de TypeScript-SDK maakt dezelfde keuze. De `mode="auto"` van SDK 2.3.0 doet dat niet: via HTTP wordt
een kale 401 een JSON-RPC-fout en valt de client terug.
`test_sdk_auto_mode_downgrades_on_a_bare_401` legt dat gedrag vast, zodat je
kunt zien waarom het lab er een omhulsel omheen zet.

> [!IMPORTANT]
> Een downgrade door een ontbrekend token verbergt het echte probleem. De client
> maakt verbinding via 2025-11-25 en faalt later, of werkt met minder functies, terwijl
> niemand naar de referenties kijkt. Geef toestemmingsfouten door voordat je de
> generatie in overweging neemt.

## Zorg dat een stille downgrade faalt

De compatibiliteitsmatrix van de specificatie zegt dat een client die alleen modern ondersteunt, verbinding met een oude
server niet kan maken, en dat de client **MOET** eerst testen zodat hij
deterministisch faalt en "de gebruiker een bruikbare foutmelding geeft"
([versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Het lab dwingt dit op twee manieren af:

1. **Bij het verbinden.** `negotiate(allow_legacy=False)` geeft
   `DowngradeRefusedError` een fout als de test een oude generatie aangeeft.
2. **Op basis van de trace.** `require_modern(records)` geeft `SilentDowngradeError`
   een fout, tenzij de wire een geslaagde `server/discover` laat zien en elk later
   verzoek `2026-07-28` in `_meta`heeft meegestuurd. Gebruik dit als CI-controle.

`test_client_requiring_modern_fails_loudly_on_old_peer` dekt beide gevallen af.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` laat
zien waarom de tweede controle belangrijk is: `Client(mode="2026-07-28")` stuurt geen test, dus
voert de oude peer de `tools/call` uit voordat de SDK het antwoord afwijst. De trace
laat zien dat de aanroep is uitgevoerd, en `require_modern` geeft dit aan.

## Niet-ondersteund is niet hetzelfde als mislukt

Als een peer een mogelijkheid niet aankondigt of een tool niet vermeldt, behandelt het lab
rapporten `unsupported` en niets verzendt. Een `failed` resultaat betekent dat het verzoek
is verzonden en er iets misging: een JSON-RPC-fout, `isError`, of een resultaat dat
van de tool schendt `outputSchema`. Voor beide zijn andere oplossingen nodig. Niet ondersteund
betekent dat je een andere route kiest. Mislukt betekent dat je onderzoek doet.

De [toolspecificatie](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
stelt dat servers **MUST** gestructureerde resultaten moeten retourneren die voldoen aan het uitvoer
schema, en dat clients ze **SHOULD** valideren. SDK 2.3.0 valideert bij
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) en geeft de foutmelding "Invalid structured content returned by tool" (L1154). Het
lab rapporteert dit als `failed`, in beide tijdperken.

| Geval | Resultaat | Test |
| --- | --- | --- |
| `structuredContent` voldoet `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` schendt `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Verouderde peer zonder de resources-mogelijkheid | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Verschillen tussen talen

Elke SDK gebruikt ergens nog 2025-11-25 als standaard, dus een upgrade alleen kan
ervoor zorgen dat je op de oude revisie blijft. In deze tabel zie je wat je moet wijzigen. Elke kaart bevat
de details en bronregels.

| Taal | Voor (stijl van 2025-11-25) | Na (2026-07-28) | Valkuil bij downgrade | Bron | Kaart |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` met `mode="auto"` of `mode="2026-07-28"` | Via HTTP `mode="auto"` downgradet bij een kale 401; een vastgezette versie stuurt geen probe | [Migreren naar v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server en core 2.4.0 plus `@modelcontextprotocol/node` 2.1.2; `serveStdio()` of `createMcpHandler()` met `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Een standaardwaarde `connect()` gebruikt nog steeds de handshake van 2025 | [Ondersteunt 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` ingesteld op een eerdere revisie | `ProtocolVersion = "2026-07-28"` bij server- en clientopties; `WithHttpTransport(o => o.Stateless = true)` | Een client zonder vastgezette versie valt terug na een `DiscoverProbeTimeout`van 5 seconden, wat een koude start kan missen | [v2.0.0-release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` en `.client`, inclusief de verouderde stateless server | `io.modelcontextprotocol.modern.server.McpServer` en `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Verouderde stateless is niet 2026-07-28; Spring AI blijft verouderd zonder de instelling | [v2.2.0-release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` met `ClientLifecycleMode::Discover` of `Auto`; `with_legacy_session_mode(false)` | `serve()` draait nog steeds `initialize` | [rmcp-v3.0.0-release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go en Ruby komen in deze cursus niet aan bod. De
[naslagnotities voor Go en Ruby](cards/reference-go-ruby.md) behandelen Go 1.9.0's
`StreamableHTTPOptions.Stateless` en Ruby 1.13.0's abonnementsbus.

> [!NOTE]
> De rijen met verschillen zijn gebaseerd op de getagde releaseopmerkingen en broncode van elke SDK. Het
> gedeelde transcript hieronder is op 2026-12-04 in elke taal uitgevoerd. Op elke kaart
> staat welke van de andere fragmenten de auteur ervan heeft uitgevoerd.

### Controleer elke taal aan de hand van één transcript

De stateless core-server van elke taal speelt hetzelfde transcript van negen stappen af
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) met
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Voer ze elk uit vanuit
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Taal | Map | Build | Transcripttest | Hier uitvoeren |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ja: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` dan `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ja, met een tijdelijke oplossing voor stdio (zie hieronder) |
| C# | `dotnet` | `dotnet restore` dan `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ja: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ja: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ja: `Ran 1 test`, `OK` |

De opdrachten gebruiken Windows-paden. Gebruik op macOS of Linux schuine strepen naar rechts.
De voorbeeld-CI voert hetzelfde transcript uit voor alle vijf talen.

Het transcript bracht één afwijking in de SDK aan het licht. De `serveStdio`
van TypeScript SDK 2.4.0
controleert de protocolversie niet meer na het eerste moderne verzoek, waardoor een `-32022`niet-ondersteunde versie de server bereikte in plaats van
terug te geven. De
[TypeScript-kaart](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
legt dit uit.

De [mogelijkhedenmatrix](capability-matrix.md) vermeldt voor elke functie en
taal welke test deze aantoont, welke gevallen naar verwachting
niet worden ondersteund en waarom een cel de status UNVERIFIED heeft.

De optionele [gedateerde waarneming op afstand](remote-observations/README.md) laat zien
waarom dit onderscheid ertoe doet: op 5 december weigerde Microsoft Learn moderne
discovery, terwijl een afzonderlijk geselecteerde verouderde verbinding 2025-06-18 onderhandelde.
De opnamen veranderen het doel van de cursus voor juli niet. Het normale lab blijft offline.

## Niveaus en tools beantwoorden verschillende vragen

- **SDK-niveaus.** Volgens de [SDK-lijst](https://modelcontextprotocol.io/docs/sdk),
  hebben Rust en Ruby niveau 1 en Java niveau 2. Een niveau garandeert geen ondersteuning voor
  uitbreidingen: de pagina over [SDK-niveaus](https://modelcontextprotocol.io/community/sdk-tiers)
  stelt dat uitbreidingen zoals Tasks "niet vereist zijn voor enig niveau".
- **Drie controles, drie vragen.** Een pakketherstel beantwoordt de vraag: "Zijn de vastgezette
  versies beschikbaar?" Een geslaagd [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  beantwoordt de vraag: "Heeft deze server deze ene client geantwoord?" Een geslaagd
  [conformiteitsscenario van de upstream](https://github.com/modelcontextprotocol/conformance)
  beantwoordt de vraag: "Gedraagt de server zich zoals dat scenario verwacht?"
  Conformance v0.1.16 is gepubliceerd op 2026-03-27, vóór de revisie van
  2026-07-28. Controleer dus of een scenario de revisie bestrijkt waarop je mikt. Geen van
  de drie vertelt je welke revisie een bepaalde verbinding heeft gebruikt. De trace
  doet dat wel.

## Voer het lab uit

Voer vanuit [`solution/python`](solution/python/README.md), de vastgezette SDK
uit en probeer eerst een moderne peer en daarna een verouderde:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Verwachte uitvoer:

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

Het tweede commando eindigt bewust met afsluitcode 1. De
[Python-oplossing](solution/python/README.md) vermeldt de andere peers: een die stil blijft,
een met ongeldige gegevens en een die weigert met een machtigingsfout.

## Verifiëren

Voer vanuit `solution/python`het volgende uit:

```powershell
python -W error -m unittest -v test_migration
```

Verwacht `Ran 25 tests` en `OK`. De testsuite heeft geen netwerk nodig en tests
die wachten op een stille peer slagen na een time-out van 0,5 seconde in plaats van te blijven slapen. Ook
wordt gecontroleerd dat:

- de vastgelegde traces voor vóór, na en terugval respectievelijk 2025-11-25,
  2026-07-28 en een bewuste terugval aantonen, en een nieuwe opname ermee overeenkomt
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 een `x-mcp-header` annotatie op een `float` parameter afwijst wanneer
  je de tool registreert (`test_x_mcp_header_is_validated_at_registration`).
  De [toolspecificatie](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  staat de annotatie alleen toe op parameters van het type integer, string en boolean.

De [README van de Python-oplossing](solution/python/README.md#verify) koppelt alle 25
tests aan wat ze aantonen.

## Herkomst van bronnen

- Specificatie 2026-07-28:
  [achterwaartse compatibiliteit van stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [achterwaartse compatibiliteit van Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [levenscyclus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  en de [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, en
  `src/mcp/server/mcpserver/tools/base.py`. De
  [releaseopmerkingen voor v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  beschrijven validatie `x-mcp-header` bij registratie (#3620).
- De TypeScript-, C-#, Java-, Rust-, Go- en Ruby-bronnen staan vermeld op elke
  [kaart](#language-deltas).
- De bevroren peers in `solution/python` gebruiken alleen de standaardbibliotheek voor
  hun wire-bytes, zodat een SDK-upgrade niet kan veranderen wat ze verzenden.

Ga terug naar het [leertraject van de module](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
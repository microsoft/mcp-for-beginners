# Migrera en november-peer och bevisa vilket protokoll som kördes

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Att uppgradera ett SDK talar inte om vilket protokoll din anslutning använder. En
klient som byggts för 2026-07-28 kan fortfarande prata med en gammal
server via 2025-11-25 utan att något går fel. I den här labben undersöker du gamla och nya peers, använder reservläge
till novemberrevisionen bara när du har tillåtit det och sparar en wire-spårning
som bevisar vilken revision som kördes.

Tänk dig ett telefonsamtal där du börjar med att fråga: ”Talar du den nya
dialekten?” Om de svarar på den fortsätter ni. Om de säger: ”Ja, men bara
de här versionerna”, väljer du en av dem och behåller den nya dialekten. Om de
blir förvirrade eller inte svarar byter du till den gamla dialekten, men bara om du har
tillåtelse. Och om de säger: ”Du får inte ringa det här numret” byter du inte
dialekt. Du går och skaffar tillstånd.

## Lärandemål

- Jämför en anslutning med 2025-11-25 med en anslutning med 2026-07-28 på wire-nivå.
- Undersök med `server/discover` och hantera alla utfall som specifikationen definierar.
- Skapa en klient som kräver 2026-07-28 och som misslyckas tydligt i stället för att nedgradera.
- Håll behörighetsfel utanför reservlogiken.
- Rapportera en funktion som inte stöds på ett annat sätt än en funktion som misslyckades.
- Hitta migreringsskillnaderna för Python, TypeScript, C#, Java och Rust, och
  kontrollera var och en mot en gemensam wire-transkription.

## Förkunskaper

Slutför [tillståndslösa förfrågningar och explicita handtag](../17-stateless-core/README.md)
först. Den introducerar `server/discover`, per förfrågan `_meta`och den gemensamma
wire-transkription som den här labben återanvänder.

| Språk | Körtid | Låst SDK-version | Instruktioner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-lösning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript-lösning](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# lösning](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust-lösning](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java-lösning](solution/java/README.md) |

Labben körs offline. Varje peer är en lokal process, och inga molnresurser eller
autentiseringsuppgifter behövs. Python är huvudspåret, och de frysta Python-peers
i [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) betjänar alla språk. TypeScript-,
C#, Rust- och Java-lösningarna driver samma peers med sina respektive SDK:er och
sparar sina egna spårningar. Java SDK 2.2.0 har inget automatiskt reservläge, så Java-
lösningen gör nedgraderingen till ett uttryckligt val. Varje språk får också ett
[migreringskort](#language-deltas). Go finns endast som referensanteckning.

## Vad som ändrats mellan revisionerna

Ändringsloggen för [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
tar bort `initialize` handskakningen och sessionerna (SEP-2575, SEP-2567). Dessa
rader visar de ändringar du kan se på wire-nivå:

| | 2025-11-25 (före) | 2026-07-28 (efter) |
| --- | --- | --- |
| Inledning | `initialize`, sedan `notifications/initialized` | Valfri `server/discover` undersökning |
| Var versionen finns | I handskakningen, en gång per anslutning | I `_meta` vid varje förfrågan |
| Serveridentitet | `serverInfo` i `initialize` resultatet | `io.modelcontextprotocol/serverInfo` i resultatet `_meta` |
| Tillstånd | En session per anslutning (`Mcp-Session-Id` på HTTP) | Inget; varje förfrågan är fristående ([livscykel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Resultat | Enkla resultatobjekt | Innehåller `resultType`, till exempel `"complete"` (SEP-2322); listresultat innehåller också `ttlMs` och `cacheScope` (SEP-2549) |
| Versionskonflikt | Servern väljer en version i sitt svar | `-32022` `UnsupportedProtocolVersionError` med `data.supported` ([versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

I Python är serverändringen liten. `MCPServer` ersätter `FastMCP`, och samma
process accepterar fortfarande en gammal klients handskakning. Därför kunde en och samma server
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), ge både spårningarna före
och efter nedan:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Det är i klientändringen som nedgraderingar gömmer sig. Lager som byggts för hand talar fortfarande
2025-11-25 på SDK 2.3.0. `Client` undersöker som standard:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Python- [kortet](cards/python.md) innehåller hela före- och efterförloppet, med
lägestabellen och de inspelade spårningarna.

## Läs wire-trafiken: före, efter och reservläge

Det här är labbens kommenterade transkription. Den är byggd från de tre incheckade
spårningarna i [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Varje `→` eller `←`
-rad är ett JSON-RPC-meddelande i kompakt form, med `…` där fält har tagits bort.
`→` är klient till server och `←` är server till klient.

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

Spårningsfilerna innehåller också `event` poster som `probe` och `negotiated`.
Det här är klientens anteckningar, inte wire-meddelanden. `prove_revision()` ignorerar
dem och avgör vilken era det gäller enbart utifrån meddelandena.

> [!TIP]
> Den här transkriptionen är till för läsning. Den maskinkontrollerade finns
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) i den
> grundläggande lektionen om tillståndslöshet. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> spelar upp den mot valfritt språks server, vilket visas i
> [Kontrollera alla språk mot en transkription](#check-every-language-against-one-transcript).

## Avgör när reservläge ska användas

Reglerna för [bakåtkompatibilitet med stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
säger att en klient som stöder båda erorna **BÖR** undersöka med `server/discover`
innan någon annan förfrågan skickas. Utfallet avgör vilken era som används:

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

Reservläget **FÅR INTE** vara knutet till en specifik felkod, eftersom äldre
servrar svarar på en okänd förfrågan före`initialize` med ”implementationsdefinierade
fel” (vanligen `-32601` eller `-32602`) inte alls”
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio-utfall

| Undersökningsutfall | Specifikationens regel | Det här labbens `negotiate()` | SDK 2.3.0 `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Modern. Välj en version från `supportedVersions`. | Modern | Modern | `test_discover_success_runs_modern` |
| (b) `-32022` med en gemensam version | Modern. Använd en angiven version; använd inte reservläge. | Försöker igen en gång med den versionen | Försöker igen en gång | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, ingen gemensam version | Modern. Använd inte reservläge. | `NoMutualVersionError` | Ger ett fel om `supported` endast listar moderna versioner; annars används reservläge | `test_no_mutual_version_never_falls_back` |
| `-32020` eller `-32021` | Igenkända moderna fel visar att servern är modern | `ModernPeerError` | Använder reservläge | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, ett annat fel eller ett resultat som inte är ett `DiscoverResult` | Äldre. Använd reservläge. | Använder reservläge endast om det är tillåtet | Använder reservläge | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Inget svar inom tidsgränsen | Äldre. Använd reservläge. | Använder reservläge endast om det är tillåtet; tidsgränsen kan injiceras | Använder reservläge efter 10 sekunder | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Behörighetsfel (`-32010`, en implementationsdefinierad kod som den här labben använder) | Enligt ordalydelsen: ”alla andra fel”, alltså äldre | `PermissionDeniedError`; använder aldrig reservläge | Använder reservläge | `test_permission_error_on_the_probe_never_falls_back` |

SDK-kolumnen hämtas från `negotiate_auto` i
`mcp/client/_probe.py` (L52-114). SDK:t försöker igen vid en gemensam `-32022` (L72-77)
och skickar `initialize` vid alla andra JSON-RPC-fel (L80-81). Dess undersöknings-
tidsgräns är `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Behörighetsraden är labbens enda avsiktliga avvikelse från specifikationens ordalydelse.
Sidan om
[versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
säger att allt annat än ett igenkänt modernt fel ”identifierar en äldre
server”. Labben behandlar ett behörighetsfel som något som inte ger belägg åt något håll och
avbryter. En klient kan alltid göra det: en klient som endast stöder moderna versioner misslyckas ändå här,
och en `initialize` som skickas utan behörighet löser inte
behörighetsproblemet.

### Utfall för Streamable HTTP

Över HTTP FÅR en klient som stöder båda erorna **försöka** med en modern förfrågan först. På
`400 Bad Request`bör den **inspektera** innehållet: ett igenkänt modernt fel
innebär att förfrågan ska skickas igen eller korrigeras, och ett tomt eller okänt innehåll innebär att
reservläge ska användas
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Svar | Den här labben | Test |
| --- | --- | --- |
| 400 med tomt innehåll | Kandidat för äldre. Använder reservläge endast om det är tillåtet. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 eller 403 | `PermissionDeniedError`, även när reservläge är tillåtet | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx eller tidsgränsöverskridning | `PeerUnavailableError`. Ett avbrott är inget belägg för en viss era. | Täcks av policykoden; ingen fryst peer |

HTTP-regeln handlar om `400` innehåll. Ett `401` eller `403` kommer från
[autentisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
inte versionshantering, så labben tolkar det aldrig som ett tecken på era. TypeScript SDK:ts
undersökningspolicy gör samma bedömning. SDK 2.3.0:s `mode="auto"` gör inte det: över HTTP blir
ett naket 401 ett JSON-RPC-fel och klienten nedgraderar.
`test_sdk_auto_mode_downgrades_on_a_bare_401` dokumenterar det beteendet så att du
kan se varför labben kapslar in det.

> [!IMPORTANT]
> En nedgradering som orsakas av en saknad token döljer det verkliga problemet. Klienten
> ansluter med 2025-11-25 och misslyckas sedan, eller fungerar med färre funktioner, utan att
> någon kontrollerar autentiseringsuppgifterna. Rapportera behörighetsfel innan du överväger
> vilken era det gäller.

## Få en tyst nedgradering att misslyckas

Specifikationens kompatibilitetsmatris säger att en modern klient mot en äldre
server misslyckas, och klienten **BÖR** undersöka först så att den misslyckas
deterministiskt och ”visar användaren ett fel som går att agera på”
([versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Labben verkställer detta på två sätt:

1. **Vid anslutning.** `negotiate(allow_legacy=False)` ger ett fel
   `DowngradeRefusedError` när undersökningen visar att servern är äldre.
2. **Utifrån spårningen.** `require_modern(records)` ger ett fel `SilentDowngradeError`
   om inte wire-trafiken visar en lyckad `server/discover` och att varje senare
   förfrågan innehöll `2026-07-28` i `_meta`. Använd detta som en CI-kontroll.

`test_client_requiring_modern_fails_loudly_on_old_peer` täcker båda fallen.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` visar
varför den andra kontrollen är viktig: `Client(mode="2026-07-28")` skickar ingen undersökning, så
den gamla peern körs innan SDK:t avvisar svaret. Spårningen `tools/call` visar att anropet kördes, och
markerar det. `require_modern` markerar det.

## Stöds inte är inte samma sak som misslyckades

När en peer inte annonserar en funktion eller inte listar ett verktyg, labben
rapporterar `unsupported` och skickar ingenting. Ett `failed` utfall innebär att begäran
skickades iväg och något gick fel: ett JSON-RPC-fel, `isError`, eller ett resultat som
bryter mot verktygets `outputSchema`schema. De två kräver olika åtgärder. Unsupported
innebär att du väljer en annan väg. Failed innebär att du undersöker saken.

I [verktygsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
anger att servrar **MÅSTE** returnera strukturerade resultat som överensstämmer med utdata-
schemat, och klienter **BÖR** validera dem. SDK 2.3.0 validerar vid
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) och utlöser ”Invalid structured content returned by tool” (L1154). Laboratoriet
rapporterar detta som `failed`Unsupported

| Fall | Utfall | Test |
| --- | --- | --- |
| `structuredContent` matchar `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` misslyckas `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Äldre peer utan resources-funktionen | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Språkskillnader

Varje SDK behåller 2025-11-25 som standard någonstans, så en uppgradering ensam kan
lämna dig kvar på den gamla revisionen. Den här tabellen visar vad du behöver ändra. Varje kort innehåller
detaljerna och källraderna.

| Språk | Före (2025-11-25-stil) | Efter (2026-07-28) | Fallgrop vid nedgradering | Källa | Kort |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` med `mode="auto"` eller `mode="2026-07-28"` | Via HTTP, `mode="auto"` nedgraderar vid ett naket 401; en versionslåsning skickar ingen prob | [Migrera till v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Klient, server och core 2.4.0 samt `@modelcontextprotocol/node` 2.1.2; `serveStdio()` eller `createMcpHandler()` med `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Ett standardvärde `connect()` är fortfarande 2025-handskakningen | [Stöd för 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Tillståndsbevarande HTTP; `ProtocolVersion` kvar på en tidigare revision | `ProtocolVersion = "2026-07-28"` i server- och klientalternativen; `WithHttpTransport(o => o.Stateless = true)` | En klient utan versionslåsning går tillbaka efter en 5-sekunders `DiscoverProbeTimeout`timeout, som en kallstart kan missa | [v2.0.0-version](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` och `.client`inklusive den äldre tillståndslösa servern | `io.modelcontextprotocol.modern.server.McpServer` och `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Den äldre tillståndslösa varianten är inte 2026-07-28; Spring AI förblir äldre utan inställningen | [v2.2.0-version](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` med `ClientLifecycleMode::Discover` eller `Auto`; `with_legacy_session_mode(false)` | `serve()` kör fortfarande `initialize` | [rmcp-v3.0.0-version](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go och Ruby ingår inte som spår i den här kursen. De
[Referensanteckningarna för Go och Ruby](cards/reference-go-ruby.md) behandlar Go 1.9.0:s
`StreamableHTTPOptions.Stateless` och Ruby 1.13.0:s prenumerationsbuss.

> [!NOTE]
> Skillnadsraderna kommer från varje SDK:s versionsmärkta versionsanteckningar och källkod. Den
> gemensamma transkriptionen nedan kördes i alla språk den 2026-12-04. Varje kort
> anger vilka av sina övriga kodsnuttar författaren körde.

### Kontrollera varje språk mot samma transkription

Varje språks tillståndslösa kärnserver spelar upp samma sekvens med nio steg
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) med
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Kör varje från
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Språk | Mapp | Bygge | Transkriptionstest | Kör här |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ja: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` sedan `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ja, med en stdio-workaround (se nedan) |
| C# | `dotnet` | `dotnet restore` sedan `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ja: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ja: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ja: `Ran 1 test`, `OK` |

Kommandona använder Windows-sökvägar. På macOS eller Linux använder du snedstreck framåt.
Exempel på CI-körningar använder samma transkription för alla fem språk.

Transkriptionen avslöjade en avvikelse i SDK:t. TypeScript SDK 2.4.0:s `serveStdio`
slutar kontrollera protokollversionen efter den första moderna begäran, så en
version som inte stöds nådde servern i stället för att returnera `-32022`.
TypeScript-lösningen lägger till en märkt kontroll per begäran. På
[TypeScript-kortet](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
förklaras det.

Den [kapabilitetsmatrisen](capability-matrix.md) listar, för varje funktion och
språk, testet som bevisar det, fallen som förväntas vara
utan stöd och anledningen till att en cell är UNVERIFIED.

Den valfria [daterade fjärrobservationen](remote-observations/README.md) visar
varför den här skillnaden spelar roll: den 5 december avvisade Microsoft Learn modern
upptäckt, medan en separat vald äldre anslutning förhandlade fram 2025-06-18.
Insamlingarna ändrar inte kursens mål från juli. Det vanliga labbet förblir offline.

## Nivåer och verktyg besvarar olika frågor

- **SDK-nivåer.** I [SDK-listan](https://modelcontextprotocol.io/docs/sdk),
  är Rust och Ruby Tier 1 och Java Tier 2. En nivå utlovar inte
  stöd för tillägg: sidan [om SDK-nivåer](https://modelcontextprotocol.io/community/sdk-tiers)
  anger att tillägg som Tasks ”inte krävs för någon nivå”.
- **Tre kontroller, tre frågor.** En paketåterställning besvarar frågan ”Går de fastlåsta
  versionerna att lösa?” En [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  framgång besvarar frågan ”Svarade den här servern den här klienten?” Ett godkänt
  [uppströms test av överensstämmelse](https://github.com/modelcontextprotocol/conformance)
  scenario besvarar frågan ”Beter sig servern som scenariot förväntar sig?”
  Conformance v0.1.16 publicerades 2026-03-27, före revisionen 2026-07-28,
  så kontrollera att ett scenario omfattar den revision du siktar på. Ingen av
  de tre visar vilken revision en viss anslutning använde. Spåret
  gör det.

## Kör labben

Från [`solution/python`](solution/python/README.md), installera den fastlåsta SDK:n
och prova en modern peer, sedan en äldre:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Förväntat resultat:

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

Det andra kommandot avslutas avsiktligt med kod 1.
[Python-lösningen](solution/python/README.md) listar de andra peer-varianterna: en tyst
en, en med skräpdata och en som avvisar med ett behörighetsfel.

## Verifiera

Från `solution/python`, kör:

```powershell
python -W error -m unittest -v test_migration
```

Förvänta dig `Ran 25 tests` och `OK`. Testsviten behöver inget nätverk, och tester
som väntar på en tyst peer klarar en timeout på 0,5 sekunder i stället för att sova. Den
kontrollerar också att:

- De incheckade spåren före, efter och för återgång bevisar 2025-11-25,
  2026-07-28 och en avsiktlig återgång, och en ny inspelning matchar dem
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 avvisar en `x-mcp-header` anteckning på en `float` parameter när
  du registrerar verktyget (`test_x_mcp_header_is_validated_at_registration`).
  Specifikationen för [verktyg](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  tillåter anteckningen endast på parametrar av typen integer, string och boolean.

README-filen för [Python-lösningen](solution/python/README.md#verify) kopplar alla 25
tester till vad de bevisar.

## Källproveniens

- Specifikation 2026-07-28:
  [bakåtkompatibilitet för stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [bakåtkompatibilitet för Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [livscykel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [verktyg](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  och [ändringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, och
  `src/mcp/server/mcpserver/tools/base.py`.
  [versionsanteckningarna för v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  beskriver registreringsbaserad `x-mcp-header` validering (#3620).
- Källorna för TypeScript, C#, Java, Rust, Go och Ruby listas i varje
  [kort](#language-deltas).
- De frysta peer-varianterna i `solution/python` använder endast standardbiblioteket för
  sina wire-bytes, så en SDK-uppgradering kan inte ändra vad de skickar.

Gå tillbaka till [modulens inlärningsväg](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
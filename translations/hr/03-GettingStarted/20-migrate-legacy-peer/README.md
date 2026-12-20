# Migrirajte vršnjaka iz studenoga i dokažite koji se protokol koristio

> Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nadogradnja SDK-a ne govori vam koji protokol koristi vaša veza. Klijent
izrađen za 2026-07-28 i dalje može komunicirati s poslužiteljem iz
2025-11-25, a da ništa ne zakaže. U ovoj laboratorijskoj vježbi ispitujete stare i nove vršnjake, vraćate se
na reviziju iz studenoga samo kada ste to dopustili i bilježite trag na žici
koji dokazuje koja se revizija koristila.

Zamislite telefonski poziv u kojem počinjete pitanjem: „Govorite li novim
dijalektom?” Ako odgovore njime, nastavite. Ako kažu: „Da, ali samo
ovim verzijama”, odaberete jednu od njih i nastavite koristiti novi dijalekt. Ako su
zbunjeni ili ne odgovore, prijeđete na stari dijalekt, ali samo ako vam je to
dopušteno. A ako kažu: „Nije vam dopušteno zvati ovaj broj”, ne
prelazite na drugi dijalekt. Idete zatražiti dopuštenje.

## Ciljevi učenja

- Usporedite komunikaciju na žici za vezu iz 2025-11-25 i vezu iz 2026-07-28.
- Ispitajte pomoću `server/discover` i obradite svaki ishod definiran specifikacijom.
- Izradite klijent koji zahtijeva 2026-07-28 i glasno prijavljuje pogrešku umjesto da se vrati na stariju verziju.
- Pogreške dopuštenja držite izvan logike povratka na stariju verziju.
- Nepodržanu značajku prijavite drukčije od one koja nije uspjela.
- Pronađite razlike pri migraciji za Python, TypeScript, C#, Javu i Rust te
  provjerite svaku u odnosu na jedan zajednički zapis komunikacije.

## Preduvjeti

Najprije dovršite [bezstanje zahtjeve i eksplicitne ručice](../17-stateless-core/README.md)
. U njemu se predstavljaju `server/discover`, po zahtjevu `_meta`i zajednički
zapis komunikacije koji se ponovno koristi u ovoj laboratorijskoj vježbi.

| Jezik | Okruženje izvođenja | Zaključana verzija SDK-a | Upute |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rješenje za Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Rješenje za TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Rješenje za C# rješenje](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rješenje za Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Rješenje za Javu](solution/java/README.md) |

Laboratorijska vježba ne zahtijeva mrežnu vezu. Svaki je vršnjak lokalni proces i nisu potrebni resursi u oblaku ni
vjerodajnice. Glavni je smjer Python, a zamrznuti Python vršnjaci
u [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) služe svim jezicima. Rješenja za TypeScript,
C#, Rust i Javu koriste iste vršnjake sa svojim SDK-om i
bilježe vlastiti trag. Java SDK 2.2.0 nema automatski povratak na stariju verziju, stoga Java
rješenje eksplicitno odabire vraćanje na stariju verziju. Svaki jezik dobiva i
[karticu za migraciju](#language-deltas). Go je samo referentna bilješka.

## Što se promijenilo između revizija

Dnevnik promjena za [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
uklanja `initialize` rukovanje i sesije (SEP-2575, SEP-2567). Ovi
redci prikazuju promjene vidljive na žici:

| | 2025-11-25 (prije) | 2026-07-28 (poslije) |
| --- | --- | --- |
| Početak | `initialize`, zatim `notifications/initialized` | Neobavezno `server/discover` ispitivanje |
| Gdje se nalazi verzija | U rukovanju, jednom po vezi | U `_meta` pri svakom zahtjevu |
| Identitet poslužitelja | `serverInfo` u `initialize` rezultatu | `io.modelcontextprotocol/serverInfo` u rezultatu `_meta` |
| Stanje | Sesija po vezi (`Mcp-Session-Id` na HTTP-u) | Nema ga; svaki je zahtjev samostalan ([životni ciklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Rezultati | Obični objekti rezultata | Sadrže `resultType`, primjerice `"complete"` (SEP-2322); rezultati popisa sadrže i `ttlMs` i `cacheScope` (SEP-2549) |
| Nepodudaranje verzija | Poslužitelj odabire verziju u svom odgovoru | `-32022` `UnsupportedProtocolVersionError` s `data.supported` ([upravljanjem verzijama](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

U Pythonu je promjena na poslužitelju mala. `MCPServer` zamjenjuje `FastMCP`, a
isti proces i dalje prihvaća rukovanje klijenta stare verzije. Zato jedan poslužitelj
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), proizveo je tragove prije
i poslije u nastavku:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

U promjeni klijenta krije se povratak na stariju verziju. Slojevi izrađeni ručno i dalje govore
2025-11-25 uz SDK 2.3.0. `Client` ispituje prema zadanim postavkama:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Kartica za [Python](cards/python.md) sadrži cijeli prikaz prije i poslije, s tablicom
načina rada i snimljenim tragovima.

## Pročitajte komunikaciju na žici: prije, poslije i povratak na stariju verziju

Ovo je komentirani zapis laboratorijske vježbe. Izrađen je na temelju triju predanih
tragova u [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Svaki `→` ili `←`
redak jedna je poruka JSON-RPC-a, sažeta, a `…` označuje polja koja su izostavljena.
`→` označava smjer od klijenta prema poslužitelju, a `←` od poslužitelja prema klijentu.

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

Datoteke tragova sadrže i `event` zapise kao što su `probe` i `negotiated`.
. To su bilješke klijenta, a ne poruke na žici. `prove_revision()` zanemaruje
ih i određuje razdoblje samo na temelju poruka.

> [!TIP]
> Ovaj je zapis namijenjen čitanju. Zapis koji se provjerava automatski nalazi se
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) u
> lekciji o jezgri bez stanja. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ponovno ga izvodi na poslužitelju bilo kojeg jezika, kao što je prikazano u odjeljku
> [Provjerite sve jezike u odnosu na jedan zapis](#check-every-language-against-one-transcript).

## Odlučite kada se vratiti na stariju verziju

Pravila [za kompatibilnost unatrag putem stdio sučelja](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
kažu da klijent koji podržava oba razdoblja **TREBAO BI** ispitati pomoću `server/discover`
prije bilo kojeg drugog zahtjeva. Ishod određuje razdoblje:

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

Povratak na stariju verziju **NE SMIJE** ovisiti o jednom određenom kodu pogreške, jer naslijeđeni
poslužitelji na nepoznat zahtjev prije`initialize` odgovaraju pogreškama „čije je ponašanje definirano implementacijom
pogreške (najčešće `-32601` ili `-32602`) uopće ne odgovore”
([putem stdio sučelja](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Ishodi putem stdio sučelja

| Ishod ispitivanja | Odluka prema specifikaciji | SDK u ovoj `negotiate()` | laboratorijskoj vježbi, 2.3.0 `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderno. Odaberite verziju iz `supportedVersions`. | Modernog | Modernog | `test_discover_success_runs_modern` |
| (b) `-32022` s uzajamno podržanom verzijom | Moderno. Upotrijebite navedenu verziju; nemojte se vraćati na stariju. | Ponovno pokušava jednom s tom verzijom | Ponovno pokušava jednom | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, bez uzajamne verzije | Moderno. Nemojte se vraćati na stariju. | `NoMutualVersionError` | Daje pogrešku ako `supported` navodi samo moderne verzije; u protivnom se vraća na stariju | `test_no_mutual_version_never_falls_back` |
| `-32020` ili `-32021` | Prepoznate moderne pogreške upućuju na moderan poslužitelj | `ModernPeerError` | Vraća se na stariju verziju | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, druga pogreška ili rezultat koji nije `DiscoverResult` | Naslijeđeno. Vrati se na stariju verziju. | Vraća se na stariju verziju samo ako je to dopušteno | Vraća se na stariju verziju | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Nema odgovora unutar vremenskog ograničenja | Naslijeđeno. Vrati se na stariju verziju. | Vraća se na stariju verziju samo ako je to dopušteno; vremensko ograničenje može se zadati | Vraća se na stariju verziju nakon 10 sekundi | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Pogreška dopuštenja (`-32010`, kod definiran implementacijom koji se koristi u ovoj laboratorijskoj vježbi) | Doslovno prema specifikaciji, „bilo koja druga pogreška”, dakle naslijeđeno | `PermissionDeniedError`; nikad se ne vraća na stariju verziju | Vraća se na stariju verziju | `test_permission_error_on_the_probe_never_falls_back` |

Stupac SDK-a preuzet je iz `negotiate_auto` u
`mcp/client/_probe.py` (L52-114). SDK ponovno pokušava uz uzajamno `-32022` (L72-77)
i šalje `initialize` za svaku drugu pogrešku JSON-RPC-a (L80-81). Vremensko ograničenje ispitivanja
iznosi `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Redak o dopuštenju predstavlja jedino namjerno odstupanje ove laboratorijske vježbe od doslovnog teksta
specifikacije. Stranica o
[upravljanju verzijama](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
kaže da sve osim prepoznate moderne pogreške „ukazuje na naslijeđeni
poslužitelj”. Laboratorijska vježba tretira pogrešku dopuštenja kao dokaz koji ne upućuje ni na što
i zaustavlja se. Klijent to uvijek može učiniti: klijent koji podržava samo modernu verziju ionako ovdje ne uspijeva, a
zahtjev `initialize` poslan bez dopuštenja ne rješava
problem s dopuštenjem.

### Ishodi putem Streamable HTTP-a

Na HTTP-u klijent koji podržava oba razdoblja **MOŽE** najprije isprobati moderan zahtjev. Na
`400 Bad Request`, **TREBAO BI** pregledati tijelo: prepoznata moderna pogreška
znači ponovno pokušati ili ispraviti zahtjev, a prazno ili neprepoznato tijelo znači
vratiti se na stariju verziju
([putem Streamable HTTP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Odgovor | Ova laboratorijska vježba | Test |
| --- | --- | --- |
| 400 s praznim tijelom | Mogući naslijeđeni poslužitelj. Vraća se na stariju verziju samo ako je to dopušteno. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 ili 403 | `PermissionDeniedError`, čak i kad je povratak na stariju verziju dopušten | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx ili istek vremena | `PeerUnavailableError`. Prekid rada nije dokaz razdoblja. | Obuhvaćeno pravilima; nema zamrznutog vršnjaka |

Pravilo za HTTP odnosi se na `400` tijela. Odgovor `401` ili `403` dolazi iz
[autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, a ne upravljanja verzijama, pa ga laboratorijska vježba nikad ne smatra pokazateljem razdoblja. Pravila ispitivanja SDK-a za TypeScript
donose istu odluku. SDK 2.3.0 `mode="auto"` to ne čini: putem HTTP-a
obični 401 postaje pogreška JSON-RPC-a i klijent se vraća na stariju verziju.
`test_sdk_auto_mode_downgrades_on_a_bare_401` bilježi to ponašanje kako biste
vidjeli zašto ga laboratorijska vježba obavija dodatnom logikom.

> [!IMPORTANT]
> Povratak na stariju verziju zbog nedostajućeg tokena prikriva stvarni problem. Klijent
> se povezuje putem 2025-11-25, a zatim kasnije ne uspijeva ili radi s manje značajki, dok
> nitko ne provjerava vjerodajnice. Prije nego što razmotrite
> razdoblje, prijavite pogreške dopuštenja.

## Zaustavite neprimjetan povratak na stariju verziju

Matrica kompatibilnosti specifikacije navodi da klijent koji podržava samo modernu verziju ne uspijeva pri povezivanju s naslijeđenim
poslužiteljem, a klijent **TREBAO BI** najprije ispitati kako bi neuspjeh bio
predvidljiv i „korisniku prikazao jasnu poruku s uputama za daljnje postupanje”
([u odjeljku o upravljanju verzijama](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Laboratorijska vježba provodi to dvostrukom provjerom:

1. **Pri povezivanju.** `negotiate(allow_legacy=False)` stvara pogrešku
   `DowngradeRefusedError` kad ispitivanje pokaže naslijeđenu verziju.
2. **U tragu.** `require_modern(records)` stvara pogrešku `SilentDowngradeError`
   osim ako se na žici ne vidi uspješan `server/discover` i svaki kasniji
   zahtjev nije sadržavao `2026-07-28` u `_meta`. Upotrijebite to kao provjeru u CI-ju.

`test_client_requiring_modern_fails_loudly_on_old_peer` obuhvaća oboje.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` pokazuje
zašto je druga provjera važna: `Client(mode="2026-07-28")` ne šalje ispitivanje, pa
stari vršnjak izvršava poziv `tools/call` prije nego što SDK odbije odgovor. Trag
pokazuje da je poziv izvršen, a `require_modern` to označava.

## Nepodržano nije isto što i neuspjelo

Kad vršnjak ne oglašava mogućnost ili ne navodi alat, laboratorijska vježba
prijavljuje `unsupported` i ne šalje ništa. Ishod `failed` znači da je zahtjev
poslan i da se nešto pokvarilo: pogreška JSON-RPC-a, `isError`ili rezultat koji
krši `outputSchema`alata. Za ta dva slučaja potrebni su različiti popravci. Nepodržano
znači da odaberete drugi put. Neuspjelo znači da istražite uzrok.

Specifikacija [alata](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
kaže da poslužitelji **MORAJU** vraćati strukturirane rezultate koji odgovaraju izlaznoj
shemi, a klijenti **TREBALI BI** ih provjeravati. SDK 2.3.0 provjerava ih na
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) i javlja pogrešku „Invalid structured content returned by tool” (L1154). Laboratorijska vježba to bilježi kao
u oba razdoblja. `failed`slučaj

| Slučaj | Ishod | Test |
| --- | --- | --- |
| `structuredContent` odgovara `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` krši `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Zastarjeli partnerski sustav bez mogućnosti resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Razlike među jezicima

Svaki SDK negdje zadržava 2025-11-25 kao zadanu vrijednost, pa vas sama nadogradnja može
ostaviti na staroj reviziji. Ova tablica prikazuje što treba promijeniti. Svaka kartica sadrži
pojedinosti i izvorne retke.

| Jezik | Prije (u stilu 2025-11-25) | Poslije (2026-07-28) | Zamka pri snižavanju verzije | Izvor | Kartica |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` s `mode="auto"` ili `mode="2026-07-28"` | Preko HTTP-a, `mode="auto"` vraća se na stariju verziju uz goli 401; uz fiksiranu verziju ne šalje se probno pitanje | [Nadogradnja na v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | klijent, poslužitelj i jezgra 2.4.0 te `@modelcontextprotocol/node` 2.1.2; `serveStdio()` ili `createMcpHandler()` s `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Zadana vrijednost `connect()` i dalje je rukovanje 2025 | [Podrška za 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP sa stanjem; `ProtocolVersion` ostao na ranijoj reviziji | `ProtocolVersion = "2026-07-28"` za opcije poslužitelja i klijenta; `WithHttpTransport(o => o.Stateless = true)` | Neprikvačeni klijent vraća se na stariju verziju nakon 5 sekundi `DiscoverProbeTimeout`, što se može propustiti pri hladnom pokretanju | [izdanje v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` i `.client`, uključujući zastarjeli poslužitelj bez stanja | `io.modelcontextprotocol.modern.server.McpServer` i `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Zastarjeli poslužitelj bez stanja ne koristi 2026-07-28; Spring AI ostaje na zastarjelom načinu bez te postavke | [izdanje v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` s `ClientLifecycleMode::Discover` ili `Auto`; `with_legacy_session_mode(false)` | `serve()` i dalje radi `initialize` | [izdanje rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go i Ruby nisu obrađeni u ovom tečaju. Bilješke
[za Go i Ruby](cards/reference-go-ruby.md) obuhvaćaju Go 1.9.0 i njegov
`StreamableHTTPOptions.Stateless` pretplatnički sabirnik Rubyja 1.13.0.

> [!NOTE]
> Redci s razlikama temelje se na bilješkama o izdanjima i izvornom kodu svake verzije SDK-a. Zajednički
> transkript u nastavku pokrenut je u svim jezicima 2026-12-04. Na svakoj kartici
> navedeno je koje je druge isječke njezin autor pokrenuo.

### Provjerite svaki jezik prema istom transkriptu

Jezgra poslužitelja bez stanja za svaki jezik ponavlja isti transkript u devet koraka
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) s
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Pokrenite svaki iz
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Jezik | Mapa | Izgradnja | Test transkripta | Pokreni ovdje |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Da: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` zatim `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Da, uz zaobilazno rješenje za stdio (pogledajte u nastavku) |
| C# | `dotnet` | `dotnet restore` zatim `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Da: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Da: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Da: `Ran 1 test`, `OK` |

Naredbe koriste putanje za Windows. Na macOS-u ili Linuxu upotrijebite kose crte.
Uzorci CI-ja pokreću isti transkript za svih pet jezika.

Transkript je otkrio jedno odstupanje SDK-a. U SDK-u TypeScript 2.4.0 `serveStdio`
prestaje provjeravati verziju protokola nakon prvog modernog zahtjeva, pa je
nepodržana verzija stigla do poslužitelja umjesto da se vrati `-32022`. Rješenje za
TypeScript dodaje označenu provjeru za svaki zahtjev. To objašnjava kartica za
[TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

Matrica [mogućnosti](capability-matrix.md) navodi za svaku značajku i
jezik test koji je potvrđuje, slučajeve za koje se očekuje da budu
nepodržani te razlog zašto je ćelija označena kao UNVERIFIED.

Neobvezno [datirano opažanje s udaljenog sustava](remote-observations/README.md) pokazuje
zašto je ta razlika važna: 5. prosinca Microsoft Learn odbio je moderno
otkrivanje, dok je zasebno odabrana zastarjela veza dogovorila 2025-06-18.
Snimke ne mijenjaju srpanjski cilj tečaja. Uobičajena laboratorijska vježba ostaje izvan mreže.

## Razine i alati odgovaraju na različita pitanja

- **Razine SDK-a.** Na [popisu SDK-ova](https://modelcontextprotocol.io/docs/sdk),
  Rust i Ruby su razine 1, a Java je razina 2. Razina ne jamči
  podršku za proširenja: stranica o [razinama SDK-ova](https://modelcontextprotocol.io/community/sdk-tiers)
  navodi da proširenja poput Tasks „nisu obvezna ni za jednu razinu”.
- **Tri provjere, tri pitanja.** Vraćanje paketa odgovara na pitanje „Mogu li se fiksirane
  verzije razriješiti?” Uspjeh u [Inspectoru 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  odgovara na pitanje „Je li ovaj poslužitelj odgovorio tom konkretnom klijentu?” Uspješan
  [scenarij usklađenosti s uzvodnim izvorom](https://github.com/modelcontextprotocol/conformance)
  odgovara na pitanje „Ponaša li se poslužitelj onako kako taj scenarij očekuje?”
  Conformance v0.1.16 objavljen je 2026-03-27, prije revizije 2026-07-28,
  stoga provjerite obuhvaća li scenarij reviziju koju ciljate. Nijedna od
  te tri provjere ne govori koju je reviziju koristila određena veza. To pokazuje
  trag.

## Pokrenite laboratorijsku vježbu

U [`solution/python`](solution/python/README.md), instalirajte fiksiranu verziju SDK-a
i isprobajte moderni partnerski sustav, a zatim zastarjeli:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Očekivani izlaz:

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

Druga naredba namjerno završava kodom 1. Rješenje za
[Python](solution/python/README.md) navodi ostale partnerske sustave: onaj koji ne odgovara, onaj koji šalje besmislice i onaj koji odbija zahtjev uz pogrešku dopuštenja.
Jedan

## Provjerite

U `solution/python`, pokrenite:

```powershell
python -W error -m unittest -v test_migration
```

Očekujte `Ran 25 tests` i `OK`. Skup testova ne treba mrežu, a testovi
koji čekaju na partnera bez odgovora prolaze nakon isteka vremena od 0,5 sekunde umjesto čekanja. Provjerava se
i sljedeće:

- Predani tragovi prije, poslije i za povratak na stariju verziju potvrđuju 2025-11-25,
  2026-07-28 i namjerni povratak na stariju verziju, a novo snimanje podudara se s njima
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 odbija `x-mcp-header` napomenu `float` na parametru
  prilikom registracije alata (`test_x_mcp_header_is_validated_at_registration`).
  Specifikacija [alata](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  dopušta napomenu samo za parametre cjelobrojnog, tekstualnog i logičkog tipa.

Datoteka README-a za [rješenje za Python](solution/python/README.md#verify) povezuje svih 25
testova s onim što potvrđuju.

## Podrijetlo izvora

- Specifikacija 2026-07-28:
  [povratna kompatibilnost stdio sučelja](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [povratna kompatibilnost Streamable HTTP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [upravljanje verzijama](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [životni ciklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [alati](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  i [dnevnik promjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, te
  `src/mcp/server/mcpserver/tools/base.py`. Bilješke o izdanju
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  opisuju provjeru `x-mcp-header` prilikom validacije (#3620).
- Izvori za TypeScript, C#, Javu, Rust, Go i Ruby navedeni su na svakoj
  [kartici](#language-deltas).
- Zamrznuti partnerski sustavi u `solution/python` koriste samo standardnu biblioteku za
  bajtove protokola, pa nadogradnja SDK-a ne može promijeniti ono što šalju.

Povratak na [put učenja modula](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Preselite novembrskega vrstnika in dokažite, kateri protokol se je izvajal

> Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nadgradnja SDK-ja ne pove, kateri protokol uporablja vaša povezava. A
odjemalec, zgrajen za 2026-07-28, se lahko še vedno pogovarja po protokolu 2025-11-25 s starim
strežnikom, ne da bi prišlo do napake. V tej vaji preizkusite stare in nove vrstnike, preklopite nazaj
na novembrsko revizijo samo, če ste to dovolili, in zabeležite sled komunikacije
ki dokazuje, katera revizija se je izvajala.

Predstavljajte si telefonski pogovor, ki ga začnete z vprašanjem: »Govorite novo
narečje?« Če odgovorijo pritrdilno, nadaljujete. Če rečejo: »Da, vendar samo
te različice,« izberete eno od njih in ohranite novo narečje. Če so
zmedeni ali ne odgovorijo, preklopite na staro narečje, vendar samo, če
vam je to dovoljeno. Če pa rečejo: »Na to številko ne smete klicati,«
ne preklopite narečja. Pridobite dovoljenje.

## Cilji učenja

- Primerjajte povezavo 2025-11-25 s povezavo 2026-07-28 v sledi komunikacije.
- Preizkusite z `server/discover` in obravnavajte vse izide, ki jih določa specifikacija.
- Ustvarite odjemalca, ki zahteva 2026-07-28 in glasno odpove, namesto da bi prešel na starejšo različico.
- Napake zaradi dovoljenj izločite iz logike prehoda na starejšo različico.
- Nepodprto funkcionalnost obravnavajte drugače kot neuspešno.
- Poiščite razlike pri selitvi za Python, TypeScript, C#, Java in Rust ter
  vsako preverite glede na enoten skupni prepis komunikacije.

## Predpogoji

Najprej dokončajte lekcijo [brezstanjske zahteve in izrecni ročaji](../17-stateless-core/README.md)
. Predstavi `server/discover`, za vsako zahtevo `_meta`, in skupni
prepis komunikacije, ki ga ta vaja znova uporabi.

| Jezik | Izvajalno okolje | Zaklenjena različica SDK-ja | Navodila |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [rešitev za Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [rešitev za TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [rešitev za C# rešitev](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [rešitev za Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [rešitev za Java](solution/java/README.md) |

Vaja poteka brez povezave. Vsak vrstnik je lokalni proces, zato ne potrebujete
nobenih virov v oblaku ali poverilnic. Glavna pot uporablja Python, zamrznjeni vrstniki Python
v [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) podpirajo vse jezike. Rešitve za TypeScript,
C#, Rust in Java uporabljajo iste vrstnike z lastnim SDK-jem in
zabeležijo lastno sled. Java SDK 2.2.0 nima samodejnega prehoda na starejšo različico, zato rešitev za Java
prehod izbere izrecno. Vsak jezik dobi tudi svojo
[kartico za selitev](#language-deltas). Go je samo referenčni zaznamek.

## Kaj se je spremenilo med revizijama

Dnevnik sprememb za [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
odstrani `initialize` rokovanje in seje (SEP-2575, SEP-2567). Te
vrstice prikazujejo spremembe, ki jih lahko opazite v sledi komunikacije:

| | 2025-11-25 (prej) | 2026-07-28 (potem) |
| --- | --- | --- |
| Začetek | `initialize`, nato `notifications/initialized` | Izbirno `server/discover` preizkušanje |
| Kje je shranjena različica | Med rokovanjem, enkrat na povezavo | V `_meta` pri vsaki zahtevi |
| Identiteta strežnika | `serverInfo` v `initialize` rezultatu | `io.modelcontextprotocol/serverInfo` v rezultatu `_meta` |
| Stanje | Ena seja na povezavo (`Mcp-Session-Id` v HTTP) | Brez; vsaka zahteva je samostojna ([življenjski cikel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Rezultati | Preprosti objekti rezultatov | Vsebujejo `resultType`, na primer `"complete"` (SEP-2322); tudi rezultati seznamov vsebujejo `ttlMs` in `cacheScope` (SEP-2549) |
| Neujemanje različice | Strežnik v odgovoru izbere različico | `-32022` `UnsupportedProtocolVersionError` z `data.supported` ([različicami](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

V Pythonu je sprememba na strežniku majhna. `MCPServer` nadomesti `FastMCP`, isti
proces pa še vedno sprejema rokovanje starega odjemalca. Zato en strežnik ustvari tako
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), kar je ustvarilo sledi od prej
kot tudi sledi od potem:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Pri spremembi odjemalca se skrivajo prehodi na starejšo različico. Ročno sestavljene plasti še vedno uporabljajo
2025-11-25 v SDK-ju 2.3.0. `Client` privzeto izvede preizkus:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Kartica za [Python](cards/python.md) vsebuje celoten prikaz prej in potem, skupaj s tabelo
načinov ter zajetimi sledmi.

## Berite sled komunikacije: prej, potem in prehod na starejšo različico

To je komentirani prepis te vaje. Temelji na treh potrjenih
sledeh v [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Vsaka `→` ali `←`
vrstica je eno sporočilo JSON-RPC, strnjeno; polja, ki niso pomembna, so `…` izpuščena.
`→` pomeni odjemalec proti strežniku, `←` pa strežnik proti odjemalcu.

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

Datoteke s sledmi vsebujejo tudi `event` zapise, kot sta `probe` in `negotiated`.
. To so odjemalčeve opombe, ne sporočila v komunikaciji. `prove_revision()` jih prezre
in obdobje določi samo na podlagi sporočil.

> [!TIP]
> Ta prepis je namenjen branju. Strojno preverljiv prepis je
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) v
> osrednji lekciji o brezstanjski komunikaciji. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ga preveri glede na strežnik v poljubnem jeziku, kot je prikazano v lekciji
> [Preverite vsak jezik glede na enoten prepis](#check-every-language-against-one-transcript).

## Odločite se, kdaj preiti na starejšo različico

Pravila za [združljivost stdio za nazaj](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
določajo, da odjemalec, ki podpira obe obdobji, **MORA** pred katero koli drugo zahtevo preizkusiti z `server/discover`
. Izid določi obdobje:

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

Prehod na starejšo različico **NE SME** biti vezan na eno samo določeno kodo napake, saj stari
strežniki na neznano zahtevo pred`initialize` odgovorijo z »napakami, katerih obravnava je določena z izvedbo,
običajno (ali `-32601` ali pa `-32602`) sploh ne odgovorijo«
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Izidi stdio

| Izid preizkusa | Odločitev specifikacije | Ta vaja v `negotiate()` | SDK-ju 2.3.0 `mode="auto"` | Preizkus |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Sodoben. Izberite različico iz `supportedVersions`. | Sodoben | Sodoben | `test_discover_success_runs_modern` |
| (b) `-32022` z različico, ki jo podpirata oba | Sodoben. Uporabite navedeno različico; ne preklopite na starejšo. | Enkrat ponovi pri tej različici | Enkrat ponovi | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, brez skupne različice | Sodoben. Ne preklopite na starejšo različico. | `NoMutualVersionError` | Sproži napako, če `supported` navaja samo sodobne različice; sicer preklopi na starejšo | `test_no_mutual_version_never_falls_back` |
| `-32020` ali `-32021` | Prepoznane sodobne napake razkrivajo, da gre za sodoben strežnik | `ModernPeerError` | Preklopi na starejšo različico | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, druga napaka ali rezultat, ki ni `DiscoverResult` | Star. Preklopite na starejšo različico. | Preklopi na starejšo različico samo, če je dovoljeno | Preklopi na starejšo različico | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Ni odgovora v časovnem roku | Star. Preklopite na starejšo različico. | Preklopi na starejšo različico samo, če je dovoljeno; časovno omejitev je mogoče nastaviti | Po 10 sekundah preklopi na starejšo različico | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Napaka zaradi dovoljenj (`-32010`, koda, določena z izvedbo, ki jo uporablja ta vaja) | Po črki specifikacije spada med »vse druge napake«, torej je strežnik star | `PermissionDeniedError`; nikoli ne preklopi na starejšo različico | Preklopi na starejšo različico | `test_permission_error_on_the_probe_never_falls_back` |

Stolpec SDK temelji na `negotiate_auto` v
`mcp/client/_probe.py` (L52-114). SDK pri skupni `-32022` (L72-77)
različici poskusi znova in pošlje `initialize` pri vseh drugih napakah JSON-RPC (L80-81). Časovna omejitev preizkusa
je `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Vrstica za dovoljenja je edino namerno odstopanje te vaje od dobesedne razlage
specifikacije. Stran
[o določanju različic](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
pravi, da vse, razen prepoznane sodobne napake, »označuje starejši
strežnik«. Vaja napako zaradi dovoljenj obravnava kot dokaz, ki ne kaže v nobeno smer, in
se ustavi. Odjemalec se lahko vedno odloči tako: odjemalec, ki podpira samo sodobno različico, tu
vseeno odpove, pošiljanje `initialize` brez dovoljenja pa ne odpravi težave z
dovoljenji.

### Izidi za Streamable HTTP

V HTTP lahko odjemalec, ki podpira obe obdobji, **POSKUSI** najprej poslati sodobno zahtevo. Pri
`400 Bad Request`bi **MORAL** pregledati telo: prepoznana sodobna napaka
pomeni, da je treba zahtevo ponoviti ali popraviti, prazno ali neprepoznano telo pa pomeni, da je treba
preklopiti na starejšo različico
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Odgovor | Ta vaja | Preizkus |
| --- | --- | --- |
| 400 s praznim telesom | Možen starejši strežnik. Preklopi na starejšo različico samo, če je to dovoljeno. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 ali 403 | `PermissionDeniedError`, tudi če je dovoljen prehod na starejšo različico | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx ali časovna omejitev | `PeerUnavailableError`. Izpad ni dokaz o obdobju. | Obravnava ga koda pravilnika; ni zamrznjenega vrstnika |

Pravilo HTTP se nanaša na `400` telesa. Odgovor `401` ali `403` izhaja iz
[avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, ne določanja različice, zato ga vaja nikoli ne razume kot kazalnik obdobja. Enako presodi pravilnik preizkušanja v SDK-ju TypeScript. SDK 2.3.0
pa ne: prek HTTP-ja `mode="auto"` se goli odgovor 401 pretvori v napako JSON-RPC in odjemalec preklopi na starejšo različico.
zabeleži to vedenje, da
`test_sdk_auto_mode_downgrades_on_a_bare_401` boste videli, zakaj ga vaja ovije.
Napaka zaradi manjkajočega žetona, ki sproži prehod na starejšo različico, prikrije resnični problem. Odjemalec

> [!IMPORTANT]
> se poveže z različico 2025-11-25, nato pa pozneje odpove ali deluje z manj funkcijami,
> nihče pa ne preveri poverilnic. Preden začnete razmišljati o
> obdobju, sprožite napake zaradi dovoljenj.
> Naredite, da tihi prehod na starejšo različico povzroči napako

## Matrika združljivosti v specifikaciji pravi, da odjemalec, ki podpira samo sodobno različico, ob starem

strežniku odpove, odjemalec pa
MORA **najprej izvesti preizkus, da odpove** deterministično in »uporabniku prikaže jasen predlog za ukrepanje«
določanja različic
([Vaja to uveljavi na dva načina:](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Ob povezovanju

1. **sproži.** `negotiate(allow_legacy=False)` ob napaki
   `DowngradeRefusedError` , če preizkus pokaže starejši strežnik.
2. **Na podlagi sledi.** `require_modern(records)` sproži napako `SilentDowngradeError`
   , razen če sled kaže uspešen `server/discover` in vse poznejše
   zahteve vsebujejo `2026-07-28` v `_meta`. Uporabite ga kot preverjanje v CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` pokriva oboje.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` pokaže,
zakaj je pomembno drugo preverjanje: `Client(mode="2026-07-28")` ne pošlje preizkusa, zato
stari vrstnik izvede `tools/call` preden SDK zavrne odgovor. Sled
pokaže, da je bil klic izveden, in `require_modern` to označi.

## Nepodprto ni isto kot neuspešno

Če vrstnik ne oglašuje zmožnosti ali ne navede orodja, vaja
poroča `unsupported` in ne pošlje ničesar. Izid `failed` pomeni, da se je zahteva
poslala in se je nekaj pokvarilo: napaka JSON-RPC, `isError`, ali rezultat, ki
krši `outputSchema`. Za vsako od teh težav je potrebna drugačna rešitev. Nepodprto
pomeni, da izberete drugo pot. Pri neuspehu pa morate raziskati vzrok.

Specifikacija [orodij](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
določa, da morajo strežniki **MUST** vrniti strukturirane rezultate, skladne z izhodno
shemo, odjemalci pa **SHOULD** jih preverjati. SDK 2.3.0 jih preverja pri
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) in sproži napako »Invalid structured content returned by tool« (L1154). Laboratorij to
v obeh obdobjih `failed`navaja kot

| Primer | Izid | Preizkus |
| --- | --- | --- |
| `structuredContent` se ujema `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` krši `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Zastareli vrstnik brez zmožnosti resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Razlike med jeziki

Vsak SDK nekje še vedno uporablja 2025-11-25 kot privzeto različico, zato vas lahko sama nadgradnja
pusti pri stari reviziji. V tej tabeli je prikazano, kaj morate spremeniti. Vsaka kartica vsebuje
podrobnosti in izvorne vrstice.

| Jezik | Pred (različica v slogu 2025-11-25) | Po (2026-07-28) | Past pri prehodu na starejšo različico | Vir | Kartica |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` z `mode="auto"` ali `mode="2026-07-28"` | Prek HTTP, `mode="auto"` pri osnovnem odgovoru 401 preide na starejšo različico; pri pripeti različici ne pošlje poizvedbe | [Prehod na v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` različica 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | odjemalec, strežnik in jedro 2.4.0 ali novejši `@modelcontextprotocol/node` 2.1.2; `serveStdio()` ali `createMcpHandler()` z `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Privzeta vrednost `connect()` je še vedno različica za rokovanje iz leta 2025 | [Podpora za 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP s stanjem; `ProtocolVersion` ostane pri starejši reviziji | `ProtocolVersion = "2026-07-28"` pri možnostih strežnika in odjemalca; `WithHttpTransport(o => o.Stateless = true)` | Odjemalec brez pripete različice se po 5-sekundnem `DiscoverProbeTimeout`čakanju vrne na starejšo različico, kar se lahko zgodi še pred hladnim zagonom | [izdaja v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` in `.client`, vključno z zastarelim strežnikom brez stanja | `io.modelcontextprotocol.modern.server.McpServer` in `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Zastarela različica brez stanja ni 2026-07-28; Spring AI ostane pri zastareli različici, če ne nastavite možnosti | [izdaja v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` z `ClientLifecycleMode::Discover` ali `Auto`; `with_legacy_session_mode(false)` | `serve()` še vedno deluje `initialize` | [izdaja rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go in Ruby v tem tečaju nista obravnavani poti. Opombe
[za Go in Ruby](cards/reference-go-ruby.md) obravnavajo
`StreamableHTTPOptions.Stateless` in naročniško vodilo Ruby 1.13.0.

> [!NOTE]
> Vrstice o razlikah temeljijo na opombah ob izdajah in izvorni kodi posameznih SDK-jev. Spodnji
> skupni prepis je bil izveden v vseh jezikih 2026-12-04. Na vsaki kartici je navedeno, katere druge izseke je njen avtor zagnal.
> Na vsaki kartici je navedeno, katere druge izseke je njen avtor zagnal.

### Preverite vse jezike z enim prepisom

Strežnik brez stanja v jedru vsakega jezika ponovi isti devetstopenjski prepis
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) z
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Zaženite vsakega iz
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Jezik | Mapa | Gradnja | Preizkus s prepisom | Zaženi tukaj |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Da: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` nato `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Da, z začasno rešitvijo za stdio (glejte spodaj) |
| C# | `dotnet` | `dotnet restore` nato `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Da: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Da: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Da: `Ran 1 test`, `OK` |

Ukazi uporabljajo poti sistema Windows. V sistemu macOS ali Linux uporabite poševnice naprej.
Vzorčni zagoni CI izvajajo isti prepis za vseh pet jezikov.

Prepis je razkril eno odstopanje SDK-ja. SDK 2.4.0 za TypeScript `serveStdio`
po prvi sodobni zahtevi preneha preverjati različico protokola, zato je strežnik prejel
nepodprto različico, namesto da bi vrnil `-32022`. Rešitev za
TypeScript doda označeno preverjanje za vsako zahtevo. Kartica za
[TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
to pojasnjuje.

Matrika [zmožnosti](capability-matrix.md) za vsako funkcijo in
jezik navaja preizkus, ki jo potrjuje, primere, za katere se pričakuje, da bodo
nepodprti, in razlog, zakaj je celica označena kot UNVERIFIED.

Neobvezno [opazovanje na daljavo z določenim datumom](remote-observations/README.md) prikazuje,
zakaj je ta razlika pomembna: 5. decembra je Microsoft Learn zavrnil sodobno
odkrivanje, ločeno izbrana povezava z zastarelo različico pa se je dogovorila za 2025-06-18.
Zajemi ne spreminjajo juljskega ciljnega datuma tečaja. Običajni laboratorij ostaja brez povezave.

## Ravni in orodja odgovarjajo na različni vprašanji

- **Ravni SDK-jev.** Na [seznamu SDK-jev](https://modelcontextprotocol.io/docs/sdk),
  so Rust in Ruby na ravni 1, Java pa na ravni 2. Raven ne zagotavlja podpore za razširitve: na strani z
  ravnmi [SDK-jev](https://modelcontextprotocol.io/community/sdk-tiers)
  piše, da razširitve, kot so Tasks, »niso zahtevane za nobeno raven«.
- **Tri preverjanja, tri vprašanja.** Obnovitev paketa odgovori na vprašanje: »Ali je mogoče razrešiti pripete
  različice?« Uspešno preverjanje z orodjem [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  odgovori na vprašanje: »Ali se je ta strežnik odzval temu odjemalcu?« Uspešen
  [scenarij skladnosti z nadrejenimi specifikacijami](https://github.com/modelcontextprotocol/conformance)
  odgovori na vprašanje: »Ali se strežnik obnaša tako, kot pričakuje ta scenarij?«
  Različica Conformance v0.1.16 je bila objavljena 2026-03-27, pred
  revizijo 2026-07-28, zato preverite, ali scenarij zajema ciljno revizijo. Nobeno od teh
  treh preverjanj vam ne pove, katera revizija je bila uporabljena v določeni povezavi. To pokaže sled.
  To pokaže sled.

## Zaženite laboratorij

V [`solution/python`](solution/python/README.md)namestite pripeti SDK
in preizkusite sodobnega vrstnika, nato pa še zastarelega:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Pričakovani izpis:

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

Drugi ukaz se namenoma konča z izhodno kodo 1. Rešitev za
[Python](solution/python/README.md) navaja druge vrstnike: tihega
vrstnika, neveljavnega vrstnika in vrstnika, ki zavrne povezavo z napako dovoljenj.

## Preverite

V `solution/python`zaženite:

```powershell
python -W error -m unittest -v test_migration
```

Pričakujte `Ran 25 tests` in `OK`. Zbirka preizkusov ne potrebuje omrežne povezave, preizkusi, ki čakajo na tihega vrstnika, pa se zaključijo po 0,5-sekundnem časovnem zamiku, namesto da bi čakali brez razloga. Preverja tudi, da:
preveri tudi, da:
preverja tudi, da:

- shranjene sledi pred spremembo, po njej in ob vrnitvi na starejšo različico potrjujejo različice 2025-11-25,
  2026-07-28 in namerno vrnitev na starejšo različico, nov zajem pa se ujema z njimi
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 zavrne `x-mcp-header` opombo pri `float` parametru, ko
  registrirate orodje (`test_x_mcp_header_is_validated_at_registration`).
  Specifikacija [orodij](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  dovoljuje opombo samo pri celoštevilskih, besedilnih in logičnih parametrih.

Datoteka [README rešitve za Python](solution/python/README.md#verify) povezuje vseh 25
preizkusov s tem, kar dokazujejo.

## Izvor in provenienca

- Specifikacija 2026-07-28:
  [združljivost stdio za nazaj](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [združljivost Streamable HTTP za nazaj](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [različice](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [življenjski cikel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [orodja](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  in [dnevnik sprememb](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, ter
  `src/mcp/server/mcpserver/tools/base.py`virov. Opombe ob izdaji
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  opisujejo preverjanje `x-mcp-header` ob registraciji (#3620). (#3620).
- Viri za TypeScript, C#, Javo, Rust, Go in Ruby so navedeni na vsaki
  [kartici](#language-deltas).
- Ohranjeni vrstniki v `solution/python` za bajte, ki jih pošiljajo, uporabljajo samo standardno knjižnico, zato nadgradnja SDK-ja ne more spremeniti njihovega sporočila.
  za bajte, ki jih pošiljajo, uporabljajo samo standardno knjižnico, zato nadgradnja SDK-ja ne more spremeniti njihovega sporočila.

Vrnite se na [učno pot modula](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
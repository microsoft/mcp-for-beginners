# Migrálj egy novemberi társra, és bizonyítsd be, melyik protokoll futott

> Ez a lecke a következőt veszi célba: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Az SDK frissítése nem árulja el, hogy a kapcsolatod melyik protokollt használja. Egy
2026-07-28-ra készült kliens továbbra is kommunikálhat 2025-11-25-ös protokollon egy régi
szerverrel, és semmi sem hibásodik meg. Ebben a laborban régi és új társakat vizsgálsz, csak akkor térsz vissza
a novemberi verzióra, ha ezt engedélyezted, és rögzítesz egy olyan átviteli nyomvonalat,
amely bizonyítja, melyik verzió futott.

Gondolj rá úgy, mint egy telefonhívásra, amelyet azzal kezdesz: „Beszéled az új
nyelvjárást?” Ha igen a válasz, folytatod. Ha azt mondják: „Igen, de csak
ezeket a verziókat”, kiválasztasz egyet közülük, és megtartod az új nyelvjárást. Ha
összezavarodnak vagy nem válaszolnak, átváltasz a régire, de csak akkor, ha erre
engedélyed van. Ha pedig azt mondják: „Nem hívhatod ezt a számot”, nem váltasz nyelvjárást.
Engedélyt kérsz.

## Tanulási célok

- Hasonlíts össze egy 2025-11-25-ös és egy 2026-07-28-as kapcsolatot az átvitel szintjén.
- Vizsgáld meg a kapcsolatot a következővel: `server/discover` és kezeld a specifikációban meghatározott összes kimenetelt.
- Készíts olyan klienst, amely hangos hibával leáll, nem pedig visszavált, ha 2026-07-28-at követel.
- A jogosultsági hibákat tartsd távol a visszaváltási logikától.
- A nem támogatott funkciókat kezeld másképp, mint a sikerteleneket.
- Keresd meg a migrációs eltéréseket a Python, a TypeScript, a C#, a Java és a Rust esetében, majd
  ellenőrizd mindegyiket ugyanazzal a közös átviteli átirattal.

## Előfeltételek

Előbb végezd el a következőt: [állapot nélküli kérések és explicit fogantyúk](../17-stateless-core/README.md)
. Ez bevezeti a `server/discover`elemet, kérésenkénti `_meta`elemet és a közös
átviteli átiratot, amelyet ez a labor újra felhasznál.

| Nyelv | Futtatókörnyezet | Rögzített SDK | Útmutató |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-megoldás](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript-megoldás](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# megoldás](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust-megoldás](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java-megoldás](solution/java/README.md) |

A labor offline működik. Minden társ helyi folyamat, nincs szükség felhő-erőforrásokra vagy
hitelesítő adatokra. A fő vonal a Python, és a rögzített Python-társak
a következőben: [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) minden nyelvet kiszolgálnak. A TypeScript-,
C-,#Rust- és Java-megoldások a saját SDK-jukkal vezérlik ugyanazokat a társakat, és
saját nyomvonalat rögzítenek. A Java SDK 2.2.0 nem támogatja az automatikus visszaváltást, ezért a Java
megoldás kifejezett választássá teszi a visszaváltást. Minden nyelvhez tartozik egy
[migrációs kártya](#language-deltas). A Go csak hivatkozási megjegyzésként szerepel.

## Mi változott a verziók között

A [2026-07-28-as változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
eltávolítja a `initialize` kézfogást és a munkameneteket (SEP-2575, SEP-2567). Ezek
azok a változások, amelyek az átvitelen is láthatók:

| | 2025-11-25 (előtte) | 2026-07-28 (utána) |
| --- | --- | --- |
| Kapcsolatnyitás | `initialize`, majd `notifications/initialized` | Opcionális `server/discover` próba |
| A verzió helye | A kézfogásban, kapcsolatonként egyszer | A `_meta` minden kérésben |
| Szerverazonosító | `serverInfo` az `initialize` eredményben | `io.modelcontextprotocol/serverInfo` az eredményben `_meta` |
| Állapot | Kapcsolatonként egy munkamenet (`Mcp-Session-Id` HTTP-n) | Nincs; minden kérés önálló ([életciklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Eredmények | Egyszerű eredményobjektumok | Tartalmazza a `resultType`elemet is, például a `"complete"` (SEP-2322); a listás eredmények a következőt is tartalmazzák: `ttlMs` és `cacheScope` (SEP-2549) |
| Verzióeltérés | A szerver a válaszában választ verziót | `-32022` `UnsupportedProtocolVersionError` a `data.supported` ([verziókezeléssel](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Pythonban a szerver módosítása kicsi. `MCPServer` lecseréli a következőt: `FastMCP`, a
folyamat pedig továbbra is elfogadja egy régi kliens kézfogását. Ezért ugyanaz a szerver
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)mind az előtte, mind az utána állapot nyomvonalát előállította:
Az alábbiakban:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Az ügyfél módosításában rejtőzik a visszaváltás. A saját kezűleg összeállított rétegek továbbra is
2025-11-25-öt használnak a 2.3.0-s SDK-val. `Client` alapértelmezés szerint próbálkozik:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

A [Python-kártya](cards/python.md) tartalmazza a teljes előtte és utána állapotot, valamint a
mód- és a rögzített nyomvonalakat tartalmazó táblázatot.

## Olvasd le az átvitelt: előtte, utána és visszaváltás

Ez a labor jegyzetekkel ellátott átirata. A három beküldött
nyomvonalból készült, amelyek itt találhatók: [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Minden `→` vagy `←`
sor egy tömörített JSON-RPC-üzenet, a `…` mezők kihagyásával.
`→` az ügyféltől a szerverhez irányul, a `←` pedig a szervertől az ügyfélhez.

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

A nyomvonal-fájlok a következőket is tartalmazzák: `event` például `probe` és `negotiated`.
Ezek az ügyfél feljegyzései, nem átviteli üzenetek. `prove_revision()` figyelmen kívül hagyja
őket, és kizárólag az üzenetek alapján állapítja meg a korszakot.

> [!TIP]
> Ez az átirat olvasásra szolgál. A géppel ellenőrzött változat a
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) következőben található:
> az állapot nélküli alaptananyagban. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> bármelyik nyelv szerverével újrajátssza, ahogy az a következőben látható:
> [Ellenőrizd minden nyelvet ugyanazzal az átirattal](#check-every-language-against-one-transcript).

## Döntsd el, mikor kell visszaváltani

A [stdio visszafelé kompatibilitási szabályai](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
szerint az olyan kliens, amely mindkét korszakot támogatja, **JAVASOLT** a következővel próbálkozzon: `server/discover`
minden más kérés előtt. A kimenetel határozza meg a korszakot:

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

A visszaváltás **NEM SZABAD** egyetlen konkrét hibakódhoz kötni, mert a régi
szerverek egy ismeretlen, előzetes`initialize` kérésre „implementáció által meghatározott
hibákkal (válaszolnak, jellemzően `-32601` vagy `-32602`) egyáltalán nem válaszolnak”
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio-kimenetelek

| Próbakimenetel | Specifikációs szabály | A labor `negotiate()` | 2.3.0-s SDK-ja `mode="auto"` | Ellenőrzés |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Modern. Válassz egy verziót a `supportedVersions`. | Modern | Modern | `test_discover_success_runs_modern` |
| (b) `-32022` közös verzióval | Modern. Használj egy felsorolt verziót; ne válts vissza. | Egyszer újrapróbálkozik az adott verzióval | Egyszer újrapróbálkozik | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, nincs közös verzió | Modern. Ne válts vissza. | `NoMutualVersionError` | Hibát dob, ha a `supported` csak modern verziókat sorol fel; különben visszavált | `test_no_mutual_version_never_falls_back` |
| `-32020` vagy `-32021` | A felismert modern hibák modern szervert azonosítanak | `ModernPeerError` | Visszavált | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, más hiba vagy nem `DiscoverResult` | Régi. Válts vissza. | Csak akkor vált vissza, ha engedélyezett | Visszavált | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Nincs válasz az időkorláton belül | Régi. Válts vissza. | Csak akkor vált vissza, ha engedélyezett; az időkorlát megadható | 10 másodperc után visszavált | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Jogosultsági hiba (`-32010`, egy implementáció által meghatározott kód, amelyet ez a labor használ) | A szöveg szerint „minden más hiba”, tehát régi | `PermissionDeniedError`; soha nem vált vissza | Visszavált | `test_permission_error_on_the_probe_never_falls_back` |

Az SDK-oszlop forrása a `negotiate_auto` a következőben:
`mcp/client/_probe.py` (L52-114). Az SDK közös `-32022` (L72-77)
esetén újrapróbálkozik, és `initialize` küld minden más JSON-RPC-hibánál (L80-81). A próba
időkorlátja `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

A jogosultsági sor a labor egyetlen szándékos eltérése a specifikáció szó szerinti értelmezésétől.
A
[verziókezelési oldal](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
szerint minden, fel nem ismert modern hibától eltérő válasz „régi szervert
azonosít”. A labor a jogosultsági hibát nem tekinti egyik korszakra sem utaló bizonyítéknak, és
leáll. A kliens ezt mindig megteheti: a csak modern verziót támogató kliens egyébként is hibával áll le, és egy
engedély nélkül elküldött `initialize` sem oldja meg a
jogosultsági problémát.

### Streamable HTTP-kimenetelek

HTTP-n egy mindkét korszakot támogató kliens **MEGPRÓBÁLHAT** először egy modern kérést. A
`400 Bad Request`esetén **JAVASOLT** megvizsgálnia a törzset: egy felismert modern hiba
újrapróbálkozást vagy a kérés javítását jelenti, az üres vagy fel nem ismert törzs pedig
visszaváltást
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Válasz | Ez a labor | Ellenőrzés |
| --- | --- | --- |
| 400-as válasz üres törzzsel | Régi protokoll lehetséges. Csak akkor vált vissza, ha engedélyezett. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 vagy 403 | `PermissionDeniedError`, akkor is, ha a régi protokoll engedélyezett | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx vagy időtúllépés | `PeerUnavailableError`. A szolgáltatáskimaradás nem bizonyíték a korszakra. | A szabályzatkód lefedi; nincs rögzített társ |

A HTTP-szabály a `400` törzsekre vonatkozik. Egy `401` vagy `403` a
[engedélyezésből](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ered, nem verziókezelésből, ezért a labor soha nem tekinti korszakra utaló jelnek. A TypeScript SDK
próbaházirendje ugyanerre jut. A 2.3.0-s SDK `mode="auto"` viszont nem: HTTP-n
egy egyszerű 401-es válasz JSON-RPC-hibává válik, és a kliens visszavált.
`test_sdk_auto_mode_downgrades_on_a_bare_401` rögzíti ezt a viselkedést, hogy
lásd, miért burkolja körbe a labor.

> [!IMPORTANT]
> A hiányzó token által kiváltott visszaváltás elfedi a valódi problémát. A kliens
> 2025-11-25-ös protokollal csatlakozik, aztán később hibázik, vagy kevesebb funkcióval működik, és
> senki sem ellenőrzi a hitelesítő adatokat. Mielőtt a korszakról döntenél, jelezd a jogosultsági
> hibákat.

## Tedd hibává a csendes visszaváltást

A specifikáció kompatibilitási mátrixa szerint egy csak modern verziót támogató kliens régi
szerverrel hibázik, a kliensnek pedig **JAVASOLT** előbb próbát végeznie, hogy a hiba
deterministikus legyen, és „használható útmutatást adjon a felhasználónak”
([verziókezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
A labor ezt kétféleképpen kényszeríti ki:

1. **Csatlakozáskor.** `negotiate(allow_legacy=False)` hibát dob
   `DowngradeRefusedError` ha a próba szerint a szerver régi.
2. **A nyomvonalból.** `require_modern(records)` hibát dob `SilentDowngradeError`
   kivéve, ha az átvitel sikeres `server/discover` műveletet és minden későbbi
   kéréshez továbbított `2026-07-28` értéket mutat a `_meta`mezőben. Használd CI-ellenőrzésként.

`test_client_requiring_modern_fails_loudly_on_old_peer` mindkettőt lefedi.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` megmutatja,
miért fontos a második ellenőrzés: `Client(mode="2026-07-28")` nem küld próbát, ezért
a régi társ végrehajtja a `tools/call` műveletet, mielőtt az SDK elutasítja a választ. A nyomvonal
igazolja, hogy a hívás lefutott, és a `require_modern` jelzi ezt.

## A nem támogatott nem egyenlő a sikertelennel

Ha egy társ nem hirdet meg egy képességet, vagy nem sorol fel egy eszközt, a labor
jelentést ad `unsupported` és nem küld semmit. Egy `failed` kimenetel azt jelenti, hogy a kérés
elindult, és valami hiba történt: JSON-RPC-hiba, `isError`, vagy olyan eredmény, amely
megsérti az eszköz `outputSchema`sémáját. A kettőhöz különböző javítások kellenek. A nem támogatott
esetben másik megoldást kell választani. Hiba esetén ki kell vizsgálni az okot.

Az [eszközspecifikáció](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
szerint a szervereknek **KELL** a kimeneti
sémának megfelelő strukturált eredményeket visszaadniuk, az ügyfeleknek pedig **AJÁNLOTT** érvényesíteniük azokat. Az SDK 2.3.0 az
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) sorban ellenőrzi őket, és a „Invalid structured content returned by tool” hibát dobja (L1154)sorban. A
labor ezt `failed`ként jelenti, mindkét korszakban.

| Eset | Kimenetel | Teszt |
| --- | --- | --- |
| `structuredContent` megfelel `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` sérti `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Régi partner, amely nem támogatja az erőforrások képességet | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Nyelvi különbségek

Minden SDK valahol továbbra is a 2025-11-25-öt tartja alapértelmezettként, így egy frissítés önmagában
a régi verzión hagyhat. Ez a táblázat mutatja, min kell változtatni. Minden kártya tartalmazza
a részleteket és a forrássorokat.

| Nyelv | Előtte (2025-11-25-stílus) | Utána (2026-07-28) | Visszaállási csapda | Forrás | Kártya |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` a `mode="auto"` vagy `mode="2026-07-28"` | HTTP-n keresztül: `mode="auto"` visszaállítás puszta 401-es válaszra; rögzített verzió esetén nincs próbakérés | [Átállás a v2-re](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | a Client, a server és a core 2.4.0 vagy `@modelcontextprotocol/node` 2.1.2; `serveStdio()` illetve `createMcpHandler()` és `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Az alapértelmezett `connect()` továbbra is a 2025-ös kézfogás | [A 2026-07-28 támogatása](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Állapottartó HTTP; `ProtocolVersion` korábbi verzión maradt | `ProtocolVersion = "2026-07-28"` a szerver és az ügyfél beállításaiban; `WithHttpTransport(o => o.Stateless = true)` | A verziót nem rögzítő ügyfél 5 másodperc után visszaáll, `DiscoverProbeTimeout`amit hidegindításkor nem biztos, hogy elkap | [v2.0.0-s kiadás](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` és `.client`, beleértve a régi, állapot nélküli szervert is | `io.modelcontextprotocol.modern.server.McpServer` és `.modern.client.McpClient`; a Spring AI `protocol=MODERN` | A régi, állapot nélküli változat nem 2026-07-28-as; a Spring AI a beállítás nélkül a régi változatot használja | [v2.2.0-s kiadás](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` a `ClientLifecycleMode::Discover` vagy `Auto`; `with_legacy_session_mode(false)` | `serve()` továbbra is fut `initialize` | [rmcp-v3.0.0-s kiadás](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

A Go és a Ruby nem része ennek a kurzusnak. A
[Go- és Ruby-referenciamegjegyzések](cards/reference-go-ruby.md) a Go 1.9.0
`StreamableHTTPOptions.Stateless` és a Ruby 1.13.0 előfizetési buszát ismertetik.

> [!NOTE]
> A különbségeket bemutató sorok az egyes SDK-k címkézett kiadási megjegyzéseiből és forrásaiból származnak. Az
> alábbi közös átiratot 2026-12-04-én minden nyelven lefuttattuk. Minden kártya
> feltünteti, hogy szerzője melyik további kódrészleteket futtatta le.

### Ellenőrizd minden nyelven ugyanazt az átiratot

Minden nyelv állapot nélküli alapkiszolgálója ugyanazt a kilenclépéses
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) szal
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)játssza le. Futtasd mindegyiket a
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Nyelv | Mappa | Build | Átiratteszt | Futtatás |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Igen: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` majd `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Igen, stdio-megkerülő megoldással (lásd alább) |
| C# | `dotnet` | `dotnet restore` majd `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Igen: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Igen: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Igen: `Ran 1 test`, `OK` |

A parancsok Windows-útvonalakat használnak. macOS vagy Linux esetén használj perjeleket.
A mintául szolgáló CI mind az öt nyelven ugyanazt az átiratot futtatja.

Az átirat egy SDK-eltérést talált. A TypeScript SDK 2.4.0 `serveStdio`
az első modern kérés után abbahagyja a protokollverzió ellenőrzését, ezért egy
nem támogatott verzió eljutott a szerverhez, ahelyett hogy a szerver `-32022`értékkel tért volna vissza. A
TypeScript-megoldás kérésenkénti, címkézett ellenőrzést ad hozzá. A
[TypeScript-kártya](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
részletezi ezt.

A [képességmátrix](capability-matrix.md) funkciónként és
nyelvenként felsorolja az ezt igazoló tesztet, a várhatóan
nem támogatott eseteket, valamint azt, hogy egy cella miért NINCS ELLENŐRIZVE.

A nem kötelező [dátummal ellátott távoli megfigyelés](remote-observations/README.md) megmutatja,
miért fontos ez a különbség: december 5-én a Microsoft Learn elutasította a modern
felderítést, míg egy külön kiválasztott régi kapcsolat a 2025-06-18-as verzióról állapodott meg.
A rögzített adatfelvételek nem változtatják meg a kurzus júliusi célverzióját. A szokásos labor továbbra is offline működik.

## A szintek és az eszközök különböző kérdésekre adnak választ

- **SDK-szintek.** Az [SDK-listán](https://modelcontextprotocol.io/docs/sdk),
  a Rust és a Ruby Tier 1, a Java pedig Tier 2 besorolású. A szint nem garantálja a
  bővítmények támogatását: az [SDK-szintek oldala](https://modelcontextprotocol.io/community/sdk-tiers)
  szerint a Tasks jellegű bővítmények „egyik szintnél sem kötelezők”.
- **Három ellenőrzés, három kérdés.** A csomag-visszaállítás arra ad választ, hogy „Feloldhatók a rögzített
  verziók?” Az [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  sikere arra, hogy „Válaszolt ez a szerver ennek az egy ügyfélnek?” Egy sikeres
  [upstream megfelelőségi](https://github.com/modelcontextprotocol/conformance)
  forgatókönyv arra ad választ, hogy „Úgy viselkedik a szerver, ahogyan az adott forgatókönyv elvárja?”
  A Conformance v0.1.16 kiadása 2026-03-27-én történt, a 2026-07-28-as
  verzió előtt, ezért ellenőrizd, hogy a forgatókönyv lefedi-e a megcélzott verziót. A három közül
  egyik sem árulja el, hogy egy adott kapcsolat melyik verziót használta. Ezt a nyomkövetés
  mutatja meg.

## A labor futtatása

Innen [`solution/python`](solution/python/README.md), telepítsd a rögzített SDK-t,
majd próbálj ki egy modern, aztán egy régi partnert:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Várt kimenet:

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

A második parancs szándékosan 1-es kilépési kóddal áll le. A
[Python-megoldás](solution/python/README.md) felsorolja a többi partnert: egy néma,
egy hibás adatokat küldő, valamint egy, amely jogosultsági hibával utasítja el a kérést.

## Ellenőrzés

Innen `solution/python`, futtasd a következőt:

```powershell
python -W error -m unittest -v test_migration
```

Elvárt `Ran 25 tests` és `OK`. A tesztcsomaghoz nem kell hálózat, és a
néma partnerre várakozó tesztek alvás helyett 0,5 másodperces időkorlátot használnak. A csomag
azt is ellenőrzi, hogy:

- A rögzített előtte, utána és visszaállási nyomok a 2025-11-25-ös,
  a 2026-07-28-as és a szándékos visszaállási esetet igazolják, az új adatfelvétel pedig egyezik velük
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- Az SDK 2.3.0 elutasítja a `x-mcp-header` annotációt egy `float` paraméteren, ha
  regisztrálod az eszközt (`test_x_mcp_header_is_validated_at_registration`).
  Az [eszközspecifikáció](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  az annotációt csak egész szám, szöveg és logikai érték típusú paramétereknél engedélyezi.

A [Python-megoldás README-fájlja](solution/python/README.md#verify) mind a 25
tesztet összekapcsolja azzal, amit igazolnak.

## Források eredete

- 2026-07-28-as specifikáció:
  [visszamenőleges kompatibilitás stdio esetén](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [visszamenőleges kompatibilitás Streamable HTTP esetén](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [verziókezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [életciklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [eszközök](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  és a [változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, valamint
  `src/mcp/server/mcpserver/tools/base.py`. A
  [v2.3.0-s kiadási megjegyzések](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  a regisztráláskor végzett `x-mcp-header` ellenőrzésről (#3620).
- A TypeScript-, C-#, Java-, Rust-, Go- és Ruby-források az egyes
  [kártyákon](#language-deltas).
- A `solution/python` fájlban szereplő rögzített partnerek csak a szabványos könyvtárat használják
  a vezetékes adataik előállítására, így egy SDK-frissítés nem változtathatja meg az általuk küldött adatokat.

Vissza a [modul tanulási útvonalához](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
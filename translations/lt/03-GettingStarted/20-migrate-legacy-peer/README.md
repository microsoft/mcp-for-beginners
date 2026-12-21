# Perkelkite lapkričio versijos bendraamžį ir įrodykite, kuris protokolas veikė

> Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Atnaujinę SDK nesužinosite, kurį protokolą naudoja jūsų ryšys. A
klientas, sukurtas 2026-07-28 versijai, vis tiek gali bendrauti su senu
serveriu naudodamas 2025-11-25 versiją, ir niekas nesugenda. Šioje laboratorijoje patikrinsite senus ir naujus bendraamžius, grįšite
prie lapkričio versijos tik tada, jei tai leidote, ir įrašysite tinklo seką,
įrodančią, kuri versija veikė.

Įsivaizduokite telefono skambutį, kurį pradedate klausimu: „Ar kalbate naujuoju
dialektu?“ Jei atsakoma juo, tęsiate pokalbį. Jei sakoma: „Taip, bet tik
šiomis versijomis“, pasirenkate vieną iš jų ir toliau vartojate naująjį dialektą. Jei pašnekovas
sutrikęs arba neatsako, pereinate prie senojo dialekto, bet tik jei jums
tai leidžiama. O jei sakoma: „Jums neleidžiama skambinti šiuo numeriu“,
dialekto nekeičiate. Pirmiausia gaunate leidimą.

## Mokymosi tikslai

- Palyginkite, kaip tinkle veikia 2025-11-25 ir 2026-07-28 ryšiai.
- Patikrinkite naudodami `server/discover` ir apdorokite visus specifikacijoje apibrėžtus rezultatus.
- Sukurkite klientą, kuriam būtina 2026-07-28 versija, kad jis garsiai praneštų apie klaidą, o ne grįžtų prie ankstesnės versijos.
- Neleiskite leidimų klaidoms patekti į ankstesnės versijos naudojimo logiką.
- Nepalaikomą funkciją pateikite kitaip nei nesėkmingą funkciją.
- Suraskite perėjimo skirtumus, skirtus Python, TypeScript, C#, Java ir Rust, ir
  patikrinkite kiekvieną pagal vieną bendrą tinklo seką.

## Būtinos žinios

Pirmiausia atlikite [būsenos neturinčias užklausas ir aiškius deskriptorius](../17-stateless-core/README.md)
pamoką. Joje pristatomi `server/discover`, kiekvienai užklausai skirti `_meta`ir bendroji
tinklo seka, kurią ši laboratorija naudoja pakartotinai.

| Kalba | Vykdymo aplinka | Fiksuota SDK versija | Instrukcijos |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python sprendimas](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript sprendimas](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# sprendimas](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust sprendimas](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java sprendimas](solution/java/README.md) |

Laboratorija veikia neprisijungus. Visi bendraamžiai yra vietiniai procesai, nereikia nei debesijos išteklių, nei
prisijungimo duomenų. Pagrindinis užsiėmimas skirtas Python, o užfiksuoti Python bendraamžiai
aplanke [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) aptarnauja visas kalbas. TypeScript,
C#, Rust ir Java sprendimai valdo tuos pačius bendraamžius, naudodami savo SDK, ir
įrašo savo tinklo seką. Java SDK 2.2.0 neturi automatinio grįžimo prie ankstesnės versijos, todėl Java
sprendime versijos pakeitimas atliekamas aiškiai pasirinkus. Kiekviena kalba taip pat turi
[perėjimo kortelę](#language-deltas). Go pateikiama tik kaip informacinė pastaba.

## Kas pasikeitė tarp versijų

2026-07-28 versijos [pakeitimų žurnale](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
pašalinami `initialize` handshake ir seansai (SEP-2575, SEP-2567). Šie
įrašai apibūdina tinkle matomus pakeitimus:

| | 2025-11-25 (prieš) | 2026-07-28 (po) |
| --- | --- | --- |
| Pradžia | `initialize`, tada `notifications/initialized` | Pasirenkamas `server/discover` patikrinimas |
| Kur nurodoma versija | Handshake metu, vieną kartą per ryšį | Kiekvienoje užklausoje, lauke `_meta` kiekvienoje užklausoje |
| Serverio tapatybė | `serverInfo` lauke `initialize` rezultato | `io.modelcontextprotocol/serverInfo` rezultate `_meta` |
| Būsena | Seansas kiekvienam ryšiui (`Mcp-Session-Id` per HTTP) | Nėra; kiekviena užklausa vykdoma atskirai ([gyvavimo ciklas](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Rezultatai | Paprasti rezultato objektai | Turi `resultType`, pavyzdžiui, `"complete"` (SEP-2322); sąrašų rezultatai taip pat turi `ttlMs` ir `cacheScope` (SEP-2549) |
| Versijų neatitikimas | Serveris atsakyme pasirenka versiją | `-32022` `UnsupportedProtocolVersionError` su `data.supported` ([versijų nustatymu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python atveju serverio pakeitimas nedidelis. `MCPServer` pakeičia `FastMCP`, o
tas pats procesas vis dar priima seno kliento handshake. Štai kodėl vienas serveris
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)sukūrė ir ankstesnės versijos
ir naujos versijos sekas, pateiktas toliau:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Kliento pakeitime slypi versijos perjungimas atgal. Rankiniu būdu sukurti sluoksniai vis dar naudoja
2025-11-25 versiją, kai SDK yra 2.3.0. `Client` pagal numatytuosius nustatymus atlieka patikrą:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Visą ankstesnės ir naujos versijos aprašą, [Python kortelėje](cards/python.md) rasite režimų lentelę ir užfiksuotas sekas.
pateikiama.

## Skaitykite tinklo seką: ankstesnė versija, nauja versija ir grįžimas atgal

Tai anotacijomis papildyta laboratorijos tinklo seka. Ji sudaryta iš trijų
įrašytų sekų, esančių [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Kiekviena `→` arba `←`
eilutė yra vienas sutrumpintas JSON-RPC pranešimas, kurio laukai `…` buvo pašalinti.
`→` žymi kryptį iš kliento į serverį, o `←` – iš serverio į klientą.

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

Sekų failuose taip pat yra `event` įrašų, pavyzdžiui, `probe` ir `negotiated`.
. Tai kliento pastabos, o ne tinklo pranešimai. `prove_revision()` jų nepaiso
ir nustato laikotarpį vien iš pranešimų.

> [!TIP]
> Ši tinklo seka skirta skaityti. Automatiškai patikrinama seka pateikta
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) būsenos neturinčios sistemos pagrindų
> pamokoje. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ją pakartotinai patikrina su bet kurios kalbos serveriu, kaip parodyta čia:
> [Patikrinkite kiekvieną kalbą pagal vieną tinklo seką](#check-every-language-against-one-transcript).

## Nuspręskite, kada grįžti prie ankstesnės versijos

stdio [suderinamumo su ankstesnėmis versijomis taisyklėse](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
nurodoma, kad klientas, palaikantis abu laikotarpius, **TURĖTŲ** atlikti patikrą naudodamas `server/discover`
prieš bet kurią kitą užklausą. Rezultatas nulemia laikotarpį:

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

Grįžimas prie ankstesnės versijos **NEGALI** priklausyti nuo vieno konkretaus klaidos kodo, nes senieji
serveriai į nežinomą užklausą iki`initialize` atsako „įgyvendinimo apibrėžtomis
klaidomis (dažniausiai `-32601` arba `-32602`) visai neatsako“
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### rezultatai

| Patikros rezultatas | Specifikacijos nuostata | Šios laboratorijos `negotiate()` | SDK 2.3.0 `mode="auto"` | Bandymas |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Nauja versija. Pasirinkite versiją iš `supportedVersions`. | Nauja versija | Nauja versija | `test_discover_success_runs_modern` |
| (b) `-32022` su bendra versija | Nauja versija. Naudokite sąraše esančią versiją; negrįžkite prie ankstesnės. | Pakartoja užklausą vieną kartą su ta versija | Pakartoja vieną kartą | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, nėra bendros versijos | Nauja versija. Negrįžkite prie ankstesnės. | `NoMutualVersionError` | Pateikia klaidą, jei `supported` nurodo tik naujas versijas; kitu atveju grįžta prie ankstesnės | `test_no_mutual_version_never_falls_back` |
| `-32020` arba `-32021` | Atpažintos naujos versijos klaidos rodo, kad serveris yra naujas | `ModernPeerError` | Grįžta prie ankstesnės | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, kita klaida arba rezultatas, kuris nėra `DiscoverResult` | Senoji versija. Grįžkite prie ankstesnės. | Grįžta prie ankstesnės tik jei leidžiama | Grįžta prie ankstesnės | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Negaunama atsakymo per skirtąjį laiką | Senoji versija. Grįžkite prie ankstesnės. | Grįžta prie ankstesnės tik jei leidžiama; skirtąjį laiką galima nustatyti | Po 10 sekundžių grįžta prie ankstesnės | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Leidimo klaida (`-32010`, ši laboratorija naudoja įgyvendinimo apibrėžtą kodą) | Pagal raidę – „bet kuri kita klaida“, taigi laikoma sena versija | `PermissionDeniedError`; niekada negrįžta prie ankstesnės | Grįžta prie ankstesnės | `test_permission_error_on_the_probe_never_falls_back` |

SDK stulpelio duomenys paimti iš `negotiate_auto` šaltinio faile
`mcp/client/_probe.py` (L52-114). SDK pakartoja užklausą esant bendrai `-32022` (versijai, L72-77)
ir visų kitų JSON-RPC klaidų atveju siunčia `initialize` užklausą dėl ankstesnės versijos (L80-81). Jo patikros
skirtasis laikas yra `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Leidimų eilutė yra vienintelis sąmoningas šios laboratorijos nukrypimas nuo
specifikacijos raidės. Versijų
[nustatymo puslapyje](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
teigiama, kad bet kas, išskyrus atpažintą naujos versijos klaidą, „reiškia, jog serveris yra senos
versijos“. Laboratorijoje laikoma, kad leidimo klaida nepatvirtina nė vienos versijos, todėl
vykdymas sustabdomas. Klientas visada gali taip elgtis: tik naują versiją palaikantis klientas čia vis tiek patiria klaidą,
o `initialize` išsiuntimas be leidimo neišsprendžia
leidimo problemos.

### Streamable HTTP rezultatai

HTTP atveju abiejų laikotarpių klientas **GALI** pirmiausia išbandyti naujos versijos užklausą. Naudojant
`400 Bad Request`HTTP **TURĖTŲ** patikrinti turinį: atpažinta naujos versijos klaida
reiškia, kad užklausą reikia pakartoti arba pataisyti, o tuščias ar neatpažintas turinys reiškia, kad reikia
grįžti prie ankstesnės versijos
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Atsakymas | Ši laboratorija | Bandymas |
| --- | --- | --- |
| 400 su tuščiu turiniu | Galimas senos versijos serveris. Grįžtama prie ankstesnės tik jei leidžiama. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 arba 403 | `PermissionDeniedError`, net jei grįžti prie ankstesnės versijos leidžiama | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx arba skirtasis laikas | `PeerUnavailableError`. Veikimo sutrikimas nėra versijos įrodymas. | Apima politikos kodas; fiksuoto bendraamžio nėra |

HTTP taisyklė susijusi su `400` turiniu. Kodas `401` arba `403` gaunamas iš
[autorizacijos](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
sistemos, o ne versijų nustatymo, todėl laboratorijoje jis niekada nelaikomas versijos įrodymu. TypeScript SDK
patikros politika priima tokį patį sprendimą. SDK 2.3.0 `mode="auto"` elgiasi kitaip: per HTTP
plikas 401 tampa JSON-RPC klaida, todėl klientas grįžta prie ankstesnės versijos.
`test_sdk_auto_mode_downgrades_on_a_bare_401` užfiksuoja tokį elgesį, kad
matytumėte, kodėl laboratorijoje jis apgaubiamas papildoma logika.

> [!IMPORTANT]
> Dėl trūkstamo žetono grįžus prie ankstesnės versijos tikroji problema lieka paslėpta. Klientas
> prisijungia naudodamas 2025-11-25 versiją, tada vėliau patiria klaidą arba veikia su mažiau funkcijų, ir
> niekas nepatikrina prisijungimo duomenų. Prieš svarstydami versiją, pirmiausia praneškite apie
> leidimo klaidas.

## Užkirskite kelią nepastebimam grįžimui prie ankstesnės versijos

Specifikacijos suderinamumo matricoje nurodoma, kad tik naują versiją palaikantis klientas, prisijungęs prie senos
versijos serverio, patiria klaidą, o klientas **TURĖTŲ** pirmiausia atlikti patikrą, kad klaida būtų
nuspėjama ir „naudotojui būtų pateikta informacija, leidžianti imtis veiksmų“
([versijų nustatymo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
puslapyje. Laboratorijoje tai užtikrinama dviem būdais:

1. **Prisijungimo metu.** `negotiate(allow_legacy=False)` pateikia klaidą
   `DowngradeRefusedError` kai patikra parodo, kad serveris senos versijos.
2. **Pagal tinklo seką.** `require_modern(records)` pateikia klaidą `SilentDowngradeError`
   nebent tinkle matoma sėkminga `server/discover` užklausa ir kiekviena vėlesnė
   užklausa perduoda `2026-07-28` lauke `_meta`. Naudokite tai kaip CI patikrą.

`test_client_requiring_modern_fails_loudly_on_old_peer` apima abu atvejus.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` parodo,
kodėl svarbi antroji patikra: `Client(mode="2026-07-28")` neatlieka patikros, todėl
senasis bendraamžis įvykdo užklausą `tools/call` dar prieš SDK atmetant atsakymą. Tinklo seka
parodo, kad iškvietimas įvyko, o `require_modern` tai pažymi.

## Nepalaikoma nereiškia, kad nepavyko

Kai bendraamžis nepaskelbia galimybės arba nenurodo įrankio, laboratorijoje
praneša `unsupported` ir nieko nesiunčia. `failed` baigtis reiškia, kad užklausa
buvo išsiųsta ir kažkas nepavyko: JSON-RPC klaida, `isError`, arba rezultatas, kuris
pažeidžia įrankio `outputSchema`. Šiems dviem atvejams reikia skirtingų taisymų. Nepalaikomas
reiškia, kad pasirenkate kitą kelią. Nesėkmingas reiškia, kad reikia tirti priežastį.

Įrankių [specifikacijoje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
nurodoma, kad serveriai **PRIVALO** grąžinti struktūrizuotus rezultatus, atitinkančius išvesties
schemą, o klientams **REIKĖTŲ** juos tikrinti. SDK 2.3.0 tikrina įvykio
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) ir pateikia klaidą „Invalid structured content returned by tool“ (L1154). Laboratorijoje
tai nurodoma kaip `failed`, abiejų laikotarpių atveju.

| Atvejis | Baigtis | Testas |
| --- | --- | --- |
| `structuredContent` atitinka `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` neatitinka `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Senas partneris be išteklių galimybės | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Kalbų skirtumai

Kiekviename SDK 2025-11-25 versija vis dar kur nors naudojama kaip numatytoji, todėl vien atnaujinus
galite likti prie senosios versijos. Šioje lentelėje parodyta, ką pakeisti. Kiekvienoje kortelėje pateikiama
išsami informacija ir šaltinio eilutės.

| Kalba | Anksčiau (2025-11-25 stiliaus) | Dabar (2026-07-28) | Grįžimo prie senesnės versijos spąstai | Šaltinis | Kortelė |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` su `mode="auto"` arba `mode="2026-07-28"` | Naudojant HTTP, `mode="auto"` grįžta prie senesnės versijos gavęs paprastą 401; prisegtos versijos atveju zondavimo užklausa nesiunčiama | [Perėjimas prie v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Klientas, serveris ir pagrindinė biblioteka 2.4.0 arba `@modelcontextprotocol/node` 2.1.2; `serveStdio()` arba `createMcpHandler()` su `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Numatytoji versija `connect()` vis dar naudoja 2025 m. rankos paspaudimą | [Palaikymas nuo 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Būseną išlaikantis HTTP; `ProtocolVersion` palikta ankstesnė versija | `ProtocolVersion = "2026-07-28"` serverio ir kliento parinktyse; `WithHttpTransport(o => o.Stateless = true)` | Neprisegtas klientas grįžta prie senesnės versijos po 5 sekundžių `DiscoverProbeTimeout`, o šalto paleidimo metu to gali nepavykti užfiksuoti | [v2.0.0 leidimas](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` ir `.client`, įskaitant seną būsenos neišsaugantį serverį | `io.modelcontextprotocol.modern.server.McpServer` ir `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Senas būsenos neišsaugantis variantas nėra 2026-07-28 versija; be šio nustatymo Spring AI lieka prie senosios versijos | [v2.2.0 leidimas](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` su `ClientLifecycleMode::Discover` arba `Auto`; `with_legacy_session_mode(false)` | `serve()` vis dar veikia `initialize` | [rmcp-v3.0.0 leidimas](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go ir Ruby nėra šio kurso šakos. Pastabos
[Go ir Ruby nuorodoms](cards/reference-go-ruby.md) apima Go 1.9.0
`StreamableHTTPOptions.Stateless` ir Ruby 1.13.0 prenumeratų magistralę.

> [!NOTE]
> Skirtumų eilutės parengtos pagal kiekvieno SDK pažymėtos versijos leidimo pastabas ir šaltinio kodą. Toliau pateiktas
> bendrasis transkriptas buvo paleistas kiekviena kalba 2026-12-04. Kiekvienoje kortelėje
> nurodyta, kuriuos kitus jos pavyzdžius autorius paleido.

### Patikrinkite kiekvieną kalbą pagal tą patį transkriptą

Kiekvienos kalbos būsenos neišsaugantis pagrindinis serveris atkuria tą pačią devynių veiksmų seką
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) su
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Paleiskite kiekvieną iš jų
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Kalba | Aplankas | Kūrimas | Transkripto testas | Paleisti čia |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Taip: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` tada `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Taip, pritaikius stdio problemos sprendimą (žr. toliau) |
| C# | `dotnet` | `dotnet restore` tada `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Taip: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Taip: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Taip: `Ran 1 test`, `OK` |

Komandose naudojami Windows keliai. Naudodami macOS arba Linux, rašykite pasviruosius brūkšnius.
Pavyzdiniuose CI paleidimuose visoms penkioms kalboms naudojamas tas pats transkriptas.

Transkriptas atskleidė vieną SDK nukrypimą. TypeScript SDK 2.4.0 `serveStdio`
po pirmos šiuolaikinės užklausos nebetikrina protokolo versijos, todėl
serverį pasiekė nepalaikoma versija, užuot grąžinus `-32022`. TypeScript sprendime pridedamas kiekvienos užklausos pažymėtas patikrinimas. Apie jį
paaiškinta
[TypeScript kortelėje](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

Galimybių [matricoje](capability-matrix.md) kiekvienai funkcijai ir
kalbai nurodytas ją patvirtinantis testas, atvejai, kurie turėtų būti
nepalaikomi, ir priežastis, kodėl langelis pažymėtas kaip UNVERIFIED.

Pasirenkamas [nuotolinis stebėjimas su data](remote-observations/README.md) parodo,
kodėl šis skirtumas svarbus: gruodžio 5 d. Microsoft Learn atsisakė šiuolaikinio
aptikimo, o atskirai pasirinktas senasis ryšys suderėjo dėl 2025-06-18 versijos.
Šie užfiksuoti duomenys nekeičia kurso tikslinės liepos versijos. Įprasta laboratorija veikia neprisijungus.

## Pakopos ir įrankiai atsako į skirtingus klausimus

- **SDK pakopos.** SDK [sąraše](https://modelcontextprotocol.io/docs/sdk),
  Rust ir Ruby priskirti 1 pakopai, o Java – 2 pakopai. Pakopa negarantuoja
  plėtinių palaikymo: [SDK pakopų puslapyje](https://modelcontextprotocol.io/community/sdk-tiers)
  nurodoma, kad tokie plėtiniai kaip Tasks „nėra privalomi jokiai pakopai“.
- **Trys patikrinimai, trys klausimai.** Paketo atkūrimas atsako į klausimą „Ar prisegtos
  versijos išsprendžiamos?“ Sėkmingas [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  rezultatas atsako į klausimą „Ar šis serveris atsakė šiam klientui?“ Sėkmingas
  [atitikties](https://github.com/modelcontextprotocol/conformance)
  scenarijus atsako į klausimą „Ar serveris veikia taip, kaip tikimasi pagal šį scenarijų?“
  Conformance v0.1.16 buvo paskelbtas 2026-03-27, prieš 2026-07-28
  versiją, todėl patikrinkite, ar scenarijus apima tikslinę versiją. Nė vienas iš
  šių trijų patikrinimų neparodo, kurią versiją naudojo konkretus ryšys. Tai parodo
  pėdsakas.

## Paleiskite laboratoriją

Iš [`solution/python`](solution/python/README.md), įdiekite prisegtą SDK
ir išbandykite šiuolaikinį partnerį, tada senąjį:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Tikėtina išvestis:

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

Antroji komanda tyčia baigiama kodu 1. Failas
[Python sprendime](solution/python/README.md) aprašo ir kitus partnerius: tylintį
, siunčiantį netaisyklingus duomenis ir atsisakantį veikti dėl leidimo klaidos.

## Patikrinimas

Iš `solution/python`, paleiskite:

```powershell
python -W error -m unittest -v test_migration
```

Tikimasi `Ran 25 tests` ir `OK`. Testų rinkiniui nereikia tinklo; tylinčio partnerio laukimo testai baigiami po 0,5 sekundės skirtosios trukmės, o ne laukiant be reikalo. Jis
taip pat patikrina, kad:
—

- Pateikti prieš atnaujinimą, po jo ir grįžimo prie senesnės versijos pėdsakai patvirtina 2025-11-25,
  2026-07-28 ir tyčinį grįžimą prie senesnės versijos, o naujas užfiksuotas pėdsakas su jais sutampa
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 atmeta `x-mcp-header` anotaciją `float` parametrui, kai
  registruojate įrankį (`test_x_mcp_header_is_validated_at_registration`).
  Įrankių [specifikacijoje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  anotaciją leidžiama naudoti tik sveikųjų skaičių, eilučių ir loginių reikšmių parametrams.

Failas [Python sprendimo README](solution/python/README.md#verify) susieja visus 25
testus su tuo, ką jie patvirtina.

## Šaltinių kilmė

- Specifikacija 2026-07-28:
  [stdio atgalinis suderinamumas](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP atgalinis suderinamumas](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versijų nustatymas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [gyvavimo ciklas](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [įrankiai](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  ir [pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, taip pat
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0 leidimo pastabose](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  aprašytas registravimo metu atliekamas `x-mcp-header` tikrinimas (#3620).
- TypeScript, C#, Java, Rust, Go ir Ruby šaltiniai išvardyti kiekvienoje
  [kortelėje](#language-deltas).
- Užfiksuoti partneriai faile `solution/python` naudoja tik standartinę biblioteką
  savo perdavimo baitams kurti, todėl SDK atnaujinimas negali pakeisti siunčiamų duomenų.

Grįžti į [modulio mokymosi kelią](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
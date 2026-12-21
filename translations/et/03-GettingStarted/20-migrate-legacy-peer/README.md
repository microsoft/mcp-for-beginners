# Migreeri novembrikuu partner ja tõesta, millist protokolli kasutati

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK uuendamine ei ütle, millist protokolli sinu ühendus kasutab. 2026-07-28 jaoks loodud
klient võib endiselt suhelda vana serveriga versioonis 2025-11-25
ja midagi ei lähe katki. Selles laboris uurid vanu ja uusi partnereid ning taandud
novembrikuu versioonile ainult siis, kui oled selle lubanud, ja salvestad juhtmejälje,
mis tõestab, millist versiooni kasutati.

Mõtle sellele kui telefonikõnele, mille alguses küsid: „Kas räägid uut
murrakut?” Kui vastus on jaatav, jätkad. Kui öeldakse: „Jah, aga ainult
nende versioonidega,” valid ühe neist ja jätkad uues murrakus. Kui nad on
segaduses või ei vasta, lähed üle vanale murrakule, kuid ainult siis, kui sul on
selleks luba. Ja kui nad ütlevad: „Sul pole lubatud sellele numbrile helistada,”
ei vaheta sa murrakut. Lähed ja hangid loa.

## Õpieesmärgid

- Võrdle juhtme kaudu ühendusi versioonidega 2025-11-25 ja 2026-07-28.
- Uuri päringuga `server/discover` ja käsitle kõiki spetsifikatsioonis määratletud tulemusi.
- Loo klient, mis nõuab versiooni 2026-07-28 ja ebaõnnestub selgelt, mitte ei taandu vanemale versioonile.
- Hoia loaprobleemid taandumisloogikast eemal.
- Anna toetamata funktsioonist teada teisiti kui ebaõnnestunud funktsioonist.
- Leia Pythoni, TypeScripti, C##, Java ja Rusti migratsioonierinevused ning
  kontrolli kõiki ühe ühise juhtmetranskripti alusel.

## Eeldused

Läbi kõigepealt õppetund [olekuvabad päringud ja selgesõnalised käepidemed](../17-stateless-core/README.md)
. Selles tutvustatakse `server/discover`, päringupõhist `_meta`ja ühist
juhtmetranskripti, mida see labor taaskasutab.

| Keel | Käituskeskkond | Lukustatud SDK | Juhised |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythoni lahendus](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScripti lahendus](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# lahendus](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rusti lahendus](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java lahendus](solution/java/README.md) |

Labor töötab võrguühenduseta. Kõik partnerid on kohalikud protsessid ning pilveressursse ega
mandaate pole vaja. Põhitee kasutab Pythonit ning külmutatud Pythoni partnerid
asukohas [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) teenindavad kõiki keeli. TypeScripti,
C##, Rusti ja Java lahendused kasutavad samu partnereid oma SDK-dega ning
salvestavad oma jälje. Java SDK 2.2.0-l puudub automaatne taandumine, seega
teeb Java lahendus vanemale versioonile ülemineku selgesõnaliseks valikuks. Iga keel saab ka
[migratsioonikaardi](#language-deltas). Go kohta on ainult viitemärkus.

## Mis versioonide vahel muutus

Versiooni [2026-07-28 muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
eemaldab `initialize` käepigistuse ja seansid (SEP-2575, SEP-2567). Need
read näitavad muudatusi, mis on juhtmel nähtavad:

| | 2025-11-25 (enne) | 2026-07-28 (pärast) |
| --- | --- | --- |
| Avamine | `initialize`, seejärel `notifications/initialized` | Valikuline `server/discover` päring |
| Versiooni asukoht | Käepigistuses, üks kord ühenduse kohta | igas `_meta` päringus |
| Serveri identiteet | `serverInfo` tulemuses `initialize` päringu | `io.modelcontextprotocol/serverInfo` tulemuses `_meta` |
| Olek | Seanss ühenduse kohta (`Mcp-Session-Id` HTTP kaudu) | Puudub; iga päring on eraldiseisev ([elutsükkel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Tulemused | Lihtsad tulemiobjektid | Sisaldavad `resultType`, näiteks `"complete"` (SEP-2322); loendtulemused sisaldavad ka `ttlMs` ja `cacheScope` (SEP-2549) |
| Versioonide mittevastavus | Server valib vastuses versiooni | `-32022` `UnsupportedProtocolVersionError` versiooniga `data.supported` ([versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Pythonis on serveri muudatus väike. `MCPServer` asendab `FastMCP`, ja
sama protsess aktsepteerib endiselt vana kliendi käepigistust. Seetõttu koostas üks server
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), nii enne kui ka pärast jäljed
allpool:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Kliendi muudatus on see, kus taandumine peitu jääb. Käsitsi loodud kihid räägivad endiselt
versiooni 2025-11-25 SDK 2.3.0-ga. `Client` teeb vaikimisi päringu:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Kogu [Pythoni migratsioonikaart](cards/python.md) sisaldab enne- ja pärast-varianti koos
režiimitabeli ja salvestatud jälgedega.

## Loe juhtmelt: enne, pärast ja taandumine

See on labori märkustega transkript. See põhineb kolmel sisse kantud
jäljel asukohas [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Iga `→` või `←`
rida on üks JSON-RPC-sõnum, tihendatud kujul, koos märkega `…` kui välju kärbiti.
`→` tähistab klient-server-sõnumit ja `←` server-kliendisõnumit.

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

Jälgede failid sisaldavad ka `event` kirjeid, näiteks `probe` ja `negotiated`.
. Need on kliendi märkmed, mitte juhtmesõnumid. `prove_revision()` eirab
neid ja otsustab kasutatava ajastu üksnes sõnumite põhjal.

> [!TIP]
> See transkript on lugemiseks. Masinaga kontrollitav versioon asub
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) õppetunnis
> olekuvaba põhiosa. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> taasesitab selle mis tahes keele serveri vastu, nagu näidatud jaotises
> [Kontrolli kõiki keeli ühe transkripti alusel](#check-every-language-against-one-transcript).

## Otsusta, millal taanduda

stdio [tagasiühilduvuse reeglid](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ütlevad, et mõlemat ajastut toetav klient **PEAKS** enne muid päringuid tegema päringu `server/discover`
. Tulemus määrab kasutatava ajastu:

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

Taandumine **EI TOHI** sõltuda ühest konkreetsest veakoodist, sest pärandserverid vastavad tundmatule, päringule eelnevale
päringule „teostusest sõltuvate`initialize` vigadega
— enamasti (või `-32601` — `-32602`) või ei vasta üldse”
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio tulemused

| Päringu tulemus | Spetsifikatsiooni reegel | Selle labori `negotiate()` | SDK 2.3.0 `mode="auto"` | Katse |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Uus. Vali versioon jaotisest `supportedVersions`. | Uus | Uus | `test_discover_success_runs_modern` |
| (b) `-32022` ühise versiooniga | Uus. Kasuta loetletud versiooni; ära taandu. | Proovib selle versiooniga üks kord uuesti | Proovib üks kord uuesti | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, ühist versiooni pole | Uus. Ära taandu. | `NoMutualVersionError` | Tõstab vea, kui `supported` loetleb ainult uusi versioone; muul juhul taandub | `test_no_mutual_version_never_falls_back` |
| `-32020` või `-32021` | Tuntud uue ajastu vead näitavad, et server on uus | `ModernPeerError` | Taandub | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, muu viga või tulemus, mis pole `DiscoverResult` | Pärandversioon. Taandu. | Taandub ainult siis, kui see on lubatud | Taandub | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Vastust ei saabu enne ajalõppu | Pärandversioon. Taandu. | Taandub ainult siis, kui see on lubatud; ajalõpp on seadistatav | Taandub 10 sekundi pärast | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Loa viga (`-32010`, teostusest sõltuv kood, mida see labor kasutab) | Sõna-sõnalt võttes „mis tahes muu viga”, seega pärandversioon | `PermissionDeniedError`; ei taandu kunagi | Taandub | `test_permission_error_on_the_probe_never_falls_back` |

SDK veerg pärineb kohast `negotiate_auto` failis
`mcp/client/_probe.py` (L52-114). SDK proovib ühise `-32022` (L72-77)
puhul uuesti ja saadab `initialize` iga muu JSON-RPC vea korral (L80-81). Selle päringu
ajalõpp on `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Lubade rida on labori ainus tahtlik kõrvalekalle spetsifikatsiooni
sõnast. Leht
[versioonimise kohta](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
ütleb, et kõik peale tuntud uue ajastu vea „tähistab pärandserverit”.
Labor käsitleb loaviga tõendina, mis ei näita kumbagi ajastut, ja
peatub. Klient võib alati nii toimida: ainult uut ajastut toetav klient ebaõnnestub siin
niikuinii ning ilma loata saadetud `initialize` ei lahenda
loaprobleemi.

### Voogedastusega HTTP tulemused

HTTP kaudu võib mõlemat ajastut toetav klient **proovida** esmalt uue ajastu päringut. Vastuse
`400 Bad Request`puhul **PEAKS** ta vastuse sisu kontrollima: tuntud uue ajastu viga
tähendab, et päringut tuleb korrata või parandada; tühi või tundmatu sisu tähendab
taandumist
([Voogedastusega HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Vastus | See labor | Katse |
| --- | --- | --- |
| 400 ja tühi sisu | Võimalik pärandversioon. Taandub ainult siis, kui see on lubatud. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 või 403 | `PermissionDeniedError`, isegi kui pärandversioon on lubatud | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx või ajalõpp | `PeerUnavailableError`. Katkestus ei tõenda ajastut. | Kaetud poliitikakoodiga; külmutatud partner puudub |

HTTP reegel käsitleb `400` sisu. A `401` või `403` pärineb
[autoriseerimisest](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, mitte versioonimisest, seega ei käsitle labor seda kunagi ajastut näitavana. TypeScripti SDK
päringupoliitika teeb sama otsuse. SDK 2.3.0 `mode="auto"` ei tee seda: HTTP kaudu muutub
paljas 401 JSON-RPC veaks ja klient taandub.
`test_sdk_auto_mode_downgrades_on_a_bare_401` salvestab selle käitumise, et sa
näeksid, miks labor lisab sellele ümbrise.

> [!IMPORTANT]
> Puuduva loa tõttu toimuv taandumine peidab tegeliku probleemi. Klient
> ühendub versiooniga 2025-11-25, siis ebaõnnestub hiljem või töötab vähemate funktsioonidega, ja
> keegi ei kontrolli mandaate. Tõsta loavead esile enne, kui kaalud
> ajastut.

## Pane vaikne taandumine ebaõnnestuma

Spetsifikatsiooni ühilduvusmaatriks ütleb, et uue ajastu klient pärandserveri korral
ebaõnnestub ning klient **PEAKS** esmalt tegema päringu, et ebaõnnestumine oleks
etteaimatav ja „annaks kasutajale konkreetse vea, mille põhjal tegutseda”
([versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Labor jõustab seda kahel viisil:

1. **Ühenduse loomisel.** `negotiate(allow_legacy=False)` tõstab vea
   `DowngradeRefusedError` kui päring näitab pärandserverit.
2. **Jälje põhjal.** `require_modern(records)` tõstab vea `SilentDowngradeError`
   kui juhtmel pole näha edukat `server/discover` ja iga hilisem
   päring sisaldas `2026-07-28` jaotises `_meta`. Kasuta seda CI-kontrollina.

`test_client_requiring_modern_fails_loudly_on_old_peer` hõlmab mõlemat.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` näitab,
miks teine kontroll oluline on: `Client(mode="2026-07-28")` ei saada päringut, seega
vana partner töötleb päringu enne, kui SDK vastuse tagasi lükkab. Jälg `tools/call` näitab, et kõne tehti, ja
märgib selle. `require_modern` Toetamata pole sama mis ebaõnnestunud

## Toetamata pole sama mis ebaõnnestunud

Kui partner ei teata võimekusest või ei loetle tööriista, labor
teatab `unsupported` ega saada midagi. `failed` tulemus tähendab, et päring
saadeti välja ja midagi läks valesti: JSON-RPC-i viga, `isError`või tulemus, mis
rikub tööriista `outputSchema`skeemi. Need kaks olukorda vajavad erinevaid lahendusi. Toetamata
tähendab, et tuleb valida teine tee. Tõrge tähendab, et tuleb asja uurida.

Tööriistade [spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
ütleb, et serverid **PEAVAD** väljundi
ja kliendid **PEAKSID** neid valideerima. SDK 2.3.0 valideerib versioonis
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) ja annab vea „Invalid structured content returned by tool” (L1154). Labor
esitab selle kujul `failed`, mõlemal ajastul.

| Juhtum | Tulemus | Test |
| --- | --- | --- |
| `structuredContent` vastab `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` rikub `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Pärandpartner, kellel puudub resources-võimekus | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Keeleversioonide erinevused

Iga SDK kasutab kusagil endiselt vaikeväärtusena versiooni 2025-11-25, mistõttu võib ainuüksi versiooniuuendus
jätta kasutusele vana versiooni. See tabel näitab, mida muuta. Igas juhendis on
üksikasjad ja lähtekoodi read.

| Keel | Enne (2025-11-25 stiil) | Pärast (2026-07-28) | Versioonile tagasimineku lõks | Allikas | Juhend |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` koos `mode="auto"` või `mode="2026-07-28"` | HTTP kaudu `mode="auto"` läheb tagasi vanemale versioonile tühja 401 vastuse korral; versiooni fikseerimine ei saada kontrollpäringut | [Üleminek versioonile v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server ja core versiooniga 2.4.0 või `@modelcontextprotocol/node` 2.1.2; `serveStdio()` või `createMcpHandler()` koos `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Vaikimisi `connect()` kasutab endiselt 2025. aasta käepigistust | [2026-07-28 tugi](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Olekuga HTTP; `ProtocolVersion` jäi varasemale versioonile | `ProtocolVersion = "2026-07-28"` serveri ja kliendi valikutes; `WithHttpTransport(o => o.Stateless = true)` | Versiooni fikseerimata klient läheb tagasi vanemale versioonile pärast 5-sekundilist `DiscoverProbeTimeout`, mille külmkäivitus võib vahele jätta | [v2.0.0 väljalase](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` ja `.client`, sealhulgas pärand-olekuta server | `io.modelcontextprotocol.modern.server.McpServer` ja `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Pärand-olekuta server ei kasuta versiooni 2026-07-28; Spring AI jääb seadistuseta pärandrežiimi | [v2.2.0 väljalase](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` koos `ClientLifecycleMode::Discover` või `Auto`; `with_legacy_session_mode(false)` | `serve()` kasutab endiselt `initialize` | [rmcp-v3.0.0 väljalase](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go ja Ruby pole selle kursuse õppesuunad. Nende
[Go ja Ruby teatmemärkmed](cards/reference-go-ruby.md) käsitlevad Go 1.9.0
`StreamableHTTPOptions.Stateless` ja Ruby 1.13.0 tellimuste siini.

> [!NOTE]
> Versioonierinevuste read pärinevad iga SDK märgistatud väljalaskemärkmetest ja lähtekoodist. Allpool toodud
> ühine päringujada käivitati kõigis keeltes 2026-12-04. Igas juhendis
> on kirjas, milliseid muid koodinäiteid selle autor käivitas.

### Kontrolli kõiki keeli sama päringujada abil

Iga keele olekuta põhiserver esitab uuesti sama üheksast sammust koosneva
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) päringujada
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Käivita igaüks järgmisest
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Keel | Kaust | Järk | Päringujada test | Käivita siin |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Jah: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` seejärel `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Jah, stdio lahendusega (vaata allpool) |
| C# | `dotnet` | `dotnet restore` seejärel `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Jah: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Jah: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Jah: `Ran 1 test`, `OK` |

Käskudes kasutatakse Windowsi teid. macOS-is või Linuxis kasuta kaldkriipse.
Näidis-CI käivitab sama päringujada kõigi viie keele jaoks.

Päringujada paljastas ühe SDK kõrvalekalde. TypeScript SDK 2.4.0 `serveStdio`
lõpetab protokolliversiooni kontrollimise pärast esimest tänapäevast päringut, mistõttu
jõudis toetamata versioon serverisse, selle asemel et tagastada `-32022`. TypeScripti lahendus lisab igale päringule märgistatud kontrolli. Selle
kohta selgitab
[TypeScripti juhend](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

Võimekuste [maatriks](capability-matrix.md) loetleb iga funktsiooni ja
keele kohta testi, mis seda tõendab, eeldatavalt
toetamata juhud ning põhjuse, miks lahter on UNVERIFIED.

Valikuline [dateeritud kaugvaatlus](remote-observations/README.md) näitab,
miks see eristus on oluline: 5. detsembril keeldus Microsoft Learn tänapäevasest
avastamisest, samal ajal kui eraldi valitud pärandühendus pidas läbirääkimiste tulemusel kokku versioonis 2025-06-18.
Salvestised ei muuda kursuse juulikuist sihtversiooni. Tavaline labor töötab endiselt võrguühenduseta.

## Tasemed ja tööriistad vastavad eri küsimustele

- **SDK tasemed.** SDK-de [loendis](https://modelcontextprotocol.io/docs/sdk),
  on Rust ja Ruby 1. tasemel ning Java 2. tasemel. Tase ei taga
  laienduste tuge: [SDK tasemete lehel](https://modelcontextprotocol.io/community/sdk-tiers)
  öeldakse, et laiendused, nagu Tasks, „pole ühegi taseme puhul nõutavad”.
- **Kolm kontrolli, kolm küsimust.** Paketi taastamine vastab küsimusele „Kas fikseeritud
  versioonid lahenevad?” [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  edukas tulemus vastab küsimusele „Kas see server vastas sellele kliendile?” Edukalt läbitud
  [ülesvoolu vastavusstsenaarium](https://github.com/modelcontextprotocol/conformance)
  vastab küsimusele „Kas server käitub nii, nagu see stsenaarium eeldab?”
  Vastavusversioon v0.1.16 avaldati 2026-03-27, enne versiooni 2026-07-28
  väljalaset, seega kontrolli, kas stsenaarium katab sihtversiooni. Ükski neist
  kolmest ei ütle, millist versiooni konkreetne ühendus kasutas. Seda näitab jälg.
  see.

## Käivita labor

Käivita [`solution/python`](solution/python/README.md)kaustast, paigalda fikseeritud SDK
ja proovi esmalt tänapäevast, seejärel pärandpartnerit:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Oodatav väljund:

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

Teine käsk lõpeb tahtlikult väljumiskoodiga 1. Python
[lahendus](solution/python/README.md) loetleb teised partnerid: vaikiva, vigase ja selle, mis keeldub loa veaga.
one

## Kontrolli

Käivita `solution/python`kaustast:

```powershell
python -W error -m unittest -v test_migration
```

Oota `Ran 25 tests` ja `OK`. Testikomplekt ei vaja võrguühendust ning vaikiva partneri järel ootavad testid läbivad 0,5-sekundilise ajalõpu, mitte ei jää magama. Samuti kontrollitakse, et:
see kontrollib ka, et:
Järgmised tingimused kehtivad:

- Salvestatud varasem, uuem ja tagasimineku jälg tõendavad vastavalt versioone 2025-11-25,
  2026-07-28 ja tahtlikku tagasiminekut ning uus salvestis vastab neile
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 lükkab tagasi `x-mcp-header` annotatsiooni `float` parameetril, kui
  registreerid tööriista (`test_x_mcp_header_is_validated_at_registration`).
  Tööriistade [spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  lubab annotatsiooni ainult täisarvu-, stringi- ja tõeväärtusparameetritel.

Pythoni [lahenduse README](solution/python/README.md#verify) seostab kõik 25
testi sellega, mida need tõendavad.

## Allikate päritolu

- Spetsifikatsioon 2026-07-28:
  [stdio tagasiühilduvus](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP tagasiühilduvus](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [elutsükkel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [tööriistad](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  ja [muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, ning
  `src/mcp/server/mcpserver/tools/base.py`. v2.3.0 väljalaskemärkmed
  [kirjeldavad registreerimise ajal toimuvat](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  valideerimist `x-mcp-header` valideerimine (#3620).
- TypeScripti, C#, Java, Rusti, Go ja Ruby lähtekoodid on loetletud igas
  [juhendis](#language-deltas).
- Külmutatud partnerid `solution/python` kasutavad juhtmebaitide jaoks ainult standardteeki, seega ei saa SDK uuendus muuta nende saadetavaid andmeid.
  SDK uuendus ei saa muuta nende saadetavaid andmeid.

Naase [mooduli õpiteele](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
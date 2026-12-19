# Hamisha seva-rika ya Novemba na uthibitishe ni itifaki ipi iliyotumika

> Somo hili linahusu [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kuboresha SDK hakukuambii itifaki ambayo muunganisho wako unatumia. Mteja
aliyeundwa kwa 2026-07-28 bado anaweza kuwasiliana na seva ya zamani kwa kutumia 2025-11-25,
bila hitilafu yoyote. Katika maabara hii, unachunguza seva-rika za zamani na mpya, unarudi nyuma
kwenye toleo la Novemba ikiwa tu umeruhusu, na unarekodi ufuatiliaji wa waya
unaothibitisha toleo lililotumika.

Fikiria kama simu ambapo unaanza kwa kuuliza, "Unazungumza lahaja mpya?"
Wakijibu kwa lahaja hiyo, unaendelea. Wakisema, "Ndiyo, lakini matoleo haya tu,"
unachagua mojawapo na kuendelea kutumia lahaja mpya. Wakichanganyikiwa au wasipojibu,
unabadilisha hadi lahaja ya zamani, lakini ikiwa tu umeruhusiwa kufanya hivyo.
Na wakisema, "Huruhusiwi kupiga nambari hii," hubadilishi
lahaja. Unaenda kupata ruhusa.

## Malengo ya kujifunza

- Linganisha muunganisho wa 2025-11-25 na wa 2026-07-28 kwenye waya.
- Chunguza kwa kutumia `server/discover` na ushughulikie kila matokeo yanayobainishwa na vipimo.
- Tengeneza mteja anayohitaji 2026-07-28 na ashindwe kwa uwazi badala ya kushusha toleo.
- Usijumuishe makosa ya ruhusa katika mantiki yako ya kurudi nyuma.
- Ripoti kipengele kisichotumika tofauti na kilichoshindwa.
- Tafuta tofauti za uhamishaji kwa Python, TypeScript, C#, Java, na Rust, kisha
  linganisha kila moja na nakala moja ya pamoja ya mawasiliano ya waya.

## Mahitaji ya awali

Kamilisha [maombi yasiyo na hali na vidhibiti vya moja kwa moja](../17-stateless-core/README.md)
kwanza. Somo hilo linaanzisha `server/discover`, kwa kila ombi `_meta`, pamoja na
nakala ya pamoja ya mawasiliano ya waya inayotumiwa tena na maabara hii.

| Lugha | Mazingira ya utekelezaji | SDK iliyofungwa kwa toleo | Maelekezo |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Suluhisho la Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Suluhisho la TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Suluhisho la C# suluhisho](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Suluhisho la Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Suluhisho la Java](solution/java/README.md) |

Maabara hii haina muunganisho wa mtandao. Kila seva-rika ni mchakato wa ndani, na hakuna rasilimali za wingu au
vitambulisho vinavyohitajika. Python ndiyo njia kuu, na seva-rika za Python zilizogandishwa
katika [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) zinahudumia lugha zote. Suluhisho za TypeScript,
C#, Rust, na Java hutumia seva-rika hizo hizo kwa SDK zao na
hurekodi ufuatiliaji wao wenyewe. Java SDK 2.2.0 haina kurudi nyuma kiotomatiki, kwa hiyo suluhisho la Java
hufanya ushushaji wa toleo kuwa chaguo la wazi. Kila lugha pia hupata
[kadi ya uhamishaji](#language-deltas). Go ni dokezo la marejeleo tu.

## Mabadiliko kati ya matoleo

Orodha ya [mabadiliko ya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
inaondoa `initialize` handshake na sessions (SEP-2575, SEP-2567). Haya
ndiyo mabadiliko yanayoonekana kwenye waya:

| | 2025-11-25 (kabla) | 2026-07-28 (baada ya) |
| --- | --- | --- |
| Kuanza | `initialize`, kisha `notifications/initialized` | Chaguo la hiari `server/discover` uchunguzi |
| Mahali toleo lilipo | Katika handshake, mara moja kwa kila muunganisho | Katika `_meta` kwa kila ombi |
| Utambulisho wa seva | `serverInfo` katika `initialize` matokeo | `io.modelcontextprotocol/serverInfo` katika matokeo `_meta` |
| Hali | Kikao kimoja kwa kila muunganisho (`Mcp-Session-Id` kwenye HTTP) | Hakuna; kila ombi linasimama lenyewe ([mzunguko wa maisha](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Matokeo | Vipengee vya matokeo vya kawaida | Hubeba `resultType`, kama vile `"complete"` (SEP-2322); matokeo ya orodha pia hubeba `ttlMs` na `cacheScope` (SEP-2549) |
| Kutolingana kwa toleo | Seva huchagua toleo katika jibu lake | `-32022` `UnsupportedProtocolVersionError` kwa `data.supported` ([udhibiti wa matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Katika Python, mabadiliko ya seva ni madogo. `MCPServer` hubadilisha `FastMCP`, na
mchakato huohuo bado hukubali handshake ya mteja wa zamani. Ndiyo maana seva moja,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), ilizalisha ufuatiliaji wa kabla
na baada ya mabadiliko hapa chini:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Mabadiliko ya mteja ndiyo mahali ambapo ushushaji wa toleo hujificha. Tabaka zilizoundwa kwa mkono bado huzungumza
2025-11-25 kwenye SDK 2.3.0. `Client` huchunguza kwa chaguo-msingi:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Kadi ya [Python](cards/python.md) ina toleo kamili la kabla na baada ya mabadiliko, pamoja na jedwali la
hali na ufuatiliaji uliorekodiwa.

## Soma mawasiliano ya waya: kabla, baada ya mabadiliko, na kurudi nyuma

Hii ndiyo nakala ya mawasiliano ya maabara yenye maelezo. Imetengenezwa kutokana na ufuatiliaji tatu
zilizowekwa kwenye [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Kila `→` au `←`
mstari ni ujumbe mmoja wa JSON-RPC, uliowasilishwa kwa ufupi, ukiwa na `…` pale ambapo sehemu zilikatwa.
`→` ni kutoka kwa mteja kwenda kwa seva na `←` ni kutoka kwa seva kwenda kwa mteja.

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

Faili za ufuatiliaji pia zina `event` rekodi kama vile `probe` na `negotiated`.
Hayo ni maelezo ya mteja, si ujumbe wa waya. `prove_revision()` huzipuuza
na huamua kipindi kwa kutegemea ujumbe pekee.

> [!TIP]
> Nakala hii ni ya kusoma. Ile iliyokaguliwa na mashine iko
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) katika
> somo kuu la bila hali. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> huilinganisha na seva ya lugha yoyote, kama inavyoonyeshwa kwenye
> [Linganisha kila lugha na nakala moja ya mawasiliano](#check-every-language-against-one-transcript).

## Amua wakati wa kurudi nyuma

Kanuni za [uendelezaji wa uoanifu wa stdio na matoleo ya awali](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
zinasema mteja anayeunga mkono vipindi vyote viwili **ANAPASWA** kuchunguza kwa kutumia `server/discover`
kabla ya ombi jingine lolote. Matokeo huamua kipindi:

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

Kurudi nyuma **HAKUPASWI** kutegemea msimbo mmoja mahususi wa hitilafu, kwa sababu seva za zamani
hujibu ombi la kabla ya`initialize` lisilojulikana kwa hitilafu "inayofafanuliwa na utekelezaji
wao (kwa kawaida `-32601` au `-32602`) au hawajibu kabisa"
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Matokeo ya stdio

| Matokeo ya uchunguzi | Uamuzi wa vipimo | SDK ya `negotiate()` | maabara hii 2.3.0 `mode="auto"` | Jaribio |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Ya kisasa. Chagua toleo kutoka `supportedVersions`. | Ya kisasa | Ya kisasa | `test_discover_success_runs_modern` |
| (b) `-32022` lenye toleo la pamoja | Ya kisasa. Tumia toleo lililotajwa; usirudi nyuma. | Hujaribu tena mara moja kwa toleo hilo | Hujaribu tena mara moja | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, bila toleo la pamoja | Ya kisasa. Usirudi nyuma. | `NoMutualVersionError` | Hutoa hitilafu ikiwa `supported` inaorodhesha matoleo ya kisasa pekee; vinginevyo hurudi nyuma | `test_no_mutual_version_never_falls_back` |
| `-32020` au `-32021` | Makosa ya kisasa yanayotambulika yanaonyesha seva ya kisasa | `ModernPeerError` | Hurejea nyuma | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, hitilafu nyingine, au matokeo ambayo si `DiscoverResult` | Ya zamani. Rudi nyuma. | Hurejea nyuma ikiwa tu imeruhusiwa | Hurejea nyuma | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Hakuna jibu ndani ya muda wa kusubiri | Ya zamani. Rudi nyuma. | Hurejea nyuma ikiwa tu imeruhusiwa; muda wa kusubiri unaweza kuwekwa | Hurejea nyuma baada ya sekunde 10 | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Hitilafu ya ruhusa (`-32010`, msimbo unaofafanuliwa na utekelezaji ambao maabara hii hutumia) | Kwa tafsiri ya moja kwa moja, "hitilafu nyingine yoyote", kwa hiyo ni ya zamani | `PermissionDeniedError`; hairudi nyuma kamwe | Hurejea nyuma | `test_permission_error_on_the_probe_never_falls_back` |

Safu ya SDK imetokana na `negotiate_auto` katika
`mcp/client/_probe.py` (L52-114). SDK hujaribu tena ikiwa kuna toleo la pamoja `-32022` (L72-77)
na hutuma `initialize` kwa kila hitilafu nyingine ya JSON-RPC (L80-81). Muda wa kusubiri wa uchunguzi wake
ni `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Safu ya ruhusa ni tofauti moja ya makusudi ya maabara hii na tafsiri ya moja kwa moja ya
vipimo. Ukurasa wa
[udhibiti wa matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
unasema kwamba chochote kisicho hitilafu ya kisasa inayotambulika "huonyesha seva ya zamani
." Maabara hii huchukulia hitilafu ya ruhusa kuwa haina ushahidi wa upande wowote na
husitisha. Mteja anaweza kufanya hivyo kila wakati: mteja wa kisasa pekee hushindwa hapa
hata hivyo, na `initialize` iliyotumwa bila ruhusa haisuluhishi tatizo la
ruhusa.

### Matokeo ya Streamable HTTP

Kwenye HTTP, mteja wa vipindi vyote viwili **ANAWEZA** kujaribu ombi la kisasa kwanza. Kwenye
`400 Bad Request`, **ANAPASWA** kukagua sehemu ya mwili: hitilafu ya kisasa inayotambulika
humaanisha kujaribu tena au kusahihisha ombi, na sehemu ya mwili iliyo tupu au isiyotambulika humaanisha
kurudi nyuma
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Jibu | Maabara hii | Jaribio |
| --- | --- | --- |
| 400 yenye sehemu ya mwili tupu | Mgombea wa toleo la zamani. Hurejea nyuma ikiwa tu imeruhusiwa. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 au 403 | `PermissionDeniedError`, hata pale kurudi nyuma kunaporuhusiwa | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx, au muda wa kusubiri kuisha | `PeerUnavailableError`. Kukatika kwa huduma si ushahidi wa kipindi. | Imeshughulikiwa na msimbo wa sera; hakuna seva-rika iliyogandishwa |

Kanuni ya HTTP inahusu `400` sehemu za mwili. Jibu la `401` au `403` linatokana na
[uthibitishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
si udhibiti wa matoleo, kwa hiyo maabara haisomi hilo kama kipindi. Sera ya uchunguzi ya SDK ya TypeScript
hufanya uamuzi huohuo. SDK 2.3.0 `mode="auto"` haifanyi hivyo: kupitia HTTP,
401 ya kawaida huwa hitilafu ya JSON-RPC na mteja hushusha toleo.
`test_sdk_auto_mode_downgrades_on_a_bare_401` hurekodi tabia hiyo ili
uweze kuona kwa nini maabara inaifunga kwa safu ya ziada.

> [!IMPORTANT]
> Kushusha toleo kunakosababishwa na tokeni kukosekana huficha tatizo halisi. Mteja
> huunganisha kwa 2025-11-25, kisha hushindwa baadaye, au hufanya kazi ikiwa na vipengele vichache, na
> hakuna anayekagua vitambulisho. Toa hitilafu za ruhusa kabla ya kuzingatia
> kipindi.

## Fanya kushusha toleo kimyakimya kusababishe hitilafu

Jedwali la uoanifu la vipimo linasema mteja wa kisasa pekee anapowasiliana na seva ya zamani
hushindwa, na mteja **ANAPASWA** kuchunguza kwanza ili ashindwe
kwa namna inayotabirika na "kuonyesha mtumiaji hitilafu inayoweza kuchukuliwa hatua"
([udhibiti wa matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Maabara hutekeleza hilo mara mbili:

1. **Wakati wa kuunganisha.** `negotiate(allow_legacy=False)` hutoa hitilafu
   `DowngradeRefusedError` uchunguzi unapoonyesha toleo la zamani.
2. **Kutokana na ufuatiliaji.** `require_modern(records)` hutoa hitilafu `SilentDowngradeError`
   isipokuwa waya uonyeshe `server/discover` na kila ombi linalofuata
   lilibeba `2026-07-28` katika `_meta`. Itumie kama ukaguzi wa CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` hukagua hali zote mbili.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` huonyesha
kwa nini ukaguzi wa pili ni muhimu: `Client(mode="2026-07-28")` haitumi uchunguzi, kwa hiyo
seva-rika ya zamani hutekeleza `tools/call` kabla SDK haijakataa jibu. Ufuatiliaji
unaonyesha kuwa mwito ulitekelezwa, na `require_modern` huashiria hilo.

## Kutotumika si sawa na kushindwa

Wakati seva-rika haitangazi uwezo fulani, au haijaorodhesha zana fulani, maabara
huripoti `unsupported` na haitumi chochote. Matokeo ya `failed` matokeo humaanisha ombi
lilitumwa na hitilafu fulani ikatokea: hitilafu ya JSON-RPC, `isError`, au matokeo ambayo
yanakiuka `outputSchema`ya zana. Haya mawili yanahitaji marekebisho tofauti. Yasiyotumika
humaanisha uchague njia nyingine. Yaliyoshindikana humaanisha uchunguze.

Vipimo vya [specification ya zana](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
inasema kuwa seva **MUST** zirejeshe matokeo yenye muundo yanayolingana na
skima ya matokeo, na wateja **SHOULD** wazihakiki. SDK 2.3.0 huzihakiki kwenye
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) na huibua hitilafu "Invalid structured content returned by tool" (L1154). Maabara
inaripoti hilo kama `failed`, katika vipindi vyote viwili.

| Kesi | Matokeo | Jaribio |
| --- | --- | --- |
| `structuredContent` inalingana `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` inakiuka `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Mshiriki wa zamani asiye na uwezo wa resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Tofauti kati ya lugha

Kila SDK huweka 2025-11-25 kama chaguo-msingi mahali fulani, kwa hiyo uboreshaji pekee unaweza
kukuacha kwenye toleo la zamani. Jedwali hili linaonyesha unachopaswa kubadilisha. Kila kadi ina
maelezo na mistari ya chanzo.

| Lugha | Kabla (mtindo wa 2025-11-25) | Baada (2026-07-28) | Mtego wa kurejea toleo la awali | Chanzo | Kadi |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` ikiwa na `mode="auto"` au `mode="2026-07-28"` | Kupitia HTTP, `mode="auto"` hurejea toleo la awali kwa 401 tupu; toleo lililowekwa halitumi uchunguzi | [Kuhamia v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Mteja, seva, na msingi 2.4.0 pamoja na `@modelcontextprotocol/node` 2.1.2; `serveStdio()` au `createMcpHandler()` ikiwa na `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Chaguo-msingi `connect()` bado ni mazungumzo ya 2025 | [Usaidizi wa 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP yenye hali; `ProtocolVersion` ilipoachwa kwenye toleo la awali | `ProtocolVersion = "2026-07-28"` kwenye chaguo za seva na mteja; `WithHttpTransport(o => o.Stateless = true)` | Mteja asiye na toleo lililowekwa hurejea toleo la awali baada ya muda wa sekunde 5 `DiscoverProbeTimeout`, ambao uanzishaji baridi unaweza kuukosa | [toleo la v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` na `.client`, ikijumuisha seva ya zamani isiyo na hali | `io.modelcontextprotocol.modern.server.McpServer` na `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Seva ya zamani isiyo na hali si ya 2026-07-28; Spring AI hubaki kwenye toleo la zamani bila mpangilio huo | [toleo la v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` ikiwa na `ClientLifecycleMode::Discover` au `Auto`; `with_legacy_session_mode(false)` | `serve()` bado hutumia `initialize` | [toleo la rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go na Ruby si mikondo katika kozi hii.
[Maelezo ya marejeleo ya Go na Ruby](cards/reference-go-ruby.md) yanahusu usajili wa Go 1.9.0
`StreamableHTTPOptions.Stateless` na basi la usajili la Ruby 1.13.0.

> [!NOTE]
> Safu za tofauti zimetokana na madokezo ya matoleo yaliyowekwa alama na msimbo chanzo wa kila SDK.
> Nakala ya pamoja iliyo hapa chini iliendeshwa katika kila lugha mnamo 2026-12-04. Kila kadi
> inaeleza ni vijisehemu vipi vingine ambavyo mwandishi wake aliendesha.

### Kagua kila lugha kwa kutumia nakala moja

Seva ya msingi isiyo na hali ya kila lugha hucheza tena
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) kwa kutumia
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Endesha kila moja kutoka
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Lugha | Folda | Jenga | Jaribio la nakala | Endesha hapa |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ndiyo: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` kisha `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ndiyo, kwa kutumia suluhisho la muda la stdio (tazama hapa chini) |
| C# | `dotnet` | `dotnet restore` kisha `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ndiyo: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ndiyo: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ndiyo: `Ran 1 test`, `OK` |

Amri zinatumia njia za Windows. Kwenye macOS au Linux, tumia mikwaju ya mbele.
Uendeshaji wa CI wa mfano hutumia nakala hiyo hiyo kwa lugha zote tano.

Nakala ilibaini tofauti moja ya SDK. `serveStdio`
huacha kukagua toleo la itifaki baada ya ombi la kwanza la kisasa, kwa hiyo toleo lisilotumika lilifika kwa seva badala ya kurejesha
badala ya kurejesha `-32022`. Suluhisho la
TypeScript huongeza ukaguzi wenye lebo kwa kila ombi.
[Kadi ya TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
inaeleza jambo hilo.

The [Matriki ya uwezo](capability-matrix.md) huorodhesha, kwa kila kipengele na
lugha, jaribio linalothibitisha, hali zinazotarajiwa kutotumika, na sababu inayofanya kisanduku kiwe UNVERIFIED.
na sababu inayofanya kisanduku kiwe UNVERIFIED.

Hiari [uchunguzi wa mbali wenye tarehe](remote-observations/README.md) unaonyesha
kwa nini tofauti hii ni muhimu: mnamo Desemba 5, Microsoft Learn ilikataa ugunduzi wa kisasa, ilhali muunganisho wa zamani uliochaguliwa kando ulijadiliana kuhusu 2025-06-18.
wakati muunganisho wa zamani uliochaguliwa kando ulijadiliana kuhusu 2025-06-18.
Nakala zilizorekodiwa hazibadilishi lengo la kozi la Julai. Maabara ya kawaida hubaki bila muunganisho wa mtandao.

## Viwango na zana hujibu maswali tofauti

- **Viwango vya SDK.** Kwenye [orodha ya SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust na Ruby ziko Kiwango cha 1, na Java iko Kiwango cha 2. Kiwango hakiashirii
  usaidizi wa viendelezi: ukurasa wa [viwango vya SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  unasema kwamba viendelezi kama Tasks "havihitajiki kwa kiwango chochote."
- **Ukaguzi tatu, maswali matatu.** Urejeshaji wa kifurushi hujibu swali "Je, matoleo yaliyowekwa
  yanapatikana?" Jibu la [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  hujibu swali "Je, seva hii ilijibu mteja huyu mmoja?" Hali ya
  [ulinganifu wa juu](https://github.com/modelcontextprotocol/conformance)
  hujibu swali "Je, seva inatenda kama hali hiyo inavyotarajia?"
  Conformance v0.1.16 ilichapishwa mnamo 2026-03-27, kabla ya toleo la 2026-07-28,
  kwa hiyo hakikisha kuwa hali inashughulikia toleo unalolenga. Hakuna hata moja kati ya
  hayo matatu linalokuambia ni toleo gani lililotumiwa na muunganisho fulani. Rekodi ya ufuatiliaji
  ndiyo inayokuambia.

## Endesha maabara

Kutoka [`solution/python`](solution/python/README.md), sakinisha SDK iliyowekwa
na ujaribu mshiriki wa kisasa, kisha wa zamani:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Matokeo yanayotarajiwa:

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

Amri ya pili hutoka kwa msimbo 1, kwa makusudi.
[Suluhisho la Python](solution/python/README.md) linataja washiriki wengine: mmoja asiyejibu, mmoja mwenye data batili, na mmoja anayekataa kwa hitilafu ya ruhusa.
na mmoja anayekataa kwa hitilafu ya ruhusa.

## Thibitisha

Kutoka `solution/python`, endesha:

```powershell
python -W error -m unittest -v test_migration
```

Tarajia `Ran 25 tests` na `OK`. Seti ya majaribio haihitaji mtandao, na majaribio
yanayosubiri mshiriki asiyejibu hufaulu baada ya muda wa sekunde 0.5 badala ya kusubiri. Pia
hukagua kwamba:

- Rekodi zilizowekwa za kabla, baada, na kurejea toleo la awali zinathibitisha 2025-11-25,
  2026-07-28, na kurejea toleo la awali kwa makusudi; rekodi mpya inalingana nazo
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 hukataa `x-mcp-header` ufafanuzi kwenye `float` kigezo wakati
  unasajili zana (`test_x_mcp_header_is_validated_at_registration`).
  Vipimo vya [zana](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  vinaruhusu ufafanuzi huo kwa vigezo vya nambari kamili, mfuatano wa herufi, na boolean pekee.

The [README ya suluhisho la Python](solution/python/README.md#verify) inaoanisha majaribio yote 25
na kile yanachothibitisha.

## Asili ya vyanzo

- Vipimo vya 2026-07-28:
  [utangamano wa nyuma wa stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [utangamano wa nyuma wa Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [uwekaji matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [mzunguko wa maisha](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [zana](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  na [kumbukumbu ya mabadiliko](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, na
  `src/mcp/server/mcpserver/tools/base.py`. Madokezo ya toleo la
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  yanaeleza uthibitishaji wa wakati wa usajili `x-mcp-header` uthibitishaji (#3620).
- Vyanzo vya TypeScript, C#, Java, Rust, Go, na Ruby vimeorodheshwa katika kila
  [kadi](#language-deltas).
- Washiriki waliohifadhiwa katika `solution/python` hutumia maktaba ya kawaida pekee kwa
  baiti zao za waya, kwa hiyo uboreshaji wa SDK hauwezi kubadilisha wanachotuma.

Rudi kwenye [mwelekeo wa kujifunza wa moduli](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# I-migrate ang November peer at patunayan kung aling protocol ang ginamit

> Tinutukan ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hindi ipinapakita ng pag-upgrade ng SDK kung aling protocol ang ginagamit ng koneksiyon mo. Maaari pa ring
makipag-ugnayan ang client na ginawa para sa 2026-07-28 gamit ang 2025-11-25 sa isang lumang
server, at walang pumapalya. Sa lab na ito, susuriin mo ang luma at bagong peer, gagamit ka ng fallback
sa November revision lamang kung pinayagan mo ito, at magtatala ka ng wire trace
na nagpapatunay kung aling revision ang ginamit.

Isipin ito na parang tawag sa telepono kung saan magbubukas ka sa pagtatanong, “Marunong ka ba ng bagong
diyalekto?” Kung iyon ang sagot nila, magpapatuloy ka. Kung sasabihin nilang, “Oo, pero ang mga bersiyong ito lang,”
pipili ka ng isa sa mga iyon at gagamitin pa rin ang bagong diyalekto. Kung nalilito sila o hindi sumasagot,
lilipat ka sa lumang diyalekto, pero kung pinapayagan ka lang. At kung sasabihin nilang, “Hindi ka pinapayagang tumawag sa numerong ito,”
hindi ka lilipat ng diyalekto. Hihingi ka muna ng pahintulot.
at kukuha ng pahintulot.

## Mga layunin sa pagkatuto

- Ihambing sa wire ang koneksiyong 2025-11-25 at ang koneksiyong 2026-07-28.
- Magsiyasat gamit ang `server/discover` at pangasiwaan ang bawat kinalabasang inilalarawan ng spec.
- Gumawa ng client na nangangailangan ng 2026-07-28 at hayagang pumapalya sa halip na mag-downgrade.
- Huwag isama ang mga error sa pahintulot sa lohika ng fallback.
- Iulat nang magkaiba ang hindi suportadong feature at ang pumalyang feature.
- Hanapin ang mga pagbabago sa migration para sa Python, TypeScript, C#, Java, at Rust, at
  suriin ang bawat isa gamit ang iisang pinagsasaluhang wire transcript.

## Mga kinakailangan

Kumpletuhin muna ang [mga stateless na request at tahasang handle](../17-stateless-core/README.md)
nang `server/discover`, mga per-request na `_meta`, at ang pinagsasaluhang
wire transcript na muling gagamitin ng lab na ito.

| Wika | Runtime | Naka-pin na SDK | Mga tagubilin |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusyon sa Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Solusyon sa TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Solusyon sa# C](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Solusyon sa Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Solusyon sa Java](solution/java/README.md) |

Offline ang lab. Lokal na proseso ang bawat peer, at hindi kailangan ang mga cloud resource o
credential. Ang Python ang pangunahing track, at ang mga naka-freeze na Python peer
sa [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) ay nagsisilbi sa lahat ng wika. Ginagamit ng mga solusyon sa TypeScript,
C#, Rust, at Java ang parehong mga peer sa pamamagitan ng kani-kanilang SDK at
nagtatala ng kani-kanilang trace. Walang awtomatikong fallback ang Java SDK 2.2.0, kaya tahasang pinipili ng
solusyon sa Java ang pag-downgrade. May migration card din ang bawat
[wika](#language-deltas). Tala bilang sanggunian lang ang Go.

## Mga pagbabago sa pagitan ng mga revision

Inaalis ng [changelog ng 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ang `initialize` handshake at mga session (SEP-2575, SEP-2567). Ang mga
row na ito ang mga pagbabagong makikita mo sa wire:

| | 2025-11-25 (bago) | 2026-07-28 (pagkatapos) |
| --- | --- | --- |
| Pagbubukas | `initialize`, saka `notifications/initialized` | Opsyonal na `server/discover` pagsisiyasat |
| Kung saan matatagpuan ang bersiyon | Sa handshake, isang beses bawat koneksiyon | Sa `_meta` sa bawat request |
| Pagkakakilanlan ng server | `serverInfo` sa `initialize` resulta | `io.modelcontextprotocol/serverInfo` sa resulta `_meta` |
| State | Isang session bawat koneksiyon (`Mcp-Session-Id` sa HTTP) | Wala; hiwalay ang bawat request ([siklo ng buhay](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Mga resulta | Mga payak na object ng resulta | Naglalaman ng `resultType`, gaya ng `"complete"` (SEP-2322); naglalaman din ang mga resulta ng listahan ng `ttlMs` at `cacheScope` (SEP-2549) |
| Hindi magkatugmang bersiyon | Pumipili ang server ng bersiyon sa tugon nito | `-32022` `UnsupportedProtocolVersionError` kasama ang `data.supported` ([paglalagay ng bersiyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Sa Python, maliit lang ang pagbabago sa server. `MCPServer` ang pumapalit sa `FastMCP`, at tinatanggap pa rin ng
parehong proseso ang handshake ng lumang client. Kaya iisang server ang lumikha ng mga trace na bago
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), na gumawa ng mga trace bago
at pagkatapos na makikita sa ibaba:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Dito nagtatago ang mga downgrade sa pagbabago ng client. Patuloy na gumagamit ng
2025-11-25 ang mga layer na binuo nang mano-mano sa SDK 2.3.0. `Client` nagsisiyasat bilang default:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Nasa [card para sa Python](cards/python.md) ang buong bago at pagkatapos, kasama ang talahanayan ng mode at ang mga nakuhang trace.
at ang mga nakuhang trace.

## Basahin ang wire: bago, pagkatapos, at fallback

Ito ang transcript ng lab na may mga anotasyon. Binubuo ito mula sa tatlong naka-commit na
trace sa [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Bawat `→` o `←`
linya ay isang JSON-RPC na mensahe na pinaikli, kasama ang `…` kung saan pinutol ang mga field.
`→` ay mula client papunta sa server at `←` ay mula server papunta sa client.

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

Nasa mga trace file rin ang mga `event` record gaya ng `probe` at `negotiated`.
. Mga tala ito ng client, hindi mga mensaheng dumaraan sa wire. `prove_revision()` hindi pinapansin
ng mga ito at mula lamang sa mga mensahe nito tinutukoy ang panahon.

> [!TIP]
> Para basahin ang transcript na ito. Ang transcript na sinusuri ng makina ay
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) nasa
> pangunahing aralin tungkol sa stateless. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> muling pinapatakbo ito gamit ang server ng alinmang wika, gaya ng ipinapakita sa
> [Suriin ang bawat wika gamit ang iisang transcript](#check-every-language-against-one-transcript).

## Pagpapasya kung kailan gagamit ng fallback

Ayon sa [mga panuntunan sa backward compatibility para sa stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
, ang client na sumusuporta sa parehong panahon ay **DAPAT** magsiyasat gamit ang `server/discover`
bago ang anumang iba pang request. Tinutukoy ng kinalabasan kung aling panahon ang gagamitin:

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

Hindi dapat iugnay ang fallback **HINDI DAPAT** sa iisang partikular na error code, dahil sinasagot ng mga legacy
server ang hindi kilalang pre-`initialize` request ng “mga error na itinatakda ng implementasyon
na karaniwang (o `-32601` o hindi talaga sumasagot” `-32602`) stdio
([mga kinalabasan ng stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Kinalabasan ng pagsisiyasat

| Pasya ng spec | SDK 2.3.0 ng lab na ito | Pagsubok `negotiate()` | a `mode="auto"` | Makabago. Pumili ng bersiyon mula sa |
| --- | --- | --- | --- | --- |
| (Makabago) `DiscoverResult` | Makabago `supportedVersions`. | b | na may magkaparehong bersiyon | `test_discover_success_runs_modern` |
| (Makabago. Gumamit ng nakalistang bersiyon; huwag mag-fallback.) `-32022` Muling sumusubok nang isang beses gamit ang bersiyong iyon | Muling sumusubok nang isang beses | , walang magkaparehong bersiyon | Makabago. Huwag mag-fallback. | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`Naglalabas ng error kung | mga makabagong bersiyon lang ang nakalista; kung hindi, nagfa-fallback | `NoMutualVersionError` | o `supported` Ipinapahiwatig ng mga kinikilalang makabagong error na makabago ang server | `test_no_mutual_version_never_falls_back` |
| `-32020` Nagfa-fallback `-32021` | c | `ModernPeerError` | , ibang error, o resultang hindi | `test_other_modern_errors_never_fall_back` |
| (Legacy. Mag-fallback.) `-32601`, `-32602`Nagfa-fallback lamang kung pinapayagan `DiscoverResult` | Nagfa-fallback | d | Walang tugon bago lumampas ang timeout | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (Legacy. Mag-fallback.) Nagfa-fallback lamang kung pinapayagan; maaaring itakda ang timeout | Nagfa-fallback pagkaraan ng 10 segundo | Error sa pahintulot | , isang code na itinatakda ng implementasyon at ginagamit ng lab na ito | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Sa literal na pagbasa, “anumang iba pang error,” kaya legacy (`-32010`; hindi kailanman nagfa-fallback) | Nagfa-fallback | `PermissionDeniedError`Kinuha ang column ng SDK mula sa | sa | `test_permission_error_on_the_probe_never_falls_back` |

L52-114 `negotiate_auto` . Muling sumusubok ang SDK kapag may magkaparehong
`mcp/client/_probe.py` (L72-77)at nagpapadala ng `-32022` (sa bawat iba pang error ng JSON-RPC)
L80-81 `initialize` . Ang timeout ng pagsisiyasat nito ay (L68)Sadyang lumilihis nang isang beses sa literal na pananalita ng spec ang row para sa pahintulot ng
lab na ito. Sinasabi ng pahina ng `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` paglalagay ng bersiyon).

na anumang bagay maliban sa kinikilalang makabagong error ay “nagtutukoy ng legacy
server.” Itinuturing ng lab na hindi patunay sa alinmang panig ang error sa pahintulot at
[humihinto ito. Laging bukas ang ganitong opsiyon sa client: pumapalya rin dito ang client na pang-makabago lang](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
at hindi naaayos ng pagpapadala ng
nang walang pahintulot ang problema sa
pahintulot.
Mga kinalabasan sa Streamable HTTP `initialize` Sa HTTP,
MAAARING

### subukan muna ng client na sumusuporta sa parehong panahon ang makabagong request. Sa

, **DAPAT** suriin nito ang body: ang kinikilalang makabagong error
`400 Bad Request`ay nangangahulugang ulitin o itama ang request, at nangangahulugang mag-fallback ang walang laman o hindi kilalang body **Streamable HTTP** Tugon
Lab na ito
Pagsubok
([400 na walang laman ang body](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Kandidatong legacy. Nagfa-fallback lamang kung pinapayagan. | 401 o 403 | , kahit pinapayagan ang legacy |
| --- | --- | --- |
| 5xx, 405, 3xx, o timeout | . Hindi patunay ng panahon ang pagkawala ng serbisyo. | `test_http_empty_400_falls_back_only_when_allowed` |
| Saklaw ito ng code ng patakaran; walang naka-freeze na peer | `PermissionDeniedError`Tumutukoy ang panuntunan sa HTTP sa mga | `test_http_401_and_403_never_trigger_downgrade` |
| body. Ang | `PeerUnavailableError`o | ay nagmumula sa |

awtorisasyon `400` , hindi sa paglalagay ng bersiyon, kaya hindi ito binabasa ng lab bilang tanda ng panahon. Pareho ang pasya ng `401` patakaran sa pagsisiyasat ng TypeScript SDK. Hindi ganoon ang `403` ng SDK 2.3.0: sa HTTP, nagiging error ng JSON-RPC ang
[payak na 401 at nagda-downgrade ang client.](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
Itinatala ng
ang gawi na iyon para `mode="auto"` makita mo kung bakit binabalutan ito ng lab.
Itinatago ng downgrade na dulot ng nawawalang token ang totoong problema. Kumokonekta ang client gamit ang 2025-11-25, saka pumapalya kalaunan o gumagana nang mas kaunti ang mga feature nito, at
`test_sdk_auto_mode_downgrades_on_a_bare_401` walang tumitingin sa mga credential. Maglabas ng error sa pahintulot bago isaalang-alang
ang panahon.

> [!IMPORTANT]
> Ipalabas ang tahimik na downgrade bilang error
> Sinasabi ng compatibility matrix ng spec na pumapalya ang client na pang-makabago lang kapag legacy ang server, at
> DAPAT
> magsiyasat muna ang client para tiyak na pumalya ito at “magpakita sa user ng error na may malinaw na dapat gawin”

## paglalagay ng bersiyon

Ipinapatupad ito ng lab nang dalawang beses:
Sa oras ng pagkonekta **naglalabas ng error** kapag ipinahiwatig ng pagsisiyasat na legacy ang peer.
Mula sa trace
([naglalabas ng error](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
maliban kung ipinapakita ng wire ang matagumpay na

1. **at dala ng bawat kasunod na.** `negotiate(allow_legacy=False)` request ang
   `DowngradeRefusedError` nasa
2. **. Gamitin ito bilang pananggalang sa CI..** `require_modern(records)` Saklaw nito ang pareho. `SilentDowngradeError`
   ipinapakita `server/discover` kung bakit mahalaga ang ikalawang pananggalang:
   walang ipinadadalang pagsisiyasat ang `2026-07-28` kaya pinapatakbo ng lumang peer ang `_meta`bago tanggihan ng SDK ang tugon. Ipinapakita ng trace

`test_client_requiring_modern_fails_loudly_on_old_peer` na naisagawa ang tawag, at
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ito.
Hindi ibig sabihin ng hindi suportado ay pumalya `Client(mode="2026-07-28")` Kapag hindi inaanunsiyo ng peer ang isang kakayahan o hindi naglilista ng tool, ang lab na ito ay nagpapakita ng
kapag hindi inaanunsiyo ng peer ang isang kakayahan o hindi naglilista ng tool, ang lab na ito ay nagpapakita ng `tools/call` kapag hindi inaanunsiyo ng peer ang isang kakayahan o hindi naglilista ng tool, ang lab na ito ay nagpapakita ng
kapag hindi inaanunsiyo ng peer ang isang kakayahan o hindi naglilista ng tool, ang lab na ito ay nagpapakita ng `require_modern` kapag hindi inaanunsiyo ng peer ang isang kakayahan o hindi naglilista ng tool, ang lab na ito ay nagpapakita ng

## Hindi suportado ay hindi nangangahulugang pumalya

Kapag hindi inaanunsiyo ng peer ang isang kakayahan o hindi naglilista ng tool, ang lab
nag-uulat `unsupported` at walang ipinapadala. Ang `failed` resultang
naipadala ang kahilingan at may pumalya: isang JSON-RPC error, `isError`, o resultang
lumalabag sa `outputSchema`ng tool. Magkaiba ang kailangang gawin upang ayusin ang dalawang ito. Ang hindi suportado
ay nangangahulugang dapat kang pumili ng ibang paraan. Ang pumalya ay nangangahulugang kailangan mong magsiyasat.

Ang [pagtutukoy ng tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
ay nagsasaad na ang mga server **AY DAPAT** magbalik ng mga nakaayos na resulta na sumusunod sa output
schema, at ang mga client **AY DAPAT** mag-validate ng mga ito. Nagva-validate ang SDK 2.3.0 sa
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) at naglalabas ng “Invalid structured content returned by tool” (L1154). Iniuulat ito ng
lab bilang `failed`, sa parehong panahon.

| Kaso | Kinalabasan | Pagsubok |
| --- | --- | --- |
| `structuredContent` tumutugma `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` hindi tumutugma `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Legacy peer na walang kakayahang resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Mga pagkakaiba sa mga wika

May SDK na nagpapanatili sa 2025-11-25 bilang default sa isang lugar, kaya maaaring hindi ka mailipat sa bagong revision sa simpleng pag-upgrade lang.
Ipinapakita ng talahanayang ito kung ano ang dapat baguhin. Nasa bawat card ang mga detalye at linya ng source.
Nasa bawat card ang mga detalye at linya ng source.

| Wika | Bago (estilong 2025-11-25) | Pagkatapos (2026-07-28) | Bitag sa pag-downgrade | Source | Card |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` kasama ang `mode="auto"` o `mode="2026-07-28"` | Sa HTTP, `mode="auto"` nagda-downgrade kapag simpleng 401 lang ang natanggap; walang probe na ipinapadala kapag naka-pin | [Paglipat sa v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, at core 2.4.0 kasama ang `@modelcontextprotocol/node` 2.1.2; `serveStdio()` o `createMcpHandler()` kasama ang `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Default na `connect()` handshake pa rin ng 2025 | [Suporta para sa 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` nanatili sa mas naunang revision | `ProtocolVersion = "2026-07-28"` sa mga opsyon ng server at client; `WithHttpTransport(o => o.Stateless = true)` | Bumabalik sa naunang bersyon ang client na walang pin makalipas ang 5 segundo `DiscoverProbeTimeout`, na maaaring hindi mapansin sa malamig na pagsisimula | [release ng v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` at `.client`, kabilang ang legacy na stateless server | `io.modelcontextprotocol.modern.server.McpServer` at `.modern.client.McpClient`; nananatiling legacy ang Spring AI `protocol=MODERN` | Hindi 2026-07-28 ang legacy stateless; legacy pa rin ang Spring AI kapag walang setting | [release ng v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` kasama ang `ClientLifecycleMode::Discover` o `Auto`; `with_legacy_session_mode(false)` | `serve()` ay tumatakbo pa rin `initialize` | [release ng rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Hindi kabilang sa kurso ang Go at Ruby. Sinasaklaw ng
[mga tala ng sanggunian para sa Go at Ruby](cards/reference-go-ruby.md) ang
`StreamableHTTPOptions.Stateless` subscription bus ng Ruby 1.13.0.

> [!NOTE]
> Hango ang mga hilera ng pagkakaiba sa mga tala ng tagged release at source ng bawat SDK. Ang
> iisang transcript sa ibaba ay pinatakbo sa bawat wika noong 2026-12-04. Isinasaad ng bawat card
> kung alin sa iba pa nitong mga snippet ang pinatakbo ng may-akda nito.

### Suriin ang bawat wika gamit ang iisang transcript

Pinapatakbo muli ng stateless core server ng bawat wika ang parehong siyam-na-hakbang na
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) gamit ang
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Patakbuhin ang bawat isa mula sa
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Wika | Folder | Build | Pagsubok sa transcript | Patakbuhin dito |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Oo: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` pagkatapos ay `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Oo, gamit ang workaround para sa stdio (tingnan sa ibaba) |
| C# | `dotnet` | `dotnet restore` pagkatapos ay `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Oo: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Oo: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Oo: `Ran 1 test`, `OK` |

Gumagamit ng mga Windows path ang mga command. Sa macOS o Linux, gumamit ng mga forward slash.
Pinapatakbo ng sample CI ang parehong transcript para sa lahat ng limang wika.

May nakita ang transcript na isang paglihis sa SDK. Ang `serveStdio`
SDK ng TypeScript 2.4.0 ay
hindi na nagsusuri sa bersyon ng protocol pagkatapos ng unang modernong kahilingan, kaya nakarating sa server ang hindi suportadong bersyon sa halip na magbalik ng `-32022`. Ang
solusyon para sa TypeScript ay nagdaragdag ng may label na pagsusuri sa bawat kahilingan. Ipinapaliwanag ito ng
[card para sa TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

Inililista ng [matrix ng mga kakayahan](capability-matrix.md) para sa bawat feature at
wika ang pagsubok na nagpapatunay rito, ang mga kasong inaasahang
hindi suportado, at ang dahilan kung bakit UNVERIFIED ang isang cell.

Ipinapakita ng opsyonal na [may-petsang obserbasyon mula sa remote](remote-observations/README.md) kung
bakit mahalaga ang pagkakaibang ito: noong Disyembre 5, tinanggihan ng Microsoft Learn ang modernong discovery, samantalang nakipag-ugnayan ang hiwalay na piniling legacy connection gamit ang 2025-06-18.
Hindi binabago ng mga capture ang target na Hulyo ng kurso. Nananatiling offline ang karaniwang lab.
Nananatiling offline ang karaniwang lab.

## Magkaibang tanong ang sinasagot ng mga tier at tool

- **Mga tier ng SDK.** Sa [listahan ng SDK](https://modelcontextprotocol.io/docs/sdk),
  Tier 1 ang Rust at Ruby, at Tier 2 ang Java. Hindi nangangako ang tier ng
  suporta sa extension: sinasabi sa pahina ng [mga tier ng SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  na “hindi kinakailangan ang mga extension gaya ng Tasks para sa anumang tier.”
- **Tatlong pagsusuri, tatlong tanong.** Sinasagot ng pag-restore ng package ang “Nalulutas ba ang mga naka-pin na
  bersyon?” Sinasagot ng matagumpay na [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  ang “Sumagot ba ang server na ito sa client na ito?” Sinasagot ng pumapasang
  [pagsunod sa upstream](https://github.com/modelcontextprotocol/conformance)
  na sitwasyon ang “Kumikilos ba ang server gaya ng inaasahan sa sitwasyong iyon?”
  Inilathala ang Conformance v0.1.16 noong 2026-03-27, bago ang revision na 2026-07-28,
  kaya tiyaking saklaw ng isang sitwasyon ang revision na target mo. Wala sa tatlong ito ang
  nagsasabi kung aling revision ang ginamit ng isang partikular na koneksyon. Ang trace
  ang nagsasabi nito.

## Patakbuhin ang lab

Mula sa [`solution/python`](solution/python/README.md), i-install ang naka-pin na SDK
at subukan muna ang isang modernong peer, saka ang isang legacy:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Inaasahang output:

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

Sadyang lalabas ang ikalawang command na may code 1. Inililista ng
[solusyon para sa Python](solution/python/README.md) ang iba pang peer: isang hindi sumasagot, isang basura ang ibinabalik, at isa na tumatanggi dahil sa error sa pahintulot.
isang hindi sumasagot, isang basura ang ibinabalik, at isa na tumatanggi dahil sa error sa pahintulot.

## Beripikahin

Mula sa `solution/python`, patakbuhin ang:

```powershell
python -W error -m unittest -v test_migration
```

Asahan ang `Ran 25 tests` at `OK`. Hindi nangangailangan ng network ang suite, at ang mga test na naghihintay sa hindi sumasagot na peer ay pumapasa matapos ang timeout na 0.5 segundo sa halip na maghintay nang walang ginagawa. Sinusuri rin nito na:
Sinusuri rin nito na:
Sinusuri rin nito na:

- Pinatutunayan ng mga naka-commit na trace na before, after, at fallback ang 2025-11-25,
  2026-07-28, at isang sinadyang fallback; tumutugma rin sa mga ito ang bagong capture
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- Tinatanggihan ng SDK 2.3.0 ang `x-mcp-header` annotation sa isang `float` parameter kapag
  nirerehistro mo ang tool (`test_x_mcp_header_is_validated_at_registration`).
  Pinahihintulutan ng [pagtutukoy ng tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  ang annotation sa mga parameter na integer, string, at boolean lamang.

Itinatala ng README ng [solusyon para sa Python](solution/python/README.md#verify) kung ano ang pinatutunayan ng lahat ng 25
pagsubok.

## Pinagmulan ng mga source

- Pagtutukoy 2026-07-28:
  [pabalik na compatibility ng stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [pabalik na compatibility ng Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [pagbersyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [siklo ng buhay](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  at ang [talaan ng mga pagbabago](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, at
  `src/mcp/server/mcpserver/tools/base.py`. Inilalarawan sa
  [mga tala ng release ng v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  ang pagpapatunay sa oras ng pagpaparehistro `x-mcp-header` pagpapatunay (#3620).
- Nakatalang sa bawat#ang mga source ng TypeScript, C, Java, Rust, Go, at Ruby
  [card](#language-deltas).
- Gumagamit lamang ng standard library ang mga nakapirming peer sa `solution/python` para sa kanilang mga byte sa wire
  , kaya hindi mababago ng pag-upgrade ng SDK ang ipinapadala ng mga ito.

Bumalik sa [landas ng pagkatuto ng module](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
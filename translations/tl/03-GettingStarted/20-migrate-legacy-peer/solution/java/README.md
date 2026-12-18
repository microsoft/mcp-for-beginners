# Pagsasanay sa lumang peer sa Java

> Tinutukoy ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ito ang bersyon sa Java ng pagsasanay ng aralin tungkol sa lumang peer//makabagong peer. Ikokonekta mo
ang opisyal na
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
sa parehong nakapirming peer na ginagamit ng [solusyon sa Python](../python/README.md) ,
pagkatapos ay patutunayan mula sa wire kung aling rebisyon ng protocol ang ginamit. Mga pangunahing feature
lamang ang saklaw nito. Walang mga pagsasanay sa extension para sa Java.

Walang awtomatikong fallback ang Java SDK 2.2.0. Ang makabagong client nito
(`io.modelcontextprotocol.modern.client`) ay nagsasalita lamang ng 2026-07-28 at hindi kailanman
nagpapadala `initialize`. Ang legacy client nito (`io.modelcontextprotocol.client`)
ay nagsasalita ng mga rebisyon noong 2025 at palaging nagsisimula sa `initialize`. Wala sa dalawa ang
lumilipat sa isa pa. Kaya ginagawang tahasan ng solusyong ito ang downgrade bilang
opsyonal na pagpili, at ipinapakita ng mga pagsubok na ang client na nangangailangan ng 2026-07-28
ay hayagang nabibigo sa lumang peer sa halip na tahimik na gamitin ang 2025-11-25.

Basahin muna ang [aralin](../../README.md) at ang
[card ng paglipat sa Java](../../cards/java.md) . Ipinapaliwanag ng mga ito ang mga tuntuning sinusuri ng
suite na ito.

## Mga Kinakailangan

- Temurin JDK 25 (sinuri gamit ang 25.0.5.1+2) at Maven 3.9.x (sinuri gamit ang
  3.9.11).
- Python 3.10 o mas bago sa iyong `PATH` bilang `python`. Ang mga peer ay gumagamit lamang ng
  karaniwang library ng Python, kaya wala kang kailangang i-install para sa mga ito. Kung iba ang pangalan ng iyong
  interpreter, itakda ang variable ng `PYTHON` environment, halimbawa
  halimbawa `$env:PYTHON = "python3"`.

Itinatakda ng proyekto ang `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 para sa mga log, at JUnit 6.1.3.

## Patakbuhin ang mga pagsubok

Mula sa folder na ito:

```powershell
mvn -B -ntp verify
```

Asahan ang `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` at
`BUILD SUCCESS` sa loob ng humigit-kumulang 20 segundo. Sinisimulan ng bawat pagsubok ang sarili nitong proseso ng peer
at itinitigil ito kapag nagtatapos ang pagsubok. Para magpatakbo ng isang klase, idagdag ang
`-Dtest=SilentDowngradeTest`.

Sadyang nagpi-print din ang pagpapatakbo ng ilang linya ng log ng SDK. Inaasahan ang mga ito:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: sumagot ang isang legacy peer sa probe gamit ang `{}`.
- `Ignoring a malformed message from the server` at
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  ang sirang peer, gaya ng nakita ng makabago at pagkatapos ay legacy na transport.
- `Tool call result validation failed`: tinatanggihan ng legacy client ang
  `--bad-output`.
- `MCP server process failed with code 1`: iniuulat ng Windows ang exit code na ito
  kapag itinitigil ng legacy client ang isang peer.

## Paano gumagana ang suite

Walang MCP server na kasama sa suite. Sinisimulan ng mga pagsubok ang mga peer na Python
mula sa `../python` gamit ang `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Paglalarawan |
| --- | --- |
| `auth_error_peer.py` | Mahigpit na stdio server na 2026-07-28. `get_forecast` nangangailangan ng `WEATHER_TOKEN=let-me-in`, o ibinabalik nito ang `-32010`. Sumasagot ito `initialize` gamit ang `-32022`. Kapag may token, ito ang makabagong peer. |
| `legacy_peer.py` | Nakapirming stdio server na 2025-11-25. `--discover-error` pinipili kung paano ito sasagot `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, o mananahimik. |
| `broken_peer.py` | Patay na peer na nananahimik o nagsusulat ng sirang data. |
| `http_peer.py` | Nakapirming Streamable HTTP server na 2025-11-25 na sumasagot `server/discover` ng 400, 401, o 403. |
<!-- markdownlint-enable MD013 -->

Ginagawa ng mga klase sa `src/main/java/com/microsoft/mcp/sample/migration` ang gawain ng
laboratoryo:

- `Negotiator` ang patakaran sa koneksyon. Nagpo-probe ito gamit ang `server/discover`
  sa pamamagitan ng makabagong client at inaalam ang panahon mula sa tugon. Lumilipat ito
  sa legacy client lamang kapag `Options.allowLegacy()` ay true.
  `Options.strict()` hindi kailanman gumagamit ng fallback.
- `RecordingTransport` at `RecordingLegacyTransport` binabalot ang sariling
  transport ng SDK at itinatala ang bawat mensaheng JSON-RPC sa iisang `WireTrace`.
- `RevisionProof.prove()` tinutukoy mula sa trace lamang kung aling rebisyon ang ginamit.
  `requireModern()` nagbibigay ng error `SilentDowngrade` maliban kung ipinapakita ng trace ang isang
  matagumpay na `server/discover` at dala ng bawat kasunod na kahilingan ang `2026-07-28`
  sa `_meta`. Gamitin ito bilang pananggalang sa CI.
- `Exercise.tryTool()` at `tryResources()` nagbabalik ng `Outcome`:
  `unsupported` kapag hindi inaanunsyo ng peer ang kakayahan o naglilista ng tool
  (walang ipinapadala), `failed` kapag may ipinadalang kahilingan at pumalya ito, o `ok`.
- `NegotiationException` ay may isang subclass para sa bawat kinalabasan ng patakaran:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, at `SilentDowngrade`. Sinusuri ng mga pagsubok ang uri, hindi lamang
  na may pumalyang kung ano man.

### Paano itinatala ang wire

Tumatanggap ang dalawang SDK client ng transport na binubuo at ipinapasa mo. Ang makabago
`McpClientTransport` ay may iisang method, `exchange()`, kaya `RecordingTransport`
itinatala ang bawat kahilingan bago ito ipasa sa totoong transport, at
itinatala ang bawat mensaheng bumabalik. `RecordingLegacyTransport` gayundin ang
para sa legacy `sendMessage()` at `connect()` na mga method.

Dumadaan sa wrapper ang bawat mensaheng ipinadadala ng client, kaya kumpleto ang listahan ng mga ipinadalang
method. Kapag pinatutunayan ng pagsubok na eksaktong ipinadala ng client ang
`server/discover`, `tools/list`, at `tools/call`, pinatutunayan nitong walang
`initialize` naipadala. Hindi kailangang makipagtulungan ang peer.

## Ano ang pinatutunayan ng bawat pagsubok

Ipinapakita ang mga pangalan ng pagsubok bilang `Class.method`. Sumasalamin ang bawat klase sa klase sa Python
sa [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) na nagtatapos ang pangalan nito sa
`Tests` sa halip na `Test`. Halimbawa, `StdioCompatibilityTest` ay sumasalamin sa
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Pagsubok | Ano ang pinatutunayan nito | Tuntunin |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Laban sa makabagong peer, nakikipagnegosasyon ang isang mahigpit na client sa `2026-07-28`. Eksaktong ipinapadala ng client ang `server/discover`, `tools/list`, `tools/call`, kaya walang `initialize`. `structuredContent` na tumutugma sa `outputSchema`, at `requireModern()` nagtagumpay. | Isang client na sumusuporta sa dalawang panahon "**DAPAT** mag-probe gamit ang `server/discover` bago magpadala ng anumang ibang kahilingan" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Isang `-32022` na naglilista ng `2026-07-28` ay nagiging sanhi upang muling subukan ng SDK `server/discover` nang isang beses. Makabago ang resulta, walang fallback, kahit pinapayagan ang legacy. Gumagamit ng stub transport. | "Dapat **pumili ang client** ng bersyong sinusuportahan ng magkabilang panig mula sa `supported` listahan at muling subukan ang kahilingan" ([paglalagay ng bersyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Ang isang `-32022` na naglilista lamang ng `2099-01-01` ay nagdudulot ng error `NoMutualVersion`, kahit pinapayagan ang legacy. Gumagamit ng stub. | Paglalagay ng bersyon: "o magpakita ng error sa user kung walang katugmang bersyon"; stdio: "Huwag **mag-** fallback sa `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` at `-32021` magbigay ng error `ModernPeer`. Gumagamit ng stub. | "isang kinikilalang makabagong error ng JSON-RPC ... ang tumutukoy sa isang makabagong server" ([paglalagay ng bersyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, at `{}` lahat ay nagfa-fallback sa `initialize` sa `2025-11-25` kapag pinapayagan ang legacy. Ang trace ay `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, at `requireModern()` tinatanggihan ito bilang `legacy`. | "Ang fallback **AY HINDI DAPAT** nakabatay sa iisang partikular na error code" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Kapag walang tugon sa loob ng 1 segundong timeout ng probe, nagfa-fallback ito kung pinapayagan. Nagbibigay ng error ang mahigpit na client `DowngradeRefused` ("walang tugon sa server/sa loob ng 1s ng pagtuklas") sa halip. | "hindi tumutugon sa loob ng makatwirang timeout: legacy ang server" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Nagbibigay ng error ang tahimik o sirang peer `PeerUnavailable` sa loob ng 7 segundo, kahit pagkatapos ng fallback. Nananatiling `unproven`. | Gawi: limitahan ang bawat paghihintay |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Isang mahigpit na client laban sa `legacy_peer` (`-32601` at `-32000`) ay nagbibigay ng error `DowngradeRefused` na may mensaheng "nabigo ang pagtuklas ng server/gamit ang -32601 (Hindi nahanap ang method). Maaaring server na 2025-11-25 ang peer, ngunit nangangailangan ang client na ito ng 2026-07-28 at hindi ito magfa-fallback sa initialize." Tanging `server/discover` ang naipadala. | Makabagong client laban sa legacy server: "Sa stdio, DAPAT **magpadala ang mga client** ng `server/discover` muna para tiyak na mabigo; pagkatapos ay nagpapakita ang client sa user ng error na may magagamit na hakbang" ([paglalagay ng bersyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Nagpapadala ang payak na makabagong client, na walang probe, ng `tools/call` sa `legacy_peer`. Pinapatakbo ito ng peer alinsunod sa mga tuntunin ng 2025, at ibinabalik ng SDK ang forecast nang walang error. Tanging `requireModern()` ang nakakapansin: "ipinapakita ng trace na hindi napatunayan: nasagot ang mga kahilingan, ngunit walang matagumpay na handshake o pagtuklas". | "inirerekomenda pa rin ang pagpo-probe **BILANG INIREREKOMENDA**: maaaring magproseso ang ilang legacy server ... ng paraang hindi matiyak ang panahon (gaya ng `tools/call`) sa ilalim ng legacy semantics" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Ipinapadala ng legacy client ng SDK ang `initialize` at `notifications/initialized` at nakatatanggap ito ng `2025-11-25`. Makukuha mo lamang ang 2025 kung pipiliin mo ang package na iyon. `requireModern()` tinatanggihan pa rin ang trace bilang `legacy`. | Gawi: gawing hayagang pagpili ang downgrade |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Pinatutunayan ng trace kung saan parehong `server/discover` at `initialize` nagtagumpay ang `conflict`, at `requireModern()` tinatanggihan ito. | Gawi: tagasuri ng trace ng laboratoryo |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` sa probe (`--guard-discover`) ay nagbibigay ng error `PermissionDenied`, kahit pinapayagan ang legacy. | Sinasadyang paglihis ng laboratoryo sa eksaktong pananalita ng espesipikasyon; tingnan ang [Magpasya kung kailan magfa-fallback](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Kung wala ang token, nananatiling makabago ang panahon at `get_forecast` ay `failed` na may "error sa JSON-RPC -32010: Tinanggihan ang pahintulot: itakda ang WEATHER_TOKEN". `requireModern()` ay nagtatagumpay pa rin. | Gawi: ayusin ang mga kredensyal, huwag kailanman mag-downgrade |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Nagbibigay ng error ang HTTP 401 at 403 sa probe `PermissionDenied`, at tanging `server/discover` ang naipadala. Pinananatili ng `McpHttpStatusException` ng SDK ang `WWW-Authenticate` hamon (`resource_metadata=` o `insufficient_scope`). | Gawi: nagmumula ang 401 at 403 sa [awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), hindi sa paglalagay ng bersyon |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Ang walang-lamang 400 ay nagiging sanhi upang mag-throw ang mahigpit na client `DowngradeRefused`. Kapag pinapayagan ang legacy, nagfa-fallback ang legacy HTTP client sa parehong URL, at `get_forecast` gumagana ito kahit walang anumang credential. Kaya kailangang piliing paganahin ang fallback. | "Sa `400 Bad Request`, dapat suriin ng client ang response body bago mag-fallback"; "Kung walang laman ang body o hindi ito kinikilalang modernong JSON-RPC error, mag-fallback sa **DAPAT** ang response body bago mag-fallback"; "Kung walang laman ang body o hindi ito kinikilalang modernong JSON-RPC error, mag-fallback sa `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Wasto `structuredContent` ang `ok` sa parehong panahon. | "Dapat ang mga server **DAPAT** magbigay ng mga structured na resulta na sumusunod sa iskema na ito" ([mga tool](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Sa `--bad-output`, ibinabalik ng modernong client ang maling content nang hindi sinusuri, kaya `Exercise` sinusuri ito ng `failed` ("Invalid structured content: ..."). Ang legacy client mismo ang tumatanggi rito ("Tool call result validation failed"). Nasa wire ang maling content, kaya naisagawa talaga ang tool. | "Dapat ang mga client **DAPAT** suriin ang mga structured na resulta ayon sa iskema na ito" (mga tool) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Sa parehong panahon, `resources` at ang `get_alerts` tool ay `unsupported`. Pagkatapos kumonekta, ang tanging ipinadalang request ay `tools/list`; hindi ipinapadala ang `resources/list` ni ang `tools/call` . | Praktikal na aral: magkaiba ang kailangang ayusin sa hindi suportado at sa pumalya; tingnan ang [Ang hindi suportado ay hindi nangangahulugang pumalya](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Sumasang-ayon ang Java trace guard sa Python sa mga transcript sa `../python/traces`: `before` ay `legacy` nasa `2025-11-25`, `after` pumapasa `requireModern()` nang walang `initialize`, at `fallback` ay `legacy` pagkatapos ng `-32601` tugon sa probe. | Praktikal na aral: suriin ang bawat wika gamit ang iisang transcript |
<!-- markdownlint-enable MD013 -->

## Naobserbahang gawi ng SDK

Nakuha ang mga ito mula sa mga test run noong 2026-12-05 gamit ang Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, at Python 3.13.14 sa Windows.

- **Walang awtomatikong fallback.** Hindi kailanman ipinapadala ng modernong client ang `initialize`, at
  hindi mo mababago ang listahan ng bersyon nito: ang `protocolVersions()` builder method
  ay package-private (`McpClient.java` L165), at ang default ng listahan ay
  `[2026-07-28]` (L91). Palaging ipinapadala ng legacy client ang `initialize`. Para
  suportahan ang parehong panahon, ang code mo ang pumipili ng client, gaya ng ginagawa rin ng `Negotiator` .
- **Walang awtomatikong probe.** Tinatawag ng modernong client ang `server/discover` lamang kapag
  tinawag mo ang `discover()`. Kung wala ito, maaaring magtagumpay nang
  hindi napapansin, gaya ng ipinapakita ng `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Ang kawalan ng `resultType` ay itinuturing na `complete`.** Walang
  `resultType`sa tugon noong 2025, at tinatanggap ito ng modernong client. Inilalarawan ng
  [README ng aralin 18 para sa Java](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  ang kaparehong kakulangan.
- **Ang `{}` tugon ay nade-decode bilang `DiscoverResult`.** Pinupunan ng SDK ang mga default
  at nagla-log ng babala. `Negotiator` sinusuri ang hilaw na tugon kung may
  `supportedVersions`, kaya `{}` itinuturing itong legacy.
- **Hindi sinusuri ng modernong client ang `outputSchema`.** `Exercise` sinusuri ng
  `structuredContent` gamit ang sariling `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Sinusuri ng legacy client ang `outputSchema`** kapag pinagana mo ang
  `enableCallToolSchemaCaching(true)`. Pagkatapos, nagtatapon ito ng
  `IllegalArgumentException` ("Tool call result validation failed"). Kapag naka-on ang
  caching, ipinapadala rin nito ang `tools/list` sa loob ng `initialize()`, kaya
  nagtatapos ang fallback trace sa `tools/list`.
- **`-32022` ay muling sinusubukan nang isang beses** gamit ang unang bersyon sa mga bersyon ng client na
  ang `supported` listahan ay naglalaman nito. Kung hindi, nagtatapon ng error ang client
  `McpException`. `-32021` dumarating bilang `McpMissingClientCapabilityException`,
  isang subclass ng `McpException`.
- **Nananatili ang mga detalye ng mga HTTP error.** `McpHttpStatusException` ay may
  `statusCode()`, `headers()`, at `body()`, kaya mababasa mo ang
  `WWW-Authenticate` hamon at masisimulan ang daloy ng pagpapatotoo.
- **Itinatapon ng modernong stdio transport ang mga linyang hindi JSON-RPC**, kaya ang isang
  peer na nagpapadala ng basura ay nagmumukhang tahimik: nagtatapos ang probe sa
  `McpTimeoutException`.
- **Nire-restart ng fallback sa stdio ang peer.** Hindi iisa ang
  transport ng dalawang client, kaya nagsisimula ng bagong proseso ang legacy client. Sa HTTP, muli nitong
  ginagamit ang URL.

## Inaasahang hindi suportado

Ito ang mga kakayahang hindi iniaalok ng Java SDK 2.2.0. Itinuturing ng mga test ang mga ito bilang
inaasahan, hindi mga pagkabigo:

- **Awtomatikong mode para sa dalawang panahon.** Ang `mode="auto"` ng Python at ang
  `versionNegotiation: { mode: 'auto' }` ng TypeScript ay walang katumbas sa Java; nasa
  ang ebidensiya sa [Naobserbahang gawi ng SDK](#observed-sdk-behavior). Kaya
  ang `test_sdk_auto_mode_downgrades_on_a_bare_401` ng Python ay walang katumbas na
  katapat sa Java: walang awtomatikong mode para mag-downgrade.
- **Pagpili ng bersyon ng protocol sa modernong client.**
- **Pagpapatunay ng output schema sa modernong client.** `Exercise` ang gumagawa nito.
- **Pagtanggi sa kawalan ng `resultType`.** Hindi ipinapakita ng na-decode na resulta
  kung wala ang field, kaya ang trace guard lang ang makapagsusuri nito.
- **Mga extension, kabilang ang Tasks.** Tingnan ang
  [card](../../cards/java.md#tier-and-extensions).

## Ang opisyal na SDK, hindi ang LangChain4j

Ginagamit ng suite na ito ang `io.modelcontextprotocol.sdk:mcp`, ang opisyal na Java SDK sa
ang [listahan ng SDK](https://modelcontextprotocol.io/docs/sdk). Hindi
opisyal na MCP SDK ang LangChain4j, at hindi ipinakikita ng sample ng LangChain4j ang pagsunod sa pamantayan noong 2026-07-28
Nakabatay ang Spring AI 2.1.0 sa opisyal na SDK, ngunit nananatili ito sa
legacy protocol maliban kung itatakda mo ang `protocol: MODERN`; tingnan ang
[card](../../cards/java.md#choose-the-library).

## HINDI NAPATUNAYAN

- **Sample na CI.** Nakatala ang folder sa `.github/samples.json`, at
  `python .github/scripts/samples_ci.py --run` matagumpay na naipasa sa lokal na pagsubok ang (19 na test).
  Hindi pa ito napapatakbo sa GitHub Actions. Kailangan ng Maven job ng Python sa
  runner para simulan ang mga peer.
- **macOS at Linux.** Windows lang ang nasubukan. Hindi nakadepende sa OS ang mga peer at timeout,
  ngunit maaaring magkaiba ang mga linya sa log.
- **Spring AI `protocol: MODERN`.** Direktang ginagamit ng suite ang SDK.
- **`-32022`, `-32020`, at `-32021` mula sa isang tunay na peer.** Walang naka-freeze na peer na nagpapadala ng
  mga ito, kaya gumagamit ang mga test na ito ng stub transport.
- **HTTP 5xx, 405, 3xx, at mga HTTP timeout.** `Negotiator` itinuturing ang mga ito bilang isang
  pagkawala ng serbisyo (`PeerUnavailable`), ngunit walang naka-freeze na peer na nagpapadala ng mga ito, kaya walang test na
  sumasaklaw sa mga ito.
- **Ang linyang basura sa trace.** Itinatapon ito ng modernong stdio transport
  bago `RecordingTransport` ito makita, kaya hindi ito maipapakita ng trace.
- **`modern_peer.py`.** Kailangan nito ang Python SDK. Ginagamit ng suite na ito ang
  standard library `auth_error_peer.py` kasama ang token bilang modernong peer, kaya
  wala kang kailangang i-install para sa Python.
- **Iba pang pagsusuri ng Python.** `RegistrationTests` sinusuri ang
  `x-mcp-header` pagpaparehistro ng isang Python server, at
  `test_fresh_captures_match_the_committed_traces` muling nire-record ang mga transcript
  gamit ang Python SDK. Client-only ang suite na ito at wala rito ang alinman sa mga iyon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
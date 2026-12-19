# Ilipat sa C ang kapantay na peer mula Nobyembre gamit ang# SDK

> Itinatampok sa araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Patakbuhin ang parehong naka-freeze na luma at bagong MCP peer gaya ng sa
[solusyon sa Python](../python/README.md) gamit ang opisyal na C# SDK,
`ModelContextProtocol` 2.4.1, at patunayan mula sa wire kung aling rebisyon ang tumakbo. Basahin muna
ang [pangkalahatang-ideya ng aralin](../../README.md) at ang [C# card](../../cards/csharp.md)
muna.

Sinasagot ng self-test ang kaparehong mga tanong para sa C# na sinasagot ng mga Python test
para sa Python:

- Naabot ba ng client ang 2026-07-28 nang walang `initialize` handshake?
- Bumabalik ba ito sa 2025-11-25 kapag pinapayagan mo lamang?
- Malinaw bang pumapalya ang tahimik na downgrade?
- Nananatiling magkahiwalay ang "unsupported" at "failed"?

## Mga kailangan

- **.NET SDK 10.0.404.** Tina-target ng proyekto ang `net10.0`.
- **Python 3.10 o mas bago** sa iyong `PATH` bilang `python`. 3.13.17 ang ginagamit ng CI. Python standard library lang ang kailangan ng mga peer, kaya walang kailangang i-install
  gamit ang pip. Para gumamit ng ibang interpreter, itakda ang
  environment variable, `PYTHON` halimbawa
  Ang tanging NuGet package ay `$env:PYTHON = "py"`.

2.4.1. Pagkatapos `ModelContextProtocol` hindi na kailangan ng network ang self-test: tumatakbo sa iyong makina ang bawat peer, at nakikinig ang HTTP `dotnet restore`,
peer sa
Nilalaman ng folder na ito `127.0.0.1`.

## File

| Gamit | Console app. Itinuturing nitong mga error ang mga babala. |
| --- | --- |
| `MigrationLab.csproj` | Entry point. Pinapatakbo ang self-test. |
| `Program.cs` | nagsusulat din ng tig-isang JSON Lines trace para sa bawat senaryo. `--trace-dir <folder>` Ang pitong pagsusuri. Nagpi-print ito ng |
| `SelfTest.cs` | o `PASS` para sa bawat isa at nagtatapos sa code 1 kung may pumalyang pagsusuri. `FAIL` Mga panuntunan ng lab bukod pa sa SDK: |
| `LabPolicy.cs` | , ang `ProveRevision`trace guard, `RequireModern` , at isang maliit na `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`checker. `outputSchema` Mga recorder at launcher ng peer. |
| `Wire.cs` | Hindi kinokopya ang mga peer. Sinisimulan ng self-test ang mga naka-freeze na peer sa |

gamit ang
[`../python`](../python/README.md) , kaya nakikipag-ugnayan ang bawat wika sa `python`magkakaparehong byte:
Peer

| Ginagamit bilang | Ang modernong peer: isang mahigpit na 2026-07-28 server. Kapag may |
| --- | --- |
| `auth_error_peer.py` | gumagana ito. Kung wala, pumapalya ang tawag sa `WEATHER_TOKEN=let-me-in`, `get_forecast` tinatanggihan din ang probe. `-32010`. `--guard-discover` Isang naka-freeze na 2025-11-25 server. |
| `legacy_peer.py` | ang nagpapasiya kung paano ito sasagot `--discover-error` Isang patay na peer na hindi sumasagot `server/discover`. |
| `broken_peer.py` | o nagsusulat ng hindi JSON (`--mode silent`) Isang naka-freeze na 2025-11-25 Streamable HTTP server na sumasagot ng (`--mode garbage`). |
| `http_peer.py` | 400, 401, o 403. `server/discover` Patakbuhin |

## Mula sa root ng repository:

Inaasahang output. Ipinapakita ng unang linya ang buong path sa iyong makina, at nag-iiba ang

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

mga oras:
Tumatagal nang humigit-kumulang 10 segundo ang pagtakbo, karamihan ay sa pagsisimula ng mga proseso ng Python. May hangganan ang bawat paghihintay: may 0.5 segundong probe timeout ang mga tahimik na peer, pumapalya sa loob ng 6 na segundo ang mga patay na peer, at may 30 segundong deadline ang bawat senaryo.

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

Para mapanatili ang mga wire trace, magpasa ng folder:
May isang JSON object bawat mensahe ang bawat file, kasama ang
o

, ang HTTP status para sa mga HTTP senaryo,

```powershell
dotnet run --no-build -- --trace-dir traces
```

at ang JSON-RPC `seq`, `dir`
(`client->server` . Hindi kino-commit ang mga C trace dahil `server->client`)sinusuri ng bawat pagtakbo ang magkakaparehong katotohanan. Tanggalin ang folder kapag tapos ka na.
Paano itinatala ang wire `message`Hindi nagla-log ng wire ang SDK para sa iyo, kaya itinatala ito ng lab sa ilalim ng client:# stdio
binabalot ang

## . Itinatala nito

ang bawat

- **ipinapadala ng client at bawat mensaheng.** `RecordingClientTransport` binabasa ng SDK. `StdioClientTransport`HTTP
  , isang `JsonRpcMessage` sa
  ginagamit nito, itinatala nito ang bawat request body at ang response
- **status at body..** `RecordingHandler`pagkatapos ay tinutukoy ang panahon batay lamang sa mga mensaheng iyon. Pinatutunayan ng matagumpay na `DelegatingHandler` na legacy ito. Pinatutunayan ng matagumpay na `HttpClient` , na sinusundan lamang ng
  `HttpClientTransport` mga request na may dalang
  sa

`ProveRevision` na modern ito. Hindi mapatutunayan ang iba pa.
`initialize` Pinaikling modern trace. Walang `server/discover`lumalabas, at dala ng bawat request ang bersyon:
Ang fallback trace laban sa `io.modelcontextprotocol/protocolVersion` Ano ang pinatutunayan ng bawat pagsusuri `_meta`,
Sinisipi ng mga panuntunang naka-

bold `initialize` ang specification. Ang mga row na may markang
pagsasagawa

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

ay mga pagpiling pang-inhinyeriya ng lab na ito, hindi mga kinakailangan ng spec. `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Pagsusuri

Ano ang pinatutunayan nito **Panuntunan** 1. Modernong peer, walang *Kapag naiwan ang* , nakikipagnegosasyon ang client sa 2026-07-28 gamit ang
. Eksaktong

| ang wire. Dala ng bawat request ang bersyon sa | tumutugma sa | , at pumapasa. |
| --- | --- | --- |
| Ang client na sumusuporta sa parehong panahon `initialize` | SHOULD `ProtocolVersion` mag-probe gamit ang `null`bago ang anumang ibang request `auth_error_peer.py`stdio `server/discover`, `tools/list`, `tools/call`2. Nagfa-fallback sa lumang peer `_meta`. `structuredContent` , at ang `outputSchema`sa probe ay kapwa nagreresulta sa `RequireModern` gumagana pa rin, nagsasaad na legacy ito, at | naghahagis ng **. Naghahatid ng error ang walang-lamang** discover result at hindi nagpapadala ng `server/discover` Ang fallback ([MUST NOT](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| nakabatay sa iisang partikular na error code | `-32601`, `-32602`stdio `-32000` 3. Tinatanggihan ng naka-pin na client ang downgrade `initialize`. `NegotiatedProtocolVersion` Kapag may `2025-11-25`, `get_forecast` , naghahagis ang client ng `ProveRevision` "does not support the requested protocol version '2026-07-28'" `RequireModern` pagkatapos ng probe at bago ang `SilentDowngradeException`. Tanging `{}` ang nasa wire, at hindi mapatunayan ang resulta. `JsonException` Ang client na modern-only `initialize`. | SHOULD **munang mag-probe para pumalya ito nang tiyak at "magpakita sa user ng error na makatutulong sa pagkilos"** versioning ([4. May hangganan ang tagal para sa mga tahimik at patay na peer](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| Nakakatanggap ng | ang peer na hindi pinapansin ang probe pagkatapos ng 0.5 segundong `ProtocolVersion = "2026-07-28"`, pagkatapos ay `McpException` (, at nagtatapos sa 2025-11-25. Kapag naka-pin, pumapalya ang kaparehong peer sa) . Pumapalya ang patay na peer—tahimik man o nagsusulat ng kalat—sa loob ng 6 na segundo, at nananatiling hindi mapatunayan ang trace nito. `initialize`Sumasagot ang mga legacy server ng "mga error na itinatakda ng implementasyon `server/discover`karaniwang | o **o hindi talaga"** stdio ([. Ang 6 na segundong hangganan ay](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| pagsasagawa | 5. Hindi pumipili ng panahon ang pagpapatotoo `notifications/cancelled` Sa HTTP, naghahagis ng `DiscoverProbeTimeout`ang 401 at 403 sa probe, at `initialize`lamang ang ipinapadala. Nagfa-fallback sa 2025-11-25 ang walang-lamang 400, at tinatanggihan ito ng naka-pin na client. Sa stdio, sumasagot ang SDK sa isang `McpException`probe sa pamamagitan ng pagpapadala ng `TimeoutException` na humaharang dito | bago ito makarating sa wire, at hinahayaan pa rin ang isang (peer na mag-fallback. `-32601` Ang client na sumusuporta sa dalawang panahon `-32602`) MAY ([sumubok muna ng modernong request, at kapag](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))ito ay *SHOULD*. |
| suriin ang body | Streamable HTTP `HttpRequestException`. Nagmumula ang 401 at 403 sa `server/discover` awtorisasyon `-32010` , hindi sa versioning. Ang pagtangging mag-fallback pagkatapos ng `initialize`. `LabPolicy.ConnectAsync` ay `initialize` pagsasagawa `-32601` —sadyang paglihis ng lab sa eksaktong pananalita ng spec. | 6. Magkaiba ang unsupported at failed **Laban sa lumang peer, unsupported ang** dahil `400 Bad Request` ay **, at walang** ipinapadala. ([unsupported ang](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))dahil hindi ito kasama rito, at walang [ipinapadala. Pumapalya ang](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)tawag na walang token sa `-32010` , at nananatili ang client sa 2026-07-28 nang walang *Pagsasagawa*: Ang ibig sabihin ng unsupported ay pumili ng ibang landas. Ang failed ay nangangahulugang magsiyasat. |
| 7. Negatibong kaso ng output schema | Kapag may `resources` , ibinabalik ng parehong peer ang `ServerCapabilities.Resources` at walang `null`ibinabalik ang resultang iyon nang walang error sa parehong panahon. `resources/list` sinusuri ito laban sa `get_alerts` at nag-uulat ng `tools/list` Dapat `tools/call` MUST `get_forecast` magbalik ang mga server ng mga nakaayos na resulta na sumusunod sa output schema, at `-32010`SHOULD `initialize`. | *dapat patunayan ng mga client ang mga ito.* tools |
| Pumapalya ang bawat pagsusuri sa tamang dahilan. Nang i-disable ang permission check sa | at ang schema check, pumalya ang mga pagsusuri 5 at 7 at nagtapos ang pagtakbo sa code 1: `--bad-output`Ano ang ginagawa ng SDK 2.4.1 `"temperature_c": "warm"` Nagmumula ang mga asal na ito sa mga pagtakbo sa itaas at sa `conditions`. `CallToolAsync` sa v2.4.1 `TryToolAsync` Tinitiyak ng self-test ang bawat isa, kaya pumapalya ang pagtakbo kapag binago ng pagbabago sa SDK ang mga ito. `outputSchema` Nagfa-fallback ang anumang JSON-RPC error sa probe `failed`. | maliban sa **at** L380-L392 **Kasama rito ang** . Hindi itinuturing ng SDK na espesyal ang error sa pahintulot, ([kaya binabalot ng lab ang](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Nagfa-fallback ang HTTP 400 at 404. Hindi ganoon ang ibang status
`RefusePermissionDowngrade` L393-L408
Ipinapakita ang 401 o 403 bilang

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## , kaya hindi na binabasa ng SDK ang error sa pahintulot bilang panahon sa HTTP.

Nagfa-fallback ang timeout ng probe
[`McpClientImpl.cs` L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Nagpapadala rin ang client ng
para sa probe.

- **Nagpo-probe pa rin ang naka-pin na client,** pagkatapos ay naghahagis ng `-32020`, `-32021`,
  bago ang `-32022`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Sinasabi ng mensahe na "tila nangangailangan ang server ng initialize handshake", `-32010`kahit tinanggihan ang probe gamit ang
  . Basahin ang trace para mahanap ang `ConnectAsync`.
- **tunay na dahilan.**
  ([Hindi palatandaan ng fallback ang walang-lamang discover result](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  naghahagis ng `HttpRequestException`dahil nawawala ang mga kinakailangang
  miyembro. Itinuturing ng talahanayan ng stdio sa
- **aralin na**
  ([legacy ang "resultang hindi isang](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  ", at nagfa-fallback ang Python lab. Sa halip, malinaw na pumapalya ang C `notifications/cancelled` client.
- **Dalhin sa C ang kapantay na peer mula Nobyembre gamit ang C,** SDK `McpException` Itinatampok sa araling ito ang
  `initialize`
  ([MCP specification 2026-07-28](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Patakbuhin ang parehong naka-freeze na luma at bagong MCP peer gaya ng sa
  solusyon sa Python `-32010`gamit ang opisyal na C
  SDK,
- **2.4.1, at patunayan mula sa wire kung aling rebisyon ang tumakbo. Basahin muna.** `{}` ang
  `JsonException` pangkalahatang-ideya ng aralin `DiscoverResult` at ang
  C `DiscoverResult`card
  muna.# Ang self-test ay sumasagot sa parehong mga tanong para sa C na sinasagot ng mga Python test para sa Python.
- **Hindi bine-validate ng client `structuredContent`.** `CallToolAsync`
  nagbabalik ng content na sumisira sa `outputSchema` nang walang error. I-validate ito
  ikaw mismo, gaya ng ginagawa ng `TryToolAsync` .
- **Itinatapon ng stdio reader ang mga linyang hindi JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Mukhang pareho lang ang peer na nagsusulat ng basura at ang tahimik na peer, at
  hindi nakikita ng recorder ang mga linyang iyon dahil nasa ibabaw ito ng parser.

`SchemaCheck` sa `LabPolicy.cs` mga keyword lang na ginagamit ng mga schema ng lab ang saklaw ng
`type`, `enum`, `required`, `properties`, `items`, at ang `false` schema. Sa
production, gumamit ng ganap na validator para sa JSON Schema 2020-12.

## HINDI NAPATUNAYAN

Hindi sinusubukan ang mga kasong ito, kaya walang sinasabi ang README na ito tungkol sa mga ito maliban sa
sinasabi ng source ng SDK:

- **`-32022` na may magkaparehong bersiyon, o walang magkaparehong bersiyon.** Ang mga naka-freeze na
  peer ay sumusuporta lang sa isang makabagong bersiyon, kaya hindi nila ma-trigger ang
  retry path
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` at `-32021` sa probe.** Walang naka-freeze na peer na nagpapadala ng mga ito. Muling ibinabato ng
  source ang pareho nang walang fallback
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, mga redirect, at mga timeout ng HTTP.** `http_peer.py` lang ang
  sinasagot nito ay 400, 401, at 403.
- **Linux at macOS.** Sa Windows lang pumasa ang self-test. Pinapatakbo ito ng CI sa
  `ubuntu-24.04`, na hindi pa nasusubukan para sa proyektong ito.
- **Mga cold start.** Binibigyan ng 10 segundo ang mga peer na sumasagot para sa
  `DiscoverProbeTimeout`, gaya ng ipinahihiwatig ng [C# card](../../cards/csharp.md) .
  Hindi pa nasusukat ang self-test sa isang build agent na may mabigat na load.
- **OAuth at `subscriptions/listen`.** Hindi sinasaklaw ng lab ang alinman sa mga ito.

Bumalik sa [pangkalahatang-ideya ng aralin](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
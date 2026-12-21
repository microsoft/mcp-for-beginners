# C# card ng paglilipat

> Nilalayon ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang card na ito para ilipat ang isang C# MCP peer mula sa rebisyong 2025-11-25 patungo sa
2026-07-28 gamit ang opisyal na C# SDK 2.4.1. Sinasaklaw nito ang patch mula 2.4.0 patungong 2.4.1, stateless HTTP, mga client na discovery-first, mga hindi na ginagamit na API, at kung saan matatagpuan ang
extension na Tasks.
mga gawain.

## Piliin ang library

- **Opisyal na SDK.** Gamitin ang C# SDK 2.4.1 sa .NET SDK 10.0.404 (runtime 10.0.15),
  na tina-target `net10.0`. C# ay Tier 1 sa
  [listahan ng SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, dependency injection, at stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: mga Streamable HTTP server
    (`WithHttpTransport` at `MapMcp`).
  - `ModelContextProtocol.Core` Kasama ang 2.4.1 sa parehong package.
- **Isang package, parehong rebisyon.** Di-tulad ng Java, walang hiwalay na "modern"
  package. Pipiliin mo ang rebisyon gamit ang `ProtocolVersion` sa server at ang
  mga opsyon ng client.

## Mula 2.4.0 patungong 2.4.1

[Bersyon 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
inilabas noong 2026-12-04. Isa itong serialization patch, hindi pagbabago sa protocol. Hindi ginagalaw ng
[view ng paghahambing](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ang discovery o negotiation code ng client. Ang tatlong pagbabago:

- **Nilagyan ng anotasyon ang content
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Sa 2.4.0, hindi naisina-serialize ang content na may `annotations` at ang mga resource link na may `icons`
  nabigong maisina-serialize. Nakuha ng client ang `-32603` "May naganap na error." Inaayos ito ng 2.4.1
  .
- **Mga null property
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Isinusulat na ngayon ng mga default na opsyon ng serializer ang `null` mga property na tinukoy ng user,
  sa `structuredContent` at sa mga argumento ng tool na ipinapadala ng mga client. Inaalis pa rin ng mga uri ng protocol ang mga null na miyembro. Palaging nagsusulat na ngayon ang server ng Tasks ng
  Ang `ttlMs`
  (`null` ay nangangahulugang walang limitasyon), at hindi mababasa ng client ng Tasks na 2.4.0 ang
  `"ttlMs": null`. I-upgrade muna ang mga client ng Tasks, o magtakda ng may hangganang
  `DefaultTimeToLive`.
- **Sampling media
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Hindi na dalawang ulit na naka-base64-encode ang image at audio data sa sampling.

Wala sa mga pagbabagong ito ang nakaaapekto sa mga tawag na ginagawa ng mga sample sa aralin. Bawat C# sample
na binuo gamit ang `0 Warning(s)` at `0 Error(s)` at pumasa sa suite nito sa parehong
bersyon. Pinatutunayan ng mga pagsusuri sa kontrata sa
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) ang dalawang
pag-aayos. Sa 2.4.0, bumabagsak ang mga ito sa tamang dahilan:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: default ang stateless HTTP

`HttpServerTransportOptions.SessionMode` naka-default sa
`HttpServerSessionMode.Stateless` mula 2026-07-28 (SEP-2567). `Stateless` ay
isang convenience property para sa `SessionMode`: `Stateless = true` ang pinipili
`HttpServerSessionMode.Stateless`. Tahasang itinatakda ito ng mga sample sa aralin para makita ang
layunin:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | mga request na 2026-07-28 | `initialize` mga client |
| --- | --- | --- |
| `Stateless` (default) | Ibinibigay sa bawat request. Walang `Mcp-Session-Id`; naka-off ang GET, DELETE, at `/sse` . | Walang session; hiwalay ang bawat request. |
| `Stateful` | Tinatanggihan gamit ang `-32022`, kaya nagda-downgrade ang client na may dalawang landas. | Kumuha ng session. |
| `StatefulForInitializeClients` | Ibinibigay sa bawat request sa iisang endpoint. | Kumuha ng session. Gamitin ito para unti-unting ilipat ang mga client. |

Hindi makapagpapadala ng mga request mula server papunta sa client ang stateless mode. Gumamit na lang ng mga request na may maraming round-trip
mga request (`input_required`) sa halip; tingnan ang
[aralin 18](../../18-multi-round-trip/README.md). Hindi na
makabuluhan ang mga opsyong para lang sa session, gaya ng `IdleTimeout`, `MaxIdleSessionCount`, at
`EventStreamStore`, sa ilalim ng `MCP9006`.

`McpServerOptions.ProtocolVersion` tinutukoy kung ano ang tinatanggap ng server:

- `null`: lahat ng limang rebisyon. `initialize` nakukuha ng mga client ang bersyong hinihiling nila
  o `2025-11-25`. Nakakakuha ang mga discovery client ng `2026-07-28`.
- `"2026-07-28"`: tinatanggihan ng server ang `initialize`.
- Mas naunang value: tinatanggihan ng server ang per-request metadata ng 2026-07-28.

## Client: unahin ang discovery, saka mag-fallback

`McpClientOptions.ProtocolVersion` ang kumokontrol sa negotiation:

- **`null` (default).** Mas pinipili ng client ang 2026-07-28 at sinusubok ito gamit ang
  `server/discover`. Kung magkamali o mag-timeout ang probe, babalik ito sa
  `initialize` handshake at magda-downgrade sa bersyong iniaalok ng server.
- **`"2026-07-28"`.** Ito ang hinihiling na bersyon at ang minimum na bersyon.
  Hindi kailanman nagfa-fallback ang client; sa halip, naghahagis ito ng `McpException` . Bawat
  request ay may dalang `io.modelcontextprotocol/protocolVersion` sa `_meta`.
- **Mas naunang bersyon, gaya ng `"2025-11-25"`.** Nilalaktawan ng client ang probe
  at ginagamit ang `initialize`.

Naghihintay ang probe nang `DiscoverProbeTimeout`, 5 segundo bilang default. Maaaring hindi umabot ang isang stdio child sa cold-start, gaya ng
na `dotnet` naglo-load ng DLL sa isang abalang build agent, sa loob ng oras na iyon
. Pagkatapos ay naghahagis ng error ang naka-pin na client na "Hindi sinusuportahan ng server ang hinihiling na
bersyon ng protocol na '2026-07-28'", at tahimik na nagfa-fallback ang client na walang pin na
`initialize`. Dagdagan ang timeout para sa mga peer na cold-start:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Nangyari ito habang bine-validate ang 2.4.1. Kapag sabay-sabay na tumatakbo ang ilang suite,
bumabagsak ang mga stdio SDK client test sa mga aralin 17 at 18 dahil sa error na iyon. Patakbuhin nang
mag-isa, at pumasa nang dalawang ulit ang parehong suite.

## Nagbibigay ng babala sa oras ng pag-compile ang mga hindi na ginagamit na API

Magkakapareho ang diagnostic `MCP9005`ng Roots, sampling, at logging. Nakasaad sa bawat mensahe na
"Ang *feature* feature ay hindi na ginagamit simula sa specification version 2026-07-28
at maaaring alisin sa susunod na bersyon. Tingnan ang SEP-2577 para sa higit pang impormasyon."
Ang mga apektadong miyembro:

- Roots: `McpClientHandlers.RootsHandler` at `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, parehong `McpServer.SampleAsync`
  overload, `McpServer.AsSamplingChatClient`, at
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Ituring ang bawat babala bilang gawaing paglilipat. Ilipat ang mga request mula server papunta sa client sa
mga request na may maraming round-trip sa halip na patahimikin ang babala. Kung kailangan mong
panatilihin ang isang tawag para sa mas lumang mga peer, patahimikin ang `MCP9005` sa paligid lang ng tawag na iyon. Iba pang
mga hindi na ginagamit na API na dapat hanapin: `MCP9004` (legacy SSE), `MCP9006` (para lang sa session
mga opsyon sa HTTP), at `MCP9007` (`AuthorizationRedirectDelegate`; gamitin ang
`AuthorizationCallbackHandler`). Tingnan ang
[listahan ng mga diagnostic](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Ang mga C# sample sa repositoryong ito ay binubuo nang walang babala, kaya wala sa mga ito ang
tumatawag sa mga API na ito.

## Hiwalay na package ang Tasks

Ipinapamahagi ang extension na Tasks bilang
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Eksaktong nakadepende ang package nito sa `ModelContextProtocol [2.4.1]`, kaya sabay na i-upgrade ang dalawa
. Hindi ito minarkahang experimental.

- Server: `WithTasks(store)` nag-aanunsyo ng `io.modelcontextprotocol/tasks` at
  naghahatid ng `tasks/get`, `tasks/update`, at `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, at
  `CallToolWithPollingAsync`.

May dalawang kakulangang kailangan mong ayusin mismo:

- `InMemoryMcpTaskStore` hindi iniuugnay ang isang task sa tumatawag nito.
- Ang `tasks/cancel` handler ay kumikilala sa request kahit na
  tanggihan ito ng store. Para tanggihan ang isang cancel, kailangang maghagis ng error ang store.

Ipinapakita ng [C# sample ng Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ang pag-opt in, polling, cancel, at store na nag-uugnay sa bawat task sa tumatawag nito.

## Patakbuhin ito

Gamitin ang .NET SDK 10.0.404 at Python 3.13.17. Karaniwang library lang ang ginagamit ng mga Python test. Nagsisimula ang bawat bloke sa root ng repositoryo.
Nagsisimula ang bawat bloke sa root ng repositoryo.

Stateless na core
([aralin 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Maraming round-trip
([aralin 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Mga smoke test ng Module 03 at mga pagsusuri sa kontrata ng SDK: buuin ang pitong proyektong nakalista
sa [gabay sa .NET test](../../tests/dotnet/README.md), pagkatapos ay patakbuhin:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Asahan ang mga resultang ito sa 2.4.1:

- **Bumubuo:** `0 Warning(s)` at `0 Error(s)` para sa bawat proyekto.
- **Pumapasa ang protocol test ng Aralin 17:** `Ran 5 tests` at `OK`.
- **ang transcript test ng Aralin 17:** `Ran 1 test` at `OK`. Inuulit ng test ang lahat ng
  siyam na hakbang ng pinagsasaluhang wire transcript, mula sa
  `first-request-without-discovery` hanggang `missing-envelope`.
- **Pumapasa ang protocol test ng Aralin 18:** `Ran 5 tests` at `OK`.
- **Mga smoke test:** tatlong `PASS contract` linya (protocol pin, nullable
  structured output, at annotated content), pagkatapos ay
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** limang `PASS` pagsusuri, pagkatapos ay
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Saklaw ng mga pagsusuring ito ang discovery, ang per-request envelope at mga error sa bersyon,
mga cache hint, mga handle na nakatali sa tumatawag, mga request na may maraming round-trip, at ang
extension na Tasks. Hindi saklaw ng mga ito ang `subscriptions/listen` o authorization.

## Patakbuhin ang pagsusuri sa lumang peer

Isinasagawa ng [C# self-test sa paglilipat](../solution/csharp/README.md) ang nakapirming
mga Python peer sa [`solution/python`](../solution/python/README.md) gamit ang SDK
2.4.1. Itinatala nito ang wire at pinatutunayan kung aling rebisyon ang tumakbo. Kailangan mo ng Python
3.10 o mas bago sa iyong `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Asahan ang pitong `PASS` pagsusuri, pagkatapos ay
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Kinukumpirma ng pagtakbo ang gawi ng client na inilalarawan sa itaas, at ipinapakita ang mga detalyeng hindi naman saklaw ng
card na ito:

- **Lahat ng JSON-RPC error sa probe ay nagfa-fallback,** kasama ang `-32601`,
  `-32602`, `-32000`, at ang error sa pahintulot `-32010`. Sa stdio, ipinapadala ng client na walang pin ang
  pagkatapos ng `initialize` kasunod ng isang `-32010`. Pinipigilan ng
  `ConnectAsync` wrapper ng lab ang `initialize` bago ito makarating sa wire.
- **Hindi nagfa-fallback ang HTTP 401 at 403.** Lumilitaw ang mga ito bilang
  `HttpRequestException`, at tanging `server/discover` lang ang ipinapadala. Nagfa-fallback ang walang lamang
  HTTP 400.
- **Nagpapadala ng `notifications/cancelled`,** ang timeout ng probe, saka `initialize`.
- **Sinusubok pa rin ng naka-pin na client ang probe,** at saka naghahagis ng `McpException` bago ang
  `initialize`. Pagkatapos ng isang `-32010`, sinasabi pa rin ng mensahe na "tila nangangailangan ang server
  ng initialize handshake", kaya tingnan ang trace para malaman ang tunay na dahilan.
- **Ang walang laman na `{}` resulta ng discovery ay naghahagis ng error `JsonException`** sa halip na mag-fallback
  .
- **Hindi bine-validate ng client ang `structuredContent` laban sa `outputSchema`.**
  Ikaw mismo ang mag-validate nito.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
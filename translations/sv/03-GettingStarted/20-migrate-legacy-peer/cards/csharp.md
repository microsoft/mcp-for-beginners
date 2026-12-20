# C# migrationskort

> Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd det här kortet för att uppgradera en C# MCP-peer från revisionen 2025-11-25 till
2026-07-28 med det officiella C# SDK 2.4.1. Det omfattar uppdateringen från 2.4.0 till 2.4.1
samt tillståndslös HTTP, klienter som börjar med discovery, föråldrade API:er och var
Tasks-tillägget finns.

## Välj bibliotek

- **Officiellt SDK.** Använd C# SDK 2.4.1 med .NET SDK 10.0.404 (körningsmiljö 10.0.15),
  med målet `net10.0`. C# är Tier 1 på
  [SDK-listan](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, beroendeinjektion och stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP-servrar
    (`WithHttpTransport` och `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 ingår via båda paketen.
- **Ett paket, båda revisionerna.** Till skillnad från Java finns det inget separat ”modernt”
  paket. Du väljer revision med `ProtocolVersion` på servern och
  klientalternativ.

## Från 2.4.0 till 2.4.1

[Version 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
släpptes 2026-12-04. Det är en serialiseringsuppdatering, inte en protokolländring. Vyn för
[jämförelse](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
påverkar inte klientens discovery- eller förhandlingskod. De tre ändringarna:

- **Annoterat innehåll
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  I 2.4.0 gick innehåll med `annotations` och resurslänkar med `icons`
  inte att serialisera. Klienten fick `-32603` ”An error occurred.” 2.4.1
  åtgärdar det.
- **Null-egenskaper
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Standardalternativen för serialisering skriver nu `null` användardefinierade egenskaper,
  i `structuredContent` och i verktygsargument som klienter skickar. Protokoll
  typer utelämnar fortfarande null-medlemmar. En Tasks-server skriver nu alltid `ttlMs`
  (`null` betyder obegränsat), och en Tasks-klient från 2.4.0 kan inte läsa
  `"ttlMs": null`. Uppgradera Tasks-klienter först, eller ge lagringen ett ändligt
  `DefaultTimeToLive`.
- **Samplingmedier
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Bild- och ljuddata i sampling dubbelkodas inte längre i base64.

Ingen av de här ändringarna påverkar anropen som lektionens exempel använder. Varje C# exempel
byggt med `0 Warning(s)` och `0 Error(s)` klarade sin testsvit på båda
versionerna. Kontraktskontrollerna i
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) bevisar de två
korrigeringarna. I 2.4.0 misslyckas de av rätt anledning:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: tillståndslös HTTP är standard

`HttpServerTransportOptions.SessionMode` har som standard värdet
`HttpServerSessionMode.Stateless` från och med 2026-07-28 (SEP-2567). `Stateless` är
en praktisk egenskap ovanpå `SessionMode`: `Stateless = true` väljer
`HttpServerSessionMode.Stateless`. Lektionens exempel anger det uttryckligen så att
avsikten framgår:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | begäranden från 2026-07-28 | `initialize` klienter |
| --- | --- | --- |
| `Stateless` (standard) | Hanteras per begäran. Ingen `Mcp-Session-Id`; GET, DELETE och `/sse` är avstängda. | Ingen session; varje begäran står för sig själv. |
| `Stateful` | Avvisas med `-32022`, så en klient med dubbla anslutningsvägar nedgraderar. | Upprätta en session. |
| `StatefulForInitializeClients` | Hanteras per begäran på samma slutpunkt. | Upprätta en session. Använd detta för att migrera klienter gradvis. |

Tillståndslöst läge kan inte skicka begäranden från server till klient. Använd begäranden med flera
rundresor (`input_required`) i stället; se
[lektion 18](../../18-multi-round-trip/README.md). Alternativen som bara är
meningsfulla med sessioner, till exempel `IdleTimeout`, `MaxIdleSessionCount`och
`EventStreamStore`, är föråldrade i `MCP9006`.

`McpServerOptions.ProtocolVersion` avgör vad servern accepterar:

- `null`: alla fem revisionerna. `initialize` klienter får den version de begär
  , eller `2025-11-25`. Klienter som använder discovery får `2026-07-28`.
- `"2026-07-28"`: servern avvisar `initialize`.
- Ett tidigare värde: servern avvisar metadata per begäran från 2026-07-28.

## Klient: discovery först, sedan reservlösning

`McpClientOptions.ProtocolVersion` styr förhandlingen:

- **`null` (standardvärde).** Klienten föredrar 2026-07-28 och sonderar med
  `server/discover`. Om sonderingen ger ett fel eller tar för lång tid växlar den tillbaka till
  `initialize` handskakningen och nedgraderar till en version som servern erbjuder.
- **`"2026-07-28"`.** Detta är både den begärda versionen och den lägsta tillåtna versionen.
  Klienten växlar aldrig tillbaka; den kastar `McpException` i stället. Varje
  begäran innehåller `io.modelcontextprotocol/protocolVersion` i `_meta`.
- **En tidigare version, till exempel `"2025-11-25"`.** Klienten hoppar över sonderingen
  och använder `initialize`.

Sonderingen väntar `DiscoverProbeTimeout`, som standard 5 sekunder. En stdio-underprocess med långsam
uppstart, till exempel `dotnet` inläsning av en DLL på en belastad byggagent, kan missa
den. En fixerad klient kastar då ”The server does not support the requested
protocol version '2026-07-28'”, och en klient utan fixerad version växlar tyst tillbaka till
`initialize`. Öka tidsgränsen för peers med långsam uppstart:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Detta inträffade vid valideringen av 2.4.1. När flera testsviter kördes samtidigt
misslyckades stdio-SDK-klienttesterna i lektion 17 och 18 med det felet. Körda
var för sig klarade båda testsviterna två gånger.

## Föråldrade API:er ger varningar vid kompilering

Roots, sampling och logging delar diagnostik `MCP9005`. Varje meddelande lyder
”The *feature* feature is deprecated as of specification version 2026-07-28
and may be removed in a future version. See SEP-2577 for more information.”
De berörda medlemmarna:

- Roots: `McpClientHandlers.RootsHandler` och `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, båda `McpServer.SampleAsync`
  överlagringarna, `McpServer.AsSamplingChatClient`och
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Behandla varje varning som en migreringsuppgift. Flytta begäranden från server till klient till
begäranden med flera rundresor i stället för att undertrycka varningen. Om du måste
behålla ett anrop för äldre peers kan du undertrycka `MCP9005` enbart runt det anropet. Andra
föråldrade API:er att leta efter: `MCP9004` (äldre SSE), `MCP9006` (endast för sessioner
HTTP-alternativ), och `MCP9007` (`AuthorizationRedirectDelegate`; använd
`AuthorizationCallbackHandler`). Se
[diagnostiklistan](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
C# exemplen i det här arkivet byggs utan varningar, så inget av dem
anropar dessa API:er.

## Tasks är ett separat paket

Tasks-tillägget levereras som
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Paketet är beroende av exakt `ModelContextProtocol [2.4.1]`, så uppgradera båda
samtidigt. Det är inte markerat som experimentellt.

- Server: `WithTasks(store)` annonserar `io.modelcontextprotocol/tasks` och
  hanterar `tasks/get`, `tasks/update`, och `tasks/cancel`.
- Klient: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, och
  `CallToolWithPollingAsync`.

Två brister behöver du åtgärda själv:

- `InMemoryMcpTaskStore` binder inte en uppgift till den som anropar den.
- Hanteraren för `tasks/cancel` bekräftar begäran även när lagringen
  avböjer den. För att neka en avbrytning måste lagringen kasta ett undantag.

C [Tasks-exemplet# visar hur du aktiverar funktionen, gör avfrågningar och avbryter, samt en lagring som binder varje uppgift till den som anropar den.](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
visar

## Kör det

Använd .NET SDK 10.0.404 och Python 3.13.17. Python-testerna använder endast
standardbiblioteket. Varje kodblock utgår från arkivets rotkatalog.

Tillståndslös kärna
([lektion 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Flera rundresor
([lektion 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Röktester för modul 03 och SDK-kontraktskontroller: bygg de sju projekten som listas
i [.NET-testguiden](../../tests/dotnet/README.md), kör sedan:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Förvänta dig följande resultat i 2.4.1:

- **Byggs:** `0 Warning(s)` och `0 Error(s)` för varje projekt.
- **Protokolltestet för lektion 17:** `Ran 5 tests` och `OK`.
- **transkripttestet för lektion 17:** `Ran 1 test` och `OK`. Testet spelar upp alla
  nio steg i den gemensamma wire-transkriptionen, från
  `first-request-without-discovery` till `missing-envelope`.
- **Protokolltestet för lektion 18:** `Ran 5 tests` och `OK`.
- **Röktesterna:** tre `PASS contract` rader (protokollversion, nullable
  strukturerad utdata och annoterat innehåll), sedan
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** fem `PASS` kontroller, sedan
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

De här kontrollerna omfattar discovery, omslaget per begäran och versionsfel,
cachehintar, anroparbundna handtag, begäranden med flera rundresor och Tasks
-tillägget. De omfattar inte `subscriptions/listen` eller auktorisering.

## Kör testet med den äldre peeren

C [migreringens självtest# driver de frysta](../solution/csharp/README.md) Python-peers i
med SDK [`solution/python`](../solution/python/README.md) 2.4.1. Det registrerar wire-trafiken och visar vilken revision som kördes. Du behöver Python
3.10 eller senare på din
maskin `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Förvänta dig sju `PASS` kontroller, sedan
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Körningen bekräftar klientbeteendet som beskrivs ovan och visar detaljer som det här
kortet inte tar upp på annat håll:

- **Varje JSON-RPC-fel vid sonderingen leder till återgång,** inklusive `-32601`,
  `-32602`, `-32000`, och behörighetsfelet `-32010`. Över stdio skickar klienten utan fixerad version
  efter en `initialize` . Laboratoriets `-32010`omslag stoppar det
  `ConnectAsync` innan det når wire-trafiken. `initialize` HTTP 401 och 403 leder inte till återgång
- **De visas som.** , och endast
  `HttpRequestException`skickas ut. En tom `server/discover` HTTP 400 leder till återgång.
  En tidsgräns för sonderingen skickar
- **sedan `notifications/cancelled`,** En fixerad klient sonderar fortfarande `initialize`.
- **och kastar sedan,** innan `McpException` . Efter en
  `initialize`, säger meddelandet fortfarande att servern ”appears `-32010`to require the initialize handshake”, så läs spårningen för att hitta den verkliga orsaken.
  Ett tomt
- **discover-resultat kastar ett undantag `{}` i stället för att växla `JsonException`** tillbaka.
  Klienten validerar inte
- **mot `structuredContent` . Validera det själv. `outputSchema`.**
  Validera det själv.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
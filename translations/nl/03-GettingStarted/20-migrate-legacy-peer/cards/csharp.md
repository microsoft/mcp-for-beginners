# C# migratiekaart

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik deze kaart om een C# MCP-peer te migreren van de revisie van 2025-11-25 naar
2026-07-28 met de officiële C# SDK 2.4.1. De kaart behandelt de patch van 2.4.0 naar 2.4.1, statusloze HTTP, clients die eerst ontdekken, verouderde API's en waar de
Tasks-extensie zich bevindt.
Taken

## Kies de bibliotheek

- **Officiële SDK.** Gebruik C# SDK 2.4.1 op .NET SDK 10.0.404 (runtime 10.0.15),
  gericht op `net10.0`. C# is Tier 1 op de
  [SDK-lijst](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, dependency injection en stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP-servers
    (`WithHttpTransport` en `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 wordt geleverd via beide pakketten.
- **Eén pakket, beide revisies.** Anders dan bij Java is er geen apart 'modern'
  pakket. Je kiest de revisie met `ProtocolVersion` op de server en
  clientopties.

## Van 2.4.0 naar 2.4.1

[Versie 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
is uitgebracht op 2026-12-04. Het is een serialisatiepatch, geen protocolwijziging. De
[vergelijkingsweergave](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
raakt de discovery- of onderhandelingscode van de client niet. De drie wijzigingen:

- **Geannoteerde inhoud
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  In 2.4.0 kon inhoud met `annotations` en resourcekoppelingen met `icons`
  niet worden geserialiseerd. De client kreeg `-32603` 'Er is een fout opgetreden.' 2.4.1
  lost dit op.
- **Null-eigenschappen
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  De standaardopties voor de serializer schrijven nu `null` door de gebruiker gedefinieerde eigenschappen,
  in `structuredContent` en in toolargumenten die clients versturen. Protocol
  typen laten null-leden nog steeds weg. Een Tasks-server schrijft nu altijd `ttlMs`
  (`null` betekent onbeperkt), en een Tasks-client van 2.4.0 kan
  `"ttlMs": null`niet lezen. Upgrade eerst de Tasks-clients of geef de store een eindige
  `DefaultTimeToLive`.
- **Media voor sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Afbeeldings- en audiogegevens voor sampling worden niet langer tweemaal met base64 gecodeerd.

Geen van deze wijzigingen heeft invloed op de aanroepen die de voorbeelden in deze les doen. Elk C# voorbeeld
gebouwd met `0 Warning(s)` en `0 Error(s)` doorstond de testsuite op beide
versies. De contractcontroles in
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) bewijzen de twee
oplossingen. Op 2.4.0 mislukken ze om de verwachte reden:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: statusloze HTTP is de standaard

`HttpServerTransportOptions.SessionMode` is standaard ingesteld op
`HttpServerSessionMode.Stateless` vanaf 2026-07-28 (SEP-2567). `Stateless` is
een gebruiksvriendelijke eigenschap boven op `SessionMode`: `Stateless = true` selecteert
`HttpServerSessionMode.Stateless`. De voorbeelden in deze les stellen dit expliciet in, zodat de
bedoeling duidelijk is:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | verzoeken van 2026-07-28 | `initialize` clients |
| --- | --- | --- |
| `Stateless` (standaard) | Per verzoek afgehandeld. Geen `Mcp-Session-Id`; GET, DELETE en `/sse` zijn uitgeschakeld. | Geen sessie; elk verzoek staat op zichzelf. |
| `Stateful` | Geweigerd met `-32022`, zodat een client met twee paden terugvalt op een lagere versie. | Krijgt een sessie. |
| `StatefulForInitializeClients` | Per verzoek afgehandeld op hetzelfde endpoint. | Krijgt een sessie. Gebruik dit om clients geleidelijk te migreren. |

De statusloze modus kan geen verzoeken van de server naar de client verzenden. Gebruik meerstaps
verzoeken (`input_required`) in plaats daarvan; zie
[les 18](../../18-multi-round-trip/README.md). De opties die alleen
zinvol zijn met sessies, zoals `IdleTimeout`, `MaxIdleSessionCount`en
`EventStreamStore`, zijn verouderd onder `MCP9006`.

`McpServerOptions.ProtocolVersion` bepaalt wat de server accepteert:

- `null`: alle vijf revisies. `initialize` clients krijgen de versie waar ze om vragen
  of `2025-11-25`. Discovery-clients krijgen `2026-07-28`.
- `"2026-07-28"`: de server weigert `initialize`.
- Een eerdere waarde: de server weigert metadata per verzoek voor 2026-07-28.

## Client: eerst discovery, daarna terugvallen

`McpClientOptions.ProtocolVersion` regelt de onderhandeling:

- **`null` (standaard).** De client geeft de voorkeur aan 2026-07-28 en voert een probe uit met
  `server/discover`. Als de probe een fout oplevert of een time-out krijgt, valt de client terug op de
  `initialize` handshake en schakelt die over naar een versie die de server aanbiedt.
- **`"2026-07-28"`.** Dit is zowel de aangevraagde als de minimale versie.
  De client valt nooit terug; er wordt `McpException` gegooid. Elk
  verzoek bevat `io.modelcontextprotocol/protocolVersion` in `_meta`.
- **Een eerdere versie, zoals `"2025-11-25"`.** De client slaat de probe over
  en gebruikt `initialize`.

De probe wacht `DiscoverProbeTimeout`, standaard 5 seconden. Een stdio-proces
dat koud start, zoals `dotnet` het laden van een DLL op een drukke buildagent, kan de time-out
overschrijden. Een vastgezette client gooit dan 'De server ondersteunt de aangevraagde
protocolversie '2026-07-28' niet', en een niet-vastgezette client valt ongemerkt terug op
`initialize`. Verhoog de time-out voor peers die koud starten:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Dit gebeurde tijdens de validatie van 2.4.1. Terwijl meerdere suites tegelijk werden uitgevoerd,
mislukten de stdio-SDK-clienttests in les 17 en 18 met die fout. Afzonderlijk uitgevoerd
slaagden beide suites tweemaal.

## Verouderde API's geven waarschuwingen tijdens het compileren

Roots, sampling en logging delen een diagnostische `MCP9005`. Elk bericht luidt
'De *functie* functie is verouderd vanaf specificatieversie 2026-07-28
en kan in een toekomstige versie worden verwijderd. Zie SEP-2577 voor meer informatie.'
De betrokken leden:

- Roots: `McpClientHandlers.RootsHandler` en `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, beide `McpServer.SampleAsync`
  overloads, `McpServer.AsSamplingChatClient`en
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Behandel elke waarschuwing als een migratietaak. Verplaats verzoeken van server naar client naar
meerstapsverzoeken in plaats van de waarschuwing te onderdrukken. Als je
een aanroep voor oudere peers moet behouden, onderdruk dan `MCP9005` alleen rond die aanroep. Andere
verouderde API's waar je op moet letten: `MCP9004` (verouderde SSE), `MCP9006` (alleen voor sessies bedoelde
HTTP-opties), en `MCP9007` (`AuthorizationRedirectDelegate`; gebruik
`AuthorizationCallbackHandler`). Zie de
[lijst met diagnostische meldingen](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
De C# voorbeelden in deze repository worden zonder waarschuwingen gebouwd, dus geen ervan
roept deze API's aan.

## Tasks is een afzonderlijk pakket

De Tasks-extensie wordt geleverd als
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Het pakket is precies afhankelijk van `ModelContextProtocol [2.4.1]`, dus upgrade beide
tegelijk. Het is niet als experimenteel gemarkeerd.

- Server: `WithTasks(store)` kondigt aan `io.modelcontextprotocol/tasks` en
  bedient `tasks/get`, `tasks/update`, en `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, en
  `CallToolWithPollingAsync`.

Twee hiaten die je zelf moet dichten:

- `InMemoryMcpTaskStore` koppelt een taak niet aan de aanroeper.
- De `tasks/cancel` handler bevestigt het verzoek, zelfs als de store
  het afwijst. Om een annulering te weigeren, moet de store een fout gooien.

Het [C# Tasks-voorbeeld](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
laat zien hoe je dit inschakelt, pollt en annuleert, en hoe een store elke taak aan de aanroeper koppelt.

## Voer het uit

Gebruik .NET SDK 10.0.404 en Python 3.13.17. De Python-tests gebruiken alleen de
standaardbibliotheek. Elk codeblok begint in de hoofdmap van de repository.

Statusloze kern
([les 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Meerstaps
([les 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Rooktests van module 03 en SDK-contractcontroles: bouw de zeven projecten die worden vermeld
in de [.NET-testhandleiding](../../tests/dotnet/README.md), en voer daarna het volgende uit:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Verwacht deze resultaten op 2.4.1:

- **Bouwt:** `0 Warning(s)` en `0 Error(s)` voor elk project.
- **Protocoltest van les 17:** `Ran 5 tests` en `OK`.
- **transcripttest van les 17:** `Ran 1 test` en `OK`. De test speelt alle
  negen stappen van het gedeelde wire-transcript opnieuw af, van
  `first-request-without-discovery` tot `missing-envelope`.
- **Protocoltest van les 18:** `Ran 5 tests` en `OK`.
- **Rooktests:** drie `PASS contract` regels (protocolpinning, nullable
  gestructureerde uitvoer en geannoteerde inhoud), daarna
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** vijf `PASS` controles, daarna
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Deze controles omvatten discovery, de envelop per verzoek en versiegerelateerde fouten,
cachehints, aan de aanroeper gekoppelde handles, meerstapsverzoeken en de Tasks
extensie. Ze omvatten geen `subscriptions/listen` of autorisatie.

## Voer de test met de oude peer uit

De [C# zelftest voor migratie](../solution/csharp/README.md) stuurt de bevroren
Python-peers aan in [`solution/python`](../solution/python/README.md) met SDK
2.4.1. De test legt het wire-verkeer vast en bewijst welke revisie is uitgevoerd. Je hebt Python nodig
3.10 of later op je `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Verwacht zeven `PASS` controles, daarna
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

De uitvoering bevestigt het hierboven beschreven clientgedrag en toont details die deze
kaart verder niet behandelt:

- **Bij elke JSON-RPC-fout tijdens de probe wordt teruggevallen,** waaronder `-32601`,
  `-32602`, `-32000`, en de toestemmingsfout `-32010`. Via stdio verstuurt de
  niet-vastgezette client `initialize` na een `-32010`. De
  `ConnectAsync` wrapper van het lab onderschept dit `initialize` voordat het de wire bereikt.
- **Bij HTTP 401 en 403 wordt niet teruggevallen.** Deze worden doorgegeven als
  `HttpRequestException`, en alleen `server/discover` wordt verzonden. Een lege
  HTTP 400 leidt tot terugvallen.
- **Bij een time-out van de probe wordt `notifications/cancelled`,** vervolgens `initialize`.
- **probeert een vastgezette client het nog steeds,** en gooit daarna `McpException` voordat
  `initialize`. Na een `-32010`luidt de melding nog steeds dat de server 'lijkt
  de initialize-handshake te vereisen'; raadpleeg dus het tracebestand voor de werkelijke oorzaak.
- **Een leeg `{}` resultaat van discovery leidt tot een fout `JsonException`** in plaats van terug
  te vallen.
- **De client valideert `structuredContent` niet tegen `outputSchema`.**
  Valideer dit zelf.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
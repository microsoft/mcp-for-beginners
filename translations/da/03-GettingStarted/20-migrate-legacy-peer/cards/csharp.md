# C# migrationskort

> Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug dette kort til at flytte en C# MCP-peer fra revisionen 2025-11-25 til
2026-07-28 med den officielle C# SDK 2.4.1. Det dækker patchen fra 2.4.0 til 2.4.1,
tilstandsløs HTTP, discovery-først-klienter, forældede API'er og hvor
Tasks-udvidelsen findes.

## Vælg bibliotek

- **Officielt SDK.** Brug C# SDK 2.4.1 med .NET SDK 10.0.404 (runtime 10.0.15),
  med målretning mod `net10.0`. C# er Tier 1 på
  [SDK-listen](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, dependency injection og stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP-servere
    (`WithHttpTransport` og `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 følger med i begge pakker.
- **Én pakke, begge revisioner.** I modsætning til Java findes der ingen separat "moderne"
  pakke. Du vælger revisionen med `ProtocolVersion` på serveren og
  klientindstillingerne.

## Fra 2.4.0 til 2.4.1

[Version 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
blev udgivet 2026-12-04. Det er en serialiseringsrettelse, ikke en protokolændring. Den
[sammenlignende visning](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
berører ikke klientens discovery- eller forhandlingskode. De tre ændringer:

- **Annoteret indhold
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  I 2.4.0 kunne indhold med `annotations` og resourcelinks med `icons`
  ikke serialiseres. Klienten modtog `-32603` "Der opstod en fejl." 2.4.1
  retter dette.
- **Null-egenskaber
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Standardindstillingerne for serialiseringen skriver nu `null` brugerdefinerede egenskaber,
  i `structuredContent` og i værktøjsargumenter, som klienter sender. Protokol
  typer udelader stadig null-medlemmer. En Tasks-server skriver nu altid `ttlMs`
  (`null` betyder ubegrænset), og en Tasks-klient fra 2.4.0 kan ikke læse
  `"ttlMs": null`. Opgrader Tasks-klienter først, eller giv lageret en endelig
  `DefaultTimeToLive`.
- **Sampling-mediedata
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling-billed- og lyddata base64-kodes ikke længere to gange.

Ingen af disse ændringer påvirker de kald, som lektionens eksempler foretager. Hvert C# eksempel
bygget med `0 Warning(s)` og `0 Error(s)` bestod sin testpakke på begge
versioner. Kontrakttjekkene i
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) beviser de to
rettelser. På 2.4.0 fejler de af den rigtige årsag:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: tilstandsløs HTTP er standard

`HttpServerTransportOptions.SessionMode` har som standard værdien
`HttpServerSessionMode.Stateless` fra og med 2026-07-28 (SEP-2567). `Stateless` er
en bekvemmelighedsegenskab oven på `SessionMode`: `Stateless = true` vælger
`HttpServerSessionMode.Stateless`. Lektionens eksempler angiver den eksplicit, så
hensigten er tydelig:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | anmodninger fra 2026-07-28 | `initialize` klienter |
| --- | --- | --- |
| `Stateless` (standard) | Håndteres pr. anmodning. Ingen `Mcp-Session-Id`; GET, DELETE og `/sse` er deaktiveret. | Ingen session; hver anmodning står alene. |
| `Stateful` | Afvises med `-32022`, så en klient med to forbindelsesveje skifter til den anden. | Opret en session. |
| `StatefulForInitializeClients` | Håndteres pr. anmodning på samme slutpunkt. | Opret en session. Brug dette til gradvist at migrere klienter. |

Tilstandsløs tilstand kan ikke sende anmodninger fra server til klient. Brug anmodninger med flere rundrejser
i stedet; se (`input_required`) lektion 18
[. De indstillinger, der kun giver](../../18-multi-round-trip/README.md)mening med sessioner, såsom
og `IdleTimeout`, `MaxIdleSessionCount`, er forældede under
`EventStreamStore`afgør, hvad serveren accepterer: `MCP9006`.

`McpServerOptions.ProtocolVersion` alle fem revisioner.

- `null`klienter får den version, de anmoder om, `initialize` eller
  . Discovery-klienter får `2025-11-25`: serveren afviser `2026-07-28`.
- `"2026-07-28"`En tidligere værdi: serveren afviser metadata pr. anmodning fra 2026-07-28. `initialize`.
- Klient: discovery først, derefter fallback

## styrer forhandlingen:

`McpClientOptions.ProtocolVersion` standard

- **`null` (Klienten foretrækker 2026-07-28 og sonderer med).** . Hvis sonderingen giver en fejl eller får timeout, falder den tilbage til
  `server/discover`handshaket og skifter ned til en version, som serveren tilbyder.
  `initialize` Dette er både den anmodede version og minimumsversionen.
- **`"2026-07-28"`.** Klienten falder aldrig tilbage; den kaster
  i stedet. Hver `McpException` anmodning indeholder
  i `io.modelcontextprotocol/protocolVersion` En tidligere version, f.eks. `_meta`.
- **Klienten springer sonderingen over `"2025-11-25"`.** og bruger
  Sonderingen venter `initialize`.

, som standard 5 sekunder. En stdio-proces `DiscoverProbeTimeout`med langsom opstart, f.eks.
indlæsning af en DLL på en travl build-agent, kan overskride `dotnet` den. En fastlåst klient kaster så "Serveren understøtter ikke den anmodede
protokolversion '2026-07-28'", mens en klient uden fastlåst version ubemærket skifter tilbage til
. Forøg timeouten for peers med langsom opstart:
`initialize`Dette skete under valideringen af 2.4.1. Når flere testpakker kørte samtidigt,

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

fejlede SDK-klienttestene for stdio i lektion 17 og 18 med den fejl. Kørt
alene bestod begge testpakker to gange.
Forældede API'er giver advarsler ved kompilering

## Roots, sampling og logging deler diagnostisk

. Hver meddelelse lyder `MCP9005`"Funktionen
er *forældet fra specifikationsversion 2026-07-28* og kan blive fjernet i en fremtidig version. Se SEP-2577 for flere oplysninger."
De berørte medlemmer:
Roots:

- og `McpClientHandlers.RootsHandler` Sampling: `McpServer.RequestRootsAsync`.
- , begge `McpClientHandlers.SamplingHandler`overloads, `McpServer.SampleAsync`
  og `McpServer.AsSamplingChatClient`Logging:
  `McpServerOptions.MaxSamplingOutputTokens`.
- Behandl hver advarsel som en migreringsopgave. Flyt anmodninger fra server til klient til `McpServer.AsClientLoggerProvider`.

anmodninger med flere rundrejser i stedet for at undertrykke advarslen. Hvis du er nødt til at
beholde et kald til ældre peers, skal du kun undertrykke
omkring det pågældende kald. Andre `MCP9005` forældede API'er, du bør lede efter:
forældede SSE `MCP9004` (kun-session), `MCP9006` (HTTP-indstillinger
og); brug `MCP9007` (`AuthorizationRedirectDelegate`. Se
`AuthorizationCallbackHandler`)listen over diagnostikmeddelelser
[C](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
eksemplerne i dette repository bygges uden advarsler, så ingen af dem# kalder disse API'er.
Tasks er en separat pakke

## Tasks-udvidelsen leveres som

Dens pakke afhænger præcist af
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
, så opgrader begge `ModelContextProtocol [2.4.1]`samtidigt. Den er ikke markeret som eksperimentel.
Server:

- annoncerer `WithTasks(store)` og `io.modelcontextprotocol/tasks` betjener
  , og `tasks/get`, `tasks/update`Klient: `tasks/cancel`.
- , og `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`To mangler, du selv skal afhjælpe:
  `CallToolWithPollingAsync`.

binder ikke en opgave til den, der kaldte den.

- `InMemoryMcpTaskStore` Den
- handler kvitterer for anmodningen, selv når lageret `tasks/cancel` afviser den. For at afvise en annullering skal lageret kaste en fejl.
  Eksemplet

C [Tasks# viser tilvalg, polling, annullering og et lager, der binder hver opgave til den, der kaldte den.](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
Kør det

## Brug .NET SDK 10.0.404 og Python 3.13.17. Python-testene bruger kun

standardbiblioteket. Hver blok starter fra repository-roden.
Tilstandsløs kerne

lektion 17
([Anmodninger med flere rundrejser](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

lektion 18
([Module 03-smoketests og SDK-kontrakttjek: byg de syv projekter, der er angivet](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

i
.NET-testvejledningen [, og kør derefter:](../../tests/dotnet/README.md)Tasks:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Forvent disse resultater på 2.4.1:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Bygger

- **og:** `0 Warning(s)` for hvert projekt. `0 Error(s)` Protokoltest for lektion 17
- **og:** `Ran 5 tests` transskripttest for lektion 17 `OK`.
- **og:** `Ran 1 test` . Testen afspiller alle `OK`ni trin i den fælles wire-transskription, fra
  til
  `first-request-without-discovery` Protokoltest for lektion 18 `missing-envelope`.
- **og:** `Ran 5 tests` Smoketests `OK`.
- **tre:** linjer `PASS contract` protokolversion, nullable (struktureret output og annoteret indhold
  , derefter)Tasks
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **fem:** kontroller, derefter `PASS` Disse kontroller dækker discovery, konvolutten pr. anmodning og versionsfejl,
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

cachehint, handles knyttet til den, der kaldte dem, anmodninger med flere rundrejser og Tasks
-udvidelsen. De dækker ikke
eller autorisation. `subscriptions/listen` Kør testen med den gamle peer

## Den

C [migrering-selvtest# kører de fastfrosne](../solution/csharp/README.md) Python-peers i
med SDK [`solution/python`](../solution/python/README.md) 2.4.1. Den registrerer wire-dataene og beviser, hvilken revision der blev kørt. Du skal have Python
3.10 eller nyere på din
Forvent syv `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

kontroller, derefter `PASS` Kørslen bekræfter klientadfærden beskrevet ovenfor og viser detaljer, som dette
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

kort ikke ellers dækker:
Hver JSON-RPC-fejl under sonderingen udløser fallback

- **herunder,** og tilladelsesfejlen `-32601`,
  `-32602`, `-32000`. Over stdio sender den `-32010`ikke-fastlåste klient
  efter en `initialize` . Lab'ens `-32010`wrapper stopper den
  `ConnectAsync` før den når ud på wire-forbindelsen. `initialize` HTTP 401 og 403 udløser ikke fallback
- **De vises som.** , og kun
  `HttpRequestException`sendes. En tom `server/discover` HTTP 400 udløser fallback.
  En timeout for sonderingen sender
- **derefter `notifications/cancelled`,** En fastlåst klient sonderer stadig `initialize`.
- **og kaster derefter,** før `McpException` . Efter en
  `initialize`, siger meddelelsen stadig, at serveren "ser ud til at kræve initialize-handshaket", så læs sporingen for at finde den egentlige årsag. `-32010`Et tomt
  discover-resultat kaster
- **i stedet for at falde `{}` tilbage. `JsonException`** Klienten validerer ikke
  mod
- **Validér det selv. `structuredContent` C `outputSchema`.**
  migrationskort

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
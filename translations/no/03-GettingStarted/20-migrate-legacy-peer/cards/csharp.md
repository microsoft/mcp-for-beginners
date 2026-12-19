# C# migreringskort

> Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk dette kortet til å flytte en# MCP-motpart fra revisjonen 2025-11-25 til
2026-07-28 med den offisielle C# SDK 2.4.1. Det dekker oppdateringen fra 2.4.0 til 2.4.1
uten protokollendringer, tilstandsløs HTTP, klienter som prioriterer oppdagelse, utgåtte API-er og hvor
Tasks-utvidelsen ligger.

## Velg bibliotek

- **Offisiell SDK.** Bruk C# SDK 2.4.1 på .NET SDK 10.0.404 (kjøretid 10.0.15),
  med målet `net10.0`. C# er Tier 1 på
  [SDK-listen](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, avhengighetsinjeksjon og stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP-servere
    (`WithHttpTransport` og `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 følger med begge pakkene.
- **Én pakke, begge revisjoner.** I motsetning til Java finnes det ingen egen «moderne»
  pakke. Du velger revisjonen med `ProtocolVersion` på serveren og
  klientalternativer.

## Fra 2.4.0 til 2.4.1

[Versjon 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
ble utgitt 2026-12-04. Det er en serialiseringsoppdatering, ikke en protokollendring.
[sammenligningsvisningen](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
berører ikke klientens kode for oppdagelse eller forhandling. De tre endringene:

- **Merket innhold
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  I 2.4.0 ble innhold med `annotations` og ressurslenker med `icons`
  ikke serialisert. Klienten fikk `-32603` «Det oppstod en feil.» 2.4.1
  retter dette.
- **Null-egenskaper
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Standardalternativene for serialisering skriver nå `null` brukerdefinerte egenskaper,
  i `structuredContent` og i verktøyargumenter som klienter sender. Protokoll
  typer utelater fortsatt null-medlemmer. En Tasks-server skriver nå alltid `ttlMs`
  (`null` betyr ubegrenset), og en Tasks-klient fra 2.4.0 kan ikke lese
  `"ttlMs": null`. Oppgrader Tasks-klienter først, eller gi lageret en begrenset
  `DefaultTimeToLive`.
- **Sampling-medier
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling-bilde- og lyddata dobbeltkodes ikke lenger med base64.

Ingen av disse endringene påvirker kallene som eksemplene i leksjonen utfører. Hvert C# eksempel
bygd med `0 Warning(s)` og `0 Error(s)` bestod testpakken sin på begge
versjonene. Kontrakttestene i
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) beviser de to
rettelsene. I 2.4.0 feiler de av riktig grunn:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: tilstandsløs HTTP er standard

`HttpServerTransportOptions.SessionMode` har standardverdien
`HttpServerSessionMode.Stateless` fra og med 2026-07-28 (SEP-2567). `Stateless` er
en praktisk egenskap over `SessionMode`: `Stateless = true` velger
`HttpServerSessionMode.Stateless`. Eksemplene i leksjonen angir dette eksplisitt, slik at
hensikten er tydelig:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | forespørsler fra 2026-07-28 | `initialize` klienter |
| --- | --- | --- |
| `Stateless` (standard) | Behandles per forespørsel. Ingen `Mcp-Session-Id`; GET, DELETE og `/sse` er deaktivert. | Ingen sesjon; hver forespørsel står alene. |
| `Stateful` | Avvises med `-32022`, slik at en klient med begge banene faller tilbake. | Opprett en sesjon. |
| `StatefulForInitializeClients` | Behandles per forespørsel på samme endepunkt. | Opprett en sesjon. Bruk dette til å migrere klienter gradvis. |

Tilstandsløs modus kan ikke sende forespørsler fra server til klient. Bruk forespørsler med flere
rundturer (`input_required`) i stedet; se
[leksjon 18](../../18-multi-round-trip/README.md). Alternativene som bare gir
mening med sesjoner, for eksempel `IdleTimeout`, `MaxIdleSessionCount`og
`EventStreamStore`, er foreldet under `MCP9006`.

`McpServerOptions.ProtocolVersion` avgjør hva serveren godtar:

- `null`: alle fem revisjonene. `initialize` klienter får versjonen de ber
  om, eller `2025-11-25`. Oppdagelsesklienter får `2026-07-28`.
- `"2026-07-28"`: serveren avviser `initialize`.
- En tidligere verdi: serveren avviser metadata per forespørsel fra 2026-07-28.

## Klient: oppdagelse først, deretter reservealternativ

`McpClientOptions.ProtocolVersion` styrer forhandlingen:

- **`null` (standard).** Klienten foretrekker 2026-07-28 og sonderer med
  `server/discover`. Hvis sonderingen gir en feil eller får tidsavbrudd, går den tilbake til
  `initialize` håndtrykket og nedgraderer til en versjon serveren tilbyr.
- **`"2026-07-28"`.** Dette er både den forespurte versjonen og minimumsversjonen.
  Klienten går aldri tilbake til en eldre versjon; den kaster `McpException` i stedet. Hver
  forespørsel inneholder `io.modelcontextprotocol/protocolVersion` i `_meta`.
- **En tidligere versjon, for eksempel `"2025-11-25"`.** Klienten hopper over sonderingen
  og bruker `initialize`.

Sonderingen venter `DiscoverProbeTimeout`, 5 sekunder som standard. En stdio-underprosess med kaldstart, for eksempel
som `dotnet` laster inn en DLL på en travel byggagent, kan overskride
dette. En klient med fastlåst versjon kaster da «Serveren støtter ikke den forespurte
protokollversjonen '2026-07-28'», mens en klient uten fastlåst versjon stille går tilbake til
`initialize`. Øk tidsavbruddet for motparter med kaldstart:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Dette skjedde under valideringen av 2.4.1. Når flere testpakker kjørte samtidig,
feilet stdio SDK-klienttestene i leksjon 17 og 18 med denne feilen. Kjørt
alene bestod begge testpakkene to ganger.

## Utgåtte API-er gir advarsler ved kompilering

Roots, sampling og logging deler diagnostikk `MCP9005`. Hver melding lyder
«Funksjonen *funksjonen* er utgått fra og med spesifikasjonsversjon 2026-07-28
og kan bli fjernet i en fremtidig versjon. Se SEP-2577 for mer informasjon.»
Medlemmene som berøres:

- Roots: `McpClientHandlers.RootsHandler` og `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, begge `McpServer.SampleAsync`
  overlastingene, `McpServer.AsSamplingChatClient`og
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Behandle hver advarsel som en migreringsoppgave. Flytt forespørsler fra server til klient til
forespørsler med flere rundturer i stedet for å undertrykke advarselen. Hvis du må
beholde et kall for eldre motparter, undertrykk `MCP9005` bare rundt det aktuelle kallet. Andre
foreldede API-er du bør se etter: `MCP9004` (eldre SSE), `MCP9006` (kun for sesjoner
HTTP-alternativer), og `MCP9007` (`AuthorizationRedirectDelegate`; bruk
`AuthorizationCallbackHandler`). Se
[listen over diagnostikkmeldinger](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
C# eksemplene i dette repositoriet bygges uten advarsler, så ingen av dem
kaller disse API-ene.

## Tasks er en separat pakke

Tasks-utvidelsen leveres som
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Pakken avhenger nøyaktig av `ModelContextProtocol [2.4.1]`, så oppgrader begge
samtidig. Den er ikke merket som eksperimentell.

- Server: `WithTasks(store)` annonserer `io.modelcontextprotocol/tasks` og
  betjener `tasks/get`, `tasks/update`, og `tasks/cancel`.
- Klient: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, og
  `CallToolWithPollingAsync`.

To mangler du må rette selv:

- `InMemoryMcpTaskStore` knytter ikke en oppgave til den som startet den.
- Behandleren `tasks/cancel` bekrefter forespørselen selv når lageret
  avslår den. For å avvise en avbrytelse må lageret utløse et unntak.

C [C# Tasks-eksemplet](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
viser opt-in, polling, avbrytelse og et lager som knytter hver oppgave til den som startet den.

## Kjør det

Bruk .NET SDK 10.0.404 og Python 3.13.17. Python-testene bruker bare
standardbiblioteket. Hver kodeblokk starter fra roten av repositoriet.

Tilstandsløs kjerne
([leksjon 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Flere rundturer
([leksjon 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Røyketester for modul 03 og SDK-kontrakttester: bygg de sju prosjektene som er oppført
i [.NET-testveiledningen](../../tests/dotnet/README.md), og kjør deretter:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Forvent disse resultatene med 2.4.1:

- **Bygges:** `0 Warning(s)` og `0 Error(s)` for hvert prosjekt.
- **Protokolltest for leksjon 17:** `Ran 5 tests` og `OK`.
- **transkripsjonstest for leksjon 17:** `Ran 1 test` og `OK`. Testen spiller av alle
  ni trinnene i den delte ledningstranskripsjonen, fra
  `first-request-without-discovery` til `missing-envelope`.
- **protokolltest for leksjon 18:** `Ran 5 tests` og `OK`.
- **Røyketester:** tre `PASS contract` linjer (protokollfastlåsing, nullbar
  strukturert utdata og merket innhold), deretter
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** fem `PASS` kontroller, deretter
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Disse kontrollene dekker oppdagelse, konvolutten per forespørsel og versjonsfeil,
hurtigbufringstips, håndtak knyttet til den som startet oppgaven, forespørsler med flere rundturer og Tasks
utvidelsen. De dekker ikke `subscriptions/listen` eller autorisasjon.

## Kjør testen med eldre motpart

C [C# migreringens selvtest](../solution/csharp/README.md) kjører de fastfrosne
Python-motpartene i [`solution/python`](../solution/python/README.md) med SDK
2.4.1. Den registrerer dataene på ledningen og beviser hvilken revisjon som ble kjørt. Du trenger Python
3.10 eller nyere på din `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Forvent sju `PASS` kontroller, deretter
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Kjøringen bekrefter klientatferden som beskrives ovenfor, og viser detaljer som dette
kortet ellers ikke dekker:

- **Alle JSON-RPC-feil under sonderingen fører til tilbakefall,** inkludert `-32601`,
  `-32602`, `-32000`og tillatelsesfeilen `-32010`. Over stdio sender klienten uten fastlåst versjon
  etter en `initialize` etter en `-32010`. Laboratoriets
  `ConnectAsync` omslag stopper dette `initialize` før det når ledningen.
- **HTTP 401 og 403 fører ikke til tilbakefall.** De vises som
  `HttpRequestException`, og bare `server/discover` sendes. En tom
  HTTP 400 fører til tilbakefall.
- **Et tidsavbrudd for sonderingen sender `notifications/cancelled`,** deretter `initialize`.
- **En klient med fastlåst versjon sonderer fortsatt,** og kaster deretter `McpException` før
  `initialize`. Etter en `-32010`, sier meldingen fortsatt at serveren «ser ut til å kreve initialiseringshåndtrykket», så les sporet for å finne den egentlige årsaken.
  for å kreve initialiseringshåndtrykket», så les sporet for å finne den egentlige årsaken.
- **Et tomt `{}` oppdagelsesresultat kaster `JsonException`** i stedet for å gå
  tilbake.
- **Klienten validerer ikke `structuredContent` mot `outputSchema`.**
  Valider det selv.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
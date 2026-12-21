# Tasks i C# (.NET)

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne varianten bruker den offisielle
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
pakken i stedet for å skrive utvidelsen for hånd. Les
[oversikten over leksjonen](../../README.md) først. Den [Python-løsningen](../python/README.md)
er hele labøvelsen. Dette er et mindre eksempel. Det viser opt-in, oppgave
håndtaket, polling, avbrytelse og hvordan hver oppgave knyttes til klienten som
opprettet den.

## Forutsetninger

| Verktøy eller pakke | Versjon |
| --- | --- |
| .NET SDK | 10.0.404 (mål `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks er en utvidelse, så den leveres i sin egen pakke. Kjernepakken
`ModelContextProtocol` inneholder den ikke.

## Filer

| Fil | Hva den gjør |
| --- | --- |
| `TasksReport.csproj` | Prosjektet og de fastlåste pakkeversjonene. |
| `ReportTools.cs` | Det trege `generate_report` verktøyet. Det kjenner ikke til Tasks. |
| `OwnedTaskStore.cs` | En `IMcpTaskStore` wrapper som knytter hver oppgave til klienten som opprettet den. |
| `Program.cs` | stdio-serveren. `AddReportServer` registrerer verktøyet og kaller `WithTasks(store)`. |
| `SelfTest.cs` | Fem akseptansetester mot den faktiske SDK-en, kjøres med `--self-test`. |

## Kjør selvtesten

I denne katalogen:

```powershell
dotnet run -- --self-test
```

Avslutningskoden er `0` bare når alle testene består. Forvent denne utdataen. Oppgave-ID-er
er forskjellige for hver kjøring.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

De første fire testene kobler sammen to klienter, Alice og Bob, via minnebaserte
strømmer. Hver klient får sin egen serverinstans, men begge deler ett oppgavelager,
slik to påloggede brukere på én distribusjon ville gjort. Den siste testen starter dette
programmet som en stdio-server i en underordnet prosess.

Hver klient låser `McpClientOptions.ProtocolVersion` til `2026-07-28`, så en
server som bare støtter en eldre revisjon, får kjøringen til å mislykkes. Den faller ikke
tilbake til en eldre versjon.

## Kjør serveren

Uten `--self-test`er programmet en stdio MCP-server. Pek en MCP-vert
mot den:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Logger sendes til stderr, fordi stdout inneholder JSON-RPC-meldingene.

## Slik fungerer det

Serveren velger å bruke utvidelsen én gang:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` annonserer `io.modelcontextprotocol/tasks` utvidelsen og
tilbyr `tasks/get`, `tasks/update`, og `tasks/cancel`. Som standard
kan hvert verktøy kjøres som en oppgave. Et kall blir bare en oppgave når forespørselen ber om det:

- `CallToolAsync` velger ikke å bruke utvidelsen, så resultatet returneres direkte sammen med
  `resultType: "complete"`.
- `CallToolAsTaskAsync` legger utvidelsen til i forespørselen. Serveren returnerer
  en `CreateTaskResult` med `resultType: "task"`, en oppgave-ID og et intervall for polling, og kjører deretter
  verktøyet i bakgrunnen.
- `GetTaskAsync(taskId)` returnerer `working` inntil oppgaven når
  `completed`, `failed`, eller `cancelled`. Vent `PollIntervalMs` mellom kallene.
- `CancelTaskAsync(taskId)` angir bare at du vil stoppe oppgaven. Fortsett å
  polling for å se den endelige statusen. En oppgave som allerede er fullført, beholder
  statusen sin.

## Knytt oppgaver til klienten

`InMemoryMcpTaskStore` holder ikke oversikt over hvem som opprettet en oppgave. På egen hånd kan enhver
klient som får vite en oppgave-ID, lese eller avbryte oppgaven. `OwnedTaskStore`
pakker inn det delte lageret én gang per klient:

- `CreateTaskAsync` registrerer klienten som eier.
- `GetTaskAsync` returnerer `null` for en oppgave som tilhører en annen klient. SDK-en
  svarer deretter `-32602 Unknown task`, den samme feilen som for en manglende ID, slik at
  ingen kan undersøke om andre klienters oppgave-ID-er finnes.
- `SetCancelledAsync` og `ResolveInputRequestsAsync` utløser den samme feilen
  for en oppgave som tilhører en annen klient.

Avvisningen av avbrytelsen må **utløse**. I SDK 2.4.1 ignorerer `tasks/cancel` behandleren
den `bool` som `SetCancelledAsync` returnerer. Deretter avbryter den
arbeid som pågår, hvis arbeidet kjører på samme serverinstans, og bekrefter alltid
mottak. Testen `different caller denied` mislykkes hvis lageret ignorerer
klienten eller returnerer `false` i stedet for å utløse en feil.

## Begrensninger

- **Minnebasert lager.** Oppgaver overlever ikke en omstart. Den
  [Python-løsningen](../python/README.md) viser et varig SQLite-lager som
  fortsetter en oppgave fra en ny prosess.
- **Klientidentiteten er en fast streng.** stdio har én lokal bruker, så
  serveren bruker `local:stdio`. Over HTTP utleder du klienten fra den
  autentiserte identiteten. Denne HTTP-tilknytningen er **IKKE VERIFISERT**: dette eksemplet
  verken implementerer eller tester den.
- **Oppgrader begge pakkene samtidig.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 er avhengig av nøyaktig `ModelContextProtocol` 2.4.1 (`[2.4.1]`), så lås
  begge til samme versjon. Les
  [versjonsmerknadene](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  før du oppgraderer.
- **Oppgrader klientene først.** Fra og med 2.4.1 inneholder Tasks-resultater alltid
  `ttlMs`, og en ubegrenset levetid sendes som `"ttlMs": null`. Tasks-klienter
  på 2.4.0 kan ikke lese dette `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Denne serveren setter `DefaultTimeToLive` til 15 minutter, så den sender et tall.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Opgaver i C# (.NET)

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne variant bruger den officielle
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
pakke i stedet for at skrive udvidelsen i hånden. Læs først
[lektionens oversigt](../../README.md) . [Python-løsningen](../python/README.md)
er hele øvelsen. Denne er et mindre eksempel. Den viser tilvalg, opgave
håndtering, polling, annullering og hvordan hver opgave knyttes til den kaldende part, der
oprettede den.

## Forudsætninger

| Værktøj eller pakke | Version |
| --- | --- |
| .NET SDK | 10.0.404 (mål `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks er en udvidelse, så den leveres i sin egen pakke. Kerne
`ModelContextProtocol` pakken indeholder den ikke.

## Filer

| Fil | Hvad den gør |
| --- | --- |
| `TasksReport.csproj` | Projektet og dets fastlåste pakkeversioner. |
| `ReportTools.cs` | Det langsomme `generate_report` værktøj. Det kender ikke til Tasks. |
| `OwnedTaskStore.cs` | En `IMcpTaskStore` wrapper, der knytter hver opgave til den kaldende part, der oprettede den. |
| `Program.cs` | stdio-serveren. `AddReportServer` registrerer værktøjet og kalder `WithTasks(store)`. |
| `SelfTest.cs` | Fem accepttest mod det faktiske SDK, kørt med `--self-test`. |

## Kør selvtesten

I denne mappe:

```powershell
dotnet run -- --self-test
```

Afslutningskoden er `0` kun, når alle kontroller består. Forvent dette output. Opgave-id'er
ændres ved hver kørsel.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

De første fire kontroller forbinder to kaldende parter, Alice og Bob, via in-memory
streams. Hver part får sin egen serverinstans, men begge deler ét opgave
lager, som to brugere, der er logget ind på én udrulning. Den sidste kontrol starter dette
program som en stdio-server i en underproces.

Hver klient fastlåser `McpClientOptions.ProtocolVersion` til `2026-07-28`, så en
server, der kun taler en ældre revision, får kørslen til at fejle. Den falder ikke
tilbage til en ældre version.

## Kør serveren

Uden `--self-test`, er programmet en stdio MCP-server. Ret en MCP-vært
mod den:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Logfiler går til stderr, fordi stdout bærer JSON-RPC-meddelelserne.

## Sådan fungerer det

Serveren tilvælger det én gang:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` annoncerer `io.modelcontextprotocol/tasks` udvidelsen og
betjener `tasks/get`, `tasks/update`, og `tasks/cancel`. Som standard
kan køre som en opgave. Et kald bliver kun til en opgave, når anmodningen tilvælger det:

- `CallToolAsync` tilvælger ikke, så resultatet returneres direkte sammen med
  `resultType: "complete"`.
- `CallToolAsTaskAsync` føjer udvidelsen til anmodningen. Serveren returnerer
  en `CreateTaskResult` med `resultType: "task"`, et opgave-id og et pollinginterval og kører derefter værktøjet i baggrunden.
  Derefter
- `GetTaskAsync(taskId)` returnerer `working` indtil opgaven når
  `completed`, `failed`eller `cancelled`Vent `PollIntervalMs` mellem kald.
- `CancelTaskAsync(taskId)` angiver kun, at du ønsker, at opgaven stoppes. Fortsæt med
  at polle for at se den endelige status. En opgave, der allerede er afsluttet, beholder sin
  status.

## Knyt opgaver til den kaldende part

`InMemoryMcpTaskStore` sporer ikke, hvem der oprettede en opgave. På egen hånd kan enhver
klient, der får kendskab til et opgave-id, læse eller annullere den pågældende opgave. `OwnedTaskStore`
indpakker det delte lager én gang pr. kaldende part:

- `CreateTaskAsync` registrerer den kaldende part som ejer.
- `GetTaskAsync` returnerer `null` for en anden parts opgave. SDK'et
  svarer `-32602 Unknown task`med
  , den samme fejl som for et manglende id, så
- `SetCancelledAsync` og `ResolveInputRequestsAsync` kaster den samme fejl
  for en anden parts opgave.

Afvisningen af annulleringen skal **kaste**. I SDK 2.4.1 ignorerer `tasks/cancel` handleren
ignorerer `bool` som `SetCancelledAsync` returnerer. Den annullerer derefter det
igangværende arbejde, hvis arbejdet foregår på samme serverinstans, og kvitterer altid
for annulleringen. Kontrollen `different caller denied` fejler, hvis lageret ignorerer
den kaldende part eller returnerer `false` i stedet for at kaste en fejl.

## Begrænsninger

- **Lager i hukommelsen.** Opgaver overlever ikke en genstart. Den
  [Python-løsning](../python/README.md) viser et persistent SQLite-lager, der
  genoptager en opgave fra en ny proces.
- **Identiteten for den kaldende part er en fast streng.** stdio har én lokal bruger, så
  serveren bruger `local:stdio`. Over HTTP skal den kaldende part udledes af den
  godkendte identitet. Denne HTTP-binding er **UBEKRÆFTET**: dette eksempel
  hverken implementerer eller tester det.
- **Opgrader begge pakker sammen.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 afhænger præcist af `ModelContextProtocol` 2.4.1 (`[2.4.1]`), så fastlås
  begge til samme version. Læs
  [versionsnoterne](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  før du opgraderer.
- **Opgrader klienterne først.** Fra og med 2.4.1 indeholder Tasks-resultater altid
  `ttlMs`, og en ubegrænset levetid sendes som `"ttlMs": null`. Tasks-klienter
  på 2.4.0 kan ikke læse dette `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Denne server angiver `DefaultTimeToLive` til 15 minutter, så den sender et tal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
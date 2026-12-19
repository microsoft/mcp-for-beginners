# Taken in C# (.NET)

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Deze variant gebruikt het officiële
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
pakket in plaats van de extensie handmatig te schrijven. Lees eerst het
[lesoverzicht](../../README.md) door. De [Python-oplossing](../python/README.md)
is het volledige lab. Dit is een kleiner voorbeeld. Het laat opt-in zien, de taak
handle, polling, annulering en hoe je elke taak koppelt aan de aanroeper die deze
heeft aangemaakt.

## Vereisten

| Tool of pakket | Versie |
| --- | --- |
| .NET SDK | 10.0.404 (doel `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks is een extensie en wordt daarom in een eigen pakket geleverd. Het core-
`ModelContextProtocol` pakket bevat deze niet.

## Bestanden

| Bestand | Wat het doet |
| --- | --- |
| `TasksReport.csproj` | Het project en de vastgezette pakketversies. |
| `ReportTools.cs` | De trage `generate_report` tool. Deze weet niets van taken. |
| `OwnedTaskStore.cs` | Een `IMcpTaskStore` wrapper die elke taak koppelt aan de aanroeper die deze heeft aangemaakt. |
| `Program.cs` | De stdio-server `AddReportServer` registreert de tool en roept `WithTasks(store)`. |
| `SelfTest.cs` | Vijf acceptatietests met de echte SDK, uitgevoerd met `--self-test`. |

## De zelftest uitvoeren

Voer in deze map het volgende uit:

```powershell
dotnet run -- --self-test
```

De exitcode is `0` alleen als elke test slaagt. Verwacht deze uitvoer. Taak-ID's
verschillen bij elke uitvoering.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

De eerste vier tests verbinden twee aanroepers, Alice en Bob, via streams
in het geheugen. Elke aanroeper krijgt een eigen serverinstantie, maar ze delen één taakopslag,
zoals twee aangemelde gebruikers van één implementatie. Bij de laatste test wordt dit
programma als stdio-server gestart in een onderliggend proces.

Elke client zet `McpClientOptions.ProtocolVersion` vast op `2026-07-28`, dus een
server die alleen een oudere revisie ondersteunt, laat de uitvoering mislukken. Er wordt niet teruggevallen
op een oudere versie.

## De server uitvoeren

Zonder `--self-test`is het programma een MCP-stdio-server. Verbind een MCP-host
ermee:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Logberichten gaan naar stderr, omdat stdout de JSON-RPC-berichten bevat.

## Hoe het werkt

De server schakelt dit één keer in:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` kondigt de `io.modelcontextprotocol/tasks` extensie aan en
biedt `tasks/get`, `tasks/update`en `tasks/cancel`aan. Standaard
kunnen alle tools als taak worden uitgevoerd. Een aanroep wordt alleen een taak als het verzoek hiervoor opt-in kiest:

- `CallToolAsync` kiest niet voor opt-in, dus het resultaat wordt inline teruggegeven met
  `resultType: "complete"`.
- `CallToolAsTaskAsync` voegt de extensie toe aan het verzoek. De server retourneert
  een `CreateTaskResult` met `resultType: "task"`, een taak-ID en een pollinginterval, en voert de tool
  daarna op de achtergrond uit.
- `GetTaskAsync(taskId)` retourneert `working` tot de taak de status
  `completed`, `failed`of `cancelled`bereikt. Wacht `PollIntervalMs` tussen aanroepen.
- `CancelTaskAsync(taskId)` geeft alleen aan dat je wilt dat de taak wordt gestopt. Blijf
  polling uitvoeren om de uiteindelijke status te zien. Een taak die al is voltooid, behoudt zijn
  status.

## Taken koppelen aan de aanroeper

`InMemoryMcpTaskStore` houdt niet bij wie een taak heeft aangemaakt. Op zichzelf kan elke
client die een taak-ID te weten komt, die taak lezen of annuleren. `OwnedTaskStore`
wikkelt de gedeelde opslag één keer per aanroeper in:

- `CreateTaskAsync` legt de aanroeper vast als eigenaar.
- `GetTaskAsync` retourneert `null` voor de taak van een andere aanroeper. De SDK
  geeft dan `-32602 Unknown task`terug, dezelfde fout als bij een ontbrekende ID, zodat
  niemand de taak-ID's van andere aanroepers kan achterhalen.
- `SetCancelledAsync` en `ResolveInputRequestsAsync` werpen dezelfde fout
  voor de taak van een andere aanroeper.

De weigering van een annulering moet **een uitzondering opwerpen**. In SDK 2.4.1 negeert de `tasks/cancel` handler
de `bool` die wordt geretourneerd. Vervolgens annuleert die het `SetCancelledAsync` werk dat nog wordt uitgevoerd als dat werk op dezelfde serverinstantie plaatsvindt, en bevestigt die altijd
de annulering. De
test `different caller denied` mislukt als de opslag
de aanroeper negeert of `false` retourneert in plaats van een uitzondering op te werpen.

## Beperkingen

- **Opslag in het geheugen.** Taken blijven niet behouden na een herstart. De
  [Python-oplossing](../python/README.md) toont een persistente SQLite-opslag die
  een taak vanuit een nieuw proces hervat.
- **De identiteit van de aanroeper is een vaste tekenreeks.** stdio heeft één lokale gebruiker, dus de
  server gebruikt `local:stdio`. Leid bij HTTP de aanroeper af uit de
  geverifieerde principal. Deze HTTP-koppeling is **NIET GEVERIFIEERD**: dit voorbeeld
  implementeert dit niet en test het evenmin.
- **Werk beide pakketten tegelijk bij.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 is exact afhankelijk van `ModelContextProtocol` 2.4.1 (`[2.4.1]`), dus zet
  beide vast op dezelfde versie. Lees de
  [releaseopmerkingen](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  voordat je bijwerkt.
- **Werk eerst de clients bij.** Vanaf 2.4.1 bevatten Tasks-resultaten altijd
  `ttlMs`, en wordt een onbeperkte levensduur verzonden als `"ttlMs": null`. Tasks-clients
  op 2.4.0 kunnen dat niet lezen `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Deze server stelt `DefaultTimeToLive` in op 15 minuten, dus wordt er een getal verzonden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
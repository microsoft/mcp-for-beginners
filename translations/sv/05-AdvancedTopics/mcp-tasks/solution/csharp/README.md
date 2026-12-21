# Uppgifter i C# (.NET)

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här varianten använder det officiella
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
paketet i stället för att skriva tillägget för hand. Läs
[lektionsöversikten](../../README.md) först. [Python-lösningen](../python/README.md)
är hela labben. Den här är ett mindre exempel. Den visar opt-in, uppgifts-
handtaget, avfrågning, avbrytning och hur varje uppgift binds till den anropare som
skapade den.

## Förkunskaper

| Verktyg eller paket | Version |
| --- | --- |
| .NET SDK | 10.0.404 (mål `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks är ett tillägg och levereras därför i ett eget paket. Kärn-
`ModelContextProtocol` paketet innehåller det inte.

## Filer

| Fil | Vad den gör |
| --- | --- |
| `TasksReport.csproj` | Projektet och dess paketversioner. |
| `ReportTools.cs` | Det långsamma `generate_report` verktyget. Det känner inte till uppgifter. |
| `OwnedTaskStore.cs` | En `IMcpTaskStore` wrapper som binder varje uppgift till den anropare som skapade den. |
| `Program.cs` | stdio-servern. `AddReportServer` registrerar verktyget och anropar `WithTasks(store)`. |
| `SelfTest.cs` | Fem acceptanstester mot den riktiga SDK:n, som körs med `--self-test`. |

## Kör självtestet

I den här katalogen:

```powershell
dotnet run -- --self-test
```

Avslutningskoden är `0` endast när alla tester godkänns. Förvänta dig följande utdata. Uppgifts-ID:n
skiljer sig vid varje körning.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

De fyra första testerna ansluter två anropare, Alice och Bob, via strömmar
i minnet. Varje anropare får en egen serverinstans, men båda delar ett uppgifts-
lager, precis som två inloggade användare av samma distribution. Det sista testet startar det här
programmet som en stdio-server i en underordnad process.

Varje klient låser `McpClientOptions.ProtocolVersion` till `2026-07-28`, så en
server som bara talar en äldre version misslyckas med körningen. Den faller inte
tillbaka till en äldre version.

## Kör servern

Utan `--self-test`är programmet en MCP-server via stdio. Anslut en MCP-värd
till den:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Loggar skrivs till stderr eftersom stdout innehåller JSON-RPC-meddelandena.

## Så fungerar det

Servern aktiverar stödet en gång:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` annonserar `io.modelcontextprotocol/tasks` tillägget och
hanterar `tasks/get`, `tasks/update`och `tasks/cancel`. Som standard
kan varje verktyg köras som en uppgift. Ett anrop blir en uppgift bara när begäran väljer det:

- `CallToolAsync` väljer inte det, så resultatet returneras direkt tillsammans med
  `resultType: "complete"`.
- `CallToolAsTaskAsync` lägger till tillägget i begäran. Servern returnerar
  en `CreateTaskResult` med `resultType: "task"`, ett uppgifts-ID och ett avfrågningsintervall och kör sedan verktyget i bakgrunden.
  avfrågningsintervall och kör sedan verktyget i bakgrunden.
- `GetTaskAsync(taskId)` returnerar `working` tills uppgiften når
  `completed`, `failed`eller `cancelled`. Vänta `PollIntervalMs` mellan anropen.
- `CancelTaskAsync(taskId)` anger bara att du vill att uppgiften ska stoppas. Fortsätt
  att avfråga för att se den slutliga statusen. En uppgift som redan har slutförts behåller sin
  status.

## Bind uppgifter till anroparen

`InMemoryMcpTaskStore` håller inte reda på vem som skapade en uppgift. På egen hand kan vilken
klient som helst som får reda på ett uppgifts-ID läsa eller avbryta den uppgiften. `OwnedTaskStore`
wrapper den delade lagringen en gång per anropare:

- `CreateTaskAsync` registrerar anroparen som ägare.
- `GetTaskAsync` returnerar `null` för en annan anropares uppgift. SDK:n
  svarar då med `-32602 Unknown task`, samma fel som för ett ID som saknas, så
  ingen kan leta efter andra anropares uppgifts-ID:n.
- `SetCancelledAsync` och `ResolveInputRequestsAsync` kastar samma fel
  för en annan anropares uppgift.

Avslaget på avbrytningen måste **kasta**. I SDK 2.4.1 `tasks/cancel` hanteraren
ignorerar `bool` som `SetCancelledAsync` returnerar. Den avbryter sedan det
pågående arbetet om det arbetet körs på samma serverinstans, och bekräftar alltid
begäran. Testet `different caller denied` misslyckas om lagret ignorerar
anroparen eller returnerar `false` i stället för att kasta ett fel.

## Begränsningar

- **Lagring i minnet.** Uppgifter överlever inte en omstart.
  [Python-lösningen](../python/README.md) visar ett beständigt SQLite-lager som
  återupptar en uppgift i en ny process.
- **Anroparens identitet är en fast sträng.** stdio har en lokal användare, så
  servern använder `local:stdio`. Via HTTP härleder du anroparen från den
  autentiserade identiteten. Den HTTP-kopplingen är **OBEKRÄFTAD**: det här exemplet
  varken implementerar eller testar den.
- **Uppgradera båda paketen samtidigt.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 är exakt beroende av `ModelContextProtocol` 2.4.1 (`[2.4.1]`), så lås
  båda till samma version. Läs
  [versionsinformationen](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  innan du uppgraderar.
- **Uppgradera klienterna först.** Från och med 2.4.1 innehåller Tasks-resultat alltid
  `ttlMs`, och en obegränsad livslängd skickas som `"ttlMs": null`. Tasks-klienter
  i 2.4.0 kan inte läsa detta `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Den här servern anger `DefaultTimeToLive` till 15 minuter, så den skickar ett tal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Tasks în C## (.NET)

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această variantă folosește
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
pachetul în loc să scrie manual extensia. Citiți mai întâi
[prezentarea lecției](../../README.md) . Soluția [în Python](../python/README.md)
este laboratorul complet. Aceasta este un exemplu mai mic. Arată cum se activează opțiunea,
cum se gestionează taskurile, interogarea periodică și anularea, precum și cum se leagă fiecare task de apelantul care l-a
creat.

## Cerințe preliminare

| Instrument sau pachet | Versiune |
| --- | --- |
| SDK-ul .NET | 10.0.404 (țintă `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks este o extensie, așa că este distribuită în propriul pachet. Pachetul de bază
`ModelContextProtocol` nu îl include.

## Fișiere

| Fișier | Rol |
| --- | --- |
| `TasksReport.csproj` | Proiectul și versiunile fixate ale pachetelor. |
| `ReportTools.cs` | Instrumentul lent `generate_report` Nu știe nimic despre taskuri. |
| `OwnedTaskStore.cs` | Un `IMcpTaskStore` wrapper care leagă fiecare task de apelantul care l-a creat. |
| `Program.cs` | Serverul stdio. `AddReportServer` înregistrează instrumentul și apelează `WithTasks(store)`. |
| `SelfTest.cs` | Cinci verificări de acceptanță cu SDK-ul real, executate cu `--self-test`. |

## Executați autotestul

În acest director:

```powershell
dotnet run -- --self-test
```

Codul de ieșire este `0` doar dacă toate verificările trec. Așteptați-vă la acest rezultat. ID-urile taskurilor
diferă la fiecare rulare.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Primele patru verificări conectează doi apelanți, Alice și Bob, prin fluxuri
în memorie. Fiecare apelant primește propria instanță de server, dar amândoi folosesc același depozit de
taskuri, ca doi utilizatori autentificați ai aceleiași implementări. Ultima verificare pornește acest
program ca server stdio într-un proces copil.

Fiecare client fixează `McpClientOptions.ProtocolVersion` la `2026-07-28`, așadar un
server care comunică doar printr-o revizie mai veche nu trece testele. Nu revine
la o versiune mai veche.

## Rulați serverul

Fără `--self-test`, programul este un server MCP stdio. Indicați-l unei gazde MCP
:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Jurnalele sunt trimise la stderr, deoarece stdout transportă mesajele JSON-RPC.

## Cum funcționează

Serverul activează extensia o singură dată:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` anunță extensia `io.modelcontextprotocol/tasks` și
o furnizează `tasks/get`, `tasks/update`, precum și `tasks/cancel`. În mod implicit, fiecare instrument
poate rula ca task. Un apel devine task doar dacă solicitarea cere acest lucru:

- `CallToolAsync` nu solicită activarea, așa că rezultatul este returnat direct, împreună cu
  `resultType: "complete"`.
- `CallToolAsTaskAsync` adaugă extensia la solicitare. Serverul returnează
  un `CreateTaskResult` cu `resultType: "task"`, un ID de task și un interval de interogare, apoi
  rulează instrumentul în fundal.
- `GetTaskAsync(taskId)` returnează `working` până când taskul ajunge la starea
  `completed`, `failed`, sau `cancelled`Așteptați `PollIntervalMs` între apeluri.
- `CancelTaskAsync(taskId)` indică doar că doriți oprirea taskului. Continuați să
  interogați periodic pentru a vedea starea finală. Un task care s-a încheiat deja își păstrează
  starea.

## Legați taskurile de apelant

`InMemoryMcpTaskStore` nu urmărește cine a creat un task. De unul singur, orice
client care află ID-ul unui task îl poate citi sau anula. `OwnedTaskStore`
încapsulează depozitul partajat o singură dată pentru fiecare apelant:

- `CreateTaskAsync` înregistrează apelantul ca proprietar.
- `GetTaskAsync` returnează `null` pentru taskul altui apelant. SDK-ul apoi
  răspunde cu `-32602 Unknown task`, aceeași eroare ca pentru un ID inexistent, astfel încât
  nimeni nu poate verifica existența ID-urilor de task ale altor apelanți.
- `SetCancelledAsync` și `ResolveInputRequestsAsync` aruncă aceeași eroare
  pentru taskul altui apelant.

Refuzul anulării trebuie să **arunce o excepție**. În SDK 2.4.1, `tasks/cancel` gestionarul
ignoră `bool` pe care îl `SetCancelledAsync` returnează. Apoi anulează
lucrul în curs dacă acesta se desfășoară pe aceeași instanță de server și confirmă întotdeauna anularea.
Verificarea `different caller denied` eșuează dacă depozitul ignoră
apelantul sau returnează `false` în loc să arunce o excepție.

## Limitări

- **Depozitul în memorie.** Taskurile nu supraviețuiesc repornirii. Soluția în
  [Python](../python/README.md) prezintă un depozit SQLite persistent care
  reia un task într-un proces nou.
- **Identitatea apelantului este un șir fix.** stdio are un singur utilizator local, așa că
  serverul folosește `local:stdio`. Prin HTTP, deduceți apelantul din
  identitatea principalului autentificat. Această asociere HTTP este **NEVERIFICATĂ**: Acest exemplu
  nu o implementează și nici nu o testează.
- **Actualizați ambele pachete împreună.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 depinde exact de `ModelContextProtocol` 2.4.1 (`[2.4.1]`), așa că fixați
  ambele la aceeași versiune. Citiți
  [notele de lansare](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  înainte de actualizare.
- **Actualizați mai întâi clienții.** Începând cu versiunea 2.4.1, rezultatele Tasks includ întotdeauna
  `ttlMs`, iar o durată de viață nelimitată este transmisă ca `"ttlMs": null`. Clienții Tasks
  din versiunea 2.4.0 nu pot citi această valoare `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Acest server setează `DefaultTimeToLive` la 15 minute, așa că trimite o valoare numerică.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
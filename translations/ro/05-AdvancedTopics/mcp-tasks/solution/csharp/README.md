# Sarcini în C# (.NET)

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această variantă folosește pachetul oficial
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
în loc să scrieți manual extensia. Citiți
[prezentarea lecției](../../README.md) mai întâi. Soluția [Python](../python/README.md)
este laboratorul complet. Acesta este un exemplu mai mic. Arată activarea opțională, handle-ul sarcinii, interogarea periodică, anularea și modul în care fiecare sarcină este asociată apelantului care
a creat
sarcina.

## Cerințe preliminare

| Instrument sau pachet | Versiune |
| --- | --- |
| SDK .NET | 10.0.404 (țintă `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks este o extensie, așa că este livrată în propriul pachet. Pachetul de bază
`ModelContextProtocol` nu o include.

## Fișiere

| Fișier | Ce face |
| --- | --- |
| `TasksReport.csproj` | Proiectul și versiunile fixate ale pachetelor. |
| `ReportTools.cs` | Instrumentul lent `generate_report` Nu știe nimic despre sarcini. |
| `OwnedTaskStore.cs` | Un `IMcpTaskStore` adaptor care asociază fiecare sarcină apelantului care a creat-o. |
| `Program.cs` | Serverul stdio. `AddReportServer` înregistrează instrumentul și îl apelează `WithTasks(store)`. |
| `SelfTest.cs` | Cinci verificări de acceptanță față de SDK-ul real, rulate cu `--self-test`. |

## Rulați autotestul

În acest director:

```powershell
dotnet run -- --self-test
```

Codul de ieșire este `0` doar dacă toate verificările trec. Așteptați-vă la această ieșire. ID-urile sarcinilor
diferă la fiecare execuție.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Primele patru verificări conectează doi apelanți, Alice și Bob, prin fluxuri
în memorie. Fiecare apelant primește propria instanță de server, dar amândoi partajează un singur
depozit de sarcini, la fel ca doi utilizatori autentificați ai unei singure implementări. Ultima verificare pornește acest
program ca server stdio într-un proces copil.

Fiecare client fixează versiunea `McpClientOptions.ProtocolVersion` la `2026-07-28`, așa că un
server care vorbește doar o revizie mai veche eșuează la execuție. Nu revine
la o versiune mai veche.

## Rulați serverul

Fără `--self-test`, programul este un server MCP stdio. Indicați unei gazde MCP
către el:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Jurnalele ajung la stderr, deoarece stdout transportă mesajele JSON-RPC.

## Cum funcționează

Serverul activează extensia o singură dată:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` anunță `io.modelcontextprotocol/tasks` extensia și
oferă `tasks/get`, `tasks/update`, și `tasks/cancel`. În mod implicit, fiecare instrument
poate rula ca sarcină. Un apel devine o sarcină numai când solicitarea cere acest lucru:

- `CallToolAsync` nu cere activarea, așa că rezultatul este returnat direct împreună cu
  `resultType: "complete"`.
- `CallToolAsTaskAsync` adaugă extensia la solicitare. Serverul returnează
  un `CreateTaskResult` cu `resultType: "task"`, un ID de sarcină și un interval de interogare
  , apoi rulează instrumentul în fundal.
- `GetTaskAsync(taskId)` returnează `working` până când sarcina ajunge la
  `completed`, `failed`, sau `cancelled`. Așteptați `PollIntervalMs` între apeluri.
- `CancelTaskAsync(taskId)` indică doar că doriți oprirea sarcinii. Continuați
  să interogați pentru a vedea starea finală. O sarcină care s-a încheiat deja își păstrează
  starea.

## Asociați sarcinile apelantului

`InMemoryMcpTaskStore` nu ține evidența celui care a creat o sarcină. De unul singur, orice
client care află un ID de sarcină poate citi sau anula sarcina respectivă. `OwnedTaskStore`
încapsulează o singură dată depozitul partajat pentru fiecare apelant:

- `CreateTaskAsync` înregistrează apelantul ca proprietar.
- `GetTaskAsync` returnează `null` pentru sarcina unui alt apelant. SDK-ul apoi
  răspunde `-32602 Unknown task`, aceeași eroare ca pentru un ID inexistent, astfel încât
  nimeni nu poate sonda ID-urile de sarcină ale altor apelanți.
- `SetCancelledAsync` și `ResolveInputRequestsAsync` aruncă aceeași eroare
  pentru sarcina altui apelant.

Refuzul anulării trebuie să **arunce o eroare**. În SDK 2.4.1, handler-ul `tasks/cancel` de anulare
ignoră rezultatul `bool` pe care îl `SetCancelledAsync` returnează. Apoi anulează
lucrul în curs dacă acesta se desfășoară pe aceeași instanță de server și întotdeauna
confirmă. Verificarea `different caller denied` eșuează dacă depozitul ignoră
apelantul sau returnează `false` în loc să arunce o eroare.

## Limitări

- **Depozit în memorie.** Sarcinile nu supraviețuiesc repornirii. Soluția
  [Python](../python/README.md) prezintă un depozit SQLite persistent care
  reia o sarcină într-un proces nou.
- **Identitatea apelantului este un șir fix.** stdio are un singur utilizator local, așa că
  serverul folosește `local:stdio`. Prin HTTP, deduceți apelantul din
  principalul autentificat. Această asociere HTTP este **NEVERIFICATĂ**: acest exemplu
  nici nu o implementează, nici nu o testează.
- **Actualizați ambele pachete împreună.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 depinde exact de `ModelContextProtocol` 2.4.1 (`[2.4.1]`), așa că fixați
  ambele la aceeași versiune. Citiți
  [notele versiunii](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  înainte de actualizare.
- **Actualizați mai întâi clienții.** Începând cu 2.4.1, rezultatele Tasks includ întotdeauna
  `ttlMs`, iar durata de viață nelimitată este transmisă ca `"ttlMs": null`. Clienții Tasks
  din 2.4.0 nu pot citi acea valoare `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Acest server setează `DefaultTimeToLive` la 15 minute, așa că trimite un număr.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->